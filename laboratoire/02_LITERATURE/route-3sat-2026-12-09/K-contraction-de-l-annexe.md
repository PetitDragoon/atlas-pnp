# Route 3-SAT · Dossier K · La contraction de l'annexe d'OpenAI : sa loi d'échange et la cause du √log

Statut — Dossier de bibliothécaire rendu le 9 décembre 2026 au lead de la route « Accélérer 3-SAT ». Agent Claude Opus, contexte neuf. Le TeX public de l'annexe (`quantitative-contraction.tex`) et de la réduction (`quantitative-reduction.tex`) a été lu en entier, en texte brut, dans le navigateur de la session, au commit 3344da5 : c'est la première lecture ligne à ligne de l'annexe par le carnet. Les analyses marquées [déduit] sont du rédacteur, non relues, non auditées. Rien ici n'a le statut d'un résultat de cycle.  
Relevé — 2026-12-09

## Questions et réponses

**Pourquoi la contraction de l'annexe s'arrête-t-elle à n/√log n ?** Parce qu'à chaque appel elle énumère des « uplets de modes », et que leur nombre est une fonction de partition : exp(Θ(√(N·p))), avec N variables de modes par poids et un budget de précision p. La récupération de Hermite effilée donne N·p de l'ordre de M²/u, où u est le nombre de niveaux de valuation 2-adique retenus. Or u ne dépasse pas une fraction de log s, car chaque niveau est une coordonnée des étiquettes des sommets, et les r^{2a} paires d'étiquettes doivent toutes être peuplées par les M arêtes.

**Est-ce le même verrou que la voie par interpolation ?** Pour moitié. La racine carrée a une autre source : un dénombrement de partitions, pas l'écart-type d'une binomiale. Le plafond logarithmique, lui, a la même source : des étiquettes dans [r]^a dont toutes les paires doivent être peuplées, exactement comme les horaires ([r]×[r])^Q du manuscrit.

**Quel ingrédient manque ?** Pour un gain, des niveaux de localisation en nombre ω(log M) sans exiger que toutes les paires d'étiquettes soient peuplées, ou un retour à F(0) dont le produit « modes par poids × précision » soit o(M²/u). Pour un plancher, une minoration de ce produit, ou du nombre de termes, dans un modèle qui couvre toute récupération 2-adique par jets tronqués. Aucune source lue ne donne l'un ou l'autre.

## Ce que le carnet savait déjà

Requêtes, depuis la racine du projet :

- `memoire.py mots "contraction tenseurs effilée Hermite"` : une seule fiche, le blocage « accélérer 3-SAT » (2026-12-07). `memoire.py mots "Majdoddin"` : le blocage, la fiche des mesures partagées, la résolution des seuils de Majdoddin, le cadrage des horaires partiels. `memoire.py mots "annexe contraction"` : la famille 378, la résolution des seuils, la résolution ETH, le blocage, et des familles sans rapport (119, 066, 101), la résolution VP ≠ VNP, le permanent creux.
- Par le sens, `mots_sens.py -k 10`, trois questions :
  - « pourquoi la contraction de réseaux de tenseurs s'arrête à n sur racine de log n » : blocage « accélérer 3-SAT » (section T3), concept « préserver les annulations », résolution des seuils (section 3), famille 379, résolution VP ≠ VNP, blocage « recombiner les blocs », concepts « transporter un résultat » et « reconnaître une limite de méthode ».
  - « récupération de Hermite effilée, interpolation, déformation hors des hypothèses de Dias et Lima » : fiche 14, preuve simplifiée par remplacement spectral, cadrage des horaires partiels, résolution ETH, familles 017 et 338, mesures partagées, résolution des seuils.
  - « borne inférieure pour la contraction d'un réseau de tenseurs sur un graphe, largeur d'arbre, rang de bord » : blocage (T3), blocage des blocs (section Laakkonen), résolution des seuils (outils de borne inférieure), familles 379, 265, 089, 367, 174.
- Lues en entier : la résolution des seuils de Majdoddin, le blocage « accélérer 3-SAT », la fiche du plancher à horaires libres (cycle 93), la fiche 69, la résolution ETH, la famille 378, le blocage des blocs, la fiche des deux clauses ternaires (cycle 90), le dossier S. Lus en partie : l'annexe des tableaux de Majdoddin (section sur OpenAI et sections 2 à 4), le dossier P (passage sur Majdoddin).

Bilan.

- Le carnet savait, par le dossier S lu à travers un outil qui résume : r = 64 groupes, M passe à au plus 3M/32, M = O(s·8^{−d}), u = Θ(log s/2^d), exposants sommés géométriquement ; et que « le texte n'explique pas pourquoi on ne pourrait pas faire mieux ».
- Il savait, par la résolution des seuils : l'annexe est hors de la classe de Majdoddin (remarque 4.3), son seuil estimé est log₂ s* ≈ 4,4·10^10, et la porte ouverte de la classe est celle des configurations à trois groupes.
- Il savait, par le blocage : la récupération effilée viole les hypothèses de Dias et Lima ; le geste « déformer puis revenir » ressemble au rang de bord (T3), lecture non publiée pour la déformation de Cauchy.
- Il savait, par la fiche 69 : la contraction déformée à la Cauchy, le centre −1, et que le support des jets ne suffit pas pour décider.
- Il ne savait ni l'énoncé exact du théorème, ni la loi d'échange d'un niveau, ni que la racine carrée vient d'un dénombrement de partitions, ni que le plafond u = O(log s) vient de l'emballage des étiquettes, ni la remarque de Dias et Lima selon laquelle l'estimation du nombre d'uplets est presque atteinte.

## Point 2 · L'annexe dans son TeX

Source : `quantitative-reduction.tex` (énoncé, encodages) et `quantitative-contraction.tex` (preuve), commit 3344da5, lus en entier [lu]. Les deux fichiers ont été rendus en entier par le navigateur, sans troncature.

