---
aliases:
  - "Famille 365 · Que peut-on reconnaître depuis une portion du bord ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-365/README.md"
---

# Famille 365 · Que peut-on reconnaître depuis une portion du bord ?

Statut — Appui méthodologique au remplacement d’un bloc déjà isolé dans CYC-0038 et CYC-0040.  
Relevé — 2026-11-28  
Mots-clés — problème de Calderón, conductivité, métrique, connexion unitaire, réponse au bord, projection existentielle  
Concepts — coupure, transfert, modele, verification
Repasse — 2026-12-03, GPT (repasse complète, lot 50)

## Questions et réponses

**Deux matériaux différents peuvent-ils donner exactement la même réponse à toutes les tensions imposées sur leur bord ?** Dans une boule en trois dimensions, deux conductivités mesurables, bornées et uniformément positives peuvent donner la même réponse sur tout le bord. Pour une conductivité scalaire lisse jusqu’au bord, les mesures sur une seule portion ouverte suffisent dans le cadre du deuxième manuscrit.

**La réponse électrique au bord distingue-t-elle toujours deux conductivités mesurables uniformément elliptiques ?** Dans une boule de ℝ³, le troisième manuscrit construit deux conductivités scalaires mesurables différentes compatibles avec les mêmes mesures. La régularité du milieu importe donc pour l’identification.

**Quelle table faut-il préserver lorsqu’on remplace un bloc de clauses ?** Pour chaque affectation de toutes les variables partagées avec le contexte, on conserve l’existence d’un prolongement aux variables privées. Le contexte peut alors être recollé sur la même affectation.

## En mots simples

On impose une tension à la surface d’un milieu et on mesure le courant qui en sort. La question est de savoir si toutes ces expériences suffisent à reconnaître le matériau intérieur. Deux matériaux peuvent différer dans une boule et présenter exactement la même réponse à sa surface. On peut alors remplacer l’un par l’autre à l’intérieur d’un milieu plus grand sans que la mesure extérieure décèle le changement.

## Ce qui a débloqué

- **Familles** — construction, local-global
- **Sphère de départ** — équations et dynamique
- **Transformation** — Dans M3, exprimer l’énergie du milieu assemblé à partir des réponses des pièces à toutes les tensions d’interface. Dans le cas lisse, M2 reconnaît la métrique par les solutions engendrées depuis l’extérieur. M1 étend cette identification aux fibres munies d’une connexion.
- **Sphère d’accueil** — analyse
- **Outil** — Fixer les tensions sur les interfaces, additionner les énergies minimales locales, puis minimiser sur les tensions communes. — ancrage : « On fixe les tensions des interfaces, on ajoute les énergies minimales de chaque morceau à celle de l’extérieur, puis on minimise sur toutes ces tensions. »
- **Hypothèse qui rend l’outil applicable** — Les deux choix de matériau ont même énergie pour chaque tension sur toute la surface de la boule. — ancrage : « Pour chaque boule intérieure et pour toute tension $h$ sur sa surface, les deux matériaux possibles ont la même énergie minimale $q(h)$. »
- **Forme d’obstacle levé** — Conserver la réponse du milieu assemblé malgré le remplacement d’une pièce intérieure. — ancrage : « Remplacer l’un des matériaux conserve chaque terme avant minimisation. »
- **Ce que l’outil ne donne pas** — Le contre-exemple mesurable n’impose pas à l’avance le rapport des bornes d’ellipticité.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que les manuscrits établissent

On impose des valeurs sur une portion accessible du bord d’un milieu et on y mesure la réponse à l’équilibre. Deux milieux donnant la même réponse pour **toute** excitation autorisée ont-ils nécessairement le même intérieur ? La réponse dépend de la régularité du milieu et des changements de coordonnées que la mesure laisse invisibles. Les données des trois articles sont des opérateurs sur des espaces de fonctions. La dimension géométrique ne mesure donc pas une longueur d’entrée en bits.

**M1 · Géométrie et transport simultanés.** Soit une variété lisse compacte et connexe de dimension $n\ge3$, à bord lisse non vide. Sur une partie propre, non vide et relativement ouverte $\Gamma$ du bord, on compare deux métriques lisses $g_j$ et deux connexions unitaires lisses $d+A_j$ sur le fibré trivial de fibre $\mathbb C^2$. Si les énergies à fréquence nulle coïncident pour **tout couple** de données vectorielles lisses à support compact dans $\Gamma$, il existe un difféomorphisme $\Phi$ et une jauge unitaire $U$, tous deux lisses et égaux à l’identité sur $\Gamma$, tels que $g_2=\Phi^*g_1$ et $A_2=U^{-1}(\Phi^*A_1)U+U^{-1}dU$. La jauge change le repère des deux composantes dans chaque fibre. La preuve utilise des solutions engendrées dans un prolongement extérieur commun pour distinguer des points et comparer leurs fibres, puis prolonge cette identification vers l’intérieur. [M1, p. 2, théorème 1.1 et équation (1.2), p. 3–4, stratégie de preuve]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Determination-of-a-metric-and-a-unitary-connection-from-one-boundary-patch-October-5-2026/paper.pdf)

