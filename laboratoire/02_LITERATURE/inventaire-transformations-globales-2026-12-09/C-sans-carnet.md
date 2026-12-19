# Inventaire des transformations globales de P contre NP : rapport C, sans carnet

Date : 9 décembre 2026. Agent C, contexte neuf, sans carnet, sans littérature, sans recherche web. Toutes les références sont citées de mémoire et sont à vérifier ; chacune porte la mention « de mémoire, non vérifiée ». Ce rapport ne classe pas les transformations par chance de succès : l'ordre suit seulement la distance entre les branches, de l'algèbre vers l'analyse puis vers la physique.

## Questions et réponses

**Existe-t-il des reformulations entières de P contre NP que personne n'a évoquées ?**
Je propose onze transformations. Pour la plupart, une moitié du dictionnaire est classique (un théorème de traduction connu, comme celui des fonctions de Dehn ou celui de Friedman et Ko), et ce qui me paraît neuf est l'outil de la branche d'arrivée qu'on y branche. Je n'en connais aucune dont je sois sûr qu'elle soit entièrement inédite ; mes degrés de certitude vont de faible à assez fort, et je dis à chaque fois ce qui s'en approche.

**Lesquelles ont un vrai dictionnaire, et lesquelles sont des métaphores ?**
Dictionnaire exact : groupes à fonction de Dehn polynomiale (T1), graphes de Cayley des portes réversibles (T3), doctrine existentielle de Lawvere (T7), invariants spectraux symplectiques pour la décision (T5), décimation des témoins (T9). Dictionnaire à moitié (un seul sens, ou version en moyenne) : Frobenius et Lefschetz (T2), ultraproduits de Loeb (T4), h-principe (T6), sélection lipschitzienne (T8). Modèle restreint ou métaphore, dit franchement : Galois différentiel (T10), ineffectivité diophantienne (T11).

**Quelle face cachée ces transformations attaquent-elles ?**
Six hypothèses tacites communes aux approches connues, listées dans la section suivante. La plus féconde à mes yeux : on prouve la difficulté par une propriété du problème, jamais par une propriété minimisée sur tous ses encodages, et jamais par un invariant préservé par un groupe de symétries beaucoup plus gros que celui du cube booléen.

## La face cachée : ce que les approches connues supposent sans le dire

1. **Le témoin est une chaîne de bits, pas un objet géométrique.** On ne le voit jamais comme un point fixe, une intersection, un remplissage ou un état fondamental. T1, T2, T5 et T9 lèvent cette hypothèse.
2. **Les symétries admises sont celles du cube** (permutations de variables, négations, au mieux les groupes de GCT). Aucune approche n'emploie un invariant conservé par un groupe énorme qui mélange les points booléens au continu. T5 et T3 lèvent cette hypothèse.
3. **On étudie chaque longueur d'entrée séparément, l'uniformité passe après.** T1, T4 et T7 placent toutes les longueurs dans un seul objet infini : un groupe de présentation finie, un ultraproduit, une doctrine.
4. **La difficulté est une propriété du problème, pas de l'encodage minimal.** T2 et T9 définissent des invariants minimisés sur tous les encodages polynomiaux, ce qui les rend peu constructifs, donc moins exposés aux preuves naturelles.
5. **Le monde est statique : on ne déforme ni l'instance ni le vérificateur.** T5 (isotopies hamiltoniennes), T6 (homotopies de solutions formelles), T8 (raffinement de Glaeser) et T9 (flot de renormalisation) remplacent l'objet statique par un flot, dans l'esprit de Perelman.
6. **La preuve d'impossibilité doit être effective.** T11 interroge ce point par une analogie avec les théorèmes ineffectifs de Thue, Siegel et Roth.

---

## T1. Groupes de présentation finie : chercher l'invariant géométrique de la classe P

**Branche d'arrivée.** Théorie géométrique des groupes : fonctions de Dehn, cônes asymptotiques, rigidité quasi-isométrique.

**Dictionnaire (exact, et connu dans sa première moitié).** Point de départ de mémoire : Birget, Ol'shanskii, Rips et Sapir ont montré que le problème du mot d'un groupe de type fini est dans NP si et seulement si ce groupe se plonge dans un groupe de présentation finie à fonction de Dehn polynomiale, et qu'il existe un groupe de présentation finie dont le problème du mot est NP-complet.
- Une instance x devient un mot w_x de longueur polynomiale dans les générateurs d'un groupe G de présentation finie.
- Un témoin devient un diagramme de van Kampen de w_x, d'aire polynomiale.
- Un calcul en temps polynomial devient une procédure déterministe qui décide si w_x = 1, par exemple en construisant le diagramme.
- P ≠ NP devient : il existe un groupe de présentation finie à fonction de Dehn polynomiale dont le problème du mot n'est pas dans P. Sens réciproque : une fonction de Dehn polynomiale place le problème du mot dans NP, puisque le diagramme sert de certificat ; sens direct : prendre le groupe NP-complet.

**Ce que je propose au-delà.** La fonction de Dehn mesure un temps non déterministe et c'est un invariant de quasi-isométrie (à équivalence près, de mémoire). Il n'existe pas, à ma connaissance, d'invariant géométrique qui mesure le temps déterministe. Je propose deux pistes.
1. **L'invariance de P par quasi-isométrie comme critère de séparation.** Si P = NP, alors tous les groupes de présentation finie à fonction de Dehn polynomiale ont leur problème du mot dans P. La propriété « problème du mot dans P » est alors trivialement invariante par quasi-isométrie dans cette classe. Exhiber deux groupes quasi-isométriques, à fonction de Dehn polynomiale, l'un dans P et l'autre non, prouverait donc P ≠ NP. Ce critère est suffisant, pas nécessaire. Son intérêt : les théorèmes de rigidité quasi-isométrique (Schwartz, Kleiner et Leeb, Eskin, Fisher et Whyte, de mémoire) disent quels groupes sont quasi-isométriques à un groupe donné, et pourraient servir à transporter de la difficulté.
2. **Le remplissage déterministe et la sélection continue dans les cônes.** Pour les groupes hyperboliques, l'algorithme de Dehn est glouton : chaque étape est forcée localement. Je propose d'appeler remplissage déterministe une stratégie de réécriture où chaque application de relation est déterminée par le voisinage courant, et de chercher sa trace dans les cônes asymptotiques : après renormalisation, une famille de remplissages déterministes devrait donner une **sélection continue** de remplissages des lacets du cône. Si les cônes du groupe NP-complet présentent une obstruction topologique à toute sélection continue (de type Michael ou Borsuk), aucun remplissage déterministe ne s'y adapterait.

**Théorème fort de la branche d'arrivée.** Gromov, puis Papasoglu (de mémoire) : une fonction de Dehn quadratique entraîne des cônes asymptotiques simplement connexes, et des cônes simplement connexes entraînent une fonction de Dehn polynomiale. Ol'shanskii et Sapir ont calculé, de mémoire, des cônes de groupes construits à partir de S-machines.