### L'énoncé et ses hypothèses

**Théorème de contraction booléenne** (`thm:tensor-contraction`, `quantitative-reduction.tex`, sous-section « Boolean tensor contraction ») [lu].

- Réseau : multigraphe biparti, un bit par arête, une table T_v en chaque sommet. Contraction : Z = Σ_{x ∈ {0,1}^{E}} Π_v T_v(x|δ(v)).
- Constantes fixées C, A, b. Entier s ≥ 2. Au plus Cs arêtes, degré maximal au plus ⌈s^{9/10}⌉, nombre de sommets polynomial en s.
- Anneau des entrées : B_{P₀,ℓ} = (ℤ/2^{P₀}ℤ)[V]/(V^ℓ), avec 1 ≤ P₀, ℓ ≤ Cs ; ℓ = 1 est permis.
- Accès aux entrées : chaque entrée se calcule en temps (s+𝓛)^b·2^{A·s^{9/10}} et en espace (s+𝓛)^b, où 𝓛 est la longueur des descriptions.
- Conclusion : contraction en (s+𝓛)^{O(1)}·2^{O(s/√log s)} opérations binaires et (s+𝓛)^{O(1)} bits d'espace, de façon déterministe.

**Emploi pour 3-SAT** [lu, même fichier].

- Densité bornée : un sommet par clause avec sa table, des arbres d'égalité ternaires par variable, chaque arête subdivisée par une égalité binaire pour rendre le réseau biparti. On prend s = n + m, P₀ = n + 1, ℓ = 1 ; le compte est le plus petit résidu modulo 2^{n+1}.
- Densité quelconque : sparsification, tests de parité, et un réseau à 2J sommets, J = ⌈n^{1/4}⌉, dont les fils indexent des sous-ensembles d'incidences. Le nombre de fils est O(n·log log n), d'où s = n·ν avec ν = ⌈log₂ λ⌉, et ℓ = P₀ = n + 1. Le facteur log log n est un coût d'encodage, pas un défaut de la contraction, comme l'avait dit le dossier S.

**Le paragraphe d'aperçu** (même fichier, juste après le théorème) [lu] : « With M wires and u retained valuation levels, the number of mode monomials is 2^{O(M/√u)} ». À la profondeur d, M = O(s·8^{−d}) et u = Θ((log s)/2^d), et les exposants se somment géométriquement.

### L'anneau des valeurs

[lu, `quantitative-contraction.tex`, « The coefficient ring and exact arithmetic »]

- λ = ⌈log₂ s⌉ et e = 4λ. On choisit f unitaire de degré e, irréductible modulo 2.
- 𝒪 = ℤ₍₂₎[U]/(f), 𝒦 = ℚ[U]/(f), 𝒜 = 𝒪[V]/(V^ℓ), 𝒜_p = 𝒜/(2^p). Le corps résiduel est 𝔽_{2^e}.
- La valuation v₂, minimum des valuations des coordonnées, est multiplicative. Les relevés des 2^e éléments du corps résiduel donnent des points d'interpolation à différences inversibles : Lagrange est valide dans 𝒜_p. Moins de s⁴ points servent.
- Chaque tenseur garde ses représentants entiers de sa précision de création (« relevé canonique ») ; les précisions croissent strictement le long d'un chemin de la récursion.

### Les paramètres d'un appel

[lu, « Parameters and collision packing »]

- H = ⌈s/⌊√λ⌋⌉ (un appel à au plus H arêtes est une feuille, sommée directement), r = 64, ε = 1/(128·1024) = 2^{−17}, Δ = ⌈s^{9/10}⌉.
- À la profondeur d : u_d = ⌊ελ/2^d⌋, a_d = 2·Σ_{j≤d} u_j, L = 2^a, D_arr = r^{2a}.
- Invariants : chaque enfant a au plus M/8 arêtes et degré au plus Δ ; donc H < M ≤ Cs·8^{−d} et d ≤ (log₂ λ)/6 + O(1).
- Conséquences : λ^{4/5} ≤ u ≤ M, a ≤ 4ελ, L et D_arr ≤ s^{1/1000}.
- **Conditions d'emballage** (`eq:tensor-packing-conditions`) : M ≥ 2·D_arr²·Δ, M ≥ L·D_arr, 2L ≤ Δ.

**Lemme d'emballage** (`lem:tensor-packets`) [lu].

- Les sommets de chaque côté reçoivent des étiquettes dans [r]^a, choisies de façon déterministe par espérances conditionnelles (Raghavan 1988).
- Les arêtes sont placées dans au plus 3M/L paquets de L cases ; une arête occupe la même case à ses deux bouts.
- Dans un paquet, pour chaque coordonnée, la paire non ordonnée des symboles (ligne, colonne) est fixée. Quand les deux symboles diffèrent, le bit i du numéro de case donne l'orientation dans la coordonnée i.
- Pour chaque coordonnée et chaque symbole, au plus 3M/r ports réels de chaque côté portent ce symbole.
- Preuve : avec des étiquettes uniformes, E Σ_γ (X_γ − M/D_arr)² ≤ 2MΔ, où X_γ compte les arêtes d'une paire d'étiquettes γ. Chaque classe est complétée (« padding ») au même nombre H_pad ≤ 3M/D_arr de cases, multiple de L. **Toutes les D_arr paires d'étiquettes sont complétées.**

### Un niveau de la récursion, pas à pas

**1. La déformation de Cauchy** (`eq:tensor-cauchy`) [lu].

