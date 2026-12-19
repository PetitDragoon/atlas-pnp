# CYC-0095 · Carte des obligations

Auteur : direction (rôle d’analyste). Elle décompose l’[énoncé figé](spec.md) en lemmes testables. Les notations sont celles de l’énoncé. De plus, pour une famille F de k occurrences o_i = (e_i, v_i) de variables distinctes : N_F(T) est la matrice k × k dont l’entrée (i, j) est le coefficient de la forme P_{o_i}(T) sur la variable v_j ; un groupe est **touché** par F au point t s’il contient une variable de F ; ρ_t(F) est la somme des dim 𝓡_{t,h} sur les groupes touchés ; mauvais_F(t) est le nombre de i tels que le groupe α_t(e_i) est touché. Chaque lemme porte sa dépendance, sa difficulté estimée et le test qui pourrait le réfuter. Rien ici n’est démontré : ce sont des obligations.

## Ce que le carnet savait déjà

Requêtes de la direction, 8 et 9 décembre 2026, détaillées dans le [cadrage](../../../fiches/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n.md) : quatre recherches par les mots, quatre par le sens. Ce qui touche les obligations :

- Le dossier [D](../../02_LITERATURE/route-3sat-2026-12-09/D-modele-de-dias-et-lima.md) donne le modèle de Dias et Lima, lu à travers un outil qui résume, et vérifie une inégalité de chute de rang proposée par la direction, avec deux retouches ; déductions non relues.
- Un [sondage exact](../../07_EXPERIMENTS/route-3sat-2026-12-09/sondage_chute_de_rang.txt) contrôle « chute de rang ≤ multiplicité de la racine du déterminant » sur neuf matrices.
- Les cycles 89 et 93 donnent le plancher du schéma par horaires, avec le compte de lignes du manuscrit, et le lemme de mélange sur la famille 𝓕(λ₀).
- Le [dossier de littérature du cycle](../../02_LITERATURE/CYC-0095-litterature.md) relit ces énoncés sur leurs sources.
- Le carnet n’a aucun calcul exact du plus petit nombre de lignes dans le modèle général.
- Le dossier de littérature propose une preuve de largeur d’arbre linéaire sur 𝓕(λ₀) (tw + 1 ≥ min(1/9, (9 − λ₀²)/27)·n, déduction non relue), constate que ρ_t ≤ min(r·h·c, n) pour le schéma par horaires, souvent strictement, et donne des moyens de certifier un minimum (témoin rationnel pour le majorant, vecteur dual ou base de Gröbner pour le minorant).

## Question 1 · Absorption à plusieurs lignes

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L1 · chute de rang | Soit N(T) une matrice k × k de polynômes sur un corps, de déterminant non nul. Si rang N(t) ≤ ρ, alors (T − t)^{k−ρ} divise det N | — | faible | Matrices aléatoires exactes ; produits de facteurs ; interpolation de Lagrange |
| L2 · matrice d’une famille | N_F(0) = I, chaque entrée a un degré ≤ R, donc det N_F est non nul, de degré ≤ k·R, et vaut 1 en 0 | énoncé (a) | faible | Calcul direct |
| L3 · rang en un point | Pour t ∈ X : rang N_F(t) ≤ mauvais_F(t) + ρ_t(F) | énoncé (3) | moyenne : bien compter les lignes dont la clause est dans un groupe touché, et les colonnes par groupe | Petits schémas construits à la main ; chercher un schéma où le rang dépasse la borne |
| L4 · inégalité des familles | Pour toute partie Θ de X : Σ_{t ∈ Θ} (k − mauvais_F(t) − ρ_t(F)) ≤ k·R | L1, L2, L3 | faible | Schémas explicites (schéma par horaires sur de petits cas) |
| L5 · version avec la récupération | Pour des familles disjointes F_1, …, F_m, il existe t ∈ X avec Σ_j (\|F_j\| − rang N_{F_j}(t)) ≤ q_t. Les familles d’une occurrence redonnent le lemme 6.2 | L1, L2, énoncé (b) | faible | Retrouver le lemme 6.2 ; cas \|X\| = 1 |
| L6 · absorption à d lignes | Si k occurrences étrangères de variables distinctes ont toutes leur variable dans un même groupe h au point t, que leurs clauses sont affectées hors des groupes touchés, et que dim 𝓡_{t,h} ≤ d < k, alors det N_F s’annule en t à l’ordre ≥ k − d. Pour une famille fixée, cela arrive en au plus k·R/(k − d) points. Pour k = 2, d = 1 : les 2R points de Dias et Lima | L1, L2 | faible | Comparer au mineur 2 × 2 de la source |
| L7 · même variable | Des occurrences d’une même variable peuvent être absorbées ensemble sans coût : dire pourquoi les familles demandent des variables distinctes, et ce qui reste vrai sinon | — | faible | Exemple à deux occurrences d’une variable |
| L8 · la borne de L6 est-elle atteinte ? | Existe-t-il une déformation où k occurrences sont absorbées par d lignes en ⌊k·R/(k − d)⌋ points ? | L6 | moyenne | Construction par facteurs (I − (T/t)·P) ; recherche sur petits cas |

