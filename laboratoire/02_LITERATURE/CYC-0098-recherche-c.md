<!-- 2026-12-16 · seconde recherche (recherche-c) du cycle CYC-0098, phase 5 · seconde-recherche-cyc98, Claude Opus 5.5, contexte neuf · pièces lues : AGENTS.md, .claude/workflow-agentique.md, spec.md du cycle, CYC-0098-litterature.md en entier ; idées de C et borne de A reçues par la consigne ; rapports d'exploration et notes de la direction non lus -->

# CYC-0098 · Seconde recherche avec les mots de C

Chercheur de la seconde recherche (`seconde-recherche-cyc98`, Claude Opus 5.5), 16 décembre 2026, phase 5. Ce rôle est distinct de l'explorateur C, du bibliothécaire et de la direction. J'ai lu en entier l'énoncé figé et le [dossier du bibliothécaire](CYC-0098-litterature.md), pour ne pas refaire son travail. Les idées de C et la borne de A m'ont été transmises par la consigne, dans leurs mots. Je n'ai lu ni les rapports d'exploration ni les notes de la direction.

Aucune opération git, aucun téléchargement, aucun PDF ouvert, aucun code tiers exécuté. Les requêtes web ne contiennent que des termes mathématiques. Pages lues : notices arXiv, pages ar5iv, pages d'auteurs et une page ECCC, toutes en HTML. Deux petits contrôles numériques de ma main, sur les formules binomiales, ont tourné dans le dossier temporaire de la session : ils ne relèvent pas de la phase de démonstration.

Marques : `[lu]` (HTML lu), `[résumé]` (notice ou résumé), `[extrait]` (extrait de moteur de recherche, page non ouverte), `[de mémoire]`, `[Inférence]` (déduction de ma part).

## Questions et réponses

**Les idées de C étaient-elles déjà connues ?** En partie seulement, et toujours sous une autre forme.
- L'idée 1, la réduction homogène, est le dictionnaire classique entre degré du Nullstellensatz et homogénéisation.
- Le cœur combinatoire de l'idée 3 est exactement la plus grande part de Jordan d'un produit tensoriel de deux blocs de Jordan en caractéristique p (Glasby 2016, lemme 9 (c)).
- L'idée 2 et la borne de A ont des voisins en complexité des preuves : principe des tiroirs, principes de comptage modulo p, degré gouverné par une puissance de p.
- La loi 4 et l'identité de Cayley–Hamilton de l'idée 5 ne sont retrouvées nulle part pour cette famille.

**Qu'est-ce qui n'a été trouvé dans aucune source ?**
- La valeur 2e du degré de XY = I_{n+1} et le morphisme vers le produit tensoriel qui envoie s sur s₁ + s₂.
- La loi en base p de l'idée 4, la chute « p | n » tirée de Cayley–Hamilton et la borne 2·m·p^T de A.
- Ni le carnet ni les sources consultées ne contiennent ces énoncés.

**Qu'est-ce qui sert à la suite du cycle ?**
- `[Inférence]` L'idée 5, si elle tient, donne D_p(n) ≤ 2n dès que p | n. Avec la monotonie et le cas p > n du bibliothécaire, elle fermerait la case 𝔽₅, n = 5, à la valeur 10. C'est l'étape (a) « chute à n = p » que le dossier de littérature laissait ouverte.
- `[Inférence]` Pour p ∈ {2, 3, 5} et n ≤ 30, la loi 4 ne dépasse jamais le majorant de A, et elle redonne toutes les valeurs connues de la table du cycle 96. Le détail est à la section 7.

## Tableau des verdicts

| Idée | Verdict | Source la plus proche | Écart |
|---|---|---|---|
| 1. Degré = 2e, e indice de nilpotence de s | **Retrouvée** comme principe général | Sombra 1996, § 4 ; Buresh-Oppenheim 2002 | Le principe est connu. Son application à XY = sI, avec s de poids 2, n'est écrite nulle part. |
| 2. Transfert vers un principe des tiroirs homogène et non booléen | **Voisine** | Galesi 2023, th. 3.5 ; Razborov 1998 ; Impagliazzo 1999 | Le transfert vers les tiroirs est celui de Galesi. La forme homogène sans axiomes booléens, l'égalité conjecturée et le témoin n! ne sont pas retrouvés. |
| 3. Borne par blocs, minorant de type Lucas | **Voisine** : formule retrouvée, usage non retrouvé | Glasby 2016, lemme 9 (c) ; Cook 2012 ; Kummer 1852 | La formule de C est l'indice de nilpotence de x + y dans k[x, y]/(x^a, y^b). Le morphisme qui transporte cet indice au degré du certificat n'est pas retrouvé. |
| 4. Loi conjecturée en base p | **Non retrouvée** | Analogies de forme seulement : Nicolas 2012, Krajíček 2000 | Aucune loi de cette forme pour un degré de certificat. |
| 5. Cayley–Hamilton sur YX, chute quand p divise n | **Voisine** | Galesi 2023, prop. 3.1 ; lemme de la quadrique du cycle 96 ; De Vries 2025 | Les ingrédients sont classiques et valent en toute caractéristique. L'identité n·s^{n−1}·YX = (n + 1)·s^n·I et la chute ne sont pas retrouvées. |
| Borne de A : degré ≤ 2·m·p^T | **Voisine** | Beame 1998 `[extrait]` ; Buss 1996 | Le degré gouverné par une puissance de p est connu pour les tiroirs surjectifs et les principes de comptage, pas pour XY = I. |

