---
aliases:
  - "Famille 079 · Lissage local des ondes et comptage des collisions"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-079/README.md"
---

# Famille 079 · Lissage local des ondes et comptage des collisions

Statut — Appui à deux étapes déjà établies, le calcul des collisions de CYC-0017 et la vérification d’une coupe de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — équation des ondes, lissage local, signes aléatoires, empreinte cubique, conservation du flux  
Concepts — borne, comptage, coupure, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 23)

## Questions et réponses

**Quelle régularité faut-il à une onde qui se concentre en un point pour borner son amplitude sur tout un intervalle de temps ?** En dimension trois, à l’exposant trois, toute perte de régularité strictement positive suffit. En toute dimension spatiale au moins deux, l’estimation sur une bande de fréquences au seuil critique ne perd qu’une puissance du logarithme de la fréquence.

**Comment retrouver la collision des profils à partir d’un second moment de signes aléatoires ?** On pondère la masse de chaque mot par un signe indépendant équitable et on somme. Dans l’espérance du carré, tous les termes croisés disparaissent et il reste la somme des carrés des masses.

**Que vérifient les effectifs 8 360 et 5 264 du banc à quatre entrées ?** Leur somme de carrés, 97 599 296, est le nombre de paires ordonnées de fonctions ayant le même bit. Ce contrôle fini ne fixe pas les collisions aux tailles demandées par C-169.

## En mots simples

Une onde peut se concentrer en un point à un instant donné. Pour en mesurer l’effet sur une durée entière, il faut aussi savoir combien de temps cette concentration persiste. Une des preuves suit des groupes d’ondes à des échelles successives. L’autre construit un courant conservé qui permet de comparer l’énergie observée à celle de la donnée initiale. Un exemple d’onde convergeant vers son centre montre qu’au seuil une perte subsiste.

## Ce qui a débloqué

- **Familles** — invariants, décomposition
- **Sphère de départ** — équations et dynamique
- **Transformation** — Suivre la concentration dans l’espace et le temps, par un courant conservé en toute dimension et par les positions et directions des paquets en dimension trois.
- **Sphère d’accueil** — analyse
- **Outil** — Un courant conservé pour l’onde superposée dans la preuve en toute dimension. — ancrage : « Le texte d’octobre construit un courant conservé pour une superposition d’ondes. »
- **Hypothèse qui rend l’outil applicable** — La donnée initiale est lisse et décroît rapidement sur l’espace euclidien. — ancrage : « La donnée $f$ est une fonction lisse à décroissance rapide sur l’espace euclidien. »
- **Forme d’obstacle levé** — La focalisation momentanée exige de suivre aussi la persistance de la concentration. — ancrage : « Le texte de septembre obtient toute perte strictement positive en suivant la concentration de paquets d’ondes à plusieurs échelles. »
- **Ce que l’outil ne donne pas** — L’exemple radial empêche une estimation uniforme sans perte au seuil critique. L’argument de collision des rayons exige en outre une dynamique qui manque aux empreintes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les deux manuscrits

Une onde qui converge vers un foyer peut devenir très intense pendant un instant. Quelle régularité faut-il imposer à l’onde initiale pour borner son amplitude mesurée sur tout un intervalle de temps ? Les deux textes prennent l’intervalle $I=[1,2]$. La donnée $f$ est une fonction lisse à décroissance rapide sur l’espace euclidien. L’opérateur $J^s=(1-\Delta)^{s/2}$ mesure sa régularité d’ordre $s$, et $|D|=\sqrt{-\Delta}$ définit l’évolution de la demi-onde.

**M2, le cas critique en dimension trois.** Pour tout $\varepsilon>0$, il existe une constante finie $C_\varepsilon$ telle que, pour toute $f\in\mathcal S(\mathbb R^3)$,

$$
\|e^{it|D|}f\|_{L^3(\mathbb R^3\times I)}
\le C_\varepsilon\|J^\varepsilon f\|_{L^3(\mathbb R^3)}.
$$

