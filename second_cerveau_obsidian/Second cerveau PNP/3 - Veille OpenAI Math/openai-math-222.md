---
aliases:
  - "Famille 222 · Peser les configurations d’un perceptron et repérer le blocage"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-222/README.md"
---

# Famille 222 · Peser les configurations d’un perceptron et repérer le blocage

Statut — Appui local au comptage du cycle 32, par une identité finie vérifiée sur ses deux témoins  
Relevé — 2026-11-28  
Mots-clés — perceptron, énergie libre, pression, seuil de faisabilité, exposants de blocage, comptage pondéré  
Concepts — comptage, modele, asymptotique, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 36)

## Questions et réponses

**Comment calculer le poids moyen des configurations sur une sphère quand les lignes qui les contraignent dépendent les unes des autres ?** Lorsque les directions de la matrice sont invariantes par rotations indépendantes à gauche et à droite, M3 regroupe ses valeurs singulières et répartit la norme du vecteur entre les groupes. Si le spectre satisfait les deux contrôles de convergence indiqués dans la fiche, la pression limite dépend de la densité des contraintes, de la loi spectrale et de la récompense.

**Dans quel ordre prend-on les limites pour décrire le blocage du perceptron ?** On fait croître d’abord la dimension, puis l’inverse de la température, avant d’approcher la densité critique par valeurs supérieures. Le seuil de faisabilité sépare les densités strictement inférieures et supérieures et laisse ouverte la probabilité au seuil même.

**Pourquoi un seul comptage pondéré exact distingue-t-il les deux cercles du cycle 32 ?** On attribue à un mot de $K$ violations un poids $t^K$. Dans la moyenne sur les vingt mots, les contributions des clauses seules et des paires sont connues, et un seul trio peut contribuer. À $t=1/2$, les moyennes $63/160$ et $64/160$ donnent respectivement une et zéro violation triple.

## En mots simples

Chaque ligne donne un poids à une direction sur une sphère. Quand les lignes dépendent les unes des autres, connaître chacune séparément ne suffit plus pour combiner leurs effets. On groupe les directions de la matrice selon l’intensité avec laquelle elles agissent et l’on suit la part de la norme portée par chaque groupe. Cette répartition détermine la limite du logarithme du poids moyen par coordonnée sous les hypothèses du modèle.

## Ce qui a débloqué

- **Familles** — décomposition, variations
- **Sphère de départ** — physique mathématique
- **Transformation** — Pour M3, exprimer le problème dans les directions singulières de la matrice et répartir la norme entre leurs blocs.
- **Sphère d’accueil** — algèbre
- **Outil** — La formule de répartition évalue la contribution de chaque bloc de valeurs singulières. — ancrage : « La formule répartit la norme du vecteur entre les blocs de valeurs singulières et évalue la contribution de la direction dans chaque bloc. »
- **Hypothèse qui rend l’outil applicable** — La loi de la matrice est invariante à gauche et à droite, avec une limite spectrale compacte et sans valeurs singulières qui s’en éloignent. — ancrage : « Pour $\alpha>0$ fixé et $f$ continue bornée, supposons que la distribution empirique des $\min(M,N)$ valeurs singulières converge faiblement en probabilité vers une loi déterministe $\nu$ à support compact et que leur distance maximale à ce support tende vers zéro en probabilité. »
- **Forme d’obstacle levé** — Il fallait déterminer la pression quand les effets des lignes ne se séparent pas. — ancrage : « Elle permet ainsi de traiter des lignes dépendantes. »
- **Ce que l’outil ne donne pas** — Une limite de pression moyenne ne livre pas le comptage exact à taille fixée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que montrent les quatre manuscrits

