---
aliases:
  - "Famille 216 · À quelle distance deux spins restent-ils corrélés au seuil critique ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-216/README.md"
---

# Famille 216 · À quelle distance deux spins restent-ils corrélés au seuil critique ?

Statut — Appui local à la fermeture par parité de CYC-0044 et au certificat de coupure de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — modèle XY, transition BKT, corrélation critique, dualité de Fourier, courants, parité  
Concepts — modele, asymptotique, affine, coupure, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 36)

## Questions et réponses

**Comment reconnaître une correction qui varie très lentement avec la distance quand on connaît déjà la puissance de décroissance de l’alignement entre deux spins ?** Au seuil, les bornes sur l’exposant laissent passer une puissance du logarithme. M1 compare l’alignement de deux sites à bord libre au carré de l’aimantation au centre d’une boîte à bord aligné. Le rapport tend vers une constante strictement positive et finie, ce qui fixe la puissance logarithmique.

**Comment décroît la corrélation critique du modèle XY entre deux sites sur un axe ?** Après la limite en volume à bord libre, elle est équivalente à $B_{\rm XY}r^{-1/4}(\log r)^{1/8}$ lorsque la distance entière $r$ croît. Le facteur logarithmique précise l’exposant critique de la loi de puissance.

**Que sélectionne la somme de Fourier sur les états privés d’un cercle d’égalités et d’oppositions ?** Les termes où un état apparaît un nombre impair de fois s’annulent. Sur le cercle, seuls subsistent l’ensemble vide d’arêtes et le tour entier. Leur somme donne deux prolongements pour une parité paire des oppositions et zéro pour une parité impaire.

## En mots simples

Deux orientations éloignées gardent un peu de leur alignement. La puissance de la distance décrit l’essentiel de sa décroissance, mais masque une correction plus lente. On mesure aussi l’influence d’un bord entièrement aligné sur le site central. En comparant l’alignement entre deux sites au carré de cette influence, on retrouve la correction qui échappait aux premières bornes.

## Ce qui a débloqué

- **Familles** — transformation, approximation
- **Sphère de départ** — physique mathématique
- **Transformation** — Comparer les corrélations à bord libre à une observation de centre à bord fixé.
- **Sphère d’accueil** — probabilités
- **Outil** — La comparaison géométrique donne une limite au rapport des deux observations. — ancrage : « La comparaison géométrique établit que $C_{b_c}(r)/a_r^2$ tend vers une constante de forme strictement positive et finie. »
- **Hypothèse qui rend l’outil applicable** — Au seuil, la comparaison porte sur deux sites dans le volume infini à bord libre et sur le centre à bord aligné. — ancrage : « M1 compare l’alignement de deux sites à bord libre au carré de l’aimantation au centre d’une boîte à bord aligné. »
- **Forme d’obstacle levé** — Une borne sur l’exposant seul laissait libre une correction logarithmique. — ancrage : « Un facteur logarithmique reste compatible avec ces deux inégalités. »
- **Ce que l’outil ne donne pas** — L’équivalent de M1 comporte une constante d’amplitude propre au modèle.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que mesurent les six manuscrits

Sur un quadrillage, chaque site porte une flèche d’angle continu. Deux flèches voisines ont tendance à s’aligner. La quantité $C_b(r)$ mesure l’alignement moyen de deux flèches séparées de $r$ pas sur un axe. À séparation fixée, on agrandit d’abord indéfiniment le carré à bord libre. C’est ensuite que l’on fait tendre $r$ vers l’infini pour définir le taux de décroissance $m(b)=\lim_{r\to\infty}-\log C_b(r)/r$. Le seuil $b_c$ est la borne inférieure des inverses de température $b>0$ où ce taux s’annule. Les tailles étudiées sont des distances, des côtés de boîtes ou des inverses de pas de maillage. [M5, p. 2, équations (1.1)–(1.3)]

**M6 · La référence pour les hauteurs et la basse température.** Chaque hauteur est un multiple de $2\pi$. Pour tout ensemble fini de déplacements $J$ invariant sous les symétries du carré et contenant les quatre plus proches voisins, le modèle quadratique possède un seuil de rugosité $0<\beta_c(J)<\infty$. Pour $\beta\geq\beta_c(J)$, le champ de hauteurs centré sur le tore converge vers un champ libre gaussien de coefficient de covariance $\beta_{\rm eff}(J,\beta)/v_J^2$ sur les côtés $L^N$, pour un entier $L=L(J)\geq2$ et $N\to\infty$. Le facteur géométrique est $v_J^2=(2|J|)^{-1}\sum_{y\in J}y_1^2$. Au seuil, le quotient vaut $8\pi$. Pour les quatre plus proches voisins, $v_J^2=1/4$ donne $\beta_{\rm eff}=2\pi$. Pour les spins XY ou Villain à bord fixé, le second théorème exige une inverse de température fixée $b\geq b_0$ propre au modèle. Il obtient une limite de champ après normalisation par la fonction de Green. [M6, p. 1–3, théorèmes 1.1 et 1.2] [Manuscrit M6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/BKT-universality-for-height-and-planar-spin-fields-September-24-2026/paper.pdf)

