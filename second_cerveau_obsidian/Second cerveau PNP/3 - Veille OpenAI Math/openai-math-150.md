---
aliases:
  - "Famille 150 · Ce que les réflexions d’un billard et les translations d’un tore laissent invariant"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-150/README.md"
---

# Famille 150 · Ce que les réflexions d’un billard et les translations d’un tore laissent invariant

Statut — Appui explicatif ciblé à une étape déjà démontrée de CYC-0030  
Relevé — 2026-11-28  
Mots-clés — billard triangulaire, ergodicité, mélange faible, modes de Fourier, directions du tore  
Concepts — transfert, modele, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 29)

## Questions et réponses

**Dans un triangle dont un angle est un multiple irrationnel d’un demi-tour, une observation de deux billes peut-elle rester invariante tout en distinguant deux groupes de trajectoires de probabilité positive ?** Pour deux états initiaux choisis indépendamment selon la mesure uniforme, le manuscrit sur le mélange faible établit l’ergodicité du mouvement de la paire. La preuve élimine les fonctions propres non constantes du mouvement d’une seule bille en utilisant les réflexions sur les trois côtés.

**Dans le tore fini, quelles fonctions restent invariantes sous tous les pas conservés ?** Elles sont constantes sur chaque translaté du sous-espace engendré par ces pas dans le plan sur F_p. Les indicatrices des classes séparent ces translatés.

**Quelle conséquence a la perte d’une direction indépendante après saturation du détecteur d’auxiliaires ?** Si les pas restants engendrent une droite, les classes du détecteur sont des droites parallèles. Deux directions indépendantes suffisent à relier le plan entier.

## En mots simples

Une bille se déplace en ligne droite et change de direction quand elle touche un côté. On cherche ce qu’une observation pourrait conserver après tous ces rebonds. Deux côtés forcent la partie qui dépend de la direction à rester constante. Le troisième écarte aussi une oscillation dans le temps, ce qui permet de traiter deux billes suivies ensemble.

## Ce qui a débloqué

- **Familles** — spectral, invariants
- **Sphère de départ** — équations et dynamique
- **Transformation** — Passer du mouvement de deux billes aux fonctions propres d’une seule, puis imposer à leurs modes angulaires les identités de réflexion.
- **Sphère d’accueil** — analyse
- **Outil** — Les réflexions des deux côtés adjacents au sommet irrationnel rendent constante l’amplitude angulaire. — ancrage : « Les deux côtés passant par le sommet irrationnel engendrent par réflexion une rotation de $2\alpha$ qui rend l’amplitude angulaire constante. »
- **Hypothèse qui rend l’outil applicable** — Le triangle est non dégénéré et au moins un de ses angles est un multiple irrationnel d’un demi-tour. — ancrage : « Les deux manuscrits étudient **chaque** triangle euclidien non dégénéré dont au moins un angle divisé par π est irrationnel. »
- **Forme d’obstacle levé** — Il fallait écarter jusqu’aux oscillations qui pourraient subsister après les deux premières réflexions. — ancrage : « Le troisième côté impose alors $\lambda=0$ à toute fonction propre non nulle. »
- **Ce que l’outil ne donne pas** — Le résultat asymptotique ne chiffre pas la durée d’observation.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Que peut conserver une bille qui rebondit ?

La position et la direction initiales d’une bille sont choisies uniformément dans un triangle et sur le cercle des directions. La bille avance à vitesse un et se réfléchit comme sur un miroir. On écarte les trajectoires qui rencontrent un sommet, dans le passé ou dans le futur. Ensemble, elles ont probabilité nulle. Les deux manuscrits étudient **chaque** triangle euclidien non dégénéré dont au moins un angle divisé par π est irrationnel. Aucune vitesse d’approximation de l’angle par des rationnels n’est exigée. Le triangle est fixé, avec des angles réels. Les énoncés ne lui attribuent ni codage binaire ni taille d’entrée algorithmique. [M2, p. 2, théorème 1]

