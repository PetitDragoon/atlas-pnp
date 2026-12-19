---
aliases:
  - "Famille 225 · La hauteur de la glace carrée et le retournement d’une boucle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-225/README.md"
---

# Famille 225 · La hauteur de la glace carrée et le retournement d’une boucle

Statut — Appui local au certificat de mobilité d’une flèche de CYC-0016.  
Relevé — 2026-11-28  
Mots-clés — modèle à six sommets, glace carrée, hauteur, champ libre gaussien, glace Ih, cycle orienté  
Concepts — modele, asymptotique, coupure, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 37)

## Questions et réponses

**Comment déterminer l’amplitude des fluctuations de hauteur quand on observe de loin une grille de flèches ?** La règle des deux entrées et deux sorties permet d’associer une hauteur aux faces. Dans l’état plan obtenu à partir des tores équilibrés, les hauteurs intégrées contre des mesures de masse nulle, à support compact et d’énergie logarithmique finie, ont une limite gaussienne dont la covariance dépend explicitement du poids local fixé.

**Quelle variance obtient-on au poids c = 2 pour les hauteurs équilibrées de la glace carrée ?** Le multiplicateur de variance est 1/arcsin(c/2), donc 2/π dans la normalisation de Green du manuscrit. Il concerne l’état plan issu des tores équilibrés.

**Comment prouver qu’une flèche cachée peut se retourner au cycle 16 ?** Un chemin orienté caché qui revient à son origine par d’autres liaisons ferme un cycle. En retournant toutes ses flèches, on conserve les deux entrées, les deux sorties et toutes les lectures.

## En mots simples

À chaque sommet, deux flèches entrent et deux sortent. Cette règle permet de monter ou de descendre d’une unité quand on passe d’une face à la suivante sans que la hauteur finale dépende du chemin. Quand on regarde la grille de loin, il reste à mesurer de combien ces hauteurs fluctuent ensemble. Cette amplitude dépend du poids accordé à deux des six dispositions de flèches. Pour calculer cette amplitude au poids le plus élevé étudié, la preuve passe par un tirage du sens de boucles dessinées sur la grille.

## Ce qui a débloqué

- **Familles** — transformation, probabilités
- **Sphère de départ** — physique mathématique
- **Transformation** — Les flèches définissent des différences de hauteur dont on compare les moyennes à un champ aléatoire continu.
- **Sphère d’accueil** — probabilités
- **Outil** — Au poids deux, représenter les configurations par des boucles orientées du modèle à quatre états. — ancrage : « À $c=2$, l’annexe passe par des boucles orientées du modèle de Fortuin–Kasteleyn à quatre états. »
- **Hypothèse qui rend l’outil applicable** — Dans le comptage au poids deux, fixer l’appariement avant de tirer les orientations. — ancrage : « L’indépendance des sens est **conditionnelle aux boucles** dans cette construction. »
- **Forme d’obstacle levé** — Il fallait identifier l’amplitude des fluctuations jusque dans le cas où le poids vaut deux. — ancrage : « Le multiplicateur de variance est 1/arcsin(c/2), donc 2/π dans la normalisation de Green du manuscrit. »
- **Ce que l’outil ne donne pas** — La convergence est énoncée pour chaque poids strictement positif fixé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Sur la grille carrée, deux flèches entrent et deux sortent à chaque sommet. Les six dispositions possibles donnent son nom au modèle. Quatre ont poids 1, les deux où les flèches horizontales pointent toutes deux vers le sommet ou s’en éloignent ont poids $c$. Le poids d’une configuration est le produit des poids locaux. Dans le plan, on peut attribuer une hauteur aux faces en donnant à la face de gauche d’une flèche une unité de plus qu’à celle de droite. La règle des deux entrées et deux sorties garantit la cohérence de ces hauteurs, à une constante près. Le seul manuscrit de la famille étudie leurs fluctuations quand on regarde la grille de loin. [M1, p. 2–3, §1.1]

Pour chaque $c$ **fixé** dans $0<c\leq2$, on part d’un tore de $M\times L$ sommets, avec $M,L\geq4$ et $L$ pair. Dans chaque colonne d’arêtes horizontales, exactement $L/2$ flèches pointent vers la gauche. On fait tendre $M$ vers l’infini, puis $L$ vers l’infini par valeurs paires, pour obtenir la loi plane. Quand le pas $\delta$ tend ensuite vers zéro, la hauteur $h(x/\delta)$ converge vers $\sigma(c)\Gamma$, où $\Gamma$ est le champ libre gaussien du plan, défini à une constante près. Pour toute famille finie de mesures signées à support compact, de masse nulle et d’énergie logarithmique finie, les hauteurs intégrées convergent conjointement vers une gaussienne centrée. Sa covariance s’obtient en intégrant le noyau $-\log|x-y|/(2\pi)$ contre chaque paire de mesures, puis en multipliant par

