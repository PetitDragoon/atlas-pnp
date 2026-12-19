<!-- 2026-12-08 · bibliothécaire de l'ingrédient manquant du cycle CYC-0091 (Claude Opus 5.5, contexte neuf) · pièces lues en entier : spec.md, CYC-0091-confrontation.md, CYC-0091-C.md, CYC-0091-litterature.md, CYC-0091-recherche-c.md ; CYC-0091-A.md § 2.6, § 2.7 et § 3 ; fiches et familles listées dans « Ce que le carnet savait déjà » -->

# CYC-0091 · L'ingrédient manquant : des designs de degré croissant en caractéristique impaire

Bibliothécaire (Claude Opus 5.5, contexte neuf), 8 décembre 2026. Mission : chercher, dans toutes les branches où il a pu être levé, le blocage nommé par la confrontation du cycle 91. Il manque une construction de designs de degré c·g sur 𝔽_p, p impair, pour la 3-coloration de G_{k,r} = M_r(C_{2k+1}), où g = min(2k+1, 2r+3) est la maille impaire.

Aucun téléchargement, aucun lien PDF ouvert, aucun code tiers exécuté. Les requêtes web ne contiennent que des termes mathématiques. L'interface de recherche de dblp a renvoyé une page anti-robot : je ne l'ai pas contournée, et les références qui en dépendaient sont marquées « à vérifier ». Marques : `[lu]` pour un texte lu dans son rendu HTML, `[résumé seulement]` pour une notice, un résumé ou un extrait de moteur, `[de mémoire]` pour un énoncé que je n'ai pas relu, `[Inférence]` pour mes traductions et déductions.

## Questions et réponses

**Un théorème publié construit-il des designs de degré croissant en caractéristique impaire pour une obstruction de torsion d'ordre 2 sur une surface ?** Non, pas tel quel. Le plus proche est le minorant de degré pour Tseitin modulo 2 sur un corps de caractéristique ≠ 2 (Grigoriev 1998 ; Buss, Grigoriev, Impagliazzo et Pitassi 2001). Il construit bien de tels designs, mais sur des expanseurs, et pour un système binomial. Aucune source ne traite un graphe de surface, ni la largeur à la place de l'expansion, ni la coloration.

**Que devient la 3-coloration de G_{k,r} dans ce langage ?** `[Inférence]` Par la substitution de degré 2 « l'arête monte », la coloration entraîne un système de Tseitin modulo 2 sur le graphe dual G* (les faces de la quadrangulation). Ce système a une charge totale impaire, qui est le nombre impair d'arêtes cohérentes de C. Entre les deux se place un système de cardinalité : chaque face a exactement deux pas montants sur quatre. C'est une formule de « coloration paire » tordue, sœur de celles que Buss et Nordström posent comme problème ouvert en caractéristique ≠ 2. La chaîne va dans un seul sens : coloration ⇒ cardinalité ⇒ Tseitin. Un minorant pour Tseitin sur G* est donc une **condition nécessaire** de la conjecture C, pas une preuve.

**Quelle est la première étape qui reste à prouver ?** Deux étapes, dans cet ordre. D'abord, établir que Tseitin modulo 2 sur G* exige un degré ≥ c·g sur 𝔽_p, en lisant dans Buss et coauteurs 2001 le paramètre exact de leur minorant (coupe équilibrée ou expansion) : c'est le test de cohérence de la conjecture C. Ensuite, un lemme de relèvement qui transforme un design « à la Grigoriev » sur les pas en un design sur les colorations. Il passe par la transformée de Fourier sur ℤ/3, qui demande p ≥ 5. Le cas de 𝔽₃ resterait à part, ce qui cadre avec les données.

## En bref

