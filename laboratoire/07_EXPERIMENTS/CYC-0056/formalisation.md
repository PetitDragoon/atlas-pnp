# CYC-0056 · Formalisation mathématique de la proposition partielle v1

Relecture indépendante du 28 novembre 2026. L’empreinte SHA-256 de la [preuve examinée](../../05_PROOFS/DRAFTS/CYC-0056.md) est `4580b5d244e37a372471f835fc4f5069dcfc17eb6b97f81d65e518ba599c0419`. Celle de l’[énoncé figé](../../01_PROBLEM/cycle-0056/spec.md) est `00997477e0dd1ddbccd59dc1171b19a008327656a39086a13314a615a77eccfd`.

## Énoncé quantifié

Soit \(F_r\) l’ensemble des orientations de `reseau(4)` à deux entrées et deux sorties par site, dont le bit de la liaison 0 vaut \(r\). Écrivons \(s\sim_r t\) lorsqu’un chemin fini dans \(F_r\) relie ces états par retournements de cycles simples dirigés au moment du pas, évitant la liaison 0 et de longueur au plus huit. Les colonnes et les couches gardent leurs étiquettes. Soient \(F_{r,m}\) le secteur de poids vertical \(m\) défini ci-dessous et \(U_r\) la famille dont chaque colonne verticale porte un bit constant sur ses quatre liaisons. Pour la référence \(P\) de types positifs 0 et 1, la v1 établit
\[
K=U_1\cup F_{1,1}\cup F_{1,15},\qquad
\forall s\in K,\quad s\sim_1 P,\qquad |K|=293\,189\,511\,188\,489.
\]
De plus \(F_{1,0}\cup F_{1,16}\subset U_1\). Les chemins partant de \(U_1\) peuvent quitter cette famille. Pour chacune des deux valeurs \(m=1,15\), deux états de \(F_{1,m}\) peuvent être reliés à poids constant avant de rattacher le secteur à \(P\).

## Interfaces, quotas et relèvement

Les seize colonnes forment \(D=\{0,\ldots,15\}\). La verticale de l’interface \(k\) joint \(A(a,k)\) à \(B(a,k-1)\), avec \(k\) modulo quatre. Pour \(I_k\subset D\) ensemble des bits verticaux positifs de cette interface, la somme horizontale en couche \(k\) égale à la fois \(32-|I_k|\) par les A et \(32-|I_{k+1}|\) par les B. On obtient un poids commun aux quatre interfaces de chaque état. Un retournement droit change ce poids. Pour chaque quadruplet de masques, la restriction aux mots horizontaux est une bijection de sa fibre avec \(\prod_k H_{k,r}(I_k,I_{k+1})\). Son inverse recolle les verticales prescrites aux quatre mots. Les quotas horizontaux valent respectivement \(2-\mathbf1_{I_k}(a)\) et \(2-\mathbf1_{I_{k+1}}(b)\). Seule la couche 0 impose la lecture \(r\). Un produit peut être vide.

Le XOR d’un cycle simple préserve les quotas entiers si et seulement si les deux bits touchés à chacun de ses sommets étaient opposés. La bipartition A–B fait de cette alternance la condition exacte de cycle dirigé dans l’une de ses deux orientations. L’énumération horizontale examine tous les mots de chaque A ayant son quota. La borne inférieure zéro et la borne supérieure égale au nombre de liaisons encore disponibles aux B sont nécessaires pour qu’un préfixe se prolonge. À la feuille, elles imposent le quota exact.

Un produit de composantes horizontales est connexe par modification successive d’une couche. Pour un cycle inter-couches donné et des masques de départ et d’arrivée fixés, chaque relation locale doit avoir un témoin sur la partie horizontale de **ce même cycle**. Les témoins se choisissent indépendamment entre couches. Leur assemblage fournit deux états admissibles qui diffèrent exactement par le cycle, donc un mouvement légal. On peut préparer la source dans la classe produit puis se déplacer depuis l’arrivée dans sa nouvelle classe. Par récurrence sur les pas, tout chemin dans le quotient ainsi construit se relève dans la fibre.

Dans le calcul uniforme, la translation \(k=1\mapsto3\) préserve les étiquettes locales \(4a+t\), les voisins horizontaux et le catalogue de cycles horizontaux, les deux couches étant impaires et sans lecture imposée. Le C++ contrôle les deux tables sur le graphe fourni avant de réutiliser la partition de la couche 1 pour la couche 3. Les deux indices de classe parcourent le produit cartésien indépendamment. En bande intermédiaire, les partitions avec bords modifiés sont recalculées dans les couches réellement touchées. [Vérificateur des colonnes](colonnes.cpp)

## Deux constructions de chemins

Pour un masque uniforme \(I\), activer la colonne droite \(a\ne0\) remplace \(I\) par \(I\mathbin{\triangle}\{a\}\) à chaque interface et inverse le type 0 de \(a\) dans chaque couche. Les relations locales précédentes donnent les arcs entre classes produits. Le calcul trouve 270 composantes avec les mouvements horizontaux et ces tours. Pour relier les composantes des références de types positifs \(0,1\) et \(0,3\), suivre en \(P\) les types 1 puis 3 dans le sens B vers A pour le retour de type 3. Chaque paire de pas monte d’une couche, avec déplacement horizontal de signe alterné. Après quatre paires, les coordonnées initiales reviennent. Les quatre couches distinctes avant le retour garantissent la simplicité. Les seize octogones partitionnent le désaccord et peuvent être retournés successivement. Les 264 rattachements par échange de deux verticales, puis les quatre chemins explicites de longueur quatre, aboutissent chacun dans une classe déjà rattachée. Cette induction sur les rattachements entraîne \(U_1\subset[P]_{\sim_1}\). [Calcul et témoins](colonnes.md)

