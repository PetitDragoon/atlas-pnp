# CYC-0088 · Sources du bibliothécaire : ce que la branche de rejeu lit du circuit supposé

Bibliothécaire (phase 2), Claude Opus 5.5, 7 décembre 2026. Énoncé figé lu : `laboratoire/01_PROBLEM/cycle-0088/spec.md`. Notes de la direction non lues. Aucun rapport d'exploration lu.

Source fixée : `laboratoire/02_LITERATURE/veille-vp-vnp/sources-openai/Paper.tex` (révision 3344da59, 1317 lignes). Les numéros de ligne renvoient à cette copie.

## Ce que le carnet savait déjà

Index par le sens : `~/.cache/second-cerveau/pnp/manifeste.json` daté du 7 décembre, 0 h 27. Une seule fiche est plus récente (11 h 36, blocage « accélérer 3-SAT »), sans rapport avec ce cycle. L'index n'a donc pas été reconstruit.

**Requêtes par les mots** (`python3 -B memoire.py mots …`) :

- `"VP VNP rejeu étirement"` : une fiche, la résolution VP ≠ VNP par la géométrie métrique.
- `"circuit fonctionnel cube booléen"` : le blocage de la partie multilinéaire et le blocage « lire une séparation algébrique sur les bits » (6 décembre).
- `"multilinéarisation idéal"` : le blocage du 6 décembre seulement.

**Requêtes par le sens** (`mots_sens.py --index ~/.cache/second-cerveau/pnp … -k 10`) :

1. « La preuve de VP différent de VNP par étirement tient-elle pour des circuits qui ne calculent le polynôme que sur le cube booléen ? » Le premier rang est la fiche 12, suivie de « deux preuves par la méthode », du blocage du 6 décembre, du blocage de la partie multilinéaire et de la résolution VP ≠ VNP. Viennent ensuite les fiches 05 et « formes de P contre NP », les veilles OpenAI 108 et 379, puis le panorama.
2. « Borne inférieure fonctionnelle contre borne syntaxique pour les circuits arithmétiques » : le blocage multilinéaire arrive au rang 1, puis le blocage du 6 décembre, la méthode de magnification, les formes de P contre NP et la résolution de Williams. Suivent les fiches 15 et 07, le concept « borner les ressources », la fiche 08 et la veille « barrière de localité ».
3. « Quelles informations du circuit supposé l'argument de rejeu et de réduction modulo p utilise-t-il ? » Rang 1 : fiche 07 (magnification). Puis la parité hors de AC⁰[p], le blocage du 6 décembre, les transferts entre cycles, le dépôt Breuker, « deux preuves », les cases de pequalnp, le concept « limite de méthode », la méthode polynomiale et la fiche 38. Aucune fiche ne répond directement à la question.
4. « Multilinéarisation d'un circuit modulo l'idéal des x au carré moins x » : le blocage multilinéaire arrive au rang 1, puis le blocage du 6 décembre et la parité hors de AC⁰[p]. Suivent les veilles OpenAI 003, 205, 200, 020, 253 et 218, puis la résolution VP ≠ VNP.

**Lus en entier** : la fiche 12, « deux preuves de VP ≠ VNP par la méthode », la résolution VP ≠ VNP par la géométrie métrique, le blocage de la partie multilinéaire, le blocage du 6 décembre « lire une séparation algébrique sur les bits », la lecture du manuscrit d'OpenAI (`veille-vp-vnp/lecture-openai.md`) et les sources du cycle 81 (`CYC-0081-sources.md`).

**Ce que le carnet savait :**

