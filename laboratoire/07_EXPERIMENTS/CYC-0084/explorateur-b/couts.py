"""CYC-0084, explorateur B : coût exact de toutes les fonctions à n entrées.

Modèle de CYC-0011 : DAG de portes de la base B2 (16 fonctions binaires),
constantes 0 et 1 gratuites, sortie possible sur un fil, partage libre.
C(F) = plus petit nombre de portes ; E_j = {F : C(F) <= j}.

Méthode exacte.
* Fonctions normales (F(0)=0) : la négation d'une porte s'absorbe dans B2
  (dans les portes qui la lisent, et à la sortie si la sortie est une porte).
  Une porte entre deux fils normaux distincts u, v donne, après
  normalisation, l'une de cinq fonctions : u&v, u&~v, ~u&v, u|v, u^v.
  Une porte à une seule entrée (ou avec une constante) ne donne qu'un fil
  existant, sa négation, ou une constante : inutile à l'intérieur.
* États = ensembles de fonctions normales calculées par les portes.
  Parcours en largeur par nombre de portes ; réduction par le groupe
  G = {x -> pi(x) xor a} (permutations et négations d'entrées), qui préserve
  le coût. Les fonctions trouvées sont ensuite fermées sous G.
* Retour aux fonctions quelconques : C(F) = C(norm F) sauf F = 1 (coût 0)
  et F = non x_i (coût 1).
* Pour le dernier niveau (n = 4), les fonctions restantes sont certifiées
  par une recherche de circuits explicites (voir certifier_reste).

Bibliothèque standard seulement.
"""
import itertools
import sys
import time
import json
import array


def tables_entrees(n):
    N = 1 << n
    xs = []
    for i in range(n):
        t = 0
        for x in range(N):
            if (x >> i) & 1:
                t |= 1 << x
        xs.append(t)
    return xs


def groupe(n):
    """Liste des permutations des 2^n adresses induites par x -> pi(x)^a."""
    N = 1 << n
    G = []
    for pi in itertools.permutations(range(n)):
        for a in range(N):
            perm = []
            for x in range(N):
                y = 0
                for i in range(n):
                    if (x >> i) & 1:
                        y |= 1 << pi[i]
                perm.append(y ^ a)
            G.append(perm)
    return G


class Moteur:
    def __init__(self, n):
        self.n = n
        self.N = 1 << n
        self.FULL = (1 << self.N) - 1
        self.X = tables_entrees(n)
        self.G = groupe(n)
        # tables d'action par octets
        N = self.N
        nb = (N + 7) // 8
        self.nb = nb
        self.act = []
        for perm in self.G:
            tabs = []
            for b in range(nb):
                lut = []
                for v in range(256):
                    r = 0
                    for k in range(8):
                        x = 8 * b + k
                        if x < N and (v >> k) & 1:
                            r |= 1 << perm[x]
                    lut.append(r)
                tabs.append(lut)
            self.act.append(tabs)
        self._cmin = {}

    def norm(self, f):
        return f ^ self.FULL if f & 1 else f

    def agir(self, s, f):
        tabs = self.act[s]
        r = 0
        b = 0
        while f:
            r |= tabs[b][f & 255]
            f >>= 8
            b += 1
        return self.norm(r)

    def cmin(self, f):
        """(plus petite image de f sous G, liste des s qui l'atteignent)."""
        c = self._cmin.get(f)
        if c is None:
            best = None
            arg = []
            for s in range(len(self.G)):
                g = self.agir(s, f)
                if best is None or g < best:
                    best, arg = g, [s]
                elif g == best:
                    arg.append(s)
            c = (best, arg)
            self._cmin[f] = c
        return c

    def canon(self, etat):
        """Forme canonique exacte d'un ensemble de fonctions normales sous G."""
        mins = [self.cmin(f) for f in etat]
        m0 = min(c[0] for c in mins)
        cands = set()
        for c in mins:
            if c[0] == m0:
                cands.update(c[1])
        best = None
        for s in cands:
            t = tuple(sorted(self.agir(s, f) for f in etat))
            if best is None or t < best:
                best = t
        return best

    def orbite(self, f):
        return {self.agir(s, f) for s in range(len(self.G))}

    def ops(self, u, v):
        F = self.FULL
        return (u & v, u & (v ^ F), (u ^ F) & v, u | v, u ^ v)


