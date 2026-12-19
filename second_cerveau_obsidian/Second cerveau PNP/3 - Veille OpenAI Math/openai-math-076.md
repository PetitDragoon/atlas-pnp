---
aliases:
  - "Famille 076 · Des signes pour aplatir un polynôme sur tout le cercle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-076/README.md"
---

# Famille 076 · Des signes pour aplatir un polynôme sur tout le cercle

Statut — Résultats d’existence dans trois prépublications. Appui de vérification sur le biais cubique de CYC-0022, éprouvé sur le banc de CYC-0017.  
Relevé — 2026-11-28  
Mots-clés — polynômes de Littlewood, ultraplanéité, facteur de mérite binaire, autocorrélation apériodique, biais cubique  
Concepts — asymptotique, borne, uniforme, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 22)

## Questions et réponses

**Peut-on choisir des signes à chaque longueur assez grande pour empêcher à la fois les creux et les pics du module sur tout le cercle ?** M3 borne d’abord le maximum et M2 relève les creux. M1 maintient l’amplitude près de la racine carrée de la longueur jusque sur les extrémités des arcs en modifiant la courbure des phases.

**Comment l’autocorrélation à demi-longueur mesure-t-elle un biais cubique sur les tables explicites ?** On ordonne les signes de parité des faces à deux bits par la valeur d’une troisième coordonnée. Les signes de deux faces voisines se retrouvent à N/2 positions l’un de l’autre, et leur produit donne la parité cubique.

**L’existence de polynômes de signes ultraplats implique-t-elle une fréquence dans la boule de circuits ?** Les polynômes étudiés résultent d’un choix de signes. Pour C-208, il faudrait établir le biais parmi toutes les fonctions distinctes satisfaisant le budget de portes.

## En mots simples

On additionne des contributions qui tournent à des vitesses différentes et dont on choisit les signes. Connaître leur moyenne ne dit pas où la somme aura un pic ou un creux. Une onde supplémentaire relève d’abord les creux sans trop augmenter les pics. Un ajustement près des extrémités des arcs permet ensuite de tenir les deux bornes partout. On recommence le choix des signes à chaque longueur.

## Ce qui a débloqué

- **Familles** — construction, approximation
- **Sphère de départ** — analyse
- **Transformation** — M3 contrôle le maximum, M2 relève les minima et M1 ajuste les phases aux extrémités pour resserrer les deux bornes à la fois.
- **Sphère d’accueil** — analyse
- **Outil** — Augmenter la courbure des phases aux extrémités des arcs pour maintenir l’amplitude. — ancrage : « M1 augmente la courbure des phases près des extrémités des arcs pour y réduire les contributions de Fourier en maintenant l’amplitude. »
- **Hypothèse qui rend l’outil applicable** — Autoriser un choix indépendant des signes à chaque longueur. — ancrage : « Les signes se choisissent à nouveau à chaque longueur. »
- **Forme d’obstacle levé** — Empêcher qu’un bon contrôle du maximum laisse subsister des creux sur les arcs. — ancrage : « Sur les arcs où l’amplitude de sa première construction devient faible, M2 ajoute une onde de phase ajustée. »
- **Ce que l’outil ne donne pas** — L’existence d’un mot de signes choisi à chaque longueur ne contrôle pas les tables imposées par un circuit.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que les manuscrits établissent

On choisit une suite de $N$ signes $A=(a_0,\ldots,a_{N-1})$ et on forme $P_A(z)=\sum_{j=0}^{N-1}a_j z^j$. Lorsque $z$ parcourt le cercle unité, les termes tournent à des vitesses différentes. La moyenne de $|P_A|^2$ vaut toujours $N$. Peut-on choisir les signes pour que le module reste proche de $\sqrt N$ **à chaque point** du cercle ? Les trois articles resserrent successivement les bornes.

