---
aliases:
  - "Blocage · Des horaires qui ne peuplent pas toutes les étiquettes peuvent-ils faire baisser l’exposant du comptage par interpolation ?"
origine: "laboratoire"
releve: "2026-12-08"
source: "fiches/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md"
---

# Blocage · Des horaires qui ne peuplent pas toutes les étiquettes peuvent-ils faire baisser l’exposant du comptage par interpolation ?

Statut — Blocage levé pour l’essentiel par le [[2 - Constatations du laboratoire/2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees|cycle 93]] (voir « Corrections ») ; il reste un écart d’un facteur log log n. À l’origine : blocage ouvert, avec une transformation retenue. Cadrage de la question C-510 par le lead de la route « Accélérer 3-SAT », 8 décembre 2026. Étape 4 de la section 2.7 du manuscrit d’octobre relue par le lead dans le TeX ; deux dossiers rendus par deux agents Claude Opus distincts, lus par le lead ; un sondage exact du lead, non audité ; aucun cycle ouvert, rien de nouveau au registre.  
Relevé — 2026-12-08  
Mots-clés — 3-SAT, #SAT, comptage par interpolation, mesures partagées, horaires, étiquettes partielles, minrang, codage d’index, ensemble sans cycle, potentiel lipschitzien, borne par moyenne, queue binomiale, anticoncentration, concentration de la mesure, métrique de type négatif, distance de Hamming, théorème de structure, coupe la plus creuse, ensembles séparés, ensembles nuls aléatoires, expanseur, plancher d’exposant, transformation  
Concepts — barriere, comptage, borne, asymptotique, modele, transfert, coupure

## Questions et réponses

**Peut-on faire baisser l’exposant en n’employant qu’une partie des étiquettes ?** Très probablement non, à un facteur log log n près. Quand les étiquettes ne sont plus toutes peuplées, le nombre de points Q n’est plus plafonné par log n. Mais un théorème publié sur les distances « de type négatif » met un autre plafond à la place : le rapport R/Q ne peut pas descendre sous b/√log N, où N est le nombre d’horaires distincts, et N ne dépasse pas le nombre de variables et de clauses. L’exposant resterait donc au moins d’ordre n·log log n/√log n. Cette déduction est celle du lead et d’un bibliothécaire ; elle n’est pas encore passée par un cycle.

**La question C-510, telle qu’elle était écrite, a-t-elle une réponse ?** Oui, et elle tient en cinq lignes. En moyennant sur des potentiels tirés au hasard, chaque étiquette portée (a, d) contribue au nombre de mesures par la queue d’une loi binomiale qui ne dépend que de la distance entre a et d. C’est l’anticoncentration que le cycle 89 demandait, en e^{−κR²/Q}. Mais ce n’était pas la bonne question : cette forme s’affaiblit quand Q est grand devant log N, et c’est justement le cas que les étiquettes partielles ouvrent.

**Qu’est-ce qui reste à trouver ?** Une borne « à toutes les échelles » : pour R = tQ, un nombre de mesures au moins égal à N^{−κt²} fois le nombre d’étiquettes portées. Le théorème publié donne seulement le début de cette courbe, là où t est sous 1/√log N. Rien de publié n’a été trouvé pour la suite. C’est ce qui sépare le plancher en log log n du plancher en (log log n)².

## En mots simples

On a un petit nombre d’objets, et on mesure entre eux un grand nombre de différences, une par critère. On voudrait que presque toutes les paires d’objets soient « proches », c’est-à-dire différentes sur peu de critères, parce que chaque paire éloignée coûte une mesure. Mais une règle d’équilibre impose que, sur chaque critère, les objets se répartissent en beaucoup de classes : deux objets pris au hasard diffèrent donc sur la plupart des critères. On pensait qu’en multipliant les critères on pouvait rendre négligeable la part des paires coûteuses. Un théorème de géométrie dit que non : dès que les distances viennent d’un comptage de différences, on trouve toujours deux grands groupes d’objets très éloignés l’un de l’autre, et l’écart entre eux ne dépend que du nombre d’objets, pas du nombre de critères. Il manque la version fine de ce théorème, qui dirait combien d’objets restent éloignés quand on demande un écart plus grand.

