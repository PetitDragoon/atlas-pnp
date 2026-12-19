# CYC-0089 · Critique de la démonstration (contradicteur)

Contradicteur (agent Claude Opus, contexte neuf), 7 décembre 2026. Lu : l’[énoncé figé](../../01_PROBLEM/cycle-0089/spec.md) et la [démonstration](../DRAFTS/CYC-0089.md), en entier, et rien d’autre du projet. Les témoins ont été produits par mes propres programmes, avant toute comparaison avec les calculs du rédacteur, que je n’ai pas lus : `laboratoire/07_EXPERIMENTS/CYC-0089/contradicteur/` (bibliothèque standard, rangs exacts sur ℚ par `fractions.Fraction`, rangs sur 𝔽_p).

## Questions et réponses

**La borne inférieure c ≥ D·ρ peut-elle être battue par une matrice admissible ?** Non. La preuve (ensemble acyclique, bloc triangulaire de déterminant 1) est juste ligne à ligne, sur tout corps. Aucun témoin, ni sur ℚ ni sur 𝔽₂, 𝔽₃, 𝔽₅, et toutes les valeurs exactes annoncées se retrouvent : R = 1, (r = 2, R = Q), (2, 3, 2) = 8, (2, 4, 3) = 10, et 8 ≤ c(3, 2, 2) ≤ 9.

**Le plancher E\* ≥ n·min(1/50, ε₀) tient-il ?** Oui. Chaque étape (P1) à (P9) se vérifie, ainsi que les constantes et le seuil, et un balayage du minorant sur des grilles de choix admissibles ne descend jamais sous la borne (2^12 ≤ ℓ ≤ 2^60). En revanche, le **Θ** du corollaire 15 repose sur une majoration que la démonstration ne prouve pas. Avec les paramètres de la référence pris à constante 1, cette majoration sort du modèle : la contrainte 12D² ≤ M est violée dès que ℓ est grand. Un choix admissible donne bien la majoration (esquisse en O1, contrôle numérique) : l’objection se lève.

**Que reste-t-il de fragile ?** Pour l’essentiel, une portée annoncée un peu plus large que ce qui est prouvé : le Θ (O1), « dès que R ≥ √Q » (O2) et la dépendance au corps des majorations (O3). Il reste aussi des points de rédaction. Je n’ai trouvé aucune étape fausse.

## Verdict par énoncé

