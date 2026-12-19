---
aliases:
  - "Ce que pequalnp.com apporte à nos travaux sur les circuits, les coupures et les parités"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-pequalnp-circuits-coupures-et-parites.md"
---

# Ce que pequalnp.com apporte à nos travaux sur les circuits, les coupures et les parités

Statut — Veille comparative. Sources primaires et déclarations Lean externes consultées. Deux exemples finis contrôlés localement.  
Relevé — 2026-11-28  
Mots-clés — pequalnp.com, Open Goat, dernière porte, minimalité des circuits, fonction d’arête, couverture de sommets, largeur booléenne, voisinages, projection existentielle, Shuo Pang, principe des tiroirs, couronne, entrées one-hot  
Concepts — promesse, meta, modele, compression, borne, affine, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment reconnaître qu’un circuit a exactement une porte de trop quand on sait qu’il est à une porte près du minimum ?** Sur la famille construite, le circuit a une porte de trop exactement quand la formule codée admet une solution. Savoir tester la minimalité sur cette famille suffirait donc à décider si la formule a une solution.

**Sur quelle promesse de minimalité de circuits porte le lemme L-meta-444 d’Open Goat ?** La réduction construit un circuit minimal si la chaîne est hors SAT et dont la taille dépasse l’optimum d’une porte si elle code une formule satisfiable. Inverser le verdict de minimalité décide SAT sur cette famille.

**Pourquoi cette réduction ne se transporte-t-elle pas immédiatement aux passages de taille M vers M+1 du laboratoire ?** Le dépôt compte les portes ET, OU et NON d’un circuit donné. Le laboratoire étudie des fonctions avec les seize portes binaires B₂. XOR coûte une porte dans ce dernier modèle, et l’écart exact d’une porte doit être justifié dans la base cible.

## En mots simples

On construit un circuit à partir d’une chaîne de bits. Si la chaîne décrit une formule qui admet une solution, une porte peut être économisée. Dans tous les autres cas, le circuit est déjà aussi petit que possible. Pour garder cet écart quand on change les portes autorisées, il faut savoir combien coûte le même calcul avec les nouvelles portes.

## Ce qui a débloqué

- **Familles** — réduction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Traduire la satisfaisabilité en un écart exact entre la taille d’un circuit donné et son minimum.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Construction polynomiale du circuit soumis au test de minimalité. — ancrage : « Son lemme L-meta-444 construit en temps polynomial un circuit à partir d’une chaîne binaire. »
- **Hypothèse qui rend l’outil applicable** — Le coût compte chaque porte ET, OU ou NON avec au plus deux entrées. — ancrage : « La réduction compte toutes les portes ET, OU et NON, avec au plus deux entrées par porte. »
- **Forme d’obstacle levé** — Un simple verdict de minimalité distingue les deux cas de satisfaisabilité. — ancrage : « Un décideur de minimalité sur ces circuits donnerait donc un décideur de SAT en inversant la réponse. »
- **Ce que l’outil ne donne pas** — Le passage à la base de toutes les portes binaires peut modifier l’écart d’une porte.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## SAT peut déterminer si un circuit dépasse son minimum d’une seule porte