## Ce qui manquait

L’affirmation [C-510](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-510) demandait une anticoncentration pour la loi uniforme sur un ensemble d’horaires équilibré. Le cadrage la découpe en trois.

**Le modèle, relu dans le TeX.** Chaque variable v reçoit un horaire a_v ∈ [r]^Q et chaque clause e un horaire d_e ∈ [r]^Q. Au point t, la variable v est dans le groupe a_v(t) et la clause e est affectée au groupe d_e(t). L’occurrence (e, v) porte l’étiquette (a_v, d_e). Le manuscrit demande deux choses : des groupes d’au plus 2n/r variables, et une multiplicité h d’au plus 2M/D par étiquette. Il les obtient en peuplant toutes les étiquettes, ce qui exige 12D² ≤ M. Seule la première condition sert au coût d’un groupe. Dans un modèle « à horaires libres », on garde l’équilibre des groupes, on note X l’ensemble des étiquettes portées, et le nombre de lignes de mesure est r·h·c_X(R), où c_X(R) est le minrang du graphe des étiquettes portées (cycle 89, théorème 16). `[étape 4 lue par le lead ; le modèle à horaires libres est une lecture du lead, à figer à l’ouverture d’un cycle]`

**Pourquoi la forme en R²/Q ne suffit plus.** Dans le modèle du cycle 89, 12D² ≤ M plafonne Q vers log n. Sans cette contrainte, il ne reste que 2Qr² ≤ n. Si un choix d’horaires atteignait c_X ≤ |X|·e^{−κR²/Q} avec, par exemple, Q = √n et r = n^{1/5}, il suffirait de R ≈ √(Q·log n) : le rapport R/Q tomberait vers n^{−1/4} et l’exposant vers n^{4/5}. Une borne inférieure en e^{−κR²/Q} n’interdit pas ce scénario. `[calcul du lead, non relu]`

**L’ingrédient, en une phrase.** Pour tout ensemble X d’étiquettes portées par N horaires distincts de [r]^Q et tout R = tQ, il manque une minoration c_X(R) ≥ N^{−κt²}·#{ (a, d) ∈ X : dist(a, d) ≥ cQ }, avec κ et c absolus ; le théorème publié donne le cas t ≤ b/√log N avec un facteur constant, et la borne par moyenne donne e^{−κt²Q} à la place de N^{−κt²}.

## Témoin

- **Borne par moyenne** `[inférence du lead ; relue ligne à ligne par le bibliothécaire H, sans erreur trouvée ; non auditée]`. Pour chaque position t, on tire une partie ξ_t de [r], chaque lettre gardée avec probabilité ½, et on pose φ(x) = nombre de positions où x_t ∈ ξ_t. Cette fonction est entière et change d’au plus 1 quand on change une lettre : l’ensemble des étiquettes avec φ(d) − φ(a) ≥ R est donc sans cycle (cycle 89, théorèmes 3 et 16). Pour une étiquette fixée, à distance m = dist(a, d), l’écart φ(d) − φ(a) est une somme de m termes indépendants valant +1, 0, −1 avec probabilités ¼, ½, ¼. D’où, pour tout X et sur tout corps :

  c_X(R) ≥ Σ_{(a, d) ∈ X} P[Bin(2m, ½) ≥ m + R], avec m = dist(a, d).

