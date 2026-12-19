---
aliases:
  - "Famille 254 · Groupes d’Artin et témoins courts pour une intersection"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-254/README.md"
---

# Famille 254 · Groupes d’Artin et témoins courts pour une intersection

Statut — Appui local au calcul du noyau d’incidence de CYC-0021

Relevé — 2026-11-28

Mots-clés — groupes d’Artin, complexe de Salvetti, courbure CAT(0), sous-groupes paraboliques, témoin de rang

Concepts — borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 39)

## Questions et réponses

**Comment conserver seulement un nombre borné de sous-groupes tout en gardant exactement leur intersection, même si la famille est infinie ?** Pour les sous-groupes paraboliques étudiés, chaque intersection stricte abaisse le rang du type. On peut donc garder au plus autant de membres qu’il y a de générateurs dans le groupe initial.

**Le complexe de Salvetti reste-t-il asphérique lorsque le groupe d’Artin de rang fini admet des étiquettes infinies ?** Le théorème couvre toute matrice de Coxeter sur un ensemble fini de générateurs et établit la contractilité du revêtement universel.

**Pourquoi suffit-il de conserver 70 lignes d’incidence pour le témoin de CYC-0021 ?** On conserve les lignes qui réduisent l’espace des candidats. Sur les 1 592 clauses du témoin elles isolent les 25 noms, puis il faut encore vérifier les clauses signées avant leur retrait.

## En mots simples

On voudrait imposer une famille entière de conditions en ne retenant que celles qui changent la réponse. On examine ce qui reste après l’ajout d’une condition. Dans la famille étudiée, si l’ensemble restant rétrécit, le nombre de générateurs nécessaires pour décrire son type diminue. Le nombre de conditions qui changent réellement la réponse est donc borné dès le départ.

## Résultat

**Verdict.** Une étape de M3 explique pourquoi le détecteur du tore peut conserver seulement les équations qui font baisser la dimension de son espace de candidats. Sur le fichier de 1 592 clauses de CYC-0021, 70 lignes d’incidence suffisent à retrouver exactement les 25 noms recherchés. La vérification des clauses signées reste nécessaire pour autoriser le retrait des clauses touchées.

## Ce que disent les trois manuscrits

Un groupe d’Artin est donné par un ensemble fini de générateurs et une matrice de Coxeter symétrique. Une étiquette finie entre deux générateurs impose l’égalité des deux mots alternés de cette longueur, en commençant par l’un ou par l’autre. L’étiquette infinie laisse la paire sans relation imposée. Les trois textes étudient quels espaces ou sous-groupes on peut déduire de ces données.

**M1 · Un espace classifiant pour chaque matrice.** Pour toute matrice sur un ensemble fini de générateurs, le revêtement universel du complexe de Salvetti complet est contractile. Autrement dit, dans le complexe, toute application d’une sphère de dimension au moins deux vers ce complexe se déforme en une application constante. Le groupe de Coxeter associé peut être infini. La preuve ordonne les classes à droite des sous-groupes paraboliques standard de type sphérique à l’aide d’une hauteur harmonique. Au moment d’ajouter un sommet, la partie par laquelle il se rattache aux sommets précédents est vide ou contractile. Le lemme de filtration donne alors la contractibilité de chaque composante, et les pas correspondant aux générateurs montrent que tous les sommets appartiennent à une même composante. [M1, p. 2, théorème 1.1, p. 46–47, lemme 8.1, et p. 58, théorème 9.11] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Harmonic-heights-and-the-Artin-K-pi-1-conjecture-September-23-2026/paper.pdf)

**M2 · Une obstruction géométrique.** Il existe une matrice sur 116 générateurs, avec pour seules étiquettes hors diagonale 2, 3 et l’infini, dont le groupe n’admet aucune action isométrique propre et cocompacte sur un espace CAT(0) propre non vide, en toute dimension. CAT(0) impose une comparaison des distances dans les triangles géodésiques avec celles des triangles euclidiens. Le témoin contient trois générateurs de départ, trois blocs de tresses à 40 brins ajoutant chacun 37 noms, et deux autres générateurs, soit 3 + 3 × 37 + 2 = 116. Dans l’action hypothétique, les blocs imposeraient six secteurs d’angle strictement inférieur à π/3 chacun. Le manuscrit transforme cette configuration en deux comptages signés incompatibles d’un même triangle. Le groupe de ce témoin a bien l’espace classifiant de M1. L’exigence géométrique supplémentaire explique comment les deux résultats peuvent coexister. [M2, p. 1–3, théorème 1.1 et aperçu de la preuve, p. 7, proposition 3.1, et p. 23, définition 7.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Artin-group-with-no-geometric-CAT-0-action-September-23-2026/paper.pdf)

