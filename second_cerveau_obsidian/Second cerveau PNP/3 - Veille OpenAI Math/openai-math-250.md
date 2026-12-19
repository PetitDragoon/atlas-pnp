---
aliases:
  - "Famille 250 · Plonger un groupe dans un autre et raccorder deux états"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-250/README.md"
---

# Famille 250 · Plonger un groupe dans un autre et raccorder deux états

Statut — Appui local au recollement des transitions binaires de CYC-0044.  
Relevé — 2026-11-28  
Mots-clés — Boone–Higman, problème du mot, groupe simple, finitude homotopique, monoïde, composition de relations  
Concepts — decision, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 39)

## Questions et réponses

**Peut-on plonger un groupe décrit par un nombre fini de générateurs dans un groupe simple de présentation finie dès qu’on sait reconnaître les mots égaux à l’identité ?** Oui. Les deux premiers manuscrits partent d’un programme qui décide cette égalité. Le deuxième obtient même un espace classifiant du groupe d’accueil ayant un nombre fini de cellules dans chaque dimension.

**Dans quelle classe de groupes simples peut-on plonger un groupe de type fini à problème du mot décidable ?** Les auteurs obtiennent un groupe simple de présentation finie, et un texte associé renforce la finitude topologique en type F∞.

**Quand le produit de transitions de CYC-0044 est-il nul ?** La transition de a vers b peut précéder celle de c vers d seulement si b = c. Leur produit code alors le passage de a à d, sinon le produit nul rejette le raccord.

## En mots simples

On dispose de quelques générateurs et d’un moyen de dire si un mot représente l’identité. On cherche à traduire les générateurs dans un groupe plus grand tout en préservant les égalités entre mots et les distinctions entre éléments. Les deux premières constructions donnent un groupe simple dont les relations s’écrivent en nombre fini. Le deuxième texte contrôle aussi le nombre de cellules nécessaires à chaque dimension. Dans le troisième, on choisit d’avance un groupe qui accueille tous les groupes de présentation finie.

## Les trois manuscrits

Le problème du mot demande si une suite de générateurs et de leurs inverses représente l’identité d’un groupe. La taille d’une requête est la longueur de cette suite pour l’alphabet fixé. Un plongement traduit les générateurs dans un autre groupe en préservant toutes les égalités et toutes les inégalités. Les trois prépublications du 23 septembre 2026 demandent quelles propriétés on peut imposer au groupe d’accueil.

**M1 · La simplicité et une présentation finie.** Pour tout groupe $G$ engendré par un ensemble fini, le problème du mot est décidable si et seulement si $G$ se plonge dans un groupe simple de présentation finie. Un groupe simple est ici non trivial et ses seuls sous-groupes normaux sont le groupe entier et le sous-groupe trivial. Pour construire le plongement, les auteurs partent des générateurs et d’un programme qui décide le problème du mot. Dans la réciproque, deux recherches de preuves tournent en parallèle. L’une cherche une preuve que le mot vaut l’identité. L’autre ajoute le mot aux relations et cherche à prouver que tous les générateurs deviennent triviaux. Si le mot est non trivial, la simplicité garantit ce second résultat. Une des deux recherches aboutit pour chaque mot, sans délai polynomial annoncé [M1, p. 2, théorème 1.1 et p. 18, preuve]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-algebraic-envelopes-and-the-Boone-Higman-conjecture-September-23-2026/paper.pdf)

**M2 · La finitude dans chaque dimension.** Pour tout $G$ de type fini dont le problème du mot est décidable, il existe un groupe simple non trivial $H$ de type $F_\infty$ et un plongement de $G$ dans $H$. Le type $F_\infty$ signifie qu’un même espace classifiant de $H$ a un nombre fini de cellules dans chaque dimension. Dès la dimension deux, cela donne la présentation finie demandée par M1. Le choix de $H$ peut dépendre de $G$. Le décideur fourni pour $G$ peut prendre un temps arbitraire [M2, p. 2, théorème 1.1]. Pour construire l’action qui mène à $H$, les auteurs encodent un test d’égalité entre deux indices dans la multiplication d’un monoïde. C’est ce test qui sert au laboratoire [M2, p. 15, équation (3.13) et lemme 3.4]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Simple-F-infinity-overgroups-of-groups-with-decidable-word-problem-September-23-2026/paper.pdf)

