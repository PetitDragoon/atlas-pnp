# CYC-0095 · Littérature

Statut — Dossier du bibliothécaire du cycle CYC-0095 (agent Claude Opus, contexte neuf). Sources relues sur la page elle-même : texte extrait du HTML d'arXiv ou d'ar5iv avec les formules prises dans leur code TeX (attribut `alttext` des balises MathML), sans outil qui résume. Les déductions sont marquées [déduit] ; elles ne sont ni critiquées ni auditées. Rédigé en deux temps : une limite d'usage a coupé le travail le 9 décembre au soir.
Relevé — 2026-12-09

## Questions et réponses

**Le dossier D du 9 décembre a-t-il bien lu le modèle de Dias et Lima ?** Oui pour l'essentiel. Relue mot à mot, la définition 5.1 est celle de l'énoncé du cycle. Il y a quatre écarts de détail, aucun ne change le modèle : l'ordre de Taylor du schéma du manuscrit est écrit ⌈3nR/|X|⌉ chez Dias et Lima, ⌊3nR/Q⌋ dans le manuscrit ; l'exposant de la proposition 4.1 est bien en s/√λ ; l'annexe C est un programme en clair, pas du base 64 ; et le coefficient propre du schéma par horaires n'est pas 1 − M₀[u,u] + M₀[u,u]·φ_{u,u}(T) en général.

**L'absorption à plusieurs lignes est-elle publiée ?** Non, d'après ce qui a été lu. Elle se déduit en trois lignes d'un fait classique sur les matrices de polynômes : si N(t) a le rang ρ, alors (T − t)^{k−ρ} divise det N. Ce fait se lit chez Wilkening et Yu 2008 (forme de Smith locale). Il donne : k occurrences de variables distinctes, étrangères et toutes dans un groupe de dimension d < k, ne le sont qu'en au plus ⌊kR/(k − d)⌋ points.

**Le schéma par horaires est-il un schéma du modèle, et son ρ_t vaut-il r·h·c ?** C'est un schéma du modèle, une fois les coordonnées auxiliaires remplacées par une matrice de substitution par copie. Mais ρ_t ≤ Σ_g min(h·c, |S_{t,g}|) ≤ min(r·h·c, n), souvent strictement : les planchers des cycles 89 et 93, écrits pour r·h·c, ne se lisent pas tels quels comme des planchers sur ρ_t.

## Ce que le carnet savait déjà

Requêtes lancées depuis la racine du projet, le 9 décembre 2026.

- `memoire.py mots "absorption lignes de mesure Dias Lima"` : aucune fiche ne contient tous les mots. En tête : `14-limites-compression`, le blocage du 7 décembre (`2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant`), `11-sat-sous-exponentiel`, puis des familles de veille sans rapport (291, 303, 299, 324, 097, 104).
- `memoire.py mots "complétion rang minimal rigidité"` : rien de direct ; le cycle 90 (`2026-12-08-deux-clauses-ternaires-exigent-quatre-termes`), le blocage du 7 décembre, des familles sans rapport.
- Par le sens, « chute de rang d'une matrice de polynômes égale à l'identité en zéro en plusieurs points » : la méthode polynomiale (29 novembre), la résolution du cap set par le rang, la fiche du cycle 89 (`2026-12-07-mesures-partagees-...`), la fiche 16 sur les coupures affines, des familles de veille (252, 325, 326, 004, 239). Aucune n'énonce la chute de rang.
- Par le sens, « plancher pour tout schéma à produit de clauses, absorption à plusieurs lignes de mesure, Dias et Lima » : la fiche 14, la fiche du cycle 89, le cadrage des horaires partiels (8 décembre), la fiche du cycle 93 (`2026-12-08-horaires-libres-...`), le concept « Mesurer les dépendances entre groupes de variables ».
- Par le sens, « complétion de rang minimal d'une matrice partielle, rigidité matricielle, motif qui change » : la fiche 15, la fiche du cycle 89, la famille 239, la fiche 16. Rien sur un motif qui change d'un point à l'autre.
- Recherche dans les dossiers : le dossier I du 7 décembre (`route-3sat-2026-12-07/I-minrang-et-rigidite.md`) recense déjà Alman et Williams 2017, Dvir et Edelman 2019, Dvir et Liu 2020, Alman 2021, Kivva 2021, Alman et Li 2025, Alman 2026 et Codenotti, Pudlák et Resta 2000 (minrang d'un motif de support).

Lus en entier : le cadrage du 9 décembre (`fiches/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n.md`), les dossiers D et K du 9 décembre (`laboratoire/02_LITERATURE/route-3sat-2026-12-09/`), l'énoncé du cycle. Lu par extraits : le dossier I (passages sur la rigidité et sur Dias et Lima).

**Ce que le carnet savait.** Le modèle de Dias et Lima, lu à travers un outil qui résume ; l'inégalité de chute de rang, proposée par le lead et retouchée par D, avec la référence Wilkening 2008 lue à travers un résumeur ; le critère dual par mots de codes de Reed–Solomon, du lead seul ; les voisins (rigidité, complétion, codage d'index, alignement) en résumé seulement. **Ce qu'il ne savait pas** : si les formules de D étaient fidèles, l'énoncé exact de Wilkening et Yu, le passage des coordonnées auxiliaires aux variables, et la valeur de ρ_t du schéma par horaires au sens du modèle.

## Point 2 · Les énoncés relus sur la source

### 2.1 Dias et Lima 2026

Page lue : https://arxiv.org/html/2611.00517v1 (liée depuis https://arxiv.org/abs/2611.00517 ; une seule version, v1, déposée le 31 octobre 2026). Texte extrait en entier, formules prises dans leur code TeX. [lu]

**Cadre (début de la section 5).** F est une CNF sur x₁, …, x_n à clauses d'au plus k littéraux ; I_e est l'ensemble des variables de la clause e ; O = {(e, v) : v ∈ I_e}, M = |O| ; b borne le nombre d'occurrences d'une variable ; G_F est le graphe d'incidence, Pr(F) le graphe primal. [lu]

**Formule (2), section 3.10.** H(T) = Σ_{x ∈ {0,1}^n} Π_e φ_e(⟨P_{e,v}(T), x⟩)_{v ∈ e}, avec H(0) = #F, et « deg H ≤ 3nR quand chaque variable apparaît au plus trois fois ». φ_e vaut 1 sur les affectations qui satisfont la clause, 0 sinon ; exemple : pour x₁ ∨ ¬x₂ ∨ x₃, φ_e = 1 − (1 − x₁)x₂(1 − x₃). [lu]

**Définition 5.1.** Un schéma pour F est la donnée de :