- **Contrôle exact.** L’identité « moyenne sur tous les ξ = somme des queues » est vérifiée en fractions sur six ensembles X tirés au hasard, pas seulement des produits, en énumérant tous les ξ (jusqu’à 4 096) ; chaque ensemble retenu est contrôlé sans cycle. Sur le témoin de la proposition 18 (iv) du cycle 89, la somme vaut 27/128 et la valeur exacte connue est 1. [Programme](../../../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-08/sondage_moyenne.py) · [Sortie](../../../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-08/sondage_moyenne.txt)
- **Réponse à l’obligation O1 du cycle 89** `[inférence du lead]`. Si K est équilibré et r ≥ 3, la distance moyenne dans K vaut au moins Q/3, donc un cinquième au moins des paires est à distance ≥ Q/6. La borne par moyenne donne alors c_{K×K}(R) ≥ (|K|²/5)·P[Bin(2m, ½) ≥ m + R] avec m = ⌈Q/6⌉, soit une queue en e^{−κR²/Q} à un facteur polynomial près, avec κ ≤ 12 pour R ≤ Q/12. Le bibliothécaire H note que des moitiés équilibrées de l’alphabet feraient mieux que des parties indépendantes.
- **Seuil par séparation** `[déduction des bibliothécaires G et H à partir d’énoncés lus sur ar5iv ; constantes non chiffrées ; à faire relire]`.
  - Produit K × K : la distance de Hamming divisée par Q est une métrique de type négatif de diamètre au plus 1. Si la distance moyenne dans K vaut au moins cQ, il existe deux parties S, T de K de taille ≥ β·N avec dist(S, T) ≥ γ·Q/√log N (théorème de structure d’ARV dans la forme de Lee 2005, énoncée par Manurangsi 2018, théorème 3.7). Le produit S × T est un ensemble sans arc. Donc c_{K×K}(R) ≥ β²N² dès que R ≤ γQ/√log N.
  - Étiquettes quelconques : par les « ensembles nuls aléatoires » d’Arora 2008 (théorème 3.1), il existe des constantes absolues C et p telles que, si R ≤ 16c·Q/(C√log N), une fraction p des étiquettes de X à distance ≥ cQ forme un ensemble sans arc. Donc c_X(R) ≥ p·#{ (a, d) ∈ X : dist(a, d) ≥ cQ }.
- **Cette échelle est la bonne** `[déduction du bibliothécaire H]`. Pour le cube binaire de dimension log₂ N recopié sur Q positions, c_{K×K}(tQ)/N² = e^{−Θ(t²·log N)} (cycle 89, théorèmes 3 et 11) : le rapport tend vers 0 dès que t dépasse nettement 1/√log N.
- **Plancher attendu** `[inférence du lead, non démontrée]`. Sur une formule expansive, tout partage équilibré laisse à chaque point une fraction constante des occurrences hors du groupe de leur clause ; une fraction constante des occurrences est alors à distance ≥ cQ. Si R/Q ≤ 16c/(C√log N), le nombre de lignes r·h·c_X dépasse une constante fois r·M ; avec le terme de groupe en n/r, l’exposant reste alors d’ordre n. Sinon R/Q > 16c/(C√log N) avec N ≤ n + M, et les données de Taylor coûtent au moins de l’ordre de n·log log n/√log n. Le cycle 89 donne Θ(n·(log log n)²/√log n) quand toutes les étiquettes sont peuplées : l’écart possible est un facteur log log n.

## Ce que le carnet savait déjà

Requêtes du lead, 8 décembre 2026, depuis la racine du projet.

