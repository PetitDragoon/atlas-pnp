### openai-math-064
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-064.md

## Questions de transfert

- **Dans une famille de potentiels qui dépend d’un paramètre, un seul entier calculé au point critique peut-il garantir qu’aucune bifurcation ne change la forme des lignes de niveau près de ce point ?** — Discipline : dynamique (théorie des bifurcations et des catastrophes). Justification : le théorème de M1 dit que, pour une famille holomorphe de fonctions de trois variables complexes gardant un point critique isolé, la constance du nombre de Milnor suffit à obtenir un homéomorphisme continu en le paramètre avec $f_t\circ\phi_t=f_0$, donc des niveaux identiques en topologie. Le transport ne vaut que pour des familles analytiques complexes à trois variables et donne une équivalence topologique, pas lisse ; il ne dit rien des potentiels réels.
- **Comment certifier par un calcul d’algèbre (bases standard) qu’une famille paramétrée d’équations polynomiales garde le même type topologique de singularité pour toutes les valeurs du paramètre ?** — Discipline : calcul formel. Justification : le nombre de Milnor est la dimension du quotient de l’anneau des germes par l’idéal des dérivées partielles, calculable par bases standard (la fiche le calcule sur un exemple) ; M1 transforme la constance de cette dimension sur un disque en trivialité topologique de la famille. Il faut vérifier la constance pour tout paramètre du disque, pas seulement en deux points, et rester dans le cas d’une surface à singularité isolée.

### openai-math-191
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-191.md

## Questions de transfert

- **Comment choisir jusqu’à $p+1$ générateurs du groupe $\mathbb Z_p^2$ pour que le graphe de Cayley reste connexe tant qu’au moins deux générateurs survivent à des pannes ?** — Discipline : graphes (réseaux tolérants aux pannes). Justification : la fiche montre que les pas $(t,t^2)$, complétés par les deux axes, forment $p+1$ vecteurs deux à deux indépendants, puisque $\det((s,s^2),(t,t^2))=st(t-s)\ne0$ ; deux quelconques forment une base de $\mathbb F_p^2$ et engendrent donc le groupe. Le transport tient pour $p$ premier et au plus $p+1$ générateurs, au-delà deux directions coïncident forcément.
- **Comment construire un code linéaire de dimension trois où trois coordonnées quelconques suffisent à reconstruire le message ?** — Discipline : codes (codes MDS, stockage réparti). Justification : le déterminant de Vandermonde des colonnes $(1,t,t^2)$, non nul pour trois étiquettes distinctes, est le point de départ de M1 ; il dit exactement que toute sous-matrice $3\times3$ de la matrice génératrice formée de ces colonnes est inversible, donc que le code est MDS (code de Reed–Solomon de dimension trois). Valable sur un corps fini avec au plus autant de colonnes que d’éléments du corps, plus un.

### openai-math-047
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-047.md

## Questions de transfert

- **Comment montrer qu’une hypersurface définie par des polynômes ne porte aucun champ de vecteurs polynomial non nul dont le flot soit polynomial en temps et compatible avec une graduation donnée ?** — Discipline : dynamique (flots polynomiaux, actions du groupe additif). Justification : une dérivation localement nilpotente est exactement le générateur d’un flot $\exp(tD)$ polynomial en $t$ ; M1 exclut par un argument de rigidité des poids toute telle dérivation non nulle de décalage $q\le0$ dont le carré annule l’élément $v$. Ce que l’on transporte est la méthode de comptage des poids sur un anneau gradué, pas un critère général : la remarque 5.3 montre que l’exclusion tombe pour un décalage positif.
- **Si un changement de variables polynomial inversible fait d’un polynôme une variable après l’ajout d’une indéterminée auxiliaire, peut-on conclure que c’en était déjà une sans elle ?** — Discipline : calcul formel (reconnaissance des variables d’un anneau de polynômes). Justification : M1 fournit un polynôme explicite $H$ de $\mathbb C[p,s,u,F,J]$ qui fait partie d’un système de coordonnées de l’anneau augmenté d’une variable $w$ et d’aucun système de coordonnées de l’anneau initial. Un test effectué après stabilisation ne se redescend donc pas ; le contre-exemple vaut sur les complexes, en dimension quatre et plus.

### openai-math-041
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-041.md

## Questions de transfert

- **Pour un système hamiltonien complètement intégrable algébrique sur une variété symplectique holomorphe compacte, quel espace parcourent les valeurs simultanées des intégrales premières ?** — Discipline : dynamique (systèmes intégrables). Justification : une fibration à fibres lagrangiennes est la donnée géométrique d’un système intégrable, les fibres jouant le rôle des tores de Liouville ; M1 affirme que, si l’application est projective, surjective, à fibres connexes et la variété symplectique holomorphe irréductible, l’espace des valeurs est l’espace projectif $\mathbb P^n$. Rien ne passe aux systèmes intégrables réels ou non compacts.
- **Quand une seule classe de cohomologie de carré nul suffit-elle à produire une fibration en tores lagrangiens, comme le demande l’image géométrique de la symétrie miroir ?** — Discipline : physique mathématique (symétrie miroir, conjecture SYZ). Justification : M2 démontre la semi-amplitude d’un fibré dont la classe est non nulle, de carré nul pour la forme de Beauville–Bogomolov–Fujiki et dans l’adhérence du cône kählérien, ce qui fournit la fibration lagrangienne. Le transport est limité aux variétés kählériennes compactes symplectiques holomorphes irréductibles ; il ne concerne pas les variétés de Calabi–Yau générales visées par la conjecture SYZ d’origine.

