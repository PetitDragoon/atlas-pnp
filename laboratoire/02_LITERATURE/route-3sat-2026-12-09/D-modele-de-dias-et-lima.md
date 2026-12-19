# Route 3-SAT · Dossier D · Le modèle de Dias et Lima, l'idée du déterminant et ce qu'elle donne

Statut — Dossier de bibliothécaire rendu le 9 décembre 2026 au lead de la route « Accélérer 3-SAT ». Agent Claude Opus, contexte neuf. Lecture de Dias et Lima sur la version HTML d'arXiv, entière, mais à travers un outil qui résume : les formules sont celles que rend le résumeur, demandées telles quelles, non comparées caractère par caractère. Les démonstrations des sections 4 et 7 de ce dossier sont des déductions du bibliothécaire, ni critiquées ni auditées : rien ici n'a le statut d'un résultat de cycle.  
Relevé — 2026-12-09

## Questions et réponses

**Le plancher du carnet vaut-il pour tout schéma du modèle de Dias et Lima ?** On ne sait pas. Le modèle contient le schéma par horaires, mais il est bien plus libre : déformation quelconque, mesures propres à chaque point, nombre de points gratuit. Le meilleur plancher connu pour tout schéma du modèle reste 2^{Ω(√n)} sur les formules expansives. Aucun schéma du modèle n'est connu qui fasse mieux que le manuscrit.

**L'idée du déterminant est-elle juste ?** Oui, après deux retouches. Elle redonne le lemme clé de Dias et Lima (familles d'une occurrence) et leur borne d'absorption (familles de deux), et l'étend sans peine à d lignes de mesure. Mais elle ne donne qu'un compromis « lignes × taille des groupes ≳ n », donc encore 2^{Ω(√n)}.

**Que manque-t-il pour aller plus loin ?** Un argument qui se serve du fait que les coefficients libres, ceux qui restent dans le groupe de la clause, sont eux aussi des polynômes de degré R. Le rang en un point les traite comme arbitraires. C'est une question de rigidité d'une matrice polynomiale dont le motif libre change d'un point à l'autre : rien de publié ne la traite.

## Ce que le carnet savait déjà

Requêtes, depuis la racine du projet, le 9 décembre 2026.

- `memoire.py mots "Dias Lima absorption produit de clauses"` : aucune fiche ne contient tous les mots ; en tête, `14-limites-compression`, puis le cadrage du 7 décembre (`2026-12-07-blocage-accelerer-3-sat-...`) et `11-sat-sous-exponentiel`. Le reste (familles OpenAI Math 303, 299, 291…) est hors sujet.
- `memoire.py mots "borne absorption"` : seulement des familles de la veille OpenAI Math, sans rapport.
- Par le sens, « plancher pour tout schéma d'interpolation à produit de clauses, borne d'absorption plusieurs lignes de mesure » : le cadrage du 8 décembre (horaires partiels), la fiche du cycle 89, le concept « Mesurer les dépendances entre groupes de variables », la fiche 14, la résolution du 29 novembre (déformation et interpolation).
- Par le sens, « chute de rang d'une matrice polynomiale et multiplicité de la racine du déterminant » : familles 239, 135, 142, la résolution cap set par le rang, la fiche 16 sur les coupures affines. Aucune ne donne l'énoncé de multiplicité employé ici.
- Par le sens, « le schéma par horaires est-il un cas particulier d'un modèle plus général de déformation » : le cadrage du 8 décembre, la preuve simplifiée de Kintali 2026, le concept « Reconnaître une limite de méthode », la fiche du cycle 89.
- `grep 2611.00517` sur les dossiers : le dossier S (section Q6), le dossier I (`route-3sat-2026-12-07/I-minrang-et-rigidite.md`), le dossier T, le dossier H du 8 décembre et la littérature du cycle 89.

Lues en entier : les fiches des cycles 89 et 93, la fiche 14, le dossier S, et les passages du dossier I sur Dias et Lima et la rigidité.

Ce que le carnet savait : le modèle de coût par point, la Définition 5.1 en trois lignes, le lemme 6.2, les planchers en √n et n^{1/3}, l'absorption par mineurs 2 × 2 (dossier I, [lu]) et les quatre questions ouvertes. Il ne savait pas : les lemmes 6.1 et 7.1 en détail, la remarque 6.3, l'argument « pas de voisinage de t », le rôle exact des hypothèses H1 à H3, la condition « la conception en √n amènerait 2^{Õ(√n)} », ni que les 33 000 derniers caractères du HTML ne sont que du code. Le carnet ne contenait aucun lien entre le lemme de Dias et Lima et un déterminant.

## 1. Le modèle de Dias et Lima, lu en entier

Source : Dias 2026, arXiv:2611.00517v1, version HTML, 133 416 caractères. Les 100 000 premiers contiennent tout le texte ; les 33 416 derniers sont le programme de l'annexe C, codé en base 64, cité ici pour mémoire [lu]. La bibliographie a 56 entrées [lu].

### Le schéma à produit de clauses (section 5, Définition 5.1) [lu]