## Ce que le carnet savait déjà

**État de l'index.** `~/.cache/second-cerveau/pnp/manifeste.json` date du 16 décembre à 9 h 41. La dernière fiche modifiée date de 9 h 40 : l'index est à jour, et je ne l'ai pas reconstruit.

**Par le sens** (`mots_sens.py --index ~/.cache/second-cerveau/pnp "<question>" -k 10`) :

| Requête | Ce qu'elle a rendu |
|---|---|
| « indice de nilpotence d'une variable d'homogénéisation dans l'anneau quotient XY - sI » | Familles 047, 049, 381, 177, 062 ; le blocage « lire une séparation algébrique sur les bits » ; le masque idempotent ; le degré SOS des principes du rang ; la contraction pour 3-SAT ; la fiche de fond 43. Aucune ne traite de l'homogénéisation d'un certificat. |
| « principe des tiroirs homogène sans axiomes booléens degré du Nullstellensatz » | Le cadrage T2 (b) au rang 1, puis le degré SOS des principes du rang, le cycle 96, le cadrage T2, le principe du rang faible, la méthode polynomiale, le cadrage T1, les méta-mathématiques, « une borne qui tombe », la séparation des copies. Le principe des tiroirs y sert de cible de réduction, toujours avec axiomes booléens ou indicatrices. |
| « théorème de Lucas binomiaux modulo p et degré d'un certificat » | Le degré SOS des principes du rang, le cycle 96, la séparation des copies, la parité hors de AC⁰[p], le cercle de lampes, PCP, les familles 309 et 242, le cadrage T2 (b), les Mycielski. Aucune n'utilise Lucas pour un degré de certificat. |
| « Cayley-Hamilton en caractéristique p et trace de YX » | La fiche de fond 12, les familles 315, 207, 339, 294, 246, 180, 347, Poincaré, VP ≠ VNP. Rien. |
| « homogénéiser un système sans solution : la variable d'homogénéisation est nilpotente et son indice donne le degré du certificat » | Le cercle de lampes (« Le critère »), le cycle 96, la séparation des copies, le degré SOS, la partie multilinéaire, la séparation sur les bits, le certificat qui paie les recouvrements, la famille 372, le concept « Borner les ressources ». Rien sur l'homogénéisation d'un certificat. |
| « somme de deux nilpotents qui commutent en caractéristique p, blocs de Jordan d'un produit tensoriel, retenues en base p » | Familles 009, 266, 200, 193, 379, 381, 294, 299 ; fiche de fond 69 ; ETH spectrale. Rien. |
| « loi en chiffres base p pour un degré de certificat ou un indice de nilpotence » | Degré SOS, séparation des copies, cycle 96, cercle de lampes, dépôt DominicBreuker, recouvrements, « une borne qui tombe », familles 330 et 309, Mycielski. Rien. |

**Par les mots.**
- `memoire.py mots "nilpotence"` ne rend que des familles de veille sans rapport : 314, 255, 057, 302, 247, 381.
- `memoire.py mots "pigeons Nullstellensatz"` rend le cadrage T2, le principe du rang faible, les méta-mathématiques et la veille pequalnp du 6 décembre.
- `memoire.py mots "Lucas"` rend les familles 306, 242 et 274. La famille 242 cite Lucas 1878 pour un critère de parité binomiale, sans lien avec un degré.
- `memoire.py mots "Cayley-Hamilton"` : aucune fiche ne contient le mot.
- `memoire.py mots "Beame Riis"` : aucune fiche ne contient les deux noms.
- `memoire.py mots "comptage modulo"` rend la parité hors de AC⁰[p], le cadrage T2 (b), les Mycielski, la méthode polynomiale et des familles de veille.
- `rg -il` sur `fiches/` :
  - « homogénéis » rend des fiches où il s'agit de l'homogénéisation de Strassen pour les circuits, jamais de celle d'un certificat ;
  - « bloc(s) de Jordan », « Kummer », « retenue » : aucune fiche ne relie ces mots à un degré.
  - « Beame », « counting principle », « principe de comptage », « Lucas » : le cadrage T2 (b) est la seule fiche qui touche le sujet. Il note que le comptage modulo p est difficile sur un corps de caractéristique différente, d'après Buss 2001, et que le principe du rang tire son degré du principe des tiroirs fonctionnel.

**Lus en entier, ou dans les sections retenues** : le dossier du bibliothécaire, en entier ; dans le cadrage T2 (b), les sections « Questions et réponses » et « Degré » ; dans le principe du rang faible, les passages sur les tiroirs ; dans le cercle de lampes, la section « Le critère ».