## Question 2 · Plancher général

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L9 · plancher par la largeur d’arbre | Pour F ∈ 𝓕(λ₀), la largeur d’arbre du graphe primal est Ω(n) ; le théorème 8.1 de la source donne alors E_DL(F) ≥ c·√n. Donner la constante | acquis (théorème 8.1, mélange) | moyenne : largeur d’arbre d’un expanseur | Petits graphes |
| L10 · plancher par les familles | Sur 𝓕(λ₀), en tirant une famille au hasard : (nombre de lignes) × (taille des groupes) ≥ c′·n en un point bien choisi, d’où E_DL(F) ≥ c″·√n sans passer par la largeur d’arbre | L4 ou L5, mélange | moyenne : espérance de mauvais_F, choix de k | Évaluation numérique ; comparer à L9 |
| L11 · ce qui arrête l’argument | Les inégalités L4 et L5, la coupe et le coût sont toutes satisfaites par un profil de paramètres d’ordre √n (taille des groupes, lignes, ordre de Taylor). Donner ce profil ; dire quelle information de l’énoncé (a) l’argument n’emploie pas | L4, L5 | moyenne | Vérifier chaque inégalité sur le profil |
| L12 · majoration | E_DL(F) est au plus le coût du schéma par horaires, donc d’ordre n·(log log n)²/√log n | L14, acquis | faible | — |

## Question 3 · Le schéma par horaires dans le modèle

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L13 · formes en variables | En coordonnées de variables, la forme de (e, v) a pour coefficient sur v′ la somme, sur les occurrences (e′, v′) de la même copie, de (I − M₀)[u, u′] + M₀[u, u′]·φ_{u,u′}(T). Elle vaut e_v en 0 et a un degré ≤ R − 1 | énoncé | moyenne : copies, variables répétées dans une copie | Calcul exact sur un petit cas |
| L14 · instance du modèle | Avec 𝓡_{t,g} engendré par les restrictions au groupe g des lignes de mesure de chaque copie, la condition (3) est satisfaite ; X = {1, …, Q} ; la récupération de Hermite est exacte jusqu’au degré M·R pour un ordre q convenable | L13 | moyenne | Contrôle exact de (3) sur un petit cas |
| L15 · compte des lignes | ρ_t ≤ r·h·c. Donner un cas d’égalité et un cas d’inégalité stricte, s’il en existe | L14 | moyenne | Calcul exact de ρ_t sur de petits cas |
| L16 · transport des planchers | Les planchers acquis portent sur le compte r·h·c. Dire s’ils valent pour ρ_t : soit ρ_t ≥ γ·r·h·c_X(R) pour une constante γ, soit un exemple où ρ_t est bien plus petit | L15, L4 | forte | Petits cas ; borne de L4 appliquée au schéma |

