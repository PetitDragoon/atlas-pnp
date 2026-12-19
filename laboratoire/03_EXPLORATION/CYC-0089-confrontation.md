# CYC-0089 · Confrontation des trois explorations

Auteur : direction, 7 décembre 2026. Les trois rapports ont été ouverts ensemble à la phase 5 : [A](CYC-0089-A.md) (énoncé et littérature), [B](CYC-0089-B.md) (énoncé et carte), [C](CYC-0089-C.md) (énoncé seul, scellé jusqu’ici). Notations de l’[énoncé](../01_PROBLEM/cycle-0089/spec.md) ; N = r^Q, D = N², x = R²/Q, ℓ = log₂ n, λ = log₂ ℓ.

## Questions et réponses

**Les trois explorations s’accordent-elles ?** Oui sur le fond. Les trois minorent le rang par un ensemble d’étiquettes ordonné, construit avec une statistique lipschitzienne des horaires, et les trois concluent que E*(n) est d’ordre n·(log log n)²/√log n. Aucune contradiction n’est relevée ; les constantes diffèrent.

**Qu’apporte chacune que les autres n’ont pas ?** A donne la chaîne la plus explicite pour la question 2 et un contre-exemple à r = 3 pour la question 3. B montre par des partitions en cliques que la matrice du manuscrit n’est pas optimale, certifie deux valeurs exactes et donne une borne partielle pour les étiquettes K × K. C, parti de l’énoncé seul, donne la valeur exacte à R = 1, une formule exacte pour des K en grappes et la limite de la famille V₀ f(W₀).

**Quelle piste est retenue pour la démonstration ?** La borne inférieure par potentiel et le plancher du schéma, avec les valeurs exactes et les bornes supérieures affinées. La question 3 est rendue comme résultat partiel, avec l’obligation ouverte nommée.

## Prémisses communes

1. **Réduction.** c(r, Q, R) est le minrang du graphe orienté G_R sur B′ = { u : dist(a_u, d_u) ≥ R }, avec un arc u → w quand dist(d_u, a_w) ≤ R − 1. Les étiquettes à diagonale libre ne coûtent rien. A (D0), B (L1) et le dépôt `litterature` le démontrent de la même façon ; C l’emploie sans le nommer.
2. **Bloc triangulaire.** Un ensemble ordonné d’étiquettes de B′ sans arc vers l’arrière donne une sous-matrice triangulaire à diagonale 1 pour toute M admissible. A (lemme A), B (L2′), C (lemme 1).
3. **Potentiel.** Pour φ entière et 1-lipschitzienne en distance de Hamming, l’ensemble { φ(d) − φ(a) ≥ R }, trié par φ(a), convient. Avec φ = nombre de lettres dans une moitié fixée de l’alphabet :

   **c(r, Q, R) ≥ D·P[X − X′ ≥ R]**, X et X′ indépendantes de loi Bin(Q, ⌊r/2⌋/r).

   A (T1), B (B1), C (théorème A) : même énoncé, trouvé trois fois. C l’écrit avec φ(a) − φ(d), ce qui revient au même par symétrie.
4. **Valeur exacte à R = 1.** c(r, Q, 1) = N(N − 1)/2 = (D − √D)/2 sur tout corps : tournoi transitif d’un côté, M = V₀ de l’autre. A (T2), B (B0), C (proposition B).
5. **Plancher.** Les trois emploient les mêmes inégalités du modèle : h ≥ M/D ≥ n/D ; log₂(2D + 1) > 2Q·log₂ r ; r^{4Q} ≤ n/4 ; C_q ≥ 2^q·C(n, q) ; r ≥ 2/ε. Les trois obtiennent E*(n) = Θ(n·λ²/√ℓ).
6. **Question 3.** Les trois constatent que la borne par potentiel se transporte à K × K pour une φ lipschitzienne sur K, que l’équilibre est vide pour r = 2 (une boule donne c_X = 0), et que le cas r ≥ 3 avec R au-delà de √Q reste ouvert.

Les trois explorations viennent de la même famille de modèles. La prémisse 3 a été trouvée trois fois, mais B avait dans la carte le bloc triangulaire (L2′) et A avait dans la littérature la borne du sous-graphe acyclique. Seul C l’a trouvée sans indice.

## Mécanismes distincts