| Énoncé | Verdict | Raison |
|---|---|---|
| Th. 1 (réduction au minrang) | tient | Les deux sens sont vérifiés. Contrôle : rang(I − M) égal sur les prolongements construits (petits_cas). |
| Lemme 2 (bloc triangulaire) | tient | L’ordre des puits donne une sous-matrice triangulaire inférieure à diagonale 1. |
| Th. 3 (potentiel) | tient | φ(a) croît d’au moins 1 le long des arcs internes à S_φ ; |S_H| = D·ρ. |
| Th. 4 (a) | tient | La majoration par la fonction caractéristique est correcte (χ ≥ 0 car s ≤ 1/4). 231 840 triplets sans violation. |
| Th. 4 (b) | tient | Contrôle exact en entiers : 80 200 couples, Q ≤ 400. Récurrence de C(2Q, Q) ≥ 4^Q/(2√Q) vérifiée pour Q ≤ 400. |
| Th. 4 (c) | tient | Second cas : Q ≥ 16 est impliqué par √Q ≤ R ≤ Q/4. Contrôle exact, Q ≤ 400. |
| Lemme 5 | tient | 327 556 contrôles. Les 133 alertes flottantes sont toutes au bord α = 1 ; reprises en Fraction, aucune n’est une violation. |
| Th. 6 (a)–(d) | tient | Constantes 2,854, 2,533 et 16,3 recalculées ; 67,5 aussi. 708 044 cas pour (a), aucune violation. |
| Th. 7 (R = 1) | tient | Rang de I − V₀ = N(N − 1)/2 et ensemble acyclique de même taille, sur six couples (r, Q). |
| Prop. 8 (cliques) | tient | (i) 8 groupes pour (2, 3, 2) et 10 pour (2, 4, 3), matrices admissibles et rangs 8 et 10. (ii) admissible, de rang (r(r − 1)/2)^Q. |
| Th. 9 (i)–(iv) | tient avec réserve | Valeurs retrouvées. Pour (iv), l’ordre de l’ensemble acyclique n’est pas donné (O6). |
| Prop. 10 (famille V₀ f(W₀)) | tient | Construction explicite contre formule spectrale pour 4 couples (r, Q), tous R et polynômes aléatoires : rangs égaux, admissibilité vérifiée. |
| Non-optimalité de la famille | tient | Meilleure valeur de la famille, par énumération exhaustive : 10, 13, 9 et 67 pour (2, 3, 2), (2, 4, 3), (3, 2, 2) et (2, 4, 2). |
| Th. 11 (i)–(iii) | tient | Fenêtre exacte ≤ forme à deux termes ≤ 2e^{−x/2}, et D·ρ ≤ min(fenêtre, \|B′\|/2) : 32 760 triplets (r ≤ 9, Q ≤ 90), en Fraction pour la fenêtre. |
| Th. 12 (i)–(iv) | tient avec réserve | Les inégalités sont justes. Le « Θ avec constantes absolues » de (iii) a besoin de la borne ln 2 de (i) pour x proche de 1 (O5). La dépendance au corps de (i) n’est pas dite (O3). |
| Réponse à la question 1 | tient | Elle découle de 4 (a) et 4 (b). |
| Prop. 13 (plafond des indépendants) | tient | La preuve utilise McDiarmid 1989, cité. Contrôle exhaustif de max \|A\|\|Δ\| sur (2, 2), (2, 3), (2, 4) et (3, 2) : toujours ≤ D·e^{−x}. |
| Th. 14 (plancher) | tient | Les constantes de (P1) à (P9) sont recalculées. h(λ) > 0 sur [24, 224] au pas 0,001. ε₀ ≥ λ²/(4√ℓ) pour λ ∈ {24, …, 100}. Minorant balayé sans violation. |
| Corollaire 15 (Θ) | à corriger | La majoration O n’est ni prouvée ni utilisable telle quelle dans le modèle (O1). |
| Th. 16 (i)–(iv) | tient avec réserve | (iii) : 20 K aléatoires équilibrés, S_φ toujours acyclique. (iv) : le cas k = 1 n’est pas couvert par la définition de c (O4). |
| Th. 17 (grappes) | tient | Les deux exemples sont retrouvés : 36 et 36 = \|X\|/4. |
| Prop. 18 (i)–(v) | tient | (iv) : clique admissible, rang 1, 1/36 < 9/256. (ii), (iii) : équilibre et diamètres vérifiés. |
| Th. 19 (équilibre, R ≲ √Q) | tient | Preuve vérifiée, y compris la nullité en moyenne des covariances. Sur des K équilibrés aléatoires et dégénérés, un ξ tiré atteint la borne. |
| Obligation ouverte O1 du rédacteur | bien posée | Je n’ai trouvé ni contre-exemple ni preuve. |

## Objections

**O1 — majeure. Corollaire 15, question 2 des « Questions et réponses », état des obligations L14 : le Θ s’appuie sur une majoration que les contraintes du modèle n’autorisent pas telle qu’elle est transcrite.**
*Endroit.* « Avec la borne O de la référence de l’énoncé, E\*(n) = Θ(n·(log log n)²/√log n) », et le corollaire 15.
*Témoin.* E\*(n) est un minimum sur les choix qui respectent 12D² ≤ M ≤ 3n, soit 4Q·log₂ r ≤ ℓ − 2. Avec les paramètres de la référence, r = √log n/(log log n)² et Q = log n/log log n, on a 4Q log₂ r = 2ℓ(1 − 4 log log log n/log log n)·(1 + o(1)) : le rapport à ℓ tend vers 2. `plancher.py` (partie 3) donne 4Q log₂ r/(ℓ − 2) = 1,03 à ℓ = 2^40 (logarithmes naturels), 1,21 à 1,28 à ℓ = 2^60 et 1,47 à 1,51 à ℓ = 2^100. La contrainte est donc **violée** pour ℓ grand, quelle que soit la base des logarithmes. Le « O » cité vient donc d’un choix hors du modèle, ou dépend de constantes cachées dans les « ≈ » que ni l’énoncé ni la démonstration ne fixent. La démonstration écrit d’ailleurs : « Ce cycle ne redémontre pas le O ».
*Pour la lever.* Prouver la majoration dans le modèle ; c’est court. Pour ℓ = log₂ n grand et λ = log₂ ℓ, on prend :
- r = 2^{⌈λ/2⌉}, d’où √ℓ ≤ r ≤ 2√ℓ ;
- Q = ⌊(ℓ − 6)/(4 log₂ r)⌋, d’où 12D² ≤ 12·2^{ℓ−6} < n ≤ M ; la contrainte 2Qr² ≤ n est immédiate ;
- R = ⌈√(2Q·ln(12 r (2Q log₂ r + 1)√ℓ))⌉, et M₀ = V₀ f(W₀) sur une fenêtre centrée.