$$
\sigma(c)^2=\frac{2}{\arccos(1-c^2/2)}=\frac{1}{\arcsin(c/2)}.
$$

Le théorème donne aussi la convergence en régularité négative sur tout ouvert borné et celle des moments de produits de différences de hauteur lorsque les extrémités de deux paires distinctes sont disjointes. Il porte sur l’état équilibré prescrit, sans estimation uniforme lorsque $c$ tend vers zéro. Dans la preuve, la constante est calculée directement pour $0<c<1$. Pour $1\le c<2$, les auteurs utilisent un résultat antérieur sur l’amplitude après avoir démontré la convergence. À $c=2$, l’annexe passe par des boucles orientées du modèle de Fortuin–Kasteleyn à quatre états. [M1, p. 3–4, théorème 1.1 ; p. 85, §8 ; p. 91, proposition A.5.] [Manuscrit M1, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026.pdf)

## Ce que les boucles apportent au cycle 16

**Dans M1.** La preuve du lemme A.2 commence par un comptage fini sur un tore carré pair. On apparie localement les brins sans croisement pour former des boucles, puis on choisit un sens par boucle. Un appariement fixé donnant $\ell$ boucles admet $2^\ell$ orientations. Une fois l’appariement oublié, chacun des quatre états de types $a,b$ est compatible avec un seul appariement local, chacun des deux états de type $c$ avec deux. C’est ainsi qu’apparaît le poids 2. L’indépendance des sens est **conditionnelle aux boucles** dans cette construction. [M1, p. 86, preuve du lemme A.2]

**Au laboratoire.** CYC-0016 part d’une orientation compatible du réseau de glace Ih et d’une liaison cachée dirigée de $A$ vers $B$. Un chemin de retour de $B$ à $A$ formé d’autres liaisons cachées et orientées fournit un cycle que l’on peut retourner. Chaque site du cycle conserve deux entrées et deux sorties. L’audit local établit aussi la réciproque par décomposition des différences entre deux orientations compatibles. [Audit de CYC-0016](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

**Transfert et test.** Une boucle dirigée entièrement cachée fournit le même geste de certification sur les deux graphes. La retourner produit un second témoin et conserve toutes les lectures. On peut le vérifier sur le graphe de période deux identifié par CYC-0023 à $Q_4=C_4\mathbin\square C_4$. Numérotons les deux coordonnées cycliques de 0 à 3. Orientons chaque cycle de coordonnée dans le sens croissant modulo 4, puis cachons les quatre arêtes du premier cycle à seconde coordonnée nulle. Les 28 autres arêtes sont fixées. Sur les 16 affectations des quatre arêtes cachées, le contrôle des deux entrées à chacun des 16 sommets accepte exactement **0000 et 1111**, où 1 signifie inverser la direction initiale. Toute arête de cette boucle est donc mobile. L’argument de M1 explique la production de ces deux témoins. Trouver un chemin de retour parmi les liaisons libres et certifier son absence restent des apports du laboratoire. [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Identification du graphe de période deux]]

La conservation du flux fournit aussi une vérification de CYC-0026. Les huit sommets de sa région ont neuf arêtes internes, donc $4\times8-2\times9=14$ arêtes de bord. Il faut sept sorties et sept entrées. Les huit sorties prescrites rendent la région impossible. Ce calcul s’applique directement à la glace Ih sans lui attribuer une hauteur plane. Pour la question pondérée de CYC-0042, les poids homogènes et strictement positifs de M1 ne réalisent pas les poids nuls ou variables par site qui servent à encoder les coefficients d’un permanent. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Témoin de CYC-0026]] · [[2 - Constatations du laboratoire/2026-11-28-glace-ponderee-seuil-trois-etats|Poids locaux de CYC-0042]]

**Verdict.** La preuve du manuscrit éclaire la branche de CYC-0016 qui certifie qu’une flèche peut changer de sens. La limite gaussienne concerne des moyennes à grande échelle sur la grille carrée et ne décide pas la compatibilité d’observations individuelles sur la glace Ih.

