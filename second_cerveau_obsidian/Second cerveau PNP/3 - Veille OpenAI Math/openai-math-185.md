---
aliases:
  - "Famille 185 · Deux matroïdes infinis impossibles à couvrir"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-185/README.md"
---

# Famille 185 · Deux matroïdes infinis impossibles à couvrir

Statut — Contre-exemple en ZFC. Appui à la modélisation du certificat de coupe de CYC-0023.  
Relevé — 2026-11-28  
Mots-clés — matroïdes infinis, autodualité, couverture indépendante, descente ordinale, orientation de la glace  
Concepts — modele, coupure, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 33)

## Questions et réponses

**Peut-on couvrir tous les éléments d’un ensemble dénombrable en prenant une partie indépendante dans chacun de deux matroïdes ?** Certains couples empêchent toute couverture, alors que chaque partie finie est indépendante dans chacun des deux matroïdes. Dans l’exemple construit, attribuer tous les éléments obligerait un rang ordinal à décroître strictement à chaque pas sur un chemin infini.

**Quel est l’ordre des quantificateurs dans le contre-exemple de couverture par deux matroïdes ?** Sur un même ensemble dénombrablement infini, le manuscrit construit deux matroïdes autoduals tels que, pour tout choix d’un indépendant dans chacun, au moins un élément échappe à leur union.

**Pourquoi cinq flèches entrantes sur la région de huit sites rendent-elles impossible une orientation de la glace ?** Attribuer chaque liaison à sa tête consomme une des seize places de la région. Les douze liaisons internes en occupent déjà douze. Les cinq entrées imposées en exigent dix-sept au total, ce qui donne un certificat fini.

## En mots simples

