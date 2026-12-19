# Exploration B — Premier mouvement possible depuis P

## Objectif

Calculer le plus petit plafond de longueur permettant de joindre P à Q, y compris par des états intermédiaires extérieurs aux inversions du désaccord.

## Résultats connus

Le générateur indexe les cellules par `i=(kn+y)n+x`, les sites A et B par `2i` et `2i+1`, et la liaison de type t issue de A par `4i+t`. Le bit 1 signifie A vers B. Chaque site est incident à une liaison de chaque type. Les états P et Q ont donc deux entrées et deux sorties par site et prescrivent le bit 1 à la liaison 0.

## Approche

Tester l’obstruction au premier mouvement. Si P est isolé sous le plafond proposé, aucun détour dans la fibre ne peut l’aider. Une recherche en largeur depuis chaque sommet du graphe caché orienté par P mesure la longueur du plus court cycle en fermant chaque chemin par un arc vers son départ.

## Dérivation

Écrivons d=-1 en couche paire et d=1 en couche impaire. Les coordonnées sont prises modulo n. Le désaccord est exactement constitué des types 1 et 2. Dans P, sa succession forcée depuis A(x,y,k) passe par B(x+d,y,k) puis par A(x+d,y-d,k). La première coordonnée retrouve sa valeur après exactement n paires de liaisons, puisque d vaut 1 ou -1. Les n sites A sont distincts, leurs n images B sont distinctes et les deux espèces sont disjointes. Chaque cycle simple de longueur 2n est déterminé par k et la valeur de x+y modulo n. Il y a n² cycles à supports disjoints et toutes leurs liaisons sont cachées. Inverser des cycles préserve les quotas et la lecture. Aucun cycle encore intact ne change de sens à cause des autres. Deux sous-ensembles distincts produisent des orientations distinctes, comme le montre une liaison de leur différence symétrique. La famille compte donc exactement 2^(n²) états. Inverser les n² cycles donne Q pour un coût 2n.

Pour la borne inférieure, découpons un cycle dirigé quelconque de P en m paires A vers B puis B vers A. La première liaison, de type 0 ou 1, conserve la couche et y. La seconde est de type 2 ou 3. Soit r le nombre de secondes liaisons de type 3. Chacune monte la couche de 1 et toute autre liaison conserve la couche. La fermeture impose r=0 modulo n. Si r>0, m≥r≥n. Si r=0, le cycle reste dans une couche constante et chaque paire change y de -d. Sa fermeture impose n divisant m, donc m≥n. Tout cycle dirigé de P a au moins 2n liaisons. Cacher la liaison 0 aux mouvements ne crée aucun cycle supplémentaire. Sous un plafond strictement inférieur à 2n, P n’admet aucun premier pas, même si tous les détours sont autorisés. Comme P et Q diffèrent, le minimum vaut exactement 2n.

En période 4, cela donne 16 cycles de longueur 8 et 65 536 états. À partir de P, la suite de liaisons (4,22,20,38,36,54,52,6) parcourt un autre cycle dirigé. Ses sites A successifs sont (1,0,0), (1,1,0), (1,2,0), (1,3,0). On emprunte le type 0 vers B puis le type 2 vers le prochain A. Son inversion donne un état extérieur, car elle modifie notamment la liaison 4 de type 0, fixe dans toute la famille. La liaison lue 0 est intacte.

## Hypothèses

L’alternance périodique du générateur suppose n pair et n≥2. La preuve de la borne utilise le sens initial de tous les types 2 et 3, le gain de couche sur le type 3 et un signe d fixé dans une couche. Elle porte sur une paire précise d’orientations étiquetées, sans quotient par translation. En période 2, +1 et -1 coïncident comme déplacements modulo 2. Ils ont toujours ordre 2. Les voisins d’un même site A, distingués par déplacement en x, en y, en k ou nul, restent distincts. Le désaccord donne quatre cycles simples de longueur 4. Aucun cycle de longueur 2 ne permet un détour.

## Points de rupture

Un argument additionnant un flux horizontal sur toutes les couches pourrait perdre le signal par compensation des deux signes de d. Le comptage de r sur chaque cycle élimine ce problème avant d’examiner y. Dans un autre état de départ, les hypothèses sur les sens des types 2 et 3 peuvent échouer. Pour deux états compatibles quelconques, le désaccord dirigé depuis le premier est équilibré à tout sommet. Il se décompose en cycles simples dirigés disjoints en liaisons et tous cachés. Leur inversion donne la connexité, avec la borne grossière de 2n³ liaisons par pas, nombre de sommets. La suffisance du plafond 2n pour toute la fibre demeure une question distincte.

## Références

[Énoncé gelé](../../01_PROBLEM/cycle-0053/spec.md), [carte des obligations](../../01_PROBLEM/cycle-0053/carte.md) et [générateur original](../../../experiences/reseau_glace.py).

## Prochaine expérience

Contrôle réalisé directement sur la liste des arcs produite pour n=2,4,6. La décomposition du désaccord donne respectivement 4,16,36 cycles, chacun de longueur 4,8,12 respectivement. La recherche en largeur sur tous les arcs cachés de P retrouve les mêmes longueurs minimales. En période 4, l’expansion successive des masques d’inversion donne exactement 65 536 masques distincts. Le masque du témoin à huit liaisons est absent. Pour explorer la connexité sous plafond, la prochaine expérience serait de calculer en période 2 les composantes de toute la fibre sous les seuls cycles de longueur 4.

## Confiance argumentée

La construction et la borne inférieure s’appliquent à toute période paire admissible. L’obstruction ne dépend que du premier pas, ce qui couvre les détours de toute longueur. Les tests finis vérifient les conventions et les petits cas sans intervenir dans la preuve générale.
