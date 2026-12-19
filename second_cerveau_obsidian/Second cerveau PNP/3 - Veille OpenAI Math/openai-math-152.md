---
aliases:
  - "Famille 152 · Une dynamique d’entropie nulle sans modèle lisse à volume positif"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-152/README.md"
---

# Famille 152 · Une dynamique d’entropie nulle sans modèle lisse à volume positif

Statut — Appui conditionnel à l’estimation des fréquences du cycle CYC-0017

Relevé — 2026-11-28

Mots-clés — entropie de Kolmogorov–Sinaï, densité lisse, raccordement d’orbites, variation totale, profil cubique

Concepts — modele, borne, comptage, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 30)

## Questions et réponses

**Comment montrer qu’un système d’entropie nulle ne peut être représenté par un mouvement lisse préservant un volume strictement positif ?** Un tel mouvement permettrait de raccorder le passé d’un point au futur d’un autre avec une fréquence élevée. Le manuscrit construit un système d’entropie nulle dont les blocs rendent ces raccords trop rares. Ce système exclut en toute dimension finie une représentation lisse préservant une densité lisse strictement positive.

**Quelle précision en variation totale peut-on garantir en moyennant q vecteurs de probabilité indépendants ?** Sur A issues, avec la même moyenne p, le lemme donne une erreur moyenne au plus (1/2)√(A/q). Les coordonnées d’un même vecteur peuvent être dépendantes.

**Quelle loi d’échantillonnage faudrait-il réaliser pour appliquer ce contrôle aux profils cubiques ?** Il faut échantillonner uniformément les fonctions distinctes dans la boule de complexité. Un tirage uniforme de descriptions de circuits peut surreprésenter les fonctions ayant de nombreuses descriptions.

## En mots simples

On cherche à raccorder le passé d’une trajectoire au futur d’une autre. Dans un modèle lisse, deux points tirés dans une même petite région permettent presque toujours ce raccord. Le système construit impose aux étiquettes des trajectoires des relations que deux tirages indépendants satisfont trop rarement. Les deux fréquences sont incompatibles, même si on augmente la dimension du modèle.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — équations et dynamique
- **Transformation** — On compare la fréquence des raccords dans un modèle lisse à la fréquence permise par les étiquettes d’un système de mots.
- **Sphère d’accueil** — information
- **Outil** — Construire des mots dont les étiquettes imposent des tests d’orthogonalité. — ancrage : « Le système construit assemble des mots en blocs reconnaissables, avec des relations d’orthogonalité entre certaines paires d’étiquettes. »
- **Hypothèse qui rend l’outil applicable** — Dans un modèle lisse de dimension positive, les deux points sont tirés indépendamment dans la même cellule choisie suivant son volume. — ancrage : « Dans un modèle lisse de dimension positive, pour toute tolérance $\eta>0$ et tout $k$ assez grand, on tire une cellule avec son poids en volume, puis deux points indépendants dans cette cellule. »
- **Forme d’obstacle levé** — Comparer, sous la même loi, le taux de raccordement exigé par la régularité et celui autorisé par le système construit. — ancrage : « La proportion moyenne de tests réussis est alors au plus $0{,}62$. Or un raccordement lisse imposerait, pour la même loi de tirage, une proportion moyenne au moins égale à $(0{,}96-0{,}01)\times0{,}96=0{,}912$. »
- **Ce que l’outil ne donne pas** — La densité préservée dans le théorème est lisse et strictement positive.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Présentation générale du manuscrit

M1, l’unique manuscrit de la famille, demande si une dynamique qui produit zéro bit d’information par pas, en moyenne à long terme pour toute observation finie, peut toujours être représentée par un mouvement lisse préservant un volume. Il construit un système ergodique et inversible sur un espace probabilisé standard sans atomes, d’entropie de Kolmogorov–Sinaï nulle. **Un même système exclut toutes les dimensions finies.** Aucun difféomorphisme de classe $C^\infty$ d’une variété compacte préservant une densité de probabilité lisse strictement positive ne lui est conjugué par un isomorphisme mesurable préservant la mesure sur des ensembles invariants de mesure pleine. La variété peut avoir un bord lisse ou être non orientable. La remarque finale laisse ouverte la réalisation avec une densité seulement équivalente au volume. [M1, p. 2–4, théorème 1.1, et p. 40, remarque 7.4] [Manuscrit d’OpenAI, 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-system-without-a-smooth-positive-volume-model-September-25-2026/paper.pdf)