Notre cycle CYC-0027 étudie des **fonctions** de taille minimale M dont une perturbation a pour taille minimale M+1. Open Goat étudie une autre entrée, un **circuit donné**, avec la promesse qu’il est optimal ou dépasse l’optimum d’une porte. Son lemme L-meta-444 construit en temps polynomial un circuit à partir d’une chaîne binaire. Si la chaîne code une formule satisfiable, le circuit construit a exactement une porte de trop. Pour toute chaîne hors de SAT, il est minimal. Un décideur de minimalité sur ces circuits donnerait donc un décideur de SAT en inversant la réponse. La réduction ne fournit ni ce décideur ni le nombre de fonctions qui traversent les couches de notre cycle. [Déclaration Lean à la révision consultée](https://github.com/open-goat/pequalnp-proofs/blob/ea8129bf1fe96b39a1498f169a48f7698ed39527/lean/PEqualNP/Outside/L_meta_444.lean) · [Reçu et corrections du registre](https://data.pequalnp.com/data/lemma/L-meta-444.acb6c9bc3bea.json) · [[2 - Constatations du laboratoire/2026-11-28-orientations-49-50|Notre passage entre tailles adjacentes]]

La réduction compte toutes les portes ET, OU et NON, avec au plus deux entrées par porte. Nos cycles Gap-MCSP admettent les seize fonctions binaires de la base B₂. Par exemple, XOR coûte une porte en B₂ et aucune des trois portes du modèle externe ne calcule XOR à elle seule. Pour transporter un résultat à une porte près, il faudrait un argument qui contrôle cet écart de coût. [[1 - Fiches de fond/36-distinction-tables-masquees-gap-mcsp|Notre convention de taille]] · [Explication du projet](https://data.pequalnp.com/data/article/A-034.5f6a84bb2537.json)

## Des tailles minimales exactes et une limite au partage des coûts

On allume certains sommets d’un graphe G. La fonction d’arête vaut 1 si les deux extrémités d’au moins une arête sont allumées. Pour une forêt contenant une arête, son coût minimal en portes ET/OU/NON est |E| + τ(G) − 1, où τ(G) est le nombre minimal de sommets qui touchent toutes les arêtes. La note déduit cette égalité de deux bornes vérifiées séparément. Pour un cycle à n ≥ 5 sommets, un énoncé Lean donne directement le minimum n + ⌈n/2⌉ − 1. Sur le carré, extrapoler la formule donnerait 5 alors que 3 portes suffisent : on calcule (x₀ OU x₂) ET (x₁ OU x₃). Les quatre entrées sont essentielles, donc deux portes à deux entrées ne suffisent pas. La note présente l’antériorité comme une question ouverte. [Note 1, sections 1 et 6](https://pequalnp.com/papers/note-1) · [[1 - Fiches de fond/05-circuits|Notre fiche sur l’élimination de portes]]

Le plan du site étudie également des graphes bipartis pour lesquels **exactement une ligne et une colonne** sont choisies. Sur cette promesse, un graphe qui accepte si les deux indices sont nuls ou s’ils sont tous deux non nuls admet un circuit d’au plus 4 portes avec NON. Sans négation, il en faut exactement 2n − 1, pour n ≥ 2 indices de chaque côté. Autre exemple, une couronne de taille 4 × 4, où l’arête relie deux indices différents, exige au moins 11 portes ET/OU. Deux couronnes disjointes, considérées comme un seul graphe sur la même promesse, se calculent en au plus 21 portes. Notre documentation traite déjà la réutilisation d’une porte ; ce témoin chiffre ce que coûterait l’addition naïve des deux minorants. [Famille à quatre portes](https://data.pequalnp.com/data/article/A-052.5e270f73e9fb.json) · [Plan et références des deux couronnes](https://data.pequalnp.com/data/plan_v2.95b8a1e85377.json) · [[1 - Fiches de fond/31-partage-certificats-gap-mcsp|Notre fiche sur le partage]]

Le seuil de leur piste vers **NP ⊄ P/poly** est précis. Poser n = 2ᵏ. L-meta-12318 suppose une conversion quantitative de circuits, une famille de graphes dont le langage d’adjacence binaire est dans NP et un entier d ≥ 1 tel que, pour tout k assez grand, le coût ET/OU sur les entrées promises dépasse 4n + ⌊n/d⌋. Le lemme vérifie l’implication. Pour la couronne, dès n ≥ 7, les bornes publiées encadrent ce coût entre 3n + 1 et 3n + 4⌈√n⌉ − 9. La borne supérieure écarte donc cette famille comme témoin du seuil asymptotique. [Implication et hypothèses exactes](https://data.pequalnp.com/data/lemma/L-meta-12318.ee2388892800.json) · [Minorant](https://data.pequalnp.com/data/lemma/L-meta-18487.7fa6507dd7b3.json) · [Majorant](https://data.pequalnp.com/data/lemma/L-meta-19062.cfdeefc512c5.json)

## Un rang exact pour les tables de comptage à une coupure

Chaque arête uv impose la clause (¬xᵤ OU ¬xᵥ). Les ensembles de sommets allumés autorisés sont les ensembles indépendants. Coupons le graphe en deux. Pour chaque choix des sommets conservés à gauche et à droite, inscrivons dans une table le nombre d’ensembles indépendants du graphe restant. Supposons que, sur chaque rive, les sommets qui portent les arêtes traversantes soient deux à deux non adjacents. **Le rang de la table, sur tout corps, est le nombre d’unions distinctes de voisinages à droite** obtenues en choisissant un sous-ensemble des sommets de frontière à gauche. L-lib-1237 formalise la factorisation entière avec des inverses d’un côté qui donne cette égalité. L’invariant des unions de voisinages figure déjà dans les travaux sur la largeur booléenne. Notre fiche précédente donnait une autre formule de rang, pour des contraintes affines. [Preuve Lean](https://github.com/open-goat/pequalnp-proofs/blob/ea8129bf1fe96b39a1498f169a48f7698ed39527/lean/PEqualNP/Outside/L_lib_1237.lean) · [Bui-Xuan, Telle et Vatshelle](https://arxiv.org/abs/0903.4796) · [[1 - Fiches de fond/16-coupures-affines|Nos coupures affines]]

Exemple vérifié par énumération : deux sommets à gauche ont le même unique voisin à droite. Dans l’ordre des masques gauche ∅, {a}, {b}, {a,b}, les lignes sont (1,2), (2,3), (2,3), (4,5). Les deux premières donnent un déterminant −1, donc le rang vaut 2 sur tout corps. À l’autre extrême, un couplage de t arêtes disjointes traversant la coupure donne 2ᵗ voisinages distincts. Cette famille borne la compression linéaire de **cette table** alors que chacune de ses clauses se traite séparément. [Exposé du site](https://data.pequalnp.com/data/article/A-116.12fd1626cbe7.json)

## Une limite exacte pour les auxiliaires d’une CNF

Le prédicat visible est « il existe une paire dont les deux bits valent 1 », sur n paires disjointes. On veut l’écrire sous la forme « il existe un réglage de quatre bits cachés qui satisfait la CNF ». Si chaque clause peut contenir au plus six littéraux, visibles et cachés compris, une telle représentation existe **si et seulement si n ≤ 36**. À 36 paires, il faut exactement 88 clauses. À 37, même un nombre arbitraire de clauses de cette largeur est insuffisant. C’est un exemple quantifié du compromis entre largeur, longueur et variables auxiliaires, complémentaire de nos travaux sur les projections SAT. [Seuil de 36, L-lib-1152](https://data.pequalnp.com/data/lemma/L-lib-1152.dc90ec09a83d.json) · [Nombre de clauses, L-lib-1144](https://data.pequalnp.com/data/lemma/L-lib-1144.80818da54968.json) · [[1 - Fiches de fond/28-supports-sat-par-resolution|Nos supports SAT]]

## Une référence manquait dans notre état de l’art sur les parités

Notre fiche sur Braun donne un minorant en exp(Ω(N/log² N)) pour la longueur des réfutations du principe binaire des tiroirs en résolution sur les parités. Le théorème 7.2(e) de la prépublication de **Shuo Pang** donne exp(Ω(N)) pour N = 2ˡ cases et N < m = O(N) pigeons. L’amélioration vaut notamment pour m = N + 1, le cas de notre fiche. Pour certaines contradictions de Tseitin sur des expanseurs de degré fixé, le théorème 7.2(b) et le corollaire 7.3 montrent aussi que la longueur des preuves en résolution linéaire passe de O(N) en caractéristique q à exponentielle en caractéristique première p ≠ q. Il s’agit de la longueur d’une réfutation dans les systèmes considérés. Le résultat bibliographique est dû à Pang. [Prépublication, version du 24 octobre 2026, section 7](https://arxiv.org/html/2610.00837v2#S7.SS1) · [Entrée du site qui la cite](https://data.pequalnp.com/data/lemma/L-pcx-048.b4abe94de87d.json) · [[1 - Fiches de fond/10-parites|Notre fiche sur Braun]]

## Rapport avec le cycle sur les lampes

Le site donne un cercle de 60 lampes à liaisons alternativement rouges et bleues. Huit messages ont le même histogramme du nombre total de désaccords et, dans chaque classe de l’histogramme, la même somme du nombre de désaccords rouges. Compter les *paires* de désaccords rouges permet d’en distinguer les trois bits. **Le laboratoire possède déjà son propre témoin de perte d’information.** Dans CYC-0032, deux cercles de six lampes ont les mêmes 28 tailles d’intersections par paires entre huit événements interdits. Un seul trio distingue les cas et il reste respectivement zéro et une solution. L’apport du site est un autre objet où l’on sait décrire exactement quelle statistique restitue l’information perdue. [Construction à 60 lampes](https://data.pequalnp.com/data/article/A-089.c9be4181513e.json) · [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Notre témoin à six lampes]]

## Une cible Lean commune pour comparer les énoncés

Le module de définitions du projet fixe P, NP et les réductions de Karp sur des langages binaires, avec les machines de Turing de Mathlib et une borne polynomiale sur la longueur des témoins. Notre laboratoire possède déjà la spécification générale en français, le gel des cibles Lean et l’audit de correspondance pour les sous-problèmes. Le module externe offre une définition commune à laquelle confronter une future implication vers le problème général. [Définitions Lean à la révision consultée](https://github.com/open-goat/pequalnp-proofs/blob/ea8129bf1fe96b39a1498f169a48f7698ed39527/lean/PEqualNP/Defs/Base.lean) · [Spécification du laboratoire](../../../laboratoire/01_PROBLEM/PROBLEM_SPEC.md)

**Vérifications de cette veille.** Les fichiers Lean de L-meta-444 et L-lib-1237 à la révision citée ont la même empreinte SHA-256 que leurs reçus publics. Leurs preuves n’ont pas été recompilées au laboratoire. Les 16 affectations du carré et les 8 masques de la petite table d’ensembles indépendants ont été contrôlés localement. Les autres chiffres ci-dessus sont attribués à leurs sources. [Reçu de L-lib-1237](https://data.pequalnp.com/data/lemma/L-lib-1237.ce6be24c26af.json) · [Critères d’audit du laboratoire](../../../laboratoire/00_GOVERNANCE/QUALITY_GATES.md)

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-11-28-orientations-49-50|Dans quel sens traverse-t-on la frontière de 49 à 50 portes ?]] (compare la minimalité d’un circuit donné aux passages entre fonctions étudiés dans)
- compare : [[1 - Fiches de fond/16-coupures-affines|Un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées]] (rapproche le rang des tables d’ensembles indépendants du rang calculé dans)
- prolonge : [[1 - Fiches de fond/10-parites|Une borne assistée par IA sur les preuves qui manipulent des parités]] (complète par le minorant de Pang l’état des travaux sur)
- compare : [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Le trio qui distingue deux cercles de six lampes]] (compare les statistiques d’ordre supérieur avec le témoin fini de)
- compare : [[1 - Fiches de fond/07-magnification|Une petite borne ciblée suffirait-elle à séparer P et NP ?]] (compare le seuil 4n + n/d de L-meta-12318 vers NP hors de P/poly au seuil N^(1+ε) de la magnification exposée dans)

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-pequalnp-circuits-coupures-et-parites.md`](../../../fiches/2026-11-28-pequalnp-circuits-coupures-et-parites.md)