- S = {−L, …, L−1}, 𝒞(T) = Π_{t∈S}(T − t), α = 2^{a+1}.
- Dans un paquet, pour une case de ligne x et une case de colonne y : W_xy(T) = 𝒞(T) / (𝒞′(0)·(T − (y − x))). C'est un polynôme de degré 2L − 1. Entre paquets différents, W = 0.
- W(0) = I. Et W_xy(t) = 0 sauf si y − x = t : **au nœud t, W(t) relie chaque case x à la case x + t** [lu ; la lecture « décalage » est la conséquence directe].
- F(T) = Σ_{X,Y ∈ {0,1}^M} A(Y)·B(X)·Π_x l_{Y_x}((W(T)X)_x), avec l₀(z) = 1 − z et l₁(z) = z ; A et B sont les produits des tenseurs des lignes et des colonnes. Degré au plus M(2L − 1). F(0) est la contraction cherchée.

**2. L'intégralité** (`lem:tensor-integrality`) [lu]. Pour t ∈ S, W(t + αz) est à coefficients dans 𝒪[z] et F(t + αz) dans 𝒜[z]. La raison : S est un système complet de résidus modulo 2^{a+1}, donc v₂(𝒞′(t)) = v₂(𝒞′(0)) pour tout t ∈ S. En dehors du facteur omis, W(t + αz) est même divisible par 2.

**3. La récupération de Hermite effilée** (`lem:tapered-hermite`) [lu].

- Énoncé. Soient 1 ≤ u ≤ a, M ≥ u, h = ⌈3M/u⌉. Pour t ∈ S∖{0} : i = v₂(t), q_t = h·max(0, u − i), D_t = L/2^i. Si F ∈ (𝒦[V]/(V^ℓ))[T] a un degré au plus M(2L − 1), si F(0) ∈ 𝒜 et F(t + αz) ∈ 𝒜[z] pour tout t ∈ S, alors F(0) modulo 2^p se déduit des F(t + αz) modulo 2^{p_t}, avec p_t = p + 8h·D_t + 8M(a + 1). Seuls les q_t premiers coefficients en z servent.
- Les multiplicités : Σ q_t ≥ L·h·u ≥ 3ML > M(2L − 1). Le nœud 0 n'est pas employé, ni les nœuds de valuation au moins u. Les nœuds impairs ont la plus forte multiplicité, h·u ≈ 3M.
- La formule est l'interpolation de Hermite ordinaire : F(0) = Σ_t E_t(0)·([F(t+αz)/E_t(t+αz)]_{<q_t})(−t/α), avec E_t(T) = Π_{q≠0,t} ((T − q)/(t − q))^{q_q}.
- La perte de précision : v₂(E_t(0)) = D·Σ_{j=1}^{a−i} (j/2^j)·(q(i+j) − q(i)) ≥ −6Dh, plus au plus 4M(a + 1) à l'évaluation en −t/α.
- **L'effilement.** Les multiplicités baissent de h = Θ(M/u) par niveau de valuation. Le texte compare : une multiplicité constante q* = Θ(M) sur les niveaux inférieurs à u donnerait une perte Θ(M·D_t) au dernier niveau retenu, contre O(M·D_t/u) ici. « The taper accounts for the factor 1/u in this estimate. »
- Bornes de précision (`eq:tensor-precision-bound`) : p ≤ s·λ^{O(1)}·2^{a_{d−1}} à l'entrée, p_t = O_C(M·D_t/u). Comme q_t > 0 impose D_t ≥ 2^{a_{d−1}+u}, le facteur 2^u absorbe la précision héritée ; d'où u ≥ λ^{4/5}, et le choix cumulatif a_d.

**En quoi elle n'est pas « exacte pour tout polynôme de degré borné »** [lu chez Dias et Lima, section 5.1 ; nuance déduite].

- Dias et Lima : la récupération est effilée, sur un anneau 2-adique ; F(0) n'est retrouvé que modulo 2^p, et seulement pour des polynômes qui vérifient des conditions d'intégralité. Ce n'est donc pas une fonctionnelle exacte pour tous les polynômes de degré borné : leur condition (b) tombe.
- [déduit] La formule de Hermite elle-même est exacte sur 𝒦 pour tout polynôme de degré au plus M(2L − 1). Ce qui n'est pas générique, c'est le passage des jets tronqués modulo 2^{p_t} à F(0) modulo 2^p : il exige F(t + αz) ∈ 𝒜[z] et F(0) ∈ 𝒜. Sans l'intégralité du point 2, la perte −6Dh rendrait la troncature fausse.
- Ce qui la rend valide ici : le lemme d'intégralité, la marge de précision p_t, et le fait que les données en chaque nœud sont calculées exactement modulo 2^{p_t}.

**4. Les modes** (« Modes for interactions between groups ») [lu].