Le théorème 11 (iii) et h ≤ 2M/D ≤ 6n/D donnent T₂/n ≤ 12 r e^{−R²/(2Q)}(2Q log₂ r + 1) ≤ 1/√ℓ. Ensuite T₃/n = 2/r ≤ 2/√ℓ. Enfin T₁/n ≤ y log₂(2e/y) + o(1/√ℓ), avec y ≤ 3R/Q, car C_q ≤ (q + 1)·2^q·(en/q)^q pour q ≤ 2n/3. Ici R²/Q ≈ 4 ln ℓ et 1/Q ≈ 2λ/ℓ, donc R/Q ≈ √(8 ln 2)·λ/√ℓ ≈ 2,36·λ/√ℓ, et T₁/n ≈ 3·2,36·(λ/2)·λ/√ℓ ≈ 3,5·λ²/√ℓ. On obtient E\*(n) ≤ (3,5 + o(1))·n·λ²/√ℓ, qui encadre avec le théorème 14 : **Θ démontré avec des constantes asymptotiques dans [1,67 ; 3,6]**. Contrôle numérique, et non preuve (`plancher.py`, partie 2, majorant minimisé sur une grille de choix admissibles) : E_up/(n·λ²/√ℓ) vaut 1,23 ; 1,38 ; 1,84 ; 1,94 ; 2,79 ; 3,33 ; 3,25 pour λ = 12, 16, 24, 30, 40, 50, 60.

**O2 — mineure. « Questions et réponses », première réponse : « ln(D/c) reste d’ordre R²/Q dès que R ≥ √Q ».** Le théorème 12 (iii) ne le prouve que pour √Q ≤ R ≤ Q/8 et Q ≥ 64 ; le théorème 12 (ii), pour r pair, va jusqu’à Q/4. Pour Q/8 < R ≤ Q, aucun énoncé de la démonstration ne donne la majoration de ln(D/c) en O(x). On la lève en une ligne : ρ ≥ P[X = Q, X′ = 0] = s^Q ≥ (2/9)^Q, donc ln(D/c) ≤ Q ln(9/2) ≤ 64 ln(9/2)·x quand R ≥ Q/8. Il faut l’écrire, ou restreindre la phrase.

**O3 — mineure. Section 9 (corps) et théorème 12 (i).**
(a) La section 9 dit que les théorèmes « 12 (minorations) » valent sur tout corps. La formule est ambiguë. Le théorème 12 (i), ln(D/c) ≥ x/2 − ln 2, est une **majoration de c**, et il vient de V₀ f(W₀) (théorème 11 (iii)). Il n’est donc établi ni en caractéristique 2 (Π_s n’y est pas diagonalisable et W₀ contient ½), ni en petite caractéristique impaire. Sur 𝔽₂, seules restent les majorations par l’échange et par les cliques. Pour r = 2, la construction par codes de la proposition 8 (i) ne peut pas donner de décroissance exponentielle en x : il faudrait des codes binaires de distance relative au-delà de ½, et la borne de Plotkin 1960 les limite à une taille bornée. **Que c_{𝔽₂}(r, Q, R) décroisse en e^{−Ω(x)} est donc ouvert**, et la démonstration ne le signale pas. Le plancher du théorème 14 vaut sur tout corps, mais le Θ ne vaut que sur ℚ.
(b) En sens inverse, la condition « caractéristique 0 ou > Q » est plus forte que nécessaire. Le théorème 11 (ii) vaut sur 𝔽_p dès que p est impair et p ≥ R. Les R entiers consécutifs de 𝓘 sont alors distincts modulo p, l’interpolation de Lagrange existe, et le rang vaut au plus Σ_{j ∉ 𝓘} mult(j) : le vecteur de base d’indice j est annulé dès que j ∈ 𝓘, que j réduit modulo p soit pris ou non. À reformuler.

