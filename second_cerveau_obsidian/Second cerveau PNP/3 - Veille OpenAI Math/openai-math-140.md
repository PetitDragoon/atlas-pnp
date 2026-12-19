---
aliases:
  - "Famille 140 · Combien de mesures faut-il quand on ne peut pas garder les équations ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-140/README.md"
---

# Famille 140 · Combien de mesures faut-il quand on ne peut pas garder les équations ?

Statut — Appui méthodologique à la comparaison de deux probabilités de collision dans CYC-0017. La fréquence recherchée dans la boule entière reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — régression gaussienne sans bruit, mémoire en bits, répliques conditionnelles, collisions d’empreintes  
Concepts — borne, modele, uniforme, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 28)

## Questions et réponses

**Combien de mesures exactes faut-il pour retrouver une direction avec précision si on ne peut garder que peu de bits entre deux mesures ?** Chaque mesure donne une projection exacte, mais la lecture se fait en un seul passage. Pour une direction uniforme et une mémoire au plus proportionnelle au carré de la dimension, le nombre de mesures nécessaires croît au moins comme la dimension multipliée par le logarithme de l’inverse de la précision, au seuil de succès du premier manuscrit.

**Quelle ressource limite la régression gaussienne sans bruit en un seul passage ?** Chaque ligne gaussienne et son produit scalaire exact sont accessibles pendant l’étape, mais seuls M bits de mémoire passent à la suivante. Sans cette restriction d lignes indépendantes déterminent presque sûrement le vecteur.

**Pourquoi les collisions de deux empreintes conditionnées à la même fonction majorent-elles les collisions globales ?** Pour chaque profil y, la fréquence globale est la moyenne de q_F(y). La moyenne des carrés de q_F(y) majore le carré de cette moyenne. Sommer sur y donne la comparaison.

## En mots simples

Des mesures exactes prises dans des directions différentes finissent par déterminer un vecteur. La difficulté vient de ce qu’on doit oublier presque tout le détail de chaque mesure avant de lire la suivante. Pour mesurer ce que la mémoire a conservé, on tire plusieurs directions possibles compatibles avec les mêmes observations. Plus la direction finale doit être précise, plus il faut de mesures pour la retrouver avec la probabilité demandée.

## Ce qui a débloqué

- **Familles** — probabilités, géométrisation
- **Sphère de départ** — information
- **Transformation** — Étudier la masse des régions de succès sur la sphère et comparer les signaux compatibles avec un même bloc de mesures.
- **Sphère d’accueil** — probabilités
- **Outil** — Tirer des répliques conditionnellement indépendantes pour un seul et même bloc de données (M2). — ancrage : « La preuve tire plusieurs signaux indépendamment selon leur loi conditionnelle **pour les mêmes données** $(A,AS)$. »
- **Hypothèse qui rend l’outil applicable** — La limite de mémoire porte sur les bits transmis d’une mesure à la suivante dans une lecture ordonnée en un passage. — ancrage : « Ici, le calcul sur la mesure en cours est libre, mais seuls $M$ bits passent à la mesure suivante. L’algorithme lit les lignes une seule fois, dans l’ordre imposé. »
- **Forme d’obstacle levé** — Borner la masse des petites régions où une sortie serait suffisamment précise, jusque dans les blocs antérieurs (M1). — ancrage : « La preuve part des petites régions où la sortie finale réussit et borne leur masse en remontant les blocs d’observations. »
- **Ce que l’outil ne donne pas** — Partager une donnée entre deux tirages ne détermine pas les fréquences des profils dans toute la population discrète.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le problème commun aux six manuscrits

Un vecteur unitaire inconnu $S$ possède $d$ coordonnées réelles. Chaque mesure fournit une nouvelle ligne gaussienne standard $X$, indépendante des précédentes et de $S$, ainsi que le produit scalaire exact $\langle X,S\rangle$. Si l’on garde toutes les données, $d$ lignes déterminent presque sûrement le vecteur. Ici, le calcul sur la mesure en cours est libre, mais seuls $M$ bits passent à la mesure suivante. L’algorithme lit les lignes une seule fois, dans l’ordre imposé. Il peut s’arrêter avant l’horizon déterministe $T$. Sa sortie utilise l’état final, l’indice d’arrêt et de l’aléa frais. L’erreur est l’angle entre la sortie et $S$. [M1, p. 2–3, définition 1.1 et théorème 1.2] [M6, p. 1–2, introduction et définition 1.1].