### openai-math-068
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-068.md

## Questions de transfert

- **Le nombre de façons de colorier des sommets avec $y$ couleurs en évitant des combinaisons interdites est-il un polynôme en $y$, et comment en obtenir les coefficients ?** — Discipline : combinatoire et graphes (polynômes de comptage du type chromatique). Justification : la fiche code chaque contrainte comme une face interdite du cube dilaté ; une intersection cohérente fixant $r$ coordonnées contient exactement $(m+1)^{n-r}$ points, et l’inclusion-exclusion regroupée par fixations identiques donne un polynôme en $y=m+1$, vérifié sur deux témoins par énumération directe. Le transport tient quand chaque interdiction fixe des coordonnées à des valeurs précises, comme ici aux valeurs extrêmes $0$ et $m$, et le nombre d’intersections peut croître exponentiellement.
- **Comment varie le nombre de solutions entières d’un système d’inégalités linéaires à coefficients rationnels quand on multiplie le second membre par un entier ?** — Discipline : optimisation (programmation en nombres entiers). Justification : le lemme 2.1 de M2 compte, avec un poids polynomial, les points entiers d’un polytope rationnel fermé dilaté et obtient un polynôme sur les multiples d’une période $a$, en sommant les faces par inclusion-exclusion. Le résultat est un quasi-polynôme : la formule n’est polynomiale que sur les dilatations suffisamment divisibles, sauf si les sommets sont entiers.

### openai-math-131
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-131.md

## Questions de transfert

- **Comment produire des réseaux aléatoires de référence, uniformes parmi tous les graphes simples ayant exactement la même suite de degrés, pour tester si un motif observé dans un réseau réel est significatif ?** — Discipline : science des réseaux et statistique (modèles nuls). Justification : M1 démontre que la chaîne d’échanges de deux arêtes atteint une distance en variation totale d’au plus $1/4$ de la loi uniforme en au plus $2n^8$ pas pour toute suite de degrés réalisable, et donne un tirage exactement uniforme en temps moyen polynomial. Le transport exige des graphes simples non orientés où toute paire de sommets est permise ; il ne couvre ni les graphes bipartis à marges fixées ni les réseaux avec arêtes interdites.
- **Dans une simulation Monte Carlo d’un modèle de type glace, des mouvements locaux portant sur quatre liaisons suffisent-ils à visiter toutes les configurations qui respectent la règle de deux entrées et deux sorties ?** — Discipline : physique statistique. Justification : la fiche exhibe, sur le réseau de glace de période 4 sans aucun carré, deux orientations valides sous la même observation alors qu’aucun échange de quatre liaisons n’est possible, donc une chaîne figée ; le mouvement correct retourne un cycle orienté de liaisons libres, et une liaison peut changer de sens exactement si un tel cycle la contient. Le constat est une non-ergodicité vérifiée sur ce réseau précis ; la vitesse de mélange des mouvements par cycles n’est pas établie.

### openai-math-231
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-231.md

## Questions de transfert

- **Comment vérifier rapidement qu’un réseau de relations « allié » ou « adversaire » entre personnes est équilibré, c’est-à-dire partageable en deux camps cohérents ?** — Discipline : graphes (graphes signés, analyse des réseaux sociaux). Justification : la fiche reprend de M1 l’élimination par cycles fondamentaux, valable modulo deux : on fixe un état par composante, on propage sur une forêt couvrante, puis chaque arête restante se teste seule en comparant sa marque à la somme des marques du chemin d’arbre. Le transport vaut exactement pour des relations d’égalité ou d’opposition ; une contrainte binaire plus générale sort de ce calcul de parité.
- **Un processus ponctuel déterminantal invariant par translation sur un réseau ou un groupe discret, comme ceux des fermions libres, peut-il être simulé par une règle équivariante appliquée à des bruits indépendants attachés aux sites ?** — Discipline : physique statistique et processus ponctuels. Justification : le théorème 1.3 et le corollaire 1.4 de M1 affirment que toute loi binaire fortement Rayleigh invariante sur un groupe dénombrable, en particulier toute loi déterminantale invariante à noyau de contraction positive autoadjointe, est un facteur de variables indépendantes. La règle peut dépendre de la loi et aucun rayon de lecture fini n’est garanti, ce qui empêche d’en tirer un algorithme local.

### openai-math-165
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-165.md

## Questions de transfert

