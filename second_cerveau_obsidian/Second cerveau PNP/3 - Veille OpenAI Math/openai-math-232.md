---
aliases:
  - "Famille 232 · Des hauteurs aléatoires aux quatre boucles d’un témoin de glace"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-232/README.md"
---

# Famille 232 · Des hauteurs aléatoires aux quatre boucles d’un témoin de glace

Statut — Appui local vérifié sur le témoin de CYC-0020 et sur la factorisation binaire de CYC-0042.  
Relevé — 2026-11-28  
Mots-clés — réseau triangulaire, champ libre gaussien, interface SLE₄, orientation eulérienne, boucles, glace Ih  
Concepts — modele, asymptotique, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 37)

## Questions et réponses

**Quand on affine un relief à pente bornée, quelle loi décrit les hauteurs et que peut-on dire de la ligne qui sépare deux bords opposés ?** Les moyennes de hauteur ont une limite décrite par un champ libre, avec un centrage et une amplitude propres au modèle. Pour les hauteurs réelles, un réglage des deux valeurs de bord donne aussi la loi limite de la ligne de niveau zéro. Le résultat sur les hauteurs entières à deux arcs laisse ouverte la loi de leur interface.

**Le théorème pour hauteurs réelles fournit-il aussi une loi pour l’interface de niveau zéro ?** Sur les approximations des domaines simplement connexes lisses, le champ centré a une limite gaussienne libre. Une amplitude de bord particulière sur deux arcs donne en plus SLE₄ pour l’interface.

**Pourquoi quatre boucles libres du témoin de glace fournissent-elles un facteur 16 ?** Une fois les appariements fixés, chaque boucle a deux orientations indépendantes. Le témoin du cycle 20 acquiert donc 2⁴ choix d’orientation.

## En mots simples

On tire des hauteurs sur un réseau de triangles en limitant la différence entre deux voisins. Quand les mailles deviennent plus petites, les moyennes prises sur plusieurs régions continuent à fluctuer ensemble. Pour les hauteurs entières, on peut comparer ces fluctuations en rapprochant les points où on les mesure. Connaître les moyennes ne suffit pas à tracer la ligne qui sépare deux bords de hauteurs opposées. Pour les hauteurs réelles, il faut aussi régler l’écart entre les valeurs du bord.

## Ce qui a débloqué

- **Familles** — local-global, probabilités
- **Sphère de départ** — physique mathématique
- **Transformation** — Les comparaisons locales près d’une coupure identifient les moments du champ entier à deux arcs.
- **Sphère d’accueil** — probabilités
- **Outil** — Comparer localement les hauteurs près d’une coupure pour calculer les singularités des moments. — ancrage : « Un couplage local près d’une coupure fixe les coefficients des singularités qui apparaissent dans cette limite. »
- **Hypothèse qui rend l’outil applicable** — Pour le modèle entier à deux arcs, fixer les valeurs opposées sur le bord d’un domaine lisse simplement connexe. — ancrage : « Dans un domaine borné, lisse et simplement connexe, deux marques séparent les arcs prescrits à $+1$ et $-1$. »
- **Forme d’obstacle levé** — Il fallait identifier les fluctuations communes des moyennes de hauteur en présence des deux portions de bord imposées. — ancrage : « La limite est la somme du prolongement harmonique des données de bord et d’un champ libre multiplié par une constante positive universelle. »
- **Ce que l’outil ne donne pas** — La loi de la ligne de niveau démontrée pour les hauteurs réelles laisse ouverte la question correspondante pour les hauteurs entières.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que montrent les trois manuscrits

On tire au hasard un relief dont la pente entre deux voisins est bornée. Qu’observe-t-on quand on affine le réseau dans un domaine plan fixé ? Les trois manuscrits étudient des moyennes spatiales de la hauteur. Leur limite est décrite par le champ libre gaussien de Dirichlet, dont les corrélations sont données par la fonction de Green du domaine. Le troisième étudie aussi la forme de la ligne qui sépare les deux arcs du bord.

**M1 · Hauteurs entières pondérées, bord à zéro.** Deux hauteurs voisines diffèrent d’au plus une unité. Une configuration avec $L$ arêtes de changement reçoit un poids proportionnel à $x^L$. Pour chaque $x\in[1/\sqrt{2},1]$ fixé, il existe une constante $\sigma(x)>0$ commune à tous les domaines de Jordan bornés de bord $C^2$ et à leurs approximations intérieures au sens de la définition 1.1. Lorsque la maille tend vers zéro, la hauteur divisée par $\sigma(x)$ converge en loi vers le champ libre. Pour toute famille finie de fonctions tests lisses à support compact, tous les moments mixtes des moyennes convergent. À maille fixée, la preuve fournit déjà une identité de comptage. À géométrie de contours donnée, chacune des $k$ boucles reçoit indépendamment l’un de deux sens. Les $2^k$ réalisations ont le même nombre $L$ d’arêtes occupées, d’où le poids total $2^k x^L$. [M1, p. 2–3, définition 1.1, théorème 1.2 et équation (1.4)]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-October-6-2026/paper.pdf)

