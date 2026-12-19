---
aliases:
  - "Famille 206 · Quels treillis une algèbre finie peut-elle représenter ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-206/README.md"
---

# Famille 206 · Quels treillis une algèbre finie peut-elle représenter ?

Statut — Appui local au critère de connexité de CYC-0030.

Relevé — 2026-11-28

Mots-clés — treillis de congruences, graphe coloré, indécidabilité, sous-groupes, directions du tore

Concepts — decision, borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 35)

## Questions et réponses

**Comment savoir si un treillis fini est exactement celui des congruences d’une algèbre finie ?** Un graphe complet coloré peut attester la représentation. Pour chaque taille fixée, les conditions sur ses couleurs et ses chemins se vérifient en temps fini. L’énumération finit par trouver tout cas positif, mais aucune borne calculable n’indique quand l’arrêter dans tous les cas.

**Pourquoi énumérer les graphes témoins ne décide-t-il pas la représentabilité de tout treillis fini ?** Les conditions sur un graphe coloré de taille fixée se vérifient en temps fini. L’énumération trouve chaque cas positif, mais aucune fonction totale calculable de la taille du treillis ne borne la taille du plus petit témoin dans tous ces cas.

**Comment les directions survivantes donnent-elles les composantes du tore ?** Pour le sous-espace $U$ engendré par les pas, tout chemin conserve la classe modulo $U$ et les translations réalisent toutes les différences dans $U$. Les composantes sont donc les classes $x+U$, une fois les pas extraits de la formule.

## En mots simples

On veut retrouver exactement les regroupements compatibles avec les opérations d’une algèbre finie. Un graphe dont les arêtes portent des couleurs peut servir de témoin. À taille fixée, on peut vérifier toutes ses conditions et passer à la taille suivante si aucun graphe ne convient. Une réponse positive finit donc par apparaître. Quand aucun témoin n’existe, la taille du treillis ne donne pas de règle de calcul pour arrêter la recherche.

## Ce qui a débloqué

- **Familles** — réduction, logique
- **Sphère de départ** — algèbre
- **Transformation** — Coder la représentation par un graphe fini et ramener à une hypothétique borne de taille un problème de solutions entières.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Transformer une borne supposée sur la taille du témoin en borne sur les solutions entières. — ancrage : « La preuve montre qu’une telle borne permettrait de borner les valeurs d’une solution entière positive d’une équation de circuits arithmétiques dès qu’il en existe une. »
- **Hypothèse qui rend l’outil applicable** — Pour un nombre fixé de sommets, les trois conditions sur le graphe se décident. — ancrage : « Pour un nombre fixé de sommets, toutes se testent en temps fini. »
- **Forme d’obstacle levé** — Distinguer ce qu’on peut certifier à taille donnée de ce qu’on pourrait décider uniformément. — ancrage : « Les conditions sur un graphe coloré de taille fixée se vérifient en temps fini. L’énumération trouve chaque cas positif, mais aucune fonction totale calculable de la taille du treillis ne borne la taille du plus petit témoin dans tous ces cas. »
- **Ce que l’outil ne donne pas** — La description du contre-exemple de cardinal minimum n’en calcule pas le cardinal.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce qu’établissent les deux manuscrits

Une congruence est une façon de regrouper les éléments d’une algèbre qui permet encore de calculer ses opérations sur les classes. Toutes les congruences d’une même algèbre, ordonnées par inclusion, forment un treillis. Le problème demande si un treillis fini donné peut être obtenu **en entier** de cette façon. L’algèbre cherchée a un support fini non vide et un nombre fini d’opérations totales d’arités finies. Le choix des opérations et la taille du support sont libres.

**M1 donne un test pour chaque taille de témoin et prouve l’indécidabilité de la recherche générale.** L’entrée est la table d’ordre d’un treillis non vide à \(n\) éléments, soit \(n^2\) entrées booléennes. Le théorème 2.2 caractérise sa représentabilité par l’existence d’un graphe complet fini dont les arêtes portent des éléments du treillis. Ses trois conditions contrôlent le zéro et l’inégalité triangulaire, la séparation des éléments du treillis et la connexité après transport d’arêtes. Pour un nombre fixé de sommets, toutes se testent en temps fini. L’énumération trouve donc tout témoin positif. En revanche, aucun algorithme ne décide la représentabilité sur toutes les tables. De manière équivalente, aucune fonction totale calculable de \(n\) ne borne, pour tous les cas positifs, la taille du plus petit support. La preuve montre qu’une telle borne permettrait de borner les valeurs d’une solution entière positive d’une équation de circuits arithmétiques dès qu’il en existe une. Le manuscrit donne aussi une description finie d’un contre-exemple de cardinal minimum, strictement supérieur à sept. Sa description emploie une constante de Busy Beaver et laisse le cardinal numérique indéterminé. [M1, p. 4, théorème 1.1, p. 7–8, théorème 2.2 et corollaire 2.3, p. 157–158, théorème 15.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/paper.pdf)

**M2 démontre l’existence d’un contre-exemple par les intervalles de sous-groupes.** Il existe un treillis fini non vide \(L\) qui, pour toute algèbre finie \(A\) de toute signature finie, satisfait \(L\not\cong\mathrm{Con}(A)\). Les auteurs construisent un treillis qui échappe à tout intervalle complet \([D,G]\) d’un groupe fini. Leur théorème de rigidité fournit un même entier \(B\) pour tous les groupes possibles. Dans toute chaîne satisfaisant les tests de la définition 3.1, une longueur \(N\ge B\) force les types simples des deux extrémités à coïncider. Cela permet de choisir la longueur des chaînes insérées avant de connaître le groupe. Une incompatibilité entre prolongements sur un treillis booléen de rang quatre exclut ensuite sa représentation en intervalle. L’équivalence de Pálfy et Pudlák porte sur deux affirmations universelles. Elle donne l’existence annoncée d’un contre-exemple pour les algèbres, sans identifier ce dernier au treillis construit pour les groupes. [M2, p. 3, théorèmes 1.1 et 1.2, p. 5, stratégie, p. 13, théorème 3.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/paper.pdf)

