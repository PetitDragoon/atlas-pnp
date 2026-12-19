# CYC-0098 · Littérature

Statut — Rapport du bibliothécaire (phase 2), rédigé le 16 décembre 2026 dans un contexte neuf (modèle claude-opus-5-5).
- Lus : l'énoncé figé, la méthode de travail, l'adaptateur du workflow, les fiches et pièces du cycle 96 désignées par la direction.
- Le fichier des notes de la direction a été ouvert en parcourant le dossier du cycle. Aucune affirmation de ce dossier n'en est tirée : chaque énoncé ci-dessous renvoie à une source extérieure ou à une pièce du carnet, ou porte la marque `[Inférence]`.
- Aucun rapport d'exploration n'a été lu.
- Copies locales lues par extraction Ghostscript : Galesi 2023, Kunisky 2026 et Krajíček 2000.
- Xie 2026 a été lu en version HTML. À l'extérieur, seulement des pages HTML et des résumés : aucun PDF ouvert, rien téléchargé, aucun code tiers exécuté.

## Questions et réponses

**La littérature donne-t-elle déjà la valeur de D_p(n) ?** Seulement pour p > n, et sur ℚ.
- Le certificat déterminantiel à coefficients entiers donne D ≤ 2(n + 1) sur tout corps.
- La forme L_q de Kunisky 2026 (proposition 4.1), ou la forme A.1 de Xie 2026, donne le minorant 2(n + 1). Ces formes divisent par q(q − 1)⋯(q − k + 1) avec q = n. Elles restent donc valables sur 𝔽_p dès que n! est inversible, c'est-à-dire dès que p > n.
- D'où D_p(n) = 2(n + 1) pour p > n et sur ℚ. La déduction est complète : c'est le premier sens de la question 2.
- Pour p ≤ n, aucune source consultée ne donne de valeur, ni même une chute.

**Que sait-on de la croissance à p fixé ?** Qu'elle est linéaire, avec une pente comprise entre 1/2 et 2.
- Le minorant n/2 + 1 de Galesi 2023 (théorème 3.5) vaut sur tout corps, et le majorant 2(n + 1) aussi. Un palier est donc exclu.
- `[Inférence]` Le degré croît avec n, par une substitution de constantes. Il en résulte D_p(n) ≥ 2p pour tout n ≥ p − 1.
- La pente exacte n'est traitée par aucune source.

**Où la caractéristique entre-t-elle ailleurs en mathématiques, au même seuil p ≤ n ?**
- La symétrisation sur le groupe S_n, qui permute les n termes, divise par n! : elle n'est licite que pour p > n (théorème de Maschke).
- En caractéristique ≤ n, les sommes de puissances polarisées cessent d'engendrer les fonctions multisymétriques (Rydh 2007, d'après son introduction) : c'est l'échec du théorème de polarisation de Weyl (Domokos 2003).
- Les identités de trace de Razmyslov et Procesi deviennent, en caractéristique p, des identités sur les coefficients du polynôme caractéristique (Zubkov 1996).
- Aucune de ces sources ne parle de certificats ni de degré.

## Ce que le carnet savait déjà

Requêtes tapées le 16 décembre 2026, depuis la racine du projet. L'index par le sens (`manifeste.json`, 16 décembre 9 h 41) est postérieur à la dernière fiche modifiée (9 h 40).

**Par le sens** (`mots_sens.py -k 10`) :
1. « degré du Nullstellensatz de XY = I sur un corps fini selon la caractéristique ».
   - Résultats : la fiche du cycle 96 (rang 1), Kunisky et Yu, le cadrage T2 (b), le cadrage T1, le cadrage T2, la fiche du principe du rang faible (section « La caractéristique 2 »), le degré de la 3-coloration des Mycielski généralisés, les familles de veille 009 et 194, et la séparation des copies du degré.
2. « identités de trace et identités de Newton en caractéristique p pour les matrices de rang borné ».
   - Résultats : traces et conflits de lecture (sans rapport), les méta-mathématiques des bornes algébriques, la fiche du rang faible, la famille 326, la fiche du cycle 96, la famille 135, le concept « Borner les ressources », la famille 031, le cadrage T2 et le cadrage T2 (b).
   - Aucune fiche ne traite des identités de trace en caractéristique p.
