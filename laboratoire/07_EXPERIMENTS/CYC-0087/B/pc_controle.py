# CYC-0087, explorateur B : contrôle négatif du programme pc_degre.py (graphes 3-coloriables).
import ns_orbites, pc_degre
orig = ns_orbites.graphe
for (k, r) in ((2, 1), (3, 2)):
    N, E, adj, rot, ref = orig(k, r)
    for e in sorted(E, key=lambda e: sorted(e))[:2]:
        E2 = E - {e}
        pc_degre.graphe = lambda k_, r_: (N, E2, adj, rot, ref)
        print(f"G_{{{k},{r}}} moins {sorted(e)} (3-coloriable) : réfutation PC de degré 3 ?", pc_degre.pc(k, r, 1000003, 3))