La preuve cherche à raccorder le passé d’un point au futur d’un autre pendant $n=2^k$ pas de chaque côté. Dans un modèle lisse de dimension positive, pour toute tolérance $\eta>0$ et tout $k$ assez grand, on tire une cellule avec son poids en volume, puis deux points indépendants dans cette cellule. Le raccordement approche les deux demi-orbites avec une erreur qui tend uniformément vers zéro sur des paires de masse au moins $1-\eta$. La mesure des points raccordés, avant renormalisation, est dominée par deux fois le volume initial. Le nombre de cellules est au plus $\exp(CB_kn)$ avec $\sum_k B_k^{16}<\infty$. Ici $n$ est une durée d’observation. [M1, p. 15, théorème 4.1]

Le système construit assemble des mots en blocs reconnaissables, avec des relations d’orthogonalité entre certaines paires d’étiquettes. La preuve choisit des durées où connaître la cellule révèle trop peu d’information pour que deux listes tirées indépendamment à cellule et position fixées satisfassent souvent ces relations. La proportion moyenne de tests réussis est alors au plus $0{,}62$. Or un raccordement lisse imposerait, pour la même loi de tirage, une proportion moyenne au moins égale à $(0{,}96-0{,}01)\times0{,}96=0{,}912$. Cette incompatibilité exclut le modèle supposé. [M1, p. 25–26, proposition 5.1, p. 29–30, lemme 5.3, p. 36–40, lemmes 7.1–7.3 et équations (7.6), (7.10)]

## Un lemme applicable aux fréquences de CYC-0017

**Dans le manuscrit.** Pour construire les familles de mots, M1 doit approcher une loi finie en moyennant des observations. Si $Y_1,\ldots,Y_q$ sont des vecteurs de probabilité aléatoires indépendants de même moyenne $p$ sur $A$ issues, le lemme 5.2 majore l’erreur moyenne en variation totale de leur moyenne empirique par $\tfrac12\sqrt{A/q}$. Les coordonnées d’un même vecteur peuvent dépendre les unes des autres. [M1, p. 26, lemme 5.2]