3. « polynôme de bas degré nul sur les matrices de rang au plus n en caractéristique positive ».
   - Résultats : le cap set par le rang, la méthode polynomiale, le cadrage T2 (b), le blocage de la route 3-SAT du 11 décembre (puissances symboliques des idéaux déterminantiels), Kunisky et Yu, les méta-mathématiques, la fiche du rang faible, l'ETH comme permanent creux, le cycle 96 et le rang des différences.
4. « idempotent dont la trace vaut le rang modulo p ».
   - Résultats : la famille 207, « le masque rend le prolongement idempotent muet », la fiche du rang faible, les familles 029 et 030, Kunisky et Yu, la parité hors de AC⁰[p], le cadrage T2 (b) et la méthode du rang de coupure.
   - Aucune fiche ne relie la trace d'un idempotent à un certificat.

**Par les mots.**
- `memoire.py mots "Nullstellensatz caractéristique"` rend le cycle 96, les cadrages T1, T2 et T2 (b), le pont vers Tseitin, les Mycielski généralisés, Kunisky et Yu, la séparation des copies, les formules itérées, les méta-mathématiques et le rang faible.
- `memoire.py mots "trace Newton"` ne rend que des familles de veille sans rapport (030, 283, 109, 010).
- `rg -il "Newton|De Concini|Procesi|Razmyslov|Donkin|Zubkov|Domokos|déterminantiel"` sur `fiches/` rend :
  - la famille 201, qui cite Procesi 1976 pour les traces des mots matriciels ;
  - le blocage 3-SAT du 11 décembre, qui inscrit De Concini 1980 aux lectures nécessaires (non lu) ;
  - Kunisky et Yu, et le cadrage T2 (b).
  - Rien sur Donkin, Zubkov, Razmyslov ni Domokos.
- Le registre bibliographique contient déjà Procesi 1976, Vaccarino 2005, Rydh 2007 (famille 210), De Concini 1980, Bruns 1998, Bruns 2003 (route 3-SAT), Krajíček 2000, Ajtai 1994 et Riis 2026 (cycle 91). Aucun n'a de fiche dédiée.

**Lus en entier** : la fiche du cycle 96, le cadrage T2 (b), la fiche de Kunisky et Yu, les sections 1 à 5 et 9 à 10 de la démonstration v2 du cycle 96 (graduation, témoin moitié-moitié, transport, certificats de base, lemme de la quadrique, « Ce qui reste ouvert ») et les sections « Protocole » et « r termes, I₄ et I₅ » de son expérience. Lues en partie : la section « La caractéristique 2 » de la fiche du rang faible et le dossier de littérature du cycle 96 (lemme A.1).

**Bilan.**
- *Ce que le carnet avait.*
  - Le minorant A.1 de Xie, refait par le bibliothécaire du cycle 96, avec la condition « p > R ».
  - Le certificat déterminantiel, la forme L_q et le minorant n/2 + 1.
  - Le lemme de la quadrique (caractéristique 2, deux termes).
  - Les valeurs de I₄ et de I₅, et la conjecture C-559.
  - Les cadres d'Ajtai, de Krajíček et de Riis, au cycle 91, pour une autre famille.
- *Ce qu'il n'avait pas écrit.*
  - Que le minorant A.1, appliqué avec R = n, règle déjà tout le régime p > n sur 𝔽_p.
  - Que D_p(n) croît avec n, ce qui donne D_p(n) ≥ 2p.
  - Que la croissance est linéaire à p fixé, par Galesi 2023.
  - Aucun lien entre la question et la théorie des invariants en caractéristique p.

## 1. Le modèle et ses traductions