- `memoire.py mots "anticoncentration sous-ensemble équilibré cube de Hamming"` : aucune fiche ne contient tous les mots ; en tête, la [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|fiche du cycle 89]] et le [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|cadrage du 7 décembre]].
- `memoire.py mots "ensembles bien séparés métrique type négatif Arora Rao Vazirani"` : aucune fiche pertinente.
- `memoire.py mots "concentration de la mesure fonction lipschitzienne isopérimétrie"` : la fiche du cycle 89 et des familles de veille sur l’isopérimétrie continue (337, 354), sans énoncé inverse.
- `memoire.py mots "minrang sous-graphe induit étiquettes partielles horaires"` : la fiche du cycle 89 seule.
- `mots_sens.py`, quatre questions, -k 10 :
  - « Une partie équilibrée du cube de Hamming peut-elle avoir des fonctions lipschitziennes plus concentrées que le cube entier ? » : la section « Ce qui manque encore » du cycle 89 en tête ; rien d’autre d’utile.
  - « Dans un espace métrique fini de type négatif, existe-t-il toujours deux grands ensembles éloignés l’un de l’autre ? » : des familles de veille de géométrie (257, 358, 321, 324, 098) ; aucune n’énonce le théorème de structure.
  - « Peut-on baisser l’exposant du comptage de 3-SAT par interpolation en n’employant qu’une partie des étiquettes ? » : la fiche du cycle 89, le cadrage, les fiches de [[2 - Constatations du laboratoire/2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral|Kintali 2026]] et de [[2 - Constatations du laboratoire/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat|Majdoddin 2026]], la [[1 - Fiches de fond/11-sat-sous-exponentiel|fiche 11]].
  - « Quelle borne inférieure sur le minrang dépasse le plus grand sous-graphe acyclique ? » : la [[2 - Constatations du laboratoire/2026-12-07-resolution-codage-d-index-par-le-minrang|fiche du codage d’index]], le cadrage (section T2), la fiche de Majdoddin 2026.
- Lus en entier par le lead : l’énoncé figé du cycle 89, les sections 0, 6 et 7 de sa [démonstration, version 2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md), l’entrée C-510 du registre, le cadrage du 7 décembre et le [dossier S](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/S-lois-du-manuscrit.md).
- **Bilan.** Le carnet avait la borne par ensemble sans cycle, le potentiel lipschitzien, le tirage des ξ (théorème 19, exploité par la variance) et l’obligation O1. Il n’avait ni la moyenne sur les ξ, ni les métriques de type négatif dans cette route. Le bibliothécaire G a retrouvé le théorème de structure dans la [[3 - Veille OpenAI Math/openai-math-117|famille 117]], pour un autre usage : l’optimalité de la relaxation de la coupe la plus creuse.

## Les transformations examinées

Trois transformations, non classées par proximité avec P contre NP. Les détails sont dans les dossiers [G](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-08/G-metriques-de-type-negatif.md) et [H](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-08/H-concentration-inverse-et-minrang.md).

| | Sphère d’accueil | Reformulation | Théorème importé et hypothèses | Antériorité | Ce qu’elle donnerait |
|---|---|---|---|---|---|
| U1 | Géométrie des espaces métriques finis ; optimisation (coupe la plus creuse) | Lire les horaires comme des points d’une métrique de type négatif, et un ensemble sans arc comme deux parties éloignées | Lee 2005 et Arora 2009, forme de Manurangsi 2018 (théorème 3.7) : type négatif, diamètre ≤ 1, étalement. Arora 2008 (théorème 3.1) pour une liste de paires. La distance de Hamming vérifie les trois hypothèses ; l’étalement vient de l’équilibre (r ≥ 3) ou de l’expansion de la formule | Aucun emploi trouvé pour un minrang, un code d’index ou un schéma d’interpolation (requêtes de G et de H) | Le plancher en n·log log n/√log n pour tous les horaires libres, avec des constantes non chiffrées |
| U2 | Probabilités (concentration de la mesure, diamètre observable) | Chercher une loi de compromis entre l’écart de deux parties et leur mesure, pour une partie quelconque du cube | Aucun énoncé inverse trouvé. La forme conjecturée, N^{−κt²}, est juste sur le cube et aux deux bouts. Première étape nommée par G : une anticoncentration des projections gaussiennes au seuil √(2·log(1/μ)), puis le chaînage de Rothvoss 2016 (théorème 6) | Non publiée sous cette forme ; les énoncés d’expansion des petits ensembles vont dans l’autre sens | Fermerait l’écart d’un facteur log log n, et donnerait la bonne forme de l’obligation O1 |
| U3 | Information et optimisation (programmes linéaires d’entropie) | Minorer le minrang par un programme linéaire sur des inégalités d’information, symétrisé par les permutations de positions et de lettres | Blasiak 2010 : ces programmes minorent toute longueur de code d’index, donc le minrang sur tout corps. Hypothèses sans obstacle, mais 2^{|V|} variables avant symétrisation | Jamais évalué sur un graphe défini par une distance | Une borne qui dépasse le plus grand ensemble sans cycle : la constante κ et le cas (3, 2, 2) du cycle 89, pas la question des horaires libres |