- (a) *Déformation.* Pour chaque occurrence o = (e, v), un vecteur P_o(T) ∈ ℚ[T]^n de degré au plus R, avec P_o(0) = e_v ; H(T) comme en (2). Coefficient propre c_o(T) = (P_o(T))_v, de degré ≤ R, c_o(0) = 1. Comme deg φ_e = |I_e|, deg H ≤ MR.
- (b) *Récupération.* Un ensemble fini X ⊂ ℚ ∖ {0}, des ordres q_t ≥ 0, et une forme linéaire Λ sur les données de Hermite (f^{(j)}(t))_{t ∈ X, j ≤ q_t}, avec Λ(f) = f(0) pour tout f ∈ ℚ[T] de degré au plus MR.
- (c) *Conceptions.* Pour chaque t ∈ X : une partition de [n] en groupes S_{t,1}, S_{t,2}, … ; un groupe α_t(e) par clause ; un sous-espace 𝓡_{t,h} ⊆ ℚ^{S_{t,h}} (« l'espace engendré par les lignes de mesure ») par groupe ; tels que, pour toute clause e, tout v ∈ I_e et tout groupe h ≠ α_t(e) : P_{e,v}(t)|_{S_{t,h}} ∈ 𝓡_{t,h}. (3)
- Grandeurs : s_t = max_h |S_{t,h}|, ρ_t = Σ_h dim 𝓡_{t,h}, μ_t = nombre de groupes mesurés (𝓡_{t,h} ≠ 0). Graphe d'interaction 𝓘_t : sommets les groupes ; pour chaque clause e, {α_t(e)} ∪ {h ≠ α_t(e) : P_{e,v}(t)|_{S_{t,h}} ≠ 0 pour un v ∈ I_e} forme une clique ; w_t = tw(𝓘_t).
- Phrase qui suit la définition : la forme « produit de clauses » du manuscrit (ses sections 2.1 à 2.8) est une instance, avec 𝓡_{t,h} l'espace des lignes de sa matrice de mesure entière C_{t,h}, et Λ l'interpolation de Hermite avec **q_t = ⌈3nR/|X|⌉** (section 2.5 du manuscrit). Affirmé sans preuve. [lu]

**Section 5.1.** Deux hypothèses portent l'argument : deg H ≤ MR et une récupération exacte pour tout polynôme jusqu'à ce degré. La forme parité les viole (produit dans une algèbre tronquée, Hermite exacte jusqu'au degré O(nR) seulement) ; la contraction aussi (Hermite « effilée » sur un anneau 2-adique, F(0) retrouvé modulo 2^p pour des polynômes qui vérifient des conditions d'intégralité ; données de Taylor remplacées par des « modes »), d'où la violation de (H2) et (H3). [lu]

**Section 5.2, modèle de coût.** κ(t) ≥ max(2^{s_t}, 2^{w_t}, C(n, min(q_t, ⌊n/2⌋))) pour l'évaluation « de type programmation dynamique » ; pour l'évaluation « de type produit » du manuscrit, en plus κ(t) ≥ 2^{ρ_t}. Un schéma tourne en temps T si max_{t ∈ X} κ(t) ≤ T. Justification : le manuscrit énumère les affectations de chaque groupe (≥ 2^{|S_{t,g}|}), chaque uplet de lectures ((2D + 1)^{lignes} ≥ 3^{ρ_t}) et Σ_{j ≤ q_t} 2^j·C(n, j) sommes restreintes. Les groupes mesurés couvrent les arêtes de 𝓘_t, donc w_t ≤ μ_t ≤ ρ_t. Un évaluateur qui compterait aussi dans les groupes par programmation dynamique ne paierait pas 2^{s_t} : le modèle ne le couvre pas. [lu]

**Lemme 6.1.** Soit o = (e, v), v ∈ S_{t,h}, h ≠ α_t(e). Si h n'est pas mesuré, c_o(t) = 0. Si c_o(t) ≠ 0, h est mesuré et adjacent à α_t(e) dans 𝓘_t. [lu]

**Lemme 6.2 (produit qui s'annule).** Avec Z_t = {o : c_o(t) = 0}, il existe t ∈ X tel que |Z_t| ≤ q_t. Preuve : G = Π_o c_o, deg G ≤ MR, G(0) = 1, G s'annule en t à l'ordre ≥ |Z_t| ; si |Z_t| ≥ q_t + 1 partout, toutes les données de Hermite de G sont nulles et Λ(G) = 0 ≠ 1. [lu]

**Remarque 6.3.** La preuve n'emploie que deg G ≤ MR, G(0) = 1 et l'exactitude de Λ jusqu'à MR ; elle vaut mot pour mot pour des déformations à plusieurs paramètres T ∈ ℚ^d, avec tout ensemble de récupération qui détermine f(0) en degré total ≤ MR ; elle tombe dès que le degré d'exactitude passe sous deg G. [lu]

**Théorème 7.1 (structure en un point).** Au point du lemme 6.2 : (i) tw(Pr F) ≤ (w_t + 1)·s_t − 1 + q_t ; (ii) supprimer au plus q_t + b·μ_t·s_t arêtes de G_F laisse chaque composante dans un seul groupe, avec ses clauses. [lu]

**Théorème 7.2.** Si un schéma tourne en temps n^c (n grand) : (a) type programmation dynamique, tw(Pr F) ≤ (c·log₂ n + 1)·c·log₂ n + 2c ; (b) type produit, supprimer au plus 2c + b·c²·log₂² n arêtes de G_F laisse des composantes d'au plus c·log₂ n variables ; à b borné, composantes de O(log³ n) variables. [lu]

**Corollaire 7.3 (chemins).** P_n = ∧_{i<n}(x_i ∨ ¬x_{i+1}) ; tout schéma de type produit coûte au moins 2^{min(√(n/2) − 1, (n/4)^{1/3})}. [lu]

**Théorème 8.1.** Tout schéma de type programmation dynamique (donc de type produit) coûte au moins 2^{min(√((tw+1)/2) − 1, (tw+1)/2, ⌊n/2⌋)}, tw = tw(Pr F). Conforme à l'énoncé du cycle. [lu]

**Lemme 8.2 et théorème 8.3.** 3-CNF uniforme, m = Δn, Δ > 3 : tw(Pr F) ≥ c_Δ·n avec forte probabilité. Le schéma coûte 2^{Ω_Δ(√n)} avec forte probabilité (a) sur la formule à occurrences bornées F* du manuscrit (copies sur des cycles de Tovey), (b) sur les feuilles de la sparsification qui préserve le comptage. [lu]

**Section 9, « The gap ».** Sur les entrées expansives de densité bornée, le coût est entre 2^{Ω(√n)} (théorème 8.3) et 2^{O(ρ(n))}, ρ(n) = n(log log n)²/√(log n). La technique ne peut dépasser 2^{Õ(√n)} : sa seule contrainte, (w + 1)s + q ≳ tw, est satisfaite par s = w = q = √n. Par le haut : une conception sur un expanseur à √n groupes, largeur d'interaction O(√n), ordre de Taylor O(√n), et O(1) ou un nombre polylogarithmique de lignes par groupe mesuré « amènerait » le schéma à 2^{Õ(√n)}. Par le bas : « montrer que les mesures ne peuvent pas absorber la coupe ». **Borne à une ligne** : un groupe mesuré de dimension un ne peut absorber deux occurrences étrangères (e, v), (e′, v′), v ≠ v′, en t que si le mineur c_{e,v}(t)·c_{e′,v′}(t) − p_{e,v,v′}(t)·p_{e′,v′,v}(t) s'annule ; ce polynôme vaut 1 en T = 0, donc chaque paire est absorbée en au plus 2R points ; les occurrences d'une même variable s'absorbent ensemble sans coût. En faire une borne pour des groupes à plusieurs lignes est ouvert. [lu] Ni p_{e,v,v′} ni « absorber » ne sont définis dans le texte (vérifié par recherche dans le texte entier). [lu]

**Section 9, « What must change ».** Outre la borne de degré, les théorèmes 7.1 à 8.3 emploient (H1) restauration polynomiale en un point, (H2) récupération exacte pour tout polynôme jusqu'au degré a priori, (H3) évaluation facturée exponentiellement en la taille des groupes, la largeur d'interaction et l'ordre de Taylor. Un schéma polynomial sur les 3-CNF aléatoires, ou sur une famille de largeur d'arbre ω(log² n), doit violer la borne de degré ou l'une des trois. « Pas de voisinage » : si (3) valait pour tout T près de t, elle vaudrait identiquement, donc en T = 0, ce qui forcerait e_v ∈ 𝓡_{t,h} pour toute variable étrangère. [lu]

**Annexes.** A : lemmes A.1 (Δ > 3 : tout ensemble de n/3 à 2n/3 variables partage au moins m/3 clauses avec son complément) et A.2 (tout ensemble de j variables est dans au plus C_Δ·j·log(en/j) clauses, C ≥ 3e²Δ). B.1 : proposition 4.1, temps certifié ≥ 2^{(K₀M₀ + s)/√λ}, K₀ = 2π√(24·2^{17})/ln 2 ≈ 16 077 ; seuil λ > (2K₀)² ≈ 1,034 × 10⁹. B.2 : ρ(n) ≥ n pour tout entier 66 ≤ n ≤ 10^{2390} ; en base 2, ρ₂(n) < n seulement pour n < 5,14 ou n > 2^{65536}. C : le programme `limits_experiments.py` en clair (Python et numpy). [lu]

**Écarts avec l'énoncé du cycle et avec le dossier D.**

1. Ordre de Taylor du schéma du manuscrit : ⌈3nR/|X|⌉ chez Dias et Lima (définition 5.1), ⌊3nR/Q⌋ dans le manuscrit (section 2.5), « q ≈ 3nR/|X| » en section 3.10. Le dossier D écrivait ⌊3nR/Q⌋ en l'attribuant au modèle. Les deux choix rendent Hermite exacte (Q·(q + 1) > 3nR). Sans effet.
2. Proposition 4.1 : l'exposant est (K₀M₀ + s)/√λ. Le doute du dossier K et du cadrage (s/λ ou s/√λ) est levé : la racine est dans la formule.
3. Annexe C : programme en clair, pas « codé en base 64 » comme l'écrivait D.
4. Section 3.10 : le manuscrit borne le nombre total de lignes par 2εn (dans le manuscrit, 2τn). C'est le compte r·h·c, pas ρ_t (voir point 4).
5. Coefficient propre du schéma par horaires : D écrivait 1 − M₀[u,u] + M₀[u,u]·φ_{u,u}(T). C'est faux en général (point 4).
6. Rien d'autre : la définition 5.1, le coût de type produit, les lemmes 6.1 et 6.2, les théorèmes 8.1 et 8.3 et la borne à une ligne sont ceux de l'énoncé du cycle. L'énoncé omet le terme 2^{w_t} en le justifiant par w_t ≤ ρ_t, ce que la section 5.2 établit.

### 2.2 La chute de rang d'une matrice de polynômes

**Source lue.** Wilkening et Yu, « A Local Construction of the Smith Normal Form of a Matrix Polynomial », arXiv:0809.2978, page https://ar5iv.labs.arxiv.org/html/0809.2978, section 2.1 et section 2.3. [lu]

- Théorème 1 (attribué au livre de Gohberg, Lancaster et Rodman pour K = ℂ, la preuve étant la même sur tout corps) : si A(λ) est une matrice n × n de polynômes sur un corps K, régulière (det A non identiquement nul), il existe E(λ), F(λ) unimodulaires (déterminant constant non nul) et D(λ) = diag(d₁, …, d_n), d_i unitaires, d_{i−1} | d_i, avec A = E·D·F. [lu]
- Si Δ(λ) = det A(λ) = c·Π_j p_j(λ)^{κ_j}, alors d_i = Π_j p_j^{κ_{ji}} avec 0 ≤ κ_{j1} ≤ … ≤ κ_{jn} et Σ_i κ_{ji} = κ_j ; κ_j est la multiplicité algébrique de p_j. [lu]
- Définition 5 : un système de racines au point p est canonique si son nombre ν vaut dim ker Ȧ, où Ȧ est l'opérateur induit par A sur M/pM ; ν est la « multiplicité géométrique » de p. Définition 6 : système étendu, exposants α₁ ≥ … ≥ α_ν ≥ α_{ν+1} = … = α_n = 0. [lu]
- Théorème 7 : pour un système étendu de racines, trois conditions sont équivalentes, dont « Σ_j α_j = μ, la multiplicité algébrique de p dans Δ ». [lu]

**Énoncé utile, déduit.** Pour p = T − t, M/pM s'identifie à K^n et Ȧ à la matrice A(t). Un système canonique étendu a ν = dim ker A(t) = n − rang A(t) exposants α_j ≥ 1, et Σ α_j = μ. Donc la multiplicité de t comme racine de det A est au moins n − rang A(t). [déduit de la définition 5 et du théorème 7 ; la phrase « (T − t)^{n − rang A(t)} divise det A » n'est pas écrite telle quelle dans l'article]

**Preuve directe, vérifiée.** Soit N(T) une matrice k × k sur ℚ[T] (ou sur tout corps), t un élément du corps, ρ = rang N(t). Choisir une matrice constante inversible U dont les k − ρ dernières colonnes forment une base de ker N(t). Les k − ρ dernières colonnes de N(T)·U s'annulent en T = t, donc chacune de leurs entrées est divisible par T − t. Par multilinéarité du déterminant en les colonnes, (T − t)^{k−ρ} divise det(N(T)·U) = det N(T)·det U, et det U est une constante non nulle. ∎ [déduit, vérifié ligne à ligne]

**Conséquence.** Si de plus N(0) = I et deg N ≤ R, alors det N est un polynôme non nul (il vaut 1 en 0) de degré ≤ kR, et, pour tout ensemble Θ de points deux à deux distincts, Σ_{t ∈ Θ} (k − rang N(t)) ≤ kR. Points non entiers et points négatifs : aucun effet, seul compte que les t soient distincts dans le corps. [déduit]

**Autres sources.** Gohberg, Lancaster et Rodman, « Matrix Polynomials » (1982) : citée par Wilkening et Yu comme source du théorème 1 et de la théorie des chaînes de Jordan ; livre non ouvert [de mémoire pour l'énoncé]. Kailath, « Linear Systems » (1980) et Newman, « Integral Matrices » (1972) : non ouverts, cités ici seulement comme sources classiques de la forme de Smith [de mémoire].

### 2.3 Rigidité matricielle et complétion de rang minimal

**Définition (Valiant 1977, rendue par Ramya 2020).** Page lue : https://ar5iv.labs.arxiv.org/html/2009.09460 (survol « Recent Progress on Matrix Rigidity »), sections 1 et 2. [lu] La rigidité de A ∈ 𝔽^{n×n} pour le rang r est R_A(r) = min{ nombre d'entrées non nulles de C : rang(A + C) ≤ r }. Toujours R_A(r) ≤ (n − r)² (lemme 2.1) ; sur un corps fini, presque toutes les matrices ont une rigidité Ω((n − r)²/log n) (lemme 2.2) ; sur un corps infini, il existe des matrices avec R_A(r) = (n − r)² pour tout r. La question de Valiant : une suite explicite avec R(εn) = Ω(n^{1+δ}). Ouverte. [lu] L'article de Valiant n'a pas été ouvert [de mémoire pour sa référence].

**Meilleures bornes pour des matrices explicites.** Ω((n²/r)·log(n/r)) pour log² n ≤ r ≤ n/2, dû à Friedman sur les corps finis et à Shokrollahi, Spielman et Stemann en général, pour toute matrice « totalement régulière » (tous les mineurs non nuls), par exemple une matrice de Cauchy c_{ij} = 1/(x_i + y_j). Méthode : l'argument du **mineur intact** (Zarankiewicz : si l'on change trop peu d'entrées, un bloc (r + 1) × (r + 1) reste intact, donc de rang plein). Le survol précise que cet argument a des limites et ne peut pas être amélioré jusqu'à la question de Valiant. [lu, Ramya 2020, section 2 ; et notice de Shokrollahi 1997 lue sur https://www.cs.yale.edu/homes/spielman/Research/rigid.html : « au moins c·(n²/r)·log(n/r) entrées d'une matrice de Cauchy n × n »] Pour les matrices de Vandermonde, un article de Lokam (Theoretical Computer Science, 2000) existe ; page de l'éditeur refusée (403), extrait de recherche seulement [résumé seulement].

**Familles à un paramètre ou motifs qui changent.** Aucun énoncé trouvé. Le plus proche reste Tanner 2019 (famille K(ε) montrant que « rang faible + creux » n'est pas fermé), connu par résumé seulement. Le survol de Ramya ne traite pas de famille paramétrée. [lu pour l'absence dans Ramya 2020 ; résumé seulement pour Tanner 2019]

**Complétion de rang minimal (Cohen, Johnson, Rodman et Woerdeman 1989).** Page lue : https://link.springer.com/chapter/10.1007/978-3-0348-9276-6_7 (notice et résumé de l'éditeur ; le chapitre est en PDF, non ouvert). [lu : résumé] Pour une matrice n × m dont certaines entrées sont données et les autres libres dans un corps, le rang maximal des complétions se caractérise bien, et tous les rangs entre le minimum et le maximum sont atteints. **Le minimum est plus délicat : il n'est pas déterminé en général par les rangs des sous-matrices entièrement données.** Les auteurs cherchent les motifs pour lesquels il l'est : il faut que le graphe du motif soit cordal (biparti), et ils conjecturent que cela suffit. [lu : résumé]

**Lien avec le cycle [déduit].** En un point t, pour une famille F d'occurrences, la matrice N_F(t) a des entrées « libres » (variable dans le groupe de la clause) et des entrées contraintes. Le rang des lignes non libres est borné par ρ_t ; la minoration de (★) est exactement l'argument du mineur intact : elle ne voit que des sous-matrices sans case libre. Le résumé de Cohen 1989 dit que cette minoration est en général stricte pour un rang minimal de complétion. C'est la forme publiée de la faiblesse nommée par le dossier D : traiter les cases libres comme arbitraires. Ce qui manque reste une version où les cases libres sont des valeurs, aux points de X, de polynômes de degré ≤ R.

### 2.4 Codes de Reed–Solomon et dualité

**Lu.** Pages Wikipédia « Reed–Solomon error correction » et « Singleton bound » (en anglais). Un code de Reed–Solomon de longueur n et de dimension k a la distance minimale n − k + 1 : il atteint la borne de Singleton, c'est un code MDS. [lu] Le dual d'un code MDS est MDS, et le dual d'un code de Reed–Solomon généralisé est un code de Reed–Solomon généralisé [de mémoire : MacWilliams et Sloane, chapitre 11 ; non lu ici, la page Wikipédia ne l'écrit pas].

**Forme utile, démontrée directement [déduit, vérifié].** Soit X ⊂ ℚ ∖ {0} fini et λ : X → ℚ une suite telle que Σ_t λ_t·t^j = 0 pour j = 1, …, R et Σ_t λ_t ≠ 0. Alors λ a au moins R + 1 termes non nuls. Preuve : soit Y le support de λ, supposé de taille ≤ R. La matrice (t^j)_{j ≤ R, t ∈ Y} est diag(t)·Vandermonde après factorisation de chaque colonne par t ; ses colonnes sont indépendantes car les t sont distincts et non nuls. Les R équations forcent donc λ = 0 sur Y, contre Σ λ_t ≠ 0. ∎ Lecture « code » : μ_t = t·λ_t est orthogonal aux évaluations des polynômes de degré ≤ R − 1 sur X, donc μ est un mot non nul du dual d'un code de Reed–Solomon de dimension R, de poids ≥ R + 1 ; t ≠ 0 donne supp μ = supp λ. L'hypothèse t ≠ 0 est indispensable : en t = 0 la colonne est nulle.

## Point 3 · La déduction des questions 1 et 2

### 3.1 Question 1 : absorption à plusieurs lignes

**Théorème le plus général retrouvé.** La forme de Smith locale (Wilkening 2008, théorème 7 et définition 5) : pour une matrice carrée régulière N(T) sur un corps, au point T = t, la multiplicité de t dans det N est au moins dim ker N(t).

**Hypothèses et traduction.**

- Corps : ℚ ; points t ∈ X ⊂ ℚ ∖ {0}, deux à deux distincts. Rien n'exige des points entiers.
- Famille : F = (o₁, …, o_k), o_i = (e_i, v_i), **variables v_i deux à deux distinctes**. N_F(T)_{ij} = (P_{o_i}(T))_{v_j}. Alors N_F(0) = I (car P_{o_i}(0) = e_{v_i}), deg N_F ≤ R, det N_F(0) = 1, deg det N_F ≤ kR. Les coefficients propres sont sur la diagonale ; les coefficients croisés p_{o_i, v_j} hors diagonale. Pour k = 2, det N_F est exactement le mineur de la section 9 de Dias et Lima, avec la lecture p_{e,v,v′} = (P_{e,v})_{v′}.
- Groupes touchés : en t, pour chaque groupe h, k_h = nombre de v_j dans S_{t,h}. La ligne i est « libre » si le groupe α_t(e_i) contient au moins un v_j ; on note mauvais_F(t) le nombre de lignes libres.

**Déduction.**

1. Si la ligne i n'est pas libre, sa restriction aux colonnes du groupe h est la projection de P_{o_i}(t)|_{S_{t,h}} ∈ 𝓡_{t,h} (condition (3), car h ≠ α_t(e_i)). Les lignes non libres vivent donc dans ⊕_h π_h(𝓡_{t,h}), de dimension ≤ Σ_h min(k_h, dim 𝓡_{t,h}).
2. Donc rang N_F(t) ≤ mauvais_F(t) + Σ_{h touché} min(k_h, dim 𝓡_{t,h}).
3. Par 2.2, (T − t)^{k − rang N_F(t)} divise det N_F. Les facteurs en des points distincts sont premiers entre eux. D'où, pour toute partie Θ ⊆ X :

   Σ_{t ∈ Θ} [k − mauvais_F(t) − Σ_{h touché} min(k_h, dim 𝓡_{t,h})]₊ ≤ kR.  (★)

4. **Cas d'un groupe à d lignes.** Si en t les k variables sont toutes dans un même groupe h, toutes les occurrences sont étrangères (α_t(e_i) ≠ h) et dim 𝓡_{t,h} ≤ d < k, alors la famille contribue au moins k − d. Le nombre de tels points est au plus ⌊kR/(k − d)⌋. [déduit]

**Comparaison au cas d'une ligne.** k = 2, d = 1 : au plus 2R points, la borne de Dias et Lima. k = 1, d = 0 : au plus R points où une occurrence étrangère tombe dans un groupe non mesuré, ce qui redonne, point par point, le lemme 6.1 (c_o(t) = 0) et le fait qu'un coefficient propre a au plus R racines. [déduit]

**La borne est atteinte, mais par des pertes.** Avec N_F = diag(c₁, …, c_k), chaque c_i de degré R, et des racines réparties pour qu'en chaque point exactement k − d des c_i s'annulent (possible si (k − d) divise kR), on obtient rang N_F(t) = d en kR/(k − d) points. Ces exemples se réalisent dans un groupe de dimension d. Mais ce sont des occurrences qui **perdent leur variable**, ce que le lemme 6.2 fait déjà payer en ordre de Taylor. La borne ne distingue pas l'absorption de la perte. [déduit]

**Ce qui pourrait la faire échouer, vérifié.**

- *Occurrences d'une même variable.* Deux lignes égales à e_v en T = 0 : det N_F(0) = 0 et tout tombe. C'est pourquoi Dias et Lima disent que ces occurrences s'absorbent « sans coût ». Il faut choisir une occurrence par variable. [déduit]
- *Points non entiers, négatifs.* Sans effet. Seule la distinction des points compte. Le point 0 n'est jamais dans X.
- *La forme Λ.* (★) ne l'emploie pas. Λ ne sert qu'à relier les points au coût : par exactitude de Λ, Σ_t (q_t + 1) ≥ MR + 1 (sinon f = Π_t (T − t)^{q_t+1} est de degré ≤ MR, de données de Hermite nulles, et f(0) = Π_t (−t)^{q_t+1} ≠ 0). Cet argument emploie t ≠ 0. [déduit]
- *Groupes non mesurés.* dim 𝓡 = 0 : la famille contribue k_h ; c'est le lemme 6.1.
- *Coefficients croisés hors des colonnes de F.* (★) ne regarde que les colonnes v₁, …, v_k ; ce que P_{o_i} met sur d'autres variables n'intervient pas.

### 3.2 Question 2 : plancher général

**Théorème le plus général retrouvé.** Le théorème 8.1 de Dias et Lima : coût ≥ 2^{min(√((tw+1)/2) − 1, (tw+1)/2, ⌊n/2⌋)}. Il suffit donc d'une minoration linéaire de tw(Pr F) sur la famille 𝓕(λ₀) du cycle 93.

**Largeur d'arbre linéaire sur 𝓕(λ₀), démonstration proposée [déduit, non relu].**

1. B est la matrice d'incidence n × n (variables × clauses), (3, 3)-régulière, de valeurs singulières 3 = σ₁ ≥ σ₂ ≤ λ₀ < 3.
2. B·Bᵀ = 3I + A_P, où A_P est la matrice d'adjacence pondérée du graphe primal (poids = nombre de clauses communes) : car chaque variable est dans trois clauses et deux variables distinctes partagent (B·Bᵀ)_{vv′} clauses. A_P est 6-régulière pondérée ; ses valeurs propres sont σ_i² − 3 ; la deuxième est ≤ λ₀² − 3.
3. Laplacien L = 6I − A_P : deuxième valeur propre ≥ 9 − λ₀². Inégalité standard des graphes réguliers : pour toute partie S, le poids des arêtes entre S et son complément est ≥ (9 − λ₀²)·|S|·(n − |S|)/n.
4. Soit Y un séparateur équilibré de taille ≤ tw + 1, comme dans la preuve du lemme 8.2 de Dias et Lima : si |Y| ≤ n/9, une réunion A de composantes vérifie n/3 ≤ |A| ≤ 2n/3. Aucune arête primale ne relie A au reste hors de Y ; le poids sortant de A est ≤ 6|Y|.
5. Donc 6(tw + 1) ≥ (9 − λ₀²)·2n/9, soit tw + 1 ≥ min(1/9, (9 − λ₀²)/27)·n.
6. Avec le théorème 8.1 : tout schéma coûte au moins 2^{√(c·n/2) − 1}, c = min(1/9, (9 − λ₀²)/27), dès que c·n ≥ 2.

**Ordre 2^{Ω(√n)}, et pas plus.** La borne ne dépasse pas √n. Ce qui l'arrête est écrit par Dias et Lima (section 9) : leur seule contrainte, (w + 1)·s + q ≳ tw, est satisfaite par s = w = q = √n. Toute preuve qui ne lit au point du lemme 6.2 que les tailles s, w, q bute là. (★) donne le même ordre par une autre voie (dossier D) : elle ne mord que sur des familles qui évitent les cases libres, donc de taille ≲ n/s. Forme publiée de l'obstacle : un rang minimal de complétion n'est pas déterminé en général par les sous-matrices sans case libre (Cohen 1989), et l'argument du mineur intact plafonne aussi en rigidité (Ramya 2020). [déduit pour l'application au modèle]

**La première étape qui reste à prouver.** Un énoncé de rigidité où les cases libres en t sont les valeurs en t de polynômes de degré ≤ R, et où le motif des cases libres change avec t. Rien de publié n'a été trouvé (point 5).

## Point 4 · Question 3 : le schéma par horaires dans le modèle

Source : TeX public du manuscrit, `main_full_version.tex` au commit 3344da5, sections 2.4 (définition du « (r, τ, D)-design »), 2.5 (récupération) et 2.7 (étapes 1 à 5), lues en entier dans le navigateur. [lu]

**Ce que dit le manuscrit [lu].**

- Section 2.4 : un design en t donne des groupes S_g de taille ≤ 2n/r, un groupe σ_e(t) par clause, des matrices entières C_g ; **au plus 2τn lignes au total**, chaque ligne de somme de coefficients absolus ≤ D ; la dépendance d'une forme de remplacement sur un groupe h ≠ σ_e(t) est une combinaison des mesures de h, « de façon équivalente, P_{e,v}(t)|_{S_h} est dans l'espace des lignes de C_h ». Coût d'un point : (2D + 1)^{2τn}·2^{2n/r}, à des facteurs polynomiaux près.
- Section 2.5 : points t = 1, …, Q ; q = ⌊3nR/Q⌋, J = q + 1 ; Q·J > 3nR assure l'unicité.
- Section 2.7, étape 1 : 𝓑 = ([r] × [r])^Q, D = r^{2Q} ; au point t, la coordonnée ζ_w est dans le groupe a_w(t) et la ligne de u est affectée au groupe d_u(t). Le but : des lignes P_u(T) ∈ ℚ[T]^D de degré ≤ R − 1, P_u(0) = e_u, et une matrice C ∈ {0, 1, −1}^{c×D}, c ≤ Dτ/(3r).
- Étape 2 : M₀ = V₀·f(W₀) ; deux conditions : M₀ξ = ξ pour tout ξ ∈ ker C, et M₀[u,w] ≠ 0 ⇒ |E_{u,w}| ≤ R − 1. **Les lignes de C sont les transposées des vecteurs de base ψ dont l'indice j sort de l'intervalle 𝓘** ; donc c est le nombre de ces vecteurs, et ker C est engendré par les vecteurs fixés.
- Étape 3 : la ligne de u comme dans l'énoncé du cycle.
- Étape 4 : horaires a_v, d_e ; étiquette u(e, v) = ((a_v(s), d_e(s)))_s ; h copies de 𝓑, les occurrences de même étiquette dans des copies différentes ; X_v à la coordonnée u(e, v) de la copie j(e, v), zéro ailleurs ; ⟨P_{e,v}(T), X⟩ = ⟨P_{u(e,v)}(T), ζ^{(j(e,v))}(X)⟩. Les h·c mesures C·ζ^{(j)}(X) sont découpées par groupe ; « il y a r·h·c lignes au total », et r·h·c ≤ 2τn.

**Vérification que c'est un schéma du modèle [déduit, vérifié pas à pas].**

1. *Passage aux variables.* Pour chaque copie j, soit L_j : ℚ^n → ℚ^𝓑 l'application linéaire (L_j X)_w = X_{v′} si une occurrence (e′, v′) de la copie j porte l'étiquette w, et 0 sinon. Elle est bien définie : dans une copie, une étiquette porte au plus une occurrence. Alors P_{e,v}(T) = L_jᵀ·P_{u(e,v)}(T) avec j = j(e, v), soit (P_{e,v}(T))_{v′} = Σ_{w ∈ W_j(v′)} (P_u(T))_w, où W_j(v′) est l'ensemble des étiquettes de la copie j occupées par v′.
2. *(a).* deg P_{e,v} ≤ R − 1 ≤ R. P_{e,v}(0) = L_jᵀ e_u = e_v, car la coordonnée u de la copie j contient X_v.
3. *Coefficient propre.* c_{e,v}(T) = Σ_{w ∈ W_j(v)} (P_u(T))_w. Si une autre occurrence (e′, v) de la même variable est rangée dans la même copie, w = u(e′, v) ≠ u entre dans la somme, avec (P_u(T))_w = −M₀[u,w] + M₀[u,w]·φ_{u,w}(T). **Le coefficient propre n'est donc 1 − M₀[u,u] + M₀[u,u]·φ_{u,u}(T) que si chaque copie ne contient qu'une occurrence de v.** Le dossier D l'écrivait sans cette condition. Le manuscrit n'impose rien de tel.
4. *(3).* En t, h ≠ d_e(t). Partie libre : les w avec M₀[u,w] ≠ 0 et φ_{u,w}(t) ≠ 0 vérifient a_w(t) = d_u(t) = d_e(t) ; la variable v′ placée en w vérifie a_{v′}(t) = a_w(t) ; donc L_jᵀ e_w = e_{v′} est dans le groupe d_e(t) et sa restriction à S_{t,h} est nulle. Partie mesurée : la ligne u de I − M₀ est Σ_i λ_{u,i}·C_i (lignes de C), car I − M₀ s'annule sur ker C. Sa contribution est Σ_i λ_{u,i}·L_jᵀ C_iᵀ, dont la restriction à S_{t,h} est dans 𝓡_{t,h} := vect{(L_jᵀ C_iᵀ)|_{S_{t,h}} : i ≤ c, j ≤ h}. La condition (3) tient.
5. *(b).* X = {1, …, Q} ⊂ ℚ ∖ {0}, q_t = ⌊3nR/Q⌋, Λ = Hermite. Chaque variable a au plus trois occurrences, donc M ≤ 3n et Q(q + 1) > 3nR ≥ MR : Λ est exacte jusqu'au degré MR. (Dias et Lima écrivent ⌈3nR/|X|⌉ ; les deux conviennent.)
6. *(c).* Groupes S_{t,g} = {v : a_v(t) = g}, α_t(e) = d_e(t), espaces 𝓡_{t,g} du pas 4.

**Ce que vaut ρ_t [déduit].** La restriction à S_{t,g} de L_jᵀ C_iᵀ est L_jᵀ appliquée à la restriction de C_i aux étiquettes w avec a_w(t) = g : c'est exactement la ligne de C_{t,g} du manuscrit. Donc

  ρ_t = Σ_g dim 𝓡_{t,g} = Σ_g rang C_{t,g} ≤ Σ_g min(h·c, |S_{t,g}|) ≤ min(r·h·c, n).

Et le modèle permet de prendre l'espace minimal 𝓡^min_{t,g} = vect{P_{e,v}(t)|_{S_{t,g}} : α_t(e) ≠ g}, contenu dans le précédent, d'où ρ_t^min ≤ ρ_t. L'égalité ρ_t = r·h·c demande que, pour chaque groupe, les h·c lignes restreintes soient indépendantes : il faut au moins h·c ≤ |S_{t,g}| ≤ 2n/r. Ce n'est vrai ni en général, ni automatiquement pour les paramètres du manuscrit.

**Écart avec l'énoncé du cycle.** L'énoncé pose c = rang(I − M₀). Le manuscrit prend pour c le nombre de vecteurs de base hors de 𝓘, ce qui donne c ≥ rang(I − M₀). Égalité si f(j) ≠ (−1)^j pour tout j ∈ {0, …, Q} hors de 𝓘. Calcul exact (fractions, programme du bibliothécaire, non versé) : pour 2 ≤ R ≤ 11, A₀ ≤ 19 et j < 60, aucune coïncidence ; pour R = 1 (f constante), coïncidences à toutes les parités égales. Donc, pour R ≥ 2 dans la plage testée, les deux définitions de c coïncident ; pour R = 1, elles diffèrent. [déduit, calcul non audité]

**Les planchers acquis se lisent-ils sur ρ_t ?** Pas tels quels. Les planchers des cycles 89 et 93 minorent l'exposant écrit avec r·h·c lignes (et, au cycle 89, avec un facteur log(2D + 1) par ligne). Comme ρ_t ≤ r·h·c, une minoration de r·h·c ne minore pas ρ_t. Pour les lire comme des planchers du modèle, il faut une étape de plus : minorer Σ_g rang C_{t,g}, ou ρ_t^min, au point qui compte. Un indice que l'écart peut être réel : ρ_t ≤ n toujours, et le plancher du cycle 93 est d'ordre n·(ln ln n)²/ln n ≪ n, donc la troncature min(·, n) ne le tue pas à elle seule ; ce qui peut le tuer, c'est la chute de rang par groupe. [déduit]

**Exemples limites [déduit].**

- *M₀ = 0* : I − M₀ = I, c = D, P_u = e_u constant, P_{e,v} = e_v. Toute variable étrangère doit être mesurée une à une : 𝓡^min_{t,g} = vect{e_v : v ∈ S_{t,g} étrangère à une clause d'un autre groupe}, et ρ_t^min est le nombre de variables qui ont une occurrence étrangère en t. C'est la situation « pas de voisinage » de la section 9.
- *M₀ = I* : permis seulement si |E_{u,u}| ≤ R − 1 pour toute étiquette u de 𝓑 (le manuscrit indexe M₀ par tout 𝓑) ; ce n'est pas le cas dès que R − 1 < Q, car des étiquettes ont a_u(t) ≠ d_u(t) en tout t. Si l'on n'indexe que par les étiquettes employées, M₀ = I est permis quand chacune a au plus R − 1 points de désaccord ; alors c = 0, ρ_t = 0, P_u = φ_{u,u}(T)·e_u, et l'occurrence perd sa variable en chaque t ∈ E_{u,u} : on est dans le cas « aucune ligne » : le lemme 6.2 exige un point t où |Z_t| ≤ q_t, donc un ordre de Taylor au moins égal au nombre d'occurrences étrangères en ce point.

## Point 5 · Antériorité (R1)

**Outils de recherche.** L'outil de recherche web de la session était indisponible (limite d'usage). Recherches faites par le moteur d'arXiv (pages de résultats en HTML) et par DuckDuckGo en HTML. Requêtes génériques, sans donnée du carnet.

**Requêtes et ce qu'elles rendent.**

- arXiv, tous champs, « clause-product », trié par date : seul Dias 2026 traite du modèle ; le reste est sans rapport (solveurs SAT par gradient, linguistique…). [lu : liste]
- arXiv, « "Exponential Time Hypothesis" OpenAI », trié par date : en novembre et décembre 2026, Dias 2026 et des travaux d'algorithmes sous-exponentiels paramétrés (Koana, Kumabe et Nederlof, arXiv:2612.05927 ; Tsur, arXiv:2612.04656 ; Kundu, Panolan, Saurabh et al., « After ETH », arXiv:2612.03668 ; Firbas et Sorge, arXiv:2611.27956 ; Jabal Ameli, Mohrin et Nederlof, arXiv:2611.24750 ; Wu et Wang, arXiv:2611.02548). [titres seulement] Aucun titre ne porte sur le schéma à produit de clauses, l'absorption ou les lignes de mesure.
- DuckDuckGo, « matrix rigidity Vandermonde Cauchy lower bound Shokrollahi Spielman Stemann » : Shokrollahi 1997 (notice lue), Lokam 2000 sur les matrices de Vandermonde (extrait), Ramya 2020 (lu, section 2). Rien sur une famille paramétrée.
- arXiv, « "matrix rigidity" survey » : Ramya 2020 seul.
- DuckDuckGo, Buss, Frandsen et Shallit : notice ECCC lue (point 6).
- DuckDuckGo, « Ranks of completions of partial matrices » : notice Springer de Cohen 1989 lue ; une entrée « Fractional Minimal Rank » (ResearchGate, titre seulement) dit résoudre en partie un problème de Cohen 1989.
- arXiv, titre « blind interference alignment » : Wang 2010 (C. Wang, T. Gou et S. A. Jafar, arXiv:1002.2720), Jafar 2012 (arXiv:1203.2384), puis des variantes (Zhou 2012, arXiv:1204.3716 ; Kalokidou 2014, arXiv:1407.2391). [notices lues pour les deux premiers]
- arXiv, résumé, « index coding time-varying side information » et « "index coding" "side information" "multiple rounds" » : aucun résultat. La phrase du dossier D sur un codage d'index à plusieurs tours reste non attribuée.
- arXiv, résumé, « rational curves Grassmannian Schubert pole placement » : Hillar et Sottile (arXiv:1111.3501), qui situent des systèmes linéaires dans l'espace des courbes rationnelles d'une grassmannienne. [notice lue]

**Les trois voisins les plus proches, lus plus loin.**

1. *Cohen 1989 (complétion de rang minimal).* Lu : résumé de l'éditeur. Hypothèses : un motif fixe d'entrées données, les autres libres dans un corps. Traduction : en un point t, les cases libres de N_F(t) sont celles où v_j est dans le groupe de la clause e_i ; les autres sont données. Ce qui ne s'applique pas : chez nous, le motif change avec t et les cases libres ne sont pas libres d'un point à l'autre (ce sont des valeurs de polynômes de degré ≤ R). Ce qui s'applique : le minimum n'est pas déterminé en général par les sous-matrices entièrement données, donc l'argument « mineur intact » de (★) est a priori lâche. [lu pour l'énoncé ; déduit pour la traduction]
2. *Shokrollahi 1997 et Ramya 2020 (mineur intact).* Lu : section 2 de Ramya, notice de Shokrollahi. Hypothèse : une matrice dont tous les mineurs sont non nuls ; conclusion Ω((n²/r)·log(n/r)). Traduction : un analogue « tous les mineurs de det N_F non identiquement nuls » est vrai ici (N_F(0) = I donne des mineurs principaux non nuls, pas tous les mineurs). Limite connue de la méthode : elle ne peut atteindre la question de Valiant. Rien sur un paramètre. [lu ; déduit pour la traduction]
3. *Wang 2010 (alignement aveugle).* Lu : notice arXiv. Des récepteurs qui commutent entre des modes d'antenne créent des motifs de fluctuation du canal sur une suite d'instants, exploités par l'émetteur sans connaître le canal ; MK/(M + K − 1) degrés de liberté. Traduction [déduit] : les instants jouent le rôle des points, les motifs de commutation celui des horaires, et l'alignement des interférences dans un petit sous-espace celui des lignes de mesure qui absorbent les occurrences étrangères. Différence : aucune contrainte de degré ne lie les précodeurs d'un instant à l'autre ; le résultat est un comptage de degrés de liberté, pas une borne sur un rang en des points d'une courbe polynomiale. Ne s'applique pas tel quel.

**Verdict.** Aucun travail trouvé qui étende la borne d'absorption à plusieurs lignes, qui comble l'écart entre √n et le coût du manuscrit, ou qui construise un schéma du modèle meilleur que celui du manuscrit. Aucun résultat publié trouvé qui borne le nombre de points où une matrice de polynômes de bas degré, égale à l'identité en zéro, est proche d'une matrice à motif imposé, au-delà de la chute de rang (forme de Smith) qui est classique. L'absence n'est pas prouvée : moteurs limités, travaux de décembre 2026 peut-être non indexés.

**Courbes rationnelles qui rencontrent des sous-espaces [de mémoire, non relu].** Le calcul de Schubert quantique et le placement dynamique des pôles comptent les courbes rationnelles de degré donné dans une grassmannienne qui rencontrent des sous-espaces donnés en des points donnés (travaux de Rosenthal, de Ravi, Rosenthal et Wang, de Sottile). C'est la forme géométrique de notre question : la famille T ↦ P_o(T) est une courbe polynomiale de degré R, et la condition (3) en t est une condition d'incidence en t. Lecture non faite ; à verser à la liste des lectures.

## Point 6 · Petits cas (question 4)

**Complexité [lu : notice ECCC, https://eccc.weizmann.ac.il/eccc-reports/1997/TR97-009/index.html].** Buss, Frandsen et Shallit étudient minrank_S(M) : M a des entrées dans E ∪ {x₁, …, x_t}, et l'on cherche le plus petit rang de M(a₁, …, a_t) pour a ∈ S^t. Selon E, S et la variante, la complexité va du temps polynomial au temps polynomial probabiliste, à NP-complet, à PSPACE, jusqu'à l'indécidable. [lu] Un extrait de recherche de la version de revue (J. Comput. System Sci., 1999) dit que le cas où chaque variable apparaît une seule fois est la « minimum rank matrix completion » de l'algèbre linéaire. [résumé seulement]

**Notre problème dans ce cadre [déduit].** Les groupes et les affectations étant fixés, les inconnues sont les coefficients des P_o (degré ≤ R, P_o(0) = e_v) et les espaces 𝓡_{t,h}. On peut toujours prendre 𝓡_{t,h} minimal, l'espace engendré par les restrictions étrangères : ρ_t = Σ_h rang M_{t,h}, où M_{t,h} a pour lignes les P_{e,v}(t)|_{S_{t,h}}, α_t(e) ≠ h. Les entrées de M_{t,h} sont affines en les inconnues, et une même inconnue apparaît en tous les points : c'est un minrank à variables répétées, pas une complétion simple. Préciser dans l'énoncé si l'on minimise max_t ρ_t (le coût) ou Σ_t ρ_t.

**Ce qui aide à certifier [déduit].**

- *Majorant* : un témoin rationnel explicite, vérifié en fractions (condition (3) et rangs).
- *Minorant, cas sans ligne* : ρ_t = 0 forces des restrictions nulles, conditions linéaires ; l'existence est un système linéaire, et l'infaisabilité se certifie par un vecteur dual exact (alternative de Fredholm). C'est le critère dual du cadrage, avec les mots du dual de Reed–Solomon du point 2.4.
- *Minorant général* : (★) et le mineur intact donnent des minorants combinatoires. Pour un minimum exact : « rang ≤ d » équivaut à l'annulation des mineurs d'ordre d + 1 ; une base de Gröbner sur ℚ qui contient 1 certifie qu'il n'y a pas de solution sur ℂ, donc pas sur ℚ. L'inverse peut manquer (solution complexe sans solution rationnelle) : dans ce cas, le minimum n'est qu'encadré.
- *Réduction modulo p* : une solution rationnelle se réduit en une solution modulo p pour presque tout p (rangs qui ne montent pas). L'infaisabilité modulo un p donné n'exclut donc pas une solution rationnelle dont les dénominateurs contiennent p : utile comme indice, pas comme certificat.
- Le programme doit rester en Python avec la bibliothèque standard : une base de Gröbner maison n'est raisonnable que sur de très petites instances.

## Non vérifié

- La lecture du coefficient p_{e,v,v′} de Dias et Lima comme (P_{e,v})_{v′} : le texte ne le définit pas.
- La phrase « (T − t)^{k − rang} divise det N » n'est pas écrite telle quelle chez Wilkening et Yu ; elle se déduit de leur définition 5 et de leur théorème 7, et la preuve directe du point 2.2 la rend indépendante de la source.
- Les déductions des points 3 et 4 : la borne ⌊kR/(k − d)⌋, la largeur d'arbre linéaire sur 𝓕(λ₀) par le laplacien du graphe primal, le passage par les matrices L_j, la formule de ρ_t, la remarque sur le coefficient propre. Ni critiquées ni auditées.
- Le calcul c = rang(I − M₀) pour R ≥ 2 : fait sur une plage finie (R ≤ 11), pas démontré.
- Le dual MDS d'un code MDS, et le dual d'un code de Reed–Solomon généralisé : de mémoire (MacWilliams et Sloane). La forme utile du point 2.4 est démontrée directement.
- Les références de Valiant 1977, Friedman (borne sur les corps finis), Lokam 2000, Gohberg 1982, Kailath 1980, Newman 1972, MacWilliams 1977 et des travaux sur le calcul de Schubert : non ouvertes.
- Le chapitre de Cohen 1989 et l'article de Buss, Frandsen et Shallit : en PDF, non ouverts ; résumés seulement.
- L'absence d'antériorité : moteurs de recherche limités (outil web indisponible), quelques requêtes.

## Sources

- Dias 2026 — F. Dias, Y. Lima, « Limits and Constants of OpenAI's Claimed ETH Refutation », arXiv:2611.00517v1 — [lu : HTML entier, formules dans leur TeX]
- OpenAI 2026 — « The Exponential Time Hypothesis is False », révision du 25 octobre 2026, `main_full_version.tex` au commit 3344da5 — [lu : sections 2.4, 2.5, 2.7]
- Wilkening 2008 — J. Wilkening, J. Yu, « A Local Construction of the Smith Normal Form of a Matrix Polynomial », arXiv:0809.2978 — [lu : ar5iv, sections 2.1 et 2.3]
- Gohberg 1982 — I. Gohberg, P. Lancaster, L. Rodman, « Matrix Polynomials » — [de mémoire ; cité par Wilkening 2008]
- Kailath 1980 — T. Kailath, « Linear Systems » — [de mémoire]
- Newman 1972 — M. Newman, « Integral Matrices » — [de mémoire]
- Valiant 1977 — L. G. Valiant, définition de la rigidité — [de mémoire ; définition lue chez Ramya 2020]
- Ramya 2020 — C. Ramya, « Recent Progress on Matrix Rigidity — A Survey », arXiv:2009.09460 — [lu : ar5iv, sections 1 et 2]
- Shokrollahi 1997 — M. A. Shokrollahi, D. Spielman, V. Stemann, « A Remark on Matrix Rigidity », Information Processing Letters 64(6) — [lu : notice et résumé]
- Lokam 2000 — S. V. Lokam, « On the rigidity of Vandermonde matrices », Theoretical Computer Science — [résumé seulement : extrait de recherche ; page de l'éditeur refusée]
- Tanner 2019 — [résumé seulement, d'après le dossier D]
- Cohen 1989 — N. Cohen, C. R. Johnson, L. Rodman, H. J. Woerdeman, « Ranks of Completions of Partial Matrices » — [lu : résumé de l'éditeur]
- Buss 1999 — J. F. Buss, G. S. Frandsen, J. O. Shallit, « The Computational Complexity of Some Problems of Linear Algebra », ECCC TR97-009, J. Comput. System Sci. 1999 — [lu : résumé ECCC]
- MacWilliams 1977 — F. J. MacWilliams, N. J. A. Sloane, « The Theory of Error-Correcting Codes » — [de mémoire]
- Reed 1960 — I. S. Reed, G. Solomon, « Polynomial Codes over Certain Finite Fields » — [lu à travers la page Wikipédia]
- Wang 2010 — C. Wang, T. Gou, S. A. Jafar, « Aiming Perfectly in the Dark — Blind Interference Alignment through Staggered Antenna Switching », arXiv:1002.2720 — [lu : notice]
- Jafar 2012 — S. A. Jafar, « Elements of Cellular Blind Interference Alignment », arXiv:1203.2384 — [lu : notice]
- Cadambe 2008, Bresler 2014, Neely 2011 — [résumé seulement, d'après le dossier D]
- Hillar 2011 — C. J. Hillar, F. Sottile, « Complex static skew-symmetric output feedback control », arXiv:1111.3501 — [lu : notice]
- Koana 2026, Tsur 2026, Kundu 2026, Firbas 2026, Jabal Ameli 2026, Wu 2026 — [titres seulement, liste arXiv]