**M3 · Réduire le maximum.** Pour tout $\eta>0$ et tout entier $N$ assez grand en fonction de $\eta$, on peut choisir $N$ signes tels que $\max_{|z|=1}|P_A(z)|\le(1+\eta)\sqrt N$. Parseval impose déjà $\max|P_A|\ge\sqrt N$. M3 atteint donc asymptotiquement le meilleur maximum à toutes les longueurs. Il laisse ouverte la valeur minimale du module et ne donne ni taux utile de convergence ni algorithme efficace de choix des signes. [M3, p. 2, théorème 1.1] [PDF M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf)

**M2 · Relever les creux.** Pour tout $\eta>0$, à chaque longueur entière assez grande, **le même polynôme** satisfait $\sqrt N/16\le|P_A(z)|\le(1+\eta)\sqrt N$ partout sur le cercle. Sur les arcs où l’amplitude de sa première construction devient faible, M2 ajoute une onde de phase ajustée. Le contrôle de ses coefficients permet ensuite l’arrondi aux signes tout en conservant une borne inférieure indépendante de $\eta$. [M2, p. 2, théorème 1.1 et § 1.1, p. 27, preuve finale] [PDF M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nearly-minimal-maxima-and-positive-minima-of-Littlewood-polynomials-October-5-2026/littlewood-lower-envelope.pdf)

**M1 · Atteindre l’ultraplanéité.** Pour tout $0<\varepsilon<1$, il existe $N_0$ tel que, pour **chaque** entier $N\ge N_0$, des signes donnent $(1-\varepsilon)\sqrt N\le|P_A(z)|\le(1+\varepsilon)\sqrt N$ pour **tout** $|z|=1$, y compris $z=\pm1$. M1 augmente la courbure des phases près des extrémités des arcs pour y réduire les contributions de Fourier en maintenant l’amplitude. Les signes se choisissent à nouveau à chaque longueur. Exiger tous les préfixes d’une même suite infinie changerait l’énoncé. [M1, p. 1, théorème 1, p. 2, § 1.2, p. 15, fin de preuve] [PDF M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ultraflat-real-Littlewood-polynomials-October-5-2026/ultraflat-real-littlewood-polynomials.pdf)

**Pourquoi le meilleur facteur de mérite diverge.** Décaler le mot de $u$ places et comparer les signes qui se recouvrent donne $C_u(A)=\sum_{j=0}^{N-1-u}a_j a_{j+u}$, sans retour au début. Le facteur de mérite $\mathcal F(A)=N^2/(2\sum_{u=1}^{N-1}C_u(A)^2)$ récompense de petites autocorrélations. Pour $N\ge2$, le dernier décalage donne toujours $C_{N-1}=\pm1$. Le développement de $|P_A|^2$ et Parseval donnent $\|P_A\|_4^4=N^2+2\sum_{u=1}^{N-1}C_u^2$, avec la mesure uniforme de masse un sur le cercle. Si le maximum est au plus $(1+\eta)\sqrt N$, alors $\|P_A\|_4^4\le\|P_A\|_\infty^2\|P_A\|_2^2\le(1+\eta)^2N^2$. Ainsi $1/\mathcal F(A)\le(1+\eta)^2-1$. M3 en déduit que $\max_A\mathcal F(A)\to+\infty$ lorsque $N$ parcourt les entiers, réfutant la bornitude conjecturée par Turyn. Ce corollaire suit déjà de la seule borne supérieure. [M3, p. 21, équation (44), p. 22, corollaire 8.1]

## Quelle étape du laboratoire peut s’en servir ?

**Fait du laboratoire.** CYC-0022 considère chaque fonction distincte $f$ réalisable à $n$ entrées avec au plus $m$ portes binaires, avec le même poids. Pour tester le coefficient de $x_1x_2x_3$, les agents prennent la parité des quatre sorties obtenues en faisant varier les deux premières entrées. Ils codent cette parité par le signe $h_f(y)=(-1)^{\bigoplus_{a,b\in\{0,1\}}f(a,b,y)}$, où $y$ représente les $n-2$ entrées restantes. Le biais cubique est la moyenne du produit $h_f(y)h_f(y\oplus e_i)$ sur les fonctions, les origines et les directions $i$ du cube. Cela utilise l’invariance de la population par translations et permutations des entrées, pour $n\ge4$ et $m\ge1$. [Dérivation de l’équipe B](../../../laboratoire/03_EXPLORATION/TEAM_B/CYC-0022.md) · [Bilan de CYC-0022](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md)

