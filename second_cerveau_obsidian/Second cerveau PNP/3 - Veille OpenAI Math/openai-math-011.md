---
aliases:
  - "Famille 011 · Les facteurs premiers du voisin inférieur d’un nombre premier"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-011/README.md"
---

# Famille 011 · Les facteurs premiers du voisin inférieur d’un nombre premier

Statut — Aucun appui établi aux conclusions P/NP des cycles 17 et 22.  
Relevé — 2026-11-28  
Mots-clés — nombres premiers, indicatrice d’Euler, loi de Poisson–Dirichlet, parité, biais cubique  
Concepts — comptage, uniforme, asymptotique, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 16)

## Questions et réponses

**Comment construire beaucoup d’entiers distincts qui ont tous le même nombre d’entiers premiers avec eux entre un et eux-mêmes ?** On choisit des nombres premiers dont le prédécesseur n’a que de petits facteurs premiers. Les produits de ces premiers sont nombreux, tandis que leurs images possibles sont peu nombreuses. Au moins une image possède donc beaucoup d’antécédents.

**Combien d’antécédents peut avoir un entier par l’indicatrice d’Euler ?** Pour chaque ε positif, une infinité d’entiers n ont strictement plus de n à la puissance 1−ε antécédents par φ.

**Pourquoi une grande fibre arithmétique ne fixe-t-elle pas la masse d’un profil cubique ?** La masse du profil se calcule parmi toutes les fonctions distinctes au budget choisi. Il faudrait associer les antécédents de φ à ces fonctions et contrôler le dénominateur de leur fréquence.

## En mots simples

Pour chaque entier, on compte les nombres qui lui sont premiers entre un et lui-même. Comment faire pour que beaucoup d’entiers donnent le même compte ? On forme des produits de premiers distincts en exigeant que leurs voisins inférieurs aient seulement de petits facteurs. Cette restriction laisse beaucoup de produits, mais peu de comptes possibles. Au moins un compte doit donc revenir souvent.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — théorie des nombres
- **Transformation** — Comparer le nombre de produits construits au nombre de valeurs disponibles pour leur image.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Former des produits de premiers dont les prédécesseurs sont friables. — ancrage : « En multipliant des premiers distincts ainsi choisis, on forme de nombreux produits différents $m$, tandis que leurs images $\varphi(m)=\prod_{p\mid m}(p-1)$ se répartissent entre peu de valeurs possibles. »
- **Hypothèse qui rend l’outil applicable** — Il existe assez de premiers dans l’intervalle prescrit dont le prédécesseur a seulement de petits facteurs premiers. — ancrage : « Pour chaque $0<\delta<1/4$ fixé, lorsque $x\to\infty$, au moins $x^{1-o(1)}$ premiers $p$ de l’intervalle $2x<p\le5x$ ont tous les facteurs premiers de $p-1$ inférieurs ou égaux à $x^\delta$. »
- **Forme d’obstacle levé** — Forcer une grande fibre malgré la contrainte sur les facteurs premiers. — ancrage : « Une de ces valeurs a donc de nombreux antécédents. »
- **Ce que l’outil ne donne pas** — Le troisième manuscrit donne une infinité de témoins pour la parité.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce qu’établissent les trois manuscrits

**M1. Combien d’entiers ont la même indicatrice d’Euler ?** L’indicatrice $\varphi(m)$ compte les entiers de 1 à $m$ premiers avec $m$. Pour tout $\varepsilon>0$, il existe une infinité d’entiers positifs $n$ ayant strictement plus de $n^{1-\varepsilon}$ antécédents par $\varphi$. Le point de départ est un comptage de premiers. Pour chaque $0<\delta<1/4$ fixé, lorsque $x\to\infty$, au moins $x^{1-o(1)}$ premiers $p$ de l’intervalle $2x<p\le5x$ ont tous les facteurs premiers de $p-1$ inférieurs ou égaux à $x^\delta$. Le terme $o(1)$ dépend éventuellement de $\delta$. La borne s’étend par monotonie à chaque $\delta>0$ fixé. En multipliant des premiers distincts ainsi choisis, on forme de nombreux produits différents $m$, tandis que leurs images $\varphi(m)=\prod_{p\mid m}(p-1)$ se répartissent entre peu de valeurs possibles. Une de ces valeurs a donc de nombreux antécédents. [M1, p. 1, théorèmes 1.1 et 1.2, et p. 66, preuve du théorème 1.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/paper.pdf)