**Étape manquante.** Un théorème d'effectivisation : « sélection géométrique de remplissages ⟹ problème du mot dans P ». Rien n'oblige un algorithme polynomial à produire des remplissages qui varient continûment après renormalisation ; il faut donc soit un lemme de régularisation des algorithmes, soit un autre invariant de quasi-isométrie situé strictement entre « Dehn polynomiale » et « problème du mot dans P ».

**Barrières.**
- Relativisation : **plausiblement évitée.** Un oracle ne s'insère pas dans une présentation finie ; la version relativisée de la construction donne des groupes à présentation infinie, où les théorèmes sur les cônes et la rigidité ne s'appliquent plus tels quels. Un argument qui utilise vraiment la présentation finie ne relativise pas automatiquement.
- Preuves naturelles : **plausiblement évitée.** La propriété porte sur un seul groupe, et l'énoncé visé est uniforme (P contre NP, pas NP contre P/poly), terrain où Razborov et Rudich ne s'appliquent pas directement.
- Algébrisation : **inconnue.**

**Degré de certitude de la nouveauté.** Faible pour l'équivalence, qui est dans l'article de 2002. Moyen pour le critère d'invariance par quasi-isométrie et pour la sélection continue dans les cônes : je n'en ai aucun souvenir, mais les auteurs ont sûrement réfléchi aux conséquences pour P contre NP.

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Birget, Ol'shanskii, Rips, Sapir, 2002, « Isoperimetric functions of groups and computational complexity of the word problem », Annals of Mathematics. Sapir, Birget, Rips, 2002, « Isoperimetric and isodiametric functions of groups », Annals of Mathematics. Gromov, 1993, « Asymptotic invariants of infinite groups ». Papasoglu, 1996, « On the asymptotic cone of groups satisfying a quadratic isoperimetric inequality », Journal of Differential Geometry. Epstein et al., 1992, « Word processing in groups » (groupes automatiques, problème du mot en temps quadratique).

---

## T2. Géométrie arithmétique : les témoins comme points fixes du Frobenius

**Branche d'arrivée.** Cohomologie étale et cristalline, formules des traces, estimations de Lang et Weil, théorème de Deligne.

**Dictionnaire (à moitié : un seul sens est exact).**
- Une instance φ (3-CNF à n variables) devient la variété V_φ ⊂ A^n sur F_2 définie par une équation par clause, (1 − ℓ_1)(1 − ℓ_2)(1 − ℓ_3) = 0 avec ¬x ↦ 1 − x, **sans** les équations x_i² = x_i.
- Un témoin devient un point F_2-rationnel de V_φ, c'est-à-dire un point fixe du Frobenius F : (x_i) ↦ (x_i²) sur V_φ(F̄_2).
- SAT(φ) ⟺ Fix(F) ≠ ∅, et #SAT(φ) = Σ_i (−1)^i Tr(F | H^i_c(V_φ ⊗ F̄_2, Q_ℓ)) par la formule de Grothendieck–Lefschetz.
- Un calcul polynomial : si la cohomologie est de dimension polynomiale et que l'action du Frobenius y est calculable, les algorithmes p-adiques de comptage (Kedlaya, Lauder et Wan, de mémoire) comptent les points en temps polynomial.
- Invariant proposé : β(φ) = minimum, sur tous les encodages polynomiaux de φ (systèmes avec variables auxiliaires, à la Tseitin, dont les points F_2-rationnels sont en bijection polynomiale avec les témoins), de la somme des nombres de Betti à support compact.
- Énoncé : si β(SAT) est polynomial et le Frobenius calculable sur cette cohomologie, alors #P ⊆ FP, donc P = NP. Par contraposée, P ≠ NP entraîne que, pour SAT, soit β est superpolynomial pour tout encodage, soit l'action du Frobenius sur une petite cohomologie est difficile. La réciproque manque : c'est un demi-dictionnaire.