**M2 · Hauteurs entières impaires, deux arcs de bord.** Dans un domaine borné, lisse et simplement connexe, deux marques séparent les arcs prescrits à $+1$ et $-1$. Les approximations triangulaires ont des bords marqués qui convergent uniformément, les marques discrètes étant aux milieux de deux arêtes distinctes. Le tirage est uniforme et les différences absolues entre voisins valent zéro ou deux. La limite est la somme du prolongement harmonique des données de bord et d’un champ libre multiplié par une constante positive universelle. Le manuscrit donne cette constante par une série absolument convergente issue de volumes finis et obtient la convergence des moments mixtes. La limite de l’interface de ce modèle entier reste une question distincte. Dans la preuve discrète, le lemme 2.1 retrouve les signes indépendants des boucles pour un bord constant. Le lemme 2.2 fournit une autre factorisation exacte. Une fois fixé le premier spin $B$, le second spin $W$ doit être égal aux deux bouts des arêtes où $B$ change et des arêtes d’égalité prescrites. Il reste un signe libre et équiprobable par composante de ce graphe. [M2, p. 2–3, théorème 1.1, p. 6–7, lemmes 2.1–2.2, p. 32, proposition 6.1]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026/paper.pdf)

**M3 · Hauteurs réelles et ligne de niveau zéro.** Les hauteurs suivent la mesure de Lebesgue uniforme sur le polytope des configurations de pente au plus un, avec bords à $+\lambda$ et $-\lambda$. Dans les mêmes conditions de domaine lisse simplement connexe et d’approximation marquée, il existe une amplitude $0<\lambda\leq 1/2$, indépendante du domaine et des marques, pour laquelle la ligne de niveau zéro reliant les marques converge vers la courbe aléatoire SLE₄ chordale, en distance uniforme à reparamétrage croissant près. Le champ centré divisé par $\sigma>0$ converge en loi vers le champ libre. L’équation (1.2) donne $\lambda^2=\pi\sigma^2/8$. Ce réglage de l’amplitude est essentiel à l’énoncé sur la courbe. [M3, p. 2–3, théorème 1.1 et équations (1.1)–(1.3)]. [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-real-Lipschitz-surfaces-on-the-triangular-lattice-October-6-2026/paper.pdf)

Pour les hauteurs entières à deux arcs, la preuve identifie les moments en rapprochant les points où l’on teste la hauteur. Un couplage local près d’une coupure fixe les coefficients des singularités qui apparaissent dans cette limite. [M2, p. 4, § 1, et § 9–10]

## Comment les quatre boucles expliquent le compte de CYC-0020

**Fait du laboratoire.** Sur le réseau de glace Ih de période deux, les 16 sites ont chacun deux flèches entrantes et deux sortantes. Parmi les 32 liaisons, les quatre observations `0=0, 4=1, 8=1, 12=0` laissent seize orientations complètes. Ajouter `16=0` les conserve toutes. Ajouter `16=1` les élimine toutes. CYC-0016 avait établi qu’inverser un circuit orienté de liaisons cachées préserve les observations et le quota de chaque site. [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Témoin dénombré de CYC-0020]] · [Argument d’inversion de CYC-0016](../../../laboratoire/01_PROBLEM/cycle-0016/reponse.md)

**Traduction et calcul effectué.** Le facteur deux de M1 invite à chercher où résident les quatre choix binaires responsables des seize états. En comparant les orientations complètes à une orientation de référence, on trouve seize liaisons constantes et quatre groupes de liaisons qui basculent ensemble. Voici les circuits dans le sens de l’orientation de référence, avec les numéros de sites et les indices de liaisons du laboratoire.

| Circuit de sites | Liaisons dont le sens s’inverse |
|---|---|
| 3 → 0 → 5 → 6 → 3 | 1, 2, 13, 14 |
| 1 → 2 → 7 → 4 → 1 | 5, 6, 9, 10 |
| 11 → 8 → 13 → 14 → 11 | 17, 18, 29, 30 |
| 9 → 10 → 15 → 12 → 9 | 21, 22, 25, 26 |

Ces circuits sont disjoints. Sur chaque site touché, l’inversion échange une entrée et une sortie. Les quatre inversions commutent et donnent $2^4=16$ mots distincts. La comparaison avec l’énumération exhaustive a donné l’égalité des deux ensembles de mots. La liaison 16 est constante à zéro. On retrouve donc les effectifs 16 et 0 des deux branches. La comparaison exhaustive justifie que la liste des circuits suffit ici. Sur un autre graphe, exhiber quatre circuits disjoints dans un témoin établirait seulement une borne inférieure de seize configurations. [Énumérateur du témoin](../../../experiences/temoin_glace_periode_deux.py)

