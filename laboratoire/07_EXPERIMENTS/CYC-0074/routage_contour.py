"""Planarisation par disques à quatre bornes, carte orientée et tour d'arbre.

Les variables sont positives, les identifiants de clauses négatifs. Les brins
temporaires sont remplacés avant la construction du contour.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from functools import cmp_to_key


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def intersection(a, b, c, d):
    u, v, w = sub(b, a), sub(d, c), sub(c, a)
    denominator = det(u, v)
    if denominator:
        t, z = F(det(w, v), denominator), F(det(w, u), denominator)
        if 0 < t < 1 and 0 < z < 1:
            return t, z


def compare_rays(a, b):
    # Même coupure que l'ordre des angles entre -pi et pi, en arithmétique exacte.
    def half(v):
        return int(v[1]>0 or (v[1]==0 and v[0]<0))
    if half(a)!=half(b):
        return half(a)-half(b)
    cross=det(a,b)
    return (cross<0)-(cross>0)


angle=cmp_to_key(compare_rays)


def drawing(v, clauses, grid):
    edges = [(x, -j) for j, clause in enumerate(clauses, 1)
             for x in dict.fromkeys(map(abs, clause))]
    vertices = [*range(1, v + 1), *range(-1, -len(clauses)-1, -1)]
    # Petit dessin générique à six sommets en position générale, par rang.
    if not grid and len(vertices) <= 6:
        coords = dict(zip(vertices, [(11, 13), (8, 9), (7, 10), (11, 10), (1, 14), (14, 4)]))
        return edges, [[coords[a], coords[b]] for a, b in edges]
    # Une colonne privée par demi-arête, une hauteur privée par fil.
    col, centers = {}, {}
    offset = 0
    for u in vertices:
        star = [i for i, e in enumerate(edges) if u in e]
        for k, i in enumerate(star):
            col[u, i] = offset + 2*k
        centers[u] = (offset + max(0, len(star)-1), 0)
        offset += 2*len(star) + 2
    paths = []
    for i, (u, w) in enumerate(edges):
        x, y, h = col[u, i], col[w, i], 3+i
        paths.append([centers[u], (x, 1), (x, h), (y, h), (y, 1), centers[w]])
    return edges, paths


class Plane:
    def __init__(self, v):
        self.variables = v
        self.formula = {}
        self.rotation = {x: [] for x in range(1, v+1)}
        self.disks = []

    def variable(self):
        self.variables += 1
        self.rotation[self.variables] = []
        return self.variables

    def clause(self, lits):
        c = -(len(self.formula) + 1)
        self.formula[c] = list(lits)
        self.rotation[c] = list(dict.fromkeys(map(abs, lits)))
        return c


def crossing_disk(plane, reflect):
    """Dessine trois XOR dans les secteurs, puis les NAND dans leurs triangles."""
    coord, neighbors = {}, defaultdict(list)
    def vertex(p):
        x = plane.variable()
        coord[x] = tuple(map(F, p))
        return x

    def add_clause(lits, weights):
        c = plane.clause(lits)
        vs = list(map(abs, lits))
        coord[c] = tuple(sum(coord[x][j]*w for x, w in zip(vs, weights))/sum(weights)
                         for j in (0, 1))
        neighbors[c] = vs
        for x in vs:
            neighbors[x].append(c)
        return c

    def nand(x, y, z):
        add_clause([-x, -y, -z], [1, 1, 1])
        add_clause([x, z], [1, 1])
        add_clause([y, z], [1, 1])

    def xor(x, y, z):
        def inside(weights):
            return vertex([sum(w*coord[t][j] for w,t in zip(weights, (x,y,z)))/sum(weights)
                           for j in (0,1)])
        h = inside([3, 3, 2])
        a, b = inside([5, 1, 4]), inside([1, 5, 4])
        nand(x, y, h)
        nand(x, h, a)
        nand(y, h, b)
        nand(a, b, z)

    ports = [vertex(p) for p in [(-1,0), (0,1), (1,0), (0,-1)]]
    x, y, east, south = ports
    w = vertex((0,0))
    xor(x, y, w)
    xor(y, w, east)
    xor(x, w, south)
    segments = [(coord[c], coord[t]) for c in neighbors if c < 0 for t in neighbors[c]]
    assert not any(intersection(a,b,c,d) for (a,b),(c,d) in combinations(segments,2))
    assert len(set(coord.values())) == len(coord)
    for x in ports:
        stub = ('port', x)
        coord[stub] = tuple(2*z for z in coord[x])
        neighbors[x].append(stub)
    for node, ring in neighbors.items():
        plane.rotation[node] = sorted(ring, key=lambda t: angle(sub(coord[t], coord[node])),
                                      reverse=reflect)
    plane.disks.append((ports, [plane.formula[c] for c in neighbors if c < 0]))
    return ports


def planarize(v, clauses, grid=False):
    plane = Plane(v)
    edges, paths = drawing(v, clauses, grid)
    for clause in clauses:
        assert clause and len(clause) <= 3 and all(1 <= abs(x) <= v for x in clause)
        plane.clause(clause)
    star, stops = defaultdict(list), defaultdict(list)
    for i, ((x,c), path) in enumerate(zip(edges,paths)):
        star[x].append((angle(sub(path[1],path[0])), ('wire',i)))
        star[c].append((angle(sub(path[-2],path[-1])), ('wire',i)))
    for node, rays in star.items():
        plane.rotation[node] = [stub for _,stub in sorted(rays)]

    for i,j in combinations(range(len(edges)), 2):
        for k,(a,b) in enumerate(zip(paths[i], paths[i][1:])):
            for l,(c,d) in enumerate(zip(paths[j], paths[j][1:])):
                hit = intersection(a,b,c,d)
                if hit is None:
                    continue
                # Ouest et nord sont les deux entrées, est et sud leurs opposées.
                ports = crossing_disk(plane, reflect=det(sub(a,b),sub(c,d)) > 0)
                stops[i].append((k+hit[0], ports[0], ports[2]))
                stops[j].append((l+hit[1], ports[1], ports[3]))

    def replace(node, stub, items):
        ring = plane.rotation[node]
        k = ring.index(stub)
        ring[k:k+1] = items

    for i,(u,c) in enumerate(edges):
        start, stub = u, ('wire', i)
        for _,arrival,departure in sorted(stops[i]):
            a = plane.clause([-start, arrival])
            b = plane.clause([start, -arrival])
            replace(start, stub, [a,b])
            replace(arrival, ('port',arrival), [b,a])
            start, stub = departure, ('port',departure)
        replace(start, stub, [c])
        replace(c, ('wire',i), [start])
        plane.formula[c] = [start if t==u else -start if t==-u else t for t in plane.formula[c]]
    return plane


def make_groups(plane, bad=False):
    """Flancs avant/après une incidence, parcours itératif du ruban épaissi."""
    rot = plane.rotation
    parent = list(range(plane.variables+1))
    def root(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    before, after = {}, {}
    for c in plane.formula:
        for x,y in zip(rot[c],rot[c][1:]):
            a,b=root(x),root(y)
            if a!=b:
                parent[a]=b
                before[x,c]=y
                after[y,c]=x
    events = {}
    for x in range(1,plane.variables+1):
        ring=[]
        for c in rot[x]:
            if (x,c) in before:
                ring.append(('tree',before[x,c]))
            ring.append(('copy',c))
            if (x,c) in after:
                ring.append(('tree',after[x,c]))
        events[x]=ring
    order,seen=[],set()
    for x in events:
        if x in seen:
            continue
        stack=[('visit',x,None)]
        while stack:
            op,u,t=stack.pop()
            if op=='copy':
                order.append((u,t))
                continue
            assert u not in seen
            seen.add(u)
            ring=events[u]
            if not ring:
                order.append((u,None))
            if t is not None:
                i=ring.index(('tree',t))
                ring=ring[i+1:]+ring[:i]
            for kind,k in reversed(ring):
                stack.append(('visit',k,u) if kind=='tree' else ('copy',u,k))
    assert len(order)==len(set(order))
    index={p:i for i,p in enumerate(order)}
    inside, outside = [[] for _ in order], [[] for _ in order]
    cid=0
    for c,lits in plane.formula.items():
        for t in (lits+[lits[-1]]*2)[:3]:
            outside[index[abs(t),c]].append((cid,t<0))
        cid+=1
    links=[]
    for x in events:
        for c,d in zip(rot[x],rot[x][1:]):
            i,j=index[x,c],index[x,d]
            links.append((i,j,cid,cid+1))
            for t in range(2):
                for a,b,repeat,sign in [(i,j,1,t==1),(j,i,2,t==0)]:
                    tie=cid if bad or a<b else -cid
                    inside[a].extend([(-((b-a)%len(order)),tie,cid,sign)]*repeat)
                cid+=1
    groups=[]
    for i in range(len(order)):
        groups.extend([[(cid,False)]*3,
                       [(c,s) for _,_,c,s in sorted(inside[i])] or [None],
                       outside[i] or [None],[(cid+1,True)]*3])
        cid+=2
    return groups, cid, order, links


def circle(groups, count, distance):
    n=len(groups)+distance*sum(len(g)-1 for g in groups)
    clauses=[[] for _ in range(count)]
    p=1
    for group in groups:
        for i,port in enumerate(group):
            if port is not None:
                c,sign=port
                clauses[c].append((p%n,sign))
            p+=1 if i==len(group)-1 else distance
    assert p==n+1
    return n,clauses
