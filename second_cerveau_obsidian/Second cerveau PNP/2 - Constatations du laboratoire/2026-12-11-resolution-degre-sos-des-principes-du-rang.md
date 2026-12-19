---
aliases:
  - "Résolution · Quel degré faut-il pour prouver qu'une matrice de grand rang ne passe pas par un goulot étroit ?"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-resolution-degre-sos-des-principes-du-rang.md"
---

# Résolution · Quel degré faut-il pour prouver qu'une matrice de grand rang ne passe pas par un goulot étroit ?

Statut — Prépublication arXiv:2611.05250v1 (Kunisky et Yu, déposée le 3 novembre 2026, datée du 4 novembre 2026 sur la page de titre), non relue par des pairs à notre connaissance. Lu en entier le 11 décembre 2026 dans la version v1 (texte extrait par Ghostscript, 39 pages numérotées), par un lecteur (agent Claude Opus) ; PDF téléchargé avec l'accord de l'auteur du carnet (« Oui, télécharge-les »). Aucun contradicteur. Cette fiche sert à l'étape 0 du cadrage T2, question candidate (a).  
Relevé — 2026-12-11  
Mots-clés — sommes de carrés, degré de réfutation, Positivstellensatz, Nullstellensatz, principe du rang faible, principe de la trame serrée, principe d'inversion, principe d'orthogonalité, principe des tiroirs faible, Oddtown, pseudo-espérance, témoin dual, idéaux de Lovász–Saks–Schrijver, variété déterminantielle, certificat déterminantiel, cofacteurs, rang de signe, rigidité matricielle, programmes de branchement algébriques non commutatifs, rang CP tensoriel, propriété archimédienne, norme de Frobenius, polynômes de Tchebychev, calcul polynomial, PCR, preuves assistées par modèles  
Concepts — borne, transfert, modele, verification  
Repasse — 2026-12-11, lecteur de l'étape 0 T2 (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Pour prouver avec des carrés de polynômes qu'une matrice de grand rang ne se factorise pas à travers un goulot étroit, de quel degré a-t-on besoin ?** D'un degré exactement 2r + 2, où r est la largeur du goulot. Les équations disent XYᵀ = A, avec X et Y à r colonnes et A de rang au moins r + 1, sur les réels. Un certificat de degré 2r + 2 existe et n'utilise même aucun carré : c'est un certificat du Nullstellensatz. Aucun certificat par sommes de carrés de degré 2r + 1 n'existe.

**Pourquoi des principes voisins sont-ils si faciles ?** Quand on impose X = Y (trame serrée, XXᵀ = Iₙ), le degré 4 suffit, et il suffit aussi pour le principe des tiroirs faible, qui s'y ramène. Les auteurs l'expliquent par une borne de norme implicite : XXᵀ = Iₙ fixe ‖X‖²_F = n, alors que XYᵀ = Iₙ ne borne rien en degré 2. Ajouter à la main une borne ‖X‖²_F + ‖Y‖²_F ≤ B fait tomber le degré quand B est proche de 2n, mais pas quand B est assez grand.

**Que dit l'article sur le degré du Nullstellensatz sur ℂ et sur les tenseurs, utiles à l'annonce de Xie 2026 ?** Il ne parle ni de ℂ, ni de rang limite, ni du tenseur W. Pour les matrices et r = 2, il donne le degré 6 en sommes de carrés, atteint par un certificat du Nullstellensatz. `[Inférence du lecteur]` Son cas de base fournit aussi un minorant du Nullstellensatz sans positivité, qui donne le degré 6 sur ℂ. Pour les tenseurs d'ordre au moins 3, son minorant n'atteint pas, pour deux termes, plus d'un degré au-dessus du minorant trivial.

## En mots simples

Une matrice de rang r + 1 ne peut pas s'écrire comme le produit de deux matrices qui passent par r colonnes seulement. Un étudiant le démontre avec un déterminant. L'article mesure ce que coûte ce raisonnement à un système de preuve qui n'a droit qu'à des identités polynomiales et à des carrés.

Le coût est exact : degré 2r + 2. Le déterminant de taille r + 1 donne le certificat, en remplaçant une colonne à la fois. Pour le minorant, deux pièces suffisent. Un témoin linéaire, qui ignore les carrés, interdit à la constante de sortir en bas degré. Puis un argument de descente traite les carrés. Il faut des variables réelles et libres : une somme de carrés réels ne vaut zéro que si chaque carré vaut zéro. Le degré exact se lit sur la géométrie réelle des paires de matrices dont le produit est nul. La preuve ne construit pas la contrepartie : elle montre que tout certificat de degré minimal pourrait encore être raccourci.