**M5 · L’exposant au seuil du modèle XY à interaction cosinus.** Pour tout $\varepsilon>0$, il existe un entier $r_0$ tel que, pour tout entier $r\geq r_0$, on ait $r^{-1/4-\varepsilon}\leq C_{b_c}(r)\leq r^{-1/4+\varepsilon}$. M5 passe aux poids de Bessel du modèle XY et obtient le coefficient de hauteur critique $a(b_c)=8\pi$. L’exposant de corrélation vaut alors $2\pi/a(b_c)=1/4$. Un facteur logarithmique reste compatible avec ces deux inégalités. [M5, p. 2, théorème 1.1 et p. 3, §1.2] [Manuscrit M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-correlation-exponent-of-the-planar-XY-model-September-24-2026/paper.pdf)

**M3 · Le champ de spins critique.** Dans le carré $D=(-1,1)^2$ maillé au pas $1/n$, les angles du bord sont fixés à zéro. On divise les spins par l’aimantation exacte au centre $a_n=\mathbb E[\cos\theta_0]$ et on corrige leur poids par la différence des valeurs diagonales de la fonction de Green entre le site et le centre. Pour toute la suite $n\to\infty$, le champ ainsi normalisé converge en loi dans $H^{-3}_{\rm loc}(D)$ vers l’exponentielle imaginaire du champ libre gaussien de Dirichlet, normalisée par sa variance entière, de raideur $2/\pi$. Les lois jointes et tous les moments mixtes d’une liste finie de tests lisses à support compact convergent. L’emploi de $a_n$ à sa valeur exacte laisse sa décroissance à déterminer. [M3, p. 3, équations (1.4)–(1.6), et p. 4, théorème 1.1] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Critical-Spin-Field-of-the-Planar-XY-Model-October-5-2026/paper.pdf)

**M2 · L’influence d’un bord aligné sur le centre.** Dans le carré entier $[-n,n]^2$ au seuil $b_c$, tous les angles du bord sont nuls et les liaisons qui touchent ce bord sont conservées. Sous les hypothèses de hauteur, de renormalisation locale et de champ de spins empruntées aux trois manuscrits compagnons, il existe $A_{\rm XY}\in(0,\infty)$ tel que $a_n=A_{\rm XY}n^{-1/8}(\log n)^{1/16}(1+o(1))$. C’est la normalisation dont M3 utilisait la valeur exacte au centre. [M2, p. 1, théorème 1.1 et p. 2, dépendances] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-Center-Magnetization-in-the-Planar-XY-Model-October-5-2026/paper.pdf)

**M1 · La correction logarithmique entre deux sites.** Pour les corrélations à bord libre définies plus haut, il existe $B_{\rm XY}\in(0,\infty)$ tel que $C_{b_c}(r)=B_{\rm XY}r^{-1/4}(\log r)^{1/8}(1+o(1))$ quand l’entier $r$ tend vers l’infini. La comparaison géométrique établit que $C_{b_c}(r)/a_r^2$ tend vers une constante de forme strictement positive et finie. Cela explique le doublement des exposants de M2 et précise le résultat de M5. [M1, p. 1, théorème 1.1 et p. 8, proposition 3.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-logarithmic-correction-for-the-planar-XY-model-October-5-2026/paper.pdf)

**M4 · La distance de corrélation à l’approche du seuil.** Pour $0<b<b_c$, la masse est positive et la longueur de corrélation sur l’axe vaut $\xi(b)=1/m(b)$. Il existe une constante propre au modèle $A\in(0,\infty)$ telle que $\sqrt{b_c-b}\,\log\xi(b)\to A$ lorsque $b$ croît vers $b_c$. C’est donc le logarithme de la longueur qui est équivalent à $A/\sqrt{b_c-b}$. L’article s’appuie sur les résultats critiques de M5 et M1. Sa constante mesure l’approche du seuil en température, celle de M2 l’aimantation d’un site au seuil. [M4, p. 1, théorème 1.1 et p. 2, §1.1] [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Essential-Singularity-of-the-Correlation-Length-in-the-Planar-XY-Model-October-5-2026/paper.pdf)

