# CYC-0091 · Le degré d'une réfutation du Nullstellensatz de la 3-coloration des graphes de Mycielski généralisés croît-il sans borne sur 𝔽_p, pour une infinité de premiers p ?

## Question

Pour la famille de graphes G_{k,r} définie ci-dessous, sans 3-coloration propre, et pour le Nullstellensatz au codage booléen fixé plus bas :

1. **Croissance modulo p.** Décider s'il existe une fonction f : ℕ → ℕ qui tend vers l'infini et un ensemble infini 𝒫 de nombres premiers tels que

   d_NS^{𝔽_p}(G_{k,r}) ≥ f(min(k, r)) pour tout p ∈ 𝒫 et tous k, r ≥ 1.

   - Si oui, donner 𝒫 (ou une condition sur p qui le définit), une fonction f explicite et ses constantes.
   - Si non pour un premier p, exhiber pour ce p une constante D_p et, pour tous k et r, une réfutation de degré au plus D_p sur 𝔽_p.
   - Une réponse pour la seule diagonale r = k − 1 compte, à condition de le dire.
2. **Conséquence sur ℚ.** Démontrer, ou réfuter, l'implication suivante : si d_NS^{𝔽_p}(G) ≥ m pour une infinité de premiers p, alors d_NS^ℚ(G) ≥ m. Dire ce que la réponse à la question 1 donne alors pour d_NS^ℚ(G_{k,k−1}).
3. **Calcul polynomial.** Même question 1 pour le degré minimal d_PC^{𝔽_p}(G_{k,r}) d'une réfutation en calcul polynomial. Cette question est facultative.
4. **Petits cas.** Calculer exactement d_NS^{𝔽_p}(G_{k,r}) pour p ∈ {3, 5, 7} et pour un premier p > 10⁶, à préciser, sur tous les couples (k, r) que l'on sait traiter. Le couple (4, 3) au degré 6 est le plus utile. Ces valeurs servent de témoin et ne remplacent pas une preuve.

## Objets et conventions

**Graphes.** Soit G un graphe simple, de sommets V(G) et d'arêtes E(G), et r ≥ 1 un entier. Le graphe de Mycielski généralisé M_r(G) a :
- pour sommets les couples (v, i), avec v ∈ V(G) et i ∈ {0, 1, …, r}, et un sommet supplémentaire z ;
- pour arêtes :
  - (v, 0)(w, 0) pour toute arête vw ∈ E(G) ;
  - (v, i)(w, i + 1) et (w, i)(v, i + 1) pour toute arête vw ∈ E(G) et tout 0 ≤ i < r ;
  - z(v, r) pour tout v ∈ V(G).

C_{2k+1} est le cycle à 2k + 1 sommets (k ≥ 1). On pose G_{k,r} = M_r(C_{2k+1}). Ce graphe a (2k + 1)(r + 1) + 1 sommets et (2k + 1)(2r + 2) arêtes.

**Fait admis.** Pour tous k, r ≥ 1, G_{k,r} n'a pas de 3-coloration propre ; c'est un résultat publié de théorie des graphes.

**Codage booléen de la 3-coloration.** On se donne un corps F. Les variables sont x_{v,a}, pour v ∈ V(G) et a ∈ {1, 2, 3} (« v reçoit la couleur a »). Le système P(G) ⊂ F[x] contient :
- (B) x_{v,a}² − x_{v,a}, pour tous v et a ;
- (S) x_{v,1} + x_{v,2} + x_{v,3} − 1, pour tout v ;
- (U) x_{v,a} x_{v,b}, pour tout v et tous a < b ;
- (A) x_{u,a} x_{v,a}, pour toute arête uv et tout a.

**Nullstellensatz.** Une réfutation de degré d est une famille de polynômes (g_p)_{p ∈ P(G)} telle que Σ_p g_p · p = 1 dans F[x] et deg(g_p · p) ≤ d pour tout p. On note d_NS^F(G) le plus petit d possible.

**Calcul polynomial.** Une réfutation est une suite de polynômes qui se termine par 1. Chaque ligne est un élément de P(G), une combinaison F-linéaire de deux lignes précédentes, ou le produit d'une ligne précédente par une variable. Son degré est le plus grand degré d'une ligne. On note d_PC^F(G) le plus petit degré possible.

**Ce que le laboratoire sait déjà** (cycle 87, 7 décembre 2026). Ces faits peuvent être admis en le disant.
- Sur 𝔽₂, d_NS(G_{k,r}) = 3 pour tous k, r ≥ 1. La question 1 est donc fausse pour p = 2.
- Sur tout corps, d_NS(G_{k,r}) ≤ 4r + 7.
- Sur ℚ, d_NS(G_{k,r}) ≤ min(2k + 4, r + 5), et d_NS(G_{k,r}) ≥ 5 pour tous k ≥ 2 et r ≥ 1. Ce minorant est établi au niveau 2 seulement : il n'a pas été relu par un tiers.
- Valeurs calculées exactement : sur 𝔽₃, d_NS = 5 pour G_{2,1}, G_{3,1}, G_{2,2}, G_{3,2} et G_{4,1} ; sur 𝔽_{1000003}, d_NS(G_{3,3}) = 5 ; G_{4,3} n'a pas de réfutation de degré 5 modulo deux grands premiers.
- Si un graphe G admet un homomorphisme vers un graphe H, alors d_NS^F(G) ≥ d_NS^F(H) ; établi au niveau 2. Par exemple, G_{k,r} admet un homomorphisme vers G_{k',r} pour k' ≤ k, et vers G_{k,r−2} pour r ≥ 3.

## Ce qui compte comme réponse

- **Question 1.** Une démonstration complète ; ou, pour un premier p, une famille explicite de réfutations de degré borné ; ou une réduction exacte à un lemme nommé, avec l'endroit où il reste ouvert.
- **Question 2.** Une démonstration ou un contre-exemple.
- **Question 4.** Des valeurs exactes avec leurs certificats : la réfutation trouvée au degré d, et la preuve qu'aucune n'existe au degré d − 1, par exemple le rang d'un système linéaire, avec le programme et ses entrées.
- **Ce qui ne compte pas.** Une tendance numérique sur quelques valeurs de k ou de r ne répond pas à la question 1.

## Exemple d'échec qui motive la question

Sur 𝔽₂, le degré reste à 3 pour toute la famille, alors que le nombre de sommets et la longueur du plus court cycle impair croissent sans borne. Sur ℚ, les petits cas donnent 5, et le seul indice de croissance est le couple (4, 3). On ne sait pas si ce qui bloque le degré en caractéristique 2 a un équivalent en caractéristique impaire.
