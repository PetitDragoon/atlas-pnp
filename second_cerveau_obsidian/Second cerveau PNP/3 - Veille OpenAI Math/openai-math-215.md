---
aliases:
  - "Famille 215 · Limite continue du modèle O(3) et masse exacte du modèle O(4)"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-215/README.md"
---

# Famille 215 · Limite continue du modèle O(3) et masse exacte du modèle O(4)

Statut — Lecture ciblée de cinq prépublications. Appui local à la fermeture des anneaux de CYC-0036 et CYC-0037.  
Relevé — 2026-11-28  
Mots-clés — modèle de spins, corrélation, écart spectral, matrice de transfert, trace, parité, anneau  
Concepts — modele, asymptotique, comptage, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 36)

## Questions et réponses

**Comment déterminer le coefficient exact de la plus petite excitation quand un réseau de spins à quatre composantes refroidit ?** Les premières bornes encadrent la masse entre deux multiples de la même fonction de la température. Après la limite en volume périodique, M3 compare le réseau à un régulateur brownien et détermine le coefficient de l’écart d’énergie à basse température.

**Dans quel ordre de limites obtient-on le coefficient exact de la masse du modèle O(4) ?** On prend d’abord la limite périodique en volume, puis $\beta\to\infty$. L’écart spectral complet par pas de temps, multiplié par $e^{\pi\beta}/\sqrt{\beta}$, tend vers $32\exp(\pi/4-1/2)$.

**Comment les deux façons de refermer le cœur XOR du cycle 36 révèlent-elles la parité ?** Le transfert change le bit interne autant de fois que le mot public contient de uns. Une fermeture sans inversion a deux prolongements pour un mot pair et zéro pour un mot impair. La fermeture avec inversion échange ces comptes. Les restrictions d’attache doivent encore être vérifiées.

## En mots simples

À basse température, les deux bornes connues décroissent au même rythme. Elles laissent pourtant plusieurs valeurs possibles pour le coefficient qui fixe la taille de l’écart d’énergie. On compare le réseau à un modèle continu où ce coefficient se calcule. Pour effectuer la comparaison, on referme le réseau de deux façons et on sépare les contributions qui changent de signe de celles qui le conservent.

## Ce qui a débloqué

- **Familles** — spectral, transformation
- **Sphère de départ** — physique mathématique
- **Transformation** — Comparer l’écart du transfert sur le réseau à celui d’un régulateur brownien.
- **Sphère d’accueil** — probabilités
- **Outil** — La comparaison avec le régulateur brownien fixe la constante de masse. — ancrage : « M3 reprend les bornes de M4 et identifie la constante en comparant le réseau à un régulateur brownien. »
- **Hypothèse qui rend l’outil applicable** — La comparaison asymptotique suit la limite périodique en volume. — ancrage : « On prend d’abord la limite périodique en volume. »
- **Forme d’obstacle levé** — Deux bornes du même ordre laissaient indéterminé le coefficient de l’écart. — ancrage : « Elles laissent pourtant plusieurs valeurs possibles pour le coefficient qui fixe la taille de l’écart d’énergie. »
- **Ce que l’outil ne donne pas** — L’unicité établie dans M4 est celle de l’état obtenu avec les bords périodiques.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que mesurent les cinq manuscrits

Sur un réseau carré, chaque site porte un vecteur de longueur un, appelé spin. L’interaction favorise l’alignement des voisins. Le nombre entre parenthèses dans O(3) ou O(4) compte les composantes du vecteur. Jusqu’où l’orientation en un site se fait-elle sentir ? Les manuscrits répondent par la corrélation entre deux spins, par l’écart d’énergie entre le vide et les excitations, puis par le poids de la particule la plus légère que le champ de spin permet d’observer. Les tailles considérées sont les périodes du réseau ou le nombre de sommets du graphe. Le paramètre $\beta$ est l’inverse de la température.