- **Dans un plan factoriel à deux facteurs, quel contraste mesure l’interaction en éliminant exactement tous les effets principaux additifs des lignes et des colonnes ?** — Discipline : statistique (plans d’expériences, analyse de variance). Justification : l’identité rectangulaire utilisée dans la preuve du lemme 3.2 de M2, $H_{00}-H_{01}-H_{10}+H_{11}$, annule toute contribution de la forme $r_i+c_j$ et ne garde que le terme croisé, celui de $x_1x_2$ dans la fiche. Le transport vaut pour un tableau $2\times2$ où le modèle sépare effets additifs et interaction ; sur $\mathbf F_2$ la même identité devient un XOR.
- **Combien de croisements de pistes sont inévitables quand on câble dans un seul plan un réseau où chaque processeur est relié à tous les autres, ou chaque élément d’un groupe à chaque élément d’un autre ?** — Discipline : conception de circuits (implantation VLSI). Justification : M1 et M2 donnent la valeur exacte du nombre de croisements de $K_n$ et de $K_{m,n}$ pour tout dessin plan à arcs simples et croisements propres, avec des tracés explicites qui atteignent la borne (deux demi-plans, deux axes perpendiculaires). Le transport suppose un câblage sur une seule couche où chaque croisement compte ; il ne dit rien des implantations à plusieurs couches ni de l’aire.
- **Dans une famille de paires de matrices réelles où chaque différence $X_i-Y_i$ est inversible, quelle somme minimale des rangs des différences croisées $X_i-Y_j$ est garantie ?** — Discipline : algèbre linéaire. Justification : le lemme 2.1 de M2 borne $\sum_{i,j}\dim(U_i\cap V_j)$ par $\lfloor m^2/4\rfloor N$ dès que $U_i\cap V_i=\{0\}$, avec constante atteinte, et le corollaire 2.3 en déduit $\sum_{i\ne j}\operatorname{rang}(X_i-Y_j)\ge 2d_md$. L’énoncé est établi sur les réels ; son extension à d’autres corps n’est pas affirmée par la fiche.

### openai-math-278
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-278.md

## Questions de transfert

- **Si aucun plan réalisable ne peut satisfaire plus de sept des huit demandes, quelle garantie de service minimale une politique tirée au hasard entre plusieurs plans peut-elle offrir à chaque demande ?** — Discipline : recherche opérationnelle (politiques randomisées, fiabilité). Justification : la fiche borne l’occupation de chaque configuration par une capacité puis prend l’espérance, d’où $\sum_i p_i\le7$ quelles que soient les dépendances, donc une probabilité minimale d’au plus $7/8$ ; le mélange uniforme des huit plans qui manquent chacun une seule demande atteint $7/8$. Le transport demande une borne de capacité vraie pour chaque configuration ; l’inégalité ne dit pas si des marges données sont réalisables.
- **Une fonction positive donnée peut-elle être l’état fondamental d’un opérateur de Schrödinger dont le potentiel appartient à une classe d’intégrabilité fixée, compte tenu de sa vitesse de décroissance à l’infini ?** — Discipline : analyse (problèmes inverses spectraux). Justification : M1 identifie le seul potentiel possible, $V=\Delta g/(2g)$ pour l’orbitale positive $g$, puis montre que l’appartenance à $L^{3/2}+L^\infty$ imposerait une décroissance de la trace plane de $g$ plus rapide que $e^{-kp}$, contredite par la minoration de la densité. Ce qui se transporte est le schéma « classe du potentiel contre vitesse de décroissance » ; les estimations de M1 sont propres à leur molécule à deux noyaux et à couplage petit.

### openai-math-233
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-233.md

## Questions de transfert

- **À partir d’échantillons uniformes des solutions d’un système de contraintes entre variables binaires, comment détecter quelles paires de variables sont forcées à être égales ?** — Discipline : statistique (inférence à partir d’échantillons). Justification : le lemme 3.1 de M1, repris dans la fiche, dit qu’une fois les contraintes réduites à des égalités par composante, chaque classe libre porte un bit uniforme indépendant ; la moyenne du produit $(-1)^{x}(-1)^{y}$ vaut alors $1$ pour deux variables d’une même classe et $0$ sinon. Le transport exige que les contraintes soient de pures égalités : la fiche montre qu’avec une implication restante la moyenne peut être nulle alors qu’un couple de valeurs est impossible.

### 2026-11-28-glace-quatrieme-coupe
Chemin de la note (copie) : /tmp/session - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe.md

## Questions de transfert

- **Dans un réseau où chaque nœud doit avoir autant de liens entrants que sortants, quels sens imposés à l’avance rendent impossible la complétion, alors que chaque nœud pris isolément semble encore satisfaisable ?** — Discipline : optimisation (flots dans les réseaux). Justification : toute orientation complète fait traverser chaque coupe autant de fois dans chaque sens, donc prescrire plus de la moitié des liaisons d’une coupe dans le même sens est infaisable, et ce certificat échappe aux contrôles locaux ; la fiche établit par énumération exhaustive que, sur ce réseau de seize sommets et jusqu’à cinq prescriptions, la propagation locale plus les quatre coupes de coordonnées détectent toutes les impossibilités. Au-delà de cinq prescriptions ou sur un autre réseau, d’autres coupes peuvent être nécessaires.
- **Dans une machine parallèle câblée en hypercube de dimension quatre, quels groupes de processeurs n’ont pas plus de huit liens vers le reste de la machine ?** — Discipline : informatique (réseaux d’interconnexion). Justification : la démonstration de la fiche classe les coupes de $Q_4$ de frontière au plus huit : le plus petit côté a au plus quatre sommets, ou bien c’est une moitié définie par une coordonnée, avec huit sommets et huit liens de bord. Le résultat est établi pour $Q_4$ et ce seuil ; il repose sur le comportement isopérimétrique des arêtes de l’hypercube et ne se transporte pas tel quel à d’autres dimensions ou d’autres seuils.

