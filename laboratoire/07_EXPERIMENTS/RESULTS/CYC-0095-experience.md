# CYC-0095 · Expérience du rédacteur (R3)

Rédacteur du cycle (agent Claude Opus), 10 décembre 2026. Programme : `laboratoire/07_EXPERIMENTS/CYC-0095/experience.py` (un seul fichier, bibliothèque standard). Sortie : `laboratoire/07_EXPERIMENTS/CYC-0095/sortie_experience.txt`. Démonstration servie : [CYC-0095](../../05_PROOFS/DRAFTS/CYC-0095.md).

## Questions et réponses

**Que rejoue ce programme ?** Tous les contrôles finis dont la démonstration se sert : chute de rang, rang par blocs, absorption atteinte, inégalités probabilistes et arithmétique du plancher en n^{2/3}, lemme de coupe, largeur d’arbre, schéma par horaires dans le modèle, critère linéaire, petits cas de la question 4, lemme de rang des matrices creuses. Quinze contrôles, numérotés C1 à C15.

**Qu’est-ce qui est exact, qu’est-ce qui est en flottants ?** Tout est en entiers et en fractions, sauf C15 (évaluation des planchers à grande taille) et la comparaison finale de C13, en flottants et marqués comme tels. Rien n’est extrapolé : les valeurs asymptotiques de C15 sont des évaluations de formules démontrées, pas des mesures.

**Le résultat ?** Les quinze contrôles passent. Les petits cas certifient le minimum de max_t ρ_t sur onze instances sur douze de la liste de B (dont Petersen, que B n’avait qu’encadré) et sur toutes les instances de A.

## Commande et durée

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0095/experience.py > laboratoire/07_EXPERIMENTS/CYC-0095/sortie_experience.txt

depuis la racine du projet ; Python 3.14.8 ; durée mesurée **9,4 s** (un cœur). Graines fixes : la sortie est reproductible. Le programme se termine par « SUCCÈS » et un code de retour 0, ou par la liste des échecs et le code 1.

## Contrôles

