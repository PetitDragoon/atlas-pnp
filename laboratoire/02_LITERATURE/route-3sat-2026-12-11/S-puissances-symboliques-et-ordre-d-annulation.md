# Puissances symboliques des idéaux déterminantiels et ordre d'annulation le long d'une courbe

Dossier de littérature du bibliothécaire, 10 décembre 2026 (dossier daté du 11 décembre), route 3-SAT.

Question servie. Une courbe polynomiale P(T) de degré ≤ R dans l'espace des matrices M × n, avec P(0) = E, passe en N points t par une variété V_t. V_t est un produit de variétés déterminantielles en variables disjointes : pour chaque groupe de colonnes S_h, le bloc (lignes) × S_h est de rang ≤ d_h ; le reste des entrées est libre. Le partage des colonnes change avec t. Si G(E) ≠ 0 et si G s'annule à l'ordre ≥ m_t le long de V_t, alors Σ_t m_t ≤ R · deg G. La question est le plus petit degré d'un élément de ∩_t I_t^{(m_t)} qui ne s'annule pas en E.

Marques de lecture. `[lu : …]` veut dire que le passage a été lu sur la page HTML (ar5iv ou arxiv.org/html), par l'outil de lecture du web, qui rend le passage cité ou une paraphrase serrée ; la numérotation vient de cette page. `[résumé seulement]` : page de résumé, notice ou extrait de moteur. `[de mémoire]` : rien n'a été relu.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "puissance symbolique"` : une seule fiche, `fiches/2026-11-29-resolution-kakeya-sur-les-corps-finis.md` (méthode des multiplicités). Rien sur les idéaux déterminantiels.
- `python3 -B memoire.py mots "rigidité"` : la fiche de blocage `fiches/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n.md` et des fiches sans rapport.
- Recherche par motif (`grep`) de « symbolique », « Zariski–Nagata », « Waldschmidt » dans `fiches/` et `laboratoire/02_LITERATURE/` : deux dossiers de travaux antérieurs les citent en passant (`ideaux-lexicographiques-et-puissances-travaux-anterieurs.md`, `positivite-multiplicite-intersection-travaux-anterieurs.md`), sans énoncé sur les idéaux déterminantiels.
- La bibliographie maîtresse contenait déjà l'article de la méthode des multiplicités (Dvir 2009, ligne BIB-08132, marqué « cité, non lu ») et l'article sur la non-rigidité des matrices de Fourier (Dvir 2020). Elle ne contenait aucun des travaux d'algèbre commutative ci-dessous.
- La recherche par le sens n'a pas été lancée (mandat de bibliothécaire web, sans l'index local).

## Requêtes faites

| Outil | Requête ou adresse | Ce qu'elle a rendu |
|---|---|---|
| lecture web | ar5iv, math/0308102 | Ce n'est pas le survol sur les idéaux déterminantiels : c'est « Gröbner bases, initial ideals and initial algebras » des mêmes auteurs, sans énoncé déterminantiel. |
| moteur | Bruns Conca « Gröbner bases and determinantal ideals » arXiv | Le bon numéro est math/0302058. |
| lecture web | ar5iv, math/0302058 (deux passes) | Section 2 : proposition 2.2, corollaire 2.3, théorème 2.4, proposition 2.7, remarques 2.6. |
| moteur | De Concini Eisenbud Procesi « Young diagrams and determinantal varieties » Inventiones | Invent. Math. 56 (1980), 129–165, doi:10.1007/BF01392548. |
| lecture web | eudml.org, notice 142693 | Notice sans résumé. |
| lecture web | zbMATH (requête par titre) | Refus du serveur (403). |
| lecture web | link.springer.com, livre BFb0080378 | Redirection vers une page d'authentification, non suivie. |
| moteur | Bruns Vetter « Determinantal rings » LNM 1327 symbolic powers | Données du livre ; aucun numéro de théorème vérifiable. Fait apparaître 2109.00592 et 2611.19607. |
| lecture web | arxiv.org/abs 2109.00592, 2611.19607, 2004.03831, 2305.18167 | Notices (voir points 1 et 4). |
| lecture web | arxiv.org/html 2611.19607 | Cadre (caractéristique 0), théorèmes 3.6.1, 4.2.1, 6.0.1. |
| lecture web | arxiv.org/abs et ar5iv, 1702.01766 | Théorème 3.4 et corollaire 3.8. |
| lecture web | arxiv.org/abs 1508.00477 | Résumé. |
| lecture web | arxiv.org/abs et ar5iv, 1708.03010 (deux passes) | Théorèmes 2.9, 2.11, 2.12, proposition 2.14, définition 2.24. |
| moteur | Waldschmidt constant determinantal ideal generic matrix initial degree Kumar Mukundan | 2402.18693, 2009.05022, 2609.03131. |
| lecture web | arxiv.org/html 2402.18693v2 | Théorème 4.1. |
| moteur (approfondi) | initial degree intersection of symbolic powers of several prime ideals Waldschmidt union of subvarieties determinantal different submatrices | Aucun résultat sur des sous-matrices différentes. |
| moteur | symbolic powers ladder determinantal ideals primary decomposition products | 2305.18167 (échelles mixtes). |
| moteur | « symbolic powers » sum of determinantal ideals / block matrix / submatrices | Rien sur les matrices par blocs. |
| lecture web | arxiv.org/abs et ar5iv, 0910.5301 | Notice et résumé. |
| lecture web | arxiv.org/abs et ar5iv, 1310.1362 | Section 1.6, proposition 1.6.1, théorèmes 1.6.10 et 1.6.12, section 4.5. |
| lecture web | ar5iv, 0901.2529 | Définitions 2 et 3, proposition 6, corollaire 7, lemme 8. (Un numéro voisin, donné par erreur dans la consigne, renvoie à un article de physique des neutrinos.) |
| moteur (approfondi) | matrix rigidity polynomial curve low degree intersect variety of non-rigid matrices number of points | Kumar 2020 (arXiv:2003.12938) ; rien sur les courbes. |
| lecture web | arxiv.org/abs 2003.12938 | Résumé. |
| moteur | rigidity matrix polynomial family one parameter curve Vandermonde Bezout | Rien de plus que les références connues. |
| moteur | Bruns Conca « KRS and powers of determinantal ideals » Compositio Mathematica | Bruns 1998 : Compositio Math. 111, 111–122 ; extrait de l'introduction. |

## 1. Puissances symboliques des idéaux déterminantiels

Cadre (Bruns 2003, survol math/0302058, introduction et section 2) [lu : ar5iv, section 2]. K est un corps quelconque, X une matrice m × n d'indéterminées, A = K[X], I_t l'idéal des mineurs t × t, t ≤ min(m, n). I_t est premier dans l'anneau régulier A. Pour une forme σ = (s_1, …, s_u), I^σ = I_{s_1} ⋯ I_{s_u}. La valuation de I_t est γ_t : γ_t(δ) = max(0, |δ| − t + 1) pour un mineur δ de taille |δ|, et γ_t(s_1, …, s_u) = Σ_i max(s_i − t + 1, 0).

- **Proposition 2.2** [lu : ar5iv, section 2, énoncé paraphrasé par l'outil]. I_t^{(k)} est la somme des I^σ sur les formes σ telles que γ_t(σ) ≥ k. Les bitableaux standard Σ tels que γ_t(Σ) ≥ k forment une K-base de I_t^{(k)}. Hypothèses : aucune sur la caractéristique, ni dans l'énoncé ni dans la preuve (la loi de redressement n'entre que par cette proposition). Matrice rectangulaire m × n quelconque. Preuve par récurrence sur t, en inversant X_{mn}.
- **Corollaire 2.3** (attribué à Trung) [lu : ar5iv]. Pour les mineurs maximaux, puissances symboliques et ordinaires coïncident. Sans hypothèse de caractéristique.
- **Théorème 2.4** (De Concini, Eisenbud et Procesi en caractéristique 0, généralisé ensuite) [lu : ar5iv]. Si ρ = (r_1, …, r_u) est décroissante et si car K = 0 ou car K > min(r_i, m − r_i, n − r_i) pour tout i, alors I^ρ = ∩_{t=1}^{r_1} I_t^{(γ_t(ρ))}. L'inclusion ⊆ vaut en toute caractéristique. Remarque 2.6 (b) : en caractéristique 2, I_3 I_1 ⊄ I_2^2 dès que m, n ≥ 4 ; la décomposition primaire des produits dépend donc de la caractéristique.
- **Proposition 2.7** [lu : ar5iv]. Si car K = 0 ou car K > min(t, m − t, n − t), I_t^k a pour base les bitableaux standard Σ avec α_k(Σ) ≥ kt.

Source primaire. De Concini 1980 (Invent. Math. 56) [résumé seulement : notice EuDML, mots-clés, sans texte]. Le survol attribue à cet article la décomposition primaire en caractéristique 0. Le livre Bruns 1988 (Lecture Notes in Mathematics 1327) traite les puissances symboliques ; je n'ai pas pu vérifier le numéro du théorème [de mémoire : chapitre 10, « Primary decomposition » ; numéro non vérifié]. Bruns 1998 (Compositio) décrit les bases de Gröbner des puissances ; son introduction rappelle que puissances ordinaires et symboliques ont des bases de monômes standard « en caractéristique non exceptionnelle » [résumé seulement : extrait du moteur].

Constante de Waldschmidt d'un seul idéal. Kumar 2024 (Kumar et Mukundan, arXiv:2402.18693v2), théorème 4.1 [lu : arxiv.org/html, v2] : pour X générique m × n avec m ≤ n, tout k ≥ 1 et 0 ≤ l ≤ m − t, α(I_t(X)^{(k(m−t+1)−l)}) = km − l, donc α̂(I_t(X)) = m/(m − t + 1). Hypothèse de la section 4 : car K = 0, ou K F-fini de caractéristique p > 0 ; d'autres parties du théorème demandent (min{t, m − t})! inversible. Le calcul se retrouve aussi à partir de la proposition 2.2 : un mineur de taille s ≥ t rapporte s − t + 1 pour un degré s, et le rapport s/(s − t + 1) est minimal pour s = min(m, n).

Caractéristique positive. De Stefani 2021 (De Stefani, Montaño, Núñez-Betancourt, arXiv:2109.00592, version finale de 2024) [résumé seulement] : algèbres de Rees symboliques des idéaux déterminantiels F-scindées en caractéristique p ; pour les idéaux déterminantiels, un ordre monomial fait commuter idéal initial et puissance symbolique. La prépublication Montaño 2020 (arXiv:2004.03831) est retirée par ses auteurs (erreur dans le lemme 5.4, corrigée dans la précédente) [résumé seulement].

## 2. Puissances symboliques d'une somme en variables disjointes

Hà 2020 (Hà, Nguyen, Trung, Trung, Math. Z. 294 (2020), 1499–1520, arXiv:1702.01766v2).

- **Cadre** [lu : ar5iv, introduction et section 3]. A et B sont des algèbres noethériennes commutatives sur un corps k **quelconque** (ni parfait ni algébriquement clos demandé) ; R = A ⊗_k B est supposé noethérien ; I ⊂ A et J ⊂ B sont des idéaux propres non nuls. La puissance symbolique est prise par les premiers **minimaux** : Q^{(n)} est l'intersection des composantes primaires de Q^n associées aux premiers minimaux de Q.
- **Théorème 3.4** [lu : ar5iv, section 3]. (I + J)^{(n)} = Σ_{i+j=n} I^{(i)} J^{(j)}. La preuve passe par le théorème 2.5 sur les premiers associés d'un produit tensoriel.
- **Corollaire 3.8** [lu : ar5iv]. Si A et B sont des anneaux de polynômes standard gradués sur k et I, J homogènes propres non nuls, α̂(I + J) = min{α̂(I), α̂(J)}. La preuve suit celle de Bocci 2016 dans le cas monomial, le théorème 3.4 remplaçant leur résultat.
- La résurgence n'est pas traitée dans les passages lus.

Bocci 2016 (neuf auteurs, arXiv:1508.00477 ; J. Algebraic Combin. 44 (2016), 875–904 [de mémoire pour volume et pages]) [résumé seulement]. Pour un idéal monomial sans carré, la constante de Waldschmidt est la valeur d'un programme linéaire construit sur la décomposition primaire, aussi égale au nombre chromatique fractionnaire d'un hypergraphe. Applications : unions de sous-espaces linéaires généraux en petit nombre, idéal de Stanley–Reisner d'un matroïde uniforme.

## 3. Zariski–Nagata

Source : Dao 2018 (Dao, De Stefani, Grifo, Huneke, Núñez-Betancourt, « Symbolic powers of ideals », arXiv:1708.03010 ; paru dans Singularities and Foliations, Springer Proc. Math. Stat. 222 [de mémoire pour la parution]). Définition du survol : I^{(n)} = ∩_{𝔭 ∈ Ass(R/I)} (I^n R_𝔭 ∩ R), par les premiers associés ; pour un idéal premier ou radical, c'est la même chose que par les premiers minimaux.

- **Théorème 2.9** (Zariski) [lu : ar5iv, section 2.1]. K corps quelconque, R = K[x_1, …, x_d] ou K[[x_1, …, x_d]], 𝔪 = (x_1, …, x_d). Pour tout premier 𝔭 ⊆ 𝔪 et tout n ≥ 1, 𝔭^{(n)} ⊆ 𝔪^n. En caractéristique 0, si 𝔭 ⊆ 𝔪^t, alors 𝔭^{(n)} ⊆ 𝔪^{n+t−1}.
- **Théorème 2.11** [lu : ar5iv]. Même inclusion 𝔭^{(n)} ⊆ 𝔪^n dans un anneau local régulier (R, 𝔪, K), sans hypothèse sur K.
- **Théorème 2.12** (Zariski ; Eisenbud et Hochster) [lu : ar5iv, énoncé paraphrasé]. Si R est une K-algèbre régulière de type fini sur un corps K et 𝔭 un premier de R, alors 𝔭^{(n)} = ∩ 𝔪^n, intersection sur les idéaux maximaux 𝔪 ⊇ 𝔭. Aucune perfection de K n'est demandée dans l'énoncé. Sources citées : Zariski 1949 et Eisenbud 1979 [de mémoire pour les références complètes].
- **Proposition 2.14** [lu : ar5iv]. Si K est **parfait** et 𝔭 premier dans K[x_1, …, x_d], 𝔭^{(n)} = 𝔭^{⟨n⟩} (puissance différentielle, par les opérateurs différentiels K-linéaires d'ordre ≤ n − 1). L'exercice 2.15 étend l'égalité aux idéaux radicaux sur un corps parfait, et indique qu'elle tombe pour un idéal non radical.
- **Définition 2.24** [lu : ar5iv]. α̂(I) = lim α(I^{(n)})/n pour I homogène ; Zariski–Nagata donne α̂(I) ≥ 1.

Ce qui sert dans l'argument de Bézout. Seule l'inclusion facile 𝔭^{(n)} ⊆ 𝔪_p^n en chaque point p de V est utilisée pour aller de G ∈ I_t^{(m_t)} à « G s'annule à l'ordre ≥ m_t en P(t) ». Elle vaut sur tout corps (théorèmes 2.9 et 2.11). L'inclusion difficile (2.12) sert seulement à dire que **tout** G qui s'annule à l'ordre ≥ m le long de V est dans I^{(m)}, donc que la question posée en ordre d'annulation est bien une question sur les puissances symboliques.

## 4. Plusieurs idéaux à la fois

Ce qui existe.

- Pour les idéaux déterminantiels emboîtés **d'une même matrice** (I_1 ⊃ I_2 ⊃ … ⊃ I_m), les intersections ∩_j I_j^{(γ_j)} sont décrites par des produits de mineurs : théorème 2.4 ci-dessus (caractéristique 0 ou assez grande). Bisui 2026 (Bisui, Maithani, Mohana Sundaram, Seceleanu, Stern, arXiv:2611.19607v1, 14 novembre 2026) [lu : arxiv.org/html, théorèmes 3.6.1, 4.2.1, 6.0.1, cadre] travaille dans les anneaux déterminantiels (matrices génériques, symétriques, alternées, de Hankel), sur un corps algébriquement clos de caractéristique 0. Théorème 3.6.1 (iv) : D_σ = ∩_{j=1}^{σ_1} 𝔭_j^{(γ_j(σ))}. Le théorème 1.0.1 (iv) donne α̂(D_σ) = q γ_β(σ)/h avec h = q − β + 1, et la section 6 définit des constantes de Waldschmidt « gauches » ν̂_j. Ce sont encore des idéaux de rang de la **même** matrice. Bisui et Seceleanu (arXiv:2609.03131) traitent les idéaux GL-invariants d'une matrice générique [résumé seulement : extrait du moteur].
- Échelles et échelles mixtes : De Stefani 2023 (De Stefani, Montaño, Núñez-Betancourt, Seccia, Varbaro, arXiv:2305.18167v2) [résumé seulement] montre que l'algèbre de Rees symbolique d'un idéal déterminantiel en échelle mixte est fortement F-régulière et que le gradué associé symbolique est F-pur. Le moteur signale que les idéaux de Schubert déterminantiels sont des sommes d'idéaux de mineurs de sous-matrices en coin. Je n'ai lu aucune description explicite des puissances symboliques de ces idéaux par des produits de mineurs.
- Cas monomial : Bocci 2016 calcule α̂ pour une intersection de premiers monomiaux par un programme linéaire [résumé seulement].

Ce que je n'ai pas trouvé, avec les requêtes du tableau : aucun résultat sur le plus petit degré d'un élément de ∩_t I_t^{(m_t)} quand les I_t sont des idéaux déterminantiels (ou des sommes d'idéaux déterminantiels par blocs) de **sous-matrices différentes** d'une même matrice générique ; aucune constante de Waldschmidt « à plusieurs idéaux » de ce type ; aucun énoncé disant qu'une telle intersection est engendrée par des produits de mineurs. Le terme « mixed » de la littérature désigne les échelles mixtes, pas ce problème.

## 5. Côté complexité : rigidité et méthode des multiplicités

- Kumar 2014 (A. Kumar, Lokam, Patankar, Sarma, Comput. Complexity 23 (2014), 531–563, arXiv:0910.5301v3) [résumé seulement]. Par élimination (Nullstellensatz effectif, bornes de degré dans les idéaux d'élimination), une famille de matrices complexes de rigidité maximale (n − r)², à entrées racines primitives de l'unité d'ordres environ exp(n² log n). La variété des matrices de rigidité ≤ k a dimension n² − (n − r)² + k. Le résumé ne parle ni d'ordre d'annulation ni de multiplicité.
- Gesmundo 2016 (Gesmundo, Hauenstein, Ikenmeyer, Landsberg, arXiv:1310.1362v2, annoncé dans Found. Comput. Math. ; parution FoCM 16 (2016) [de mémoire]) [lu : ar5iv, sections 1.3, 1.6, 2.1, 3.4, 4.5, texte tronqué après la section 5]. La variété de rigidité de bord R̂[n, r, s] est l'adhérence de la réunion, sur les ensembles S de s entrées, des joints J(σ_r, L^S) de la variété σ_r des matrices de rang ≤ r avec le sous-espace de coordonnées L^S. Elle a au plus C(n², s) composantes, toutes de dimension min{r(2n − r) + s, n²}. Proposition 1.6.1 : les générateurs de l'idéal d'une composante sont de la forme Σ Δ·Q, Δ mineur (r+1) × (r+1) ne contenant aucune entrée de S, et il n'y a pas d'équation de degré < r + 1. Théorème 1.6.12 : chaque composante de R̂[n, n − k, s] est de degré au plus Σ_{m=0}^{s} C(s, m)(−1)^m d_{r−m, n−m, 0}, avec égalité si deux éléments de S ne partagent ni ligne ni colonne. Théorème 3.4.1 : pour r = n − 2, s = 3, hypersurface de degré 2n − 3. Section 4.5 : une « courbe DFT » (image de ℂ² dans les matrices) et la proposition 4.5.3 (pour p premier, rigidité de rang 1 bornée sur toute la courbe). Aucune mention d'ordre d'annulation ni de puissance symbolique dans le texte lu.
- Kumar 2020 (Kumar et Volk, arXiv:2003.12938v2 ; ITCS 2021, puis ACM TOCT, doi:10.1145/3543685) [résumé seulement]. Sur tout corps assez grand, un polynôme non nul de degré poly(n) (au plus n³ selon l'extrait du moteur) s'annule sur les matrices somme d'une matrice de rang ≤ n/100 et d'une matrice à ≤ n²/100 entrées non nulles. Conjecture de Gesmundo et al. confirmée. Méthode : application polynomiale universelle de bas degré (Shpilka–Volkovich), puis polynôme annulateur par comptage de dimension.
- Dvir 2009 (Dvir, Kopparty, Saraf, Sudan, arXiv:0901.2529 ; FOCS 2009 ; version revue SIAM J. Comput. 42 (2013) [de mémoire]) [lu : ar5iv, section 2]. Définition 2 : dérivée de Hasse P^{(i)}, coefficient de Z^i dans P(X + Z). Définition 3 : mult(P, a) est le plus grand M tel que P^{(i)}(a) = 0 pour tout i de poids < M. Proposition 6 : mult(P ∘ Q, a) ≥ mult(P, Q(a)) · mult(Q − Q(a), a), donc mult(P ∘ Q, a) ≥ mult(P, Q(a)). Corollaire 7 : restriction à une droite. Lemme 8 (Schwartz–Zippel avec multiplicités) : F corps, P ∈ F[X_1, …, X_n] non nul de degré total ≤ d, S ⊆ F fini ; alors Σ_{a ∈ S^n} mult(P, a) ≤ d · |S|^{n−1}. Tout est valable sur un corps quelconque (dérivées de Hasse).

Courbes et rigidité. Aucune source trouvée ne borne le nombre de points où une courbe de bas degré rencontre une variété de matrices non rigides, ni n'étudie la rigidité d'une famille polynomiale à un paramètre au-delà de la courbe DFT de Gesmundo 2016 (qui donne une borne **supérieure** de rigidité sur la courbe, pas un comptage d'intersections).

## Traduction dans le problème

Notations. Pour un partage fixé, B_h est le bloc (lignes retenues) × S_h, c_h = min(nombre de lignes de B_h, |S_h|), et 𝔭_h = I_{d_h+1}(B_h) étendu à l'anneau K[X] de toutes les entrées. V = V(Σ_h 𝔭_h).

**Un seul partage : ce qui se déduit.**

1. 𝔭 = Σ_h 𝔭_h est premier. Chaque K[B_h]/I_{d_h+1}(B_h) est intègre sur tout corps, y compris après extension à la clôture algébrique ; le produit tensoriel sur K de telles algèbres géométriquement intègres, puis l'ajout des variables libres, reste intègre [de mémoire : fait standard ; je ne l'ai pas relu dans une source].
2. Hà 2020, théorème 3.4, par récurrence sur le nombre de blocs, plus le passage aux variables libres (extension plate de polynômes, qui commute aux puissances symboliques [de mémoire]) : 𝔭^{(m)} = Σ_{i_1 + … + i_H = m} ∏_h 𝔭_h^{(i_h)}. Sur tout corps.
3. Bruns 2003, proposition 2.2, sans hypothèse de caractéristique : 𝔭_h^{(i)} est engendré par les produits de mineurs δ_1 ⋯ δ_u de B_h avec Σ_j max(0, |δ_j| − d_h) ≥ i.
4. Donc 𝔭^{(m)} est engendré par les produits de mineurs pris dans les blocs, δ_1 ⋯ δ_u (δ_j mineur du bloc B_{h(j)}), tels que Σ_j max(0, |δ_j| − d_{h(j)}) ≥ m. C'est la réponse « les produits de mineurs par blocs engendrent I_t^{(m)} », sur tout corps.
5. Conséquence pour le degré. 𝔭^{(m)} est homogène. Si G ∈ 𝔭^{(m)} et G(E) ≠ 0, une composante homogène G_j de G vérifie G_j(E) ≠ 0, appartient à 𝔭^{(m)} et a un degré ≤ deg G : on peut supposer G homogène. Un élément homogène non nul de 𝔭^{(m)} a un degré au moins égal au plus petit degré d'un générateur, et chaque mineur δ de B_h rapporte au plus |δ| − d_h pour un degré |δ|, avec |δ|/(|δ| − d_h) ≥ c_h/(c_h − d_h). D'où α(𝔭^{(m)}) ≥ m · min_h c_h/(c_h − d_h), atteint (à l'arrondi près) par une puissance d'un mineur c_h × c_h du meilleur bloc. Avec Hà 2020, corollaire 3.8, et Kumar 2024, théorème 4.1 : α̂(𝔭) = min_h c_h/(c_h − d_h) (le second exige car 0 ou F-fini ; le calcul direct ci-dessus n'utilise que la proposition 2.2).
6. Le passage « ordre ≥ m le long de V » ↔ « G ∈ 𝔭^{(m)} » : le sens G ∈ 𝔭^{(m)} ⇒ ordre ≥ m en chaque point vient de Dao 2018, théorèmes 2.9 et 2.11 (tout corps) ; le sens inverse du théorème 2.12 (K-algèbre régulière de type fini, tout corps, intersection sur les points fermés). Sur un corps infini qui n'est pas algébriquement clos, les points rationnels de V sont denses (V est rationnelle) et l'ensemble {p : mult(G, p) ≥ m} est fermé (annulation des dérivées de Hasse d'ordre < m), donc « ordre ≥ m en chaque point rationnel » suffit [inférence, non relue dans une source].
7. Dvir 2009, proposition 6 : mult(G ∘ P, t) ≥ mult(G, P(t)) sur tout corps, ce qui donne Σ_t m_t ≤ deg(G ∘ P) ≤ R · deg G dès que G(E) ≠ 0.

Conclusion pour un seul point : **aucun G ne bat les produits de mineurs**. Pour m fixé, le plus petit degré d'un G qui s'annule à l'ordre ≥ m le long de V_t est atteint par un produit de mineurs par blocs, et le meilleur rapport est (c_h − d_h)/c_h, pris sur le meilleur bloc. Ce qui manque pour une déduction entièrement sourcée : seulement les deux faits standard marqués [de mémoire] aux étapes 1 et 2 (primalité du produit et passage aux variables libres) ; l'outil mathématique principal est lu.

**Plusieurs partages : ce que la littérature laisse ouvert.**

- La question devient : le plus petit degré d'un élément homogène de J = ∩_t 𝔭_t^{(m_t)} qui ne s'annule pas en E, ou, asymptotiquement, une constante de Waldschmidt pondérée pour plusieurs premiers 𝔭_t, chacun somme d'idéaux déterminantiels par blocs de partages différents.
- Ce qui se déduit des sources : la borne par point, α(J) ≥ max_t α(𝔭_t^{(m_t)}), et la borne générale des produits de mineurs (un mineur compte pour tous les t dont un bloc le contient). Les produits de mineurs donnent donc une borne supérieure sur α(J) et un programme linéaire naturel. Rien ne dit que J est engendré par des produits de mineurs.
- Cas où les produits de mineurs suffisent, par déduction : si tous les d_h valent 0, chaque 𝔭_t est un premier engendré par des variables (blocs nuls), 𝔭_t^{(m)} = 𝔭_t^m est monomial, et J, intersection d'idéaux monomiaux, est monomial ; il est donc engendré par des produits d'entrées (mineurs 1 × 1), et α̂ relève du programme linéaire de Bocci 2016. Hors de ce cas, aucune source.
- Piste de structure, non sourcée : J est stable par le tore des mises à l'échelle des lignes et des colonnes, et par le groupe des opérations sur les colonnes à l'intérieur des atomes du raffinement commun des partages (et sur les lignes si les blocs partagent les mêmes lignes). Ce groupe est bien plus petit que pour un seul partage, ce qui laisse de la place à des éléments qui ne sont pas des produits de mineurs, comme pour les points gras, où les produits de formes linéaires ne réalisent pas en général la constante de Waldschmidt.
- Côté rigidité, Gesmundo 2016 (proposition 1.6.1) décrit les équations d'une composante d'une variété de rigidité comme des combinaisons Σ Δ·Q de mineurs ; c'est l'analogue d'un seul « partage » (un seul support S), sans ordre d'annulation.

## Ce qui n'a pas été trouvé

- Le texte de De Concini 1980 et du livre Bruns 1988 : pas d'accès (zbMATH refusé, Springer derrière authentification, pas de PDF ouvert par règle). Le numéro du théorème de Bruns 1988 sur I_t^{(k)} n'est pas vérifié.
- Aucun résultat sur ∩_t I_t^{(m_t)} pour des idéaux déterminantiels de sous-matrices différentes, sur une constante de Waldschmidt à plusieurs idéaux déterminantiels, ni sur les puissances symboliques des idéaux « de blocs » au-delà d'un seul partage.
- Aucun comptage des points de rencontre d'une courbe de bas degré avec une variété de matrices non rigides ; aucune étude de la rigidité d'une famille polynomiale à un paramètre, hormis la courbe DFT de Gesmundo 2016.
- Aucun usage d'ordre d'annulation ou de puissance symbolique dans les textes de rigidité lus (Gesmundo 2016 lu en partie ; Kumar 2014 et Kumar 2020 en résumé seulement).
- Le survol Bruns 2003 (math/0302058) n'a été lu que sur ses 100 000 premiers caractères ; l'idéal initial des puissances symboliques (section 5) n'a pas été lu.

## Références

- Bruns 1988 — Winfried Bruns et Udo Vetter, *Determinantal Rings*, Lecture Notes in Mathematics 1327, Springer, 1988, doi:10.1007/BFb0080378 — [de mémoire] pour le contenu ; données du livre par le moteur.
- Bruns 1998 — Winfried Bruns et Aldo Conca, « KRS and powers of determinantal ideals », Compositio Math. 111 (1998), 111–122 — [résumé seulement].
- Bruns 2003 — Winfried Bruns et Aldo Conca, « Gröbner bases and determinantal ideals », arXiv:math/0302058v3 (2003) — [lu : ar5iv, section 2, prop. 2.2, cor. 2.3, th. 2.4, rem. 2.6, prop. 2.7].
- Bruns 2003b — Winfried Bruns et Aldo Conca, « Gröbner bases, initial ideals and initial algebras », arXiv:math/0308102 (2003) — [lu : ar5iv, introduction seulement ; sans énoncé utile ici].
- De Concini 1980 — Corrado De Concini, David Eisenbud et Claudio Procesi, « Young diagrams and determinantal varieties », Invent. Math. 56 (1980), 129–165, doi:10.1007/BF01392548 — [résumé seulement : notice EuDML].
- Hà 2020 — Huy Tài Hà, Dang Hop Nguyen, Ngô Viêt Trung et Tran Nam Trung, « Symbolic powers of sums of ideals », Math. Z. 294 (2020), 1499–1520, doi:10.1007/s00209-019-02323-8, arXiv:1702.01766 — [lu : ar5iv, th. 3.4, cor. 3.8].
- Bocci 2016 — C. Bocci, S. Cooper, E. Guardo, B. Harbourne, M. Janssen, U. Nagel, A. Seceleanu, A. Van Tuyl et T. Vu, « The Waldschmidt constant for squarefree monomial ideals », J. Algebraic Combin. (2016), arXiv:1508.00477 — [résumé seulement].
- Dao 2018 — Hailong Dao, Alessandro De Stefani, Eloísa Grifo, Craig Huneke et Luis Núñez-Betancourt, « Symbolic powers of ideals », arXiv:1708.03010 (2017), paru en 2018 — [lu : ar5iv, th. 2.9, 2.11, 2.12, prop. 2.14, déf. 2.24].
- Zariski 1949 — Oscar Zariski, « A fundamental lemma from the theory of holomorphic functions on an algebraic variety », Ann. Mat. Pura Appl. 29 (1949) — [de mémoire ; cité par Dao 2018].
- Eisenbud 1979 — David Eisenbud et Melvin Hochster, « A Nullstellensatz with nilpotents and Zariski's main lemma on holomorphic functions », J. Algebra 58 (1979) — [de mémoire ; cité par Dao 2018].
- Kumar 2024 — Arvind Kumar et Vivek Mukundan, « Symbolic powers of classical varieties », arXiv:2402.18693v2 (2024, révisé 2025) — [lu : arxiv.org/html, th. 4.1].
- Bisui 2026 — Sankhaneel Bisui, Aryaman Maithani, Kesavan Mohana Sundaram, Alexandra Seceleanu et Stephen Stern, « Symbolic powers and asymptotic invariants of invariant ideals in determinantal rings », arXiv:2611.19607v1 (2026) — [lu : arxiv.org/html, cadre, th. 1.0.1, 3.6.1, 4.2.1, 6.0.1].
- Bisui 2026b — Sankhaneel Bisui et Alexandra Seceleanu, « Symbolic powers and asymptotic invariants of GL-invariant ideals », arXiv:2609.03131 (2026) — [résumé seulement : extrait du moteur].
- De Stefani 2021 — Alessandro De Stefani, Jonathan Montaño et Luis Núñez-Betancourt, « Blowup algebras of determinantal ideals in prime characteristic », arXiv:2109.00592v4 (2021, version finale 2024) — [résumé seulement].
- Montaño 2020 — Jonathan Montaño et Luis Núñez-Betancourt, « Symbolic powers of determinantal ideals in prime characteristic », arXiv:2004.03831 (retirée) — [résumé seulement].
- De Stefani 2023 — A. De Stefani, J. Montaño, L. Núñez-Betancourt, L. Seccia et M. Varbaro, « Ladder determinantal varieties and their symbolic blowups », arXiv:2305.18167v2 (2023, révisé 2026) — [résumé seulement].
- Kumar 2014 — Abhinav Kumar, Satyanarayana V. Lokam, Vijay M. Patankar et Jayalal Sarma M. N., « Using elimination theory to construct rigid matrices », Comput. Complexity 23 (2014), 531–563, doi:10.1007/s00037-013-0061-0, arXiv:0910.5301 — [résumé seulement].
- Gesmundo 2016 — Fulvio Gesmundo, Jonathan Hauenstein, Christian Ikenmeyer et J. M. Landsberg, « Complexity of linear circuits and geometry », arXiv:1310.1362v2, Found. Comput. Math. — [lu : ar5iv, sections 1.3, 1.6, 2.1, 3.4, 4.5 ; parution de mémoire].
- Kumar 2020 — Mrinal Kumar et Ben Lee Volk, « A polynomial degree bound on equations of non-rigid matrices and small linear circuits », arXiv:2003.12938v2 (2020) ; ITCS 2021 ; ACM TOCT, doi:10.1145/3543685 — [résumé seulement].
- Dvir 2009 — Zeev Dvir, Swastik Kopparty, Shubhangi Saraf et Madhu Sudan, « Extensions to the method of multiplicities, with applications to Kakeya sets and mergers », FOCS 2009, arXiv:0901.2529 — [lu : ar5iv, déf. 2 et 3, prop. 6, cor. 7, lemme 8] ; déjà dans la bibliographie (BIB-08132).
- Dvir 2020 — Zeev Dvir et Allen Liu, « Fourier and circulant matrices are not rigid », Theory of Computing 16 (2020) — déjà dans la bibliographie (BIB-02135) ; cité ici seulement dans « Ce que le carnet savait déjà ».
