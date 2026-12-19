---
aliases:
  - "Famille 174 · Retrouver les petites coupes à l’aide d’arbres couvrants"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-174/README.md"
---

# Famille 174 · Retrouver les petites coupes à l’aide d’arbres couvrants

Statut — Appui local calculé pour la recherche d’une coupe témoin dans CYC-0023.  
Relevé — 2026-11-28  
Mots-clés — arbre couvrant mince, arbres disjoints, hypercube, orientation équilibrée, glace  
Concepts — coupure, borne, recherche, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 32)

## Questions et réponses

**Comment relier tous les sommets en ne gardant qu’une faible part des arêtes de chaque coupe à la fois ?** Si toute coupe comporte au moins un nombre donné d’arêtes, un même arbre couvrant suffit. La proportion qu’il utilise sur chaque coupe est au plus une constante universelle divisée par ce nombre. Le second manuscrit construit cet arbre en temps polynomial en la taille binaire de l’entrée.

**Un arbre mince contrôle-t-il toutes les coupes avec le même choix d’arêtes ?** Oui. Dans un multigraphe de connexité par arêtes au moins $k$, un même arbre couvrant traverse chaque coupe en au plus $C/k$ fois sa taille. M2 en donne une construction polynomiale en la longueur binaire de l’entrée.

**Pourquoi quatre traversées d’arbre suffisent-elles pour examiner cinq observations sur le cube de glace ?** Une coupe témoin a un bord pair de taille au plus huit. Parmi deux arbres couvrants disjoints en arêtes, au moins un en traverse donc au plus quatre. Leur choix détermine les deux côtés à complément près, puis le bilan se vérifie dans le cube entier.

## En mots simples

On veut garder assez de liens pour que tous les points restent reliés. Chaque frontière entre deux groupes doit pourtant perdre une grande part de ses liens. Si on choisit séparément de bons liens pour chaque frontière, les choix peuvent être incompatibles. La preuve part de plusieurs arbres sans lien commun et réduit progressivement leur nombre tout en surveillant toutes les frontières.

## Ce qui a débloqué

- **Familles** — spectral, construction
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Représenter à la fois les coupes et la réserve d’arbres par des vecteurs pour choisir les arêtes à conserver.
- **Sphère d’accueil** — algèbre (formes quadratiques)
- **Outil** — Extraire des arbres disjoints sur des arêtes de faible résistance et réduire ensemble la taille des coupes et la réserve d’arbres. — ancrage : « La preuve extrait des arbres disjoints sur des arêtes de faible résistance puis réduit conjointement la taille des coupes et le nombre d’arbres conservés. »
- **Hypothèse qui rend l’outil applicable** — Disposer d’une borne inférieure commune sur la taille des coupes dans le multigraphe. — ancrage : « Dans un multigraphe de connexité par arêtes au moins $k$, un même arbre couvrant traverse chaque coupe en au plus $C/k$ fois sa taille. »
- **Forme d’obstacle levé** — Faire tenir la garantie sur toutes les frontières pour un seul choix d’arêtes. — ancrage : « Un même arbre convient simultanément à toutes les régions. »
- **Ce que l’outil ne donne pas** — Pour le réseau à seize sommets, le seuil de quatre traversées vient des deux arbres disjoints et de la taille des petites coupes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** Le point de départ de la preuve, un ensemble d’arbres couvrants sans arêtes communes, permet de retrouver toutes les coupes susceptibles d’expliquer cinq observations incompatibles dans la glace de période deux. Le calcul retrouve en particulier la quatrième coupe des agents sans fournir sa coordonnée à la recherche.

## Ce que démontrent les manuscrits

**M1 établit l’existence.** Relier tous les sommets d’un graphe à $n$ sommets exige seulement $n-1$ arêtes. Peut-on les choisir pour qu’elles prennent peu de place sur *chaque* frontière à la fois ? Notons $\delta_G(S)$ les arêtes entre une région $S$ et son complément, chaque copie parallèle comptant séparément. Il existe une constante universelle $C>0$ telle que, pour tout entier $k\ge1$ et tout multigraphe fini non orienté, sans boucle, à au moins deux sommets, si toute coupe non triviale contient au moins $k$ arêtes, il existe un arbre couvrant $T$ tel que