**M5 · La décroissance commune aux modèles O(n).** Pour chaque entier $n\geq3$ et chaque $0<\beta<\infty$, il existe $A(n,\beta)<\infty$ et $m(n,\beta)>0$ tels que, pour tous les sites $x,y$ de tout sous-graphe fini du réseau carré à bords libres, et pour tous les couplages $0\leq b_e\leq\beta$,

$$0\leq\langle\sigma_x\cdot\sigma_y\rangle\leq A e^{-m\lVert x-y\rVert_2}.$$

L’uniformité porte sur le graphe et ses arêtes à $n,\beta$ fixés. Elle permet de conditionner les composantes supplémentaires pour ramener le cas $n>3$ à trois composantes. L’observable contrôlée est le produit scalaire des deux spins. [M5, p. 1, théorème 1.1 et corollaire 1.2, et p. 18, lemme 4.8]. [PDF M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026/paper.pdf)

**M4 · L’échelle de masse en O(4).** Pour l’état obtenu comme limite locale des carrés périodiques, l’écart spectral complet $m_{\rm lat}(\beta)$ est strictement positif à tout $\beta>0$ fini. Il inclut les secteurs des observables invariantes par rotation, comme l’énergie d’une liaison. Il existe $0<c<C$ et un seuil $\beta_0$ tels que, pour tout $\beta\geq\beta_0$,

$$c\sqrt{\beta}\,e^{-\pi\beta}\leq m_{\rm lat}(\beta)\leq C\sqrt{\beta}\,e^{-\pi\beta}.$$

L’unicité annoncée concerne la limite périodique. [M4, p. 2, équation (1.2), et p. 3, théorème 1.1 et corollaire 1.2]. [PDF M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf)

**M3 · Le coefficient exact en O(4).** Sur les tores carrés de côté pair au moins quatre, chaque liaison non orientée est comptée une fois. On prend d’abord la limite périodique en volume. L’écart complet par pas de temps du réseau vérifie ensuite

$$\lim_{\beta\to\infty}\frac{e^{\pi\beta}}{\sqrt{\beta}}\,m_{\rm lat}(\beta)=32\exp(\pi/4-1/2).$$

M3 reprend les bornes de M4 et identifie la constante en comparant le réseau à un régulateur brownien. Une étape isole les contributions paires et impaires par deux façons de refermer le réseau. [M3, p. 3, théorème 1.1, et p. 105, §11.1]. [PDF M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-mass-asymptotics-for-the-two-dimensional-O4-lattice-model-October-5-2026/exact-mass-o4.pdf)

**M1 · Un champ continu en O(3).** Pour l’interaction entre plus proches voisins, sans champ extérieur ni terme topologique, la normalisation utilise la susceptibilité d’une composante et la longueur de corrélation de second moment de l’état périodique. Quand $\beta$ tend vers l’infini par toutes les valeurs réelles, toute liste finie d’observations lissées sur des fonctions tests lisses à support compact converge conjointement en loi et en tous ses moments. Les deux grandeurs de normalisation valent un dans la limite. La théorie reconstruite a un vide unique et un écart d’énergie strictement positif sur tout son complément. Une corrélation connexe à quatre points reste non nulle sur des supports temporels séparés. [M1, p. 5, §1.2, p. 6, théorème 1.1, et p. 7, corollaire 1.3]. [PDF M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/massive-continuum-o3.pdf)

**M2 · Une masse isolée en O(3).** Pour le champ construit suivant la prescription fixe du théorème 1.2 de M1, il existe $m_1,Z,\delta>0$ tels que la mesure spectrale à deux points a un atome de poids $Z$ en $m_1^2$ et que le reste de son support est contenu dans $[(m_1+\delta)^2,\infty)$. La mesure porte sur la masse **au carré**. L’écart au-dessus du vide de M1 laissait ouverte la possibilité d’un seuil continu. M2 établit que le champ voit une masse précise avec un poids positif. [M2, p. 2, théorème 1.1]. [PDF M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Isolated-Particle-Pole-for-the-Two-Dimensional-O3-Spin-Field-October-4-2026/o3-particle-pole.pdf)

