**Verdict.** Le lemme H est démontré à toute arité, et la réduction préserve les deux côtés de la promesse. La NP-dureté de \(\operatorname{PCSP}(R,\mathrm{NAE}_4)\) en découle **sous l’hypothèse \(G\)**. Le premier maillon manquant est un énoncé identifiable de dureté de *Label Cover* qui fournisse simultanément la complétude parfaite, un écart suffisant et des alphabets assez petits. Les documents ne permettent ni de lever cette condition ni de conclure sur l’antériorité du classement.

### 1. Contre-épreuve du lemme H

**Chacun des cinq mots de \(R\) est indispensable à H.** Plus précisément, pour toute sous-relation stricte \(S\subsetneq R\) et toute borne \(b\), il existe un polymorphisme normalisé de \((S,\mathrm{NAE}_4)\) pour lequel aucun ensemble de taille au plus \(b\) ne force 1.

Il suffit de retirer un mot, car un polymorphisme reste valable si l’on retire ensuite d’autres mots.

- **Retirons \(0011\).** Prenons la parité sur un nombre impair \(n>b\) d’arguments. Chaque ligne a exactement un 1. Le nombre de colonnes de parité impaire est donc impair, ce qui exclut les deux sorties monochromes. Mais dès qu’une coordonnée est libre, la changer inverse la parité. Seul \([n]\) force 1. On voit précisément comment le mot retiré détruit ce témoin dès l’arité trois : les lignes \(1000,0100,0011\) donnent quatre colonnes de parité impaire.
- **Retirons un mot de poids un.** Posons \(n=3k+1\) et \(f(X)=[|X|\ge k+1]\), avec \(k\ge b\). Si le mot retiré est \(1000\) ou \(0100\), une colonne est vide et les trois autres couvrent les \(n\) lignes. L’une d’elles a donc au moins \(k+1\) éléments. Si le mot retiré est \(0010\) ou \(0001\), les colonnes 1 et 2, avec respectivement la colonne 4 ou 3, **partitionnent** les \(n\) lignes. Leurs trois tailles ne peuvent être toutes au plus \(k\), ni toutes au moins \(k+1\). Dans les deux cas il y a une sortie de chaque couleur. La taille minimale d’un ensemble forçant est exactement \(k+1\).

Cette minimalité concerne la propriété uniforme H. Elle ne classe pas la complexité des cinq problèmes obtenus par retrait.

### 2. Vérification du forçage et du passage aux mineurs

Soit \(f\) normalisé. Si \(f(Z)=0\) et \(Z\cup X=U\), le quadruplet \((\varnothing,\varnothing,Z,X)\) impose \(f(X)=1\). Cette étape utilise la normalisation et autorise le recouvrement des **deux dernières** colonnes. En particulier \(f(U)=1\), donc il existe un support vrai minimal \(A\).

Si \(U\setminus A\) est faux, tout sur-ensemble de \(A\) est vrai par l’implication précédente. Si \(A\) avait au moins deux éléments, on pourrait le partager en deux parties strictes. Ces deux parties, \(U\setminus A\) et \(\varnothing\) formeraient une partition entièrement fausse. Ainsi \(A\) est un singleton forçant.

Si \(U\setminus A\) est vrai, il contient un support vrai minimal \(B\), disjoint de \(A\). Pour \(W=U\setminus(A\cup B)\), le quadruplet \((A,B,W,W)\) impose \(f(W)=0\). Fixons **n’importe quels** \(a\in A\), \(b\in B\), puis **n’importe quel** \(X\supseteq\{a,b\}\). Dans
\[
(A\setminus X,\ B\setminus X,\ W,\ X),
\]
les deux premières parties sont fausses par minimalité et la troisième est fausse. Le seul recouvrement possible est en positions 3 et 4. On obtient \(f(X)=1\). La preuve établit donc le cône entier de sur-ensembles vrais, sans supposer \(f\) monotone.

