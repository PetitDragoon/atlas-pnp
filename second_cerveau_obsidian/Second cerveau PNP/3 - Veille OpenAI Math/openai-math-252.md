---
aliases:
  - "Famille 252 · Un élément de groupe invisible dans tous les quotients finis"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-252/README.md"
---

# Famille 252 · Un élément de groupe invisible dans tous les quotients finis

Statut — Fiche de lecture ciblée. Appui local aux tests de parité et de rang.

Relevé — 2026-11-28

Mots-clés — groupe hyperbolique, finitude résiduelle, interpolation, parité du cube, rang matriciel

Concepts — transfert, affine, borne, coupure
Repasse — 2026-12-02, GPT (repasse complète, lot 39)

## Questions et réponses

**Un même élément différent de l’identité peut-il disparaître dans tous les quotients finis d’un groupe hyperbolique sans torsion ?** Oui. Le manuscrit construit une famille finie de mots non triviaux dont aucun quotient fini ne peut préserver tous les membres à la fois. Si chaque mot survivait dans un quotient choisi pour lui, le produit de ces quotients les préserverait tous.

**Quel type de quotient échoue à détecter un élément du groupe construit ?** Le groupe hyperbolique sans torsion est de type fini et non résiduellement fini. Un élément non trivial y devient donc trivial dans tous ses quotients finis.

**Pourquoi un masque de degré au plus deux disparaît-il quand le cycle 9 somme sur un cube de dimension trois ?** Chaque monôme omet au moins une coordonnée. Les deux termes obtenus en variant cette coordonnée sont égaux et s’annulent dans le corps à deux éléments.

## En mots simples

Un groupe fini ne peut distinguer qu’un nombre fini d’états. On pourrait néanmoins espérer trouver, pour chaque mot différent de l’identité, un groupe fini qui le distingue. La preuve construit une liste finie de mots pour laquelle deux estimations de rang excluent qu’ils soient tous distingués à la fois. Comme on peut réunir un nombre fini de tests en un seul, il existe dans la liste un mot qui échappe à tous les tests.

## Ce que construit le manuscrit

Un quotient fini décrit les éléments d’un groupe par un nombre fini d’états en respectant leur multiplication. Un groupe est résiduellement fini si, pour chaque élément différent de l’identité, on peut choisir un quotient fini qui le distingue de l’identité. M1 construit un groupe de type fini $G$ dont le graphe de Cayley a des triangles géodésiques uniformément minces et dont tout élément différent de l’identité est d’ordre infini. Pourtant, il existe **un même élément** $w\ne 1$ que tout homomorphisme de $G$ vers tout groupe fini envoie sur l’identité. Le manuscrit prouve son existence parmi une famille finie de mots de quatre arêtes et laisse son identité précise indéterminée. Son résultat porte sur un groupe fixé. [M1, p. 1, théorème 1.1 et p. 9, fin du §2.5.] [Manuscrit unique, OpenAI, 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/a-torsion-free-hyperbolic-group-that-is-not-residually-finite-September-23-2026/paper.pdf)

Le même $w$ appartient au noyau de toute représentation de $G$ par des matrices inversibles, pour tout corps **commutatif** et en toute dimension **finie** $n\ge1$. En effet, l’image d’une telle représentation est un groupe linéaire de type fini. Le théorème de Malcev permettrait donc d’y séparer l’image de $w$ de l’identité par un quotient fini si elle en différait. En composant les deux applications, on obtiendrait un quotient fini de $G$ qui distingue $w$. D’autres éléments peuvent avoir une image non triviale. [M1, p. 1–2, corollaire 1.2 et preuve.]

## Pourquoi tous les quotients rencontrent le même obstacle

La construction part de droites marquées dans un espace sur un corps premier fini. Supprimer des étiquettes de droites élimine les cycles courts du graphe d’incidence, tout en laissant assez de droites en presque tout point. Le complexe de triangles associé vérifie une condition angulaire qui garantit l’hyperbolicité et l’absence de torsion. Elle certifie aussi que chaque mot rectangulaire considéré est différent de l’identité, car ses quatre changements de direction ont un angle d’au moins $\pi$. [M1, p. 4, théorème 2.1 et lemme 2.2, p. 6–7, lemme 2.3 et (2.6), p. 14, propositions 3.3–3.4, p. 18–20, proposition 4.3.]