**M2, 25 septembre 2026.** L’ergodicité signifie ici que tout ensemble mesurable d’états qui reste invariant, à un ensemble de mesure nulle près pour chaque temps réel, a probabilité zéro ou un. Pour le démontrer, M2 colle deux copies du triangle. Il établit que les coefficients de Fourier angulaires d’une fonction invariante bornée ont un gradient spatial nul. Faire le tour du sommet d’angle irrationnel impose ensuite au coefficient d’indice entier $j$ d’être fixé par le facteur $e^{2ij\alpha}$. Quand $j\ne0$, ce facteur diffère de un et le coefficient s’annule. Seul subsiste le mode constant. Pour le laplacien de Dirichlet ou de Neumann, M2 déduit aussi l’ergodicité quantique à l’intérieur et au bord le long de sous-suites de densité un. [M2, p. 2, théorème 1, p. 7, proposition 5, p. 9, §6, et p. 10, corollaire 7] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026.pdf)

**M1, 5 octobre 2026.** On fait partir deux billes indépendamment et on les observe aux mêmes instants. Le flot de la paire est lui aussi ergodique pour la mesure produit. C’est le mélange faible. M1 étend l’argument de M2 des fonctions invariantes aux fonctions propres du flot, qui acquièrent une phase $e^{i\lambda t}$ au temps $t$. Il établit que leur dérivée transverse est nulle. Les deux côtés passant par le sommet irrationnel engendrent par réflexion une rotation de $2\alpha$ qui rend l’amplitude angulaire constante. Le troisième côté impose alors $\lambda=0$ à toute fonction propre non nulle. Le lemme 5.2 en déduit l’ergodicité du produit. Le théorème ne donne pas de délai pour observer une fréquence prescrite. [M1, p. 1, théorème 1.1, p. 5, proposition 2.1, p. 11–12, proposition 5.1 et p. 12, lemme 5.2] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-mixing-of-triangular-billiards-with-an-irrational-angle-October-5-2026/weak-mixing-triangular-billiards.pdf)

## Pourquoi onze lignes restent-elles séparées dans CYC-0030 ?

**Fait du laboratoire.** Les auxiliaires occupent les points d’un tore $G=(\mathbb Z/p\mathbb Z)^2$, pour un premier impair $p$. Dans une couche conservée, la somme des équations binaires sur une orbite de longueur impaire annule la coordonnée de l’ancre. Il reste des égalités $b(z+s)=b(z)$ pour chaque point $z$ et chaque pas conservé $s$. Les classes du détecteur sur le tore sont exactement les translatés du sous-espace engendré par ces pas. Les indicatrices des classes les séparent dans le noyau binaire. [Démonstration de CYC-0030, §5 et §8](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md)

**Inférence de transfert.** La preuve par rotation de M1 offre une seconde lecture de ces égalités. On lit les valeurs binaires 0 et 1 comme des valeurs complexes **après** l’annulation de l’ancre. Sur le tore, le mode de fréquence $k=(a,b)$ est la fonction $z\mapsto e^{2\pi i(k\cdot z)/p}$. La translation de pas $s$ multiplie ce mode par $e^{2\pi i(k\cdot s)/p}$. Comme dans le billard, une fonction invariante peut contenir ce mode seulement si ce facteur vaut un pour chaque pas. Il suffit donc de tester $k\cdot s=0\pmod p$. Si les pas engendrent le plan, seul le mode constant survit et toutes les coordonnées du tore doivent coïncider. [M1, p. 12, preuve de la proposition 5.1] [Critère des directions du laboratoire](../../../laboratoire/01_PROBLEM/cycle-0030/seuil-directions.md)