**M2 · Métrique seule.** Sous les mêmes hypothèses sur la variété et sur $\Gamma$, l’égalité des énergies des prolongements harmoniques pour toutes les paires de données scalaires lisses à support compact dans $\Gamma$ donne $g_2=\Phi^*g_1$, avec $\Phi$ lisse jusqu’au bord et fixant $\Gamma$ point par point. Lorsque l’inconnue est une conductivité scalaire strictement positive et lisse jusqu’au bord d’un domaine euclidien borné, connexe et lisse, la connaissance du flux sur $\Gamma$ pour toute tension lisse à support compact dans $\Gamma$ détermine la conductivité point par point jusque sur le bord. M1 reprend de M2 des techniques de prolongement de noyaux de Green et de contrôle sur des sphères qui rétrécissent, puis traite les moments matriciels dus à la connexion. [M2, p. 2, théorème 1.1, p. 3, corollaire 1.3] [M1, p. 3, §1.1]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-Anisotropic-Uniqueness-in-the-Calderon-Problem-from-One-Boundary-Patch-September-24-2026/paper.pdf)

**M3 · Deux intérieurs mesurables indiscernables.** Dans la boule de rayon 3 de $\mathbb R^3$, il existe deux conductivités scalaires réelles mesurables $\gamma_0,\gamma_1$ et des constantes $0<c<C<\infty$ avec $c\le\gamma_j\le C$ presque partout. Toutes deux valent 1 près du bord. Elles diffèrent sur un ensemble de mesure positive, tandis que leurs opérateurs de Dirichlet à Neumann sur **tout le bord** coïncident, de $H^{1/2}$ vers $H^{-1/2}$. Le rapport $C/c$ n’est pas prescrit. Le corollaire localisé donne, pour tout entier $m\ge1$ et toute famille de $m$ boules disjointes compactement contenues dans un domaine lipschitzien borné connexe de $\mathbb R^3$, $2^m$ conductivités distinctes ayant la même réponse externe. La régularité explique la différence avec le corollaire scalaire de M2. [M3, p. 1, théorème 1.1, p. 2, corollaire 1.2]. [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-Bounded-Measurable-Scalar-Conductivities-in-Three-Dimensions-September-23-2026/paper.pdf)

## Le remplacement d’un bloc

**Dans M3.** La preuve du corollaire 1.2 donne l’étape réutilisable. Pour chaque boule intérieure et pour toute tension $h$ sur sa surface, les deux matériaux possibles ont la même énergie minimale $q(h)$. On fixe les tensions des interfaces, on ajoute les énergies minimales de chaque morceau à celle de l’extérieur, puis on minimise sur toutes ces tensions. Les restrictions d’une solution globale donnent des solutions admissibles locales et le recollement fonctionne dans l’autre sens lorsque les traces concordent. Remplacer l’un des matériaux conserve chaque terme avant minimisation. La polarisation de l’énergie redonne la réponse complète à deux arguments. [M3, p. 32, preuve du corollaire 1.2].