**O4 — de rédaction. Théorème 16 (iv).** Pour r = 2, on peut prendre k = 1 ≥ r/2, et K est alors équilibré ; l’énoncé renvoie à c(1, Q, R), qui n’est pas défini (l’énoncé suppose r ≥ 2). La valeur vaut 0 de façon triviale (X ∩ B′ = ∅). Il faut ajouter « k ≥ 2 », ou poser c(1, Q, R) = 0.

**O5 — de rédaction. Théorème 12 (iii).** Pour conclure « ln(D/c) = Θ(R²/Q) avec des constantes absolues », la démonstration utilise la minoration x/2 − ln 2, qui est négative pour x < 2 ln 2 et nulle à x = 4 ln 2. Pour x ≥ 1, il faut écrire max(ln 2, x/2 − ln 2) ≥ x/4. Le minimum du rapport, atteint en x = 4 ln 2, vaut 1/4.

**O6 — de rédaction. Théorème 9 (iv).** Pour (3, 2, 2), l’ensemble acyclique est donné sans ordre, alors que (ii) et (iii) en donnent un et peuvent se « lire à la main ». J’ai vérifié par tri topologique (`petits_cas.py`) qu’il est acyclique et contenu dans B′. Il faut donner l’ordre.

**O7 — mineure, portée du théorème 14.** L’énoncé dit « quelle que soit la matrice admissible M₀ ». Cette conclusion porte sur le modèle de coût tel qu’il est écrit, où le coût (2D + 1)^L est appliqué à toute M₀ rationnelle. Rien ne garantit qu’une routine de comptage réelle avec une M₀ quelconque (coefficients non entiers, matrice dense) ait ce coût. Le cadre de l’énoncé l’impose, et la démonstration le dit en partie (« Ce que le théorème ne dit pas ») ; je demande seulement de dire explicitement que « quelle que soit M₀ » s’entend dans le modèle.

Je n’ai **aucune objection bloquante** : aucune étape fausse, aucune constante fausse, aucun quantificateur perdu dans les preuves des théorèmes 1 à 19.

## Hypothèses réellement employées et essais de retrait

