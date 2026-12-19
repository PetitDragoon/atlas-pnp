# CYC-0095 · Schémas à produit de clauses : absorption à plusieurs lignes de mesure, et écart entre √n et n/√log n

## Question

Avec le modèle défini plus bas :

1. **Absorption à plusieurs lignes.** Soit un groupe h dont l’espace de mesure a la dimension d au point t. Borner le nombre de points où k occurrences étrangères, de variables distinctes, peuvent avoir toutes leur variable dans un tel groupe, quand k > d. Donner l’énoncé le plus général que l’on sait démontrer sur des familles d’occurrences et des ensembles de points, et le comparer au cas d’une ligne rappelé dans les acquis.
2. **Plancher général.** Donner la meilleure borne inférieure démontrable du coût de tout schéma de type produit sur une famille explicite de formules. Dire si elle dépasse l’ordre 2^{Ω(√n)}. Si elle ne le dépasse pas, dire précisément ce qui arrête l’argument.
3. **Le schéma par horaires dans le modèle.** Vérifier que le schéma décrit plus bas est un schéma du modèle. Dire ce que vaut son nombre de lignes ρ_t au sens du modèle, le comparer au compte r·h·c du manuscrit, et dire si les planchers acquis pour ce schéma se lisent comme des planchers sur ρ_t.
4. **Petits cas exacts.** Sur de petites instances explicites, où les groupes et les affectations de clauses sont fixés en chaque point, calculer exactement le plus petit nombre de lignes de mesure pour lequel une déformation de degré au plus R existe. Le comparer à ce que donne le schéma par horaires sur les mêmes groupes. Dire s’ils diffèrent.
5. **Construction ou obstacle.** Donner soit un schéma du modèle dont le coût, sur une famille de formules expansives, passe sous le plancher acquis pour le schéma par horaires, soit l’obstacle précis qui reste.

Les questions 2 et 5 peuvent recevoir une réponse partielle, énoncée comme telle.

## Objets et conventions

Le modèle est celui de F. Dias et Y. Lima, « Limits and Constants of OpenAI’s Claimed ETH Refutation », arXiv:2611.00517v1 (31 octobre 2026), section 5, définition 5.1 et section 5.2, relus par la direction sur la version HTML le 9 décembre 2026.

**Formule.** F est une CNF sur x₁, …, x_n, à clauses d’au plus trois littéraux. I_e est l’ensemble des variables de la clause e. Les **occurrences** sont les couples o = (e, v) avec v ∈ I_e ; M est leur nombre. Chaque clause a un polynôme φ_e, de degré |I_e|, qui vaut 1 sur les affectations booléennes qui la satisfont et 0 sur les autres.

**Schéma à produit de clauses.** Un schéma pour F est la donnée de (a), (b) et (c).

- (a) **Déformation.** Pour chaque occurrence o = (e, v), un vecteur P_o(T) ∈ ℚ[T]^n de degré au plus R, avec P_o(0) = e_v (le v-ième vecteur de base). On pose H(T) = Σ_{x ∈ {0,1}^n} Π_e φ_e((⟨P_{e,v}(T), x⟩)_{v ∈ I_e}), de sorte que H(0) est le nombre de solutions et deg H ≤ M·R. Le **coefficient propre** de o est c_o(T) = (P_o(T))_v : un polynôme de degré au plus R avec c_o(0) = 1.
- (b) **Récupération.** Un ensemble fini de points X ⊂ ℚ ∖ {0}, des ordres q_t ≥ 0 pour t ∈ X, et une forme linéaire Λ sur les données de Hermite (f^{(j)}(t))_{t ∈ X, j ≤ q_t}, telle que Λ(f) = f(0) pour tout polynôme f de degré au plus M·R.
- (c) **Conceptions.** Pour chaque t ∈ X : un partage de {1, …, n} en groupes S_{t,1}, S_{t,2}, … ; un groupe α_t(e) pour chaque clause ; pour chaque groupe h, un sous-espace 𝓡_{t,h} ⊂ ℚ^{S_{t,h}} (l’espace engendré par les lignes de mesure), tels que, pour toute clause e, tout v ∈ I_e et tout groupe h ≠ α_t(e) :

  P_{e,v}(t) restreint aux coordonnées de S_{t,h} appartient à 𝓡_{t,h}.  (3)

**Grandeurs.** s_t est la taille du plus grand groupe au point t ; ρ_t = Σ_h dim 𝓡_{t,h} est le nombre de lignes de mesure ; un groupe est mesuré si 𝓡_{t,h} ≠ 0. Une occurrence o = (e, v) est **étrangère** au point t si v n’est pas dans le groupe α_t(e). Elle **perd sa variable** en t si c_o(t) = 0.