| Contrôle | Ce qu’il vérifie | Énoncé servi | Résultat | Nature |
|---|---|---|---|---|
| C1 | (T − t)^{k − rang N(t)} divise det N sur 120 matrices de rang imposé en t (points entiers, demis, négatifs) ; Σ_t (k − rang N(t)) ≤ deg det N ≤ kR sur 66 matrices P·D·P⁻¹ avec N(0) = I | lemmes 1, 4 | aucun échec | exact |
| C2 | rang N_F(t) ≤ Σ_h min(m_h, d_h + b_h) ≤ mauvais_F(t) + ρ_t(F) sur 300 configurations à un point qui vérifient (3) (K4, Fano, chaîne) ; forme fine strictement meilleure dans 252 | lemme 3 | aucun échec | exact |
| C3 | Construction de la proposition 10 pour 14 triplets (k, d, R) : (3), P(0) = e_v, degré ≤ R, dimension ≤ d en ⌊kR/(k − d)⌋ points, coefficients propres non nuls ; det N_F = mineur de la source pour k = 2 (100 tirages) ; deux occurrences d’une même variable logées par une ligne en 10 points | corollaire 8, proposition 10, remarque 9 | aucun échec | exact |
| C4 | Λ existe si et seulement si Σ_t (q_t + 1) ≥ D + 1 (système de Hermite confluent résolu en fractions, 150 cas) | fait 6 | aucun échec | exact |
| C5 | Sur 400 lois exactes de sommes de Bernoulli signées : E W⁴ ≤ σ² + 3σ⁴, σ² = Σ p(1 − p), E\|W\| ≥ σ²/√(1 + 3σ²) et ≥ ½min(σ², σ) (comparaisons par carrés), E Z₊ ≥ ½EZ + ¼E\|Z − EZ\| (cinq décalages) | théorème 13, étapes 4 et 5 | aucun échec | exact |
| C6 | Sur 24 conceptions de K4 et de Fano (groupes, affectations, dimensions tirés ; π ∈ {1/5, 1/4, 1/3, 1/2}), espérances exactes sur les 4^n tirages de F_π : loi jointe de (X_h, Y_h) = produit des marginales ; Σ_h E Z_h = −ρ_t ; σ_h² ≥ (1 − π)E X_h ; MAD_h ≥ ½min(σ_h², σ_h) ; D_t ≥ ¼ΣMAD_h − ρ_t/2. Suite : sur le témoin valide de Fano I5, Σ_t E ch(t) ≤ Σ_t E(k − rang N_F(t)) ≤ πnR pour π = 1/3, 1/2, 1, et rang N_F(t) ≤ borne du lemme 3 pour les 4^7 familles | théorème 13, étapes 1, 3, 4, 5 | aucun échec | exact |
| C7 | BᵀB pour K4, Fano, Petersen (σ₂ = 1, √2, 2) ; formules dans 𝓕(λ₀) ; lemme C sur tous les partages (15, 877, 115 975), chaque clause affectée à son meilleur groupe ; mélange sur tous les couples (S, T) de K4 et de Fano | lemme C | aucun échec ; marge maximale (non étrangères − 3s)/(σ₂n) = 0,500 [flottant, affichage seulement] | exact |
| C8 | Largeur d’arbre exacte (programmation dynamique sur les ordres d’élimination) : K4 3, Fano 6, Petersen 7 ; tw + 1 ≥ γ₀n/(12 + γ₀) ; constantes de A et du bibliothécaire affichées | lemme 12 | aucun échec | tw exact ; bornes en flottants |
| C9 | Schéma par horaires sur 11 instances de B × 5 choix de M₀ (zéro, identité permise, cliques, deux tirages sur le support permis) : (3) avec les mesures du manuscrit, P(0) = e_v, degré ≤ R_s − 1, caractère statique, coefficient propre 1 − σ_o + σ_oφ_{u,u}, ρ^min ≤ ρ^C ≤ Σ_g min(\|S\|, hc) ≤ min(n, rhc), ρ^C ≥ rang(E − A(0)) avec A(0) à support permis, Hermite exacte avec q = ⌈(M(R_s − 1) + 1)/Q⌉ − 1 ; un cas où une variable a deux étiquettes dans une copie avec M₀[u, w] ≠ 0 | propositions 22 à 26 (ii) | aucun échec | exact |
| C10 | Critère linéaire : 500 systèmes, 437 solutions vérifiées, 63 certificats duals vérifiés ; ligne somme : sur 300 occurrences, \|Z\| ≤ R suffit et la faisabilité force \|Z(x)\| ≤ R | lemme 27, proposition 19 | aucun échec | exact |
| C11 | Petits cas (voir plus bas) | section 5 | témoins valides ; valeurs de A retrouvées | exact |
| C12 | rang ≥ k²/(k + 2a) sur 300 matrices creuses à diagonale non nulle ; blocs de uns (ordre de la borne) | lemme de Turán | aucun échec | exact |
| C13 | Profil de la proposition 16 : E(X − Y − d)₊ calculé exactement pour des groupes à autant de clauses que de variables (s = 4 à 24, p = ½), comparé à E X·e^{−d²/(2s)} | proposition 16 | sous la borne partout | espérances exactes, comparaison en flottants |
| C14 | Arithmétique des étapes 7 et 8 sur 2 698 tirages exacts de (θ, n, S̄, ρ̄) : x = 192S̄ρ̄/(θ²n) ; π ≤ ½ ; 3D/π ≥ A/max(1, √λ) − B/λ ; cas 1 (826 tirages) : > 3θn/128 ; cas 2 (556) : = θ³n²/(8192S̄ρ̄) ; cas 3 (1 316) : S̄ρ̄² > θ³n²/24576 | théorème 13, étapes 7 et 8 | aucun échec | exact |
| C15 | Valeur des planchers en √n et en n^{2/3}, de 3θn/128 et de la majoration, pour θ ∈ {0,05386 ; 0,5286 ; ⅓} et n de 10⁶ à 10^{18} ; n où le plancher en n^{2/3} dépasse celui en √n | théorème 13 (portée numérique) | croisement à n ≈ 1,15·10^{12} (λ₀ = 2√2 + 0,01), 1,2·10⁹ (Fano), 4,9·10⁹ (Petersen) ; constantes 24576^{1/3} = 29,0739, 8192^{1/3} = 20,1587 | flottants ; évaluation de formules, la majoration n’est valable que pour n ≥ 2^{2^{16}} |

## Petits cas (C11)

