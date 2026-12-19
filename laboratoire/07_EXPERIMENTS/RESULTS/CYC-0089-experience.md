# CYC-0089 · Expérience du rédacteur

Rédacteur (agent Claude Opus), 7 décembre 2026. Programme unique : `laboratoire/07_EXPERIMENTS/CYC-0089/experience.py` ; sortie complète : `laboratoire/07_EXPERIMENTS/CYC-0089/sortie_experience.txt`. Il accompagne la [démonstration](../../05_PROOFS/DRAFTS/CYC-0089.md), dont les théorèmes renvoient aux contrôles C1 à C11.

## Questions et réponses

**Que contrôle l’expérience ?** Toutes les identités finies et toutes les inégalités numériques dont dépendent les preuves, ainsi que les certificats c(2, 3, 2) = 8 et c(2, 4, 3) = 10. Chaque contrôle est une assertion ; la dernière ligne n’est imprimée que si toutes passent.

**Qu’est-ce qui n’est pas une preuve ?** Les deux tableaux C9 et C10 : ils mesurent l’écart entre les bornes. Dans C10, le minimum de la colonne `bas_grille` porte sur une grille, il ne certifie pas E*(n).

## Exécution

- Commande, depuis la racine du projet : `python3 -I laboratoire/07_EXPERIMENTS/CYC-0089/experience.py`
- Python 3.14.8, bibliothèque standard seulement (`fractions`, `itertools`, `math`, `random`, `sys`, `time`). Graine fixe (`random.seed(20261207)`) : la sortie est reproductible.
- Durée mesurée : 53,6 s (temps réel), 36,6 s de calcul, sur la machine du carnet. Exécutions antérieures du même programme : 24 à 82 s selon la charge.
- Résultat : « tous les contrôles passent ».
- Rangs : élimination de Gauss exacte sur ℚ (`Fraction`), lignes creuses.
- Code repris des explorateurs : la recherche exhaustive du plus grand ensemble acyclique et la partition minimale en cliques viennent de l’explorateur B (recopiées et adaptées) ; la construction de W₀ et V₀ s’inspire de l’annexe de C.

## Contrôles

