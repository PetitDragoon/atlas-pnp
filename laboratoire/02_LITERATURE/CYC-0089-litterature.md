# CYC-0089 · Littérature

Statut — Dépôt `litterature` de la phase 2, bibliothécaire (agent Claude Opus), 7 décembre 2026. Notes de direction et explorations non lues. Aucun téléchargement, aucun code tiers, aucune donnée du projet dans les requêtes.
Marques : [lu] page ouverte ; [résumé seulement] notice ou extrait ; [de mémoire] non ouvert ; [inférence] déduction du bibliothécaire, publiée nulle part à sa connaissance.

## Questions et réponses

**Un théorème publié donne-t-il déjà l'encadrement de c(r, Q, R) ?** Non. Aucune source ne traite ce rang. Deux théorèmes généraux s'appliquent pourtant tels quels : le minrang est au moins le nombre d'indépendance du graphe des supports, et l'inégalité de McDiarmid borne le produit des mesures de deux ensembles éloignés. Ensemble, ils donnent log(D/c) entre environ R²/(2Q) et R²/Q + O(log(R²/Q)) [inférence].

**L'annexe C de Dias et Lima ou les sections 4 et 5 de Majdoddin contiennent-elles la cible ?** Non pour Dias et Lima : leur annexe C est le code de leurs expériences, qui ne calcule aucun rang de mesures [lu]. Pour Majdoddin, la partie lisible de la section 4 porte sur la contraction d'Anthropic et ne parle ni de mesures ni de rang de I − M. Les sous-sections 4.3 à 4.8 et la section 5 ne sont pas rendues par la version HTML [lu, partiel].

**Que dit la littérature de la question 3, les étiquettes K × K ?** Rien de direct. L'argument par indépendance survit pour tout K, mais il lui faut une inégalité de concentration pour la loi uniforme sur K. La littérature l'offre pour des K produits ou multislices, pas pour un K seulement équilibré.

## Ce que le carnet savait déjà

Par les mots (`memoire.py mots`) : « minrang codage index », « isopérimétrie Hamming », « rigidité matricielle Walsh Hadamard » et « queue binomiale » rendent d'abord la fiche de cadrage du 7 décembre, puis des fiches sans rapport (profil sous la boule, détecteur unilatéral, famille 028). « Smolensky parité degré » rend la résolution « parité hors de AC⁰[p] ». « rang identité moins support » rend quatorze familles par simple coïncidence de mots, dont la famille 166. `rg` dans `fiches/` : « minrang » et « codage d'index » n'apparaissent que dans la fiche de cadrage.

Par le sens (`mots_sens.py`, -k 10) :
1. « Quel est le plus petit rang d'une matrice identité moins M dont le support est imposé par un graphe ? » : fiche de cadrage, résolution cap set, familles 126, 261, 157, 178, fiche 16, etc.
2. « Deux ensembles de mots à grande distance de Hamming : quelle borne sur le produit de leurs mesures ? » : familles 166, 099, 073, fiche de cadrage (section T2), etc.
3. « Combien de mesures partagées faut-il entre groupes pour séparer une somme exponentielle ? » : famille 329, solde signé, résolution ETH, fiches 16 et 14, etc.
4. « Un polynôme de bas degré peut-il imiter une alternance de signes sur une loi binomiale ? » : famille 127, résolutions PCP, IP = PSPACE et parité, etc.

Lues en entier : la fiche de cadrage et les dossiers I et S de `route-3sat-2026-12-07/`. Parcourus : les dossiers Z et T. Lues sur leurs « Questions et réponses » : familles 166, 099 et 127, résolutions parité et cap set, fiche 14.

Le carnet savait :
- la lecture « mesures = minrang de G_R sans les étiquettes à diagonale libre » et la borne par A × D, avec sa limite e^{−R²/Q} (dossier I, Marton de mémoire ; sondage du lead) ;
- la borne d'absorption à une ligne de Dias et Lima ;
- l'argument de Smolensky (résolution parité) ;
- par la famille 166, qu'un polynôme de la distance de Hamming peut valoir 1 en 0 et s'annuler aux distances 1 à k ;
- par la famille 127, que multiplier par la parité complète ramène tout à deux indices binomiaux, ce qui est le rôle de V₀.