**Registre bibliographique.** Il contient déjà Razborov 1998, Impagliazzo 1999, Alekhnovich 2003, Buss 1996 (comptage modulaire), Buss 1998 (designs, et induction), Beame 1998 (Beame et Riis), Lucas 1878, Galesi 2023, Kunisky 2026, Andrews 2022 et Garlík 2026a. Aucun n'a de fiche dédiée. Il ne contient aucune source sur l'homogénéisation du Nullstellensatz, sur les produits tensoriels de blocs de Jordan, sur les propriétés de Lefschetz ni sur Kummer.

**Bilan.** Le carnet n'avait aucun des mécanismes de C : ni l'indice de nilpotence, ni le produit tensoriel, ni la base p, ni Cayley–Hamilton. Il avait le cadre de réduction vers les tiroirs, par Galesi 2023, et le seuil p | n = N − 1 du lemme de la quadrique. Ce seuil est relu par le bibliothécaire dans le cas de deux termes, et c'est la même condition que celle de l'idée 5.

## 1. Réduction homogène : le degré vaut 2e

**Verdict : retrouvée, comme principe général.**

- **Source.** Sombra 1996 (arXiv:alg-geom/9610006), section 4, passage qui précède la proposition 4.33 `[lu, ar5iv]`. Pour g dans l'idéal (f₁, …, f_s), une représentation g = Σ gᵢ fᵢ avec deg(gᵢ fᵢ) ≤ D existe « si et seulement si » x₀^D·g̃ ∈ (f̃₁, …, f̃_s), où le tilde marque l'homogénéisé.
- **Traduction.** Avec g = 1, on a g̃ = 1. Le degré D_F est donc le plus petit D tel que x₀^D appartienne à l'idéal homogénéisé. `[Inférence]` On donne à s = x₀² le poids 2 : f̃_{ij} = (XY)_{ij} − δ_{ij} s. Comme D est pair (graduation de l'énoncé), D = 2e, où e est le plus petit entier tel que s^e appartienne à (XY − sI). C'est l'idée 1.
- **En complexité des preuves.** Buresh-Oppenheim 2002 `[résumé]` étudie l'homogénéisation des systèmes issus de tautologies. Elle préserve la taille des preuves PC, mais le degré peut croître fortement, et elle crée « un hybride » entre le Nullstellensatz et PC. Le lien « degré du Nullstellensatz = indice de x₀ » y est implicite. Je ne l'ai pas vérifié dans le texte.
- **Voisinage algébrique** `[de mémoire, et extrait]`. La fibre s = 0 de l'anneau F[X, Y, s]/(XY − sI) est la variété XY = 0, cas à deux matrices de la « variété des complexes » (Buchsbaum–Eisenbud). De Concini 1981 en a montré le caractère de Cohen–Macaulay en toute caractéristique. Aucune source ne regarde la famille XY = sI comme une déformation, ni l'indice de s.
- **Écart.** Le dictionnaire est classique. Ce qui est propre à C, c'est de lire le degré comme un indice de nilpotence, ce qui rend possibles les idées 3 et 4 (morphismes d'anneaux, produit tensoriel). Je n'ai trouvé aucune source qui borne un degré du Nullstellensatz par un morphisme vers une algèbre où la variable d'homogénéisation a un indice connu.

**Requêtes tapées.**
- « Nullstellensatz degree homogenization smallest d such that x_0^d belongs to homogenized ideal » : Sombra 1996, Buresh-Oppenheim 2002 (PDF, non ouvert), des bornes effectives générales.
- « "Homogenization and the polynomial calculus" Buresh-Oppenheim Clegg Impagliazzo Pitassi abstract » : notice et parution (Computational Complexity 11, 2002).
- « ideal generated by entries of XY generic matrices "variety of complexes" XY=0 characteristic free De Concini Strickland » : Yoshino 1984 et un article sur les idéaux de la forme I₁(XY), sans indice de nilpotence.
- Page ar5iv d'alg-geom/9610006, section 4 : énoncé relevé ci-dessus.
- Les notes de cours en ligne « Lecture 4 – Basic Structural Results » (Waterloo) traitent de l'homogénéisation des circuits seulement.

## 2. Transfert vers un principe des tiroirs homogène et non booléen

**Verdict : voisine.**

- **Le transfert lui-même est connu.** Galesi 2023, théorème 3.5, déjà relu par le bibliothécaire : par x_{i,k} = y_{i,k} = p_{i,k}, une réfutation de I(r, n) donne une réfutation du principe des tiroirs fonctionnel, « with or without the Boolean axioms ». D'où D_p(n) ≥ n/2 + 1 sur tout corps.
- **Le degré du principe des tiroirs.**
  - Razborov 1998 : degré PC ⌈n/2⌉ + 1 sur tout corps, pour PHPⁿ_m.
  - Impagliazzo 1999 `[résumé, ECCC TR97-042 lu]` en donne une preuve plus simple par comptage. Il donne aussi un **majorant égal « pour les corps de caractéristique assez grande »**, sans seuil explicite dans le résumé.
  - C'est le seul énoncé trouvé où le degré d'un principe des tiroirs est exact, et il dépend de la caractéristique. Il porte sur PC, pas sur le Nullstellensatz au sens de l'énoncé.
  - Alekhnovich 2003 étend ces méthodes à toute caractéristique `[extrait]`.