- **Le théorème le plus général retrouvé.** Pour Tseitin modulo q sur un corps de caractéristique ne divisant pas q, et même sur les anneaux ℤ_r avec r premier à q, le degré du calcul polynomial est linéaire sur des graphes de degré borné bien connectés. Sources : Buss, Grigoriev, Impagliazzo et Pitassi 2001 `[résumé seulement]` ; Grigoriev 1998 pour le Nullstellensatz `[résumé seulement]` ; Alekhnovich et Razborov 2003 pour le cas non binomial `[résumé seulement]`. Berkholz et Grohe 2015 en rappellent la forme utilisée (théorème 6.1) `[lu]` : graphes 6-réguliers de taille O(n), aucun certificat de degré n sur tout corps de caractéristique ≠ 2.
- **Traduction exacte** `[Inférence]`. Posons σ_e = [l'arête e monte] dans une orientation de référence ; c'est un polynôme de degré 2 en x. La coloration de G_{k,r} entraîne alors trois systèmes :
  - le système des pas, Card*(G*) : pour chaque face, Σ σ = 2 après retournement des arêtes cohérentes ;
  - sa réduction modulo 2, Tseitin₂(G*, χ) : de charge totale impaire ;
  - et réciproquement, Card*(G*) n'a de solution que si la coloration en a une, puisque H¹(ℝP²; ℤ/3) = 0. Mais le passage des pas aux couleurs intègre le long de chemins : il n'est pas local.
  On a donc d_col ≤ 2·d(Card*) + O(1) ≤ 2·d(Tseitin₂(G*)) + O(1), et rien dans l'autre sens.
- **Ce qui passe.** Le mécanisme de caractéristique : en caractéristique ≠ 2, la base ±1 rend binomiales les contraintes de parité, 2 est inversible, et les designs de Grigoriev s'annulent sur tout caractère qui n'est pas engendré par peu de contraintes. C'est l'analogue exact de Q1-d (H₂(ℝP²; 𝔽_p) = 0).
- **Ce qui ne passe pas.**
  - L'hypothèse d'expansion : G* est une grille projective dont les coupes équilibrées ont Θ(min(k, r)) arêtes.
  - Le sens de la réduction : il faudrait Tseitin ⇒ coloration en bas degré, et les réductions publiées par gadgets (Lauria et Nordström 2017 ; Berkholz et Grohe 2015, lemme 5.4) ne s'appliquent pas à un graphe fixé.
  - Le caractère non binomial des contraintes d'arête de la coloration.
- **Les autres branches** donnent des cadres et des analogues, pas l'ingrédient.
  - Faisceaux : Abramsky et Brandenburger 2011, théorème 5.9 `[lu]`. Sur ℝ, une famille sans signalisation est exactement une famille réalisée par une section globale à probabilités négatives. Un design est donc une mesure signée globale sur toutes les 3-colorations, propres ou non, dont les marges de petite taille ignorent les impropres. La preuve est faite sur ℝ seulement.
  - Contextualité : les preuves de parité sont des classes de cohomologie non nulles à coefficients ℤ₂ (Okay et coauteurs 2017, Okay et Raussendorf 2020, Arkhipov 2012 : critère de planarité) `[résumé seulement]`. Aucune source ne traite une classe de torsion lue en caractéristique impaire.
  - Satisfaction de contraintes : la hiérarchie affine entière ne résout pas la coloration approchée (Ciardo et Živný 2023) `[résumé seulement]`. `[Inférence]` Pour G_{k,r}, un design à coefficients entiers est impossible dès le degré 3, puisqu'il se réduirait modulo 2. La bonne cible est un **design à coefficients dans ℤ[1/2]**, qui servirait tous les p impairs d'un coup.
  - TFNP : le degré du Nullstellensatz sur 𝔽₂ caractérise la version requête de PPA (Göös, Kamath, Robere et Sokolov 2019) `[résumé seulement]`. Le degré 3 sur 𝔽₂ place la famille dans PPA, ce qui cadre avec Tucker et Borsuk–Ulam.
- **Une piste neuve pour la liste des lectures.** Les formules de cardinalité Card(G, t) et de coloration paire ont un degré Ω(n / log n) en caractéristique ≠ 2 sur les expanseurs spectraux. La méthode est une restriction affine vers le couplage parfait, lui-même aussi difficile que Tseitin (Austrin et Risse 2022 ; Biswas et Nenadov 2026, théorème 1.1) `[lu]`. Notre système des pas est une formule de cardinalité tordue sur un graphe de surface, avec t = 2.

## Ce que le carnet savait déjà

**Requêtes de la direction** (8 décembre, reprises de la mission) : quatre questions par mots et par sens, qui rendent les fiches des cycles 87 et 91, la fiche du blocage « une borne qui tombe quand le système monte d'un cran » et la famille de veille 177. Au registre : Ó Conghaile 2022, Grigoriev 1998, Grigoriev 2001 et 2001b, Alekhnovich et Razborov 2011, Berkholz et Grohe 2017, Berkholz 2013, Håstad 2017, Håstad et Risse 2025. Absents : Buss et coauteurs 2001 sous la clé de la mission, la notion de designs pour le comptage, les mesures signées à valeurs dans un anneau.

**Mes requêtes** (`mots_sens.py --index ~/.cache/second-cerveau/pnp … -k 10`).

| Requête | Rendu utile |
|---|---|
| « mesures signées cohérentes sur les colorations locales sans section globale, obstruction de torsion » | Fiche du blocage « une borne qui tombe… » (rang 1, section T3) ; familles 285, 095, 085, 160, 169, 019, 278 (hors sujet) ; cadrage T1 ; fiche « indiscernables seulement sans noms ». Rien sur des mesures signées. |
| « minorant de degré du Nullstellensatz pour Tseitin sur une grille ou un graphe de largeur bornée en caractéristique différente de 2 » | Blocage « une borne qui tombe… » (rang 1, conditions de réexamen), cadrage T1, fiche du cycle 87, famille 089, fiche pequalnp « circuits, coupures et parités », méthode polynomiale, **fiche « les grilles de parités et la forme logique » (CYC-0080, rang 10)**. Aucune borne de degré pour Tseitin en fonction de la largeur. |
| « réduction de Tseitin vers la 3-coloration qui préserve le degré par gadgets » | Fiche du cycle 87 (« Ce qui débloquerait »), blocage « une borne qui tombe… », cadrage T1, concept « Transporter un résultat », familles 158, 160, 106. Rien de plus que Lauria et Nordström 2017. |
| « fonction de hauteur des 3-colorations et revêtement double d'une surface non orientable » | Fiche du cycle 87 (rang 1), familles 232, 318, 106, 315, 046, 320, 334, 225. |

Par les mots (`memoire.py mots`) : « Tseitin » rend cinq fiches (taille par la largeur, grilles de parités, blocage « une borne qui tombe… », pequalnp circuits, cycle 87). « Abramsky » et « Ó Conghaile » ne rendent que la fiche du blocage « recombiner les blocs ». « contextualité » et « Kempe » ne rendent rien. « hauteur » rend la famille 225 (glace carrée) et la famille 313 (somme sur un cycle impair). « faisceau » ne rend rien d'utile.

**Lues en entier.**
- La fiche du blocage `fiches/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md`.
- Les familles 177 (tests de parité locaux et cobords) et 225 (hauteur de la glace carrée).
- Lues en partie : la fiche CYC-0080 « les grilles de parités et la forme logique » (questions, résultat, charge invisible) et la ligne « Topologie, faisceaux » de la fiche du blocage « recombiner les blocs ».

**Ce que le carnet savait, et ce qu'il n'avait pas.**
- *Il avait* le seuil d'indiscernabilité des systèmes de parité de Tseitin (CYC-0080). Sans ordre et sans nom des valeurs, le test de Weisfeiler–Leman de niveau k confond un système de Tseitin et son jumeau tant que k est inférieur à la largeur arborescente du graphe ; pour une grille L × L, le seuil est L. `[Inférence]` C'est l'ombre logique de la question « degré de Tseitin en fonction de la largeur », mais pour la logique à comptage, pas pour le Nullstellensatz sur 𝔽_p.
- *Il avait* la lecture topologique d'une obstruction de parité (famille 177). Sur un anneau sans triangle, les tests locaux ne voient pas un défaut global de parité. C'est le même phénomène que la classe de C, en dimension 1 et modulo 2.
- *Il avait* la fonction de hauteur de la glace carrée (famille 225) : la règle locale donne une hauteur aux faces, sur le plan.
- *Il avait* les cadres faisceaux et cohomologie (Abramsky, Ó Conghaile, Lichter et Pago 2025) dans la fiche « recombiner les blocs », sans rapport avec un degré.
- *Il n'avait pas* : la traduction de la coloration de G_{k,r} en Tseitin et en cardinalité sur le dual ; les formules de cardinalité et de coloration paire (Austrin et Risse, Biswas et Nenadov) ; le théorème 5.9 d'Abramsky et Brandenburger ; la caractérisation de PPA par le degré sur 𝔽₂ ; les preuves de contextualité par la cohomologie (Okay, Raussendorf, Arkhipov) ; la remarque ℤ[1/2].

## 1 · Complexité des preuves

### 1.1 Tseitin modulo 2 sur 𝔽_p, p impair

- **Grigoriev 1998** (FOCS, p. 648–652 ; BIB-07905) `[résumé seulement, par Buss et coauteurs 2001 et par une notice]`. Minorants linéaires du degré du Nullstellensatz pour Tseitin modulo 2, présentés par Buss et coauteurs comme « very simple ». `[de mémoire]` La preuve passe aux variables ±1, où chaque contrainte de parité devient un binôme. Le design est alors explicite : il vaut 0 sur tout monôme qui n'est pas engendré par peu de contraintes.
- **Buss, Grigoriev, Impagliazzo et Pitassi 2001** (*JCSS* 62(2), 267–289, doi:10.1006/jcss.2000.1726 ; BIB-07424) `[résumé seulement, page de Buss]`. Minorants presque optimaux du degré du calcul polynomial pour Tseitin et pour les principes de comptage modulo p, sur des corps comme sur des anneaux. Ils séparent linéairement les caractéristiques q ≠ r, et les anneaux ℤ_q et ℤ_r dont les modules n'ont pas les mêmes facteurs premiers. Les extraits de moteur parlent d'expanseurs de degré constant.
- **Berkholz et Grohe 2015** (arXiv:1502.05912, ICALP 2015) `[lu]`. Le théorème 6.1 rappelle la forme utilisée : pour tout n, il existe un graphe H_n 6-régulier de taille O(n) dont le système de Tseitin n'a aucune réfutation de degré n en calcul polynomial, sur tout corps de caractéristique ≠ 2. Le théorème 6.3 montre au contraire que, sur 𝔽₂, un Nullstellensatz de degré 2 distingue les graphes de Cai, Fürer et Immerman (CFI). C'est le même contraste que 𝔽₂ contre 𝔽_p dans le cycle 91.
- **Alekhnovich et Razborov 2003** (« Lower bounds for polynomial calculus: non-binomial case », *Proc. Steklov Inst. Math.* 242, 18–35, d'après la bibliographie de Pang 2026 `[lu]`) `[de mémoire pour le contenu]`. Ils étendent la méthode aux systèmes non binomiaux, avec l'expansion du graphe contraintes-variables et une condition d'« immunité » des contraintes. Mikša et Nordström 2015 (arXiv:1505.01358) généralisent encore, en regroupant contraintes et variables en grappes `[résumé seulement]`.

**Traduction pour G_{k,r}** `[Inférence]`.
1. *Le système de Tseitin caché.* Orientons les faces de la quadrangulation X_{k,r} de ℝP² comme C, et posons t_e = σ_{u→v} pour une direction de référence de chaque arête. Une face Q impose Σ_{e∈∂Q} (t_e ou 1 − t_e) = 2 : on prend 1 − t_e quand Q parcourt e à l'envers. Modulo 2, c'est la contrainte de Tseitin du sommet Q du graphe dual G*, de charge égale au nombre d'arêtes de ∂Q parcourues à l'envers. La somme des charges vaut le nombre d'arêtes cohérentes, n(2r − 1), qui est impair. C'est le critère d'imparité de Mohar, Simonyi et Tardos 2010 (seconde recherche). G* est 4-régulier, à n(r + 1) sommets, avec n = 2k + 1.
2. *Le sens.* Chaque t_e est un polynôme de degré 2 en x, et C montre (Q1-c) que les contraintes de face sont dans ⟨P(Q)⟩ en degré 3. Toute réfutation de Tseitin₂(G*) de degré D sur 𝔽_p donne donc une réfutation de la coloration de degré au plus 2D + O(1). Un minorant pour la coloration entraîne un minorant pour Tseitin₂(G*), et non l'inverse.
3. *Ce qu'on en tire.*
   - Sur 𝔽₂, Tseitin₂(G*) se réfute linéairement : on somme les contraintes. C'est exactement le certificat de degré 3 de C. Le cycle 87 et C ont donc trouvé la réduction « coloration ⇒ Tseitin du dual ».
   - Sur 𝔽_p, si le minorant de Grigoriev ou de Buss et coauteurs vaut pour G* avec le paramètre de coupe équilibrée, il donne d(Tseitin₂(G*)) = Ω(min(k, r)) = Ω(g). La conjecture C passe alors son test de cohérence, mais n'est pas démontrée.
   - Q1-d de C est la trace de degré 1 de ce minorant : aucune combinaison à coefficients constants des contraintes de Tseitin de G* ne réfute, parce que H₂(ℝP²; 𝔽_p) = 0.

### 1.2 Designs

- **Beame, Impagliazzo, Krajíček, Pitassi et Pudlák 1996** (BIB-07900) et **Buss 1998**, « Lower bounds on Nullstellensatz proofs via designs » (fichier d'attente `2026-12-07-cyc91-litterature.csv`) `[résumé seulement]`. Le design comme témoin dual d'un degré. Riis 2026, proposition 11.3, en donne l'équivalence exacte : un témoin dual de degré d existe si et seulement s'il n'y a pas de dérivation de degré d (`[lu]` par le bibliothécaire du cycle 91).
- **Buss, Impagliazzo, Krajíček, Pudlák, Razborov et Sgall 1996**, « Proof complexity in algebraic systems and bounded depth Frege systems with modular counting », *Computational Complexity* 6 `[de mémoire, à vérifier]`. Des designs pour le comptage modulo q sur 𝔽_p, p ≠ q. C'est le travail qui introduit « designs pour les principes de comptage », absent du carnet.
- **Beame et Riis 1998** (fichier d'attente du cycle 91) `[résumé seulement]` : force relative des principes de comptage.

**Traduction** `[Inférence]`. Les designs de comptage modulo 2 sur 𝔽_p sont des fonctionnelles symétriques sous S_n. Comme le cadre de Riis, ils ne voient pas la géométrie. Ce qui se transporte à G_{k,r}, c'est la forme du design de Tseitin : une fonctionnelle sur les caractères ±1, nulle hors du sous-groupe engendré par peu de contraintes, et normalisée par la charge.

### 1.3 Le degré de Tseitin en fonction de la largeur

- **Alekhnovich et Razborov 2011**, « Satisfiability, branch-width and Tseitin tautologies » (*Computational Complexity* 20, 649–678 ; BIB-07800) `[résumé seulement, extraits de moteur]`. Pour Tseitin, la largeur de branche de l'hypergraphe est, à une constante près, la largeur de résolution. Un résultat cité donne une résolution régulière de taille 2^{O(tw(G))}·poly(|V|). `[de mémoire]` Le calcul polynomial simule la largeur de résolution en degré. Sur tout corps, le degré de Tseitin est donc O(largeur de branche).
- **Minorant en caractéristique ≠ 2 sur un graphe de faible expansion : non trouvé.** Aucune source lue n'énonce « degré de Tseitin sur 𝔽_p = Θ(largeur) » pour des grilles ou des graphes de surface. Les extraits de Buss et coauteurs 2001 parlent d'expanseurs. `[de mémoire, à vérifier dans le PDF]` Je crois que leur paramètre est l'expansion des coupes équilibrées, le nombre minimal d'arêtes entre S et son complément pour |V|/3 ≤ |S| ≤ 2|V|/3. Pour la grille L × L, ce paramètre vaut Θ(L). Si c'est le cas, le minorant passe aux grilles et à G*.
- **Résolution et Frege** : des bornes en fonction de la largeur arborescente existent pour Frege de profondeur bornée et pour la résolution régulière. Je ne les ai vues que par des extraits de moteur, sans en relever les références exactes. Elles portent sur la taille, pas sur le degré algébrique.

**Traduction** `[Inférence]`. La largeur de G* est Θ(min(n, r)) = Θ(g). La borne supérieure O(largeur) redonne, à une constante près, les majorants linéaires du carnet (6k + 3, 4r + 7, max(5, g)). La question de la mission, « le degré de Tseitin est-il Θ(largeur) en caractéristique ≠ 2 sur une grille ? », se tranche par la lecture d'une page de Buss et coauteurs 2001 (voir les lectures demandées).

### 1.4 Réductions qui préservent le degré, et formules de cardinalité

- **Lauria et Nordström 2017** (BIB-07866) `[résumé seulement]`. Degré linéaire du calcul polynomial pour la k-coloration de graphes de degré borné, sur tout corps. Méthode : un minorant pour le principe fonctionnel des tiroirs sur un biparti expanseur (Mikša et Nordström 2015), puis une réduction de degré constant de ce principe vers la k-coloration, par gadgets.
- **Berkholz et Grohe 2015, lemme 5.4** `[lu]`. Une réduction de degré (k, 2k) de Tseitin vers l'isomorphisme de graphes, en caractéristique ≠ 2, pour un graphe k-régulier, k pair.
- **Austrin et Risse 2022**, « Perfect matching in random graphs is as hard as Tseitin » (*TheoretiCS* 1, 979–1012), et **Biswas et Nenadov 2026** (arXiv:2506.07700 v2) `[lu, rendu HTML de Biswas et Nenadov]`. Pour un (n, d, λ)-graphe avec λ < εd, n impair et d pair, et pour tout t impair, la formule de cardinalité Card(G, t) exige un degré Ω(n / log n) en calcul polynomial et en sommes de carrés (théorème 1.1). La partie calcul polynomial suppose la caractéristique ≠ 2 (lemme 2.4). Le cas t = d/2 impair est celui des formules de coloration paire, que Buss et Nordström 2021 posent comme problème ouvert 7.7 en caractéristique ≠ 2. La preuve est une restriction affine qui ramène Card(G, t) au couplage parfait d'un graphe H plongé avec des chemins de longueur impaire. Le couplage parfait de H est lui-même aussi difficile que Tseitin (Buss et coauteurs).

**Traduction** `[Inférence]`.
- *Formes intermédiaires.* Le système des pas Card*(G*) dit que, sur chaque face, exactement deux des quatre arêtes orientées montent. C'est Card(G*, 2) avec des arêtes tordues. L'insatisfiabilité ne vient pas de n impair, mais du nombre impair d'arêtes tordues : en sommant les faces, chaque arête droite compte 2t_e et chaque arête tordue compte 1.
- *Hypothèses qui manquent.* G* n'est pas un expanseur. De plus, t = 2 est pair, et le théorème demande t impair.
- *Le sens, encore.* La restriction affine va dans le bon sens pour Card*, mais Card* est un affaiblissement de la coloration, comme Tseitin₂(G*). On obtient la chaîne d_col ≤ 2 d(Card*) + O(1) ≤ 2 d(Tseitin₂(G*)) + O(1).
- *Réponse à la question de la mission.* Je n'ai trouvé **aucune réduction de bas degré de Tseitin vers la 3-coloration d'une quadrangulation impaire fixée**. Les réductions publiées construisent le graphe coloré à partir du graphe de Tseitin, avec des gadgets. Ici, le graphe est donné, et la réduction naturelle va de la coloration vers Tseitin.

## 2 · Satisfaction de contraintes et logique

- **Ó Conghaile 2022** (arXiv:2206.15253, MFCS 2022 ; BIB-07878) `[résumé seulement]`. CSP et isomorphisme vus comme l'existence de sections globales de préfaisceaux. La k-cohérence en est un sous-préfaisceau calculable, et la cohomologie de Čech de ces préfaisceaux détecte des obstructions. La k-cohérence cohomologique résout les systèmes d'équations sur tous les anneaux finis. Le résumé ne dit rien de la 3-coloration ni de la torsion.
- **Atserias, Bulatov et Dawar 2009** (BIB-07367) et **Berkholz et Grohe 2017** (BIB-07809) : équations affines, logique de comptage, CSP de groupe `[déjà au registre, non relus]`. Lichter et Pago 2025 (BIB-07868) : limites des relaxations affines entières `[déjà au registre, non relu]`.
- **Ciardo et Živný 2023**, « Approximate graph colouring and crystals » (SODA 2023, arXiv:2210.08293) `[résumé seulement]`. Aucun niveau de la hiérarchie de programmation affine entière (AIP) ne résout la coloration approchée. Le témoin est un tenseur très symétrique, un « cristal ». Son existence découle d'une caractérisation des systèmes de tenseurs réalisables comme projections d'un tenseur de grande dimension. Le compagnon « hollow shadow » (STOC 2023, arXiv:2211.03168) traite la combinaison avec le premier niveau de Sherali–Adams `[résumé seulement, par moteur]`.
- **Krokhin, Opršal, Wrochna et Živný 2023** (BIB-07594) `[résumé seulement]` : topologie et adjonction pour les PCSP. La page lue ne mentionne ni les graphes de Mycielski ni la cohérence locale.

**Traduction** `[Inférence]`.
- Un niveau k de la hiérarchie AIP, ou de la cohérence affine sur un anneau R, est une famille cohérente de mesures à valeurs dans R sur les colorations propres des parties de taille ≤ k. C'est un design de degré ≈ k **à coefficients dans R**.
- Pour R = ℤ, la réduction modulo 2 donnerait un design sur 𝔽₂. Or d_NS^{𝔽₂}(G_{k,r}) = 3. Donc aucun design entier de degré ≥ 3 n'existe, et un cristal de Ciardo et Živný ne peut pas exister pour G_{k,r}. La proposition 3.1 du cycle 87 (dénominateur pair) le disait déjà.
- **La bonne cible est R = ℤ[1/2].** Un design de degré d à coefficients dans ℤ[1/2] se réduit modulo tout p impair. Il donnerait la question 1 avec 𝒫 = tous les premiers impairs et f uniforme : c'est la forme forte de L_𝒫(d) (A, § 2.7). Le cycle n'a pas encore énoncé cette cible. Elle est plus forte que la conjecture C et l'implique. Le cas de 𝔽₃ montre peut-être qu'elle est fausse ; la valeur de G_{4,3} sur 𝔽₃ au degré 6 le dira.
- Dans le langage d'Ó Conghaile, l'obstruction de G_{k,r} est une classe d'ordre 2. `[Inférence]` La cohérence cohomologique à coefficients ℤ la détecte vraisemblablement à bas niveau, comme 𝔽₂. La question du cycle est de savoir ce qu'elle voit à coefficients ℤ[1/2] ou 𝔽_p : rien en degré 1 (Q1-d), et l'on cherche jusqu'à quel niveau.

## 3 · Faisceaux et contextualité

- **Abramsky et Brandenburger 2011** (*New J. Phys.* 13, 113036 ; BIB-07796) `[lu en partie, rendu ar5iv]`.
  - Le cadre fixe un semi-anneau R, qui sert de paramètre ; les exemples sont les réels, les réels positifs et les booléens.
  - Théorème 5.9 : les modèles probabilistes ont une réalisation par variables cachées locales à probabilités négatives si et seulement s'ils sont sans signalisation.
  - La preuve (théorèmes 5.4 et 5.5) est une algèbre linéaire faite sur ℝ. Les auteurs notent qu'elle ne passe pas aux autres semi-anneaux par homomorphisme.
- **Abramsky, Mansfield et Barbosa 2012** (BIB-07797) `[résumé seulement]` : une obstruction de Čech sur le préfaisceau abélien construit à partir du support ; sa non-nullité est suffisante, mais pas nécessaire, pour la contextualité. **Carù 2017** (arXiv:1701.00656) `[résumé seulement]` : obstructions de degré supérieur, non complètes. **Abramsky et coauteurs 2015** (BIB-07798) : lien avec l'incohérence logique globale.
- **Okay, Roberts, Bartlett et Raussendorf 2017** (arXiv:1701.01888, *QIC* 17) et **Okay et Raussendorf 2020** (arXiv:1905.03822, *Quantum* 4, 217) `[résumé seulement]`. Les preuves de contextualité par parité, comme le carré de Mermin, reçoivent une interprétation cohomologique. Le critère topologique généralise un résultat d'**Arkhipov 2012** (arXiv:1209.3819), qui relie les jeux « magiques » à la planarité `[résumé seulement]`. Par extraits de moteur seulement : la fonction de signe est un cocycle à valeurs dans ℤ₂, le carré de Mermin vit sur un tore, et la preuve existe si et seulement si la classe est non nulle.

**Traduction** `[Inférence]`.
- *Un design est un modèle sans signalisation.* Un design de degré d sur F, c'est une famille sans signalisation de distributions à valeurs dans F sur les colorations propres des petites parties. Par le théorème 5.9, transposé de ℝ à ℚ, une telle famille sur ℚ est la marge d'une **mesure signée globale** μ sur toutes les colorations [3]^V, propres ou non, dont les marges sur les parties de taille ≤ d ne chargent que les colorations propres.
  - Sur 𝔽_p, l'énoncé n'est pas publié ; l'algèbre linéaire semble passer, mais c'est à vérifier.
  - Le manque se reformule ainsi : une fonction μ : [3]^V → 𝔽_p, de somme 1, invisible aux tests de bas degré d'impropreté. C'est la forme sous laquelle la méthode de Grigoriev construit ses designs, par Fourier.
- *Aucune obstruction de torsion lue en caractéristique impaire n'a été trouvée.*
  - Chez Okay et Raussendorf comme chez Arkhipov, l'obstruction est une classe à coefficients ℤ₂ : c'est l'analogue du cas 𝔽₂ du cycle.
  - Notre obstruction vit dans H₁(ℝP²; ℤ) = ℤ/2. Avec des pas ±1 vus dans ℤ/4, la condition « 2·S(C₀) est une somme de faces » force S(C₀) pair, ce qui contredit S(C₀) impair : c'est la lecture modulo 4 de C.
  - La littérature de la contextualité ne traite que la lecture modulo 2. La question « une famille cohérente à valeurs dans ℤ[1/2] ou 𝔽_p peut-elle ignorer une classe d'ordre 2 jusqu'au niveau c·g ? » n'y est pas posée.

## 4 · Topologie et combinatoire

- **Hauteurs.**
  - Famille 225 du carnet : la glace carrée a une hauteur sur les faces, de limite gaussienne.
  - **Feldheim et Peled 2018**, « Rigidity of 3-colorings of the discrete torus » (*Ann. Inst. H. Poincaré*, arXiv:1309.2340) `[résumé seulement]`. Sur le tore, les gradients d'une 3-coloration peuvent s'accumuler autour d'un cycle non contractile. La hauteur a alors une pente non nulle, et sa probabilité décroît exponentiellement avec l'aire d'une section ; le résultat principal porte sur les grandes dimensions.
  - Rien de publié n'a été trouvé sur le plan projectif.
- **Enroulement et équivalence de Kempe** `[résumé seulement]`.
  - L'enroulement d'une marche fermée sous une 3-coloration d'une quadrangulation est invariant par homotopie (extraits de Mohar et Seymour 2002, déjà dans la seconde recherche).
  - Un graphe sans triangle du plan projectif est 3-coloriable si et seulement s'il ne contient pas de quadrangulation non bipartie du plan projectif.
  - Mohar : sur un graphe planaire 3-coloriable, les 4-colorations sont équivalentes par chaînes de Kempe ; une extension au plan projectif et à la bouteille de Klein existe pour les triangulations, d'auteur non relevé.
  - Fisk : la parité des 4-colorations des triangulations par l'homologie (Fisk 1977, *Adv. Math.* 25, cité) `[résumé seulement, par citations]`.
- **Complexité des preuves de théorèmes topologiques.** Istrate et Crăciun 2014 (BIB-07143) et Aisenberg et coauteurs 2015 (BIB-07026) traitent la taille en Frege et Frege étendu pour Kneser–Lovász, pas le degré algébrique (seconde recherche, déjà au carnet).
- **TFNP.**
  - Göös, Kamath, Robere et Sokolov 2019 (ITCS, LIPIcs 124, art. 38) `[résumé seulement]` : la version requête de PPA est caractérisée par le degré du Nullstellensatz sur 𝔽₂.
  - Göös, Kamath, Sotiraki et Zampetakis (arXiv:1912.04467) `[résumé seulement]` : les classes PPA_p, rendues complètes par un problème de type Chevalley–Warning.
  - Göös et coauteurs 2024 (*J. ACM* 71(4), art. 26, arXiv:2205.02168) `[résumé seulement]` : la page lue ne caractérise pas PPA_p par le Nullstellensatz sur 𝔽_p.

**Traduction** `[Inférence]`.
- Le degré 3 sur 𝔽₂ dit que le problème de recherche « trouver une arête monochrome » est dans PPA en version requête, uniformément en k et r. Cela cadre avec Tucker et Borsuk–Ulam, PPA-complets, qui fondent le nombre chromatique des graphes de Mycielski.
- Sous la caractérisation de PPA_p par le Nullstellensatz sur 𝔽_p, que je n'ai pas lue, la conjecture C dirait que ce problème n'est dans PPA_p pour aucun p impair, uniformément. Les séparations relatives connues entre PPA et PPA_p passent par Tseitin sur des expanseurs, c'est-à-dire par Buss et coauteurs.
- La branche des hauteurs explique l'échec de la candidate de C : une mesure de hauteurs sur le revêtement S² ne descend pas à ℝP² sans perdre la cohérence. C'est le phénomène de la « pente » de Feldheim et Peled, sur une surface non orientable. Je n'ai trouvé aucune construction exacte, modulo p, qui le contourne.

## 5 · Algèbre : comptage modulo q contre modulo p

- **Buss et coauteurs 2001** : séparations linéaires entre caractéristiques et entre anneaux ℤ_q et ℤ_r sans facteur premier commun.
- **Grigoriev 2001** (parité, Positivstellensatz ; BIB-02980), **Grigoriev 2001b** (sac à dos ; BIB-07943) et **Impagliazzo, Pudlák et Sgall 1999** (BIB-07908) : déjà au carnet, ce sont les minorants pour « une somme de ±1 ne s'annule pas ».
- **Pang 2026** (BIB-07656) `[lu, rendu HTML]`. La preuve de son théorème 7.2 rappelle que Tseitin modulo q a un degré linéaire en calcul polynomial en caractéristique ≠ q, d'après Alekhnovich et Razborov 2003 et Buss et coauteurs 2001. Cela vaut sur des expanseurs réguliers de degré fixé, et les codages se transfèrent par substitution de degré constant.

**Traduction** `[Inférence]`. Écrivons les pas s_e = 2t_e − 1 ∈ {±1} dans ℤ/4. La contrainte de face « Σ ε_{Q,e} s_e ≡ 0 (mod 4) » équivaut, par s_e = 1 + 2b_e, à une contrainte de Tseitin modulo 2 sur les b_e. Le système modulo 4 à alphabet ±1 est donc **exactement** Tseitin₂(G*). La contrainte modulo 3, « Σ ε s ≡ 0 (mod 3) », est la 3-coloration elle-même, puisque H¹(ℝP²; ℤ/3) = 0. Le régime de la mission, « modulo q = 4 sur 𝔽_p, p impair », est bien celui des séparations de Buss et coauteurs, puisque p ∤ 4. Ce qui en sort est le minorant de la forme faible, Tseitin₂(G*), pas celui de la coloration.

## Le théorème le plus général retrouvé et sa traduction

**Énoncé, source et hypothèses.**
- *Énoncé.* Soit H un graphe de degré borné et q un premier, et soit F un corps de caractéristique ≠ q. Si H est suffisamment expanseur, le système de Tseitin modulo q sur H, de charge non nulle, n'a aucune réfutation de degré o(|V(H)|) en calcul polynomial sur F, donc aucune en Nullstellensatz. L'énoncé vaut aussi sur les anneaux ℤ_r avec r premier à q.
- *Sources.* Buss, Grigoriev, Impagliazzo et Pitassi 2001 `[résumé seulement]` ; Grigoriev 1998 pour le Nullstellensatz `[résumé seulement]` ; la forme rappelée par Berkholz et Grohe 2015, théorème 6.1 `[lu]`.
- *Hypothèse de graphe.* Expansion des coupes, d'après les extraits. Le paramètre exact est à lire (voir les lectures demandées).
- *Hypothèse de corps.* Caractéristique ≠ q.

**Traduction dans le modèle du cycle** `[Inférence]`.

| Objet du théorème | Pour G_{k,r} |
|---|---|
| graphe H | dual G*_{k,r} de la quadrangulation de ℝP² : 4-régulier, n(r + 1) sommets (les faces B_j, D_{i,j}, T_j), deux sommets reliés quand les faces partagent une arête |
| variable de Tseitin | t_e = σ_{u→v}, « l'arête monte » : degré 2 en x |
| contrainte du sommet Q | « exactement deux pas montants sur ∂Q », lue modulo 2 |
| charge | nombre d'arêtes de ∂Q parcourues à l'envers ; total = nombre d'arêtes cohérentes n(2r − 1), impair |
| q = 2, car F ≠ 2 | p impair : c'est le régime de la question 1 |
| expansion | coupes équilibrées de G* : Θ(min(k, r)) = Θ(g) arêtes ; G* n'est pas un expanseur |

**Ce qui passe.**
1. L'insatisfiabilité et la forme du certificat sur 𝔽₂ : la somme des contraintes de G* est le certificat de degré 3 de C.
2. Le mécanisme de caractéristique : sur 𝔽_p, aucune combinaison linéaire des contraintes ne réfute (Q1-d), et le design de Grigoriev vaut 0 sur les caractères non engendrés.
3. Si le paramètre de Buss et coauteurs est la coupe équilibrée, on obtient d(Tseitin₂(G*)) ≥ c·g sur 𝔽_p. La conjecture C devient alors cohérente avec un théorème publié.

**Ce qui ne passe pas.**
1. Le sens de la réduction : la coloration entraîne Tseitin₂(G*), donc d_col ≤ 2 d(Tseitin₂(G*)) + O(1). Un minorant pour Tseitin est **nécessaire**, pas suffisant.
2. L'inverse, des pas aux couleurs, demande d'intégrer les pas le long de chemins (hauteur modulo 3). Son degré est de l'ordre du diamètre, ce qui annule le gain.
3. Les contraintes d'arête de la coloration, z_u ≠ z_v avec z = ω^{c} : en base de Fourier, 1 + z_u z_v⁻¹ + z_u² z_v⁻² = 0. Elles ne sont pas binomiales : c'est le cadre d'Alekhnovich et Razborov 2003, qui demande l'expansion.

## Première étape qui reste à prouver

1. **Test de cohérence, nécessaire et probablement à portée de la littérature.**
   - *Énoncé.* Pour p impair, d_NS^{𝔽_p}(Tseitin₂(G*_{k,r})) ≥ c·min(k, r).
   - *Démonstration à tenter.* Lire dans Buss et coauteurs 2001 (PDF gratuit, page de l'auteur) l'énoncé exact de leur minorant et son paramètre de graphe. Puis vérifier que les coupes équilibrées de G* ont Θ(min(k, r)) arêtes.
   - *Contrôle de calcul bon marché.* Calculer le degré D de Tseitin₂(G*_{4,3}) sur 𝔽₅ et la constante c exacte de la substitution (d_col ≤ 2D + c). Le témoin d_col ≥ 7 impose 2D + c ≥ 7 ; une valeur plus petite signalerait une erreur dans la traduction ou dans le témoin.
   - *Conséquence d'un échec.* Si Tseitin₂(G*) avait un degré borné sur 𝔽_p, la coloration aussi, et la conjecture C tomberait.
2. **Le vrai ingrédient : un lemme de relèvement.**
   - *Énoncé.* Pour p ≥ 5, construire un design de la coloration en base de Fourier sur ℤ/3. On pose z_v = ω^{c(v)}, avec ω racine cubique de l'unité dans une extension de 𝔽_p ; Riis 2026, lemme 2.5, dit que l'extension ne change pas le degré. On cherche une fonctionnelle L de degré d avec trois propriétés :
     - (i) L(∏ z_v^{j_v}) = 0 si Σ j_v ≢ 0 (mod 3), par invariance sous la rotation des couleurs ;
     - (ii) L s'annule sur les caractères neutres dont le support n'est pas contenu dans un disque de X_{k,r} de diamètre < c·g ;
     - (iii) sur un disque D, L est donnée par une famille de mesures sur les colorations propres de D, à valeurs dans 𝔽_p et cohérente entre disques emboîtés.
   - *Ce qui est déjà acquis.* La condition (ii) est celle de Grigoriev : un caractère non engendré vaut 0. L'obstruction, qui ne vit que sur des cycles non contractiles de longueur ≥ g, n'est pas vue en dessous du degré c·g.
   - *Ce qui reste.* La difficulté se concentre dans (iii). C'est une question de **disques**, donc planaire et simplement connexe : il faut un système cohérent de mesures signées modulo p sur les 3-colorations de quadrangulations du disque, l'analogue modulo p d'une spécification de Gibbs. C'est là que la candidate de C échoue, quand un sommet sépare deux morceaux.
   - *Exclusion de 𝔽₃.* Elle demande p ≠ 3 (pas de racine cubique de l'unité primitive en caractéristique 3), ce qui cadre avec « 𝔽₃ reste à part ».
3. **Forme forte, à énoncer.** Un design de degré c·g à coefficients dans ℤ[1/2] traiterait tous les p impairs d'un coup. Sa réduction modulo 3 donnerait un design sur 𝔽₃ : une réfutation de degré 6 de G_{4,3} sur 𝔽₃ réfuterait donc la forme forte, sans toucher la conjecture C pour p ≥ 5.

## Lectures à demander à l'auteur

| Lecture | Pourquoi | Accès vu |
|---|---|---|
| Buss, Grigoriev, Impagliazzo et Pitassi 2001, version revue (`journalfinal.pdf`, page de Buss à l'UCSD) | Paramètre exact du minorant de Tseitin : coupe équilibrée ou expansion ; cas des anneaux | gratuit, PDF de l'auteur |
| Grigoriev 1998, FOCS, p. 648–652 | Construction du design de Tseitin pour le Nullstellensatz | payant (IEEE), prix non relevé ; une version PDF semble exister sur la page de Grigoriev (`logic.pdmi.ras.ru`, fichiers « binomial ») |
| Alekhnovich et Razborov 2003, *Proc. Steklov* 242 | Cas non binomial : immunité et expansion, pour les contraintes d'arête de la coloration | non relevé |
| Biswas et Nenadov 2026, arXiv:2506.07700 (PDF) | Restriction affine vers le couplage parfait ; adaptation à Card(G*, 2) tordu | gratuit |
| Austrin et Risse 2022, *TheoretiCS* 1 | Couplage parfait aussi difficile que Tseitin | gratuit (revue en libre accès) |
| Okay, Roberts, Bartlett et Raussendorf 2017, arXiv:1701.01888 (PDF) ; Arkhipov 2012, arXiv:1209.3819 (PDF) | Groupe de coefficients de la classe, rôle de la planarité, torsion | gratuit |
| Ciardo et Živný 2023, arXiv:2210.08293 (PDF) | Construction des cristaux, témoins entiers de la hiérarchie AIP, pour l'adapter à ℤ[1/2] | gratuit |
| Buss, Impagliazzo, Krajíček, Pudlák, Razborov et Sgall 1996, *Computational Complexity* 6 | Designs pour le comptage modulo q sur 𝔽_p | payant (Springer), prix non relevé |
| Krajíček 2000 | Déjà demandé par la direction | payant |

## Sources consultées

**Carnet** : les six pièces de la mission ; la fiche du blocage « une borne qui tombe… » ; les familles 177 et 225 ; la fiche CYC-0080 (en partie) ; la fiche « recombiner les blocs » (ligne « Topologie, faisceaux » et sources) ; le registre `memoire/bibliographie.csv` (lecture seule, par `grep`).

**Pages web lues** :

| Source | Version | Statut |
|---|---|---|
| Berkholz et Grohe 2015, arXiv:1502.05912 | rendu ar5iv | `[lu]` (théorèmes 6.1 à 6.4, lemme 5.4, exemple 5.3) |
| Biswas et Nenadov 2026, arXiv:2506.07700 v2 | rendu HTML et page `abs/` | `[lu]` (théorème 1.1, lemme 2.4, méthode) |
| Pang 2026, arXiv:2610.00837 v2 | rendu HTML | `[lu]` (théorème 7.2, bibliographie) |
| Abramsky et Brandenburger 2011, arXiv:1102.0264 | rendu ar5iv, 100 000 premiers caractères | `[lu en partie]` (théorème 5.9, semi-anneaux) |
| Buss et coauteurs 2001, page de Buss (UCSD) | page HTML | `[résumé seulement]` |
| Ó Conghaile 2022, arXiv:2206.15253 | page `abs/` | `[résumé seulement]` |
| Göös et coauteurs 2024, arXiv:2205.02168 | page `abs/` | `[résumé seulement]` |
| Ciardo et Živný 2023, arXiv:2210.08293 | page `abs/` | `[résumé seulement]` |
| Okay et Raussendorf 2020, arXiv:1905.03822 ; Okay et coauteurs 2017, arXiv:1701.01888 ; Arkhipov 2012, arXiv:1209.3819 | pages `abs/` | `[résumé seulement]` |
| Krokhin, Opršal, Wrochna et Živný 2023, arXiv:2003.11351 | page `abs/` | `[résumé seulement]` |
| Mikša et Nordström 2015, arXiv:1505.01358 | page `abs/` | `[résumé seulement]` |
| Pitassi et Tzameret 2016, arXiv:1607.00443 | rendu ar5iv, sans la bibliographie | `[lu en partie]` (rien sur les designs ni sur Tseitin) |

**Par extraits de moteur seulement** : Grigoriev 1998 ; Alekhnovich et Razborov 2011 ; Göös, Kamath, Robere et Sokolov 2019 ; Göös, Kamath, Sotiraki et Zampetakis ; Ciardo et Živný « hollow shadow » ; Feldheim et Peled 2018 ; Fisk ; Mohar (équivalence de Kempe) ; Carù 2017 ; Abramsky, Mansfield et Barbosa 2012 ; Lauria et Nordström 2017.

**Requêtes web** (termes mathématiques seulement), quatorze en tout :
- Tseitin, degré et largeur arborescente en caractéristique ≠ 2 ;
- titre de Buss et coauteurs 2001 ;
- Lauria et Nordström, réduction ;
- cohomologie de la non-localité ;
- Grigoriev 1998 et Tseitin ;
- Nullstellensatz, PPA_p et TFNP ;
- preuves topologiques de contextualité ;
- Tseitin sur les grilles et expansion de bord ;
- Ciardo et Živný, cristaux ;
- Göös et coauteurs, « Adventures » ;
- Mohar, Kempe et enroulement ;
- Tseitin modulo q et groupes abéliens ;
- Fisk et homologie ;
- Feldheim et Peled ;
- Alekhnovich et Razborov, largeur de branche ;
- formules de coloration paire.

Les questions de dblp ont été refusées par une page anti-robot, non contournée.

**Bibliographie.** Les travaux absents du registre maître et des fichiers d'attente sont dans `memoire/bibliographie-a-integrer/2026-12-08-cyc91-ingredient-designs.csv`. Les autres y figurent déjà : BIB-07424, BIB-07905, BIB-07900, BIB-07800, BIB-07866, BIB-07878, BIB-07367, BIB-07809, BIB-07868, BIB-07594, BIB-07796, BIB-07797, BIB-07798, BIB-07143, BIB-07026, BIB-07656, BIB-07908, BIB-02980, BIB-07943, BIB-07936, BIB-07929, BIB-01195. Buss 1998 et Beame et Riis 1998 sont dans le fichier d'attente du cycle 91 ; Mohar et Seymour 2002 et Mohar, Simonyi et Tardos 2010 dans celui de la seconde recherche.

**Coût mesuré** : 62 appels d'outils, dont 17 recherches web, 16 pages lues, 4 requêtes par le sens et 9 par les mots dans le carnet, et deux passages de `verifier_bibliographie.py`. Aucun calcul. Le contrôle de bibliographie signale 31 citations sans ligne au registre maître. Toutes sont dans le nouveau fichier d'attente ou dans ceux du cycle 91 et de sa seconde recherche ; « Conghaile, Lichter et Pago 2025 » est un artefact de lecture qui désigne Lichter et Pago 2025 (BIB-07868).