$$|\delta_T(S)|\le (C/k)|\delta_G(S)|\qquad(\varnothing\ne S\subsetneq V).$$

Un même arbre convient simultanément à toutes les régions. Deux sommets reliés par $k$ arêtes parallèles donnent le rapport exact $1/k$. La preuve extrait des arbres disjoints sur des arêtes de faible résistance puis réduit conjointement la taille des coupes et le nombre d’arbres conservés. Les pertes relatives cumulées restent bornées indépendamment de $n$ [M1, p. 1, théorème 1.1 et p. 2–3, puis p. 13–14, §7]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-strong-thin-tree-conjecture-September-23-2026/paper.pdf)

**M2 construit l’arbre.** Sous les mêmes hypothèses de coupe, un algorithme déterministe reçoit $G$ et $k$ et rend un arbre avec cette garantie en temps polynomial en la longueur totale de l’entrée **en bits**. Le cas d’un sommet donne l’arbre vide. Les arêtes peuvent être énumérées ou regroupées par paire de sommets avec une multiplicité binaire. Dans ce dernier cas, le calcul tronque et arrondit les multiplicités avant toute expansion et ramène le problème à moins de $n^4$ copies explicites pour $n\ge2$. La construction emploie une séparation rationnelle et certifie les choix de signes nécessaires aux réductions successives. Elle donne aussi un arbre de coût contrôlé quand des poids fractionnaires rationnels positifs ou nuls portent une masse d’au moins un sur chaque coupe et que les coûts sont rationnels positifs ou nuls [M2, p. 2, théorème 1.1, p. 3–4, §1.2, p. 27–28, (6.6)–(6.7) et corollaire 7.1]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-polynomial-time-construction-of-strong-thin-trees-September-23-2026/paper.pdf)

## L’étape précise du laboratoire

Le réseau de période deux est l’hypercube $Q_4$, à 16 sommets et 32 arêtes. Dans une orientation admissible, chaque sommet reçoit et émet deux flèches. Le laboratoire démontre qu’une prescription est impossible exactement lorsqu’une région reçoit déjà strictement plus de flèches que la moitié de son bord. Il suffit de considérer les deux côtés de la coupe pour inclure le cas sortant. Avec cinq observations au plus, un bord témoin a donc moins de dix arêtes. Sa taille est paire car elle vaut quatre fois le nombre de sommets de la région moins deux fois son nombre d’arêtes internes. Le plafond est donc huit. Le cycle identifie 112 erreurs de ses filtres locaux dues à une quatrième coupe de coordonnées. [Démonstration de CYC-0023](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0023.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Classification des 112 prescriptions]]

## Transfert et calcul sur les 16 sommets

Le théorème classique de Nash–Williams–Tutte, redémontré dans M1, garantit $r$ arbres couvrants disjoints en arêtes si et seulement si toute partition en $d$ parts est traversée par au moins $r(d-1)$ arêtes [M1, p. 4–5, théorème 2.3]. **Inférence.** Avec deux tels arbres, une coupe d’au plus huit arêtes en traverse au plus quatre dans au moins un arbre. Sur un arbre enraciné, choisir les arêtes qui traversent la coupe détermine ses deux côtés. On fixe le côté de la racine, puis on change de côté à chaque arête choisie. Cela permet de produire des régions candidates sans connaître leur géométrie. Le bilan des flèches se calcule ensuite sur toutes les arêtes du graphe d’origine.

Pour reproduire le calcul, numéroter les sommets par $x+2y+4z+8h$, où $(x,y,z,h)$ sont les coordonnées du cube de la démonstration locale. Deux numéros voisins diffèrent d’un seul bit. Voici les deux chemins couvrants utilisés, écrits dans l’ordre des sommets.

```text
0  1  3  2  6  4  5  7 15 11  9 13 12 14 10  8
0  2 10 11  3  7  6 14 15 13  5  1  9  8 12  4
```