## Ce qui se transporte au tore de CYC-0030

**Fait du laboratoire.** Sur le tore \(V=\mathbb F_p^2\), pour \(p\) premier impair, les couches conservées fournissent des pas. Le cycle prouve que, si \(U\) est le sous-espace engendré par ces pas, les auxiliaires se répartissent en classes \(x+U\). Son argument sur le noyau d’incidence montre aussi qu’une classe se sépare des autres noms. La récupération de tous les auxiliaires en une seule classe demande donc que \(U=V\). [Rapport de CYC-0030, « Découverte et certificat fourni »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Inférence de transfert.** Le graphe de M1 donne une seconde preuve de l’étape sur les classes, une fois les pas connus. Prenons pour couleurs les sous-espaces de \(V\) et donnons à l’arête \((x,y)\) la couleur \(\langle y-x\rangle\). Marquons l’arête \((0,v)\) pour chaque pas conservé \(v\). Dans le graphe \(\Gamma_S\) de M1, une application admissible peut seulement diminuer la couleur d’une arête marquée. Chaque déplacement obtenu appartient donc à \(U\). Réciproquement, toute translation préserve les couleurs. Ainsi chaque arête \((x,x+v)\) est présente et un chemin réalise toute somme de pas et de leurs opposés. Partant de \(x\), on atteint exactement \(x+U\). Cette preuve explique pourquoi deux directions indépendantes réunissent le tore. La découverte des couches depuis les clauses et la séparation des noms extérieurs reposent toujours sur les arguments propres au laboratoire.

**Contrôle fini.** Un parcours des 25 sommets modulo 5 donne cinq composantes de taille cinq avec les pas \((1,0),(2,0)\), et une composante de taille 25 avec \((1,0),(0,1)\). Le calcul porte sur le graphe des translations, dont la preuve précédente établit l’égalité des composantes avec celles de \(\Gamma_S\).

**Limite d’un autre rapprochement.** Le lemme 2.5 de M2 reconstruit les blocs diagonaux d’un sous-groupe de \(T^I\) à projections surjectives sur chaque facteur, lorsque \(T\) est simple **non abélien**. Transporter ce test des paires aux fils binaires de CYC-0012 perd son hypothèse décisive. Pour les quatre mots de parité paire \(000,011,101,110\), chacune des trois projections sur deux fils contient les quatre réglages possibles. Aucune paire ne révèle la contrainte ternaire. Cela illustre à petite taille la limite des recherches de copies, dont le cycle donne un témoin en clauses. [M2, p. 8, lemme 2.5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/paper.pdf) · [Rapport de CYC-0012](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0012.md)

**Verdict.** M1 éclaire une étape déjà démontrée de CYC-0030, le passage des directions aux classes connexes. Ce rapprochement laisse ouverts le coût de SAT en général et la question P contre NP.

**Contrôles et portée.** Lecture ciblée des textes paginés des deux PDF, révision `3344da59991ed94f9ba711217b29c1d760badfa6`. Les pages PDF 7 de M1 et 3 de M2 ont aussi été contrôlées sur image. La contre-lecture a porté sur le sens de l’inégalité des couleurs, l’ordre des quantificateurs et l’hypothèse non abélienne. Les deux parcours du tore et les trois projections binaires ont été calculés séparément. Ces contrôles d’un seul lecteur portent sur les énoncés et mécanismes cités. Ils ne constituent pas un audit indépendant des preuves de classification. L’index Lean fourni ne répertorie aucun des deux titres. Aucune compilation locale n’a été effectuée.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui appellent leurs références. [M1, p. 176](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/paper.pdf#page=176) · [M2, p. 85](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/paper.pdf#page=85).

La [liste complète des 65 travaux](../../../laboratoire/02_LITERATURE/treillis-congruences-finis-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux suivants interviennent dans les arguments décrits ci-dessus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Toby Kenney, *Graphical algebras—a new approach to congruence lattices* | 2010 | M1 [22] · Donne la reconstruction par les endomorphismes qui diminuent les couleurs des arêtes. | à verser |
| Yu. V. Matiyasevich, *Diophantine Representation of Enumerable Predicates* | 1971 | M1 [31] · Fournit l’indécidabilité de l’existence de solutions entières qui sert de point de départ à la réduction. | à verser |
| Péter Pál Pálfy, Pavel Pudlák, *Congruence lattices of finite algebras and intervals in subgroup lattices of finite groups* | 1980 | M1 [37] · Transfère l’énoncé universel entre les intervalles de sous-groupes et les treillis de congruences. M2 [29] · Transfère la non-représentabilité universelle des intervalles de sous-groupes aux algèbres finies. | à verser |
| Timothy C. Burness, Donna M. Testerman, *Irreducible subgroups of simple algebraic groups—a survey* | 2019 | M2 [11] · Fournit la classification corrigée des triples irréductibles employée dans la rigidité des chaînes. | à verser |
| Michael J. Larsen, Richard Pink, *Finite subgroups of algebraic groups* | 2011 | M1 [25] · Contrôle les sous-groupes suffisamment généraux en rang borné. M2 [24] · Donne l’enveloppe algébrique des sous-groupes de rang borné. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-206/README.md`](../../../fiches/openai-math-206/README.md)
