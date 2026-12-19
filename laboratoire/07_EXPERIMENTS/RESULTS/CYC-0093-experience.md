# CYC-0093 · Compte rendu de l’expérience du rédacteur

Rédacteur (agent Claude Opus), 8 décembre 2026. Programme : `laboratoire/07_EXPERIMENTS/CYC-0093/experience.py` ; sortie : `laboratoire/07_EXPERIMENTS/CYC-0093/sortie_experience.txt`. Démonstration contrôlée : [CYC-0093](../../05_PROOFS/DRAFTS/CYC-0093.md).

## Questions et réponses

**Que contrôle l’expérience ?** Toutes les identités et inégalités finies sur lesquelles repose la démonstration : identité de la moyenne, absence de cycle, queue binomiale, lemme de protection de la partition, borne par partition, limites de la question 1, cube recopié, lemme de coupe, passage aux étiquettes éloignées, formule facile, construction de la majoration, et l’évaluation numérique des planchers.

**Qu’a-t-elle donné ?** 36 vérifications, aucun échec, en 12,7 s. Les contrôles sont exacts (entiers, fractions, rang sur F_p) sauf trois, marqués « flottant ».

**Qu’est-ce qui n’est pas contrôlé ?** Les énoncés cités (Arora 2008, Chang 2024, Brito 2022) et tout ce qui est asymptotique : les planchers et le majorant ne sont qu’évalués, pas simulés à leur taille.

## Commande et durée

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0093/experience.py

Python 3.14.8, bibliothèque standard, graine 93. Durée mesurée : 12,7 s (11,7 s de calcul). Aucun code tiers exécuté ; les programmes des explorateurs n’ont pas été lancés, leurs contrôles utiles sont réécrits ici.

## Contrôles