**Contrôles effectués.** Lecture ciblée du PDF de 93 pages et de son texte paginé, avec contrôle sur image de l’énoncé p. 3 et du comptage p. 86. La substitution dans la formule donne $\sigma(1)^2=6/\pi$ et $\sigma(2)^2=2/\pi$, valeur également annoncée p. 91. L’énumération des 16 affectations ci-dessus a été exécutée. La contre-lecture a distingué le tore fini non conditionné du comptage de boucles, le secteur équilibré qui définit la loi plane, et les observations imposées du laboratoire. Ces contrôles proviennent d’un lecteur unique. La preuve analytique intégrale et les campagnes du laboratoire n’ont pas été reproduites ici.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit ([M1, p. 92–93](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026.pdf#page=92)) et les passages qui emploient chaque travail. Les notices et les liens d’accès sont réunis dans le [registre du lot](../../../memoire/bibliographie-a-integrer/2026-12-02-repasse-complete-lot-37.csv).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Wen-Hui Ai, Xin-Han Dong et Yue-Ping Jiang, *On analytic arcs of inner functions* | 2019 | M1 [1], p. 6. Décrit les zéros et singularités au bord par factorisation d’une fonction intérieure. | à verser |
| Ingrid Daubechies, *Orthonormal bases of compactly supported wavelets* | 1988 | M1 [2], p. 78. Fournit des ondelettes à support compact de régularité suffisante pour tester la convergence des hauteurs. | à verser |
| Hugo Duminil-Copin, Karol Kajetan Kozlowski, Dmitry Krachun, Ioan Manolescu et Mendes Oulamara, [*Rotational invariance in critical planar lattice models*](<https://arxiv.org/abs/2012.11672v2>) | 2026 | M1 [5], p. 91. Donne la symétrie par réflexion utilisée pour les corrélations des hauteurs au poids deux. | à verser |
| Hugo Duminil-Copin, Karol Kajetan Kozlowski, Piet Lammers et Ioan Manolescu, [*Gaussian free field convergence of the six-vertex model with −1 ≤ Δ ≤ −1/2*](<https://arxiv.org/abs/2603.06268v1>) | 2026 | M1 [7], p. 85–91. Donne l’amplitude dans le régime intermédiaire et l’estimation de coupure employée au poids deux. | à verser |
| Michel Gaudin, Barry M. McCoy et Tai Tsun Wu, *Normalization sum for the Bethe’s hypothesis wave functions of the Heisenberg–Ising chain* | 1981 | M1 [9], p. 11. Fournit la formule déterminantale de norme des états propres. | à verser |
| Martin Hairer et Cyril Labbé, [*The reconstruction theorem in Besov spaces*](<https://arxiv.org/abs/1609.04543v1>) | 2017 | M1 [14], p. 78. Caractérise la régularité négative à partir des coefficients en ondelettes. | à verser |
| N. Kitanine, J. M. Maillet, N. A. Slavnov et V. Terras, [*Master equation for spin-spin correlation functions of the XXZ chain*](<https://arxiv.org/abs/hep-th/0406190v1>) | 2005 | M1 [18], p. 12. Donne l’identité de produit scalaire tordu avec ses facteurs de normalisation. | à verser |
| N. Kitanine, J. M. Maillet et V. Terras, [*Form factors of the XXZ Heisenberg spin-1/2 finite chain*](<https://arxiv.org/abs/math-ph/9807020v1>) | 1999 | M1 [19], p. 12. Donne la formule de produit scalaire sans torsion. | à verser |
| V. E. Korepin, *Calculation of norms of Bethe wave functions* | 1982 | M1 [20], p. 11. Justifie le déterminant de norme dans le calcul des produits scalaires. | à verser |
| Piet Lammers et Martin Tassy, [*Macroscopic behavior of Lipschitz random surfaces*](<https://arxiv.org/abs/2004.15025v1>) | 2024 | M1 [21], p. 38. Assure la stricte convexité de la tension de surface dans le régime indiqué. | à verser |
| Elliott H. Lieb et Derek W. Robinson, [*The finite group velocity of quantum spin systems*](<https://doi.org/10.1007/BF01645779>) | 1972 | M1 [23], p. 49. Borne la propagation des observables locales pendant une durée fixée. | à verser |
| Marcin Lis, [*On delocalization in the six-vertex model*](<https://arxiv.org/abs/2004.05337v2>) | 2021 | M1 [24], p. 86. Assure le passage du tore aux boucles sans orientation dans le plan au poids deux. | à verser |
| B. Sriram Shastry et Bill Sutherland, *Twisted boundary conditions and effective mass in Heisenberg–Ising and Hubbard rings* | 1990 | M1 [25], p. 47. Relie la courbure sous torsion du bord à la réponse du courant. | à verser |
| Scott Sheffield, [*Random Surfaces*](<https://www.numdam.org/item/AST_2005__304__R1_0/>) | 2005 | M1 [26], p. 38. Rend l’énergie libre spécifique affine dans la décomposition ergodique. | à verser |
| N. A. Slavnov, [*Calculation of scalar products of wave functions and form factors in the framework of the algebraic Bethe ansatz*](<https://doi.org/10.1007/BF01016531>) | 1989 | M1 [27], p. 5. Fournit la formule de produit scalaire qui sous-tend les identités à torsion. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-225/README.md`](../../../fiches/openai-math-225/README.md)
