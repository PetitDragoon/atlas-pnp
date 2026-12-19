<!-- CYC-0085, critique du contradicteur, 4 décembre 2026, Claude Opus 5.5 (claude-opus-5-5), contexte distinct des explorateurs, du rédacteur, du formaliseur et de l'auditeur. Pièces lues : spec.md du cycle 85 ; démonstration 05_PROOFS/DRAFTS/CYC-0085.md (en entier) ; registre (C-090, C-129, C-133, C-145, C-169, C-208, C-488, C-489) ; CYC-0084-v2.md (§ 0 à 2) ; spec, formalisation et démonstration de CYC-0011 ; CYC-0011-reponse.md et CYC-0084-reponse.md (passages sur Q, K, Bₙ) ; fiche 50 ; compte rendu et programme de l'expérience du cycle 85 (relancé sur une copie, 97 s, 0 échec, tables identiques, SHA-256 1f0dd310…). Contrôles propres : scratchpad/cyc85-critique/ctl/controles.py. Non lus : explorations A, B, C, confrontation, carte, notes-direction.md, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement. -->

# CYC-0085 · Critique du contradicteur

## Questions et réponses

**Les énoncés numérotés sont-ils démontrés tels qu'ils sont écrits ?** Oui, à des imprécisions mineures près. Je n'ai trouvé aucune faute de preuve ni de constante. Le théorème 4 et le corollaire 5 sont justes. La forme Bₙ ≤ 1 − η(Eₘ) correspond exactement à la définition de C-090 : quotient affine, pivots {0, e₁, …, eₙ}, maximum en valeur absolue sur les DAG de taille nN, fonctions distinctes.

**Où le document dit-il plus qu'il ne démontre ?** Sur la portée des impossibilités de méthode. La proposition 7 ne dit rien d'un ensemble de la taille de Eₘ. Le diagnostic « il faut une information propre aux circuits, de précision 1/poly(n) » n'est démontré nulle part et n'est pas marqué [Inférence]. Ces deux défauts se corrigent par une construction de trois lignes (objection 1) et un changement d'étiquette (objection 2).

**R2 est-il décidé ?** Non, et le document le dit. Aucune des issues (a), (b), (c) n'est obtenue. Le cycle livre des encadrements dont toutes les bornes restent inconnues au régime m/n³ → ∞.

## Ce que le carnet savait déjà

- `memoire.py mots "symétries profil sous-famille"` : la fiche 50 (CYC-0015) arrive en tête.
- `mots_sens.py … "Une sous-famille de la boule de circuits qui respecte les symétries peut-elle avoir un profil de coefficients loin de l'uniforme ?" -k 10` : fiche 54, familles de veille 238, 167, 288, 099, 337, 027 et 273, concepts « Transporter un résultat » et « Borner les ressources ». La fiche 50 n'est pas dans ce top 10 ; la recherche par les mots la retrouve.

La fiche 50 contient deux antécédents directs. Le premier est l'identité de fréquences par classes complètes, avec la proportion λ ; le théorème 4 la raffine. Le second est la sous-famille du contradicteur de CYC-0015 : elle respecte les deux symétries et garde des fibres d'effectif 2^Θ(m log m), mais la somme de ses deux distances tend vers 2. C'est déjà une impossibilité de méthode du même type que les propositions 6 et 7, et elle est construite dans la boule elle-même (objection 3).

## Vérifications faites

- **Programme du rédacteur.** Relancé sur une copie du fichier (SHA-256 identique, `1f0dd310…`) : 0 échec de contrôle, 145 valeurs concordantes, `tables.csv` identique octet pour octet à la copie déposée, 97 s.
- **Contrôles propres** (`controles.py`, lit seulement la table des coûts du rédacteur).
  - (i) Linéarité du syndrome Φ et distance exacte sur le quotient TV(Φ₊ν, Φ₊η), comparée à 1 − η(Eⱼ), à n = 2, 3, 4 et pour tout j.
  - (ii) Injection de la proposition 14 sous une hypothèse affaiblie, à n = 3 et 4 (objection 6).
- **Relu à la main**, ligne à ligne :
  - les propositions 1 à 3 ;
  - le théorème 4 (points 1 à 6) et le corollaire 5 ;
  - les propositions 6 à 10, le lemme 11 et la proposition 12 ;
  - la remarque 13 (cas n = 4 et n = 5) ;
  - les propositions 14 à 17 et le lemme 18.
