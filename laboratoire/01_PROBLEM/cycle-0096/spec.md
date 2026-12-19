# CYC-0096 · Le degré du Nullstellensatz des équations de décomposition en deux termes vaut-il 3d pour tout tenseur d'ordre d de rang > 2, et voit-il le rang limite ?

## Question

Soit F un corps, d ≥ 2 un entier et T un tenseur d'ordre d dont le rang sur la clôture algébrique F̄ est > 2. On note D_F(T) le degré du Nullstellensatz, défini plus bas, des équations « T est somme de deux tenseurs de rang 1 ».

1. **L'énoncé annoncé.** Un travail récent annonce le théorème suivant (Xie 2026, arXiv:2611.02186v1, théorème 5.1 ; prépublication sans relecture par des pairs, rédigée avec un système d'IA). Pour tout tenseur complexe d'ordre d ≥ 2 et de rang complexe > 2, de dimensions finies quelconques, le degré minimal d'un certificat du Nullstellensatz des équations de décomposition en deux termes vaut 3d. Ce travail note n l'ordre du tenseur. Il compte le degré comme ce cycle : le maximum des degrés des produits multiplicateur × équation, sur ℂ, dans les variables d'origine. Il précise que le résultat couvre les tenseurs W_d (définis plus bas, d ≥ 3), dont tous les aplatissements sont de rang au plus 2.

   Décider si cet énoncé est vrai pour F = ℚ (tenseurs à coefficients rationnels, rang pris sur ℚ̄) et pour F = 𝔽_p (rang pris sur 𝔽̄_p), avec la convention de degré ci-dessous.
   - Si oui, en donner une preuve indépendante, ou une preuve d'une borne dans chaque sens, en disant pour quels p elle vaut.
   - Si non, exhiber un tenseur T et un corps F avec D_F(T) ≠ 3d, et la valeur exacte.
   - Une étape de la preuve annoncée qui serait fausse ou incomplète compte aussi comme réponse partielle, avec un contre-exemple ou l'endroit précis du manque.
2. **Le rang limite.** À format égal, D_F(T) distingue-t-il un tenseur de rang > 2 et de rang limite ≤ 2 d'un tenseur de rang limite ≥ 3 ? Donner la réponse sur les tenseurs témoins listés plus bas, puis, si possible, un énoncé général.
3. **Petits cas exacts.** Calculer exactement D_F(T) pour les tenseurs témoins, sur ℚ et sur 𝔽_p pour p ∈ {3, 5, 7}, ainsi que pour un premier p > 10⁶ à préciser. Pour chaque valeur, fournir :
   - un certificat de degré D_F(T), vérifiable en arithmétique exacte ;
   - une justification que le degré D_F(T) − 1 ne suffit pas : témoin dual exact, ou calcul de rang dont la validité sur le corps visé est expliquée.

   Ces valeurs servent de témoin et ne remplacent pas une preuve.
4. **Facultatif.** Même question 1 pour r termes au lieu de deux, avec r ≥ 3, sur un exemple au moins.

## Objets et conventions

**Tenseurs.** Un tenseur d'ordre d de format n₁ × ⋯ × n_d sur F est un tableau T = (T_{a₁…a_d}), avec a_t ∈ [n_t]. Il est de rang 1 s'il s'écrit u^{(1)} ⊗ ⋯ ⊗ u^{(d)}, avec des vecteurs non nuls u^{(t)} ∈ F̄^{n_t}.
- Le **rang** de T sur F̄ est le plus petit r tel que T soit somme de r tenseurs de rang 1 à coefficients dans F̄.
- Le **rang limite** sur ℂ est le plus petit r tel que T soit limite, dans la topologie usuelle, de tenseurs de rang ≤ r. Sur un autre corps algébriquement clos, c'est le plus petit r tel que T appartienne à l'adhérence de Zariski des tenseurs de rang ≤ r.
- Les **aplatissements** de T sont les matrices obtenues en regroupant ses indices en deux paquets non vides.