## L’étape qui passe aux cycles des agents

**Dans la preuve de M5.** Sur un rectangle fini à bord libre, on développe chaque interaction en série de Fourier. Intégrer l’angle d’un site annule les termes dont le courant entier a une divergence non nulle à ce site. Avec deux insertions opposées, deux sources unitaires remplacent ces deux conditions de divergence nulle. Dans le rectangle plan, les courants sans source se lisent ensuite comme des différences de hauteurs de faces. La sélection par divergence intervient avant cette utilisation de la planarité. [M5, p. 4, lemme 2.1 et preuve]

**Sur le cercle de CYC-0044.** À mot public fixé, chaque bloc du cercle projette une égalité ou une opposition entre deux états privés partagés. Le cycle a établi que la somme modulo deux des oppositions doit être nulle pour fermer le cercle. Sur son petit cercle, chaque bloc accepte isolément le mot public `0001`, et leur réunion le refuse. [Rapport de CYC-0044](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Transfert et vérification.** On peut reprendre exactement la sélection de Fourier, en remplaçant l’intégrale angulaire par la somme sur un bit. Si $s_u,s_v$ sont les deux états d’une arête $e$ et $d_e$ son opposition prescrite, l’indicatrice de $s_u\oplus s_v=d_e$ vaut $(1+(-1)^{s_u+s_v+d_e})/2$. On multiplie ces facteurs, puis on somme sur les états privés. Un choix d’arêtes qui touche un sommet un nombre impair de fois disparaît car $1+(-1)=0$. Sur un cercle simple, seuls demeurent le choix vide et le cercle entier. Pour chacun des deux termes survivants, sommer sur les bits fournit un facteur $2$ par sommet. Sur un cercle, ces facteurs compensent exactement les facteurs $1/2$ des arêtes. Le nombre d’affectations des états partagés est donc $1+(-1)^{\sum_e d_e}$.

Sur le petit cercle du générateur ($r=2$, $d=1$), les quatre oppositions sont $(x_1\oplus x_2,0,x_3\oplus x_4,0)$. Le mot `0001` donne $1-1=0$ et `0011` donne $1+1=2$. Pour chaque mot, j’ai énuméré aussi les $2^6$ réglages des six privés sur les 20 clauses d’origine. Huit des seize mots ont deux prolongements et huit en ont zéro, en accord dans les seize cas. Les états intermédiaires de chaque chemin sont ici déterminés par son état initial et ses ports. Cette démonstration retrouve le test de fermeture après reconnaissance des blocs. La découverte des blocs et le coût de préparation du cycle restent des résultats du laboratoire. [Générateur du cercle](../../../laboratoire/07_EXPERIMENTS/CYC-0044/instances44.py)

**Sur la coupure de CYC-0026.** Une orientation de la glace a deux flèches entrantes et deux sortantes à chaque site. C’est une divergence entière nulle, lorsque chaque arête transporte une unité. En la sommant sur la région du témoin, on annule les deux contributions de chaque arête interne. Sur le bord il reste huit sorties prescrites et six arêtes libres. Même toutes entrantes, elles laissent $8-6=2$ unités de flux sortant. J’ai recompté sur les graphes du générateur les quatorze arêtes du bord, les huit sorties et les six libres aux périodes 4, 6, 8, 12 et 16. Le cycle justifie le motif pour toute période paire au moins égale à 4. L’argument commun est le bilan entier sur une région. La capacité unitaire vient de la règle de la glace, alors que les courants de Fourier de M5 sont des entiers d’amplitude libre. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Motif et preuve de CYC-0026]]

## Verdict et portée des contrôles

**Le lemme fini de M5 fournit une autre démonstration de la fermeture par parité de CYC-0044 et explique le bilan de coupure de CYC-0026.** Les six résultats de grande échelle portent sur des observables du réseau XY ou sur ses modèles compagnons. Ils ne fournissent ni détecteur de blocs de clauses, ni borne de complexité pour SAT général.