**Méthode.** Minorant : plus petite configuration de dimensions (d_{t,h} ≤ |S_{t,h}|) telle que Σ_t Σ_h (m_h − d_{t,h} − b_h)₊ ≤ |F|·R pour **toutes** les familles de variables distinctes. Comme le terme ne dépend que de m_h − b_h, une programmation dynamique sur les variables énumère tous les vecteurs (m_h − b_h)_{t,h} avec le plus petit |F| : le minorant est exhaustif (20 à 589 vecteurs utiles selon l’instance). Majorant : optimum exact des schémas « par perte » (espaces de coordonnées ; chaque variable choisit ses points de mesure), avec un témoin vérifié en fractions ((3), P(0) = e_v, degré ≤ R, ρ^min du témoin). Schéma par horaires : construction de B (recopiée et vérifiée), au même degré R (R_s = R + 1), meilleur de trois M₀ pour max_t ρ^min.

**Résultats [calculé].**

| Instance | max ρ_t | Σ ρ_t (minorant, perte) | horaires max ρ^min (ρ^C) | horaires Σ ρ^min | r·h·c |
|---|---|---|---|---|---|
| I1 K4 | 2 (certifié) | 4, 4 | 4 (4) | 8 | 8 |
| I2 K4 | 1 (certifié) | 3, 3 | 2 (2) | 7 | 4 |
| I3 chaîne | 2 (certifié) | 5, 5 | 3 (3) | 8 | 24 |
| I4 disjointes | 0 (certifié) | 0, 0 | 0 (0) | 0 | 0 |
| I5 Fano | 2 (certifié) | 4, 4 | 4 (4) | 9 | 24 |
| I6 Fano | 2 (certifié) | 5, 7 | 5 (5) | 17 | 20 |
| I7 Fano | 2 (certifié) | 4, 4 | 4 (4) | 8 | 54 |
| I8 Fano | 2 (certifié) | 5, 7 | 4 (6) | 13 | 24 |
| I9 Fano | 1 (certifié) | 1, 1 | 1 (1) | 3 | 4 |
| I10 Petersen | 4 (certifié) | 8, 8 | 7 (7) | 15 | 40 |
| I11 Fano | [2, 3] | 5, 8 | 6 (7) | 18 | 36 |
| I12 K4 | 2 (certifié) | 5, 6 | 3 (4) | 11 | 16 |

Instances A(k, Q, R) de l’explorateur A, huit triplets de (2, 2, 1) à (3, 5, 2) : minimum de max_t ρ_t = ⌈k(Q − R)/Q⌉ et de la somme = k(Q − R), certifiés ; schéma par horaires : k en tout point. Quarante instances « à motifs d’appartenance variables » tirées à nouveau (graine 95011, k ≤ 5, Q ≤ 6, R ≤ 3) : minimum certifié 40 fois ; schéma par horaires égal à max_t #{ i : t ∈ F_i, |F_i| > R } dans les 40 cas, strictement au-dessus du minimum 19 fois.

**Ce qui est calculé et ce qui ne l’est pas.** Tout le tableau est calculé. Les sommes de I6, I8, I11, I12 ne sont qu’encadrées ici ; B a trouvé de meilleurs témoins (I6 : 5, certifié avec le minorant ; I11 : 7 ; I8 : 7 ; I12 : 6) par recherche guidée dans ses propres programmes, non rejoués. Le schéma par horaires n’est essayé qu’avec trois M₀ sur les instances de B ; sur les instances de A, sa valeur est exacte pour toute M₀ (argument de la démonstration, section 5). Rien n’est extrapolé aux grandes tailles.

## Ce qui vient des explorateurs

- Les horaires des douze instances de B sont recopiés de sa sortie `explorateur-b/sortie_petits_cas.txt` ; la construction du schéma par horaires et les trois choix de M₀ reprennent `explorateur-b/horaires.py`, relus ligne à ligne contre l’énoncé (étiquettes, copies, E_{u,w}, φ_{u,w}, support |E_{u,w}| ≤ R_s − 1, mesures par copie). Les formules (K4, Fano, chaîne, clauses disjointes, voisinages de Petersen) sont celles de B.
- Les instances A(k, Q, R) et les instances à motifs suivent les définitions de A (propositions 16 et 17 de A) ; les instances à motifs sont tirées à nouveau, pas recopiées.
- Le minorant par programmation dynamique, l’optimum exact des schémas par perte, C4, C6 (suite), C13 et C14 sont nouveaux.
- Aucun code tiers n’a été exécuté ; aucun programme d’explorateur n’a été lancé.
