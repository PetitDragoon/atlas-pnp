---
aliases:
  - "Famille 085 · Le gradient des moyennes maximales sur des disques centrés"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-085/README.md"
---

# Famille 085 · Le gradient des moyennes maximales sur des disques centrés

Statut — Appui ciblé au calcul de compensation de CYC-0039  
Relevé — 2026-11-28  
Mots-clés — gradient faible, disques centrés, moyennes signées, compensation entre classes, Gap-MCSP  
Concepts — borne, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 23)

## Questions et réponses

**Comment borner la variation de la plus grande moyenne sur des disques quand le meilleur rayon change avec le centre ?** On traite d’abord les moyennes signées sur une bande de rayons, avec une borne indépendante de la bande. Pour une fonction réelle intégrable sur le plan dont les dérivées premières sont intégrables, la preuve borne l’intégrale du gradient de l’enveloppe maximale par celle du gradient initial, à une constante absolue près.

**Combien de masse absolue le panel à 49 entrées perd-il lorsqu’on compense les scores de signes contraires ?** Les masses positive et négative valent 3 488 et 96. En retirant 96 de chaque côté, la masse absolue tombe de 3 584 à 3 392, soit une baisse de 3/56.

**Quand cette compensation ne procure-t-elle aucun gain ?** Si les scores d’un groupe sont tous du même signe, la plus petite masse de signe vaut zéro. Les 114 classes fortes du contrôle à quatre entrées ont justement des scores positifs ou nuls.

## En mots simples

À chaque point, on regarde jusqu’où monte la moyenne de la valeur absolue de la fonction quand le rayon du disque varie. Même sur une plage limitée de rayons, déplacer le centre peut changer le meilleur choix. On commence avec des moyennes qui gardent leur signe et avec une plage de rayons limitée. On peut alors soustraire la moyenne locale et isoler la contribution des petits disques. Cette étape garantit que toute la variation est portée par un gradient intégrable.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — analyse
- **Transformation** — Contrôler uniformément des bandes de rayons pour les moyennes signées, puis localiser l’estimation avant de passer à tous les rayons.
- **Sphère d’accueil** — analyse
- **Outil** — Soustraction d’une moyenne locale dans l’estimation signée pour isoler les petits rayons. — ancrage : « Le signe permet ensuite de soustraire une moyenne locale pour traiter les petits rayons autour d’un ensemble de mesure nulle. »
- **Hypothèse qui rend l’outil applicable** — L’entrée réelle et toutes ses dérivées faibles du premier ordre sont intégrables sur le plan. — ancrage : « L’hypothèse exige que $f$ et ses dérivées faibles du premier ordre soient intégrables sur tout le plan. »
- **Forme d’obstacle levé** — Il fallait exclure que la variation de l’enveloppe se concentre sur un ensemble de mesure nulle. — ancrage : « Cette étape montre que la dérivée de $Mf$ n’a aucune partie singulière. »
- **Ce que l’outil ne donne pas** — L’argument donne une constante absolue sans en déterminer la meilleure valeur.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le lemme 3.1 du manuscrit permet de vérifier combien de poids positif et négatif s’annule dans le panel à 49 entrées du cycle 39. Il faut connaître les poids des deux signes pour faire ce calcul. Leur répartition dans les classes encore inexplorées reste ouverte.

## Ce que démontre le manuscrit

En chaque point du plan, on calcule la moyenne de $|f|$ sur un disque centré en ce point, puis on prend la borne supérieure sur tous les rayons strictement positifs. La fonction ainsi obtenue est $Mf$. Le rayon qui donne la meilleure moyenne peut changer d’un point à l’autre. Le théorème porte sur la variation spatiale de cette enveloppe.

Il existe une constante absolue finie $C$ telle que, pour toute fonction réelle $f\in W^{1,1}(\mathbb R^2)$, on a $Mf\in W^{1,1}_{\mathrm{loc}}(\mathbb R^2)$ et $\int_{\mathbb R^2}|\nabla Mf|\le C\int_{\mathbb R^2}|\nabla f|$. L’hypothèse exige que $f$ et ses dérivées faibles du premier ordre soient intégrables sur tout le plan. Le gradient faible de $Mf$ est lui aussi globalement intégrable, tandis que l’intégrale de $Mf$ peut être infinie, même pour une entrée lisse positive ou nulle à support compact. Le théorème couvre les fonctions sans symétrie radiale et laisse ouverte la valeur optimale de $C$. Son entrée est une fonction du plan, sans paramètre de taille en bits. [M1, p. 1, théorème 1.1 et commentaire. Manuscrit unique de la famille, OpenAI, 26 septembre 2026.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf)

