# CYC-0089 · Carte des obligations

Auteur : direction (rôle d’analyste). Elle décompose l’[énoncé figé](spec.md) en lemmes testables. Les notations sont celles de l’énoncé. Chaque lemme porte sa dépendance, sa difficulté estimée et le test qui pourrait le réfuter. Rien ici n’est démontré : ce sont des obligations.

## Ce que le carnet savait déjà

Requêtes de la direction, 7 décembre 2026, détaillées dans le [cadrage de la route](../../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md) : quatre questions par le sens (`mots_sens.py`, -k 10), onze recherches par les mots, catalogue d’outils. Ce qui touche les obligations :

- La [résolution ETH](../../../fiches/2026-11-29-resolution-eth-par-deformation-et-interpolation.md) donne les trois facteurs du coût et le choix conjoint de r, Q et R, sans la loi qui les lie.
- Le cadrage donne cette loi et les deux contraintes (queue binomiale, étiquettes peuplées), lues dans le TeX du manuscrit.
- Le [dossier I](../../02_LITERATURE/route-3sat-2026-12-07/I-minrang-et-rigidite.md) propose de lire c(r, Q, R) comme un rang à support prescrit et donne une borne inférieure par un ensemble d’étiquettes deux à deux éloignées ; énoncés de mémoire, non audités.
- Un [sondage](../../07_EXPERIMENTS/route-3sat-2026-12-07/sondage_mesures.txt) calcule exactement, pour r pair, la borne supérieure acquise et cette borne inférieure : même forme en R²/Q, rapport des exposants voisin de 2.
- Le carnet ne contient aucun résultat sur les étiquettes partielles (question 3).

## Question 1 · Encadrement de c(r, Q, R)

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L1 · diagonale libre | Soit B′ = { u : \|E(u, u)\| ≥ R }. Alors c(r, Q, R) = c_{B′}(R) : les étiquettes hors de B′ ne coûtent rien | — | faible | Calcul exact du rang minimal sur r = 2, Q = 1 et Q = 2, avec et sans les étiquettes hors de B′ |
| L2 · bloc identité | Si U ⊂ B vérifie \|E(u, w)\| ≥ R pour tous u, w de U, u = w compris, alors rang(I − M) ≥ \|U\| pour toute M admissible | — | faible | Chercher une M admissible et un tel U avec rang < \|U\| sur un petit cas |
| L2′ · bloc triangulaire | Même conclusion si U est ordonné, \|E(u, u)\| ≥ R pour tout u de U, et \|E(u, w)\| ≥ R dès que u précède w | — | faible | Idem ; comparer la taille des meilleurs U de L2 et de L2′ sur les petits cas |
| L3 · ensembles éloignés | Si A et Δ sont deux ensembles d’horaires tels que tout a de A et tout d de Δ diffèrent en au moins R positions, alors U = { u : a_u ∈ A, d_u ∈ Δ } vérifie l’hypothèse de L2. Donc c ≥ \|A\|·\|Δ\| | L2 | faible | Énumération sur r = 2, Q ≤ 6 |
| L4 · taille | Il existe A et Δ comme en L3 avec \|A\|·\|Δ\| ≥ D·exp(−κ₂·R²/Q)/P(Q), pour une constante κ₂ et un polynôme P explicites, sur une plage explicite de R | L3 | moyenne : constantes, r impair, minoration d’une queue binomiale | Calcul exact du produit pour une grille de (r, Q, R) ; comparer à la forme annoncée |
| L5 · plafond de l’argument | Pour tous A et Δ à distance au moins R, \|A\|·\|Δ\| ≤ D·exp(−κ₃·R²/Q). L’argument de L3 ne peut donc pas fermer seul l’écart avec la borne supérieure | — | moyenne ; facultatif | Recherche exhaustive du meilleur couple (A, Δ) sur r = 2, Q ≤ 4 |
| L6 · borne supérieure affinée | La borne acquise 2D·exp(−R²/(8Q)) se resserre : c ≤ D·Pr[W ∉ 𝓘] avec la meilleure fenêtre, et l’exposant exact de cette queue en fonction de p = (r − 1)/(2r) | acquis | faible | Calcul exact de la queue |
| L7 · petit R | Si R ≤ √Q, alors c ≥ δ·D pour une constante δ > 0 explicite | L4 | faible | Calcul exact à R = ⌊√Q⌋ |
| L8 · corps | L1 à L4 valent sur tout corps ; la borne supérieure acquise demande que 2 soit inversible, ou un autre argument | L1 à L4 | faible | Refaire le petit cas sur le corps à deux éléments |

