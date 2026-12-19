---
aliases:
  - "Famille 211 · Quand une grande carte aléatoire ressemble à une sphère ou à un arbre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-211/README.md"
---

# Famille 211 · Quand une grande carte aléatoire ressemble à une sphère ou à un arbre

Statut — Lecture ciblée. Appui local au recollement par un seul état dans CYC-0044.  
Relevé — 2026-11-28  
Mots-clés — cartes planaires, Fortuin–Kasteleyn, géométrie de Liouville, marche aléatoire, sommet d’articulation  
Concepts — modele, asymptotique, coupure, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 35)

## Questions et réponses

**Comment une carte finie qui contient des cycles peut-elle prendre la forme d’un arbre quand on observe ses distances à grande échelle ?** Pour un poids de composante fixé au-dessus de quatre, le septième manuscrit décompose la carte en blocs. Il compare ensuite les distances de la carte à celles de l’arbre des blocs. Les distances redimensionnées et la masse des sommets convergent ensemble en loi.

**Pourquoi le recollement en un seul sommet retire-t-il exactement une composante ?** Seules les composantes qui contiennent le sommet commun fusionnent. On passe de $k_1+k_2$ à $k_1+k_2-1$ composantes. Pour deux blocs compatibles d’égalités ou d’oppositions binaires avec un seul sommet partagé et libre, le compte est donc $N_1N_2/2$.

**Que faut-il transmettre quand deux blocs partagent deux états ?** Il faut garder la relation entre les deux bits partagés. Un bloc qui impose $x=y$ et un autre qui impose $x\ne y$ admettent chacun deux affectations, mais leur réunion n’en admet aucune.

## En mots simples

Une grande carte peut contenir des boucles jusque dans ses morceaux. Au-dessus du seuil étudié, ces morceaux sont reliés entre eux comme les branches d’un arbre. On mesure ce que coûte le passage à travers les morceaux le long d’une branche. Cette comparaison explique pourquoi un arbre décrit à la fois les distances à grande échelle et la répartition de la masse. Sous le seuil, les distances et la masse dessinent une sphère.

## Ce qui a débloqué

- **Familles** — décomposition, compacité et limite
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Pour le régime au-dessus de quatre, passer de la carte à ses blocs et comparer les distances à la profondeur dans leur arbre.
- **Sphère d’accueil** — probabilités
- **Outil** — Décomposer la carte en blocs avant de comparer les distances à celles d’un arbre. — ancrage : « La preuve la décompose en blocs avant d’en comparer les distances à celles d’un arbre. »
- **Hypothèse qui rend l’outil applicable** — Le poids des composantes est fixé et strictement supérieur à quatre dans le régime d’arbre de M7. — ancrage : « Pour un poids de composante fixé au-dessus de quatre, le septième manuscrit décompose la carte en blocs. »
- **Forme d’obstacle levé** — Passer des cycles présents à taille finie à une limite arborescente pour les distances et la masse. — ancrage : « Pour chaque réel $q>4$ fixé, il existe $0<c(q)<\infty$ tel que les distances multipliées par $c(q)/\sqrt n$, avec la mesure des degrés, convergent en loi vers l’arbre continu aléatoire brownien sur toute la suite des tailles. »
- **Ce que l’outil ne donne pas** — Dans le résultat distinct de M1 sur les trajectoires au poids deux, les marches partent de la mesure des degrés.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** Un lemme fini de M7 explique comment compter les états compatibles quand deux blocs d’égalités et d’oppositions du cycle 44 se touchent en un seul sommet. Dès qu’ils partagent deux états, il faut aussi connaître la relation entre ces états. Les limites de sphères, d’arbres et de marches ne fournissent pas de borne de coût pour SAT.

## Ce que montrent les sept manuscrits

Une carte est ici un graphe dessiné sur la sphère, avec une arête orientée distinguée. La taille $n$ compte les arêtes. Dans le modèle de Fortuin–Kasteleyn (FK), on tire à la fois la carte et un sous-ensemble de ses arêtes. Le paramètre $q$ règle le poids du tirage. Les distances utilisent toutes les arêtes de la carte. La masse d’un sommet $v$ vaut $\deg(v)/(2n)$, une boucle contribuant deux au degré. La question géométrique est celle de la forme que l’on observe en faisant tendre $n$ vers l’infini. [M1, p. 1, § 1.1] [M7, p. 1, § 1.1]

