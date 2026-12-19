# CYC-0093 · Carte des obligations

Auteur : direction (rôle d’analyste). Elle décompose l’[énoncé figé](spec.md) en lemmes testables. Les notations sont celles de l’énoncé. De plus : t = R/Q ; ρ₂(m, R) = P[Bin(2m, ½) ≥ m + R] ; N = N(X) ; une étiquette est dite éloignée au seuil s si dist(a, d) ≥ sQ. Chaque lemme porte sa dépendance, sa difficulté estimée et le test qui pourrait le réfuter. Rien ici n’est démontré : ce sont des obligations.

## Ce que le carnet savait déjà

Requêtes de la direction, 8 décembre 2026, détaillées dans le [cadrage](../../../fiches/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md) : quatre recherches par les mots, quatre par le sens (`mots_sens.py`, -k 10). Ce qui touche les obligations :

- Le cycle 89 donne l’ensemble sans cycle, le potentiel et le tirage de parties aléatoires de l’alphabet (théorème 19 de sa [démonstration](../../05_PROOFS/DRAFTS/CYC-0089-v2.md), exploité par la variance seulement).
- Le cadrage donne une borne « par moyenne » sur ce tirage, contrôlée par un [sondage exact](../../07_EXPERIMENTS/route-3sat-2026-12-08/sondage_moyenne.txt), et montre qu’elle ne suffit pas quand Q est grand devant log N.
- Les dossiers [G](../../02_LITERATURE/route-3sat-2026-12-08/G-metriques-de-type-negatif.md) et [H](../../02_LITERATURE/route-3sat-2026-12-08/H-concentration-inverse-et-minrang.md) proposent d’importer un théorème de séparation pour les métriques de type négatif ; énoncés lus sur des pages HTML, constantes non chiffrées, déductions non relues.
- Le [dossier de littérature du cycle](../../02_LITERATURE/CYC-0093-litterature.md) a relu ces énoncés sur leurs pages HTML et en ajoute un, plus fort : le théorème 3 de Chang 2024 (prépublication, preuve non lue), qui donne une séparation à toutes les échelles. Il propose aussi une famille de formules (graphe d’incidence biparti 3-régulier presque ramanujien, Brito 2022) et un lemme de coupe.
- Avant ce dossier, le carnet ne contenait aucun lemme d’expansion pour les formules à trois occurrences.

## Question 1 · Borne par les distances

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L1 · identité de la moyenne | On tire à chaque position t une partie ξ_t de [r], chaque lettre gardée avec probabilité ½, indépendamment ; φ_ξ(x) = #{ t : x_t ∈ ξ_t }. Pour une étiquette à distance m, φ_ξ(d) − φ_ξ(a) + m suit Bin(2m, ½). Donc la moyenne sur ξ de #{ u ∈ X : φ_ξ(d_u) − φ_ξ(a_u) ≥ R } vaut Σ_{u ∈ X} ρ₂(dist(a_u, d_u), R) | acquis (potentiel) | faible | Énumération de tous les ξ en fractions exactes, sur des X quelconques |
| L2 · borne | c_X(R) ≥ Σ_{u ∈ X} ρ₂(dist(a_u, d_u), R), pour tout X, sur tout corps | L1 | faible | Comparer aux valeurs exactes connues (cycle 89 : codes, grappes, témoin à 1/36) |
| L3 · monotonie et forme agrégée | ρ₂(m, R) croît avec m. Si f·\|X\| étiquettes sont éloignées au seuil s, alors c_X(R) ≥ f·\|X\|·ρ₂(⌈sQ⌉, R) | L2 | faible | Tableau de ρ₂ |
| L4 · queue explicite | Une minoration ρ₂(m, R) ≥ e^{−κR²/m}/P(m) avec κ et P explicites, sur une plage explicite R ≤ θm | — | moyenne : constantes | Calcul exact sur une grille |
| L5 · tirages équilibrés | Avec des parties de taille ⌊r/2⌋ tirées uniformément, la loi de l’écart par position change ; dire si la borne s’améliore, et retrouver D·P[Y − Y′ ≥ R] sur X = [r]^Q × [r]^Q | L1 | moyenne | Énumération pour r = 2, 3, 4 |
| L6 · réponse à l’obligation du cycle 89 | Pour K équilibré, r ≥ 3 : c_{K×K}(R) ≥ (\|K\|²/5)·ρ₂(⌈Q/6⌉, R). Comparer au théorème 19 du cycle 89 | L3 | faible | Les contre-exemples du cycle 89 (tous à R > diamètre) |
| L7 · plafond de la méthode | Sur le cube binaire recopié (2^k horaires, Q positions), la borne de L2 est en e^{−Θ(t²Q)}, alors que c_X/N² est en e^{−Θ(t²·k)} par les acquis. La moyenne à positions indépendantes ne peut donc pas répondre à la question 2 | L2, acquis | faible | Calcul exact pour k = 4, Q = 4, 8, 16 |

