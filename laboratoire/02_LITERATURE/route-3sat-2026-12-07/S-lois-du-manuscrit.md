# Route 3-SAT · Dossier S · Les lois d’échange du manuscrit d’octobre, Dias et Lima, l’algorithme d’Anthropic

Statut — Dossier de bibliothécaire rendu le 7 décembre 2026 au lead de la route « Accélérer 3-SAT », pour la [fiche de cadrage](../../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md). Agent Claude Opus, contexte neuf, web seul, aucun fichier du projet. Rapport reproduit tel que rendu ; les passages marqués « de mémoire » ou « déduction » ne sont pas vérifiés. Rien ici n’a le statut d’un résultat de cycle.  
Coût mesuré — 100 399 tokens, 15 appels d’outils, 5 min 16 s.

---

## Rapport du bibliothécaire : la méthode d'OpenAI contre l'ETH, ses paramètres et ses limites

**Comment j'ai lu.** L'outil de lecture fait passer chaque page par un modèle résumeur, qui refuse les citations longues. Les formules ci-dessous sont donc les formules rendues par ce résumeur, demandées « telles quelles ». Je les marque [lu, via résumeur], avec le label LaTeX. Je ne les ai pas comparées caractère par caractère au source `.tex`. Une revérification ligne à ligne reste à faire avant de figer un énoncé du carnet.

---

### Q1. Définition de la conception (r, τ, D)

- [lu, via résumeur] **Où.** La définition se trouve au §2.4 (« Separating the sum by fixing measurements », `def:overview-measurement-structure`, appelée « Definition 2.1 »). Sa version complète est au §3.2 (« The required rows, partitions, and measurements », `def:layout`). Le manuscrit dit « (r,τ,D)-design ».
- **Les quatre conditions, pour chaque point t ∈ [Q] :**
  1. Les variables sont partagées en r groupes S_{t,g}, chacun d'au plus 2n/r éléments.
  2. Chaque clause e est affectée à un groupe σ_e(t).
  3. Chaque groupe reçoit une matrice entière C_{t,g}. Le total est d'au plus 2τn lignes, et la norme ℓ1 de chaque ligne est au plus D.
  4. Hors de son groupe, la forme de remplacement d'une clause ne dépend des autres groupes que par l'espace des lignes de leur matrice C_{t,h}.
- [lu] **Les partitions et les matrices dépendent de t.** Au §2.7, étape 4, on a S_{t,g} = {v : a_v(t) = g} et σ_e(t) = d_e(t), où les « horaires » a_v, d_e ∈ [r]^Q sont choisis par dérandomisation (`lem:incidence-labels`). Une nuance compte : au §2.7, étape 2, une seule matrice auxiliaire C, posée sur les coordonnées fictives ζ, sert à toutes les lignes et à tous les points. Le texte le dit expressément : les mêmes mesures Cζ servent à chaque ligne et à chaque point. Les matrices C_{t,g} par groupe en sont les traces, qui changent avec t puisque les groupes changent.
- [lu] **Valeur de P_{e,v}(t) hors du groupe de la clause.** Elle n'est pas nulle en général. Le §2.7, étape 3, construit la forme ainsi :
  ⟨P_u(T), ζ⟩ = ((I_D − M_0)ζ)_u + Σ_{M_0[u,w]≠0} M_0[u,w] φ_{u,w}(T) ζ_w,
  avec φ_{u,w}(T) = ∏_{s∈E_{u,w}} (1 − T/s) et E_{u,w} = {t : a_w(t) ≠ d_u(t)}.
  - Le terme « libre » φ_{u,w}(t) ζ_w s'annule aux points t où w est hors du groupe affecté.
  - Le terme (I_D − M_0)ζ, lui, ne s'annule pas : il ne passe que par les mesures. En effet, M_0 fixe ker C, donc (I − M_0) s'annule sur ker C et se factorise par C.
  - Ainsi, à un point t ∈ [Q], la partie hors groupe de P_{e,v}(t) est une combinaison des mesures.
- [lu] Au §2.7, on a deg P_u ≤ R − 1 et P_u(0) donne ζ_u.
- **À vérifier.** Le résumeur emploie le même D pour la borne des coefficients (définition) et pour la dimension |B| = r^{2Q} (étape 1). Je ne sais pas s'il s'agit du même paramètre ou d'une confusion du résumeur.

### Q2. Existence des conceptions : la construction du §2.7, étapes 1 à 5

Il n'existe pas de « lemme d'existence » unique [lu]. L'existence est une construction explicite en cinq étapes, validée par `lem:incidence-parameters` et `lem:row-coefficients`.

