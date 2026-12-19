"""Deux compteurs indépendants du générateur, à partir de (n, clauses) seulement."""
from collections import defaultdict
from functools import lru_cache
from heapq import heappush, heappop
from itertools import product
from math import gcd
from random import Random

PAIRS=list(product((0,1),repeat=2))
UNIT=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
STEP=tuple(tuple(int(b==c and len({a,b,d})>1) for c,d in PAIRS) for a,b in PAIRS)


@lru_cache(maxsize=256)
def power(k,mod=0):
    if k<2:
        return (UNIT,STEP)[k]
    def mul(a,b):
        return tuple(tuple((v%mod if mod else v) for col in zip(*b)
                           for v in [sum(x*y for x,y in zip(row,col))]) for row in a)
    half=power(k//2,mod)
    square=mul(half,half)
    return mul(square,STEP) if k%2 else square


def events(n,clauses):
    line=sorted((p,c,sign) for c,cl in enumerate(clauses) for p,sign in cl)
    return [(c,sign,(line[(k+1)%len(line)][0]-p)%n)
            for k,(p,c,sign) in enumerate(line)]


def exact_count(n,clauses):
    """Trace avec masque des clauses déjà satisfaites sur le préfixe du mot."""
    if not clauses:
        return sum(power(n)[i][i] for i in range(4))
    line=events(n,clauses)
    last={c:k for k,(c,_,_) in enumerate(line)}
    total=0
    for root in range(4):
        states={0:[int(i==root) for i in range(4)]}
        for k,(c,sign,gap) in enumerate(line):
            flag=1<<c
            transition=power(gap)
            following={}
            for mask,vec in states.items():
                for i,val in enumerate(vec):
                    if not val:
                        continue
                    m=mask|flag if PAIRS[i][0]==sign else mask
                    if k==last[c]:
                        if not (m&flag):
                            continue
                        m &= ~flag
                    out=following.setdefault(m,[0]*4)
                    for j,w in enumerate(transition[i]):
                        out[j]+=val*w
            states=following
        total+=states.get(0,[0]*4)[root]
    return total


def annihilator(s,mod=0):
    coeff=[-1,1]
    old,trace=2,18
    for _ in range(s):
        after=[0]*(len(coeff)+2)
        for j,w in enumerate(coeff):
            after[j]+=w
            after[j+1]-=trace*w
            after[j+2]+=w
        coeff=[x%mod for x in after] if mod else after
        old,trace=trace,18*trace-old
        if mod:
            trace%=mod
    return coeff


def period_for_bound(bound):
    for k in range(1,100):
        matrix=power(6*k)
        modulus=gcd(*(matrix[i][j]-UNIT[i][j] for i in range(4) for j in range(4)))
        if modulus>bound:
            assert modulus<2**31 and power(6*k,modulus)==UNIT
            return 6*k, modulus
    raise ValueError('Borne trop grande pour ce banc de calcul.')


def interpolation_bound(first,second):
    """Relit le groupe contracté dans deux oracles, sans noms de variables sources."""
    n,c1=first
    nn,c2=second
    s=(nn-n)//6
    groups=n-6*s
    assert groups%4==0 and len(c1)==len(c2)
    blocks=groups//4
    fixed=set()
    reduced=set()
    slopes=[]
    for u,w in zip(c1,c2):
        terms=set()
        pattern=[]
        for (p,sign),(pp,ss) in zip(u,w):
            a,b=(p-1)%n,(pp-1)%nn
            j,rem=divmod(b-a,6)
            g=a-6*j
            assert not rem and sign==ss and 0<=g<groups and 0<=j<=s
            pattern.append((g,j,sign))
            terms.add((g,sign))
        slopes.append(pattern)
        if len(terms)==1:
            fixed.update(terms)
        reduced.add(frozenset(terms))
    for x in range(blocks):
        assert (4*x,False) in fixed and (4*x+3,True) in fixed
    # Dans chaque bloc les fenêtres imposent (0,x,non x,1).
    binary=set()
    for cl in reduced:
        if all(g%4 in (1,2) for g,_ in cl):
            row=frozenset((g//4,sign^(g%4==2)) for g,sign in cl)
            if len(row)==2:
                binary.add(row)
    parent=list(range(blocks))
    def root(i):
        while i!=parent[i]:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i
    for cl in binary:
        (i,a),(j,b)=cl
        if a!=b and frozenset(((i,not a),(j,not b))) in binary:
            parent[root(i)]=root(j)
    free=len({root(i) for i in range(blocks)})
    return s, groups, slopes, free


def elimination_plan(line, seed=65):
    """Ordre glouton. Seul le coût de l'expérience dépend de l'ordre."""
    N=len(line)
    scopes={i:{i,(i+1)%N,N+c} for i,(c,_,_) in enumerate(line)}
    inc=defaultdict(set)
    for i,scope in scopes.items():
        for x in scope:
            inc[x].add(i)
    heap=[]
    rand=Random(seed)
    def add(x):
        old=tuple(sorted(inc[x]))
        union=set().union(*(scopes[i] for i in old))
        cost=sum(2 if v<N else 1 for v in union)
        heappush(heap,(cost+rand.random()*1.8,x,old))
    for x in inc:
        add(x)
    plan=[]
    while heap:
        _,x,old=heappop(heap)
        if tuple(sorted(inc[x]))!=old:
            continue
        union=set().union(*(scopes[i] for i in old))
        indices=sorted(union)
        layouts=[]
        for i in old:
            scope=scopes.pop(i)
            layouts.append(tuple((4 if v<N else 2) if v in scope else 1 for v in indices))
            for v in scope:
                inc[v].remove(i)
        union.remove(x)
        new=N+len(plan)
        scopes[new]=union
        for v in union:
            inc[v].add(new)
        for v in union:
            add(v)
        plan.append((old,layouts,indices.index(x)))
    return plan


def tensor_count(line,plan,mod=0):
    """Somme sur les paires des fenêtres et inclusion-exclusion sur les clauses."""
    import numpy as np
    dtype=np.uint64 if mod else object
    N=len(line)
    factors={}
    seen=set()
    for k,(c,sign,gap) in enumerate(line):
        a=np.asarray(power(gap,mod),dtype=dtype)
        forbidden=a.copy()
        forbidden[[i for i,pair in enumerate(PAIRS) if pair[0]==sign]]=0
        if c not in seen:
            forbidden=(mod-forbidden)%mod if mod else -forbidden
        seen.add(c)
        tensor=np.stack([a,forbidden],axis=2)
        factors[k]=tensor if k!=N-1 else tensor.transpose(1,0,2)
    for j,(old,layouts,axis) in enumerate(plan):
        arr=factors.pop(old[0]).reshape(layouts[0])
        for idx,layout in zip(old[1:],layouts[1:]):
            arr=arr*factors.pop(idx).reshape(layout)
            if mod:
                arr=arr%mod
        result=arr.sum(axis=axis,dtype=dtype)
        factors[N+j]=result%mod if mod else result
    assert len(factors)==1
    return int(next(iter(factors.values())))
