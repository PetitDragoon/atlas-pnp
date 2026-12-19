---
aliases:
  - "Famille 237 · Pourquoi le diamètre d’une marche de longueur n croît comme n puissance trois quarts"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-237/README.md"
---

# Famille 237 · Pourquoi le diamètre d’une marche de longueur n croît comme n puissance trois quarts

Statut — Appui local au comptage des recouvrements du cycle 32 et au raccord des frontières du cycle 37  
Relevé — 2026-11-28  
Mots-clés — réseau hexagonal, marche auto-évitante, diamètre, polygones marqués, second moment, multiplicité, matrices de transfert  
Concepts — asymptotique, borne, comptage, transfert, uniforme
Repasse — 2026-12-02, GPT (repasse complète, lot 38)

## Questions et réponses

**Quelle distance sépare les deux points les plus éloignés d’un long chemin qui ne repasse jamais par un sommet du réseau hexagonal ?** À longueur fixée, le diamètre d’un chemin choisi uniformément a pour exposant trois quarts. La preuve combine la masse des traversées de bande et un comptage des paires de visites sur un même polygone. La distance entre les deux extrémités est une autre quantité. [M4, théorème 1.1 et §§ 2.2–2.3]

**À longueur fixée n, comment se compare le diamètre d’une marche hexagonale à n ?** Pour la marche auto-évitante uniforme de longueur suffisamment grande, le diamètre a pour exposant 3/4, tandis que la masse locale et le nombre de boîtes d’un recouvrement font intervenir l’exposant 4/3.

**Que vérifie la trace de la matrice de transfert des six lampes de CYC-0037 ?** Elle referme le cercle en raccordant les deux bits de frontière. Un prolongement de 111 et trois pour chacun des six triplets mixtes redonnent les 19 mots de l’énumération.

## En mots simples

Un chemin peut se replier au point de finir tout près de son départ. Pour mesurer la place qu’il occupe, on regarde ses deux sommets les plus éloignés. On peut aussi compter les sommets visités autour de chaque point du trajet. À longueur fixée, ces comptes et le nombre de boules nécessaires pour couvrir le chemin sont encadrés ensemble avec grande probabilité.

## Ce qui a débloqué

- **Familles** — combinatoire, probabilités
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Pour contrôler l’espace occupé à longueur fixée, passer aux masses de visites et aux recouvrements à plusieurs échelles.
- **Sphère d’accueil** — probabilités
- **Outil** — Combiner les masses de traversée avec la borne sur les polygones à deux visites marquées — ancrage : « La preuve combine la masse des traversées de bande et un comptage des paires de visites sur un même polygone. »
- **Hypothèse qui rend l’outil applicable** — Dans le résultat de diamètre de M4, choisir uniformément une marche de longueur fixée sur le réseau hexagonal — ancrage : « Pour la marche auto-évitante uniforme de longueur suffisamment grande, le diamètre a pour exposant 3/4, tandis que la masse locale et le nombre de boîtes d’un recouvrement font intervenir l’exposant 4/3. »
- **Forme d’obstacle levé** — Passer de la longueur fixée à une mesure de l’étendue spatiale de tout le parcours — ancrage : « Pour la marche auto-évitante uniforme de longueur suffisamment grande, le diamètre a pour exposant 3/4, tandis que la masse locale et le nombre de boîtes d’un recouvrement font intervenir l’exposant 4/3. »
- **Ce que l’outil ne donne pas** — La garantie pour la distance entre les extrémités dans M10 ne couvre qu’un ensemble de longueurs de densité un.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 à M13 et les passages de preuve qui y renvoient, dans la révision du dépôt citée ci-dessous.