**Dans le laboratoire.** CYC-0017 tire uniformément une fonction parmi les fonctions booléennes distinctes à $n$ entrées réalisables avec au plus $m$ portes. Il note $J$ le nombre de coefficients non nuls parmi les $n-2$ termes cubiques contenant les deux premières variables. Une fois $J=j$ fixé, la symétrie par permutation des autres variables détermine la loi des $k=\lfloor(n-2)/2\rfloor$ coefficients observés. Leur nombre de bits à un suit un tirage sans remise parmi $n-2$ positions dont $j$ sont marquées. L’inconnue est donc la fréquence de chaque poids $j$ dans la population entière. [Énoncé de CYC-0017](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Bilan et formule par poids](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Inférence de transfert.** Si l’on dispose de $q$ tirages indépendants uniformes avec remise dans cette population, on relève un poids par fonction. Le vecteur qui met toute sa masse sur ce poids satisfait exactement les hypothèses du lemme 5.2, avec $A=n-1$. On applique ensuite à l’histogramme la loi conditionnelle du cycle. Ce passage ne peut accroître la variation totale, car il redistribue chaque masse selon des probabilités de somme un. À $n=52$, $m=104$, il y a 51 poids. Avec $q=3\,264$ tirages, l’erreur moyenne de la loi estimée des 25 bits est au plus $\tfrac12\sqrt{51/3264}=1/16$. Appliquer le même majorant directement aux $2^{25}$ mots demanderait $2^{31}$ tirages pour cette garantie. Il s’agit de deux bornes suffisantes, sans mesure du temps de production d’un tirage.

**Contrôle sur la boule connue.** À $n=m=4$, les effectifs publiés aux poids 0, 1 et 2 sont $5\,080$, $6\,560$ et $1\,984$. En observant un seul des deux coefficients, le poids 1 donne un bit nul une fois sur deux. On retrouve donc $5\,080+6\,560/2=8\,360$ zéros et $1\,984+6\,560/2=5\,264$ uns sur $13\,624$ fonctions. Ce calcul vérifie la traduction sur les données exhaustives du laboratoire. À 52 entrées, aucun tirage n’a été exécuté ici. Tirer des circuits au hasard pondérerait les fonctions selon le nombre de leurs représentations. [Expérience et effectifs exacts du cycle](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md)

**Verdict.** Le lemme 5.2 chiffre l’erreur d’une estimation des fréquences si l’on sait tirer les fonctions suivant la loi du cycle. La construction d’un tel échantillonneur à coût maîtrisé et la borne exigée sur les collisions à des longueurs arbitrairement grandes restent ouvertes. L’erreur moyenne de mesure et la distance de la vraie loi à l’uniforme sont deux quantités distinctes.

**Vérifications.** Lecture ciblée du texte paginé du PDF de 42 pages, contre-lecture des quantificateurs et des lois conditionnelles, contrôle visuel à 200 ppp des pages 3, 15, 26, 38 et 40. Les fractions du test à quatre entrées et les budgets de tirages ont été recalculés. Le sommaire public à la révision figée renvoie à une notice Lean pour la famille 152. L’index `formalization.yaml` fourni ne répertorie ni le titre ni le chemin du PDF. La déclaration exacte et une compilation par un tiers n’ont pas été vérifiées, et aucune compilation locale n’a été exécutée. Ces vérifications sont celles du rédacteur de la fiche. Un audit indépendant de la preuve ou du transfert reste à faire. [Notice signalée par le sommaire](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/152.md)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-system-without-a-smooth-positive-volume-model-September-25-2026/paper.pdf) et les passages du manuscrit qui reprennent ces travaux. Les numéros de référence sont ceux de chaque texte.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| S.-N. Chow, X.-B. Lin et K. J. Palmer, *A shadowing lemma with applications to semilinear parabolic equations* | 1989 | M1, réf. 1. Le lemme 3.2 et la proposition 4.1 donnent le précédent de la résolution linéaire suivie d’une contraction. M1 refait l’inversion sur un intervalle fini. | à verser |
| Karma Dajani et Sjoerd Dirksin, *A simple introduction to ergodic theory* | 2008 | M1, réf. 2. Les théorèmes 6.1.4 à 6.1.6 donnent l’existence de mesures invariantes et ergodiques sur le système compact de la proposition 6.1. | à verser |
| Matthew Foreman, Daniel J. Rudolph et Benjamin Weiss, *The conjugacy problem in ergodic theory* | 2011 | M1, réf. 3. Le § 4.1 et la proposition 43 servent de modèle à l’emboîtement de mots et au contrôle de leurs fréquences au § 5. | à verser |
| Matthew Foreman et Benjamin Weiss, *Measure preserving diffeomorphisms of the torus are unclassifiable* | 2022 | M1, réf. 4. Les §§ 4.2.3–4.2.4 fournissent un précédent pour les mots munis d’une phase. M1 établit ses propres contraintes entre étiquettes. | à verser |
| V. I. Oseledets, *A multiplicative ergodic theorem. Characteristic Ljapunov exponents of dynamical systems* | 1968 | M1, réf. 9. Le § 4 inspire le passage aux repères et aux matrices triangulaires. Les estimations de temps fini sont démontrées dans M1. | à verser |
| David Ruelle, *An inequality for the entropy of differentiable maps* | 1978 | M1, réf. 11. Le théorème 2 justifie la restriction initiale à l’entropie finie par une borne sur la dérivée d’une application lisse sur un compact. | à verser |
| Igal Sason, *Entropy bounds for discrete random variables via maximal coupling* | 2013 | M1, réf. 12. Le couplage maximal et l’indicatrice de désaccord des théorèmes 1 à 3 donnent l’argument de continuité de l’entropie repris au § 7. | à verser |
| J. J. Seidel, *On two-graphs, and Shult’s characterization of symplectic and orthogonal geometries over GF(2)* | 1973 | M1, réf. 13. Le graphe symplectique décrit dans la définition 3.3 et le théorème 3.4 sous-tend le test d’orthogonalité. M1 recalcule son spectre en conservant la diagonale. | à verser |
| Stephen Smale, *Differentiable dynamical systems* | 1967 | M1, réf. 14. Les coordonnées de produit local du § I.7 servent de précédent géométrique au raccordement des orbites. | à verser |
| Vladimir D. Tonchev, *Difference systems of sets and code synchronization* | 2003 | M1, réf. 15. Le § 1 définit la synchronisation par séparation des raccords décalés. M1 en démontre la borne récursive au lemme 5.3. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-152/README.md`](../../../fiches/openai-math-152/README.md)
