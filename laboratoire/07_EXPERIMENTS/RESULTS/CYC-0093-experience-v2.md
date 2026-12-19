# CYC-0093 · Compte rendu de l’expérience du rédacteur, version 2

Rédacteur (agent Claude Opus), 8 décembre 2026. Programme : `laboratoire/07_EXPERIMENTS/CYC-0093/experience_v2.py` ; sortie : `laboratoire/07_EXPERIMENTS/CYC-0093/sortie_experience_v2.txt`. Démonstration contrôlée : [CYC-0093-v2](../../05_PROOFS/DRAFTS/CYC-0093-v2.md). La version 1 (`experience.py`, sa sortie et son [compte rendu](CYC-0093-experience.md)) est figée.

## Questions et réponses

**Qu’est-ce qui a changé depuis la version 1 ?** Trois contrôles. C13 parcourt maintenant une vraie grille en log₂ n (la version 1 paramétrait par log₂ log₂ n en l’appelant log₂ n, objection O3). C11 prend r = max(2, ⌊n/3⌋) et teste n = 1 à 12 (objection O4). C15, nouveau, contrôle le lemme de protection sur des distances rationnelles non entières.

**Qu’a donné l’exécution ?** 39 vérifications, aucun échec. Les 35 vérifications reprises sans changement de C1 à C14 redonnent les mêmes valeurs qu’en version 1 (même graine).

**Que corrige la nouvelle grille de C13 ?** L’hypothèse du théorème 26 tient à partir de log₂ n = 12 pour θ ≈ 0,0539, et de log₂ n = 8 pour θ = 1 − √2/3. Le plancher sans source vaut ε_T ≈ 1,25·10⁻³ à log₂ n = 16 ; la valeur 6·10⁻⁶ de la version 1 correspondait à log₂ log₂ n = 16.

## Commande et durée

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0093/experience_v2.py

Python 3.14.8, bibliothèque standard, graine 93. Durée affichée : 70,5 s (45 s de calcul ; C15 en prend la plus grande part). Aucun code tiers exécuté.

## Ce qui a changé

| Contrôle | Version 1 | Version 2 |
|---|---|---|
| C11 | r = ⌊n/3⌋, n ∈ {12, 30, 300, 30 000} | r = max(2, ⌊n/3⌋), n = 1 à 12 puis 30, 300, 30 000 ; vérifie r ≥ 2, l’équilibre, q = 0, c = 0, 2n/r ≤ 8. E = 8,3 (n = 3) ; 11,0 (n = 5) ; 14,6 (n = 8) ; 14,2 (n = 12) ; 16,8 ; 23,5 ; 36,7 |
| C13 | boucle `e ∈ {10, 16, 32, 64, 128}`, `ell = 2**e` : grille en λ = log₂ log₂ n, mal étiquetée | grille ℓ = log₂ n ∈ {12, 16, 64, 2^10, 2^16, 2^32, 2^64}, colonnes ℓ et λ ; seuil exact de l’hypothèse n ≥ 32Λ/(θ ln Λ) (12, resp. 8) ; colonne Chang marquée « conditionnel » ; rapport plancher implicite / explicite affiché (4,8 à 19) |
| C15 | — | lemme 13 sur 14 métriques rationnelles non entières (plus courts chemins de poids rationnels), N ≤ 6, trois Δ par métrique, ρ ∈ {0, Δ/8, Δ/4 − 1/1000, Δ/4} et les distances ≤ Δ/4 ; toutes les permutations ; β intégré exactement entre les points de rupture d(y, p) et d(x, y) ± ρ |

## Résultats

| | Énoncé | Nature | Résultat |
|---|---|---|---|
| C1 à C10, C12, C14 | inchangés (voir le compte rendu de la version 1) | exact, sauf C3 en partie (flottant) | OK, mêmes valeurs |
| C11 | propositions 30, 31 | exact | OK |
| C13 | théorèmes 26 à 29 | **flottant** | OK. Table pour θ ≈ 0,0539 : ε_T = 1,302·10⁻³ (log₂ n = 12), 1,254·10⁻³ (16), 7,81·10⁻⁴ (64), 1,47·10⁻⁴ (2^10), 6,15·10⁻⁶ (2^16), 3,88·10⁻¹⁰ (2^32), 3,68·10⁻¹⁹ (2^64). Le majorant 4λ²/√ℓ ne vaut qu’à partir de ℓ = 2^16 (théorème 29) ; avant, il est affiché sans valeur probante. Les colonnes Arora (C_e = 1) et Chang (β = 1/256) emploient des valeurs d’essai, sans valeur probante ; la colonne Chang est conditionnelle |
| C15 | lemme 13, distances non entières | exact pour (ii) ; (iii) comparé en flottant | OK : 1 185 cas, rapport minimal à N^{−8ρ/Δ} égal à 2,34 pour ρ > 0, diamètre ≤ 2β < Δ |

Bilan : 39 vérifications, 0 échec.

## Calculé et extrapolé

Inchangé par rapport à la version 1 : les contrôles portent sur de petits cas finis ; les planchers et le majorant ne sont qu’évalués (C13), pas simulés à leur taille ; les énoncés cités (Arora 2008, Chang 2024, Brito 2022) et la proposition 32 ne sont pas contrôlés. Le test T1 du contradicteur (`laboratoire/07_EXPERIMENTS/CYC-0093/contradicteur/`, non exécuté ici ; résultat repris de la critique) va dans le même sens que C15, avec d’autres métriques.
