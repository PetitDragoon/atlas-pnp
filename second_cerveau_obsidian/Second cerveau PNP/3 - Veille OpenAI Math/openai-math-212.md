---
aliases:
  - "Famille 212 · Les chemins les plus rapides du réseau carré et la forme qu’ils dessinent"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-212/README.md"
---

# Famille 212 · Les chemins les plus rapides du réseau carré et la forme qu’ils dessinent

Statut — Appui local aux cycles CYC-0002 et CYC-0016 par une identité sur les arbres finis.  
Relevé — 2026-11-28  
Mots-clés — percolation de premier passage, bigéodésiques, forme limite, arbres de fusion, effeuillage  
Concepts — modele, asymptotique, comptage, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 35)

## Questions et réponses

**Un chemin du quadrillage peut-il être le plus rapide sur chacun de ses tronçons et se prolonger indéfiniment dans les deux sens ?** Presque sûrement, aucun tel chemin n’existe si les temps des arêtes sont indépendants, de même loi sans atomes, et si le minimum de quatre tirages a un second moment fini. L’exclusion vaut simultanément dans toutes les directions, même choisies après observation.

**Sous quelles hypothèses exclut-on simultanément toutes les bigéodésiques du réseau carré ?** Les temps des arêtes sont indépendants, de même loi sans atomes sur les réels positifs ou nuls. Le minimum de quatre tirages doit avoir un second moment fini. L’exclusion vaut sur un même événement de probabilité un, y compris pour des directions choisies après observation.

**Combien de fusions faut-il dans un arbre binaire plein à $m$ feuilles ?** L’identité qui somme le nombre d’enfants moins un sur les sommets internes donne $m-1$. Chaque sommet interne d’un tel arbre contribue un, donc il y a exactement $m-1$ fusions. Le coût de chacune dépend encore du nombre de réglages traités.

## En mots simples

Les temps de traversée sont tirés au hasard sur un quadrillage infini. On cherche un chemin sans extrémités dont chaque tronçon soit le plus rapide entre ses deux bouts. Si un tel chemin existait avec une probabilité positive, la probabilité de marquer un site ne pourrait pas descendre au-dessous d’une valeur positive fixe. En augmentant certains temps de traversée, on obtient pour la même chance une borne que l’on peut rendre aussi petite que voulu. Ces deux estimations sont incompatibles.

## Ce qui a débloqué

- **Familles** — contradiction, probabilités
- **Sphère de départ** — probabilités
- **Transformation** — Comparer deux bornes sur la probabilité de marquer un site sous l’hypothèse d’un chemin optimal dans les deux sens.
- **Sphère d’accueil** — probabilités
- **Outil** — Augmenter des poids et comparer le surcoût à la largeur d’un secteur d’étiquettes. — ancrage : « Elle augmente certains poids et compare le surcoût obtenu le long des chemins à la largeur disponible d’un secteur d’étiquettes. »
- **Hypothèse qui rend l’outil applicable** — Les arêtes ont des poids indépendants de même loi sans atomes et le minimum de quatre tirages a un second moment fini. — ancrage : « Les temps des arêtes sont indépendants, de même loi sans atomes sur les réels positifs ou nuls. Le minimum de quatre tirages doit avoir un second moment fini. »
- **Forme d’obstacle levé** — Rendre arbitrairement petite une probabilité que l’existence supposée du chemin maintiendrait positive uniformément. — ancrage : « Sous l’hypothèse d’existence de bigéodésiques, la probabilité de marquer un site resterait minorée par une constante positive, alors que la comparaison la majore, après raffinement de la partition, par une constante divisée par le surcoût, arbitrairement grand. »
- **Ce que l’outil ne donne pas** — Pour la forme limite étudiée dans M2, la preuve de stricte convexité est spécifique aux poids exponentiels.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les deux résultats de la famille

Sur le quadrillage infini $\mathbb Z^2$, chaque arête entre voisins reçoit un temps de traversée aléatoire. Le temps $T(x,y)$ est le coût minimal pour aller de $x$ à $y$, les arêtes pouvant se parcourir dans les deux sens. M1 demande si l’on peut suivre indéfiniment, vers l’avant et vers l’arrière, un chemin dont *chaque* tronçon réalise ce minimum. M2 étudie le contour de la région atteinte depuis l’origine lorsque le temps grandit et que l’on ramène la figure à une échelle fixe. Le paramètre qui grandit est une distance ou un temps sur le réseau infini. [M1, p. 1, théorème 1.1] [M2, p. 3, introduction]