| Contrôle | Ce qui est vérifié | Nature | Sert à |
|---|---|---|---|
| C1 | Multiplicités de W₀ (dimension de ker(W₀ − jI) par rang exact), involution et commutation des Π_s, V₀ = Π₁⋯Π_Q, et V₀ = p(W₀) pour p interpolant (−1)^j sur {0, …, Q}, pour (r, Q) = (2,1), (2,2), (3,1), (2,3), (3,2) | exact | proposition 10 (i) |
| C2 | Pour huit triplets et 53 polynômes f (constantes ±1, toutes les fenêtres, tirages au hasard) : admissibilité de V₀ f(W₀) coefficient par coefficient, rang exact de I − V₀ f(W₀) égal à la formule spectrale ; meilleur rang de la famille par énumération exhaustive des ensembles d’accord : 10 pour (2,3,2), 13 pour (2,4,3), 9 pour (3,2,2), 67 pour (2,4,2) ; rang 10 vérifié sur la matrice 64 × 64 | exact | proposition 10, non-optimalité |
| C3 | \|B′\| = N·Σ_{k≥R} C(Q,k)(r−1)^k ; diagonale libre exactement hors de B′ ; trois M′ admissibles aléatoires sur B′ prolongées par M[u,u] = 1 : même rang, sur cinq triplets | exact | théorème 1 |
| C4 | S_H ⊂ B′, H(a) strictement croissant le long des arcs, \|S_H\| = D·ρ (entier exact) sur 28 triplets ; rang plein de la sous-matrice de I − M sur S_H pour M admissible aléatoire, cinq triplets | exact | théorème 3 |
| C5 | R = 1 : ensemble acyclique de taille N(N−1)/2 et rang(I − V₀) = N(N−1)/2, huit couples (r, Q) jusqu’à D = 256 | exact | théorème 7 |
| C6 | Certificats. (2,3,2) et (2,4,3) : partition de B′ en cliques par la proposition 8 (i) (code entier et code de poids pair), admissibilité, rang exact 8 et 10 ; ensembles ordonnés de taille 8 et 10, dans B′, zéros forcés au-dessus de la diagonale vérifiés couple par couple ; recherche exhaustive : plus grand ensemble acyclique = 8 et 10. (3,2,2) : acyclique 8 (maximal, exhaustif), partition minimale en 9 cliques (exhaustive), rang 9. c(2,Q,Q) = 1 pour Q ≤ 6 | exact ; recherches exhaustives terminées (drapeau `exact`) | théorème 9, proposition 8 |
| C7 (i) | C(2Q,Q)²·4Q ≥ 16^Q, Q ≤ 3000 | exact, entiers | théorème 4 (b) |
| C7 (ii) | ln(1−y) ≥ −y/(1−y) et 1 − cos t ≥ 2t²/π² sur 10⁴ points | flottants | théorèmes 4, 5 |
| C7 (iii) | ln(C(2Q,Q+R)/C(2Q,Q)) ≥ −R²/(Q−R+1) et ρ ≥ e^{−R²/(Q−R+1)}/(2√Q), r = 2, 45 150 couples, Q ≤ 300 | entiers exacts, logarithme flottant (tolérance 10⁻⁹) | théorème 4 (b) |
| C7 (iv) | forme petit R, r = 2…9, Q ≤ 80, 2 158 triplets | ρ exact, comparaison flottante | théorème 4 (a) |
| C7 (v) | théorème 6 (a) avec m = 1 et m = ⌈√Q⌉, 77 816 cas, r ∈ {2,…,9,16,17,100,101}, Q ≤ 90 | ρ exact, comparaison flottante | théorème 6 |
| C7 (v bis) | δ = e^{−64/9}/2 et ½e^{−8x} (r pair), e^{−16,3}/16 et e^{−67,5x}/16 (tout r), r ≤ 9, 16 ≤ Q ≤ 300, 84 596 cas | idem | théorèmes 4 (c), 6 (c), (d) |
| C7 (vi) | mode en ⌊(Q+1)p_H⌋ et (4·b(k₀))²·Q ≥ 1 en entiers, 3 000 couples | exact | lemme 5 (i) |
| C7 (vii) | fenêtre exacte ≤ forme de Chernoff à deux termes ≤ 2e^{−R²/(2Q)} ; D·ρ ≤ min(fenêtre, \|B′\|/2, (D − √D)/2), 58 080 cas, r ≤ 9, Q ≤ 120 | fenêtre exacte, bornes flottantes | théorème 11 |
| C7 (viii) | C(n,q)·q^q ≥ n^q (n ≤ 60) et Σ 2^s C(n,s) = 3^n | exact | (P3) |
| C7 (ix) | max \|A\|·\|Δ\| par énumération de toutes les parties A, pour (2,3,·), (2,4,·), (3,2,·) : sous D·e^{−R²/Q} | exact (masques) | proposition 13 |
| C8 | Chaque constante de la chaîne du plancher : p_H ≥ 0,495 et s ≥ 0,249975 pour 100 ≤ r < 5000, α₁ < 0,013479, coefficient ≤ 1,007, (R+2)² ≤ 1,1R² + 44 (R ≤ 10⁵), 1,007·44/Q ≤ 0,29562, ln(log₂100/8) ≥ −0,18575, 8/(1,1077 ln 2) ≥ 10,419, 3√10,419 ≥ 9,6835, (9,6835 − 0,0038)/ln 2 ≥ 13,95, 2^ℓ ≥ 67,3√ℓ (16 ≤ ℓ < 400) ; h(λ) > 0 sur [24, 1024] au pas 0,01 et h′ > 0 après 9,42 ; λ²/(4·2^{λ/2}) ≤ 1/50 pour λ ≥ 27. Cohérence : 14 064 choix admissibles tirés au hasard, minorant ponctuel ≥ min(1/50, ε₀(ℓ)) | flottants avec marge ; les inégalités sur une plage infinie sont démontrées dans le texte, la grille ne fait que les rejouer | théorème 14 |
| C9 | Tableau de ln(D/c)/x pour r ∈ {2,3,4,8}, Q ∈ {16, 64, 256}, R ∈ {1, √Q/2, √Q, 2√Q, 3√Q, Q/4} | entiers exacts (D·ρ, fenêtre, \|B′\|), logarithme flottant | théorème 12 |
| C10 | Tableau de E*(n)/n pour ℓ = 2^10 … 2^40 | flottants | corollaire 15, commentaire |
| C11 | Question 3 : code ternaire (c_X = 36) ; grappes r = 4, Q = 5, R = 3 (équilibre vérifié, c_X = 36 = \|X\|/4) ; boules r = 2, tranches r = 3, code pair r = 4 (équilibre, diamètre, X ∩ B′ = ∅) ; tranche de poids 2, r = 4 (clique, rang 1, 1/36 < 9/256) ; produit {0,1}³ dans [3]³ (plus grand acyclique 8) ; théorème 19 sur une multitranche de [3]^12 (34 650 mots) et deux K aléatoires équilibrés | exact ; le ξ du théorème 19 est tiré au hasard (30 essais) et son compte est exact | théorèmes 16, 17, proposition 18, théorème 19 |

## Tableau C9 (extrait)