- On fixe un nœud actif t, i = v₂(t) < u, D = L/2^i, et une valeur ζ ∈ 𝒪 de z. On groupe les sommets des deux côtés par leur symbole dans la coordonnée i : r = 64 groupes.
- W(t) est local : ajouter t retourne le bit i de la case, donc une paire (x, x + t) a des bits i différents, donc, dans un paquet dont les symboles diffèrent en i, des extrémités de même symbole.
- Passer de t à t + αζ crée des termes croisés. On découpe les colonnes en tuiles y = y₀ + 2^{i+1}·j, 0 ≤ y₀ < 2^{i+1}. Pour une ligne qui croise vers une tuile, v₂(t − y₀ + x) ≤ i. Développement géométrique (`eq:tensor-mode-expansion`) : W_xy(T) = Σ_{b ≥ 0, b+1 < p_t} [𝒞(T)/(𝒞′(0)(T − y₀ + x))]·(2^{i+1}/(T − y₀ + x))^b·j^b modulo 2^{p_t}.
- Une variable de mode Z par (paquet, tuile, b), de poids w_Z = b + 1, remplacée par L_Z(X) = Σ_{y dans la tuile} j^b·X_y. Son coefficient est divisible par 2^{w_Z}. Une source (le groupe de la tuile) et une cible (l'autre groupe du paquet).
- Au plus (3M/L)·2^{i+1} = 6M/D variables de chaque poids (`eq:tensor-mode-multiplicity`).
- Seuls comptent les uplets d'exposants β avec Σ_Z w_Z·β_Z < p_t (`eq:tensor-mode-budget`). Leur nombre (`eq:tensor-partition-count`) est exp(O(√(M·p_t/D))) = exp(O_C(M/√u)). Preuve : la série génératrice borne le nombre par exp(θ·p_t + (6M/D)·Σ_j −ln(1 − e^{−θj})), et Σ_j −ln(1 − e^{−θj}) ≤ π²/(6θ) ; on prend θ = √(M/(D·p_t)).

**5. Les enfants et le retour** (« The child networks and their descriptions ») [lu].

- Pour chaque uplet β et chaque groupe g ∈ [r] : un enfant. D'un côté, tous les sommets du groupe g, des deux côtés du réseau courant. De l'autre, un sommet par paquet, relié aux ports du groupe g de ce paquet. Le tenseur de paquet est l'extraction du coefficient de Z^β (modes ciblant g) dans le produit des facteurs de ligne, multipliée par Π_{source(Z)=g} L_Z(X)^{β_Z}.
- Identité exacte modulo 2^{p_t} (`eq:tensor-recursion-identity`) : F(t + αζ) = Σ_{β : Σ w_Z β_Z < p_t} Π_{g=1}^{r} Z_{g,β}, où Z_{g,β} est la contraction de l'enfant.
- Un enfant a au plus 6M/r = 3M/32 < M/8 arêtes ; un sommet de paquet a au plus 2L ≤ Δ ports. Une entrée de tenseur de paquet coûte exp(O(L·log s)) = exp(O(s^{9/10})).
- Retour : en chaque nœud actif, F(t + αz) modulo 2^{p_t} est interpolé à partir de M(2L − 1) + 1 valeurs ζ (relevés distincts d'éléments du corps résiduel), puis le lemme effilé rend F(0) modulo 2^p.

### La loi d'échange

**Les termes du coût d'un appel actif** (M arêtes, profondeur d) [lu pour chaque facteur ; regroupement déduit].

- nombre de nœuds actifs, au plus 2L ;
- nombre de valeurs ζ par nœud, M(2L − 1) + 1 < s⁴ ;
- nombre d'uplets de modes, exp(O(√(N_w·p_t))) avec N_w = 6M/D_t ;
- r enfants par uplet, chacun d'au plus 3M/32 arêtes.

Les trois premiers facteurs sont polynomiaux en s tant que L ≤ s^{1/1000}. Le seul facteur exponentiel est le nombre d'uplets.

**Les contraintes qui lient les paramètres.**

- Précision : p_t ≥ 8h·D_t ≥ 24M·D_t/u [lu, Dias et Lima, annexe B.1, d'après (D.5)].
- Modes : N_w ≤ 6M/D_t variables par poids [lu].
- Donc N_w·p_t ≍ M²/u, **indépendamment de D_t et du niveau i** [déduit, à partir des deux lignes précédentes]. Dias et Lima en tirent : θ·p_t + π²M/(D_t·θ) ≥ 2π·√(M·p_t/D_t) ≥ 2π·√24·M/√u ≥ 2π·√24·M/√(ελ) (en base e) [lu, annexe B.1].
- Niveaux : u ≤ a (hypothèse du lemme effilé), a ≤ 4ελ (car L, D_arr ≤ s^{1/1000}), qui vient de M ≥ 2·D_arr²·Δ avec D_arr = r^{2a} = 2^{12a} [lu].
- Enfants : r ≥ 48 pour que 6M/r ≤ M/8 ; le texte prend r = 64 [lu].
- Profondeur : u_d = ελ/2^d, pour que la précision héritée, en 2^{a_{d−1}}, soit absorbée par 2^u [lu].

**La récurrence sur les niveaux** [lu, « Time and space bounds »]. Le nombre d'enfants d'un appel actif de profondeur d est au plus s^{O(1)}·exp(O_C((s/√λ)·(√2/8)^d)), car M ≤ Cs·8^{−d} et u_d = Θ_C(λ/2^d). Le produit sur les O_C(log λ) profondeurs donne exp(O_C(s/√λ) + O_C(λ log λ)) = exp(O_C(s/√λ)) appels. Les feuilles coûtent 2^H, avec H = ⌈s/⌊√λ⌋⌉, du même ordre.

[déduit] Le raison √2/8 < 1 fait que **la racine domine** : l'exposant total est celui du premier niveau, à un facteur constant près. Dias et Lima le mesurent : les niveaux profonds ajoutent environ 15 % à l'exposant (expérience E5) [lu, section 4].

### D'où vient exactement le √log s

1. **La racine carrée** vient du dénombrement des uplets : ce sont des partitions pondérées d'un budget p_t, avec N_w couleurs par poids ; leur logarithme est d'ordre √(N_w·p_t) [lu : la borne par série génératrice]. Le texte ne donne qu'une majoration. Dias et Lima signalent qu'elle est presque atteinte : sur de petits cas, le nombre exact d'uplets est à 10–13 % de l'estimation dans l'exposant, et le rapport tend vers 1 (expérience E5) [lu, section 4, deuxième remarque].
2. **Le produit N_w·p_t ≍ M²/u** vient de l'effilement : la perte de Hermite est O(M·D_t/u) au lieu de Θ(M·D_t) [lu]. [déduit] L'effilement est optimal à une constante près dans ce cadre : la perte au niveau i est au moins (D_t/2)·(q(i) − q(i+1)), la contrainte Σ_i 2^{−i}·q(i) ≳ 4M vient du degré, et q s'annule au niveau u ; une pente maximale d'ordre M/u est donc forcée.
3. **Le logarithme** vient de u ≤ a ≤ 4ελ. [déduit] Chaque niveau de valuation i est lu sur une coordonnée i des étiquettes : le groupe au nœud t est le symbole en coordonnée v₂(t), et l'orientation est le bit v₂(t) de la case. Il faut donc autant de coordonnées que de niveaux. Et l'emballage demande que les D_arr = r^{2a} paires d'étiquettes soient toutes complétées à la même charge, avec une charge moyenne M/D_arr grande devant l'écart √(2MΔ). Donc r^{2a} ≤ M, à une puissance près : u ≤ a = O(log M / log r).

**Ce qui se passerait autrement** [déduit sauf mention].

- *Plus de groupes.* Les enfants rétrécissent plus vite (6M/r), mais D_arr = r^{2a} grandit : a, donc u, baisse comme 1/log r, et l'exposant de la racine M/√u monte. Aucun gain.
- *Moins de groupes.* Avec r < 48, un enfant n'a plus au plus M/8 arêtes ; avec r = 2, il peut en avoir 3M. La récursion ne descend plus.
- *Plus de niveaux de récursion.* La racine domine déjà : ajouter des niveaux ne change pas l'ordre.
- *Un autre ε, un autre seuil H.* Des constantes seulement. Majdoddin évalue le seuil à log₂ s* ≈ 4,4·10^10 avec les constantes du texte, et 3,7 à 5,9·10^5 avec des améliorations non prouvées [lu, section 3.9].
- *Des multiplicités constantes.* Perte Θ(M·D) au lieu de Θ(M·D/u) : le gain disparaît [lu, comparaison du texte].
- *u ≫ log s, si l'emballage le permettait.* Le nombre de nœuds et de valeurs ζ coûterait exp(O(a)) par appel ; avec u = a, l'exposant d'un appel serait de l'ordre de a + M/√a, minimal vers a ≈ M^{2/3}. Ce calcul heuristique situe le verrou : c'est l'emballage des étiquettes, pas le nombre de points d'interpolation, qui fixe u = O(log s). À vérifier : l'intégralité, la précision héritée et le coût des entrées de paquets (exp(L log s)) changent aussi quand L devient exponentiel.

**Ce que le texte dit, ou ne dit pas, d'une limite** [lu]. Il ne dit rien d'une limite. Il ne justifie que l'effilement, par la comparaison aux multiplicités constantes. Il ne discute ni l'optimalité du dénombrement des uplets, ni le plafond sur u, ni un exposant plus petit.

**Rapprochement avec la voie par interpolation** [déduit]. La structure des étiquettes est la même : horaires ([r]×[r])^Q avec D = r^{2Q} et la contrainte 12D² ≤ M dans le texte principal ; paires d'étiquettes [r]^a × [r]^a avec D_arr = r^{2a} et la contrainte 2·D_arr²·Δ ≤ M dans l'annexe. Le cycle 93 a montré que, pour l'interpolation, ne pas peupler toutes les étiquettes ne sauve rien au-delà d'un facteur log log n. La question analogue pour la contraction n'est pas posée dans les sources lues.

## Point 3 · Hors des deux modèles à plancher

### Majdoddin 2026, la classe « réécrire et fusionner »

Lu dans la version HTML (arXiv:2610.41622v1) : définition 4.2, remarques 4.3 à 4.5, section 3.9 (paragraphe « The polynomial-method algorithm »), passage « The open door » de la section 4.8 [lu].

- **Ce que dit l'auteur.** Remarque 4.3 : l'algorithme de l'annexe D d'OpenAI « uses the polynomial method and is not in the class ». Introduction : son point de croisement ne croît que polynomialement en l'exposant à économiser, donc il est hors de la classe de la borne inférieure. Section 3.9 : la méthode polynomiale « has the better shape, polynomial in 1/ē », mais une constante 10² à 10⁴ fois trop grande.
- **La classe** (définition 4.2) [lu]. (L1) une partition des arêtes en configurations ; (L2) pour chaque configuration et chaque bloc, une identité exacte en au plus 2^{o(m)} pièces, et le terme du niveau est le produit de ces sommes (« product identities ») ; (L3) des fusions, chacune utilisable si chaque configuration touche au plus deux de ses groupes ; (L4) chaque terme est évalué sous une fusion, une pièce à cheval sur deux groupes coûtant le log₂ de son rang ; (L5) construire une table coûte au moins son nombre d'entrées. RM_p : au plus p fusions par niveau ; les théorèmes de décroissance portent sur RM₂ équilibré et homogène.
- **Les propriétés violées** [déduit de la lecture des deux textes].
  - (L2) : l'annexe n'écrit aucune identité exacte par configuration. Elle déforme tout le réseau par un polynôme en T, calcule modulo 2^{p_t}, et ne retrouve F(0) que par une combinaison linéaire rationnelle de jets en 2L nœuds. Les termes ne sont pas des produits de pièces d'identités exactes.
  - Nombre de fusions : chaque nœud t groupe selon la coordonnée v₂(t), et u niveaux sont employés. Un niveau de l'annexe emploie donc Θ(log s) partitions différentes, pas deux. Les théorèmes 4.12 et 4.13 ne s'appliquent qu'à deux fusions ; « trois fusions ou plus » est le problème ouvert 4 de l'article.
  - (L5) : les tables des paquets ne sont jamais construites ; leurs entrées sont recalculées à la demande en exp(O(L log s)). L'instance fusionnée n'est pas une somme de clique pondérée, c'est un réseau booléen biparti contracté récursivement.
  - Le coût d'une pièce par le rang à travers deux groupes ne décrit pas l'économie de l'annexe : elle vient de la troncature 2-adique, qui tue tous les monômes de modes de poids au moins p_t.
- **La porte ouverte** (configurations hyperarêtes : touchant trois groupes ou plus d'une fusion) [déduit]. L'annexe ne passe pas par elle. Au nœud t, chaque paquet n'a que deux symboles dans la coordonnée v₂(t), donc ne touche que deux groupes de la fusion du nœud ; chaque mode a une source et une cible. L'annexe sort de la classe par l'algèbre (déformation, 2-adique, interpolation) et par le nombre de fusions, pas par la géométrie des configurations. Elle relève plutôt du problème ouvert 4 que du problème 5.

### Dias et Lima 2026

Lu dans la version HTML (arXiv:2611.00517v1) : introduction, section 4 (proposition 4.1 et remarques), section 5.1, section 9 (« What must change »), annexe B.1 [lu].

- **Les hypothèses violées.** Section 5.1 : la récupération effilée viole la condition (b) de la définition 5.1 (une fonctionnelle exacte jusqu'au degré MR), et les données de Taylor sont remplacées par un développement en modes. Donc la contraction échappe à leurs hypothèses, « in particular the conditions (H2) and (H3) of Section 9 ».
  - (H2) : H(0) est retrouvé par une règle exacte pour tous les polynômes jusqu'au degré a priori.
  - (H3) : évaluer un point coûte au moins exponentiellement en la taille d'un groupe, en la largeur d'interaction des groupes et en l'ordre de Taylor.
  - Section 9 : « Cheap Taylor data obtained in other ways, such as the mode expansion of the preprint's Appendix D, is not excluded. »
- **Ce qu'ils disent de la contraction.**
  - Proposition 4.1 : le temps que *certifie* la preuve est au moins 2^{(K₀·M₀ + s)/λ}, avec K₀ = 2π·√24·2^{17}/ln 2 ≈ 16 077 (exposant en s/λ dans l'extraction ; en s/√λ chez Majdoddin, voir « Non vérifié »). Il reste au-dessus de 2^n sauf si log₂(n + m) > 1,03·10^9.
  - L'estimation du nombre d'uplets n'est pas un simple jeu de l'analyse : elle est atteinte à 10–13 % près dans l'exposant sur de petits cas (expérience E5).
  - La condition u ≥ λ^{4/5} de (D.5) ne tient à la racine que si log₂ λ ≥ 85.
  - Leur quatrième question ouverte : des limites analogues pour la forme parité et pour la contraction. Rien n'est proposé.

### L'algorithme d'Anthropic

Lu à travers la fiche 378, le dossier S (README) et la résolution des seuils [lu à travers des fiches du carnet].

- Ingrédients communs : un réseau de tenseurs, une récursion qui regroupe les sommets en groupes, un comptage exact, un exposant en n/√log n à densité bornée, un facteur log log n en général.
- Ingrédients différents [déduit].
  - Anthropic écrit des identités exactes sur les entiers : SWAP = I − 2·singulet, des pièces de rang borné, deux fusions (lignes, colonnes) sur une grille g × g, et K passe à (sK)² à chaque niveau. Pas de déformation, pas de 2-adique, pas d'interpolation.
  - Son √log a une autre cause : e ne baisse que du facteur ρ = 1/√2 par niveau tandis que log K double (Majdoddin, section 3). Dans la classe, deux fusions donnent au mieux ρ ≥ ½ (proposition 4.8).
  - OpenAI n'a pas de tour de tailles de cliques (Majdoddin, section 3.9). Son √ vient d'un dénombrement de partitions à chaque appel.

## Point 4 · Ce qui est publié sur les limites de la contraction

Requêtes génériques lancées : « tensor network contraction complexity treewidth line graph », « tensor network complexity of multilinear maps lower bound », « OpenAI ETH refutation tensor contraction two-adic Hermite analysis limits 2026 », « "tensor network" lower bound counting satisfying assignments subexponential 3-SAT contraction 2026 », « border bond dimension tensor network », « asymptotic rank conjecture set cover ». Pages ouvertes en plus : les notices arXiv:2611.38525 et arXiv:2001.10204.

- **Largeur et ordre de contraction.** Markov 2008 : contracter un réseau par paires coûte exp(O(tw)) de son graphe adjoint, et la complexité de contraction d'un graphe égale la largeur arborescente de son graphe adjoint [résumé seulement]. Modèle : contraction exacte, deux tenseurs à la fois. Il ne couvre ni la déformation, ni l'interpolation.
- **Le modèle des réseaux de tenseurs pour les applications multilinéaires.** Austrin 2017 (ITCS 2019 ; Theory of Computing 18, 2022) : modèle qui couvre les algorithmes par décompositions de rang de bord faible ; c(A) ≥ w(A), une mesure de largeur ; Ω(n^{⌈2v/3⌉}) pour compter les v-cliques, Ω(2^{0,918n}) pour le permanent [résumé seulement]. Sans hypothèse, dans leur modèle. La récursion d'OpenAI, qui calcule modulo 2^p et interpole, n'y est pas évidemment [déduit].
- **Rang de bord d'un réseau.** Christandl 2020 : dimension de lien de bord, parfois strictement plus petite que la dimension de lien [résumé seulement]. Aucune borne inférieure de comptage.
- **Somme sur un graphe complet.** Majdoddin 2026, proposition 2.4 : e ≥ 2/K pour tout algorithme ; e → ½ pour toute méthode de rang un (rang, rang de bord, rang asymptotique) ; e → 4/9 pour tout arbre de contraction [lu à travers la fiche du carnet]. Les fonctionnelles quantiques (Christandl 2023) bornent les échanges à trois cellules (lemme 4.11) [même source]. Aucune barrière n'est connue pour le modèle entier.
- **Rang asymptotique.** Björklund 2024 : la conjecture du rang asymptotique et celle de la couverture d'ensembles ne sont pas toutes deux vraies ; Pratt 2023 renforce le lien [résumé seulement]. Elles relient la contraction à des conjectures, sans plancher pour la voie d'OpenAI.
- **Planaire, sous hypothèse.** Liu 2020b (arXiv:2001.10204, auteur « Liu Ying ») : une borne inférieure sous-exponentielle pour contracter un réseau planaire, sous #ETH [lu : notice]. Elle est conditionnelle à #ETH, que le manuscrit d'OpenAI réfute dans sa forme exponentielle ; elle n'apporte donc rien ici [déduit].
- **Travaux de novembre et décembre 2026 sur la voie par contraction.**
  - Dias 2026 : la seule analyse quantitative trouvée de l'annexe (proposition 4.1, annexe B) ; elle borne le temps *certifié* par la preuve, pas la méthode [lu].
  - Majdoddin 2026 : les seuils de l'annexe, et le constat qu'elle est hors de sa classe [lu].
  - Zhou 2026, « Asymptotic Spectral Geometry and the Complexity of Tensors » (arXiv:2611.38525, déposé le 28 novembre, v3 le 7 décembre) : le résumé annonce des bornes sur le rang asymptotique du tenseur du graphe complet et dit retrouver la réfutation d'ETH [lu : notice]. Il ne nomme pas l'annexe D.
  - Aucun travail trouvé qui borne inférieurement la voie par contraction, ni qui améliore son exposant.

**L'énoncé publié le plus proche d'un plancher pour cette voie** : la proposition 4.1 de Dias et Lima. Elle minore le nombre d'uplets que la preuve énumère à la racine, et donc le temps certifié ; elle ne dit rien d'une autre analyse ni d'un autre choix de modes.

## Point 5 · L'ingrédient manquant et les transformations candidates

**L'ingrédient, en une phrase.** Le nombre de termes d'un appel est une fonction de partition exp(Θ(√(N_w·p_t))) avec N_w·p_t ≍ M²/u, et u, nombre de niveaux de valuation, est borné par le nombre a de coordonnées d'étiquettes dont les r^{2a} paires doivent être peuplées par M arêtes ; il manque soit un schéma de localisation à u = ω(log M) niveaux qui n'exige pas ce peuplement, soit un retour à F(0) dont le produit N_w·p_t soit o(M²/u), et, pour un plancher, une minoration de ce produit valable pour toute récupération 2-adique par jets tronqués.

Trois transformations, sans tri. Chacune est une hypothèse de travail, non vérifiée.

### K1 · Théorie des partitions : lire le nombre d'uplets comme une partition pondérée

- **Sphère.** Combinatoire analytique, théorie des partitions.
- **Reformulation.** Les uplets de modes d'un appel sont les multi-ensembles de variables pondérées de poids total inférieur à p_t, avec a_w variables de poids w (ici a_w ≤ 6M/D_t pour w < p_t). Leur nombre est une fonction de partition restreinte.
- **Théorème à importer.** Meinardus 1954 : si la série de Dirichlet Σ a_w·w^{−σ} a un pôle simple en σ = α, avec des conditions de croissance, alors le logarithme du nombre de partitions de n est équivalent à c·n^{α/(α+1)} [de mémoire]. Hardy 1918 pour le cas a_w = 1 [de mémoire]. Ici a_w est constant : α = 1 et l'ordre √(N·n) est exact.
- **Ce que cela donnerait.** Un plancher exact pour l'énumération telle qu'écrite (déjà mesuré par Dias et Lima à 10–13 % près), et une condition de gain : des poids de modes qui croissent plus vite que l'exposant b, c'est-à-dire un α < 1, réduiraient l'exposant de ½ à α/(α+1).
- **À vérifier.** La version restreinte (poids bornés par p_t, variables en nombre fini) du théorème ; la répartition réelle des valuations du rapport 2^{i+1}/(T − y₀ + x), que le texte minore par 1 [déduit : elle est souvent plus grande, mais en moyenne d'ordre constant, ce qui ne changerait que des constantes] ; s'il existe une base (binomiale, puissances divisées) où les coefficients gagnent plus d'une puissance de 2 par degré.

### K2 · Analyse p-adique : la géométrie ultramétrique des nœuds

- **Sphère.** Théorie des nombres p-adique, interpolation dans les anneaux de valuation.
- **Reformulation.** La perte de Hermite v₂(E_t(0)) est une somme pondérée sur l'arbre ultramétrique de l'ensemble des nœuds S ; le nombre de niveaux u et les effectifs D_t par niveau sont ceux de cet arbre. Choisir S, les multiplicités et l'anneau (ℤ₂, une extension ramifiée, 𝔽₂[[π]]) devient un problème d'optimisation sur des arbres ultramétriques.
- **Théorème à importer.** Les p-ordres et factorielles généralisées de Bhargava 1997 et Bhargava 2000 : pour tout sous-ensemble d'un anneau de Dedekind, ils donnent les valuations minimales des produits de différences qui gouvernent l'interpolation [de mémoire]. Ils diraient si la grille d'entiers consécutifs est optimale, ou si un autre ensemble de nœuds donne plus de niveaux pour le même nombre de points.
- **Ce que cela donnerait.** Soit un plancher sur la perte par niveau, donc sur N_w·p_t, pour tout ensemble de nœuds ; soit un ensemble de nœuds à niveaux plus nombreux. [déduit] Un essai mental avec des cases en puissances de 2 (L′ = a cases, a niveaux de valuation dans les différences) garde la localité au nœud t, mais chaque paquet demande alors des arêtes d'une même classe de paires d'étiquettes, dont le nombre reste de l'ordre de r^{Θ(a)} : le plafond a = O(log M) semble revenir par le peuplement.
- **À vérifier.** La traduction exacte de la perte effilée en p-séquences ; si le lemme d'intégralité survit hors d'un système complet de résidus ; si la localité exige un découpage équilibré des cases à chaque niveau.

### K3 · Géométrie des tenseurs : lire la récursion comme une dégénérescence 2-adique

- **Sphère.** Géométrie algébrique des tenseurs, spectre asymptotique.
- **Reformulation.** Au nœud t, le réseau déformé se factorise en r réseaux plus petits, aux modes près ; F(0) se retrouve par interpolation. C'est la forme d'une dégénérescence à la Bini, mais sur ℤ₍₂₎ et avec une troncature modulo 2^p au lieu d'un passage à la limite. La question devient : le réseau à M arêtes est-il une « dégénérescence 2-adique » d'une somme directe de exp(o(M/√log M)) réseaux à M/8 arêtes ?
- **Théorème à importer.** Le spectre asymptotique de Strassen 1988 : ses points sont monotones sous la dégénérescence, sur tout corps [de mémoire]. Les fonctionnelles quantiques de Christandl 2023 en sont des points explicites, sur ℂ [lu à travers la fiche de Majdoddin]. Un point du spectre, évalué sur le tenseur du réseau et sur les enfants, minorerait le nombre d'enfants.
- **Ce que cela donnerait.** Un modèle qui couvrirait à la fois la classe de Majdoddin (rang, rang de bord) et l'annexe, et un plancher éventuel par un point spectral. C'est la lecture « Bini » notée T3 dans le blocage du 7 décembre, jamais publiée pour la déformation de Cauchy.
- **À vérifier.** Si le calcul modulo 2^p par jets tronqués est une dégénérescence au sens de Strassen sur ℚ₂ ou sur le corps résiduel ; si des points spectraux existent et se calculent en caractéristique 2 ou sur ℚ₂ ; si le tenseur pertinent est celui du réseau entier ou la sortie scalaire, auquel cas un plancher doit porter sur le modèle de calcul (remarque déjà faite par le bibliothécaire T).

### Ce qui relève de la route voisine

La route des blocs étudie le rang en termes stabilisateurs des produits de tenseurs de clauses (cycle 90). Dans l'annexe, les tables de clauses n'interviennent qu'aux feuilles, sommées directement en 2^H, et la racine domine le coût [déduit]. Mieux compter les feuilles par des décompositions stabilisatrices relève donc de cette route et ne changerait pas l'ordre n/√log n. K1, K2 et K3 portent sur les niveaux internes de la récursion, pas sur les tables de clauses : elles ne la doublent pas. K3 touche le rang de tenseurs, mais du réseau entier, pas des clauses.

**Question de réorientation pour la route 3-SAT** [déduit]. Le plafond de l'annexe a la forme de celui que le cycle 93 a traité pour l'interpolation : des étiquettes dont toutes les paires sont peuplées. Un plancher « à étiquettes libres » pour la contraction serait l'analogue direct de C-532 et C-533. Les outils du cycle 93 (partitions aléatoires, ensembles nuls) ne s'y transportent pas tels quels : le coût ici est un dénombrement de partitions, pas un minrang.

## Non vérifié

- Toutes les analyses marquées [déduit] : la domination de la racine au-delà de ce que dit le texte, l'optimalité de l'effilement, le rôle de l'emballage comme seul verrou de u, le calcul heuristique en M^{2/3}, la lecture « décalage » de W(t) comme mécanisme central, les propriétés de la classe que viole l'annexe, la relation au problème ouvert 4 plutôt qu'au 5, l'essai des cases en puissances de 2.
- Les énoncés de Meinardus 1954, Hardy 1918, Bhargava 1997, Bhargava 2000 et Strassen 1988 sont donnés de mémoire. Markov 2008, Austrin 2017, Christandl 2020, Björklund 2024 et Pratt 2023 ne sont connus que par des extraits de recherche.
- Écart entre les deux extractions de constantes : Majdoddin écrit le terme principal en (s/√λ)·(C_w·M₀/s + 1) ; le texte de Dias et Lima, tel que rendu en HTML, écrit 2^{(K₀·M₀+s)/λ} et le seuil (2K₀)². Le seuil (2K₀)² suggère un exposant en s/√λ et une racine perdue au rendu HTML ; non vérifié sur le PDF.
- Les expériences E5 de Dias et Lima (10–13 %, 15 %) n'ont pas été rejouées.
- Le corps de l'article d'Anthropic n'a pas été lu (PDF seulement).
- La correction mathématique de l'annexe n'a pas été vérifiée ligne à ligne : la lecture est fidèle au texte, pas un audit.

## Sources

- OpenAI 2026, *The Exponential Time Hypothesis is False*, révision du 25 octobre, dépôt openai/math, commit 3344da5 : `build/quantitative-contraction.tex` et `build/quantitative-reduction.tex` [lu : en entier, texte brut, navigateur de la session].
- Majdoddin 2026, arXiv:2610.41622v1, version HTML [lu : définition 4.2, remarques 4.3 à 4.5, section 3.9 (paragraphe sur OpenAI), section 4.8 (« The open door »), introduction] ; le reste [lu à travers la fiche du carnet].
- Dias 2026 (Dias et Lima), arXiv:2611.00517v1, version HTML [lu : introduction, section 4, section 5.1, section 9, annexe B.1].
- Claude 2026 (algorithme d'Anthropic) [lu à travers la fiche 378, le dossier S et la fiche de Majdoddin].
- Raghavan 1988 [cité par l'annexe ; non lu].
- Markov 2008 [résumé seulement] ; Austrin 2017 [résumé seulement] ; Christandl 2020 [résumé seulement] ; Christandl 2023 [lu à travers la fiche de Majdoddin] ; Björklund 2024 [résumé seulement] ; Pratt 2023 [résumé seulement].
- Liu 2020b, arXiv:2001.10204 [lu : notice].
- Zhou 2026, arXiv:2611.38525 [lu : notice].
- Meinardus 1954 [de mémoire] ; Hardy 1918 [de mémoire] ; Bhargava 1997 [de mémoire] ; Bhargava 2000 [de mémoire] ; Strassen 1988 [de mémoire].