À temps fixé non nul, l’ordre requis est $1/3$. Le texte de septembre obtient toute perte strictement positive en suivant la concentration de paquets d’ondes à plusieurs échelles. Il utilise à cet effet l’entropie d’un relevé fini de leurs positions et directions. Par interpolation et sommation, il donne pour $2<p<\infty$ tout ordre $\alpha>\max(0,1-3/p)$. Il laisse de côté $\varepsilon=0$ au point critique. [M2, p. 1, théorème 1.1 et (1.2).] [M2, p. 4–5, §1.2.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/paper.pdf)

**M1, le résultat en toute dimension spatiale $n\ge2$.** Le texte d’octobre construit un courant conservé pour une superposition d’ondes. Il établit, pour chaque $2\le p<\infty$ et chaque $\varepsilon>0$, avec une constante indépendante de $f$,

$$
\|e^{-it|D|}f\|_{L^p(\mathbb R^n\times I)}
\le C_{n,p,\varepsilon}\|J^{s_+(p)+\varepsilon}f\|_{L^p(\mathbb R^n)},
\qquad s_+(p)=\max\left(0,\frac{n-1}{2}-\frac np\right).
$$

À $p=2$, on peut prendre $\varepsilon=0$. Au seuil $p_c=2n/(n-1)$, sur une bande de fréquences de l’ordre de $N\ge2$, M1 obtient une borne supérieure proportionnelle à $[\log(2+N)]^{2/p_c}$ pour un filtre lisse fixé à support compact hors de zéro. L’exemple radial donne une croissance d’au moins $(\log N)^{1/p_c}$ sur une couronne entière. En dimension trois, $p_c=3$ et $s_+(3)=0$. On retrouve M2 par conjugaison du signe de l’évolution, et l’exemple radial exclut une borne uniforme sans perte à cet exposant. Le paramètre $N$ est une fréquence spatiale. [M1, p. 1, théorème 1.1.] [M1, p. 4, théorème 1.2.] [M1, p. 26, proposition 8.1.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf)

## Deux manières de vérifier le nombre de collisions du cycle 17

**Dans les manuscrits.** Pour les rayons classiques libres, M2 transforme la somme des carrés des masses des cellules en un comptage des couples de rayons qui occupent la même cellule, sous la mesure produit. M1 utilise une autre manière d’isoler une somme de carrés. Il multiplie les amplitudes de calottes disjointes par des signes aléatoires indépendants et équitables. Dans le carré du module de la somme, les termes croisés ont alors une moyenne nulle. [M2, p. 38, preuve de la proposition 4.3.] [M1, p. 29–30, §9.2 et preuve du lemme 9.4.]

**Dans le laboratoire.** Le cycle tire avec remise deux fonctions, chacune uniforme parmi les fonctions distinctes représentables avec au plus $m$ portes. Chacune fournit un mot $y$ de $k$ coefficients cubiques. Si $p_y$ est la fréquence du mot, la probabilité de collision est $\sum_y p_y^2$. Le cycle mesure son écart à la loi uniforme par $X=2^k\sum_y p_y^2-1$. Sa démonstration calcule aussi $X$ à partir des biais des parités du mot. [Démonstration de CYC-0017, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

**Transfert et test.** Les mots jouent le rôle des cellules de M2. Pour appliquer l’annulation des termes croisés de M1, posons $S=\sum_y \sigma_y p_y$, avec un signe indépendant et équitable par mot. Développer le carré donne exactement $\mathbb E_\sigma S^2=\sum_y p_y^2$. Sur le banc $n=m=4$, l’empreinte comporte un seul bit. Avec les effectifs publiés $8\,360$ et $5\,264$, le premier calcul donne $8\,360^2+5\,264^2=97\,599\,296$ paires ordonnées en collision. Pour la lecture par signes, la moitié des couples de signes coïncident, donnant $S^2=1$. Pour l’autre moitié, $S^2=((8\,360-5\,264)/13\,624)^2$. Ainsi $X=2\mathbb E_\sigma S^2-1=149\,769/2\,900\,209<1/16$, comme dans le rapport. Ce contrôle porte sur des effectifs connus. La borne supplémentaire de M2 utilise une limite géométrique sur la durée pendant laquelle deux rayons de vitesses distinctes peuvent rester dans la même cellule. Les empreintes de circuits n’ont pas cette dynamique, et leur fréquence aux budgets prescrits reste à établir. [Expérience et effectifs](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md) · [Obligation aux grandes tailles](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

## Une conservation locale vérifie la coupe du cycle 26

**Dans M1**, les colonnes réelles du courant construit ont une divergence nulle dans leur domaine de régularité. L’intégration par parties ramène un bilan dans un domaine à son flux au bord. [M1, p. 9, proposition 2.2.] [M1, p. 13, formule (3.13).] **Sur le graphe de glace**, l’opération correspondante est de sommer, sur une région donnée, les sorties moins les entrées de chaque site. Toute liaison intérieure apparaît avec les deux signes et s’annule. Le cycle 26 fournit huit sites de degré quatre, avec neuf liaisons intérieures. Le bord compte donc $4\times8-2\times9=14$ liaisons. Huit sorties imposées laissent au plus six entrées, soit un excédent d’au moins deux, incompatible avec deux entrées et deux sorties à chaque site. Ce calcul vérifie le certificat dès que la région est fournie. La construction de cette région pour toute période paire à partir de quatre appartient au cycle. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Construction et témoin de CYC-0026]]