## CYC-0036 · Pourquoi un mot impair ne referme pas l’anneau

**Fait du manuscrit.** M3 compare une fermeture périodique à une fermeture où tous les spins changent de signe à la dernière couture. Si $K$ transporte un bord sur l’autre et si l’inversion $J$ commute avec $K$, ces fermetures ont pour traces $\operatorname{tr}(K)$ et $\operatorname{tr}(JK)$. Leur demi-somme et leur demi-différence sont les traces de $K$ sur les deux sous-espaces où $J$ agit par $+1$ ou $-1$. [M3, p. 105, §11.1, avant le lemme 11.1].

**Fait du laboratoire.** Dans le cœur XOR du cycle, une lampe publique $x_i$ commande le passage du bit interne $y_i$ au suivant par $y_{i+1}=y_i\oplus x_i$. Le bloc d’attache impose en plus $x_1\lor(x_2=x_3)$. Le cycle détermine séparément les prolongements du cœur et les restrictions aux attaches. [Démonstration de CYC-0036, §3–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0036.md)

**Transfert et calcul.** Prenons pour $J$ la permutation des deux valeurs du bit et pour $I$ l’identité. À mot public $x$ fixé, chaque pas du cœur vaut $I$ ou $J$, donc le tour complet vaut $K=J^{\sum_i x_i}$. Les deux traces valent $(2,0)$ pour un mot pair et $(0,2)$ pour un mot impair. La demi-somme vaut toujours $1$ et la demi-différence vaut $(-1)^{\sum_i x_i}$. Le nombre de prolongements du cœur sous la fermeture d’origine vaut donc $1+(-1)^{\sum_i x_i}$. La quantité signée peut valoir $-1$ dans cette traduction. Pour lui appliquer l’estimation de masse de M3 par le logarithme d’un rapport de traces, la positivité requise fait défaut.

Sur les **4 096 mots de douze lampes**, j’ai propagé les deux bits initiaux et vérifié les deux fermetures. Parmi les 2 048 mots pairs, **1 536** passent aussi la condition d’attache et **512** l’enfreignent. Cette vérification suppose connues les règles du bloc. La découverte de la garde et des attaches dans le fichier de clauses reste l’apport du cycle. [Résultats de CYC-0036](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md)

## CYC-0037 · Compter les mots qui reviennent au même bord

**Fait du manuscrit.** Dans M2, la fonction de partition d’un rectangle périodique est la trace d’une puissance de l’opérateur de transfert d’une rangée. Les facteurs se composent sur les rangées intermédiaires et la trace identifie le bord final au bord initial. [M2, p. 7, preuve du lemme 3.1].