Lecture ciblée par un seul lecteur, sur la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. J’ai confronté le texte paginé aux énoncés rendus à 200 dpi dans M1 p. 1, M2 p. 1, M3 p. 4, M4 p. 1, M5 p. 2 et 4, M6 p. 2 et 3. La contre-lecture a porté sur les conditions de bord, l’ordre des limites, les deux normalisations du coefficient critique et les hypothèses empruntées aux compagnons. Les deux contrôles finis ci-dessus portent sur les instances indiquées. Les démonstrations analytiques et leurs références n’ont pas fait l’objet d’un audit indépendant. L’index Lean fourni ne répertorie aucun des six titres. Aucune compilation Lean de cette famille n’a été effectuée pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 83–84](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-logarithmic-correction-for-the-planar-XY-model-October-5-2026/paper.pdf#page=83), [M2, p. 61](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-Center-Magnetization-in-the-Planar-XY-Model-October-5-2026/paper.pdf#page=61), [M3, p. 42–43](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Critical-Spin-Field-of-the-Planar-XY-Model-October-5-2026/paper.pdf#page=42), [M4, p. 52–54](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Essential-Singularity-of-the-Correlation-Length-in-the-Planar-XY-Model-October-5-2026/paper.pdf#page=52), [M5, p. 49–50](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-correlation-exponent-of-the-planar-XY-model-September-24-2026/paper.pdf#page=49), [M6, p. 166–169](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/BKT-universality-for-height-and-planar-spin-fields-September-24-2026/paper.pdf#page=166), à la révision `3344da59`, et les passages qui emploient ces travaux. Les pages indiquées dans le tableau sont celles des emplois.

[Liste complète des 30 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-216-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, [*BKT universality for height and planar spin fields*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/BKT-universality-for-height-and-planar-spin-fields-September-24-2026/paper.pdf>) | 2026 | M1, p. 81, réf. [B]. Le manuscrit de hauteur fournit l’estimation de covariance utilisée à l’échelle retenue. M2, p. 2, réf. [Ope26a]. Les normes analytiques et les applications locales proviennent du compagnon sur les hauteurs. M3, p. 36, réf. [14]. La moyenne sur les cercles sert à borner les collisions à rayons inégaux. M5, p. 41, réf. [12]. Le découpage gaussien et le calcul local sur les sous-ensembles sont repris pour des poids non quadratiques. | [[3 - Veille OpenAI Math/openai-math-216\|Fiche 216]] |
| OpenAI, [*The critical correlation exponent of the planar XY model*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-correlation-exponent-of-the-planar-XY-model-September-24-2026/paper.pdf>) | 2026 | M1, p. 62, réf. [C]. La restauration des liaisons périodiques donne une comparaison pour la caractéristique du champ centré. M2, p. 2, réf. [Ope26b]. Les limites de hauteur en géométrie mixte et le coefficient critique fixent la normalisation. M3, p. 4, réf. [15]. Le coefficient de hauteur critique et les limites en géométrie fixée sont les entrées du passage au champ de spins. | [[3 - Veille OpenAI Math/openai-math-216\|Fiche 216]] |
| OpenAI, [*The Critical Spin Field of the Planar XY Model*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Critical-Spin-Field-of-the-Planar-XY-Model-October-5-2026/paper.pdf>) | 2026 | M1, p. 17, réf. [S]. La comparaison avec un trou mobile contrôle la variation d’énergie de l’insertion. M2, p. 13, réf. [Ope26c]. La dualité au bord fixé borne le terme de normalisation au centre. | [[3 - Veille OpenAI Math/openai-math-216\|Fiche 216]] |
| OpenAI, [*The critical logarithmic correction for the planar XY model*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-logarithmic-correction-for-the-planar-XY-model-October-5-2026/paper.pdf>) | 2026 | M4, p. 19, réf. [15]. La lecture des données physiques au changement d’échelle est adaptée à une température variable. | [[3 - Veille OpenAI Math/openai-math-216\|Fiche 216]] |
| O. Regev et N. Stephens-Davidowitz, [*An inequality for Gaussians on lattices*](<https://arxiv.org/abs/1502.04796v3>) | 2017 | M3, p. 10, réf. [16]. Les inégalités sur les gaussiennes de réseau permettent la comparaison des covariances. | à verser |
| Charles M. Newman et Wei Wu, [*Lee–Yang property and Gaussian multiplicative chaos*](<https://arxiv.org/abs/1708.08820v3>) | 2019 | M3, p. 35, réf. [13]. Le produit sur les zéros donne le contrôle en volume fini de la variable testée. M6, p. 77, réf. [33]. Les zéros de la fonction génératrice et leurs conséquences donnent les estimations de moments. | à verser |
| Diederik van Engelenburg et Marcin Lis, [*An Elementary Proof of Phase Transition in the Planar XY Model*](<https://arxiv.org/abs/2110.09465v2>) | 2023 | M1, p. 5, réf. [17]. La représentation duale donne les poids de hauteur et les conventions de bord. M4, p. 51, réf. [18]. Le lemme cité donne la version sur sous-graphe fini de l’inégalité de bord. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-216/README.md`](../../../fiches/openai-math-216/README.md)
