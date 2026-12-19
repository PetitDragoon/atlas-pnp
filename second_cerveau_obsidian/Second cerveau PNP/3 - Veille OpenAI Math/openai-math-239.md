---
aliases:
  - "Famille 239 · Quand deux lignes de signes rendent une matrice singulière"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-239/README.md"
---

# Famille 239 · Quand deux lignes de signes rendent une matrice singulière

Statut — Appui local au calcul des collisions sur une orbite quadratique de CYC-0017. La fréquence de ces orbites dans la population du cycle reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — matrice symétrique, signes biaisés, mineur principal, rang binaire, collision de profils  
Concepts — modele, asymptotique, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 38)

## Questions et réponses

**À quelle vitesse devient-il rare qu’une grande matrice symétrique de signes ait un déterminant nul ?** Deux lignes identiques suffisent à annuler le déterminant. Pour un biais fixé des signes, cette collision a déjà le même taux exponentiel que l’ensemble des causes de singularité.

**Quelle probabilité de singularité donne un biais fixé différent de 1/2 ?** Avec des signes indépendants au-dessus de la diagonale et sur celle-ci, valant +1 avec probabilité p, la racine n-ième de cette probabilité tend vers p²+(1−p)².

**Que certifie un mineur principal inversible dans l’orbite quadratique de CYC-0017 ?** Avec la reconstruction de la matrice entière à partir des colonnes choisies, il certifie le rang sur le corps à deux éléments et donc la collision sur l’orbite. Il manque encore le poids de chaque orbite dans le mélange.

## En mots simples

Les signes d’une moitié de la matrice déterminent l’autre moitié par symétrie. Deux lignes identiques annulent le déterminant, mais il existe d’autres dépendances possibles entre les lignes. Pour en borner la probabilité, on fixe une partie inversible de la matrice et on compte les colonnes qui peuvent la compléter. On retrouve à l’échelle exponentielle le taux donné par la simple coïncidence de deux lignes.

## Ce qui a débloqué

- **Familles** — réduction, probabilités
- **Sphère de départ** — probabilités
- **Transformation** — Ramener l’annulation du déterminant au comptage des façons de compléter un mineur.
- **Sphère d’accueil** — algèbre
- **Outil** — Compter les colonnes qui prolongent un mineur inversible dans le cas d’un noyau de dimension un — ancrage : « La preuve réduit ensuite le cas d’un noyau de dimension un au comptage des colonnes qui peuvent compléter un mineur inversible »
- **Hypothèse qui rend l’outil applicable** — Tirer les signes indépendamment dans le triangle supérieur, diagonale comprise, avant de les recopier — ancrage : « On remplit le triangle supérieur d’une matrice carrée, diagonale comprise, avec des signes indépendants, puis on recopie les signes par symétrie. »
- **Forme d’obstacle levé** — Obtenir le taux de toutes les dépendances entre lignes à partir du taux d’une collision de deux lignes — ancrage : « Les manuscrits montrent que cet événement élémentaire donne déjà la bonne vitesse exponentielle, même en tenant compte de toutes les façons dont les lignes peuvent dépendre les unes des autres. »
- **Ce que l’outil ne donne pas** — La limite de la racine de la probabilité ne détermine pas son facteur sous-exponentiel.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 à M2 et les passages de preuve qui y renvoient, dans la révision du dépôt citée ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| D. R. Grayson, *Reduction theory using semistability* | 1984 | Minimisation du déterminant de sous-réseaux dans la filtration du réseau euclidien. (M1, réf. 7) | à verser |
| A. J. Hoffman et H. W. Wielandt, *The variation of the spectrum of a normal matrix* | 1953 | Comparaison des spectres en norme quadratique pour contrôler les statistiques de trace. (M1, réf. 9) | à verser |
| R. Miranda, *Nondegenerate symmetric bilinear forms on finite abelian 2-groups* | 1984 | Décomposition orthogonale des accouplements symétriques sur les groupes finis. (M1, réf. 12) | à verser |
| O. Regev et N. Stephens-Davidowitz, *A reverse Minkowski theorem* | 2024 | Borne de masse gaussienne à partir des déterminants de tous les sous-réseaux. (M1, réf. 14) | à verser |
| M. Talagrand, *An isoperimetric theorem on the cube and the Kintchine–Kahane inequalities* | 1988 | Concentration convexe lipschitzienne des statistiques spectrales sur le cube. (M1, réf. 15) | à verser |
| E. P. Wigner, *On the distribution of the roots of certain symmetric matrices* | 1958 | Dénombrement de marches fermées pour les moments limites de la loi du demi-cercle. (M1, réf. 18) | à verser |
| W. Banaszczyk, *New bounds in some transference theorems in the geometry of numbers* | 1993 | Comparaison des masses gaussiennes de réseaux et de leurs translatés. (M2, réf. 1) | à verser |
| A. C. Berry, *The accuracy of the Gaussian approximation to the sum of independent variates* | 1941 | Approximation normale d’une somme indépendante dans le contrôle des petites boules. (M2, réf. 2) | à verser |
| C.-G. Esseen, *Fourier analysis of distribution functions. A mathematical study of the Laplace–Gaussian law* | 1945 | Contrôle uniforme de l’erreur d’approximation normale. (M2, réf. 5) | à verser |
| Wassily Hoeffding, *Probability inequalities for sums of bounded random variables* | 1963 | Majoration exponentielle de l’écart de signes dans une direction commune. (M2, réf. 8) | à verser |
| V. Jain, A. Sah et M. Sawhney, *Singularity of discrete random matrices* | 2021 | Comparaison entropique des effectifs de colonnes adaptée à une ligne choisie dans le noyau. (M2, réf. 11) | à verser |
| A. E. Litvak et K. E. Tikhomirov, *Singularity of sparse Bernoulli matrices* | 2022 | Utilisation des effectifs de colonnes pour exploiter un écart d’entropie. (M2, réf. 14) | à verser |
| OpenAI, *The sharp exponential rate of singularity for symmetric Bernoulli matrices* | 2026 | Réduction aux mineurs et contraintes de réseau de la preuve non biaisée, adaptées aux poids conditionnels. (M2, réf. 17) | [[3 - Veille OpenAI Math/openai-math-239\|Famille 239, M1]] |
| M. Talagrand, *Concentration of measure and isoperimetric inequalities in product spaces* | 1995 | Concentration convexe sur un produit de coordonnées indépendantes à lois biaisées. (M2, réf. 19) | à verser |
| I. S. Tyurin, *Refinement of the upper bounds of the constants in Lyapunov’s theorem* | 2010 | Version à termes non identiquement distribués de la borne d’approximation normale. (M2, réf. 21) | à verser |

