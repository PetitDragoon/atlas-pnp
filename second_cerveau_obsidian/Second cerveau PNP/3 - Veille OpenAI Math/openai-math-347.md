---
aliases:
  - "Famille 347 · Quand les points fixes sont moins nombreux que les points critiques"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-347/README.md"
---

# Famille 347 · Quand les points fixes sont moins nombreux que les points critiques

Statut — Appui local à CYC-0048 pour mesurer les compensations entre deux groupes de fonctions.  
Relevé — 2026-11-28  
Mots-clés — points fixes hamiltoniens, nombre de Morse stable, torsion entière, compensation, circuits booléens  
Concepts — borne, comptage, transfert, verification
Repasse — 2026-12-03, GPT (repasse complète, lot 48)

## Questions et réponses

**Un mouvement périodique peut-il avoir moins de positions fixes que le minimum de points critiques imposé aux fonctions sur le même espace ?** Oui. La famille construit des exemples pour plusieurs minima. En dimension réelle vingt-deux, le déficit par rapport au minimum stable peut croître sans borne quand on fait varier la variété, même si les points fixes restent non dégénérés.

**Le nombre de points fixes peut-il rester au-dessous du nombre de Morse stable à dimension fixée ?** En dimension réelle 22, le premier manuscrit construit pour tout entier m ≥ 1 des exemples ayant un déficit de 16m points fixes.

**Combien perd-on en regroupant deux écarts de seuil de signes opposés ?** L’écart absolu après regroupement est inférieur à la somme des deux écarts absolus de deux fois le plus petit de leurs modules.

## En mots simples

On compare deux façons de compter sur le même espace. La première compte les positions qui reviennent à leur place après une unité de temps. La seconde compte les points critiques qu’une fonction doit avoir. En perturbant un mouvement qui revient à l’identité après deux applications, on peut compter les positions fixes sur ses composantes séparées. Des contributions de types différents se compensent quand on les réunit, et les deux comptes peuvent alors différer.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — géométrie et topologie (points fixes symplectiques)
- **Transformation** — Dans M3, la comparaison des points fixes et du minimum stable se ramène au nombre de générateurs nécessaires pour les facteurs de torsion dans chaque degré.
- **Sphère d’accueil** — algèbre (torsion des groupes d’homologie)
- **Outil** — Perturbation d’une involution et comparaison des minima de ses composantes fixes avec celui de la variété (M3). — ancrage : « Pour obtenir l’écart de 16, les auteurs perturbent une involution ayant quatre composantes fixes et comparent les minima de Morse sur ces composantes avec celui de la variété entière. »
- **Hypothèse qui rend l’outil applicable** — Les facteurs d’ordres deux et trois peuvent se regrouper deux à deux dans un seul facteur cyclique. — ancrage : « En effet, un facteur de chaque sorte peut partager un générateur d’ordre 6. »
- **Forme d’obstacle levé** — Il fallait comptabiliser les excédents qui disparaissent quand des degrés auparavant séparés sont réunis. — ancrage : « Lorsque plusieurs degrés sont réunis, les excédents de types opposés peuvent ainsi se compenser. »
- **Ce que l’outil ne donne pas** — Pour le calcul sur les circuits, la formule de compensation ne détermine pas les effectifs par seuil.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Un point fixe est une position qui retrouve sa place après une unité de temps. Un point critique est une position où la dérivée d’une fonction s’annule. Les variantes de la conjecture d’Arnold étudiées ici demandent si la topologie impose au mouvement hamiltonien au moins autant de points fixes que le minimum de points critiques choisi. Les cinq manuscrits construisent des mouvements lisses qui passent sous des minima différents. Un calcul intermédiaire du troisième explique aussi une perte mesurée dans le laboratoire quand on additionne deux histogrammes de circuits.

## Ce qu’établissent les manuscrits

Dans M1 à M4, le mouvement vient d’un hamiltonien lisse périodique de période un. Tous les points fixes de l’application au temps un sont non dégénérés (sa dérivée en ces points n’a pas la valeur propre 1) et toutes leurs trajectoires sont des boucles contractiles. Le nombre de Morse ordinaire minimise le nombre de points critiques sur les fonctions de Morse. Pour le nombre stable $SM$, M1 à M3 permettent aussi d’ajouter un nombre quelconque de variables réelles et exigent que la fonction coïncide, loin de l’origine dans ces variables, avec une forme quadratique non dégénérée. [M3, p. 1, définition 1.1]