**Équations de décomposition en deux termes.** Les variables sont V^{(t)}_{a,i}, pour t ∈ [d], a ∈ [n_t] et i ∈ {1, 2}. Il y en a 2(n₁ + ⋯ + n_d). Pour chaque multi-indice (a₁, …, a_d), on pose

  f_{a₁…a_d} = Σ_{i=1}^{2} Π_{t=1}^{d} V^{(t)}_{a_t,i} − T_{a₁…a_d}.

Les f sont de degré d. Il n'y a **aucun axiome booléen** et aucun axiome de corps : les variables sont libres. Le système {f = 0} n'a pas de solution dans F̄ si et seulement si T est de rang > 2 sur F̄. C'est alors exactement que le Nullstellensatz donne un certificat.

**Certificat et degré (convention du cycle).** Un certificat de degré D sur F est une famille de polynômes g_{a₁…a_d} ∈ F[V] telle que

  Σ g_{a₁…a_d} · f_{a₁…a_d} = 1 et max deg(g_{a₁…a_d} · f_{a₁…a_d}) ≤ D.

Ce degré compte donc les multiplicateurs **et** les équations. D_F(T) est le plus petit tel D. On donnera aussi, pour comparaison, le degré des seuls multiplicateurs, max deg g, qui vaut D_F(T) − d.

**Tenseurs témoins.** Dans la base canonique e₁, e₂, e₃ :
- **Étalonnage, d = 2.** I₃ = e₁⊗e₁ + e₂⊗e₂ + e₃⊗e₃ (matrice 3 × 3 de rang 3).
- **W (2 × 2 × 2).** W = e₁⊗e₁⊗e₂ + e₁⊗e₂⊗e₁ + e₂⊗e₁⊗e₁.
- **W complété (2 × 2 × 3).** W plongé dans le format 2 × 2 × 3, avec des zéros sur la tranche a₃ = 3.
- **Témoin de rang limite 3 (2 × 2 × 3).** S = e₁⊗e₁⊗e₁ + e₂⊗e₂⊗e₂ + (e₁+e₂)⊗(e₁+e₂)⊗e₃. Son aplatissement selon le troisième indice est de rang 3.
- **Tenseur unité d'ordre 3 (3 × 3 × 3).** ⟨3⟩ = Σ_{i=1}^{3} e_i⊗e_i⊗e_i, si la taille du calcul le permet.
- **Famille W_d.** W_d = Σ_{t=1}^{d} e₁^{⊗(t−1)}⊗e₂⊗e₁^{⊗(d−t)} (format 2^d). W₃ est le tenseur W ci-dessus. Calculer W₄ si la taille du calcul le permet.

Chaque explorateur doit **établir ou citer**, pour chaque témoin et sur chaque corps visé, le rang sur F̄ et le rang limite. Un témoin dont le rang serait ≤ 2 sur F̄ (par exemple en petite caractéristique) n'a pas de certificat : le signaler.

## Ce qui compterait comme réponse

- **Pour la question 1 :**
  - une preuve générale de D_F(T) = 3d, avec ses hypothèses sur F ;
  - ou un contre-exemple vérifié : certificat exact et minorant justifié ;
  - ou l'identification d'une autre convention de degré qui rend l'énoncé vrai.
- **Pour la question 2 :** des valeurs exactes vérifiées sur W complété et sur S, au même format. S'il y a un énoncé général, il doit être démontré.
- **Pour un minorant sur ℚ :**
  - un témoin dual rationnel vérifié exactement : une forme linéaire nulle sur l'idéal tronqué au degré D − 1 et non nulle sur 1 ;
  - ou un argument qui transporte un minorant modulo p vers ℚ, en disant pourquoi il est valable.

  Un calcul de rang modulo p seul ne suffit pas pour ℚ.

## Hors du périmètre

- Le calcul polynomial, les sommes de carrés et les codages booléens, sauf comme remarque.
- La taille des certificats, autre que leur degré.
- Les conséquences pour la complexité des preuves au-delà de cette question.
