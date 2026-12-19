<!-- CYC-0091 · expérimentateur (phase 6) · 2026-12-08 · modèle claude-opus-5-5 · contexte neuf -->
# CYC-0091 · Expériences de la phase 6 : rejeu de d(G_{4,3}) = 7, maille impaire 9, test Q1-d, pont vers Tseitin, 𝔽₃

## Questions et réponses

**La valeur d(G_{4,3}) = 7 est-elle confirmée par un second programme ?** Oui, sur 𝔽₅, 𝔽₇ et 𝔽_{1000003}. Mon programme, écrit à neuf, extrait une réfutation explicite de degré 7. Elle compte 2 725 à 2 892 lignes d'orbites selon le corps. Deux vérificateurs indépendants la contrôlent : l'un par orbites, l'autre terme à terme, sur tout le polynôme et sans symétrie. L'absence de réfutation de degré 6 est retrouvée avec le même rang que A et B. Le programme de C, lui, a atteint son plafond au degré 7.

**À maille impaire 9, le degré reste-t-il égal à 7 ?** Pour G_{5,3}, oui : d = 7 sur 𝔽₅ et sur 𝔽_{1000003}. La réfutation de degré 7 est extraite et vérifiée ; elle a même un relevé rationnel, valable sur ℚ. Pour G_{4,4}, la question reste ouverte : le degré 6 est exclu, mais au degré 7 deux passes de 30 minutes, dans deux ordres différents, n'ont pas trouvé de réfutation. La valeur est donc dans {7, 8, 9}. G_{4,5} n'a pas été lancé, faute de mémoire. Le test de C ne tombe pas, mais il n'est pas complet.

**Le pont vers Tseitin tient-il ?** Seulement comme borne lâche. Sur 𝔽₃ et 𝔽₅, le degré de Tseitin modulo 2 sur le dual G* vaut 10 pour (2,2), 14 pour (3,3) et 16 pour (4,3), en convention relâchée ; la convention stricte ajoute 4. Il croît déjà là où le degré de la coloration reste à 5, à maille impaire ≤ 7. Le degré de Tseitin est donc de l'ordre de la coupe équilibrée de G*, et non de la maille impaire.

## E1 · Rejeu de d(G_{4,3}) = 7

**Résultat [calculé].** d_NS(G_{4,3}) = 7 sur 𝔽₅, 𝔽₇ et 𝔽_{1000003}. La valeur est confirmée par un second programme, indépendant de celui de B (`ns_orbites.c`), avec une réfutation de degré 7 extraite puis vérifiée terme à terme.

**Programme.** `experience/ns_cert.c`, écrit à neuf, sans reprendre le code de A, B ou C.
- Même formulation duale que A et B : inconnues = orbites de colorations partielles propres de taille ≤ d ; lignes L(α, v) = Σ_a e[α + (v:a)] − e[α], images en coordonnées d'orbites des produits x_α·S_v (S_v = x_{v,1} + x_{v,2} + x_{v,3} − 1).
- Groupe H d'ordre 108 : 9 rotations, la réflexion, S₃ sur les couleurs. Son ordre est premier à p, donc la décision est exacte.
- Chaque réduction de l'élimination est journalisée. Quand e[∅] devient pivot, on remonte le journal et l'on obtient des coefficients y(α, v) avec Σ y·L(α, v) = e[∅].
- L'ordre de l'élimination (niveaux croissants, pivot = plus grande colonne) est celui de B. Les comptes intermédiaires coïncident donc exactement avec les siens : 9 673 112 inconnues et rang 9 283 143 au degré 6 ; 13 190 496 inconnues et rang 12 407 391 à l'apparition de e[∅] au degré 7.
- *Version.* Les runs de E1 ont utilisé une première version de `canon`, qui parcourait les six permutations de S₃. Le fichier actuel la remplace par un renommage des couleurs dans l'ordre de première apparition, qui donne les mêmes clés : les comptes sont identiques sur G_{3,3}, G_{2,2} et G_{4,3} jusqu'au degré 5. Il ajoute aussi l'option `inverse`, utilisée seulement pour G_{4,4} en E2.

**Certificats.** Trois contrôles, de plus en plus indépendants de l'élimination :

| Corps | lignes du certificat | contrôle interne | `verif_cert.c` (orbites, canonisation par force brute) | `verif_explicite.py` (terme à terme, sans symétrie) |
|---|---|---|---|---|
| 𝔽₅ | 2 725 | Σ y·L = 1·e[∅] | VALIDE (3 228 orbites touchées, 0 reste) | 339 526 monômes propres, tous nuls sauf 1, qui vaut 3 = 108 mod 5 ; 217 512 termes impropres |
| 𝔽₇ | 2 803 | Σ y·L = 1·e[∅] | VALIDE (3 267 orbites, 0 reste) | 343 819 monômes propres, tous nuls sauf 1, qui vaut 3 = 108 mod 7 |
| 𝔽_{1000003} | 2 892 | Σ y·L = 1·e[∅] | VALIDE (3 325 orbites, 0 reste) | 349 948 monômes propres, tous nuls sauf 1, qui vaut 108 |

`verif_explicite.py` développe F = Σ y Σ_{h∈H} h(x_α)·S_{h(v)} monôme par monôme dans 𝔽_p[x]. Il n'utilise ni orbite ni canonisation. Les monômes impropres ont deux couleurs sur un même sommet (multiples de (U)) ou une même couleur aux deux bouts d'une arête (multiples de (A)). Ils sont de degré ≤ 7, donc dans l'idéal au degré ≤ 7. Tous les autres coefficients sont nuls, sauf celui de 1, qui vaut |H| = 108 ≠ 0 mod p. On en tire 108⁻¹·(Σ_w G_w S_w − partie impropre) = 1 : c'est une réfutation de degré 7, sans emploi de (B).

