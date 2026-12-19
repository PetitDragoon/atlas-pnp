# CYC-0049 · Contrôle mathématique de formalisation

Version examinée du [dépôt de démonstration](../../05_PROOFS/DRAFTS/CYC-0049.md), SHA-256 `d91c72b1f9526d5fdc74f9392c08ab04aee8aaebba76fa43d7e02c7ec1efc9cc`.

## Restriction du cône du vide

Fixons une réfutation et parcourons ses ancêtres du vide dans l’ordre topologique. Pour chaque clause K que l’affectation partielle `ρ` ne satisfait pas, l’invariant associe une clause déjà disponible incluse dans la restriction de K. Pour un axiome on prend sa restriction. Si le pivot est fixé, le parent où son littéral est faux est lui-même non satisfait et sa restriction est incluse dans celle de l’enfant. Si le pivot est libre, les deux parents sont non satisfaits. Dès que l’une des deux sous-clauses a perdu son littéral de pivot, elle est incluse dans la restriction de l’enfant. Sinon leur résolution exacte est incluse dans cette même restriction. Elle est sans tautologie puisque l’enfant l’est. Le vide appartient donc au DAG obtenu. La largeur y est bornée par la plus grande largeur des restrictions non satisfaites du cône initial.

Pour une partie donnée, choisir une obligation D de cette partie. Couper son arête et orienter l’une des deux solutions du chemin pour que seule D soit fausse. Toutes les gardes concurrentes disparaissent en prenant leurs trois variables `zᵢ = yᵢ = tᵢ = 1`, même si leurs axes restent libres. Hors de la partie, prendre les axes au repos et satisfaire les cellules ordinaires. Dans la garde de D, fixer uniquement `tᵢ = 0`. Restent les trente moitiés ordinaires, les deux premières clauses de la garde et la binaire `¬yᵢ ∨ d`. Cette formule est le bloc restreint G de CYC-0045. Ses 21 variables libres sont les quatre axes, quinze pivots ordinaires et les deux noms `zᵢ,yᵢ`.

J’ai recalculé la clôture de G en parcourant chaque littéral de chaque clause comme pivot et tous les parents portant son opposé. À chaque tour on ajoute les résolvantes exactes non tautologiques de taille au plus trois des clauses présentes au début du tour. Les effectifs sont 33, 162, 186, 186. Le point fixe contient une binaire et 185 ternaires. Par induction sur les lignes d’une preuve de largeur trois, il contient toutes ses conclusions possibles. Il exclut le vide.

Chaque partie oblige donc le cône initial à contenir une quaternaire à quatre variables libres pour sa restriction. Dans le quotient, les ensembles libres sont disjoints deux à deux. Dans le témoin à cœurs séparés avec pivot commun de la cellule `−+−+`, les deux moitiés des blocs au repos portent chacune un littéral d’axe vrai. Elles disparaissent en laissant le pivot commun libre. Deux ensembles libres s’intersectent alors sur ce seul pivot. Quatre variables distinctes ne peuvent appartenir à cette intersection. Les minorants respectifs sont g et 2k.

Dans une partie comportant plusieurs obligations, chacune impose son témoin par sa propre restriction. À l’optimum, les autres parties utilisent déjà g − 1 témoins dont les supports sont disjoints de cette partie. Son unique témoin doit donc être porté par l’intersection des ensembles libres de toutes ses obligations, soit les 19 noms du cœur.

Les témoins de retrait de la démonstration couvrent les deux côtés de chaque cellule et les quatre positions de garde. Les gardes concurrentes se satisfont indépendamment des axes et le pivot neutre reste compatible avec tous les blocs au repos. La connexité provient des cellules qui relient les deux paires d’axes, des gardes qui rejoignent les sélecteurs et du cycle connexe.

## Construction, identité des clauses et atteignabilité

Le tableau compte les résolutions à l’intérieur d’un cœur. Les trois lignes complètes de la face positive de c omettent la ligne a ∨ b.

| Étape | Résolutions |
|---|---:|
| Amorce puis trois raccourcissements de lignes et obtention de ¬c | 3 + 3 × 5 + 1 = 19 |
| Trois lignes complètes sur la face positive de c | 3 × 5 = 15 |
| Obtention de ¬a et ¬b | 2 |
| Cellule restante de la face positive, jusqu’à ¬d | 4 |
| Total pour les quatre unités | 40 |

L’amorce produit l’unique quaternaire du cœur. Ses descendants donnent ¬c, dont dépendent les trois lignes complètes. Chacune de celles-ci est parent de ¬a ou de ¬b. La dernière cellule utilise ces deux unités et ¬c pour donner ¬d. Chaque garde réutilise les quatre unités et ses trois variables pour obtenir sa binaire en sept résolutions, dont chacune alimente la suivante. Les deux tours empruntent les deux clauses opposées de chaque arête, une par tour, et donnent deux unités opposées en k − 1 résolutions chacun. La résolution finale fait atteindre toutes les gardes, tous les résultats de cœur et tous les axiomes.

Dans un cœur, les 40 sorties distinctes se vérifient sur le seul schéma fini à quatre axes. Le renommage signé et la permutation de a et b transportent ce contrôle. Chacune des six premières sorties de garde contient un nom propre à la garde. La septième est sa binaire sur les sélecteurs. Les 40 sorties de deux cœurs ne peuvent coïncider sur des noms disjoints. Dans le témoin au pivot commun, une collision intercœurs dans ces sorties exigerait l’unité sur ce pivot. Le seul pivot ordinaire réduit à une unité dans le schéma est celui de la cellule `+++−` de la ligne restante. La paire gauche du pivot commun possède un signe négatif, même après permutation des deux premiers axes. La collision est donc également exclue dans ce témoin.

Au cours d’un tour, après j arêtes pour 2 ≤ j < k, la nouvelle binaire a pour variables le sommet de départ et le sommet atteint. Les sommets atteints sont distincts. Pour j = k − 1, les extrémités portent aussi une arête initiale, mais la parité du chemin est opposée à celle de cette arête, donc la binaire est nouvelle. Cette vérification couvre le triangle. Pour 2 ≤ j < k − 1 les extrémités constituent une corde. Les deux tours complémentaires donnent des binaires distinctes entre eux et aboutissent à deux unités distinctes. Le total effectivement utilisé vaut ainsi 40g + 7 × 2k + 2(k − 1) + 1 = 40g + 16k − 1. Le minimum universel établi concerne les quaternaires distinctes dans le cône. La longueur optimale du DAG reste ouverte.

## Rejeu et portée

Le banc `essai49.py` reproduit `mesures.json` octet pour octet. Il contrôle 203 partitions au triangle et 60 présentations supplémentaires par recalcul des résolvantes et des ancêtres du vide. L’autotest du vérificateur de CYC-0045 reproduit aussi le point fixe de G. Ces contrôles finis complètent l’argument pour toute partition et tout k ≥ 3.

Contrôle de niveau 3 en langage mathématique. Aucun théorème Lean ni reçu de compilation n’est associé à ce cycle.