**Autre étape du laboratoire.** La deuxième phrase du lemme 2.2 de M2 éclaire le calcul avec deux états locaux par site de CYC-0042. Le cycle code chaque site par un bit. Une liaison variable impose une égalité ou une opposition entre les bits de ses extrémités. Si les parités sont cohérentes, changer la convention de signe le long d’un arbre couvrant ramène ces relations à des égalités, comme pour $W$ dans M2. Une composante libre a deux choix, une composante épinglée un seul. Avec des poids locaux, on additionne leurs produits pour les choix de chaque composante puis on multiplie les contributions. Les valeurs imposées, le contrôle des parités et le traitement des poids signés viennent de la preuve du cycle. [Démonstration de CYC-0042, régime binaire](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0042.md)

**Verdict.** L’orientation indépendante de boucles explique exactement un compte fini de CYC-0020, et le signe libre par composante de M2 fournit un cas élémentaire de la factorisation de CYC-0042. Le transfert porte sur ces opérations discrètes. Les limites gaussiennes et SLE₄ décrivent un tirage en domaine plan quand la maille tend vers zéro. Elles ne décident ni la compatibilité de flèches prescrites sur un tore arbitraire ni la satisfaisabilité d’une formule générale.

**Contrôles et portée.** Lecture ciblée des trois textes paginés et confrontation à 200 ppp avec la page 3 de chaque PDF et la page 7 de M2. La contre-lecture a porté sur le poids à géométrie fixée, le centrage, l’amplitude réglée et la portée du raisonnement sur quatre circuits. L’énumérateur de période deux a été exécuté et les seize mots ont été comparés aux quatre inversions indépendantes. Les preuves analytiques complètes n’ont pas été reproduites. Le relevé et la contre-lecture sont du même lecteur, sans audit indépendant. Révision documentaire figée `3344da59991ed94f9ba711217b29c1d760badfa6`.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des trois manuscrits ([M1, p. 84–85](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-October-6-2026/paper.pdf#page=84), [M2, p. 63–64](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026/paper.pdf#page=63), [M3, p. 111–112](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-real-Lipschitz-surfaces-on-the-triangular-lattice-October-6-2026/paper.pdf#page=111)) et les passages qui emploient chaque travail. M1 reprend la méthode de réflexion et de moments de M2. Dans l’autre sens, M2 cite dans M1 l’estimation de circuit de l’anneau (p. 9, réf. [10]). Les 24 travaux figurent dans la [liste complète](../../../laboratoire/02_LITERATURE/hauteurs-lipschitz-reseau-triangulaire-travaux-anterieurs.md). Le tableau ci-dessous reprend les appuis décisifs. Les notices et les liens d’accès sont réunis dans le [registre du lot](../../../memoire/bibliographie-a-integrer/2026-12-02-repasse-complete-lot-37.csv).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Alexander Glazman et Piet Lammers, [*Delocalisation and continuity in 2D: loop O(2), six-vertex, and random-cluster models*](<https://arxiv.org/abs/2306.01527v3>) | 2025 | M1 [6], p. 84. Fournit l’estimation de circuit dans un anneau adaptée aux poids du modèle. | à verser |
| OpenAI, [*The Gaussian free field limit of integer Lipschitz heights with two-arc boundary data*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026/paper.pdf>) | 2026 | M1 [14], p. 4. Fournit la méthode de réflexion et de calcul des moments que le manuscrit étend aux poids variables. | [[3 - Veille OpenAI Math/openai-math-232\|Famille 232, M2]] |
| OpenAI, [*Gaussian free-field limits of weighted integer Lipschitz heights*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-October-6-2026/paper.pdf>) | 2026 | M2 [10], p. 9. Fournit uniquement l’estimation de circuit annulaire à bord prescrit pour un spin. | [[3 - Veille OpenAI Math/openai-math-232\|Famille 232, M1]] |
| Alexander Glazman et Ioan Manolescu, [*Uniform Lipschitz functions on the triangular lattice have logarithmic variations*](<https://arxiv.org/abs/1810.05592v3>) | 2021 | M1 [7], p. 4. Donne la représentation à deux spins et les estimations de traversée associées.<br>M2 [5], p. 6. Représente les hauteurs par des paires cohérentes de spins et des chemins doubles. | à verser |
| O. Cohen-Alloro et R. Peled, [*Rarity of extremal edges in random surfaces and other theoretical applications of cluster algorithms*](<https://arxiv.org/abs/1711.00259v2>) | 2020 | M3 [3], p. 4. Contrôle les gradients lorsque le bord est fixé à zéro et fournit une version de l’échange d’amas. | à verser |
| O. Schramm et S. Sheffield, [*Contour lines of the two-dimensional discrete Gaussian free field*](<https://arxiv.org/abs/math/0605337v3>) | 2009 | M3 [15], p. 105. Identifie le processus qui dirige la courbe à partir de la diffusion en coordonnées transformées. | à verser |
| Scott Sheffield, [*Random Surfaces*](<https://www.numdam.org/item/AST_2005__304__R1_0/>) | 2005 | M3 [17], p. 68. Échange deux configurations sur les composantes où les contraintes l’autorisent. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-232/README.md`](../../../fiches/openai-math-232/README.md)