Colonnes : x = R²/Q ; ln(D/bas)/x avec bas = D·ρ (exact) ; ln(D/haut)/x avec haut = min(fenêtre exacte, |B′|/2, (D − √D)/2). Ce sont des bornes démontrées point par point ; l’encadrement de c est rigoureux en chaque point.

| r | Q | R | x | ln(D/bas)/x | ln(D/haut)/x |
|---|---|---|---|---|---|
| 2 | 256 | 8 | 0,25 | 5,49 | 2,77 |
| 2 | 256 | 16 | 1 | 2,46 | 1,39 |
| 2 | 256 | 32 | 4 | 1,48 | 0,97 |
| 2 | 256 | 64 | 16 | 1,16 | 0,79 |
| 3 | 256 | 64 | 16 | 1,29 | 0,68 |
| 8 | 256 | 64 | 16 | 1,16 | 0,62 |

Lecture : les rapports se rapprochent lentement des constantes asymptotiques du théorème 12 (iv) : 1 et 2/3 pour r = 2 ; 9/8 et 9/16 pour r = 3 ; 1 et 32/63 ≈ 0,51 pour r = 8. C’est une observation sur une grille finie ; la convergence elle-même est démontrée (théorème 12 iv), pas sa vitesse.

## Tableau C10

| ℓ = log₂ n | ψ = λ²/√ℓ | ε₀ (plancher démontré, min avec 1/50) | bas_grille | haut | ε₀/ψ | bas/ψ | haut/ψ |
|---|---|---|---|---|---|---|---|
| 2^10 | 3,125 | 0,020 | 1,058 | 1,606 | 0,006 | 0,34 | 0,51 |
| 2^12 | 2,250 | 0,020 | 1,004 | 1,585 | 0,009 | 0,45 | 0,70 |
| 2^16 | 1,000 | 0,020 | 0,609 | 1,316 | 0,020 | 0,61 | 1,32 |
| 2^20 | 0,391 | 0,020 | 0,273 | 0,603 | 0,051 | 0,70 | 1,54 |
| 2^24 | 0,141 | 0,020 | 0,116 | 0,241 | 0,142 | 0,83 | 1,71 |
| 2^30 | 0,0275 | 0,00929 | 0,0248 | 0,0522 | 0,34 | 0,90 | 1,90 |
| 2^40 | 0,0015 | 0,00070 | 0,00187 | 0,00345 | 0,46 | 1,23 | 2,26 |

Statut de chaque colonne :
- **ε₀** : le plancher du théorème 14, rigoureux pour tout n ≥ 2^16 et toute matrice admissible. Il est faible aux tailles accessibles (plafonné par 1/50 jusqu’à ℓ ≈ 2^27) ; asymptotiquement ε₀/ψ → 1,67.
- **bas_grille** : minimum, sur une grille de (r, Q, R) (r de 2 à 64 puis 40 valeurs géométriques jusqu’à 10⁶, 60 valeurs de Q, 40 de R), d’un minorant de E/n rigoureux point par point (T₁/n ≥ g(3R/Q), terme 1/n négligé, inférieur à 10⁻³⁰⁰ ; T₂/n ≥ 2rQ log₂ r·ρ avec ρ minoré par le théorème 6 ou 4 (b) ; T₃/n = 2/r). **Ce n’est pas un minimum certifié** : un point hors de la grille pourrait faire moins.
- **haut** : minimum sur la même grille d’un majorant du coût de la construction (fenêtre bornée par la forme de Chernoff du théorème 11 ; h ≤ 2M/D ≤ 6n/D ; 12D² ≤ n, donc valable pour tout M ∈ [n, 3n] ; T₁/n ≤ min(log₂ 3, y + H(y)) pour y = 3R/Q ≤ 1/3, terme log₂(q+1)/n négligé). Chaque point est un choix admissible, donc **chaque valeur est un majorant de E*(n)/n** dans le modèle (au facteur polynomial et au terme négligé près).

Ce qui est extrapolé : rien dans les assertions. L’ordre Θ(nψ) est démontré pour la minoration et repose sur le manuscrit pour la majoration ; le tableau ne fait que montrer qu’aux tailles calculées le rapport haut/bas_grille reste entre 1,5 et 2,2.

## Limites

- Les comparaisons d’inégalités transcendantes (exponentielles, logarithmes) sont faites en virgule flottante avec une tolérance de 10⁻⁹ ou 10⁻¹² ; les grandeurs combinatoires qu’elles comparent sont, elles, des entiers exacts.
- La version multilinéaire de l’explorateur B (rang 58 à (2, 4, 2)) et sa recherche numérique sur (3, 2, 2) ne sont pas rejouées ; elles ne servent à aucune preuve.
- C10 n’est pas exhaustif ; C11 (théorème 19) vérifie l’existence d’un ξ sur trois instances, pas l’énoncé général, qui est démontré dans le texte.