1. Le degré du circuit ne compte pas. L'homogénéisation de Strassen (Bürgisser 2024, proposition 2.2) extrait la composante de degré n en taille O(s·n²) (cycle 81). L'obstacle est l'idéal I = (Z² − Z) (blocage de la partie multilinéaire).
2. La composante de degré n d'un élément de I est arbitraire : tout monôme de degré n en est une, et c'est encore vrai pour Iᵐ dès que m ≤ n (constat 1 du 6 décembre, `[Inférence]` de la direction de route, non relu).
3. Un relèvement générique de coût polynomial jusqu'à l'ordre n + 1 contredirait VP ≠ VNP (constat 2 du 6 décembre). La forme forte de ce constat est connue : Hrubeš 2016.
4. Les cycles 81 et la lecture d'OpenAI pensaient que le rejeu « suppose le degré n » (lecture d'OpenAI, § 4, étape 5). Le cycle 81 a corrigé : c'est le degré visé n, jamais celui du circuit, qui pilote les coûts. Sa table des lignes où n intervient (l. 72 à 1301) reste valable et sert ici.
5. Une relecture qui ne consulterait que des valeurs du circuit sur le cube, ou celles de son extension de faible degré, algébriserait (`[Inférence]` du 6 décembre, sur Aaronson et Wigderson 2009 confirmé par Chen, Hu et Ren 2025). Le cycle doit donc nommer l'étape qui lit la structure.
6. Le carnet n'avait pas fait la carte de §§ 3–9 étape par étape, ni séparé les données lues en valeurs, valeurs hors du cube et structure. C'est l'objet de la section suivante.

## Lieux du circuit supposé dans §§ 3–9

Sortes : (V) valeurs en des points de {0,1}^(2n) ; (E) valeurs en des points non booléens ; (S) données formelles ou de structure. « Format » désigne l'application d'analyse universelle Y(X) des l. 289–299. Elle ne dépend que de M et de n et est la même pour tous les circuits de taille M. Le circuit supposé y figure comme un point de paramètres (ou une limite de tels points). Cette section ne juge pas la survie au cas fonctionnel.