**Écart attendu.** L4 et L6 donnent log(D/c) = Θ(R²/Q) dès que R ≥ √Q, avec deux constantes différentes. Fermer l’écart des constantes n’est pas exigé.

## Question 2 · Plancher du schéma

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L9 · nombre de points | Les contraintes 12·D² ≤ M ≤ 3n donnent Q ≤ log₂(n/4)/(4·log₂ r) | — | faible | Vérification numérique |
| L10 · mesures | Le nombre de lignes vérifie L = r·h·c ≥ r·(M/D)·c ≥ r·n·(c/D). Le terme de mesures de l’exposant est donc au moins r·n·(c/D)·log₂(2D + 1) | L1 à L4 | faible | Relire la définition de h dans le modèle |
| L11 · degré forcé | Si l’exposant est au plus ε·n avec ε donné, alors R² ≥ (Q/κ₂)·ln(g(r, Q, ε)) pour une fonction g explicite ; en particulier R ≥ c₀·√Q | L4, L10 | moyenne : le facteur polynomial de L4 ne doit pas annuler le logarithme | Tableau numérique de l’exposant pour R sous √Q |
| L12 · données de Taylor | Avec q = ⌊3nR/Q⌋ : log₂ C_q ≥ log₂ C(n, min(q, n)) et, si q ≤ n/2, log₂ C_q ≥ q·log₂(n/q) | — | faible | Calcul exact de C_q |
| L13 · groupes | Le terme 2n/r impose r ≥ 2n/E | — | faible | — |
| L14 · assemblage | E*(n) ≥ c₁·n·φ(n) pour une fonction φ explicite, à comparer au O(n·(log log n)²/√log n) du manuscrit. Dire si les deux ordres coïncident | L9 à L13 | moyenne : trois termes à équilibrer, arrondis | Minimisation numérique de l’exposant sur une grille de (r, Q, R) pour n = 2^{2^j}, avec c remplacé par ses deux bornes |

## Question 3 · Étiquettes partielles

| Lemme | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L15 · sous-matrice | Pour toute partie X de B, c_X(R) ≤ min(\|X\|, c(r, Q, R)) | — | faible | — |
| L16 · borne par parties éloignées | c_{K×K}(R) ≥ max \|A\|·\|Δ\| sur les parties A, Δ de K à distance au moins R | L2, L3 | faible | Petits K par énumération |
| L17 · effet de l’équilibre | Si K est équilibré, deux mots tirés dans K diffèrent en moyenne en au moins Q·(1 − 2/r) positions. Question : K contient-il toujours deux parties éloignées de taille au moins \|K\|·exp(−κR²/Q) ? | L16 | élevée ; peut rester ouverte | Chercher un K équilibré sans grandes parties éloignées : codes à poids constant, mots à nombre fixé de lettres dans chaque moitié de l’alphabet |
| L18 · exemples | Calculer c_{K×K}(R)/\|K\|² pour : K = [r]^Q ; K un code de distance minimale au moins R ; K obtenu en fixant une statistique linéaire | L15, L16 | moyenne | Les valeurs calculées contredisent une borne générale annoncée |

## Dépendances

L2 → L3 → L4 → L7, L10, L11 → L14. L1 et L8 sont indépendants. L6 ne sert qu’à la comparaison. L15 à L18 ne servent qu’à la question 3.

## Points où l’énoncé peut être mal lu

- E(u, w) compare le **premier** horaire de w au **second** horaire de u.
- L’hypothèse de L2 porte aussi sur u = w.
- Le rang est celui de I − M, pas de M.
- Dans le modèle de coût, c est le rang résiduel de la matrice choisie, et h est au moins M/D.