## Question 2 · Borne par le nombre d’horaires

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L8 · type négatif | L’application x ↦ v_x = (indicatrice de x_t)_t/√Q envoie les horaires sur des vecteurs unité, et ‖v_x − v_y‖² = 2·dist(x, y)/Q. La distance dist/Q est une métrique de type négatif de diamètre ≤ 1 | — | faible | Calcul direct |
| L9 · séparation, cas produit | [théorème cité] Si la distance moyenne dans K vaut au moins sQ, il existe S, T ⊂ K de taille ≥ β(s)·\|K\| avec dist(S, T) ≥ γ(s)·Q/√log\|K\|. Alors S × T est sans arc et c_{K×K}(R) ≥ β²\|K\|² dès que R ≤ γQ/√log\|K\| | L8, source | moyenne : énoncé exact, étalement, points confondus | Relire l’énoncé sur la source ; sur un petit K, recherche exhaustive de S, T |
| L10 · séparation, étiquettes quelconques | [théorème cité] Il existe des constantes C, p telles que, si R ≤ 16s·Q/(C·√log N), une fraction p des étiquettes de X éloignées au seuil s forme un ensemble sans arc. Donc c_X(R) ≥ p·#{ u ∈ X éloignée au seuil s } | L8, source | forte : quantificateurs du théorème cité ; l’ensemble retenu doit être sans arc, diagonale comprise | Relire sur la source ; chercher un X où aucune étiquette éloignée n’est isolable |
| L11 · l’échelle est la bonne | Sur le cube binaire recopié, c_X(tQ)/N² = e^{−Θ(t²·log N)} : le seuil t ≍ 1/√log N de L9 ne peut pas être dépassé d’un ordre | acquis | faible | Formules du cycle 89 |
| L12 · au-delà du seuil | [théorème cité, prépublication] Il existe des constantes universelles β, κ₀ > 0 telles que, pour tout s ∈ ]0, 1] et tout R ≤ β·s·Q/2 : c_X(R) ≥ κ₀·N^{−(R/(βsQ))²}·#{ u ∈ X éloignée au seuil s }. Le cas R/Q ≤ βs/√ln N redonne L10 | L8, source (Chang 2024, théorème 3) | forte : hypothèse quasi-symétrique à vérifier, sens de la paire, points distincts, un seul τ pour toutes les étiquettes ; preuve de la source non lue | Relire l’énoncé sur la source ; cube binaire recopié (L11) ; chercher un X où la borne dépasserait une valeur exacte connue |
| L12′ · sans le théorème cité | Ce qu’on sait démontrer sans source pour t au-delà de 1/√log N : L2 ; un sous-code glouton de distance ≥ R | L2 | moyenne | — |
| L13 · corps | L2, L9, L10 valent sur tout corps (ils passent par l’ensemble sans cycle) | acquis | faible | — |
| L14 · rôle du type négatif | Sur un expanseur muni de la distance de plus court chemin, deux parties de taille linéaire sont à distance bornée : le seuil tomberait à 1/log N. Facultatif | — | faible | — |