**Verdict.** Les opérations de second moment et de conservation redonnent deux contrôles du laboratoire. La borne de collision demandée aux grandes tailles et le problème P contre NP restent ouverts.

**Portée de la vérification.** Lecture ciblée des textes paginés, avec contrôle sur les images à 200 dpi de M1 p. 1, 4, 9, 13, 26 et 29, et M2 p. 1 et 38. J’ai recalculé les seuils, les collisions et le déficit de coupe, puis revérifié le signe de chaque évolution et le caractère strict de la perte au point critique. Pour M1, l’index Lean fourni répertorie six déclarations dans le comparateur de lissage, dont celle nommée *euclidean_local_smoothing*. Je n’ai vérifié aucun journal de compilation par un tiers ni exécuté Lean localement. Les contrôles rapportés ici sont ceux d’un seul lecteur. Un audit indépendant des preuves reste à faire.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages de preuve qui y renvoient. [M1, p. 54–59](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf#page=54) · [M2, p. 162–165](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/paper.pdf#page=162). Le tableau retient les étapes décisives. [Liste complète des 52 travaux](../../../laboratoire/02_LITERATURE/lissage-local-ondes-euclidiennes-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Kurt O. Friedrichs, *[Symmetric hyperbolic linear differential equations](<https://doi.org/10.1002/cpa.3160070206>)* | 1954 | [M1, p. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf#page=7) : identité bilinéaire de conservation pour un système symétrique. | à verser |
| Toshiki Mabuchi, *[K-energy maps integrating Futaki invariants](<https://doi.org/10.2748/tmj/1178228410>)* | 1986 | [M1, p. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf#page=5) et 16 : intégration de la variation du potentiel le long d’un segment. | à verser |
| David Beltran, Joris Roos, Alex Rutar et Andreas Seeger, *[A fractal local smoothing problem for the wave equation](<https://doi.org/10.1112/blms.70214>)* | 2025 | [M1, p. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf#page=26) : exemple radial focalisant pour la croissance logarithmique nécessaire. | à verser |
| David Gilbarg et Neil S. Trudinger, *Elliptic Partial Differential Equations of Second Order* (ISBN 978-3-642-61798-0) | 2001 | M1, annexe A, p. 39–40 : estimations elliptiques intérieures et au bord pour la méthode de continuité. | à verser |
| Larry Guth, Hong Wang et Ruixiang Zhang, *A sharp square function estimate for the cone in ℝ³* | 2020 | [M2, p. 36](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/paper.pdf#page=36) : estimation scalaire des enveloppes d’ondes, étendue aux poids et aux données à valeurs dans un espace de Hilbert. | à verser |
| Kevin Ren et Hong Wang, *[Furstenberg sets estimate in the plane](<https://arxiv.org/abs/2308.08819>)* | 2025 | [M2, p. 50](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/paper.pdf#page=50) : borne d’incidences entre points et droites pour le gain de projection des lois discrètes. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-079/README.md`](../../../fiches/openai-math-079/README.md)