| Source | Leur objet | Dans le modèle du cycle |
|---|---|---|
| Galesi 2023, § 2.3, I(r, n) | Σ_{k∈[r]} x_{i,k} y_{j,k} − δ_{i,j}, i, j ∈ [n], r < n | leur n = notre n + 1, leur r = notre n ; y_{j,k} = notre y_{k,j} |
| Kunisky 2026, WRankⁿ_r(Iₙ) | XYᵀ = Iₙ, X et Y de taille n × r, variables réelles libres | leur n = notre n + 1, leur r = notre n ; Y transposée |
| Xie 2026, δ_R(T) | Σ_{r≤R} Π_i x_{r,i,j_i} − T_J, ordre n, sur ℂ | ordre 2, R = notre n, T = I_{n+1} ; même convention de degré (max deg(h_J F_J)) |
| Caminata 2023, degré de résolution | plus petit degré de la matrice de Macaulay qui donne une base de Gröbner | `[Inférence]` Pour un système sans solution, la base est {1}, et ce degré vaut exactement D_F |

La convention de degré est partout celle de l'énoncé : le degré des produits g·f, multiplicateurs compris. Galesi 2023 mesure le degré des lignes d'une preuve PC ; un certificat du Nullstellensatz de degré D en est une de degré D.

## 2. Question 2, premier sens : p > n donne D_p(n) = 2(n + 1)

**Théorème le plus proche.** Kunisky 2026, proposition 4.1, cas de base (copie locale, § 4.2, p. 12-13 `[lu]`). Pour U et V de taille N × q à indéterminées, la forme linéaire L_q est définie sur les monômes de degré ≤ 2q. Elle vaut
L_q[Π_{a∈S} U_{i_a,a} V_{j_a,a}] = ((q − |S|)!/q!) · Π_{a∈S} δ_{i_a,j_a}
sur les monômes dont les colonnes a ∈ S sont distinctes, avec chaque colonne portant exactement une variable U et une variable V, et zéro ailleurs. On pose L_q[1] = 1.
- Elle vérifie L_q[h·(UVᵀ)_{i,j}] = δ_{i,j} L_q[h] pour deg h ≤ 2q − 2.
- Par conséquent, aucune constante non nulle n'est combinaison des (UVᵀ)_{i,j} − δ_{i,j} à multiplicateurs de degré ≤ 2q − 2.
- Les auteurs écrivent : « a dual witness ruling out low-degree Nullstellensatz refutations ».
- Xie 2026, lemme A.1 (« Distinct-label functional », annexe A `[lu, HTML]`), est la même forme à tout ordre, pour tout T et tout R ≥ 1. Ses poids sont Π_r T_{J_r}/(R)_t, et elle donne δ_R(T) ≥ n(R + 1). L'annexe pose : « All polynomial rings are over ℂ unless rational coefficients are specified ».

**Hypothèses et traduction.**
- Kunisky 2026 énonce la proposition sur ℝ. Le cas de base n'utilise pourtant aucune positivité : c'est une identité entre coefficients. J'en ai relu la vérification ligne à ligne.
  - Pour h = Π_{a∈S} U_{i_a,a}V_{j_a,a} avec |S| = k ≤ q − 1, les termes de h·(UVᵀ)_{i,j} qui répètent une colonne valent 0.
  - Les q − k autres valent chacun δ_{i,j}·Π δ_{i_a,j_a}/(q)_{k+1}.
  - Leur somme vaut (q − k)/(q)_{k+1} = 1/(q)_k, avec (q)_k = q(q − 1)⋯(q − k + 1).
  - `[Inférence]` Sur 𝔽_p, la forme est définie, et l'identité (q − k)·(q)_{k+1}⁻¹ = (q)_k⁻¹ vaut, si et seulement si (q)_k est inversible pour tout k ≤ q, c'est-à-dire si q! est inversible, soit p > q.
- Avec q = n (nos n termes), N = n + 1 et la transposition de Y, la forme exclut tout certificat dont les multiplicateurs sont de degré ≤ 2n − 2, donc tout certificat de degré ≤ 2n.
- La graduation de l'énoncé (D pair) exclut alors 2n + 1. D'où D_p(n) ≥ 2(n + 1) pour p > n, et D_0(n) ≥ 2(n + 1) sur ℚ.
- Sur ℚ, la forme est rationnelle, de dénominateur n!. C'est le témoin dual exact que demande l'énoncé, et aucun transport modulo p n'est nécessaire.