| Manuscrit et rôle | Énoncé relevé dans le PDF |
|---|---|
| **M6 · La géométrie intrinsèque** | Pour chaque $q$ fixé dans $(0,4)$, et séparément pour les cartes munies d’un arbre couvrant, il existe une échelle déterministe $a_n>0$ tendant vers zéro. Les distances multipliées par $a_n$ et la mesure des degrés convergent ensemble en loi vers une sphère quantique de Liouville d’aire un. La convergence de Gromov–Hausdorff–Prokhorov compare simultanément géométrie et répartition de la masse. Elle vaut le long de tous les entiers positifs, sans uniformité annoncée en $q$. Le cas de l’arbre couvrant a pour paramètre de Liouville $\gamma=\sqrt{2}$. [M6, p. 5, théorème 1.1] [PDF M6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/main.pdf) |
| **M4 · Où passent les interfaces** | Pour $0<q<4$ fixé, on déplie les $4n$ triangles de la carte dans une même coordonnée conforme, fixée par trois points d’aire envoyés sur $0,1,\infty$. L’aire, le graphe des distances entre **toutes** les paires de sommets après normalisation déterministe et les interfaces emboîtées convergent conjointement en loi. À la limite, les interfaces forment un ensemble de boucles conformes indépendant de la surface. Leur ordre de parcours est conservé à reparamétrage près. Le manuscrit utilise la limite intrinsèque de M6. [M4, p. 4, théorèmes 1.1 et 1.2] [PDF M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/main.pdf) |
| **M5 · Le seuil $q=4$** | Quand $\gamma$ tend vers 2 par valeurs inférieures, le champ et sa mesure d’aire, dans la normalisation à trois marques du texte, ont une limite critique non dégénérée. Pour les cartes FK à $q=4$, il existe $a_n>0$ tendant vers zéro tel que l’aire, le graphe complet des distances redimensionnées et les interfaces convergent conjointement vers la sphère critique avec des boucles conformes indépendantes de paramètre 4. Le théorème discret vaut pour toute la suite des tailles. Le passage $\gamma\uparrow 2$ du premier résultat concerne le champ et l’aire. La métrique critique fait l’objet d’une construction distincte. [M5, p. 4, théorème 1.1 et suite] [M5, p. 5, théorème 1.2] [PDF M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-Liouville-quantum-sphere-and-geometric-limits-of-FK-maps-at-q-equals-4-September-24-2026/main.pdf) |
| **M7 · Au-dessus du seuil** | Pour chaque réel $q>4$ fixé, il existe $0<c(q)<\infty$ tel que les distances multipliées par $c(q)/\sqrt n$, avec la mesure des degrés, convergent en loi vers l’arbre continu aléatoire brownien sur toute la suite des tailles. Une carte finie peut contenir des cycles. La preuve la décompose en blocs avant d’en comparer les distances à celles d’un arbre. [M7, p. 2, théorème 1.1] [M7, p. 15, lemme 4.1] [PDF M7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brownian-continuum-random-tree-limits-of-finite-Fortuin-Kasteleyn-maps-above-four-September-24-2026/main.pdf) |
| **M2 · Les vitesses de diffusion** | Dans le cas Ising $q=2$, la marche fait une tentative par unité de temps en moyenne et choisit uniformément une demi-arête incidente. Pour cette convention, si $\lambda_{n,j}$ est la $j$-ième valeur propre de l’opposé du générateur, les $n\lambda_{n,j}$ ordonnées avec multiplicité convergent en loi, dans la topologie produit, conjointement avec la surface et la trace de la chaleur. Cette trace converge uniformément sur chaque intervalle $[\delta,T]$ avec $0<\delta<T<\infty$. La limite décrit la diffusion sur la sphère de paramètre $\sqrt{3}$. M2 s’appuie sur M4 et M6 et fournit l’entrée électrique de M1. [M2, p. 2–4, § 1.1 et théorème 1.1] [PDF M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/spectral-convergence-critical-fk-ising-planar-maps.pdf) |
| **M1 · Les trajectoires en temps réel** | Toujours pour $q=2$, prendre toute échelle déterministe $a_n>0$ tendant vers zéro qui donne la limite métrique et mesurée prescrite. Pour tout entier **fixé** $r\geq1$, lancer indépendamment, conditionnellement à la carte, $r$ marches depuis la mesure des degrés. Leurs trajectoires interpolées, lues au temps $nt$, convergent conjointement avec la surface vers $r$ mouvements browniens de Liouville conditionnellement indépendants sur la même sphère. La preuve utilise notamment la conductivité unité de M2. Les départs arbitraires ne sont pas couverts. [M1, p. 2, théorème 1.1] [M1, p. 3, § 1.3] [PDF M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Random-Walks-on-Critical-FK-Ising-Maps-and-Liouville-Brownian-Motion-October-5-2026/fk-ising-walk-limit.pdf) |
| **M3 · L’horloge des cartes pondérées par les arbres** | Choisir uniformément une paire formée d’une carte enracinée à $n$ arêtes et d’un de ses arbres couvrants. Partir de la mesure des degrés et marcher sur toutes les arêtes au taux de tentative un. Pour tout horizon fixé $0<T<\infty$, la **loi conditionnelle** de la trajectoire lue au temps $nt$, sachant la paire, converge en loi avec la géométrie vers celle de la diffusion sachant la sphère de paramètre $\sqrt{2}$. Le facteur d’accélération est exactement $n$ avec l’énergie continue normalisée par $1/2$. M3 prend appui sur la géométrie de cet ensemble fournie par M6. [M3, p. 2–3, § 1.1] [M3, p. 4, théorème 1.1] [PDF M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/linear-clock-random-walk-tree-weighted-planar-maps.pdf) |