Ce que U1 ne donne pas, d’après G : sur un K dense (N proche de r^Q), la séparation garantie vaut √(Q/log r), sous l’écart-type. Là, c’est le théorème 3 du cycle 89 qui reste le bon outil. U1 sert exactement dans le cas ouvert par les étiquettes partielles : peu d’horaires, beaucoup de points.

Ce qui fait marcher U1, d’après G : le type négatif, pas l’étalement. Sur un expanseur muni de la distance de plus court chemin, deux parties de taille linéaire sont à distance bornée pour un diamètre en log N. Un schéma dont la « distance » ne viendrait pas d’un comptage de positions échapperait donc au théorème ; aucun n’est connu.

## Filtre des barrières

Le filtre des [barrières retournées](../../../laboratoire/02_LITERATURE/barrieres-retournees.md) dit quelles barrières une transformation devra affronter ; il ne classe pas. Les trois transformations bornent le nombre de mesures d’un schéma déclaré. Aucune ne vise une séparation de classes ni une borne de circuits.

| Transformation | F1 · oracle | F2 · prolongement | F3 · propriété |
|---|---|---|---|
| U1 · type négatif | Sans objet : le plancher porte sur un schéma dont les horaires sont choisis d’après les clauses | Sans objet : le schéma emploie un prolongement précis, construit sur les clauses ; le plancher ne dit rien d’un autre prolongement | Sans objet : la borne porte sur le rang d’une matrice à support imposé |
| U2 · concentration inverse | Sans objet | Sans objet | Sans objet |
| U3 · programmes d’entropie | Sans objet | Sans objet | Sans objet |

La remarque du cadrage du 7 décembre vaut toujours : un temps polynomial pour 3-SAT ne peut venir ni d’un argument valable avec un oracle arbitraire, ni d’un prolongement quelconque de bas degré. Ici on ne cherche pas un tel temps : on mesure jusqu’où un schéma précis peut descendre.

## Recommandation

Ouvrir un cycle au protocole 2 sur U1, en suite du cycle 89 et avec la méthode de cette fiche (`pilotage.py piste --suite-de CYC-0089 --methode-de`). C’est la question la moins chère avec les outils en place, et sa réponse décide si la route quitte le schéma par interpolation. Ce n’est pas un classement par proximité avec P contre NP.

**Question proposée, à figer à l’ouverture après relecture des constantes sur les sources.**

> Modèle à horaires libres. Une formule de largeur trois où chaque variable a au plus trois occurrences : n variables, M occurrences. On choisit r, Q, R et des horaires a_v, d_e ∈ [r]^Q, avec au plus 2n/r variables par lettre et par position. X est l’ensemble des étiquettes (a_v, d_e) portées par une occurrence, h la plus grande multiplicité, c_X(R) le plus petit rang de I − M sur les matrices admissibles indexées par X. Le coût est celui du cycle 89, avec r·h·c_X(R) lignes de mesure. (a) Donner une borne inférieure de c_X(R) valable pour tout X, en fonction des distances des étiquettes portées. (b) Donner une borne inférieure de c_X(R) qui ne dépende que de R/Q et du nombre d’horaires distincts. (c) En déduire, pour une famille explicite de formules, le plus petit exposant accessible dans ce modèle, et le comparer à celui du cycle 89. (d) Dire ce qui reste ouvert, et l’ingrédient qui manque.

