# CYC-0087, explorateur B : forme explicite d'un Phi de degré 2 et test d'une formule close.
# Candidat (« Mycielski aux deux niveaux du bas ») : b = c(m,0) si c(m,0) != c_z, sinon c(m,1) ;
# Phi = +1 si b = c_z + 1, -1 si b = c_z - 1. On teste Phi(s) = -Phi(t) sur tous les couples compatibles.
import sys
from etats import analyse
def phi_bas(s, cz=0):
    b = s[0] if s[0] != cz else s[1]
    if b == cz: return 0
    return 1 if b == (cz+1) % 3 else -1
def phi_haut(s, cz=0):
    r = len(s)-1
    b = s[r]
    return 1 if b == (cz+1) % 3 else -1
for r in range(1, 9):
    S, adj, col, bip, nc = analyse(r)
    for nom, f in (("bas", phi_bas), ("haut", phi_haut)):
        ok = all(f(s) != 0 for s in S) and all(f(s) == -f(t) for s in S for t in adj[s])
        bad = sum(1 for s in S for t in adj[s] if f(s) != -f(t))
        print(f"r={r} Phi_{nom} : antisymétrique sur toutes les compatibilités = {ok} (couples en défaut : {bad})")