- **Comparé aux pièces.** Constantes de la proposition 9 contre le point 2 du théorème 2 de C-488 ; signe de oₙ ; p + t = p(n+1)/3 ; exposant β − 2/3.

## Objections

### Objection 1 · majeure · proposition 7 et sa « Conséquence »

**Argument.** La borne TV ≥ 1 − r·|𝒢|/Q pour une réunion de r orbites devient vide dès que r·|𝒢| ≥ Q, c'est-à-dire pour tout ensemble de plus de Q·|𝒢| = 2^(O(n³)) fonctions. Or le document établit lui-même (proposition 6, conséquence) que |Eₘ| ≥ 2^((m+3)/2) ≥ Q au régime, et log₂|Eₘ| ≫ n³ puisque m/n³ → ∞. La proposition dit donc seulement ceci : un argument qui n'utiliserait **que** la 𝒢-invariance, sans aucune information de taille, ne décide pas (a). Aucun argument sérieux n'aurait cette forme. La « Conséquence » (« aucune preuve de Δₙ → 0 ne peut reposer sur les seules invariances ») est vraie, mais au sens trivial. La forme utile serait : cardinal **et** symétries ne décident pas. Elle n'est pas démontrée, alors que le § 8 l'invoque (« les propositions 6 et 7 montrent hors de portée des outils de cardinal et de symétrie »).

**Ce qui la lèverait.** Une proposition 7′, que je crois juste et dont voici la preuve.

1. Soit R = RM(3, n), l'espace des polynômes de degré ≤ 3. Il est 𝒢-invariant : les translations et les permutations conservent le degré, et la négation ajoute 1 ∈ R. Donc 𝒢 permute les classes F + R. Sur chaque classe, π est affine et surjective, avec un noyau de dimension n + 1 (les fonctions affines). Chaque profil y est donc atteint exactement 2^(n+1) fois. Une réunion T₁ de 𝒢-orbites de classes est 𝒢-invariante et son profil est **exactement** U_π.
2. Soit J l'ensemble des fonctions qui ont au moins une variable inessentielle. Il est 𝒢-invariant, et |J| ≥ 2^(N/2). Toute réunion T₂ de 𝒢-orbites contenue dans J a son profil dans ∪Zᵢ (proposition 12, point 1). Donc TV(π₊Unif(T₂), U_π) ≥ 1 − n·2^(−(n−1)−binom(n−1,2)).
3. Les cardinaux de T₁ et T₂ s'ajustent à M près, à un facteur 1 + O(|𝒢|·2^(n+1+p+t)/M) près. C'est 1 + o(1) pour M = |Eₘ|, puisque log₂|Eₘ| ≥ (m+3)/2 ≫ n³. Et M ≤ |J|, puisque log₂|Eₘ| ≤ Lₙ = o(N).

Les deux familles vérifient les propositions 2 et 3. Cette construction remplace aussi avantageusement S₁ dans la proposition 6 : elle donne l'uniforme exacte, et pas seulement à Q/(4M) près (objection 9).

### Objection 2 · majeure · diagnostic des Questions et réponses et du § 8

**Énoncés visés.** Q&R 2 : « les outils employés ne voient de Eₘ que son cardinal, son isopérimétrie ou ses symétries […]. Il faut une information propre aux circuits, d'une précision relative 1/poly(n) ». § 8 : la même phrase, attribuée aux propositions 6 et 7.

**Argument.**
1. **Les outils des cycles précédents ne sont pas tous de cardinal.**
   - C-488 (lemme 2 du cycle 84) emploie l'inclusion Eⱼ₋ₙ ⊕ {mintermes} ⊆ Eⱼ, qui est propre aux circuits B₂.
   - C-129 et le point 4 du théorème 4 emploient Eₘ₋d ⊕ H ⊆ Eₘ.
   - S₂ ⊆ {π = 0} ne vérifie aucune inclusion de ce type : il ne contient aucune classe modulo H, et π(eₓ) ≠ 0 en général. La proposition 6 ne couvre donc pas ces arguments.
   - La proposition 8 ne couvre que les injections depuis **un** niveau inférieur, pas leur combinaison avec l'isopérimétrie, ni les familles d'inclusions emboîtées.

   Le diagnostic « pourquoi quatre cycles ont buté » est donc une interprétation, pas une conséquence des propositions 6 à 8.
