---
aliases:
  - "Famille 335 · La courbure négative nécessaire à un volume simplicial positif"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-335/README.md"
---

# Famille 335 · La courbure négative nécessaire à un volume simplicial positif

Statut — Appui explicatif au certificat de coupure de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — courbure scalaire, volume simplicial réel, classe fondamentale, incidence orientée, glace  
Concepts — borne, uniforme, coupure, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 47)

## Questions et réponses

**Quelle quantité de courbure négative est inévitable quand représenter une variété par des simplexes demande un poids strictement positif ?** En dimension au moins trois, l’intégrale d’une puissance de la partie négative de la courbure scalaire est au moins égale au volume simplicial multiplié par une constante positive qui dépend seulement de la dimension. Cette courbure peut se concentrer sur une petite région.

**Que dit la courbure scalaire non négative du volume simplicial d’une variété fermée orientée ?** Le deuxième manuscrit en déduit un volume simplicial réel nul. Sous courbure strictement positive et en dimension au moins deux, il obtient aussi l’annulation de la classe fondamentale rationnelle après classification du revêtement universel.

**Combien de sorties l’équilibre autorise-t-il sur le bord de la région de glace à huit sites ?** Les 32 incidences moins les 18 incidences intérieures donnent quatorze liaisons de bord. L’équilibre en autorise exactement sept sortantes, une de moins que les huit prescrites.

## En mots simples

On représente une forme fermée par des morceaux orientés auxquels on attribue des poids. Même en choisissant la représentation la plus économique, le poids total nécessaire peut rester strictement positif. Dans ce cas, aucune métrique ne peut éviter toute courbure scalaire négative. Cette courbure peut se concentrer dans une petite région. Une fois sa partie négative élevée à la puissance fixée par la dimension, son intégrale doit encore couvrir une fraction du poids nécessaire.

## Les deux résultats géométriques

Le **volume simplicial réel** d’une variété fermée orientée mesure combien il faut de poids pour la représenter par des simplexes. On prend toutes les sommes finies de simplexes singuliers qui représentent sa classe fondamentale réelle, on additionne les valeurs absolues de leurs coefficients, puis on prend l’infimum. Cette quantité topologique $\|M\|$ peut être nulle. La question de Gromov est de savoir quelle quantité de courbure scalaire négative toute métrique doit porter lorsque $\|M\|$ est strictement positif. [M1, p. 2, §1]

**M1 donne une borne uniforme.** Pour tout entier $n\ge 3$, il existe $a_n>0$ tel que, pour toute variété lisse $M$ de dimension $n$, compacte, sans bord, connexe et orientée, et pour toute métrique riemannienne lisse $g$ sur $M$,

$$
\int_M \bigl(\max\{0,-\mathrm{Scal}_g\}\bigr)^{n/2}\,dV_g \ \ge\ a_n\|M\|.
$$

$\mathrm{Scal}_g$ est la courbure scalaire et $dV_g$ l’élément de volume riemannien. La même constante convient à toutes les topologies et métriques en dimension $n$. Elle autorise la concentration de la courbure négative sur une petite région. L’entrée du théorème est une variété munie d’une métrique, et $n$ en est la dimension. Le manuscrit ne fixe aucune taille d’encodage informatique de cette entrée. [M1, p. 3, théorème 1.1, (1.1)] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/v126-proof.pdf)

**M2 fournit l’étape qualitative.** Pour toute variété lisse fermée, connexe et orientée de dimension $n\ge 2$, l’existence d’une métrique à courbure scalaire **strictement positive partout** entraîne $(c_M)_*[M]=0$ dans $H_n(B\pi_1(M);\mathbb Q)$. Autrement dit, l’application $c_M$ qui classifie le revêtement universel envoie la classe fondamentale rationnelle sur zéro. Le théorème est sans hypothèse de spin et sans borne supérieure sur $n$. Son corollaire 1.5 change à la fois la prémisse et la conclusion. Dès la dimension un, une variété lisse fermée orientée qui admet une métrique à courbure scalaire **positive ou nulle** a un volume simplicial réel nul. Le tore plat de dimension deux distingue les conclusions. Sa courbure et son volume simplicial sont nuls tandis que sa classe fondamentale reste non nulle après classification. [M2, p. 2, théorème 1.1 et p. 5, corollaire 1.5] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/paper.pdf)

M1 invoque précisément le corollaire 1.5 de M2. Si $\|M\|>0$, ce corollaire force à être négative la courbure scalaire constante de la métrique minimisante de Yamabe dans chaque classe conforme. Normalisée à $-1$, cette métrique a un volume majoré par l’intégrale du théorème pour la métrique initiale. Il reste à majorer $\|M\|$ par un multiple dimensionnel du volume normalisé. C’est l’apport quantitatif de M1. [M1, p. 5, théorème 2.1 et proposition 2.2, p. 83, fin de la preuve]

## Ce qui a débloqué

- **Familles** — transformation, construction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Passer dans chaque classe conforme à une métrique normalisée, puis comparer son volume au coût topologique.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Employer la métrique minimisante de courbure constante et la normaliser pour comparer son volume à l’intégrale initiale. — ancrage : « Normalisée à $-1$, cette métrique a un volume majoré par l’intégrale du théorème pour la métrique initiale. »
- **Hypothèse qui rend l’outil applicable** — Un volume simplicial positif impose une courbure constante négative à la métrique minimisante. — ancrage : « Si $\|M\|>0$, ce corollaire force à être négative la courbure scalaire constante de la métrique minimisante de Yamabe dans chaque classe conforme. »
- **Forme d’obstacle levé** — Après normalisation, il suffit d’une comparaison du volume simplicial au volume avec un facteur qui ne dépend que de la dimension. — ancrage : « Il reste à majorer $\|M\|$ par un multiple dimensionnel du volume normalisé. »
- **Ce que l’outil ne donne pas** — Dans le transfert au réseau, le bilan du bord vérifie une région déjà fournie.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce qui passe au réseau de glace