**M2. Quelle part de $p-1$ ses plus gros facteurs occupent-ils ?** On tire uniformément un premier $3\le p\le x$. On range les facteurs premiers $q_j$ de $p-1$ par ordre décroissant, avec répétition, et on complète la liste par des 1. Les parts $V_j=\log(q_j)/\log(p-1)$ ont pour somme 1. Pour chaque entier $k\ge1$ fixé et toute fonction continue bornée $F$ sur $[0,1]^k$, la moyenne de $F(V_1,\ldots,V_k)$ converge, quand $x\to\infty$, vers son espérance pour les $k$ plus grandes parts de la loi de Poisson–Dirichlet de paramètre 1. On obtient cette loi en coupant successivement une fraction uniforme indépendante de la longueur restante d’un segment unité, puis en triant les morceaux. M2 réutilise les estimations de graphes de M1 et ajoute une estimation de déterminants pour obtenir des fréquences limites. Le nombre absolu fourni par M1 laissait encore possible une proportion tendant vers zéro. [M2, p. 2–3, définition (1.1) et théorème 1.1, p. 4, dépendance à M1, et p. 63, retour à la moyenne uniforme] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/paper.pdf)

**M3. Le nombre de facteurs peut-il être pair ?** Pour une infinité de premiers $p$, aucun carré de premier ne divise $p-1$ et le nombre de facteurs premiers de $p-1$ est pair. Sur ces témoins, compter les facteurs distincts ou avec multiplicité donne le même résultat. Le manuscrit adapte les estimations de M1 à un poids qui sélectionne les entiers impairs $u$ ayant un nombre impair de facteurs. Il détecte des premiers $p=2u+1$ et élimine les cas où $2u$ a un facteur carré. Le facteur 2 supplémentaire rend le total pair. L’énoncé établit l’infinitude, sans chiffrer la proportion limite des deux parités. [M3, p. 1, théorème 1.1, et p. 44–45, fin de la preuve] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prime-Predecessors-with-an-Even-Number-of-Prime-Factors-September-17-2026/paper.pdf)

## Le comptage qu’il faudrait transporter

**Faits du laboratoire.** À 52 entrées et 104 portes au plus, CYC-0017 trouve plus de $2^{293}$ fonctions distinctes pour chaque mot complet de 50 coefficients cubiques. Sa question sur les collisions demande la somme des carrés des **proportions** des profils observés. CYC-0022 demande, au même repère, si la fréquence du seul coefficient de $x_1x_2x_3$ appartient à $[19/40,21/40]$. Chaque fonction admissible reçoit le même poids, quel que soit le nombre de circuits qui la calculent. [Rapport CYC-0017](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md) · [Rapport CYC-0022](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md)

**Inférence de transfert.** L’objet commun est la taille d’une fibre, c’est-à-dire le nombre d’entrées donnant la même observation. Pour exploiter M1 ou M2, il faudrait relier les fibres arithmétiques aux profils cubiques et contrôler leur masse après normalisation par le nombre total de fonctions au budget de portes prescrit. M3 fournirait tout au plus un modèle de question d’existence, alors que CYC-0022 vise un écart numérique à $1/2$. Aucun des trois manuscrits ne construit cette correspondance. Le paramètre arithmétique $x$ borne la *valeur* de premiers, représentables en $O(\log x)$ bits. Les estimations en $x$ ne déterminent aucun coût de décision sur une formule booléenne.

