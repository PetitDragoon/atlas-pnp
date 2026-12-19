---
aliases:
  - "Famille 015 · Équidistribution des paquets de tores en degrés premier, quatre et six"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-015/README.md"
---

# Famille 015 · Équidistribution des paquets de tores en degrés premier, quatre et six

Statut — Lecture ciblée de trois prépublications. Aucun appui établi aux conclusions P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — corps totalement réels, classes d’idéaux, réseaux, mesure de Haar, biais cubique  
Concepts — uniforme, asymptotique, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 17)

## Questions et réponses

**Comment savoir si des familles de réseaux de volume un finissent par se répartir dans tout l’espace quand leur discriminant grandit ?** Les moyennes sont prises sur des paquets complets, en pondérant chaque orbite par son volume. Dans les trois cadres arithmétiques précisés dans la fiche, elles convergent pour chaque test continu à support compact et la masse est conservée.

**Vers quelle mesure convergent les moyennes des paquets de tores étudiés ?** Pour les suites arithmétiques admises en degrés premier, quatre ou six, les tests continus à support compact convergent vers leur moyenne de Haar sur les réseaux de covolume un. La masse est conservée.

**Comment faudrait-il identifier un paquet pour en déduire la fréquence d’un coefficient cubique ?** Il faudrait relier sa loi à la loi uniforme des fonctions distinctes sous le budget du cycle 22 et identifier un test qui lise le coefficient étudié.

## En mots simples

On rassemble des réseaux en familles et on donne à chaque orbite un poids proportionnel à son volume. Même si la famille grandit, une partie de son poids pourrait s’éloigner indéfiniment. Le poids restant pourrait aussi se concentrer sur une partie plus petite de l’espace. Les estimations sur les réseaux écartent ces possibilités dans les degrés et pour les ordres étudiés. Chaque test continu fixé y retrouve alors la moyenne de tout l’espace.

## Ce qui a débloqué

- **Familles** — compacité et limite, invariants
- **Sphère de départ** — théorie des nombres
- **Transformation** — Représenter les classes d’idéaux par des orbites de réseaux et identifier les mesures limites de leurs paquets.
- **Sphère d’accueil** — équations et dynamique
- **Outil** — En degré premier, la rigidité identifie les composantes d’entropie positive de la mesure limite. — ancrage : « Pour chaque nombre premier fixé $d\geq5$, l’entropie positive des composantes de la mesure limite permet d’appliquer un théorème de rigidité qui les identifie à $m_d$. »
- **Hypothèse qui rend l’outil applicable** — Pour cette étape de M1 le degré premier est fixé et vaut au moins cinq. — ancrage : « Pour chaque nombre premier fixé $d\geq5$, l’entropie positive des composantes de la mesure limite permet d’appliquer un théorème de rigidité qui les identifie à $m_d$. »
- **Forme d’obstacle levé** — En degré composé, il fallait encore exclure la concentration sur des espaces plus petits. — ancrage : « Dans ce degré composé, la rigidité laisse subsister des limites possibles sur des espaces plus petits. »
- **Ce que l’outil ne donne pas** — La convergence pour un test fixé ne donne pas de précision pour des tests qui varient avec la taille.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet


## Ce que mesurent les trois manuscrits

Un corps de nombres totalement réel de degré $d$ permet de représenter ses éléments par $d$ coordonnées réelles. Un idéal donne ainsi un réseau de points. On le normalise pour que sa cellule fondamentale ait volume un. En étirant certains axes et en contractant les autres à volume constant, on parcourt une orbite de réseaux. Un **paquet** réunit une famille arithmétique complète de ces orbites compactes. On choisit une orbite proportionnellement à son volume, puis un réseau selon la probabilité invariante sur cette orbite.

Pour chacune des trois familles ci-dessous, le manuscrit établit que, pour toute fonction continue $f$ à support compact dans l’espace $X_d$ des réseaux de covolume un, sa moyenne sur le paquet tend vers sa moyenne sous la probabilité invariante de Haar $m_d$. La masse totale est conservée dans la limite. Précisément, pour toute suite admissible et tout $\varepsilon>0$, un même compact contient au moins $1-\varepsilon$ de la masse de chaque paquet assez loin dans la suite. Le degré est fixé et l’ordre des plongements réels peut être choisi pour chaque terme.