**M1 · Absence simultanée de bigéodésiques.** Supposons les poids indépendants, de même loi sans atomes sur $[0,\infty)$. Pour quatre tirages indépendants $X_1,\ldots,X_4$ de cette loi, écrivons $Y=\min_i X_i$. Si $\mathbb E[Y^2]<\infty$, alors, sur un même événement de probabilité un, il n’existe aucun chemin simple indexé par $\mathbb Z$ dont le tronçon entre les indices $i$ et $j$ réalise $T(v_i,v_j)$ pour tout $i<j$. Cela couvre même des directions choisies après observation des poids. La moyenne d’un poids individuel peut être infinie. La preuve ne suppose aucune régularité du contour limite. Elle augmente certains poids et compare le surcoût obtenu le long des chemins à la largeur disponible d’un secteur d’étiquettes. Sous l’hypothèse d’existence de bigéodésiques, la probabilité de marquer un site resterait minorée par une constante positive, alors que la comparaison la majore, après raffinement de la partition, par une constante divisée par le surcoût, arbitrairement grand. [M1, p. 1, théorème 1.1, p. 2–3 et p. 35–36, équations (80)–(82) et conclusion] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/No-bigeodesics-in-planar-first-passage-percolation-September-24-2026/main.pdf)

**M2 · Régularité de la forme limite.** La norme déterministe $\mu(v)$ exprime le temps asymptotique par unité de distance dans la direction d’un vecteur unitaire $v$. Pour des poids exponentiels indépendants de même taux $\lambda>0$, sa boule unité est strictement convexe et sa frontière est de classe $C^1$. Toute corde joignant deux points distincts du contour passe par l’intérieur, extrémités exclues, et chaque point a une unique droite d’appui. Pour toute loi Gamma de forme $\kappa>0$ et de taux $\lambda>0$ fixés, le manuscrit établit la différentiabilité de Fréchet de $\mu$ en tout vecteur non nul et le contour $C^1$. La preuve de stricte convexité utilise la loi exponentielle. Si une face contenait un segment, le défaut moyen optimal d’une classe de chemins locaux serait à la fois minoré par une constante positive et réduit d’un facteur fixe inférieur à un à chaque changement d’échelle. [M2, p. 3, théorèmes 1.1–1.2, et p. 88, §16] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strict-convexity-and-differentiability-of-the-planar-exponential-first-passage-limit-shape-September-24-2026/main.pdf)

**Articulation des résultats.** Dans le modèle exponentiel, M2 fixe d’abord une direction déterministe. Presque sûrement, les rayons optimaux issus des différents sommets dans cette direction finissent par se rejoindre, et aucune bigéodésique n’a une extrémité dans cette direction. M1 fournit l’exclusion simultanée. On vérifie la compatibilité des hypothèses directement. Pour $t\geq0$, l’indépendance donne $\Pr(Y>t)=e^{-4\lambda t}$, donc $\mathbb E[Y^2]=2/(4\lambda)^2=1/(8\lambda^2)$. Plus généralement, toute loi Gamma de M2 satisfait la condition de M1 puisque $\mathbb E[Y^2]\leq\mathbb E[X_1^2]=\kappa(\kappa+1)/\lambda^2$. M2 en tire aussi des conséquences propres à la géométrie de la forme limite, dont une borne décroissant vers zéro pour la probabilité qu’une géodésique passe par un site éloigné de ses deux extrémités. [M2, p. 6, §2.1, p. 89–90, corollaire 17.1, et p. 91, corollaire 17.3]

## Ce qui se transporte aux cycles

**Fait du manuscrit.** Dans la preuve de la proposition 6.1, M1 isole un arbre fini enraciné dans une réunion de chemins. Si $L$ désigne le nombre de feuilles et $d^+(u)$ le nombre d’enfants du sommet $u$, alors

$$L-1=\sum_{u:\,d^+(u)>0}\bigl(d^+(u)-1\bigr).$$

Chaque sommet sauf la racine a exactement un parent. Compter une fois chaque arête, puis soustraire le nombre de sommets internes, donne l’identité. M1 en déduit que $q$ sommets distincts ayant au moins deux enfants exigent au moins $q+1$ feuilles. Une fois l’arbre construit, cette partie de la preuve vaut pour tout arbre fini enraciné non vide. [M1, p. 25–26, proposition 6.1, équation (56)]

**CYC-0002 · Compter les fusions.** Le laboratoire fournit explicitement un arbre binaire plein dont chaque feuille porte une clause. Dans la preuve du coût, il borne séparément le nombre de nœuds et le nombre de réglages traités à chaque fusion. **Transfert.** Chaque sommet interne contribue exactement $2-1=1$ dans (56). Avec $m\geq1$ feuilles, il y a donc exactement $m-1$ fusions et $2m-1$ nœuds, quel que soit l’ordre de réunion. Le témoin à trois clauses comporte deux fusions et cinq nœuds. Sa première fusion énumère huit réglages, car la somme des deux espaces de bord a dimension trois. L’identité justifie le facteur dû au nombre de fusions dans le calcul du coût. Le facteur $4^w$ dépend de la largeur $w$ des bords et relève d’une autre démonstration. La liste vide, admise par le cycle, se traite séparément. [Preuve du coût de CYC-0002](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0002.md) · [Témoin à trois clauses](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0002-critique.md)