| # | Lignes | Étape | Ce qui est lu du circuit supposé | Sorte | Caractéristique |
|---|---|---|---|---|---|
| 1 | 70–73, 282–287 | Th. 1.1 et th. 3.1 (hypothèse) | Existence d'un circuit de bord de taille ≤ 2^(n^σ) dont la composante de degré n approche f_n (« approximation en degré n seulement », l. 72) | S : taille, composante homogène de degré n, limite de coefficients | énoncé pour toute caractéristique fixée |
| 2 | 289–299 | Application d'analyse Y(X) | Le circuit est placé dans le format. On prend ses composantes homogènes positives (l. 295), dont celle de degré n, et ses portes, son câblage et ses constantes deviennent des paramètres a ∈ 𝔸^h, avec Y(a) = coefficients de cette composante. Le degré en paramètres vaut 2n − 1 (arbres ordonnés à n feuilles, l. 297–298). | S : portes, câblage, constantes, composante de degré n, degré | aucune |
| 3 | 301–307 | Choix des échelles | Taille M = 2^⌈n^σ⌉ seulement. Le raccourcissement est réduit dans un corps fini, hors d'un ensemble fini de premiers en caractéristique 0. | S : taille | caractéristique 0 : premiers exclus |
| 4 | 308 | Vecteur c | Rien du circuit : c est le vecteur des coefficients de f_n. On note que c_x = f_n(e_x), valeur de la cible au point booléen « une position par bloc » | (cible, pas le circuit) | aucune |
| 5 | 310–323 | Lemme de rejeu 3.2 (énoncé) | L'énoncé ne contient aucun circuit. Il quantifie sur toutes les matrices W_μ calculables par comptage modulo p avec poly(M) bits de conseil et ne lit que le format Y (degré 2n − 1, degré de F ≤ L/(2n)) et c | S : format seulement | p premier de poly(M) bits |
| 6 | 328–337 | Lemme du bord 3.3 | **Seule entrée du circuit comme hypothèse** : c appartient à l'adhérence de l'image de Y, en caractéristique fixée. On en tire Ω ≠ 0 et des W_μ tels que (Σ_μ [X^μ]G(Y(X)) W_μ) Ω = G(c) Ω pour tout G de degré ≤ L/(2n). | S | en caractéristique p, ce p ; en caractéristique 0, un p hors d'une liste finie |
| 7 | 339–341 | Remarque, cas exact | Si c = Y(a) dans un petit corps premier, les poids sont les scalaires a^μ, c'est-à-dire les constantes du circuit | S : constantes | corps premier |
| 8 | 343–347 | Preuve du th. 3.1 | Circuit le long d'une suite non bornée de n. On combine 3.3 et 3.2 et l'on obtient e_∗Ω = 0. | S (via 6) | — |
| 9 | 352–354 | Table homogène T_X | T_X(Z) = Σ_ν Y_ν(X) Z^ν, avec d = 2n − 1. Les normes ℓ¹ des coefficients se bornent en comptant les analyses. | S : format | aucune |
| 10 | 377–406 | Lemme 4.1 (premier modeste) | Appartenance de c à l'adhérence de Y(𝔸^h), transportée de ℚ̄ à 𝔽̄_p. Le degré de l'adhérence vaut au plus D = d^h. On utilise la matrice des coefficients de Y(X)^η, Cramer et Hadamard. | S | caractéristique 0 seulement ; en caractéristique p on garde p (l. 408–409), donc p = 2 sur 𝔽₂ |
| 11 | 433–452 | Prop. 4.2 : fibre et point | On prend la fibre au-dessus de c dans l'adhérence du graphe de Y et l'on y fixe un point P, éventuellement à l'infini des paramètres : c'est le circuit de bord. Des hyperplans ℓ_j l'isolent, avec des degrés ≤ (h+1)(d+1)^h. | S | tout corps algébriquement clos |
| 12 | 454–465 | Formes D_a | D_a = Σ_ν a^(e(ν))(y_ν − c_ν) + Σ_j a^(B+j) ℓ_j(z). Elles lisent toutes les coordonnées y_ν, c'est-à-dire tous les coefficients de la composante de degré n, face à c. | S | — |
| 13 | 467–503 | Déformation, courbe, place | Choix de v, puis jacobien inversible. La courbe passe par P et a une place au-dessus de t = 0 où chaque Y_ν est régulier de valeur c_ν. Les paramètres X peuvent y avoir des pôles. | S | corps parfait 𝒦 = 𝔽̄_p |
| 14 | 505–515 | Équations g_i(X, t) | Équations écrites dans les paramètres d'origine, de degré ≤ d + 2. La courbe a un degré ≤ (d+2)^h, et dt engendre les différentielles. | S : degré | — |
| 15 | 517–530 | Évaluateurs des g_i | Σ_ν a^(e(ν)) Y_ν(X) = T_X(a^((n+1)^0), …, a^((n+1)^(2n−1))). On évalue le circuit homogène paramétré en un point non booléen (substitution de Kronecker). Les décalages Σ_ν a^(e(ν)) c_ν, les ℓ_j et v sont des conseils. | E et S | sur E, extension de 𝔽_p |
| 16 | 535–557 | Lemme 5.1 (broches de résidus) | A = F(Y(X)) est régulier sur la branche, de valeur F(c). Ω et W_(a,μ) sont construits à partir de la branche passant par P. | S | 𝔽_p |
| 17 | 561–567 | Principe | A^q − z s'annule à l'ordre q en la place. On y lit la valeur z = F(c) des coordonnées de Y. | S | p-puissances q |
| 18 | 571–584 | Coordonnées de la courbe | x, J = det(∂g_i/∂X_j) et η₀ = dt/J dépendent de la branche | S (via les g_i) | — |
| 19 | 596–638 | Lemme 5.2 (Cartier) | Identité formelle sur f·Π g_i^(q−1) : le circuit n'intervient qu'à travers les g_i | S (via les g_i) | caractéristique p > 0 requise |
| 20 | 642–663 | Boîte de tests | H = 4(L + S + 2). Les ordres de pôles sont ≤ eD avec D ≤ Π deg g_i. | S : degrés | — |
| 21 | 665–684 | Vecteur Ω | Ω(b, f) = ℓ(b f(x, t) η₀). On montre qu'une de ses entrées est non nulle, ce qui ne dépend que de la branche. | S | trace sur 𝔽_p |
| 22 | 686–723 | Entrées des W | Coefficients de V = b f Π g_i^(q−1), obtenus par Σ_z V(z) z^(−j) sur ((E′)^×)^(h+1). On évalue les g_i, donc T_X aux points de Kronecker, en des points d'un corps fini, avec des chemins de comptage modulo p. | E et S | modulo p |
| 23 | 731–747 | § 6, le grand réseau | Exécution vive : la table c_x (la cible). Exécution « primée » : Y(X) en chaque processeur. Le circuit n'est donc pas substitué tel quel : c'est le format, à paramètres symboliques, qui l'est. | S : format | — |
| 24 | 749–758 | Branche de rejeu | Elle somme sur les broches primées et sur les analyses, avec les poids W_μ selon le total des paramètres utilisés. Algorithme par lots en Õ(rn). | S (et W, ligne 22) | modulo p |
| 25 | 842–852 | Champs et conseil | Broches de longueur poly(M). Un conseil volumineux, dont les algorithmes d'entrées de W, est distribué dans les littéraux. | S : taille | — |
| 26 | 854–868 | Algorithme par lots | Vecteur d'exposants de degré total r(2n − 1). On vérifie une analyse ordonnée par emplacement, puis ses feuilles, et l'on agrège l'histogramme des paramètres. Palettes de taille poly(M). Une analyse coûte Õ(n). | S : degré n des arbres, taille M | aucune |
| 27 | 870–880 | Compilation des RAM primées | Les validateurs primés sont des boîtes ; on ne lit que le format | S : format | — |
| 28 | 884–885, 1056–1095 | § 7, empilement | Rien : le texte dit que le lemme d'époque « ne dépend pas des fonctions dans les boîtes ». Seules les tailles servent (t des RAM primées, champs de broches, listes d'exposants l. 1084). | — | — |
| 29 | 1097–1181 | § 8, liens extérieurs | Rien : gadgets fixes de raccourcissement et de paquets, couleurs = entrées de ces gadgets | — | tables intégrales, toute caractéristique |
| 30 | 1189–1223 | § 9, registre | La marque ∗, les données de corps et de spécialisation et les programmes d'entrées de W forment poly(M) bits de conseil | S : taille, branche | — |
| 31 | 1198–1202 | Branche de rejeu du registre | Index I de broche primée et exposants proposés par équipe | S : format | — |
| 32 | 1242–1246 | Données initiales | O(Rrn^0,2 + R·poly(M)) bits | S : taille | — |
| 33 | 1259–1269 | Poids final | π(λ)·(W_μ)_(I,H) est inséré comme multiplicité modulo p par la procédure de chemins des entrées de W | E et S (via la ligne 22) | modulo p |
| 34 | 1276–1293 | Identité comptable | ([X^μ] F_I(Y(X)))·(W_μ)_(I,H), avec degré Rr ≤ L/(2n) | S : degré 2n − 1 du format | — |