Le tableau retient les appuis décisifs. La [liste complète des 73 travaux](../../../laboratoire/02_LITERATURE/openai-math-237-marches-hexagonales-travaux-anterieurs.md) précise l’emprunt et le manuscrit qui l’utilise.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| H. Duminil-Copin et S. Smirnov, *The connective constant of the honeycomb lattice equals √(2 + √2)* | 2012 | Normalisation critique et identité de flux au bord du réseau hexagonal. (M4, réf. 3) | à verser |
| H. Kesten, *On the number of self-avoiding walks* | 1963 | Décomposition d’un pont en incréments irréductibles. (M4, réf. 6) | à verser |
| OpenAI, *Critical strip-crossing mass on the honeycomb lattice* | 2026 | Identité de flux de bord et masses de traversée en bande. (M4, réf. 13) | [[3 - Veille OpenAI Math/openai-math-237\|Famille 237, M11]] |
| OpenAI, *Cylinder loop weights and planar nesting* | 2026 | Estimation de source et transport des poids du cylindre, adaptés aux coordonnées magnétiques. (M7, réf. 10) | [[3 - Veille OpenAI Math/openai-math-237\|Famille 237, M3]] |
| OpenAI, *Marked polygon correlations and one-arc bounds* | 2026 | Majoration de la masse des polygones pondérée par le carré de leur longueur. (M4, réf. 12) | [[3 - Veille OpenAI Math/openai-math-237\|Famille 237, M7]] |
| OpenAI, *Radial transfer estimates and polygon length laws for honeycomb walks* | 2026 | Bornes de masse, de diamètre et de position terminale des ponts dans le changement de loi. (M10, réf. 16) | [[3 - Veille OpenAI Math/openai-math-237\|Famille 237, M1]] |
| OpenAI, *Mass and covering exponents for fixed-length honeycomb walks* | 2026 | Estimations géométriques de M4 employées dans les lois à extrémité prescrite. (M10, réf. 19) | [[3 - Veille OpenAI Math/openai-math-237\|Famille 237, M4]] |

## Ce que mesure l’exposant trois quarts

Une marche part d’un sommet du réseau hexagonal, suit ses arêtes et ne visite jamais deux fois le même sommet. Si on choisit uniformément l’une des marches de $n$ pas, quelle distance sépare les deux sommets les plus éloignés de son parcours ? M4 donne un intervalle pour ce diamètre. Pour toute marge $\delta>0$ et toute puissance $k>0$, il s’étend de $n^{3/4-\delta}$ à $n^{3/4+\delta}$ avec probabilité au moins $1-C_{\delta,k}n^{-k}$, pour chaque entier $n$ assez grand. Le point d’arrivée peut être beaucoup plus proche du départ que ces deux sommets ne le sont entre eux. M10 traite cette autre distance avec un quantificateur différent sur les longueurs.

Les douze autres manuscrits éclairent le rôle de la loi choisie. Une **corde** relie deux points du bord, appelés ports. Un **pont** traverse une bande, une **arche** revient sur le même bord. Dans la loi critique, un chemin de longueur $L$ reçoit le poids $x^L$, avec $x=(2+\sqrt2)^{-1/2}$. La masse est la somme des poids et la moyenne s’obtient en divisant la somme pondérée par cette masse. Pour les trajets de port à port, $L$ compte les sommets visités. Dans M4, $n$ compte les arêtes et il y a $n+1$ sommets. Les paramètres d’échelle ci-dessous sont des longueurs de marche, des distances ou des nombres de rangées. L’exposant décrit leur relation géométrique.

## Énoncés des treize manuscrits

Les repères indiquent les pages PDF de la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. La notation $f\asymp g$ encadre le rapport entre deux constantes positives. L’écriture $f(R)=R^{a+o(1)}$ donne la limite du rapport des logarithmes et autorise, entre autres, un facteur logarithmique.