**Contrôle exact.** Sur le témoin $p=11$, j’ai énuméré les 121 couples $(a,b)$ et testé la congruence pour chacun des huit pas $(1,0),\ldots,(8,0)$. Les onze fréquences $(0,b)$ passent. Elles décrivent les fonctions constantes le long de chaque ligne horizontale, qui peuvent encore varier d’une ligne à l’autre. En rétablissant le pas $(0,1)$, le test impose aussi $b=0$. Les onze lignes forment alors une seule classe. Une seule direction verticale suffit pour ce calcul. La variante du laboratoire rétablit toutes les couches. [Témoin et réparation de CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Verdict.** L’élimination des modes explique la réussite ou l’échec de la fusion une fois les pas connus. Leur découverte dans les clauses et la certification des retraits relèvent de la preuve locale. Ce rapprochement n’apporte ni gain de coût établi ni conclusion sur P contre NP.

**Portée des vérifications.** Lecture ciblée des textes paginés pour les énoncés et les étapes citées, puis contrôle visuel à 200 dpi de M1 p. 1 et 12 et de M2 p. 2 et 9. La contre-lecture a distingué l’irrationalité d’un angle, l’invariance pour tout temps et le mélange faible du produit. Le test modulaire porte sur les pas publiés. Il ne rejoue pas le détecteur sur le fichier de clauses. L’index Lean fourni ne répertorie aucun des deux titres. Aucune compilation locale ni aucun audit indépendant des preuves analytiques n’a été effectué.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui citent ces travaux. [M1, p. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-mixing-of-triangular-billiards-with-an-irrational-angle-October-5-2026/weak-mixing-triangular-billiards.pdf#page=13) · [M2, p. 11–12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026.pdf#page=11).

Les renvois suivent le dépliage, les estimations angulaires, le passage au mouvement de deux billes et les conséquences quantiques tirées de l’ergodicité dans M2.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| A. N. Zemlyakov et A. B. Katok, *Topological transitivity of billiards in polygons* | 1975 | M2 [12], p. 1 et M1, p. 1. Le dépliage remplace les réflexions par un mouvement rectiligne et écarte les trajectoires passant par un sommet, de mesure nulle. | à verser |
| Giovanni Forni et Nelson Moll, *Cohomological equation for geodesic flows on flat surfaces* | 2025 | M2 [3], p. 2, 4–5 et M1, p. 2, 4–5. La décomposition angulaire et les identités entre dérivées guident les estimations localisées sans supposer la régularité des fonctions mesurables. | à verser |
| OpenAI, *Ergodicity of triangular billiards with an irrational angle* | 2026 | M1 [8], p. 2–3, 5 et 8. Étend aux fonctions propres les estimations d’énergie et les moyennes établies dans M2 à fréquence temporelle nulle. | [[3 - Veille OpenAI Math/openai-math-150\|Famille 150]] |
| Giovanni Forni, *Twisted cohomological equations for translation flows* | 2022 | M1 [5], p. 2 et 5. Antécédent des identités d’énergie avec paramètre spectral. M1 prouve l’estimation localisée pour ses fonctions propres. | à verser |
| Jesse Peterson, *Notes on operator algebras* | 2015 | M1 [9], p. 12, lemme 5.2. L’argument par opérateur compact convertit l’absence de fonctions propres non constantes en ergodicité du produit. | à verser |
| Steven Zelditch et Maciej Zworski, *Ergodicity of eigenfunctions for ergodic billiards* | 1996 | M2 [11], p. 11. Une fois l’ergodicité classique établie, le théorème intérieur donne l’ergodicité quantique. | à verser |
| Nicolas Burq, *Quantum ergodicity of boundary values of eigenfunctions: A control theory approach* | 2003 | M2 [1], p. 10–11. Donne les hypothèses géométriques et la formulation intérieure pour les conditions de Dirichlet et de Neumann. | à verser |
| Andrew Hassell et Steve Zelditch, *Quantum ergodicity of boundary values of eigenfunctions* | 2004 | M2 [4], p. 10–11. Le théorème au bord donne l’équidistribution des traces après vérification de l’ergodicité de l’application de collision. | à verser |
| Hamid Hezari, *Quantum ergodicity and $L^p$ norms of restrictions of eigenfunctions* | 2016 | M2 [5], p. 10–11. Le théorème 1.6 donne la conséquence sur les domaines nodaux des fonctions propres réelles. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-150/README.md`](../../../fiches/openai-math-150/README.md)