| | Mécanisme | Ce qu’il donne | Auteur |
|---|---|---|---|
| M1 | Bloc triangulaire par potentiel lipschitzien | La borne inférieure sur tout B, pour toute M admissible | A, B, C |
| M2 | Plafond de l’argument par ensembles indépendants (McDiarmid) | \|A\|·\|Δ\| ≤ D·e^{−x} : les ensembles A × Δ ne peuvent pas dépasser l’exposant 1 | A (D1), B (L5), littérature |
| M3 | Partitions en cliques par translatés de codes linéaires (r = 2) | Des matrices admissibles meilleures que V₀ f(W₀) : c(2, 3, 2) = 8 et c(2, 4, 3) = 10, certifiés | B (B5) |
| M4 | Version multilinéaire V₀·g(Π₁, …, Π_Q) | Rang 58 contre 67 à (2, 4, 2) | B |
| M5 | Structure de l’ensemble d’accord de f | f non constante coïncide avec (−1)^j sur au plus 2R − 2 entiers ; f ≡ 1 donne c ≤ (D − √D)/2 pour tout R | B (L6), C (proposition D) |
| M6 | Bloc triangulaire par blocs (L2″) | rang ≥ somme des minrangs de blocs ordonnés | B |
| M7 | Grappes | Pour K formé de grappes de diamètre < R, mutuellement à distance ≥ R : c_X = \|K\|²(1 − Σw_i²)/2 | C |
| M8 | Variance sous équilibre, puis Paley–Zygmund | Pour r ≥ 3, K équilibré, R ≤ ½√(Q(1 − 2/r)) : c_X ≥ (1 − 2/r)\|K\|²/(16Q) | B (P4) |

Deux familles d’arguments, pas plus : la borne inférieure par bloc triangulaire (M1, M6, M7, M8) et les constructions (M3, M4, M5). La borne inférieure n’a qu’un mécanisme. C’est un signal à garder : aucun des trois n’a d’outil qui dépasse le plus grand ensemble acyclique, et le cas (3, 2, 2), entre 8 et 9, pourrait le demander.

## Écarts à régler par le rédacteur

| Point | A | B | C | Consigne |
|---|---|---|---|---|
| Forme explicite de la borne inférieure, r pair | D·e^{−x/(1−(R/Q)²)}/(2√Q) | D·e^{−R²/(Q−R+1)}/(2√Q) | (3/56)·D·e^{−52,7x} | En retenir une, démontrée ligne à ligne ; la forme de B est la plus simple |
| r impair | forme à deux termes, exposant 1,8(R+2)²/Q | marche conditionnée, médiane binomiale de mémoire | couvert par Paley–Zygmund, constantes grossières | Une forme valable pour tout r, sans lemme cité de mémoire ; celle de C est entièrement élémentaire |
| Petit R | c ≥ (D/2)(1 − (2R−1)√π/(4√(sQ))) | δ = 3·10⁻⁴ pour R ≤ √Q | (3/56)·e^{−52,7} | Retenir la forme de A, qui donne c/D → ½ |
| Borne supérieure | 2D·e^{−R²/(2Q)} sans condition | 2D·e^{−(R−1)²/(2Q)} | acquis seulement | Vérifier laquelle est juste ; dire que 1/8 du manuscrit se remplace par 1/2 |
| Constante du plancher | 0,433·λ²/√ℓ, pour n ≥ 2⁸, chaîne (F0) à (F6) | (5/4 − o(1))·λ²/√ℓ, assemblage asymptotique | (ln ln n)²/(40√ln n) pour n ≥ n₀ non calculé | Un énoncé avec seuil explicite ; la chaîne de A est la plus complète. Ne pas annoncer 5/4 sans preuve pour r impair |
| Petits cas | (2,3,2) ∈ [8, 10] | (2,3,2) = 8, (2,4,3) = 10, certifiés | (2,3,2) ∈ [8, 10] | Reprendre les certificats de B et les rejouer dans l’expérience |

Aucun de ces écarts n’est une contradiction : ce sont des bornes de qualités différentes.

## Idée de C

Reprise de la [seconde recherche](../02_LITERATURE/CYC-0089-recherche-c.md). L’idée de C est le bloc triangulaire fabriqué par une statistique lipschitzienne. Verdict : retrouvée par la bibliographie pour le principe (borne du sous-graphe acyclique de Bar-Yossef 2011, citée par le dépôt `litterature`) ; la fabrication par potentiel n’est ni dans le carnet ni dans les sources lues. Test : la borne doit valoir pour toute matrice admissible, dépasser la borne par ensembles indépendants sur un cas calculé, et suffire à fixer l’ordre de E*(n). Les trois conditions sont remplies dans les rapports : à R = 1, N(N − 1)/2 contre N²/4.

Ce que C apporte seul : la valeur exacte à R = 1 par un argument de deux lignes, une preuve de queue entièrement élémentaire (second et quatrième moments), la formule des grappes pour la question 3, et le constat que le bon choix dans la famille f(W₀) est parfois une classe de parité et non un intervalle.

## Piste retenue pour la démonstration

Le rédacteur démontre, dans cet ordre :