**Transfert au calcul du laboratoire.** Le témoin de CYC-0037 répète un bloc de six lampes sur un cercle étiqueté. Une fenêtre de trois bits tous égaux est interdite, et une clause positive porte sur les positions 1, 3, 5 de chaque bloc. La rangée devient ici une paire de bits, soit quatre états de bord. L’entrée $B_{ij}$ compte les prolongements d’un bloc entre les états $i$ et $j$. La trace de $B^t$ ferme $t$ blocs et compte chaque mot une fois, car ses deux dernières lampes déterminent son état initial. Avec la matrice publiée par le cycle, j’ai recalculé $\operatorname{tr}(B)=19$ et $\operatorname{tr}(B^2)=\sum_{i,j}B_{ij}B_{ji}=271$. L’énumération directe des 64 puis 4 096 mots donne les deux mêmes nombres. Cette fermeture dépend des informations retenues au bord. Des clauses qui relient plusieurs blocs peuvent imposer de mémoriser d’autres bits. [Matrice, hypothèses et limites de CYC-0037, §1 et §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Verdict.** La famille fournit un appui d’explication et de vérification pour la parité du cœur de CYC-0036 et le comptage périodique à quatre états de CYC-0037. Le coût de découvrir un bord de petite taille sur des clauses arbitraires et la question P contre NP restent ouverts.

**Portée du contrôle.** Lecture ciblée des cinq textes paginés, puis contre-lecture des conditions de bord, des limites en $\beta$ et des deux parités. Les énoncés et formules ont été comparés aux pages PDF rendues à 200 ppp pour M1 p. 6–7, M2 p. 2 et 7, M3 p. 3 et 105, M4 p. 3 et M5 p. 1. Les autres passages cités ont été consultés en texte. Les énumérations portent sur les anneaux spécifiés. L’index officiel signale pour M5 la déclaration Lean OAI.ClassicalON.main. Aucune compilation locale ou tierce n’a été vérifiée ici. Cette lecture par un seul intervenant laisse les démonstrations physiques complètes à un audit indépendant. [Index de formalisation à la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 120–122](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/massive-continuum-o3.pdf#page=120), [M2, p. 25–26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Isolated-Particle-Pole-for-the-Two-Dimensional-O3-Spin-Field-October-4-2026/o3-particle-pole.pdf#page=25), [M3, p. 108–109](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-mass-asymptotics-for-the-two-dimensional-O4-lattice-model-October-5-2026/exact-mass-o4.pdf#page=108), [M4, p. 100–102](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf#page=100), [M5, p. 19–20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026/paper.pdf#page=19), à la révision `3344da59`, et les passages qui emploient ces travaux. Les pages indiquées dans le tableau sont celles des emplois.

[Liste complète des 34 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-215-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, [*Sharp mass bounds for the two-dimensional O(4) model*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf>) | 2026 | M1, p. 51, réf. [28]. Les estimations sur les changements de carte contrôlent les intégrations successives. | [[3 - Veille OpenAI Math/openai-math-215\|Fiche 215]] |
| Konrad Osterwalder et Robert Schrader, *Axioms for Euclidean Green’s functions II* | 1975 | M1, p. 91, réf. [30]. La reconstruction utilise la condition de croissance linéaire de la version corrigée. | à verser |
| OpenAI, [*The canonical massive continuum limit of the two-dimensional O(3) model*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/massive-continuum-o3.pdf>) | 2026 | M2, p. 7, réf. [15]. Le champ continu et le transfert positif fournissent l’espace dans lequel isoler la masse. M3, p. 94, réf. [17]. Les identités de recouvrement et l’estimation sur les forêts contrôlent les contributions de bord. | [[3 - Veille OpenAI Math/openai-math-215\|Fiche 215]] |
| Laurin Köhler-Schindler et Vincent Tassion, [*Crossing probabilities for planar percolation*](<https://arxiv.org/abs/2011.04618v1>) | 2023 | M2, p. 17, réf. [13]. Le passage des traversées courtes aux traversées longues fournit la minoration dans les bandes. | à verser |
| OpenAI, [*An Isolated Particle Pole for the Two-Dimensional O(3) Spin Field*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Isolated-Particle-Pole-for-the-Two-Dimensional-O3-Spin-Field-October-4-2026/o3-particle-pole.pdf>) | 2026 | M3, p. 6, réf. [15]. La comparaison des composantes adapte la preuve à trois composantes aux deux rotateurs conditionnels. | [[3 - Veille OpenAI Math/openai-math-215\|Fiche 215]] |
| R. H. Cameron et W. T. Martin, *Transformations of Wiener integrals under translations* | 1944 | M3, p. 79, réf. [2]. Le changement de dérive donne la densité relative des trajectoires browniennes. | à verser |
| Juhan Aru, Christophe Garban et Avelio Sepúlveda, *Percolation for 2D classical Heisenberg model and exit sets of vector valued GFF* | 2025 | M5, p. 18, réf. [2]. La projection conditionnelle ramène les spins de dimension supérieure à trois composantes. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-215/README.md`](../../../fiches/openai-math-215/README.md)