- **Méthodes pressenties**, gardées hors de l’énoncé : la moyenne sur les potentiels, le théorème de structure, les ensembles nuls aléatoires.
- **Réussite.** Niveau 3 visé : (a) démontré avec constantes ; (b) et (c) démontrés à partir d’un théorème publié cité, dont l’énoncé exact est relu sur la source par le bibliothécaire du cycle. Si l’énoncé ne peut pas être relu, le résultat reste conditionnel et le dit.
- **Si le cycle réussit**, la décision change ainsi : la route cesse de chercher dans le schéma par interpolation, sauf pour le facteur log log n, et se tourne vers les schémas hors modèle. La ligne « Accélérer 3-SAT » du tableau du carnet dit que le plancher tient sans étiquettes peuplées.
- **Résultat qui ferait prendre une autre direction** : une erreur dans la traduction du théorème (étalement, points confondus, liste de paires), ou une famille d’horaires dont le minrang passe sous la borne annoncée. Il ouvrirait un cycle sur un exposant meilleur que n/√log n.
- **Plafond d’appels motivé** : neuf appels (bibliothécaire, trois explorateurs, rédacteur, contradicteur, formaliseur, auditeur, une réserve pour `recherche-c`). Le cycle 89, de même forme, a coûté 1,8 million de tokens pour 1,1 à 1,2 annoncés : compter 1,6 à 2,0 millions.
- **Ce que le cycle ne fera pas** : il ne baissera pas l’exposant, et il ne chiffrera pas les constantes du théorème importé, que les sources lues ne donnent pas.

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Un théorème de séparation « à petite mesure » pour les métriques de type négatif : deux parties de mesure μ à distance d’ordre Q·√(log(1/μ)/log N).
- Une preuve par chaînage reprise au seuil de projection √(2·log(1/μ)) au lieu d’un seuil constant.
- Un potentiel qui suit les corrélations de l’ensemble d’horaires, au lieu de tirer chaque position indépendamment.
- Du côté des constructions : un ensemble d’horaires équilibré à grand alphabet aussi économe en horaires que le cube binaire, qui gagnerait le facteur log log n.
- Un schéma dont la proximité entre étiquettes ne se mesure pas par un nombre de positions : le théorème de séparation ne s’y appliquerait plus.
- Familles : géométrisation, probabilités · sphère de départ : complexité et algorithmes · sphère visée : géométrie et topologie (espaces métriques finis), probabilités, optimisation.

## Conditions de réexamen

- Une source donne déjà la borne par moyenne ou le seuil par séparation pour un minrang : la fiche devient une fiche de veille.
- Un audit infirme la borne par moyenne, ou la traduction du théorème de structure à la distance de Hamming.
- La relecture de Lee 2005 ou d’Arora 2008 sur la source montre une hypothèse que la distance de Hamming normalisée ne vérifie pas.
- Un énoncé publié donne la séparation à petite mesure, ou son contraire.
- Une famille d’horaires équilibrés donne un nombre de mesures sous N^{−κt²} fois le nombre d’étiquettes.

## Lectures appelées

Ajoutées à la [liste des lectures](../../../laboratoire/02_LITERATURE/lectures-necessaires.md) : Lee 2005 (PDF seulement ; l’énoncé en 1/√log n lui est attribué) ; Arora 2009, version de revue (PDF seulement ; savoir si elle intègre Lee 2005) ; Arora 2008, section 3 en entier ; Rothvoss 2016, théorèmes 4 à 7, pour extraire des constantes ; Chang 2024 ; Naor 2005 ; Blasiak 2010 et sa version longue ; Asgarli 2025.

## Relations proposées à l’orchestration