**M3 · Un groupe d’accueil commun.** On peut choisir un même groupe $H$ de type $F_\infty$ pour y plonger tous les groupes de présentation finie. Ses sous-groupes de type fini sont exactement, à isomorphisme près, les groupes de type fini admettant une présentation dont les relations peuvent être énumérées par un algorithme. Ici, $H$ est choisi avant le groupe à plonger. Sa propriété d’universalité couvre les entrées dont le problème du mot est indécidable. Le théorème affirme le type $F_\infty$ de ce groupe d’accueil, sans clause de simplicité [M3, p. 1, théorème 1.1 et corollaire 1.2]. [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-universal-group-of-type-F-infinity-September-23-2026/paper.pdf)

## Ce qui a débloqué

M1 donne le groupe simple de présentation finie. M2 obtient aussi la finitude du nombre de cellules dans chaque dimension. Dans M3, le même groupe d’accueil convient à tous les groupes de présentation finie, sans hypothèse sur leur problème du mot.

- **Familles** — construction, algébrisation
- **Sphère de départ** — logique et preuve
- **Transformation** — Passer d’un décideur d’égalité pour les mots à une action dont on construit le groupe simple d’accueil.
- **Sphère d’accueil** — algèbre
- **Outil** — Encoder la comparaison entre deux indices dans un produit pour construire l’action de M2. — ancrage : « Pour construire l’action qui mène à $H$, les auteurs encodent un test d’égalité entre deux indices dans la multiplication d’un monoïde. »
- **Hypothèse qui rend l’outil applicable** — On dispose des générateurs en nombre fini et d’un décideur pour le problème du mot. — ancrage : « Pour construire le plongement, les auteurs partent des générateurs et d’un programme qui décide le problème du mot. »
- **Forme d’obstacle levé** — Conserver toutes les distinctions entre mots à l’intérieur d’un groupe simple qui a lui-même une présentation finie. — ancrage : « Pour tout groupe $G$ engendré par un ensemble fini, le problème du mot est décidable si et seulement si $G$ se plonge dans un groupe simple de présentation finie. »
- **Ce que l’outil ne donne pas** — La terminaison de la décision obtenue par énumération ne donne pas de délai polynomial.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que CYC-0044 doit raccorder