**M3 · Une intersection possède un témoin de taille bornée.** Un parabolique est le conjugué d’un sous-groupe engendré par une partie des générateurs standard. Pour tout ensemble fini S de générateurs et toute matrice autorisée, l’intersection de deux paraboliques quelconques est parabolique. Mieux, pour toute famille, même infinie, au plus |S| de ses membres ont déjà la même intersection que la famille entière. L’intersection d’une famille vide donne le groupe entier. La preuve décrit chaque nouvelle intersection à l’intérieur du sous-groupe précédent. Si elle est stricte, le nombre de générateurs de son type diminue. Le texte donne aussi une décision uniforme d’appartenance quand on fournit la matrice, le sous-ensemble et les mots du conjugateur et de l’élément testé. Aucune borne de complexité n’y est établie pour ces entrées. [M3, p. 2, théorème 1.1 et corollaire 1.2, p. 3–4, corollaire 1.3 et portée, p. 52–54, preuves] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Parabolic-intersections-in-Artin-groups-September-23-2026/paper.pdf)

## Ce qui a débloqué

M1 obtient la contractilité en ajoutant les sommets dans l’ordre d’une hauteur. M2 exclut une action géométrique par deux comptages incompatibles d’un triangle. Dans M3, le rang qui décroît permet d’extraire une sous-famille de même intersection.

- **Familles** — invariants, réduction
- **Sphère de départ** — algèbre
- **Transformation** — Dans M3, suivre le type du parabolique courant lors des intersections successives.
- **Sphère d’accueil** — algèbre
- **Outil** — Décrire l’intersection dans le parabolique précédent et suivre la baisse de son rang. — ancrage : « La preuve décrit chaque nouvelle intersection à l’intérieur du sous-groupe précédent. Si elle est stricte, le nombre de générateurs de son type diminue. »
- **Hypothèse qui rend l’outil applicable** — Les sous-groupes sont paraboliques dans un groupe dont l’ensemble de générateurs standard est fini. — ancrage : « Pour tout ensemble fini S de générateurs et toute matrice autorisée, l’intersection de deux paraboliques quelconques est parabolique. »
- **Forme d’obstacle levé** — Remplacer une intersection même infinie par une intersection ayant un nombre de facteurs borné dès le départ. — ancrage : « Mieux, pour toute famille, même infinie, au plus |S| de ses membres ont déjà la même intersection que la famille entière. »
- **Ce que l’outil ne donne pas** — La décision uniforme d’appartenance de M3 n’est assortie d’aucune estimation du temps de calcul.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que le cycle obtient et ce qui se transpose

**Fait du laboratoire.** Dans CYC-0021, un bit par nom de variable indique si ce nom appartient au domaine recherché. Chaque clause impose que son support rencontre ce domaine un nombre pair de fois. Le noyau de cette matrice d’incidence fournit des domaines candidats. Un contrôle distinct cherche une affectation de leurs variables qui satisfasse toutes les clauses touchées, puis la vérifie sur les occurrences originales. Le cycle établit ainsi 250 retraits sur son tore tout ternaire et 275 sur son tore saturé. [Règle du détecteur](../../../laboratoire/01_PROBLEM/cycle-0021/regle.md) · [Rapport de CYC-0021](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0021.md)

**Inférence de transfert.** On reprend la sélection de M3, p. 52. Au départ, tout vecteur de n bits est candidat. À chaque ligne d’incidence a, on intersecte l’espace courant avec l’équation a · x = 0 modulo deux. Si l’espace rétrécit, sa dimension baisse d’une unité et on garde la ligne. Sinon, l’équation est déjà impliquée et le restera après les intersections suivantes. Après lecture de toutes les lignes, celles retenues définissent exactement le même noyau. Elles sont au nombre de n − d si le noyau final a dimension d. C’est la justification par intersection décroissante du choix d’une base de lignes, une opération que le laboratoire pratique déjà. Les tests de dépendance et la construction de la base viennent de l’algèbre linéaire sur les bits.

**Calcul sur les pièces du cycle.** J’ai parcouru les lignes DIMACS, oublié le signe pour l’incidence, retenu chaque pivot nouveau par élimination modulo deux, puis vérifié le vecteur non nul sur chaque ligne originale.

| Fichier | Noms | Clauses lues | Lignes retenues | Dimension du noyau | Support du seul vecteur non nul |
|---|---:|---:|---:|---:|---|
| [Tore tout ternaire](../../../laboratoire/07_EXPERIMENTS/CYC-0021/tore-ternaire.cnf) | 71 | 1 592 | 70 | 1 | noms 11 à 35 inclus |
| [Tore saturé](../../../laboratoire/07_EXPERIMENTS/CYC-0021/tore-sature.cnf) | 67 | 924 | 66 | 1 | noms 11 à 35 inclus |

