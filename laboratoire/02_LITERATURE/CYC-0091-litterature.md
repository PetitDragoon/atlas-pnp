<!-- 2026-12-07 · bibliothécaire du cycle CYC-0091 (bibliothecaire-cyc91, Claude Opus 5.5, contexte neuf) · pièces lues : AGENTS.md, .claude/workflow-agentique.md, spec.md du cycle (pas notes-direction.md), fiches « cadrage T1 » et « degré de réfutation … Mycielski généralisés », CYC-0087-litterature.md, DRAFTS/CYC-0087.md (§ 2.3 à § 5), Krajíček 2019 p. 349 et p. 447–455 (extraction locale), arXiv:2611.07280 en HTML (introduction, § 2, § 11, § 13, bibliographie) -->

# CYC-0091 · Littérature

Bibliothécaire du cycle (`bibliothecaire-cyc91`, Claude Opus 5.5), 7 décembre 2026, phase 2, protocole 2. Je n'ai ouvert ni `notes-direction.md`, ni `memoire/evaluation/`, ni aucun rapport d'explorateur. Aucune opération git, aucun téléchargement, aucun lien PDF ouvert, aucun code tiers exécuté. Les pages web lues sont des pages HTML : la page `abs/` et le rendu HTML d'arXiv, des notices d'éditeur, des pages d'auteur. Le rendu HTML d'arXiv:2611.07280 a été lu en texte, par une requête `curl` envoyée sur la sortie standard et réduite en texte brut, sans fichier écrit. Marques : `[lu]` pour le texte de l'article, `[résumé seulement]` pour un résumé ou une notice, `[lu dans Krajíček 2019]` pour l'extraction locale du livre, `[repris du dossier CYC-0087]` pour une lecture faite par le bibliothécaire du cycle 87 et non refaite ici, `[Inférence]` pour mes déductions.

## Questions et réponses

**Un théorème publié dit-il que le degré de réfutation de la 3-coloration des G_{k,r} croît sur 𝔽_p, pour une infinité de premiers p ?** Non. Le cadre le plus général qui donne des minorants de degré sur 𝔽_p pour toute une famille est le critère d'Euler de Krajíček 2000, aujourd'hui intégré dans la classification de Riis 2026. Il demande une famille engendrée de façon uniforme par une seule taille d'univers. Chez Riis, la famille est même invariante par permutation de cet univers, et toute structure intégrée, comme un ordre, est exclue. Les G_{k,r} ont deux paramètres, un cycle orienté et un ordre sur les niveaux : ils n'entrent dans aucun cadre publié. Aucune source ne traite le degré de la coloration des graphes de Mycielski en caractéristique impaire.

**Une minoration sur 𝔽_p pour une infinité de premiers passe-t-elle à ℚ ?** Oui, et la réciproque vaut aussi : pour un graphe G fixé, d_NS^{𝔽_p}(G) = d_NS^ℚ(G) pour tous les premiers p sauf un nombre fini. La preuve tient en quelques lignes : on chasse les dénominateurs, puis on compare des rangs de matrices entières. Je n'en ai pas trouvé d'énoncé publié. C'est un argument de folklore. L'ensemble des premiers exceptionnels dépend de G, et le premier 2 en fait partie pour les G_{k,r}.

**Qu'apprend-on de Riis 2026 ?** Riis annonce, en caractéristique positive fixée, une classification en quatre profils des familles uniformes. Le degré y est soit borné, soit linéaire en la taille, au moins sur certaines classes de résidus. Sa section 11 présente le critère de Krajíček comme suffisant, sans réciproque. Elle précise qu'un simple comptage modulo p ne suffit pas : il faut une caractéristique d'Euler forte, avec la règle des fibres. L'article ne dit rien de la coloration ni de la caractéristique 0. Son théorème ne couvre pas automatiquement les familles munies d'une structure intégrée.

## En bref

- **Théorème retenu : le critère d'Euler de Krajíček** (Krajíček 2000, théorème 6.1, d'après Riis 2026, § 11.3 `[lu]`). Le voici tel que Riis le rappelle, avec les hypothèses de définissabilité et de sortes d'indices de Krajíček.
  - Si le système uniforme a une solution définissable dans une structure munie d'une caractéristique d'Euler forte à valeurs dans ℤ/p^ν ℤ, avec une précision ν qui dépend du budget de degré, alors aucune dérivation de ce degré n'existe pour les tailles assez grandes de la classe de résidus χ(M) mod p^ν.
  - C'est le théorème le plus général que j'aie trouvé pour la question 1. Il est **suffisant, pas nécessaire** (Riis 2026, § 11.3 `[lu]`).
- **Traduction dans le modèle du cycle : la famille G_{k,r} n'entre pas telle quelle dans le cadre publié** (§ 3). Il lui manque trois choses :
  - une seule taille d'univers ;
  - la symétrie sous toutes les permutations de l'univers, sur laquelle repose la machinerie d'Ajtai, de Riis et Sitharam, puis de Riis 2026 ;
  - l'absence de structure intégrée : ni le cycle orienté, ni l'ordre des niveaux ne sont couverts.