**Majorant.** Kunisky 2026, § 4.1 `[lu]`.
- On choisit B = A_{I,J} inversible de taille n + 1 et M = X Yᵀ restreint. On a det M = 0 identiquement.
- Le télescopage colonne par colonne donne −det B = Σ H_{i,j}(M_{i,j} − B_{i,j}), avec des cofacteurs de degré ≤ 2n.
- Pour A = I_{n+1}, on a det B = 1 : le certificat est **à coefficients entiers**, de degré 2(n + 1), et il vaut sur tout corps.
- Le cycle 96 (démonstration v2, § 4.1, et expérience) en donne la variante par det(I + F) et l'a vérifiée pour I₃, I₄ et I₅.

**Déduction `[Inférence, complète]`.** Pour tout n ≥ 1 et tout premier p > n, ainsi que sur ℚ, D_p(n) = D_0(n) = 2(n + 1). Le degré des seuls multiplicateurs vaut 2n.
- C'est le premier sens de la question 2. Il est démontré par les deux pièces ci-dessus, sans calcul.
- Le cycle 96 l'avait noté comme « cité ; non redémontré ici ». La relecture de la proposition 4.1 ci-dessus en fait une déduction.
- **Contrôle.** Les valeurs calculées du cycle 96 sont conformes : I₄ vaut 8 sur 𝔽₅, 𝔽₇ et ℚ ; I₅ vaut au moins 10 sur 𝔽₅ et 𝔽₇.

**Pourquoi le seuil est p > n et non p ≥ n + 2.** `[Inférence]` La forme est invariante par permutation des n étiquettes de colonne. C'est la moyenne, sur le groupe S_n, d'un « design » à colonnes distinctes, et c'est cette moyenne qui divise par les (n)_k. Son domaine de validité est exactement celui du théorème de Maschke pour S_n : p ∤ n!.

## 3. Question 2, second sens : p ≤ n donne-t-il une chute ?

**Aucun théorème trouvé.** Aucune source consultée ne donne de certificat de degré < 2(n + 1) pour XY = I_{n+1}, sur aucun corps. Les antécédents les plus proches sont des mécanismes voisins. Aucun ne s'applique tel quel.

1. **Le lemme de la quadrique du cycle 96** (démonstration v2, § 4.3, démontré dans le carnet).
   - Une forme quadratique q nulle sur les tenseurs de rang un, de forme polaire B avec B(T, ·) = 0 et q(T) ≠ 0, donne un certificat de degré 2d **pour deux termes**.
   - `[Inférence]` Pour T = I_N, avec q = σ₂ (somme des mineurs principaux 2 × 2), on a B(I_N, y) = (N − 1)·tr y. La condition B(T, ·) = 0 s'écrit donc p | N − 1 = n. Pour n = 2, c'est p = 2.
   - La preuve utilise q(M) = B(U, W′), qui n'existe que pour deux termes : elle ne s'étend pas telle quelle à n termes. C'est le seul cas connu de chute démontrée.
2. **L'astuce de la trace de Galesi 2023**, proposition 3.1 `[lu]`.
   - Énoncé : pour M, M′ de rangs r < r′, sur tout corps dont la caractéristique ne divise pas r′ − r, le système XMYᵀ = M′, avec les axiomes d'inversibilité XX′ = X′X = I et YY′ = Y′Y = I, a une réfutation PC de degré 3 et une réfutation NS de degré 4.
   - Le ressort : 1 = (1/(r − r′))·[Tr(X₁₁Y₁₁ᵀ − I_{r′}) − Tr(Y₁₁ᵀX₁₁ − I_r)], puisque Tr(AB) = Tr(BA) est une identité.
   - `[Inférence]` Dans notre modèle, tr(XY − I_{n+1}) − tr(YX − Iₙ) = −1 identiquement, sur tout corps. Toute la difficulté est donc de dériver YX = Iₙ sans axiome d'inversibilité, ce qui coûte, à 2 près, autant que la réfutation. L'astuce ne donne pas de raccourci, et sa condition « p ∤ r′ − r » va dans l'autre sens : la caractéristique y nuit quand elle divise.