La contre-épreuve délimite l’appui. Sur le premier fichier, j’ai ajouté au calcul la ligne de la clause (¬x₁ ∨ x₇ ∨ x₁₁) étudiée par les agents. Elle touche une seule coordonnée du vecteur, le nom 11. Son produit vaut donc 1, le rang monte à 71 et le noyau devient nul. Le laboratoire montre pourtant que cette clause est déjà impliquée par la formule. Le témoin court préserve exactement le test d’incidence, qui peut perdre un domaine encore valable pour les clauses signées. Le nombre de pivots ne borne pas le nombre de clauses à lire. [Contre-épreuve du laboratoire](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0021.md)

## Contrôles et portée

Lecture ciblée des trois textes paginés. J’ai relu sur les images des PDF les pages 2 et 58 de M1, 2 et 7 de M2, 2 et 52 de M3, en particulier le seuil strict des angles et le sens de la borne sur la sous-famille. Les recalculs ci-dessus portent sur le noyau et sur la clause ajoutée. Les nombres de retraits proviennent du rapport du cycle. L’index officiel de la révision figée nomme les déclarations Lean `OAI.HarmonicArtin.salvetti_cover_contractible` et `OAI.ArtinCAT0.main`. Je n’y ai trouvé aucune entrée pour M3. Ce relevé documente les déclarations indexées. Je n’ai vérifié ni journal de compilation ni compilation locale. Cette fiche de lecteur unique ne constitue pas un audit indépendant des preuves. [Index officiel, révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1, M2 et M3 et leurs renvois dans les textes, à la révision citée dans la fiche. Les numéros entre crochets sont ceux des manuscrits. [M1, p. 60–62](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Harmonic-heights-and-the-Artin-K-pi-1-conjecture-September-23-2026/paper.pdf#page=60) · [M2, p. 28–29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Artin-group-with-no-geometric-CAT-0-action-September-23-2026/paper.pdf#page=28) · [M3, p. 54–55](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Parabolic-intersections-in-Artin-groups-September-23-2026/paper.pdf#page=54)

[Liste complète des 44 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-254-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Egbert Brieskorn, Kyoji Saito, *Artin-Gruppen und Coxeter-Gruppen* | 1972 | M1 [8] · La simplification, les diviseurs et les fractions dans les monoïdes sphériques entrent au théorème 2.2.<br>M3 [8] · Les propriétés de fractions, de simplification et de diviseurs communs fournissent le calcul en type sphérique (p. 6). | à verser |
| Ruth Charney, Michael W. Davis, *The K(π,1)-problem for hyperplane complements associated to infinite reflection groups* | 1995 | M1 [9] · Le complexe modifié de classes paraboliques fournit le modèle de comparaison avec le revêtement (§ 2.4). | à verser |
| Edmund Heng, Anthony M. Licata, *[Stability conditions and Artin–Tits groups](<https://arxiv.org/abs/2412.15919>)* | 2024 | M1 [16] · L’action par torsions sur les catégories de fusion, son dépliement et son cœur linéaire sont adaptés aux hauteurs (§§ 3–4).<br>M3 [23] · L’action par torsions étiquetées, le cœur linéaire et le calcul exact inspirent la preuve et l’algorithme (§§ 2, 4 et 8). | à verser |
| Daniel Quillen, *Higher algebraic K-theory: I* | 1973 | M1 [27] · Le théorème A compare les deux réalisations d’ensembles ordonnés grâce aux fibres contractiles (p. 8). | à verser |
| T. Brady, J. P. McCammond, *[Three-generator Artin groups of large type are biautomatic](<https://arxiv.org/abs/math/9809174>)* | 2000 | M2 [2] · Le cas des trois étiquettes égales à trois fournit la présentation triangulaire et son lien de maille six (p. 14). | à verser |
| F. Digne, *[Présentation des groupes de tresses purs et de certaines de leurs extensions](<https://arxiv.org/abs/1511.08731>)* | 1999 | M2 [10] · L’homomorphisme en coordonnées de réflexions est spécialisé aux côtés du triangle équilatéral (§ 4). | à verser |
| S. M. Gersten, *[Reducible diagrams and equations over groups](<https://doi.org/10.1007/978-1-4613-9586-7_2>)* | 1987 | M2 [11] · L’élimination de faces opposées et l’argument de courbure excluent un diagramme sphérique réduit (p. 16). | à verser |
| Philip Möller, Luis Paris, Olga Varghese, *On parabolic subgroups of Artin groups* | 2024 | M3 [28] · Le passage des intersections deux à deux aux familles arbitraires et les conséquences de point fixe sont repris aux §§ 1 et 8. | à verser |

## Liaisons

- résout : [[1 - Fiches de fond/55-masquer-les-binaires-du-tore|Retrouver les 25 auxiliaires du tore après avoir masqué les clauses binaires]] (retrouve les 25 variables du noyau et teste la perte de ce signal sous une clause redondante dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-254/README.md`](../../../fiches/openai-math-254/README.md)