Hors de la chaîne §§ 3–9, mais du même ordre : l. 96–97 (corollaire 1.2 : « first homogenize »), l. 246 et 253–259 (§ 2.1 : homogénéiser, puis composante multilinéaire par groupes), l. 1312–1313 (clique : « projection after homogenization »). Ces lignes lisent toutes des données de sorte S.

**Ce que la carte montre, sans verdict :**

- Le circuit supposé n'entre comme hypothèse qu'à un seul endroit : l'appartenance de c à l'adhérence de l'image du format (lignes 1, 2, 6 et 10). Tout le reste lit soit le format universel Y, fixé par M et n, soit des données tirées de la branche passant par le point P : hyperplans, v, Ω, W, conseils.
- Aucune étape ne lit de valeur du circuit en un point de {0,1}^(2n) (sorte V). Les seuls points d'évaluation sont non booléens : points de Kronecker et points d'un corps fini (lignes 15 et 22). Les valeurs booléennes qui apparaissent, c_x = f_n(e_x), sont celles de la cible, dans l'exécution vive.
- La composante homogène de degré n est lue à la ligne 2. Le degré 2n − 1 du format pilote les coûts aux lignes 26 et 34 (et l. 1292).

## Le théorème connu le plus général

Aucun travail publié n'analyse la branche d'étirement d'OpenAI (novembre 2026) face à des circuits fonctionnels. La recherche web ne trouve que des articles de presse, et le carnet rien. Le résultat publié le plus général qui donne une partie de la réponse est le suivant.

