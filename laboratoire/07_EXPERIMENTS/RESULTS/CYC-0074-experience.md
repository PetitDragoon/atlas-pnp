# CYC-0074 · Expérience : la réduction à deux faces, exécutée

Script : `laboratoire/07_EXPERIMENTS/CYC-0074/deux_faces.py`. Sortie complète : `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0074-deux-faces.txt`. Exécuté par la direction le 29 novembre 2026, Python 3 sans dépendance, entiers exacts, environ 40 secondes. Le script a été écrit avant de lire la démonstration, puis complété par deux témoins tirés d’elle.

## Ce qui est exécuté

| Contrôle | Résultat |
|---|---|
| Compteur rapide (puissances de la matrice de transfert) contre énumération, 300 instances aléatoires, n de 5 à 14 | 0 écart |
| Cercle sans clause, n = 5, 6, 7, 9, 10 | 10, 20, 28, 78, 122, comme attendu |
| Critère de (B) (n pair, une parité par clause, pas de croisement par parité) contre un plongement explicite du graphe d’incidence complet, fenêtres comprises, validé par V − E + F = 2 | 300 accords sur 300, dont 51 instances planaires |
| Croisement de la démonstration, section 1 (14 variables, 36 clauses) | pour chaque entrée (x, y), une seule extension, avec x′ = x et y′ = y |
| Témoin négatif : K₂,₃ avec ses six arêtes du même côté | rejeté par les deux tests |

## Extrapolation à l’écart formel zéro

Variante de la démonstration : sites H₀, H_a, H_b, H₁, pas de 6k entre copies, un pas entre sites, annulateur (X − 1)·Π(X² − T_e X + 1), 2s + 1 appels. Chaque cercle interrogé passe le critère de (B) à tous les pas, et le plongement vérifié par Euler au plus petit pas.

| Source | s | Appels | Plus grand cercle | Z(0) extrapolé | Modèles |
|---|---|---|---|---|---|
| Une variable sans clause | 4 | 9 | 220 | 2 | 2 |
| x∨x∨x dedans | 6 | 13 | 472 | 1 | 1 |
| x∨x∨x dedans, ¬x∨¬x∨¬x dehors | 8 | 17 | 820 | 0 | 0 |
| x₁∨x₂∨x₂ dedans, ¬x₁∨¬x₂∨¬x₂ dehors | 10 | 21 | 1 268 | 2 | 2 |
| x₁∨x₂∨x₃ dedans, ¬x₁∨x₂∨¬x₃ dehors | 12 | 25 | 1 812 | 6 | 6 |
| Indépendants du chemin à 3 sommets | 14 | 29 | 2 448 | 5 | 5 |
| Indépendants du cycle à 4 sommets | 22 | 45 | 5 956 | 7 | 7 |
| Égalité x₂ ≡ y dedans, x₁∨y∨x₃ dehors | 20 | 41 | 4 936 | 7 | 7 |
| Indépendants de K₂,₃, une arête dehors | 31 | 63 | 11 738 | 11 | 11 |
| Indépendants du cube, deux cordes de chaque côté | 56 | 113 | 38 000 | 35 | 35 |
| (x₁∨x₂∨x₃) ∧ (¬x₁∨¬x₂∨¬x₃) après le contour de la section 2 : six copies, égalités dedans, clauses dehors | 36 | 73 | 15 792 | 6 | 6 |

Seconde variante, indépendante de la première : sites a, b, u, v, pas de 2m, annulateur (X³ − 1)·Π(X⁶ − L₆ₑX³ + 1), 6s + 3 appels. Les huit premières sources redonnent les mêmes valeurs : 2, 1, 0, 2, 6, 5, 7, 7.

Le dernier témoin de la démonstration (K₃,₂ : trois variables ajoutées, six blocs, six modèles) est confirmé pour le compte et la promesse, avec l’ordre des six copies dérivé à la main du tour de l’arbre : (x₁,C₁), (x₂,C₁), (x₃,C₁), (x₃,C₂), (x₂,C₂), (x₁,C₂).

## Un défaut trouvé et corrigé pendant l’expérience

Deux clauses parallèles, comme les deux implications d’une égalité, doivent s’emboîter : leur ordre est inversé aux deux extrémités. Sans cette règle, le cercle construit viole (B) alors que l’extrapolation reste juste. La démonstration énonce la règle correcte (« ordre où les arcs rencontrent le demi-cercle ») ; son script la code par un départage explicite.

## Ce qui n’est pas exécuté

- Le script de la démonstration : il demande NetworkX, absent de la machine et non installé. Son calcul automatique du contour depuis un plongement n’est donc pas éprouvé ; le contour de K₃,₂ est ici dérivé à la main.
- Le dessin planaire du croisement et du câblage en colonnes de la section 1 : seule la relation logique du croisement est vérifiée, pas sa planéité.
- La borne 2^k de la section 6 pour k clauses sur la seconde page.
- Aucun test de planarité général : le plongement vérifié par Euler certifie la planarité quand il réussit ; son échec ne prouve pas la non-planarité.
- Onze sources, de 1 à 8 variables. C’est un contrôle, pas une preuve.
