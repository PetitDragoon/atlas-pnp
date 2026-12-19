---
aliases:
  - "Résolution · Le permanent exige-t-il un circuit arithmétique de taille superpolynomiale ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique.md"
---

# Résolution · Le permanent exige-t-il un circuit arithmétique de taille superpolynomiale ?

Statut — Résultats annoncés (Anthropic et OpenAI, novembre 2026), non vérifiés par un mathématicien. Énoncés Lean lus, compilation présumée par l’éditeur, non rejouée. Méthodes tirées des deux lectures complètes du 29 novembre 2026 par deux contextes Claude Opus 5.5.  
Relevé — 2026-11-29  
Mots-clés — VP, VNP, permanent, cycle hamiltonien, circuit arithmétique, borne inférieure, rang sur coupures équilibrées, spectre asymptotique de Strassen, espace CAT(0), longueur de fil, raccourcissement, dichotomie, diagonalisation, compression, géométrisation, contradiction, mesure qui ne plafonne pas  
Concepts — transfert, borne, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 1)

## Questions et réponses
**Comment montrer qu’un polynôme explicite ne peut pas être calculé par une suite courte d’additions et de multiplications, quand toutes les mesures de rang connues plafonnent ?** En changeant le rang en distance. Un petit calcul découpe le polynôme en morceaux de petit rang à travers des coupures équilibrées d’un réseau. Ce rang devient une longueur dans un espace géométrique. Ou bien cet espace est rigide, et la longueur force un grand calcul. Ou bien il se contracte, et la contraction permet de rejouer le calcul supposé plus vite que lui-même, ce qui est contradictoire.

**Comment les preuves d’Anthropic et d’OpenAI obtiennent-elles VP ≠ VNP ?** Anthropic mesure le rang par un « point spectral », variante du spectre asymptotique de Strassen, dans des espaces à courbure négative ou nulle (CAT(0)). Le cas plat donne la borne par des concentrateurs euclidiens ; le cas contractant aboutit à une « diagonalisation indirecte » (théorème K.6). OpenAI mesure des longueurs de fils dans l’espace euclidien : sans raccourcissement strict, le rang sur coupures équilibrées force la borne ; avec un raccourcissement, le rejeu et la compression itérée mènent à une contradiction. Les bornes sont 2^(c·(log m)^(4/3)) portes chez Anthropic et exp(Ω((log n)^(5/4))) chez OpenAI.

**Pourquoi ces preuves ne donnent-elles rien sur les circuits booléens ?** Elles lisent le polynôme formel calculé : sa partie multilinéaire ou sa composante de bas degré. Un circuit booléen peut ajouter des termes en x² − x qui changent ces parties sans changer aucune valeur sur les entrées 0 et 1. Le degré du circuit n’est pas l’obstacle, car l’homogénéisation de Strassen le neutralise.

## En mots simples

On veut prouver qu’une certaine formule de calcul ne peut pas s’écrire avec peu d’opérations. Les mesures habituelles comptent la richesse des morceaux que l’on obtient en coupant le calcul en deux, mais des objets très simples atteignent déjà les plus grandes valeurs de ces mesures. La solution transforme cette richesse en longueur dans un espace, puis distingue deux cas sans savoir lequel est vrai. Si l’espace ne se laisse pas raccourcir, la longueur impose un grand calcul. S’il se laisse raccourcir, ce raccourci permet au calcul supposé de se simuler lui-même plus vite qu’il ne s’exécute, ce qui est absurde.

## Ce qui a débloqué