Chaque chemin contient 15 arêtes et ils n’en partagent aucune. Choisir de une à quatre positions de traversée parmi quinze donne 1 940 choix par chemin. Après réunion, on obtient **3 662 coupes distinctes**, comptées à complément près. Le contrôle direct des $2^{15}-1=32\,767$ coupes donne exactement le même ensemble de **260** bords de taille au plus huit, dont 16 de taille quatre, 32 de taille six et 212 de taille huit. La moitié $h=1$ figure dans la liste. Ses huit arêtes traversent les deux chemins respectivement une et six fois. Cinq lectures dans le même sens y dépassent la capacité quatre. Les deux sens donnent bien $2\binom85=112$ prescriptions.

**Portée du contrôle.** L’énumération vérifie l’exhaustivité des petites coupes. Le classement des prescriptions manquées par propagation repose sur le cycle 23. Le gain chiffré porte sur le nombre de régions candidates, sans comparaison de temps avec le flot déjà utilisé au laboratoire. Le transfert exploite le choix d’un arbre qui peut dépendre de la coupe. La constante universelle du théorème principal ne fournit à elle seule aucun seuil de quatre traversées sur ce réseau. Le lien avec SAT général reste ouvert.

**Sources et vérification.** Lecture ciblée des extractions paginées des deux PDF, contre-lecture des quantificateurs et des seuils, contrôle sur les rendus à 200 dpi de M1 p. 1 et 4 et M2 p. 2, 27 et 28. L’index officiel à la révision étudiée répertorie pour M1 la déclaration `OAI.StrongThinTree.strongThinTree`. Cette lecture établit sa présence au catalogue. La compilation Lean, l’exécution de l’algorithme complet de M2 et l’audit indépendant des deux preuves restent hors du contrôle réalisé ici. [Index officiel à la révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages où chacun emploie les travaux. [M1, p. 51 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-strong-thin-tree-conjecture-September-23-2026/paper.pdf#page=51) · [M2, p. 36 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-polynomial-time-construction-of-strong-thin-trees-September-23-2026/paper.pdf#page=36)

La [liste complète des 23 travaux](../../../laboratoire/02_LITERATURE/arbres-couvrants-minces-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Nima Anari et Shayan Oveis Gharan, *Effective-Resistance-Reducing Flows, Spectrally Thin Trees, and Asymmetric TSP* | 2015 | M1 [1], p. 6 et annexe B, M2 [1], § 2. La hiérarchie des régions connectées fournit la géométrie des arêtes à faible résistance. | à verser |
| C. St. J. A. Nash-Williams, *Edge-Disjoint Spanning Trees of Finite Graphs* | 1961 | M1 [13], p. 4–5, M2 [19], p. 15. Le critère sur toutes les partitions assure l’existence d’arbres disjoints. | à verser |
| W. T. Tutte, *On the Problem of Decomposing a Graph into n Connected Factors* | 1961 | M1 [20], p. 4–5, M2 [26], p. 15. Autre source du même critère d’empilement des arbres. | à verser |
| Franck Barthe, *On a reverse form of the Brascamp–Lieb inequality* | 1998 | M1 [4], p. 10, M2 [7], p. 21. La variation du logarithme du déterminant sert à normaliser la représentation des arbres. | à verser |
| Adam W. Marcus, Daniel A. Spielman et Nikhil Srivastava, *Interlacing Families II: Mixed Characteristic Polynomials and the Kadison–Singer Problem* | 2015 | M1 [12], § 6 et annexe A, M2 [18], p. 4. La partition de vecteurs contrôle simultanément les coupes et les arbres conservés. | à verser |
| OpenAI, *The strong thin tree conjecture* | 2026 | M2 [20], § 2 et § 3. Le compagnon fournit les constructions géométriques et les estimations de charge que l’algorithme adapte. | [[3 - Veille OpenAI Math/openai-math-174\|fiche 174, M1]] |
| Martin Grötschel, László Lovász et Alexander Schrijver, *Geometric Algorithms and Combinatorial Optimization* | 1988 | M2 [12], p. 19, 21 et 35. La séparation rationnelle permet l’optimisation et la recherche d’un point admissible en temps polynomial. | à verser |
| Ekene Ezeunala et Haotian Jiang, *Rank-one matrix discrepancy and algorithmic Kadison–Singer* | 2026 | M2 [9], p. 23 et annexe A. La construction de signes pour des matrices de rang un est adaptée au calcul à précision finie. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-174/README.md`](../../../fiches/openai-math-174/README.md)