Pour \(r\in\{0,1\}\) et \(m=1\), écrire \(I_k=\{p_k\}\). Pour toute interface \(k\) et toutes positions extérieures \(p_{k-1},p_{k+1}\), le test porte sur **tous** les triplets réalisables formés de la position centrale et des deux classes horizontales adjacentes. Il contrôle une unique composante et la présence de chacune des seize positions. Cela fait \(2\cdot4\cdot16^2=2\,048\) graphes. Les arcs utilisent des hexagones avec deux verticales sur cette interface et se relèvent en gardant les deux autres couches et les trois autres interfaces fixes. Pour deux états arbitraires du secteur, on prescrit successivement les quatre positions cibles. Puis on conduit les couches 0 et 1 aux deux mots cibles par la bande d’interface 1, en rétablissant sa position prescrite, et de même les couches 2 et 3 par l’interface 3. Le second réglage préserve les mots obtenus au premier. [Vérificateur des bandes](defaut.py)

La complémentation simultanée de **toutes** les liaisons envoie \(F_{1,15}\) bijectivement sur \(F_{0,1}\) et \(I_k\) sur \(D\setminus I_k\). C’est une involution qui préserve les quotas deux sur quatre et transforme chaque cycle dirigé en son inverse sur le même support caché. Elle transporte la connexité du secteur et l’égalité des quatre masques utilisée dans le dénombrement des intersections. Pour revenir à la référence de lecture 1, un tour droit hors colonne 0 depuis \(P\) donne un état de poids 1. Les quinze tours droits de ces colonnes, disjoints en arêtes, donnent un état de poids 15.

## Vérification indépendante des effectifs

Un second dénombrement par rangées \(y\) reproduit les cinq effectifs nécessaires à l’union. Pour les quotas horizontaux donnés d’une couche \(k\), soit \(d=-1\) si \(k\) est pair, et \(d=1\) sinon. Dans une rangée, \(z_x,o_x,w_x\) sont les bits sortant du côté A sur les types 0, 1, 2, dans la convention A vers B. Soit \(v_x\) le bit entrant de type 2 de la rangée \(y-d\). Pour chaque paire de masques \(v,w\), l’entrée de la matrice \(M_y(v,w)\) compte les choix des masques \(z,o\) tels que
\[
z_x+o_x+w_x=q_A(x,y),\qquad z_x+o_{x-d}+v_x=q_B(x,y)
\]
pour les quatre \(x\), avec \(z_0=r\) dans la seule rangée observée. La trace de \(M_0 M_d M_{2d} M_{3d}\), indices modulo quatre, compte chaque mot horizontal une fois. On multiplie les quatre nombres de couches à masques fixés puis on somme sur les masques de la famille. Le calcul utilise des entiers et cette énumération par rangées se passe du catalogue de cycles.

| Famille en lecture 1 | Effectif recalculé | Intersection avec \(U_1\) |
|---|---:|---:|
| \(U_1\), somme sur \(2^{16}\) masques | 28 258 703 286 185 | 28 258 703 286 185 |
| \(F_{1,1}\), somme sur \(16^4\) quadruplets | 171 202 884 643 363 | 102 675 549 375 |
| \(F_{1,15}\), complément du défaut unique en lecture 0 | 93 885 452 868 941 | 54 854 060 625 |

Dans chaque intersection, la même position minoritaire est choisie aux quatre interfaces. Les deux secteurs minoritaires sont disjoints. L’addition des trois effectifs et la soustraction des deux intersections minoritaires donnent l’entier annoncé pour \(K\). Le même calcul aux quatre masques vides donne \(278\cdot417^3\) en lecture 1 et \(139\cdot417^3\) en lecture 0, cette dernière valeur étant celle du secteur plein de lecture 1. À poids extrême fixé, seuls les pas horizontaux conservent le masque. L’énumérateur donne quatre composantes dans chacune des quatre couches aux deux lectures, donc 256 composantes dans chaque secteur induit.

## Portée

Les autres arguments de la v1 donnent des conditions nécessaires à une séparation. Un mouvement disjoint du premier en arêtes fournit quatre états distincts par commutation. Pour les quadratiques binaires, le complément de rang \(8\,256-8\,129=127\) concerne les coefficients hors constante. Les 127 identités locales indépendantes hors constante engendrent alors tous les vecteurs de coefficients encore possibles et donnent des fonctions constantes sur la fibre. Enfin, deux boules fermées disjointes de rayons 1 et 2 excluent un trajet de longueur au plus trois entre leurs centres dans ce graphe réversible. Ces arguments auxiliaires s’appuient sur les calculs finis des [rapports A](a.md), [B](b.md) et [C](c.md).

La conclusion vérifiée porte sur la taille exacte de \(K\) et son inclusion dans la composante de \(P\). Pour trancher la question figée, il reste à couvrir tous les états réalisables à masques inégaux de poids 2 à 14, ou à séparer deux états sous le catalogue entier. Au poids 8, la paire prescrite \(\mathtt{3333},\mathtt{cccc}\) fournit une bande vide par une demande de seize incidences pour une capacité de douze. Cette incompatibilité entre deux masques n’établit aucune séparation entre états complets. Le verdict global reste ouvert. Ce contrôle est une formalisation mathématique sur le graphe étiqueté de période quatre.
