# CYC-0019 · Autarcies avant projection de parité

Les entrées du moteur sont les clauses brutes d’un nœud de l’arbre CYC-0006 et la liste complète de ses noms partagés avec l’extérieur. Le domaine d’une affectation proposée doit être privé au bord fourni. Les noms du générateur servent aux contrôles indépendants après la recherche. [Règle figée](../../01_PROBLEM/cycle-0019/regle.md) · [Réduction et 2-SAT](reduction.py) · [Entrée sur un nœud](pipeline19.py)

## Témoin de 117 clauses et contrôles de 74 et 75 clauses

| DIMACS | Résultat au bloc | Résultat à la racine |
|---|---|---|
| 74, chaîne initiale | Deux branches, aucune autarcie privée | SAT |
| 75, ajout (7, −8) | Deux branches, aucune autarcie privée | SAT |
| 75, ajout (7, −10) | Refus dans les deux modes, aucune autarcie privée | Refus dans les deux modes |
| 117, bloc de 39 clauses | 11 à zéro et 12 à un effacent 20 clauses, deux branches | SAT dans les deux modes |

Dans chaque cas, le même oracle examine les seize mots des ports 1, 2, 3 et 4. Douze sont admis, et un modèle existe à chaque racine. Le DIMACS à 117 clauses est relu dans son fichier d’origine. La règle essaie des noms privés sans le corrigé. Dans l’essai séparé sur la binaire croisée, retirer la clause 75 de la liste d’implications laisse le chemin 10 → 5 → 7, certifié par les clauses 13 et 7. La compilation après son retrait retrouve les deux branches au bloc et SAT à la racine. [Banc](temoins.py) · [Tous les témoins et les verdicts](temoins.json)

## Même taille, verdict différent

Les 14 présentations comprennent huit anneaux uniformes et six anneaux dispersés. L’oracle DPLL examine tous les mots sur chaque bloc brut, puis sur le bloc de portes, soit 480 mots dans chaque série, avec 360 admis. Il vérifie aussi chacune des 14 racines. Les 974 appels sont extérieurs à la reconnaissance chronométrable. Deux modèles globaux explicites sont en outre vérifiés par présentation. À trois données et trois auxiliaires, l’énumération indépendante des 19 682 affectations partielles privées non vides retrouve exactement les deux affectations constantes des trois auxiliaires. [Mesures et inventaire](anneaux.json)

À n=3 et r=11, la comparaison porte sur deux DIMACS de 39 variables et 360 clauses, chacun avec 129 clauses au bloc. Dans la présentation canonique, ce bloc est le nœud 639 et la racine le nœud 718. Dans les deux cas, l’autarcie doit couvrir les onze auxiliaires. Si chaque couche reprend le même cycle, la recherche par paires de littéraux répétées découvre le domaine, retire 110 clauses et rend deux branches. Si les arcs sont dispersés entre couches, elle refuse au bloc et à la racine. Le mode limité à deux privés refuse dans les deux cas. Dans les 14 présentations, chaque mode reproduit ce comportement de sa famille, y compris après renommage. Le modèle global est vérifié même en cas de refus. [Témoin dispersé](anneau-disperse.cnf) · [Générateur, vérification du bord et verdicts](anneaux.py)

## Contrôles complémentaires

Le vérificateur 2-SAT est confronté aux 256 conjonctions possibles des deux unités signées par variable et des quatre clauses binaires à deux noms. Une chaîne de 2 000 variables exerce la pile explicite. Les deux modes de la règle sont comparés à une recherche exhaustive tour par tour et sur les fibres du bord pour 300 petites formules aléatoires. Les tests ciblés distinguent deux troisièmes noms différents de deux signes d’un même nom, et couvrent notamment la clause vide et les certificats en concurrence. [Contrôles autonomes](controles_reduction.py)

Le contrôle par littéral, distinct de la règle gelée, récupère les anneaux dispersés en testant toutes les incidences d’un domaine proposé par une seule couche. Un nouveau témoin sur une grille périodique de 25 positions fait échouer ce contrôle tout en fournissant un certificat court à vérifier une fois ses 25 noms connus. [Preuve, 10 présentations positives et 6 adverses](par_litteral.md)

Depuis la racine du projet, chaque commande exécute ses assertions. Les quatre dernières impriment leurs mesures.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0019/controles_reduction.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0019/temoins.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0019/anneaux.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0019/liens_litteral.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0019/tore.py
```