### Ce qu’établit chaque manuscrit

**M1 · La mémoire et la précision.** Pour tout $A>0$ fixé, il existe $c_A>0$ et $d_A$ tels que, pour tout $d\ge d_A$, tout budget entier $0\le M\le Ad^2$ et toute précision $0<\epsilon\le1/10$, réussir avec probabilité au moins $2/3$ sur la sphère uniforme impose $T\ge c_A d\ln(1/\epsilon)$. La preuve part des petites régions où la sortie finale réussit et borne leur masse en remontant les blocs d’observations. Pour une suite $M(d)=o(d^2)$, la constante multiplicative peut être absolue. [M1, p. 3, théorème 1.2 et corollaire 1.3] [M1, p. 5, §1.3]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Memory-and-precision-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf)

**M2 · Ce qu’un message révèle encore après une projection indépendante.** En dimension assez grande, posons $k=2\lfloor d/16\rfloor$ et $t=k+1$. La loi de $S$ a une densité au plus $L$ relativement à la sphère uniforme. Un message fini $W$ est tiré à partir du bloc $(A,AS)$ de $k$ lignes. Une matrice gaussienne $B$ de $4k$ lignes indépendante de toute cette expérience est réservée à l’analyste. L’information mutuelle conditionnelle, en nats, satisfait $I(S;W\mid B,BS)\le H(W)/t+Cd+C\ln(2+\ln L)$, où $H$ désigne l’entropie et $C$ est absolue. La preuve tire plusieurs signaux indépendamment selon leur loi conditionnelle **pour les mêmes données** $(A,AS)$. Une fois ces données oubliées, les signaux restent corrélés. [M2, p. 3, théorème 1.1] [M2, p. 12, lemme 3.1 et paragraphe suivant]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Posterior-replicas-and-conditional-information-in-Gaussian-regression-September-27-2026/paper.pdf)

**M3 · Le coût de localiser le signal.** Pour $n=d-1$ assez grand, $Z$ est uniforme en volume dans le cube centré de côté $1/\sqrt n$ et $S=(Z,\sqrt{1-\|Z\|^2})$. Chaque bloc contient $\lfloor n/16\rfloor$ lignes. Pour tout $A>0$ fixé et tout nombre entier $t\ge0$ de blocs, si chaque message a au plus $\exp(Ad^2)$ valeurs, on peut révéler après chaque message une cellule dyadique contenant $Z$, emboîtée dans la précédente. L’historique $\Pi_t$ comprenant **tous** les messages et ces cellules satisfait encore $I(Z;\Pi_t)\le C_A dt$. La preuve paie le coût de nommer chaque cellule en le comparant à l’information acquise en localisant $Z$ à cette profondeur. La loi considérée ici est l’image du volume du cube. [M3, p. 9–10, §3 et théorème 3.2]. [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Localization-costs-and-information-growth-for-exact-Gaussian-observations-September-27-2026/paper.pdf)

**M4 · Trois preuves géométriques.** Le manuscrit contrôle successivement les moments des densités projetées, la domination des mesures par des sommes positives de mesures de calottes, puis un potentiel de Riesz à décalage fixé. La première voie donne, pour tout $d\ge d_0$, tout budget entier $M\ge0$ et tout $0<\epsilon\le1/10$, sous succès moyen d’au moins $2/3$ sur la sphère, la borne $T\ge c\,d\ln(1/\epsilon)/(1+M/d^2)$ avec $c,d_0$ absolus. Elle rend ainsi explicite la dépendance en $A$ de l’échelle retrouvée dans M1, en prenant $M\le Ad^2$. [M4, p. 3–4, §1.2] [M4, p. 7, théorème 2.4 et corollaire 2.5]. [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Projection-moments-positive-cap-domination-and-Riesz-estimates-on-the-sphere-September-27-2026/paper.pdf)