Supposons qu’un quotient de taille $D$ distingue tous ces mots de l’identité. Ses permutations régulières donnent, pour chacune des $N$ droites, une matrice de taille $rD\times rD$, où $r$ est le nombre de lignes et de colonnes du tableau d’arêtes attaché à la droite. Son rang vaut au moins $rD/4$ sur $\mathbb F_q$. Le nombre premier $q>r$ est choisi **avant** le quotient. Le lemme 2.4 garantit qu’une matrice entière dont les lignes ont une norme au plus $\sqrt r$ conserve au moins la moitié de son rang réel modulo ce premier. En sens inverse, les relations triangulaires factorisent la somme des matrices de chaque bloc d’incidences par un espace de dimension $D$. Deux blocs suffisent par point hors d’un ensemble exceptionnel $E$. [M1, p. 7, lemme 2.4, p. 8, (2.10)–(2.12).]

Comment comparer ces rangs locaux et globaux ? Sur une droite, la somme des valeurs d’un polynôme de degré strictement inférieur à $q-1$ est nulle dans $\mathbb F_q$. En omettant le point marqué, on obtient l’opposé de sa valeur. Les poids d’interpolation y isolent exactement la droite voulue. En sommant, le manuscrit obtient deux expressions d’une même matrice et en déduit $NrD/4\le 2mD+r|E|D$, où $m$ est le nombre de points. La construction impose au contraire $Nr/4>2m+r|E|$. Enfin, si chaque rectangle survivait dans *son* quotient, l’image dans le produit de ces quotients, en nombre fini, les préserverait tous. C’est cette dernière étape qui donne un seul $w$ pour tous les quotients. [M1, p. 4, (2.2), p. 9, (2.13)–(2.14) et paragraphe suivant.]

## Ce qui a débloqué

- **Familles** — algébrisation, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Remplacer la séparation des mots dans un quotient fini par deux estimations incompatibles du rang d’une même matrice.
- **Sphère d’accueil** — algèbre
- **Outil** — Isoler les contributions des droites par interpolation et comparer les rangs après sommation. — ancrage : « En sommant, le manuscrit obtient deux expressions d’une même matrice et en déduit $NrD/4\le 2mD+r|E|D$, où $m$ est le nombre de points. »
- **Hypothèse qui rend l’outil applicable** — L’hypothèse à réfuter est la séparation simultanée de la famille finie dans un même quotient. — ancrage : « Supposons qu’un quotient de taille $D$ distingue tous ces mots de l’identité. »
- **Forme d’obstacle levé** — Passer d’un échec de séparation simultanée à un même mot invisible dans tous les quotients finis. — ancrage : « Enfin, si chaque rectangle survivait dans *son* quotient, l’image dans le produit de ces quotients, en nombre fini, les préserverait tous. »
- **Ce que l’outil ne donne pas** — Le mot est localisé dans une famille finie sans être désigné individuellement.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que les agents peuvent reprendre

