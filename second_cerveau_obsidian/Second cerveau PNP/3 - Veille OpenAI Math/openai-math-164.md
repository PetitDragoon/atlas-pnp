---
aliases:
  - "Famille 164 · Une même couleur pour toutes les sommes et tous les produits"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-164/README.md"
---

# Famille 164 · Une même couleur pour toutes les sommes et tous les produits

Statut — Appui local au test du masque affine de CYC-0009.

Relevé — 2026-11-28

Mots-clés — Hindman, coloriages finis, sommes et produits, coin manquant, masque affine

Concepts — transfert, affine, comptage, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 31)

## Questions et réponses

**Comment choisir autant d’entiers distincts qu’on le souhaite pour que la somme et le produit de chaque groupe non vide aient tous la même couleur ?** On fixe d’abord le nombre d’entiers à choisir. Des blocs assurent une couleur commune aux produits, puis un comptage positif montre que l’on peut garder aussi cette couleur pour toutes les sommes.

**Sous quels quantificateurs cherche-t-on des sommes et produits monochromes ?** Le manuscrit fixe le nombre de couleurs et une taille finie prescrite. Toutes les sommes et tous les produits de sous-ensembles non vides de la sélection doivent recevoir une même couleur.

**Pourquoi trois sommets d’une face déterminent-ils le quatrième pour un masque affine booléen ?** La somme XOR des quatre valeurs du masque est nulle. Sur la table masquée, la parité des quatre lectures retrouve donc la parité correspondante de la table d’origine.

## En mots simples

On donne une couleur à chaque entier et on fixe combien d’entiers il faudra choisir. Chaque choix partiel doit garder la même couleur, que l’on additionne ses termes ou qu’on les multiplie. On commence par des groupes de nombres dont les produits conviennent déjà. Il reste à faire coïncider les couleurs des sommes sans perdre ce premier acquis. La preuve montre qu’au moins un choix réalise les deux conditions.

## Le résultat du manuscrit

Colorions chaque entier strictement positif avec une couleur parmi $r$. Pour deux nombres, on cherche quatre valeurs de même couleur, $x$, $y$, $x+y$ et $xy$. Pour $m$ nombres, on exige la même couleur pour la somme et le produit de **chaque** sous-ensemble non vide, y compris les singletons. L’unique manuscrit de la famille, signé OpenAI le 23 septembre 2026, donne une preuve de cet énoncé pour toute taille finie prescrite. [M1, p. 2, théorème 1.1]. [Manuscrit original](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf)

Plus précisément, fixons deux entiers $r,m\ge1$ et deux réels $R\ge2$, $D\ge1$. Pour **tout** coloriage, il existe une couleur $c$ et des entiers $a_1<\cdots<a_m$ qui conviennent simultanément pour tous ces sous-ensembles. On peut imposer $a_1>R$ puis, pour chaque $2\le d\le m$,

$$
a_d>R\left(\sum_{k<d}a_k+\prod_{k<d}a_k\right)^D.
$$

Cette séparation rend les sommes toutes distinctes et les produits tous distincts. Les deux ensembles de valeurs ont exactement les $m$ singletons en commun. Leur réunion compte donc $2(2^m-1)-m$ valeurs. La taille $m$ se fixe avant le choix des entiers. Le manuscrit rappelle un coloriage qui exclut une suite infinie simultanée. Dans la version sur un intervalle, pour tout entier $q\ge1$ fixé en plus, il existe un $N$ tel que **tout** coloriage de $1,\ldots,N$ fournisse un témoin dont les termes sont multiples de $q$ et dont les sommes et produits restent dans l’intervalle. Une table explicite a alors $N$ entrées. La preuve par compacité laisse $N$ sans estimation numérique. [M1, p. 3, corollaire 1.2 et §1.1, et p. 10, corollaire 2.6].

La preuve sélectionne d’abord des blocs dont tous les produits ont une même couleur. Elle modélise ensuite les indicatrices de couleur et aligne les prédictions aux sommes demandées pour obtenir un comptage strictement positif. L’un des outils des modèles explique comment reconstruire un sommet absent. Dans un groupe de Lie nilpotent connexe et simplement connexe, de classe au plus $s$, muni de sa filtration centrale descendante et quotienté par un réseau, les $2^{s+1}-1$ sommets connus d’un cube admissible de dimension $s+1$ déterminent le dernier de façon unique et continue. L’hypothèse d’admissibilité porte sur les valeurs elles-mêmes. [M1, p. 4, §1.2, p. 8, lemme 2.5, et p. 48, lemme 7.2].

## Ce qui a débloqué

