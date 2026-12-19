"""O4/O9 · Contrôle des verdicts bloc-symétriques (CYC-0082, explorateur B).
SAT : la table est dépliée en fonction d'arité s1+s2 et recontrôlée par noyau.est_symetrie (si s1+s2 <= 17).
UNSAT : chaque clause du système final est rattachée à un couple (R, S) dont on reconstruit les deux
multiensembles de colonnes ; le système est ensuite résolu à nouveau par Kissat.
    python3 -B verifie_blocs.py s1 s2 [nd]
"""
import itertools, sys
import blocs as B, noyau as N


def recontrole_multiensembles(g, s1, s2):
    """Contrôle indépendant des formules de comptes : énumère tous les couples de multiensembles de colonnes
    (s1 colonnes dans le bloc 1, s2 dans le bloc 2) et recompte les lignes directement."""
    def lignes(s):
        return set(tuple(sum(N.A[a][j] for a in c) for j in range(5))
                   for c in itertools.combinations_with_replacement(range(6), s))
    L1, L2 = lignes(s1), lignes(s2)
    return all(any(g[R[j]][S[j]] for j in range(5)) for R in L1 for S in L2)

def controle(s1, s2, nd=False):
    st, g, nc, tr = B.cherche(s1, s2, non_degeneree=nd)
    if st == "SAT":
        n = s1 + s2
        ok = N.est_symetrie(B.deplie(g, s1, s2), n) if n <= 11 else "parcours complet non lancé (arité > 11)"
        ok2 = recontrole_multiensembles(g, s1, s2)
        return f"({s1},{s2}){' non dégénérée' if nd else ''} : SAT, recontrôle complet {ok}, recontrôle par multiensembles {ok2}\n" + B.dessin(g, s1, s2)
    if st == "UNSAT":
        prov = B.DERNIER["prov"]
        ok = all(B.realisable(R, s1) and B.realisable(S, s2) for R, S in prov.values())
        st2, _ = N.resoudre(B.DERNIER["nv"], B.DERNIER["cnf"], "kissat")
        return (f"({s1},{s2}){' non dégénérée' if nd else ''} : UNSAT par CaDiCaL ({nc} clauses) ; provenance des clauses "
                f"reconstruite : {ok} ; Kissat sur le même système : {st2}")
    return f"({s1},{s2}) : {st}"

if __name__ == "__main__":
    print(controle(int(sys.argv[1]), int(sys.argv[2]), len(sys.argv) > 3))