**Dans M1.** La preuve forme une chaîne de cubes orientés. Près des points de comparaison, la somme signée des coefficients des cubes incidents à une facette est nulle, par la formule de Stokes appliquée à la cellule primale correspondante. Pour rendre les multiplicités entières après multiplication par un dénominateur commun, les auteurs arrondissent les coordonnées dans une base du noyau des équations d’incidence. Chaque réalisation conserve ainsi chaque bilan requis. L’annulation du bord obtenue vaut dans le voisinage spécifié par le manuscrit. [M1, p. 68, (6.4) et lemme 6.3, p. 69, preuve, p. 70, (6.7)]

**Dans le laboratoire.** Deux flèches entrent et deux sortent à chaque site de glace. CYC-0026 exhibe, à chaque période paire dès quatre, une région de huit sites dont huit flèches observées sortent. L’entrée du test est un graphe fini, des sens observés et la région proposée comme certificat. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Fiche du cycle et motif à huit lectures]]

**Traduction et calcul.** Prenons les arêtes orientées pour cellules et les sommets pour facettes. L’équation d’incidence en un sommet dit que son nombre d’entrées égale son nombre de sorties. En additionnant les huit équations de la région, chaque arête interne figure avec les deux signes. Le bord compte $4\times8-2\times9=14$ arêtes, donc sept doivent sortir. Les huit sorties imposées ne laissent que six entrées possibles, soit un excès sortant d’au moins deux. Le calcul retrouve le refus du flot. Il exige seulement de compter les incidences de la région fournie. Il n’identifie pas la région à partir des observations. Les flèches ont déjà un poids unité, et l’arrondi rationnel du lemme 6.3 ne produit pas à lui seul une orientation binaire compatible. [Preuve du laboratoire](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Verdict.** L’annulation des incidences intérieures employée dans M1 explique exactement pourquoi le bord de CYC-0026 certifie l’impossibilité des huit lectures. Cette étape déjà justifiée dans le cycle ne reçoit des théorèmes de courbure aucune borne nouvelle de complexité pour SAT.

## Contrôles et portée

Lecture ciblée des textes paginés, notamment M1 p. 1–6, 68–70 et 83, et M2 p. 1–7. Contrôle sur les images des pages PDF 3 et 68 de M1 et 2 et 5 de M2. La contre-lecture a porté sur le sens de la borne, la dépendance de $a_n$, la stricte positivité du théorème de M2 et le domaine local du bilan cubique. L’appel à la fonction archivée **experience(4)** a reproduit le réseau de 128 sites et 256 liaisons, les neuf liaisons internes, les huit sorties prescrites, les six liaisons libres et le refus du flot. Les huit suppressions unitaires ont chacune donné un prolongement vérifié. Ce rejeu porte sur la seule période quatre. La généralisation aux périodes paires vient de la preuve du laboratoire. [Programme rejoué](../../../experiences/glace_motif_transportable.py)

L’index de formalisation fourni pour la révision citée ne contient d’entrée sous aucun des deux titres. Aucune compilation Lean n’a été reproduite ici. La lecture et sa contre-lecture ont été effectuées par un seul lecteur, sans audit indépendant des démonstrations.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/v126-proof.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/paper.pdf) et les passages où leurs preuves emploient chaque travail. Le [tableau complet des 38 travaux](../../../laboratoire/02_LITERATURE/courbure-scalaire-et-volume-simplicial-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| A. A. Gaifullin, [*Realisation of cycles by aspherical manifolds*](<https://arxiv.org/abs/0806.3580>) | 2008 | [M1, réf. 7, p. 70–72](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/v126-proof.pdf#page=70) · Fournit la réalisation par permutoèdres réfléchis des chaînes à coefficients entiers. | à verser |
| M. Gromov, [*Volume and bounded cohomology*](<https://www.numdam.org/item/PMIHES_1982__56__5_0/>) | 1982 | [M1, réf. 10, p. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/v126-proof.pdf#page=6) · Identifie isométriquement la cohomologie bornée via l’application classifiante. M2 utilise aussi l’annulation pour les groupes moyennables. [M2, réf. 11, p. 7–8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/paper.pdf#page=7) · Relie cohomologie bornée, moyennabilité du groupe et annulation du volume simplicial. | à verser |
| OpenAI, [*Positive scalar curvature forces rational inessentiality*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/paper.pdf>) | 2026 | [M1, réf. 20, p. 5, 65](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/v126-proof.pdf#page=5) · M2 donne l’annulation en courbure non négative. M1 adapte également son application à valeurs probabilistes et son appariement de chaînes. | [Fiche de famille, M2](#les-deux-résultats-géométriques) |
| Simone Cecchini et Thomas Schick, [*Enlargeable metrics on nonspin manifolds*](<https://arxiv.org/abs/1810.02116v4>) | 2021 | [M2, réf. 6, p. 33](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/paper.pdf#page=33) · Convertit le degré non nul et le contrôle de contraction sur une bande en obstruction quantitative, sans borne de dimension. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-335/README.md`](../../../fiches/openai-math-335/README.md)