Trois ensembles forçants disjoints sont impossibles : le complément des deux premiers contient le troisième, et sa répétition aux deux dernières positions donnerait quatre valeurs vraies. Une famille maximale de témoins disjoints de taille au plus deux a donc une réunion \(I(f)\) de taille 1 à 4 qui rencontre **tout** petit témoin. Pour toute application de coordonnées \(\pi\), l’image d’un témoin force encore 1 pour \(f^\pi\), même si une paire s’écrase en singleton. Ainsi \(\pi(I(f))\cap I(f^\pi)\ne\varnothing\). Enfin, normaliser par \(f\mapsto f\oplus f(\varnothing)\) commute avec chaque mineur. L’intersection vaut bien sur le minion entier, projection niée comprise.

Les exemples distinguent trois garanties que l’on pourrait confondre.

- Pour \(d\lor(c\land g)\), la ligne de \(d\) assure une sortie 1, et l’union des lignes de \(c,d\) laisse une position à zéro. Le singleton \(\{d\}\) force 1, même quand une parité \(g\) rend arbitrairement grand le nombre d’arguments essentiels.
- Pour \(h=[a+b+c>t]\), quatre zéros sont impossibles par somme des poids. Quatre uns obligeraient les trois premières lignes à couvrir les quatre colonnes, donc à être \(1000,0100,0011\) dans un certain ordre. La ligne non vide de \(t\) empêche alors quatre uns. Les singletons \(a,b,c\) sont vrais, aucun ne force 1, et identifier \(a=t\) donne exactement \(b\lor c\). La distinction entre *vrai* et *forçant* est essentielle au passage aux mineurs.
- Pour le seuil « au moins deux parmi cinq », cinq lignes non vides excluent quatre sorties nulles. Deux 1 dans chacune des deux premières colonnes consommeraient quatre lignes distinctes, en laissant au plus une pour la troisième. Le seuil est donc un polymorphisme. Il rend optimale la borne deux de H. Il rend également optimale la borne quatre **pour un ensemble devant rencontrer toutes les paires forçantes**, puisque trois coordonnées en laissent deux de côté. Cela ne démontre pas l’optimalité de quatre pour le seul critère d’intersection entre mineurs.

La classification locale utilise bien l’hypothèse **tous les singletons sont faux**. Elle permet de traiter chaque paire forçante comme un support vrai minimal. Les paires transversales donnent alors quatre sommets formant une clique. La partition en trois singletons de cette clique et leur complément fournit un support vrai minimal d’au moins deux éléments dans le complément, donc un cinquième sommet relié aux quatre. Enfin, tout support vrai rencontrant ces cinq sommets en au plus un point produirait, par transversalité, une arête vers l’extérieur et deux arêtes internes disjointes de celle-ci. C’est impossible. La conclusion \(f(X)=[|X\cap C|\ge2]\) suit dans les deux sens. **La découverte de \(C\)** est également possible sous cette hypothèse : il est exactement la réunion des paires sur lesquelles \(f\) vaut 1, soit au plus \(\binom n2\) consultations de la table. Remplacer l’hypothèse par « aucun singleton ne force 1 » invalide la classification, comme le montre \(h\).

### 3. Réduction, coût et hypothèse externe

Du côté **OUI**, une étiquette parfaite par sommet choisit une ligne dans chaque matrice. Les projections respectées assurent que la valeur choisie descend au quotient des variables. Chaque quadruplet final reçoit donc un mot de \(R\). C’est ici que la **complétude parfaite** intervient.

Du côté **NON**, toute solution faible sur le quotient fournit des tables \(f_w\) qui sont des polymorphismes, car la construction inclut **toutes** les matrices locales. Les identifications imposent \(f_v=f_u^{\pi_e}\) sur chaque arête. En tirant indépendamment une étiquette dans chacun des deux ensembles \(I(f_u),I(f_v)\), au moins une paire compatible a probabilité au moins \(1/16\). La linéarité de l’espérance fournit un étiquetage de valeur au moins \(1/16\), sans indépendance entre les arêtes. Tout seuil source **strictement inférieur à \(1/16\)** suffit donc, en particulier \(1/32\). Un seuil égal à \(1/16\) ne donnerait plus la contradiction annoncée.

La construction utilise les projections totales données en entrée. Pour un alphabet de taille \(q\), elle écrit \(2^q\) variables et \(5^q\) contraintes par sommet avant quotient, ainsi que \(2^{|D_v|}\) identifications par arête arrivant en \(v\). La borne constante sur les alphabets sert au **coût**. On peut même la remplacer par \(q=O(\log N)\), où \(N\) est la taille explicite de l’entrée. Le réducteur n’a à découvrir ni \(I(f_w)\) ni un étiquetage : ils interviennent seulement dans la preuve de correction.