Un perceptron soumet un vecteur à plusieurs mesures linéaires. On peut récompenser ou pénaliser sa réponse à chacune, multiplier les poids obtenus et moyenner sur les vecteurs admissibles. Le logarithme de cette moyenne, divisé par la dimension, est la **pression**. M1, M3 et M4 décrivent sa limite pour de grandes matrices aléatoires. M2 pose aussi une question de faisabilité exacte pour un modèle particulier et étudie les contraintes qui sont presque saturées lorsque le système se bloque. Dans les énoncés ci-dessous, la dimension est $N$ et le nombre de lignes est $M=\lfloor\alpha N\rfloor$.

**M1 · Vecteurs de signes.** On moyenne uniformément sur les $2^N$ vecteurs de signes. Une ligne gaussienne standard $g$ accorde au vecteur $x$ le poids $\exp f(g\cdot x/\sqrt N)$. Pour toute densité fixée $\alpha>0$ et toute fonction borélienne bornée $f$, les lignes étant indépendantes, l’espérance de la pression converge vers $\inf_q\{\alpha V_f(q)+S_I(q)\}$. La pression aléatoire converge en probabilité vers cette même valeur finie. Le profil $q$ décrit les recouvrements entre configurations, $V_f$ est la contribution d’une ligne et $S_I$ le terme entropique du cube. Le passage à des entrées constituées de signes indépendants exige une condition supplémentaire dans le théorème 8.5, à savoir que l’ensemble des discontinuités de $f$ soit de mesure gaussienne nulle. [M1, p. 5, théorème 2.3 et p. 42, théorème 8.5]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/The-free-energy-of-the-Ising-random-perceptron-September-24-2026.pdf)

**M2 · Faisabilité et blocage.** Pour un vecteur unitaire $y$, toutes les contraintes sont satisfaites si $Ay\geq-1$ coordonnée par coordonnée. La pénalité est la moitié de la somme des carrés des violations. Les entrées de $A$ sont indépendantes, chacune tirée d’un mélange à parts égales de deux gaussiennes centrées de variances $1-\varepsilon$ et $1+\varepsilon$. Il existe $\alpha_c>0$ et $\varepsilon_0\in(0,1)$ tels que, pour chaque $\varepsilon\in[0,\varepsilon_0)$ fixé, la probabilité de faisabilité tend vers un si $\alpha<\alpha_c$ et vers zéro si $\alpha>\alpha_c$. À l’égalité, le théorème ne donne pas de verdict. Pour décrire le blocage, on fait tendre successivement $N$ vers l’infini, l’inverse de la température vers l’infini, puis $\alpha$ vers $\alpha_c$ par valeurs supérieures. Pour les écarts positifs on retire ensuite le seuil inférieur qui exclut les contacts. Près de zéro, les masses cumulées des petits écarts et des petites forces normalisées sont respectivement $u^{1-\gamma+o(1)}$ et $s^{1+\theta+o(1)}$. La relation est $\gamma=1/(2+\theta)$, avec $0{,}4126930<\gamma<0{,}4126934$ et $0{,}4231063<\theta<0{,}4231088$. [M2, p. 3, équations (1.1)–(1.7), et p. 4, théorème 1.1]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026.pdf)

**M3 · Matrices à directions aléatoires et à spectre prescrit.** Les vecteurs sont sur la sphère de rayon $\sqrt N$. La loi de la matrice $M\times N$ est invariante par rotations et réflexions indépendantes à gauche et à droite. Pour $\alpha>0$ fixé et $f$ continue bornée, supposons que la distribution empirique des $\min(M,N)$ valeurs singulières converge faiblement en probabilité vers une loi déterministe $\nu$ à support compact et que leur distance maximale à ce support tende vers zéro en probabilité. La pression converge en moyenne et en probabilité vers une valeur déterminée par $\alpha,\nu,f$. La formule répartit la norme du vecteur entre les blocs de valeurs singulières et évalue la contribution de la direction dans chaque bloc. Elle permet ainsi de traiter des lignes dépendantes. [M3, p. 3, théorème 2.2 et p. 4, équation (2.3)]. [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026.pdf)

