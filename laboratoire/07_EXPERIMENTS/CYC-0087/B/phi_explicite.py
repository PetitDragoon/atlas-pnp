# CYC-0087, explorateur B : un Phi = +-1 de degré 2 explicite, composante par composante.
import itertools, sys
from fractions import Fraction
from etats import analyse
from degre_Y import monomes, evalue
from degre_Phi import rang_et_base_noyau
for r in range(1, int(sys.argv[1])+1):
    S, adj, col, bip, nc = analyse(r)
    comp = {}; cid = 0
    for s0 in S:
        if s0 in comp: continue
        st = [s0]; comp[s0] = cid
        while st:
            s = st.pop()
            for t in adj[s]:
                if t not in comp: comp[t] = cid; st.append(t)
        cid += 1
    sign = {s: (1 if col[s] == 0 else -1) for s in S}
    M = monomes(r, 2)
    trouve = False
    for signs in itertools.product([1, -1], repeat=cid):
        if signs[0] != 1: continue
        target = [signs[comp[s]]*sign[s] for s in S]
        vecs = [[Fraction(evalue(m, s)) for m in M]+[Fraction(target[i])] for i, s in enumerate(S)]
        rows, piv = rang_et_base_noyau(vecs, len(M)+1)
        if len(M) in piv: continue
        x = [Fraction(0)]*len(M)
        for row, c in zip(rows, piv): x[c] = row[-1]
        print(f"r={r} ({cid} composantes) signes {signs} : Phi = " + " + ".join(f"{x[j]}*{m}" for j, m in enumerate(M) if x[j]))
        print("   sommets de la colonne utilisés :", sorted({i for j, m in enumerate(M) if x[j] for i, a in m}))
        trouve = True
        break
    if not trouve: print(f"r={r} : aucun Phi = +-1 de degré 2")
