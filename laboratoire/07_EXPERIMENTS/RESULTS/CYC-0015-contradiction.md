# CYC-0015 · Une sous-famille au budget exact à 64 variables

Le contradicteur construit des sous-familles de Eₘ qui conservent les deux symétries et l’ordre logarithmique des effectifs de **chaque** fibre, avec une somme de distances tendant vers 2. La direction en spécialise le calcul à c=1, β=1/4, n=64. Le calendrier donne m=959, k=31, d=7 et M=128. Parmi les 31 entrées hors de I et de {1,2}, deux champs de sept bits suffisent. Les graphes sont donc fixés par les permutations de I. Les H=Mᴹ=2⁸⁹⁶ graphes donnent des classes complètes au coût au plus 5M−6+k+3=668≤959. La famille conserve intégralement les T=2⁴⁴⁸ premières classes dans l’ordre lexicographique des tables d’images, puis conserve seulement le graphe de profil zéro dans chacune des H−T autres classes.

Ses effectifs sont H dans la fibre zéro et T dans chacune des K²−1 autres fibres, avec K=2³¹. La masse des classes complètes vaut λ=T K²/(H−T+T K²)<2⁻³⁸⁶. La loi résiduelle est un point et la somme des deux distances vaut 2(1−λ)(1−2⁻³¹)>2−2⁻³⁰−2⁻³⁸⁵. Ce sont des probabilités sous l’uniforme de la **sous-famille**. Aucune fréquence de la boule entière n’est mesurée par ce calcul. [Objection et limite](../../05_PROOFS/CRITICISM/CYC-0015.md)

```sh
python3 -B - <<'PY'
from fractions import Fraction as Q
from math import isqrt
n = 64
m = (1 << (n//4))//n - n - 1
k = (n-2)//2
d = ((m-k-3)//5).bit_length()-1
K, M = 1 << k, 1 << d
assert (m,k,d,M) == (959,31,7,128)
assert 2*d <= n-2-k and 5*M-6+k+3 == 668 <= m
H = M**M
T = isqrt(H)
A = H+(K*K-1)*T
lam = Q(T*K*K,A)
assert H == 1<<896 and T == 1<<448 and lam < Q(1,1<<386)
# Les seuls excédents sont la case (0,0) pour d₁ et la couche Y=0 pour d₂.
marge_zero = H+(K-1)*T
d1 = Q(K*H-marge_zero,K*A)
d2 = Q(K*marge_zero-A,K*A)
assert d1 == d2 == (1-lam)*(1-Q(1,K))
assert d1+d2 > 2-Q(1,1<<30)-Q(1,1<<385)
print("n=64, m=959, coût≤668, log₂ H=896, log₂ T=448, λ<2⁻³⁸⁶.")
PY
```