- **Le cycle 87 dit où une structure d'Euler devrait vivre** `[Inférence]`. La proposition 2.6 du cycle 87 donne d ≤ 4r + 7 sur tout corps, uniformément en k : à r fixé, aucune croissance n'est possible. Une structure d'Euler utile doit donc rendre infini le **nombre de niveaux**, c'est-à-dire un ordre discret avec deux extrémités. C'est précisément la structure intégrée que le cadre de Riis exclut. Dantchev et Riis (2003) montrent qu'un ordre intégré détruit le phénomène de saut pour la résolution `[cité par Riis 2026, lu]`. Buss et Pitassi (1998) obtiennent pour le principe d'induction, qui est une chaîne ordonnée, un degré NS logarithmique, encadré des deux côtés `[résumé seulement]`.
- **Ce que la structure d'Euler explique déjà** `[Inférence]`. Supposons qu'un ensemble définissable C, image infinie du cycle, admette un 2-coloriage définissable échangé par le successeur. Alors χ(C) = 2χ(E), qui est pair modulo 2^ν. C'est l'ombre, côté modèles, du degré 3 sur 𝔽₂. Pour p impair, 2 est inversible modulo p^ν, et cette obstruction disparaît. Le critère ne voit donc pas de raison de borner le degré en caractéristique impaire, ce qui est cohérent avec la question du cycle.
- **Question 2 : démontrée, folklore** (§ 4). Pour tout G, d_NS^{𝔽_p}(G) = d_NS^ℚ(G) sauf pour un ensemble fini de p, qui dépend de G. L'implication de l'énoncé est donc vraie, et c'est même une équivalence. Appliquée à la question 1 : une minoration f sur 𝔽_p pour p ∈ 𝒫 infini donne d_NS^ℚ(G_{k,k−1}) ≥ f(k − 1) pour tout k.
- **Première étape qui reste à prouver** (§ 5). Il faut écrire la diagonale G_{N+1,N} comme une famille définie au premier ordre, par une seule taille N. Il faut ensuite vérifier, dans le texte de Krajíček 2000 (payant, non lu), que son théorème 6.1 admet des relations intégrées, successeur cyclique et ordre des niveaux. Si oui, le lemme à démontrer est l'existence, pour une infinité de p et pour tout ν, d'une structure d'Euler modulo p^ν dans laquelle le graphe défini, avec un nombre infini de niveaux, a une 3-coloration propre définissable. La restriction à une classe de résidus est sans conséquence, grâce à la monotonie par homomorphisme du cycle 87 (§ 5).

## 1. Ce que le carnet savait déjà

**État de l'index.** `~/.cache/second-cerveau/pnp/manifeste.json` date du 7 décembre à 18 h 40, `memoire/par-sens.md` du 7 décembre à 19 h 42. Deux fiches ont été modifiées après la construction de l'index par le sens : `2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises.md` et `2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation.md`. La première est l'une des deux fiches que j'ai lues en entier : l'écart ne cache rien d'utile. Je n'ai pas reconstruit l'index.

**Questions posées au carnet** (`mots_sens.py … -k 10`, mots et sens).

1. « Une caractéristique d'Euler des ensembles définissables donne-t-elle un minorant de degré du Nullstellensatz sur un corps fini pour une famille uniforme ? »
2. « Un minorant de degré modulo p pour une infinité de premiers passe-t-il à ℚ par réduction modulo p ? »
3. « Quel degré faut-il pour réfuter la 3-coloration des graphes de Mycielski généralisés en caractéristique impaire ? »
4. « Un design ou une pseudo-espérance pour la coloration en caractéristique 3 ou p impair existe-t-il à tout degré ? »

**Ce qu'elles ont rendu.**

