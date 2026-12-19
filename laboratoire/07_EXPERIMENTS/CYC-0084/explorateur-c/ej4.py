# n=4 : |E_j| pour j<=4, le niveau 4 obtenu en flux depuis les etats du niveau 3
import itertools, ej
n=4
N,full,B=ej.base(n); Bs=frozenset(B)
states={frozenset()}; E=[set(Bs)]
for j in range(1,4):
    new=set()
    for st in states:
        w=list(Bs|st); cand=set()
        for a,b in itertools.combinations_with_replacement(w,2): cand|=ej.ops(a,b,full)
        for f in cand:
            if f not in Bs and f not in st: new.add(st|{f})
    states=new; cur=set(E[-1])
    for st in states: cur|=st
    E.append(cur)
cur=set(E[-1])
for st in states:
    w=list(Bs|st)
    for a,b in itertools.combinations_with_replacement(w,2): cur|=ej.ops(a,b,full)
E.append(cur)
print([len(e) for e in E])
import pickle; pickle.dump([sorted(e) for e in E],open('E4.pkl','wb'))