### openai-math-286
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-286.md

## Questions de transfert

- **Un opérateur borné sur un espace de suites, qui commute avec une famille de symétries agissant par permutation des indices, peut-il avoir des coefficients non nuls le long d’orbites infinies de ces symétries ?** — Discipline : analyse harmonique (opérateurs invariants, représentations). Justification : la fiche isole l’argument de M2 : le transport unitaire garde constante la norme d’un bloc sur toute l’orbite, la somme des carrés de ces normes sur une ligne est finie, donc les blocs portés par une orbite infinie du stabilisateur sont nuls. Le transport exige l’invariance exacte des coefficients le long des orbites et la sommabilité des carrés d’une ligne ; il ne dit rien des orbites finies, comme le montre le cas fini du cycle 15.

### openai-math-301
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-301.md

## Questions de transfert

- **Comment coder des contraintes dures par des pénalités, de sorte que la somme des pénalités soit nulle exactement sur les points qui satisfont toutes les contraintes et qu’une simple addition teste l’inclusion entre deux ensembles admissibles ?** — Discipline : optimisation (fonctions indicatrices, contraintes dures dans les modèles à facteurs). Justification : le poids $\tau_I$ de M1 vaut zéro sur l’idéal et l’infini ailleurs ; la somme de deux tels poids s’annule sur l’intersection des supports, et $I\subseteq J$ équivaut à $\tau_I+\tau_J=\tau_I$, comme le recalcule la fiche sur les huit triplets. Le transport ne concerne que cette arithmétique à deux valeurs $\{0,\infty\}$ ; le théorème de classification par le cône des traces n’a pas d’analogue dans ce cadre.

### openai-math-356
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-356.md

## Questions de transfert

- **Une borne de semi-concavité qu’on ne sait vérifier qu’en moyenne, contre des fonctions test, reste-t-elle vraie le long de chaque plus court chemin d’un espace métrique, y compris d’un chemin trop mince pour être vu par la mesure ?** — Discipline : optimisation (convexité géodésique sur des espaces métriques mesurés, flots de gradient). Justification : le théorème de M2 donne $(F\circ\sigma)''\le\ell^2(G\circ\sigma)$ au sens des distributions pour chaque géodésique minimisante, à partir de la borne faible sur la hessienne ; la preuve concentre les mesures de départ et d’arrivée dans des boules qui rétrécissent et utilise l’unicité du plus court chemin entre deux points intérieurs. Le transport exige un espace $\mathrm{RCD}(K,N)$ de support plein avec $N$ fini, $F$ bornée lipschitzienne et $G$ bornée continue.

### openai-math-198
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-198.md

## Questions de transfert

- **Pour savoir si plusieurs contraintes de parité qui portent sur un même bit ou un même qubit partagé peuvent être satisfaites ensemble, faut-il multiplier leurs projecteurs avant de sommer sur la variable partagée ?** — Discipline : information quantique (codes stabilisateurs) et codes. Justification : la fiche reprend de M1 les projecteurs $(1+(-1)^b)/2$, qui commutent ; la somme sur l’état partagé du produit compte exactement les témoins communs, alors que sommer chaque contrainte séparément garde deux témoins incompatibles, comme le montre le mot 0101 vérifié par énumération. Le transport demande des involutions qui commutent, ce qui est le cas des parités diagonales et des stabilisateurs d’un même code ; pour des projecteurs qui ne commutent pas, le produit n’est plus un projecteur.

### openai-math-253
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-253.md

## Questions de transfert

- **Comment calculer le ET de plusieurs conditions avec un programme qui ne garde en mémoire qu’une permutation de cinq objets et se contente de composer des permutations choisies selon les bits lus ?** — Discipline : informatique théorique (programmes de branchement de largeur bornée). Justification : l’identité de M1 $[g_U,h_V]=[g,h]_{U\cap V}$ dit qu’un commutateur de permutations conditionnelles agit exactement sur l’intersection des conditions, et la fiche itère ce calcul avec $g=(1\,2\,3)$, $h=(3\,4\,5)$, $t=(2\,4\,5)$ pour isoler une intersection triple ; c’est le mécanisme qui sous-tend le théorème de Barrington. Il faut des permutations dont les commutateurs itérés restent non triviaux, ce qui exige au moins cinq étiquettes : sur un groupe résoluble, les commutateurs itérés finissent par s’annuler.
- **Comment réaliser une opération doublement contrôlée en n’utilisant que des opérations contrôlées par une seule condition ?** — Discipline : informatique quantique (synthèse de circuits). Justification : la même identité vaut pour tout groupe : le commutateur d’une opération $g$ contrôlée par $U$ et d’une opération $h$ contrôlée par $V$ est l’opération $[g,h]$ contrôlée par $U\cap V$, puisque chaque facteur se compose avec son inverse dès qu’une condition échoue. Le transport demande deux opérations qui ne commutent pas, et l’on obtient le commutateur $[g,h]$ contrôlé, pas une opération prescrite à l’avance.

### openai-math-206
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-206.md

## Questions de transfert

