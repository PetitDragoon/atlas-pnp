---
aliases:
  - "Famille 092 · Combien de copies d’un corps convexe faut-il pour couvrir l’espace ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-092/README.md"
---

# Famille 092 · Combien de copies d’un corps convexe faut-il pour couvrir l’espace ?

Statut — Appui partiel à deux calculs du laboratoire, sur les triplets positifs de CYC-0008 et les parités de faces de CYC-0034.  
Relevé — 2026-11-28  
Mots-clés — recouvrement par translations, réseau, densité, inégalité de Janson, triplets positifs, échantillonnage de faces  
Concepts — borne, asymptotique, uniforme, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 24)

## Questions et réponses

**De combien les copies d’une forme convexe doivent-elles se chevaucher pour couvrir tout l’espace, même si on peut choisir librement leurs centres ?** En dimension assez grande, certaines formes symétriques imposent un chevauchement moyen au moins proportionnel à la dimension multipliée par son logarithme. Une borne supérieure du même ordre vaut pour toute forme convexe, même en disposant les centres sur un seul réseau.

**Quelles paires de clauses entrent dans la borne de Janson sur les triplets positifs ?** Sous des bits indépendants uniformes, on additionne les probabilités d’échec conjoint sur les paires ordonnées partageant une variable, diagonale comprise. Ce terme contrôle la probabilité qu’aucune clause n’échoue.

**Pourquoi des adresses d’un échantillon affine peuvent-elles se répéter sans invalider le calcul de variance ?** Pour un point de départ et des directions uniformes indépendants, deux étiquettes distinctes produisent des adresses indépendantes en loi. Le calcul conserve les répétitions observées lors d’un tirage particulier.

## En mots simples

On déplace des copies identiques d’une forme jusqu’à couvrir tout l’espace. Pour économiser les copies, on cherche à limiter le nombre de couches qui se superposent. On peut d’abord couvrir presque toutes les sections puis combler les derniers trous en agrandissant légèrement la forme. En sens inverse, on peut choisir une forme pour laquelle chaque disposition trop clairsemée laisse un trou. Les deux arguments donnent le même ordre de grandeur pour les formes les plus coûteuses.

## Ce qui a débloqué

- **Familles** — construction, probabilités
- **Sphère de départ** — géométrie et topologie
- **Transformation** — M1 assemble des recouvrements partiels en un seul réseau. M2 fixe les listes de centres à exclure avant de tirer les bandes définissant le corps.
- **Sphère d’accueil** — géométrie et topologie, probabilités
- **Outil** — Conserver plusieurs déplacements verticaux possibles jusqu’à pouvoir les réaliser par un même cisaillement. — ancrage : « La preuve couvre presque entièrement des sections horizontales, conserve le poids cumulé de plusieurs choix de déplacements verticaux, puis les combine par un même cisaillement. »
- **Hypothèse qui rend l’outil applicable** — Pour exclure des recouvrements choisis après le corps, fixer d’abord une famille finie de listes arrondies. — ancrage : « La preuve fixe une famille finie de listes de centres arrondis avant de tirer au hasard les bandes qui découpent le corps. »
- **Forme d’obstacle levé** — Le corps construit devait mettre en défaut toutes les listes peu denses simultanément, y compris celle qu’on choisirait après l’avoir vu. — ancrage : « Elle obtient une réalisation qui exclut simultanément toutes les listes de faible densité, même si l’arrangement est choisi après le corps. »
- **Ce que l’outil ne donne pas** — La densité optimale est une grandeur géométrique. Les estimations ne chiffrent pas le calcul d’un recouvrement à partir de l’entrée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les deux bornes géométriques

Un corps convexe est ici un ensemble convexe compact d’intérieur non vide. On en déplace des copies sans les tourner jusqu’à couvrir tout l’espace. La densité mesure combien de copies se superposent en moyenne. Un cube unité placé en chaque point de la grille entière donne une densité de 1, en toute dimension. La question porte sur la forme la plus coûteuse à couvrir.