**M4 · Modèle sphérique à lignes gaussiennes indépendantes.** Pour tous $\alpha,\beta>0$ fixés et toute récompense continue bornée $\phi$, l’espérance de la pression converge vers $\inf_m\{\alpha V_{\beta\phi}(m)+S(m)\}$, et la pression converge en probabilité vers la même valeur. L’infimum porte sur les fonctions mesurables croissantes au sens large de $[0,1]$ dans $[0,1]$. Le terme entropique $S$ tient compte de la géométrie sphérique. La mesure sur la sphère est de masse un. Pour une récompense constante $c$, le produit des poids vaut ainsi $e^{M\beta c}$ en chaque point et la pression limite vaut $\alpha\beta c$. L’énergie libre physique par coordonnée vaut la pression multipliée par $-1/\beta$. [M4, p. 1, théorème 1 et p. 2, contrôle du potentiel constant]. [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-free-energy-of-the-spherical-random-perceptron-September-24-2026/The-free-energy-of-the-spherical-random-perceptron-September-24-2026.pdf)

## Quel renseignement un poids peut-il donner sur les deux cercles du cycle 32 ?

**Fait du laboratoire.** Chacun des deux cercles U et S admet 20 mots de six lampes avant l’ajout de huit clauses. Les huit nombres de mots que chaque clause élimine et les 28 nombres de mots éliminés par chaque paire sont identiques dans les deux cas. Seules les clauses 6, 7 et 8 peuvent être violées toutes les trois. Leur intersection contient un mot dans U et aucun dans S. [Rapport du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md) · [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Détail des deux cercles]]

**Opération empruntée à la preuve.** Pour comparer deux potentiels, M1 retire une ligne puis rétablit son facteur dans la mesure pondérée [M1, p. 39, preuve du lemme 8.1]. Sur un cercle fini, prenons un facteur $t$ pour une clause violée et $1$ pour une clause satisfaite, avec $0<t<1$. Si $K(x)$ compte les violations du mot $x$, le produit des huit facteurs vaut $t^{K(x)}$. Sa moyenne $Q(t)$ sur les 20 mots est un polynôme. On le prolonge à $t=0$ par son terme constant, la proportion de mots qui satisfont tout. Cette identité algébrique s’applique aux clauses déterministes. L’estimation gaussienne d’erreur du lemme exige, elle, une ligne fraîche indépendante.

