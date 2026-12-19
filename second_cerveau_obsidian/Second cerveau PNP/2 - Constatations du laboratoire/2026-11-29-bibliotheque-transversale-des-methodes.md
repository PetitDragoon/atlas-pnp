---
aliases:
  - "Quels livres et quels articles lire pour trouver une sphère mathématique où un problème bloqué devient résoluble ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-bibliotheque-transversale-des-methodes.md"
---

# Quels livres et quels articles lire pour trouver une sphère mathématique où un problème bloqué devient résoluble ?

Statut — Veille bibliographique du 29 novembre 2026. Accès vérifiés par recherche web le même jour pour les titres marqués « vérifié » ; les autres sont donnés de mémoire. Aucun ouvrage n’est encore lu.  
Relevé — 2026-11-29  
Mots-clés — bibliothèque transversale, transfert de méthode, changement de sphère, conjecture de Poincaré, flot de Ricci, méthode polynomiale, conjecture de sensibilité, Kakeya sur les corps finis, cap set, Green–Tao, conjectures de Weil, Stepanov, analyse de Fourier booléenne, complexité des preuves, complexité géométrique, CSP et polymorphismes, physique statistique, fiche de résolution  
Concepts — transfert, recherche, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment choisir une lecture qui explique à la fois pourquoi un problème résistait et ce qui a permis de le résoudre dans une autre branche ?** Le catalogue retient les textes où l’on peut suivre le passage de la question initiale à l’outil qui la résout. Il tient ensuite compte de la longueur et de l’accès au texte. Les articles courts sur un seul cas viennent en premier.

**Quand un problème résiste à toutes les méthodes de sa branche, où chercher la méthode qui le débloquera ?** Dans les cas où un problème célèbre a été résolu après être passé dans une autre branche : la topologie de Poincaré par une équation d’évolution géométrique, un problème de combinatoire additive par des polynômes de petit degré, une conjecture sur les fonctions booléennes par les valeurs propres d’une matrice. Ces cas sont courts à lire et disent chacun ce qui bloquait et ce qui a débloqué.

**Quels livres faut-il intégrer en premier au second cerveau ?** Ceux qui documentent le plus de transformations d’une branche à l’autre : la carte des liens entre mathématiques et calcul de Wigderson, le Princeton Companion, le livre de Morgan et Tian sur Poincaré, puis Arora et Barak pour les barrières de P contre NP. Les manuels d’une seule branche servent ensuite de dictionnaire.

## En mots simples

Un problème très difficile se résout souvent en changeant de terrain : on le reformule dans une autre partie des mathématiques, où des outils puissants existent déjà. Pour en profiter, il faut des fiches qui racontent ces changements de terrain avec les mots de l’obstacle, et des fiches de blocage écrites avec les mêmes mots. Cette veille choisit les lectures qui produiront le plus de ces fiches, en commençant par les plus courtes. Elle ne prétend pas qu’un transfert existe pour P contre NP.

## Repère dans le catalogue

Le cas de la sensibilité dans le premier tableau illustre le passage des fonctions sur le cube aux valeurs propres d’une matrice. Les autres lignes du catalogue décrivent leurs propres passages.

- Familles : transformation, spectral · sphère de départ : combinatoire et graphes · sphère visée : algèbre

## Critère et format

Critère de tri : la densité de résolutions documentées, c’est-à-dire de problèmes passés d’une sphère à une autre avec ce qui bloquait et ce qui a débloqué, puis le coût de lecture et la disponibilité. Aucune branche n’est exclue pour cause de périmètre. Règle numéro 1 du laboratoire : on ne sait rien de ce qui est proche ou loin de P contre NP tant que le problème n’est pas résolu. Les rangs ci-dessous ne mesurent donc aucune proximité avec le problème.