3. **Idempotents et trace modulo p.** `[Inférence]`
   - E = YX vérifie E² − E = Y(XY − I)X, en degré 4, et tr E ≡ n + 1 en degré 2.
   - Un idempotent n × n de rang k a la trace k modulo p. Le système {E² = E, tr E = n + 1} a donc une solution sur 𝔽̄_p si et seulement si n + 1 − p ≥ 0, c'est-à-dire **p ≤ n + 1**.
   - Dans le régime p ≤ n, ces deux conséquences ne suffisent donc à aucune réfutation : une chute devrait utiliser autre chose que l'idempotence et la trace.
4. **Le seuil p ≤ n en théorie des invariants.** Ce sont des faits voisins, sans degré de certificat.
   - **Symétrisation et polarisation.** Rydh 2007 `[lu : introduction, ar5iv]`.
     - Pour d points, les sous-anneaux engendrés par les sommes de puissances multisymétriques et par les fonctions élémentaires multisymétriques de degré ≤ d coïncident si d! est inversible (corollaire 6.8).
     - Les fonctions élémentaires seules engendrent dans quelques cas seulement, dont celui où (d − 1)! est inversible (proposition 7.18).
     - La borne de degré des générateurs est atteinte sur 𝔽_p pour d = p^s (Fleischmann 1998, d'après Rydh).
     - Vaccarino 2005 donne une présentation valable sur tout anneau `[résumé]`.
     - `[Inférence]` Après la graduation, un certificat S_n-invariant s'écrit avec les matrices de rang un U_k = x_{·,k} y_{k,·}, qui jouent le rôle de n « points ». Pour p > n, on peut toujours symétriser ; pour p ≤ n, non. C'est là que le minorant cesse de s'appliquer, ce qui ne prouve aucune chute.
   - **Identités de trace.**
     - Razmyslov 1974 et Procesi 1976 : en caractéristique 0, toutes les identités de trace des matrices n × n découlent de Cayley–Hamilton `[résumé]`.
     - Zubkov 1996 : sur un corps infini de caractéristique quelconque, les relations entre invariants de plusieurs matrices n × n découlent des coefficients σ_{n+1}, σ_{n+2}, … du polynôme caractéristique étendu `[résumé]`.
     - Donkin 1992 : les invariants sont engendrés par les coefficients des polynômes caractéristiques des monômes, en toute caractéristique `[résumé]`.
     - Domokos 2003 : le théorème de Weyl échoue pour les invariants matriciels en petite caractéristique (p ≤ n), d'après les travaux qui le citent `[non lu]`.
     - `[Inférence]` Le relais de tr(XY) = tr(YX) aux σ_j en caractéristique p est l'analogue invariant de la question. Aucune de ces sources ne mesure un degré de certificat.
   - **Théorèmes fondamentaux sans hypothèse de caractéristique.** De Concini 1976 ; nouvelle preuve chez Hashimoto 2005 `[résumé]`.
     - Les invariants de GLₙ agissant sur (X, Y) sont engendrés par les entrées de M = XY.
     - Leurs relations sont engendrées par les mineurs d'ordre n + 1 de M, en toute caractéristique.
     - `[Inférence]` En caractéristique 0, un opérateur de Reynolds rend un certificat GLₙ-invariant. On a alors 1 = Σ g_{ij}(M)(M − I)_{ij} + h(M)·det M dans k[M]. L'évaluation en M = I donne h ≠ 0, d'où deg h·det M ≥ n + 1 et max deg g ≥ n : c'est une seconde preuve du minorant 2(n + 1) sur ℚ.
     - En caractéristique p, GLₙ n'est jamais linéairement réductif, et cette preuve ne passe pas. Son échec ne dit rien de plus que le seuil de Maschke.
   - **Idéaux déterminantiels.** De Concini 1980 et Bruns 1998 `[résumé]`. La décomposition primaire des puissances des idéaux déterminantiels est connue en caractéristique 0 et en caractéristique « non exceptionnelle ». La borne exacte n'a pas été vérifiée sur le texte.
     - `[Inférence]` L'idéal de la variété des produits XY de taille (n + 1) × (n + 1) est engendré par det M en toute caractéristique. Aucun polynôme en M de degré < n + 1 ne s'annule sur les matrices de rang ≤ n, sur aucun corps. Une chute ne peut donc venir que de multiplicateurs non invariants, qui mélangent les n termes, comme dans le lemme de la quadrique.

**Première étape qui reste à prouver** `[Inférence]`.
- **(a) Chute à n = p.** Un certificat de degré < 2(p + 1) sur 𝔽_p pour I_{p+1}. Le cas p = 2 est le lemme de la quadrique ; le cas p = 3 est calculé (D₃(3) = 6) ; le cas p = 5 est inconnu.
- **(b) Propagation, lemme candidat non démontré.** Il suffirait de D_p(n + 1) ≤ D_p(n) + 2 pour propager la chute à tout n ≥ p. Galesi 2023, lemme 3.2, fait un pas de ce type de l'inversion r × r vers le principe du rang (« degree d + 2 NS refutation »), mais pas de n à n + 1.
- Sans (b), le second sens demande une construction directe pour chaque n.

## 4. Question 3 : la croissance à p fixé

**Théorème le plus proche.** Galesi 2023, théorème 3.5 `[lu]` : « I(r,n) (with or without the Boolean axioms) requires degree r/2 + 1 in PC over any field ».
- La preuve est une (1, 2)-réduction depuis le principe des tiroirs fonctionnel PHPⁿ_r : x_{i,k} = y_{i,k} = p_{i,k}, puis le lemme 2.2 (d'après Buss, Grigoriev, Impagliazzo et Pitassi 2001) et Razborov 1998 (PC degree r/2 + 1 pour PHPⁿ_r « over any field », non lu ici).
- Traduction : r = notre n. Un certificat du Nullstellensatz de degré D est une preuve PC de degré D. Donc D_p(n) ≥ n/2 + 1 pour tout p, et, D étant pair, D_p(n) ≥ 2⌈(n + 2)/4⌉.

**Déductions** `[Inférence]`.
1. **Monotonie.** D_p(n − 1) ≤ D_p(n) sur tout corps.
   - On fixe x_{n+1,n} = y_{n,n+1} = 1 et l'on met à 0 les autres variables de la dernière ligne de X, de la dernière colonne de Y, de la colonne n de X et de la ligne n de Y.
   - On obtient XY = diag(X′Y′, 1). Les équations f_{i,n+1}, f_{n+1,j} et f_{n+1,n+1} deviennent nulles, et les autres deviennent celles du système (n, n − 1).
   - Une substitution par des constantes n'augmente aucun degré.
2. **Minorant propre à p.** Par 1 et la section 2, D_p(n) ≥ D_p(p − 1) = 2p pour tout n ≥ p − 1.
   - Pour p = 3 : D₃(n) ≥ 6, conforme à la table (6, 6, 6 pour n = 2, 3, 4).
   - Pour p = 5 : D₅(n) ≥ 10 pour n ≥ 4.
3. **Croissance linéaire.** max(2p, 2⌈(n + 2)/4⌉) ≤ D_p(n) ≤ 2(n + 1).
   - Le degré est Θ(n) à p fixé, et la pente asymptotique est comprise entre 1/2 et 2. Un palier est impossible.
   - Pour p = 3, le minorant de Galesi dépasse 6 à partir de n = 11.
   - La pente exacte n'est donnée par aucune source.
4. **Dépendance en résidu.** Ajtai 1994 (résumé, par Krajíček 2019 dans le carnet) et Krajíček 2000, théorème 4.1 `[lu, copie locale]` : pour une famille uniforme de systèmes linéaires sur 𝔽_p, la résolubilité ne dépend, pour les grandes tailles, que de la taille modulo p^ν.
   - Le système « il existe un certificat de degré ≤ t » est une telle famille (Krajíček 2000, preuve du théorème 6.1). Notre famille est uniforme, avec un univers N = n + 1 et l'indice intérieur pris dans N ∖ {0}, comme pour ¬PHP chez Krajíček.
   - À degré t fixé, l'ensemble des n tels que D_p(n) ≤ t est donc, pour n grand, réunion de classes modulo p^ν. Avec la monotonie, il est fini, ce qui est cohérent avec le point 3 et ne donne rien de plus.
   - Le théorème 6.1 donne des minorants dès qu'une structure d'Euler porte une solution définissable. Une injection définissable N → N ∖ {0} en fournit une, par la substitution de Galesi, mais Krajíček n'en tire que des minorants en Ω(log N) pour NS. Riis 2026 (résumé, carnet) classe les profils de degré des familles uniformes symétriques en caractéristique positive ; notre famille à deux sortes n'est pas vérifiée dans son cadre.

**Ce qui reste à prouver.** La loi exacte, ou un majorant de pente < 2 pour p = 3. La table de la question 1 est le premier témoin. Aucune source ne suggère de forme : Lucas, valuation de n!, ou n + 1 modulo p.

## 5. Question 1 : ce que la littérature fixe dans la table

`[Inférence]` À partir des sections 2 et 4 :

| n | 𝔽₂ | 𝔽₃ | 𝔽₅ | 𝔽₇ | ℚ |
|---|---|---|---|---|---|
| 2 | 4 (C-551) | 6 | 6 | 6 | 6 |
| 3 | 6 (calculé, cycle 96) | 6 (calculé) | **8** (§ 2) | **8** | **8** |
| 4 | 8 (calculé) | 6 (calculé) | **10** (§ 2) | **10** | **10** |
| 5 | ≥ 8 (monotonie), ≤ 12 | ≥ 6, ≤ 12 | ≥ 10, ≤ 12 | **12** (§ 2) | — |
| 6 | ≥ 8, ≤ 14 | ≥ 6, ≤ 14 | ≥ 10, ≤ 14 | **14** (§ 2) | — |

- Les cases en gras sont démontrées par la section 2 : le certificat déterminantiel entier et le témoin L_n, explicites. Elles ne demandent qu'un contrôle mécanique.
- Six cases restent ouvertes : 𝔽₂, 𝔽₃ et 𝔽₅ pour n = 5 et 6. L'énoncé vise au minimum 𝔽₃ pour n = 5.
- Pour 𝔽₅, n = 5 est le cas « (a) chute à n = p » de la section 3.

## 6. Question 4 (facultative) : XY = I_{2n}

`[Inférence]` Le lemme de transport du cycle 96 (corollaire 3.2 (a), démontré : D(T) ≤ D(T′) si T′ est une image de T, à r fixé) s'applique. I_{n+1} est une image de I_{2n} par sélection de lignes et de colonnes. D'où :
- D(XY = I_{2n}) ≤ D_p(n) ;
- pour p > n, égalité à 2(n + 1), par la forme A.1, qui vaut pour tout tenseur ;
- le minorant de Galesi 2023 vaut aussi pour m = 2n.

## 7. Sources consultées sans résultat utile

- Margulies, Onn et Pasechnik (arXiv:1208.3346, page ar5iv) : degré des certificats pour la partition ; aucune symétrisation ni condition de caractéristique.
- Pages de résultats sur le « solving degree » (Caminata 2023, arXiv:2112.05579) : du vocabulaire seulement, rien sur XY = I.
- Recherches « Nullstellensatz degree rank principle positive characteristic » et « 2026 Nullstellensatz rank principle finite field » : aucune prépublication sur la question.
- Degré exact du Nullstellensatz du principe des tiroirs fonctionnel : non trouvé. Il bornerait ce que la réduction de Galesi peut donner.

## 8. Sources PDF à demander

Aucune n'est décisive pour une déduction : la section 2 se démontre avec les copies locales. Utiles pour la section 3, par ordre de priorité :
1. Domokos 2003 (chapitre d'actes chez Dekker, payant) : l'énoncé exact de l'échec du théorème de Weyl pour les invariants matriciels.
2. Zubkov 1996 (*Algebra and Logic*, payant) : la forme exacte des relations σ_{n+k} en caractéristique p.
3. Rydh 2007 (*Annales de l'Institut Fourier*, en accès libre, mais en PDF) : sections 6 et 7, sur les identités de Newton multisymétriques et le cas où d! n'est pas inversible.

## Table des références

| Clé | Auteurs | Année | Titre | Lieu | Identifiants | Statut |
|---|---|---|---|---|---|---|
| Galesi 2023 | N. Galesi, J. A. Grochow, T. Pitassi, A. She | 2023 | On the algebraic proof complexity of Tensor Isomorphism | CCC 2023 | arXiv:2305.19320 | lu (§ 2.1 à 2.3, § 3, copie locale) |
| Kunisky 2026 | D. Kunisky, X. Yu | 2026 | The sum-of-squares complexity of linear-algebraic principles | prépublication | arXiv:2611.05250 | lu (§ 4.1, § 4.2, copie locale) |
| Xie 2026 | Y. Xie | 2026 | Recursive Reasoning Exploration… Two-Term Tensor Decompositions | prépublication | arXiv:2611.02186 | lu (lemmes A.1 et A.2, HTML) |
| Krajíček 2000 | J. Krajíček | 2000 | Uniform families of polynomial equations over a finite field and structures admitting an Euler characteristic of definable sets | Proc. London Math. Soc. 81(2) | doi:10.1112/S0024611500012557 | lu en partie (résumé, th. 4.1 et 6.1, copie locale) |
| Razborov 1998 | A. A. Razborov | 1998 | Lower bounds for the polynomial calculus | Computational Complexity 7 | — | non lu (via Galesi 2023) |
| Ajtai 1994 | M. Ajtai | 1994 | Symmetric systems of linear equations modulo p | ECCC TR94-015 | — | résumé (carnet) |
| Riis 2026 | S. Riis | 2026 | Degree profiles of uniform polynomial consequences | prépublication | arXiv:2611.07280 | résumé (carnet) |
| De Concini 1976 | C. De Concini, C. Procesi | 1976 | A characteristic free approach to invariant theory | Advances in Math. 21 | doi:10.1016/S0001-8708(76)80003-5 | résumé |
| Hashimoto 2005 | M. Hashimoto | 2005 | Another proof of theorems of De Concini and Procesi | J. Math. Kyoto Univ. 45 | arXiv:math/0408429 | résumé |
| De Concini 1980 | C. De Concini, D. Eisenbud, C. Procesi | 1980 | Young diagrams and determinantal varieties | Invent. Math. 56 | doi:10.1007/bf01392548 | résumé (par citations) |
| Bruns 1998 | W. Bruns, A. Conca | 1998 | KRS and powers of determinantal ideals | Compositio Math. 111 | — | résumé |
| Procesi 1976 | C. Procesi | 1976 | The invariant theory of n × n matrices | Advances in Math. 19 | — | résumé |
| Razmyslov 1974 | Yu. P. Razmyslov | 1974 | Trace identities of full matrix algebras over a field of characteristic zero | Math. USSR-Izv. 8 | — | non lu |
| Donkin 1992 | S. Donkin | 1992 | Invariants of several matrices | Invent. Math. 110 | — | résumé (notices) |
| Zubkov 1996 | A. N. Zubkov | 1996 | A generalization of the Razmyslov–Procesi theorem | Algebra and Logic 35(4) | doi:10.1007/bf02367026 | résumé |
| Domokos 2003 | M. Domokos | 2003 | Matrix invariants and the failure of Weyl's theorem | Lect. Notes Pure Appl. Math. 235, Dekker | — | non lu (via citations) |
| Vaccarino 2005 | F. Vaccarino | 2005 | The ring of multisymmetric functions | Ann. Inst. Fourier 55 | doi:10.5802/aif.2111 | résumé |
| Rydh 2007 | D. Rydh | 2007 | A minimal set of generators for the ring of multisymmetric functions | Ann. Inst. Fourier 57 | doi:10.5802/aif.2312 | lu en partie (introduction, ar5iv) |
| Fleischmann 1998 | P. Fleischmann | 1998 | A new degree bound for vector invariants of symmetric groups | Trans. Amer. Math. Soc. 350 | — | non lu (via Rydh 2007) |
| Caminata 2023 | A. Caminata, E. Gorla | 2023 | Solving degree, last fall degree, and related invariants | J. Symbolic Comput. 114 | arXiv:2112.05579 | résumé |
| Margulies 2012 | S. Margulies, S. Onn, D. V. Pasechnik | 2012 | On the complexity of Hilbert refutations for partition | prépublication | arXiv:1208.3346 | lu en partie (ar5iv) |