**Fait du laboratoire.** Sur le cercle du cycle, le mot public fixe chaque transition entre deux bits privés. Selon le bit public, les extrémités sont égales ou opposées. Deux blocs successifs doivent donner la même valeur à l’état qu’ils partagent, et le dernier doit se raccorder au premier. Sur le petit cercle, les quatre blocs sont chacun satisfaisables pour le mot public `0001`, alors que leur conjonction est impossible. Le cycle sait déjà découvrir les blocs de cette famille et compiler leur condition de fermeture. [Énoncé de CYC-0044](../../../laboratoire/01_PROBLEM/cycle-0044/spec.md) · [Bilan et limites](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Transfert du lemme de M2.** Prenons le groupe trivial agissant sur les deux bits. L’équation (3.13) donne $t_b s_c=1$ lorsque $b=c$ et $t_b s_c=0$ sinon, avec zéro absorbant. Codons la transition de $a$ vers $b$ par $E_{ab}=s_a t_b$. Le produit $E_{ab}E_{cd}$ vaut donc $E_{ad}$ si $b=c$, et zéro sinon. Le lemme 3.4 garantit que les quatre mots $s_a t_b$ sont des formes normales distinctes et non nulles. On peut ainsi raccorder deux relations en prenant l’ensemble des produits non nuls de leurs transitions. La réunion représente le « ou » existentiel entre chemins possibles. Une addition modulo deux perdrait deux chemins qui aboutissent au même couple.

**Contrôle sur les clauses.** Écrivons $I=\{E_{00},E_{11}\}$ pour conserver le bit et $J=\{E_{01},E_{10}\}$ pour le retourner. Le produit de deux retournements est $J^2=I$. Pour `0001`, le produit des transitions, liaisons d’égalité comprises, est $J$. Aucun couple diagonal n’y figure, donc aucun état initial ne ferme le cercle. Pour `0011`, le produit est $I$ et les deux choix initiaux conviennent. J’ai comparé ce calcul aux 20 clauses produites par le générateur avec $r=2$ et $d=1$, en essayant les 64 affectations des six bits privés pour chacun des 16 mots publics. Les deux décisions coïncident sur les 16 mots, dont huit sont acceptés. [Générateur du cercle](../../../laboratoire/07_EXPERIMENTS/CYC-0044/instances44.py)

**Portée.** Cette multiplication explique la décision après extraction des relations, pour des blocs ordonnés autour d’un cercle et reliés par un seul bit entre voisins. Pour une clause sur trois états partagés, le cycle montre que les trois projections binaires peuvent toutes être pleines alors que le triplet `000` est interdit. Le calcul à deux indices perdrait cette interdiction. Il ne fournit ni la découverte des blocs depuis une 3-CNF arbitraire ni une amélioration de la borne du cycle. [Preuve locale, § 1 et 6](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0044.md)

## Vérification et verdict

Lecture ciblée des textes paginés et contrôle visuel à 200 ppp des énoncés de M1 p. 2, M2 p. 2 et M3 p. 1, ainsi que de la multiplication de M2 p. 15. La contre-lecture a porté sur l’ordre des quantificateurs de M2 et M3, le sens du produit et la distinction entre existence et parité du nombre de chemins. Dans la révision figée, l’index Lean répertorie pour M3 la déclaration `OAI.UniversalFInfinity.universal_group_of_type_FInfinity`. Le relevé atteste cette inscription. Aucune compilation locale ni attestation de compilation tierce n’a été contrôlée. La lecture et le calcul ont été effectués par un seul lecteur, sans audit indépendant des trois démonstrations. [Configuration Lean associée à M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/UniversalFInfinity.json)

**Verdict.** La relation de M2 redonne exactement le test de compatibilité des états et la fermeture du petit cercle de CYC-0044. Les théorèmes de plongement ne donnent pas de borne de temps pour SAT.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1, M2 et M3 et leurs renvois dans les textes, à la révision citée dans la fiche. Les numéros entre crochets sont ceux des manuscrits. [M1, p. 34–35](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-algebraic-envelopes-and-the-Boone-Higman-conjecture-September-23-2026/paper.pdf#page=34) · [M2, p. 29–30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Simple-F-infinity-overgroups-of-groups-with-decidable-word-problem-September-23-2026/paper.pdf#page=29) · [M3, p. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-universal-group-of-type-F-infinity-September-23-2026/paper.pdf#page=18)

[Liste complète des 21 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-250-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| James Belk, Matthew C. B. Zaremsky, *[Twisted Brin–Thompson groups](<https://eprints.gla.ac.uk/280398/1/280398.pdf>)* | 2022 | M1 [2] · La construction tordue plonge le groupe agissant fidèlement dans un groupe simple (théorème 2.3).<br>M2 [2] · Les théorèmes D et 3.4 donnent simultanément la simplicité et le type de finitude en toute dimension (§ 5). | à verser |
| William W. Boone, Graham Higman, *[An algebraic characterization of groups with soluble word problem](<https://doi.org/10.1017/S1446788700019108>)* | 1974 | M1 [6] · Le test de décision par deux énumérations utilise la simplicité pour assurer la terminaison de la seconde recherche (p. 18).<br>M2 [8] · La réciproque classique redonne un décideur du problème du mot dans le groupe simple de présentation finie (p. 2). | à verser |
| Matthew C. B. Zaremsky, *[Finite presentability of twisted Brin–Thompson groups](<https://arxiv.org/abs/2405.18354>)* | 2024 | M1 [20] · Les hypothèses sur les stabilisateurs de points et les orbites de paires donnent la présentation finie du groupe simple (théorème 2.3). | à verser |
| Robert Bieri, Beno Eckmann, *[Finiteness properties of duality groups](<https://doi.org/10.1007/BF02566720>)* | 1974 | M2 [7] · Le critère par produits de modules sert à obtenir la finitude homologique à partir des annulations (§ 2.3).<br>M3 [1] · Le test utilisant des produits de modules entre dans le critère de finitude du tore ascendant (§ 7.1). | à verser |
| OpenAI, *[Finite algebraic envelopes and the Boone–Higman conjecture](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-algebraic-envelopes-and-the-Boone-Higman-conjecture-September-23-2026/paper.pdf>)* | 2026 | M2 [18] · M1 fournit le compilateur borné, les identités de coin et l’annulation du noyau (§§ 3.2 et 4). | [fiche de la famille 250](#les-trois-manuscrits) |
| Graham Higman, *[Subgroups of finitely presented groups](<https://doi.org/10.1098/rspa.1961.0132>)* | 1961 | M3 [6] · Le plongement des groupes récursivement présentés donne le groupe universel de présentation finie du lemme 2.2 et le corollaire 1.2. | à verser |
| OpenAI, *[Simple F∞ overgroups of groups with decidable word problem](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Simple-F-infinity-overgroups-of-groups-with-decidable-word-problem-September-23-2026/paper.pdf>)* | 2026 | M3 [9] · M2 partage les systèmes d’idempotents, l’agrandissement du groupe et le critère du tore ascendant, redémontrés dans M3 (p. 2, 4 et 7–9). | [fiche de la famille 250](#les-trois-manuscrits) |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-250/README.md`](../../../fiches/openai-math-250/README.md)