2. **« Précision relative 1/poly(n) » n'est dérivé nulle part.** C'est l'ordre des conditions **suffisantes** M2 (ρₙ = o(1/n)), (S_Q) (o(1/n), o(n⁻²)) et (S_K) (o(n⁻³)). Aucune n'est démontrée nécessaire. La phrase n'est pas marquée [Inférence]. Elle se trouve dans la section que la recherche par le sens lit en priorité.

**Ce qui la lèverait.** Marquer les deux phrases [Inférence], ou les remplacer par la portée exacte. Les propositions 6, 7′ et 8 excluent les arguments dont la seule donnée sur Eₘ est l'une des suivantes :
- (i) |Eₘ| et des inégalités valables pour toute partie de ce cardinal ;
- (ii) la 𝒢-invariance, avec le cardinal (après la proposition 7′) ;
- (iii) une injection depuis un seul niveau Eₘ₋ₖ, à la constante Q·θ_k près.

Les combinaisons avec des inclusions de circuits restent non traitées.

### Objection 3 · mineure · « Ce que le carnet savait déjà »

**Énoncé visé.** « Le carnet ne contenait pas : […] les trois impossibilités de méthode sous forme démontrée ».

**Argument.** La fiche 50 rapporte deux antécédents.
- La sous-famille du contradicteur de CYC-0015 : ⌊√H⌋ classes complètes, et la seule fonction de profil nul dans chacune des autres classes. Elle respecte les deux symétries étudiées et garde des fibres 2^Θ(m log m), mais la somme des distances tend vers 2. C'est une impossibilité « abondance et symétries ne décident pas », construite **dans** Eₘ, ce que S₂ n'est pas.
- L'identité de fréquences en λ (proportion de classes complètes). Le théorème 4 la raffine : 1 − η₂₃(Eₘ) = 1 − Σ_c |S_c|²/(|Eₘ|Q) ≤ 1 − λ, puisque chaque classe complète contribue exactement Q/|Eₘ|.

**Ce qui la lèverait.** Citer ces deux résultats et relier les propositions 6 et 7 et le théorème 4 à la fiche 50 par « prolonge ».

### Objection 4 · mineure · corollaire 5 (forme et quantificateurs)

**Argument.** Le corollaire est juste, mais il n'est pas énoncé sous sa forme exacte.
1. Sous η, u est exactement uniforme (C-093), et π₃₊η = π₃₊ν. L'avantage de Q dans Bₙ vaut donc |ν(Q accepte) − q_n|, et il est **au plus Δₙ⁽²⁾ dans les deux sens**. De même, l'avantage de K dans Rₙ est au plus Δₙ⁽³⁾. Témoigner par ces règles à la longueur n exige donc Δₙ⁽²⁾ + Δₙ⁽³⁾ > 1/4, strictement, sans ε ni o(1), d'où Δₙ > 1/8.
2. La forme « r_Q + r_K ≤ 7/4 − ε » laisse de côté le cas r_Q + r_K → 7/4 par valeurs inférieures avec un écart qui s'annule. Ce cas suffit au lien de C-090, où la condition est r_Q + r_K < 7/4 − (q_n + k_n).
3. Par degré, on obtient mieux que η₂₃(Eₘ) ≤ 7/8 + … : la condition nécessaire est (1 − η(Eₘ)) + (1 − η₃(Eₘ)) > 1/4, où η₃ est la translation par une forme cubique uniforme.

Les inégalités du document restent vraies, et le seuil 1/8 ne peut pas être amélioré sans information sur ν : une loi qui place une masse 1/8 sur Q ∩ K et reste uniforme ailleurs a Δ ≈ 1/8 et r_Q + r_K = 7/4.

**Ce qui la lèverait.** Énoncer W_Q ≤ Δₙ⁽²⁾ et W_K ≤ Δₙ⁽³⁾ à n fixé, puis en déduire les deux formes.

### Objection 5 · mineure · théorème 4, point 4, et portée du théorème