## Ce que démontrent les deux manuscrits

On remplit le triangle supérieur d’une matrice carrée, diagonale comprise, avec des signes indépendants, puis on recopie les signes par symétrie. Une matrice de taille $n$ utilise donc $n(n+1)/2$ tirages. Deux lignes identiques suffisent pour rendre son déterminant réel nul. Les manuscrits montrent que cet événement élémentaire donne déjà la bonne vitesse exponentielle, même en tenant compte de toutes les façons dont les lignes peuvent dépendre les unes des autres.

**M1, signes équiprobables.** Lorsque chaque signe vaut $+1$ avec probabilité $1/2$, le manuscrit établit $\Pr(\det A_n=0)=2^{-n+o(n)}$ quand $n$ tend vers l’infini [M1, p. 2, théorème 1.1]. Une paire de lignes fixée coïncide avec probabilité exactement $2^{-n}$. Pour la borne supérieure, le complément de Schur ramène exactement la singularité à celle d’une matrice symétrique de bits uniformes de taille $n-1$, pour tout $n\ge 2$. La preuve réduit ensuite le cas d’un noyau de dimension un au comptage des colonnes qui peuvent compléter un mineur inversible [M1, p. 3, lemme 2.1, et p. 5, lemme 2.5]. [Manuscrit M1, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-sharp-exponential-rate-of-singularity-for-symmetric-Bernoulli-matrices-October-3-2026/symmetric-bernoulli-singularity.pdf)

**M2, signes biaisés.** Fixons $0<p<1$, avec $p\ne 1/2$, et posons $b=1-p$. Si $p$ est la probabilité d’un signe positif, alors $\lim_{n\to\infty}\Pr(\det A_n=0)^{1/n}=q$, où $q=p^2+b^2$ [M2, p. 1, théorème 1.1]. Le biais reste fixé pendant la limite. Pour $n\ge2$, l’égalité des deux premières lignes a probabilité $(p^3+b^3)q^{n-2}$. Les trois signes du coin doivent être égaux, puis il reste $n-2$ paires indépendantes à comparer [M2, p. 8, fin de la preuve du théorème 1.1]. Cette probabilité minore celle de la singularité. L’égalité des taux laisse ouverte la valeur du facteur sous-exponentiel. Pour adapter M1, la preuve conditionne par une ligne et conserve les probabilités individuelles $p$ ou $b$ des bits transformés. La moyenne conditionnelle de la matrice de bits est de rang au plus deux [M2, p. 6, lemme 2.3]. [Manuscrit M2, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-sharp-singularity-rate-for-biased-symmetric-sign-matrices-October-4-2026/biased-symmetric-sign-singularity.pdf)

