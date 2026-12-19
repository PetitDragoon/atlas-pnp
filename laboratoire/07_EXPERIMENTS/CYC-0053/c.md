# Exploration C · Coût du premier pas depuis P

## Objectif et données

Déterminer le moindre plafond sur la longueur des cycles qui permet de joindre P à Q, y compris avec des détours. Les seules données initiales de cette exploration sont [l’énoncé figé](../../01_PROBLEM/cycle-0053/spec.md) et [le générateur étiqueté](../../../experiences/reseau_glace.py). La démonstration utilise le générateur et l’arithmétique modulo n.

## Construction du chemin

Écrivons d = −1 dans une couche k paire et d = +1 dans une couche impaire. Dans P, une liaison de type 1 suivie d’une liaison de type 2 mène de A(x,y,k) à B(x+d,y,k), puis à A(x+d,y−d,k). La somme x+y reste constante entre deux sites A successifs. Le premier retour au même site A survient après n paires de liaisons, puisque la coordonnée x avance de d. Les n sites B sont eux aussi distincts. On obtient un cycle simple de longueur 2n par couple (k,x+y), soit n² cycles. Ces cycles ont des sommets disjoints et couvrent exactement les liaisons de types 1 et 2, qui constituent le désaccord de P et Q.

Chaque cycle évite la liaison lue, de type 0. Toute inversion conserve deux flèches entrantes et deux sortantes aux sites du cycle. Les autres cycles gardent leur orientation. On atteint donc Q en n² pas de longueur 2n, dans un ordre arbitraire. Chaque sélection des cycles a une empreinte distincte sur les liaisons. En autorisant chacun de ces cycles fixé à être retourné au choix, on obtient exactement 2^(n²) états, les répétitions ayant seulement un effet de parité.

## Borne inférieure valable pour tout détour

Considérons dans P un cycle dirigé quelconque de longueur 2m. Il alterne m pas A→B de type 0 ou 1 et m pas B→A de type 2 ou 3. Sur la coordonnée k, seuls les pas de type 3 bougent, tous de +1 dans le sens B→A. Leur nombre est divisible par n. Si le cycle en utilise, il en utilise donc au moins n et m ≥ n.

S’il n’en utilise aucun, le cycle reste dans une seule couche k, où d est constant. Chacun de ses m pas B→A est de type 2 et déplace y de −d. Ses pas A→B préservent y. La fermeture impose dès lors m divisible par n et, de nouveau, m ≥ n. Cet argument vaut même pour les cycles de P autorisés à emprunter la liaison lue.

Tout chemin de P à Q doit quitter P, puisque leurs types 1 et 2 diffèrent. Son premier pas a une longueur au moins égale à 2n. Le chemin construit atteint cette borne. Le coût exact est donc **2n pour toute période paire n ≥ 2**. Cette preuve par le premier pas évite toute hypothèse sur les orientations intermédiaires.

## Contrôle en période 4 et témoin extérieur

En période 4, les 128 liaisons en désaccord se répartissent en 16 cycles de longueur 8. Par exemple, le cycle de P issu de A(0,0,0) dans le désaccord parcourt les étiquettes `1, 30, 29, 42, 41, 54, 53, 2`. Le chemin vers Q a un coût de 8. La famille par sélection compte **65 536** états.

Depuis A(1,0,0), suivre alternativement le type 0 vers B puis le type 3 vers A dans la couche suivante. Les étiquettes successives sont `4, 71, 68, 135, 132, 199, 196, 7`. Le cycle passe par les sites `2, 3, 34, 35, 66, 67, 98, 99, 2`. Il est simple, dirigé dans P et entièrement caché. Son inversion donne un état compatible qui diffère de P sur la liaison 4 de type 0. Toutes les sélections précédentes conservent cette liaison. Ainsi, même la composante atteignable depuis P sous le plafond 8 contient strictement plus que ces 65 536 états. La même colonne x=1, y=0 donne un témoin pour chaque période considérée.

Contrôle numérique effectué directement sur la sortie de `reseau` avec Python. Pour chaque arête e, on oriente le couple du générateur selon `e % 4 in (0, 1)`. Restreindre les successeurs aux types 1 et 2, puis suivre chacun jusqu’à son premier retour, donne respectivement 4 cycles de 4, 16 de 8, 36 de 12 et 64 de 16 pour n = 2, 4, 6 et 8. Une recherche en largeur depuis chaque sommet, après retrait de la liaison 0, donne respectivement 4, 8, 12 et 16 pour la plus petite longueur d’un retour dirigé positif. En période 4, l’énumération par différence symétrique avec chaque support a produit 65 536 orientations distinctes, toutes équilibrées, compatibles avec la lecture, et incluant Q. Le témoin de la colonne a été contrôlé de la même façon et se trouve hors de cet ensemble.

## Hypothèses, portée et prochaine expérience

La borne inférieure utilise l’orientation particulière de P, le signe commun de tous les déplacements verticaux et la constance de d à couche fixée. La borne supérieure utilise aussi la forme précise du désaccord et le fait que la seule lecture est hors de son support. La parité de n correspond au domaine du générateur, y compris n = 2. Un changement d’orientation initiale peut détruire l’argument sur le premier pas.

Confiance élevée pour la paire grâce aux deux bornes coïncidentes et au contrôle direct des étiquettes. Sur tout l’espace compatible, on obtient une borne inférieure de 2n sur tout plafond universel de connexité. Sa suffisance reste ouverte. Pour examiner cette autre question, une première expérience serait d’énumérer en période 2 les orientations compatibles et de comparer leurs composantes sous le plafond 4. Le seuil de la paire est déjà établi sans cette expérience.