**Transfert exact.** Pour une direction $i$, écrire les $N=2^{n-2}$ signes de $h_f$ dans un mot $A_{f,i}$, en plaçant d’abord les sommets avec $y_i=0$, puis ceux avec $y_i=1$, dans le même ordre des autres bits. Le voisin d’un sommet de la première moitié se trouve exactement $N/2$ places plus loin. La moyenne sur les arêtes de cette direction vaut donc

$$
\frac1N\sum_y h_f(y)h_f(y\oplus e_i)
=\frac{2}{N}C_{N/2}(A_{f,i}).
$$

Chaque arête figure deux fois à gauche et une fois dans $C_{N/2}$. Cette identité offre une autre lecture du biais lorsque les tables sont disponibles. La formule de M3 donne aussi la borne individuelle $|2C_{N/2}/N|\le\sqrt{2/\mathcal F(A_{f,i})}$. Pour en tirer une estimation du biais de la boule entière, il faudrait contrôler le facteur de mérite des **tables imposées par les circuits**, avec leurs multiplicités, ou établir la compensation de leurs contributions signées. L’existence d’un mot librement choisi à chaque longueur n’établit aucune de ces deux propriétés.

**Contrôle calculé.** À $n=m=4$, j’ai repris l’énumérateur local des 13 624 fonctions. Pour la direction $x_3$, j’ai rangé les quatre signes dans l’ordre des indices $0,2,1,3$ de la table de $h_f$. Le décalage de deux donne $C_2=-2,0,+2$ pour respectivement 2 544, 5 440 et 5 640 fonctions. Le biais déduit vaut $(5640-2544)/13624=387/1703$. En lisant directement la parité des huit sorties à $x_4=0$, j’obtiens 8 360 coefficients cubiques nuls et 5 264 égaux à un, soit exactement le même biais. Cette taille de calibration est hors du calendrier asymptotique de C-208. [Énumérateur](../../../laboratoire/07_EXPERIMENTS/poids_cubique_boule.py) · [Résultats archivés de CYC-0017](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md)

**Verdict.** L’autocorrélation de M3 permet de vérifier exactement une étape du calcul de CYC-0022 sur les tables explicites. L’ultraplanéité des mots construits ne fournit pas la fréquence demandée sur les circuits de taille bornée. C-208 et P contre NP restent ouverts.

