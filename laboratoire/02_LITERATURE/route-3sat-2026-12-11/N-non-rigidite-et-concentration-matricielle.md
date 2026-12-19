# Route 3-SAT · Dossier N · Non-rigidité, rigidité par lignes et par blocs, concentration matricielle, discrépance

Statut — Dossier de bibliothécaire rendu le 10 décembre 2026 (dossier daté du 11) au lead de la route « Accélérer 3-SAT ». Agent Claude Opus, contexte neuf, web seul (pages arXiv « abs », ar5iv, arxiv.org/html, pages de revues et d'auteurs ; aucun PDF ouvert, aucun téléchargement). Il complète le [dossier I](../route-3sat-2026-12-07/I-minrang-et-rigidite.md) par des lectures directes ; il ne le recopie pas.

Marques de lecture : `[lu : …]` = passage lu sur une page HTML (texte intégral ar5iv ou arxiv.org/html, ou page de revue) ; `[résumé seulement]` = résumé ou notice ; `[de mémoire]` = non relu pendant ce travail ; `[déduction]` = calcul personnel, élémentaire, à faire relire. Les pages ar5iv ont été lues par un outil qui rend le texte par morceaux de 100 000 caractères et paraphrase au-delà de courtes citations : les énoncés « lu » ci-dessous sont fidèles aux formules relevées, mais une relecture humaine des numéros de théorèmes reste utile.

---

## Requêtes faites

| Outil | Requête ou page | Ce qu'elle a rendu |
|---|---|---|
| WebFetch | ar5iv 1611.05558 (Alman et Williams) | Théorèmes 1.1, 1.2, 1.5, annexes B à D ; structure des erreurs |
| WebFetch | ar5iv 1708.01646, arxiv.org/abs/1708.01646, theoryofcomputing.org v015a008 | Théorème 1.3, lemme 2.1 (Croot–Lev–Pach) ; notice ToC 15(8) |
| WebFetch | ar5iv 1902.07334 (Dvir et Liu) | Définitions 2.12, 2.13, 1.3 ; théorèmes 1.4, 1.5, 1.8, 3.1, 4.7 |
| WebFetch | arxiv.org/abs/2103.05631 (Kivva) | Résumé, notice MFCS 2021 |
| WebFetch | ar5iv 2102.11992 (Alman, Kronecker) | Théorèmes 1.1, 1.8, lemmes 1.4, 4.2 ; support des erreurs |
| WebFetch | ar5iv et abs 1811.02725 (Dvir, Golovnev, Weinstein) | Définitions 2, 3, 5, 6 ; théorèmes 1, 2, 7, 8, 9 ; proposition 2 |
| WebFetch | ar5iv et abs 1910.11921 (Natarajan Ramamoorthy et Rashtchian) | Définition de (r, t)-rigide, théorèmes 1 et 2 |
| WebFetch | arxiv.org/abs et arxiv.org/html 2009.09460v1 (Ramya) | Théorème 2.3, argument du mineur intact, § 3.4 (motifs π) ; la seconde moitié et la bibliographie n'ont pas été rendues |
| WebFetch | ar5iv 1004.4389 (Tropp), deux morceaux | Théorèmes 1.1, 1.4, 1.6, 5.1, corollaire 5.2, remarque 5.3, théorème 6.1 ; référence d'Ahlswede et Winter |
| WebFetch | arxiv.org/abs/quant-ph/0012127 | Notice et résumé d'Ahlswede et Winter |
| WebSearch | « Kumar Lokam Patankar Sarma Using elimination theory to construct rigid matrices » | arXiv 0910.5301, FSTTCS 2009, Computational Complexity 23 |
| WebFetch | ar5iv 0910.5301 | Théorèmes 5, 7, 17 ; définition 18 ; § 5.1 (non-semicontinuité) ; proposition 19 |
| WebSearch | « border rigidity » OR « rigidity of matrix polynomials » OR « parametrized rigidity » | Gesmundo, Hauenstein, Ikenmeyer, Landsberg (arXiv 1310.1362) ; rien sous les deux autres expressions |
| WebFetch | ar5iv 1310.1362 | Définition de la rigidité de bord, composantes, dimension (2.1.2) |
| WebSearch + WebFetch | « Kumar Volk … rigidity polynomial degree », abs 2003.12938v2 | Résumé de Kumar et Volk (degré poly(n)) |
| WebSearch | Friedman 1993 « A note on matrix rigidity » ; page HTML de l'auteur (cs.ubc.ca) | Notice Combinatorica 13(2) ; résumé (rigidité par lignes) |
| WebSearch | Shokrollahi, Spielman, Stemann « A remark on matrix rigidity » | Notice IPL 64(6) ; citations secondaires ; pas de texte |
| WebSearch | Paturi Pudlák « Circuit lower bounds and linear codes » ; page ECCC TR04-004 | Notice et résumé ; définitions lues chez Dvir, Golovnev, Weinstein |
| WebSearch + WebFetch | Lokam « Complexity lower bounds using linear algebra » ; nowpublishers.com | Notice (FnT TCS 4(1–2), 2009) ; page éditeur refusée (403) |
| WebFetch | arxiv.org/abs/2011.09093 et ar5iv (Mittal et Raz) | Définitions 5, 9, observation 10 (rigidité par blocs) |
| WebSearch | Lovász Spencer Vesztergombi « Discrepancy of set-systems and matrices » | Notice EJC 7(2) ; suites (Matoušek 2013, Jiang et Reis) |
| WebFetch | ar5iv 2108.07945 (Jiang et Reis) ; ar5iv 1311.6204 (Nikolov et Talwar) | Énoncé de la borne du déterminant ; borne spectrale de discrépance vectorielle |
| WebSearch ×2 | borne par valeurs propres, plan projectif fini, √q | Potukuchi (arXiv 1907.04117), Spencer 1988 cité ; pas de page HTML de Matoušek ni de Chazelle |
| WebFetch | ar5iv et abs 1907.04117 | Théorème 1.1 (borne supérieure spectrale) |
| Écartés | PDF de Friedman, Paturi–Pudlák, Chazelle–Lvov, notes de cours de Nikolov | Non ouverts (règle : aucun PDF) |

---

## 1. Non-rigidité par la méthode polynomiale

Définitions en usage (Dvir et Liu, déf. 2.12 et 2.13) [lu : ar5iv 1902.07334, § 2] :
- **rigidité totale (de Valiant)** R_M(r) : le plus petit s tel que M = A + B, avec A ayant au plus s cases non nulles **en tout** et rang B ≤ r ;
- **rigidité régulière** r_M(r) : le plus petit s tel que A a au plus s cases non nulles **dans chaque ligne et chaque colonne**. Elle est plus faible ; une non-rigidité régulière est donc un résultat plus fort.
- Une famille est « Valiant-rigide » si elle est (O(N/log log N), Ω(N^{1+ε}))-rigide ; toutes les constructions ci-dessous montrent l'inverse.

### 1.1 Alman et Williams (2017), Walsh–Hadamard
- **Matrice et corps.** H_n de taille 2^n × 2^n, sur **tout corps** K [lu : ar5iv 1611.05558, théorème 1.1].
- **Énoncé.** Pour tout ε > 0 assez petit et tout n, la rigidité de rang 2^{n − f(ε)n} de H_n est au plus 2^{n(1+ε)}, avec f(ε) = Θ(ε²/log(1/ε)). Version par lignes (introduction) : en changeant au plus 2^{εn} cases **par ligne**, le rang tombe à 2^{n − f(ε)n}. La section 3 prouve la forme : 2^{O(ε log(1/ε) n)} cases par ligne, rang final au plus 5n·2^{n − Ω(ε²n)} [lu : § 3 ; l'écart entre les deux formulations vient du texte lui-même].
- **Autres énoncés.** Théorème 1.2 : pour r ∈ [2^{2n}], changer 2^{2n}/r cases donne un rang (n/ln r)^{O(√(n log r))} [lu]. Théorème 1.5 : R_{H_n}(r) ≤ ε·4^n si et seulement si H_n a un rang probabiliste ε de r [lu]. Annexe B : IP_f(x, y) = f(x₁∧y₁, …, x_n∧y_n), f symétrique, a une matrice de rang 2^{δn} à au plus 2^{(1+ε)n} cases près [lu].
- **Idée.** Un polynôme multilinéaire à 2^{n−Ω(ε²n)} monômes (interpolation entière, lemme 3.1) calcule (−1)^{⟨x,y⟩} quand ⟨x, y⟩ tombe dans [2εn, (1/2+ε)n] ; un polynôme à peu de monômes donne une matrice de rang faible. Les erreurs se concentrent sur les lignes et colonnes de poids de Hamming atypique, qu'on corrige par des mises à jour de rang 1 (lemmes 3.3 et 3.4) ; il reste peu d'erreurs par ligne.
- **Structure des cases changées.** Lignes et colonnes entières (absorbées dans le rang) plus des erreurs éparses ; aucune structure de blocs [lu : § 3].

### 1.2 Dvir et Edelman (2019), matrices f(x + y)
- **Matrice et corps.** N = q^n, M_{x,y} = f(x + y) pour x, y ∈ F_q^n et f : F_q^n → F_q **quelconque** ; rigidité **sur F_q** [lu : ar5iv 1708.01646, théorème 1.3].
- **Énoncé.** Pour tout ε > 0 il existe ε′ > 0 tel que R_M^{F_q}(N^{1−ε′}) ≤ N^{1+ε}, pour q et ε fixés et n assez grand. La matrice de rang faible L diffère de M en au plus N^ε cases **par ligne**. Constantes : δ = δ(q, ε) choisi pour que 2^{H(δ)(q−1)} ≤ q^ε ; ε′ dépend de δ [lu].
- **Lemme de Croot, Lev et Pach** (lemme 2.1 de l'article) : si P est un polynôme de degré ≤ d en n variables, chaque exposant ≤ q − 1, la matrice (P(x + y))_{x,y} a un rang au plus 2·m_{⌊d/2⌋}(q, n), où m_d(q, n) compte ces monômes de degré ≤ d [lu]. Lemme d'origine : Croot, Lev et Pach (2016).
- **Idée.** f coïncide avec un polynôme P de degré d = (1−δ)(q−1)n hors d'un petit ensemble Z (en fait on modifie f sur les points de poids élevé) ; P(x + y) a un rang ≤ 2·m_{⌊d/2⌋}, et une queue binomiale borne ce rang par N^{1−ε′}.
- **Structure des cases changées.** Dans la ligne x, les cases changées sont les y avec x + y ∈ Z, soit le translaté Z − x : éparses, non groupées [déduction].
- Publication [lu : theoryofcomputing.org] : Theory of Computing 15, article 8, p. 1–7, 2019, DOI 10.4086/toc.2019.v015a008 (note) ; arXiv 1708.01646 v1 du 4 août 2017.

### 1.3 Dvir et Liu (2020), Fourier et circulantes
- **Énoncés** [lu : ar5iv 1902.07334] :
  - Théorème 1.4 : pour un groupe abélien G, les matrices G-circulantes (M_{x,y} = f(x − y)) sont « QNR » sur ℂ ; sur F_q, si pgcd(|G|, q) = 1 (formes précises : théorèmes 6.2 et 8.5).
  - QNR (déf. 1.3) : il existe c₁, c₂ > 0 tels que pour tout ε > 0 et N assez grand, r_M(N / exp(ε^{c₁}(log N)^{c₂})) ≤ N^ε (rigidité **régulière** : N^ε cases par ligne et par colonne).
  - Théorème 1.5 : les G-circulantes **rationnelles** sont QNR sur le m-ième corps cyclotomique, m = Õ(N³) ; de même DFT_G.
  - Théorème 3.1 (Walsh–Hadamard généralisée H_{d,n}, N = d^n) : avec ψ = ε²/(400 log²(1/ε)·d log d) et n ≥ 1/ψ, r_{H_{d,n}}(N^{1−ψ}) ≤ N^ε, pour 0 < ε < 0,01.
  - Théorème 4.7 (DFT_N, N « bien factorisable ») : r_{DFT_N}(N / exp(ε⁶(log N)^{0,36})) ≤ N^{7ε}.
- **Corps.** ℂ, F_q avec pgcd(q, |G|) = 1, ou un corps cyclotomique pour les matrices rationnelles. **Pas ℚ lui-même** : le rang faible vit sur une extension.
- **Idée.** Les G-circulantes sont diagonalisées par la matrice des caractères ; le lemme 2.21 transfère la non-rigidité de DFT_G à toute la famille. La non-rigidité de DFT_G se ramène à des blocs de type Walsh–Hadamard (factorisation de N, résultats de Baker et Harman sur les nombres premiers).
- **Structure.** La preuve découpe la DFT en sous-matrices M(S) puis en d² sous-blocs, modifiés sous la forme [E·D_{ij}·E] (§ 4.2) [lu, mais la portée exacte de cette forme n'a pas été relue] ; ce sont des blocs de la **décomposition**, pas un support d'erreurs « lignes affectées à un groupe × colonnes du groupe ».

### 1.4 Kivva (2021), produits de Kronecker
- [résumé seulement : arxiv.org/abs/2103.05631] Renforce le résultat d'Alman (2021) : facteurs de tailles différentes permis ; la dépendance de γ (rang ≈ n^{1−γ} après ≈ n^{1+ε} changements) en la taille d des facteurs passe d'exponentielle à environ d^{3/2}/ε², et environ d/ε² quand les tailles sont comparables. Application : produits de Kronecker de matrices de Paley–Hadamard et de matrices de Hadamard de taille bornée non Valiant-rigides.
- Publication : LIPIcs 202 (MFCS 2021), 68:1–68:18, DOI 10.4230/LIPIcs.MFCS.2021.68 ; v2 du 26 juillet 2021 ajoute la section 6 (Hadamard).
- Corps, constantes exactes, structure des erreurs : **non lus**.

### 1.5 Alman (2021), produits de Kronecker et circuits de faible profondeur
- **Théorème 1.8** [lu : ar5iv 2102.11992] : N = q^n ; deux familles sur un corps 𝔽 quelconque : (i) M₁ ⊗ … ⊗ M_n, M_i de taille q × q ; (ii) M[x, y] = f(max{x[1], y[1]}, …, max{x[n], y[n]}), f quelconque. Si q ≤ O(log n), ces matrices ne sont pas Valiant-rigides :
  R_M(N^{1 − (q/2^q)·O(ε²/log²(1/ε))}) ≤ N^{1+ε} pour ε assez petit. Pour q = 2 : R_M(O(N^{0,981})) < o(N²).
  Le résumé énonce aussi le cas V_f[x, y] = f(x ∧ y) ; numéro de théorème non retrouvé.
- **Théorème 1.1** : pour tout corps et toute matrice 2 × 2 M, il existe ε > 0,01526 tel que M^{⊗n} ait un circuit linéaire synchrone de profondeur d et de taille 2^ε·d·N^{1+(1−ε)/d} ; ε > 0,04816 pour H₁ [lu]. Lemme 4.2 : R_{M^{⊗3}}(1) ≤ 23 pour toute 2 × 2 [lu].
- **Idée.** Écrire la matrice comme D·R_n·D′·R_n·D″ (D diagonales, R_n matrice de disjonction) ; R_n devient creuse après retrait de ses lignes et colonnes les plus denses, chaque retrait étant une mise à jour de rang 1. Le lemme 1.4 transforme une borne de rigidité d'une matrice q × q en circuit pour ses puissances de Kronecker.
- **Structure.** Gouvernée par le nombre de coordonnées non nulles (poids) des indices, pas par des blocs : après retrait de 2^{n(1−Θ(ε²/log²(1/ε)))} lignes et colonnes, il reste au plus 2^{nε} non-zéros par ligne [lu].

### 1.6 Lequel donne une structure de blocs ?
**Aucun.** Les cinq constructions laissent dans chaque ligne un ensemble de cases changées qui dépend de la ligne (translaté de Z, poids de Hamming), sans partition des colonnes partagée par les lignes. La seule notion « par blocs » trouvée est celle de Mittal et Raz (2021) [lu : ar5iv 2011.09093, déf. 9] : A ∈ 𝔽^{nk×nk} vue en k lignes-blocs de blocs n × n est (r, s)-block-rigide si elle ne s'écrit pas B + C avec rang B ≤ r et C ayant **au plus s blocs non nuls par ligne-bloc**. Elle est plus faible que la rigidité ((r, ns)-rigide implique (r, s)-block-rigide) ; existence par comptage : il existe des matrices (εnk, εk)-block-rigides pour 0 < ε ≤ 1/8 (observation 10). Ce n'est pas notre motif (chez nous, une ligne a un seul groupe de ≤ s colonnes).

Remarque [déduction] : dans la construction de Dvir et Edelman, si l'ensemble d'erreur Z était contenu dans un sous-groupe H de taille ≤ s, les lignes d'une classe a + H auraient leurs erreurs dans la classe H − a : on obtiendrait **exactement** un motif « rang faible + blocs ». Rien ne force Z à être dans un petit sous-groupe ; c'est une piste de construction, pas un résultat.

---

## 2. Rigidité et structures de données

### 2.1 Dvir, Golovnev et Weinstein (2019)
- **Définitions** [lu : ar5iv 1811.02725] :
  - déf. 2 (dimension intérieure, d'après Paturi et Pudlák) : d_V(t) = max_U { dim(V ∩ U) : dim U ≤ dim V, U t-creux } ;
  - déf. 3 (dimension extérieure) : D_V(t) = min_U { dim U : V ⊆ U, U t-creux } ;
  - « U t-creux » (déf. 1, « sparse subspaces ») : engendré par des vecteurs à au plus t non-zéros [de mémoire pour la formulation exacte] ;
  - déf. 5 : M ∈ 𝔽^{m×n} est **(m, n, r, t)-row rigid** si toute matrice qui diffère de M en au plus t cases **dans chaque ligne** a un rang au moins r ;
  - déf. 6 : (m, n, r, t)-**strongly** row rigid si MT est (m, n, r, t)-row rigid pour toute T inversible.
- **Proposition 2 (Paturi et Pudlák)** : d_V(t) + D_V(t) ≥ 2 dim V [lu].
- **Lemmes.** Lemme 2 : une structure de données linéaire (s, t) pour V existe si et seulement si D_V(t) ≤ s. Lemme 3 : la rigidité forte par lignes équivaut à d_V(t) ≤ rk(M) − r [lu].
- **Théorème 7** (forme formelle) [lu] :
  1. si M n'a pas de structure de données linéaire (n/(1−ε), (log n)^c), alors M contient une sous-matrice (m, n′, εn′, α(log n)^{c−1})-row-rigid, n′ ≥ α(log n)^{c−1}, α > 0 constante ;
  2. version polynomiale : hypothèse (n/(1−ε), n^δ) ⇒ sous-matrice (m, n′, εn′, n^α)-row-rigid pour tout α < δ ;
  3. pour c > 2 : matrice carrée m′ × m′ (m′ = m^{O(1)}), (m′, m′, r, m′(log n)^{c−2−γ}/r)-row rigid, γ > 0 constante.
  Si M est explicite, la matrice rigide est dans P^NP (avec |𝔽| = 2^{m^{O(1)}}).
- **Réciproque (corollaire 3, théorème 9)** : une matrice (m, n, r, t)-strongly row rigid n'a pas de structure de données linéaire (n + r − 1, t) [lu].
- **Théorème 8** : une borne pour des structures (δm/log log m + n, m^ε) ou (εm + n, 2^{(log m)^{1−δ}}) donne une borne de circuits linéaires de taille O(m) et profondeur O(log m) [lu].
- **Rigidité par lignes : oui, c'est la notion centrale. Par blocs : non** ; les seuls « blocs » sont des empilements de copies (corollaire 2) et des décompositions M = A·B + M′·C (théorème 5) [lu].
- Publication : STOC 2019 [de mémoire ; la page arXiv ne donne pas de « journal-ref »] ; arXiv 1811.02725 v3 du 13 février 2019 [lu].

### 2.2 Natarajan Ramamoorthy et Rashtchian (2020)
- **Définition** [lu : ar5iv 1910.11921, § 1.1] : Q ⊆ F₂^n est (r, t)-rigide si pour tout sous-espace U de dimension ≤ r, **un** q ∈ Q vérifie d_H(q, U) ≥ t. En matrice : pour toute A de rang r, **une** ligne de M_Q − A a au moins t non-zéros. C'est une rigidité « par la pire ligne » : il suffit d'une ligne lourde, ce qui est la négation de « au plus t − 1 changements dans chaque ligne ».
- **Théorème 1 (équivalence)** : Q est (r, t)-rigide si et seulement si T(Q, r) ≥ t, où T(Q, r) est le temps de requête optimal dans le modèle **systématique linéaire** (on garde v en clair, plus r bits précalculés linéaires ; on lit r bits précalculés et t bits de v) [lu]. Corps : F₂. Proposition 6 : T(Q, r) ≤ t ⇒ LT(Q, n + r) ≤ t + r.
- **Théorème 2** : pour n ≥ 1024, l'ensemble Υ = {vec(uvᵀ) : u, v ∈ F₂^{√n}} des matrices de rang 1 est (r, t)-rigide avec t ≥ n^{3/2}/(128·max{√n, r}) [lu].
- **Blocs : non.** Publication : ITCS 2020 [de mémoire ; la page arXiv ne donne pas de « journal-ref »] ; arXiv v1 du 25 octobre 2019 [lu].

### 2.3 Paturi et Pudlák (2004), « Circuit lower bounds and linear codes »
- [résumé seulement : ECCC TR04-004] Ils définissent un paramètre des espaces linéaires, peut-être plus grand que celui de Friedman et apparemment incomparable à la rigidité, utilisable pour borner les circuits à portes linéaires. Les définitions de d_V et D_V et l'inégalité d_V(t) + D_V(t) ≥ 2 dim V sont lues **chez Dvir, Golovnev et Weinstein**, pas dans l'article (PDF non ouvert).
- Publication : Zapiski Nauchnykh Seminarov POMI 316 (2004) ; traduction J. Math. Sci. (2006) [notices vues dans les résultats de recherche].

---

## 3. Bornes inférieures de rigidité et leur plafond

### 3.1 Énoncés
- **Friedman (1993)** [résumé seulement : page de l'auteur, cs.ubc.ca] : construction explicite de matrices n × n sur F_q telles qu'après changement d'au plus k cases **dans chaque ligne**, le rang reste au moins C·n·(log_q k)/k, C constante absolue. Introduit aussi la « rigidité forte ». Combinatorica 13(2):235–239, DOI 10.1007/BF01303207 [notice]. C'est donc, dès l'origine, une borne **par lignes**.
- **Ramya (2020), théorème 2.3** [lu : arxiv.org/html/2009.09460v1, § 2] : pour toute matrice **totalement régulière** M (tous les mineurs non nuls, par exemple une matrice de Cauchy) et log²n ≤ r ≤ n/2, R_M(r) = Ω((n²/r) log(n/r)). Le survol l'attribue à Friedman (sur les corps finis) puis, phrase suivante, à Shokrollahi, Spielman et Stemann.
- **Shokrollahi, Spielman et Stemann (1997)** [résumé seulement : notice IPL 64(6):283–285 et citations secondaires] : lemme combinatoire appliqué à des matrices de codes géométriques asymptotiquement bons, pour 2n/(√q − 1) < r ≤ n/4 ; la borne Ω((n²/r) log(n/r)) pour les matrices de Cauchy (corps infinis) leur est attribuée par les sources secondaires.
- **Lokam (2009)** [notice seulement : FnT TCS 4(1–2):1–155, DOI 10.1561/0400000011 ; page éditeur refusée] : non lu.

### 3.2 L'argument du mineur intact et son plafond
- [lu : Ramya, § 2] Si l'on change moins de c(n²/r) log(n/r) cases, le graphe biparti des cases intactes a assez d'arêtes pour contenir K_{r+1,r+1} (problème de Zarankiewicz, valable quand r ≥ log²n) ; ce mineur (r+1) × (r+1) intact est inversible (régularité totale), donc le rang reste > r. Le survol dit seulement que la méthode « a ses limites » et renvoie à Lokam, § 2.2.1.
- **Pourquoi elle plafonne** [de mémoire, argument classique] : l'argument n'utilise que le **motif** des cases touchées. Or un motif aléatoire de l'ordre de (n²/r) log(n/r) cases rencontre tous les sous-carrés (r+1) × (r+1) ; aucun argument de « mineur intact » ne peut donc dépasser ce seuil, quelle que soit la matrice.

### 3.3 Familles à un paramètre, motif qui change, rigidité de bord
Ce qui a été trouvé :
- **Kumar, Lokam, Patankar et Sarma (2009)** [lu : ar5iv 0910.5301] :
  - motif π ⊆ [n]², RIG(n, r, π) = {X : rang(X + T) ≤ r pour un T à support dans π}, RIG(n, r, ≤ k) = union sur |π| = k ; adhérence de Zariski 𝒲(n, r, ≤ k) ;
  - **théorème 5** : dim 𝒲(n, r, ≤ k) = n² − (n − r)² + k pour 0 ≤ k ≤ (n − r)² ;
  - **théorème 7** (amélioré au théorème 17 avec Δ(n) = 2n^{2n²}) : si p_{ij} > Δ(n) sont des premiers distincts et A = [e^{2πi/p_{ij}}], alors Rig(A, r) = (n − r)² sur tout corps contenant les entrées (rigidité maximale) ; corollaire 13 : version réelle avec ζ + ζ̄ ;
  - **§ 5.1 : la rigidité n'est pas semicontinue.** Définition 18 : φ semicontinue (inférieurement) si chaque {φ ≤ k} est fermé. Exemple 3 × 3 à entrées rationnelles non nulles : Rig(A, 1) = 2 mais des A(δ) arbitrairement proches ont Rig(A(δ), 1) = 1 ; famille n × n avec Rig(A_n, 1) = n − 1 et des voisines de rigidité 1 ; même un A maximalement rigide (Rig(A, 1) = 4) a des voisines de rigidité ≤ 3 ;
  - RIG(n, r, ≤ k) n'est **pas fermé** en général ; proposition 19 : sur ℂ, son adhérence euclidienne égale son adhérence de Zariski ;
  - publication : FSTTCS 2009 (LIPIcs) ; Computational Complexity 23 (pages 531–563 selon une notice ; année 2013 ou 2014, à vérifier).
- **Gesmundo, Hauenstein, Ikenmeyer et Landsberg** [lu : ar5iv 1310.1362, § 1.3 et § 2.1] : la **rigidité de bord** ; ℛ̂[n, r, s] = adhérence de Zariski de l'ensemble des matrices de rigidité ≤ s (pour le rang r) ; c'est une union d'au plus C(n², s) composantes indexées par les motifs S, toutes de dimension r(2n − r) + s ; dim ℛ̂[n, r, s] = min{r(2n − r) + s, n²} ; hypersurface si et seulement si s = (n − r)² − 1. La rigidité de bord est ≤ la rigidité, avec inégalité stricte possible. Lieu de publication : non affiché sur la page [Found. Comput. Math. 16 (2016), de mémoire].
- **Kumar et Volk (2020)** [résumé seulement : arXiv 2003.12938v2] : sur tout corps assez grand, l'adhérence de Zariski des matrices « rang faible + creuse » est contenue dans le lieu d'annulation d'un polynôme non nul en n² variables de **degré poly(n)** (avant : exp(n²)). Les paramètres exacts (rang, nombre de cases) ne sont pas dans le résumé ; Ramya (remarque 3.25) cite : un P de degré poly(n) qui s'annule sur toute M avec R_M(n/100) ≤ n²/100 [lu : Ramya, § 3].

Ce qui n'a **pas** été trouvé : aucun énoncé sous les noms « rigidity of matrix polynomials », « parametrized rigidity », « rigidity along a curve » ; aucun résultat de rigidité pour une matrice de polynômes P(T) ou pour un motif qui change avec le paramètre, en dehors de l'outil général ci-dessus (adhérence de Zariski des unions de motifs). La rigidité de bord est l'objet le plus proche.

---

## 4. Concentration matricielle (Tropp 2012 ; Ahlswede et Winter 2002)

[lu : ar5iv 1004.4389, § 1.2 et § 5–6] Cadre commun : {X_k} suite **finie** de matrices aléatoires **indépendantes**, autoadjointes, de dimension d.

- **Théorème 1.1 / corollaire 5.2 (Chernoff matriciel).** Hypothèses : X_k ≽ 0 et λ_max(X_k) ≤ R presque sûrement. μ_min = λ_min(Σ_k E X_k), μ_max = λ_max(Σ_k E X_k). Alors
  - P{λ_min(Σ_k X_k) ≤ (1 − δ)μ_min} ≤ d·[e^{−δ}/(1 − δ)^{1−δ}]^{μ_min/R} pour δ ∈ [0, 1] ;
  - P{λ_max(Σ_k X_k) ≥ (1 + δ)μ_max} ≤ d·[e^{δ}/(1 + δ)^{1+δ}]^{μ_max/R} pour δ ≥ 0.
- **Remarque 5.3 (formes simplifiées)** : P{λ_min ≤ tμ_min} ≤ d·exp(−(1 − t)²μ_min/(2R)) pour t ∈ [0, 1] ; P{λ_max ≥ tμ_max} ≤ d·(e/t)^{tμ_max/R} pour t ≥ e.
- **Théorème 5.1** (forme normalisée) : si 0 ≼ X_k, λ_max(X_k) ≤ 1, et μ̄ = λ(moyenne des E X_k), alors P{λ_min(moyenne) ≤ α} ≤ d·exp(−n·D(α‖μ̄_min)) pour 0 ≤ α ≤ μ̄_min, et symétriquement pour λ_max, D étant l'entropie relative binaire.
- **Théorème 1.4 / 6.1 (Bernstein matriciel).** Hypothèses : E X_k = 0 et λ_max(X_k) ≤ R p.s. ; σ² = ‖Σ_k E(X_k²)‖. Pour tout t ≥ 0 :
  P{λ_max(Σ_k X_k) ≥ t} ≤ d·exp(−(t²/2)/(σ² + Rt/3)) ;
  forme de Bennett : d·exp(−(σ²/R²)·h(Rt/σ²)), h(u) = (1 + u)log(1 + u) − u ; forme scindée : d·exp(−3t²/(8σ²)) si t ≤ σ²/R, d·exp(−3t/(8R)) si t ≥ σ²/R.
- **Théorème 1.6 (Bernstein rectangulaire)** : Z_k de taille d₁ × d₂, E Z_k = 0, ‖Z_k‖ ≤ R p.s., σ² = max{‖Σ E Z_kZ_k*‖, ‖Σ E Z_k*Z_k‖} ; P{‖Σ Z_k‖ ≥ t} ≤ (d₁ + d₂)·exp(−(t²/2)/(σ² + Rt/3)).
- **Le facteur d est nécessaire** (exemple du collectionneur de coupons : X = E_jj avec probabilité 1/d ; λ_min(Σ_{k≤n} X_k) = 0 avec forte probabilité tant que n ≲ d log d) [lu].
- **Origine.** Tropp attribue la méthode de la transformée de Laplace matricielle à Ahlswede et Winter (2002), « Strong converse for identification via quantum channels », IEEE Trans. Inform. Theory 48(3):569–579, addendum 49(1):346 (2003), arXiv quant-ph/0012127 [résumé seulement : le résumé annonce des estimations de grandes déviations pour des variables à valeurs opérateurs autoadjoints].

---

## 5. Discrépance

- **Lovász, Spencer et Vesztergombi (1986)** [énoncé lu chez Jiang et Reis, ar5iv 2108.07945 ; article original non lu] : detLB(A) = max_k max_{|S|=|T|=k} |det A_{S,T}|^{1/k} ; pour toute matrice A, **herdisc(A) ≥ ½·detLB(A)**, où herdisc(A) = max_S disc(A_S) sur les sous-ensembles de colonnes et disc(A) = min_{x∈{±1}^n} ‖Ax‖_∞. EJC 7(2):151–160.
- **Presque optimalité** : Matoušek (2013), Proc. AMS 141(2):451–460 : herdisc(A) ≤ O(log(mn)·√log n)·detLB(A) [cité par Jiang et Reis ; non lu] ; Jiang et Reis (2022), théorème 1.1 : on trouve efficacement x ∈ {±1}^n avec ‖Ax‖_∞ ≤ O(√(log m · log n))·detLB(A) [lu].
- **Borne spectrale** (Nikolov et Talwar, lemme 7) [lu : ar5iv 1311.6204] : pour P ≽ 0 diagonale de trace 1, vecdisc(A) ≥ √n·σ_min(P^{1/2}A) (discrépance **vectorielle**, donc aussi minorant de la discrépance ±1).
- **Borne par valeurs propres, forme L2** [de mémoire, Matoušek 1999, chap. 4 ; vérifiée par le calcul] : pour A de taille m × n et tout x ∈ {±1}^n, ‖Ax‖₂² ≥ λ_min(AᵀA)·‖x‖² = n·λ_min(AᵀA), donc disc₂(A) := min_x √(‖Ax‖₂²/m) ≥ √((n/m)·λ_min(AᵀA)), et disc(A) ≥ disc₂(A).
- **Géométries finies** [déduction, à partir de la borne précédente] :
  - plan projectif d'ordre q (n = m = q² + q + 1) : AᵀA = qI + J, λ_min = q, donc disc ≥ √q. Spencer (1988), « Coloring the projective plane », Discrete Math. 73(1):213–220, calcule cette discrépance à une constante près (dit Potukuchi [lu : ar5iv 1907.04117, introduction] ; ordre exact non lu) ;
  - plan affine AG(2, q) (n = q² points, m = q² + q droites) : AᵀA = qI + J, λ_min = q, donc disc₂² ≥ q²·q/(q² + q) = q²/(q + 1).
- **Borne supérieure spectrale** (Potukuchi, théorème 1.1) [lu] : hypergraphe t-régulier, λ = max_{v⊥1, ‖v‖=1} ‖Mv‖ ; disc = O(√t + λ).
- **Matoušek 1999, Chazelle 2000** : livres non ouverts (aucune page HTML) ; énoncés ci-dessus « de mémoire » quand ils leur sont attribués.

---

## Traduction dans le problème

Notations : n colonnes, partage des colonnes en groupes G_1, …, G_k de taille ≤ s, chaque ligne affectée à un groupe ; « M ∈ 𝒮(ρ, s) » si M = L + C, rang L ≤ ρ, C nulle hors de ⋃_h (lignes de h) × G_h.

### (A) Côté construction
1. **Inclusion.** 𝒮(ρ, s) ⊂ {matrices (ρ, s)-non rigides par lignes} : chaque ligne a au plus s cases libres [déduction]. Les bornes **par lignes** (Friedman ; déf. 5 de Dvir, Golovnev et Weinstein) s'appliquent donc telles quelles en sens contraire : si E était (n, n, ρ + 1, s)-row rigid, aucune P(t) égale à E ne serait dans 𝒮(ρ, s). Le motif « blocs » est plus pauvre que le motif « s par ligne » (il impose que les lignes d'un même groupe partagent leurs colonnes libres), donc les bornes de rigidité y sont plus faciles, et les constructions plus dures.
2. **Constructions disponibles.** Toutes donnent un rang N^{1−ε′} avec N^ε cases **éparses** par ligne, sur F_q (Dvir et Edelman), ℂ ou un corps cyclotomique (Dvir et Liu), ou tout corps (Alman et Williams ; Alman, Kronecker). Pour en tirer « rang faible + blocs », il manque :
   - **le groupement** : aucune construction ne regroupe les cases changées en blocs « lignes de h × colonnes de h » (§ 1.6) ; la piste « Z dans un petit sous-groupe » (remarque du § 1.6) est la seule voie de groupement aperçue ;
   - **le corps ℚ** : Dvir et Edelman travaillent sur F_q, Dvir et Liu ont besoin de racines de l'unité ; seules les constructions d'Alman et Williams et d'Alman (Kronecker) valent sur tout corps, donc sur ℚ ;
   - **la courbe polynomiale** : aucune source ne traite une famille P(T) ;
   - **le partage qui change** : aucune source.
3. **Outil pour la courbe : la rigidité de bord** [déduction, à faire relire]. Soit 𝒲 l'adhérence de Zariski de ⋃_{partages} 𝒮(ρ, s) (union finie de variétés, une par partage, comme chez Gesmundo et al. une composante par motif). Si un polynôme non nul g de degré D s'annule sur 𝒲, et si P(t) ∈ 𝒮(ρ, s) en N > R·D points distincts, alors g(P(T)) (degré ≤ R·D) a plus de racines que son degré, donc g(P(T)) ≡ 0 et **g(E) = g(P(0)) = 0**. Conséquences :
   - pour réfuter l'existence de la courbe, il suffit d'un g de degré D < N/R qui s'annule sur 𝒲 et pas en E : c'est une borne de **rigidité de bord** de E à degré contrôlé ;
   - Kumar et Volk donnent un degré poly(n) pour la version « rang faible + creuse » (paramètres à relire) ; 𝒮(ρ, s) ⊂ {rang ≤ ρ + au plus ns cases}, donc leur polynôme, s'il couvre ces paramètres, s'annule aussi sur 𝒲 ;
   - **piège** : la rigidité n'est pas semicontinue (Kumar, Lokam, Patankar, Sarma, § 5.1). Une borne de rigidité ordinaire pour E ne suffit pas ; il faut que E soit hors de l'**adhérence**, car la courbe peut s'en approcher. Le nombre de points N ≫ R est exactement ce qui fait passer de « en N points » à « sur l'adhérence ».
4. **Borne du mineur intact transposée** [déduction] : si E (ou un sous-bloc de E) était totalement régulière, le théorème 2.3 de Ramya interdirait E ∈ 𝒮(ρ, s) dès que ns < c(n²/ρ) log(n/ρ), soit ρ ≲ c(n/s) log(n/ρ). E est une matrice d'incidence, pas totalement régulière : ce transfert demande un sous-bloc adapté, et il hérite du plafond du § 3.2.

### (B) Côté limite : N partages aléatoires indépendants
Modèle [hypothèses à vérifier sur l'énoncé du cycle] : s divise n ; chaque partage t est uniforme parmi les partages de [n] en n/s groupes de taille **exactement** s ; les N partages sont indépendants ; B_t est la matrice (n/s) × n avec B_t[h, j] = ε_t(j) si j ∈ G_h^{(t)}, 0 sinon. On pose X_t = B_tᵀB_t = Σ_h v_h v_hᵀ (v_h = ε_t restreint à G_h), de sorte que Σ_t ‖B_t x‖² = xᵀ(Σ_t X_t)x.

Faits élémentaires [déduction] :
- X_t ≽ 0 et λ_max(X_t) = max_h ‖v_h‖² = s : on prend **R = s** ;
- P(i et j dans le même groupe) = p := (s − 1)/(n − 1) pour i ≠ j ;
- **cas signé** (ε_t(j) ∈ {±1} uniformes, indépendants entre eux et du partage) : E X_t = I ;
- **cas non signé** (ε ≡ 1) : E X_t = (1 − p)I + pJ ; de plus X_t·**1** = s·**1** pour **tout** partage (groupes de taille exactement s), donc **1** est vecteur propre commun et l'on peut travailler sur **1**^⊥, où E X_t = (1 − p)·Id.

**Cas signé, Chernoff (corollaire 5.2 avec μ_min = μ_max = N, R = s, d = n)** : avec l'inégalité scalaire e^δ/(1+δ)^{1+δ} ≤ e^{−δ²/3} pour δ ∈ [0, 1] [de mémoire, classique] et la remarque 5.3,
P{λ_max(Σ X_t) ≥ (1 + δ)N} ≤ n·e^{−δ²N/(3s)}, P{λ_min(Σ X_t) ≤ (1 − δ)N} ≤ n·e^{−δ²N/(2s)}.
Donc **N ≥ (3s/δ²)·ln(2n/η)** suffit pour que, avec probabilité ≥ 1 − η, **pour tout x ∈ ℝ^n** :
(1 − δ)·N·‖x‖² ≤ Σ_t ‖B_t x‖² ≤ (1 + δ)·N·‖x‖².
Pour x ∈ {0, 1}^n à k uns : la somme vaut N·k·(1 ± δ). Un seul partage peut donner jusqu'à s·k (x concentré dans un groupe) : la famille gagne le facteur s, et c'est optimal à (1 ± δ) près, puisque la borne inférieure vaut pour tout x.

**Cas signé, Bernstein (théorème 6.1)** : Z_t = X_t − I, −I ≼ Z_t ≼ (s − 1)I, donc R = s − 1 ; X_t² = Σ_h ‖v_h‖² v_h v_hᵀ ≼ s·X_t donne E Z_t² ≼ E X_t² ≼ s·I, σ² ≤ N·s. Avec t = δN : P{‖Σ Z_t‖ ≥ δN} ≤ 2n·exp(−δ²N/(2s(1 + δ/3))). Même ordre : **N = Θ(s·log n/δ²)**, constante un peu meilleure.

**Cas non signé** (Chernoff sur **1**^⊥, dimension n − 1, μ = N(1 − p), R = s) : N ≥ (3s/(δ²(1 − p)))·ln(2n/η) suffit pour que, avec probabilité ≥ 1 − η, pour tout x,
Σ_t ‖B_t x‖² = N·s·(Σ_j x_j)²/n + (1 ± δ)·N·(1 − p)·‖x − (x̄)**1**‖²,
et pour x ∈ {0, 1}^n à k uns : **N·s·k²/n + (1 ± δ)·N·(1 − p)·(k − k²/n)**. Le terme N·s·k²/n est déterministe et domine dès que k ≫ n/s : sans signes, la somme n'est « petite » (≈ N·k) que pour k ≲ n/s.

**Hypothèses à vérifier** avant d'utiliser ces lignes : indépendance réelle des partages (si la courbe impose une dépendance entre points, Chernoff ne s'applique pas tel quel ; il faudrait une version martingale, par exemple Tropp 2011 sur Freedman) ; tailles de groupes exactement s (sinon **1** n'est plus vecteur propre et R = taille maximale) ; nature des signes ; le facteur ln n est nécessaire en général (exemple du collectionneur de coupons), mais pas forcément ici.

**Plans combinatoires : la moyenne exacte avec N = s + 1** [déduction]. Les q + 1 classes parallèles de droites du plan affine AG(2, q) sont des partages de n = q² points en q groupes de taille s = q, et deux points distincts sont ensemble dans **exactement une** classe. Donc Σ_t X_t = qI + J (non signé), et pour x ∈ {0, 1}^n à k uns, Σ_t ‖B_t x‖² = q·k + k², **exactement** la valeur moyenne N·s·k²/n + N(1 − p)(k − k²/n) avec N = q + 1, p = 1/(q + 1). Plus généralement, toute famille résoluble où chaque paire est réunie dans le même nombre λ de partages (2-plan résoluble) donne Σ_t X_t = (N − λ)I + λJ : droites de AG(d, q) (N = (q^d − 1)/(q − 1), s = q, λ = 1), hyperplans de AG(d, q) (s = q^{d−1}, λ = (q^{d−1} − 1)/(q − 1)). Le hasard demande N ≈ s·log n/δ² partages pour approcher cette moyenne ; un plan l'atteint exactement avec N = s + 1 quand n = s². Pour le cas signé, répéter chaque classe s fois avec les signes d'une matrice de Hadamard d'ordre s sur chaque droite annule les termes croisés : Σ X_t = s·N·I (si une matrice de Hadamard d'ordre s existe) [déduction].

**Sens inverse (discrépance).** Pour la matrice empilée A = [B_1 ; … ; B_N], la borne du § 5 dit Σ_t ‖B_t x‖² ≥ λ_min(Σ_t X_t)·‖x‖² pour tout x : c'est la même quantité que la concentration contrôle. Aucune famille de N partages ne peut faire descendre la somme au-dessous de λ_min(Σ X_t)·k, et la trace impose λ_min ≤ tr(Σ X_t)/n = N : le cas signé aléatoire et le plan affine signé sont donc **optimaux** au facteur (1 ± δ) près [déduction].

---

## Ce qui n'a pas été trouvé
- Aucun énoncé de rigidité (ou de non-rigidité) pour une **matrice de polynômes** P(T), le long d'une courbe, ou avec un **motif qui change** d'un point à l'autre ; aucune occurrence de « parametrized rigidity », « rigidity along a curve », « rigidity of matrix polynomials ».
- Aucune construction « rang faible + blocs » au sens du carnet ; la rigidité par blocs de Mittal et Raz est une notion différente.
- La forme exacte des paramètres de Kumar et Volk (rang, nombre de cases couverts par leur polynôme de degré poly(n)).
- Le texte de Lokam 2009 (page éditeur refusée), de Friedman 1993 et de Paturi et Pudlák (PDF seulement), de Shokrollahi, Spielman et Stemann (aucune page HTML), des livres de Matoušek 1999 et Chazelle 2000.
- L'ordre exact de la discrépance du plan projectif chez Spencer (1988).
- La structure fine des erreurs dans le § 4.2 de Dvir et Liu et chez Kivva.

---

## Références

| Clé | Référence | Marque |
|---|---|---|
| Alman 2017, Williams 2017 | J. Alman, R. Williams, « Probabilistic rank and matrix rigidity », STOC 2017, 641–652 ; arXiv:1611.05558 | lu : ar5iv, § 1, § 3, annexes B–D |
| Dvir 2019, Edelman 2019 | Z. Dvir, B. L. Edelman, « Matrix rigidity and the Croot–Lev–Pach lemma », Theory of Computing 15(8):1–7, 2019 ; DOI 10.4086/toc.2019.v015a008 ; arXiv:1708.01646 | lu : ar5iv, théorème 1.3, lemme 2.1 ; notice ToC |
| Croot 2016, Lev 2016, Pach 2016 | E. Croot, V. Lev, P. Pach, « Progression-free sets in ℤ₄ⁿ are exponentially small » | lemme lu dans sa forme citée par Dvir et Edelman |
| Dvir 2020, Liu 2020 | Z. Dvir, A. Liu, « Fourier and circulant matrices are not rigid », Theory of Computing 16(20):1–48, 2020 ; CCC 2019 ; arXiv:1902.07334 | lu : ar5iv, déf. 1.3, 2.12, 2.13 ; théorèmes 1.4, 1.5, 1.8, 3.1, 4.7 |
| Kivva 2021 | B. Kivva, « Improved upper bounds for the rigidity of Kronecker products », MFCS 2021, LIPIcs 202, 68:1–68:18 ; DOI 10.4230/LIPIcs.MFCS.2021.68 ; arXiv:2103.05631 | résumé seulement |
| Alman 2021 | J. Alman, « Kronecker products, low-depth circuits, and matrix rigidity », STOC 2021 ; arXiv:2102.11992 | lu : ar5iv, théorèmes 1.1, 1.8, lemmes 1.4, 4.2 |
| Dvir 2019, Golovnev 2019, Weinstein 2019 | Z. Dvir, A. Golovnev, O. Weinstein, « Static data structure lower bounds imply rigidity », STOC 2019 ; arXiv:1811.02725 | lu : ar5iv, déf. 2, 3, 5, 6 ; théorèmes 7–9 ; prop. 2 (lieu STOC de mémoire) |
| Ramamoorthy 2020, Rashtchian 2020 | S. Natarajan Ramamoorthy, C. Rashtchian, « Equivalence of systematic linear data structures and matrix rigidity », ITCS 2020 ; arXiv:1910.11921 | lu : ar5iv, § 1.1, théorèmes 1, 2 (lieu ITCS de mémoire) |
| Paturi 2004, Pudlák 2004 | R. Paturi, P. Pudlák, « Circuit lower bounds and linear codes », Zap. Nauchn. Sem. POMI 316 (2004) ; J. Math. Sci. (2006) ; ECCC TR04-004 | résumé seulement ; définitions lues chez Dvir, Golovnev, Weinstein |
| Ramya 2020 | C. Ramya, « Recent progress on matrix rigidity – a survey », arXiv:2009.09460 (prépublication) | lu : arxiv.org/html, § 2 et fin du § 3 |
| Friedman 1993 | J. Friedman, « A note on matrix rigidity », Combinatorica 13(2):235–239, 1993 ; DOI 10.1007/BF01303207 | résumé seulement (page HTML de l'auteur) |
| Shokrollahi 1997, Spielman 1997, Stemann 1997 | M. A. Shokrollahi, D. A. Spielman, V. Stemann, « A remark on matrix rigidity », Information Processing Letters 64(6):283–285, 1997 | résumé seulement (notice, citations secondaires) |
| Lokam 2009 | S. V. Lokam, « Complexity lower bounds using linear algebra », Foundations and Trends in Theoretical Computer Science 4(1–2):1–155 ; DOI 10.1561/0400000011 | notice seulement |
| Valiant 1977 | L. G. Valiant, « Graph-theoretic arguments in low-level complexity », MFCS 1977, LNCS 53 | de mémoire |
| Kumar 2009, Patankar 2009, Sarma 2009 | A. Kumar, S. V. Lokam, V. M. Patankar, M. N. J. Sarma, « Using elimination theory to construct rigid matrices », FSTTCS 2009 ; Computational Complexity 23 ; arXiv:0910.5301 | lu : ar5iv, théorèmes 5, 7, 17, déf. 18, § 5.1, prop. 19 |
| Gesmundo 2016, Hauenstein 2016, Ikenmeyer 2016, Landsberg 2016 | F. Gesmundo, J. D. Hauenstein, C. Ikenmeyer, J. M. Landsberg, « Complexity of linear circuits and geometry » ; arXiv:1310.1362 | lu : ar5iv, § 1.3, § 2.1, § 4 (lieu de publication de mémoire) |
| Kumar 2020, Volk 2020 | M. Kumar, B. L. Volk, « A polynomial degree bound on equations of non-rigid matrices and small linear circuits » ; arXiv:2003.12938 ; ACM ToCT 2022 | résumé seulement |
| Mittal 2021, Raz 2021 | K. Mittal, R. Raz, « Block rigidity: strong multiplayer parallel repetition implies super-linear lower bounds for Turing machines », ITCS 2021 ; arXiv:2011.09093 | lu : ar5iv, déf. 5, 7, 9, 11, obs. 10, 12 |
| Tropp 2012 | J. A. Tropp, « User-friendly tail bounds for sums of random matrices », Found. Comput. Math. 12 (2012), 389–434 ; arXiv:1004.4389 | lu : ar5iv, théorèmes 1.1, 1.4, 1.6, 5.1, cor. 5.2, rem. 5.3, théorème 6.1 |
| Tropp 2011 | J. A. Tropp, « Freedman's inequality for matrix martingales » | de mémoire (cité comme piste) |
| Ahlswede 2002, Winter 2002 | R. Ahlswede, A. Winter, « Strong converse for identification via quantum channels », IEEE Trans. Inform. Theory 48(3):569–579, 2002 ; arXiv:quant-ph/0012127 | résumé seulement |
| Lovász 1986, Spencer 1986, Vesztergombi 1986 | L. Lovász, J. Spencer, K. Vesztergombi, « Discrepancy of set-systems and matrices », European J. Combin. 7(2):151–160, 1986 | énoncé lu chez Jiang et Reis ; article non lu |
| Matoušek 2013 | J. Matoušek, « The determinant bound for discrepancy is almost tight », Proc. AMS 141(2):451–460, 2013 | cité, non lu |
| Jiang 2022, Reis 2022 | H. Jiang, V. Reis, « A tighter relation between hereditary discrepancy and determinant lower bound », SOSA 2022 ; arXiv:2108.07945 | lu : ar5iv, théorème 1.1 |
| Nikolov 2015, Talwar 2015 | A. Nikolov, K. Talwar, « Approximating hereditary discrepancy via small width ellipsoids », SODA 2015 ; arXiv:1311.6204 | lu : ar5iv, lemme 7 (lieu SODA de mémoire) |
| Potukuchi 2019 | A. Potukuchi, « A spectral bound on hypergraph discrepancy » ; arXiv:1907.04117 | lu : ar5iv, théorème 1.1 |
| Spencer 1988 | J. Spencer, « Coloring the projective plane », Discrete Math. 73(1):213–220, 1988 | cité, non lu |
| Matoušek 1999 | J. Matoušek, *Geometric Discrepancy: An Illustrated Guide*, Springer, Algorithms and Combinatorics 18, 1999 | de mémoire |
| Chazelle 2000 | B. Chazelle, *The Discrepancy Method: Randomness and Complexity*, Cambridge University Press, 2000 | de mémoire |