**Hrubeš 2016** (ECCC TR15-067, avril 2015 ; ACM Transactions on Computation Theory 9(1), 2016, doi:10.1145/2940323), `[résumé seulement]`. Pour f : {0,1}^N → {0,1}, on note f̂ l'unique polynôme multilinéaire qui coïncide avec f sur le cube. Si VP ≠ VNP, il existe une fonction f calculable en temps polynomial telle que f̂ exige des circuits arithmétiques de taille superpolynomiale. On peut prendre pour f une 2-CNF monotone ou un produit de fonctions affines, et l'énoncé vaut sur tout corps, caractéristique 2 comprise.

Il s'appuie sur deux énoncés complémentaires :

- **Bürgisser 2024** (arXiv 2406.06217v1), `[lu]` (version HTML). La proposition 2.2 homogénéise : un circuit de taille s donne toutes ses composantes homogènes de degré ≤ d en taille O(sd²). La définition 4.4 introduit VP_nb, la taille polynomiale sans borne de degré ni de taille des coefficients. Selon la remarque 4.5, VP_nb et VNP_nb sur 𝔽₂ sont les versions non uniformes de P/poly et ⊕P/poly ; le texte ne dit pas s'il parle de fonctions ou de polynômes formels. Le théorème 4.8, attribué à Malod, établit qu'en caractéristique p, VP = VNP équivaut à VP_nb = VNP_nb, et sa preuve utilise l'homogénéisation.
- **Forbes, Kumar et Saptharishi 2016** (arXiv 1605.04207v1, CCC 2016), `[lu par extraits]` (ar5iv). La définition 1.2 et l'observation 1.5 sont les suivantes : calculer fonctionnellement, c'est coïncider sur le cube, et deux polynômes multilinéaires qui coïncident sur le cube sont égaux. Les bornes fonctionnelles obtenues sont exponentielles pour le ΣΠΣ homogène et pour le ΣΠΣΠ homogène de degré individuel borné. Elles reposent sur la « dimension d'évaluation décalée », une mesure qui ne dépend que des valeurs sur des sous-cubes (lemme 4.3). L'exemple du § 1.2.1 compare (Σx_i)^n, dont les dérivées engendrent un espace de dimension ≤ n, à sa réduction modulo I, qui en engendre un de dimension ≥ 2^n. Lemme 1.3 : une borne fonctionnelle assez forte pour le permanent en profondeur 4 donnerait #P ≠ ACC⁰. Grigoriev et Razborov 2000 obtiennent dans le même esprit une borne exponentielle en profondeur 3 dans l'algèbre des fonctions 𝔽_q^N → 𝔽_q, ce qui donne le cube pour q = 2 (`[résumé seulement]`, par sources secondaires).

## Hypothèses et traduction