| Manuscrit | Résultat et rôle |
|---|---|
| M1 · Écart à dimension fixée | Pour chaque entier $m\ge1$, il existe une variété kählérienne fermée simplement connexe de dimension réelle 22 avec $80+1952m$ points fixes pour $SM=80+1968m$. Le déficit vaut $16m$. Dès $m=1$, le rapport vaut $2032/2048=127/128$, et il reste au plus égal à cette fraction pour tout $m\ge1$. La variété varie avec $m$. [M1, p. 1, théorème 1.1] [PDF de M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hamiltonian-Fixed-Points-Below-the-Stable-Morse-Number-in-Dimension-Twenty-Two-October-5-2026/hamiltonian-fixed-points-below-stable-morse-number.pdf) |
| M2 · Borne de Floer atteinte | Il existe une variété kählérienne fermée simplement connexe de dimension **complexe** 1 666 (réelle 3 332) et de nombre de Chern minimal un. Les 1 872 232 points fixes y atteignent exactement la borne entière de Floer, qui regroupe ici les degrés selon leur parité. Le nombre stable, 1 872 264, est supérieur de 32. [M2, p. 2, théorème 1.1] [PDF de M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharpness-of-the-Cyclic-Integral-Floer-Bound-Below-the-Stable-Morse-Number-October-5-2026/sharp-cyclic-integral-floer-bound-below-stable-morse-number.pdf) |
| M3 · Mécanisme de l’écart stable | Il existe une variété kählérienne fermée simplement connexe de dimension réelle 1 412 avec 318 952 points fixes pour $SM=318\,968$. Pour obtenir l’écart de 16, les auteurs perturbent une involution ayant quatre composantes fixes et comparent les minima de Morse sur ces composantes avec celui de la variété entière. Le compte dépend du degré où prédomine la torsion d’ordre une puissance de 2 ou de 3. [M3, p. 1, théorème 1.2, et p. 13–14, proposition 5.1] [PDF de M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hamiltonian-Fixed-Points-Below-the-Stable-Morse-Number-October-5-2026/paper.pdf) |
| M4 · Minimum ordinaire | Il existe une variété symplectique fermée connexe de dimension réelle 12 avec exactement $\chi(M)+128$ points fixes, strictement moins que son nombre de Morse ordinaire. Ici $\chi$ désigne la caractéristique d’Euler. Pour chaque réel $D>0$, on peut choisir la variété de façon que le déficit dépasse $D$. Le nombre de générateurs du groupe fondamental peut croître, alors que son idéal d’augmentation admet toujours deux générateurs dans la construction. [M4, p. 2, théorème 1.1 et corollaire 1.2, et p. 3–4] [PDF de M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-nondegenerate-counterexample-to-the-Morse-number-Arnold-bound-September-23-2026/paper.pdf) |
| M5 · Points dégénérés permis | Sur la quadrique complexe $Q^3$, de dimension réelle six, munie de la forme de Fubini–Study restreinte, il existe un difféomorphisme hamiltonien lisse ayant exactement trois points fixes, dont au moins un dégénéré. Le minimum sur **toutes** les fonctions lisses vaut quatre, tout comme la longueur rationnelle du cup-produit, comptée avec l’unité. Une petite perturbation d’une involution réalise les trois points critiques d’une fonction sur sa sous-variété fixe. [M5, p. 2, théorème 1.1, et p. 3, proposition 2.1] [PDF de M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-degenerate-counterexample-to-the-critical-number-Arnold-bound-September-23-2026/paper.pdf) |

## Le calcul qui passe aux circuits

**Dans le manuscrit.** Si un groupe a $a$ facteurs cycliques d’ordre 2 et $q$ d’ordre 3, il suffit de $\max(a,q)$ générateurs. En effet, un facteur de chaque sorte peut partager un générateur d’ordre 6. Lorsque plusieurs degrés sont réunis, les excédents de types opposés peuvent ainsi se compenser. La formule (5.6) de M3 calcule le gain exact comme le minimum des deux excédents accumulés. Elle s’applique à des profils finis réunis avec des poids positifs ou nuls. [M3, p. 13, équation (5.2), et p. 14, équation (5.6)]

**Dans le laboratoire.** Dans une classe de 256 corrections d’un circuit sur trois entrées choisies, CYC-0048 compte, à chacun des huit seuils $t$, les positions paires et impaires dont le degré atteint au moins $t$. La différence entre ces deux effectifs est signée. Son module, sommé sur les seuils, donne le coût minimal pour apparier les deux listes de degrés par rang. Le rapport observe que calculer le coût séparément sur deux groupes de positions peut augmenter la somme. [Rapport du cycle 48](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048.md)

**Transfert.** Fixons une classe et un seuil. Notons $x$ et $y$ les différences « effectif pair moins effectif impair » de deux groupes disjoints. Regrouper les données économise $|x|+|y|-|x+y|$. C’est zéro si les écarts vont dans le même sens, et $2\min(|x|,|y|)$ s’ils sont de sens opposés. On retrouve la règle de M3 en remplaçant les excédents de torsion par les excédents de positions et en utilisant $|a-b|=2\max(a,b)-a-b$. Le facteur deux vient de la disparition simultanée d’une unité positive et d’une unité négative. Le gain se calcule cellule par cellule, avant d’appliquer le poids de la classe.