**Argument.**
1. « Le théorème contient C-129 » est trop fort. Le point 4 redonne Δₙ ≤ 1 − θ_d, conséquence en variation totale de C-129. Il ne redonne pas la domination ν_π ≥ θ U_π, c'est-à-dire κₙ ≥ θₙ, que seule la proposition 9 retrouve.
2. Les points 1, 2, 3, 5 et 6 n'emploient **aucune** propriété des circuits. Ils valent pour l'uniforme sur toute partie finie S de (F₂)^N, et pour tout sous-espace linéaire H à la place des monômes de degrés 2 et 3. Il faut le dire. D'abord parce que c'est ce qui permet le transport (tableau ci-dessous). Ensuite parce que tout le contenu « circuits » du théorème est reporté dans la quantité inconnue η₂₃(Eₘ).

### Objection 6 · mineure · proposition 14 (hypothèse « sans direction double »)

**Argument.** La définition exclut toute G invariante par e_a ⊕ e_b avec 2 ≤ a < b. Elle exclut donc toute G qui a deux variables inessentielles parmi x₂, …, xₙ, puisqu'une telle G est trivialement invariante. La preuve n'utilise que l'exclusion des couples a, b **tous deux essentiels**. Si x_{j′} est inessentielle, l'invariance par e_j ⊕ e_{j′} équivaut à celle par e_j, qui est exclue puisque x_j est essentielle.

**Contrôle (calculé).** Sous l'hypothèse affaiblie, Ψ reste injective, ses images sont dans Eⱼ(n) et dépendent de x₁, à n = 3 et 4 pour tout j. La somme Σ ess passe de 0 à 3 (n = 4, j = 1), de 552 à 558 (j = 4) et de 624 à 630 (j ≥ 5). L'énoncé du document est juste, mais plus faible que nécessaire. L'effet est négligeable aux longueurs calculées, et l'heuristique rend la proposition vide au régime de toute façon.

**Ce qui la lèverait.** Affaiblir la définition de E′.

### Objection 7 · mineure · théorème 4, point 6 (forme sur le quotient)

**Argument.** La preuve passe par les tables : Bₙ ≤ TV(Φ₊ν, Φ₊η) ≤ TV(ν, η). La première inégalité est souvent stricte, parce que Eₘ n'est pas stable par addition d'une fonction affine (ajouter xᵢ coûte une porte).

**Contrôle (calculé).**

| n | j | TV(Φ₊ν, Φ₊η) | 1 − η(Eⱼ) |
|---|---|---:|---:|
| 4 | 3 | 0,6583 | 0,8354 |
| 4 | 4 | 0,4591 | 0,6709 |
| 4 | 5 | 0,2102 | 0,3710 |
| 3 | 2 | 0,1316 | 0,3421 |

Ce n'est pas une faute : l'énoncé est un majorant. Le transport vers C-090 est exact, avec Φ linéaire, H nulle aux pivots et Φ(H) ∈ W. Il vaudrait mieux énoncer d'abord Bₙ ≤ TV(Φ₊ν, Φ₊η), qui est la vraie quantité.

### Objection 8 · mineure · propositions 16 et 17, et Q&R 3