Non écrites dans `relations.json`. Source de chaque ligne : cette fiche.

- vers `2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation` : « précise l’obligation ouverte du cycle 89 : la bonne échelle est le logarithme du nombre d’horaires et non le nombre de points, et la forme en R²/Q se démontre par moyenne, deux points laissés ouverts dans »
- vers `2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant` : « précise la seconde contrainte du blocage : sans étiquettes toutes peuplées, un théorème de séparation remplace Q ≤ c′·log n par R/Q ≥ b/√log N, ce que ne disait pas »
- vers `2026-12-07-resolution-codage-d-index-par-le-minrang` : « applique la borne par ensemble sans arc à deux parties éloignées fournies par un théorème de géométrie métrique, emploi absent de »
- vers `openai-math-117/README` : « s’appuie sur le théorème de structure des métriques de type négatif, dont la quasi-optimalité est établie dans »

## Provenance, coûts et limites

- **Rôles.** Le lead a interrogé le carnet, relu l’étape 4 dans le TeX, trouvé la borne par moyenne et proposé la lecture par le type négatif, écrit le sondage et cette fiche. Deux bibliothécaires distincts (agents Claude Opus, contextes neufs) : G a reçu l’hypothèse du lead avec la consigne de l’attaquer ; H ne l’a pas reçue et est arrivé au même théorème par la question de la concentration inverse. Aucun contradicteur ni auditeur : rien ici n’a le statut d’un résultat de cycle.
- **Coûts mesurés.** G : 222 514 tokens, 47 appels d’outils, 12 min 35 s. H : 202 572 tokens, 48 appels, 11 min 51 s. Total des deux : 425 086 tokens. La consommation de la session du lead n’est pas mesurée. Sondage : 4 secondes de calcul.
- **Une même famille de modèles** a produit les deux dossiers, le sondage et la fiche : biais commun possible.
- **Accès.** Aucun téléchargement, aucun PDF ouvert, aucune donnée du projet dans une requête, aucun code tiers exécuté. Le lead a ouvert une page, le TeX public du manuscrit.

## Non vérifié

- Les constantes β, γ, C et p du théorème importé ne sont chiffrées dans aucune source lue. Le plancher annoncé est donc un ordre de grandeur, sans constante.
- Lee 2005 et la version de revue d’Arora 2009 n’existent qu’en PDF et n’ont pas été ouverts. L’énoncé vient de Manurangsi 2018 et de Rothvoss 2016, lus sur ar5iv.
- La déduction « liste de paires » à partir d’Arora 2008 est celle du bibliothécaire G, non relue.
- Le modèle à horaires libres est une lecture du lead : le manuscrit ne l’énonce pas. La forme exacte du coût, notamment la base de la puissance quand les lignes de mesure ne sont plus à coefficients 0, 1, −1, reste à figer.
- Le plancher sur les formules expansives suppose un lemme d’expansion que personne n’a encore écrit.
- La remarque du 7 décembre sur des mesures non linéaires reste non vérifiée.
- Énoncés donnés de mémoire dans les dossiers : Linial 1995, Marton 1996, McDiarmid 1989.

## Corrections

- **8 décembre 2026 au soir, lead de la route.** Le cycle proposé ici a eu lieu : [[2 - Constatations du laboratoire/2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees|CYC-0093]], clos au niveau 3. Trois points de cette fiche sont à lire autrement.
  - *« Rien de publié n’a été trouvé » pour la version à toutes les échelles.* Le bibliothécaire du cycle en a trouvé une : le théorème 3 de Chang 2024, une prépublication dont personne n’a lu la preuve. Le plancher qu’elle donne, n·(log log n)^{3/2}/√log n, est donc conditionnel ([C-531](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-531)).
  - *Le plancher annoncé, n·log log n/√log n.* Il est démontré à partir d’Arora 2008, théorème publié cité, avec des constantes non chiffrées ([C-533](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-533)). Le cycle a ajouté ce que cette fiche n’avait pas : un plancher n·(log log n)²/log n démontré sans aucune source, par une partition aléatoire des horaires ([C-532](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-532)).
  - *Le modèle à horaires libres et le lemme d’expansion*, « non vérifiés » ici, sont figés dans l’énoncé du cycle et démontrés dans sa version 2. La borne par moyenne est démontrée ([C-528](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-528)) et lève l’obligation du cycle 89 ([C-510](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-510)).