**Calcul reproduit.** L’énumération des mots donne les effectifs suivants. La dernière colonne garde les clauses violées avec un demi-poids chacune. [Oracle du cycle](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

| Cercle | 0 violation | 1 violation | 2 violations | 3 violations | $Q(1/2)$ |
|---|---:|---:|---:|---:|---:|
| U | 0 | 12 | 7 | 1 | $63/160$ |
| S | 1 | 9 | 10 | 0 | $64/160$ |

**Inférence de transfert.** En écrivant chaque facteur sous la forme $1+(t-1)\mathbf 1_{\text{violation}}$, on obtient sur les deux témoins

$$20Q(t)=20+29(t-1)+10(t-1)^2+T(t-1)^3.$$

Les coefficients 29 et 10 sont les sommes des comptes individuels et par paires. Le coefficient $T$ compte l’intersection du seul trio possible. Un seul comptage pondéré exact à $t=1/2$, si on en dispose, retrouve donc $T$. Les deux valeurs du tableau donnent respectivement $1$ et $0$. C’est une autre manière de lire le renseignement qui tranche le cycle. Le calcul effectué ici énumère les mots. Sur une grande instance, il resterait à produire ce comptage pondéré à un coût compétitif avec le test direct du trio. Une formule pour la limite d’une pression moyenne ne donne ni cette valeur rationnelle pour un cercle prescrit ni une précision finie qui distingue les deux cas.

## Verdict et portée des vérifications

**Verdict.** Le produit de poids fournit un contrôle exact du renseignement d’ordre trois dans les deux témoins du cycle 32. Les seuils et les exposants des perceptrons portent sur une autre distribution d’instances et ne renforcent pas le verdict de complexité du laboratoire.

Lecture ciblée des quatre textes paginés, vérification visuelle des quatre théorèmes principaux et de la preuve du lemme 8.1 de M1, puis contre-lecture des hypothèses, des signes et de l’ordre des limites. Les deux histogrammes et leurs évaluations à $1/2$ ont été recalculés à partir des clauses avec des fractions exactes. Pour M2, l’exécution des 24 contrôles du certificat est rapportée dans le manuscrit [M2, p. 121–122, §12.7]. Elle n’a pas été reproduite ici. Aucun des quatre titres n’a été retrouvé dans l’index Lean fourni. Cette vérification ciblée a été menée par un seul lecteur et ne constitue pas un audit indépendant des preuves.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 43–45](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/The-free-energy-of-the-Ising-random-perceptron-September-24-2026.pdf#page=43), [M2, p. 122–124](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026.pdf#page=122), [M3, p. 39–40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026.pdf#page=39), [M4, p. 28–30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-free-energy-of-the-spherical-random-perceptron-September-24-2026/The-free-energy-of-the-spherical-random-perceptron-September-24-2026.pdf#page=28), à la révision `3344da59`, et les passages qui emploient ces travaux. Les pages indiquées dans le tableau sont celles des emplois.

[Liste complète des 38 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-222-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Hong-Bin Chen, Victor Issa et Jean-Christophe Mourrat, [*Free energy of non-convex multi-species spin glasses with centered Ising spins*](<https://arxiv.org/abs/2606.16636v1>) | 2026 | M1, p. 8, réf. [7]. La convexité le long des chemins donne, après changement de signe, la concavité du terme de champ. | à verser |
| Dmitry Panchenko, [*The Parisi ultrametricity conjecture*](<https://doi.org/10.4007/annals.2013.177.1.8>) | 2013 | M1, p. 12, réf. [22]. La duplication impose l’ultramétricité du tableau des recouvrements. | à verser |
| OpenAI, [*The free energy of the spherical random perceptron*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-free-energy-of-the-spherical-random-perceptron-September-24-2026/The-free-energy-of-the-spherical-random-perceptron-September-24-2026.pdf>) | 2026 | M1, p. 3, réf. [20]. Le compagnon sphérique fournit le modèle de la comparaison par restauration de deux lignes. | [[3 - Veille OpenAI Math/openai-math-222\|Fiche 222]] |
| W.-K. Chen, [*The Aizenman–Sims–Starr scheme and Parisi formula for mixed p-spin spherical models*](<https://doi.org/10.1214/EJP.v18-2580>) | 2013 | M2, p. 36, réf. [8]. La comparaison de cavité sur la sphère est adaptée aux lignes du perceptron. | à verser |
| V. A. Marchenko et L. A. Pastur, [*Distribution of eigenvalues for some sets of random matrices*](<https://doi.org/10.1070/SM1967v001n04ABEH001994>) | 1967 | M2, p. 66, réf. [15]. La loi des valeurs propres de covariance d’une matrice gaussienne fixe la limite spectrale. | à verser |
| Michael Aizenman, Robert Sims et Shannon L. Starr, [*Extended variational principle for the Sherrington–Kirkpatrick spin-glass model*](<https://doi.org/10.1103/PhysRevB.68.214403>) | 2003 | M1, p. 32, réf. [2]. L’ajout de coordonnées en nombre fini donne la borne de cavité. M2, p. 36, réf. [1]. La comparaison entre deux dimensions utilise le schéma de cavité par blocs. M3, p. 17, réf. [2]. La méthode de cavité compare deux descriptions des coordonnées de spins ajoutées. | à verser |
| F. vom Ende et G. Dirr, [*The d-majorization polytope*](<https://arxiv.org/abs/1911.01061v5>) | 2022 | M3, p. 28, réf. [30]. La majoration relativement aux proportions de blocs décrit les allocations admissibles. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-222/README.md`](../../../fiches/openai-math-222/README.md)
