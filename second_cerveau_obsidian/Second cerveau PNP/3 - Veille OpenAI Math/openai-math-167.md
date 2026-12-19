---
aliases:
  - "Famille 167 · Distances distinctes depuis un point et paires à distance un"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-167/README.md"
---

# Famille 167 · Distances distinctes depuis un point et paires à distance un

Statut — Deux prépublications examinées. Appui de vérification pour CYC-0017 et test d’échantillonnage circonscrit pour CYC-0036.

Relevé — 2026-11-28

Mots-clés — distances planes, multiplicité, collisions, tirage sans remise, égalité de deux attaches

Concepts — borne, asymptotique, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 31)

## Questions et réponses

**Dans un nuage de points du plan, combien de distances presque chaque point voit-il, et combien de paires peuvent être à une distance donnée ?** Parmi $n$ points distincts, tous sauf $o(n)$ voient au moins $n^{1-\varepsilon}$ distances pour chaque $\varepsilon>0$ fixé. Pour toute longueur positive prescrite, le second manuscrit majore le nombre de paires qui la réalisent par $Cn^\beta$, avec des constantes absolues et $\beta<4/3$.

**Une borne sur les distances vues depuis presque tout point s’applique-t-elle à un point de départ prescrit ?** Le résultat garde un ensemble exceptionnel de points de départ. Il faut contrôler séparément un point fixé avant de lui appliquer une estimation de multiplicité.

**Quelle convention de tirage faut-il préciser pour comparer les probabilités de collision d’empreintes ?** Deux fonctions tirées indépendamment avec remise peuvent coïncider avec elles-mêmes. Un comptage sans remise retire ces paires diagonales et change le dénominateur.

## En mots simples

Un point au centre d’un cercle peut voir tous les autres points à la même distance. Pour les autres points, on peut compter combien de voisins partagent une même distance et repérer ceux pour lesquels les répétitions sont nombreuses. La preuve montre que les points qui voient peu de distances forment une fraction qui tend vers zéro. Si l’on fixe au contraire une seule longueur pour tout le nuage, chaque paire qui la réalise correspond à un point sur un cercle centré en un autre point. Un excès de telles rencontres imposerait des configurations que les équations excluent.

## Résultat

Sur un carré de côté un, chaque sommet voit deux distances distinctes, $1$ et $\sqrt{2}$. Sur l’ensemble du carré, quatre paires de sommets sont à distance un. Le premier manuscrit généralise la question « combien de distances voit-on depuis un point ? » et le second demande « combien de paires peuvent réaliser une même distance ? ». Pour le laboratoire, deux étapes des preuves se transportent entre ces problèmes et des populations finies de fonctions ou de réglages.

## Résultats des manuscrits

**M1 · Distances vues depuis un point.** Soit $P$ un ensemble quelconque de $n\ge2$ points distincts du plan euclidien. Pour $x\ne y$, soit $k_P(x,y)$ le nombre de points à la même distance de $x$ que $y$, en comptant $y$. Pour tout $s>0$ fixé, la proportion de paires **ordonnées** distinctes $(x,y)$ telles que $k_P(x,y)\ge n^s$ tend vers zéro, uniformément sur tous les $P$ de taille $n$. Il s’ensuit que, pour tout $\varepsilon>0$ fixé, tous les points de départ sauf $o(n)$ voient au moins $n^{1-\varepsilon}$ distances non nulles distinctes. Pour $0<\varepsilon<1$, la preuve prend $s=\varepsilon/2$. Depuis un point qui voit moins de $n^{1-\varepsilon}$ distances, les classes de taille inférieure à $n^s$ couvrent moins de $n^{1-\varepsilon/2}$ voisins. Presque tous ses voisins contribueraient donc au comptage des grandes classes. La vitesse de convergence reste indéterminée. Le centre d’un cercle portant les $n-1$ autres points illustre la nécessité d’autoriser des exceptions. [M1, p. 2, théorème 1.1 et corollaire 1.2, puis p. 3, §1.1.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf)