**CYC-0009 · Vérifier huit bits avec sept XOR.** Le laboratoire fixe $n=44$ entrées et au plus une porte binaire intérieure. Après addition d’un masque affine, la restriction de la table à un cube de trois coordonnées est toujours de degré au plus deux. Le test accepte les tables de parité impaire sur les huit sommets de ce cube. [Rapport de CYC-0009](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Transfert de calcul.** On peut reprendre l’argument de somme nulle de M1 pour expliquer exactement ce test. Dans le cycle, on somme sur le produit de trois copies de $\mathbb F_2$. Chaque monôme de degré au plus deux omet une coordonnée. En sommant d’abord selon cette coordonnée, on additionne deux valeurs égales, donc on obtient zéro. Cela adapte la preuve sur une droite de M1 à un cube binaire. Un sommet effacé se récupère ainsi par le XOR des sept autres, et sept portes XOR suffisent à tester la parité des huit. Le recalcul exhaustif des $2^7=128$ polynômes multilinéaires de degré au plus deux sur trois bits donne **0 table impaire**. Parmi les $2^8=256$ tables possibles, **128** sont impaires. Le programme du cycle, rejoué sur les 9 550 fonctions distinctes de 44 entrées à une porte au plus, donne aussi 0 table impaire, soit un avantage exact de $1/2$ sur l’uniforme. La limite est visible sur le monôme cubique $x_1x_2x_3$, qui vaut un à un seul sommet. Le même test perd sa garantie dès que cette possibilité est admise. [M1, p. 9, argument précédant (2.13).] [Calcul du laboratoire à 44 entrées](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md)

**CYC-0011 · Borner un rang à partir des états d’une coupure.** À 49 entrées essentielles et avec au plus 49 portes, l’agent C construit une coupure qui transmet au plus deux bits et isole $s$ variables, avec $5\le s\le8$. La même opération de factorisation que dans (2.11) donne ici un contrôle du plafond. Chacun des quatre échanges possibles entre les deux côtés définit un rectangle de couples admis, dont l’indicatrice est le produit d’un vecteur colonne par un vecteur ligne. La somme sur $\mathbb F_2$ de ces matrices a rang au plus quatre. Le masque de degré au plus deux ajoute une fonction de ligne, une fonction de colonne et au plus $s$ produits croisés, d’où le plafond $4+2+s\le14$. Le manuscrit fournit l’argument algébrique « dimension intermédiaire ⇒ borne de rang ». L’existence de la coupure à deux bits vient de la preuve du cycle et dépend du budget. [M1, p. 8, (2.11).] [Preuve de l’agent C](../../../laboratoire/03_EXPLORATION/TEAM_C/CYC-0011.md) · [Bilan et limites de CYC-0011](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md)

**Verdict.** Deux étapes déjà closes s’expliquent par des calculs du manuscrit, la somme sur le cube de CYC-0009 et la factorisation à la coupure de CYC-0011. Les hypothèses de faible degré et de petite coupure restent à établir aux budgets croissants visés par les agents.

## Portée des contrôles

Lecture du texte paginé des 21 pages, bibliographie comprise. Les pages PDF 1, 7, 8 et 9 ont aussi été relues en image à 200 ppp. La contre-lecture a porté sur l’ordre des quantificateurs, le degré strict, le sens des deux bornes de rang et les limites des tests booléens. Les deux comptages de parité ci-dessus ont été exécutés localement. L’index figé associe la configuration `TorsionFreeHyperbolic.json` à la déclaration `OAI.Release075.main` et indique un statut global de revue `unchecked`. La vérification Lean effectuée ici se limite à cette inscription. La portée exacte de la déclaration et sa compilation restent à vérifier. Un seul lecteur a mené ces contrôles. Un audit indépendant de M1 reste à faire. [Index officiel figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et ses renvois dans le texte, à la révision citée dans la fiche. Les numéros entre crochets sont ceux des manuscrits. [M1, p. 20–21](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/a-torsion-free-hyperbolic-group-that-is-not-residually-finite-September-23-2026/paper.pdf#page=20)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Ian Agol, *[The virtual Haken conjecture](<https://doi.org/10.4171/DM/421>)* | 2013 | M1 [1] · La spécialité virtuelle d’un groupe hyperbolique cubulé, combinée à la linéarité, exclut une telle cubulation du témoin (p. 2). | à verser |
| Martin R. Bridson, André Haefliger, *Metric Spaces of Non-Positive Curvature* | 1999 | M1 [3] · Le critère angulaire sur les liens et la stabilité des chemins contrôlés relient le complexe triangulaire à l’hyperbolicité du groupe (§§ 2 et 4). | à verser |
| Paul Erdős, *Graph theory and probability* | 1959 | M1 [5] · La sélection aléatoire suivie de suppressions élimine les cycles courts d’incidence tout en conservant assez de droites (p. 4). | à verser |
| Frédéric Haglund, Daniel T. Wise, *Special cube complexes* | 2008 | M1 [7] · La linéarité des groupes de complexes cubiques virtuellement spéciaux complète l’exclusion de la cubulation (p. 2). | à verser |
| Ilya Kapovich, Daniel T. Wise, *The equivalence of some residual properties of word-hyperbolic groups* | 2000 | M1 [8] · Les équivalences des théorèmes 1.2 et 5.1 donnent deux conséquences pour l’ensemble des groupes hyperboliques (p. 2). | à verser |
| A. Malcev, *On isomorphic matrix representations of infinite groups* | 1940 | M1 [10] · La finitude résiduelle des groupes linéaires de type fini étend l’invisibilité du mot aux représentations matricielles (corollaire 1.2). | à verser |
| Bogdan Nica, *[Linear groups — Malcev’s theorem and Selberg’s lemma](<https://arxiv.org/abs/1306.2385>)* | 2013 | M1 [11] · L’introduction et le § 3 précisent la version du théorème de finitude résiduelle utilisée sur un corps commutatif quelconque (p. 2). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-252/README.md`](../../../fiches/openai-math-252/README.md)