Structure de la réfutation sur 𝔽₅ : les α ont de 0 à 6 sommets (1, 5, 122, 602, 1 308, 549, 138 lignes). Ils vivent surtout au niveau 0 (le 9-cycle C₀) et au niveau 3 ; z n'apparaît que dans 118 entrées sur 13 585. Le motif dominant mêle les niveaux 0, 1 et 3 (1 304 lignes).

**Minorant.** Au degré 6, l'élimination complète de `ns_cert` donne le rang 9 283 143 sans réfutation, sur chacun des trois corps. C'est le rang de A (`ns_groupes`) et de B. Le minorant d ≥ 7 est donc retrouvé par trois programmes écrits séparément.

**Programme de C (`nsc.c`, primal en codage réduit) : [plafond atteint].** `nsc 4 3 1000003 7 1800`, tué par le garde-fou mural de 1 900 s (`timeout 1900`) après 1 184 s de CPU utilisateur et 100 s de CPU système, à 981 Mo de mémoire résidente. Le programme n'écrit rien avant la fin ou avant son plafond de CPU, qui n'était pas atteint : on ignore combien de lignes ont été traitées. Ce n'est pas une confirmation.

**Commandes** (depuis `laboratoire/07_EXPERIMENTS/CYC-0091/experience/`) :
```
cc -O2 -o bin/ns_cert ns_cert.c && cc -O2 -o bin/verif_cert verif_cert.c
./bin/ns_cert 4 3 5 7 1800 sorties/cert_G43_p5_d7.bin          # idem p = 7, 1000003
./bin/verif_cert sorties/cert_G43_p5_d7.bin
python3 -B verif_explicite.py sorties/cert_G43_p5_d7.bin
python3 -B cert_texte.py sorties/cert_G43_p5_d7.bin > sorties/cert_G43_p5_d7.txt
cc -O2 -o bin/nsc ../C/nsc.c && timeout 1900 ./bin/nsc 4 3 1000003 7 1800
```

| Commande | mur | CPU (util. + sys.) | mémoire (résidente max / empreinte max) |
|---|---|---|---|
| `ns_cert 4 3 5 7` | 329 s | 174 + 19 s | 683 Mo / 1,29 Go |
| `ns_cert 4 3 7 7` | 239 s | 166 + 13 s | 656 Mo / 1,29 Go |
| `ns_cert 4 3 1000003 7` | 158 s | 151 + 3 s | 702 Mo / 1,29 Go |
| `verif_cert` (chacun) | < 0,1 s | | |
| `verif_explicite.py` (chacun) | 2,5 à 2,7 s | | |
| `nsc 4 3 1000003 7 1800` (C) | 1 900 s, plafond | 1 184 + 100 s | 981 Mo |

Les temps varient avec la charge de la machine, partagée avec d'autres applications et sous forte pression mémoire. Empreintes SHA-256 des certificats binaires : 𝔽₅ `1fc39d1e…cdb59`, 𝔽₇ `9ee8fe7e…a23c0`, 𝔽_{1000003} `c4a09c65…0c660` (`sorties/sha256_certificats.txt`).

**Complément : une réfutation entière de degré 7 [calculé, vérifié exactement].**
- *Relèvement.* `ns_cert` a été relancé modulo trois premiers voisins de 2³¹ (2 147 483 647, 2 147 483 629, 2 147 483 587). Chaque run prend environ 105 s de mur et donne le même support que modulo 1 000 003, soit 2 892 lignes. `cert_rationnel.py` recolle ces quatre premiers par le théorème chinois, puis reconstruit des fractions.
- *Le certificat est entier.* Les coefficients y sont des entiers compris entre −240 et 192 (`sorties/cert_G43_Q_d7.txt`).
- *Vérification sur ℤ, en entiers exacts.* Par orbites : Σ y·L(α, v) = e[∅]. Terme à terme, sans symétrie : F = Σ y Σ_{h∈H} h(x_α)·S_{h(v)} = 108 + (monômes impropres de degré ≤ 7) dans ℤ[x]. Les 349 948 monômes propres non constants ont un coefficient nul.
- **Conséquence.** Sur tout corps de caractéristique différente de 2 et de 3, et en particulier sur ℚ, d_NS(G_{4,3}) ≤ 7 : on divise par 108. Le laboratoire n'avait que d_NS^ℚ(G_{4,3}) ≤ r + 5 = 8, et le théorème A de C donnait ≤ 9.
- *Ce qui reste ouvert sur ℚ.* La valeur exacte d^ℚ(G_{4,3}) = 7 dépend encore du minorant, qui n'est établi que modulo quatre premiers. Le corollaire de A demande qu'un de ces premiers soit hors de l'ensemble exceptionnel, ce qui n'est pas démontré.
- *Sur 𝔽₃.* La division par 108 est impossible, et ce certificat ne dit rien.
- `python3 -B cert_rationnel.py sorties/cert_G43_p2147483647_d7.bin sorties/cert_G43_p2147483629_d7.bin sorties/cert_G43_p2147483587_d7.bin sorties/cert_G43_p1000003_d7.bin` : 4,3 s.

## E2 · Conjecture de C à maille impaire 9