**Contrôle fini.** Un crible jusqu’à $x=100\,000$ suivi d’une factorisation par divisions successives donne 9 591 premiers entre 3 et $x$. Parmi eux, 4 679 satisfont $P^+(p-1)^2\le x$, où $P^+$ désigne le plus grand facteur premier, et 1 813 vérifient les deux conditions de M3. Pour le premier test, la fréquence observée est $4\,679/9\,591\simeq0{,}488$. M2 donne à la limite la valeur de Dickman $\rho(2)=1-\log 2\simeq0{,}307$ [M2, p. 3, équation (1.3)]. Le calcul distingue une mesure à une borne finie d’un énoncé de convergence sans vitesse prescrite.

**Portée de la lecture.** Les trois textes paginés (68, 74 et 45 pages) ont servi à localiser les énoncés, les dépendances et les fins de preuve cités. Les formules des théorèmes principaux ont été relues sur les pages PDF rendues à 200 dpi (M1 et M3, p. 1, M2, p. 3). La contre-lecture a porté sur les bornes d’intervalle, la multiplicité, le rang fixé et le dénominateur de la moyenne. Les preuves analytiques intermédiaires n’ont pas été reproduites. Aucun de ces trois titres ne figure dans l’index de formalisation fourni. Cette lecture ciblée par un seul lecteur ne constitue pas un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui appellent les travaux. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/paper.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/paper.pdf) · [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prime-Predecessors-with-an-Even-Number-of-Prime-Factors-September-17-2026/paper.pdf)

La [liste complète des 20 travaux](../../../laboratoire/02_LITERATURE/openai-math-011-travaux-anterieurs.md) donne le passage d’emploi dans chaque manuscrit. Les entrées ci-dessous portent sur les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Carl Pomerance, *Popular values of Euler's function* | 1980 | Convertit l’abondance de prédécesseurs friables en grandes fibres de l’indicatrice. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/build/sections/07-totient-conclusion.tex#L6) | à verser |
| Kevin Ford et Heini Halberstam, *The Brun–Hooley sieve* | 2000 | Donne les inégalités de blocs majorants et leur correction dans le crible pondéré. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/build/sections/01-preliminaries.tex#L279) | à verser |
| Bradley Efron et Charles Stein, *The jackknife estimate of variance* | 1981 | Décompose orthogonalement les fonctions sur l’espace produit pour isoler les composantes retenues. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/build/sections/03-ideal-kernels.tex#L472) | à verser |
| OpenAI, *Weighted dilation graphs, smooth shifted primes and totient fibers* | 2026 | Fournit les estimations de graphes de dilatation et de leurs noyaux, reprises dans la détection des premiers. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/build/sections/02-preliminaries.tex#L28) Fournit les estimations bilinéaires et le transfert sur les graphes, adaptés au poids de parité. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prime-Predecessors-with-an-Even-Number-of-Prime-Factors-September-17-2026/build/sections/03-shifted.tex#L454) | [[3 - Veille OpenAI Math/openai-math-011\|Famille 011]] |
| Peter Donnelly et Geoffrey Grimmett, *On the asymptotic distribution of large prime factors* | 1993 | Identifie la loi limite des grandes parts par l’échantillonnage biaisé par la taille et les mesures factorielles. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/build/sections/08-poisson-dirichlet.tex#L9) | à verser |
| Richard Arratia, Fred Kochman et Victor S. Miller, *Extensions of Billingsley's theorem via multi-intensities* | 2014 | Identifie la loi limite des grandes parts par l’échantillonnage biaisé par la taille et les mesures factorielles. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/build/sections/08-poisson-dirichlet.tex#L11) | à verser |
| Trevor D. Wooley, *Vinogradov's mean value theorem via efficient congruencing* | 2012 | Donne le procédé itératif de sommes moyennes utilisé pour les phases logarithmiques. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/build/sections/09-long-prime-appendix.tex#L102) Fournit la méthode de valeur moyenne employée pour un long polynôme de premiers. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prime-Predecessors-with-an-Even-Number-of-Prime-Factors-September-17-2026/build/sections/02-long-prime.tex#L43) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-011/README.md`](../../../fiches/openai-math-011/README.md)