- **Une table de données sur plusieurs attributs est-elle déterminée par ses projections sur les paires d’attributs, ou une contrainte entre trois attributs peut-elle rester invisible dans toutes les paires ?** — Discipline : bases de données (décomposition des relations). Justification : le lemme 2.5 de M2 reconstruit à partir des paires de coordonnées les blocs diagonaux d’un sous-groupe de $T^I$ à projections surjectives, lorsque $T$ est simple non abélien ; la fiche montre que la reconstruction échoue sans cette hypothèse, puisque la relation de parité $\{000,011,101,110\}$ a ses trois projections binaires pleines. Le transport positif ne vaut que pour des relations qui sont des sous-groupes d’une puissance d’un groupe simple non abélien.
- **Une marche aléatoire sur une grille torique $p\times p$ dont les pas sont tirés dans un ensemble fixé visite-t-elle tous les sites, et sinon quelles régions reste-t-elle confinée à visiter ?** — Discipline : probabilités (irréductibilité des marches aléatoires). Justification : la fiche établit que les composantes du graphe des translations par les pas sont exactement les classes $x+U$, où $U$ est le sous-espace engendré par les pas, ce qui se vérifie sur la grille modulo 5 ; la marche est donc irréductible exactement quand les pas engendrent le plan. Le transport vaut pour $p$ premier, où sous-groupe et sous-espace coïncident ; la vitesse de mélange n’est pas abordée.

### 2026-11-28-quigley-minimum-largeur-quatre
Chemin de la note (copie) : /tmp/session - Constatations du laboratoire/2026-11-28-quigley-minimum-largeur-quatre.md

## Questions de transfert

- **Un solveur de contraintes qui n’apprend que des interdictions portant sur au plus quatre variables, obtenues en combinant deux interdictions déjà connues, doit-il en apprendre au moins une par sous-problème quand l’incohérence est répartie entre plusieurs sous-réseaux sans variable commune ?** — Discipline : programmation par contraintes (apprentissage d’interdictions). Justification : le critère de la fiche dit que si des affectations partielles isolent $r$ résidus aux variables libres disjointes, dont aucun n’est réfuté par la clôture en largeur trois, toute réfutation de largeur au plus quatre emploie au moins $r$ clauses quaternaires distinctes, car une restriction supprime ou raccourcit chaque clause. Le transport vaut seulement si le raisonnement du solveur s’écrit comme une résolution binaire sans affaiblissement plafonnée à quatre ; l’égalité exige en plus une construction qui atteint $r$.

### openai-math-242
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-242.md

## Questions de transfert

- **Comment modéliser une disjonction de cas dans un programme en nombres entiers pour que chaque solution du problème d’origine corresponde à une seule solution du modèle, sans liberté parasite sur les variables des cas inactifs ?** — Discipline : optimisation (modélisation disjonctive, symétries des modèles). Justification : le lemme 2.2 de M1 n’active qu’un sélecteur $e_i$, impose $e_iF=0$ pour chaque équation du cas $i$ et $(1-e_i)z=0$ pour chaque variable propre à ce cas, si bien qu’une branche inactive n’a qu’un remplissage ; la fiche l’applique pour fixer un seul pivot par ligne. Le transport demande des cas mutuellement exclusifs et des variables propres à chaque cas ; il préserve le nombre de solutions, pas la qualité de la relaxation continue.
- **Peut-on traduire l’acceptation par une machine en existence d’une solution entière d’une équation, de façon que le nombre de solutions soit exactement un pour chaque entrée acceptée et zéro sinon ?** — Discipline : informatique théorique (réductions qui préservent le nombre de témoins). Justification : M1 fournit cette traduction pour tout ensemble récursivement énumérable, en imposant toutes les valeurs auxiliaires par le déterminisme du calcul, l’horloge et le premier arrêt, puis en fusionnant les équations par une somme de carrés. Les témoins ont une taille non bornée en fonction de l’entrée : la construction ne fournit pas de réduction en temps polynomial qui préserve le nombre de solutions.

### openai-math-022
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-022.md

## Questions de transfert

- **Quand des événements sont dépendants, à quelle condition la divergence de la somme de leurs probabilités garantit-elle que presque sûrement une infinité d’entre eux se produisent ?** — Discipline : probabilités (lemme de Borel–Cantelli pour des événements dépendants). Justification : la preuve de M1 construit, sur des blocs finis, une somme pondérée d’indicatrices dont elle contrôle le second moment, ce qui empêche un ensemble de mesure positive d’éviter tous les événements tardifs malgré leurs chevauchements. Ce qui se transporte est ce schéma de second moment, qui demande que les recouvrements par paires restent comparables au carré de la masse ; les estimations arithmétiques qui l’établissent ici sont propres aux intervalles autour des fractions décalées.
- **Connaître combien de capteurs couvrent chaque zone en moyenne et combien de paires de capteurs se chevauchent suffit-il pour savoir si une zone reste entièrement non couverte ?** — Discipline : probabilités appliquées (fiabilité, inégalités de Bonferroni). Justification : la fiche exhibe deux couvertures de vingt mots ayant les mêmes huit comptes simples et les mêmes vingt-huit comptes par paires, donc les mêmes $\sum X=29$ et $\sum X^2=49$, alors que l’une laisse un point découvert et l’autre aucun ; seule l’intersection triple les distingue. Le contre-exemple est fini et exact ; il montre qu’il faut des informations d’ordre supérieur, sans dire lesquelles suffisent en général.

### openai-math-005
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-005.md