**Portée de la lecture.** Révision consultée 3344da59991ed94f9ba711217b29c1d760badfa6. Lecture ciblée des textes paginés, notamment M1 p. 1–5, 9, 14–15, M2 p. 1–3, 17–18, 23–24, 27 et M3 p. 1–4, 21–22. Relecture sur les pages PDF rendues à 200 dpi des trois théorèmes principaux et, dans M3, de l’équation (44) et du corollaire 8.1. La contre-lecture a porté sur le facteur deux, le décalage sans rebouclage, le choix séparé à chaque longueur et la distinction entre maximum sur les mots et moyenne sur les fonctions. L’index Lean fourni répertorie pour M3 la déclaration OAI.AsymptoticallyMinimalLittlewood.main dans OAI/Analysis/Littlewood/Main.lean. Il ne répertorie pas séparément M1 ou M2. Aucun journal de compilation tiers contrôlé ni compilation locale effectuée. Ces vérifications d’un seul lecteur ne constituent pas un audit indépendant des preuves analytiques.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques de [M1, p. 15–16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ultraflat-real-Littlewood-polynomials-October-5-2026/ultraflat-real-littlewood-polynomials.pdf#page=15), [M2, p. 28–28](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nearly-minimal-maxima-and-positive-minima-of-Littlewood-polynomials-October-5-2026/littlewood-lower-envelope.pdf#page=28), [M3, p. 25–26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf#page=25) et les passages qui les emploient. Les pages indiquées dans le tableau sont celles des PDF.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Shachar Lovett et Raghu Meka, *Constructive discrepancy minimization by walking on the edges* | 2015 | Contrôle l’erreur d’arrondi des coefficients réels par coloration partielle. [M1, p. 4, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ultraflat-real-Littlewood-polynomials-October-5-2026/ultraflat-real-littlewood-polynomials.pdf#page=4) Donne la coloration de vecteurs réels qui contrôle la discrépance de l’arrondi. [M3, p. 18, réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf#page=18) | à verser |
| OpenAI, *Nearly minimal maxima and positive minima of Littlewood polynomials* | 2026 | Place les intervalles signés des différents modes sans recouvrement. [M1, p. 10, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ultraflat-real-Littlewood-polynomials-October-5-2026/ultraflat-real-littlewood-polynomials.pdf#page=10) | [[3 - Veille OpenAI Math/openai-math-076\|Famille 076]] |
| Nicholas Pippenger et Joel Spencer, *Asymptotic behavior of the chromatic index for hypergraphs* | 1989 | Donne la coloration des hyperarêtes employée pour l’empilement des intervalles. [M1, p. 3, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ultraflat-real-Littlewood-polynomials-October-5-2026/ultraflat-real-littlewood-polynomials.pdf#page=3) Colore les arêtes de l’hypergraphe pour réaliser l’empilement presque parfait. [M3, p. 6, réf. 21](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf#page=6) | à verser |
| Joel Spencer, *Six standard deviations suffice* | 1985 | Fournit la méthode de coloration partielle pour arrondir en signes. [M1, p. 4, réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ultraflat-real-Littlewood-polynomials-October-5-2026/ultraflat-real-littlewood-polynomials.pdf#page=4) Fournit l’annulation de taille racine carrée nécessaire à l’arrondi. [M3, p. 18, réf. 23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf#page=18) | à verser |
| Noga Alon et Raphael Yuster, *On a hypergraph matching problem* | 2005 | Donne la formulation quantitative du théorème de coloration pour placer les intervalles. [M2, p. 9, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nearly-minimal-maxima-and-positive-minima-of-Littlewood-polynomials-October-5-2026/littlewood-lower-envelope.pdf#page=9) | à verser |
| OpenAI, *Asymptotically minimal maxima of real Littlewood polynomials* | 2026 | Arrondit les coefficients presque égaux à des signes en bornant l’erreur uniforme. [M2, p. 23, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nearly-minimal-maxima-and-positive-minima-of-Littlewood-polynomials-October-5-2026/littlewood-lower-envelope.pdf#page=23) | [[3 - Veille OpenAI Math/openai-math-076\|Famille 076]] |
| Paul Balister, Béla Bollobás, Robert Morris, Julian Sahasrabudhe, Marius Tiba, *Flat Littlewood polynomials exist* | 2020 | Fournit un précédent d’arrondi de coefficients de Fourier par coloration partielle. [M3, p. 18, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf#page=18) | à verser |
| József Beck, *Roth’s estimate of the discrepancy of integer sequences is nearly sharp* | 1981 | Fournit l’argument de coloration partielle adapté à l’arrondi. [M3, p. 4, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf#page=4) | à verser |
| Enrico Bombieri et Jean Bourgain, *On Kahane’s ultraflat polynomials* | 2009 | Évalue les phases quadratiques lissées par sommation de Poisson. [M3, p. 15, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf#page=15) | à verser |
| Tomasz Downarowicz et Yves Lacroix, *Merit factors and Morse sequences* | 1998 | Convertit des mots de facteur de mérite arbitrairement grand en un système dynamique à corrélations de carré sommable. [M3, p. 22, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf#page=22) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-076/README.md`](../../../fiches/openai-math-076/README.md)