## Question 4 · Petits cas exacts

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L17 · critère linéaire | Pour des groupes, des affectations et des espaces 𝓡_{t,h} fixés, l’existence des formes P_o est un système linéaire sur ℚ, occurrence par occurrence. Elle équivaut à l’absence d’une famille (λ_t)_{t ∈ X}, λ_t orthogonal à l’espace permis en t, avec Σ_t t^j·λ_t = 0 pour j = 1, …, R et (Σ_t λ_t)_v ≠ 0 | — | faible | Résolution exacte sur un petit cas, dans les deux sens |
| L18 · problème fini | Définir ρ*(instance) = plus petite valeur de max_t ρ_t (ou de Σ_t ρ_t) pour laquelle des formes existent, les groupes et affectations étant fixés. Donner une méthode qui le calcule ou l’encadre de façon certifiée : minorant par L4 et L5, majorant par une construction exacte | L4, L5, L17 | forte : la recherche porte sur des sous-espaces | Instances où minorant et majorant coïncident |
| L19 · comparaison | Sur des groupes venant d’horaires, comparer ρ* à ρ_t du schéma par horaires (L15), pour la meilleure matrice M₀ connue | L15, L18 | forte | Une instance où ρ* est strictement plus petit, ou une preuve d’égalité sur la liste |
| L20 · liste d’instances | Une liste explicite : formules de 4 à 10 variables (dont un fragment de 𝓕(λ₀), par exemple le plan de Fano), 2 à 4 groupes, 2 à 8 points, R = 1 ou 2 | — | moyenne | — |

## Question 5 · Construction ou obstacle

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L21 · mesures polynomiales | Si les lignes de mesure dépendent du point par des polynômes de bas degré (un terme mesuré U(T)·W(T)ᵀ de degré total ≤ R), le nombre de lignes est au moins un minrang du type des cycles 89 et 93 | acquis | moyenne | Petits cas |
| L22 · une ligne « somme » par groupe | Avec la seule somme des variables de chaque groupe comme mesure : condition nécessaire et suffisante sur les groupes pour qu’une déformation de degré ≤ R existe | L17 | moyenne | Critère linéaire sur petits cas |
| L23 · conception hypothétique | La conception de la section 9 de la source (√n groupes, O(1) lignes par groupe, ordre de Taylor O(√n)) : la construire sur une famille, ou donner une contrainte démontrée qu’elle viole | L4, L6, L22 | ouverte | — |
| L24 · obstacle nommé | Énoncer la question de rigidité qui reste : une matrice de polynômes de degré ≤ R, égale à l’identité en 0, somme en chaque point d’une matrice à motif imposé (qui change avec le point) et d’une matrice de petit rang | — | — | — |

## Dépendances

L1, L2, L3 → L4 → L10 ; L1, L2 → L5, L6 ; L13 → L14 → L15 → L16, L19 ; L17 → L18 → L19 ; L4, L5 → L11. L9 est indépendant des autres et repose sur la source.

## Points où l’énoncé peut être mal lu

- La condition (3) ne porte que sur les groupes autres que celui de la clause : dans le groupe de sa clause, la forme est libre.
- ρ_t compte des dimensions d’espaces, pas des lignes écrites.
- Le coût est un maximum sur les points, pas une somme ; le nombre de points n’est pas facturé.
- La récupération doit être exacte pour tout polynôme de degré ≤ M·R : il faut donc Σ_t (q_t + 1) ≥ M·R + 1.
- Les points sont des rationnels non nuls quelconques, pas forcément des entiers.
- Une occurrence étrangère peut avoir un coefficient propre nul au point : elle « perd sa variable » et ne demande alors aucune mesure pour ce coefficient.
- Le schéma par horaires a des formes de degré ≤ R − 1, et ses mesures viennent d’une matrice commune à tous les points.
- Un théorème cité compte comme cité, pas comme démontré.
- Le bibliothécaire du cycle signale trois points à trancher dans les rapports : l’énoncé pose c = rang(I − M₀), alors que le manuscrit compte les vecteurs de base mesurés, ce qui donne c ≥ rang(I − M₀) (les deux coïncident par calcul exact pour 2 ≤ R ≤ 11, pas pour R = 1) ; la question 4 ne dit pas si l’on minimise max_t ρ_t ou Σ_t ρ_t (traiter le maximum, qui est celui du coût, et donner la somme si elle se calcule) ; « absorber » et le coefficient p_{e,v,v′} ne sont pas définis par la source (la définition de l’énoncé, coefficient de P_{e,v} sur v′, est celle de la direction).
- Dans le schéma par horaires, si deux occurrences d’une même variable sont dans la même copie, leurs coefficients s’ajoutent : le coefficient propre n’est pas toujours celui d’une seule étiquette.