**Deux raffinements.**
1. **Le p-rang.** Par Valiant et Vazirani, SAT se réduit au hasard à des instances à témoin unique, donc à la parité ⊕SAT. Or #V(F_2) mod 2 est la trace du Frobenius sur la cohomologie étale à coefficients dans F_2, que calcule la matrice de Hasse–Witt (opérateur de Cartier). P contre NP, en version probabiliste, se lit alors sur la complexité des matrices de Hasse–Witt et sur le p-rang minimal des encodages : NP ⊆ RP^{⊕P}, et ⊕P devient une question de partie unité du Frobenius.
2. **Le changement de régime, dans l'esprit d'Alpöge.** Sur F_q avec q grand, l'existence de points est réglée par la géométrie : une variété géométriquement irréductible de dimension d et de degré D possède q^d + O(D² q^{d − 1/2}) points (Lang et Weil). Le monde booléen est le régime opposé : q = 2 et n → ∞, où le terme d'erreur cohomologique écrase le terme principal. La chaîne de constructions consisterait à regrouper les variables booléennes par blocs de k bits vus comme éléments de F_{2^k} (restriction de Weil à l'envers), pour transporter une instance dans un régime où Lang et Weil décident. L'obstruction est nette : tout sous-ensemble de F_{2^k}^N est un lieu de zéros, mais de degré de l'ordre de q, ce qui annule le gain. P ≠ NP se lit alors : **aucune chaîne polynomiale d'encodages n'amène SAT dans le régime où le terme principal de Lang–Weil domine l'erreur cohomologique.**

**Théorèmes forts de la branche d'arrivée.** Formule des traces de Grothendieck–Lefschetz ; Deligne, Weil II (poids des valeurs propres) ; Katz, bornes sur les sommes de nombres de Betti ; Lang–Weil ; Ax–Katz (divisibilité 2-adique des comptes de points, liée aux pentes du Frobenius par le théorème de Mazur « Newton au-dessus de Hodge »).

**Étape manquante.** (a) Une borne inférieure sur β ou sur le p-rang qui tienne pour **tous** les encodages, alors que les bornes de Katz sont des bornes supérieures. (b) Un sens réciproque : relier un algorithme polynomial quelconque à une variété de petite cohomologie, par exemple via l'encodage de Tseitin du calcul lui-même. (c) Une notion de « degré de descente » qui rende rigoureux le changement de régime.

**Barrières.**
- Relativisation : **plausiblement évitée** si l'argument utilise les équations explicites ; un oracle n'a pas d'équation.
- Preuves naturelles : **plausiblement évitée**, car β est un minimum sur les encodages, a priori non constructif.
- Algébrisation : **la plus exposée.** Passer de F_2 à F̄_2 ou à F_{2^k} est exactement l'extension de bas degré visée par Aaronson et Wigderson. Le Frobenius et la cohomologie utilisent plus que l'accès en évaluation à l'extension, ce qui pourrait suffire ; c'est inconnu, et c'est le vrai test de la piste.

**Degré de certitude de la nouveauté.** Moyen. Le comptage de points et Chevalley–Warning sont présents en complexité ; je ne me souviens pas d'un invariant « nombre de Betti minimal sur les encodages » ni de la lecture de P ≠ NP comme impossibilité de changer de régime de Lang–Weil.

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Ben-Or, 1983, « Lower bounds for algebraic computation trees », et Björner, Lovász, Yao, 1992, « Linear decision trees: volume estimates and topological bounds » (exclus : nombres de Betti réels pour des arbres de décision, alors qu'ici il s'agit de cohomologie étale, du Frobenius et d'algorithmes). Papadimitriou, 1994, « On the complexity of the parity argument and other inefficient proofs of existence » (Chevalley–Warning dans PPA). Lang, Weil, 1954, « Number of points of varieties in finite fields », American Journal of Mathematics. Katz, 2001, « Sums of Betti numbers in arbitrary characteristic », Finite Fields and Their Applications. Kedlaya, 2001, « Counting points on hyperelliptic curves using Monsky–Washnitzer cohomology ». Lauder, Wan, 2008, « Counting points on varieties over finite fields of small characteristic ». Aaronson, Wigderson, 2009, « Algebrization: a new barrier in complexity theory ». Valiant, Vazirani, 1986, « NP is as easy as detecting unique solutions ».

---

## T3. Groupes finis : distance dans le graphe de Cayley des portes réversibles

**Branche d'arrivée.** Géométrie des groupes finis : diamètres de graphes de Cayley, expanseurs, théorie des caractères des groupes symétriques.

**Dictionnaire (exact).**
- Les portes de Toffoli, CNOT et NOT agissant sur n fils engendrent, pour n ≥ 4, le groupe alterné Alt(2^n) (de mémoire : Coppersmith et Grossman, 1975, puis la littérature sur la synthèse réversible). On note Γ_n = Cay(Alt(2^n), S_n), avec |S_n| = O(n³).
- Une fonction f : {0,1}^n → {0,1} donne l'involution π_f(x, b, z) = (x, b ⊕ f(x), z) sur n + 1 + a fils.
- Comme les ancillas doivent revenir à 0, on mesure la distance de l'identité à une **classe à gauche** : ℓ_a(f) = min longueur d'un mot σ en S tel que σ(x, b, 0) = (x, b ⊕ f(x), 0) pour tous x, b. C'est une distance dans un graphe de Schreier.
- Calcul polynomial : par Bennett (calcul, copie, décalcul) et parce que chaque porte est un circuit de taille constante, ℓ_a(f) et la taille de circuit C(f) sont polynomialement liées, avec a = O(C(f)).
- NP ⊄ P/poly ⟺ la distance, stabilisée en ancillas, de l'identité à la classe de π_{SAT_n} dans le graphe de Schreier croît plus vite que tout polynôme en n.
- Instance : une longueur n ; témoin : non représenté directement, c'est la version non uniforme de la question.

**Théorèmes forts de la branche d'arrivée.** Helfgott et Seress (diamètre quasi polynomial des graphes de Cayley de Alt(N)) ; Kassabov (Alt(N) forme une famille d'expanseurs pour des générateurs bornés) ; Liebeck et Shalev, Diaconis et Shahshahani (rapports de caractères, marches aléatoires) ; Gowers, puis Brodsky et Hoory (les circuits réversibles aléatoires sont presque k-indépendants).

**Ce que la transformation apporte.** Le nombre de mots de longueur r qui tombent dans la classe g·H vaut ⟨μ^{*r}, 1_{gH}⟩, que la transformée de Fourier sur Alt(2^{n+1+a}) décompose sur les représentations contenues dans Ind_H^G 1. Une borne inférieure sur ℓ(SAT) revient à montrer que cette somme est nulle pour r < r_0, donc à contrôler les coefficients de Fourier d'une classe **explicite** dans des représentations de dimension doublement exponentielle.

**Une impasse vérifiée en chemin.** Les quasi-morphismes et la longueur stable des commutateurs, outils classiques de borne inférieure de longueur des mots, ne servent pas ici : π_f est une involution, et un quasi-morphisme homogène s'annule sur les éléments de torsion ; dans un groupe fini parfait, tout quasi-morphisme est borné par son défaut. Pour les employer, il faudrait étudier des éléments d'ordre infini, par exemple π_f composé avec un décalage dans un groupe de type Thompson agissant sur l'espace de Cantor. Je n'ai pas de dictionnaire pour ce prolongement.

**Étape manquante.** Les outils de la branche donnent des bornes supérieures de diamètre et des bornes pour des éléments typiques. Il manque une **inégalité isopérimétrique relative** à la classe d'un élément explicite, qui sépare π_{SAT} des éléments de petite longueur.

**Barrières.**
- Relativisation : **soumise**, sauf usage fin des générateurs. Ajouter une porte oracle revient à ajouter un générateur ; un argument qui ne voit que la géométrie générique du graphe relativise.
- Preuves naturelles : **soumise** si la propriété employée est lisible dans des représentations de petite dimension, donc calculable à partir de la table de vérité ; **évitée possiblement** si elle passe par des représentations de dimension (2^n)!, que la table de vérité ne permet pas de calculer en temps 2^{O(n)}.
- Algébrisation : **inconnue.**

**Degré de certitude de la nouveauté.** Faible à moyen. Le dictionnaire est presque évident et quelqu'un l'a sans doute écrit ; je ne me souviens pas qu'on y ait branché Helfgott–Seress, Liebeck–Shalev et les graphes de Schreier pour un élément explicite.

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Barrington, 1989, « Bounded-width polynomial-size branching programs recognize exactly those languages in NC¹ ». Bennett, 1973, « Logical reversibility of computation ». Toffoli, 1980, « Reversible computing ». Coppersmith, Grossman, 1975, « Generators for certain alternating groups with applications to cryptography ». Helfgott, Seress, 2014, « On the diameter of permutation groups », Annals of Mathematics. Kassabov, 2007, « Symmetric groups and expander graphs », Inventiones. Liebeck, Shalev, 2001, « Diameters of finite simple groups: sharp bounds and applications », Annals of Mathematics. Gowers, 1996, « An almost m-wise independent random permutation of the cube ». Brodsky, Hoory, 2008, « Simple permutations mix even better ».

---

## T4. Théorie ergodique par ultraproduits : SAT et le facteur polynomial

**Branche d'arrivée.** Théorie ergodique : structure de Furstenberg–Zimmer, facteurs caractéristiques de Host et Kra, mesure de Loeb.

**Dictionnaire (à moitié : il capte une version en moyenne de P ≠ NP).**
- On fixe un ultrafiltre non principal U et une suite échantillonnable de lois μ_n sur les instances (cadre de Levin). L'espace Ω = Π_U ({0,1}^n, μ_n) reçoit la mesure de Loeb.
- Une instance devient un point de Ω ; SAT devient la partie interne A = [SAT_n].
- Calcul polynomial : les circuits internes de taille n^k (k standard) définissent des parties internes, qui engendrent la tribu B_P.
- Le groupe G, ultraproduit des groupes de renommage et de négation des variables, agit en préservant la mesure ; A et B_P sont G-invariants.
- Énoncé : A est B_P-mesurable à un ensemble nul près si et seulement si, pour tout ε > 0 standard, il existe k et des circuits de taille n^k qui coïncident avec SAT sauf sur une fraction ε, pour U-presque tout n. **SAT ∉ B_P** est donc la négation d'une approximation heuristique à toute précision constante : une forme de « NP difficile en moyenne », plus forte que P ≠ NP, et non P ≠ NP lui-même.

**Ce que la transformation apporte.** Le système (Ω, Loeb, G) admet la décomposition de Furstenberg–Zimmer relativement au facteur B_P : une partie relativement compacte (SAT approché par un nombre fini de translatés de fonctions polynomiales, donc de l'avis polynomial) et une partie faiblement mélangeante relativement à B_P (SAT pseudo-aléatoire face à P). On peut alors chercher le **facteur caractéristique de NP** : le plus petit facteur qui contrôle les corrélations multiples de 1_A avec les translatés par G, à la manière des nilsystèmes de Host et Kra.

**Théorèmes forts de la branche d'arrivée.** Théorème de structure de Furstenberg–Zimmer ; Host et Kra (facteurs caractéristiques nilpotents) ; principe de correspondance de Furstenberg ; approche d'Elek et Szegedy de la régularité des hypergraphes par ultraproduits.

**Étape manquante.** (a) Passer de la moyenne au pire cas : le minimax de Yao ramène le pire cas à des lois adaptées à chaque taille de circuit, avec des erreurs de l'ordre de 2^{−n}, que la mesure de Loeb efface. (b) Montrer qu'une partie interne précise (SAT) a une composante faiblement mélangeante non nulle, alors que les outils de la branche décrivent la structure sans dire où se trouve un ensemble donné.

**Barrières.**
- Relativisation : **soumise** probablement. L'ultraproduit se construit de la même manière avec un prédicat oracle.
- Preuves naturelles : **soumise si l'argument se finitise de façon constructive.** Le théorème de Łoś ramène tout énoncé infinitaire à des énoncés finis ; si la propriété utilisée (« mélange faible relatif ») devient finie et calculable, Razborov et Rudich s'appliquent. Un argument qui utilise vraiment l'ultrafiltre, donc non constructif, pourrait y échapper : c'est la seule raison d'espérer.
- Algébrisation : **inconnue.**

**Degré de certitude de la nouveauté.** Faible à moyen. La version finie (lemme du noyau dur d'Impagliazzo, régularité de Trevisan, Tulsiani et Vadhan) est connue, et Krajíček travaille avec des modèles non standard et des variables aléatoires. Je ne me souviens pas d'une étude du facteur caractéristique de NP sous l'action du groupe de renommage.

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Loeb, 1975, « Conversion from nonstandard to standard measure spaces and applications in probability theory ». Furstenberg, 1977, « Ergodic behavior of diagonal measures and a theorem of Szemerédi on arithmetic progressions ». Host, Kra, 2005, « Nonconventional ergodic averages and nilmanifolds », Annals of Mathematics. Elek, Szegedy, 2012, « A measure-theoretic approach to the theory of dense hypergraphs », Advances in Mathematics. Impagliazzo, 1995, « Hard-core distributions for somewhat hard problems ». Trevisan, Tulsiani, Vadhan, 2009, « Regularity, boosting, and efficiently simulating every high-entropy distribution ». Krajíček, 2011, « Forcing with random variables and proof complexity ». Seiller (vers 2015-2018, titres incertains) a proposé d'aborder la complexité par des graphages et des actions de groupes mesurées : c'est le voisin le plus proche par l'esprit.

---

## T5. Topologie symplectique : décider SAT, c'est calculer un invariant spectral

**Branche d'arrivée.** Homologie de Floer, invariants spectraux de Viterbo, Oh et Schwarz, géométrie de Hofer, codes-barres.

**Dictionnaire (exact pour la décision, à moitié pour le calcul).**
- Une variable booléenne devient un angle θ_i ∈ S¹, la valeur vraie θ = π et la valeur fausse θ = 0. On pose ℓ(θ) = (1 − cos θ)/2 ∈ [0, 1].
- Une clause devient le produit Π (1 − ℓ_j), avec ℓ_j remplacé par 1 − ℓ_j pour un littéral négatif. Une instance φ devient le polynôme trigonométrique F_φ(θ) = somme de ces produits, de taille O(m).
- **Fait clé, vérifiable à la main :** si aucune variable n'apparaît deux fois dans une même clause, F_φ est multilinéaire en (ℓ_1, …, ℓ_n). Son minimum sur [0,1]^n est donc atteint en un sommet, et min_{T^n} F_φ = minimum, sur les affectations booléennes, du nombre de clauses violées. Un témoin devient un point de minimum nul.
- SAT(φ) ⟺ min F_φ = 0 ⟺ c([pt], εF_φ) = 0, où c([pt], ·) est l'invariant spectral de la classe du point pour le hamiltonien autonome εF_φ (pour ε petit, l'invariant spectral d'une fonction autonome C²-petite vaut son minimum, au signe de convention près, de mémoire).
- C'est une forme symplectique du théorème de Friedman et Ko (le maximum d'une fonction réelle calculable en temps polynomial l'est aussi si et seulement si P = NP). La transformation ne vaut que par les outils qu'elle ouvre.

**Ce que la transformation apporte.** Les invariants spectraux sont :
1. lipschitziens pour la norme de Hofer : |c(F) − c(G)| ≤ ‖F − G‖ ;
2. invariants par conjugaison : c(F ∘ ψ) = c(F) pour tout difféomorphisme hamiltonien ψ ;
3. sous-additifs : c(a ∗ b, F # G) ≤ c(a, F) + c(b, G).

Le point 2 donne un groupe de symétries de dimension infinie, Ham, qui ne préserve pas le cube booléen et mélange les sommets avec le continu (face cachée nº 2). Cela suggère un modèle d'algorithme, le **préconditionnement symplectique** : trouver ψ, composition polynomiale de difféomorphismes élémentaires, et G facile (par exemple une somme de fonctions d'une seule variable, dont le minimum se calcule) avec ‖F_φ ∘ ψ − G‖ < ε/2. Le code-barre du module de persistance de F_φ (Polterovich et Shelukhin, de mémoire) est stable en distance de goulot et invariant par conjugaison. Si le code-barre de F_φ est loin de tous les codes-barres de fonctions faciles (qui ont une structure de Künneth), **aucun préconditionnement de ce type ne marche**. C'est une borne inférieure possible dans un modèle restreint, obtenue par un invariant qui ne voit pas le cube.

**Théorèmes forts de la branche d'arrivée.** Floer (conjecture d'Arnold, invariance par isotopie hamiltonienne) ; propriétés des invariants spectraux (Viterbo, Schwarz, Oh) ; stabilité des codes-barres (Polterovich, Shelukhin, Usher, Zhang).

**Étape manquante.** (a) Un algorithme polynomial général n'est pas un préconditionnement symplectique : le dictionnaire du calcul n'est que partiel. (b) Sur T*T^n, le hamiltonien F_φ ∘ π n'est pas à support compact : il faut troncature ou passage à une variété fermée. (c) Calculer ou borner le code-barre de F_φ, objet lui-même difficile.

**Barrières.**
- Relativisation : **plausiblement évitée pour le modèle restreint** (un oracle n'est pas un polynôme trigonométrique de petite taille) ; **inconnue** pour P contre NP entier.
- Preuves naturelles : **inconnue.** Le code-barre est une propriété de l'instance et de sa forme continue, pas de la table de vérité de SAT.
- Algébrisation : **inconnue.**

**Degré de certitude de la nouveauté.** Assez fort pour les invariants spectraux et les codes-barres appliqués à SAT avec le préconditionnement symplectique comme modèle d'algorithme. Faible pour la remarque de base, qui est Friedman–Ko.

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Ko, Friedman, 1982, « Computational complexity of real functions », Theoretical Computer Science. Floer, 1988, « Morse theory for Lagrangian intersections », Journal of Differential Geometry. Viterbo, 1992, « Symplectic topology as the geometry of generating functions », Mathematische Annalen. Schwarz, 2000, « On the action spectrum for closed symplectically aspherical manifolds ». Polterovich, Shelukhin, 2016, « Autonomous Hamiltonian flows, Hofer's geometry and persistence modules », Selecta Mathematica. Des travaux empiriques d'homologie persistante sur les paysages d'énergie de SAT existent sans doute.

---

## T6. Géométrie différentielle : le h-principe de Gromov et le lemme local algorithmique

**Branche d'arrivée.** Relations différentielles partielles : h-principe, intégration convexe, flexibilité des faisceaux.

**Dictionnaire (à moitié : il capte la part « flexible » de P, pas sa part algébrique).**
- Une instance de CSP sur un hypergraphe devient une relation différentielle R : chaque portée de contrainte e joue le rôle d'un point du fibré des jets, et la fibre au-dessus de e est l'ensemble des affectations locales qui satisfont C_e.
- Une **solution formelle** est une famille (σ_e) d'affectations locales satisfaisantes, sans accord exigé entre portées qui se chevauchent. Une **solution holonome** est une famille qui provient d'une affectation globale σ (σ_e = σ|_e). Un témoin est une solution holonome.
- Une homotopie de solutions formelles est une suite de modifications locales qui gardent chaque σ_e satisfaisante et réduisent le désaccord.
- Un calcul polynomial devient un **h-principe polynomial** : une règle calculable en temps polynomial qui déforme toute solution formelle d'une instance satisfaisable en solution holonome, en un nombre polynomial d'étapes.
- P = NP (version recherche) ⟺ 3-SAT satisfaisable admet un h-principe polynomial. Cette équivalence est presque tautologique ; le contenu est dans les correspondances qui suivent.

**Correspondances proposées.**
1. **Ampleur ↔ marge du lemme local.** L'intégration convexe corrige une direction principale à la fois, en utilisant que l'enveloppe convexe de la fibre contient la dérivée visée. L'analogue discret est le rééchantillonnage de Moser et Tardos : on corrige une contrainte violée en tirant au hasard dans sa fibre, et la condition du lemme local de Lovász (p·e·(d + 1) ≤ 1) joue le rôle de l'ampleur. **Le théorème de Moser–Tardos serait l'intégration convexe discrète.**
2. **Variété ouverte ↔ hypergraphe sans cœur.** Le h-principe de Gromov sur les variétés ouvertes passe par une compression sur un squelette de codimension positive. L'analogue est l'hypergraphe dont on peut tout effeuiller (cœur vide, largeur arborescente bornée) : les CSP acycliques se résolvent en temps polynomial (Freuder, Yannakakis), et le k-XOR-SAT aléatoire devient facile quand son 2-cœur est vide. La rigidité vivrait dans le cœur, comme pour les variétés fermées.
3. **Rigidité ↔ difficulté.** En topologie symplectique, la rigidité (Eliashberg et Gromov, C⁰-rigidité) se prouve par des capacités, invariants monotones qu'aucune déformation flexible ne peut changer. Une **capacité de CSP** serait une fonction des solutions formelles, monotone sous les modifications locales autorisées, qui sépare les solutions formelles de leur classe holonome.

**Théorèmes forts de la branche d'arrivée.** Théorème d'intégration convexe pour les relations amples ; h-principe pour les relations ouvertes invariantes par difféomorphisme sur les variétés ouvertes ; théorème de Nash–Kuiper ; théorème des faisceaux microflexibles (Gromov).

**Étape manquante.** (a) L'analogue discret de l'invariance par difféomorphisme : le groupe qui agit transitivement sur les configurations locales. **Risque identifié** : cette notion pourrait se réduire aux polymorphismes, déjà connus. La différence défendable est que l'ampleur et le caractère ouvert portent ici sur **l'instance** (sa géométrie et sa marge), pas seulement sur le gabarit de contraintes. (b) Une capacité de CSP effectivement calculable sur des instances dures.

**Barrières.** Comme théorie des algorithmes, aucune barrière ne s'applique. Pour une borne inférieure par capacité : relativisation **inconnue**, preuves naturelles **inconnue** (une capacité calculable sur la table de vérité serait exposée), algébrisation **inconnue**.

**Degré de certitude de la nouveauté.** Assez fort pour le rapprochement Moser–Tardos et intégration convexe, et pour « variété ouverte et hypergraphe sans cœur ». Je n'en ai aucun souvenir.

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Gromov, 1986, « Partial differential relations ». Eliashberg, Mishachev, 2002, « Introduction to the h-principle ». Moser, Tardos, 2010, « A constructive proof of the general Lovász Local Lemma », Journal of the ACM. Freuder, 1982, « A sufficient condition for backtrack-free search ». Yannakakis, 1981, « Algorithms for acyclic database schemes ». Sherali–Adams et la cohérence locale, ainsi que la largeur bornée des CSP (Barto, Kozik), sont les voisins exclus les plus proches.

---

## T7. Catégories : P = NP comme existence d'un adjoint

**Branche d'arrivée.** Logique catégorique : doctrines de Lawvere, triposes, topos classifiants et ponts de Caramello.

**Dictionnaire (exact).**
- Catégorie de base B : objets = types polynomialement bornés (familles uniformes {0,1}^{p(n)}), flèches = applications uniformes calculables en temps polynomial.
- Doctrine 𝒫 : à chaque objet X, l'ordre des prédicats décidables en temps polynomial sur X ; f* est la précomposition.
- Une instance devient un élément d'un objet X ; un témoin devient un élément de la fibre d'une projection π : X × W → X ; un calcul polynomial devient une flèche de B ou un élément de 𝒫(X).
- P = NP ⟺ chaque π* : 𝒫(X) → 𝒫(X × W) a un adjoint à gauche ∃_π (la condition de Beck–Chevalley est alors automatique). Pour la recherche, P = NP au sens fonctionnel ⟺ B a des images stables, ce qui en fait une catégorie régulière au sens polynomial. P = PH ⟺ 𝒫 a aussi les adjoints à droite ∀_π et devient un tripos.
- Formulation interne : la doctrine NP est, de mémoire, la **complétion existentielle libre** de 𝒫 (au sens de Trotta, vers 2020, non vérifié), et P = NP ⟺ 𝒫 est équivalente à sa propre complétion existentielle. S'il existe, comme je le crois, une caractérisation intrinsèque des complétions existentielles par leurs éléments « sans existentiel », alors P ≠ NP dit : **dans la doctrine NP, SAT n'est pas un élément sans existentiel.**

**Théorèmes forts de la branche d'arrivée.** Théorème de l'adjoint de Freyd (condition d'ensemble de solutions) ; construction tripos-topos de Hyland, Johnstone et Pitts ; topos classifiants et ponts de Caramello (deux théories qui ont le même topos classifiant échangent leurs invariants).

**Une remarque sur Freyd.** Version quantitative : enrichir les ensembles de flèches dans le quantale de Lawvere ([0, ∞], +) par le coût, et demander un adjoint dont l'unité est de coût polynomial. La condition d'ensemble de solutions devient l'existence d'une petite famille de témoins candidats couvrant toutes les instances : c'est la forme catégorique des arguments d'avis polynomial (Adleman). Je le signale parce que c'est le seul endroit où le formalisme produit un énoncé qui n'est pas la définition reformulée.

**Étape manquante.** Les outils catégoriques sont invariants par équivalence de doctrines, donc presque tous formels. Il faut un ingrédient non formel : un site précis (chaînes de bits, topologie de Grothendieck dont les recouvrements sont des disjonctions de cas calculables en temps polynomial) dont les points ou la cohomologie distinguent P de NP, puis une théorie Morita-équivalente, au sens de Caramello, posée dans une branche où l'invariant se calcule.

**Barrières.**
- Relativisation : **très probablement soumise.** La doctrine des prédicats P^A a la même forme catégorique ; tout argument purement formel relativise.
- Preuves naturelles : **non pertinente** tant que l'argument reste uniforme et formel.
- Algébrisation : **probablement soumise**, pour la même raison.

**Degré de certitude de la nouveauté.** Faible à moyen. Lire « P = NP » comme l'existence d'un adjoint est presque immédiat et a dû être remarqué ; je ne me souviens pas de la lecture par complétion existentielle ni d'un pont de Caramello proposé pour P contre NP.

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Lawvere, 1969, « Adjointness in foundations ». Lawvere, 1973, « Metric spaces, generalized logic, and closed categories ». Hyland, 1982, « The effective topos ». Hyland, Johnstone, Pitts, 1980, « Tripos theory ». Caramello, 2017, « Theories, Sites, Toposes ». Buss, 1986, « Bounded arithmetic » (théorèmes de témoignage). Cook, Urquhart, 1993, « Functional interpretations of feasibly constructive arithmetic ». Dal Lago, Hofmann, vers 2011, travaux sur la réalisabilité et la complexité implicite (titre incertain). Trotta, vers 2020, « The existential completion » (titre et année incertains).

---

## T8. Analyse géométrique : sélection lipschitzienne des témoins et raffinement de Glaeser

**Branche d'arrivée.** Théorie des sélections (Michael), prolongement de Whitney, principes de finitude de Brudnyi–Shvartsman et Fefferman–Shvartsman.

**Dictionnaire (à moitié).**
- L'espace des instances {0,1}^n reçoit la distance de Hamming, ou la distance des mouvements d'auto-réduction.
- Une instance x a un ensemble de témoins W(x) ⊂ {0,1}^m ; l'application x ↦ W(x) est une multi-application.
- Un témoin choisi devient une sélection s(x) ∈ W(x) ; une sélection L-lipschitzienne vérifie d(s(x), s(x')) ≤ L·d(x, x').
- Calcul polynomial : il n'y a pas d'équivalence entre « polynomial » et « lipschitzien ». Le dictionnaire capte un modèle restreint, les **algorithmes stables**, qui changent peu de témoin quand l'instance change peu. Il est voisin des algorithmes pseudo-déterministes de Gat et Goldwasser et des algorithmes lipschitziens de Kumabe et Yoshida.
- P ≠ NP restreint : SAT n'admet aucune sélection stable calculable en temps polynomial.

**Ce que la transformation apporte.**
1. **Le raffinement de Glaeser comme flot.** On pose W^{(k+1)}(x) = { w ∈ W^{(k)}(x) : pour tout x' voisin, il existe w' ∈ W^{(k)}(x') avec d(w, w') ≤ L·d(x, x') }. Fefferman et Shvartsman montrent, de mémoire, que dans R^D avec des ensembles convexes ce raffinement se stabilise en un nombre borné d'étapes, et qu'une sélection existe si et seulement si elle existe sur tout sous-ensemble de 2^D points. Le raffinement est un flot sur les multi-applications, dans l'esprit de Perelman : **P-like** si le flot se stabilise vite sur des singletons, ce qui fournit une sélection canonique.
2. **Helly et polymorphismes.** Les convexes d'un graphe médian ont le nombre de Helly 2. Les ensembles de solutions de 2-SAT sont exactement les parties stables par la médiane (polymorphisme de majorité), et Baker–Pixley est déjà un théorème de type Helly. Je propose de lire tout le paysage des CSP en nombres de Helly des convexités associées : majorité ↔ Helly 2, Mal'tsev ↔ convexité affine (Helly de l'ordre de n + 1), cas NP-complets ↔ constante de finitude non bornée. Ce rapprochement touche les polymorphismes (exclus) ; ce qui est neuf est d'y transporter les constantes de finitude de Fefferman–Shvartsman et leur preuve.
3. **Obstructions topologiques.** Le théorème de Michael exige des valeurs convexes ; pour des valeurs non convexes, des obstructions de type Borsuk–Ulam empêchent toute sélection continue. Elles donneraient des bornes inférieures pour les algorithmes stables, sans aucun argument de complexité de circuits.
4. **Un fait de finitude déjà connu sous une autre forme.** Par le minimax et la parcimonie de Lipton et Young, une borne inférieure de circuits pour la sélection est toujours attestée par une loi portée par O(c·log c / ε²) instances. C'est la version fractionnaire, connue, du principe de finitude ; la version exacte (Helly) suppose une convexité abstraite sur l'espace des circuits, qui reste à trouver.

**Théorèmes forts de la branche d'arrivée.** Michael, 1956 (sélections continues) ; Brudnyi et Shvartsman, puis Fefferman et Shvartsman (principes de finitude nets pour les sélections lipschitziennes) ; théorèmes de type Helly dans les espaces médians.

**Étape manquante.** Une convexité abstraite sur les témoins ou sur les circuits, pour laquelle les ensembles W(x) ou A_x = { circuits qui sélectionnent correctement en x } sont convexes, avec un nombre de Helly polynomial ; puis le lien entre algorithmes polynomiaux généraux et algorithmes stables, qui manque entièrement.

**Barrières.** Pour le modèle restreint, les obstructions topologiques ignorent le calcul et valent aussi avec oracle : elles relativisent, ce qui n'a rien de gênant pour un résultat restreint. Pour P contre NP entier : **inconnue** pour les trois barrières.

**Degré de certitude de la nouveauté.** Moyen. Les algorithmes stables et pseudo-déterministes sont connus ; je ne me souviens ni du raffinement de Glaeser appliqué aux témoins ni de la lecture des CSP par les constantes de finitude de Fefferman–Shvartsman.

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Michael, 1956, « Continuous selections I », Annals of Mathematics. Glaeser, 1958, « Étude de quelques algèbres tayloriennes ». Brudnyi, Shvartsman, 1994, « Generalizations of Whitney's extension theorem ». Fefferman, Shvartsman, 2018, « Sharp finiteness principles for Lipschitz selections », GAFA. Gat, Goldwasser, 2011, « Probabilistic search algorithms with unique answers and their cryptographic applications ». Kumabe, Yoshida, 2023, « Lipschitz continuous algorithms for graph problems ». Lipton, Young, 1994, « Simple strategies for large zero-sum games with applications to complexity theory ». Baker, Pixley, 1975, sur les polymorphismes de quasi-unanimité.

---

## T9. Physique mathématique : décimer les témoins, un flot de renormalisation

**Branche d'arrivée.** Groupe de renormalisation rigoureux, théorie de Pirogov–Sinai, développements en amas (critère de Kotecký–Preiss).

**Dictionnaire (exact par construction).**
- On écrit le vérificateur sous forme normale conjonctive de Tseitin Ψ(x, w, z) : entrées x, témoins w, variables de portes z. L'énergie E(x, w, z) est le nombre de clauses violées.
- Décimer une variable v à température inverse β : E'(reste) = −β⁻¹ log Σ_v e^{−βE}. À β = ∞, c'est un minimum, donc une projection existentielle.
- Une instance devient une valeur de x. Un témoin devient un état fondamental (énergie nulle) du champ w. Le hamiltonien effectif E_eff(x) = min_{w,z} E(x, w, z) est exactement le prédicat NP.
- Calcul polynomial : un circuit est un hamiltonien dont les champs auxiliaires sont **déterminés**, chacun fixé de façon unique par propagation unitaire à partir de x, dans un ordre topologique. NP correspond à des champs auxiliaires quelconques.
- NP ⊄ P/poly ⟺ le flot de décimation des champs témoins, à température nulle, engendre pour SAT des interactions effectives qu'aucun hamiltonien de taille polynomiale à champs déterminés ne représente. Autrement dit : **P = NP ⟺ la sous-variété des théories déterminables est stable par le flot de décimation des témoins.** C'est l'analogue d'une transformation de Hubbard–Stratonovich à température nulle, dont on demanderait que les champs auxiliaires soient déterminés.

**Le lien avec Perelman est littéral.** Le flot de Ricci est, au premier ordre, le flot de renormalisation des modèles sigma en dimension 2 (Friedan, de mémoire), et Perelman cite cette origine. La transformation remplace le prédicat statique « NP » par l'orbite d'un flot dans l'espace des théories.

**Théorèmes forts de la branche d'arrivée.** Pirogov–Sinai : quand les états fondamentaux sont en nombre fini et vérifient la condition de Peierls (l'énergie d'une excitation croît comme la taille de son bord), la phase de basse température est un gaz de polymères dont le développement en amas converge. Version algorithmique : Helmuth, Perkins et Regts (de mémoire) en tirent des algorithmes de comptage approché sur les réseaux et les expanseurs. Plus largement, les méthodes de renormalisation de Brydges et Slade prouvent qu'une perturbation est non pertinente.

**Énoncé de travail.** Si l'encodage d'une instance satisfait une condition de Peierls quantitative (degré borné, constante de Peierls supérieure à un seuil logarithmique en le degré), le développement en amas converge jusqu'à une température assez basse pour séparer « énergie minimale 0 » de « énergie minimale ≥ 1 », et l'on décide en temps polynomial. P ≠ NP entraînerait donc que **tout encodage de SAT à degré borné viole la condition de Peierls** : la difficulté se lit comme une frustration inévitable, quel que soit l'encodage.

**Étape manquante.** (a) La condition de Peierls suppose une géométrie (réseau, bords) ; les hypergraphes de Tseitin n'en ont pas, et il faut une notion de bord adaptée aux expanseurs. (b) La température nécessaire pour séparer 0 de 1 face à l'entropie (β de l'ordre de m·log 2) sort peut-être du domaine de convergence. (c) Un énoncé qui vaille pour tous les encodages.

**Barrières.**
- Relativisation : **plausiblement évitée** si la preuve repose sur la localité, car une clause oracle n'est pas locale ; **inconnue** en général.
- Preuves naturelles : **inconnue.** Violer Peierls est sans doute une propriété large ; sa constructivité est douteuse, puisque calculer la constante de Peierls est lui-même difficile.
- Algébrisation : **inconnue.**

**Degré de certitude de la nouveauté.** Faible à moyen. Le voisin exclu (transitions de phase, verres de spin, méthode de la cavité) porte sur des instances aléatoires ; la version algorithmique de Pirogov–Sinai existe. Ce qui me paraît neuf : la décimation des **témoins** dans le pire cas, et l'invariant « déterminabilité des champs auxiliaires ».

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Pirogov, Sinai, 1975, « Phase diagrams of classical lattice systems », Theoretical and Mathematical Physics. Kotecký, Preiss, 1986, « Cluster expansion for abstract polymer models ». Helmuth, Perkins, Regts, 2019-2020, « Algorithmic Pirogov–Sinai theory ». Bauerschmidt, Brydges, Slade, 2019, « Introduction to a renormalisation group method ». Friedan, 1980, « Nonlinear models in 2 + ε dimensions ». Wilson, Kogut, 1974, « The renormalization group and the ε expansion ». Mézard, Parisi, Zecchina, 2002, « Analytic and algorithmic solution of random satisfiability problems » (exclu).

---

## T10. Théorie de Galois différentielle : la non-intégrabilité des solveurs analogiques

**Branche d'arrivée.** Systèmes hamiltoniens complexes, théorie de Morales–Ramis, obstructions de Ziglin.

**Dictionnaire (modèle restreint, presque une métaphore : je le dis franchement).**
- Une instance φ devient un système dynamique polynomial, par exemple les dynamiques analogiques d'Ercsey-Ravasz et Toroczkai ou un flot de gradient de F_φ (T5), dont les équilibres attractifs sont les témoins.
- Un témoin devient un équilibre atteint.
- Un calcul en temps polynomial n'a **pas** d'équivalent exact. Le modèle restreint est celui des **solveurs intégrables** : les dynamiques dont les trajectoires s'écrivent en forme close (intégrabilité méromorphe au sens de Liouville), ce qui permettrait de lire le témoin sans simuler.
- P ≠ NP restreint : les hamiltoniens associés à SAT ne sont pas intégrables, dans toute une famille d'encodages.

**Théorème fort de la branche d'arrivée.** Morales–Ruiz et Ramis : si un système hamiltonien complexe est méromorphiquement intégrable, la composante neutre du groupe de Galois différentiel de l'équation variationnelle normale le long d'une solution particulière est abélienne. On peut donc prouver la non-intégrabilité en calculant un groupe de Galois le long d'une solution explicite, par exemple dans un plan invariant donné par une clause.

**Étape manquante.** Aucun lien, dans un sens ou dans l'autre, entre intégrabilité et temps polynomial : un algorithme polynomial n'a aucune raison de provenir d'un système intégrable, et un système intégrable peut demander un temps exponentiel pour lire sa solution. Le gain possible se limite à une borne inférieure de style Galois dans un modèle analogique, comparable aux bornes pour circuits monotones dans le monde booléen.

**Barrières.** Non pertinentes pour le modèle restreint ; **inconnues** pour le problème entier, faute de dictionnaire.

**Degré de certitude de la nouveauté.** Assez fort. Je ne connais aucune utilisation de Morales–Ramis contre des solveurs de SAT.

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Morales-Ruiz, 1999, « Differential Galois theory and non-integrability of Hamiltonian systems ». Morales-Ruiz, Ramis, 2001, « Galoisian obstructions to integrability of Hamiltonian systems I, II ». Ziglin, 1982, sur la ramification des solutions et la non-intégrabilité. Ercsey-Ravasz, Toroczkai, 2011, « Optimization hardness as transient chaos in an analog approach to constraint satisfaction », Nature Physics. Moore, 1991, « Generalized shifts: unpredictability and undecidability in dynamical systems ».

---

## T11. Approximation diophantienne : l'ineffectivité comme visage du non-déterminisme

**Branche d'arrivée.** Théorie des nombres : théorèmes de Thue, Siegel et Roth, méthode de Baker.

**Dictionnaire.** **Aucun : c'est une métaphore, dite franchement.** Je la garde parce qu'elle vise la face cachée nº 6.

**L'analogie.** Le théorème de Roth prouve qu'une équation a un nombre fini de solutions sans en donner de borne : on suppose deux très bonnes approximations, et elles « se repoussent ». L'argument est ineffectif parce qu'il ne peut exclure une première solution géante. La méthode de Baker a rendu effectifs certains de ces énoncés, par un autre mécanisme (formes linéaires de logarithmes).

**Ce que la métaphore suggère.** Les barrières connues visent des arguments **constructifs** : les preuves naturelles exigent une propriété calculable, la relativisation et l'algébrisation visent des arguments qui traitent le calcul en boîte noire. Un **principe de répulsion** ineffectif, du type « deux algorithmes polynomiaux pour SAT à des tailles très différentes ne peuvent coexister », pourrait prouver qu'il n'y a qu'un nombre fini de tailles où SAT admet de petits circuits, sans exhiber aucune borne. Un tel argument serait non constructif par nature, donc hors de portée de Razborov–Rudich. Je n'ai aucune construction qui donne corps à cette répulsion.

**Étape manquante.** Tout : un objet qui joue le rôle de la hauteur et une inégalité de répulsion entre deux algorithmes.

**Barrières.** Preuves naturelles : **évitée par construction**, si une telle preuve existait, puisqu'elle serait ineffective. Relativisation et algébrisation : **inconnues.**

**Degré de certitude de la nouveauté.** Moyen. L'idée qu'une preuve de P ≠ NP puisse être non constructive a été discutée de façon générale ; le rapprochement précis avec le principe de répulsion de Thue–Siegel–Roth, je ne m'en souviens pas.

**Ce qui s'en approche le plus (de mémoire, non vérifié).** Roth, 1955, « Rational approximations to algebraic numbers ». Baker, 1966-1968, série « Linear forms in the logarithms of algebraic numbers ». Razborov, Rudich, 1997, « Natural proofs ».

---

## Tableau récapitulatif

| Nº | Branche d'arrivée | Dictionnaire | Relativisation | Preuves naturelles | Algébrisation | Certitude de nouveauté |
|---|---|---|---|---|---|---|
| T1 | Groupes de présentation finie, cônes asymptotiques | exact (connu), prolongement neuf | plausiblement évitée | plausiblement évitée (énoncé uniforme) | inconnue | faible à moyenne |
| T2 | Cohomologie étale, Frobenius, Lang–Weil | à moitié | plausiblement évitée | plausiblement évitée (minimum sur les encodages) | la plus exposée | moyenne |
| T3 | Graphes de Cayley de Alt(2^n), caractères | exact | soumise sauf usage fin des générateurs | soumise sauf représentations géantes | inconnue | faible à moyenne |
| T4 | Ultraproduits de Loeb, Furstenberg–Zimmer | version en moyenne | soumise probablement | soumise si finitisation constructive | inconnue | faible à moyenne |
| T5 | Invariants spectraux, codes-barres | exact pour la décision | évitée en modèle restreint | inconnue | inconnue | assez forte |
| T6 | h-principe, intégration convexe | à moitié | sans objet (algorithmes) | inconnue pour les capacités | inconnue | assez forte |
| T7 | Doctrines de Lawvere, topos | exact | très probablement soumise | non pertinente | probablement soumise | faible à moyenne |
| T8 | Sélections lipschitziennes, Glaeser | à moitié | relativise en modèle restreint | inconnue | inconnue | moyenne |
| T9 | Renormalisation, Pirogov–Sinai | exact par construction | plausiblement évitée (localité) | inconnue | inconnue | faible à moyenne |
| T10 | Galois différentiel, Morales–Ramis | modèle restreint | sans objet | sans objet | sans objet | assez forte |
| T11 | Thue–Siegel–Roth | métaphore | inconnue | évitée par construction | inconnue | moyenne |

## Limites

- **Tout vient de ma mémoire d'entraînement.** Je n'ai ouvert ni le carnet, ni la littérature, ni le web. Chaque référence (auteurs, année, titre, revue) peut être inexacte ; les titres marqués « incertains » le sont particulièrement (Seiller, Dal Lago–Hofmann, Trotta). Aucune citation n'a été vérifiée.
- **Les théorèmes rappelés le sont de mémoire**, notamment : l'énoncé exact de Birget–Ol'shanskii–Rips–Sapir et l'existence d'un groupe de présentation finie à problème du mot NP-complet ; l'invariance de la fonction de Dehn par quasi-isométrie ; la génération de Alt(2^n) par les portes de Toffoli, CNOT et NOT pour n ≥ 4 ; la valeur de l'invariant spectral d'une fonction autonome petite ; les constantes de finitude de Fefferman–Shvartsman ; la caractérisation des complétions existentielles.
- **Ce que j'ai vérifié moi-même, par un raisonnement court** : la multilinéarité de F_φ et l'égalité min_{T^n} F_φ = minimum booléen (T5) ; l'impasse des quasi-morphismes sur les involutions (T3) ; le sens « P = NP ⟹ invariance de P par quasi-isométrie dans la classe à Dehn polynomiale » (T1) ; l'équivalence entre adjoint ∃_π et P = NP (T7) ; l'équivalence entre champs auxiliaires déterminés et circuits (T9). Ces vérifications ne sont pas des preuves relues.
- **Les degrés de certitude de nouveauté ne valent que pour ma mémoire.** Une idée que je ne me rappelle pas a pu être publiée, surtout après ma date de connaissance ou dans des actes peu cités. Le carnet fait foi pour 2026, et une recherche d'antériorité par les mots de chaque transformation reste à faire avant toute conclusion.
- **Biais assumé.** J'ai cherché des branches éloignées, mais plusieurs transformations retombent sur un voisin exclu (T8 sur les polymorphismes, T9 sur les verres de spin, T4 sur le lemme du noyau dur, T5 sur Friedman–Ko). Je l'ai signalé à chaque fois plutôt que de le masquer.
- **Aucune transformation n'est classée par chance de succès**, et aucune n'est présentée comme une voie vers la preuve ; T10 et T11 sont un modèle restreint et une métaphore.