**M2 · Répétition d’une longueur fixée.** Il existe des constantes absolues $0<C<\infty$ et $1\le\beta<4/3$ telles que, pour tout entier $n\ge0$, tout ensemble de $n$ points distincts du plan euclidien compte au plus $Cn^\beta$ paires **non ordonnées** à distance un. Une homothétie donne la même borne pour toute longueur positive prescrite. Le gain $4/3-\beta$ est strictement positif. La preuve ne le chiffre pas. Pour l’obtenir, les auteurs raisonnent par contradiction sur les incidences entre les points et les cercles unité. Ils extraient un graphe dont ils contrôlent les degrés, étudient les réponses prévisibles à un nouveau test après plusieurs observations, puis excluent par l’algèbre les configurations critiques. [M2, p. 1, théorème 1.1 et §1.1, p. 2–4, §1.2.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf)

Dans M1, la formule du produit équilibre les logarithmes des écarts de coordonnées sur les différentes valeurs absolues du corps de nombres. Le manuscrit traduit cette égalité en une identité sur des partitions emboîtées et compare les masses sur les branches de leurs arbres. [M1, p. 3–4, §1.1, p. 9 et 21.]

M1 compare les masses sur des partitions emboîtées grâce à la formule du produit, tandis que M2 exclut par l’algèbre les configurations critiques d’un graphe d’incidences. [M1, p. 3–4, §1.1. M2, p. 2–4, §1.2.]

## Ce qui a débloqué