- **Familles** — combinatoire, approximation
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Une fois les produits contrôlés, remplacer la recherche directe des sommes par un comptage à l’aide de modèles des couleurs.
- **Sphère d’accueil** — analyse (modèles des indicatrices de couleur)
- **Outil** — Sélection de blocs multiplicatifs, puis alignement des prédictions des indicatrices de couleur. — ancrage : « La preuve sélectionne d’abord des blocs dont tous les produits ont une même couleur. Elle modélise ensuite les indicatrices de couleur et aligne les prédictions aux sommes demandées pour obtenir un comptage strictement positif. »
- **Hypothèse qui rend l’outil applicable** — Le nombre de couleurs et la taille de la sélection sont fixés et finis. — ancrage : « Le manuscrit fixe le nombre de couleurs et une taille finie prescrite. »
- **Forme d’obstacle levé** — Faire porter la même couleur sur les sommes et les produits de tous les choix partiels. — ancrage : « Toutes les sommes et tous les produits de sous-ensembles non vides de la sélection doivent recevoir une même couleur. »
- **Ce que l’outil ne donne pas** — Une valeur explicite pour la longueur de l’intervalle qui garantit un témoin.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf) et les renvois dans sa démonstration. Les 22 travaux et leurs emplois figurent dans le [relevé complet](../../../laboratoire/02_LITERATURE/openai-math-164-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| R. Alweiss, *Monochromatic sums and products over Q* | 2026 | [M1 réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf#page=8) · P. 8 et 57, adapter la sélection par blocs et les changements d’échelle qui préservent les produits déjà traités. | à verser |
| B. Green et T. Tao, *The quantitative behaviour of polynomial orbits on nilmanifolds* | 2012 | [M1 réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf#page=39) · P. 39, 46 et 48, équidistribution quantitative, coordonnées rationnelles des groupes et décomposition des orbites. | à verser |
| B. Green et T. Tao, *On the quantitative distribution of polynomial nilsequences—erratum* | 2014 | [M1 réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf#page=39) · P. 39, correction du théorème d’équidistribution à plusieurs paramètres. | à verser |
| B. Green, T. Tao et T. Ziegler, *An inverse theorem for the Gowers Uˢ⁺¹[N]-norm* | 2012 | [M1 réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf#page=34) · P. 34, le théorème inverse donne une corrélation avec une nilsuite prise dans une liste finie de modèles. | à verser |
| B. Green, T. Tao et T. Ziegler, *Erratum for “An inverse theorem for the Gowers Uˢ⁺¹[N]-norm”* | 2024 | [M1 réf. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf#page=34) · P. 34, correctif appliqué à la formulation du théorème inverse. | à verser |
| T. Tao et T. Ziegler, *Concatenation theorems for anti-Gowers-uniform functions and Host-Kra characteristic factors* | 2016 | [M1 réf. 34](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf#page=34) · P. 34, la forme finitaire de l’inégalité de Bessel permet de réunir les contrôles d’uniformité sur des sous-groupes. | à verser |
| P. Zorin-Kranich, *A nilpotent IP polynomial multiple recurrence theorem* | 2014 | [M1 réf. 37](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf#page=57) · P. 57–58, imposer simultanément les récurrences des mots polynomiaux du groupe nilpotent. | à verser |

## Le test des agents et le transfert

**Fait du laboratoire.** Le cycle 9 applique un masque affine $H$ à une table booléenne $F$ par addition modulo deux, $T=F\oplus H$. Sur le carré d’adresses $0,e_1,e_2,e_1+e_2$, trois portes XOR calculent la parité des quatre valeurs de $T$. Le masque disparaît du calcul. Pour le cas étudié à 44 variables, huit des 9 550 fonctions à une porte ou moins donnent une parité impaire sur ce carré. [Rapport CYC-0009, contre-exemple à une longueur admissible](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Inférence de transfert.** Le lemme 7.2 s’applique au cercle additif $\mathbb R/\mathbb Z$ avec $s=1$. Trois sommets d’un parallélogramme y imposent $z_{11}=z_{10}+z_{01}-z_{00}$. Codons le bit $b$ par $b/2$ modulo 1. L’addition de ces deux valeurs code XOR et chacune est son propre opposé. Les valeurs du masque affine sur le carré forment précisément un tel parallélogramme. Le quatrième bit du masque est donc le XOR des trois autres, et les quatre contributions s’annulent dans le test de $T$. Ce calcul redonne l’invariance du test. Sa fréquence sur les fonctions de petit circuit dépend encore du dénombrement des agents.

**Contrôles et limite.** L’énumération des huit masques $H(i,j)=c\oplus ai\oplus bj$, avec $a,b,c$ binaires, a retrouvé le quatrième bit dans les huit cas. Parmi les seize tables arbitraires à quatre bits, huit seulement vérifient cette relation. Une table $F$ quelconque peut donc faire échouer la reconstruction appliquée directement à $T$. Pour contrôler séparément le comptage du corollaire, la coloration par parité et $A=\{4,20,500\}$ donnent sept sommes paires, sept produits pairs et exactement trois valeurs communes, soit onze valeurs distinctes. Ces calculs portent sur le carré et sur un exemple arithmétique.

**Verdict.** La reconstruction du coin fournit une justification exacte d’une étape déjà close de CYC-0009. Le théorème sur les coloriages et cette spécialisation laissent ouverte la fréquence du test aux grandes tailles.

**Portée de lecture.** Le relevé des quantificateurs a précédé la rédaction. Le texte paginé a servi à suivre la stratégie et la déduction combinatoire. Les pages PDF 2, 3, 10 et 48 ont été relues en image à 200 dpi pour contrôler les inégalités, les cardinalités et la condition sur les cubes. La contre-lecture a porté sur les différences entre taille finie et suite infinie, entre masque et table masquée. L’index Lean fourni ne contient aucune entrée au titre de M1. Il n’y a eu ici ni compilation Lean, ni reproduction intégrale de la preuve analytique, ni audit par un lecteur indépendant.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-164/README.md`](../../../fiches/openai-math-164/README.md)