## Ce qu’utilise le cycle 17

Le cycle compare les empreintes de deux fonctions tirées indépendamment et uniformément parmi les fonctions distinctes réalisables dans un budget de portes. L’équipe B a isolé une étape exacte. Lorsque la seconde différence $H$ d’une fonction est de degré au plus deux, ses coefficients quadratiques définissent une matrice symétrique $Q$ à diagonale nulle sur $\mathbb F_2$. Si $I$ désigne les $k$ positions observées et $t$ une translation uniforme des entrées restantes, l’empreinte après translation vaut $y+Q_{I,:}t$, où $y$ est l’empreinte initiale. Sur cette orbite, elle est uniforme sur un espace affine. À 52 entrées et 104 portes, le cycle observe $k=25$ positions parmi 50. [Dérivation de l’équipe B](../../../laboratoire/03_EXPLORATION/TEAM_B/CYC-0017.md) · [Bilan et question de fréquence](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Transfert du lemme de rang.** M1 prouve que toute matrice symétrique de rang $r$ sur un corps possède un mineur principal inversible d’ordre $r$ [M1, p. 4, lemme 2.2]. Cela s’applique directement à $Q$ sur $\mathbb F_2$. Pour vérifier un choix d’indices $J$ de ce mineur, on vérifie l’inversibilité de $Q_{J,J}$ puis la reconstruction $Q=Q_{:,J}(Q_{J,J})^{-1}Q_{J,:}$ dans ce corps. Les colonnes retenues engendrent alors toutes les colonnes. Le rang observé est donc $s=\operatorname{rang} Q_{I,J}$, même lorsque les indices observés et les indices du mineur diffèrent. Si $Q=0$, le contrôle est immédiat et $s=0$. L’orbite a $2^s$ empreintes équiprobables, d’où une probabilité de collision exactement $2^{-s}$ pour deux translations indépendantes de cette même fonction.

**Contrôle fini.** Pour quatre variables de translation et les deux premières positions observées, j’ai énuméré les $2^6=64$ matrices $Q$ possibles. Le certificat donne respectivement 2, 18 et 44 matrices de rang *observé* 0, 1 et 2. Pour chacune, le décompte direct des paires parmi les 16 translations donne bien une probabilité de collision de 1, $1/2$ ou $1/4$. Ces 64 matrices sont des cas de vérification algébrique. La loi de $Q$ induite par le tirage de fonctions du cycle dépend de leurs effectifs et peut privilégier certains cas.

**Verdict.** Le lemme déterministe de M1 permet de certifier le rang et la collision au sein d’une orbite quadratique donnée de CYC-0017. Les taux de M1 et M2 concernent un déterminant réel sous une loi de signes indépendante au-dessus de la diagonale. Pour passer au mélange du laboratoire, il manque les masses des orbites, leur recouvrement dans l’espace des empreintes et la contribution des secondes différences de degré supérieur à deux. La borne de collision demandée par le cycle reste ouverte.

## Portée des vérifications

Lecture ciblée des deux textes paginés, avec relecture sur les PDF des théorèmes 1.1, du lemme de rang de M1 et de la borne inférieure de M2. Outre le contrôle binaire ci-dessus, une énumération exacte des 64 triangles de signes pour $n=3$ retrouve, pour la seule égalité des deux premières lignes, $1/8$ à $p=1/2$ et $35/128$ à $p=1/4$. La contre-lecture a vérifié le sens du minorant, le biais fixé et la différence entre deux translations d’une fonction et deux tirages dans toute la boule de circuits. Ces vérifications par un seul lecteur couvrent les énoncés et le transfert cités. La chaîne complète des estimations asymptotiques demanderait un audit indépendant. L’index de formalisation fourni ne répertorie aucun des deux titres à cette révision, et aucune compilation Lean n’a été effectuée pour cette fiche.

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-239/README.md`](../../../fiches/openai-math-239/README.md)