| | Ce qui est vérifié | Énoncé | Nature | Résultat |
|---|---|---|---|---|
| C1 | Loi de φ_ξ(d) − φ_ξ(a) par énumération de **tous** les tirages : Bin(2m, ½) − m (tirage indépendant, 5 couples (r, Q), 1 146 couples (a, d)) ; pas ±1 de probabilité π_r (tirage équilibré, r ≤ 5, 5 921 couples) ; moyenne du compte = Σ ρ₂ sur 20 ensembles X ; φ_ξ 1-lipschitzienne ; sur H × H chaque tirage équilibré vaut D·P[Y − Y′ ≥ R] | lemme 3 | exact (fractions) | OK |
| C2 | U(ψ) sans cycle pour ψ quelconque (150 instances, ex aequo compris) ; le potentiel min(dist(·, Z), R) est 1-lipschitzien et son ensemble est contenu dans U(φ) ; rang(I − M) ≥ |U| pour M admissible aléatoire sur F_p, p = 1 000 003 | lemme 1, corollaire 2 | exact | OK |
| C3 | Identité de monotonie (m ≤ 150, 11 627 couples) ; encadrement e^{−R²/(m−R+1)}/(2√m) ≤ ρ₂ ≤ e^{−R²/m} et formes sans facteur polynomial (m ≤ 300, 45 150 couples) ; ρ ≥ 1/12 dès que m ≥ 8R² (R ≤ 4, deux tirages) ; 1/4 < 5/16 à r = 2 ; domination ρ_{π_r} ≥ ρ₂ pour 3 ≤ r ≤ 8, m ≤ 30 (15 violations pour r = 2) ; corollaire O1 (Q ≤ 300) | lemmes 5, 6, proposition 7, corollaire 9 | exact, sauf encadrement et O1 : **flottant** (logarithmes de grands entiers exacts, marge 10⁻⁹) | OK |
| C4 | Sur 220 X aléatoires : ⌈borne additive⌉ et ⌈borne locale⌉ ≤ plus grand ensemble sans cycle (exhaustif) ≤ plus petite partition en cliques bidirigées (exhaustif) ; c_X connu exactement dans 203 cas ; témoin « 1/36 » du cycle 89 (27/128, c_X = 1) ; code ternaire de distance 2 (borne locale = 36) | théorème 4, proposition 10 | exact | OK |
| C5 | Partition de Calinescu–Karloff–Rabani : 16 espaces de N ≤ 6 horaires, toutes les permutations, β intégré exactement par morceaux entre entiers ; minoration conditionnelle, minoration (g(Δ/4−ρ)/g(Δ/2+ρ))^{8ρ/Δ} ≥ N^{−8ρ/Δ} (616 cas, rapport minimal 1,83 pour ρ ≥ 1), diamètre < Δ | lemme 13 | exact (la comparaison finale à une puissance réelle est en flottant) | OK |
| C6 | Espérance exacte de |U(ψ)| (partition et ordre aléatoire des morceaux) ≥ ½·N^{−8(R−1)/⌈sQ⌉}·|Far_s| (34 cas ; rapport minimal 1,000 à R = 1) ; ≤ plus grand ensemble sans cycle ; chaque réalisation tirée est sans cycle | théorème 14 | exact (même remarque) | OK |
| C7 | Cliques à distance propre R (R = 2 à 7) ; g copies sans marquage, c_X = g ; au-delà de 3R − 2, voisinages sortants sans arc et c_X ≥ ⌈(√(8|U|+1) − 1)/4⌉ (60 X) ; deux groupes, c_X = m | proposition 11 | exact | OK |
| C8 | Cube recopié : correspondance des arcs et de la diagonale (k = 2, 3 ; b = 2, 3 ; tout R) ; borne additive à t = ½, k = 4 : 15,3 ; 0,107 ; 1,0·10⁻⁷ ; 8,0·10⁻³⁰ pour Q = 4, 16, 64, 256, alors que 37 ≤ c_X ≤ 48 | propositions 18, 19 | exact (fractions, affichées en flottant) | OK |
| C9 | Heawood (BᵀB = 2I + J) et double revêtement de Petersen (BᵀB = J − A + 2I) ; pour r = 2 à 8, accord maximal exact sur tous les partages ≤ M(2/r + σ₂/3), clauses mêlées ≥ γ₀(n − p)/6 | lemme 22 | exact (σ₂ = √2 comparé en flottant) | OK |
| C10 | 240 instances : Σ dist ≥ ηQM, occurrences éloignées ≥ (η − s)M, h·|Far_s(X)| ≥ occurrences éloignées, horaires de clauses aléatoires ou adverses | lemmes 23, 24 | exact | OK |
| C11 | Un seul horaire de clause : B′ sans arc, rang |B′| (80 X, F_p) ; clauses disjointes : équilibre, q = 0, E = 14,2 ; 16,8 ; 23,5 ; 36,7 pour n = 12, 30, 300, 30 000 | propositions 30, 31 | exact (E affiché en flottant) | OK |
| C12 | Construction de la majoration à petite taille (5 cas, formules (3, 3)-régulières aléatoires, n de 3 000 à 8 000) : équilibre des variables, h ≤ T + 2 ≤ 9n/D + 9/N₀ + 3 (atteint dans 3 cas) | théorème 29 | exact | OK |
| C13 | Constantes A(16), B(16), κ₁ du théorème 15 du cycle 89 et borne 3,9828 avec h ≤ 9,03·n/D ; table des planchers (sans source, Arora avec C_e = 1, Chang avec β = 1/256 : **valeurs d’essai**), du majorant, et du plancher implicite de la chaîne du théorème 26 (dichotomie) pour log₂ n = 10 à 128 et deux θ | théorèmes 26 à 29 | **flottant** | OK |
| C14 | Quatre K exactement équilibrés (union des décalages cycliques de lettres, r = 3, 4, 5, 8) : P[dist ≥ ⌈Q/6⌉] ≥ 1/5 (≈ 0,997 partout) | lemme 8 | exact | OK |

## Calculé et extrapolé

- **Calculé** : tout ce qui est fini et petit — lois, identités, minorations sur des X de moins de 40 étiquettes (exhaustif jusqu’à 13 étiquettes éloignées), partitions sur N ≤ 6 horaires, graphes à n ≤ 10, constructions à n ≤ 8 000.
- **Extrapolé, non simulé** : les planchers des théorèmes 26 à 28 et le majorant du théorème 29 sont asymptotiques (n ≥ 2^{2^{16}} pour le majorant) ; C13 n’évalue que leurs formules. Les colonnes Arora et Chang emploient des valeurs d’essai des constantes non chiffrées (C_e = 1, β = 1/256), qui n’ont aucune valeur probante. Le plancher implicite néglige le terme 1/n.
- **Non contrôlé** : les énoncés cités ; la proposition 32 (reprise du théorème 14 du cycle 89) ; la domination du tirage équilibré au-delà de m = 30 ; c(2, 4, 2), seulement encadré entre 37 et 48.

## Résultat

36 vérifications, 0 échec. Rien dans les contrôles ne contredit la démonstration. Le lemme de protection est le plus serré à R = 1 (rapport 1,000, égalité exacte) ; la multiplicité h de la construction atteint sa borne T + 2 dans trois cas sur cinq.

## Références

Arora 2008 et Chang 2024 (énoncés cités, non contrôlés) ; Brito 2022 (existence de la famille, non contrôlée). Voir la section « Références » de la démonstration.