Il ne savait pas : le contenu de l'annexe C de Dias et Lima, celui des sections 4 et 5 de Majdoddin, une définition lue du minrang sur un corps quelconque, ni une inégalité lue pour le produit des mesures.

## Le théorème antérieur le plus général

**Énoncé retenu : la chaîne « indépendance ≤ minrang » sur un corps quelconque, avec la concentration des fonctions lipschitziennes d'une loi produit.**

1. **Minrang d'un graphe orienté.** Golovnev, Regev et Weinstein (Golovnev 2018, arXiv:1607.04842, version HTML ar5iv, définition 1) [lu] : pour un graphe orienté G = (V, A) sans boucle et un corps F, une matrice M ∈ F^{n×n} *représente* G si M_ii ≠ 0 pour tout i et M_ij = 0 dès que (i, j) ∉ A et i ≠ j ; minrk_F(G) est le plus petit rang d'une telle matrice. Sans la condition diagonale, le minimum serait 0. Le minrang est la longueur optimale d'un code d'index linéaire (Bar-Yossef 2011, cité là) [lu dans Golovnev 2018 ; l'article original est en PDF]. Majoration par la couverture en cliques du complémentaire (équation 8) [lu].
   La minoration par le nombre d'indépendance est lue sur la notice MathWorld du nombre de Haemers (MathWorld 2026) : α(G) ≤ H_F(G) ≤ couverture en cliques, pour tout corps F [lu]. La notice signale qu'un « not » manque dans l'article de Haemers (Haemers 1978). La preuve est d'une ligne : un ensemble indépendant donne une sous-matrice principale diagonale à coefficients non nuls. Un ensemble acyclique donne de même un bloc triangulaire (Bar-Yossef 2011, borne MAIS) [résumé seulement].
2. **Concentration (McDiarmid 1989).** Pour X₁, …, X_n indépendantes et f à différences bornées par c_i : P(f − Ef ≥ ε) ≤ exp(−2ε²/Σc_i²), et de même pour la queue inférieure [lu : notice Wikipédia « McDiarmid's inequality »].
3. **Conséquence isopérimétrique** [inférence, classique ; c'est la forme de Marton 1996, dont seule la notice a été vue]. Sur [r]^Q muni de la loi uniforme (une loi produit), prendre f(x) = dist(x, A), qui est 1-lipschitzienne. La queue inférieure en 0 donne Ef ≤ √((Q/2)·ln(1/μ(A))). La queue supérieure en R donne μ(D) ≤ exp(−2(R − Ef)²/Q) si dist(A, D) ≥ R. D'où

   dist(A, D) ≥ R ⇒ μ(A)·μ(D) ≤ exp(−R²/Q).

   La constante est atteinte, à un facteur polynomial en R²/Q près, par deux boules opposées pour r = 2. C'est le cas d'égalité du théorème de Harper (Harper 1966 : les boules minimisent le bord de sommets dans le cube) [résumé seulement : énoncé lu dans les extraits de recherche, article en PDF].

**Traduction dans le modèle du cycle** [inférence ; même réduction que le dossier I, revérifiée] :
- Graphe G_R sur B : arc u → w (w ≠ u) si |E(u, w)| ≤ R − 1. B′ = { u : |E(u, u)| ≥ R } = { u : dist(a_u, d_u) ≥ R }.
- **c(r, Q, R) = minrk_ℚ(G_R[B′]).**
  - ≤ : prendre M[u, u] = 1 et M[u, w] = 0 (w ≠ u) pour u ∉ B′, ce qui est admissible puisque |E(u, u)| ≤ R − 1. Ces lignes de I − M sont nulles. Dans les lignes de B′, mettre à 0 les colonnes hors de B′. Le reste est une matrice qui représente G_R[B′].
  - ≥ : la sous-matrice principale de I − M sur B′ a une diagonale égale à 1 et représente G_R[B′].
  - Réciproquement, une matrice qui représente G_R[B′] devient I − M admissible après division de chaque ligne par son coefficient diagonal. Sur un corps quelconque la réduction est identique, et rien ici ne dépend de la caractéristique.
- **Ensemble indépendant.** Si A, D ⊂ [r]^Q vérifient dist(A, D) ≥ R, alors A × D ⊂ B′, et A × D est indépendant dans G_R. En effet, pour u, w ∈ A × D, on a a_w ∈ A et d_u ∈ D, donc |E(u, w)| ≥ R. D'où

  c(r, Q, R) ≥ D · sup { μ(A)·μ(D) : dist(A, D) ≥ R }.

## Autres sources examinées et leurs limites

- **Dias et Lima**, « Limits and Constants of OpenAI's Claimed ETH Refutation », Fabio Dias (University of Surrey) et Yvens Lima (Universidade Federal do Ceará), arXiv:2611.00517v1, 31 octobre 2026 (Dias 2026) [lu : HTML entier, trois passes].
  - Annexes : A (3-CNF aléatoires), B (constantes), **C (« Code »)**. L'annexe C est un script Python en base64 (expériences E0 à E5 : constantes, identité d'interpolation, chemins, largeur d'arbre sur SATLIB, comptages exacts). **Aucune matrice de mesures, aucun rang, aucune borne en R et Q** [lu]. Le « R » du code est un nombre de vecteurs par littéral.
  - Section 9 : un groupe mesuré de dimension 1 n'absorbe deux occurrences étrangères (e, v), (e′, v′), v ≠ v′, en t que si le mineur 2×2 c_{e,v}(t)c_{e′,v′}(t) − p_{e,v,v′}(t)p_{e′,v′,v}(t) s'annule. Ce polynôme vaut 1 en T = 0, donc la paire est absorbée en 2R points au plus [lu].
  - Six questions ouvertes [lu], dont l'écart entre 2^{Ω(√n)} et 2^{O(ρ(n))} sur les instances expansives, et l'absorption pour plusieurs lignes.
  - Limite : leur modèle facture le coût par point et par largeur d'arbre. Il ne minore pas le nombre de lignes de C. Leur question sur l'absorption à plusieurs lignes est la forme locale de notre question 1.
- **Majdoddin**, « Lowered crossover points of Anthropic's subexponential 3-SAT algorithm », **Ruhollah Majdoddin**, arXiv:2610.41622v1, 30 octobre 2026, 56 pages (Majdoddin 2026) [lu : page abs ; HTML lu jusqu'au début de 4.2].
  - Section 4, « Limits of rewrite-and-merge » : dichotomie des seuils (4.1), classe rewrite-and-merge (4.2), décroissance polylogarithmique 1/e(K) ≤ (log₂ K)³ (4.5, théorème 4.13), ce qui reste ouvert (4.8). Section 5 : « Open problems ».
  - Limite : la conversion HTML s'arrête au milieu de la définition 4.2 [lu]. Dans la partie lisible, la voie d'OpenAI n'apparaît qu'en 3.9, comme une « interpolation rationnelle » au seuil d'environ 2^{1,09·10^{10}} variables. Ni mesures, ni minrang, ni rang de I − M, ni Hamming, ni queue binomiale.
- **Rigidité et puissances de Kronecker.**
  - Alman et Williams, « Probabilistic Rank and Matrix Rigidity », STOC 2017, arXiv:1611.05558v2 (Alman 2017) [lu : résumé]. Pour la matrice de Walsh–Hadamard de taille 2^n, modifier 2^{εn} entrées par ligne fait tomber le rang sous 2^{n(1−Ω(ε²/log(1/ε)))}, sur tout corps. C'est une **majoration** du même type que la construction M₀, sans minoration associée.
  - Alman 2021 (arXiv:2102.11992, STOC 2021) et Kivva 2021 (arXiv:2103.05631v2, MFCS 2021) [lu : résumés] : les produits de Kronecker ne sont pas rigides ; chez Kivva, rang n^{1−γ} avec 1/γ ≈ d^{3/2}/ε².
  - Limite : ce sont des majorations pour des matrices fixées, alors que notre problème minimise sur toutes les M à support prescrit. Elles éclairent le compromis « rayon contre rang » sans donner de borne inférieure.
- **Smolensky 1987** [de mémoire, via la résolution parité]. Pour M = V₀f(W₀), I − M vaut 1 − (−1)^j f(j) sur l'espace propre j de W₀ [inférence]. Le rang est donc la masse des j où f(j) ≠ (−1)^j, ce qui est l'objet de Smolensky. L'outil borne cette sous-classe, pas une M quelconque.
- **Codage d'index non linéaire** (Lubetzky 2009 ; Alon 2008c) [résumé seulement, dossier I] : sans objet, car les mesures sont linéaires et scalaires.
- **Novembre et décembre 2026** : trois recherches n'ont rien trouvé au-delà de Dias 2026 sur les mesures, le minrang ou les limites de la réfutation.

## Déduction de la cible ou première implication ouverte

**Question 1 (encadrement)** [inférence, à démontrer avec constantes par le cycle]. Posons x = R²/Q.

- *Borne inférieure, r pair.* On coupe [r] en deux moitiés « basse » et « haute ». A = mots ayant au moins Q − ρ lettres basses, D = mots ayant au moins Q − ρ lettres hautes, avec ρ = ⌊(Q − R)/2⌋. Deux mots a ∈ A et d ∈ D diffèrent sur au moins Q − 2ρ ≥ R positions. Sous la loi uniforme, le nombre de lettres basses suit Bin(Q, 1/2), d'où

  c(r, Q, R) ≥ D · β², où β = P[Bin(Q, 1/2) ≤ ⌊(Q − R)/2⌋].

  Pour r impair, une coupe biaisée donne la même forme avec la variance Qp′(1 − p′), p′ = (r − 1)/(2r).
- *Plafond de l'argument.* Par la conséquence isopérimétrique, sup μ(A)μ(D) ≤ e^{−x}. Tout ensemble indépendant de la forme A × D reste donc sous D·e^{−x}. Pour aller au-delà, il faudrait un ensemble indépendant d'une autre forme, un ensemble acyclique, ou un vrai argument de rang. Pour r = 2, β² ≈ e^{−x}/poly(x), donc l'argument est optimal à un facteur poly(x) près.
- *Borne supérieure.* La construction acquise donne c ≤ D·Pr[W ∉ 𝓘], W ~ Bin(Q, p), p = (r − 1)/(2r). L'inégalité de Hoeffding (cas c_i = 1 de McDiarmid) donne, pour 𝓘 centré : c ≤ 2D·exp(−(R − 1)²/(2Q)). C'est mieux que la constante 1/8 du manuscrit. L'asymptotique gaussienne donne l'exposant r²R²/(2(r² − 1)Q) : 2x/3 pour r = 2, x/2 quand r → ∞.
- **Encadrement attendu** : x/2 − O(1) ≤ log(D/c) ≤ x + O(log(1 + x)). Le facteur constant de l'exposant, entre 1/2 et 1, reste ouvert.
- **R nettement sous √Q** : si x → 0, alors β → 1/2, donc c ≥ (1/4 − o(1))·D. **On ne peut pas avoir c ≤ εD pour ε < 1/4** (r pair). Pour r impair, une constante positive subsiste.
- Cas limites. R = 1 : A et D sont deux ensembles disjoints, c ≥ D/4, et f constant égal à ±1 donne c ≤ D·min(P[W pair], P[W impair]), proche de D/2. R = Q : A = un mot, D = les mots qui en diffèrent partout, c ≥ (r − 1)^Q. Les étiquettes à diagonale libre sont exclues par B′, et A × D ⊂ B′ automatiquement.

**Question 2 (plancher du schéma)** [inférence, non vérifiée]. Inégalités du modèle à employer :
- (I1) L = r·h·c ≥ r·(M/D)·c, puisque h ≥ M/D ;
- (I2) c ≥ D·β², minoration de la question 1 ;
- (I3) log₂(2D + 1) ≥ 2Q·log₂ r ;
- (I4) log₂ C_q ≥ q·log₂(n/q) pour q ≤ n, avec q = ⌊3nR/Q⌋ ;
- (I5) 12D² ≤ M ≤ 3n, donc Q ≤ log₂(n/4)/(4·log₂ r) ;
- (I6) une minoration explicite de la queue binomiale, β ≥ e^{−x/2}/poly(x) [de mémoire : Stirling ou Chernoff inverse ; à prouver avec constantes].

Alors E/n ≥ max { 2/r, 3·√(x/Q)·log₂(√(Q/x)/3), 2rQ·log₂ r·β² }, à des termes d'ordre inférieur près. Si E ≤ εn, il faut successivement :
1. r ≥ 2/ε ;
2. x ≥ ln Q + 2·ln(1/ε) − O(ln x) ;
3. par (I5), Q ≤ log n/log(1/ε), et Q ≥ (log n)^{1/2} faute de quoi le second terme dépasse (log n)^{−1/4}.

Le second terme vaut alors au moins c₀·(log log n)²/√log n. D'où l'énoncé à établir :

  **E\*(n) = Θ(n·(log log n)²/√log n)** : le réglage du manuscrit serait optimal dans le modèle, à une constante près.

Le facteur ln Q dans x vient de ce que chaque mesure coûte log(2D + 1) ≈ 2Q·log r. La première étape à vérifier est (I2), car tout le reste en découle.

**Question 3 (étiquettes K × K).**
- L'argument survit en c_X ≥ |X| · sup { μ_K(A)·μ_K(D) : A, D ⊂ K, dist(A, D) ≥ R }, où μ_K est la loi uniforme sur K [inférence]. Il faut donc une concentration pour μ_K, qui n'est pas une loi produit.
- Pour une multislice (chaque lettre apparaît un nombre fixé de fois), une inégalité de log-Sobolev est publiée (Filmus 2022) [résumé seulement]. L'argument de Herbst en donnerait une concentration gaussienne, donc une borne de même forme avec une autre constante [inférence, de mémoire pour Herbst].
- Exemple [inférence] : si K est un code équilibré de distance minimale ≥ R (un code linéaire sans coordonnée constante est exactement équilibré), alors u → w seulement si a_w = d_u. Deux parties disjointes A, D de K donnent un ensemble indépendant, d'où c_{K×K} ≥ ⌊|K|/2⌋·⌈|K|/2⌉ ≈ |X|/4. Pour de tels K, les étiquettes partielles ne gagnent rien.
- **Obligation ouverte, sans antécédent trouvé** : une inégalité isopérimétrique pour une loi uniforme sur un K seulement équilibré (le facteur 2 permet à K de n'employer que la moitié des lettres en chaque position), ou une construction de M sur K × K dont le rang résiduel tombe sous |X|·e^{−κx}.

## Sources qui n'existent qu'en PDF

Accord de téléchargement à demander : O'Donnell 2026 (exposé, `cs.cmu.edu/~odonnell/some_eth_false_exposition.pdf`) ; Kintali 2026 (`shivakintali.github.io/papers/ETH.pdf`) ; Bar-Yossef 2011 (page de Birk au Technion) ; Majdoddin 2026, sections 4.3 à 5 (HTML tronqué) ; Raginsky 2014, section 3.4.2 « Marton's argument » (ar5iv tronqué) ; Marton 1996 (Project Euclid, page vide). Harper 1966 et Smolensky 1987 sont chez des éditeurs payants.

## Non vérifié

- L'énoncé de Marton 1996 (la conséquence isopérimétrique est déduite ici de McDiarmid, lu).
- La minoration (I6) de la queue binomiale et l'asymptotique gaussienne des exposants.
- Toutes les [inférence] : réduction au minrang, bornes de la question 1, ordre de E\*(n), exemple des codes, multislices.
- Majdoddin 2026 après 4.2.
- Bar-Yossef 2011, lu à travers Golovnev 2018 ; l'original porte sur GF(2).
- Haemers 1978 (MathWorld) ou Haemers 1979 (dossier I) : deux textes distincts, référence à trancher.

## Sources

- **Lu** : Dias 2026 (HTML entier, annexe C comprise) ; Majdoddin 2026 (abs, HTML jusqu'à 4.2) ; Golovnev 2018 (abs et ar5iv) ; MathWorld 2026 ; McDiarmid 1989 (énoncé sur Wikipédia) ; Raginsky 2014 (table seulement) ; Alman 2017, Alman 2021, Kivva 2021 (résumés).
- **Résumé seulement** : Bar-Yossef 2011, Haemers 1978, Harper 1966, Filmus 2022, Lubetzky 2009, Alon 2008c ; Marton 1996 (notice).
- **De mémoire** : Haemers 1979, Smolensky 1987.
- **Faits acquis de l'énoncé** : OpenAI 2026. **Non lus (PDF)** : O'Donnell 2026, Kintali 2026.

Compteurs : 20 pages ouvertes (dont 2 erreurs 404 et 1 page vide), 9 recherches.