**M1 donne un plafond.** Il existe une constante absolue $C>0$ telle que, pour tout entier $n\ge2$ et tout corps convexe $K$ de $\mathbb R^n$, on peut choisir un seul réseau $\Lambda$ de rang $n$ vérifiant $K+\Lambda=\mathbb R^n$ et $\mathrm{vol}_n(K)/\det\Lambda\le Cn\log n$. Au dénominateur figure le volume d’une cellule du réseau. Le résultat s’applique aussi aux corps asymétriques et aux bords irréguliers. La preuve couvre presque entièrement des sections horizontales, conserve le poids cumulé de plusieurs choix de déplacements verticaux, puis les combine par un même cisaillement. Une dilatation finale de facteur $1+1/n$ comble les trous avant la remise à l’échelle du réseau. [M1, p. 1, théorème 1.1 et p. 2, présentation de la preuve · manuscrit](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-single-lattice-covering-bound-of-order-n-log-n-September-23-2026/paper.pdf#page=1)

**M2 donne un obstacle.** Il existe des constantes absolues $c>0$ et $n_0$ telles que, pour chaque entier $n\ge n_0$, il existe un corps à symétrie centrale $K_n$ dont la densité optimale par translations vérifie $\theta_T(K_n)>cn\log n$. Cette fois, l’infimum autorise **tous** les ensembles de centres localement finis qui couvrent l’espace. La preuve fixe une famille finie de listes de centres arrondis avant de tirer au hasard les bandes qui découpent le corps. Elle obtient une réalisation qui exclut simultanément toutes les listes de faible densité, même si l’arrangement est choisi après le corps. La périodisation étend l’exclusion aux centres non périodiques [M2, p. 6, proposition 3.1, p. 25–26, fin de la preuve et p. 28, proposition A.1]. Ainsi le supremum sur les corps est d’ordre $n\log n$, pour des centres libres comme pour un réseau unique, même en se restreignant aux corps à symétrie centrale. Le paramètre $n$ est une dimension géométrique. Les bornes mesurent un recouvrement, sans coût algorithmique en bits pour une entrée donnée. [M2, p. 2, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Translative-covering-densities-of-order-n-log-n-September-23-2026/paper.pdf#page=2) · [M2, p. 26, corollaire 8.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Translative-covering-densities-of-order-n-log-n-September-23-2026/paper.pdf#page=26)

## CYC-0008 · Borner le nombre de réglages qui passent une fusion

**Fait du laboratoire.** Au nœud 949 de l’exemple original à 16 variables, la projection conserve 52 clauses positives à trois variables. Toutes contiennent le pivot 1. Le laboratoire a compté 34 052 réglages acceptés sur 65 536. [Expérience sur les triplets positifs](../../../laboratoire/07_EXPERIMENTS/CYC-0008/positifs.md)

**Transfert de M2.** Tirons les 16 bits indépendamment et uniformément. Une clause échoue si toutes ses variables valent zéro. Le lemme fini de Janson s’applique aux indicatrices de ces zéros. Si $Y$ compte les clauses en échec, $m=\mathbb E Y>0$ et $\Delta^*$ additionne leurs probabilités d’échec conjoint sur les **paires ordonnées** de clauses partageant une variable, diagonale comprise, alors $\Pr(Y=0)\le\exp(-m^2/(2\Delta^*))$. Un mot accepté est exactement un tirage où $Y=0$. [M2, p. 16, lemme 6.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Translative-covering-densities-of-order-n-log-n-September-23-2026/paper.pdf#page=16)

**Calcul sur les clauses du nœud.** Si le pivot vaut 1, tous les réglages passent. S’il vaut 0, il reste 52 paires de variables et $m=52/4=13$. Le relevé des supports trouve 52 termes diagonaux, de probabilité $1/4$, et 894 paires ordonnées distinctes qui partagent une variable, de probabilité $1/8$. Donc $\Delta^*=52/4+894/8=499/4$. Le nombre de réglages acceptés est au plus $\lfloor 2^{15}(1+\exp(-338/499))\rfloor=49\,412$. L’énumération des 65 536 mots retrouve 34 052. Les seuls recouvrements par paires donnent ainsi un plafond vérifiable sans énumérer les mots. L’écart mesure la précision perdue par rapport au compte exact. Pour des clauses signées, les indicatrices d’un bit et de son complément sont dépendantes, ce qui empêche d’appliquer cette traduction en les prenant pour deux variables indépendantes.

## CYC-0034 · Estimer le signe moyen des faces d’une fonction donnée

**Fait du laboratoire.** Pour trois entrées fixées et une fonction booléenne $F$ sur $n$ bits, chaque réglage $y$ des $n-3$ autres entrées désigne une face de huit valeurs. Soit $h(y)$ le signe $+1$ si leur somme est paire et $-1$ sinon. Le poids $w_I(F)$ du cycle est la moyenne de $h$ sur ces faces. Le solde recherché dépend aussi des degrés de basculement et des effectifs des fonctions. [Définition de la pondération et décomposition de CYC-0034](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0034.md)

**Transfert de M1.** L’identité de variance dans la preuve du lemme 3.1 permet d’estimer ce poids pour une fonction que l’on peut évaluer. Tirer $k+1$ vecteurs indépendants uniformes $x,w_1,\ldots,w_k$ dans $\mathbb F_2^{n-3}$ et moyenner $h$ sur les $2^k$ adresses $x+\sum_i\varepsilon_iw_i$, pour tous les choix de bits $\varepsilon_i$. Deux étiquettes distinctes donnent deux adresses indépendantes en loi, même si un tirage particulier crée des répétitions, que l’on compte. La moyenne est sans biais et sa variance vaut $(1-w_I(F)^2)/2^k$. Seule l’identité de second moment intervient, valide aussi pour ce signe. Elle donne un coût de $8\cdot2^k$ évaluations de $F$ au plus, avec $(k+1)(n-3)$ bits aléatoires. Pour $n=4$, une face de chaque signe et $k=1$, les quatre tirages donnent $1,0,-1,0$, de moyenne zéro et de variance $1/2$. Il reste à connaître les populations et leurs degrés pour borner le solde du cycle. [M1, p. 6, preuve du lemme 3.1, équation (3.3)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-single-lattice-covering-bound-of-order-n-log-n-September-23-2026/paper.pdf#page=6)

**Verdict.** Deux étapes intermédiaires reçoivent un appui mathématique, un plafond sur un support positif de CYC-0008 et une mesure aléatoire du poids d’une fonction de CYC-0034. Le transfert ne tranche ni la décision de SAT en temps polynomial ni le solde signé global.

**Contrôles et portée.** Lecture ciblée des textes paginés et confrontation aux rendus à 200 ppp de M1, p. 1 et 6, et M2, p. 2, 16 et 26. La contre-lecture a porté sur l’ordre des quantificateurs, l’inégalité stricte de M2, la diagonale de Janson et l’aléa du point de départ de M1. Les deux calculs finis ci-dessus ont été exécutés pour cette fiche. L’index officiel figé à la même révision répertorie pour M1 la déclaration Lean OAI.SingleLatticeCovering.single_lattice_covering. Aucune entrée au titre de M2 n’y a été repérée. Cette lecture ne vérifie aucune compilation, locale ou tierce. Les contrôles ont été faits par un seul lecteur, sans audit indépendant des preuves.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 22–23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-single-lattice-covering-bound-of-order-n-log-n-September-23-2026/paper.pdf#page=22), [M2, p. 29–30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Translative-covering-densities-of-order-n-log-n-September-23-2026/paper.pdf#page=29) et les passages de preuve ou d’application où les travaux interviennent. Les numéros entre crochets renvoient à la bibliographie du manuscrit indiqué.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Ronen Eldan et Bo’az Klartag, *Pointwise estimates for marginals of convex bodies* | 2008 | M1 [1] · M1, §2.1. Le contrôle ponctuel des marginales fixe les volumes des sections horizontales. | à verser |
| C. A. Rogers, *Lattice coverings of space: The Minkowski–Hlawka theorem* | 1958 | M1 [7] · M1, §2.2. L’estimation de la fraction moyenne laissée vide intervient dans la sélection du réseau horizontal. | à verser |
| Wolfgang M. Schmidt, *The measure of the set of admissible lattices* | 1958 | M1 [9] · M1, §2.2. L’estimation sur les réseaux admissibles entre dans la borne de vide moyen reprise sous sa forme moderne. | à verser |
| Or Ordentlich, Oded Regev et Barak Weiss, *New bounds on the density of lattice coverings* | 2022 | M1 [5] · M1, §2.2. Le théorème 2.3 donne la forme quantitative de la borne de vide moyen pour un même réseau. | à verser |
| Heng Li et Xizhi Liu, *Nearly sharp bounds for lattice coverings by convex bodies* | 2026 | M1 [3] · M1, §2 et §6, et M2, §§3–6. Fournit la séparation horizontale et verticale, le cisaillement commun et le procédé par bandes et témoins que M2 étend aux centres libres. | à verser |
| Heng Li et Xizhi Liu, *Two-stage binary correction for nearly linear lattice coverings* | 2026 | M1 [4] · M1, §§3–4. La correction binaire par étapes et le potentiel exponentiel sont adaptés à des branches pondérées. | à verser |
| C. A. Rogers, *Lattice coverings of space* | 1959 | M1 [8] · M1, lemme 6.2. Une dilatation élimine les derniers trous du réseau. | à verser |
| Gábor Fejes Tóth, *A note on covering by convex bodies* | 2009 | M1 [2] · M1, lemme 6.2. Le lemme 2 fournit la version à petite dilatation du passage au recouvrement exact. | à verser |
| T. E. Harris, *A lower bound for the critical probability in a certain percolation process* | 1960 | M2 [5] · M2, lemme 6.1. La corrélation des événements croissants sous une loi produit sert à prouver la majoration de la probabilité d’absence de témoin. | à verser |
| Svante Janson, *Poisson approximation for large deviations* | 1990 | M2 [6] · M2, lemme 6.1. La borne de queue inférieure contrôle l’absence de témoins par leurs intersections deux à deux. | à verser |
| Roman Prosanov, *On a relation between packing and covering densities of convex bodies* | 2021 | M2 [11] · M2, annexe A. Le principe de périodisation permet d’exclure aussi les arrangements non périodiques de faible densité. | à verser |
| C. A. Rogers, *A note on coverings* | 1957 | M1 [6] · M2, corollaire 8.1. L’ancienne borne supérieure par translations libres complète la borne inférieure du manuscrit. | à verser |
| OpenAI, *A single-lattice covering bound of order n log n* | 2026 | M2 [10] · M2, corollaire 8.1. Le théorème 1.1 de M1 donne la borne supérieure sous la contrainte d’un seul réseau. | [Famille 092](#questions-et-réponses) |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-092/README.md`](../../../fiches/openai-math-092/README.md)
