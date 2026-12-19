# CYC-0086 · rédacteur · v2 (réponse à la critique) : c_k = P(δ ≠ 0) sous le tirage de référence restreint à la tranche (objection 1)
# et queues binomiales exactes du théorème 18 et du corollaire 20 renforcé (objection 3). Importe experience.py (même dossier).
import sys, math
from fractions import Fraction
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import experience as X
X.log = lambda *a: None
for n, K in ((3, 3), (4, 4), (5, 5)):
    E, lignes = X.traiter(n, K)
    NT = E.cube.N
    for k in range(2, min(K, n - 1) + 1):
        reps = lignes[k]
        tr = [x for x in reps if x['ess'] == k + 1]
        hors = [x for x in reps if x['ess'] != k + 1]
        def P0(L):
            W = sum(x['taille'] for x in L)
            if not W: return None
            num = sum(Fraction(x['taille'] * x['acc'].Pnz, X.LCMD * x['acc'].s * NT) for x in L)
            return num / W
        def Pout(L):
            num = sum(Fraction(x['taille'] * x['acc'].Pout, x['acc'].s) for x in L)
            den = sum(Fraction(x['taille'] * X.LCMD * x['acc'].outET, x['acc'].s) for x in L)
            return num / den if den else None
        def zyz(L):
            num = sum(Fraction(x['taille'] * x['acc'].zeroYZ, x['acc'].s) for x in L)
            den = sum(Fraction(x['taille'] * x['acc'].outET, x['acc'].s) for x in L)
            return num / den if den else None
        c = P0(tr); tot = P0(reps)
        q = Fraction(sum(x['taille'] for x in hors), sum(x['taille'] for x in reps))
        print(f'n={n} k={k}: c_k(tranche)={c} ~ {float(c):.6f} ; P0 total={float(tot):.6f} ; q={float(q):.4f} ; |P0-c|={float(abs(tot-c)):.4f} ; Ps tranche={float(Pout(tr)):.6f} ; P(piY=piZ=0|sortie ET, tranche)={float(zyz(tr)):.6f}')
# queues
def tail(t, eps):
    return sum(Fraction(math.comb(t, c), 2 ** t) for c in range(t + 1) if abs(Fraction(c, t) - Fraction(1, 2)) >= eps)
for n in range(5, 13):
    t = math.comb(n, 3)
    for eps in (Fraction(1, 4), Fraction(1, 10)):
        bt = tail(t, eps)
        print(f'n={n} t={t} eps={eps}: queue exacte={float(bt):.3e} ; 2e^(-2e2t)={2*math.exp(-2*float(eps)**2*t):.3e} ; 2^n*queue={float(2**n*bt):.3e} ; 2^(n+1)e^..={2**(n+1)*math.exp(-2*float(eps)**2*t):.3e}')