**Vérification.** À quatre entrées et au rayon de quatre portes, le volume $V$ vaut 13 624. Pour les groupes de CYC-0048 où les pivots sont répartis et où ils appartiennent à un bloc commun, les numérateurs des coûts séparés valent 1 440 et 9 776. Réunis, ils donnent 10 928, soit $1\,440+9\,776-10\,928=288$ unités sur le dénominateur $8V=108\,992$. À partir des coûts des 65 536 tables à quatre entrées, le recalcul retrouve 30 couples (classe, seuil) de poids non nul où les écarts sont de signes opposés. Ces couples totalisent 144 unités appariées, donc exactement 288 unités économisées. L’égalité indique aussi quand on peut additionner sans perte les coûts de deux groupes, dès lors que leurs histogrammes sont connus. Les dimensions géométriques des manuscrits ne paramètrent aucun coût de circuit. Les histogrammes inconnus aux tailles 49 et 52 restent nécessaires pour chiffrer le gain sur la population résiduelle. [Relevé des trois coûts](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt) · [Définition des masques et des seuils](../../../laboratoire/07_EXPERIMENTS/ecarts_degres_residu.py)

**Verdict.** La formule de compensation de M3 explique exactement la perte d’additivité déjà observée dans CYC-0048. Cette identité de comptage laisse ouverte la borne sur le solde des grands circuits et la question P contre NP.

**Portée de la lecture.** Les cinq énoncés principaux ont été confrontés aux images des pages PDF indiquées (M1 et M3 p. 1, M2, M4 et M5 p. 2), puis aux passages explicatifs des textes paginés. L’équation (5.6) et le sens de sa soustraction ont aussi été relus sur le rendu de M3 p. 14 à 200 dpi. La contre-lecture a distingué dimensions réelles et complexes, trajectoires contractiles, minima ordinaire et stable et hypothèse de non-dégénérescence. L’index officiel de la révision indique M5 parmi les manuscrits formalisés et recense la déclaration `OAI.ArnoldCounterexample.main`. La compilation de cette déclaration et l’audit indépendant des preuves géométriques sortent des vérifications effectuées ici par un seul lecteur. [Index Lean de la révision](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 à M5 et les passages où chaque manuscrit emploie les travaux cités. Le tableau reprend les appuis décisifs parmi les 26 travaux du [relevé complet](../../../laboratoire/02_LITERATURE/points-fixes-et-minima-critiques-travaux-anterieurs.md). [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hamiltonian-Fixed-Points-Below-the-Stable-Morse-Number-in-Dimension-Twenty-Two-October-5-2026/hamiltonian-fixed-points-below-stable-morse-number.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharpness-of-the-Cyclic-Integral-Floer-Bound-Below-the-Stable-Morse-Number-October-5-2026/sharp-cyclic-integral-floer-bound-below-stable-morse-number.pdf) · [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hamiltonian-Fixed-Points-Below-the-Stable-Morse-Number-October-5-2026/paper.pdf) · [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-nondegenerate-counterexample-to-the-Morse-number-Arnold-bound-September-23-2026/paper.pdf) · [M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-degenerate-counterexample-to-the-critical-number-Arnold-bound-September-23-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *Hamiltonian Fixed Points Below the Stable Morse Number* | 2026 | M1 reprend le traitement des anses de bas indice. M2 reprend les plongements, les calculs sur les deux surfaces et la perturbation de l’involution. (M1, p. 3 et 15, réf. 19 · M2, p. 7 et 9, réf. 12) | [[3 - Veille OpenAI Math/openai-math-347\|Famille 347]] |
| Haibao Duan et Banghe Li, *Topology of blow-ups and enumerative geometry* | 2009 | Décompose l’homologie entière d’un éclatement en conservant la torsion du centre. (M1, p. 8, réf. 9 · M2, p. 11, réf. 8 · M3, p. 7, réf. 9) | à verser |
| Stephen Smale, *A survey of some recent developments in differential topology* | 1963 | Réalise géométriquement le minimum comptant la torsion. (M1, p. 15, réf. 23 · M2, p. 5, réf. 13 · M3, p. 15, réf. 23) | à verser |
| Shaoyun Bai et Guangbo Xu, *Arnold conjecture over integers* | 2022 | Donne la borne homologique entière évaluée après regroupement des degrés par parité. (M1, p. 15, réf. 3 · M2, p. 2, réf. 2 · M3, p. 15, réf. 3) | à verser |
| John Cossey, Karl W. Gruenberg et L. G. Kovács, *The presentation rank of a direct product of finite groups* | 1974 | Borne uniformément le nombre de générateurs de l’idéal d’augmentation d’un produit direct. (M4, p. 5, réf. 7) | à verser |
| Robert E. Gompf, *Some new symplectic 4-manifolds* | 1992 | Réalise le groupe prescrit comme groupe fondamental d’une variété symplectique fermée. (M4, p. 19, réf. 15) | à verser |
| R. S. Palais, *The principle of symmetric criticality* | 1979 | Relie les points critiques d’une fonction invariante à ceux de sa restriction au lieu fixe. (M5, p. 4, réf. 15) | à verser |
| L. Lusternik et L. Schnirelmann, *Méthodes topologiques dans les problèmes variationnels. I. Espaces à un nombre fini de dimensions* | 1934 | Minore le nombre de points critiques par la longueur du produit en cohomologie. (M5, p. 8, réf. 12) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-347/README.md`](../../../fiches/openai-math-347/README.md)