| Manuscrit et rôle | Paquet et paramètre qui tend vers l’infini |
|---|---|
| **M1 · Tout type local en degré premier.** Pour chaque nombre premier fixé $d\geq5$, l’entropie positive des composantes de la mesure limite permet d’appliquer un théorème de rigidité qui les identifie à $m_d$. | Pour tout réseau plein $M$ d’un corps totalement réel $K$ de degré $d$, on prend le paquet complet de son type d’homothétie locale. Le discriminant demandé est $D(M)=\lvert\operatorname{Disc}(K)\rvert[\mathcal O_K:\mathcal O(M)]^2$, où $\mathcal O_K$ est l’anneau des entiers et $\mathcal O(M)$ l’ordre des éléments préservant $M$ par multiplication. Si $D(M_i)\to\infty$, les mesures tendent vers $m_d$, même à corps fixé lorsque l’indice croît. Un ordre multiplicateur peut regrouper plusieurs types locaux. [M1, p. 1–2, théorème 1.1, et p. 13, fin de preuve.] [PDF de M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equidistribution-of-Prime-Degree-Torus-Packets-with-Arbitrary-Local-Type-September-24-2026/paper.pdf) |
| **M2 · Tout ordre en degré quatre.** Dans ce degré composé, la rigidité laisse subsister des limites possibles sur des espaces plus petits. Un comptage utilisant la résolvante cubique permet d’exclure trois configurations de plans. | Pour toute suite de corps quartiques totalement réels *primitifs* (aucun corps strictement intermédiaire entre $\mathbb Q$ et $K$), on peut choisir un ordre quelconque $\mathcal O\subseteq\mathcal O_K$. On prend toutes les classes d’idéaux inversibles de cet ordre et les changements de signe des coordonnées. Si $\lvert\operatorname{Disc}(\mathcal O_i)\rvert\to\infty$, la limite est $m_4$. Ici aussi le corps peut rester fixé. L’inversibilité des idéaux circonscrit l’extension aux ordres non maximaux. [M2, p. 2–3, théorème 1.1, et p. 67–68, § 9.2.] [PDF de M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/quartic-torus-packets.pdf) |
| **M3 · Ordre maximal en degré six.** Des estimations dans des voisinages étroits, combinées à un conditionnement à plusieurs échelles, excluent les composantes homogènes propres susceptibles de subsister. | Pour toute suite de corps sextiques totalement réels primitifs, le paquet contient toutes les classes ordinaires d’idéaux de $\mathcal O_K$ et tous les changements de signe. Si $\lvert\operatorname{Disc}(K_i)\rvert\to\infty$, sa mesure tend vers $m_6$. Le discriminant est cette fois celui du corps. Faire varier des sous-ordres dans un corps fixé sort de cet énoncé. [M3, p. 2, théorème 1.1, p. 3 et p. 51, § 9.] [PDF de M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/primitive-sextic-torus-packets.pdf) |

## Ce que demande le laboratoire

Dans CYC-0022, chaque **fonction booléenne distincte** calculable sur $n$ entrées avec au plus $M$ portes reçoit le même poids. Le cycle demande à quelle fréquence le coefficient du monôme $x_1x_2x_3$ vaut un. Pour chaque couple autorisé de paramètres fixé, il faudrait s’approcher de $1/2$ à $1/(8\sqrt{k})$ près à des longueurs arbitrairement grandes, avec $k=\lfloor(n-2)/2\rfloor$. Au point étudié $n=52$, $M=104$, on obtient $k=25$, puis $1/(8\sqrt{25})=1/40$. La fréquence recherchée à cette taille se situe donc entre $19/40$ et $21/40$. Le cycle borne la proportion des fonctions de très petite taille et laisse ouverte la fréquence sur le reste de la population. [Bilan de CYC-0022](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md)

## Le transfert envisagé