- **Familles** — géométrisation, contradiction
- **Sphère de départ** — complexité et algorithmes (circuits arithmétiques), algèbre (polynômes formels)
- **Transformation** — remplacer le rang d’un polynôme à travers des coupures équilibrées par une longueur métrique (point spectral chez Anthropic, longueur de fil euclidienne chez OpenAI), puis raisonner par dichotomie sur la géométrie obtenue
- **Sphère d’accueil** — géométrie et topologie (géométrie métrique : espaces CAT(0), longueurs euclidiennes), logique et preuve (diagonalisation dans le cas contractant)
- **Outil** — chez Anthropic : inégalité de Bruhat–Tits (théorème C.1), dichotomie par compacité (théorème D.2), inégalité de Poincaré sur des groupes unitriangulaires et dualité de Strassen (théorèmes F.6, G.2), accélérateurs et diagonale (annexe K) ; chez OpenAI : raccourcissement strict (définition 2.1), théorème d’étirement (section 3), lemme de rejeu (section 6), compression itérée par époques (lemme 7.1) — ancrage : « Les points spectraux du premier manuscrit et les fils euclidiens du second transforment le rang en une longueur. Si les fils ne se raccourcissent pas, cette longueur impose un grand circuit. Un raccourcissement, lui, permet de rejouer le calcul universel supposé et conduit à une contradiction. »
- **Hypothèse qui rend l’outil applicable** — le circuit calcule un polynôme formel, dont on lit la partie multilinéaire ou de bas degré ; la classe VNP somme sur toutes les exécutions d’un calcul universel, ce qui fournit la somme exponentielle que la diagonalisation exploite sans choisir de témoin — ancrage : « Cas contractant : un petit circuit donne un « accélérateur » qui évalue la partie de bas degré d’une somme sur les exécutions d’un automate universel »
- **Forme d’obstacle levé** — il fallait une mesure de complexité qui ne plafonne pas, alors qu’on savait seulement des mesures de rang que des objets simples saturent déjà — ancrage : « Les mesures habituelles comptent la richesse des morceaux que l’on obtient en coupant le calcul en deux, mais des objets très simples atteignent déjà les plus grandes valeurs de ces mesures. »
- **Ce que l’outil ne donne pas** — une borne polynomiale forte : les deux bornes, 2^(c·(log m)^(4/3)) et exp(Ω((log n)^(5/4))) d’après [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|la fiche des deux preuves]], sont superpolynomiales mais restent en deçà de n^(log n) = 2^((log n)²) ; le cas de la dichotomie qui est vrai ; le passage aux circuits booléens ; une analyse de la relativisation et de l’algébrisation, que les articles ne font pas
- **Rapport aux barrières** — relativisation : non analysé (les deux articles disent ne pas l’avoir analysée ou n’en parlent pas) ; preuves naturelles : non analysé (Anthropic note que ses points spectraux ne sont pas explicites, sans prétendre contourner la barrière) ; algébrisation : non analysé

## Comment la preuve marche

Chez Anthropic (lecture, section 2) :

1. Un tenseur de rang au plus s à travers une coupure se restreint à un réseau de fils ; un point spectral le mesure par une longueur (section 2.2, lemme A.3).
2. Une identité pour deux fils croisés donne l’inégalité de Bruhat–Tits : les « prix » sont des espaces CAT(0) (théorème C.1).
3. Dichotomie (théorème D.2) : cas plat ou cas contractant ; on ne sait pas lequel vaut, même sur ℝ.
4. Cas plat : le polynôme du réseau complet se réduit au permanent ou au cycle hamiltonien ; un circuit à s portes l’écrit en termes de rang au plus s sur des coupures équilibrées, et des concentrateurs euclidiens forcent log s ≥ ℓn^(3/2)/16 (section 2.3, lemmes E.3 et E.4).
5. Cas contractant : un petit circuit donne un « accélérateur » qui évalue la partie de bas degré d’une somme sur les exécutions d’un automate universel ; après réduction à un corps fini et transport à toutes les échelles supérieures, un programme appliqué à lui-même donne v = 1 + v (annexe K, théorème K.6).

Chez OpenAI (lecture, sections 2 à 9) : sans raccourcissement, déplacer un nœud central économise du fil si le rang est petit, d’où la borne (section 2.1) ; avec un raccourcissement strict, le rejeu du circuit supposé dans un grand réseau, payé environ par son degré, et la compression itérée conduisent à une identité de comptage contradictoire (sections 3 à 9).