**M5 · Remplacer les lignes déjà utilisées.** Pour $d$ assez grand, $S$ uniforme sur la sphère, $m=\lfloor d/10\rfloor$ et $\ell=\lfloor d/2\rfloor$, un message dénombrable $W$ d’entropie au plus $d^2$ nats peut dépendre arbitrairement de $S$ et d’une matrice gaussienne $A$ de $m$ lignes indépendante de $S$. Si $C$ apporte $\ell-m$ lignes indépendantes de $(S,A,W)$ et si $G$ apporte $\ell$ lignes indépendantes de $(S,W)$, alors
$$
I(S;W\mid G,GS)\ \le\ I(S;W\mid A,C,AS,CS)+Kd
$$
avec $K$ absolue. Le remplacement coûte donc au plus $Kd$ en information résiduelle supplémentaire. L’application à $M(d)=o(d^2)$ donne l’échelle $d\ln(1/\epsilon)$ dès un succès moyen de $3/5$. [M5, p. 2 et p. 14, théorème 4.1] [M5, p. 45–46, théorème 8.4]. [Manuscrit M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Replacing-Gaussian-observations-in-memory-constrained-inference-September-27-2026/paper.pdf)

**M6 · La sphère qui subsiste après un bloc.** Lorsqu’un point est uniforme sur une sphère affine de dimension linéaire $D$, observer exactement $b<D$ lignes gaussiennes indépendantes, avec $b\ge1$, laisse, conditionnellement aux données, une direction uniforme dans un espace de dimension $D-b$. En suivant le rayon et la dimension de cette sphère résiduelle, les auteurs obtiennent $T\ge 2^{-16}d\log_2(1/\epsilon)$ pour $M(d)=o(d^2)$ et un succès moyen d’au moins $2/3$ sur la sphère uniforme. Le seuil de dimension dépend seulement de la suite de mémoires, uniformément en $0<\epsilon\le1/10$. [M6, p. 2, théorème 1.2] [M6, p. 7–8, lemme 2.4]. [Manuscrit M6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Subsphere-methods-for-memory-sample-lower-bounds-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf)

**Dépendances de preuve.** M3 identifie deux emprunts précis. Sa section 11 utilise l’identité de mesure de M2 pour plusieurs signaux donnant les mêmes observations [M2, théorème 3.3]. Sa section 12 utilise l’estimation de moment de M5 à échelle positive [M5, théorème 3.1], avant un passage local à la limite des observations exactes. La preuve dyadique du théorème 3.2 de M3 se lit sans ces deux emprunts. M2 présente son argument à plusieurs répliques comme complémentaire de la remontée de M1 et de la comparaison à deux signaux de M5. [M3, p. 5, §1.2] [M3, p. 82, théorème 12.4] [M2, p. 3, introduction].

## Où les répliques rejoignent le cycle 17