## Questions de transfert

- **Comment certifier qu’un grand déterminant à coefficients rationnels est non nul sans le calculer en arithmétique exacte ?** — Discipline : calcul formel (certificats de non-nullité). Justification : la fiche reproduit le certificat fini de M1 en recalculant modulo 101 trois matrices de côté 48 et en trouvant des déterminants non nuls modulo 101 ; si les dénominateurs des coefficients sont premiers à $p$, un déterminant non nul modulo $p$ est non nul sur les rationnels. Le test ne prouve rien dans l’autre sens : un résidu nul modulo $p$ ne dit pas que le déterminant est nul.
- **Quelle précision numérique suffit pour décider le signe d’une expression dont on sait qu’elle est rationnelle avec un dénominateur contrôlé ?** — Discipline : géométrie algorithmique (prédicats exacts, bornes de séparation). Justification : la contradiction de M1 repose sur le fait qu’un rationnel non nul dont les facteurs premiers du dénominateur sont contrôlés ne peut pas être plus petit qu’une borne explicite ; une estimation qui le place sous cette borne force donc sa nullité. Seul ce principe se transporte : il demande une borne sur le dénominateur, et les estimations intégrales des moments de M1 sont propres à la constante de Catalan.

### 2026-12-03-resolution-stepanov-bombieri
Chemin de la note (copie) : /tmp/session - Constatations du laboratoire/2026-12-03-resolution-stepanov-bombieri.md

## Questions de transfert

- **Comment décoder un code de Reed–Solomon quand plus de la moitié de la distance minimale des symboles reçus est erronée, en listant tous les messages proches ?** — Discipline : codes (décodage en liste). Justification : le ressort de Stepanov est de choisir par algèbre linéaire, avec plus d’inconnues que de contraintes, un polynôme non nul qui s’annule avec une multiplicité élevée en chaque point voulu, puis de comparer le nombre de zéros comptés avec multiplicité au degré ; l’interpolation avec multiplicités du décodage de Guruswami–Sudan applique ce bilan aux points reçus, et un message qui coïncide sur assez de positions donne trop de zéros pour un polynôme non nul. Le transport utilise la version à dérivées de Hasse de Stepanov, valable sur tout corps ; l’astuce de Bombieri par les puissances $p$-ièmes et le Frobenius n’y sert pas.
- **Un ensemble de points d’un espace vectoriel sur un corps fini qui contient une droite entière dans chaque direction peut-il être beaucoup plus petit que l’espace ?** — Discipline : combinatoire (géométrie combinatoire sur les corps finis, problème de Kakeya). Justification : la fiche note que le schéma « espace de polynômes plus grand que ses contraintes, donc un polynôme non nul de bas degré qui s’annule sur l’ensemble » est celui de la méthode polynomiale : si l’ensemble était petit, un tel polynôme existerait, et sa restriction à chaque droite de l’ensemble aurait plus de zéros que son degré. Le bilan de degrés ne vaut que sur un corps fini et pour des polynômes ; la fiche le classe comme inférence et non comme résultat lu dans les sources.

### openai-math-150
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-150.md

## Questions de transfert

- **Dans un réseau d’agents placés sur une grille torique $p\times p$, qui moyennent leurs valeurs avec des voisins décalés selon quelques pas fixés, quels désaccords persistent indéfiniment ?** — Discipline : systèmes répartis et automatique (protocoles de consensus). Justification : la fiche transporte l’élimination des modes de M1 : une translation de pas $s$ multiplie le mode de fréquence $k$ par $e^{2\pi i(k\cdot s)/p}$, donc une configuration invariante ne garde que les modes avec $k\cdot s\equiv0\pmod p$ pour tous les pas, et seul le mode constant survit si les pas engendrent le plan (vérifié sur $p=11$). Pour une moyenne à poids positifs, ces modes sont exactement ceux de valeur propre un ; le transport suppose $p$ premier et ne chiffre pas la vitesse de convergence.
- **Dans une cavité triangulaire dont un angle est un multiple irrationnel de $\pi$, les états propres d’une onde ou d’une particule quantique se répartissent-ils uniformément dans la cavité et sur son bord ?** — Discipline : physique (chaos quantique). Justification : M2 déduit de l’ergodicité du billard, obtenue en annulant tous les modes angulaires non constants par la rotation de $2\alpha$ autour du sommet irrationnel, l’ergodicité quantique pour le laplacien de Dirichlet ou de Neumann, à l’intérieur et au bord. La conclusion vaut le long de sous-suites de densité un, pas pour toutes les fonctions propres, et le théorème ne donne aucune vitesse.

### openai-math-149
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-149.md

## Questions de transfert

