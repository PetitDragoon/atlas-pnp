# CYC-0087 · Le degré d'une réfutation algébrique de la 3-coloration croît-il sans borne sur les graphes de Mycielski généralisés des cycles impairs ?

## Question

Pour la famille de graphes G_{k,r} définie ci-dessous, sans 3-coloration propre, et pour les deux systèmes de preuve algébriques fixés plus bas :

1. **Croissance.** Décider si le degré minimal d_NS^F(G_{k,k−1}) d'une réfutation du Nullstellensatz tend vers l'infini quand k → ∞, pour F = 𝔽₂ et pour F = ℚ. Il suffit de traiter un des deux corps, à condition de le dire.
   - Si oui, donner une minoration explicite f(k) valable pour tout k ≥ k₀, avec k₀ et les constantes explicites.
   - Si non, exhiber une constante D et, pour tout k, une réfutation de degré au plus D.
2. **Calcul polynomial.** Même question pour le degré minimal d_PC^F(G_{k,k−1}) d'une réfutation en calcul polynomial.
3. **Dépendance en r.** Décider si une minoration de la question 1 vaut pour tout r ≥ k − 1, c'est-à-dire pour d_NS^F(G_{k,r}).
4. **Petits cas.** Calculer exactement d_NS^F(G_{k,r}) pour (k, r) = (2, 1) (11 sommets) et (3, 2) (22 sommets), sur 𝔽₂ et sur un corps premier de caractéristique impaire, à préciser. Calculer aussi tout autre couple que l'on sait traiter. Ces valeurs servent de témoin et ne remplacent pas une preuve.

## Objets et conventions

**Graphes.** Soit G un graphe simple, de sommets V(G) et d'arêtes E(G), et r ≥ 1 un entier. Le graphe de Mycielski généralisé M_r(G) a :
- pour sommets les couples (v, i), avec v ∈ V(G) et i ∈ {0, 1, …, r}, et un sommet supplémentaire z ;
- pour arêtes :
  - (v, 0)(w, 0) pour toute arête vw ∈ E(G) ;
  - (v, i)(w, i + 1) et (w, i)(v, i + 1) pour toute arête vw ∈ E(G) et tout 0 ≤ i < r ;
  - z(v, r) pour tout v ∈ V(G).

C_{2k+1} est le cycle à 2k + 1 sommets (k ≥ 1). On pose G_{k,r} = M_r(C_{2k+1}). Ce graphe a (2k + 1)(r + 1) + 1 sommets et (2k + 1)(2r + 2) arêtes. Par exemple, G_{3,2} a 22 sommets et 42 arêtes.

**Fait admis.** Pour tous k, r ≥ 1, G_{k,r} n'a pas de 3-coloration propre ; c'est un résultat publié de théorie des graphes. Un explorateur peut l'admettre en le disant, ou le redémontrer. La **maille impaire** d'un graphe est la longueur de son plus court cycle impair.

**Codage booléen de la 3-coloration.** On se donne un corps F. Les variables sont x_{v,a}, pour v ∈ V(G) et a ∈ {1, 2, 3} (« v reçoit la couleur a »). Le système P(G) ⊂ F[x] contient :
- (B) x_{v,a}² − x_{v,a}, pour tous v et a ;
- (S) x_{v,1} + x_{v,2} + x_{v,3} − 1, pour tout v ;
- (U) x_{v,a} x_{v,b}, pour tout v et tous a < b ;
- (A) x_{u,a} x_{v,a}, pour toute arête uv et tout a.

Les zéros communs de P(G) dans F^{3|V(G)|} sont exactement les 3-colorations propres. Ce système n'en a donc aucun pour G_{k,r}.

**Nullstellensatz.** Une réfutation de degré d est une famille de polynômes (g_p)_{p ∈ P(G)} telle que Σ_p g_p · p = 1 dans F[x] et deg(g_p · p) ≤ d pour tout p. On note d_NS^F(G) le plus petit d possible.

**Calcul polynomial.** Une réfutation est une suite de polynômes qui se termine par 1. Chaque ligne est un élément de P(G), une combinaison F-linéaire de deux lignes précédentes, ou le produit d'une ligne précédente par une variable. Son degré est le plus grand degré d'une ligne. On note d_PC^F(G) le plus petit degré possible. On a toujours d_PC^F(G) ≤ d_NS^F(G).

**Quantificateurs.** Dans la question 1, f ne dépend que de k, pour un corps F fixé d'avance. La minoration doit valoir pour **toute** réfutation de degré inférieur, quels que soient ses multiplicateurs.

## Ce qui compte comme réponse

- **Questions 1 à 3.** Une démonstration complète, une famille explicite de réfutations de degré borné, ou une réduction exacte à un lemme nommé, avec l'endroit où il reste ouvert.
- **Question 4.** Des valeurs exactes avec leurs certificats : la réfutation trouvée au degré d, et la preuve qu'aucune n'existe au degré d − 1, par exemple le rang d'un système linéaire, avec le programme et ses entrées.
- **Ce qui ne compte pas.** Une tendance numérique sur quelques valeurs de k ne répond pas aux questions 1 à 3.

## Exemple d'échec qui motive la question

Selon un rapport extérieur du 6 décembre 2026, non vérifié et dont le codage peut différer, une méthode qui réfute à degré fixé a laissé G_{3,2} « indécidé » au degré 4 et l'a réfuté au degré 5. Sur deux membres de la famille, le degré nécessaire semblait croître avec la maille impaire. Rien ne prouve que cette croissance continue.