Cadre : F est une CNF sur x₁, …, x_n, à clauses d'au plus k littéraux. I_e est l'ensemble des variables de la clause e. O = {(e, v) : v ∈ I_e} est l'ensemble des occurrences, M = |O|. b borne le nombre d'occurrences d'une variable. Pr(F) est le graphe primal (deux variables d'une même clause sont reliées), G_F le graphe d'incidence.

- **(a) Déformation.** Pour chaque occurrence o = (e, v), un vecteur P_o(T) ∈ ℚ[T]^n de degré ≤ R, avec P_o(0) = e_v. On pose H(T) = Σ_{x ∈ {0,1}^n} ∏_e φ_e(⟨P_{e,v}(T), x⟩)_{v ∈ I_e}, de sorte que H(0) = #F et deg H ≤ MR. Le **coefficient propre** est c_o(T) = (P_o(T))_v : deg c_o ≤ R, c_o(0) = 1.
- **(b) Récupération.** Un ensemble fini X ⊂ ℚ ∖ {0}, un ordre q_t ≥ 0 pour chaque t ∈ X, et une forme linéaire Λ sur les données de Hermite (f^{(j)}(t))_{t ∈ X, j ≤ q_t}, telle que Λ(f) = f(0) pour tout f ∈ ℚ[T] de degré ≤ MR.
- **(c) Conceptions.** Pour chaque t ∈ X : une partition de [n] en groupes S_{t,h} ; un groupe α_t(e) pour chaque clause ; un sous-espace 𝓡_{t,h} ⊆ ℚ^{S_{t,h}} pour chaque groupe (l'espace engendré par ses lignes de mesure). Condition (3) : pour toute clause e, toute v ∈ I_e et tout groupe h ≠ α_t(e), P_{e,v}(t)|_{S_{t,h}} ∈ 𝓡_{t,h}.
- **Grandeurs dérivées.** s_t = max_h |S_{t,h}| ; ρ_t = Σ_h dim 𝓡_{t,h}, le nombre de lignes de mesure ; un groupe est **mesuré** si 𝓡_{t,h} ≠ 0, et μ_t compte les groupes mesurés ; le **graphe d'interaction** 𝓘_t a pour sommets les groupes, et pour chaque clause e l'ensemble {α_t(e)} ∪ {h ≠ α_t(e) : P_{e,v}(t)|_{S_{t,h}} ≠ 0 pour un v ∈ I_e} y forme une clique ; w_t = tw(𝓘_t).
- Une occurrence **perd sa variable** en t si c_o(t) = 0. Les auteurs affirment que la forme « produit de clauses » de l'algorithme du manuscrit (sections 2.1 à 2.8) est un cas de la définition, Hermite servant de récupération [lu, affirmation non démontrée dans le texte].

Le texte n'emploie pas « H1, H2, H3 » dans la définition. Ces noms n'apparaissent qu'à la section 9, comme les trois propriétés dont se servent les théorèmes 7.1 à 8.3, en plus de la borne de degré :

- **(H1) Restauration polynomiale en un point.** La dépendance de chaque occurrence en sa propre variable est un polynôme des paramètres, égal à 1 au point de restauration.
- **(H2) Récupération au degré générique.** H(0) est retrouvé par une règle exacte pour tous les polynômes jusqu'au degré a priori, pas seulement pour ceux de la forme particulière.
- **(H3) Évaluation facturée par décomposition.** Évaluer un point coûte au moins une exponentielle de la taille des groupes, de la largeur d'interaction et de l'ordre de Taylor.

### Le modèle de coût par point (section 5.2) [lu]

- Type « programmation dynamique » : κ(t) ≥ max(2^{s_t}, 2^{w_t}, C(n, min(q_t, ⌊n/2⌋))).
- Type « produit », celui du manuscrit : en plus, κ(t) ≥ 2^{ρ_t}, car on énumère tous les uplets de lectures.
- Un schéma tourne en temps T si max_{t ∈ X} κ(t) ≤ T.

Ce qui n'est pas facturé : le nombre de points |X| (le coût est un maximum, pas une somme) ; la taille binaire des coefficients ; le calcul des conceptions et des déformations ; Λ au-delà du terme binomial ; et, pour les lignes, seulement un bit chacune (pas de facteur log(2D + 1)). Les groupes mesurés couvrent les arêtes de 𝓘_t, d'où w_t ≤ μ_t ≤ ρ_t [lu]. Un évaluateur qui compterait aussi à l'intérieur des groupes par programmation dynamique ne paierait pas 2^{s_t} : le modèle ne le couvre pas [lu].

### Lemmes et théorèmes, preuves en trois lignes [lu]

- **Lemme 6.1.** Soit o = (e, v) avec v ∈ S_{t,h}, h ≠ α_t(e). (i) Si h n'est pas mesuré, c_o(t) = 0. (ii) Si c_o(t) ≠ 0, h est mesuré et voisin de α_t(e) dans 𝓘_t. Preuve : (3) avec 𝓡 = 0 force la restriction nulle, donc sa coordonnée v ; si c_o(t) ≠ 0, la restriction est non nulle, donc 𝓡 ≠ 0 et h entre dans la clique de e.
- **Lemme 6.2 (produit qui s'annule).** Avec Z_t = {o : c_o(t) = 0}, il existe t ∈ X tel que |Z_t| ≤ q_t. Preuve : G = ∏_o c_o est de degré ≤ MR et G(0) = 1 ; G s'annule en t à l'ordre ≥ |Z_t| ; si |Z_t| > q_t partout, toutes les données de Hermite de G sont nulles, donc Λ(G) = 0, contre Λ(G) = G(0) = 1.
- **Remarque 6.3.** La preuve n'emploie que deg G ≤ MR, G(0) = 1 et l'exactitude de Λ jusqu'à MR ; elle s'étend aux déformations à plusieurs paramètres ; elle tombe quand l'exactitude est de degré inférieur à deg G (forme parité).
- **Théorème 7.1.** Au point du lemme 6.2 : (i) tw(Pr F) ≤ (w_t + 1)s_t − 1 + q_t ; (ii) supprimer au plus q_t + b·μ_t·s_t arêtes de G_F laisse chaque composante dans un seul groupe, avec ses clauses. Preuve de (i) : on retire les occurrences de Z_t ; le reste du graphe primal est dans l'éclatement de 𝓘_t (lemme 6.1) ; on éclate une décomposition arborescente de 𝓘_t et on ajoute les ≤ q_t variables retirées à chaque sac.
- **Théorème 7.2.** Coût n^c : (a) type programmation dynamique, tw(Pr F) ≤ (c log₂ n + 1)c log₂ n + 2c = O(log² n) ; (b) type produit, après suppression de 2c + b c² log₂² n arêtes, composantes d'au plus c log₂ n variables, d'où O(log³ n) à b borné. Preuve : s_t, w_t, ρ_t ≤ c log₂ n ; C(n, j) ≤ n^c force q_t ≤ 2c ; on applique 7.1.

### La borne d'absorption pour une ligne (section 9) [lu]

- **Énoncé.** Un groupe mesuré de dimension 1 ne peut absorber deux occurrences étrangères (e, v), (e′, v′), v ≠ v′, au point t que si le mineur c_{e,v}(t)·c_{e′,v′}(t) − p_{e,v,v′}(t)·p_{e′,v′,v}(t) s'annule. Ce polynôme vaut 1 en T = 0, donc chaque paire est absorbée en au plus 2R points. Les occurrences d'une même variable s'absorbent ensemble sans coût.
- **p n'est pas défini dans le texte** [lu]. La lecture naturelle [déduit] : p_{e,v,v′}(T) = (P_{e,v}(T))_{v′}, le coefficient de l'occurrence (e, v) sur la variable v′. « Absorber » veut dire : v, v′ ∈ S_{t,h}, α_t(e), α_t(e′) ≠ h, et les deux restrictions sont dans un même 𝓡_{t,h} de dimension 1. La matrice 2 × 2 des coefficients des deux occurrences sur v et v′ a alors un rang ≤ 1, et son déterminant est ce mineur, de degré ≤ 2R.
- **Pourquoi pas plusieurs lignes.** Les auteurs n'en donnent aucune raison. Ils écrivent seulement que transformer cela en une borne pour des groupes à plusieurs lignes est ouvert [lu].

### Planchers, avec leurs hypothèses [lu]

- **Corollaire 7.3 (chemins).** P_n = ∧_{i<n}(x_i ∨ ¬x_{i+1}), b = 2, type produit : coût ≥ 2^{min(√(n/2) − 1, (n/4)^{1/3})} = 2^{Ω(n^{1/3})}. Preuve : couper un chemin en morceaux de ≤ s variables demande ⌈n/s⌉ − 1 coupes ; donc q + 2μs ≥ n/s − 1 ; on sépare les cas q grand et μ grand.
- **Théorème 8.1 (largeur d'arbre).** Type programmation dynamique (donc aussi produit) : coût ≥ 2^{min(√((τ+1)/2) − 1, (τ+1)/2, ⌊n/2⌋)}, τ = tw(Pr F). Preuve : 7.1(i) donne (w_t + 1)s_t ≥ τ + 1 − q_t, puis deux cas.
- **Lemme 8.2.** 3-CNF uniforme, m = Δn, Δ > 3 : tw(Pr F) ≥ c_Δ n avec forte probabilité. Preuve par séparateur, avec les lemmes A.1 (tout ensemble de n/3 à 2n/3 variables partage au moins m/3 clauses avec son complément) et A.2 (tout ensemble de j variables est dans au plus C_Δ·j·log(en/j) clauses, C_Δ ≥ 3e²Δ).
- **Théorème 8.3.** Même modèle aléatoire. Le schéma coûte 2^{Ω_Δ(√n)} avec forte probabilité, (a) sur la formule à occurrences bornées F* du manuscrit (copies sur des cycles de Tovey 1984 ; Pr F est un mineur de Pr F*), (b) sur les feuilles de la sparsification qui préserve le comptage.

### Questions ouvertes et ce qui échappe au modèle [lu]

- Combler l'écart entre 2^{Ω(√n)} et 2^{O(ρ(n))}, ρ(n) = n(log log n)²/√log n, sur les entrées expansives à densité bornée. La technique ne peut pas dépasser 2^{Õ(√n)} : sa seule contrainte, (w + 1)s + q ≳ tw, est satisfaite par s = w = q = √n.
- **Côté haut, une conditionnelle.** Une conception sur un expanseur à √n groupes, largeur d'interaction O(√n), ordre de Taylor O(√n), et O(1) ou polylog lignes par groupe mesuré « amènerait » le schéma à 2^{Õ(√n)}. Ni affirmée, ni conjecturée : c'est l'un des deux ingrédients pour réduire l'écart ; l'autre, montrer que les mesures ne peuvent pas absorber la coupe, est ouvert.
- Étendre l'absorption à plusieurs lignes.
- Largeur d'arbre entre ω(log n) et O(log² n) : un tel schéma peut-il être polynomial ?
- Limites analogues pour la forme parité et pour la contraction de tenseurs (« la question suivante naturelle », section 12).
- **Pas de voisinage de t.** Si la conception valait pour tout T près de t, elle vaudrait identiquement, donc en T = 0, et chaque variable coupée devrait être mesurée une à une. Des données de Taylor bon marché obtenues autrement (développement en modes, annexe D du manuscrit) ne sont pas exclues.
- **Échappent au modèle.** La forme parité (produit dans une algèbre tronquée, Hermite exacte jusqu'à environ nR < MR, le lemme 6.2 tombe). La contraction de tenseurs (récupération « effilée » sur un anneau 2-adique, exacte seulement modulo une puissance de 2, et données de Taylor remplacées par des modes : H2 et H3 violées). Un schéma polynomial sur les 3-CNF aléatoires doit violer la borne de degré ou l'une de H1 à H3.
- Les auteurs notent que l'expansion n'arrête pas toute méthode : l'élimination de Gauss résout les formules de Tseitin sur expanseurs.

### Les annexes [lu]

- **A** : lemmes A.1 et A.2 ci-dessus.
- **B** : constantes. Proposition 4.1 : le temps certifié est au moins 2^{(K₀M₀ + s)/√λ}, K₀ = 2π√(24·2^{17})/ln 2 ≈ 16 077 ; pas de gain sur la force brute tant que log₂(n + m) ≤ (2K₀)² ≈ 1,03 × 10⁹ ; pour m = 4,26n, log₂ n > 5,3 × 10¹¹. M₀ = 12m − 6n pour une 3-CNF dont chaque variable apparaît au moins trois fois. Proposition B.2 : ρ(n) ≥ n pour tout entier 66 ≤ n ≤ 10^{2390} (logarithmes naturels) ; en base 2, ρ₂(n) < n seulement pour n > 2^{65536}.
- **C** : le programme `limits_experiments.py` (expériences E0 à E5) ; aucun énoncé mathématique. Les sections D.4, D.5, D.11, D.15 citées dans ses commentaires sont celles du manuscrit d'OpenAI, pas de Dias et Lima.

## 2. Le schéma par horaires est-il dans ce modèle ?

Vocabulaire des fiches des cycles 89 et 93. Statut de chaque ligne : [déduit], à partir de l'énoncé du cycle 89 (`laboratoire/01_PROBLEM/cycle-0089/spec.md`) et du dossier S, Q1 à Q3.

- **Points.** X = [Q] ⊂ ℚ ∖ {0}, ordre q_t = q = ⌊3nR/Q⌋ en chaque point. Condition (b) : Q(q + 1) > 3nR ≥ MR pour une 3-CNF, donc l'interpolation de Hermite est exacte jusqu'au degré MR. Conforme.
- **Groupes.** S_{t,g} = {v : a_v(t) = g} et α_t(e) = d_e(t). Les horaires sont exactement des partitions par point : toute conception de Dias et Lima a ses « horaires », avec r = nombre maximal de groupes.
- **Déformation.** ⟨P_u(T), ζ⟩ = ((I − M₀)ζ)_u + Σ_{w : M₀[u,w] ≠ 0} M₀[u,w]·φ_{u,w}(T)·ζ_w, φ_{u,w}(T) = ∏_{s ∈ E(u,w)}(1 − T/s). Degré ≤ R − 1 car M₀ est admissible (|E(u, w)| ≤ R − 1) ; P_u(0) = e_u car φ(0) = 1. Coefficient propre : 1 − M₀[u,u] + M₀[u,u]·φ_{u,u}(T). (a) est satisfaite, avec une réserve : le manuscrit écrit la déformation sur les coordonnées fictives ζ indexées par les étiquettes (avec h occurrences par étiquette), et je n'ai pas vérifié le passage de ζ aux variables x. Dias et Lima affirment l'inclusion sans la détailler.
- **Condition (3).** En t, le terme libre φ_{u,w}(t)ζ_w s'annule dès que a_w(t) ≠ d_u(t), c'est-à-dire dès que la variable de w n'est pas dans le groupe de la clause de u. Ce qui reste hors du groupe est ((I − M₀)ζ)_u, qui se factorise par la matrice de mesures C. Donc 𝓡_{t,g} = projection de l'espace des lignes de C sur les coordonnées du groupe g.
- **Lignes.** ρ_t ≤ r·rang(C) = r·h·c = L, exactement le nombre de lignes du carnet : le facteur r vient de ce que chaque ligne de C est découpée en r morceaux, un par groupe.
- **Coût.** s_t ≈ 2n/r ; w_t ≤ r ; C(n, q) pour Taylor ; 2^{ρ_t} pour les lignes. Le modèle du carnet facture en plus log(2D + 1) par ligne et fait le produit des trois facteurs au lieu du maximum. Ces deux écarts ne changent l'exposant que d'une constante ou d'un terme d'ordre inférieur ; je n'ai pas refait l'optimisation, et l'ordre n(log log n)²/√log n dans le coût de Dias et Lima reste à démontrer [déduit, non vérifié].

**Ce que le modèle de Dias et Lima permet en plus du schéma par horaires.**

1. Le terme mesuré peut dépendre de T. Dans le manuscrit, il vaut (I − M₀)ζ à tous les points.
2. Le terme libre n'a pas à s'annuler aux points où la variable est hors du groupe de la clause. Il suffit que sa restriction tombe dans 𝓡_{t,h}. La contrainte |E(u, w)| ≤ R − 1, qui fonde les cycles 89 et 93, disparaît.
3. Les espaces de mesure sont propres à chaque point, et seule leur somme ρ_t est facturée, au maximum sur t.
4. Le nombre de points est gratuit ; seul l'ordre q_t de chaque point coûte. Avec |X| ≥ MR + 1 points, on peut prendre q_t = 0.

Le plancher du carnet porte donc sur un sous-modèle. Il ne se transporte pas tel quel.

## 3. L'idée du lead : vérification pas à pas

Notations. F = {o_1, …, o_k} est une famille d'occurrences o_i = (e_i, v_i) à variables distinctes. N_F(T) est la matrice k × k de coefficients N_{ij}(T) = (P_{o_i}(T))_{v_j}. Ainsi N_F(0) = I, deg det N_F ≤ kR, det N_F(0) = 1, donc det N_F ≢ 0 [déduit].

**Pas 1 · multiplicité et chute de rang.** Pour t ∈ ℚ, l'ordre d'annulation de det N_F en t est au moins k − rang N_F(t). C'est vrai sur tout corps. Preuve directe, sans forme de Smith : soit U une matrice constante inversible dont les k − ρ dernières colonnes engendrent ker N_F(t) ; les colonnes correspondantes de N_F(T)·U s'annulent en t, donc sont divisibles par T − t ; d'où (T − t)^{k−ρ} divise det(N_F U) = det N_F · det U [déduit]. Énoncé publié : pour une matrice polynomiale régulière, la somme des exposants de la forme de Smith locale en p(λ) égale la multiplicité algébrique de p dans det A, et le nombre d'exposants non nuls est la multiplicité géométrique, dim ker [lu, via résumeur : Wilkening 2008, section 2.3, théorème 7 et définitions 5 et 6 ; l'égalité « exposants non nuls = dim ker A(λ₀) » pour p = λ − λ₀ est une conséquence immédiate, pas une phrase de l'article]. La source classique est Gohberg 1982, chapitre sur les multiplicités partielles [de mémoire, livre en PDF ou papier, non ouvert]. Le lead a raison sur ce pas.

**Pas 2 · « ligne de mesure ».** Dans le modèle, une ligne de mesure est un vecteur de base de 𝓡_{t,h}, sous-espace de ℚ^{S_{t,h}} ; ρ_t = Σ_h dim 𝓡_{t,h} [lu]. Les mesures sont donc locales à chaque groupe : il n'y a pas d'« image des mesures » globale.

**Pas 3 · le rang de N_F(t).** Supposons, comme le lead, qu'en t aucune variable de F ne soit dans le groupe α_t(e_i) d'une clause de F. Alors, pour chaque i et chaque groupe h contenant des variables de F, la ligne i restreinte aux colonnes de h est la projection d'un vecteur de 𝓡_{t,h}. Donc rang N_F(t) ≤ Σ_{h touché par F} min(k_h, dim 𝓡_{t,h}) ≤ ρ_t, où k_h est le nombre de variables de F dans h [déduit]. Le lead a raison, et la borne est même plus fine : seuls comptent les groupes touchés.

**Retouche A · l'hypothèse « aux mêmes points » n'est pas nécessaire.** Notons mauvais_F(t) le nombre de i tels que α_t(e_i) contient une variable de F. On retire ces lignes : rang N_F(t) ≤ mauvais_F(t) + ρ_t(F), avec ρ_t(F) = Σ_{h touché} dim 𝓡_{t,h} [déduit]. Les facteurs (T − t) en des points distincts sont premiers entre eux, d'où, pour tout Θ ⊆ X :

  Σ_{t ∈ Θ} (k − mauvais_F(t) − ρ_t(F)) ≤ kR.  (★)

On n'a besoin d'aucun point où toute la famille est séparée : chaque point paie ce qu'il peut.

**Retouche B · le rapport au lemme 6.2.** (★) n'emploie pas Λ. La version avec Λ généralise exactement le lemme 6.2 : pour des familles disjointes F_1, …, F_m à variables distinctes, il existe t ∈ X tel que Σ_j (|F_j| − rang N_{F_j}(t)) ≤ q_t. Preuve : G = ∏_j det N_{F_j} a degré ≤ R·Σ|F_j| ≤ MR et G(0) = 1 ; son ordre en t est au moins Σ_j (|F_j| − rang) ; on conclut comme Dias et Lima [déduit]. Avec des familles d'un élément, |F| − rang = 1 si et seulement si c_o(t) = 0 : c'est le lemme 6.2. Le lead a raison de dire « cas des mineurs d'ordre 1 », à ceci près que c'est un produit de mineurs d'ordre 1, et la version avec Λ.

**Retouche C · l'absorption à d lignes est immédiate.** Si k occurrences de variables distinctes sont toutes dans un groupe h, avec des clauses affectées ailleurs, et si dim 𝓡_{t,h} ≤ d < k, alors det N_F s'annule en t à l'ordre ≥ k − d. Pour une famille fixée, cela n'arrive qu'en au plus kR/(k − d) points [déduit]. Avec k = 2, d = 1, on retrouve les 2R points de Dias et Lima. Pour k = 2d, au plus 2R points. Ce qui reste ouvert n'est donc pas l'absorption elle-même, c'est d'en tirer un coût.

**Ce que l'idée donne au mieux (déduit, non audité).** Formules de la famille 𝓕(λ₀) du cycle 93 : graphe d'incidence biparti (3, 3)-régulier, deuxième valeur singulière ≤ λ₀ < 3, M = 3n.

1. *Beaucoup d'occurrences étrangères en chaque point.* Une clause est interne si ses trois variables sont dans son groupe. Par le lemme de mélange pour les graphes bipartis bi-réguliers, un groupe de s variables contient au plus (λ₀/(3(1 − s/n)))²·s clauses internes. Donc au moins (1 − (λ₀/3)² − o(1))·n clauses ont une occurrence étrangère, si s = o(n). Soit β > 0 la fraction correspondante des 3n occurrences.
2. *Famille aléatoire.* On tire k variables distinctes au hasard et, pour chacune, une de ses trois occurrences. En chaque t, E[mauvais_F(t)] ≤ (1 − β)k + k²s_t/n.
3. *Moyenne de (★)* sur Θ = X : Σ_t ρ_t ≥ |X|(βk − k²s/n) − kR, avec s = max s_t.
4. Avec k = βn/(2s) : max_t ρ_t ≥ k(β/2 − R/|X|).
5. Si |X| ≥ 4R/β, alors max ρ_t ≥ β²n/(8s). Sinon, Σ_t (q_t + 1) ≥ MR + 1 (le polynôme ∏(T − t)^{q_t+1} a des données nulles et ne s'annule pas en 0) force max q_t ≥ 3βn/4 − 1, et le terme binomial coûte 2^{Ω(n)}.
6. Donc coût ≥ 2^{max(s, ρ)} ≥ 2^{β√n/3} environ.

C'est le même ordre que le théorème 8.3, par une autre voie : le compromis « lignes × taille des groupes ≳ n ». Le théorème 7.1(ii) donne déjà ce compromis au point du lemme 6.2 (q + bμs ≥ nombre d'arêtes à couper, qui est linéaire sur un expanseur). L'idée du lead ne gagne rien sur Dias et Lima, mais elle se passe de la largeur d'arbre et de Λ (hors le pas 5).

**Pourquoi elle ne peut pas dépasser √n.** Les entrées (i, j) où v_j est dans le groupe de la clause e_i sont libres en t. Pour que (★) morde, la famille doit éviter ces entrées : k ≲ n/s, soit à peu près le nombre de groupes, comme l'écrivait le lead. Une conception avec une ou deux lignes par groupe passe alors (★) sans payer plus de n/s lignes. Le comptage des paires absorbées (retouche C, d = 1) n'y change rien : il force s ≲ q/β² quand chaque groupe n'a qu'une ligne, ce qui redonne encore 2^{Ω(√n)}.

**L'erreur cherchée.** Je n'en ai pas trouvé dans les pas 1 et 3. La faiblesse annoncée par le lead est juste, mais sa cause est mal placée : ce n'est pas la simultanéité des points (la retouche A la lève), ce sont les entrées libres croisées entre occurrences d'une même famille.

## 4. Antériorité et outils voisins

Requêtes génériques, sans donnée du carnet :
« matrix polynomial order of zero of determinant at least dimension of kernel partial multiplicities Smith form » ;
« matrix rigidity of a one-parameter family of matrices along a curve low rank plus sparse polynomial matrix » ;
« minimum rank completion of a partial matrix with prescribed pattern » ;
« index coding time-varying side information multiple rounds dynamic index coding » ;
« interference alignment time-varying channels symbol extensions degrees of freedom ; feasibility interference alignment ».

- **Rang d'une matrice polynomiale en plusieurs points.** Wilkening 2008 (forme de Smith locale, section 2.3) [lu, via résumeur] ; Gohberg 1982 [de mémoire]. L'inégalité Σ_t (k − rang A(t)) ≤ deg det A pour une matrice régulière en découle. Je n'ai trouvé aucun travail qui l'emploie pour minorer un nombre de mesures.
- **Rigidité le long d'une courbe.** Rien qui traite une famille A(t) = L_t + S_t avec rang L_t ≤ ρ et un support S_t qui change avec t. Les plus proches : Tanner 2019, une famille K(ε) à un paramètre qui montre que l'ensemble « bas rang + creux » n'est pas fermé, donc que la rigidité n'est pas semi-continue inférieurement [résumé seulement] ; Kumar 2020, un polynôme de degré poly(n) en n² variables nul sur toutes les matrices « bas rang + creux » [résumé seulement]. La notion vient de Valiant 1977 [de mémoire]. Le dossier I recense déjà Alman et Williams, Dvir et Edelman, Alman 2021 et 2026.
- **Complétion de rang minimal à motif imposé.** Cohen 1989 pose le problème ; la formule est connue pour les motifs en bande ; pour un motif quelconque, on n'a que des bornes partielles (le rang minimal est au moins le maximum sur les sous-motifs triangulaires, d'après des travaux de Woerdeman, en PDF) [résumé seulement, Encyclopedia of Mathematics et notices]. En chaque point, rang N_F(t) est une complétion : entrées libres sur le motif « dans le groupe », contraintes ailleurs. Ce qui manque est la version où les entrées libres sont des valeurs de polynômes de degré R.
- **Codage d'index à information latérale variable.** Lubetzky 2009 (déjà dans le carnet) ; Neely 2011, codage d'index dynamique pour la diffusion sans fil (arrivées aléatoires, techniques max-weight) [résumé seulement]. Le résumé d'outil mentionne un modèle à plusieurs tours où le graphe change à chaque tour, et où la transmission conjointe des tours bat les tours séparés ; je n'ai pas pu attribuer cette phrase avec certitude [résumé seulement, attribution incertaine]. L'analogie : un point = un tour, les groupes = l'information latérale du tour. Rien de lu ne borne le minrang conjoint quand les codes de chaque tour sont liés par un degré.
- **Alignement d'interférences.** Cadambe 2008 : sur des canaux variables dans le temps, K/2 degrés de liberté par alignement sur des extensions de symboles de plus en plus longues. Bresler 2014 : sans diversité temporelle, au plus 2 degrés de liberté, et le décompte équations contre inconnues ne prédit pas la faisabilité [résumé seulement]. L'analogie [déduit] : nos points jouent le rôle des extensions de symboles, et la question de Dias et Lima (les mesures peuvent-elles absorber la coupe ?) ressemble à celle de l'alignement de toutes les interférences dans un petit sous-espace. La grande différence : chez nous, les « précodeurs » sont des polynômes de degré R en T, donc très liés d'un point à l'autre ; dans l'alignement, la diversité est supposée générique.

Aucun de ces énoncés ne s'applique tel quel au modèle.

## 5. Suites publiques de Dias et Lima

Requêtes : le titre exact entre guillemets (recherche étendue) ; « Dias Lima clause-product scheme OpenAI ETH follow-up lower bound interpolation 2026 » ; « clause-product interpolation scheme lower bound expanders … absorption ».

- La page abs n'a qu'une version, v1 du 31 octobre 2026 [lu].
- Aucun travail retrouvé qui étende l'absorption à plusieurs lignes, comble l'écart, ou construise un schéma du modèle meilleur que le manuscrit.
- Rencontrés : Szeider 2026 (note Zenodo du 27 octobre 2026, seuil au-dessous duquel l'algorithme est une recherche exhaustive ; ne cite pas Dias et Lima, ne parle pas du schéma) [lu, page de notice] ; des pages de vulgarisation (lilting.ch, kingy.ai, piyushai.com, scholarbro) [titres et extraits seulement] ; une prépublication de mai 2026 sur l'interpolation faisable pour IPS, sans rapport [extrait seulement].
- Le dossier H du 8 décembre ne trouvait rien non plus.

L'absence n'est pas prouvée : trois recherches, et les travaux de décembre 2026 peuvent ne pas être indexés.

## 6. Réponse à la question du lead

**Le théorème le plus général retrouvé.** Le lemme 6.2 et le théorème 8.1 de Dias 2026, avec leurs hypothèses : (a) à (c) de la Définition 5.1, H1 à H3, coût par point de type programmation dynamique ou produit. Traduits dans le modèle du cycle : X = [Q], q = ⌊3nR/Q⌋, groupes donnés par les horaires, ρ_t ≤ L. Déduction : sur les formules de 𝓕(λ₀), la largeur d'arbre du graphe primal est linéaire [déduit : un expanseur à trou spectral a une largeur d'arbre linéaire ; non relu sur une source], donc tout schéma du modèle coûte 2^{Ω(√n)}. Le compromis (★) donne le même ordre.

**Le plancher du carnet ne s'étend pas par ces arguments.** Entre 2^{Ω(√n)} et 2^{Θ(n(log log n)²/√log n)}, rien n'est démontré pour le modèle général.

**Le modèle laisse-t-il la place à un schéma nettement meilleur ?** Honnêtement, on ne sait pas. Aucun argument connu, ni ceux de Dias et Lima, ni (★), ni l'absorption à d lignes, n'exclut la conception hypothétique de la section 9 : √n groupes, une ou quelques lignes par groupe, Taylor d'ordre √n. Le modèle donne trois libertés que le manuscrit n'utilise pas : un terme mesuré qui varie avec T, des mesures propres à chaque point, et des points gratuits. Mais personne n'a construit de telle conception, et le pas 5 montre qu'elle devrait vivre au bord de toutes les contraintes : chaque paire co-localisée au plus 2R fois parmi au moins 3nR/(q + 1) points.

**Ce qui l'interdirait, et la première étape qui manque.** Les entrées « dans le groupe » sont libres en un point, mais ce sont des valeurs de polynômes de degré ≤ R, et le groupe de chaque variable change d'un point à l'autre. L'étape manquante est donc un énoncé de rigidité d'une matrice polynomiale à motif mobile :

> Soit N(T) une matrice k × k de polynômes de degré ≤ R, N(0) = I. En chaque t ∈ X, N(t) = L_t + S_t, où S_t est porté par un motif Π_t (les entrées « dans le groupe ») et rang L_t ≤ ρ_t. Minorer max_t ρ_t en fonction de R, |X| et de la façon dont les motifs Π_t se renouvellent.

Pour le schéma par horaires, les cycles 89 et 93 répondent, parce que le motif est fixé par la distance de Hamming entre horaires et que L_t ne dépend pas de t. Pour le modèle général, rien de publié ne répond. Si une telle borne donnait, pour des motifs issus de groupes de taille s sur un expanseur, un nombre de lignes qui ne dépende pas du nombre de groupes (une fraction de n, comme dans les cycles 89 et 93), le plancher du carnet s'étendrait, au moins en ordre de grandeur ; si une suite de motifs y échappe, elle désigne le schéma meilleur.

## Non vérifié

- Le passage des coordonnées fictives ζ du manuscrit aux variables x, donc l'inclusion exacte du schéma par horaires dans la Définition 5.1 (affirmée par Dias et Lima sans détail).
- La définition de p_{e,v,v′} : absente du texte ; ma lecture est une déduction.
- Que l'ordre n(log log n)²/√log n reste celui du schéma par horaires dans le coût de Dias et Lima (sans facteur log(2D + 1), maximum au lieu de produit).
- La largeur d'arbre linéaire des formules de 𝓕(λ₀) : invoquée de mémoire.
- Toutes les déductions des sections 3 et 6 : ni critiquées, ni auditées, ni testées numériquement.
- La phrase sur le codage d'index à plusieurs tours : source non identifiée avec certitude.
- Les références de publication de Wilkening 2008 (version de revue), Gohberg 1982, Cohen 1989, Kumar 2020 : de mémoire ou d'après des notices.
- Gohberg 1982, Valiant 1977, Woerdeman : non ouverts (PDF ou livre).

## Sources

- Dias 2026 — F. Dias, Y. Lima, « Limits and Constants of OpenAI's Claimed ETH Refutation », arXiv:2611.00517v1 — [lu, HTML entier, via résumeur ; les 33 416 derniers caractères sont du code].
- OpenAI 2026 — manuscrit « The Exponential Time Hypothesis is False » — [non relu ici ; à travers le dossier S et l'énoncé du cycle 89].
- Wilkening 2008 — J. Wilkening, J. Yu, « A Local Construction of the Smith Normal Form of a Matrix Polynomial », arXiv:0809.2978 — [lu, ar5iv, via résumeur, section 2.3].
- Gohberg 1982 — I. Gohberg, P. Lancaster, L. Rodman, « Matrix Polynomials » — [de mémoire].
- Tanner 2019 — J. Tanner, A. Thompson, S. Vary, « Matrix rigidity and the ill-posedness of Robust PCA and matrix completion », arXiv:1811.05919 — [résumé seulement].
- Kumar 2020 — M. Kumar, B. L. Volk, arXiv:2003.12938 — [résumé seulement].
- Valiant 1977 — rigidité matricielle — [de mémoire].
- Cohen 1989 — N. Cohen, C. R. Johnson, L. Rodman, H. J. Woerdeman, « Ranks of completions of partial matrices » — [résumé seulement, notice].
- Lubetzky 2009 — codage d'index non linéaire — [notice arXiv lue ; déjà au carnet].
- Neely 2011 — M. J. Neely et coauteurs, « Dynamic Index Coding for Wireless Broadcast Networks », arXiv:1108.1977 — [résumé seulement].
- Cadambe 2008 — V. R. Cadambe, S. A. Jafar, alignement d'interférences, K/2 degrés de liberté — [résumé seulement].
- Bresler 2014 — G. Bresler, D. Cartwright, D. Tse, « Feasibility of interference alignment for the MIMO interference channel », arXiv:1303.5678 — [résumé seulement].
- Szeider 2026 — note Zenodo du 27 octobre 2026 — [lu, page de notice].
- Tovey 1984 — cité par Dias et Lima pour les cycles de copies — [titre seulement].
- Kintali 2026 — rencontré par la recherche par le sens — [non relu ici].