On veut répartir une infinité d’éléments entre deux côtés en respectant les règles de chacun. Toute sélection finie paraît permise. Les éléments sont disposés le long d’un chemin infini et la règle se répète à chaque sommet. Si tous les éléments étaient répartis, on obtiendrait des rangs toujours plus petits, même après avoir atteint le plus petit de la suite. C’est ce qui interdit une répartition complète.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Traduire une couverture en attribution des éléments aux extrémités d’un chemin infini et suivre un rang ordinal le long de ce chemin.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Un rang ordinal qui devrait décroître strictement le long du chemin. — ancrage : « En partant de ce côté, les bases de $Q$ imposent à chaque pas $\rho(x_k)>\rho(x_{k+1})$, où $x_k$ est l’ensemble des étiquettes reçues du côté intérieur et $\rho$ un rang ordinal auxiliaire. »
- **Hypothèse qui rend l’outil applicable** — Une couverture permet d’attribuer chaque élément à une seule extrémité. — ancrage : « Une couverture éventuelle permettrait **d’attribuer chaque élément à un seul de ses deux bouts**. »
- **Forme d’obstacle levé** — Il fallait rendre impossible une couverture globale alors que chaque partie finie est indépendante. — ancrage : « Certains couples empêchent toute couverture, alors que chaque partie finie est indépendante dans chacun des deux matroïdes. »
- **Ce que l’outil ne donne pas** — Les réfutations séparées de l’empilement et de la couverture reposent sur une équivalence universelle.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 (p. 19–20), les axiomes employés dans les §§2 et 5 et les renvois qui permettent de déduire les corollaires 1.2 et 7.1. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-the-Infinite-Matroid-Packing-Covering-Conjecture-September-24-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Nathan Bowler et Johannes Carmesin, [Matroid intersection, base packing and base covering for infinite matroids](https://www.math.uni-hamburg.de/spag/dm/papers/PackingCovering.pdf) | 2015 | [2], proposition 3.6 et §7, appliqués aux corollaires 1.2 et 7.1. Les équivalences transportent le contre-exemple à l’intersection puis aux deux conjectures universelles séparées. | à verser |
| Nathan Bowler et Stefan Geschke, [Self-dual uniform matroids on infinite sets](https://www.math.uni-hamburg.de/home/geschke/papers/UniformMatroid7.pdf) | 2016 | [3], §5. Le critère par intervalles du théorème 6 guide le choix des bases pour obtenir les extensions indépendantes maximales. | à verser |
| Henning Bruhn, Reinhard Diestel, Matthias Kriesell, Rudi Pendavingh et Paul Wollan, *Axioms for infinite matroids* | 2013 | [4], §2.1. Axiomes d’extension, clôture, restriction et dualité utilisés pour construire les matroïdes et passer aux complémentaires des bases. | à verser |
| Attila Joó, *Intersection of a partitional and a general infinite matroid* | 2021 | [6], introduction et corollaire 1.2. La caractérisation de l’uniformité permet d’identifier la classe des deux sommes directes et la question à laquelle répond le contre-exemple. | à verser |

## Le problème et le contre-exemple

Un matroïde précise quels sous-ensembles d’un ensemble $E$ sont indépendants. Une base est un indépendant maximal, et un ensemble est générateur s’il contient une base. Avec deux matroïdes sur les mêmes éléments, on voudrait pouvoir partager $E$ en deux régions. Sur la première, chaque matroïde disposerait d’un ensemble générateur disjoint de celui de l’autre, dans sa restriction à cette région. Sur la seconde, deux indépendants couvriraient ensemble tous les éléments, après contraction de la première région. [M1, p. 2, introduction et p. 5, lemme 2.1]

**M1, unique manuscrit de la famille.** OpenAI construit en théorie des ensembles avec choix (ZFC) un ensemble $E$ dénombrablement infini et deux matroïdes $M_0,M_1$, chacun égal à son dual sur les mêmes éléments étiquetés. Pour **tout** indépendant $I_0$ de $M_0$ et **tout** indépendant $I_1$ de $M_1$, leur union laisse au moins un élément de $E$ découvert. L’autodualité est décisive. Le lemme 2.2 convertit toute partition mixte du type recherché en une couverture indépendante de $E$, en prenant des compléments. Cette paire exclut donc aussi toute partition mixte. Il s’agit d’une existence ensembliste, sans taille d’entrée finie ni borne de temps. [M1, p. 2, théorème 1.1 et p. 5–6, lemme 2.2] [Manuscrit du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-the-Infinite-Matroid-Packing-Covering-Conjecture-September-24-2026/paper.pdf)

La même paire réfute la conjecture générale d’intersection. Pour tout $J$ indépendant dans les deux matroïdes et tout partage $J=J_0\sqcup J_1$, la réunion des clôtures de $J_0$ dans $M_0$ et de $J_1$ dans $M_1$ laisse un élément découvert. Chaque matroïde est une somme directe dénombrablement infinie de matroïdes uniformes. Toutes ses parties finies sont indépendantes, alors que $E$ est dépendant. On comprend ainsi pourquoi l’obstruction échappe à toute restriction sur un nombre fini d’éléments et sort des hypothèses de la conjecture finitaire de Nash-Williams. Les conjectures universelles séparées de couverture et d’empilement tombent également, par équivalence logique. L’argument du corollaire 7.1 laisse leurs familles témoins indéterminées. [M1, p. 3, corollaire 1.2, p. 18, §6.1 et p. 19, corollaire 7.1]

## Comment la preuve interdit une couverture

Le manuscrit construit d’abord un matroïde uniforme autodual $Q$ sur deux copies d’un ensemble dénombrable $D$. Il choisit ses bases par paires complémentaires au cours d’une récurrence de longueur $2^{\aleph_0}$. Les échanges finis équilibrés préservent ces bases. La construction traite aussi les intervalles entre ensembles pour garantir que tout indépendant $I$ peut être étendu en un indépendant maximal dans **chaque** ensemble prescrit contenant $I$. [M1, p. 12, lemme 4.5, p. 15, proposition 5.4 et p. 16–17, théorème 5.5]

Sur un chemin indexé par les entiers, chaque liaison entre sommets voisins porte une copie de $D$. Chaque sommet impose la règle $Q$ aux deux faisceaux incidents. Les sommets pairs fournissent $M_0$, les impairs $M_1$. Une couverture éventuelle permettrait **d’attribuer chaque élément à un seul de ses deux bouts**. En effet, si $J_0\cup J_1=E$, on peut remplacer $J_1$ par $E\setminus J_0\subseteq J_1$ en conservant son indépendance. Un ultrafiltre désigne ensuite exactement l’un des deux côtés du faisceau central comme grand. En partant de ce côté, les bases de $Q$ imposent à chaque pas $\rho(x_k)>\rho(x_{k+1})$, où $x_k$ est l’ensemble des étiquettes reçues du côté intérieur et $\rho$ un rang ordinal auxiliaire. La suite aurait une plus petite valeur, suivie d’une valeur encore plus petite. [M1, p. 16, théorème 5.5, p. 18, figure 1 et §6.2, p. 19, équation (6.2)]

## L’attribution d’une liaison dans les cycles de glace

**Fait du laboratoire.** Dans CYC-0016, le flot décide si les flèches déjà orientées peuvent être complétées avec exactement deux entrées par site. CYC-0023 donne un certificat fini d’échec. Dans une région de huit sites du réseau de période deux, cinq flèches du bord imposées vers l’intérieur suffisent à dépasser le quota de la région. [Audit de CYC-0016](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md) · [Preuve de coupe de CYC-0023](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0023.md)

**Inférence de transfert.** On peut reprendre exactement le partage de la section 6.2. Dans le réseau biparti de la glace, une liaison a un bout A et un bout B. Pour chacun des deux types de sites, former un matroïde sur les liaisons qui en autorise au plus deux parmi les quatre incidentes à chaque site de ce type. Les quatre liaisons d’un site constituent un bloc uniforme de rang deux, autodual puisque le complément d’une paire est une paire. Donner chaque liaison à sa tête revient à partitionner les liaisons en deux indépendants, l’un pour A, l’autre pour B. Les flèches observées imposent le destinataire de leur liaison. Comme le réseau fini a $2|V|$ liaisons pour $2|V|$ places, tout partage admissible remplit exactement les deux places de chaque site.

Cette traduction redonne l’arithmétique du certificat. Les huit sites de la région ont seize places. Les douze liaisons internes doivent toutes y recevoir une tête, ce qui laisse **quatre** places pour les huit liaisons du bord. Cinq entrées imposeraient $12+5=17>16$. Par symétrie, le même calcul vaut pour cinq sorties. J’ai régénéré la géométrie et interrogé le flot pour chacun des choix de quatre ou cinq liaisons concordantes de ce bord, dans les deux sens. Avec quatre, les $2\binom84=140$ prescriptions ont un témoin complet dont j’ai vérifié les quotas et les sens imposés. Avec cinq, les $2\binom85=112$ prescriptions sont rejetées. Ce contrôle porte sur cette coupe en période deux. La classification de tous les masques jusqu’à cinq lectures relève du cycle. [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Fiche de CYC-0023]]

**Verdict.** L’attribution à une extrémité fournit une reformulation exacte du certificat de CYC-0023. Le refus fini se lit dans dix-sept têtes pour seize places. La descente du manuscrit exige une infinité de pas et ne donne ici ni accélération du flot ni conclusion sur P contre NP.

## Portée de la vérification

J’ai examiné le PDF de vingt pages et son texte paginé, puis contrôlé sur les rendus à 200 ppp des pages 2, 3, 16, 18 et 19 les quantificateurs, l’autodualité sur les mêmes étiquettes, les deux sens de parcours et le signe strict de la descente. La contre-lecture a porté en particulier sur le passage d’une partition mixte à une couverture et sur la portée universelle du corollaire 7.1. Le catalogue Lean de la révision indique la déclaration `OAI.InfiniteMatroidCounterexample.main` et le statut global de revue `unchecked`. Cette vérification documentaire est distincte d’un reçu de compilation. La preuve Lean n’a pas été rejouée localement. Lecture et contre-lecture ont été faites par le même lecteur, sans audit indépendant de la construction transfinie. [Catalogue Lean de la révision](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-185/README.md`](../../../fiches/openai-math-185/README.md)