Les répétitions sont autorisées et effectivement utilisées. On peut aussi les **éliminer** en conservant la réduction. Remplaçons chaque variable par sept copies et chaque quadruplet par toutes ses réalisations sur quatre copies distinctes. Une solution forte s’étend en copiant chaque valeur. Réciproquement, dans une solution faible, la majorité de chaque groupe est portée par au moins quatre copies. Si les majorités rendaient un quadruplet monochrome, on pourrait choisir quatre copies distinctes de cette couleur aux positions requises, même pour \((x,x,x,x)\). Le coût est d’au plus \(7^4\) quadruplets par contrainte. Le cas limite explique le nombre sept : avec six copies, une répartition trois contre trois satisferait tous les quadruplets distincts issus de \((x,x,x,x)\), alors que l’instance initiale est NON.

### 4. Voie algorithmique et transferts

La relaxation locale, même suivie du test affine entier sur son support, peut accepter une instance NON. Sur les sept variables portant tous les quadruplets à quatre éléments distincts, une couleur apparaît au moins quatre fois. Pourtant les poids locaux \((2,2,1,1,1)/7\), dans l’ordre du document, donnent partout la marginale \(2/7\) et le support complet. Les poids signés \((0,0,1,1,-1)\) sur ce support ont somme un et marginales nulles. C’est une obstruction directe aux deux tests. L’obstruction de symétrie \((3,4)\) est également valide : chacune des quatre colonnes a exactement un 1 dans chaque bloc.

Pour les seules contraintes \((x,x,y,z)\), l’élimination est exacte du côté fort : toute solution impose \(x=0\), puis il reste \(y\lor z\). Mettre à 1 toutes les variables encore libres satisfait simultanément toutes les disjonctions satisfaisables sous ces zéros. Le couple de contraintes \((x,x,y,y),(y,y,x,x)\) illustre la limite de la promesse : aucune solution forte, mais une solution faible pour \(x\ne y\).

Pour \(R\subseteq R'\subseteq\mathrm{NAE}_4\), l’identité conserve les OUI dans le sens \(R\to R'\), et les NON coïncident. La dureté conditionnelle se transmet vers \(R'\), un algorithme se transmet en sens inverse, et H subsiste puisque le minion rétrécit. Une permutation des positions donne une équivalence par réordonnancement des quadruplets.

**Le complément global conserve le problème de décision, mais change la forme du certificat.** Les instances restent identiques et les solutions se correspondent par complément. Sur les fonctions normalisées, la dualité est \(f^*(x)=1-f(1-x)\). Elle transporte H en un certificat qui force **0** en fixant au plus deux coordonnées à **0**. Le seuil deux sur cinq devient le seuil quatre sur cinq, pour lequel forcer 1 demande quatre coordonnées. L’intersection des choix \(I\) se transporte, car la dualité commute avec les mineurs.

### 5. Ce qui reste à contrôler

La preuve directe rend le numéro du critère de minions facultatif pour la réduction. Son attribution au corollaire 5.13 reste à contrôler. Il en va de même des numéros 21 et 10 pour la caractérisation de BLP+AIP. [Barto, Bulín, Krokhin et Opršal, arXiv:1811.00970](https://arxiv.org/pdf/1811.00970) · [Prépublication de Brandts et Živný indiquée dans le document](https://www.cs.ox.ac.uk/standa.zivny/publications/bz22ic-preprint.pdf)

La référence décisive à contrôler est *A New Multilayered PCP and the Hardness of Hypergraph Vertex Cover*, de Dinur, Guruswami, Khot et Regev. Il manque le théorème exact fournissant \(G\), ou une dérivation qui conserve ses paramètres et le sens OUI/NON. \(G\) est **suffisante** pour cette preuve de dureté. Sa nécessité pour le classement du couple n’est pas établie.

Aucune énumération n’a été exécutée. À la lecture, le programme teste bien les tables normalisées et leurs cônes forçants aux arités 1 à 4. Il n’atteint pas le seuil sur cinq arguments. Les témoins et les bornes ci-dessus sont établis par les arguments donnés, indépendamment de cette expérience.