Le contraste est frappant. Si l'on impose aux deux facteurs d'être égaux, quatre degrés suffisent, et le principe des tiroirs, qui en est un cas particulier, devient facile aussi. Le principe du rang est donc vraiment plus dur que le principe des tiroirs pour ce système, alors qu'il le contient.

## Ce qui a débloqué

- **Familles** — algébrisation, contradiction
- **Sphère de départ** — logique et preuve (complexité des preuves : degré des réfutations par sommes de carrés sur ℝ)
- **Transformation** — remplacer « il n'existe pas de certificat de degré 2r » par une question d'appartenance à un idéal : un polynôme de degré au plus d qui s'annule sur le lieu réel Z_d = {XYᵀ = 0, rg X + rg Y ≤ d} est-il une combinaison des (XYᵀ)_ij à multiplicateurs de degré au plus d − 2 ? Une réponse positive permet de faire baisser le degré de la partie « carrés » d'un certificat minimal, jusqu'à l'absurde.
- **Sphère d’accueil** — algèbre (idéaux bilinéaires de Lovász–Saks–Schrijver et leur primalité, sections de variétés déterminantielles, paramétrage rationnel)
- **Outil** — une forme linéaire L_q à coefficients rationnels, (q − |S|)!/q! sur les monômes appariés, qui vérifie L_q[h·(UVᵀ)_ij] = δ_ij·L_q[h] pour deg h ≤ 2q − 2 ; elle tue toute écriture d'une constante non nulle en bas degré. S'y ajoute la primalité de l'idéal engendré par les (XYᵀ)_ij sur |I| + |J| ≤ r lignes (Conca 2019) — ancrage : « Un témoin linéaire, qui ignore les carrés, interdit à la constante de sortir en bas degré. »
- **Hypothèse qui rend l’outil applicable** — variables réelles sans axiomes booléens ; une somme de carrés réels nulle en un point force chaque carré à s'y annuler ; les points réels de Z_d sont assez nombreux (rotation orthogonale qui sépare les espaces lignes, ouvert non vide de solutions réelles) ; la parité (X, Y) ↦ (−X, −Y) laisse les équations invariantes — ancrage : « Il faut des variables réelles et libres : une somme de carrés réels ne vaut zéro que si chaque carré vaut zéro. »
- **Forme d’obstacle levé** — les auteurs savaient construire une pseudo-espérance explicite au degré 4 seulement ; la descente sur le degré minimal de la partie « carrés » remplace la construction explicite à tout degré — ancrage : « La preuve ne construit pas la contrepartie : elle montre que tout certificat de degré minimal pourrait encore être raccourci. »
- **Ce que l’outil ne donne pas** — aucune borne de taille ; rien pour le codage booléen (degré au plus 8 avec x² = x) ni sur les corps finis ; aucun énoncé sur le Nullstellensatz sur ℂ, ni sur le calcul polynomial ; pour les tenseurs, en sommes de carrés seulement, un minorant faible qui ne distingue pas les tenseurs entre eux ; une borne B(n, r) non explicite dans le théorème 2.9
- **Rapport aux barrières** — relativisation : sans objet (borne de degré dans un seul système, pour une famille fixée ; les auteurs n'en parlent pas) ; preuves naturelles : sans objet (même raison) ; algébrisation : sans objet (même raison)

## Définitions exactes

- **Réfutation SoS de degré D** (définition 1.1). Une identité −1 = g + Σᵢ hᵢpᵢ avec deg(hᵢpᵢ) ≤ D et g somme de carrés de degré au plus D. Le degré est le **degré total, multiplicateurs compris**. Toutes les variables sont réelles ; les contraintes booléennes ne sont imposées que si c'est dit.
- **Preuve SoS d'un système T à partir de S** (définition 1.2). Σ (1 + kᵢ)qᵢ² + g = Σ hᵢpᵢ, avec kᵢ et g sommes de carrés, tous les termes de degré au plus D.
- **WRankⁿ_r(A)** (définition 1.3). X, Y matrices n × r d'indéterminées réelles, A ∈ ℝ^{n×n} de rang au moins r + 1 : le système XYᵀ = A est insatisfaisable.
- **Invₙ** (définition 1.4). X, Y de taille n × n : XYᵀ = Iₙ ⇒ YᵀX = Iₙ.
- **TFrameⁿ_r** (définition 1.5). X de taille n × r, n > r : XXᵀ = Iₙ est insatisfaisable. C'est l'analogue réel du principe Oddtown sur 𝔽₂ (remarque 1.6, d'après Bonet 1995).
- **Orthogₙ** (définition 1.7). XXᵀ = Iₙ ⇒ XᵀX = Iₙ.
- **WPHPⁿ_r** (définition 1.8). X_ij² = X_ij, X_ij·X_kj = 0 pour i < k, Σⱼ X_ij = 1.
- **Lieu des zéros de rang borné** (équation 1). Z_d = {(X, Y) ∈ ℝ^{n×r} × ℝ^{n×r} : XYᵀ = 0, rg X + rg Y ≤ d}.
- **NormWRankⁿ'ᴮ_r(A)** (définition 2.5). XYᵀ = A et ‖X‖²_F + ‖Y‖²_F + t² = B, avec une variable réelle t de plus.
- **Propriété archimédienne** (section 2.2). C − ‖x‖² = σ + Σᵢ hᵢpᵢ pour une constante C > 0 et une somme de carrés σ : toutes les solutions sont dans une boule.

## Les énoncés

Énoncés reformulés à partir du texte ; les formules des théorèmes 2.6 et du corollaire 2.21 sont abîmées dans l'extraction et reconstituées à partir de deux passages concordants (voir « Non vérifié »).

- **Théorème 2.1 (principe du rang faible).** Pour n > r ≥ 1 et A ∈ ℝ^{n×n} de rang au moins r + 1, WRankⁿ_r(A) a une preuve SoS de degré 2r + 2 et n'en a aucune de degré au plus 2r + 1. Le certificat de degré 2r + 2 est un certificat du Nullstellensatz (section 4.1).
- **Théorème 2.2 (trame serrée).** Pour n > r ≥ 1, TFrameⁿ_r a une preuve SoS de degré 4. Par la proposition 1.10, WPHPⁿ_r aussi.
- **Théorème 2.3 (inversion).** Pour n ≥ 1, Invₙ a une preuve SoS de degré 2n + 2 et aucune de degré au plus 2n + 1.
- **Théorème 2.4 (orthogonalité).** Pour n ≥ 1, Orthogₙ a une preuve SoS de degré 4.
- **Réductions** (propositions 1.10 à 1.12). ⊢_D WRankⁿ_r(A) ⇒ ⊢_D WRankⁿ_r(Iₙ) ⇒ ⊢_D TFrameⁿ_r ⇒ ⊢_D WPHPⁿ_r ; ⊢_D Invₙ ⇒ ⊢_D Orthogₙ ; pour r ≥ 2 et D ≥ 4, ⊢_D Inv_r ⇒ ⊢_D WRank^{r+1}_r(I_{r+1}).
- **Remarque 1.9 (codage booléen).** Avec X² = X et Y² = Y en plus, XYᵀ = Iₙ a une réfutation SoS de degré au plus 8, indépendamment de n et r. Les bornes sur 𝔽₂ portent sur d'autres systèmes, la multiplication y étant calculée modulo 2.
- **Théorème 2.6 (borne de norme serrée).** Pour n > r ≥ 1, B > 2n et D ≥ 1 avec (n − r)·sinh²((2D − 1)·arcsinh(2/√(B − 2n))) > (B − 2n)/4, NormWRankⁿ'ᴮ_r(Iₙ) a une preuve SoS de degré 4D.
- **Corollaire 2.7.** Pour C > 2 fixé et 2n < B < Cn, une preuve existe en degré O_C(√n·log n). Si r = ω(√n·log n) et B = O(n), c'est o(r).
- **Remarque 2.8.** Pour B = 2n, la réfutation de degré 4 de XXᵀ = Iₙ s'adapte.
- **Théorème 2.9 (borne de norme large).** Il existe B = B(n, r) assez grand tel que NormWRankⁿ'ᴮ_r(Iₙ) n'ait aucune preuve SoS de degré au plus 2r + 1.
- **Corollaire 2.12 (rang de signe).** Pour S ∈ {±1}^{n×n} de rang de signe au moins r + 1, le système S_ij·Σₖ X_ik Y_jk = 1 + Z_ij² n'a pas de réfutation SoS de degré au plus 2r + 1.
- **Corollaire 2.15 (rigidité).** Si R_A(r) > s, le codage Rigid^s_r(A) (XYᵀ + E = A, E_ij(1 − Z_ij) = 0, Z_ij² = Z_ij, Σ Z_ij = s − t²) n'a pas de réfutation SoS de degré au plus 2r + 1.
- **Corollaire 2.18 (programmes de branchement).** Pour tout polynôme non commutatif homogène f de degré ℓ, le codage récursif ncABP(f, r) de Garlík 2026a (définition 8.6) n'a pas de réfutation SoS de degré au plus r + 1.
- **Corollaire 2.21 (rang CP).** Pour d ≥ 3, r ≥ 1 et un tenseur réel T de taille n₁ × ⋯ × n_d (n₁ ≥ ⋯ ≥ n_d) de rang CP réel au moins r + 1, le système Σᵢ Πₜ V^{(t)}_{aₜ,i} = T_{a₁…a_d} n'a pas de réfutation SoS de degré au plus max_{2≤ℓ≤d} ⌊(r/N_ℓ)^{1/(ℓ−1)}⌋ + (d − ℓ) + 1, avec N_ℓ = Π_{j=ℓ+1}^{d} n_j.

## Comment la preuve marche

1. **Majorant, par un déterminant** (section 4.1). On choisit une sous-matrice inversible B = A_{I,J} de taille k = r + 1 et l'on pose M = X_{I,[r]}Y_{J,[r]}ᵀ. Comme M est le produit d'une matrice k × r par une matrice r × k, det M = 0 identiquement. Les auteurs n'invoquent pas Cauchy–Binet par son nom : ils n'utilisent que ce fait. On passe de B à M une colonne à la fois, M^{(j)} ayant ses j premières colonnes prises dans M. Le développement selon la colonne j donne det M^{(j)} − det M^{(j−1)} = Σᵢ H_ij(M_ij − B_ij), où les cofacteurs H_ij sont de degré au plus 2r. En sommant, −det B = Σ H_ij(M_ij − B_ij), et l'on divise par det B ≠ 0 : certificat du Nullstellensatz de degré 2r + 2, sans aucun carré.
2. **Réduction et parité.** On se ramène à A = Iₙ par X ↦ AX, puisque (AX)Yᵀ − A = A(XYᵀ − Iₙ). La moyenne du certificat en (X, Y) et en (−X, −Y) tue les composantes impaires : un certificat de degré 2r + 1 devient un certificat de degré 2r, à multiplicateurs de degré au plus 2r − 2.
3. **Le témoin sans positivité** (proposition 4.1). Pour U, V de taille n × q, L_q vaut ((q − |S|)!/q!)·Π_{a∈S} δ_{iₐjₐ} sur les monômes Π_{a∈S} U_{iₐ,a}V_{jₐ,a}, et zéro ailleurs. Il vérifie L_q[h·(UVᵀ)_ij] = δ_ij L_q[h] pour deg h ≤ 2q − 2. Les auteurs le présentent comme un « dual witness ruling out low-degree Nullstellensatz refutations » (p. 12). On en déduit que, si f de degré au plus 2d s'écrit Σ h_ij((XYᵀ)_ij − δ_ij) avec deg h_ij ≤ 2r − 2, alors f^{[2d]} s'annule sur Z_d. En un point réel de Z_d, une matrice orthogonale O sépare les espaces lignes de X et de Y, orthogonaux puisque XYᵀ = 0, et laisse un bloc libre de q = r − rg X − rg Y ≥ r − d colonnes. L'extraction des coefficients ramène au cas d'une constante, que L_q tue.
4. **L'appartenance à l'idéal** (proposition 4.2). Un polynôme de degré au plus d qui s'annule sur Z_d est une combinaison des (XYᵀ)_ij à multiplicateurs de degré au plus d − 2. On découpe f par degrés dans chaque ligne. Chaque morceau ne touche que |I| + |J| ≤ d ≤ r lignes, et toute solution réelle du sous-système s'étend à Z_d. L'idéal engendré par ces (XYᵀ)_ij est premier (Conca 2019, théorème 8.6(3), graphe biparti complet K_{|I|,|J|}). Un paramétrage rationnel de dénominateur Δ = det X_{I,C} donne Δᴺ·F dans l'idéal. Comme Δ n'y est pas, F y est.
5. **La descente.** On choisit un certificat de degré 2r dont la partie « carrés » g = Σ q_α² a le plus petit degré 2d. Si d = 0, c'est un certificat du Nullstellensatz, et L_r l'interdit. Si d ≥ 1, la composante de degré 2d de f = 1 + Σ q_α² est Σ (q_α^{[d]})². Elle s'annule sur Z_d par l'étape 3. Ce sont des carrés de réels, donc chaque q_α^{[d]} s'annule sur Z_d. **C'est ici que sert la positivité réelle.** Par l'étape 4, q_α^{[d]} est dans l'idéal. On réécrit chaque carré avec q̂_α + Σᵢ h_{α,i,i}, de degré au plus d − 1, ce qui contredit la minimalité de d.
6. **Trame serrée et orthogonalité** (lemme 5.1). La cyclicité de la trace donne Σ_{r×r}((XᵀX)_ij − δ_ij)² − r = Σ_{n×n}((XXᵀ)_ij − δ_ij)² − n. D'où −1 = (1/(n − r))·[Σ((XᵀX) − I_r)²_ij − Σ((XXᵀ) − Iₙ)²_ij], réfutation de degré 4 ; avec r = n, la même identité prouve Orthogₙ.
7. **Inversion.** Le minorant vient de la proposition 1.12 et du théorème 2.1 ; le cas n = 1 se vérifie à la main (degré 4). Pour le majorant, la matrice bordée M = [XYᵀ, Xu ; vᵀYᵀ, vᵀu] se factorise par n colonnes, donc det M = 0. Le même télescopage vers B = [Iₙ, Xu ; vᵀYᵀ, vᵀu], de déterminant vᵀu − vᵀYᵀXu, donne vᵀ(YᵀX − Iₙ)u comme combinaison des (XYᵀ)_ij − δ_ij à cofacteurs de degré au plus 2n − 2. Avec u = e_b et v = e_a, on élève au carré et l'on somme : degré 2n + 2.
8. **Borne de norme.** Avec U = (X + Y)/2 et V = (X − Y)/2, on a UUᵀ − Iₙ ≡ VVᵀ et (B − 2n)/4 − ‖V‖²_F ≡ t²/4 modulo les équations. Le lemme 6.1, tr f(ZᵀZ) = tr f(ZZᵀ) − (n − r)f(0), et un polynôme p(z) = √z·T_{2D−1}(√z·2/√(B − 2n)) bâti sur Tchebychev et l'équation de Pell donnent l'identité (10). Pour le théorème 2.9, une pseudo-espérance de degré 2r, sans construction explicite et indépendante de B, existe (proposition 6.4, par l'alternative des inégalités matricielles linéaires de Vandenberghe 2004, exemple 5.14). Elle vérifie Ẽ[(‖X‖² + ‖Y‖²)f²] ≤ C·Ẽ[f²], et tout B ≥ C convient.
9. **Applications par substitution.** Z = 0 ramène le rang de signe à XYᵀ = S. Z = E = 0 et t = √s ramènent la rigidité à XYᵀ = A. Pour les programmes de branchement, une substitution de degré 2 dans le programme « brut » de Garlík 2026a (théorème 8.2) transforme une réfutation de degré D en réfutation de XYᵀ = I_N de degré 2D − 1, d'où D ≥ r + 2. Pour le rang CP, on fixe les facteurs d'indice t > ℓ à des symboles de Kronecker, ce qui retire d − ℓ au degré. On regroupe ensuite les colonnes en (b, α) ∈ [N_ℓ] × [R]^{ℓ−1} avec N_ℓR^{ℓ−1} ≤ r, puis un télescopage ramène au programme de branchement de largeur R.

**Rôle des modèles.** Selon la section 1.4, le degré 4 et sa pseudo-espérance explicite viennent des auteurs. La preuve à tout degré a été obtenue par GPT-5.6 Sol Pro, dans le langage de la géométrie algébrique, puis simplifiée par les auteurs. La méthode du théorème 2.6 et la pseudo-espérance du théorème 2.9 ont été proposées par GPT-6 Astra Ultra.

## Ce que les auteurs laissent ouvert

L'article n'a pas de liste formelle. Il laisse :
- l'étude du compromis quantitatif entre le rayon archimédien et le degré, qu'ils présentent comme une direction de recherche (p. 7). Ils n'en connaissent pas de traitement rigoureux antérieur et citent des observations numériques (Henrion 2005, Schweighofer 2006) ;
- une pseudo-espérance explicite de degré supérieur à 4 pour le principe du rang : ils l'ont cherchée sans succès ;
- la valeur explicite de B(n, r) dans le théorème 2.9 ;
- tacitement, le degré exact en calcul polynomial, les corps finis et les tenseurs au-delà du minorant du corollaire 2.21.

## Ce que cela donne pour la route des preuves

`[Inférence du lecteur]`
- **L'ordre 2 de la question (a) est réglé, à la convention de degré près.** À l'ordre 2, la décomposition en deux termes d'une matrice A = a₁⊗b₁ + a₂⊗b₂ est XYᵀ = A avec r = 2. Écrire XY plutôt que XYᵀ renomme seulement Y. Le codage exact de Xie 2026 reste à lire.
  - **Sur ℝ.** Un certificat du Nullstellensatz est un certificat SoS sans carré (l'article le dit p. 11). Le degré du Nullstellensatz réel vaut donc exactement 6 pour toute matrice réelle de rang au moins 3.
  - **Sur ℂ, pour A réelle.** Les parties réelles d'un certificat complexe forment un certificat réel de même degré, puisque les équations sont réelles. Le degré complexe vaut donc 6 aussi.
  - **Pour A complexe.** Le témoin L_r est à coefficients rationnels et n'utilise aucune positivité. Avec la parité et la substitution X ↦ AX, il donne un minorant 6 pour le Nullstellensatz sur tout corps de caractéristique nulle, et sur 𝔽_p dès que p > r et p ≠ 2. Le certificat déterminantiel a, lui, des coefficients entiers, au facteur 1/det B près. Il vaut donc sur tout corps où une sous-matrice de taille 3 de A est inversible.
  - **Rectangulaire.** Une matrice n₁ × n₂ se complète par des zéros. Une réfutation du cas rectangulaire est aussi une réfutation du cas complété, car c'est un sous-système. Le minorant passe donc au cas rectangulaire.
  - **Conséquence.** Si Xie compte le degré comme Kunisky, multiplicateurs compris, sa valeur 3n = 6 coïncide à l'ordre 2 pour toute matrice de rang au moins 3. S'il compte le degré des seuls multiplicateurs, sa valeur correspondrait à 4 ici, et non à 6. Il faut le vérifier dans Xie 2026 avant de figer l'énoncé.
- **L'ordre 2 ne teste pas le rang limite.** Pour les matrices, le rang limite égale le rang. Le premier cas informatif de (a) est l'ordre 3. L'ordre 2 sert à **étalonner** le solveur exact : il doit retrouver 6 sur une matrice 3 × 3 de rang 3, sur ℚ et modulo p ≥ 3. Le cas p = 2 n'est couvert ni par l'article ni par l'inférence ci-dessus.
- **Ce que le corollaire 2.21 dit à l'ordre 3 et au-delà, pour deux termes.** Pour un tenseur 2 × 2 × 2 de rang CP réel au moins 3, avec ℓ = 2, N₂ = 2 et R = 1, il n'existe pas de réfutation SoS de degré au plus 3. Le degré requis est donc au moins 4, contre 9 annoncé par Xie à l'ordre 3. Pour d ≥ 4 et des dimensions au moins 2, le maximum vaut d − 1. C'est le minorant trivial, puisque chaque équation est de degré d. Le minorant ne dépend pas du tenseur, au-delà de l'insatisfaisabilité : il est le même pour le tenseur unité et pour W. Il est compatible avec 3n, mais ne l'éprouve pas, et il ne vaut que pour SoS sur ℝ.
- **Un gabarit pour (a).** Le témoin L_q est une « pseudo-espérance sans positivité » qui symétrise sur les indices de colonnes. Un minorant du Nullstellensatz pour les équations Σᵢ Πₜ V^{(t)}_{aₜ,i} = T demanderait un analogue pour les produits d'ordre d. C'est une piste de méthode pour le contradicteur de (a), pas un résultat.
- **Le rang sort du principe des tiroirs, en sommes de carrés.** Le principe des tiroirs faible a une réfutation de degré 4, alors que le principe du rang, qui se spécialise en lui, en demande 2r + 2. Cela confirme, pour ce système, la lecture du cadrage T2 selon laquelle le rang va plus loin que les tiroirs. La dureté tient toutefois aux variables réelles libres : avec x² = x, le degré 8 suffit.
- **Les deux « Weak Rank Principle » du cadrage.** Kunisky et Yu présentent les bornes de Garlík 2026a comme des bornes pour trois codages du même principe (algébrique, couplage parfait, « bamboo-tree »), sur 𝔽₂. XY = A avec des matrices m × n et n × m, contre XYᵀ = A avec deux matrices n × r : c'est une transposition de Y. La différence porte sur le corps et le codage, pas sur le principe. La ligne « Non vérifié » du cadrage et la remarque du CSV d'attente (« homonyme distinct ») sont à reformuler.

## Travaux antérieurs employés

Conca 2019 (primalité des idéaux de Lovász–Saks–Schrijver, théorème 8.6(3) : pièce maîtresse de la proposition 4.2) ; Galesi 2023 (degré PC au moins r/2 + 1 pour WRankⁿ_r(Iₙ) sur tout corps, avec ou sans axiomes booléens, théorème 3.4 ; n/2 + 1 pour l'inversion avec axiomes booléens, corollaire 3.5 ; par réduction du principe des tiroirs fonctionnel et Razborov 1998) ; Garlík 2026a (bornes exponentielles de taille en PCR sur 𝔽₂ pour trois codages du principe du rang faible ; codage récursif des programmes de branchement, définition 8.6 et théorème 8.2) ; Garlík 2026b (principe du rang tensoriel, bornes de taille PCR sur 𝔽₂ pour des tenseurs diagonaux) ; Razborov 1998 ; Grigoriev 2002 (système SoS) ; Stengle 1974 (Positivstellensatz) ; Putinar 1993 ; Laurent 2009 ; Barak 2014 ; Pitassi 2016 ; Bonet 1995 (Oddtown) ; Henrion 2005 ; Schweighofer 2006 ; Vandenberghe 2004 (exemple 5.14). Tous sont cités d'après l'article `[non lus]`.

## Ce que le carnet savait déjà

Requêtes tapées le 11 décembre 2026.
- `mots_sens.py -k 10`, trois questions :
  - « degré des sommes de carrés pour le principe du rang : une matrice de grand rang ne s'écrit pas comme produit de facteurs étroits ». Au rang 1 vient la section « Le pivot : le principe du rang » du [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|cadrage T2]]. Suivent l'ETH vue comme permanent creux, les schémas à produit de clauses, les [[1 - Fiches de fond/16-coupures-affines|coupures affines]], la parité hors de AC⁰[p], la [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|fiche de Lu, Santhanam et Tzameret]] et les familles de veille 020 et 126.
  - « degré minimal d'un certificat du Nullstellensatz pour une décomposition de tenseur, rang tensoriel et rang limite ». Au rang 1 viennent les questions candidates du cadrage T2. Suivent la méthode polynomiale, la recommandation du [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|blocage du 6 décembre]], le cadrage T1, la piste T3 de la [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|route 3-SAT]] (rang de bord) et les familles 107 et 379.
  - « pseudo-espérance et borne inférieure de degré en sommes de carrés, propriété archimédienne et contrainte de norme ». Elle rend le cadrage T1, la famille 083, la ligne « Écartées » du blocage du 6 décembre (Lee 2015 sur le degré SoS et les relaxations semi-définies), les [[2 - Constatations du laboratoire/2026-11-29-formes-de-p-contre-np|formes de P contre NP]], les familles 292 et 330 et les [[1 - Fiches de fond/03-preuves-naturelles|preuves naturelles]]. Aucune fiche ne porte sur la propriété archimédienne.
- Par les mots, `rg -i` sur `fiches/` :
  - « kunisky », « weak rank » et « galesi » ne rendent que le cadrage T2 ; « galesi » rend aussi Bonet et Galesi 1999 dans la fiche « taille par la largeur ».
  - « sum-of-squares|sommes de carrés|pseudo-espérance » rend le blocage du 6 décembre, le cadrage T2, les problèmes à promesse, la taille par la largeur, deux familles de veille (095 et 269) et le [[2 - Constatations du laboratoire/2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee|blocage du 11 décembre sur la route 3-SAT]]. Ce dernier nomme la rigidité matricielle (Y3) et la non-semi-continuité de la rigidité (Kumar 2009).
- Lus en entier : le cadrage T2 et le blocage du 6 décembre. Lus en partie : les sections « Questions et réponses », « Ce qui manquait », « Témoin » et la ligne Y3 du blocage du 11 décembre sur la route 3-SAT, puis la section T3 du blocage du 7 décembre.
- **Bilan.** Le carnet connaissait l'article par son résumé : le degré 2r + 2 et le degré 2n + 2 de l'inversion figuraient dans le cadrage T2, avec le contrôle de cohérence 3n = 6. Il ne connaissait ni le degré 4 de la trame serrée et du principe des tiroirs, ni le témoin L_q, ni le fait que le majorant est un certificat du Nullstellensatz, ni les corollaires (rang de signe, rigidité, programmes de branchement, rang CP), ni la version archimédienne quantitative.

## Relations proposées à l'orchestration

| Cible | Libellé |
|---|---|
| `2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md` | précise le contrôle de cohérence de la question (a) : à l'ordre 2, le degré 6 est celui d'un certificat du Nullstellensatz, et le cas de base de la preuve le minore sans positivité |
| `2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md` | éclaire le témoin 2 : en sommes de carrés, le principe des tiroirs faible se réfute en degré 4, alors que le principe du rang qui le contient demande le degré 2r + 2 |
| `2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee.md` | relie la question de rigidité Y3 à une borne de degré : le codage polynomial de la rigidité exacte ne se réfute pas en sommes de carrés sous le degré 2r + 2 |

## Non vérifié

- **Formules abîmées dans l'extraction.** La condition du théorème 2.6 (sinh², arcsinh, 2/√(B − 2n)), la borne du corollaire 2.21 (partie entière de (r/N_ℓ)^{1/(ℓ−1)}) et le corollaire 2.7 sont reconstitués à partir de deux passages concordants, l'énoncé et la preuve. Ils sont à relire sur le PDF avant toute citation.
- **Les inférences du lecteur sur le Nullstellensatz.** Le degré 6 sur ℂ, sur un corps de caractéristique nulle ou sur 𝔽_p (p > r, p ≠ 2), et le passage au cas rectangulaire ne sont pas énoncés par les auteurs. Le calcul du témoin L_q en caractéristique p n'a pas été refait ligne à ligne.
- **La convention de degré de Xie 2026**, non lu : degré total ou degré des multiplicateurs.
- L'affirmation de la section 2.2 selon laquelle XYᵀ = Iₙ n'admet aucun certificat archimédien de degré 2 est donnée sans preuve dans le texte.
- Les détails de la proposition 4.1 (rotation orthogonale et extraction des coefficients) et le décompte 2(D − 2) + 3 = 2D − 1 du corollaire 2.18 n'ont pas été refaits.
- Le rang 3 de W et son rang CP réel ne sont pas dans l'article.
- **Bibliographie.** L'article donne les pages 4:1–4:40 pour Galesi 2023, le CSV d'attente 4:1–4:35. Le livre cité « Vandenberghe et Boyd » est couramment attribué dans l'ordre Boyd et Vandenberghe. Le PDF compte 41 pages pour 39 numérotées.
- Les preuves à tout degré viennent de modèles, puis ont été réécrites par les auteurs (section 1.4). Aucune relecture externe n'est connue.

## Sources

- D. Kunisky et X. Yu, « The sum-of-squares complexity of linear-algebraic principles », prépublication arXiv:2611.05250v1 [cs.CC], 3 novembre 2026, https://arxiv.org/abs/2611.05250 ; copie locale dans `bibliotheque/03-complexite-des-preuves/kunisky-yu-2026/` (hors git, SHA-256 6ce667c3…f4e6ad) `[lu]`. Texte extrait par Ghostscript.
- Xie 2026 (arXiv:2611.02186), cité pour la question (a) `[non lu]`.
- Les références de l'article, citées d'après lui `[non lu]`.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|Cadrage T2 · une famille difficile pour tous les crans : générateurs, principe du rang et formules diagonales]] (précise le contrôle de cohérence de la question (a) : à l'ordre 2, le degré 6 est celui d'un certificat du Nullstellensatz, et le cas de base de la preuve le minore sans positivité)
- éclaire : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (éclaire le témoin 2 : en sommes de carrés, le principe des tiroirs faible se réfute en degré 4, alors que le principe du rang qui le contient demande le degré 2r + 2)
- compare : [[2 - Constatations du laboratoire/2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee|Blocage · Entre n^{2/3} et n/√log n, quel argument peut encore trancher ?]] (relie la question de rigidité Y3 à une borne de degré : le codage polynomial de la rigidité exacte ne se réfute pas en sommes de carrés sous le degré 2r + 2)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-resolution-degre-sos-des-principes-du-rang.md`](../../../fiches/2026-12-11-resolution-degre-sos-des-principes-du-rang.md)