## Sources

Statuts : `[lu]` page ouverte, `[résumé seulement]` notice ou extrait de recherche, `[de mémoire]` non ouvert. Le détail par travail est dans les deux dossiers et dans les bibliographies à intégrer du 8 décembre ([G](../../../memoire/bibliographie-a-integrer/2026-12-08-route-3sat-g.csv), [H](../../../memoire/bibliographie-a-integrer/2026-12-08-route-3sat-h.csv)).

- **Manuscrit.** OpenAI 2026, section 2.7, étape 4 `[lu par le lead dans le TeX]`.
- **Type négatif.** Arora 2009 `[résumé seulement]` ; Lee 2005 `[résumé seulement]` ; Manurangsi 2018 `[lu : ar5iv, théorème 3.7]` ; Rothvoss 2016 `[lu : ar5iv, théorèmes 4 et 6]` ; Arora 2008 `[lu : ar5iv, théorème 3.1]` ; Chang 2024 `[lu : résumé]` ; Naor 2005 `[résumé seulement]` ; Linial 1995 `[de mémoire]`.
- **Minrang et ensembles sans cycle.** Bar-Yossef 2011 `[lu : fiche du carnet]` ; Blasiak 2010 `[lu : résumé]` ; Asgarli 2025 `[lu : version HTML, énoncés]`.
- **Concentration.** McDiarmid 1989 `[de mémoire]` ; Marton 1996 `[de mémoire]`.
- **Suites du manuscrit.** Dias 2026 et Majdoddin 2026 `[lus : fiches du carnet]` ; Goenka 2026 `[lu : résumé]`, sans rapport avec les mesures.

## Pièces

- Registre : [C-510](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-510), [C-508](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-508), [C-506](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-506), [C-504](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-504).
- Cycle 89 : [énoncé](../../../laboratoire/01_PROBLEM/cycle-0089/spec.md), [démonstration, version 2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md), [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|fiche]].
- Dossiers du 8 décembre : [G · métriques de type négatif](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-08/G-metriques-de-type-negatif.md), [H · concentration inverse et minrang](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-08/H-concentration-inverse-et-minrang.md).
- Sondage : [programme](../../../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-08/sondage_moyenne.py), [sortie](../../../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-08/sondage_moyenne.txt).
- Cadrage de la route : [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|fiche du 7 décembre]].

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|Aucune matrice ne fait mieux : le plancher du comptage par interpolation (cycle 89)]] (précise l'obligation ouverte du cycle 89 : la bonne échelle est le logarithme du nombre d'horaires et non le nombre de points, et la forme en R²/Q se démontre par moyenne, deux points laissés ouverts dans)
- précise : [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|Blocage · Pourquoi le comptage de 3-SAT s’arrête-t-il à un exposant en n/√log n, et que faudrait-il pour une garantie polynomiale en la longueur ?]] (précise la seconde contrainte du blocage : sans étiquettes toutes peuplées, un théorème de séparation remplace Q ≤ c′·log n par R/Q ≥ b/√log N, ce que ne disait pas)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-07-resolution-codage-d-index-par-le-minrang|Résolution · Combien de bits un émetteur doit-il diffuser quand chaque récepteur connaît déjà une partie des données ?]] (applique la borne par ensemble sans arc à deux parties éloignées fournies par un théorème de géométrie métrique, emploi absent de)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md`](../../../fiches/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md)