| Manuscrit et rôle | Résultat rapporté et champ d’application |
|---|---|
| M1 · Du diamètre à la longueur des polygones | Pour les polygones simples non orientés comptés modulo translations, la masse de diamètre $D\ge r$ vaut $r^{-2+o(1)}$ et celle pondérée par $L$ vaut $r^{-2/3+o(1)}$. Sur la restriction opposée $D\le r$, la somme pondérée par $L^2$ est **majorée** par $r^{2/3+o(1)}$. Sous chacun des deux premiers poids, conditionner sur $L\ge n$ donne $D=n^{3/4+o(1)}$ en probabilité. [M1, p. 2, théorème 1.1 et corollaire 1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Radial-transfer-estimates-and-polygon-length-laws-for-honeycomb-walks-September-26-2026/main.pdf) |
| M2 · Fixer les deux extrémités | Les hexagones convexes ont des côtés dans les directions du réseau et convergent, après division par $R$, vers un hexagone régulier. Les deux ports prescrits convergent à cette échelle vers des points distincts dans les intérieurs relatifs de côtés. Pour tout $\varepsilon>0$, la longueur critique se trouve entre $R^{4/3-\varepsilon}$ et $R^{4/3+\varepsilon}$ avec probabilité tendant vers un. La masse de normalisation est au moins $cR^{-5/4}$ dans les géométries non dégénérées précisées. [M2, p. 2–3, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-honeycomb-chords-with-prescribed-boundary-endpoints-September-26-2026/main.pdf) |
| M3 · Compter les emboîtements | Sur le cylindre équilibré de période paire $N$, chaque polygone séparant les deux marques apporte un facteur supplémentaire $\chi$ à sa famille disjointe. Pour tout $\chi>0$ fixé, la partition croît comme $N^{\tau(\chi)+o(1)}$. À $\chi=2$, l’exposant est $1/6$. La comparaison avec deux petits emboîtements plans donne l’exposant $1/12$ pour un seul. [M3, p. 3, théorème 1.1 et comparaison avec le plan](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cylinder-loop-weights-and-planar-nesting-September-26-2026/main.pdf) |
| M4 · Longueur fixée, extrémité libre | Sur le même événement que le contrôle de diamètre ci-dessus, pour chaque sommet visité $z$ et chaque rayon réel $1\le s\le n$, le nombre de sommets de la marche dans la boule autour de $z$ est compris entre $n^{-\delta}\min(n,s^{4/3})$ et $n^{\delta}\min(n,s^{4/3})$. Le nombre minimal de boules de rayon $s$ couvrant le parcours est compris entre $n^{-\delta}(1+ns^{-4/3})$ et $n^\delta(1+ns^{-4/3})$. Ces conclusions sont simultanées. [M4, p. 1, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Mass-and-covering-exponents-for-fixed-length-honeycomb-walks-September-26-2026/main.pdf) |
| M5 · De la propagation signée aux visites | Dans l’hexagone régulier de côté entier $R$, on somme sur les deux ports ordonnés de cordes qui s’arrêtent à leur première sortie et ont un diamètre au moins $R/10$. La masse vaut $R^{3/4+o(1)}$, la longueur moyenne $R^{4/3+o(1)}$ et la probabilité de visiter un sommet situé à distance au plus $R/10$ du centre vaut $R^{-2/3+o(1)}$, uniformément sur ces sommets. [M5, p. 5, théorème 1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Signed-cylinder-propagation-and-marked-polygons-on-the-honeycomb-lattice-September-26-2026/main.pdf) |
| M6 · Une fenêtre de longueurs avant conditionnement | Pour tout réel $h$ assez grand, la masse des ponts stricts d’un port fixé à un port terminal libre est au moins $ch^{3/4}(\log h)^{-C}$ lorsqu’on somme sur les hauteurs entières $1\le H\le 2h(\log h)^{1/64}$ et les longueurs de $h^{4/3}(\log h)^{-1/8}$ à $2h^{4/3}(\log h)^{1/2}$. La minoration porte sur cette somme et permet de préparer une analyse de renouvellement. [M6, p. 1–2, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cylinder-amplitudes-and-logarithmic-bridge-length-windows-on-the-honeycomb-lattice-September-26-2026/main.pdf) |
| M7 · Deux visites dans le même polygone | Pour tout $\eta>0$ il existe $C_\eta$ tel que, pour tout $H\ge1$, la somme des $L^2x^L$ sur les classes de polygones simples non orientés de diamètre au plus $H$ est au plus $C_\eta H^{2/3+\eta}$. Deux marques servent à compter les paires ordonnées de visites. La démonstration somme les estimations par échelles de séparation. [M7, p. 2, théorème 1.1, et p. 51–52, preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Marked-polygon-correlations-and-one-arc-bounds-September-26-2026/main.pdf) |
| M8 · Confinement dans un couloir proportionnel | Pour toute constante fixée $C$ assez grande, les ponts qui restent à distance transversale au plus $CR$ dans une bande de largeur $R$ gardent une masse $\asymp R^{-1/4}$. Leur premier moment **non normalisé** est $R^{13/12+o(1)}$. Le quotient donne une longueur moyenne $R^{4/3+o(1)}$, comme sans restriction latérale. [M8, p. 3, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Disk-transfer-representations-and-confined-bridge-mass-September-26-2026/main.pdf) |
| M9 · Représentation polynomiale et masse des ponts | Pour une hauteur entière $h\to\infty$, la masse des ponts vaut $h^{-1/4+o(1)}$ et leur premier moment non normalisé $h^{13/12+o(1)}$. Les exposants restent les mêmes dans le couloir de demi-largeur $h(\log h)^2$. M8 renforce le contrôle de la largeur et celui de la masse. [M9, p. 2–3, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-vacuum-representations-and-bridge-mass-for-honeycomb-walks-September-26-2026/main.pdf) |
| M10 · Changer de loi et retrouver l’extrémité | Pour les marches uniformes du plan issues d’un sommet fixé, il existe un **même ensemble de longueurs de densité naturelle un** sur lequel la distance de l’extrémité au départ et le rayon maximal valent $n^{3/4+o(1)}$ en probabilité. Pour tout $p>0$ fixé, leurs moments d’ordre $p$ ont l’exposant $3p/4$ sur cet ensemble. Le manuscrit découpe aussi les ponts en ponts irréductibles par leurs rangées franchies une seule fois. [M10, p. 6, proposition 2.2, et p. 52, théorème 8.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Renewal-and-changes-of-law-for-critical-honeycomb-walks-September-26-2026/main.pdf) |
| M11 · Bilan de la masse dans une bande | Pour toute hauteur entière $N\ge1$, les masses des arches $A_N$ et des ponts $B_N$ depuis un port vérifient $\cos(3\pi/8)A_N+B_N=1$. La masse $B_N$ décroît au sens large et $B_N\asymp N^{-1/4}$. Le premier moment du déplacement horizontal des arches orientées vers la droite vaut, à constantes près, $N^{3/4}$. [M11, p. 1–2, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-strip-crossing-mass-on-the-honeycomb-lattice-September-26-2026/main.pdf) |
| M12 · Masse de ponts longs à chaque hauteur | Il existe $c,C>0$ tels que, pour chaque entier $h$ assez grand, $ch^{-1/4}\le B_h\le Ch^{-1/4}$, le premier moment non normalisé est au plus $Ch^{13/12}$, et la masse des ponts de longueur au moins $ch^{4/3}$ est au moins $ch^{-1/4}$. Le port terminal reste libre. Cette dernière minoration apporte l’information de fréquence qu’une moyenne seule laisserait ouverte. [M12, p. 3, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-marked-polygon-estimates-and-sharp-finite-bridge-moments-September-26-2026/main.pdf) |
| M13 · Cordes d’un triangle | Pour le triangle équilatéral du réseau de côté entier $R$, les cordes critiques dont le diamètre atteint $R/100$ ont masse $\asymp R^{3/4}$ et longueur moyenne $R^{4/3+o(1)}$ quand les deux ports ordonnés sont sommés. Le même exposant de moyenne vaut entre sommets de la couche frontière avec poids par arête. [M13, p. 2, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cap-selected-amplitudes-and-triangle-chords-for-honeycomb-walks-September-26-2026/main.pdf) |