| Requête | Rendu utile |
|---|---|
| Sens, question 1 | Cadrage T1 (rang 1, section « Antériorité ») ; méthode polynomiale (rang 2, « Variantes » : les systèmes de preuve algébriques y sont un « rapprochement à lire ») ; fiche du cycle 87 (rang 3) ; puis des familles de la veille sans rapport (009, 014, 024, 087, 034), Riemann et Kakeya. |
| Sens, question 2 | Cadrage T1 (rang 1, question proposée : l'argument de 𝔽_p vers ℚ y figure déjà) ; fiche du cycle 87 (rang 2, « Ce qui débloquerait ») ; familles 029, 193, 020, 001, 304, 028, 310 (réduction modulo p en théorie des nombres, hors sujet) ; parité hors de AC⁰[p] (rang 7). |
| Sens, question 3 | Fiche du cycle 87 (rang 1, « Résultat ») ; cadrage T3 de la route preuves (rang 2) ; cadrage T1 (rang 3) ; trois notes de concepts ; pequalnp du 6 décembre (le démenti) ; familles 106, 157, 184. |
| Sens, question 4 | Cadrage T1, fiche du cycle 87, cadrage T3 (rangs 1 à 3) ; famille 106 ; pequalnp ; familles 160, 157, 009, 320. Rien sur les designs en caractéristique impaire. |
| `memoire.py mots "Krajíček Euler"` | Cadrage T1 seulement. |
| `memoire.py mots "Riis"` | Cadrage T1 seulement. |
| `memoire.py mots "Máté"` | Cadrage T1 ; familles 266 et 236 (homonymie). |
| `memoire.py mots "pseudofinie"` | Cadrage T1 ; cadrage T3 de la route preuves. |
| `memoire.py mots "Buss Pitassi design"` | Fiche du cycle 87. |
| `memoire.py mots "réduction modulo p"` | Famille 313 (une somme sur un cycle impair modulo 2, sans rapport avec le degré), parité hors de AC⁰[p], une dizaine de familles hors sujet. |
| `affirmations.py fragiles` | « Aucune affirmation fragilisée par ses appuis. » Au registre : C-499 (𝔽₂, fait établi), C-500 et C-501 (candidats), C-502 (inconnu : designs sur ℚ), C-503 (réfuté). |

**Lus en entier.** Les fiches `2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md` et `2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises.md`, ainsi que `CYC-0087-litterature.md`. Dans `DRAFTS/CYC-0087.md`, j'ai lu les § 2.3 à § 5, dont la proposition 3.1, le lemme L(d) et le troisième mécanisme. Dans Krajíček 2019 : p. 349 (fichier p0366), p. 447 à 455 (p0464 à p0472), le théorème 13.1.2 (p0282) et les notices [286], [287] et [351] de la bibliographie. Lus en partie : la section « Variantes » de la méthode polynomiale et les questions et réponses de la fiche sur la parité hors de AC⁰[p].

**Ce que le carnet savait.**
- Le cadrage T1 avait déjà nommé le critère d'Euler et l'argument de 𝔽_p vers ℚ. Il nommait aussi les trois façons dont ce premier test pouvait échouer : la famille n'entre pas dans le cadre uniforme ; le critère ne donne qu'une croissance logarithmique ; aucune structure d'Euler n'existe. Son verdict : « on ne sait pas encore si le critère de Krajíček s'applique ».
- Il savait aussi, par un extrait non vérifié, que Riis 2026 tenait le critère pour suffisant mais pas nécessaire.
- Le cycle 87 avait les bornes min(2k + 4, r + 5) sur ℚ, 4r + 7 sur tout corps, la monotonie par homomorphisme, l'obstruction 2-adique (proposition 3.1) et les valeurs exactes des petits cas.

**Ce que le carnet n'avait pas.**
- Le texte de la section 11 de Riis 2026 : l'énoncé du critère tel que Riis le rappelle, le rôle de la règle des fibres, la précision ν qui croît avec le degré, la conclusion limitée à une classe de résidus.
- Le fait que le cadre de Riis exige l'invariance par permutation de l'univers et exclut les structures intégrées.
- Le principe d'induction de Buss et Pitassi comme analogue de la direction des niveaux.
- L'énoncé plus fort de la question 2 : l'égalité des degrés pour presque tout p, donc une équivalence.

## 2. Le théorème retenu : le critère d'Euler de Krajíček

### 2.1 Source et énoncé

- **Source.** J. Krajíček, « Uniform families of polynomial equations over a finite field and structures admitting an Euler characteristic of definable sets », *Proc. London Math. Soc.* (3) 81(2) (2000), 257–284, doi:10.1112/S0024611500012557. L'article est payant : **je ne l'ai pas lu**. La notice de l'éditeur `[résumé seulement]` dit l'essentiel :
  - les familles sont indexées par un paramètre N et définies uniformément en logique du premier ordre, sur un corps premier fixé ;
  - une caractéristique d'Euler abstraite donne un sens à la résolubilité pour N infini ;
  - un énoncé relie la résolubilité d'un système linéaire pour N infini et pour N fini ;
  - il en sort un critère de minoration du degré pour le Nullstellensatz et le calcul polynomial.
- **Énoncé, tel que Riis 2026 le rappelle** (§ 11.3 `[lu]`). Une caractéristique d'Euler forte attribue une valeur χ(A) à chaque ensemble définissable avec paramètres. Elle vaut 1 sur un point, est additive sur les réunions disjointes, multiplicative sur les produits et invariante par bijection définissable. Elle vérifie en outre la **règle des fibres** : si f : A → B est définissable et que toutes ses fibres ont la caractéristique r, alors χ(A) = r·χ(B). Riis souligne que cette règle est essentielle.
  - Dans le critère, les valeurs sont prises dans ℤ/p^ν ℤ. La précision ν dépend du budget de degré et des bornes d'indexation.
  - Une somme d'une fonction définissable à valeurs dans 𝔽_p s'évalue par χ réduite modulo p.
  - Il faut aussi les hypothèses de définissabilité et de sortes d'indices du théorème 6.1 de Krajíček 2000, qui portent notamment sur la caractéristique des sortes d'indices requises. Sous ces hypothèses, une solution qui viole la cible g = 0 exclut toute dérivation dans ce budget de degré, pour les tailles assez grandes de la classe de résidus fixée par χ(M) mod p^ν. La réfutation est le cas g = 1.
  - Mécanisme, selon Riis : un calcul de degré borné ne met en jeu que des configurations bornées d'indices, et les règles de comptage transportent ces identités finies dans la structure définissable.
  - Riis précise, en substance, qu'un modèle infini quelconque ne remplit pas les hypothèses, et un simple comptage modulo p non plus. Le critère est suffisant, et Riis n'en affirme aucune réciproque.
- **Ce qu'en dit Krajíček 2019** `[lu dans Krajíček 2019]`.
  - P. 455 : un système comme ¬PHP peut être défini dans une structure D quelconque. Il s'évalue sur une affectation définissable dès que D admet une caractéristique d'Euler abstraite. Sa résolubilité dans une structure d'Euler donne des minorants de degré, pour NS et PC, pour les instances finies.
  - P. 349 : le critère général donne log n pour NS et log log n pour PC. Le travail a été freiné par la théorie des représentations du groupe symétrique en caractéristique quelconque (James), « too much work for too little gain ».
- **Suites.**
  - Krajíček 2001 (*Illinois J. Math.* 45(1), 41–73, doi:10.1215/ijm/1258138254) `[résumé seulement, par extraits de moteur de recherche]`. Sous une condition sur la famille, le degré PC n'est pas borné par une constante : Ω(log log N) pour PC, Ω(log N) pour les coefficients NS. Applications : principes de comptage modulo, systèmes (N, m), « N est composé » quand N est premier. La méthode repose sur une façon uniforme d'engendrer les sous-modules des modules de tabloïdes, donc sur le groupe symétrique.
  - Riis et Sitharam 2001 (*J. Pure Appl. Algebra* 160) : sous-modules uniformément engendrés des modules de permutation, **en caractéristique 0** `[résumé seulement, par l'introduction de Riis 2026]`. Leur rapport ECCC de 1997 annonçait qu'un minorant non constant entraîne un minorant linéaire. Riis 2026 signale une lacune non résolue dans une étape de la preuve de 2009.
  - Riis 2008 (LICS) et sa version longue de 2009 : classification des profils de degré, avec des seuils log et log log `[résumé seulement, par Riis 2026]`.
  - Riis 2026 : voir le § 2.2.

### 2.2 Riis 2026 (arXiv:2611.07280, v1 du 5 novembre 2026, non relu par des pairs)

Lu en HTML : introduction, § 2 (définition 2.1, lemme 2.5), § 11 en entier, début du § 13, bibliographie `[lu]`. Les § 3 à 9 ont été parcourus par extraction (titres et énoncés), les § 10, § 12 et § 14 à 16 non lus.

- **Cadre (définition 2.1 et introduction).** Il n'y a qu'un paramètre, la taille n de l'univers. Un gabarit uniforme est une liste finie de motifs polynomiaux de degré borné, sur des étiquettes de support borné, avec les mêmes coefficients à toutes les tailles.
  - Renommer l'univers permute les équations : la famille est **symétrique sous les permutations de [n]**.
  - Les éléments nommés permanents sont admis, comme variables scalaires.
  - Le corps K a une caractéristique première p, fixée.
- **Ce qui n'est pas couvert.** L'introduction rappelle, d'après Dantchev et Riis (2003), qu'un ordre intégré détruit le phénomène de saut. Le théorème ne couvre pas automatiquement les structures intégrées. Un ordre peut être axiomatisé comme une relation inconnue, mais un ordre externe fixé n'est pas couvert.
- **Résultats annoncés.** Des minorants linéaires en n, asymptotiquement optimaux, pour NS et PC, en caractéristique positive. Une classification en quatre profils, T1 à T4 : degré borné, degré linéaire, degré borné sur certaines classes de résidus et linéaire sur les autres, pics finis linéaires. Un résultat d'indécidabilité. Une vérification en Lean, déposée sur Zenodo, que je n'ai pas consultée.
- **§ 11, lu en entier.**
  - Corollaire 11.1 : le « spectre de dureté » est une partie fermée de ℤ_p. Il est vide (T1), plein (T2), ouvert-fermé propre (T3) ou fermé non ouvert (T4). NS et PC ont le même spectre.
  - Proposition 11.3 : il existe un témoin dual de degré d exactement quand il n'y a pas de dérivation de degré d. Pour la cible 1, ce témoin est un **design**, la méthode que Buss (1998) a présentée et généralisée.
  - Exemple 11.5 : sur 𝔽₃, un témoin n'est pas forcément une évaluation.
  - § 11.3 : le critère d'Euler, voir le § 2.1.
  - Aucune mention de la coloration, des graphes ou de la caractéristique 0 pour les résultats de l'article.
- **Lemme 2.5.** Étendre le corps ne change ni le degré NS minimal ni le degré PC minimal. Pour l'énoncé, 𝔽_p et ses extensions donnent donc le même degré, de même que ℚ et ℚ̄.
- **§ 13 (début).** Exemples de type T2 et T3 par des énoncés du premier ordre : une injection qui manque un point, des p-cycles, et la bijection faible liée au principe bijectif des tiroirs de Beame et Riis (1998). Pour l'injection qui manque un point, le degré vaut Θ(n), avec un majorant n + 1 sur tout corps.

### 2.3 Les autres antécédents examinés pour la question 1

| Source | Ce que j'en ai lu | Énoncé utile | Pourquoi il ne s'applique pas à G_{k,r} |
|---|---|---|---|
| Ajtai, systèmes symétriques (rapport ECCC 1994), via Krajíček 2019, p. 349 | `[lu dans Krajíček 2019]` | La résolubilité d'un système linéaire symétrique sur 𝔽_p ne dépend que de n modulo une puissance de p ; d'où des minorants non constants pour NS. | Exige la symétrie sous S_n. Le groupe d'automorphismes de G_{k,r} est petit (le groupe diédral du cycle) et le nombre d'orbites de d-uplets croît comme k^{d−1} `[Inférence]`. |
| Máté 1990 (*J. ACM* 37) | `[lu dans Krajíček 2019, p. 454]` ; le résumé de l'article n'a pas pu être lu (accès refusé au robot) | Reformule NP = coNP par des expansions qui ajoutent une 3-coloration à un graphe qui n'en avait pas. | Énoncé de logique, sans degré ni famille précise. |
| Romero et Tunçel 2022 (arXiv:2212.05365) | `[repris du dossier CYC-0087]` | Codage de Bayer, corps algébriquement clos de caractéristique ne divisant pas 3 : degré Ω(g) si la maille g dépasse 12. Couvre 𝔽̄_p pour p ≠ 3. | Maille 4. La version « voisinages biparts » est réfutée sur 𝔽₂ (C-503). |
| Lauria et Nordström 2017 (arXiv:2306.00125) | `[repris du dossier CYC-0087]` | Degré linéaire pour des graphes construits par gadgets, codage booléen, tout corps. | Autres graphes. |
| Conneryd et al. 2023 | `[repris du dossier CYC-0087]` | Degré linéaire sur les graphes aléatoires, sur tout corps, sous une hypothèse de parcimonie. | Hypothèse fausse pour G_{k,r}. |
| Buss et Pitassi 1998 (*JCSS* 57) | `[résumé seulement]` (page de l'auteur) | Principe d'induction : degré NS logarithmique, avec majorant et minorant presque optimaux. | Ce n'est pas la coloration, mais c'est l'analogue le plus proche de la direction des niveaux (§ 3.3). Les corps de validité ne figurent pas sur la page lue. |
| Beame, Impagliazzo, Krajíček, Pitassi et Pudlák 1996 ; Buss 1998 (designs) | `[résumé seulement]` ; Buss 1998 par la mention de Riis 2026, § 11.2 `[lu]` | Les designs comme méthode de minoration de NS. | Méthode, pas un théorème sur la famille. Le cycle 87 l'emploie déjà (proposition 3.1). |
| Buss et al. 2001 (*JCSS* 62) | `[résumé seulement]` | Tseitin et comptage modulo p : des écarts linéaires de degré PC entre caractéristiques distinctes. | Expanseurs. Montre seulement que le degré peut dépendre fortement de p à l'intérieur d'une famille. |
| Atserias et Ochremiak 2019 (arXiv:1711.07320) | `[résumé seulement]` | Les pp-interprétations et l'équivalence homomorphe préservent la complexité de preuve d'un CSP, au niveau du gabarit. Degré sous-linéaire en SOS et en PC sur ℝ ⟺ largeur bornée. Nouvelles instances difficiles de 3-coloration. | Transfert par le gabarit (K₃), pas par la famille d'instances. Le résumé ne parle ni de 𝔽_p ni de G_{k,r}. |
| Simons, Tardif et Wehlau 2016 (arXiv:1601.04642) | `[résumé seulement]` | Les graphes de Mycielski généralisés détectent le coindice du complexe des boîtes. Un système linéaire, résoluble en temps polynomial, borne χ. | Le résumé ne donne pas l'anneau des coefficients. Aucun lien avec le degré n'est établi. Le pont reste à lire. |
| Krajíček et Scanlon 2000 (*Bull. Symb. Logic* 6) | `[résumé seulement]` (cité par Riis 2026, § 11.3) | Caractéristiques d'Euler et anneaux de Grothendieck des ensembles définissables. | Fournit le vocabulaire, pas un minorant. |
| Part, Thapen et Tzameret 2025 (*APAL* 176) | `[résumé seulement]` (cité par Riis 2026, § 11.3) | Des théories de comptage du premier ordre plus riches décrivent le raisonnement algébrique de degré borné, sous des hypothèses supplémentaires. | Rien sur la coloration. |

## 3. Traduction dans le modèle du cycle

### 3.1 G_{k,r} est-il une « famille uniforme » publiée ? Non, il manque trois choses

1. **Une seule taille.** Krajíček 2000 et Riis 2026 indexent la famille par une taille N, ou n. La question 1 porte sur deux paramètres. *Contournement, sans perte* `[Inférence]` : se restreindre à la diagonale N ↦ G_{N+1,N}, ce que l'énoncé admet. Une minoration sur la diagonale s'étend à min(k, r) par la monotonie du cycle 87 (§ 5).
2. **La symétrie sous S_n.** Chez Riis 2026 (définition 2.1), renommer l'univers permute les équations. Le moteur d'Ajtai, de Krajíček 2001 et de Riis et Sitharam est la théorie des représentations du groupe symétrique : modules de permutation, modules de tabloïdes. Le système de la 3-coloration de G_{k,r} n'est invariant que sous Aut(G_{k,r}), qui contient le groupe diédral d'ordre 2(2k + 1) agissant sur le cycle. Je n'ai pas vérifié s'il est plus gros. Les configurations de d sommets ont alors un nombre de types qui croît avec k, comme les distances le long du cycle. Chez Ajtai et Riis, ce nombre est borné en n `[Inférence]`.
3. **Pas de structure intégrée.** G_{k,r} se définit au premier ordre dans la structure (ℤ/(2k + 1), succ) × ({0, …, r}, succ) ∪ {z}. Il y a donc un successeur cyclique et un ordre discret sur les niveaux, qui sont **donnés**, et non des relations à trouver. Riis 2026 dit explicitement que ce cas n'est pas couvert automatiquement. Krajíček 2019 (p. 455) autorise une structure D quelconque pour **définir** le système, mais je n'ai pas pu lire les hypothèses exactes du théorème 6.1 de Krajíček 2000 sur les sortes d'indices. C'est le premier point à vérifier dans le texte.

**Verdict.** La famille n'entre ni dans le cadre de Riis 2026, ni dans le cadre « par permutations » d'Ajtai et de Krajíček 2001. Pour le cadre de Krajíček 2000, la question reste ouverte faute de lecture du théorème 6.1. C'est le premier échec possible nommé par le cadrage T1 : « la famille peut ne pas entrer dans le cadre de Krajíček ».

### 3.2 Ce que le codage booléen et 𝔽_p deviennent dans le cadre `[Inférence]`

- Les axiomes (B), (S), (U) et (A) sont **locaux** : chacun a au plus trois monômes et porte sur au plus deux sommets. Aucune somme infinie n'apparaît donc quand on les définit dans une structure D. Une « solution définissable » est alors une vraie 3-coloration propre, définissable, du graphe infini défini dans D. La caractéristique d'Euler n'intervient pas dans l'évaluation des axiomes. Elle n'intervient que dans le transfert entre D et les instances finies (règle des fibres, classe de résidus).
- Le corps est 𝔽_p, avec p fixé et χ à valeurs dans ℤ/p^ν ℤ. Par le lemme 2.5 de Riis 2026, travailler dans une extension de 𝔽_p ne change rien.
- **L'obstruction en caractéristique 2, vue par χ.** Soit C l'ensemble définissable qui joue le rôle du cycle de base. S'il admet une partition définissable C = E ⊔ O que le successeur échange, l'invariance par bijection définissable donne χ(C) = 2χ(E), pair modulo 2^ν. Une telle partition donne une 2-coloration propre de C. On en tire une 3-coloration propre du graphe défini, à condition que C soit un « faux cycle », un ensemble où le successeur ne se referme pas : les sommets (v, i) reçoivent la couleur 1 ou 2 selon v, et z la couleur 3. Pour p = 2, χ(C) ne peut alors pas valoir 2k + 1 modulo 2 : c'est l'ombre, côté modèles, de l'identité de degré 3 sur 𝔽₂ (théorème 1 du cycle 87). Pour p impair, 2 est inversible modulo p^ν, et cette obstruction disparaît.
- **Ce qui l'empêche de suffire.** Si cette construction était admissible avec un nombre r de niveaux fini et fixé, elle contredirait la proposition 2.6 du cycle 87 : d_NS ≤ 4r + 7 sur tout corps, uniformément en k. C'est une réfutation de degré borné en k. Elle combine des relations de fenêtre par une somme alternée Σ_m (−1)^m(y_m + y_{m+1} − 1) = 2y₀ − 1, qui n'a de sens que sur un cycle impair **refermé**. Toute structure d'Euler qui remplit les hypothèses du critère doit donc rendre infini le nombre de niveaux. La direction qui reste est celle de l'ordre discret des niveaux, et non celle du cycle.

### 3.3 La direction des niveaux : un ordre intégré `[Inférence, sur des sources lues en résumé]`

- Le seul paramètre qui puisse faire croître le degré est r (cycle 87 : D_r = lim_k d^ℚ(G_{k,r}), et 4r + 7 sur tout corps). Or r est la longueur d'une chaîne ordonnée de niveaux, dont le dernier est relié à z.
- Les deux sources sur les ordres intégrés vont dans le même sens :
  - Dantchev et Riis (2003) : un ordre intégré détruit le phénomène de saut pour la résolution (cité par Riis 2026) ;
  - Buss et Pitassi (1998) : le principe d'induction, chaîne de longueur n, a un degré NS de l'ordre de log n, avec majorant et minorant presque optimaux.
- **Hypothèse à tester, pas un résultat.** Si la croissance existe, elle pourrait être logarithmique en r et non linéaire. Le majorant r + 5 du cycle 87 (sur ℚ) pourrait alors être amélioré par un découpage dichotomique des niveaux, à la Buss et Pitassi. Les valeurs D_col = 4, 4, 7, 8, 8 pour r = 1 à 5 ne tranchent pas. C'est le deuxième échec possible du cadrage T1, une croissance seulement logarithmique, vu ici sous un autre angle.

## 4. Question 2 : passage de 𝔽_p à ℚ

**Énoncé** `[Inférence du bibliothécaire, démonstration complète pour NS]`. Soit G un graphe. Il existe un ensemble fini E(G) de premiers tel que d_NS^{𝔽_p}(G) = d_NS^ℚ(G) pour tout p ∉ E(G). En particulier :

  si d_NS^{𝔽_p}(G) ≥ m pour une infinité de premiers p, alors d_NS^ℚ(G) ≥ m,

et la réciproque vaut aussi.

*Preuve.* Posons D = d_NS^ℚ(G), qui est fini puisque G n'est pas 3-coloriable.
1. *d^{𝔽_p} ≤ D pour presque tout p.* On prend une réfutation de degré D sur ℚ et on multiplie par un dénominateur commun : Σ g_q·q = c, avec g_q ∈ ℤ[x], c ∈ ℤ non nul et deg(g_q·q) ≤ D. Les axiomes de P(G) sont à coefficients entiers. Pour p ∤ c, on réduit modulo p et on divise par c : on obtient une réfutation de degré au plus D sur 𝔽_p. C'est l'argument du cadrage T1.
2. *d^{𝔽_p} ≥ D pour presque tout p.* Pour chaque d < D, l'existence d'une réfutation de degré d est un système linéaire A_d·y = e₁, à matrice entière. Les colonnes de A_d sont les produits μ·q de degré ≤ d, et e₁ est le vecteur du monôme 1. Il n'a pas de solution sur ℚ, donc rang([A_d | e₁]) = rang(A_d) + 1, et un mineur non nul M_d de [A_d | e₁] porte sur rang(A_d) + 1 lignes. Pour p ∤ M_d, on a rang_{𝔽_p}([A_d | e₁]) ≥ rang(A_d) + 1 > rang_{𝔽_p}(A_d), donc aucune réfutation de degré d n'existe sur 𝔽_p.
3. On prend pour E(G) les diviseurs premiers de c et des M_d, pour d < D. Cet ensemble est fini. ∎

**Remarques.**
- *Dépendance en G.* E(G) dépend de G. Une minoration uniforme sur ℚ ne donne donc pas de minoration pour un p fixé sur toute la famille. Pour les G_{k,r}, 2 ∈ E(G_{k,r}) dès que d^ℚ ≥ 5 (C-499 et C-501). Le même raisonnement redonne la proposition 3.1 du cycle 87 : tout design sur ℚ a un dénominateur divisible par chaque premier de E(G) où le degré tombe.
- *Conséquence pour la question 1.* Si f et 𝒫 répondent « oui » à la question 1, alors pour chaque (k, r) il existe p ∈ 𝒫 \ E(G_{k,r}), et d_NS^ℚ(G_{k,r}) ≥ f(min(k, r)). En particulier, d_NS^ℚ(G_{k,k−1}) ≥ f(k − 1) → ∞ : c'est le lemme L(d) du cycle 87 pour tout d.
- *Calcul polynomial* `[Inférence, esquisse]`. L'étape 1 vaut aussi : on chasse les dénominateurs ligne à ligne. Pour l'étape 2, l'espace des lignes de degré ≤ d dérivables est la limite d'une suite finie de sous-espaces. Chacun s'obtient par un calcul de rang sur des matrices entières : intersection avec les polynômes de degré ≤ d − 1, puis multiplication par les variables. Hors d'un ensemble fini de premiers, tous ces rangs coïncident avec ceux sur ℚ. L'égalité d_PC^{𝔽_p} = d_PC^ℚ pour presque tout p en découle. C'est à rédiger avec soin : il faut contrôler les réseaux sur ℤ_(p), pas seulement les rangs.
- *Antériorité.* Je n'ai trouvé aucune source qui énonce ce transfert pour le degré de réfutation. La seule recherche web dédiée rend une prépublication sur un théorème d'écart de type Koiran (résolubilité modulo p d'un système entier), non lue, qui ne porte pas sur le degré. Le lemme 2.5 de Riis 2026 traite l'extension de corps à caractéristique fixée, pas le changement de caractéristique. Buss et al. 2001 montrent que, sur une famille, le degré peut différer linéairement d'une caractéristique à l'autre : c'est cohérent avec la dépendance de E(G) en G. Statut proposé : **folklore, démontré ici, à faire relire.**

## 5. Première étape qui reste à prouver

Voici, dans l'ordre, ce qu'il faudrait pour déduire la question 1 du critère d'Euler. Rien n'est démontré.

1. **Lire le théorème 6.1 de Krajíček 2000** (l'article est payant, il faut l'accès de l'auteur du carnet). Il faut savoir si le cadre admet des relations intégrées dans la structure qui indexe la famille (successeur cyclique, ordre des niveaux), ou seulement le langage pur d'un univers [n] avec des constantes. Si seul le langage pur est admis, la famille G_{k,r} sort du cadre : c'est l'issue (a) du cadrage T1, et le premier test se termine par une lecture.
2. **Uniformiser la diagonale.** Il faut écrire G_{N+1,N} comme une famille définie au premier ordre, avec une seule sorte de taille N. Le cycle a 2N + 3 sommets et les niveaux vont de 0 à N : les deux sortes sont définissables dans [0, 2N + 2]. Il faut ensuite vérifier les hypothèses de sortes d'indices.
3. **Lemme à démontrer (cœur de la question 1, sous l'hypothèse du cadre).** Pour une infinité de premiers p impairs et pour tout ν ≥ 1, il faut une structure D munie d'une caractéristique d'Euler forte à valeurs dans ℤ/p^ν ℤ, avec la règle des fibres. Dans D, le graphe défini doit avoir une infinité de niveaux et une 3-coloration propre définissable. D'après le § 3.2, il faut un nombre infini de niveaux, et le cycle doit rester « refermé » au sens des fenêtres de la proposition 2.6. L'obstruction de parité, qui n'existe qu'en caractéristique 2, laisse la place libre pour p impair. Aucune construction de ce type n'a été trouvée dans les sources lues.
4. **La restriction à une classe de résidus est sans conséquence** `[Inférence]`. Le critère ne conclut que pour les tailles N assez grandes avec N ≡ χ mod p^ν, où ν dépend du degré d visé. Or le cycle 87 donne les homomorphismes G_{k,r} → G_{k',r} pour k' ≤ k et G_{k,r} → G_{k,r−2}, donc d(G_{k,r}) ≥ d(G_{k',r'}) dès que k ≥ k', r ≥ r' et r ≡ r' (mod 2) (niveau 2, C-501). Pour (k, r) donné, avec m = min(k, r), on choisit N ≤ m − 1 dans la bonne classe modulo p^ν et de la parité de r. Le lemme chinois le permet, puisque p est impair, avec N ≥ m − 1 − 2p^ν. On obtient d(G_{k,r}) > d dès que m ≥ N₀(d) + 2p^{ν(d)} + 1. La fonction f(m) = max{d : m ≥ N₀(d) + 2p^{ν(d)} + 1} tend vers l'infini. La croissance sera très lente si ν(d) croît vite.
5. **La forme probable de la réponse.** Krajíček 2001 ne donne que log N pour NS et log log N pour PC. Riis 2026 donne du linéaire, mais seulement dans le cadre symétrique. L'analogie avec le principe d'induction (§ 3.3) suggère, pour la direction des niveaux, une croissance au plus logarithmique si elle existe. Ces deux pistes sont compatibles, mais aucune n'est démontrée.

**Si la piste du critère échoue.** La question 1 revient au lemme L(d) du cycle 87, attaqué directement par des designs sur 𝔽_p, à dénominateurs premiers à p. La question 4 de l'énoncé, en particulier G_{4,3} au degré 6 sur 𝔽₃, 𝔽₅ et 𝔽₇, dira si un premier impair se comporte comme 2, à degré borné, ou comme les grands premiers.

**Question restée sans réponse dans la littérature.** Existe-t-il une version du critère d'Euler, ou de la classification de Riis, pour des familles munies d'un ordre intégré, ou d'un groupe d'automorphismes non symétrique (cyclique ou diédral) ? Riis 2026 la laisse ouverte (« does not automatically cover »).

## 6. Bilan par question de l'énoncé

| Question | Ce que dit la littérature | Ce qui reste |
|---|---|---|
| 1. Croissance modulo p | Aucun théorème publié ne s'applique. Le critère d'Euler (Krajíček 2000) est le cadre le plus général, mais G_{k,r} n'entre pas dans sa version symétrique (Riis 2026). La version définissable n'est pas vérifiée. | Les étapes 1 à 3 du § 5. L'étape 4 est faite (`[Inférence]`). |
| 2. 𝔽_p vers ℚ | Vrai, et c'est une équivalence : égalité des degrés hors d'un ensemble fini de p, qui dépend de G (§ 4). Folklore, sans source trouvée. | Relecture ; rédaction du cas PC. |
| 3. Calcul polynomial | Krajíček 2001 : log log N dans le cadre symétrique ; Riis 2026 : NS et PC ont le même spectre de dureté dans son cadre. | Rien d'applicable directement. |
| 4. Petits cas | Aucune valeur publiée pour G_{k,r} en caractéristique impaire. Cycle 87 : 5 sur 𝔽₃ pour cinq petits graphes. | Calcul. |

## 7. Sources consultées

| Référence | Version lue | Statut | Apport |
|---|---|---|---|
| Krajíček 2019, chap. 16.5 et 20 | extraction locale, p. 349 et p. 447–455, bibliographie | `[lu dans Krajíček 2019]` | Critère d'Euler (p. 455), bornes log et log log, frein de la théorie des représentations (p. 349), Máté (p. 454) |
| Krajíček 2000, doi:10.1112/S0024611500012557 | notice de l'éditeur | `[résumé seulement]` | Familles uniformes par un paramètre N, structures d'Euler, critère |
| Krajíček 2001, doi:10.1215/ijm/1258138254 | extraits de moteur de recherche | `[résumé seulement]` | Ω(log log N) pour PC et Ω(log N) pour NS ; modules de tabloïdes |
| Riis 2026, arXiv:2611.07280 | HTML v1 : introduction, § 2, § 11, § 13 (début), bibliographie | `[lu]` | Cadre symétrique, classification T1 à T4, critère suffisant sans réciproque, structures intégrées exclues |
| Riis 2008 ; Riis et Sitharam 2001 ; Dantchev et Riis 2003 ; Beame et Riis 1998 ; Buss 1998 ; Krajíček et Scanlon 2000 ; Part, Thapen et Tzameret 2025 ; Ajtai (rapport ECCC 1994) | par l'introduction, le § 11 et la bibliographie de Riis 2026 | `[résumé seulement]` | Antécédents, ordre intégré, designs, caractéristique 0 (Riis et Sitharam) |
| Buss et Pitassi 1998 | page de l'auteur | `[résumé seulement]` | Induction : degré NS logarithmique |
| Buss et al. 2001 | page de l'auteur, par moteur de recherche | `[résumé seulement]` | Écarts linéaires entre caractéristiques |
| Simons, Tardif et Wehlau 2016, arXiv:1601.04642 | page `abs/` | `[résumé seulement]` | Système linéaire et coindice pour les Mycielski généralisés |
| Atserias et Ochremiak 2019, arXiv:1711.07320 | page `abs/` | `[résumé seulement]` | Transfert par le gabarit |
| Máté 1990 | notice inaccessible (403) ; Krajíček 2019, p. 454 | `[lu dans Krajíček 2019]` | Reformulation par la 3-coloration |
| Romero et Tunçel 2022 ; Lauria et Nordström 2017 ; Conneryd et al. 2023 ; De Loera, Hillar, Malkin et Omar 2010 ; Youngs 1996 | dossier du cycle 87 | `[repris du dossier CYC-0087]` | Bornes connues sur la coloration ; structure projective |

**Requêtes web** (termes mathématiques seulement, aucune donnée du projet) :
- titre de Krajíček 2000 et « abstract » ;
- titre de Krajíček 2001 et « abstract unbounded degree » ;
- titre de Buss et Pitassi 1998 et « logarithmic degree » ;
- titre de Buss et al. 2001 et « abstract » ;
- « Nullstellensatz degree lower bound over rationals follows from lower bound over F_p for infinitely many primes reduction modulo p proof complexity ».

**Pages lues** :
- [arXiv:2611.07280](https://arxiv.org/abs/2611.07280) et son [rendu HTML](https://arxiv.org/html/2611.07280v1) ;
- [notice de Krajíček 2000 chez l'éditeur](https://cambridge.org/core/journals/proceedings-of-the-london-mathematical-society/article/abs/uniform-families-of-polynomial-equations-over-a-finite-field-and-structures-admitting-an-euler-characteristic-of-definable-sets/64FEF27F84696B758A63899F466E245D) ;
- [arXiv:1601.04642](https://arxiv.org/abs/1601.04642) ;
- [arXiv:1711.07320](https://arxiv.org/abs/1711.07320) ;
- [page de Buss sur l'induction](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/modusponens/index.html).

La page de Project Euclid pour Krajíček 2001 est revenue vide, et la notice ACM de Máté 1990 a été refusée au robot (403).

**Bibliographie.** Les travaux sans ligne au registre maître sont dans `memoire/bibliographie-a-integrer/2026-12-07-cyc91-litterature.csv`. Les autres y figurent déjà : BIB-07929, BIB-07930, BIB-07933 à BIB-07940, BIB-07424, BIB-07820, BIB-07866, BIB-07885, BIB-07922.