**Argument.**
1. La réponse « Non » à « les simulations par circuits tirés au hasard peuvent-elles remplacer l'énumération ? » généralise trop. La proposition 16 ne vaut que pour les lois dont la porte de sortie a un type uniforme parmi les seize. Elle ne dit rien d'un tirage par rejet, d'une chaîne de Markov sur Eₘ visant ν, ou d'une loi repondérée (la proposition 17, point 2, en donne l'identité).
2. La proposition 17, point 1, ne définit pas μ_T (Brodsky 2008). L'appartenance du support à E₂T n'est pas prouvée : il faudrait la forme exacte des permutations simples et le coût de deux portes par pas. Seul le caractère équilibré, qui ne dépend que du fait qu'il s'agit d'une coordonnée de permutation, est démontré.

**Ce qui la lèverait.** Restreindre la réponse de Q&R 3 aux lois de la proposition 16. Définir μ_T, ou retirer « E₂T ».

### Objection 9 · mineure · Q&R 2 et proposition 6, point 3

« Un profil exactement uniforme » : S₁ est à distance au plus Q/(4M), et la distance n'est nulle que si Q divise M. La phrase est juste avec « presque », ou exacte avec la famille T₁ de l'objection 1.

### Objection 10 · mineure · détails

- **(S_Q)** : il manque l'exposant de s_{D₁F}, qui devrait être s_{D₁F}^{[n]∖1}. Sous l'uniforme, Pr[Bin(n−1, ½) ≤ 2] ≈ (n²/2)·2^(−(n−1)), et non n²·2^(−(n−1)). Écrire « de l'ordre de ».
- **Proposition 8, point 2** : la minoration obtenue en restreignant ν à l'image a pour constante exactement θ_k. Le point est une tautologie ; c'est le point 3 qui porte l'information.
- **Proposition 10, « Portée »** : la condition 3s < n n'est pas expliquée. Je la lis comme ⌊3s/n⌋ = 0, auquel cas le plafond de la proposition 8 ne mord pas. Le dire.
- **Expérience** : le journal imprime deux fois les lignes n = 5 à 8 de la section 6. C'est sans effet sur les valeurs.

## Hypothèses employées et transport des garanties

Légende des hypothèses du modèle : **N** = base fermée par négation des entrées et de la sortie, ce qui est le cas de B₂ ; **∧⊕** = ET et XOR à une porte ; **K** = constantes gratuites ; **D** = loi uniforme sur les fonctions distinctes ; **m≥1**, **m≥d**.

| Énoncé | Hypothèses réellement employées | Autre base complète | Base monotone | Autre loi que l'uniforme sur Eₘ | Autres degrés que 2 et 3 | Statut |
|---|---|---|---|---|---|---|
| Prop. 1, 2, 3 ; lemme 18 | N, m≥1 (sortie sur un fil), K pour la négation d'une constante | Oui si la base est fermée par négation ; sinon (De Morgan avec ¬ compté) Eₘ ↦ Eₘ₊ₙ₊₁ seulement, et les égalités tombent | Non (translation et négation sortent des monotones) | Oui pour toute loi 𝒢-invariante | Prop. 2 : tout degré. Prop. 3 : paires de degrés consécutifs (k, k+1), avec la restriction de μ | démontré ; contrôlé à n ≤ 5 |
| Th. 4, points 1, 2, 3, 5, 6 | Aucune propriété de circuit ; D pour l'égalité du point 2 ; pivots de C-090 pour le point 6 | Oui | Formellement oui, mais η(Eₘ) ≈ 0 rend la borne vide | Δ ≤ TV(λ, λ∗U_H) vaut pour toute λ ; la forme close 1 − η(S) exige l'uniforme sur S | Oui pour tout sous-espace H | démontré ; contrôlé à n ≤ 5 |
| Th. 4, point 4 ; prop. 9 | ∧⊕, K, m≥d ; prop. 9 : c ≥ 1 et C-488 | Oui avec d remplacé par le coût des sommes de monômes (facteur constant) | Non | Le point 4 est une inclusion d'ensembles (oui) ; κ par classes exige D | Oui, avec d = Σ\|S\| | démontré ; testé seulement sur 1 ou 2 monômes (d > j aux longueurs calculées) |
| Cor. 5 | Q et K ne lisent que u, resp. t ; C-093 | Oui | Oui (formel) | Oui, avec le Δ de cette loi | Non (propre à Q et K) | démontré ; non testable à n ≤ 5 (remarque 13) |
| Prop. 6, points 1 et 3 | Aucune | Oui | Oui | Oui pour l'uniforme sur une partie | Oui | démontré |
| Prop. 6, point 2 | Multiplexeur B₂ (portes ¬a∧b), m≥1 | Constante 2^r − 3 à changer | Non | Oui | La borne dépend de p + t | démontré |
| Prop. 7 (et 7′) | 𝒢-invariance seule | Oui | — | Toute loi 𝒢-invariante | Oui, avec Q = 2^(dim) | démontré ; vide pour \|S\| ≥ Q\|𝒢\| (objection 1) |
| Prop. 8, 10 | Lemme 2 de C-488 (minterme en n portes B₂), j ≥ n | Oui avec un pas c·n | Non | θ_k est un rapport de cardinaux ; les points 8.2 et 8.3 exigent D | Oui | démontré ; contrôlé à n ≤ 4 |
| Lemme 11 | K (substitution de 0) ; D pour ρₙ et l'inclusion-exclusion | Oui si K | Oui (substituer 0 garde la monotonie) | La bijection oui, les rapports non | Indépendant du profil | démontré ; contrôlé à n ≤ 5 |
| Prop. 12 | Aucune (inclusions ponctuelles) | Oui | Oui | Oui | Oui, avec des masses uniformes adaptées | démontré ; contrôlé à n ≤ 5 |
| Prop. 14 | ∧⊕ (une porte XOR), m≥1, D | Oui avec un coût constant > 1 | Non | Non (comptage) | Indépendant du profil | démontré ; contrôlé à n ≤ 5 ; vide au régime [Inférence du document] |
| Prop. 15 | Aucun type de porte (redirection de fils) ; D | Oui | Oui | Non (comptage) | Indépendant du profil | démontré ; non calculé |
| Prop. 16 | Deux types constants sur seize dans B₂ ; sortie de type uniforme | Non en général (De Morgan n'a pas de type constant) | Non | Propre aux lois de descriptions | Le point 2 seul dépend du profil | démontré ; contrôlé à j ≤ 2 |
| Prop. 17 | Coordonnée de permutation ; identité de repondération | Le point 2 oui | Le point 2 oui | Le point 2 vaut pour toute λ de support Eₘ | Oui | Point 1 : démontré sauf « E₂T » ; point 2 : démontré |
| Rem. 13 | Combinatoire des règles | — | — | Toute loi | — | démontré |

**Paramètres (c, β).** Seule la proposition 9 dépend de (c, β), avec c ≥ 1 et le seuil β < 2/3. Les autres énoncés ne dépendent du couple que par m ≥ 1 ou m ≥ d. Aucun énoncé n'est testé dans le régime m/n³ → ∞. Les contrôles portent sur n ≤ 5, j ≤ 7, et à n = 4 les κ non nuls viennent de la saturation.

## Ce qui est prouvé, testé, ouvert

- **Prouvé** : les dix-huit énoncés numérotés, sous leurs hypothèses, avec les réserves des objections 5, 6, 8 (point 2) et 10.
- **Testé sur des cas finis** : les identités et inégalités finies, à n ≤ 5. Je les ai rejouées, et j'y ai ajouté la distance sur le quotient et l'injection affaiblie.
- **Ouvert** : tout ce que vise R2.
  - Le signe asymptotique de Δₙ, de η₂₃(Eₘ), de ν(∃ i inessentielle), de r_Q et de r_K.
  - M1, M2, (S_Q), (S_K) et H_rep.
  - La portée « cardinal + symétries + inclusions de circuits » des impossibilités.

## Verdict

**Aucune objection bloquante.** Les preuves sont complètes et les constantes justes. La correspondance du point 6 avec Bₙ de C-090 est exacte. Le corollaire 5 est juste et peut être énoncé sous la forme plus nette de l'objection 4. Les [Inférences] sont séparées et ne servent à aucune preuve, à une exception près : « précision relative 1/poly(n) », qui n'est pas étiquetée.

**Deux objections majeures**, toutes deux de portée et non de preuve.
- La proposition 7 est vide à la taille de Eₘ. La proposition 7′ proposée ici la remplace par une impossibilité « cardinal et symétries » qui porte.
- Le diagnostic des Q&R et du § 8 attribue aux propositions 6 et 7 une exclusion qu'elles ne prouvent pas.

Après ces corrections et les mineures, le document est recevable au niveau 3 **comme résultat partiel**. R2 n'est pas décidé, rien ne change pour la décision de C-090, et le reste au critère est inchangé, comme le document l'écrit.

## Références

- Brodsky 2008 · A. Brodsky, S. Hoory, « Simple permutations mix even better », *Random Structures & Algorithms*, 2008 ; arXiv:math/0411098. Cité d'après la démonstration, non relu. La démonstration la citait sans ligne dans `memoire/bibliographie.csv`. J'ai ajouté la ligne BIB-07324, marquée « notice de mémoire, à contrôler ».
- Pièces internes : C-090, C-093, C-129, C-133, C-488 ; CYC-0011 (spec, formalisation) ; CYC-0084-v2 (lemmes 1 et 2, proposition 3, théorème 2) ; fiche 50.