| Hypothèse de la source | Traduction dans le modèle du cycle |
|---|---|
| Hrubeš : f calculable en temps polynomial | f a un circuit **fonctionnel** de taille polynomiale sur tout corps : on arithmétise les portes booléennes, ce qui donne un polynôme [C] ≡ f̂ modulo I. Cette traduction est standard, `[Inférence]`. |
| Hrubeš : f̂ hors de VP | Aucun circuit **syntaxique** de taille polynomiale n'a f̂ pour polynôme. Par Bürgisser 2024, prop. 2.2, la composante de degré deg f̂ de tout circuit de taille polynomiale diffère aussi de celle de f̂. |
| Hrubeš : hypothèse VP ≠ VNP | Annoncée par OpenAI (th. 1.1) et par Anthropic, non vérifiée par un mathématicien. On la prend comme acquise, selon le périmètre de l'énoncé. |
| Bürgisser, prop. 2.2 : taille s, degré quelconque | Le circuit fonctionnel C de taille s donne hom_n([C]) en taille O(sn²). C'est l'acquis du carnet. |
| Bürgisser, rem. 4.5 et th. 4.8 sur 𝔽₂ | Sur 𝔽₂, un circuit fonctionnel de f_n est un circuit booléen de la fonction Z ↦ f_n(Z) mod 2, à un facteur polynomial près. C'est une fonction de comptage modulo 2 (du type ⊕P), pas un problème de NP. |
| FKS, lemme 4.3 | Une mesure qui ne lit que des valeurs sur des sous-cubes est invariante modulo I. C'est le seul gabarit publié de borne fonctionnelle, et il est limité à la profondeur 3 ou 4. |

## Déduction ou première implication manquante

**Cas syntaxique : la déduction est complète.** Soit un circuit C de taille s, de degré quelconque, tel que hom_n([C]) = f_n. La prop. 2.2 de Bürgisser 2024 donne un circuit homogène de taille O(sn²) pour f_n. Le format des l. 289–296 l'absorbe, ce qui donne c ∈ Y(𝔸^h), et l'on est dans l'hypothèse du lemme 3.3 (ligne 6 de la carte). Le reste de la preuve est annoncé correct.

**Cas fonctionnel : première implication qui manque.** Partons de C ≡ f_n modulo I, avec |C| = s. L'homogénéisation donne encore c′ := coefficients de hom_n([C]) ∈ Y(𝔸^h) pour M = O(sn²). Mais c′ = c + hom_n(Σ_i (Z_i² − Z_i) Q_i). D'après le constat 1 du carnet, hom_n(I) contient tout polynôme homogène de degré n. Un témoin à la forme de l'énoncé : C′ = C + (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0) coïncide avec f_n sur le cube, et sa composante de degré n vaut f_n − Z_(1,0)Z_(2,0)⋯Z_(n,0), ce qui change la coordonnée c_(0…0).

La première implication non justifiée, dans l'ordre logique de la preuve, est donc l'hypothèse du lemme 3.3 (l. 329–330, alimentée par les l. 289–296) :

> (H) s'il existe un circuit fonctionnel de taille s pour f_n, alors c ∈ adhérence de Y_(M′)(𝔸^h) pour une taille M′ ≤ 2^(n^σ).

`[Inférence]` Le budget toléré est large : le théorème d'étirement n'exclut que les tailles syntaxiques ≤ 2^(n^σ). (H) demanderait donc seulement une conversion « fonctionnel vers syntaxique » propre à f_n, avec une perte jusqu'à 2^(n^σ).

**Ce que la littérature dit de (H) :**