## Une opération commune avec le cycle 44

**Dans M7.** Deux cartes portent des sous-graphes couvrants et sont recollées en exactement un sommet. Si les sous-graphes ont respectivement $k_1$ et $k_2$ composantes, leur réunion en a $k_1+k_2-1$. Seules les deux composantes contenant le sommet commun fusionnent. M7 utilise cette identité pour factoriser son poids de carte normalisé. C’est une égalité sur des graphes finis, utilisable avant tout passage à la limite. [M7, p. 15, preuve du lemme 4.1]

**Dans le laboratoire.** Après fixation du mot public, les relations d’un sous-problème de CYC-0044 sont toutes de la forme $x_u\oplus x_v=s$, où le bit $s$ est connu. Une valeur à la racine détermine les autres par propagation. Une arête hors de la forêt peut contredire ces valeurs. Le cycle vérifie chaque condition de fermeture avant d’accepter le mot. [Rapport CYC-0044, « Propriété qui rend la décision efficace »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Transfert et contrôle.** Les sommets sont maintenant les états privés et les arêtes leurs égalités ou oppositions. Dans un graphe compatible à $k$ composantes, il y a exactement $2^k$ affectations de ces états, car chaque composante possède un bit initial libre. Si deux graphes compatibles ont exactement un sommet commun, retourner tous les bits de sa composante permet d’accorder les deux valeurs à la jonction. L’identité de M7 donne alors $N=N_1N_2/2$, où $N_i$ compte les affectations du graphe $i$. Ainsi $x=y$ et $x\ne z$ admettent chacun deux affectations. Au recollement, l’énumération des huit triplets donne exactement $(x,y,z)=(0,0,1)$ et $(1,1,0)$. Si les deux blocs partagent aussi $y$, les relations $x=y$ et $x\ne y$ donnent zéro affectation commune sur les quatre possibles. Ce second calcul délimite le recours au seul nombre de composantes. Pour des états fixés de l’extérieur ou des relations binaires plus générales, il faut conserver les compatibilités à l’interface. [Rapport CYC-0040, garantie de remplacement](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

## Portée des vérifications

Lecture ciblée des textes paginés pour les définitions, énoncés et réserves cités. Les numéros de pages PDF sont consécutifs dans les sept extractions et concordent avec les longueurs de 16, 90, 59, 123, 217, 232 et 25 pages. Pages regardées en image à 200 ppp pour contrôler quantificateurs et formules avant rédaction : M1 p. 2, M2 p. 3, M3 p. 4, M4 p. 4, M5 p. 5, M6 p. 5, M7 p. 2 et 15. La contre-lecture a notamment distingué convergence en loi et égalité à taille finie, ainsi que partage d’un ou de deux états. Les deux exemples de recollement ont été énumérés en Python. Les chemins des sept publications sont absents de l’index de formalisation fourni pour la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. Aucune compilation Lean ni reproduction des preuves géométriques n’a été effectuée. Cette lecture et ses contrôles relèvent d’un seul lecteur.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des sept manuscrits et les passages qui appellent leurs références. [M1, p. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Random-Walks-on-Critical-FK-Ising-Maps-and-Liouville-Brownian-Motion-October-5-2026/fk-ising-walk-limit.pdf#page=15) · [M2, p. 87](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/spectral-convergence-critical-fk-ising-planar-maps.pdf#page=87) · [M3, p. 57](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/linear-clock-random-walk-tree-weighted-planar-maps.pdf#page=57) · [M4, p. 119](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/main.pdf#page=119) · [M5, p. 213](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-Liouville-quantum-sphere-and-geometric-limits-of-FK-maps-at-q-equals-4-September-24-2026/main.pdf#page=213) · [M6, p. 230](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/main.pdf#page=230) · [M7, p. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brownian-continuum-random-tree-limits-of-finite-Fortuin-Kasteleyn-maps-above-four-September-24-2026/main.pdf#page=24).

La [liste complète des 123 travaux](../../../laboratoire/02_LITERATURE/limites-cartes-planaires-fk-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux suivants interviennent dans les arguments décrits ci-dessus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Bertrand Duplantier, Jason Miller, Scott Sheffield, *Liouville quantum gravity as a mating of trees* | 2021 | M1 [5] · Identifie la surface continue décrite par les deux contours. M2 [11] · Définit la sphère d’aire un observée avec l’exploration. M3 [5] · Identifie les deux contours, leur courbe de remplissage et la sphère d’aire finie. M4 [16] · Relie le cône quantique, ses contours et le recollement de ses bords. M5 [25] · Fournit l’échantillonnage des marques selon l’aire et le découpage sous-critique. M6 [13] · Reconstruit les surfaces et leurs identifications à partir des intervalles du contour. | à verser |
| Ewain Gwynne, Xin Sun, *Scaling limits for the critical Fortuin-Kastelyn model on a random planar map III: finite volume case* | 2015 | M1 [9] · Donne le codage d’inventaire et la limite du contour conditionné en volume fini. M2 [20] · Donne la limite du contour en volume fini pour le codage d’inventaire. M4 [21] · Donne la limite conditionnée des mots d’inventaire et les estimations locales pour les ponts. M6 [27] · Donne la limite du contour en volume fini sous le conditionnement de mot vide. | à verser |
| OpenAI, *Metric-measure limits of subcritical FK and spanning-tree planar maps* | 2026 | M2 [31] · Donne la convergence intrinsèque et la comparaison métrique avec des marques. M3 [22] · Fournit la géométrie commune aux cartes et la limite des cartes locales. M4 [39] · Fournit la limite métrique intrinsèque des cartes sous-critiques. | [[3 - Veille OpenAI Math/openai-math-211\|fiche de la famille 211]] |
| William Da Silva, Xingjian Hu, Ellen Powell, Mo Dick Wong, *Scaling limits of critical FK-decorated random planar maps with q=4* | 2026 | M5 [16] · Donne le résolvant et le comportement critique des fonctions génératrices de disques. | à verser |
| N. Broutin et J.-F. Marckert, *Asymptotics of trees with a prescribed degree sequence and applications* | 2014 | M7 [6] · Donne la convergence jointe des hauteurs, du contour et de la marche aux tailles admissibles. | à verser |
| OpenAI, *Canonical conformal limits of subcritical FK planar maps* | 2026 | M2 [30] · Fournit les coordonnées conformes conjointes et les visites des coins par l’exploration. M3 [21] · Fournit l’argument local de flot adapté pour exclure une énergie dégénérée. | [[3 - Veille OpenAI Math/openai-math-211\|fiche de la famille 211]] |
| OpenAI, *Spectral convergence for critical FK–Ising planar maps* | 2026 | M1 [12] · Fournit la conductivité unité qui fixe l’horloge de la marche. | [[3 - Veille OpenAI Math/openai-math-211\|fiche de la famille 211]] |

## Liaisons

- précise : [[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|Comment décider avec de nombreux états partagés entre blocs ?]] (compte les affectations de deux blocs de parités reliés par un seul état libre dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-211/README.md`](../../../fiches/openai-math-211/README.md)
