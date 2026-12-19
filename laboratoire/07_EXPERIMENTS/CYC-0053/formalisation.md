# CYC-0053 · Contrôle de formalisation mathématique

La [preuve v1](../../05_PROOFS/DRAFTS/CYC-0053.md) examinée a pour SHA-256 `10000cfc054ee4e948c453dae99295cf82c47593fa8ace73519b0502c1eeaddc`. L’[énoncé figé](../../01_PROBLEM/cycle-0053/spec.md) a pour SHA-256 `4517c6a06d6137d28814a3495b74cb5f5616991118bf854207763c2e8ed1fc5e`.

## Domaine et mouvements autorisés

Fixons un entier pair n ≥ 2. Les coordonnées appartiennent à (ℤ/nℤ)³. Les sites A et B de mêmes coordonnées sont distincts. La cellule i = (kn+y)n+x porte le site A numéro 2i et sa liaison de type t porte le numéro 4i+t. Le bit 1 signifie A → B. Chaque type est un couplage parfait. Pour les types 0, 1 et 2, l’application de A vers son voisin B est une translation dans la couche. Pour le type 3, elle décale la coordonnée verticale d’une unité. Les quatre voisins sont distincts aussi en période 2. Dans les deux références, chaque site a deux entrées et deux sorties, et la liaison 0 est orientée de A vers B. Comme les états P et Q diffèrent sur chaque liaison de type 1 ou 2, tout chemin qui les relie a un premier pas.

## Identification du chemin et de la famille atteinte

Dans la couche k, posons d = −1 pour k pair et d = 1 pour k impair. En P, suivre le type 1 depuis A(x,y,k), puis le type 2 depuis B(x+d,y,k), conduit à A(x+d,y-d,k). L’action sur les A conserve h = x + y. Pour chaque couple (k,h), les n valeurs de x sont visitées une fois avant le premier retour puisque d = ±1. Les B intermédiaires sont distincts par la même translation de x. On obtient donc un cycle simple de 2n liaisons. Chaque A a un seul départ de type 1 et chaque B un seul départ inverse de type 2, ce qui identifie les n² cycles au désaccord entier.

Retourner un tel cycle échange l’entrée et la sortie utilisées à chacun de ses sites. Il conserve le quota, évite la liaison 0 et laisse disponibles tous les autres cycles. Sur un cycle déjà retourné, le mouvement inverse est possible. Deux choix de sous-ensembles distincts se distinguent sur une liaison de tout cycle de leur différence symétrique. Une suite qui répète certains mouvements donne le même état que le sous-ensemble des cycles retournés un nombre impair de fois. La famille obtenue par ces seuls mouvements contient exactement \(2^{n^2}\) états, dont Q en retournant tous les cycles. Pour n = 4, cela donne 16 cycles de 8 liaisons et 65 536 états. Pour n = 2, la translation de vecteur (d, −d) a ordre deux dans chacune des quatre composantes. Les deux A et les deux B de chacune donnent bien quatre sites distincts.

## Minoration sur tous les chemins

Soit un cycle dirigé quelconque de P, même si on lui permet d’emprunter la liaison 0. Écrivons sa longueur 2m > 0 et notons r le nombre de retours B → A de type 3. Les départs A → B sont de type 0 ou 1, et les retours B → A de type 2 ou 3. Seul le dernier type change la couche, de +1 à chaque fois. La fermeture dans le tore impose n ∣ r. Si r > 0, alors m ≥ r ≥ n. Si r = 0, la couche et d restent fixes. Chacun des m retours est alors de type 2 et contribue -d au déplacement en y, tandis que les départs y contribuent zéro. La fermeture impose n ∣ m, donc m ≥ n.

Pour **tout** chemin légal de P à Q dans l’espace compatible entier, le premier pas est un de ces cycles et coûte déjà au moins 2n. La preuve ne suppose rien des pas ultérieurs ni du support du trajet. **Il existe** un chemin de coût 2n, celui des n² cycles du désaccord. Le minimum des maxima vaut donc 2n, y compris 4 pour n = 2 et 8 pour n = 4.

La v1 affirme aussi la minimalité du nombre de pas sous ce plafond. Il y a deux liaisons du désaccord par cellule, soit 2n³ au total. Chacune change un nombre impair de fois sur tout chemin de P à Q. Si le chemin comporte p pas de longueur au plus 2n, on a donc 2np ≥ 2n³. Le chemin direct réalise l’égalité p = n².

## Témoin et portée

Dans la colonne (x,y)=(1,0), suivre A(1,0,k)→B(1,0,k)→A(1,0,k+1) pour k de 0 à n − 1. La première liaison est de type 0 et la seconde de type 3, rattachée à la cellule de couche k+1 modulo n. Le cycle est simple, dirigé en P et caché. Il modifie notamment le bit 4, constant sur la famille des sous-ensembles. En appliquant directement l’indexation du générateur, on obtient l’ordre `4, 23, 20, 7` pour n = 2 et `4, 71, 68, 135, 132, 199, 196, 7` pour n = 4. Un recalcul par coordonnées a vérifié sur le graphe généré les extrémités, la simplicité et la couverture exacte du désaccord pour n = 2, 4, 6 et 8.

Pour deux états compatibles arbitraires, les liaisons du désaccord, orientées dans l’état source, ont autant d’entrées que de sorties en chaque site, car les deux états ont les mêmes degrés et coïncident sur le reste. En enlevant successivement un cycle simple, on les partitionne en cycles cachés. Leur retournement donne la connexité avec longueurs libres. Le plafond minimal qui connecte toute la fibre est au moins 2n du fait de P et Q et au plus 2n³, car un cycle simple sur ce graphe visite au plus ses 2n³ sites. L’égalité démontrée concerne cette paire. Le cycle de colonne illustre à lui seul que le plafond 2n permet également de quitter la famille des \(2^{n^2}\) états.

La correspondance avec l’énoncé est complète au niveau mathématique pour chaque période paire demandée. Aucune vérification Lean n’est revendiquée.
