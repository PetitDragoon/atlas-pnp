# CYC-0017 · Rejeu des objections sur la boule entière

**Une restriction peut préserver la taille minimale.** Une porte B₂ calcule z₁(1+x₁). Après z₁=1, la fonction 1+x₁ demande encore une porte si les seuls fils gratuits sont les entrées positives et les constantes. Le comptage par faces utilise le budget disponible m−s≥n−s≥2 et couvre cette sortie négative. La preuve ne s’appuie pas sur une baisse stricte de toute taille minimale.

**Chevauchement dans la fibre zéro.** Fixer la direction zᵢ hors du profil. Les fonctions ignorant x₁ forment une copie de Eₘ(n−1). Celles qui sont constantes sur zᵢ=0 forment deux copies de Eₘ₋₁(n−1). Dans l’intersection, supprimer x₁ ramène à la condition de face sur n−1 entrées. Pour m≥n, son cardinal est exactement 2|Eₘ₋₁(n−2)|. Toute l’union a Y=0, donnant un minorant sans double compte. La commande suivante reproduit les effectifs sur n=m=4 avec zᵢ=x₄.
 
```sh
PYTHONPATH=laboratoire/07_EXPERIMENTS python3 -B - <<'PY'
from poids_cubique_boule import boule, gradient
tables = boule(4,4)
muettes = {t for t in tables if all(((t >> x) ^ (t >> (x ^ 1))) & 1 == 0 for x in range(0,16,2))}
faces = {t for t in tables if (t & 255) in (0,255)}
assert len(muettes) == len(boule(3,4))
assert len(faces) == 2*len(boule(3,3))
assert len(muettes & faces) == 2*len(boule(2,3))
assert all(gradient(t,0,2) & 1 == 0 for t in muettes | faces)
print(len(muettes),len(faces),len(muettes & faces),len(muettes | faces))
PY
```

**Deux régimes du budget intérieur.** Si une fonction dépend de s variables, son cône binaire avec m portes implique s≤m+1, en comptant les arêtes d’un graphe connexe jusqu’à la sortie. Sous l’uniforme de la boule entière, le support essentiel a une loi invariante par permutation des n entrées. Si le poids cubique J est positif, x₁ et x₂ sont tous deux essentiels. On a donc Pr[J>0]≤E[s(s−1)]/[n(n−1)]≤m(m+1)/[n(n−1)]. Si m=o(n), alors Pr[J=0]→1 et X/(K−1)→1 par K Pr[Y=0]²−1≤X≤K−1. Dans C-169, m/n tend vers l’infini.

On peut contrôler cette borne sur des populations entières au moyen de leurs supports essentiels. Pour m=3, ceux-ci contiennent au plus quatre variables. L’ajout d’entrées muettes et leur restriction à zéro préservent la complexité autorisée dans les deux sens. Pour chaque support de taille s contenant les deux pivots, les autres variables peuvent être choisies de binom(n−2,s−2) façons. S’il manque un pivot, toutes ses fonctions ont J=0. La commande reconstruit les couches pour tout n≥4 à ce budget, et les compare à une énumération directe à n=5 et n=6.

```sh
PYTHONPATH=laboratoire/07_EXPERIMENTS python3 -B - <<'PY'
from collections import Counter
from math import comb
from poids_cubique_boule import boule, gradient

def essentiel(t,s):
    return all(any(((t >> x) ^ (t >> (x ^ (1 << i)))) & 1
                   for x in range(1 << s)) for i in range(s))

motifs = {0: Counter({0:2}), 1: Counter({0:2})}
for s in (2,3,4):
    motifs[s] = Counter(gradient(t,0,s-2).bit_count() for t in boule(s,3) if essentiel(t,s))
def histogramme(n):
    h = Counter()
    for s, c in motifs.items():
        deux = comb(n-2,s-2) if s >= 2 else 0
        h[0] += (comb(n,s)-deux)*sum(c.values())
        for j, v in c.items():
            h[j] += deux*v
    return h
for n in (5,6,52):
    h = histogramme(n)
    if n < 52:
        assert h == Counter(gradient(t,0,n-2).bit_count() for t in boule(n,3))
    assert (sum(h.values())-h[0])*n*(n-1) <= 12*sum(h.values())
    print(n, sum(h.values()), sorted(h.items()))
PY
```

À n=52, ce dernier essai emploie m=3. Le point du calendrier à 52 emploie m=104. Les résultats correspondants sont consignés séparément. [Preuve principale](../../05_PROOFS/DRAFTS/CYC-0017.md) · [Calendrier et vérifications à 52 et 53 variables](CYC-0017-experience.md)

Les deux blocs ont rendu respectivement les quatre effectifs 256, 464, 32 et 688, puis les histogrammes suivants.

| n, budget m=3 | Total | J=0 | J=1 | J=2 |
|---|---:|---:|---:|---:|
| 5 | 12 822 | 8 694 | 3 312 | 816 |
| 6 | 36 354 | 28 322 | 6 400 | 1 632 |
| 52 | 587 442 416 | 585 888 416 | 1 220 800 | 333 200 |

**Énergie et rang.** Pour n=52 et m=104, le contradicteur propose le tirage uniforme des F_w=x₁x₂(w·z) avec w parcourant les 50 bits. Les fonctions sont distinctes et coûtent au plus 51 portes. Leur vecteur complet à toute origine est w, donc chaque loi par origine est ponctuelle. Pourtant la loi mélangée est uniforme, de sorte que X=0 tandis que chaque énergie vaut 2²⁵−1 et que le rang quadratique de h est nul. Cette construction éprouve les deux réciproques sur une sous-famille du calendrier. Sur la boule entière à n=m=4, l’expérience principale montre déjà l’échec de la réciproque de la borne d’énergie.