**Coût (type produit).** Le coût d’un point est κ(t) = max( 2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋)) ), et le coût du schéma est max_{t ∈ X} κ(t). Le nombre de points n’est pas facturé. **E_DL(F)** est le plus petit logarithme en base 2 du coût d’un schéma pour F. (La source facture aussi 2^{w_t}, où w_t est une largeur d’arbre qui vérifie w_t ≤ ρ_t ; ce terme est donc omis ici.)

## Ce qui est acquis

**De Dias et Lima 2026** (relu par la direction sur la source).

- **Lemme 6.1.** Si o = (e, v) est étrangère en t et que le groupe de v n’est pas mesuré, alors o perd sa variable en t.
- **Lemme 6.2 (produit qui s’annule).** Il existe un point t ∈ X où au plus q_t occurrences perdent leur variable. Preuve : G = Π_o c_o a un degré ≤ M·R et G(0) = 1 ; G s’annule en t à un ordre au moins égal au nombre d’occurrences qui y perdent leur variable ; si ce nombre dépassait q_t partout, Λ rendrait 0 sur G au lieu de 1.
- **Théorème 8.1.** Tout schéma pour F coûte au moins 2^{min(√((tw+1)/2) − 1, (tw+1)/2, ⌊n/2⌋)}, où tw est la largeur d’arbre du graphe primal de F (deux variables sont reliées si elles partagent une clause).
- **Théorème 8.3.** Sur une 3-CNF uniformément aléatoire à m = Δ·n clauses, Δ > 3, avec forte probabilité, le coût est 2^{Ω_Δ(√n)}.
- **Section 9 (ce qui reste ouvert).** Les auteurs écrivent que leur technique ne peut pas dépasser 2^{Õ(√n)}, sa seule contrainte étant (w + 1)·s + q ≳ tw. Ils décrivent ce qui comblerait l’écart par le haut : une conception sur un expanseur avec √n groupes, une largeur d’interaction O(√n), un ordre de Taylor O(√n) et O(1) ou un nombre polylogarithmique de lignes par groupe mesuré, qui donnerait 2^{Õ(√n)}. Et par le bas : un groupe mesuré de dimension un ne peut absorber deux occurrences étrangères (e, v) et (e′, v′), v ≠ v′, au point t que si le mineur c_{e,v}(t)·c_{e′,v′}(t) − p_{e,v,v′}(t)·p_{e′,v′,v}(t) s’annule, où p_{e,v,v′} est le coefficient de la forme P_{e,v} sur la variable v′ ; ce polynôme vaut 1 en T = 0, donc chaque telle paire est absorbée en au plus 2R points. Les auteurs disent ouvert d’en tirer une borne pour des groupes à plusieurs lignes.

**Du carnet, cycle CYC-0093** (démonstration version 2, audit accepté avec réserves, niveau 3).

- **Famille 𝓕(λ₀), λ₀ < 3.** Formules à n variables et n clauses, chaque clause formée de trois variables distinctes, chaque variable dans trois clauses ; M = 3n. B est la matrice d’incidence n × n, σ₂(B) sa deuxième valeur singulière ; on demande σ₂(B) ≤ λ₀ et l’on pose θ = 1 − λ₀/3. Pour λ₀ > 2√2, la famille contient presque toutes les formules biparties (3, 3)-régulières aléatoires (théorème publié cité, preuve non lue).
- **Mélange et coupe.** Pour F ∈ 𝓕(λ₀), toutes parties S de variables et T de clauses : |e(S, T) − 3|S||T|/n| ≤ σ₂·√(|S||T|), où e(S, T) compte les occurrences (e, v) avec v ∈ S et e ∈ T. Pour tout r ≥ 2, tout partage des variables en r parties de tailles ≤ 2n/r et toute affectation des clauses à ces parties, au plus M·(2/r + σ₂/3) occurrences ont leur variable dans la partie de leur clause.
- **Planchers du schéma par horaires**, avec le compte de lignes du manuscrit (r·h·c, voir plus bas) et des horaires quelconques dont les groupes ont au plus 2n/r variables : pour F ∈ 𝓕(λ₀), l’exposant est au moins (θ/(32 ln 2))·n·(ln ln 2n)²/ln(2n) dès que n ≥ 32·ln(2n)/(θ·ln ln(2n)), sans théorème extérieur ; et au moins de l’ordre de n·ln ln n/√ln n à partir d’un théorème publié cité, avec des constantes non chiffrées. Majoration : 4·n·(log₂ log₂ n)²/√(log₂ n) pour n ≥ 2^{2^{16}}.

**Le schéma par horaires** (manuscrit d’OpenAI « The Exponential Time Hypothesis is False », révision du 25 octobre 2026, section 2.7, étapes 1 à 4, relues par la direction dans le TeX public).

- Entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q. Chaque variable v a un horaire a_v ∈ [r]^Q, chaque clause e un horaire d_e ∈ [r]^Q. Les points sont t = 1, …, Q. Au point t, le groupe g est S_{t,g} = { v : a_v(t) = g } et α_t(e) = d_e(t).
- L’occurrence (e, v) porte l’étiquette u(e, v) = (a_v, d_e). Pour deux étiquettes u, w, E_{u,w} = { t : a_w(t) ≠ d_u(t) } et φ_{u,w}(T) = Π_{s ∈ E_{u,w}} (1 − T/s).
- M₀ est une matrice rationnelle indexée par les étiquettes, avec M₀[u, w] ≠ 0 seulement si |E_{u,w}| ≤ R − 1. Sur des coordonnées auxiliaires ζ indexées par les étiquettes, la ligne de remplacement de u est définie par ⟨P_u(T), ζ⟩ = ((I − M₀)ζ)_u + Σ_{w : M₀[u,w] ≠ 0} M₀[u, w]·φ_{u,w}(T)·ζ_w.
- Si h est le plus grand nombre d’occurrences portant une même étiquette, on prend h copies des coordonnées auxiliaires ; les occurrences de même étiquette vont dans des copies différentes ; la variable X_v est placée à la coordonnée u(e, v) de la copie de (e, v), les autres coordonnées de la copie valant zéro. La forme de l’occurrence est ⟨P_{e,v}(T), X⟩ = ⟨P_{u(e,v)}(T), ζ^{(copie de (e,v))}(X)⟩.
- Les mesures sont les lignes d’une matrice C à c lignes, c = rang(I − M₀), à travers laquelle I − M₀ se factorise. Elles sont appliquées à chaque copie et restreintes à chaque groupe. Le manuscrit en compte r·h·c au total.

## Résultats attendus

- **R1 · Antériorité.** Un résultat publié qui borne le nombre de points où une matrice de polynômes de bas degré, égale à l’identité en zéro, peut être proche d’une matrice à motif imposé ; ou qui étend la borne d’absorption à plusieurs lignes ; ou qui construit un schéma du modèle meilleur que celui du manuscrit. Donner la source exacte, ses hypothèses et leur traduction. Sinon, les références examinées et pourquoi elles ne s’appliquent pas.
- **R2 · Énoncés.**
  - (a) Question 1, démontrée, avec constantes.
  - (b) Question 2 : la famille, la borne, et ce qui arrête l’argument.
  - (c) Question 3, démontrée.
  - (d) Question 5 : une construction démontrée, ou l’obstacle énoncé avec précision. Un théorème publié peut être cité sans être redémontré, avec sa source exacte et la vérification de ses hypothèses.
- **R3 · Expérience.** Un programme exécutable, en Python avec la bibliothèque standard, en arithmétique exacte, qui :
  - contrôle par calcul exact toute identité finie sur laquelle repose R2 ;
  - répond à la question 4 sur une liste explicite de petites instances, en disant comment le minimum est certifié (ou encadré) ;
  - calcule, sur ces instances, le nombre de lignes du schéma par horaires au sens du modèle.

  Distinguer ce qui est calculé de ce qui est extrapolé.
- **R4 · Portée.** Ce que le résultat dit du modèle, ce qu’il ne dit pas d’un algorithme réel ni des voies hors du modèle.

## Exemples limites à traiter

- Aucune ligne de mesure (ρ_t = 0 partout) : retrouver le lemme 6.2 et ce qu’il force.
- Une seule ligne par groupe mesuré : retrouver la borne des 2R points.
- Une seule ligne par groupe, égale à la somme des variables du groupe.
- Des groupes qui ne changent pas d’un point à l’autre.
- Un seul point (|X| = 1) avec un ordre q élevé, puis beaucoup de points avec q = 0.
- Une formule dont les clauses n’ont aucune variable commune.
- Le schéma par horaires avec M₀ = 0, puis avec M₀ = I quand c’est permis.

## Hors périmètre

Toute conclusion sur P contre NP, sur l’hypothèse du temps exponentiel, sur la voie par contraction du manuscrit, ou sur un algorithme qui ne suit pas le modèle ci-dessus. Le résultat visé porte sur un modèle de coût déclaré.

## Réussite

Niveau 3 visé pour les questions 1 et 3 et pour la borne de la question 2 : des énoncés démontrés, critiqués et audités, et une expérience exacte. La question 4 est réussie si le calcul est rejoué et certifié. La question 5 peut rester ouverte ; le cycle donne alors :

- ce qui est démontré ;
- ce qui reste ouvert au même critère ;
- l’ingrédient qui manque.
