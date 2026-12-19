# CYC-0015 · Éprouver les deux mécanismes sur la même boule

Le contrôle de la direction à n=m=4 montre que le critère par collisions de A peut certifier le seuil de la projection là où la condition sur la masse des classes complètes de B et C est insuffisante. C’est un exemple fini sur une vraie boule de circuits, hors du calendrier de C-145.

À partir de l’histogramme h, des marginales H et de bₛ=binom(k,s), la divergence du χ² entre la loi initiale et sa comparaison masquée vaut X₁=K ∑ hₛᵤᵥ²/(A Hₛ wₛᵤᵥ)−1. On omet les couches Hₛ=0, nulles sous les deux lois. Celle de la marginale cubique par rapport à l’uniforme vaut X₂=K ∑ Hₛ²/(A² bₛ)−1. Dans chaque cas l’inégalité de Cauchy–Schwarz appliquée à la densité par rapport à la loi de comparaison donne TV≤√X/2. Il suffit que √X₁+√X₂≤1/2.

La commande suivante recalcule les quatre effectifs de la boule, les deux moments et le certificat rationnel. Le générateur accumule les tables des budgets précédents dans le budget courant, de sorte que chaque étage représente bien « au plus m portes ». C’est le sens du cumul décrit dans le [compte rendu expérimental](CYC-0015-experience.md).

```sh
PYTHONPATH=laboratoire/07_EXPERIMENTS python3 -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from classes_additives_profils import etages, profil
from masses_profils_mixtes import classe

for m, tables in etages(4, 4):
    if m == 4:
        h = Counter(classe(*profil(lambda x: (t >> x) & 1, 1)) for t in tables)
A = sum(h.values())
H = [sum(t for (s,u,v),t in h.items() if s == i) for i in (0,1)]
assert [h[c] for c in sorted(h)] == [5520,2840,2632,2632]
# À k=1 tous les b et w valent un.
X1 = 2*sum(Q(t*t,A*H[s]) for (s,u,v),t in h.items()) - 1
X2 = 2*sum(Q(t*t,A*A) for t in H) - 1
assert X1 < Q(13,50)**2 and X2 < Q(6,25)**2
assert Q(13,50) + Q(6,25) == Q(1,2)
print(A, H, X1, X2)
PY
```

Sortie attendue : `13624 [8360, 5264] 22445/355927 149769/2900209`. Le majorant par les moments est strictement inférieur à 1/4. La somme exacte des écarts est 361/1703 et la masse complète 380/1703. La méthode des moments ne donne encore aucun contrôle pour des longueurs arbitrairement grandes. [Table des classes et des distances](CYC-0015-classes.txt)