**CYC-0016 · Pourquoi l’effeuillage peut aller au bout.** Dans cinq témoins de glace du laboratoire, les liaisons encore cachées forment un arbre couvrant et un état compatible est connu. **Transfert.** Enracinons cet arbre. Tant qu’une arête subsiste, (56) garantit une feuille, nécessairement distincte de la racine. Cette feuille a une unique liaison indécise. Le quota de deux flèches entrantes y impose son sens, puisque l’état compatible garantit l’existence d’un choix. Retirer la feuille laisse un arbre où l’on recommence. En période deux, j’ai repris le préfixe du générateur et énuméré les $2^{15}=32\,768$ orientations des quinze arêtes cachées sur seize sites. Une seule respecte les quotas. Elle porte le bit 1 sur la liaison 0, et aucune ne porte le bit 0. L’argument justifie l’unicité sous cette hypothèse d’arbre. Pour un ensemble caché contenant des cycles, le laboratoire dispose d’un autre critère fondé sur le flot. [[2 - Constatations du laboratoire/2026-11-28-glace-fleche-forcee|Fiche de CYC-0016]] · [Audit du cycle](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

**Verdict.** L’identité finie de M1 étaye deux étapes déjà établies, le décompte des fusions et l’existence répétée d’une feuille à traiter. Les résultats probabilistes des deux manuscrits portent sur le réseau carré infini. Leur application à une borne de complexité de SAT exigerait encore une traduction préservant la décision et les coûts.

## Portée des contrôles

Lecture ciblée des deux textes paginés, des énoncés, des étapes de preuve et des pièces locales citées. Vérification sur les images PDF à 200 dpi de M1 p. 1, 26 et 35, et de M2 p. 3 et 88–92. Contre-lecture des quantificateurs, des conditions de moment et du cas vide, puis dénombrement direct du témoin de glace en période deux. Les arguments probabilistes complets et les quatre autres tailles de glace n’ont pas été reproduits.

Dans la révision figée, l’index officiel répertorie M2 et la déclaration Lean **OAI.PlanarFPP.manuscriptMain**. Je n’y ai identifié aucune entrée pour M1. Ce relevé documentaire ne fournit ni reçu de compilation examiné ni reproduction locale. Cette fiche et sa contre-lecture relèvent d’un seul lecteur. [Index de formalisation à la révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui appellent leurs références. [M1, p. 38](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/No-bigeodesics-in-planar-first-passage-percolation-September-24-2026/main.pdf#page=38) · [M2, p. 93](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strict-convexity-and-differentiability-of-the-planar-exponential-first-passage-limit-shape-September-24-2026/main.pdf#page=93).

La [liste complète des 26 travaux](../../../laboratoire/02_LITERATURE/premier-passage-planaire-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux suivants interviennent dans les arguments décrits ci-dessus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Daniel Ahlberg, Christopher Hoffman, *Random coalescing geodesics in first-passage percolation* | 2019 | M1 [AH19] · Fournit la classification des géodésiques coalescentes et leurs étiquettes, que la preuve compare après perturbation. M2 [2] · Identifie le résultat qualitatif de passage par un site dans le corollaire sur les points éloignés. | à verser |
| Erik Bates et Sourav Chatterjee, *Fluctuation lower bounds in planar random growth models* | 2020 | M1 [BC20] · Borne le changement de loi produit sous remplacement aléatoire de certains poids. | à verser |
| Robert M. Burton et Michael Keane, *Density and uniqueness in percolation* | 1989 | M1 [BK89] · Guide le comptage qui oppose la densité de branchements au nombre de sorties sur le bord. | à verser |
| Michael Damron, Jack Hanson, *Busemann functions and infinite geodesics in two-dimensional first-passage percolation* | 2014 | M2 [9] · Construit, sous l’hypothèse d’une face plate, le cocycle dominé par les temps de passage. | à verser |
| Michael Damron, Jack Hanson, Philippe Sosoe, *Subdiffusive concentration in first-passage percolation* | 2014 | M2 [11] · Contrôle les fluctuations autour de l’espérance et son écart à la norme limite. | à verser |
| J. van den Berg, H. Kesten, *Inequalities with applications to percolation and reliability* | 1985 | M2 [32] · Borne la probabilité de plusieurs événements de chemin à témoins disjoints. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-212/README.md`](../../../fiches/openai-math-212/README.md)