## Question 3 · Plancher du schéma

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L15 · famille expansive | [avec un théorème cité : Brito 2022, deuxième valeur propre des graphes bipartis bireguliers aléatoires] Il existe une famille de formules F_n (trois variables par clause, trois occurrences par variable) et des constantes r₀, η > 0 telles que, pour tout r ≥ r₀, tout partage des variables en r parties d’au plus 2n/r éléments et toute affectation des clauses aux parties, au moins η·M occurrences (e, v) ont v hors de la partie de e | — | moyenne : existence, constantes | Petits graphes bipartis ; cas r proche de r₀ |
| L16 · des positions aux distances | Sous L15, Σ dist(a_v, d_e) ≥ η·Q·M, donc au moins (η/2)·M occurrences sont éloignées au seuil η/2 | L15 | faible | — |
| L17 · des étiquettes aux occurrences | Si X_s est l’ensemble des étiquettes éloignées au seuil s, le nombre d’occurrences éloignées est au plus h·\|X_s\|. Donc h·c_X(R) ≥ p·#{occurrences éloignées} sous L10 | L10 | faible | Relire la définition de h |
| L18 · mesures | Si R/Q ≤ seuil de L10, alors L = r·h·c ≥ p·(η/2)·r·M, et le terme de mesures vaut au moins L·log₂(2\|X\| + 1) ≥ L | L16, L17 | faible | — |
| L19 · données de Taylor | q = ⌊3nR/Q⌋ > 3nR/Q − 1 ; si q ≥ n, C_q = 3^n ; sinon log₂ C_q ≥ q·log₂(2n/q). Donc si R/Q dépasse le seuil de L10, le terme de Taylor vaut au moins de l’ordre de n·t·log₂(1/t) avec t ≥ b/√log(n + M) | — | faible : arrondis | Calcul exact de C_q |
| L20 · groupes | Le terme 2n/r impose r ≥ 2n/E ; pour r < r₀ il vaut déjà une constante fois n | — | faible | — |
| L21 · assemblage | Pour la famille de L15 et n assez grand : E*_libre(F_n) ≥ c₁·n·log log n/√log n avec L10 seul, et E*_libre(F_n) ≥ c₂·n·(log log n)^{3/2}/√log n avec L12 ; constantes non chiffrées si celles des théorèmes cités ne le sont pas. Dire ce qui dépend de quelle source | L12, L18 à L20 | moyenne : équilibrer mesures et données de Taylor quand la fraction décroît en N^{−κt²} | Minimisation numérique de la borne sur une grille, constantes fixées à des valeurs d’essai |
| L22 · comparaison | E*_libre(F_n) ≤ 4·n·(log₂ log₂ n)²/√(log₂ n) + O(log n), parce que le choix du manuscrit est un choix libre admissible. L’écart entre L21 et L22 est un facteur log log n avec L10, √(log log n) avec L12 | acquis | faible : vérifier que le choix du manuscrit respecte la contrainte d’équilibre et que (2\|X\| + 1) y vaut (2D + 1) | — |
| L23 · formule facile | Si les clauses n’ont aucune variable commune, on peut prendre d_e = a_v pour les variables de e : aucune étiquette n’a dist ≥ R dès R = 1, donc c = 0 et E*_libre est petit. Un plancher ne vaut pas pour toute formule | — | faible | Calcul direct |

## Question 4 · Reste

| Lemme | Énoncé | Dépend de | Difficulté | Test |
|---|---|---|---|---|
| L24 · ingrédient | Dire ce qui sépare encore L21 de L22 : une borne qui tienne compte de la taille de l’alphabet imposée par l’équilibre, ou une construction qui gagne ce facteur. Dire aussi ce qui manque pour chiffrer les constantes | L12 | — | — |
| L25 · constructions | Existe-t-il des horaires libres qui gagnent le facteur log log n de L22 ? | — | ouverte | — |

## Dépendances

L1 → L2 → L3 → L6 ; L2 → L7 ; L8 → L9, L10 ; L10, L15 → L16 → L18 ; L17 → L18 ; L18, L19, L20 → L21. L9 est le cas particulier de L10 pour un produit, avec un énoncé publié plus direct. L12 contient L10 ; L10 repose sur une source publiée en revue, L12 sur une prépublication.

## Points où l’énoncé peut être mal lu

- L’admissibilité vaut aussi sur la diagonale : une étiquette avec dist(a, d) ≤ R − 1 ne coûte rien.
- N(X) compte les horaires des deux composantes ensemble.
- « Éloignée au seuil s » compare dist(a, d) à s·Q, pas à R.
- h est la plus grande multiplicité, pas la moyenne ; le nombre de lignes est r·h·c, même si peu d’étiquettes ont la multiplicité h.
- L’exposant compte le facteur 2·Q·r : un Q ou un r exponentiel se paie.
- La contrainte d’équilibre porte sur les variables, pas sur les clauses ; pour r = 2 elle est vide.
- La question 3 demande une famille : le plancher ne peut pas valoir pour toute formule (L23).
- Un théorème cité compte comme cité, pas comme démontré : dire lequel, et ce qui a été relu.