- **Dans un modèle de réseau biochimique où chaque réaction peut être défaite par une chaîne d’autres réactions, aucune molécule ne finit-elle par disparaître ou par s’accumuler sans limite, avec des bornes communes à toutes les conditions initiales de même composition conservée ?** — Discipline : biologie des systèmes. Justification : M2 enferme chaque trajectoire d’un système à action de masse faiblement réversible dans un polytope compact invariant de l’orthant positif, et M1 donne pour chaque classe un même compact atteint en temps fini, d’où des bornes $\varepsilon_P,\varepsilon_P^{-1}$ communes. Le transport exige la cinétique d’action de masse à taux constants positifs et la réversibilité faible ; le temps d’entrée dépend du départ.
- **Comment décomposer le travail total d’un flot sur un réseau, mesuré par les différences de potentiel le long des arcs, en flux nets traversant une suite de coupes de niveau ?** — Discipline : optimisation (flots et coupes). Justification : l’identité du lemme 3.1 de M2, $\sum_e f_e(a(t)-a(s))=\sum_j(\alpha_{j+1}-\alpha_j)Q_j$, résulte d’un simple regroupement fini des écarts franchis par chaque arc et vaut pour tout graphe orienté fini, tous niveaux et tous flux. La fiche l’emploie pour retrouver qu’une région de glace ne peut être équilibrée ; le signe du bilan exige en revanche les inégalités de domination de M2, impossibles avec des poids tous égaux.

### openai-math-239
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-239.md

## Questions de transfert

- **Quand peut-on reconstruire exactement une grande matrice symétrique de rang faible à partir de quelques-unes de ses colonnes et du petit bloc carré qu’elles découpent sur la diagonale ?** — Discipline : analyse numérique et apprentissage (approximation de Nyström, décompositions CUR). Justification : le lemme 2.2 de M1 assure qu’une matrice symétrique de rang $r$ sur un corps possède un mineur principal inversible d’ordre $r$ ; pour un tel choix d’indices $J$, la fiche vérifie la reconstruction exacte $Q=Q_{:,J}(Q_{J,J})^{-1}Q_{J,:}$. Le transport est exact pour un rang exactement $r$ et un mineur principal bien choisi ; pour une matrice seulement proche du rang $r$, il ne donne qu’une approximation dont la qualité n’est pas contrôlée ici.
- **Pour une fonction de hachage linéaire sur des mots binaires, quelle est la probabilité que deux entrées tirées indépendamment donnent la même empreinte, et comment certifier ce taux ?** — Discipline : cryptographie (hachage linéaire). Justification : la fiche montre que l’empreinte $y+Q_{I,:}t$ d’une translation uniforme $t$ est uniforme sur un espace affine de dimension $s=\operatorname{rang}Q_{I,J}$, d’où une probabilité de collision exactement $2^{-s}$, le rang étant certifié par un mineur principal inversible et la reconstruction ; l’énumération des 64 matrices du contrôle fini le confirme. Le calcul vaut pour une application affine sur $\mathbb F_2$ et des entrées uniformes indépendantes ; il ne dit rien d’une loi d’entrée non uniforme.

### openai-math-213
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-213.md

## Questions de transfert

- **Sur un réseau de contacts infini et régulier où chaque lien transmet une infection indépendamment avec la même probabilité, une épidémie peut-elle se propager indéfiniment quand cette probabilité vaut exactement le seuil épidémique ?** — Discipline : épidémiologie (modèles de propagation sur réseau). Justification : M2 démontre que, sur tout graphe infini, connexe, localement fini et quasi-transitif avec $p_c<1$, la percolation indépendante des liaisons n’a presque sûrement aucun amas infini au seuil ; une épidémie à transmissions indépendantes par lien se lit comme cette percolation. Le transport exige l’indépendance des transmissions, un réseau infini quasi-transitif et des liens (pas des individus) aléatoires hors de $\mathbb Z^3$, où M1 traite aussi les sites ; il ne dit rien des réseaux finis.
- **Dans un réseau où chaque nœud a au plus quatre liens, combien de transmissions sans conflit, c’est-à-dire sans nœud commun, peut-on garantir parmi $m$ liens candidats ?** — Discipline : algorithmique (couplages, ordonnancement de transmissions). Justification : le lemme 3.1 de M1 retient un lien puis écarte tous ceux qui touchent ses extrémités, au plus sept liens choix compris en degré quatre, et garde ainsi au moins $m/7$ liens deux à deux disjoints. C’est une garantie minimale de la méthode gloutonne : la fiche note que sur un bord de quatorze liaisons elle ne garantit que deux liens alors que huit existent.

### openai-math-122
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-122.md

## Questions de transfert

- **Combien de lectures d’un même brin d’ADN, dont chacune a perdu au hasard certaines bases sans indiquer lesquelles, faut-il pour reconstituer la séquence d’origine quelle qu’elle soit ?** — Discipline : biologie computationnelle (stockage et séquençage de l’ADN). Justification : M2 et M1 donnent un nombre de copies et un temps quasipolynomiaux en la longueur pour un taux de conservation fixé connu (polynomiaux si le taux de suppression est au plus $n^{-\varepsilon}$), par un décodeur qui prolonge le préfixe grâce à des statistiques séparant deux candidats dès leur premier désaccord ; M3 montre qu’à taux fixé aucun nombre polynomial de copies ne suffit au pire cas. Le transport suppose des suppressions seules, indépendantes, de taux identique et connu, sans insertions ni substitutions.
- **Comment retrouver l’unique enregistrement binaire disparu d’une liste connue en ne comparant que des sommes par colonne ?** — Discipline : codes et stockage (sommes de contrôle). Justification : la fiche montre que si $R=T\setminus\{z\}$, la différence des deux mesures de comptage est la masse unité en $z$, donc $z_i=C_i(T)-C_i(R)$ pour chaque colonne, ce qu’une énumération vérifie sur les 192 cas à quatre ports. Le procédé suppose qu’il manque exactement un enregistrement : la fiche donne une modification hors promesse qui reproduit les mêmes sommes, d’où la nécessité d’un contrôle d’égalité après réparation.
- **Combien d’enregistrements faut-il sonder au hasard, un par un, pour détecter avec probabilité deux tiers qu’un seul élément manque dans une collection de $N$ éléments connus ?** — Discipline : statistique (audit par sondage). Justification : la fiche démontre, par un argument d’indiscernabilité repris de M3, que le budget optimal de requêtes adaptatives aléatoires est $\lceil N/2\rceil$ pour la seule décision « intact ou amputé » avec succès au moins $2/3$ sur chaque entrée, et l’atteint par sondage de $\lceil N/2\rceil$ éléments distincts suivi d’une réponse aléatoire. Le seuil vaut pour des requêtes d’appartenance individuelles et une omission au plus ; localiser l’élément manquant est une exigence supplémentaire.