**Dans le laboratoire.** CYC-0038 remplace 871 clauses par deux clauses sur trois ports après avoir isolé les variables propres du bloc. CYC-0040 montre pourquoi tout état partagé avec le contexte doit figurer dans la frontière brute du remplacement. Dans son témoin, oublier un seul des deux états partagés transforme un NON en OUI pour une affectation conditionnelle précise. [Rapport CYC-0038](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md) · [Rapport CYC-0040 et mots témoins](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**Traduction et test.** À la tension sur l’interface correspond l’affectation $s$ de tous les noms partagés. À la minimisation intérieure correspond le prédicat $R_B(s)=\exists z\,B(s,z)$, où $z$ désigne les variables propres du bloc. Pour un contexte $K(s,t)$ indépendant de $z$, la réponse à $t$ est $\exists s\,[K(s,t)\land R_B(s)]$. Deux blocs dont les relations sont égales pour tout $s$ sont donc interchangeables dans cette décision. Sur les trois ports $(g,x,y)$ de CYC-0038, j’ai énuméré les huit mots pour comparer $g\lor(x=y)$ aux deux clauses $(g\lor\neg x\lor y)\land(g\lor x\lor\neg y)$. Les deux descriptions acceptent exactement 000, 011, 100, 101, 110 et 111. Le test vérifie la table du résumé. La projection des 871 clauses vient de la preuve et des expériences du cycle.

**Verdict.** Le recollement de M3 fournit un appui précis à la justification du remplacement conditionnel déjà établi. Il suppose connue la réponse sur toute l’interface. Il laisse ouverts la découverte du bloc, le coût de construction de son résumé et le traitement de SAT général. Les théorèmes d’unicité de M1 et M2 s’appuient sur des solutions d’équations elliptiques pour une infinité de sollicitations et ne fournissent pas ce calcul sur une liste de clauses.

## Portée des vérifications

Lecture ciblée des textes paginés et comparaison aux images des énoncés M1 p. 2, M2 p. 2–3 et M3 p. 1, ainsi qu’à l’image du recollement M3 p. 32. La contre-lecture a porté sur les quantificateurs des excitations, le sens du tiré en arrière, le rang deux, les bornes presque partout et le rôle de l’interface entière. L’index Lean officiel répertorie pour M3 la déclaration OAI.ScalarConductivity.main_nonuniqueness dans OAI/Analysis/Conductivity/Main.lean. Je n’y ai repéré aucune entrée correspondante pour M1 ou M2. Aucune compilation locale ni vérification de compilation par un tiers. Cette lecture par un seul rédacteur et le recalcul de huit mots n’apportent pas d’audit indépendant des preuves. [Index Lean de la révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des trois manuscrits et les passages où chacun emploie ces travaux. [M1, bibliographie p. 48](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Determination-of-a-metric-and-a-unitary-connection-from-one-boundary-patch-October-5-2026/paper.pdf#page=48) · [M2, bibliographie p. 40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-Anisotropic-Uniqueness-in-the-Calderon-Problem-from-One-Boundary-Patch-September-24-2026/paper.pdf#page=40) · [M3, bibliographie p. 33](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-Bounded-Measurable-Scalar-Conductivities-in-Three-Dimensions-September-23-2026/paper.pdf#page=33).

La [liste complète des 26 travaux](../../../laboratoire/02_LITERATURE/conductivites-et-mesures-sur-une-portion-du-bord-travaux-anterieurs.md) précise leur emploi. Les étapes décisives figurent ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Nachman Aronszajn, *A Unique Continuation Theorem for Solutions of Elliptic Partial Differential Equations or Inequalities of Second Order* | 1957 | [M1, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Determination-of-a-metric-and-a-unitary-connection-from-one-boundary-patch-October-5-2026/paper.pdf#page=48) · M1, p. 4. Le prolongement unique des systèmes elliptiques justifie l’identification depuis un ouvert. | à verser |
| Matti Lassas, Tony Liimatainen et Mikko Salo, *The Poisson Embedding Approach to the Calderón Problem* | 2020 | [M1, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Determination-of-a-metric-and-a-unitary-connection-from-one-boundary-patch-October-5-2026/paper.pdf#page=49) · M1, p. 7 et 46, et M2, p. 9 et 36. Les évaluations de solutions engendrées par des sources extérieures identifient les points et prolongent leur correspondance. | à verser |
| John M. Lee et Gunther Uhlmann, *Determining Anisotropic Real-Analytic Conductivities by Boundary Measurements* | 1989 | [M1, réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Determination-of-a-metric-and-a-unitary-connection-from-one-boundary-patch-October-5-2026/paper.pdf#page=49) · M1, p. 5, et M2, p. 6. Le calcul du symbole de la réponse reconstruit les dérivées normales de la métrique sur la portion mesurée. | à verser |
| OpenAI, *Smooth anisotropic uniqueness in the Calderón problem from one boundary patch* | 2026 | [M1, réf. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Determination-of-a-metric-and-a-unitary-connection-from-one-boundary-patch-October-5-2026/paper.pdf#page=49) · M1, p. 11–46. Le manuscrit scalaire fournit le prolongement des noyaux, les estimations sur les sphères et le passage de l’identification locale à l’intérieur entier. | [Fiche de famille](#ce-que-les-manuscrits-établissent) |
| K. Astala, D. Faraco et L. Székelyhidi, Jr., *Convex integration and the Lp theory of elliptic equations* | 2008 | [M3, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-Bounded-Measurable-Scalar-Conductivities-in-Three-Dimensions-September-23-2026/paper.pdf#page=33) · M3, p. 5. La méthode des points de continuité pour une inclusion différentielle donne le cadre de la réalisation exacte des champs. | à verser |
| B. Kirchheim, *Rigidity and Geometry of Microstructures* | 2003 | [M3, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-Bounded-Measurable-Scalar-Conductivities-in-Three-Dimensions-September-23-2026/paper.pdf#page=33) · M3, p. 5. L’argument de catégorie permet de sélectionner une limite forte qui satisfait les contraintes simultanées. | à verser |
| B. Raiță, *Potentials for A-quasiconvexity* | 2019 | [M3, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-Bounded-Measurable-Scalar-Conductivities-in-Three-Dimensions-September-23-2026/paper.pdf#page=33) · M3, p. 8. Le potentiel polynomial d’un symbole surjectif fournit la formule adaptée aux contraintes couplées. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-365/README.md`](../../../fiches/openai-math-365/README.md)