Chaque lecture produit des fiches selon le [modèle de fiche de résolution](../../../memoire/modele-fiche-resolution.md) et le [vocabulaire des transferts](../../../memoire/familles-methodes.md) : une fiche par cas résolu, une fiche par méthode, une fiche-livre courte qui les relie. Une fiche de résolution porte une section « Ce qui a débloqué », symétrique de la section « Ce qui manquait » des [fiches de blocage](../../../memoire/modele-fiche-blocage.md).

## Articles de transfert : à ficher en premier

Chacun est un cas de résolution complet en peu de pages. Ils coûtent peu à lire et donnent directement des fiches de résolution.

| Cas | Transfert | Familles | Accès |
|---|---|---|---|
| Huang, sensibilité des fonctions booléennes (2019) | Combinatoire du cube → algèbre linéaire (valeurs propres d’une matrice signée, entrelacement) | spectral, algébrisation | [arXiv 1907.00847](https://arxiv.org/abs/1907.00847), *Annals* 190 (2019), 949–955 · vérifié · [[2 - Constatations du laboratoire/2026-11-29-resolution-sensibilite-par-le-spectre\|fiche de résolution]] |
| Dvir, Kakeya sur les corps finis (2008) | Géométrie combinatoire → polynômes de petit degré qui s’annulent sur l’ensemble | algébrisation, contradiction | [arXiv 0803.2336](https://arxiv.org/abs/0803.2336), *JAMS* 22 (2009) · vérifié · [[2 - Constatations du laboratoire/2026-11-29-resolution-kakeya-sur-les-corps-finis\|fiche de résolution]] |
| Croot, Lev et Pach, puis Ellenberg et Gijswijt, *cap set* (2016) | Combinatoire additive → rang de tranche de polynômes | algébrisation, combinatoire | [arXiv 1605.09223](https://arxiv.org/abs/1605.09223), *Annals* 185 (2017) · vérifié ; Croot–Lev–Pach, arXiv 1605.01506 · vérifié · [[2 - Constatations du laboratoire/2026-11-29-resolution-cap-set-par-le-rang\|fiche de résolution]] |
| Stepanov, Schmidt et Bombieri, hypothèse de Riemann pour les courbes | Géométrie arithmétique → polynôme auxiliaire et Riemann–Roch, sans cohomologie | algébrisation, construction | Exposé Bourbaki de Bombieri d’après Stepanov ; référence exacte à confirmer sur Numdam · vérifié en partie |
| Deligne, conjectures de Weil (1974) | Comptage de points → cohomologie étale et poids | invariants, transformation | [Numdam, PMIHÉS 43](https://www.numdam.org/item/PMIHES_1974__43__273_0/) ; traduction [arXiv 1807.10810](https://arxiv.org/abs/1807.10810) · vérifié |
| Green et Tao, progressions dans les nombres premiers (2004) | Théorie des nombres → théorème de Szemerédi relatif, ergodique et combinatoire | transformation, approximation | [arXiv math/0404188](https://arxiv.org/abs/math/0404188), *Annals* 167 (2008) · vérifié |
| Perelman, Poincaré (2002–2003) | Topologie → équation d’évolution géométrique avec chirurgie | flot et potentiel, local-global | Lire par Morgan et Tian, ci-dessous |
| Wiles, Fermat (1995) | Arithmétique → modularité des courbes elliptiques | transformation, réduction | *Annals* 141 (1995) · de mémoire |

## Rang 1 : cartes des transformations

| Ouvrage | Ce qu’il apporte aux transferts | Accès |
|---|---|---|
| Wigderson, *Mathematics and Computation* (2019) | Les ponts déjà établis entre la complexité et l’algèbre, la géométrie, les probabilités, la logique | Version finale gratuite de l’auteur (6 août 2019), [math.ias.edu/avi/book](https://www.math.ias.edu/avi/book), [PDF](https://www.math.ias.edu/files/Book-online-Aug0619.pdf), lien ouvert le 2 décembre 2026 ; chapitre ICM 2022 en [accès libre](https://doi.org/10.4171/icm2022/190) · vérifié |
| Gowers, Barrow-Green et Leader (dir.), *The Princeton Companion to Mathematics* (2008) | Toutes les branches, avec beaucoup de récits de résolution | Payant, Princeton University Press, ISBN 978-0-691-11880-2 · vérifié |
| Morgan et Tian, *Ricci Flow and the Poincaré Conjecture* (2007) | Le cas modèle : où le programme de Hamilton bloquait, comment la chirurgie et l’entropie de Perelman ont débloqué | Gratuit, [arXiv math/0607607](https://arxiv.org/abs/math/0607607) et [Clay Mathematics Institute](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/) · vérifié ; 493 pages, lire d’abord l’introduction et le plan |
| Kolmogorov, Aleksandrov et Lavrentiev, *Mathematics: Its Content, Methods and Meaning* | Les méthodes de chaque branche à un niveau accessible ; aide à nommer les sphères d’accueil | Payant et peu cher (Dover) · de mémoire |
| Arora et Barak, *Computational Complexity: A Modern Approach* (2009) | Le problème cible et ses barrières, c’est-à-dire ses blocages connus | Brouillon de janvier 2007 sur [le site du livre](https://theory.cs.princeton.edu/complexity/), non redistribuable ; édition Cambridge 2009 payante · vérifié |

## Rang 2 : transferts déjà écrits entre une autre sphère et la complexité

Ce rang réunit des ouvrages où un transfert vers la complexité est déjà rédigé. C’est un fait sur les textes, pas un pronostic sur le problème.

| Ouvrage | Sphère d’accueil | Accès |
|---|---|---|
| O’Donnell, *Analysis of Boolean Functions* (2014, édition arXiv 2021) | Analyse harmonique sur le cube | Gratuit, [arXiv 2105.10386](https://arxiv.org/abs/2105.10386) · vérifié |
| Krokhin et Živný (dir.), *The Constraint Satisfaction Problem: Complexity and Approximability* (2017), dont Barto, Krokhin et Willard, « Polymorphisms, and How to Use Them » | Algèbre universelle | Accès libre, CC BY, [Dagstuhl Follow-Ups 7](https://drops.dagstuhl.de/entities/volume/DFU-volume-7) · vérifié |
| Krajíček, *Proof Complexity* (2019) | Logique et arithmétique bornée | Manuscrit final sur [la page de l’auteur](https://www2.karlin.mff.cuni.cz/~krajicek/prfdraft.html), conditions d’usage non précisées ; édition Cambridge payante · vérifié |
| Landsberg, *Geometry and Complexity Theory* (2017) | Géométrie algébrique et représentations | Version de prépublication gratuite pour usage personnel, [page de l’auteur](https://people.tamu.edu/~jml/simonsclass.pdf) · vérifié |
| Mézard et Montanari, *Information, Physics, and Computation* (2009) | Physique statistique | Brouillon de la plupart des chapitres sur [la page des auteurs](https://web.stanford.edu/~montanar/RESEARCH/book.html) · vérifié |
| Jukna, *Boolean Function Complexity: Advances and Frontiers* (2012) | Combinatoire des circuits | Payant (Springer) ; brouillon de la deuxième édition sur demande à l’auteur, [page du livre](https://web.vu.lt/mif/s.jukna/boolean/index.html) · vérifié |
| Grohe, *Descriptive Complexity, Canonisation, and Definable Graph Structure Theory* (2017) | Logique et théorie structurelle des graphes | Payant (Cambridge) ; [extrait gratuit](https://assets.cambridge.org/97811070/14527/excerpt/9781107014527_excerpt.pdf) · vérifié |
| Alon et Spencer, *The Probabilistic Method* | Probabilités | Payant (Wiley) · de mémoire |
| Bürgisser, *Completeness and Reduction in Algebraic Complexity Theory* (2000) | Algèbre | Payant (Springer) · de mémoire |
| Schrijver, *Combinatorial Optimization* | Polyèdres et flots | Payant (Springer) · de mémoire |
| Garey et Johnson, *Computers and Intractability* (1979) | Catalogue de réductions | Payant ; à consulter, pas à lire · de mémoire |

## Rang 3 : la langue de base des autres sphères

Pour ces ouvrages, verser d’abord les définitions et les grands théorèmes, afin que l’agent reconnaisse un pont quand il en croise un.

| Ouvrage | Sphère | Accès |
|---|---|---|
| Hatcher, *Algebraic Topology* | Géométrie et topologie | Gratuit, [page de l’auteur](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html), copies non commerciales autorisées · vérifié |
| Evans, *Partial Differential Equations* | Équations et dynamique | Payant (AMS) · de mémoire |
| Lee, *Introduction to Smooth Manifolds* | Géométrie et topologie | Payant (Springer) · de mémoire |
| Artin ou Lang, *Algebra* | Algèbre | Payants · de mémoire |
| Rudin, *Principles of Mathematical Analysis* | Analyse | Payant · de mémoire |
| Cover et Thomas, *Elements of Information Theory* | Information | Payant (Wiley) · de mémoire |
| Goldstein, *Classical Mechanics* | Physique mathématique | Payant · de mémoire |

Pour l’utilisateur lui-même plutôt que pour le carnet : Velleman, *How to Prove It*, et Zeitz, *The Art and Craft of Problem Solving*.

## Ordre de travail proposé

1. Les articles de transfert, un par fiche de résolution, en commençant par Huang, Dvir et Ellenberg–Gijswijt : quelques pages chacun, et un déblocage net.
2. Morgan et Tian, introduction et plan seulement, pour la fiche de résolution modèle.
3. Wigderson, chapitre par chapitre, une fiche de méthode par pont.
4. Les chapitres du rang 2 dont la famille apparaît dans la section « Ce qui débloquerait » d’une fiche de blocage ouverte.
5. Le rang 3 à la demande, quand une recherche de ponts désigne une sphère.

Avant et après les premières fiches, le protocole d’évaluation de la recherche, mené par l’autre session, mesure si elles sont retrouvées par des questions de chercheur.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "livre manuel Arora Barak Jukna"` : aucune fiche ne contient ces mots ensemble ; les plus proches sont des familles sans rapport.
- `python3 -B memoire.py sens "quels ouvrages de référence le carnet a-t-il déjà lus ?"` et `… "quelle méthode importée d'une autre branche a débloqué un problème ?"` : aucune correspondance.
- `mots_sens.py` : index par le sens pas encore construit ; il attend la fin d’une vérification Lean.
- Recherche de noms dans `fiches/` et `laboratoire/02_LITERATURE/` : des articles seulement (Bürgisser 2024, Aaronson et Wigderson, Mézard et Parisi dans la [[3 - Veille OpenAI Math/openai-math-221|famille 221]], le lemme local de Lovász dans la [[3 - Veille OpenAI Math/openai-math-160|famille 160]]) ; Garey et Johnson figurent comme entrée du panorama. Aucun manuel n’a été lu.
- Fiches proches : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes de transformation]] et les fiches de blocage du 29 novembre, dont les sections « Ce qui débloquerait » orienteront le rang 2.

## Autres questions

**Faut-il écarter les branches éloignées de P contre NP ?** Non. On ne sait pas d’avance quelle sphère accueillera le problème. Le tri se fait par densité de transformations documentées, pas par proximité avec le sujet.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|Quelle transformation du problème choisir ? État de l’art de quatre pistes]] (complète par les lectures de transferts d’autres sphères l’état de l’art de)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]] (s’appuie sur les formes de P contre NP et leurs ponts relevés dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-bibliotheque-transversale-des-methodes.md`](../../../fiches/2026-11-29-bibliotheque-transversale-des-methodes.md)