- Sous sa forme générique, valable pour toute cible, (H) est fausse dès la perte polynomiale. C'est le théorème de Hrubeš 2016 sous VP ≠ VNP, et le constat 2 du carnet le retrouve. Hrubeš ne donne qu'une perte superpolynomiale. Il n'exclut donc pas une conversion générique avec une perte de l'ordre de 2^(n^σ) ; aucune source examinée ne la donne non plus.
- Pour la cible f_n elle-même, aucun résultat n'est trouvé, ni pour ni contre.
- `[Inférence]` Sur 𝔽₂, (H) jointe au théorème d'étirement donnerait, dans la branche avec raccourcissement, une borne de circuits booléens en 2^(n^(σ′)) pour la fonction f_n mod 2, qui est du type ⊕P. Par Aaronson et Wigderson 2009 (⊕P^Ã ⊆ P^A/poly pour un oracle A et une extension Ã de faible degré, forme reprise par le carnet le 6 décembre), une telle borne n'algébrise pas. La chaîne (H) + rejeu doit donc contenir une étape non algébrisante. Seules les données de sorte S des lignes 2 et 26 sont candidates d'après la carte, mais c'est aux explorateurs d'en juger.

**Autre voie de lecture, pour les explorateurs (non vérifiée).** Au lieu de convertir le circuit, on peut changer le format. Prenons par exemple Y_val(X) := (T_X(e_x))_x, les valeurs du circuit universel non homogénéisé aux points booléens e_x (sorte V). On a alors c ∈ Y_val(𝔸^h) dès qu'un circuit de taille M coïncide avec f_n sur ces points, ce qui est vrai pour tout circuit fonctionnel. `[Inférence]` Les lignes 10 à 22 semblent écrites pour toute application polynomiale de degré d et de normes de coefficients contrôlées. Avec d jusqu'à 2^M, les bornes restent simplement exponentielles en M, ce qui est à vérifier. Le format intervient en revanche avec d = 2n − 1 aux lignes 5, 26 et 34 : degré total r(2n − 1), une analyse en Õ(n), et Rr ≤ L/(2n) à la l. 1292. Le coût d'une requête deviendrait la taille d'un arbre d'analyse, jusqu'à 2^M, face au budget X₀ = r·n^(1−ξ). C'est la question « une requête coûte son degré » des l. 166–167, déjà soulevée par la lecture d'OpenAI. Cette fois elle porte sur le degré du circuit vu sur le cube, que l'homogénéisation ne neutralise plus, car on lit des valeurs et non des composantes.

## Non trouvé