| Hypothèse | Où elle sert | Essai de retrait |
|---|---|---|
| r pair | Th. 4 (b), (c) (p_H = ½, symétrie de X + Q − X′) ; Th. 12 (ii) | Th. 6 la retire, avec une constante d’exposant moins bonne (67,5 au lieu de 8) et l’exposant asymptotique 1/(4s) = r²/(r² − 1). Le th. 14 vaut pour tout r, via (P1) : s ≥ 0,249975 car r > 100. Retrait **démontré**. |
| Corps ℚ | Majorations : Prop. 10, Th. 11 (ii), (iii), Th. 12 (i), (iv) côté bas | Les minorations (lemme 2, Th. 3, 4, 6, 7, 9, 14, 16 (iii), 17, 19) valent sur tout corps : déterminant 1. Les majorations par V₀ f(W₀) valent pour p impair ≥ R (O3 b). En caractéristique 2 et pour p < R, la décroissance exponentielle de c est **ouverte** (O3 a). |
| h ≥ M/D | (P4) | Indispensable. Si des étiquettes restent vides (h < M/D), le terme de mesure peut tomber et le plancher n’est plus démontré. La démonstration le dit. |
| L = r·h·c | (P4), (P5), (P7) | Sans le facteur r (L = h·c), (P5) donne Γ ≳ ln(1/ε) au lieu de ln(r/ε) ≥ 2 ln(1/ε). (R/Q)² reste ≳ L²/ℓ, et l’ordre λ²/√ℓ subsiste avec une constante divisée par 2 environ. C’est un raisonnement de ma part, non rédigé en détail. |
| (2D + 1)^L pour toute M₀ | (P4) | Hypothèse du modèle (O7). Hors modèle, rien n’est démontré. |
| 12D² ≤ M | (P2), (P7) | Essentiel : il donne 1/Q > 4 log₂ r/ℓ. Remplacé par D ≤ n^{1−δ}, seules les constantes changent. Retiré, Q peut croître et le plancher n’est plus démontré. |
| 2Qr² ≤ n | (P3), seulement pour q ≥ 1 | Inessentiel. |
| Arrondis de q | (P3), (P8) | Bien traités : y > 3R/Q − 1/n, puis 1/n ≤ 0,0038·L/√ℓ dès que ℓ ≥ 16. |
| Seuil n₀ = 2^{2^{27}} | Forme λ²/(4√ℓ) | Pour ℓ < 2^{26,75}, ε₀ > 1/50 et le théorème ne dit que E ≥ n/50. Minimum de mon minorant sur grille : E/n ≥ 0,056 à λ = 27 et ≥ 0,12 à λ = 24 ; le plancher annoncé est donc faible aux tailles accessibles, comme la démonstration le dit. |
| Référence O de l’énoncé | Corollaire 15 seulement | Voir O1 : les paramètres transcrits sont inadmissibles ; on la remplace par un choix explicite. |
| Équilibre de K | Th. 19 (Σ_g p_{tg}² ≤ 2/r) | Pour r = 2, l’équilibre ne contraint rien (Prop. 18 (i)) ; le retrait est **réfuté** par les exemples de la démonstration. |

## Témoins et calculs

Tous les programmes sont dans `laboratoire/07_EXPERIMENTS/CYC-0089/contradicteur/`, et chacun écrit sa sortie dans un fichier `*_sortie.txt`.

- **`petits_cas.py`**
  - R = 1 sur six couples (r, Q) ≤ (3, 2) : ensemble acyclique de taille N(N − 1)/2 et rang exact de I − V₀ égal à N(N − 1)/2.
  - r = 2, R = Q pour Q ≤ 4 : une clique, rang 1. R = Q pour (3, 1), (3, 2) et (4, 2) : (r(r − 1)/2)^Q cliques, matrice admissible de ce rang.
  - Matrices des codes pour (2, 3, 2) et (2, 4, 3) : 8 et 10 groupes, admissibles, de rangs 8 (exact sur ℚ) et 10 (sur 𝔽_{1000003}, la structure en blocs donnant le rang sur ℚ).
  - Les trois ensembles acycliques annoncés sont valides.
  - Famille V₀ f(W₀) : formule spectrale égale à la construction explicite par produits de Π_s, sur 4 couples (r, Q), tous les R et 3 polynômes aléatoires par R. Meilleures valeurs de la famille : 10, 13, 9, 67, 28 et 1.
  - 40 matrices admissibles aléatoires par triplet, sur 9 triplets, de densités 5 à 100 %, sur ℚ, 𝔽₂, 𝔽₃ et 𝔽₅ : aucun rang sous D·ρ. Les rangs aléatoires restent loin de l’optimum ; ce test est faible, et c’est la preuve du lemme 2 qui fait foi.
- **`inegalites.py`**, flottants avec marge relative de 10⁻⁹ à 10⁻¹² et entiers exacts pour r pair.
  - Th. 4 (a), 6 (a)–(d) et 12 (iii) : r ∈ {2, …, 13, 16, 17, 100, 101, 1000, 1001}, Q ≤ 160, tous les R.
  - Th. 4 (b), (c) : exact, Q ≤ 400.
  - Lemme 5 : 16 valeurs de p, de 0,001 à 0,999, Q ≤ 200.
  - Th. 11 (iii) et D·ρ ≤ min(fenêtre, |B′|/2) : r ≤ 9, Q ≤ 90, fenêtre en Fraction.
  - Prop. 13 : exhaustif.
  - Constantes de (P1) à (P9) et du seuil.
  - Résultat : **0 violation**, en dehors de 133 alertes au bord α = 1 exactement, levées par `lemme5_exact.py` (321 153 cas en Fraction, 0 violation).
