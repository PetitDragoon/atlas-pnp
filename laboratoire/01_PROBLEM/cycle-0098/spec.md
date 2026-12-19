# CYC-0098 · Le degré du Nullstellensatz de XY = I_{n+1} sur 𝔽_p chute-t-il sous 2(n + 1) exactement quand p ≤ n, et comment croît-il à p fixé ?

## Question

Soit p un nombre premier et n ≥ 1 un entier. On note D_p(n) le degré du Nullstellensatz, défini plus bas, des équations « la matrice identité I_{n+1} est le produit d'une matrice (n + 1) × n par une matrice n × (n + 1) », à variables libres sur 𝔽_p. On note D_0(n) la même quantité sur ℚ. Ces équations n'ont pas de solution sur la clôture algébrique, puisque le rang de I_{n+1} est n + 1. Un certificat existe donc.

1. **Table exacte.** Calculer D_p(n) pour p ∈ {2, 3, 5, 7} et pour 2 ≤ n ≤ 6, aussi loin que le calcul le permet. Le but minimal est n ≤ 5 sur 𝔽₃ et n ≤ 4 sur 𝔽₅. Calculer aussi D_0(n) pour n ≤ 4. Pour chaque valeur, fournir :
   - un certificat de degré D_p(n), vérifiable en arithmétique exacte ;
   - une justification que le degré D_p(n) − 2 ne suffit pas (voir la graduation plus bas) : témoin dual exact contrôlé sur tous les monômes, ou argument démontré.
2. **La frontière.** Décider l'énoncé suivant, ou le corriger : « D_p(n) = 2(n + 1) si p > n, et D_p(n) < 2(n + 1) si p ≤ n. » Donner une preuve de chaque sens qui tient, pour tout n, ou un contre-exemple vérifié.
3. **La croissance à p fixé.** Pour p = 3, puis p = 5, donner la loi de D_p(n) quand n croît : une formule démontrée, ou un minorant et un majorant démontrés pour tout n, avec la table de la question 1 comme témoin. La comparer au minorant connu rappelé plus bas.
4. **Facultatif.** Mêmes questions pour XY = I_{2n}, avec X de taille 2n × n et Y de taille n × 2n, sur un exemple au moins.

## Objets et conventions

**Équations.** Les variables sont x_{i,k} et y_{k,j}, pour i, j ∈ [n + 1] et k ∈ [n]. Il y en a 2n(n + 1). Pour chaque couple (i, j), on pose

  f_{i,j} = Σ_{k=1}^{n} x_{i,k} y_{k,j} − δ_{i,j}.

Les f sont de degré 2. Il n'y a **aucun axiome booléen** ni aucun axiome de corps (pas de x^p − x) : les variables sont libres. C'est le cas d = 2, avec r = n termes, des équations de décomposition du cycle 96, appliquées au tenseur I_{n+1}.

**Certificat et degré.** Un certificat de degré D sur F est une famille de polynômes g_{i,j} ∈ F[x, y] telle que

  Σ g_{i,j} · f_{i,j} = 1 et max deg(g_{i,j} · f_{i,j}) ≤ D.

Ce degré compte donc les multiplicateurs **et** les équations. D_F est le plus petit tel D. On donnera aussi le degré des seuls multiplicateurs, max deg g, qui vaut D − 2.

**Graduation (acquis du cycle 96).** Chaque f_{i,j} est homogène de degré 0 pour la graduation qui donne le poids +1 aux variables x de colonne k et le poids −1 aux variables y de ligne k, pour chaque k, et de même pour les indices extérieurs. Il en résulte que D_F est pair, et qu'un certificat peut être cherché parmi les monômes équilibrés.

## Ce que le carnet sait déjà

- **Le cas n = 2.** Il est démontré au niveau 3 par le cycle 96 : D_p(2) = 6 pour p impair et sur ℚ, et D_2(2) = 4.
- **Valeurs calculées au cycle 96**, avec certificats et témoins duaux contrôlés :

  | n | 𝔽₂ | 𝔽₃ | 𝔽₅ | 𝔽₇ | ℚ |
  |---|---|---|---|---|---|
  | 3 | 6 | 6 | 8 | 8 | 8 |
  | 4 | 8 | 6 | ≥ 10 | ≥ 10 | — |

  Pour n = 4 sur 𝔽₅ et 𝔽₇, le majorant 10 n'a pas été recalculé : il est cité d'après le certificat déterminantiel de degré 2(n + 1).
- **Majorant général.** Le degré 2(n + 1) suffit sur tout corps, par un certificat déterminantiel (Kunisky et Yu 2026 ; Galesi, Grochow, Pitassi et She 2023, § 3.2).
- **Minorant général.** Toute réfutation par le calcul polynomial a un degré au moins n/2 + 1, sur tout corps, avec ou sans axiomes booléens (Galesi, Grochow, Pitassi et She 2023, théorème 3.5). Le degré du Nullstellensatz au sens ci-dessus le majore. Donc D_p(n) ≥ n/2 + 1.
- **Conjecture C-559 du cycle 96.** Pour un tenseur dont un aplatissement est de rang ≥ r + 1, le degré à r termes chute sous d(r + 1) si et seulement si 0 < car F ≤ r. La question 2 en est le cas des matrices identité.

## Ce qui compterait comme réponse

- **Pour la question 1** : la table, avec pour chaque case un certificat exact et un minorant justifié, ou la mention « non atteint » et la raison (taille, temps).
- **Pour la question 2** : une preuve de chaque sens, ou un contre-exemple vérifié. Un sens seul démontré compte comme réponse partielle.
- **Pour la question 3** : une formule démontrée, ou deux bornes démontrées dont l'écart est explicite. Une loi seulement observée sur la table compte comme conjecture, et doit être dite telle.
- **Pour un minorant sur ℚ** : un témoin dual rationnel vérifié exactement, ou un argument qui transporte un minorant modulo p vers ℚ, avec la raison de sa validité. Un calcul de rang modulo p seul ne suffit pas pour ℚ.

## Hors du périmètre

- La taille des certificats ; les codages booléens ou par indicatrices ; le calcul polynomial, sauf comme borne citée.
- Les systèmes plus forts (AC⁰[p]-Frege, sommes de carrés, IPS).
- Les matrices A autres que l'identité, sauf comme remarque.