### openai-math-118
Chemin de la note (copie) : /tmp/session - Veille OpenAI Math/openai-math-118.md

## Questions de transfert

- **Dans un problème de découpe de barres de longueur fixe, arrondir à l’entier supérieur la valeur du programme linéaire par motifs de découpe, puis ajouter une barre, suffit-il toujours à obtenir le nombre optimal de barres ?** — Discipline : recherche opérationnelle (découpe et chargement). Justification : le programme linéaire de configurations de M1 est celui des motifs de découpe, et M1 construit pour tout entier $c$ une liste dont la valeur fractionnaire vaut exactement $B$ alors que l’optimum entier dépasse $B+c$, ce qui réfute l’arrondi supérieur augmenté d’une unité. Le contre-exemple porte sur des objets de taille supérieure à $1/6$ construits à partir d’une couverture de sommets ; il ne dit pas quel écart apparaît sur des instances industrielles typiques.

### 43-cristallographie-tomographie-et-sat
Chemin de la note (copie) : /tmp/session - Fiches de fond/43-cristallographie-tomographie-et-sat.md

## Questions de transfert

- **Comment vérifier qu’une liste de mots binaires forme exactement un code linéaire translaté, c’est-à-dire un sous-espace affine de l’espace des mots ?** — Discipline : codes (et test de propriétés). Justification : la fiche utilise le critère qu’une partie non vide de $\mathbb F_2^n$ est affine exactement quand le XOR de trois quelconques de ses mots lui appartient, et qu’un tel ensemble a pour taille une puissance de deux ; c’est ce qui écarte les branches à six mots et isole le port 4. Le contrôle de la fiche suppose la liste énumérée en entier ; il ne dit rien d’un test par échantillonnage ni de son coût sur des familles croissantes.
- **Pour un code défini par des équations de contrôle de parité disposées en cercle, connaître combien de positions partagent deux ou trois équations, ainsi que le syndrome visé, suffit-il pour savoir si ce syndrome est atteignable ?** — Discipline : codes (décodage par syndrome). Justification : la fiche exhibe sur 14 bits deux motifs $A$ et $B$ ayant les mêmes 196 recouvrements triples ancrés et le même second membre, alors que la somme des équations 0, 1, 3 et 6 de $A$ donne $0=1$ et que $B$ admet 512 solutions. Le contre-exemple est fini et ses deux motifs sont reliés par une réflexion ; il montre seulement que ce résumé ne suffit pas, l’élimination de Gauss sur les équations entières restant la méthode qui décide.

### 2026-12-07-resolution-eth-vue-comme-un-permanent-creux
Chemin de la note (copie) : /tmp/session - Constatations du laboratoire/2026-12-07-resolution-eth-vue-comme-un-permanent-creux.md

## Questions de transfert

- **Comment compter exactement les recouvrements par dimères d’un réseau biparti non planaire où chaque site n’a qu’un nombre borné de voisins, sans parcourir tous les sous-ensembles de sites ?** — Discipline : physique statistique (modèles de dimères). Justification : le nombre de recouvrements est le permanent de la matrice d’adjacence bipartie, à au plus $\Delta$ coefficients non nuls par ligne et par colonne ; le théorème 6.1 de l’exposé le calcule exactement en temps $2^{O(n(\log\log n)^2/\sqrt{\log n})}$ par déformation vers des matrices « petits blocs plus petit rang », dérivées aux points faciles et interpolation d’Hermite. Le gain n’est que sous-exponentiel, il suppose $\Delta=O(1)$, et le résultat n’est ni relu par des pairs ni vérifié ici ; pour un réseau planaire, la méthode de Kasteleyn reste polynomiale.
- **Peut-on calculer exactement une amplitude de transition de photons indiscernables dans un interféromètre dont chaque mode n’est couplé qu’à un petit nombre d’autres modes ?** — Discipline : physique quantique (optique linéaire, échantillonnage de bosons). Justification : ces amplitudes sont des permanents de sous-matrices de la matrice de diffusion ; une sous-matrice creuse à coefficients rationnels relève du théorème 6.1, avec la même interpolation depuis des points où le permanent se calcule en comptant des couleurs bloc par bloc. Le transport demande une arithmétique exacte sur des rationnels et un creux borné par ligne et par colonne, ce qui restreint fortement les interféromètres concernés, et le gain reste sous-exponentiel.