- **`plancher.py`**
  - (1) Minorant de E/n valable pour toute M₀ : c ≥ D·ρ, ρ minoré par un terme b(k)b(k − R), h ≥ n/D, T₁ ≥ q log₂(2n/q). Il est minimisé sur des grilles de (r, Q, R) admissibles pour λ = 12, …, 60. Il ne passe jamais sous min(1/50, ε₀) ; en unités λ²/√ℓ, il vaut 0,45 à 1,71, contre 0,14 à 0,66 pour ε₀.
  - (2) Majorant explicite admissible : voir O1.
  - (3) Inadmissibilité des paramètres de la référence pour ℓ grand.
  - Pour Q > 10⁶, lgamma perdant toute précision, j’emploie un minorant de Stirling, énoncé dans le code.
- **`etiquettes.py`** : Prop. 18 (ii)–(iv), th. 17 sur les deux exemples, th. 16 (iii) sur 20 K équilibrés aléatoires, th. 19 sur des K équilibrés de taille 300 (r = 3, Q = 100 ; r = 5, Q = 64) et sur des K dégénérés. Aucun contre-exemple.
- **`c9_controle.py`** : pour r = 2, Q = 256, R = 64, ln(D/c)/x ∈ [0,7916 ; 1,1619]. Je retrouve ainsi l’encadrement [0,79 ; 1,16] de la démonstration.
- **`c322_recherche.py`, `c322_glouton.py`** : recherche locale d’une représentation vectorielle de rang 8 pour (3, 2, 2) sur 𝔽₂, 𝔽₃, 𝔽₅ et 𝔽₇. Le contrôle échoue : la même recherche **ne retrouve pas le rang 9**, pourtant connu, en 3 000 à 4 000 pas. La recherche est donc trop faible et **ne dit rien** de c(3, 2, 2). Je n’en tire aucune conclusion.

Tout ce qui précède est « aucun contre-exemple sur tel domaine fini », sauf les valeurs exactes, qui sont démontrées : bornes inférieure et supérieure égales, chacune certifiée par une matrice ou un ensemble explicite.

## Ce qui est prouvé, testé sur un cas, encore ouvert

- **Prouvé, relu ligne à ligne :**
  - les théorèmes 1, 3, 4, 6, 7, 11, 14, 16, 17 et 19, le lemme 2, le lemme 5, les propositions 8, 10, 13 et 18 ;
  - les valeurs exactes c(r, Q, 1) = N(N − 1)/2, c(2, Q, Q) = 1, c(2, 3, 2) = 8 et c(2, 4, 3) = 10 ;
  - l’encadrement ln(D/c) = Θ(R²/Q) pour √Q ≤ R ≤ Q/8 sur ℚ, avec la réserve de rédaction O5 ;
  - le plancher E\*(n) ≥ n·min(1/50, ε₀(log₂ n)), valable pour toute M₀ admissible, dans le modèle.
- **À compléter pour annoncer Θ :** la majoration O dans le modèle (O1). Je la crois vraie, avec une constante ≈ 3,5 ; je l’esquisse et la contrôle numériquement, mais ce n’est pas une preuve rédigée. Il faut aussi l’extension à R > Q/8 (O2).
- **Testé sur des cas seulement :** l’absence de matrice qui battrait la borne sur ℚ et sur 𝔽_p (aléatoire, faible) ; les inégalités sur des domaines finis.
- **Encore ouvert :**
  - c(3, 2, 2) ∈ {8, 9} : ma recherche est non concluante ;
  - la constante κ de l’exposant ;
  - la décroissance de c en caractéristique 2 et pour p < R (O3 a) ;
  - l’obligation O1 du rédacteur sur les étiquettes partielles, pour √Q ≪ R ≤ Q(1 − 2/r) ;
  - tout schéma hors du modèle de coût.
