---
aliases:
  - "Cadrage T1 · une seule structure pour toutes les tailles : structures pseudofinies et degré de réfutation"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md"
---

# Cadrage T1 · une seule structure pour toutes les tailles : structures pseudofinies et degré de réfutation

Statut — Fiche de cadrage, écrite par l'orchestration (cycle 86) le 7 décembre 2026, à la demande de l'auteur du carnet (« Oui, cadre T1 »). Aucun cycle n'est ouvert. Rien n'est audité ni inscrit au registre. Les sources externes sont lues par leur résumé ou leur notice seulement (`[résumé seulement]`) ; le livre de Krajíček (2019) est lu dans l'extraction locale de la bibliothèque.  
Relevé — 2026-12-07  
Mots-clés — structures pseudofinies, modèles non standard, compacité, uniformité, forcing, forcing avec variables aléatoires, caractéristique d'Euler abstraite, structure d'Euler, familles uniformes d'équations, Nullstellensatz, degré de réfutation, design, 3-coloration, graphes de Mycielski généralisés, passage de 𝔽_p à ℚ, NP contre coNP, pivot  
Concepts — barriere, borne, transfert, verification, recherche  
Repasse — 2026-12-07, orchestration (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Pourquoi pivoter vers les structures pseudofinies ?** Parce que les quatre routes du 6 et du 7 décembre butent sur le même manque : une borne qui reste vraie à toutes les tailles et à tous les niveaux à la fois. Une structure pseudofinie rassemble toutes les tailles finies dans un seul objet infini. Une propriété qu'on y établit vaut donc d'un coup pour toute la famille. C'est la définition même de l'uniformité qui nous manque.

**Quel premier test jugera cette transformation ?** Notre question ouverte la plus précise : le degré du Nullstellensatz de la 3-coloration des graphes de Mycielski généralisés croît-il sans borne sur ℚ (lemme L(d) du cycle 87) ? Krajíček (2000) donne un critère : si une « structure d'Euler », où l'on sait compter les ensembles définissables modulo p, rend le système résoluble, alors les instances finies n'ont pas de réfutation de petit degré sur 𝔽_p. Un minorant valable sur 𝔽_p pour une infinité de premiers p passe à ℚ par un argument court (ci-dessous). Si T1 ne sait pas traiter cette question-là, elle ne traitera pas Frege.

**Qu'est-ce qui pourrait faire échouer ce premier test ?** Trois choses, toutes vérifiables tôt. La famille peut ne pas entrer dans le cadre de Krajíček, qui demande une famille définie uniformément par un seul paramètre. Le critère connu ne donne peut-être qu'une croissance logarithmique. Enfin, aucune structure d'Euler adaptée n'est peut-être constructible. Dans chacun de ces cas, on garde ce qu'on aura appris et on revient au calcul direct prévu par le cycle 87.

## En mots simples

On a quatre bateaux, chacun capable de naviguer dans une baie, et aucun qui tienne la même route sur tout l'océan. La théorie des modèles propose autre chose : au lieu d'essayer chaque baie l'une après l'autre, on dessine une seule carte, infinie, qui contient toutes les baies à la fois. Si la route est praticable sur cette carte, elle l'est dans chaque baie.

Pour la 3-coloration, cela donne ceci. Chaque graphe de Mycielski généralisé est fini et sans 3-coloration. Une preuve algébrique de cette impossibilité a un degré. On veut montrer que ce degré grimpe sans fin quand le graphe grandit. Krajíček (2000) remplace la suite des graphes par un seul objet infini où l'on peut encore compter, modulo un nombre premier p. Si, dans cet objet, les équations de coloration ont une solution, alors aucun graphe fini de la famille n'a de preuve de petit degré.

## Ce qui manquait

**L'ingrédient commun aux quatre routes : l'uniformité.**

- **Route preuves** ([[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|cadrage]]) : une borne qui ne s'affaiblit pas quand le système monte d'un cran. Au cycle 87, le degré vaut 3 sur 𝔽₂ pour toute la famille ; sur ℚ, il est encadré entre 5 et k + 4 sur la diagonale, et sa croissance reste ouverte ([[2 - Constatations du laboratoire/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises|résultat du cycle 87]]).
- **Route algébrique** ([[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|cadrage]]) : une information sur le circuit qui ne dépende que de ses valeurs sur les bits, donc qui survive à toutes les écritures du même calcul.
- **Route 3-SAT** ([[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|cadrage]]) : une garantie sur toute entrée, alors que les schémas connus s'arrêtent à largeur fixée.
- **Route blocs** ([[2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct|cadrage]]) : un écart démontré sur toute une famille, pas sur des exemples.

`[Inférence]` Les quatre formulations demandent une même chose : passer de « pour chaque n, il existe un témoin » à « un seul témoin pour tous les n ». C'est exactement ce que fait la compacité.

- Familles : compacité et limite, logique · sphère de départ : complexité et algorithmes (degré de réfutation, une borne uniforme en la taille) · sphère visée : logique et preuve (structures pseudofinies, caractéristique d'Euler abstraite) · `[Inférence]` annotation de forme du 11 décembre 2026 (chantier 1), tirée de cette section

## La transformation T1

- **Énoncés de départ** (Krajíček 2019, chapitre 20, lu dans l'extraction locale).
  - NP diffère de coNP exactement lorsqu'un petit modèle canonique contient une tautologie qui devient falsifiable dans une extension (lemme 20.1.6, catalogue OUT-20781).
  - NP diffère de coNP exactement lorsque toute structure pseudofinie admet une expansion pseudofinie du type décrit (lemme 20.2.3, OUT-20792).
  - Le dispositif pseudofini remonte aux articles d'Ajtai. Krajíček attribue à Máté (1990) une reformulation antérieure de même nature, par des expansions qui ajoutent une 3-coloration à un graphe qui n'en avait pas (p. 454). Le résumé de Máté 1990 ne mentionne pas la coloration `[résumé seulement]` : l'énoncé exact reste à lire.
- **Le pont vers le degré** (Krajíček 2019, § 20.5.1, p. 455, OUT-20808). Un système d'équations peut être défini dans une structure du premier ordre, même s'il devient infini. On peut encore l'évaluer si la structure admet une caractéristique d'Euler abstraite, c'est-à-dire une fonction de comptage des ensembles définissables. Krajíček (2000) montre que la résolubilité d'un tel système dans une structure d'Euler entraîne des minorants de degré pour le Nullstellensatz et le calcul polynomial des instances finies.
- **Ce que le livre en dit** (p. 349). La méthode donne un critère général, qui fournit des bornes en log n pour le Nullstellensatz et en log log n pour le calcul polynomial. Elle a été freinée par la théorie des représentations du groupe symétrique en caractéristique quelconque. L'auteur juge, en substance, qu'elle coûtait beaucoup pour peu de gain.

### Du corps 𝔽_p à ℚ `[Inférence]`

Soit G un graphe et d le degré d'une réfutation de sa 3-coloration sur ℚ. Les axiomes ont des coefficients entiers. En chassant les dénominateurs, on obtient Σ gᵢ·pᵢ = c, avec gᵢ dans ℤ[x], c entier non nul et deg(gᵢ·pᵢ) ≤ d. Pour tout premier p qui ne divise pas c, on divise par c modulo p : c'est une réfutation de degré au plus d sur 𝔽_p. Donc, si d_NS^{𝔽_p}(G) ≥ f pour une infinité de premiers p, alors d_NS^ℚ(G) ≥ f.

Cette implication est cohérente avec l'obstruction 2-adique du cycle 87 : tout design sur ℚ doit diviser par 2, et sur 𝔽₂ le degré reste à 3. Une structure d'Euler modulo 2 ne peut donc pas convenir. Le test vise les premiers impairs.

### Question proposée pour le cycle (à figer)

> Existe-t-il une fonction f qui tend vers l'infini telle que, pour une infinité de premiers p, le degré du Nullstellensatz sur 𝔽_p de la 3-coloration de M_r(C_{2k+1}), au codage booléen du cycle 87, soit au moins f(min(k, r)) ?

Une réponse « oui » donne L(d) pour tout d, donc la réponse « oui » à la question 1 du cycle 87 sur ℚ, par l'implication ci-dessus. Les bornes connues ne s'y opposent pas : sur ℚ, le degré est au plus min(2k + 4, r + 5) ; sur 𝔽₃, il est au plus 4r + 7, et il vaut 5 sur les petits cas calculés.

Selon le protocole 2, la méthode pressentie (une structure d'Euler modulo p où le système de coloration devient résoluble) reste dans les notes de la direction. Elle ne figure pas dans l'énoncé, et C part de l'énoncé seul.

## Ce que le carnet savait déjà

Requêtes tapées le 7 décembre 2026 (`mots_sens.py -k 10`, mots et sens) :

- « Une structure pseudofinie ou le forcing peut-il donner une borne inférieure uniforme sur la longueur des preuves ? » : au rang 1, la fiche de cadrage de la route preuves (section T1), relue. Viennent ensuite les douze formes de P contre NP, la méthode de magnification, Williams et la veille sur la barrière de localité. Aucune autre fiche ne traite les structures pseudofinies.
- « caractéristique d'Euler des ensembles définissables et degré du Nullstellensatz » : la méthode polynomiale (rang 1, relue : elle signale les systèmes algébriques de preuve comme « rapprochement à lire »), la même fiche de cadrage, puis des veilles sans rapport (indicatrice d'Euler). Aucune fiche ne cite Krajíček 2000.
- « théorie des modèles compacité ultraproduit NP coNP » : la fiche de cadrage, le démenti pequalnp de l'annonce P = NP, la fiche 09 sur la complexité des preuves et la dichotomie des CSP. Rien sur Máté ni sur le forcing.

Dans les pièces du laboratoire : la fiche de cadrage de la route preuves classait T1 comme lecture nécessaire. Le cycle 87 a laissé ouvert le lemme L(d) et a établi l'obstruction 2-adique (brouillon, § 3). Le catalogue des outils contient le chapitre 20 de Krajíček 2019 (OUT-20780 à OUT-20810). `affirmations.py fragiles` n'a pas été relancé pour cette fiche, qui n'inscrit aucune affirmation.

Ce que j'en tire : le carnet avait la reformulation générale, mais pas le pont par la caractéristique d'Euler vers le degré. Or ce pont rejoint exactement la question laissée ouverte par le cycle 87.

## Antériorité

Contrôle fait le 7 décembre 2026 par un bibliothécaire (agent Claude Opus, contexte neuf), sur des résumés et des notices, sans aucun PDF. Les 21 travaux relevés sont dans `memoire/bibliographie-a-integrer/2026-12-07-cadrage-t1.csv`.

- **Le critère d'Euler.** Krajíček 2000 travaille sur un corps fini 𝔽_p fixé, avec des familles engendrées uniformément par un paramètre N et définies au premier ordre. Krajíček 2001 donne des conditions pour un degré non borné : log log N pour le calcul polynomial, log N pour le Nullstellensatz. L'outil algébrique vient de Riis et Sitharam 2001. Riis 2008 en tire, en caractéristique finie, une classification des profils de degré, avec des seuils Ω(log n) et Ω(log log n) `[résumé seulement]`.
- **Fait nouveau.** Riis 2026 (arXiv:2611.07280, 5 novembre 2026, non relu par des pairs) annonce des seuils **linéaires** pour cette classification, en caractéristique positive seulement. Il reprend le critère de Krajíček (section 11, non lue). D'après un extrait non vérifié, ce critère y est suffisant mais pas nécessaire. Ce travail ne parle ni de coloration ni de graphes de Mycielski `[résumé seulement]`.
- **Le forcing.** Le programme du forcing avec variables aléatoires (Krajíček 2011) retrouve des minorants connus, par exemple le principe des tiroirs en profondeur bornée. Aucun minorant nouveau contre Frege, ni en caractéristique 0, n'en est sorti entre 2011 et 2026 d'après les sources trouvées. Les autres travaux relevés (Atserias et Müller 2015, Garlík 2015, Ajtai 2007, Krajíček 2016, Bydžovský et Müller 2020) bâtissent le cadre ; aucun ne donne de minorant de degré.
- **La coloration.** Aucun résultat publié n'a été trouvé sur le degré NS, PC, SA ou SOS des graphes de Mycielski, Mycielski généralisés, Kneser ou Schrijver. Atserias et Ochremiak 2019 transfèrent le degré par le gabarit du problème (pp-interprétation), pas par la famille d'instances. Simons et ses coauteurs (2016) mesurent un indice topologique des Mycielski généralisés par un système linéaire. C'est un pont possible vers les certificats algébriques, encore à lire.
- **Caractéristique 0.** On trouve Krajíček et Scanlon 2000 (caractéristique d'Euler forte) et Krajíček 2004 (caractéristique d'Euler approchée). Aucun emploi d'une caractéristique d'Euler pour un minorant de preuve sur ℚ ou ℝ n'a été trouvé. L'implication de 𝔽_p vers ℚ ci-dessus contourne ce manque.

Verdict du bibliothécaire : on ne sait pas encore si le critère de Krajíček s'applique à la 3-coloration sur 𝔽_p impair. Aucune source ne traite la coloration. La famille M_r(C_{2k+1}) a deux paramètres et un ordre sur les niveaux : il faut encore voir si elle entre dans le cadre à un paramètre.

## Rapport aux barrières

- **Premier test (degré du Nullstellensatz sur une famille)** : relativisation, preuves naturelles et algébrisation sont sans objet. Le résultat est local : un seul système, une borne de degré et non de taille.
- **T1 en grand (lemme 20.2.3)** : la reformulation n'est pas un argument. Il existe des oracles où NP = coNP et d'autres où les deux classes diffèrent. Une preuve devrait donc employer un ingrédient non relativisant, que la reformulation ne fournit pas. L'analyse des preuves naturelles et de l'algébrisation est à faire à l'étape 2, avant tout cycle sur Frege.

## Décision de recherche

Réponse aux deux questions du protocole (« Décider à la confrontation »), donnée dès le cadrage :

- **Si cette piste réussit, quelle décision de recherche changerons-nous ?** L'uniformité devient l'axe du carnet. On ouvre l'étape 2 : relire le forcing (Ajtai, Krajíček 2011) contre Frege de profondeur bornée, sur une famille sans preuve Frege courte connue (les générateurs de T2). On cesse d'ouvrir des routes « baie par baie ». Le lemme L(d) du cycle 87 serait tranché.
- **Quel résultat nous ferait prendre une autre direction ?**
  - **(a)** La famille n'entre pas dans le cadre uniforme, et aucune famille plus riche qui la contient n'y entre. T1 redevient une lecture. On revient au calcul direct prévu par le cycle 87 (G_{4,3} au degré 6, solveur compilé).
  - **(b)** Une structure d'Euler existe, mais le critère ne donne qu'une croissance logarithmique sur cette famille. On garde le théorème local, et on note que T1 ne franchit pas le seuil de Frege par cette voie.
  - **(c)** Une structure d'Euler modulo p impair est impossible pour une raison de comptage (par exemple, la parité du cycle vue par la caractéristique d'Euler). C'est une obstruction nouvelle, à inscrire dans la mémoire des échecs, et T1 reste pour Frege seulement.

On ne classe pas T1 par sa proximité avec P contre NP. On la choisit parce qu'elle vise directement le manque commun aux quatre routes.

## Mise en œuvre proposée

- **Déclaration.** `pilotage.py piste --suite-de CYC-0087`, avec `--direction` « T1 : structures pseudofinies et caractéristique d'Euler », après la décision du cycle 87, qui attend encore `labo.py decider`. Le lead de la route preuves porte le cycle 87 : le cycle T1 reprend sa question ouverte par une autre méthode. Il faut l'en informer avant l'ouverture.
- **Lectures avant l'ouverture** (ajoutées à la [liste des lectures](../../../laboratoire/02_LITERATURE/lectures-necessaires.md)).
  - Riis 2026, sections 1 et 11. La version HTML d'arXiv suffit.
  - Krajíček 2000, énoncé du critère. L'article est payant : il faut l'accès de l'auteur ou un téléchargement autorisé.
  - Máté 1990, énoncé de la reformulation par la 3-coloration. Payant.
  - Simons et ses coauteurs 2016 pour l'indice des Mycielski généralisés.
- **Plafond proposé.** 9 appels d'agents (bibliothécaire, A, B, C, seconde recherche de C, rédacteur, contradicteur, formaliseur si un énoncé Lean est figé, auditeur), soit environ 1,1 à 1,3 million de tokens. Le coût réel sera mesuré au bilan. Les deux critères pesés sont l'existence d'un premier test calculable et la réutilisation directe des calculs exacts du cycle 87.

## Conditions de réexamen

- La section 11 de Riis 2026 montre que le critère d'Euler exige une symétrie que la famille n'a pas : on choisit une autre famille de 3-coloration, plus symétrique, ou on passe à (a).
- Un résultat publié tranche le degré de la 3-coloration des Mycielski généralisés : le premier test devient une lecture, et T1 se juge sur une autre famille.
- Un minorant contre Frege de profondeur bornée, valable à toutes les profondeurs, sort du forcing : l'étape 2 devient prioritaire.

## Pièces

- Krajíček 2019, extraction locale `bibliotheque/.extraits/krajicek-2019/pages/` : p. 349 (fichier p0366), p. 449–450 (p0466–p0467), p. 454–455 (p0471–p0472), bibliographie (p0511–p0512). Catalogue `memoire/catalogue-outils.csv`, lignes OUT-20780 à OUT-20810.
- Cycle 87 : brouillon `laboratoire/05_PROOFS/DRAFTS/CYC-0087.md` (§ 3, obstruction 2-adique et lemme L(d)) ; audit `laboratoire/05_PROOFS/CRITICISM/CYC-0087-audit.md`.
- Rapport du bibliothécaire du 7 décembre 2026 et `memoire/bibliographie-a-integrer/2026-12-07-cadrage-t1.csv`. Ses requêtes web ne contenaient aucune donnée du projet ; DBLP et zbMATH ont refusé le robot.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (prolonge par le critère d'Euler de Krajíček 2000 la transformation T1 retenue comme lecture dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises|Le degré d'une réfutation algébrique de la 3-coloration des graphes de Mycielski généralisés reste 3 sur 𝔽₂ ; sur ℚ, il croît au plus linéairement, et la croissance n'est pas démontrée]] (s'appuie sur l'obstruction 2-adique et le lemme ouvert L(d) pour choisir son premier test, d'après)
- compare : [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|Blocage · Que doit lire une séparation algébrique pour dire quelque chose d'un calcul sur des bits ?]] (rapproche le manque d'uniformité de la route algébrique, décrit dans)
- compare : [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|Blocage · Pourquoi le comptage de 3-SAT s’arrête-t-il à un exposant en n/√log n, et que faudrait-il pour une garantie polynomiale en la longueur ?]] (rapproche le manque d'uniformité de la route 3-SAT, décrit dans)
- compare : [[2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct|Blocage · Recoller des blocs par leurs frontières peut-il coûter moins que lire le fichier d’un seul tenant ?]] (rapproche le manque d'uniformité de la route des blocs, décrit dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md`](../../../fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md)