La démonstration commence par les moyennes **signées** d’une fonction réelle lisse $g$ à support compact. Pour tous $0<a\le b<\infty$ tels que $b/a=2^m$, avec $m$ entier positif ou nul, le gradient de l’enveloppe de ces moyennes sur $a\le r\le b$ satisfait la même borne, uniformément en $a,b,m$. Les rayons parcourent tout l’intervalle. Le signe permet ensuite de soustraire une moyenne locale pour traiter les petits rayons autour d’un ensemble de mesure nulle. Cette étape montre que la dérivée de $Mf$ n’a aucune partie singulière. [M1, p. 2, proposition 1.2, et p. 36–39, lemme 6.1 et fin de la preuve du théorème 1.1.]

## Le lemme qui s’applique au comptage

**Dans le manuscrit.** Deux mesures positives finies de masses $P$ et $N$ portent des contributions de signes opposés. Le lemme 3.1 prélève dans chacune la masse $d=\min(P,N)$. La différence des deux prélèvements a une masse totale nulle. Le reste a un seul signe et une masse signée $P-N$. La preuve prélève une proportion constante dans chaque mesure, avec un prélèvement nul du côté de masse nulle. Le lemme 3.2 recommence sur les restes pondérés aux niveaux successifs d’une grille. Il distingue ainsi la compensation qui s’est déjà produite à l’échelle fine de celle qui devient possible au regroupement. [M1, p. 19, lemmes 3.1–3.2, et p. 20, équations (3.10)–(3.11).]

**Dans le laboratoire.** Pour un triple d’entrées fixé, le cycle 39 compte les basculements qui font passer le coût minimal d’une fonction booléenne de $M$ à $M+1$ portes. Chaque classe retenue reçoit un score signé. Une première compensation a lieu entre contributions à l’intérieur de la classe. Les scores qui en résultent peuvent ensuite se compenser entre classes. À $n=M=49$, le panel étudié comprend 60 types forts positifs et 12 forts négatifs, de même multiplicité $m$. Les scores bruts cumulés par unité de multiplicité valent respectivement $3\,488$ et $-96$. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0039/spec.md) · [Rapport et définition des scores](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0039.md) · [Sortie chiffrée](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt)

**Transfert et test.** Sur l’ensemble fini des classes, placer à chaque classe une masse égale à la valeur absolue de son score, dans la mesure positive ou négative selon son signe. L’opération du lemme 3.1 s’applique telle quelle à ces poids. Avec $P=3\,488$ et $N=96$, elle retire $96$ de chaque côté. La somme des valeurs absolues passe de $3\,584$ à $3\,392$, soit une baisse de $192/3\,584=3/56$. Pour retrouver les unités du laboratoire, on multiplie par $m/(8V_{49})$, où $V_{49}$ compte toutes les fonctions distinctes de 49 entrées réalisables avec au plus 49 portes. La baisse vaut donc $24m/V_{49}$ et le solde du panel $424m/V_{49}$. Les $2\,688$ unités brutes déjà annulées entre positions d’une même classe sont exclues de ce second calcul. [Données des deux étapes](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt)

**Limite.** Le lemme explique le calcul une fois les scores connus. Si toutes les classes d’un groupe ont le même signe, $\min(P,N)=0$ et il n’offre aucun gain. C’est précisément le cas du contrôle à quatre entrées du cycle 39, où les 114 classes fortes ont un score positif ou nul. Appliquer la borne géométrique de M1 au reste demanderait en outre une représentation de ces scores par des gradients de moyennes sur disques et une estimation de leur variation dans la normalisation du cycle. Les pièces examinées ne donnent pas cette représentation. [Contrôle à quatre entrées et bilan sur le reste](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0039.md)

## Contrôles et portée