1. **Réduction** au minrang de G_R sur B′, sur tout corps.
2. **Borne inférieure** c ≥ D·P[X − X′ ≥ R], pour tout r, tout Q, tout R, toute M admissible. Trois formes explicites : petit R (c/D → ½) ; r pair (exposant R²/(Q − R + 1), facteur 1/(2√Q)) ; tout r (une forme élémentaire).
3. **Valeurs exactes** : c(r, Q, 1) = (D − √D)/2 ; c(2, Q, Q) = 1 ; c(2, 3, 2) = 8 et c(2, 4, 3) = 10 par certificats.
4. **Bornes supérieures** : c ≤ min{ (D − √D)/2, 2D·e^{−R²/(2Q)} ou sa variante en (R − 1)² }, et la non-optimalité de la famille V₀ f(W₀).
5. **Encadrement** : ln(D/c) = Θ(R²/Q) dès que R ≥ √Q ; constante de l’exposant entre r²/(2(r² − 1)) et 1 pour r pair ; plafond e^{−x} des ensembles indépendants.
6. **Plancher** : E*(n) ≥ c₁·n·λ²/√ℓ pour n ≥ n₀ explicite, pour toute matrice admissible ; avec la référence de l’énoncé, E*(n) = Θ(n·λ²/√ℓ).
7. **Étiquettes partielles** : transport de la borne pour φ lipschitzienne sur K ; valeur exacte pour un code de distance ≥ R et pour des grappes ; contre-exemples (r = 2, boule ; r = 3, tranche, R > 2Q/3 ; r = 4, code pair) ; borne partielle M8 si elle résiste à la relecture ; obligation ouverte.

L’expérience rejoue les identités finies des trois rapports dans un seul programme, avec les certificats de B.

## Décision de recherche

**Piste 1 · Borne inférieure par potentiel et plancher du schéma (M1, idée de C comprise).**

- *Si cette piste réussit, quelle décision de recherche changerons-nous ?* La route « Accélérer 3-SAT » cessera de chercher un gain d’ordre dans la voie par interpolation en changeant la matrice M₀ ou le polynôme f, tant que toutes les étiquettes de B sont peuplées. La ligne du tableau du carnet dira que le (log log n)²/√log n est l’ordre exact de ce schéma. La suite de la route se limitera aux étiquettes partielles ou aux schémas hors modèle.
- *Quel résultat nous ferait prendre une autre direction ?* Un audit qui infirme h ≥ M/D ou la lecture du coût (2D + 1)^L : le plancher serait alors sans objet, et il faudrait relire les sections 3 et 4 du manuscrit avant tout autre cycle. Ou une matrice admissible dont le rang passe sous la taille d’un ensemble du potentiel sur un petit cas : la borne serait fausse.

**Piste 2 · Meilleures matrices que celle du manuscrit (M3, M4, M5).**

- *Si elle réussit ?* Elle ne peut gagner qu’une constante dans l’exposant de c, donc un facteur constant dans E : l’ordre du plancher ne dépend pas de cette constante. On ne lui consacrera pas de cycle. Elle est gardée comme fait : la famille du manuscrit n’est pas optimale.
- *Quel résultat nous ferait changer ?* Aucun dans ce modèle : la piste 1 borne ce qu’elle peut donner. La première question qui la jugerait est : l’écart entre le plus grand ensemble acyclique et l’ensemble du potentiel croît-il avec Q ?

**Piste 3 · Étiquettes partielles (M7, M8, question 3).**

- *Si elle réussit*, c’est-à-dire si une borne du type c_X ≥ |X|·e^{−κx} vaut pour tout K équilibré, r ≥ 3 : la contrainte Q ≤ c′·log n ne pourrait plus être levée par un choix d’horaires, et la route chercherait hors des schémas à horaires.
- *Quel résultat nous ferait prendre une autre direction ?* Un K équilibré, r ≥ 3, avec c_X ≤ |X|·e^{−ω(x)} pour R de l’ordre de √Q : il ouvrirait un cycle sur un exposant meilleur que n/√log n. La première question qui permet d’en juger : existe-t-il une fonction lipschitzienne sur K dont les écarts ne sont pas concentrés sous R ? C’est l’obligation ouverte que le cycle doit nommer.

Ces réponses ne classent aucune piste par sa proximité avec P contre NP.

## Ce que le carnet savait déjà

Voir la [carte](../01_PROBLEM/cycle-0089/carte.md) et le dépôt [`litterature`](../02_LITERATURE/CYC-0089-litterature.md), qui donnent les requêtes et leurs rendus. La seconde recherche ajoute sept requêtes par les mots et trois par le sens avec le vocabulaire de C ; elles ne rendent rien qui construise un bloc triangulaire par un ordre sur des étiquettes.