Programme : `ns_cert` (voir E1), exact puisque |H| est premier à p. Au degré 7, l'élimination s'arrête à la première apparition de e[∅]. Elle ne peut donc conclure à l'absence de réfutation de degré 7 qu'en traitant tout le niveau 7, ce qui est hors de portée ici (plusieurs centaines de millions d'orbites).

| Graphe | g | corps | degré 6 | degré 7 | statut |
|---|---|---|---|---|---|
| G_{5,3} | 9 | 𝔽_{1000003} | non (30 243 374 inconnues, rang 28 782 247) | **oui** (40 067 558 inconnues, rang 37 333 537, après 15 602 257 lignes du niveau 7) | **d = 7** [calculé] |
| G_{5,3} | 9 | 𝔽₅ | non (rang 28 782 247) | **oui**, réfutation extraite : 3 012 lignes, vérifiée | **d = 7** [calculé] |
| G_{4,4} | 9 | 𝔽_{1000003} | non (42 788 573 inconnues, rang 40 702 489, comme B) | pas de réfutation après 192 347 273 lignes, dont 97,7 M du niveau 7 | **≥ 7**, degré 7 [plafond atteint] |
| G_{4,4} | 9 | 𝔽_{1000003}, ordre inverse au niveau 7 | non (même rang) | pas de réfutation après 31,3 M lignes du niveau 7, prises en partant des dernières orbites créées | **≥ 7**, degré 7 [plafond atteint] |
| G_{4,4} | 9 | 𝔽₅ | — | — | [non lancé] : le cas 𝔽_{1000003} plafonne déjà |
| G_{4,5} | 9 | — | — | — | [non lancé] : environ 1,3·10⁸ orbites au seul niveau 6, d'après le rapport des niveaux 6 de G_{4,3} et G_{4,4} ; cela fait plus de 12 Go avec ce programme |

**Certificat de G_{5,3} sur 𝔽₅.** 3 012 lignes d'orbites. `verif_cert` : VALIDE, 3 535 orbites touchées. `verif_explicite.py` : 452 992 monômes propres, tous nuls sauf 1, qui vaut 2 = 132 mod 5 (|H| = 132) ; 302 412 termes impropres. Le degré 6 est exclu par l'élimination complète, au même rang 28 782 247 que sur 𝔽_{1000003}. G_{5,3} n'était minoré par 7 que par monotonie depuis G_{4,3} ; ce minorant est maintenant aussi calculé directement.

**Relèvement de G_{5,3} sur ℚ [calculé, vérifié exactement].**
- *Certificats.* Avec journal, `ns_cert` modulo 1 000 003 et modulo les trois premiers voisins de 2³¹ donne le même support de 3 266 lignes. Chaque certificat est VALIDE pour `verif_cert`, et celui de 𝔽_{1000003} l'est aussi pour `verif_explicite.py`.
- *Relèvement.* `cert_rationnel.py` reconstruit des coefficients rationnels de hauteur ≤ 994, de dénominateur commun 3.
- *Vérification exacte.* Par orbites, puis terme à terme : F = 132 + (monômes impropres de degré ≤ 7). Les 473 254 monômes propres non constants sont nuls.
- **Conséquence.** d_NS(G_{5,3}) ≤ 7 sur ℚ et sur tout corps de caractéristique ∉ {2, 3, 11}, puisque |H| = 132 = 2²·3·11 et qu'il faut aussi inverser le dénominateur 3. Avec le minorant calculé, d = 7 sur 𝔽₅ et sur 𝔽_{1000003}.
- *Fichiers.* `sorties/cert_G53_Q_d7.txt` et `sorties/E2bis_cert_rationnel_G53_d7.txt`.

**G_{4,4}.**
- *Le minorant.* Le degré 6 est exclu une fois de plus, avec le rang de B.
- *Le degré 7.* En ordre naturel, aucune réfutation n'apparaît dans les 97,7 M premières lignes du niveau 7. C'est environ 6 % des quelque 1,6·10⁹ lignes de ce niveau : 40,4 M orbites de taille 6, fois une quarantaine de sommets libres.
- *Second essai.* En ordre inverse (option `inverse` : au niveau 7, les α sont pris de la dernière orbite créée vers la première), 31,3 M lignes du niveau 7 sans réfutation non plus. Les deux essais couvrent des parties disjointes du niveau 7.
- *Comparaison.* Pour G_{4,3} (environ 2 % du niveau traités) et pour G_{5,3} (environ 1,4 %), e[∅] apparaissait bien plus tôt. Cet écart est un indice faible que G_{4,4} pourrait demander le degré 8, mais ce n'est pas une preuve : l'ordre des lignes est arbitraire.
- *Majorant.* Par le théorème A de C, d^{𝔽_{1000003}}(G_{4,4}) ≤ max(5, g) = 9 (3p > 9). La valeur est donc dans {7, 8, 9}.

**Commandes et coût.**

| Commande | mur | CPU (util. + sys.) | mémoire (résidente max / empreinte max) |
|---|---|---|---|
| `ns_cert 5 3 1000003 7 1800 - sansjournal` | 292 s | 277 + 11 s | 2,06 Go / 3,54 Go |
| `ns_cert 5 3 5 7 1800 sorties/cert_G53_p5_d7.bin` | 283 s | 268 + 11 s | 1,83 Go / 3,70 Go |
| `ns_cert 4 4 1000003 7 1800 sorties/cert_G44_p1000003_d7.bin` | 1 801 s, plafond | 649 + 609 s | 3,03 Go / 7,11 Go |
| `ns_cert 4 4 1000003 7 1800 - sansjournal inverse` | 1 803 s, plafond | 1 326 + 321 s | 2,83 Go / 6,38 Go |
| `ns_cert 5 3 1000003 7 1800 sorties/cert_G53_p1000003_d7.bin` (avec journal) | 358 s | 284 + 57 s | 1,65 Go / 3,69 Go |
| `ns_cert 5 3 P 7 1800 sorties/cert_G53_pP_d7.bin`, P = 2 147 483 647, 2 147 483 629, 2 147 483 587 | 321, 285, 280 s | 280 + 23, 269 + 12, 267 + 10 s | ≈ 1,9 Go / 3,6–3,7 Go |
| `python3 -B cert_rationnel.py sorties/cert_G53_p2147483647_d7.bin sorties/cert_G53_p2147483629_d7.bin sorties/cert_G53_p2147483587_d7.bin sorties/cert_G53_p1000003_d7.bin` | 4,9 s | 4,8 + 0,0 s | négligeable |
| `homomorphismes 4 3 5 3` (idem 4 4, 4 5) | 10 s chacun | | négligeable |

Le temps système de 609 s sur G_{4,4} vient de la pression mémoire de la machine, partagée avec d'autres applications : la compression et la pagination ont pris presque autant que le calcul.

## E3 · Test linéaire Q1-d

**Résultat [calculé].** Pour les 16 couples k, r ≤ 4, la dimension vaut 1 sur 𝔽₂ et 0 sur 𝔽₃ et 𝔽₅, comme attendu. Sur 𝔽₂, le vecteur de base est λ = (1, …, 1), et la constante obtenue vaut 1 : c'est la réfutation de degré 3 de C, § Q1-c.

**Système.** Faces orientées dans l'ordre cyclique de C (B_j, D_{i,j}, T_j). `faces.py` contrôle d'abord que chaque côté est une arête et que chaque arête borde exactement deux faces. Les 2|E| formes σ_{u→v} = Σ_a x_{u,a} x_{v,a+1} ont des supports de monômes disjoints : elles sont linéairement indépendantes, et indépendantes des constantes. « Σ λ_Q f_Q constant modulo σ_e + σ_{−e} ≡ 1 » équivaut donc à : pour chaque arête {u, v}, le coefficient de σ_{u→v} égale celui de σ_{v→u}. Cela fait |E| équations en |faces| inconnues, résolues sur 𝔽_p. Chaque vecteur de base du noyau est revérifié sur toutes les équations.

| (k,r) | faces | arêtes | arêtes cohérentes = n(2r−1) | dim sur 𝔽₂ (constante) | dim sur 𝔽₃ | dim sur 𝔽₅ |
|---|---|---|---|---|---|---|
| (1,1) | 6 | 12 | 3 | 1 (1) | 0 | 0 |
| (1,2) | 9 | 18 | 9 | 1 (1) | 0 | 0 |
| (1,3) | 12 | 24 | 15 | 1 (1) | 0 | 0 |
| (1,4) | 15 | 30 | 21 | 1 (1) | 0 | 0 |
| (2,1) | 10 | 20 | 5 | 1 (1) | 0 | 0 |
| (2,2) | 15 | 30 | 15 | 1 (1) | 0 | 0 |
| (2,3) | 20 | 40 | 25 | 1 (1) | 0 | 0 |
| (2,4) | 25 | 50 | 35 | 1 (1) | 0 | 0 |
| (3,1) | 14 | 28 | 7 | 1 (1) | 0 | 0 |
| (3,2) | 21 | 42 | 21 | 1 (1) | 0 | 0 |
| (3,3) | 28 | 56 | 35 | 1 (1) | 0 | 0 |
| (3,4) | 35 | 70 | 49 | 1 (1) | 0 | 0 |
| (4,1) | 18 | 36 | 9 | 1 (1) | 0 | 0 |
| (4,2) | 27 | 54 | 27 | 1 (1) | 0 | 0 |
| (4,3) | 36 | 72 | 45 | 1 (1) | 0 | 0 |
| (4,4) | 45 | 90 | 63 | 1 (1) | 0 | 0 |

Le nombre d'arêtes cohérentes vaut exactement n(2r−1) dans tous les cas, comme C l'annonçait.

**Portée.** Ce test confirme le calcul de Q1-d sur ces couples, et rien de plus. Il porte sur les combinaisons à coefficients constants des f_Q, modulo les seules relations σ_e + σ_{−e} ≡ 1, et non sur les certificats de degré borné en général (limite déjà notée par C).

**Commande.** `python3 -B e3_q1d.py 4 4 > sorties/E3_q1d.txt` : moins d'une seconde, mémoire négligeable.

## E4 · Le pont vers Tseitin

G* a pour sommets les n(r+1) faces de C ; chaque arête de G donne une arête de G* entre ses deux faces. Il y a donc |E(G)| = n(2r+2) arêtes, et G* est 4-régulier. Construction et contrôles dans `faces.py` et `e4_dual.py`.

### E4(a) · Coupes équilibrées de G* [calculé, exact]

**Méthode.** `e4_coupe.c` fait une programmation dynamique exacte sur une frontière. L'ordre des faces va colonne par colonne, en commençant par la colonne 0. L'état est le côté des faces déjà placées qui ont encore un voisin non placé, et l'on garde, pour chaque taille s = |S|, la plus petite coupe |E(S)|. La frontière maximale est de 18 faces pour (6,6). Le résultat est exact. Une force brute sur tous les S (`e4_coupe_force_brute.py`) donne les mêmes valeurs sur les 9 plus petits couples (|V(G*)| ≤ 21).

« Coupe équilibrée » = min |E(S)| sur les S tels que |S| > |V|/4 et |V∖S| > |V|/4 ; « bissection » = min sur |S| = ⌊|V|/2⌋.

| (k,r) | |V(G*)| | min(k,r) | g | coupe équilibrée | bissection |
|---|---|---|---|---|---|
| (1,1) à (1,6) | 6 à 21 | 1 | 3 | 6 | 6 |
| (2,1) | 10 | 1 | 5 | 6 | 8 |
| (2,2) | 15 | 2 | 5 | 8 | 10 |
| (2,3) | 20 | 2 | 5 | 8 | 10 |
| (2,4), (2,5), (2,6) | 25, 30, 35 | 2 | 5 | 10 | 10 |
| (3,1) | 14 | 1 | 5 | 8 | 10 |
| (3,2) | 21 | 2 | 7 | 8 | 10 |
| (3,3) | 28 | 3 | 7 | 10 | 12 |
| (3,4) | 35 | 3 | 7 | 10 | 14 |
| (3,5), (3,6) | 42, 49 | 3 | 7 | 12 | 14 |
| (4,1) | 18 | 1 | 5 | 8 | 10 |
| (4,2) | 27 | 2 | 7 | 10 | 12 |
| **(4,3)** | 36 | 3 | 9 | **10** | 14 |
| (4,4), (4,5) | 45, 54 | 4 | 9 | 12 | 16 |
| (4,6) | 63 | 4 | 9 | 14 | 18 |
| (5,1) | 22 | 1 | 5 | 8 | 10 |
| (5,2) | 33 | 2 | 7 | 10 | 14 |
| (5,3) | 44 | 3 | 9 | 12 | 16 |
| (5,4) | 55 | 4 | 11 | 12 | 16 |
| (5,5), (5,6) | 66, 77 | 5 | 11 | 14 | 18, 20 |
| (6,1) | 26 | 1 | 5 | 10 | 10 |
| (6,2) | 39 | 2 | 7 | 10 | 14 |
| (6,3) | 52 | 3 | 9 | 12 | 16 |
| (6,4) | 65 | 4 | 11 | 14 | 18 |
| (6,5) | 78 | 5 | 13 | 14 | 20 |
| (6,6) | 91 | 6 | 13 | 16 | 20 |

**Lecture.** Sur les 36 couples k, r ≤ 6, on observe 2·min(k,r) + 4 ≤ coupe équilibrée ≤ 2g, avec égalité à gauche sur toute la diagonale k = r. La coupe équilibrée est donc Θ(min(k,r)) sur ce domaine, ce qui confirme l'hypothèse du bibliothécaire (§ Première étape, point 1). Elle ne suit pas g : (3,4) et (4,3) ont la même coupe, 10, pour des mailles impaires 7 et 9. Ces encadrements sont observés et non démontrés.

### E4(b) · Degré de Tseitin modulo 2 sur G* [calculé, exact]

**Système.** Une variable y_e ∈ {±1} par arête e de G, avec y_e² − 1 ; pour chaque face Q, ∏_{e∈∂Q} y_e − s_Q, où s_Q = (−1)^{charge_Q}. Le corps est de caractéristique impaire.

**Charges.** On oriente chaque arête de G de son plus petit indice vers son plus grand. Pour une 3-coloration c, on pose y_e = +1 si le pas c(v) − c(u) (mod 3) le long de cette orientation vaut +1, et y_e = −1 sinon. Sur une face parcourue dans l'ordre de C, les quatre pas ont pour produit +1 : deux montent et deux descendent. Donc ∏_{e∈∂Q} y_e = (−1)^{charge_Q}, où charge_Q est le nombre de côtés de Q parcourus contre l'orientation de référence. Toute 3-coloration donne ainsi une solution de ce système de Tseitin. La somme des charges est congrue modulo 2 au nombre d'arêtes cohérentes : une arête cohérente est parcourue une fois contre la référence, une incohérente zéro ou deux fois. Elle est donc impaire. Avec cette orientation, la somme vaut 2k − 1 pour tous k, r ≤ 6 (`e4_dual.py`).

**Lemme E4-L (démontré ici ; à relire).** Soient X le complexe des faces, G* connexe et chaque arête dans exactement deux faces. Pour un ensemble S de faces, ∂S désigne l'ensemble des arêtes bordées par exactement une face de S. Soit K un corps de caractéristique ≠ 2 et ∏_Q s_Q = −1. Alors une réfutation du Nullstellensatz de degré d existe si et seulement si l'on peut aller de S = ∅ à S = toutes les faces en ajoutant ou retirant une face à chaque pas, à une condition de degré sur chaque pas S → S′ :
- *convention stricte*, deg(g_Q · axiome) ≤ d, celle de l'énoncé : min(|∂S|, |∂S′|) ≤ d − 4 ;
- *convention relâchée*, monômes multilinéaires de degré ≤ d après réduction par y² = 1 : max(|∂S|, |∂S′|) ≤ d.

*Preuve.*
- *Réduction au cas multilinéaire.* Un design est une forme λ sur les monômes multilinéaires y^M, |M| ≤ d, avec λ(∅) = 1 et λ(M Δ ∂Q) = s_Q λ(M) dès que |M| ≤ d − 4 (convention stricte). On l'étend à tous les monômes par réduction multilinéaire, ce qui satisfait les axiomes y_e² − 1 de degré ≤ d. Inversement, tout design se restreint ainsi.
- *Composante de ∅.* Les contraintes relient M à M Δ ∂Q. La composante de ∅ ne contient que des M = ∂S. Et ∂S = ∂S′ entraîne S′ ∈ {S, S^c}, car ∂(S Δ S′) = ∅ et G* est connexe.
- *Sans chemin, un design existe.* On pose λ(∂S) = ∏_{Q∈S} s_Q pour S accessible depuis ∅, et 0 ailleurs. C'est bien défini : si S et S^c étaient tous deux accessibles, le complément d'un chemin ∅ → S^c serait un chemin toutes → S, et l'on irait de ∅ à toutes. Les contraintes sont satisfaites, car la condition sur un pas est symétrique en S et S′.
- *Avec un chemin, aucun design n'existe.* Le long du chemin, les contraintes imposent λ(∂F) = ∏_Q s_Q · λ(∅), où ∂F = ∅ ; donc λ(∅) = −λ(∅), et λ(∅) = 0 puisque 2 ≠ 0.
- *Conclusion.* Par dualité linéaire, l'absence de design équivaut à l'existence d'une réfutation. ∎

*Conséquences.* Le degré ne dépend ni de p impair, ni des charges, pourvu que leur somme soit impaire. De plus, un chemin passe par toutes les tailles |S| de 0 à |F|, donc par un S équilibré. D'où d_relâché ≥ coupe équilibrée. En convention stricte, tout ensemble visité a |∂S| ≤ (d − 4) + 4 = d, d'où aussi d_strict ≥ coupe équilibrée.

**Calcul.** `e4_tseitin.c` fait un parcours en largeur sur les ensembles de faces, à seuil croissant ; le premier seuil où toutes les faces sont atteintes donne d.

**Contrôle indépendant.** `e4_dual.py algebre` fait une élimination de Gauss générique sur 𝔽_p, sans le lemme, avec toutes les lignes y^M·(∏_{∂Q} y − s_Q), |M| ≤ d − 4. Elle donne le même degré strict, 10, pour (1,1) et (1,2), sur 𝔽₅ et sur 𝔽₃, et « non » à tous les degrés inférieurs (`sorties/E4b_algebre_controle.txt`).

| (k,r) | faces | d_Tseitin relâché | d_Tseitin strict | coupe équilibrée | d_NS coloration (𝔽₅, 𝔽₇, 𝔽_{1000003}) |
|---|---|---|---|---|---|
| (1,1) | 6 | 6 | 10 | 6 | 4 |
| (1,2) | 9 | 6 | 10 | 6 | 5 |
| (2,1) | 10 | 8 | 12 | 6 | 5 |
| **(2,2)** | 15 | **10** | **14** | 8 | 5 |
| (2,3) | 20 | 10 | 14 | 8 | 5 |
| (2,4) | 25 | 10 | 14 | 10 | 5 |
| (3,1) | 14 | 10 | 14 | 8 | 5 |
| (3,2) | 21 | 12 | 16 | 8 | 5 |
| **(3,3)** | 28 | **14** | **18** | 10 | 5 |
| (4,1) | 18 | 10 | 14 | 8 | 5 |
| (4,2) | 27 | 14 | 18 | 10 | 5 |
| **(4,3)** | 36 | **16** | **20** | 10 | **7** |
| (4,4) | 45 | 18 | ≥ 22 (plafond de 1,5·10⁸ états au seuil 18) | 12 | ≥ 7 |
| (5,2) | 33 | 14 | non calculé | 10 | 5 (A, C) |
| (5,3) | 44 | 18 | non calculé | 12 | ≥ 7 |

Ces valeurs valent sur 𝔽₃ comme sur 𝔽₅, et sur tout corps de caractéristique impaire, par le lemme. Sur tous les couples où les deux conventions ont été calculées, le degré strict dépasse le relâché d'exactement 4. Pour (4,4), un premier calcul strict a été arrêté pour libérer la mémoire. Le second a montré qu'aucun seuil ≤ 17 ne suffit, puis il a atteint le plafond de 1,5·10⁸ états au seuil 18 : d_strict ≥ 22 [plafond atteint], ce qui reste compatible avec « relâché + 4 ».

| Commande | mur | états visités |
|---|---|---|
| `python3 -B e4_dual.py coupes 6 6` | 3,9 s | — |
| `python3 -B e4_coupe_force_brute.py` | 40 s | 2²¹ sous-ensembles au plus |
| `python3 -B e4_dual.py tseitin 4 3 150000000` | 24 s | 1,37 M (relâché), 18,5 M (strict) |
| `python3 -B e4_dual.py tseitin 4 4 40000000 relache` (idem 5 3) | 26 s, 24 s | 12,2 M, 12,3 M |
| `python3 -B e4_dual.py algebre 1 2 5 11` | 1,2 s | 217 393 lignes |

### E4(c) · Comparaison

- **Ordres de grandeur.** d(Tseitin₂(G*)) est toujours bien au-dessus de d(G) : 10 contre 5 pour (2,2), 14 contre 5 pour (3,3), 16 contre 7 pour (4,3), en convention relâchée.
- **Paramètres différents.** À maille impaire fixée, le degré de Tseitin croît là où celui de la coloration reste constant : g = 7 donne 12 pour (3,2), 14 pour (3,3) et (4,2), alors que la coloration vaut 5 dans les trois cas. Inversement, (3,4) et (4,3) ont la même coupe équilibrée (10), mais la coloration passe de 5 à 7. Le degré de Tseitin suit la largeur de G* (coupe équilibrée ≈ 2·min(k,r) + 4) ; le degré de la coloration suit g.
- **Le contrôle du bibliothécaire.** Il demandait que 2D + c ≥ 7. Ici D = 16 (relâché) ou 20 (strict) pour (4,3), donc l'inégalité est largement satisfaite, mais le contrôle n'apprend rien. Une borne de la forme d_col ≤ 2·d_Tseitin + c est très lâche, et la conjecture C ne tombe pas par ce côté, puisque Tseitin₂(G*) n'est pas de degré borné.
- **Ce que cela dit du pont.** Une minoration de la coloration par Tseitin demanderait une réduction dans l'autre sens, de Tseitin vers la coloration, sans perte de plus d'un facteur constant. Les valeurs ne l'excluent pas, mais elles montrent que le facteur devrait absorber l'écart entre g et la coupe équilibrée : sur (3,3), il faut au moins 14/5. Le pont Tseitin peut fournir au mieux une minoration de l'ordre de min(k,r), et non un degré égal à celui de la coloration.

## E5 · G_{4,3} au degré 6 sur 𝔽₃

**Pourquoi le programme de A ne pouvait pas trancher dans son mode d'origine.** A estimait qu'il faudrait environ 20 minutes pour finir `ns_groupes 4 3 3 6 dual full C2`. Mais ce mode, avec le groupe d'ordre 36 (diédral d'ordre 18 × échange de deux couleurs), ne conclut que s'il répond « non ». Or B a déjà calculé le même système invariant pour le même groupe (`B/sorties/G43_d6_p3_sommets.txt`, 13 s) et a trouvé qu'aucun design invariant n'existe. Le mode dual de A aurait donc répondu « oui », ce qui est non concluant puisque 3 divise 36. Je ne l'ai pas relancé. J'ai essayé deux autres voies.