- Une analyse publiée de la branche d'étirement ou du lemme de rejeu d'OpenAI. Il n'existe que de la presse en ligne, sans contenu technique.
- Une conversion, même de coût 2^(N^(o(1))), d'un circuit fonctionnel général en un circuit syntaxique du polynôme multilinéaire.
- Une borne fonctionnelle superpolynomiale contre des circuits de profondeur non bornée. Les travaux de Forbes, Kumar et Saptharishi 2016 et de Grigoriev et Razborov 2000 s'arrêtent à la profondeur 3 ou 4. Forbes, Shpilka, Tzameret et Wigderson 2016 traitent des modèles restreints, `[résumé seulement]`, d'après le carnet.
- Une diagonalisation contre des circuits arithmétiques qui ne sont justes que sur le cube. Les diagonalisations publiées contre des circuits arithmétiques (Jansen et Santhanam 2013 : le permanent n'a pas de circuits succincts de profondeur constante et de taille polynomiale, par diagonalisation indirecte, `[résumé seulement]`) portent sur des circuits syntaxiques uniformes ou succincts, pas sur le calcul fonctionnel.
- Hakoniemi, Limaye et Tzameret 2024 (arXiv 2412.20114), `[résumé seulement]` : la méthode des bornes fonctionnelles seule ne peut pas minorer la taille des réfutations d'instances booléennes dans des systèmes de preuve assez forts. C'est une barrière pour la complexité des preuves, pas pour les circuits. Elle est hors du modèle du cycle et signalée pour mémoire.
- Les textes complets de Hrubeš 2016 et de Grigoriev et Razborov 2000 n'ont pas été lus : aucun PDF n'a été ouvert. La correspondance quantitative de Hrubeš (perte exacte en fonction de la borne de VNP) reste donc inconnue.

## Bibliographie

| Clé | Auteurs | Année | Titre | Publication | Identifiants | Accès | Lecture |
|---|---|---|---|---|---|---|---|
| OpenAI 2026 | OpenAI | 2026 | VP and VNP are different | dépôt openai/math, manuscrit du 23 novembre 2026, révision 3344da59 | — | gratuit | [lu] §§ 1 et 3–9, copie locale |
| Bürgisser 2024 | Peter Bürgisser | 2024 | Completeness classes in algebraic complexity theory | prépublication arXiv | arXiv:2406.06217v1 | gratuit | [lu] prop. 2.2, déf. 4.4, rem. 4.5, th. 4.8, rem. 4.9, th. 4.10 |
| Hrubeš 2016 | Pavel Hrubeš | 2016 | On Hardness of Multilinearization, and VNP-Completeness in Characteristic Two | ACM Transactions on Computation Theory 9(1) ; ECCC TR15-067 (2015) | doi:10.1145/2940323 | gratuit (ECCC), payant (ACM) | [résumé seulement] |
| Forbes, Kumar et Saptharishi 2016 | Michael A. Forbes, Mrinal Kumar, Ramprasad Saptharishi | 2016 | Functional lower bounds for arithmetic circuits and connections to boolean circuit complexity | CCC 2016 | arXiv:1605.04207 | gratuit | [lu par extraits] déf. 1.2, obs. 1.5, lemmes 1.3 et 4.3, § 1.2.1 |
| Grigoriev 2000 | Dima Grigoriev, Alexander Razborov | 2000 | Exponential lower bounds for depth 3 arithmetic circuits in algebras of functions over finite fields | Applicable Algebra in Engineering, Communication and Computing 10(6), 465–487 | doi:10.1007/s002009900021 | payant | [résumé seulement] |
| Grigoriev 1998 | Dima Grigoriev, Marek Karpinski | 1998 | An exponential lower bound for depth 3 arithmetic circuits | STOC 1998, 577–582 | doi:10.1145/276698.276872 | payant | [résumé seulement] |
| Aaronson 2009 | Scott Aaronson, Avi Wigderson | 2009 | Algebrization: A New Barrier in Complexity Theory | ACM Transactions on Computation Theory 1(1), art. 2 ; ECCC TR08-005 | doi:10.1145/1490270.1490272 | gratuit (ECCC) | [résumé seulement] ; forme de l'énoncé reprise du carnet |
| Chen 2025 | Lijie Chen, Yang Hu, Hanlin Ren | 2025 | New Algebrization Barriers to Circuit Lower Bounds via Communication Complexity of Missing-String | arXiv, 18 novembre 2025 ; ITCS 2026 | — | gratuit | [de mémoire] du carnet (lu le 6 décembre par la route algébrique) |
| Jansen 2013 | Maurice Jansen, Rahul Santhanam | 2013 | Permanent does not have succinct polynomial size arithmetic circuits of constant depth | ICALP 2011 ; Information and Computation, version de revue en 2013 | — | payant | [résumé seulement] |
| Hakoniemi 2024 | Tuomas Hakoniemi, Nutan Limaye, Iddo Tzameret | 2024 | Functional Lower Bounds in Algebraic Proofs: Symmetry, Lifting, and Barriers | prépublication arXiv | arXiv:2412.20114 | gratuit | [résumé seulement] |
| Forbes 2016b | Michael A. Forbes, Amir Shpilka, Iddo Tzameret, Avi Wigderson | 2016 | Proof complexity lower bounds from algebraic circuit complexity | CCC 2016 | arXiv:1606.05050 | gratuit | [résumé seulement], d'après le carnet |

Le texte ne cite les autres travaux (Strassen pour l'homogénéisation, Malod pour le théorème 4.8) qu'à travers Bürgisser 2024.
