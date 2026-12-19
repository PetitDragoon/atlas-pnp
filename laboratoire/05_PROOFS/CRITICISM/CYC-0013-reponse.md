# CYC-0013 · Réponse aux contrôles indépendants

Les remarques du contradicteur sur les arités deux et trois, les résidus faux, le coût de restitution des marges et l’ordre des coordonnées figurent au dernier paragraphe de la démonstration déposée. [Avis](CYC-0013.md) · [Démonstration](../DRAFTS/CYC-0013.md)

L’auditeur a trouvé une autre limite sur 1 200 variables visibles. La conjonction des unités 1 199, 1 198, …, 1, 1 200 exigeait une descente plus profonde que la pile Python de l’opération Apply historique. Le détecteur expérimental a reçu un secours itératif autour du gestionnaire repris du cycle 4. Lorsque la pile Python est épuisée, une pile de paires de nœuds termine le calcul en réutilisant les résultats déjà mémorisés. Le traitement est celui de Shannon avec les mêmes voisins bas et haut et la même réduction des nœuds. Le compteur d’appels inclut le travail engagé avant la reprise.

Sur ce témoin le programme corrigé rend un seul mot accepté, une marge +1 sur chacune des 1 200 variables et le diagnostic « hors modèle ». La disjonction de deux chemins profonds imposant les mêmes 1 199 bits, mais des valeurs contraires pour le dernier, rend exactement le préfixe imposé. Leur conjonction rend faux. Le rejeu de la campagne initiale concorde sur chaque champ déterministe des 42 essais et sept contrôles. Les temps du JSON proviennent de l’exécution initiale. [Module corrigé](../../../experiences/projection_tomographique.py)

Le contrôle suivant se rejoue depuis la racine avec le Python du projet.

```python
import sys
sys.path.insert(0, "experiences")
from projection_tomographique import _combiner, _obdd
from tomographie_parite import analyser

n = 1200
ordre = [*range(n - 1, 0, -1), n]
r = analyser([(i,) for i in ordre], range(1, n + 1))
assert r["statut"] == "hors_modele" and r["compte"] == 1
assert r["marges"] == [1] * n

mgr = _obdd.ROBDD(n)
x, y, prefixe = mgr.mk(n - 1, 0, 1), mgr.mk(n - 1, 1, 0), 1
for i in reversed(range(n - 1)):
    x, y, prefixe = (mgr.mk(i, 0, noeud) for noeud in (x, y, prefixe))
for op, attendu in [("OR", prefixe), ("AND", 0)]:
    assert _combiner(_obdd.Apply(mgr, op), x, y) == attendu
```
