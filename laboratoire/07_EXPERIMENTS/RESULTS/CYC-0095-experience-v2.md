# CYC-0095 · Expérience du rédacteur, version 2

Rédacteur du cycle (agent Claude Opus), 10 décembre 2026. Programme : `laboratoire/07_EXPERIMENTS/CYC-0095/experience_v2.py` (copie corrigée de `experience.py`, un seul fichier, bibliothèque standard). Sortie : `laboratoire/07_EXPERIMENTS/CYC-0095/sortie_experience_v2.txt`. Démonstration servie : [CYC-0095 v2](../../05_PROOFS/DRAFTS/CYC-0095-v2.md) ; réponse à la critique : [CYC-0095-reponse](../../05_PROOFS/CRITICISM/CYC-0095-reponse.md). Le compte rendu de la [version 1](CYC-0095-experience.md) reste valable pour C1 à C14, rejoués à l’identique.

## Questions et réponses

**Qu’est-ce qui change par rapport à la version 1 ?** Trois contrôles nouveaux répondent à la critique : C16 rejoue les étapes 3 à 8 du plancher en n^{2/3} sur de grandes conceptions concrètes ; C17 rejoue les lemmes 3 et 4 sur de vrais schémas dont les espaces de mesure ne sont pas engendrés par des vecteurs de base ; C18 minore le schéma par horaires pour toute matrice M₀ admissible. C15 vérifie les arrondis en entiers et ne donne plus de seuil que pour une famille infinie.

**Le résultat ?** Les dix-huit contrôles passent, en 17,5 s. C18 montre que, sur les douze instances de B, la valeur du schéma par horaires est la même pour toute M₀ admissible que pour les trois M₀ essayées.

**Qu’est-ce qui reste faible ?** Dans C16, les minorations des étapes 7 et 8 sont vérifiées mais sont souvent négatives à ces tailles (cas 3 du théorème) : le contrôle vérifie les inégalités, il ne montre pas qu’elles mordent à n ≤ 450. Le cas 2 n’est atteint par aucune conception tirée.

## Commande et durée

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0095/experience_v2.py > laboratoire/07_EXPERIMENTS/CYC-0095/sortie_experience_v2.txt

depuis la racine du projet ; Python 3.14.8 ; durée mesurée **17,5 s**. Graines fixes ; fin par « SUCCÈS », code 0.

## Contrôles nouveaux ou modifiés

| Contrôle | Ce qu’il vérifie | Objection | Résultat | Nature |
|---|---|---|---|---|
| C15 (modifié) | En entiers : 2015³ < 8192·10⁶ ≤ 2016³ ; 2907³ < 24576·10⁶ < 2908³ ; 24576·10³ < 291³. Seuils numériques : la famille infinie λ₀ = 2√2 + 0,01 seule ; Fano et Petersen étiquetés « graphe isolé, aucune famille infinie » ; le plancher en n^{2/3} est évalué avec 24576^{1/3} | O1, O4 | arrondis justes ; croisement à n ≈ 1,15·10^{12} pour λ₀ = 2√2 + 0,01 | entiers pour les arrondis ; flottants pour les seuils |
| C16 | 30 conceptions concrètes sur des formules (3, 3)-régulières aléatoires (n = 150, 240, 300, 450 ; groupes de taille 2 à 5 ; affectation au hasard, gloutonne ou « équilibrée » ; dimensions 0 à 3), θ effectif défini par Φ_t = 3θn − 3S̄ (le lemme C y est donc une égalité) ; π et λ choisis comme à l’étape 8. Lois marginales exactes de X_h − Y_h par convolution en fractions : Σ_h E Z_h = −ρ_t ; D_t ≥ ¼ΣMAD_h − ρ_t/2 ; σ_h² ≥ (1 − π)E X_h ; groupes légers : masse ≥ π(θn/2 − S̄) et σ_h² ≤ 3πS̄/θ ; minoration de l’étape 7 ; 3D/π ≥ A/max(1, √λ) − B/λ | O9 | aucun échec ; 18 conceptions retenues (S̄ ≤ θn/4, θ ≤ 1) : 3 au cas 1, 0 au cas 2, 15 au cas 3 | exact (affichage en flottants) |
| C17 | 12 vrais schémas (K4 avec Q = 3 ou 4, R = 2 ; Fano avec Q = 3, R = 2 ; points 1, 2, 3, −1, −2 et demis), espaces 𝓡_{t,h} aléatoires de dimension 1 ou 2, formes résolues par le lemme 27 plus une combinaison aléatoire du noyau, (3) vérifiée en fractions ; 34 espaces non coordonnés. Sur 35 316 familles de variables distinctes, en tous les points : lemme 3 ; Σ_t (k − rang) ≤ kR ; sur 204 familles, déterminant calculé, ord_t det ≥ k − rang, det(0) = 1, degré ≤ kR ; étape 1 en espérance exacte (π = ½) : Σ_t E ch ≤ Σ_t E(k − rang) ≤ πnR | O9 | aucun échec ; lemme 4 atteint avec égalité pour 12 familles | exact |
| C18 | Minorant de max_t ρ^min_t du schéma par horaires pour toute M₀ admissible (proposition 30 de la v2 : ensembles sans cycle d’occurrences éloignées étrangères, énumérés exactement), comparé au meilleur des trois M₀ essayées et à l’optimum du modèle | O5 | minorant = valeur des trois M₀ sur les 12 instances (4, 2, 3, 0, 4, 5, 4, 4, 1, 7, 6, 3) ; écart strict avec le modèle pour toute M₀ sur I1, I2, I3, I5, I6, I7, I8, I10, I11, I12 | exact |

Les contrôles C1 à C14 sont inchangés et rendent les mêmes résultats qu’en version 1 (mêmes graines) ; voir le [compte rendu v1](CYC-0095-experience.md).

## Ce qui est calculé, ce qui est extrapolé

Tout est calculé. Rien n’est extrapolé : les seuils de C15 sont des évaluations de formules démontrées, et seule λ₀ = 2√2 + 0,01 y décrit une famille infinie. C16 emploie un θ effectif propre à chaque conception, pas le θ spectral de la formule : il contrôle l’enchaînement des étapes 3 à 8 sous l’hypothèse Φ_t ≥ 3θn − 3S̄, pas le lemme C (contrôlé par C7 sur K4, Fano et Petersen). C18 porte sur max_t ρ^min ; les colonnes ρ^C et Σ ρ^min du tableau de la démonstration restent celles des trois M₀ essayées.

## Ce qui vient d’ailleurs

Les tests T1, T3, T5 du contradicteur ont inspiré C17, C16 et la phrase de la proposition 10 sur les points ajoutés ; leur code n’a pas été exécuté ni recopié. Aucun code tiers n’a été exécuté.