- **Le degré du Nullstellensatz du principe des tiroirs.** Il se minore par des designs : Beame et al. 1996 (« Lower bounds on Hilbert's Nullstellensatz… »), et Buss 1998 (designs « sur tout anneau », pour le principe du gardiennage de maison). Les pages consultées ne donnent pas de **valeur exacte** du degré du Nullstellensatz de PHPⁿ⁺¹ₙ. Un extrait de moteur attribue à des travaux antérieurs des designs de degré n/2 sur tout corps.
- **Écart.**
  - La forme de C n'est retrouvée nulle part : produits δ_ik δ_jk = 0, sommes r_i égales entre elles (forme homogène de « chaque pigeon a un trou »), aucun axiome booléen.
  - L'égalité qu'il conjecture n'est pas retrouvée : le degré de XY = I serait égal à celui de ce principe.
  - Le témoin « application [n] → [n + 1] » de valeur n! n'est pas retrouvé non plus.
  - `[Inférence]` La valeur n! est le dénominateur de la forme de Kunisky 2026 (§ 2 du dossier de littérature), c'est-à-dire le seuil de Maschke p > n. Le témoin de C est donc vraisemblablement la même moyenne sur S_n, vue côté tiroirs.

**Requêtes tapées.**
- « "Nullstellensatz" degree pigeonhole principle without Boolean axioms lower bound any field Razborov "polynomial calculus" functional » : Potechin et Zhang (taille des coefficients, pas le degré), Beame et al. 1996, coloriage. Rien sur l'absence d'axiomes booléens.
- « Razborov 1998 lower bounds polynomial calculus pigeonhole principle n/2+1 "any field" Boolean axioms omitted homogeneous pigeonhole Impagliazzo Pudlák Sgall » : ECCC TR97-042, Mikša et Nordström 2015 (extrait).
- « Nullstellensatz degree of the pigeonhole principle PHP^{n+1}_n exact value design Beame Riis 1998 "Nullstellensatz degree" » : aucune valeur exacte.
- « Beame Riis "More on the relative strength of counting principles" Nullstellensatz degree pigeonhole designs » : notice seulement.
- Pages lues : ECCC TR97-042 (résumé) ; page de Buss sur les designs.

## 3. Borne par blocs, minorant de type Lucas

**Verdict : voisine. La formule est retrouvée exactement, son usage pour un degré de certificat ne l'est pas.**

- **La formule est la plus grande part de Jordan d'un produit tensoriel modulaire.**
  - Glasby 2016 (J. Algebra 450, arXiv:1401.2748), lemme 9 (c) `[lu, ar5iv]`. Pour p > 0, la plus grande part de la partition de J_r ⊗ J_s vaut λ₁ = r + s − k, où k ≥ 1 est le plus petit entier tel que p ne divise pas C(r + s − 1 − k, r − 1).
  - La section 2 du même article ramène l'élément unipotent au nilpotent x + y + xy, et travaille sur F[x + y].
  - `[Inférence, contrôlé]` La quantité de C est 1 + max{k : C(k, i) ≢ 0 mod p pour un i ≤ e₁ − 1 avec k − i ≤ e₂ − 1}. C'est l'indice de nilpotence de x + y dans F[x, y]/(x^{e₁}, y^{e₂}), et elle coïncide avec le λ₁(e₁, e₂, p) de Glasby. J'ai comparé les deux formules pour p ∈ {2, 3, 5, 7} et 1 ≤ r, s < 40 : aucun désaccord.
  - Le critère de Glasby est plus économe : il suffit de tester i = e₁ − 1.
- **Le vocabulaire « sans retenue ».** C(k, i) ≢ 0 mod p si et seulement si l'addition i + (k − i) en base p se fait sans retenue. C'est le théorème de Kummer 1852, équivalent ici au théorème de Lucas 1878, déjà au registre.
- **Le même objet en algèbre commutative.** L'action de la multiplication par (x + y)^c sur k[x, y]/(x^a, y^b) est le sujet des propriétés de Lefschetz en caractéristique p.
  - Cook 2012 `[résumé]` relie les échecs de Lefschetz à la divisibilité d'un binomial par p.
  - Lundqvist 2019 `[résumé]` donne la classification complète de la propriété forte de Lefschetz des intersections complètes monomiales en caractéristique p.
  - Ces sources donnent le **rang** de (x + y)^c degré par degré, ce qui est plus fin que le seul indice de nilpotence.
- **Écart.**
  - Aucune source ne transporte cet indice vers un degré du Nullstellensatz.
  - Aucune ne construit un morphisme de F[X, Y, s]/(XY − sI) vers un produit tensoriel qui envoie s sur s₁ + s₂.
  - Le minorant de C n'est valide que si ce morphisme existe et si s₁^i ⊗ s₂^j reste non nul pour i < e₁ et j < e₂. Le second point vaut pour un produit tensoriel sur un corps. Le premier est à démontrer dans le cycle.

**Requêtes tapées.**
- « nilpotency index x+y in k[x,y]/(x^a,y^b) positive characteristic binomial coefficients Lefschetz » : Cook 2012, Nicklasson 2017, Lundqvist 2019 et une revue des propriétés de Lefschetz faible et forte.
- « largest Jordan block tensor product of Jordan blocks J_r ⊗ J_s prime characteristic formula base p » : Glasby 2015 et Glasby 2016, Iima et Iwamatsu, Norman.
- « Barry "Jordan partition" largest part tensor product Jordan blocks characteristic p formula nilpotent x+y » : Barry (périodicité, algorithme), sans formule close de λ₁ dans les extraits.
- « nilpotency index of the sum x_1+...+x_m in truncated polynomial ring characteristic p base p digits formula » : rien de direct.
- Pages lues : arXiv:1401.2748 (notice et ar5iv), arXiv:1403.4685, arXiv:1111.4979, arXiv:1604.06820 (notices).

## 4. Loi conjecturée en base p

**Verdict : non retrouvée.**

- **La loi.** e_p(n) = 1 + max{Σ c_j p^j : 0 ≤ c_j ≤ p − 1, Σ c_j (2p^j − 1) ≤ n}. `[Inférence]` Elle se lit comme un sac à dos en base p : un « chiffre » de rang j coûte 2p^j − 1 termes et rapporte p^j à l'indice. Des blocs de rangs distincts s'additionnent sans retenue, ce qui rejoint l'idée 3.
- **Aucune loi de cette forme** n'est trouvée pour un degré de certificat, un indice de nilpotence d'une variable d'homogénéisation ou la plus grande part de Jordan d'un produit de plusieurs blocs.
- **Analogies de forme, sans transfert.**
  - Nicolas 2012 (arXiv:1204.1036) `[extrait]` : l'ordre de nilpotence des opérateurs de Hecke sur les formes modulaires modulo 2 de niveau 1 est une fonction des chiffres binaires de l'exposant. C'est un autre exemple d'indice de nilpotence en caractéristique p régi par les chiffres, en théorie des nombres. Aucun lien de mécanisme n'est établi.
  - Krajíček 2000, théorème 4.1, relu par le bibliothécaire : à degré fixé, l'ensemble des n tels que D_p(n) ≤ t ne dépend, pour n grand, que de n modulo p^ν. `[Inférence]` La loi 4 est compatible avec ce cadre. Elle en est une forme explicite, que la théorie ne prédit pas.
- **Contrôles** `[Inférence]`, voir la section 7 : la loi redonne toute la table connue, et ne dépasse jamais le majorant de A pour n ≤ 30.

**Requêtes tapées.**
- « nilpotency index of the sum x_1+...+x_m in truncated polynomial ring characteristic p base p digits formula » : un article sur la nilpotence des algèbres de Hecke modulo p (PDF, non ouvert), Waring en caractéristique p, rien de direct.
- « Nicolas Serre "formes modulaires de niveau 1 en caractéristique 2" ordre de nilpotence T3 T5 code binaire » : Nicolas 2012, et des suites.
- Les recherches des sections 3 et 6 ne rendent pas non plus de loi en chiffres pour un degré.

## 5. Cayley–Hamilton sur YX : chute quand p divise n

**Verdict : voisine. Les ingrédients sont classiques, l'identité et la chute ne sont pas retrouvées.**

- **Ingrédients, tous valables sur un anneau commutatif quelconque** `[de mémoire]` :
  - Cayley–Hamilton ;
  - det(I + tXY) = det(I + tYX), donc σ_j(XY) = σ_j(YX) ;
  - E = YX vérifie E² − sE = Y(XY − sI)X.
- **`[Inférence]` Reconstitution de l'identité de C, à faire vérifier par les rôles suivants.**
  - Dans l'anneau quotient, E^k = s^{k−1}E pour k ≥ 1, et σ_j(E) = C(n + 1, j)·s^j.
  - Cayley–Hamilton pour la matrice n × n E donne Σ_{j<n} (−1)^j C(n + 1, j) s^{n−1}·E + (−1)^n (n + 1) s^n I = 0.
  - Comme Σ_{j=0}^{n−1} (−1)^j C(n + 1, j) = (−1)^{n−1}·n, on obtient n·s^{n−1}·E = (n + 1)·s^n·I. C'est l'identité de C, avec W = YX.
  - Si p | n, alors s^n = 0 dans l'anneau quotient, d'où e ≤ n et D_p(n) ≤ 2n.
- **Voisins.**
  - Galesi 2023, proposition 3.1 (relue par le bibliothécaire) : l'astuce de la trace, tr(AB) = tr(BA), réfute en degré 4 avec les axiomes d'inversibilité, si la caractéristique ne divise pas r′ − r. La caractéristique y nuit quand elle divise ; chez C, elle aide quand elle divise n.
  - Le lemme de la quadrique du cycle 96 : sa condition p | N − 1 = n est la même que celle de C. L'idée 5 en serait la version à n termes, par les σ_j au lieu de σ₂ seule.
  - De Vries 2025 (arXiv:2305.19850) `[résumé]` : les identités de Newton échouent en caractéristique p, mais les σ_j s'expriment comme fractions rationnelles des sommes de puissances sur tout anneau. Le passage de C évite les identités de Newton, ce qui explique qu'il vaille en caractéristique p.
  - Pour un idempotent en caractéristique p, Harman 2022 `[extrait, non vérifié]` définit une « trace p-adique » a ∈ ℤ_p, telle que certains invariants de E valent C(a, n). C'est une piste de lecture pour relier σ_j(E) = C(n + 1, j) aux chiffres de n + 1 en base p, sans transfert établi.
- **Écart.** Aucune source n'applique Cayley–Hamilton à YX pour borner un degré du Nullstellensatz, ni n'énonce la chute « p | n ⇒ D ≤ 2n ».

**Requêtes tapées.**
- « Cayley-Hamilton theorem Newton identities fail positive characteristic trace E^2 = sE idempotent trace rank mod p » : De Vries 2025, Harman 2022 (extrait), la page Wikipédia des identités de Newton.
- « Nullstellensatz degree "XY = I" matrix rank principle characteristic p lower bound degree depends on characteristic » (recherche étendue) : Garlík 2026a, Hakoniemi 2024, Kunisky 2026, Andrews 2022, sans résultat de degré dépendant de la caractéristique pour XY = I.
- Pages lues : les notices arXiv de De Vries 2025, Harman 2022, Garlík 2026a et Andrews 2022. Les résumés de Garlík 2026a et d'Andrews 2022 ne parlent ni de caractéristique, ni de Lucas, ni de nilpotence.

## 6. Borne de A : degré ≤ 2·m·p^T si n + 1 = m·p^T + c, avec 1 ≤ c < p^T

**Verdict : voisine. Le mécanisme, un degré gouverné par une puissance de p via les chiffres en base p, est connu pour les principes de comptage et les tiroirs surjectifs. La borne pour XY = I n'est pas retrouvée.**

- **Beame 1998** (Beame et Riis, « More on the relative strength of counting principles », déjà au registre) `[extrait, PDF non ouvert]`. Un extrait de moteur, tiré de la copie PDF de l'auteur, attribue à cet article un énoncé de la forme : si p est premier et p^ℓ ≤ N, le principe des tiroirs surjectif à N + p^ℓ pigeons et N trous a une réfutation du Nullstellensatz de degré p^{ℓ−1} sur 𝔽_p. L'exposant et les paramètres exacts sont à vérifier sur le texte. C'est la source PDF à demander en priorité.
- **Buss 1996** `[résumé, page de Buss lue]` : le degré du Nullstellensatz de Count_q sur ℤ_m est au moins N^{Ω(1)} quand q est un premier qui ne divise pas m. Le résumé ne dit rien du cas où les facteurs premiers de q divisent m, qui est celui des majorants de petit degré.
- **Buss 2001** `[résumé]` : bornes linéaires en degré PC pour Count_p sur un corps de caractéristique différente. C'est le sens « minorant » seulement.
- `[Inférence]` La borne de A a la forme attendue d'un tel mécanisme. C(N − s, c) modulo p ne dépend que des chiffres bas de N − s en base p (Lucas 1878). Une puissance p^T du pas fait donc apparaître des certificats de degré proportionnel à p^T et non à N. Aucune source ne l'écrit pour e_K(XY), ni pour une polarisation.
- **Écart.** Les sources voisines portent sur des systèmes booléens ou en indicatrices, avec des axiomes x² = x. Le système de l'énoncé n'en a aucun.

**Requêtes tapées.**
- « Count_q Nullstellensatz degree over Z_p q power of p Lucas binomial digits upper bound Beame Riis » : Lucas dans le Nullstellensatz effectif sur un corps fini (Nullstellensatz effectif sur un corps fini, minorant seulement), sans Beame et Riis.
- « modular counting principle Count_q Nullstellensatz refutation constant degree over Z_p when q is a power of p binomial coefficient digit » (recherche étendue) : l'extrait de Beame 1998 cité ci-dessus, Buss 1996, Buss et Pitassi 1998 (induction).
- « "onto" pigeonhole Nullstellensatz degree "p^{\ell-1}" OR "degree p^l" Beame Riis prime power pigeons holes difference » : rien de plus précis.
- « "Proof complexity in algebraic systems and bounded depth Frege systems with modular counting" abstract Nullstellensatz degree Count » : page de Buss lue.
- « Buss Pitassi "Good degree bounds on Nullstellensatz refutations of the induction principle" abstract » : bornes logarithmiques pour le principe d'induction, sans rapport direct.
- Page lue : la page de Buss sur les écarts linéaires (Buss 2001).

## 7. Contrôles de cohérence entre les idées `[Inférence]`

Ce sont des contrôles de lecture, pas des résultats du cycle. Script personnel dans le dossier temporaire de la session, arithmétique entière.

- **La loi 4 contre la table connue.** Elle donne 2e = 4, 6, 8 pour p = 2 et n = 2, 3, 4 ; 6, 6, 6 pour p = 3 et n = 2, 3, 4 ; 8 et 10 pour p ∈ {5, 7} et n = 3, 4. C'est la table du cycle 96 et du § 5 du dossier de littérature.
- **La loi 4 contre le majorant de A.** Pour p ∈ {2, 3, 5} et 1 ≤ n ≤ 30, 2·e_p(n) ≤ 2·m·p^T dans tous les cas. Les deux coïncident sur des plages, par exemple p = 5 et 4 ≤ n ≤ 8 (valeur 10), ou p = 3 et 12 ≤ n ≤ 16 (valeur 18).
- **Valeurs prédites par la loi 4 pour les cases ouvertes** :
  - 𝔽₂ : 8 pour n = 5 et n = 6 ;
  - 𝔽₃ : 8 pour n = 5, 10 pour n = 6 ;
  - 𝔽₅ : 10 pour n = 5 et n = 6.
  Ce sont des prédictions de la conjecture, rien de plus.
- **L'idée 5 et la case 𝔽₅, n = 5.** Si l'identité de C tient, D₅(5) ≤ 10. Avec la monotonie et D₅(4) = 10, établies dans le dossier de littérature, on aurait D₅(5) = 10. C'est le cas (a) « chute à n = p » qui y restait ouvert. Même raisonnement pour 𝔽₃, n = 3 et 6, et pour 𝔽₂, n = 2 et 4.

## Verdict global

Verdict — non retrouvée après la seconde recherche

**Précision par partie.**
- *Retrouvé.* Le dictionnaire de l'idée 1, chez Sombra 1996. Le cœur combinatoire de l'idée 3, qui est le lemme 9 (c) de Glasby 2016.
- *Voisin.* Le transfert vers les tiroirs de l'idée 2, chez Galesi 2023. Les ingrédients de l'idée 5. Le mécanisme « degré gouverné par une puissance de p » de la borne de A, chez Beame 1998, en extrait seulement.
- *Non retrouvé, dans le carnet comme dans les sources.*
  - La lecture du degré comme indice de nilpotence, utilisée pour transporter un minorant par un morphisme vers un produit tensoriel.
  - La loi 4.
  - L'identité n·s^{n−1}·YX = (n + 1)·s^n·I et la chute D_p(n) ≤ 2n pour p | n.
  - La borne 2·m·p^T.

Test — L'idée vaut ce que valent quatre contrôles. (1) Le contradicteur refait à la main la déduction de l'idée 5, Cayley–Hamilton appliqué à YX dans F[X, Y, s]/(XY − sI). Il en extrait un certificat explicite de degré 2n pour p | n, puis le vérifie en arithmétique exacte sur I₄ et 𝔽₃ (attendu : 6) et sur I₆ et 𝔽₅ (attendu : 10). (2) Le démonstrateur écrit le morphisme de l'idée 3, avec les matrices qui envoient s sur s₁ + s₂, et vérifie que s₁^i ⊗ s₂^j ne s'annule pas pour i < e₁ et j < e₂. Sans ce morphisme, la borne par blocs n'est qu'un calcul sur Glasby 2016. (3) La loi 4 prédit 8 pour 𝔽₃ et n = 5, et 10 pour 𝔽₃ et n = 6. Une valeur calculée différente la réfute. (4) Si la borne de A est démontrée, la loi 4 doit rester sous elle pour tout n, ce qui est contrôlé ici jusqu'à n = 30 pour p ≤ 5. La valeur de l'idée tombe si (1) échoue, car c'est le seul mécanisme de chute à n termes trouvé.

## Sources PDF à demander

Aucune n'est indispensable à une déduction. Par ordre d'utilité :
1. **Beame 1998** (copie de l'auteur, homes.cs.washington.edu, PDF) : l'énoncé exact du majorant en p^{ℓ−1} pour les tiroirs surjectifs, et sa preuve. C'est l'antécédent le plus proche de la borne de A.
2. **Buss 1996** (Computational Complexity 6) : la partie sur les designs et les cas où q et m partagent un facteur premier.
3. **Buresh-Oppenheim 2002** : l'énoncé exact du lien entre homogénéisation et degré du Nullstellensatz.
4. **Nicolas 2012** (arXiv, PDF) : la définition des codes n₃ et n₅, pour juger si l'analogie avec la loi 4 dépasse la forme.

## Table des références

| Clé | Auteurs | Année | Titre | Lieu | Identifiants | Statut |
|---|---|---|---|---|---|---|
| Sombra 1996 | M. Sombra | 1996 | Bounds for the Hilbert function of polynomial ideals and for the degrees in the Nullstellensatz | prépublication (parution dans J. Pure Appl. Algebra, à vérifier) | arXiv:alg-geom/9610006 | lu en partie (§ 4, ar5iv) |
| Buresh-Oppenheim 2002 | J. Buresh-Oppenheim, M. Clegg, R. Impagliazzo, T. Pitassi | 2002 | Homogenization and the polynomial calculus | Computational Complexity 11 | doi:10.1007/s00037-002-0171-6 | résumé |
| De Concini 1981 | C. De Concini, E. Strickland | 1981 | On the variety of complexes | Advances in Math. 41 | — | de mémoire, via Yoshino 1984 |
| Yoshino 1984 | Y. Yoshino | 1984 | Some results on the variety of complexes | Nagoya Math. J. 93 | — | extrait |
| Galesi 2023 | N. Galesi, J. A. Grochow, T. Pitassi, A. She | 2023 | On the algebraic proof complexity of Tensor Isomorphism | CCC 2023 | arXiv:2305.19320 | au registre ; relu par le bibliothécaire |
| Razborov 1998 | A. A. Razborov | 1998 | Lower bounds for the polynomial calculus | Computational Complexity 7 | — | au registre ; non lu |
| Impagliazzo 1999 | R. Impagliazzo, P. Pudlák, J. Sgall | 1999 | Lower bounds for the polynomial calculus and the Gröbner basis algorithm | Computational Complexity 8 | ECCC TR97-042 | au registre ; résumé lu |
| Alekhnovich 2003 | M. Alekhnovich, A. Razborov | 2003 | Lower bounds for polynomial calculus: non-binomial case | — | — | au registre ; extrait |
| Buss 1998 | S. R. Buss | 1998 | Lower bounds on Nullstellensatz proofs via designs | DIMACS 39 | — | au registre ; page d'auteur lue |
| Kunisky 2026 | D. Kunisky, X. Yu | 2026 | The sum-of-squares complexity of linear-algebraic principles | prépublication | arXiv:2611.05250 | au registre |
| Glasby 2016 | S. P. Glasby, C. E. Praeger, B. Xia | 2016 | Decomposing modular tensor products, and periodicity of « Jordan partitions » | J. Algebra 450 | arXiv:1401.2748 | lu en partie (lemme 9, § 2, ar5iv) |
| Glasby 2015 | S. P. Glasby, C. E. Praeger, B. Xia | 2015 | Decomposing modular tensor products: « Jordan partitions », their parts and p-parts | Israel J. Math. 209 | arXiv:1403.4685 | résumé |
| Cook 2012 | D. Cook II | 2012 | The Lefschetz properties of monomial complete intersections in positive characteristic | J. Algebra 369 | arXiv:1111.4979, doi:10.1016/j.jalgebra.2012.07.015 | résumé |
| Lundqvist 2019 | S. Lundqvist, L. Nicklasson | 2019 | On the structure of monomial complete intersections in positive characteristic | J. Algebra 521 | arXiv:1604.06820, doi:10.1016/j.jalgebra.2018.11.024 | résumé |
| Nicklasson 2017 | L. Nicklasson | 2017 | The strong Lefschetz property of monomial complete intersections in two variables | Collect. Math. | arXiv:1703.07970, doi:10.1007/s13348-017-0209-3 | titre et extraits |
| Kummer 1852 | E. E. Kummer | 1852 | Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen | J. reine angew. Math. 44 | — | de mémoire |
| Lucas 1878 | É. Lucas | 1878 | Sur les congruences des nombres eulériens… | — | — | au registre |
| Nicolas 2012 | J.-L. Nicolas, J.-P. Serre | 2012 | Formes modulaires modulo 2 : l'ordre de nilpotence des opérateurs de Hecke | C. R. Acad. Sci. Paris 350 | arXiv:1204.1036 | extrait |
| Krajíček 2000 | J. Krajíček | 2000 | Uniform families of polynomial equations over a finite field… | Proc. London Math. Soc. 81 | — | au registre ; relu par le bibliothécaire |
| De Vries 2025 | S. de Vries | 2025 | On Newton's identities in positive characteristic | J. Algebra 668 | arXiv:2305.19850, doi:10.1016/j.jalgebra.2025.01.010 | résumé |
| Harman 2022 | N. Harman, A. Snowden | 2022 | Oligomorphic groups and tensor categories | prépublication | arXiv:2204.04526 | résumé ; extrait non vérifié pour la trace p-adique |
| Beame 1998 | P. Beame, S. Riis | 1998 | More on the relative strength of counting principles | DIMACS 39 | — | au registre ; extrait seulement |
| Buss 1996 | S. Buss, R. Impagliazzo, J. Krajíček, P. Pudlák, A. Razborov, J. Sgall | 1996 | Proof complexity in algebraic systems and bounded depth Frege systems with modular counting | Computational Complexity 6 | — | au registre ; résumé lu |
| Buss 2001 | S. R. Buss, D. Grigoriev, R. Impagliazzo, T. Pitassi | 2001 | Linear gaps between degrees for the polynomial calculus modulo distinct primes | JCSS 62 | — | au registre ; résumé lu |
| Garlík 2026a | M. Garlík, S. Gryaznov, H. Ren, I. Tzameret | 2026 | The Weak Rank Principle: Lower Bounds and Applications | prépublication | arXiv:2608.08760 | au registre ; résumé |
| Andrews 2022 | R. Andrews, M. A. Forbes | 2022 | Ideals, determinants, and straightening | STOC 2022 | — | au registre ; résumé |
| Hakoniemi 2024 | T. Hakoniemi, N. Limaye, I. Tzameret | 2024 | Functional lower bounds in algebraic proofs: symmetry, lifting, and barriers | prépublication | arXiv:2412.20114 | au registre ; titre seulement |