Les deux bornes valent pour toute taille assez grande, et non pour une infinité de tailles seulement.

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les renvois dans les démonstrations du [manuscrit d’Anthropic](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf) et du [manuscrit d’OpenAI du 23 novembre, révision 3344da59](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/VP-and-VNP-are-different-November-23-2026/build/Paper.tex). Le tableau retient les étapes décisives. La [liste détaillée](../../../laboratoire/02_LITERATURE/vp-vnp-geometrie-metrique-travaux-anterieurs.md) situe chaque emprunt et distingue les outils de formalisation.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| V. Strassen, *The asymptotic spectrum of tensors* | 1988 | Anthropic, A.5 et G. La dualité transforme le contrôle des distances en identités de réacheminement. | à verser |
| I. D. Berg et I. G. Nikolaev, *Quasilinearization and curvature of Aleksandrov spaces* | 2008 | Anthropic, C.5 et O. L’inégalité à quatre points sert à reconnaître le cas d’égalité du lemme C.4(f). | à verser |
| L. G. Valiant, S. Skyum, S. Berkowitz et C. Rackoff, *Fast parallel computation of polynomials using few processors* | 1983 | Anthropic, lemme E.4. Un petit circuit donne des termes de petit rang sur des coupures équilibrées. OpenAI rapproche sa décomposition du § 2.1 du même travail. | à verser |
| D. Eisenbud, *Commutative Algebra with a View Toward Algebraic Geometry* | 1995 | Anthropic, annexe K. Le passage à un corps fini permet de transporter l’accélérateur avant la diagonalisation. | à verser |
| L. G. Valiant, *Completeness classes in algebra* | 1979 | Anthropic, E et M, et OpenAI, corollaire 1.2. Les projections transfèrent la borne aux polynômes complets, avec la restriction de caractéristique pour le permanent. | à verser |
| Pierre Cartier, *Une nouvelle opération sur les formes différentielles* | 1957 | OpenAI, § 5. L’opération sur les différentielles sert à extraire les résidus nécessaires au calcul au bord. | à verser |
| K. E. Batcher, *Sorting networks and their applications* | 1968 | OpenAI, § 6. Le réseau de tri permet de rejouer un calcul en contrôlant les accès à la mémoire. | à verser |
| Claude (Anthropic), *A 2^{o(n)} Time Algorithm for 3-SAT* | 2026 | OpenAI, § 8. Le croisement de deux dispositions sur une grille apporte le dernier gain de longueur. | [[1 - Fiches de fond/11-sat-sous-exponentiel\|notice du carnet et dépôt Anthropic]] |

## Ce qui avait échoué avant

- Méthodes de rang : elles échouent sur le rang tensoriel, selon le rappel d’Anthropic, d’où le passage aux points spectraux.
- Obstructions d’occurrence du programme de géométrie de la complexité : OpenAI rappelle leur échec en cas de grand rembourrage. C’est une impossibilité démontrée pour cette approche, pas pour la séparation elle-même.
- Barrière des preuves algébriquement naturelles (travaux cités par les deux articles) : les articles ne prétendent pas la contourner. Anthropic note que ses points spectraux, obtenus par le lemme de Zorn, ne sont « pas explicites du tout ».
- Aucune des deux preuves n’emploie les représentations de groupes ni les orbites, voie longtemps attendue.


## Corrections

- 2 décembre 2026 : signalé par la repasse GPT (lot 1), vérifié sur la source et corrigé par l’auteur de la fiche. Deux formulations précisées. « Courbure négative » est devenu « courbure négative ou nulle » : le cadre CAT(0) admet le cas plat, que la fiche utilise. « Les deux bornes restent sous la quasi-polynomiale » était ambigu, car les bornes sont quasi-polynomiales au sens large (2^{polylog}) ; la fiche donne maintenant leurs valeurs et les situe sous n^(log n).

## Sources

- Anthropic, dépôt `anthropics/formal-math`, dossier `vp-vnp`, article de 70 pages et énoncés Lean ; [lecture complète](../../../laboratoire/02_LITERATURE/veille-vp-vnp/lecture-anthropic.md), sections 1 à 3, annexes D, K, L, M, Q `[lu]` par un contexte Claude Opus 5.5.
- OpenAI, dépôt `openai/math`, révision 3344da59, TeX de 30 pages et énoncés Lean ; [lecture complète](../../../laboratoire/02_LITERATURE/veille-vp-vnp/lecture-openai.md), sections 1 à 9 `[lu]` par un contexte Claude Opus 5.5, preuves non vérifiées.
- Lecture comparée : [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|deux preuves de VP ≠ VNP par la méthode]] ; contexte : [[1 - Fiches de fond/12-vp-vnp|fiche 12]] ; obstacle du passage au booléen : [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|blocage de la partie multilinéaire]].

## Autres questions

**Comment exclure un calcul arithmétique court quand des calculs simples atteignent déjà les plus grandes valeurs de la quantité que l’on mesure ?** Les deux manuscrits annoncent une borne superpolynomiale sur le nombre de portes pour le polynôme du cycle hamiltonien sur tout corps et pour le permanent en caractéristique différente de deux. Les points spectraux du premier manuscrit et les fils euclidiens du second transforment le rang en une longueur. Si les fils ne se raccourcissent pas, cette longueur impose un grand circuit. Un raccourcissement, lui, permet de rejouer le calcul universel supposé et conduit à une contradiction.

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|Comment les deux preuves annoncées de VP ≠ VNP s’y prennent-elles ?]] (s’appuie sur la lecture comparée des deux preuves dans)
- compare : [[2 - Constatations du laboratoire/2026-11-29-blocage-borne-a-toute-longueur|Blocage · Comment garantir la difficulté à toute longueur, et non de loin en loin ?]] (relie la borne obtenue à toute taille assez grande à l’obstacle décrit dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique.md`](../../../fiches/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique.md)