L’objet commun est une moyenne sous une probabilité spécifiée. Pour utiliser l’un des théorèmes dans CYC-0022, il faudrait relier la loi d’un paquet au tirage uniforme des fonctions **à ce budget**, identifier le test du coefficient cubique et calculer sa moyenne sous Haar. Il resterait à borner l’erreur à l’échelle $1/(8\sqrt{k})$, qui décroît avec $n$. Une convergence pour chaque test continu fixé ne fournit à elle seule ni cette correspondance ni ce contrôle pour des tailles et des tests variables. Les discriminants des manuscrits mesurent la croissance arithmétique et ne donnent aucun coût en portes.

Le mot *tore* a aussi un sens concret différent dans CYC-0030. Les auxiliaires y occupent une grille périodique finie. Leur détection dépend du sous-groupe engendré par les pas conservés dans les clauses. Sur la grille $11\times11$ du rapport, des pas tous parallèles laissent onze droites séparées. Le volume d’une orbite de réseaux réels ne calcule ni ce sous-groupe ni les clauses retirables. **Verdict — Aucun de ces trois résultats n’étaye une conclusion du laboratoire sur le biais cubique, la détection des auxiliaires ou P contre NP.** [Bilan de CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

## Contrôles et portée

Lecture ciblée des définitions, des trois théorèmes 1.1 et des fins de démonstration dans les textes paginés. Les trois pages portant les énoncés ont été rendues à 200 ppp et relues sur image. La contre-lecture a porté sur le degré fixé, le discriminant pertinent, l’inversibilité, la normalisation par le volume total et le sens de l’inégalité de non-fuite. L’intervalle de CYC-0022 a été recalculé en fractions exactes. L’index officiel de formalisation de la révision citée ne répertorie aucun des trois manuscrits. Aucun reçu de compilation associé n’a été examiné et aucune preuve Lean n’a été reproduite localement. Ce relevé par un lecteur unique laisse les lemmes techniques et l’audit indépendant des démonstrations hors de sa portée.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equidistribution-of-Prime-Degree-Torus-Packets-with-Arbitrary-Local-Type-September-24-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/quartic-torus-packets.pdf), [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/primitive-sextic-torus-packets.pdf) et les passages qui citent ces travaux. Les renvois précisent les usages en degré premier, quatre ou six.

La [liste complète des 27 travaux](../../../laboratoire/02_LITERATURE/openai-math-015-travaux-anterieurs.md) donne les renvois pour chaque manuscrit. Les travaux suivants interviennent dans les étapes principales.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Manjul Bhargava, *Higher composition laws III: The parametrization of quartic rings* | 2004 | M2 [1], p. 25 — La résolvante cubique décrit les trois partitions en paires des quatre plongements. | à verser |
| Manfred Einsiedler, Anatole Katok et Elon Lindenstrauss, *Invariant measures and the set of exceptions to Littlewood’s conjecture* | 2006 | M1 [2], p. 13 — La classification des mesures invariantes identifie la composante d’entropie positive à la mesure invariante en degré premier. | à verser |
| Manfred Einsiedler, Elon Lindenstrauss, Philippe Michel et Akshay Venkatesh, *Distribution of periodic torus orbits on homogeneous spaces* | 2009 | M1 [3], p. 12 — Le critère par les tubes transforme une estimation de masse en minoration d’entropie. | à verser |
| Kurt Mahler, *On lattice points in n-dimensional star bodies. I. Existence theorems* | 1946 | M1 [9], p. 10 — Le critère de compacité par le plus court vecteur empêche la fuite de masse. | à verser |
| OpenAI, *Equidistribution of Prime-Degree Torus Packets with Arbitrary Local Type* | 2026 | M2 [18], p. 19 — L’argument des boules ordinaires en degré premier est adapté aux mesures dominées en degré quatre. | [[3 - Veille OpenAI Math/openai-math-015\|Fiche de famille 015]] |
| OpenAI, *Equidistribution of primitive quartic torus packets for arbitrary orders* | 2026 | M3 [14], p. 5 — Les formules de volume et les estimations de vecteurs en degré quatre sont adaptées au paquet sextique. | [[3 - Veille OpenAI Math/openai-math-015\|Fiche de famille 015]] |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-015/README.md`](../../../fiches/openai-math-015/README.md)