- **Familles** — combinatoire, algébrisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Dans M1, conserver les égalités de distances en passant à un corps de nombres et comparer les masses sur des partitions emboîtées. Dans M2, coder les paires par des incidences entre points et cercles.
- **Sphère d’accueil** — théorie des nombres, algèbre
- **Outil** — Comparer les masses sur des partitions au moyen d’une identité arithmétique dans M1 et exclure les configurations d’incidence critiques par leurs équations dans M2. — ancrage : « M1 compare les masses sur des partitions emboîtées grâce à la formule du produit, tandis que M2 exclut par l’algèbre les configurations critiques d’un graphe d’incidences. »
- **Hypothèse qui rend l’outil applicable** — Les points sont distincts dans le plan euclidien. — ancrage : « Soit $P$ un ensemble quelconque de $n\ge2$ points distincts du plan euclidien. »
- **Forme d’obstacle levé** — Dans M1, relier le petit nombre de distances vues depuis un point à la fréquence des grandes classes autour de lui. — ancrage : « Presque tous ses voisins contribueraient donc au comptage des grandes classes. »
- **Ce que l’outil ne donne pas** — Une valeur numérique pour le gain sur l’exposant de la borne des paires à distance un.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf) et [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf) et les renvois dans leurs démonstrations. Les 16 travaux et leurs emplois figurent dans le [relevé complet](../../../laboratoire/02_LITERATURE/openai-math-167-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Steven N. Evans et Frederick A. Matsen, *The phylogenetic Kantorovich–Rubinstein metric for environmental sequence samples* | 2012 | [M1 réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf#page=4) · P. 4 et 21, exprimer le coût de transport dans un arbre par la somme des déséquilibres de masse sur ses arêtes. | à verser |
| Salma Kuhlmann, *Real algebraic geometry lecture notes: Lecture 09* | 2009 | [M1 réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf#page=6) · P. 6, transférer aux nombres réels algébriques le motif exact des égalités et inégalités de distances. [M2 réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf#page=4) · P. 4, réaliser algébriquement une configuration en préservant les distances unité et la distinction des points. | à verser |
| James S. Milne, *Algebraic number theory* | 2020 | [M1 réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf#page=9) · P. 9, normaliser les valeurs absolues et annuler la somme pondérée des logarithmes par la formule du produit. [M2 réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf#page=17) · P. 17–18, formule du produit et compatibilité des poids des places par extension du corps. | à verser |
| David Haussler et Emo Welzl, *ε-nets and simplex range queries* | 1987 | [M2 réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf#page=28) · P. 28–29, spécialiser le double échantillonnage aux couples qui coïncident sur exactement une coordonnée. | à verser |
| László A. Székely, *Crossing numbers and hard Erdős problems in discrete geometry* | 1997 | [M2 réf. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf#page=6) · P. 6, borne d’incidence entre points et courbes pour les cercles unité. | à verser |

## CYC-0017 · Retrouver les collisions avec remise

**Fait du laboratoire.** Le cycle tire indépendamment deux fonctions parmi les $A$ fonctions distinctes de la boule de circuits et compare leurs profils cubiques. Une fonction peut être tirée deux fois. Au contrôle à quatre entrées et quatre portes, les deux profils ont pour effectifs $8\,360$ et $5\,264$, soit $A=13\,624$. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Démonstration et effectifs, §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

**Transfert calculé.** Dans la preuve du lemme 5.1 de M1, un ensemble de taille $b$ dans une population de taille $k$ fournit $b(b-1)$ des $k(k-1)$ paires ordonnées distinctes. Cette étape est valable pour chaque classe de profils, indépendamment de toute géométrie [M1, p. 15, preuve du lemme 5.1]. Avec les deux effectifs du cycle, on trouve $8\,360\times8\,359+5\,264\times5\,263=97\,585\,672$ collisions hors diagonale. Rétablir les $13\,624$ paires identiques donne $97\,599\,296$ collisions sur $13\,624^2$ tirages. Pour les deux profils, l’excès normalisé du cycle vaut donc $2\times97\,599\,296/13\,624^2-1=149\,769/2\,900\,209<1/16$. Ce contrôle retrouve le résultat publié à cette taille, hors du calendrier asymptotique. Pour aborder la conjecture du cycle, il manque les fréquences des profils aux budgets prescrits. La borne géométrique de M1 porte sur les rayons autour d’un point. [Bilan CYC-0017](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

## CYC-0036 · Ce qu’un échantillon révèle sur deux attaches

**Fait du laboratoire.** Lorsque la garde est fausse, le bloc d’origine admet exactement les couples $00$ et $11$ aux deux attaches. Après suppression d’une implication du petit anneau, la même tranche admet également $10$. Cette unique exception réfute l’égalité des attaches dans le bloc modifié. [Bilan CYC-0036](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md) · [Table de la mutation](../../../laboratoire/07_EXPERIMENTS/CYC-0036/oracle.json)

**Transfert calculé.** M2 appelle croix stricte $R_y$ l’ensemble des couples qui coïncident avec $y$ sur exactement une coordonnée. Sur deux bits, $R_{(0,1)}=\{00,11\}$ code précisément l’égalité recherchée. Pour une loi quelconque $\nu$ sur un produit fini, le lemme 6.1 borne la probabilité que $k$ tirages indépendants appartiennent tous à une croix de masse $<1-\alpha$, même si la croix est choisie après observation. La borne vaut $2(2k+1)^2 2^{-k\alpha/2}$ pour $0<\alpha<1$ et $k\alpha\ge8$ [M2, p. 14, équation (3.15), et p. 29, lemme 6.1]. Sur la tranche mutée, **sous l’uniforme sur les trois couples distincts admis**, la croix de l’égalité a masse $2/3$. La probabilité exacte de manquer $10$ en cinq tirages avec remise vaut donc $(2/3)^5=32/243$. C’est le calcul direct pour la croix fixée. Pour une croix choisie après observation, prendre par exemple $k=256$, $\alpha=1/4$ donne la borne simultanée $526\,338/2^{32}$. L’échantillonnage mesure le risque de manquer un témoin sous une loi donnée. Construire un échantillonneur de cette loi à partir des clauses serait une étape supplémentaire. Le certificat exact du cycle repose sur la projection des implications.

## Verdict et contrôles

**Verdict.** M1 vérifie la convention de comptage qui retrouve les collisions de CYC-0017. M2 chiffre le risque de manquer le contre-exemple de CYC-0036. Le seuil asymptotique de CYC-0017 reste à démontrer et le comptage de M2 ne réduit pas le coût établi de la projection exacte de CYC-0036.

Lecture ciblée des deux textes paginés et vérification visuelle à 200 dpi des formules utilisées, en M1 p. 2 et 15 et en M2 p. 1, 14 et 29 (pagination PDF). La contre-lecture a distingué point exceptionnel et point quelconque, paires ordonnées et non ordonnées, tirages avec et sans remise, et probabilité sous une loi choisie et existence d’un prolongement. Les calculs sur le carré, les collisions et le support de la mutation ont été refaits. L’index officiel fourni mentionne pour M1 la déclaration Lean `OAI.WeakPinned.main` dans `OAI/Geometry/PinnedDistances/Main.lean`. Pour M2, aucune entrée correspondante n’y a été repérée. La lecture de cet index ne fournit pas de reçu de compilation. Travail d’un seul lecteur, sans compilation locale, reproduction intégrale des preuves ni audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-167/README.md`](../../../fiches/openai-math-167/README.md)