1. [lu] **Coordonnées.** On pose B = ([r]×[r])^Q, donc D = |B| = r^{2Q}. Chaque occurrence (e,v) reçoit l'étiquette u(e,v) = ((a_v(s), d_e(s)))_{s≤Q}.
2. [lu] **Matrices.** On pose V_0 = ∏_{s=1}^Q Π_s, W_0 = ½ Σ_s (I_D − Π_s) et M_0 = V_0 f(W_0), où f(j) = (−1)^j sur un intervalle 𝓘 de R entiers consécutifs (c'est une interpolation des signes).
   - Les lignes de C sont les vecteurs propres non fixés par M_0.
   - On demande que M_0[u,w] ≠ 0 entraîne |E_{u,w}| ≤ R − 1. C'est ce qui donne deg φ ≤ R − 1.
   - **D'où viennent les 2τn mesures.** Le nombre de lignes vaut c = D·Pr[W ∉ 𝓘] ≤ 2D e^{−R²/(8Q)} ≤ Dτ/(3r), avec W ~ Bin(Q, p) et p = (r−1)/(2r). C'est donc une queue binomiale : W compte les positions s où les deux composantes de l'étiquette diffèrent.
   - Étape 4 : r·h·c ≤ hDτ/3, et hD ≤ 2M ≤ 6n, donc le total est au plus 2τn. Ici h est la multiplicité maximale d'une étiquette, avec h ≤ 2M/D et M le nombre d'occurrences.
3. [lu] **Choix des paramètres** (`lem:incidence-parameters`), avec λ = ⌈log₂ n⌉ et ν = ⌈log₂ λ⌉ :
   - r = ⌊√λ/ν²⌋, Q = ⌊λ/(128ν)⌋, R = (β+3)⌈√λ⌉ (vaut 4⌈√λ⌉ au §2.7), τ = 1/(rλ), D = r^{2Q}.
   - Contrôles : R ≥ 32, 6R ≤ Q, R² ≥ 2048 νQ, D ≤ 2^{λ/128}, 12D² ≤ M, 2Qr² ≤ n, r² ≤ λ.
   - La construction ne fait appel ni aux expanseurs ni aux codes. Elle repose sur des projecteurs Π_s par position, un polynôme de signe et la concentration binomiale.

### Q3. La loi d'échange entre les trois facteurs

- [lu] **Coût** (`prop:general-count`) : au plus 2Qr · C_q · (2D+1)^{2τn} · 2^{2n/r} vecteurs booléens examinés. L'exposant vaut (eq:three-costs) :
  **2^{O(n[(R/Q) log(2Q/R) + τ log(2D+1) + 1/r])}**
- **Taylor.** Le terme (R/Q) log(2Q/R) ne dépend pas de r directement. Mais R doit vérifier R² ≳ νQ pour que la queue binomiale soit petite, donc R/Q ≳ √(ν/Q).
- **Mesures.** Avec τ = 1/(rλ) et log D = 2Q log r, le terme τ log(2D+1) vaut O(1/r) d'après la borne du texte [lu].
- **Un groupe.** Le terme 1/r décroît quand r grandit.
- **Ce qui empêche de prendre r plus grand** [lu, déduction du résumeur à partir des contrôles] :
  - La contrainte qui lie est log₂ D = 2Q log₂ r ≤ λ/128, qui sert à l'équilibre 12D² ≤ M.
  - Avec Q ≈ λ/(128ν), elle impose log r ≲ ν/2, soit r ≲ √λ.
  - L'étape 5 utilise aussi r² ≤ λ, pour que 2e^{−256ν} ≤ τ/(3r).
  - r ≈ log n est donc exclu par cette contrainte. Le texte ne le dit pas comme une borne explicite.
- **D'où vient le √log n.** R = Θ(√λ) est la plus petite échelle qui rend la queue 2e^{−R²/(8Q)} ≤ 1/λ² avec Q ≈ λ/ν. On a alors R/Q ≈ ν/√λ, et r ≤ √λ/ν² pour tenir r² ≤ λ avec de la marge.
- **Terme dominant.** Au choix final, les trois termes sont tous de l'ordre de ν²/√λ (`eq:balanced-cost`, O_β(ν²/√λ)). Aucun ne domine nettement.

### Q4. Les données de Taylor

- [lu] **Ordre requis** (§3.4) : q = ⌊d_H/Q⌋ et J = q + 1. Au §2.5, q = ⌊3nR/Q⌋. Comme QJ > d_H, il suffit de connaître les coefficients [z^j] H(t+z) pour j < J en chaque t ∈ [Q]. L'interpolation de Hermite rend ensuite H(0). Le manuscrit dit « Taylor coefficients » ; « Hasse » n'apparaît que dans les travaux connexes.
- [lu] **Calcul** (`lem:boolean-differences`) : pour des polynômes p_x de degré ≤ q,
  Σ_x p_x(x) = Σ_{|E|≤q} Σ_{U⊆E} (−1)^{|E|−|U|} Σ_{x: x_i=1 (i∈E)} p_x(1_U).
  - La preuve passe par la multilinéarisation puis l'inversion de Möbius. Les coefficients d'ordre |E| > q s'annulent.
- [lu] **Coût** : C_q = Σ_{s≤min(q,n)} 2^s C(n,s). On a C_q = 3^n si q ≥ n, et η^q C_q ≤ (1+2η)^n pour 0 < η ≤ 1. C'est l'origine du terme (R/Q) log(2Q/R).
- [lu] Chaque sous-somme Z_E se calcule ensuite par `lem:measurement-separation`, en examinant au plus 2(2D+1)^c Σ_g 2^{|S_g|} vecteurs.

### Q5. Récursion, limites, contraction

- **(a) Récursion.** Aucune récursion à l'intérieur des groupes dans la voie par interpolation [lu, §1–3 : on n'y trouve que du branchement sur les variables fréquentes et l'arbre de sparsification]. **En revanche, la contraction de l'annexe est récursive** [lu, résumé de quantitative-contraction.tex et quantitative-reduction.tex] :
  - à chaque niveau, r = 64 groupes ;
  - le nombre d'arêtes passe de M à au plus 3M/32 ;
  - à la profondeur d, on a M = O(s·8^{−d}) et u = Θ(log s / 2^d) ;
  - les exposants des niveaux décroissent géométriquement et se somment en O(s/√log s).
  - Ingrédients : une déformation de Cauchy, une récupération de Hermite « effilée » (tapered, `lem:tapered-hermite`, p_t = p + 8hD_t + 8M(a+1)) et des modes pour les interactions entre groupes.
- **Théorème de contraction** (`thm:tensor-contraction`) [lu] : un réseau biparti d'au plus Cs arêtes, de degré ≤ ⌈s^{9/10}⌉, à valeurs dans (ℤ/2^{P_0})[V]/(V^ℓ), se contracte en 2^{O(s/√log s)} avec un espace polynomial.
- **Théorème 1** (`thm:main`) [lu] :
  - en général, 2^{O_k(n log log n/√log n)} ;
  - si m ≤ Dn, 2^{O_{k,D}(n/√log n)} ;
  - l'espace est polynomial dans les deux cas.
- **(c) Pourquoi le gain de la contraction est d'un log log n et pas plus** [lu, quantitative-reduction.tex] :
  - À densité bornée, s = n + m = Θ(n), d'où n/√log n.
  - En densité arbitrare, `lem:tensor-sparse-query` prend s = nν, car indexer un monôme coûte K log₂(eN/K) = O(n log log n) fils. D'où n log log n/√log n.
  - Le log log n restant est donc un coût d'encodage, pas un défaut de la contraction.
  - Le √log n vient de la récursion elle-même. Le texte n'explique pas pourquoi on ne pourrait pas faire mieux.
- **(b) Limites et problèmes ouverts** [lu] :
  - Le manuscrit ne contient pas de section de problèmes ouverts.
  - Il ne discute ni n/log n, ni n^{1−ε}, ni le polynomial.
  - Il note que les bornes 2^{o(n)} ne se transportent pas par réductions polynomiales générales.
  - Il note que l'interpolation seule donne n/(log n)^{1/2+o(1)}.
- **Écart d'exposant à signaler.** Le résumé de départ indique « n log log n/√log n puis n/√log n avec la contraction ». C'est exact pour le théorème final. Mais (log log n)² est l'exposant de la voie par interpolation, et la contraction est une autre voie, pas un raffinement des conceptions.

### Q6. Dias et Lima (arXiv:2611.00517v1, 31 octobre 2026)

[lu, pages abs et HTML, jusqu'au caractère 100 000 sur 133 416]

- **Modèle d'évaluation point par point** (§5.2). Chaque point t est facturé :
  - pour le type programmation dynamique : κ(t) ≥ max(2^{s_t}, 2^{w_t}, C(n, min(q_t, ⌊n/2⌋))) ;
  - pour le type produit, en plus : κ(t) ≥ 2^{ρ_t}.
  - Ici s_t est la taille du plus grand groupe, w_t la largeur d'arbre du graphe d'interaction des groupes, et ρ_t = Σ_h dim 𝓡_{t,h}.
- **Schéma à produit de clauses** (Définition 5.1) :
  - (a) une déformation P_o(T) de degré ≤ R, avec P_o(0) = e_v et deg H ≤ MR ;
  - (b) un ensemble X ⊂ ℚ∖{0}, des ordres q_t et une fonctionnelle Λ exacte jusqu'au degré MR ;
  - (c) des conceptions telles que P_{e,v}(t)|_{S_{t,h}} ∈ 𝓡_{t,h} pour h ≠ α_t(e).
- **Lemme clé 6.2 (produit qui s'annule).** Il existe t ∈ X avec |Z_t| ≤ q_t, où Z_t est l'ensemble des occurrences o telles que c_o(t) = 0. La preuve utilise G = ∏ c_o, deg G ≤ MR et G(0) = 1.
- **Théorème 7.1.** Au point du lemme 6.2, on a tw(Pr F) ≤ (w_t+1)s_t − 1 + q_t.
- **Théorème 7.2.** Un coût n^c impose :
  - pour le type programmation dynamique, une largeur d'arbre primale O(log² n) ;
  - pour le type produit, qu'après suppression de 2c + b c² log₂² n arêtes, les composantes aient au plus c log₂ n variables, d'où O(log³ n) à b borné.
- **Bornes inférieures du coût** :
  - Corollaire 7.3 (chemins) : 2^{Ω(n^{1/3})} ;
  - Théorème 8.1 : 2^{Ω(√tw)} ;
  - Théorème 8.3 (3-CNF aléatoire à densité > 3) : 2^{Ω(√n)} avec forte probabilité.
- **Constantes.** La borne générale ne bat 2^n qu'au-delà de n ≈ 10^32 pour C = 2. À densité bornée, il faut log₂(n+m) > 10^9.
- **Ce qui échappe à leur argument** :
  - la forme parité (Théorème 2.2 du manuscrit), qui casse la borne de degré ;
  - la contraction de tenseurs, dont la récupération « effilée » n'est pas exacte pour tout polynôme de degré borné (elle viole leurs hypothèses H2 et H3) ;
  - les données de Taylor obtenues autrement, par exemple par développement en modes ;
  - les groupes à plusieurs lignes de mesure. Les auteurs prouvent une borne d'absorption pour une seule ligne (argument par mineurs 2×2) ; le cas de plusieurs lignes reste ouvert.
- **Questions ouvertes posées par les auteurs** :
  1. combler l'écart entre 2^{Ω(√n)} et 2^{O(ρ(n))} sur les instances expansives ;
  2. étendre la borne d'absorption à plusieurs lignes ;
  3. trancher pour une largeur d'arbre entre ω(log n) et O(log² n) ;
  4. chercher des limites analogues pour la forme parité et pour la contraction.
  - Ils remarquent aussi que l'expansion n'arrête pas toutes les méthodes : l'élimination de Gauss résout Tseitin sur expanseurs.

### Q7. Algorithme d'Anthropic

[lu, README à la révision 16a5ce4]

- **Une autre méthode.** C'est une contraction de réseaux de tenseurs sur K_K, avec λ bits par arête. Les nœuds sont placés sur une grille. Les échanges s'écrivent SWAP = I − 2·singulet.
  - En regroupant par nombre de singulets, on obtient λ + 1 opérateurs de rang (ligne)·(colonne) ≤ 12^λ.
  - On fusionne ensuite et on regroupe en K classes, ce qui donne la récurrence e(9K^16) ≤ 0,9·e(K) + O(1/K).
  - Le README précise que cette esquisse ne redonne que 2^{δn} pour tout δ > 0.
- **Résultats annoncés** :
  - décision de 3-SAT en 2^{o(n)}, déterministe ;
  - comptage #3-SAT en 2^{O(n log log n/√log n)} ;
  - énoncés en Lean 4 sur les machines de Turing de Mathlib (`MainResults.lean`, `Challenge.lean`, `PaperIndex.lean`), Lean et Mathlib v4.33.1 ;
  - les seules limites annoncées : un résultat asymptotique, sans portée pratique.
- **Rapport avec OpenAI.** Le README ne mentionne pas OpenAI. Ce n'est donc pas la méthode des conceptions, mais elle est proche de l'annexe de contraction d'OpenAI [déduction, pas affirmée par la source].

### Q8. Travaux postérieurs (amélioration ou limite)

Je n'ai trouvé **aucun article qui améliore l'exposant ou qui prouve une barrière du cadre**, hormis Dias et Lima. Recherches : trois.

- **Signalés dans le billet de Fortnow** (28 octobre 2026) [lu, billet et commentaires] :
  - O'Donnell, « Some ETH is False », exposé simplifié qui privilégie la simplicité à la meilleure borne ;
  - Kintali, preuve simplifiée ;
  - Strassle et Subercaseaux, arXiv:2611.11832, NTIME[t] ⊆ DTIME[2^{o(t)}] ; d'après le billet, Subercaseaux annonçait 2^{O(T(log log T)³/√log T)} ;
  - le site de discussion d'Impagliazzo, Paturi et Williams (ethdiscussion.blog).
- **Apparus dans les résultats, non ouverts** [titres seulement] :
  - arXiv:2611.00994 (« Subexponential-Time Exact-One Hitting Set ») ;
  - arXiv:2611.01774 (« Monotone Local Search with Sample-Dependent Running Times ») ;
  - arXiv:2611.01884 (« … Deterministic Space t/sqrt(log t) ») ;
  - arXiv:2607.01671, présenté comme notant qu'un nouvel argument de sparsification serait requis pour un gain proportionnel.

### Ce que je n'ai pas pu lire

- Je n'ai lu que des résumés de résumeur : aucune ligne du `.tex` n'a été vérifiée mot à mot, et les numéros de ligne manquent.
- L'énoncé exact de `def:layout` n'est pas rendu.
- Le fichier quantitative-contraction.tex ne contient que la preuve. L'énoncé est dans quantitative-reduction.tex.
- Les derniers 33 000 caractères de la version HTML de Dias et Lima (leurs annexes, dont l'annexe B sur la récursion).
- Le corps de l'article d'Anthropic (seulement en PDF, évité).
- Les exposés d'O'Donnell et de Kintali (en PDF) et arXiv:2611.11832 (non ouvert).
- **Point à vérifier :** le double emploi de D pour la borne ℓ1 et pour |B|.

### Références

| Travail | Accès | Statut |
|---|---|---|
| OpenAI, 2026, « The Exponential Time Hypothesis is False », prépublication, dépôt openai/math, rév. 3344da5. github.com/openai/math | gratuit | lu par résumeur : main_full_version.tex, quantitative-contraction.tex, quantitative-reduction.tex |
| Dias, F. et Lima, Y., 2026, « Limits and Constants of OpenAI's Claimed ETH Refutation », arXiv:2611.00517v1 (cs.CC). arxiv.org/abs/2611.00517 | gratuit | page abs et HTML lues aux trois quarts |
| Anthropic (Claude), 2026, « A 2^{o(n)} Time Algorithm for 3-SAT », dépôt anthropics/formal-math, eth/README.md, rév. 16a5ce4, licence Apache 2.0 | gratuit | README lu |
| Fortnow, L., 2026, « The Exponential Time Refutation », Computational Complexity (blog), 28 oct. blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html | gratuit | lu |
| Strassle, C. et Subercaseaux, B., 2026, arXiv:2611.11832v1 | gratuit | référence seulement |
| O'Donnell, R., 2026, « Some ETH is False » (exposé), cs.cmu.edu/~odonnell/some_eth_false_exposition.pdf | gratuit | non lu |
| Kintali, S., 2026, preuve ETH, shivakintali.github.io/papers/ETH.pdf | gratuit | non lu |
| Jiang, T. et Cai, S., 2026, « A Better Analysis For PPSZ For 3-SAT », arXiv:2607.10697 | gratuit | cité par OpenAI, non lu |
| Kutzkov, K., 2026, « Complementary Branching for #SAT », IJCAI 2026, p. 2282–2290, DOI 10.24963/ijcai.2026/254 | accès non vérifié | cité par OpenAI, non lu |
| OpenAI, 2026, « The Unique Games Theorem », prépublication OAI, 23 sept. | gratuit | cité par OpenAI, non lu |
| arXiv:2611.00994, 2611.01774, 2611.01884, 2607.01671 | gratuit | titres seulement |

### Nombre d'appels

- 10 pages ouvertes : 4 lectures du fichier principal du manuscrit, 1 de l'annexe de contraction, 1 de la réduction, la page abs et la version HTML de Dias et Lima, le README d'Anthropic, le billet de Fortnow.
- 3 recherches web.
