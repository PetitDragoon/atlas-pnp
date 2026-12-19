"""Contrôles sans import du constructeur. Une fenêtre est centrée en i."""
from itertools import product


def face_walks(rotation):
    unseen = {(u,v) for u,ring in rotation.items() for v in ring}
    assert all(len(set(r)) == len(r) for r in rotation.values())
    assert all((v,u) in unseen for u,v in unseen)
    successor = {(v,u): (u,ring[(i+1)%len(ring)]) for u,ring in rotation.items()
                 for i,v in enumerate(ring)}
    faces=[]
    while unseen:
        start=next(iter(unseen))
        edge=start
        face=[]
        while edge in unseen:
            unseen.remove(edge)
            face.append(edge[0])
            edge=successor[edge]
        assert edge==start
        faces.append(face)
    return faces


def check_plane(plane):
    rot=plane.rotation
    for c,clause in plane.formula.items():
        assert set(rot[c]) == set(map(abs,clause))
    todo=set(rot)
    while todo:
        pending=[todo.pop()]
        nodes=set(pending)
        while pending:
            for v in rot[pending.pop()]:
                if v in todo:
                    nodes.add(v)
                    todo.remove(v)
                    pending.append(v)
        if len(nodes)>1:
            sub={v:rot[v] for v in nodes}
            assert len(nodes)-sum(map(len,sub.values()))//2+len(face_walks(sub))==2


def cyclic(a,b):
    return len(a)==len(b) and (not a or any(a==b[i:]+b[:i] for i in range(len(b))))


def count_cnf(clauses, variables, fixed=None):
    """Comptage DPLL avec propagation unitaire et variables libres explicites."""
    def recurse(assign):
        while True:
            pending=[]
            units={}
            for clause in clauses:
                if any(assign.get(abs(lit))==(lit>0) for lit in clause):
                    continue
                rem={lit for lit in clause if abs(lit) not in assign}
                if not rem:
                    return 0
                if len(rem)==1:
                    lit=next(iter(rem))
                    if abs(lit) in units and units[abs(lit)]!=(lit>0):
                        return 0
                    units[abs(lit)]=lit>0
                pending.append(rem)
            if not units:
                break
            assign.update(units)
        if not pending:
            return 1 << (len(variables)-len(assign))
        x=abs(next(iter(min(pending,key=len))))
        return sum(recurse({**assign,x:b}) for b in (False,True))
    return recurse(dict(fixed or {}))


def check_disks(plane):
    for ports,clauses in plane.disks:
        variables={abs(v) for c in clauses for v in c}
        cs={k for k in plane.formula if any(c is plane.formula[k] for c in clauses)}
        nodes=variables|cs
        rot={v:[w for w in plane.rotation[v] if w in nodes] for v in nodes}
        assert len(variables)==14 and len(cs)==36
        rings=[[v for v in face if v in ports] for face in face_walks(rot)]
        assert any(cyclic(ports,ring) or cyclic(ports,ring[::-1]) for ring in rings)
        for a,b,x,y in product((0,1), repeat=4):
            got=count_cnf(clauses,variables,dict(zip(ports,(a,b,x,y))))
            assert got==int((a,b)==(x,y)), (ports,(a,b,x,y),got)


def check_contour(plane, order, links, groups, bad):
    idx={p:i for i,p in enumerate(order)}
    assert len(idx)==len(order)
    m=sum(len(plane.rotation[c]) for c in plane.formula)
    active=sum(bool(plane.rotation[x]) for x in range(1,plane.variables+1))
    assert len(links)==m-active and len(order)==m+plane.variables-active
    for u,ring in plane.rotation.items():
        if not ring:
            assert (u,None) in idx
            continue
        neighbors=sorted(ring,key=lambda w: idx[(u,w) if u>0 else (w,u)])
        assert cyclic(ring if u>0 else ring[::-1],neighbors)
    reversed_pairs=0
    for i,j,c,d in links:
        ends=[]
        for k in (i,j):
            local=[a for a,_ in groups[4*k+1] if a in (c,d)]
            ends.append(list(dict.fromkeys(local)))
        assert set(ends[0])==set(ends[1])=={c,d}
        reversed_pairs+=ends[0]==ends[1][::-1]
    assert reversed_pairs==(0 if bad else len(links))
    return reversed_pairs


def cap_faces(clauses):
    """Cycles faciaux dans le disque, après suppression des arcs de bord sans port."""
    if not clauses:
        return 1
    predecessor={}
    for ports in clauses:
        triple=sorted(ports)
        for i,p in enumerate(triple):
            predecessor[p]=triple[i-1]
    ring=sorted(predecessor)
    successor={p:predecessor[q] for p,q in zip(ring,ring[1:]+ring[:1])}
    unvisited=set(ring)
    faces=0
    while unvisited:
        p=next(iter(unvisited))
        while p in unvisited:
            unvisited.remove(p)
            p=successor[p]
        faces+=1
    return faces


def full_rotation(n, clauses):
    """Expansion facultative de chaque sommet et de chaque demi-arête du prisme."""
    def rail(i,side):
        i%=n
        return i if i%2==side else n+i
    at={p:2*n+c for c,cl in enumerate(clauses) for p,_ in cl}
    rot={}
    for i in range(n):
        for side in (0,1):
            v=rail(i,side)
            spokes=[at[v]] if v in at else []
            ring=[rail(i,1-side),rail(i-1,side),*spokes,rail(i+1,side)]
            rot[v]=ring if side==0 else ring[::-1]
        assert set(rot[n+i])=={(i-1)%n,i,(i+1)%n}
    for c,cl in enumerate(clauses):
        ports=sorted(p for p,_ in cl)
        rot[2*n+c]=ports[::-1] if ports[0]%2==0 else ports
    return len(rot)-sum(map(len,rot.values()))//2+len(face_walks(rot))


def circle_geometry(n, clauses, expand=False):
    """Incidence complète sous forme de deux rails cycliques et de n barreaux.

    Chaque cellule du ruban a quatre côtés, même au raccord n-1 / 0.
    Les deux permutations de cap sont les seules marches non rectangulaires.
    """
    assert n>=5 and n%2==0
    used=set()
    pages=[[],[]]
    for cl in clauses:
        p=[v for v,_ in cl]
        assert len(p)==len(set(p))==3 and all(type(s) is bool for _,s in cl)
        assert min(p)>=0 and max(p)<n and used.isdisjoint(p)
        assert all(q%2==p[0]%2 for q in p)
        used.update(p)
        pages[p[0]%2].append(p)
    faces=n+sum(cap_faces(q) for q in pages)
    chi=(2*n+len(clauses))-(3*n+3*len(clauses))+faces
    if expand:
        assert full_rotation(n,clauses)==chi
    if chi==2:
        return None
    # Le prisme 3-connexe fixe l'ordre des quatre ports dans sa face.
    for page in pages:
        for i,first in enumerate(page):
            a=sorted(first)
            for second in page[i+1:]:
                sectors={sum(y<x for y in a)%3 for x in second}
                if len(sectors)>1:
                    # Mineur K5 : quatre ports alternés et le rail opposé.
                    from itertools import combinations
                    for x,y in combinations(a,2):
                        for w,z in combinations(sorted(second),2):
                            if (x<w<y)!=(x<z<y):
                                return a,sorted(second),sorted([x,y,w,z])
                    raise AssertionError("Alternance sans mineur")
    raise AssertionError(('Euler',chi))