def couts_exacts(n, niveau_max_etats, journal=print):
    """Renvoie dict fonction normale -> coût exact (<= niveau_max_etats+1),
    et la liste des représentants d'états du dernier niveau stocké."""
    M = Moteur(n)
    cout = {0: 0}
    for x in M.X:
        cout[x] = 0
    niveau = {(): None}
    trouves = {0: set([0] + M.X)}
    for l in range(niveau_max_etats + 1):
        t0 = time.time()
        suivant = {}
        nouveaux = set()
        stocker = l < niveau_max_etats
        for etat in niveau:
            fils = list(M.X) + list(etat)
            present = set(fils)
            present.add(0)
            for i in range(len(fils)):
                u = fils[i]
                for j in range(i + 1, len(fils)):
                    v = fils[j]
                    for g in M.ops(u, v):
                        if g in present:
                            continue
                        nouveaux.add(g)
                        if stocker:
                            c = M.canon(etat + (g,))
                            suivant[c] = None
        # fermeture sous G
        ferm = set()
        for g in nouveaux:
            if g not in cout and g not in ferm:
                ferm |= M.orbite(g)
        nb = 0
        for g in ferm:
            if g not in cout:
                cout[g] = l + 1
                nb += 1
        journal(f"  n={n} niveau {l+1}: etats lus {len(niveau)}, "
                f"nouvelles normales de cout {l+1}: {nb}, "
                f"etats suivants {len(suivant)}, {time.time()-t0:.1f}s")
        if stocker:
            niveau = suivant
        if len(cout) == (1 << (M.N - 1)):
            break
    return M, cout, niveau


def certifier_reste(M, cout, reps_niveau, c_cible, journal=print):
    """Pour les normales sans coût, cherche des circuits de c_cible portes :
    deux portes ajoutées à un état de c_cible-2 portes (reps_niveau), la
    dernière lisant la nouvelle. R est fermé sous G, donc trouver un membre
    par orbite suffit (on ferme ensuite)."""
    R = set(f for f in range(0, 1 << M.N, 2) if f not in cout)
    journal(f"  fonctions normales restantes : {len(R)}")
    if not R:
        return {}
    certifs = {}
    t0 = time.time()
    k = 0
    for etat in reps_niveau:
        k += 1
        fils = list(M.X) + list(etat)
        present = set(fils) | {0}
        L = len(fils)
        for i in range(L):
            u = fils[i]
            for j in range(i + 1, L):
                v = fils[j]
                for oi, g in enumerate(M.ops(u, v)):
                    if g in present:
                        continue
                    for w in fils:
                        for oj, f in enumerate(M.ops(g, w)):
                            if f in R and f not in certifs:
                                certifs[f] = (etat, (u, v, oi), (w, oj))
                                orb = M.orbite(f)
                                for h in orb:
                                    if h in R and h not in certifs:
                                        certifs[h] = ('orbite', f)
                if len(certifs) == len(R):
                    journal(f"  tout certifie apres {k} etats, {time.time()-t0:.1f}s")
                    return certifs
    journal(f"  certifies {len(certifs)} / {len(R)}")
    return certifs


def tous_les_couts(n, journal=print):
    """Tableau C[F] pour les 2^N fonctions."""
    N = 1 << n
    FULL = (1 << N) - 1
    if n <= 3:
        M, cout, _ = couts_exacts(n, 10, journal)
    else:
        # n = 4 : états stockés jusqu'à 5 portes (coûts exacts <= 6),
        # puis certification des restantes par 7 portes.
        M, cout, reps5 = couts_exacts(n, 5, journal)
        certs = certifier_reste(M, cout, reps5, 7, journal)
        R = [f for f in range(0, 1 << N, 2) if f not in cout]
        manquants = [f for f in R if f not in certs]
        if manquants:
            raise SystemExit(f"{len(manquants)} fonctions non certifiees a 7 portes")
        for f in R:
            cout[f] = 7
    assert len(cout) == 1 << (N - 1), (len(cout), 1 << (N - 1))
    C = array.array('b', [0]) * (1 << N)
    for f in range(1 << N):
        g = f ^ FULL if f & 1 else f
        C[f] = cout[g]
    # exceptions : F = 1 coûte 0 ; F = non x_i coûte 1
    C[FULL] = 0
    for x in M.X:
        C[x ^ FULL] = 1
    return C


if __name__ == '__main__':
    n = int(sys.argv[1])
    C = tous_les_couts(n)
    out = sys.argv[2] if len(sys.argv) > 2 else f"couts_n{n}.bin"
    with open(out, 'wb') as fh:
        C.tofile(fh)
    hist = {}
    for c in C:
        hist[c] = hist.get(c, 0) + 1
    print(n, sorted(hist.items()))