**Fait du laboratoire.** CYC-0017 cherche la probabilité que deux fonctions booléennes distinctement comptées dans la boule de circuits, tirées uniformément et indépendamment avec remise, aient le même mot de $k$ coefficients cubiques. Pour une fonction $F$ fixée, appelons $q_F(y)$ la fréquence du mot $y$ quand on translate l’origine des entrées restantes. L’invariance de la boule par translation donne la fréquence globale $p_y=\mathbb E_F q_F(y)$. [Énoncé de CYC-0017](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Démonstration, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

**Inférence de transfert.** Le rééchantillonnage conditionnel de M2 donne une façon de rejouer l’étape de comparaison du cycle. À la place des données gaussiennes partagées, on fixe $F$ et l’on tire deux origines indépendantes. La probabilité de collision vaut alors $\sum_y q_F(y)^2$. Tirer à nouveau aussi la fonction pour la seconde empreinte donne $\sum_y p_y^2$. En moyennant la première expérience, la différence vaut exactement $\sum_y\operatorname{Var}_F(q_F(y))\ge0$. On retrouve ainsi le sens de la majoration du cycle et le terme perdu quand on identifie les deux tirages. Cette identité discrète utilise la construction des répliques. La borne d’information de M2, elle, suppose des projections gaussiennes et une densité sphérique contrôlée.

**Calcul sur le témoin des agents.** Pour $F_w(x_1,x_2,z)=x_1x_2(w\cdot z)$ sur le corps binaire, $w$ est uniforme sur 50 bits et les $k=25$ coefficients observés sont les 25 premiers bits de $w$, quelle que soit l’origine. Avec le même $w$, la collision vaut $1$. Avec deux $w$ indépendants, elle vaut $2^{-25}=1/33\,554\,432$. Après la normalisation du cycle $X=2^{25}\Pr(\mathrm{collision})-1$, on obtient respectivement $33\,554\,431$ et $0$. L’écart est donc possible à l’intérieur du budget de 104 portes, sur la sous-famille spécifiée. Sa pondération dans la boule entière et les fréquences des autres profils restent nécessaires pour décider C-169. [Témoin des agents](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-contradiction.md) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Verdict.** La famille appuie une étape déjà démontrée de CYC-0017 en expliquant quelles collisions un tirage à donnée partagée majore. Le seuil de collision demandé pour tous les budgets du calendrier et la question P contre NP restent ouverts.

## Contrôles et portée

Lecture ciblée des six textes paginés et des passages cités, dans la révision publique `3344da59991ed94f9ba711217b29c1d760badfa6`. Les nombres de pages des PDF et des extractions concordent, respectivement 42, 60, 93, 29, 52 et 25. Les pages de formules relues sur rendu à 200 dpi sont M1 p. 3, M2 p. 3 et 12, M3 p. 10, M4 p. 7, M5 p. 14 et M6 p. 2. La contre-lecture a porté sur les quantificateurs de mémoire, la mesure uniforme pertinente, le sens du remplacement dans M5, les seuils de succès et la base du logarithme dans M6. Le calcul discret a été refait sur le témoin décrit ci-dessus.

L’index officiel Lean répertorie notamment les déclarations `OAI.MemoryPrecision.main`, `OAI.PosteriorReplicas.source_main` et `OAI.ProjectionMoments.main`. Ce relevé porte sur les noms déclarés dans l’index. La portée des preuves Lean et leur compilation n’ont pas été reproduites ici. La vérification de lecture est celle d’un seul lecteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des six manuscrits et les passages où les auteurs emploient ces travaux. [M1, p. 40–42](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Memory-and-precision-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf#page=40) · [M2, p. 58–60](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Posterior-replicas-and-conditional-information-in-Gaussian-regression-September-27-2026/paper.pdf#page=58) · [M3, p. 92–93](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Localization-costs-and-information-growth-for-exact-Gaussian-observations-September-27-2026/paper.pdf#page=92) · [M4, p. 28–29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Projection-moments-positive-cap-domination-and-Riesz-estimates-on-the-sphere-September-27-2026/paper.pdf#page=28) · [M5, p. 51–52](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Replacing-Gaussian-observations-in-memory-constrained-inference-September-27-2026/paper.pdf#page=51) · [M6, p. 24–25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Subsphere-methods-for-memory-sample-lower-bounds-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf#page=24).

La [liste complète des 32 travaux](../../../laboratoire/02_LITERATURE/openai-math-140-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Vatsal Sharan, Aaron Sidford et Gregory Valiant, *Memory-sample tradeoffs for linear regression with small error* | 2019 | M1, p. 5–8, M3, p. 11, M4, p. 16, M5, p. 10, et M6, p. 17. Développer un moment en copies indépendantes puis orthogonaliser les différences. Les estimations pour les observations exactes sont établies dans les manuscrits. | à verser |
| Tim Austin, *Multi-variate correlation and mixtures of product measures* | 2020 | M2, p. 11 et 47, M3, p. 8 et 65, et M5, p. 6. Les règles de chaîne conditionnelles décomposent l’entropie relative et la corrélation totale sur des espaces généraux. | à verser |
| Marc Lelarge et Léo Miolane, *Fundamental limits of symmetric low-rank matrix estimation* | 2019 | M2, p. 12. L’identité de rééchantillonnage conserve la loi du couple signal–message lors du tirage d’une réplique. | à verser |
| Peter Frankl et Hiroshi Maehara, *Some geometric applications of the beta distribution* | 1990 | M2, p. 13, M4, p. 5, et M6, p. 6. La loi bêta des longueurs projetées décrit comment se répartit une direction uniforme. | à verser |
| OpenAI, *Posterior replicas and conditional information in Gaussian regression* | 2026 | M3, p. 71. Le théorème 3.3 de M2 fournit la mesure de référence à étiquettes égales employée à deux nombres de lignes. | [Famille 140, manuscrits](#ce-quétablit-chaque-manuscrit) |
| OpenAI, *Replacing Gaussian observations in memory-constrained inference* | 2026 | M3, p. 82. Le théorème 3.1 de M5 fournit le moment mixte à échelle positive avant la limite vers les observations exactes. | [Famille 140, manuscrits](#ce-quétablit-chaque-manuscrit) |
| Boris Rubin, *On the Blaschke–Petkantschin formula and Drury’s identity* | 2018 | M6, p. 10. Le changement de variables sur les sous-espaces donne la loi de directions ayant un sous-espace commun. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-140/README.md`](../../../fiches/openai-math-140/README.md)