**Voie 1 : réfutation invariante, mode primal de A, groupe d'ordre 36 [calculé ; non concluant].**
- *Principe.* Le mode `primal` cherche une réfutation de la forme Σ c·(somme d'orbite de x_α S_v), avec les coefficients entiers r[O]·|Stab β|/|Stab(α,v)|. Une réponse « oui » serait une vraie réfutation sur 𝔽₃, et donnerait d = 6.
- *Résultat.* La réponse est « non ». Au degré 6, 65 106 176 lignes en 130 082 groupes de supports, 26 815 071 colonnes de niveau 6, rang 27 889 927 (2 103 830 global + 25 786 097 local), sans réfutation.
- *Lecture.* Il n'existe aucune réfutation de degré 6 invariante sous ce groupe, de cette forme. Comme 3 divise |H|, on ne peut pas moyenner, et ce « non » ne dit rien des réfutations non invariantes. Le calcul tranche cependant une question : la réfutation invariante que B laissait espérer n'existe pas.
- *Commande et coût.* `timeout 3600 ./bin/ns_groupes 4 3 3 6 primal full C2` (copie compilée de `A/ns_groupes.c`, non modifiée) : 1 986 s de mur, 1 557 + 51 s de CPU, 1,16 Go de mémoire résidente. Sortie : `sorties/E5_nsgroupes_G43_p3_d6_primal_D9C2.txt`.

**Voie 2 : décision exacte, programme de C, groupe d'ordre 4 [plafond atteint].**
- *Principe.* `nsc` (C, primal en codage réduit) avec la réflexion et l'échange de deux couleurs. Ce groupe est d'ordre 4, premier à 3, donc la décision serait exacte dans les deux sens.
- *Résultat.* Le garde-fou mural de 3 600 s a tué le calcul après 3 292 s de CPU utilisateur (+ 86 s de système), avant son propre plafond de CPU (3 540 s), à 1,23 Go de mémoire résidente. Le programme n'écrit rien avant la fin : on ne sait pas combien de lignes ont été traitées. Le passage de C s'était arrêté à 10,8 M lignes sur environ 11,5 M en 3 600 s de CPU. On était sans doute au même point, sans réfutation rencontrée, ce qui ne prouve rien.
- *Commande.* `timeout 3600 ./bin/nsc 4 3 3 6 3540` (copie compilée de `C/nsc.c`). Sortie : `sorties/E5_nsc_G43_p3_d6_ordre4.txt`.

**Statut de E5.** Le degré 6 sur 𝔽₃ reste **indécidé**, et d^{𝔽₃}(G_{4,3}) ≥ 6 seulement. Ce qui est acquis : il n'existe pas de réfutation de degré 6 invariante sous le groupe d'ordre 36 (voie 1), ni de design invariant sous ce groupe (B).

Pour finir le calcul, il suffirait sans doute de 10 à 20 % de temps en plus avec `nsc`, sur une machine moins chargée : un plafond de 75 minutes, ou une version qui imprime sa progression. Une autre piste serait de restreindre les lignes aux orbites d'arêtes, comme le fait déjà `nsc`, et de paralléliser par orbite d'arête. Je ne l'ai pas tentée.

## Ce que les expériences disent de la conjecture C

La conjecture C prédit qu'à maille impaire g fixée, le degré ne bouge pas, et qu'il croît linéairement avec g en caractéristique impaire.

1. **g = 9, premier palier : il est atteint et vaut 7.**
   - d(G_{4,3}) = 7 est confirmé par un second programme et par une réfutation vérifiée terme à terme. Elle est même entière, de constante 108, donc valable sur tout corps de caractéristique ≠ 2, 3.
   - d(G_{5,3}) = 7 aussi, sur 𝔽₅ et sur 𝔽_{1000003}, avec une réfutation rationnelle de degré 7. Cette prédiction de C passe sur le premier cas où la maille impaire 9 vient du cycle Γ par z (2r + 3 = 9), alors que C₀ est plus long (11).
2. **G_{4,4} reste le cas critique.** La valeur est 7, 8 ou 9 sur 𝔽_{1000003}. Deux passes de 30 minutes au degré 7, dans deux ordres, n'ont pas trouvé de réfutation, alors qu'elle apparaissait vite pour G_{4,3} et G_{5,3}. C'est un indice faible en faveur de 8, et ce n'est pas une preuve. Si d(G_{4,4}) valait 8, la conjecture C tomberait sous sa forme « le degré ne dépend que de g ». Seule sa forme faible, d ≥ c_p·min(k,r), resterait intacte. C'est le prochain calcul qui compte.
3. **Le témoin n'est pas transportable.** Il n'existe aucun homomorphisme G_{4,3} → G_{4,4}, G_{4,3} → G_{5,3} ni G_{4,3} → G_{4,5} : la recherche exhaustive est complète, d'environ 2·10⁸ nœuds chacune (`homomorphismes.c`, `sorties/E2_homomorphismes.txt`). Un tel homomorphisme aurait porté la réfutation de degré 7 de G_{4,3} sur ces graphes. Chaque majorant 7 à g = 9 demande donc son propre certificat.
   - G_{4,3} est le seul couple où les deux cycles impairs courts, C₀ (2k + 1) et Γ (2r + 3), ont tous deux la longueur 9. C'est la remarque de B (lemme I). Dans G_{5,3}, seul Γ a la longueur 9 ; dans G_{4,4}, seul C₀. Le résultat sur G_{5,3} montre que la coïncidence des deux cycles n'est pas nécessaire pour avoir 7 quand le cycle court passe par z.
   - G_{4,3} est 4-critique pour les orbites de sommets et d'arêtes testées (`critique.py`, `sorties/E2_criticite.txt`). Aucune réfutation ne peut donc se restreindre à un sous-graphe propre.
4. **Le mécanisme linéaire de 𝔽₂ n'a pas d'équivalent impair** (E3) : dimension 1 sur 𝔽₂, 0 sur 𝔽₃ et 𝔽₅, sur les 16 couples k, r ≤ 4. Cela confirme Q1-d, sans rien dire des certificats non linéaires.
5. **Tseitin ne suit pas g** (E4). Son degré suit la coupe équilibrée de G*, de l'ordre de 2·min(k,r) + 4. Il croît à g fixé, là où la coloration reste à 5. Le pont vers Tseitin ne peut donc pas témoigner de la dépendance en g. Il peut au mieux fournir, par une réduction qui reste à construire, une minoration de l'ordre de min(k,r), ce qui suffirait d'ailleurs à la question 1.
6. **𝔽₃.** Le degré 6 de G_{4,3} reste indécidé (E5). Si une réfutation de degré 6 existait sur 𝔽₃, elle réfuterait la « forme forte » du bibliothécaire (designs à coefficients dans ℤ[1/2]), sans toucher C pour p ≥ 5. La réfutation entière de degré 7 a pour constante 108 = 2²·3³ : elle ne sert pas sur 𝔽₃, ce qui cadre avec « 𝔽₃ reste à part ».

**Bilan.** Rien ne fait tomber la conjecture C. Sur la maille impaire 9, deux des trois couples testés ont exactement le degré 7 prédit ; le troisième, G_{4,4}, reste ouvert entre 7 et 9. Ce sont des témoins, pas une preuve, et rien ici ne touche le lemme D_p.

## Coût mesuré

Machine : 12 cœurs, 16 Go, partagée avec d'autres applications qui occupaient à elles seules une dizaine de Go, d'où une forte compression mémoire. Au plus trois gros calculs ont tourné en même temps. Temps mesurés par `/usr/bin/time` (mur ; CPU utilisateur + système).

| Expérience | calculs | mur cumulé | CPU cumulé | plafonds atteints |
|---|---|---|---|---|
| E1 | `ns_cert` sur 3 corps + 3 grands premiers, 6 vérifications, relèvement sur ℚ, `nsc` de C | ≈ 2 970 s, dont 1 900 s pour `nsc` | ≈ 2 120 s, dont 1 284 s pour `nsc` | 1 : `nsc` au degré 7 (garde-fou mural 1 900 s) |
| E2 | `ns_cert` sur G_{5,3} (2 corps), G_{4,4} (2 ordres), homomorphismes, criticité | ≈ 5 900 s, dont 3 600 s pour les deux passes de G_{4,4} | ≈ 4 750 s | 2 : G_{4,4} au degré 7, dans les deux ordres |
| E3 | `e3_q1d.py` | < 1 s | < 1 s | 0 |
| E4 | coupes (DP et force brute), Tseitin (15 couples), contrôle algébrique | ≈ 815 s : environ 370 s pour l'ensemble, plus 445 s pour la relance stricte de (4,4) | ≈ 520 s, dont 179 + 194 s pour la relance stricte de (4,4) (3,2 Go) | 1 : (4,4) strict, conclu seulement « ≥ 22 » au plafond de 1,5·10⁸ états ; un premier essai avait été arrêté volontairement pour libérer la mémoire |
| E5 | `ns_groupes` primal (groupe d'ordre 36), `nsc` exact (groupe d'ordre 4) | ≈ 5 590 s | ≈ 4 990 s | 1 : `nsc` à 3 600 s ; plus 1 calcul sans conclusion (primal, groupe d'ordre 36) |

**Mémoire de pointe.** `ns_cert` atteint 1,3 Go d'empreinte pour G_{4,3}, 3,5 à 3,7 Go pour G_{5,3} et 7,1 Go pour G_{4,4}. `ns_groupes` primal monte à 1,16 Go, `nsc` à 2,0 Go. Les programmes de E4 restent sous 1,4 Go.

**Coût distinct du budget.** Les plafonds fixés étaient de 30 minutes par commande (60 pour E5). Les temps ci-dessus sont les coûts effectivement mesurés. Je n'ai pas de mesure fiable des tokens consommés par cet agent : la direction la relèvera.

**Fichiers.** Programmes et sorties brutes : `laboratoire/07_EXPERIMENTS/CYC-0091/experience/`. Je n'ai rien modifié dans `A/`, `B/` et `C/` : leurs programmes y ont été compilés en copies, dans `experience/bin/`, et leurs empreintes SHA-256 sont dans `sorties/sha256_programmes_ABC.txt`. Les certificats binaires font de 35 à 45 Ko, avec leurs transcriptions en texte (`cert_*.txt`) et le certificat entier sur ℚ (`sorties/cert_G43_Q_d7.txt`). Aucun téléchargement, aucun code tiers. Aucune écriture dans `memoire/` : les seuls travaux cités sont ceux des explorateurs du cycle.
