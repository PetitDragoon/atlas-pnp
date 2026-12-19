# Une grande interface sur des instances faciles, quel que soit l’arbre

**Portée.** Pour garantir un temps polynomial par la borne brute $4^w\,\mathrm{poly}(N)$, il suffirait de construire en temps polynomial un arbre de largeur $O(\log N)$. Cette stratégie échoue sur la représentation directe de certaines 2-CNF. Voici deux familles, pour tout $m\geq 3$. Toutes les estimations portent sur les tables qui réservent une case pour chaque état.

## Une famille de 2-CNF sans équation

Prenons les variables $x_1,\ldots,x_m$ et une clause $x_i\lor x_j$ par paire de variables distinctes. Au plus un bit peut valoir zéro. La formule a exactement $m+1$ solutions et l’affectation tout à un certifie immédiatement sa satisfaisabilité.

Étiquetons les feuilles par les $M=\binom m2$ arêtes du graphe complet. Tout arbre binaire a une arête dont les deux côtés contiennent au moins $M/3$ feuilles. En partant de la racine, descendre dans un enfant de plus de $2M/3$ feuilles tant qu’il en existe un. Au dernier nœud, le plus grand des deux enfants a entre $M/3$ et $2M/3$ feuilles. Sa coupure convient.

Notons $A,B$ les deux ensembles d’arêtes de cette coupure. Les formes sont ici les coordonnées individuelles. La dimension de l’interface est le nombre de sommets incidents à au moins une arête de chaque côté. Si une variable apparaissait exclusivement dans $A$ et une autre exclusivement dans $B$, leur arête ne pourrait se trouver dans aucun côté. Un des deux côtés contient donc tous les sommets dans son support. La dimension de l’interface est le nombre $s$ de sommets touchés par l’autre côté. Celui-ci contenant au moins $M/3$ arêtes, on a $\binom s2\geq M/3$, donc $s=\Omega(m)$. La taille de la formule explicite est polynomiale en $m$. Même un arbre optimal a une table dense de taille $2^{\Omega(m)}$.

## Une famille avec parités et exactement deux solutions

Introduisons une variable $y_{ij}$ par paire et l’équation $y_{ij}=x_i+x_j$ sur le corps binaire. Chaque feuille porte la clause unitaire $\neg y_{ij}$. Les bits $x_i$ doivent tous être égaux et les $y_{ij}$ sont nuls. Après élimination de Gauss, les formes de la coupure sont les $e_i+e_j$. Un changement de base du noyau conserve les dimensions d’intersection.

Sur $m$ sommets, les formes des arêtes d’un graphe de $c$ composantes, sommets isolés compris, ont rang $m-c$. Les arêtes d’une forêt couvrante sont indépendantes et engendrent toutes les autres par somme le long des chemins. L’un au moins des graphes $A,B$ est connexe, car le complément d’un graphe non connexe contient toutes les arêtes entre ses composantes. Ce côté engendre tout l’espace des formes des arêtes du graphe complet. L’interface a donc le rang $r$ de l’autre côté. Si ses composantes ont des tailles $r_i+1$, il a au plus $\sum_i\binom{r_i+1}{2}\leq\binom{r+1}{2}$ arêtes avec $r=\sum_i r_i$. La coupure équilibrée impose $\binom{r+1}{2}\geq M/3$. Ici encore $w=\Omega(m)$.

## Vérification et interprétation

Le programme énumère les partitions équilibrées pour $3\leq m\leq6$ et calcule le minimum sur **tous les arbres** par programmation dynamique pour $3\leq m\leq5$. Les largeurs optimales valent respectivement 2, 3 et 4 pour les disjonctions, et 1, 2 et 3 pour les égalités. Les 28 886 coupes équilibrées orientées à six sommets ont des minima respectifs de 4 et 3. Ces calculs accompagnent la preuve pour tout $m$. Rejouer depuis PNP avec `python3 -B experiences/largeur_clique.py`. [Programme](../../../experiences/largeur_clique.py)

Ces familles localisent la perte dans le stockage explicite des états. Un prétraitement, une table comprimée ou un décideur qui reconnaît leur structure peuvent les résoudre rapidement. Remplacer les comptes par des booléens conserve le nombre de cases si le format dense est conservé.

La largeur du cycle s’interprète aussi à l’aide d’un code linéaire. Prendre comme coordonnées les **occurrences** des littéraux et comme code l’image de l’évaluation de leurs parties linéaires sur les paramètres libres. Le rang de la projection du code sur un côté de la coupure égale la dimension de l’espace des formes de ce côté. Par la formule de dimension d’une somme, la largeur est donc la dimension d’état de l’équation (23) de Kashyap sur l’arbre fixé. Les constantes et les facteurs booléens des clauses interviennent séparément dans le comptage. Ce rapprochement situe l’antériorité du paramètre. [Navin Kashyap, *On Minimal Tree Realizations of Linear Codes*, équation (23)](https://arxiv.org/pdf/0711.1383#page=18)
