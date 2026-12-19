# CYC-0065 · Aucune dominance des feuilles sur une même entrée NON

Pour chaque entier M≥3, deux familles de formules binaires donnent des comparaisons opposées avec la même règle déterministe. En visite exhaustive sur NON, le recouvrement rejette quatre feuilles dans les deux familles. La partition en rejette trois dans la première et cinq dans la seconde.

## Conventions et rejeu

La racine est la formule indiquée, normalisée en antichaîne. Toutes les variables privées sont distinctes et fraîches. Le banc choisit la largeur minimale puis le cœur de taille maximale. Les égalités sont départagées par indices croissants, le littéral positif précédant le négatif pour le même indice. Il ne propage aucune unité. La notation A désigne le fils qui exige le cœur, B le fils qui exige tous les pétales. Seule la partition ajoute dans B les unités complémentaires du cœur. Le parcours visite A avant B et appelle son test de décision à chaque feuille.

À chaque racine, ajouter les quatre clauses (±p∨±q), une pour chaque paire de signes, sur deux variables privées. Chaque littéral du noyau a degré deux, donc reste sous le seuil. Chaque feuille garde les quatre clauses. Le vérificateur teste effectivement les quatre restrictions à p,q dans chaque feuille et trouve pour chacune la clause qu’elle falsifie. Cela certifie NON pour toute extension à toutes les variables déclarées.

Depuis la racine du projet, exécuter `python3 -B laboratoire/07_EXPERIMENTS/CYC-0065/dominance.py`. Le programme génère les instances, emploie les routines de choix et de normalisation du banc A, vérifie les pivots et chemins attendus puis imprime les rejets. [Programme](dominance.py) · [Banc A](recouvrement.py)

## Première famille · Les deux étoiles opposées

Prendre h=1 et les 2M clauses h∨uᵢ et ¬h∨vᵢ pour 1≤i≤M. Numéroter les uᵢ, puis les vᵢ, puis p,q dans cet ordre à partir de 2. La formule complète compte 2M+3 variables et 2M+4 clauses.

Les deux signes de h ont degré M. Le départage choisit h. En A, les clauses en ¬h persistent, car l’unité h n’est pas propagée. Le choix de ¬h donne deux feuilles dans les deux variantes. En B du recouvrement, les unités uᵢ laissent de nouveau toutes les clauses en ¬h, donc deux feuilles. En B de la partition, la garde ¬h subsume ces M clauses et termine le découpage. Tous les pivots restants hors du noyau ont alors degré sous le seuil.

## Seconde famille · Le cœur central perd une occurrence

Fixer h=1, c=2, b=3, d=4. La racine contient M clauses h∨uᵢ et les trois clauses b∨c, c∨d, c∨¬h. Ajouter M−3 clauses privées c∨wᵢ, M−1 clauses b∨sᵢ et M−1 clauses d∨tᵢ. Numéroter les uᵢ, wᵢ, sᵢ, tᵢ puis p,q à partir de 5. La formule complète compte 4M+1 variables et 4M+2 clauses.

Les quatre cœurs h,c,b,d sont éligibles à la racine. L’ordre choisit h. En A, c a encore degré M et passe avant b et d. En choisissant c, soit le fils A supprime les clauses choisies et laisse b,d de degré M−1, soit le fils B insère b et d, qui subsument leurs clauses privées. Les deux fils sont terminaux. En B du recouvrement à la racine, c garde également son degré M. Ce calcul donne encore deux feuilles.

En B de la partition à la racine, la garde ¬h subsume c∨¬h. Le degré de c descend à M−1. Le départage entre b et d choisit b. En BA, le retrait des clauses en b laisse d à degré M. Il faut encore une bifurcation, dont les deux fils sont terminaux. En BB, le pétale c devient une unité et subsume c∨d. Dès lors d a degré M−1 et BB est une feuille. Le sous-arbre B de la partition possède ainsi trois feuilles.

## Relevé vérifié

Les mêmes lignes sont obtenues aux quatre seuils M=3, 4, 16, 512. Le nombre de restrictions est celui des tests de présence d’une clause falsifiée effectués aux feuilles.

| Famille | Variante | Nœuds visités | Feuilles réellement rejetées | Restrictions vérifiées |
|---|---|---:|---|---:|
| Étoiles opposées | Recouvrement | 7 | AA, AB, BA, BB | 16 |
| Étoiles opposées | Partition | 5 | AA, AB, B | 12 |
| Étoile centrale | Recouvrement | 7 | AA, AB, BA, BB | 16 |
| Étoile centrale | Partition | 9 | AA, AB, BAA, BAB, BB | 20 |

Pour σ=1 et k=3, le manuscrit utilise Γ=16, C=4(1+3M) et le test 16⌈log₂(4CM)⌉≤M sur les puissances de deux à partir de 16. Pour M=16,32,64,128,256,512, le plafond du logarithme vaut respectivement 14,16,18,20,22,24. Le premier succès donne **M=512**, où 384≤512. Le programme recalcule ce seuil en arithmétique entière. [Annexe de sparsification, version 3344da5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex)

Les résultats portent sur le nombre de feuilles et de nœuds du parcours défini ci-dessus. Le noyau fournit un certificat de rejet contrôlé, dont le coût expérimental diffère de celui des solveurs du manuscrit. Les deux contre-exemples tranchent toute prétention de dominance point par point entre ces deux constructions pour le départage indiqué. La borne uniforme obtenue par le décompte des insertions reste la même.