Lecture ciblée du PDF de 45 pages et de son texte paginé. Les pages PDF 1, 2, 19 et 20 ont été contrôlées en image à 200 ppp. La contre-lecture a porté sur la valeur absolue de l’entrée dans le théorème, son absence dans la proposition signée, le cas $a=b$ et les masses nulles du lemme 3.1. Le recalcul sur les colonnes archivées vérifie la compensation aux deux niveaux. L’énumération des circuits et la preuve analytique complète n’ont pas été reproduites. L’index Lean officiel désigne la déclaration de bande finie signée « OAI.SignedDisk.CenteredDiskEndpoint.main_signed_finite_band ». Cette lecture de l’index ne vérifie ni une compilation ni une formalisation intégrale du théorème 1.1. La contre-lecture a été faite par le même lecteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages de preuve qui y renvoient. [M1, p. 43–45](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=43).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Piotr Hajłasz et Jan Malý, *[On approximate differentiability of the maximal function](<https://sites.pitt.edu/~hajlasz/OriginalPublications/HajlaszM-Approximate-PAMS-138-2010-165-174.pdf>)* | 2010 | [P. 32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=32) et 37 : contact au rayon optimal et troncature des petits rayons pour séparer les parties locales de la dérivée. | à verser |
| Ondřej Kurka, *[On the variation of the Hardy–Littlewood maximal function](<https://www.acadsci.fi/mathematica/Vol40/vol40pp109-133.pdf>)* | 2015 | [P. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=4) et 37 : budgets d’oscillation à plusieurs échelles et régularité des troncatures qui écartent les petits rayons. | à verser |
| Olli Saari, *[Poincaré inequalities for the maximal function](<https://journals.sns.it/index.php/annaliscienze/article/view/654>)* | 2019 | [P. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=5) et 37 : soustraction d’une moyenne locale dans la séparation entre petits et grands rayons. | à verser |
| Juha Kinnunen, *[The Hardy–Littlewood maximal function of a Sobolev function](<https://link.springer.com/article/10.1007/BF02773636>)* | 1997 | [P. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=5), 17 et 37 : inégalité maximale forte au-dessus de l’exposant un, appliquée en particulier à l’exposant trois demis. | à verser |
| Elias M. Stein, *[Singular Integrals and Differentiability Properties of Functions](<https://www.jstor.org/stable/j.ctt1bpmb07>)* | 1970 | [P. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=5) : référence générale pour la même inégalité maximale forte. | à verser |
| Hannes Luiro, *[The variation of the maximal function of a radial function](<https://doi.org/10.4310/ARKIV.2018.v56.n1.a9>)* | 2018 | [P. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=3) et 7 : identités de variation d’une boule optimale, redérivées pour les moyennes centrées signées. | à verser |
| Julian Weigt, *[Variation of the dyadic maximal function](<https://academic.oup.com/imrn/article-abstract/2023/4/3576/6548204>)* | 2023 | [P. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=2) : précédent dyadique des moyennes signées qui autorisent la soustraction locale. | à verser |
| Julian Weigt, *[The variation of the uncentered maximal operator with respect to cubes](<https://ems.press/journals/jems/articles/14298441>)* | 2025 | [P. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=2) : précédent des moyennes signées sur des cubes non centrés. | à verser |
| Lawrence C. Evans et Ronald F. Gariepy, *Measure Theory and Fine Properties of Functions* (ISBN 9781482242386) | 2015 | [P. 39–40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=39) : formule de coaire pour le corollaire sur les périmètres et calcul des dérivées faibles. | à verser |
| John K. Hunter, *[Notes on partial differential equations](<https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf>)* | 2014 | [P. 40–41](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=40) : règles de dérivation des produits et des composées et différentiabilité presque partout. | à verser |
| Leon Simon, *[Introduction to geometric measure theory](<https://math.stanford.edu/~lms/ntu-gmt-text.pdf>)* | 2018 | [P. 42–43](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=42) : représentation des mesures, variation et régularité intérieure pour identifier le gradient faible. | à verser |
| Panu Lahti et Julian Weigt, *[The centered maximal operator removes the non-concave Cantor part from the gradient](<https://arxiv.org/abs/2510.01936>)* | 2025 | [P. 39](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf#page=39) : seconde déduction explicitement proposée par les auteurs une fois établie la variation locale bornée. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-085/README.md`](../../../fiches/openai-math-085/README.md)