## Cycle 32 · Ce que deux marques permettent de compter

**Fait des manuscrits.** M3 conserve le nombre de polygones d’une configuration en lui donnant un poids $\chi$ par polygone. M7 marque deux visites d’un même polygone. Si sa longueur vaut $L$, il possède $L^2$ paires **ordonnées**, diagonale comprise. Une version de la preuve choisit sur un sous-réseau une même catégorie d’arête absente pour les deux marques. La catégorie la plus fournie contient au moins $L/6$ sommets. Ses paires suffisent donc à majorer $L^2$ à un facteur 36 près. Ce facteur est propre à la sélection géométrique. [M3, p. 3, définition de la partition](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cylinder-loop-weights-and-planar-nesting-September-26-2026/main.pdf) · [M7, p. 2, introduction](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Marked-polygon-correlations-and-one-arc-bounds-September-26-2026/main.pdf) · [M1, p. 83, preuve de la proposition 10.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Radial-transfer-estimates-and-polygon-length-laws-for-honeycomb-walks-September-26-2026/main.pdf)

**Fait du laboratoire.** Pour les deux instances à six lampes du cycle 32, les mêmes vingt mots satisfont les règles circulaires de départ. Huit clauses supplémentaires éliminent certains mots. Les deux instances ont les mêmes huit effectifs individuels et les mêmes vingt-huit effectifs d’intersection par paires. Le seul trio susceptible d’avoir une intersection non vide réunit les clauses 6, 7 et 8. [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Fiche du témoin]] · [Bilan du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Transfert et calcul.** Remplaçons le nombre de visites par $K(w)$, le nombre de clauses enfreintes par le mot $w$, et attribuons-lui le poids $z^{K(w)}$. Les deux marques deviennent deux indices de clauses enfreintes. Si $E_i$ est l’ensemble des mots qui enfreignent la clause $i$, on obtient exactement $\sum_w K(w)^2=\sum_i |E_i|+2\sum_{i<j}|E_i\cap E_j|$. L’énumération des $2^6$ mots, puis la sélection des vingt admissibles, donne les résultats suivants.

| Instance | Mots enfreignant 0, 1, 2, 3 clauses | $\sum_w K(w)$ | $\sum_w K(w)^2$ |
|---|---|---:|---:|
| U | 0, 12, 7, 1 | 29 | 49 |
| S | 1, 9, 10, 0 | 29 | 49 |

Le calcul par marques redonne $29+2\times10=49$ dans les deux cas. Les polynômes des multiplicités sont $F_U(z)=12z+7z^2+z^3$ et $F_S(z)=1+9z+10z^2$. Leur différence $(z-1)^3$ explique à la fois l’accord au point $1$ jusqu’à la dérivée seconde et la différence d’une solution au point $0$. Le seul trio sépare bien les deux cas. Le transfert fournit un contrôle arithmétique exact de l’étape des paires. L’exposant des marches et les bornes géométriques entre deux marques n’interviennent pas dans ce calcul booléen. [Clauses des deux témoins et oracle local](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

## Cycle 37 · Raccorder en conservant la multiplicité du bord

**Fait des manuscrits.** Dans la représentation finie de M7, un état de bord indique les ports occupés et leurs appariements non croisés. On colle deux diagrammes sur une occupation compatible. Dans cette algèbre, une incompatibilité ou une boucle fermée donne zéro. M5 démontre une identité de Yang–Baxter pour ses matrices locales dépendant de paramètres. [M7, p. 4, § 2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Marked-polygon-correlations-and-one-arc-bounds-September-26-2026/main.pdf) · [M5, p. 9–10, lemme 2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Signed-cylinder-propagation-and-marked-polygons-on-the-honeycomb-lattice-September-26-2026/main.pdf)

**Fait du laboratoire et test du transfert.** Dans le cercle de CYC-0037, l’état de bord est le couple des deux derniers bits. Le produit des matrices additionne les prolongements sur les états intermédiaires compatibles et la trace referme le cercle en conservant l’ordre physique. Pour six lampes avec une clause positive sur les positions 1, 3 et 5, l’énumération donne un prolongement du triplet $111$ et trois pour chacun des six triplets mixtes, soit $1+6\times3=19$. C’est aussi la trace du bloc publié, $3+6+7+3=19$. La composition par bords rejoint celle de M7, avec la règle de fermeture propre aux mots circulaires. [Démonstration du cycle 37, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Limite.** Pour les matrices locales $A_b$ qui ajoutent le bit $b$, l’entrée de $00$ à $10$ vaut zéro dans $A_0A_1$ et un dans $A_1A_0$. Ajouter d’abord $0$ créerait la fenêtre interdite $000$. Ajouter $1$ puis $0$ donne $0010$. Une permutation libre des opérations est donc déjà fausse sur deux lettres. Utiliser l’échange plus élaboré de M5 demanderait de construire des opérateurs adéquats et d’établir leur identité sur les états booléens. La largeur pour un câblage disjoint quelconque reste une question du cycle. [Bilan du cycle 37](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

## Verdict et portée des contrôles

**La famille appuie le double marquage du cycle 32 et la composition par états de bord du cycle 37.** Ces deux opérations peuvent se vérifier sur les témoins du laboratoire. Elles ne règlent ni le comptage sur tout câblage disjoint ni P contre NP.

Lecture ciblée par un agent unique. Les treize textes paginés ont servi à relever les quantificateurs, les échelles et les définitions. Les treize énoncés cités dans le tableau ont été contrôlés sur des extraits rendus des PDF à 200 ppp. La contre-lecture a porté en particulier sur les longueurs fixées ou mélangées, les extrémités prescrites ou libres, les moments bruts ou normalisés et la différence entre toutes les grandes tailles et une suite de densité un. Pour M8 et M9, la division des deux masses donne bien $13/12-(-1/4)=4/3$. Les deux énumérations booléennes et le test d’ordre des matrices ont été recalculés. La lecture ne constitue ni une reproduction des preuves analytiques intégrales ni un audit indépendant.

L’index Lean fourni recense, sous `ComparatorChallenges/HoneycombBridgeMassSupport.json`, la déclaration `OAI.CriticalHoneycomb.finiteBridgeMassEstimate`. Son statut global de revue est `unchecked`. Ce relevé documentaire identifie un résultat sur la masse finie des ponts. La compilation de cette déclaration et la formalisation du théorème de diamètre de M4 n’ont pas été vérifiées ici.

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-237/README.md`](../../../fiches/openai-math-237/README.md)
