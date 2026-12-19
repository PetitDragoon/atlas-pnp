---
aliases:
  - "Un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/16-coupures-affines.md"
---

# Un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées
Statut — Déduction élémentaire avec preuve et contrôle exhaustif sur de petites instances
Relevé — 2026-11-27
Mots-clés — rang de coupure, aplatissement, système affine, XOR, élimination de Gauss, connectivité de matroïde, treillis, matrice aléatoire
Concepts — modele, borne, compression, comptage, verification, barriere, transfert, affine, coupure
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Un grand rang pour tous les partages en deux moitiés impose-t-il un coût élevé pour compter les solutions ?** Certains systèmes d’équations de parité ont un rang de table exponentiel pour tout partage équilibré des variables d’origine. Pourtant, l’élimination sur les équations décide leur compatibilité et donne leur nombre de solutions en temps polynomial.

**Comment calculer le rang de la matrice de communication d’un système de parités compatible ?** Pour Hx = b et une coupure A, B, le rang vaut 2 élevé à rang(H_A) + rang(H_B) − rang(H), sur tout corps. L’exposant mesure la dimension de l’intersection des images binaires.

**Que devient la formule du rang si le système affine est incompatible ?** La matrice de satisfaction est alors entièrement nulle. Le calcul par dimension de l’intersection suppose qu’il existe un second membre commun aux deux côtés.

## En mots simples

On partage les variables d’un système en deux groupes de même taille. Pour chaque choix à gauche, on regarde quels choix à droite complètent une solution. Il existe des systèmes où un nombre exponentiel d’ensembles non vides et disjoints de compléments subsistent quel que soit le partage en deux moitiés. On peut pourtant compter les solutions en travaillant directement sur les équations. Il manque donc un argument reliant le rang de ces tables au coût des calculs que l’on veut étudier.

## Ce qui a débloqué

- **Familles** — algébrisation, probabilités
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Pour un système homogène, on exprime le rang de la table à partir des rangs des blocs de colonnes, puis on borne la probabilité qu’un des blocs équilibrés ait un rang trop faible.
- **Sphère d’accueil** — algèbre, probabilités
- **Outil** — Borner la probabilité d’un bloc de corang élevé simultanément pour tous les partages équilibrés. — ancrage : « Par réunion sur les sous-espaces puis sur les au plus 2^{2m} choix de bloc, la probabilité d’avoir un mauvais bloc est inférieure à 4 × 2^{2m−d²} ≤ 1/2. »
- **Hypothèse qui rend l’outil applicable** — Les colonnes binaires sont tirées indépendamment et uniformément dans la construction d’existence. — ancrage : « Fixons m ≥ 3 et choisissons au hasard les 2m colonnes de H, indépendantes et uniformes dans F₂ᵐ. »
- **Forme d’obstacle levé** — Il fallait imposer un grand rang à toutes les coupures équilibrées d’un même système dont les solutions se comptent facilement. — ancrage : « Un seuil de rang élevé sur toutes les coupures équilibrées peut donc coexister avec ces algorithmes et avec un petit circuit de vérification pour chaque H fixé. »
- **Ce que l’outil ne donne pas** — La borne porte sur les tables des coupures des variables d’origine. La classe d’algorithmes dont ce rang contrôlerait le coût reste à identifier.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce que mesure une coupure

Soit H une matrice binaire à n colonnes. Les contraintes Hx = b sont des équations de parité. Une coupure dite équilibrée dans cette fiche partage les variables en deux moitiés de même taille. Pour un partage quelconque A | B des variables, notons M la table contenant un 1 à la ligne u et à la colonne v lorsque les deux affectations réunies satisfont ces contraintes. Notons r(A), r(B) et r les rangs sur F₂ des blocs H_A, H_B et de H.

**Si le système est compatible, le rang de M sur tout corps K vaut 2^{r(A) + r(B) − r}. Si le système est incompatible, le rang vaut zéro.**

En effet, les 1 de la ligne u sont les solutions de H_B v = b + H_A u. Deux lignes non nulles sont donc identiques ou ont des supports disjoints. Une ligne par support distinct fournit une famille libre sur K. Le nombre de supports est le cardinal de l’intersection de l’image de H_B avec le translaté b + im H_A. Quand elle est non vide, cette intersection est un translaté de im H_A ∩ im H_B. La formule des dimensions donne l’exposant annoncé, car im H_A + im H_B = im H.

Cet exposant est la fonction de connectivité du matroïde des colonnes de H. Kashyap la relie à la mémoire d’un treillis de code sous un ordre des coordonnées. Cette référence porte sur le lien matroïdes–codes. L’argument probabiliste ci-dessous est donné intégralement pour cette fiche. [Kashyap, section 2.2, SIAM Journal on Discrete Mathematics, 2008](https://ece.iisc.ac.in/~nkashyap/Papers/pathwidth.pdf).

## Une réalisation entièrement contrôlée

Prenons comme colonnes de H les mots binaires 1000, 1001, …, 1111 et posons b = 0. Il y a 16 solutions. Parmi les 70 choix de quatre colonnes à gauche, 14 donnent une table de rang 4 et 56 une table de rang 16. Le minimum est atteint par exemple sur les colonnes 1, 2, 3, 4 et le maximum sur 1, 2, 3, 5. Échanger gauche et droite transpose la table. Il reste respectivement 7 et 28 partages sans orientation.

Le script énumère les solutions, construit chaque table entière et calcule son rang exact par élimination sur les rationnels. Il compare ce résultat à la formule calculée par élimination binaire sur les colonnes de H. Puis il teste les 256 matrices binaires 2 × 4, les quatre seconds membres et les seize coupures orientées, vides incluses. Les 16 384 comparaisons concordent, y compris pour les 93 systèmes incompatibles. [Programme](../../../experiences/coupures_affines.py) · [Résultats](../../../experiences/coupures-affines.json).

## Pourquoi le minimum peut être exponentiel

Fixons m ≥ 3 et choisissons au hasard les 2m colonnes de H, indépendantes et uniformes dans F₂ᵐ. Posons d = ⌈√(2m + 3)⌉. Un bloc fixé de m colonnes a un corang au moins d seulement si toutes ses colonnes appartiennent à un même sous-espace de codimension d.

Il existe moins de 4 × 2^{d(m−d)} tels sous-espaces. En effet, chacun est le noyau commun de d formes linéaires indépendantes. Il y a au plus 2^{md} listes ordonnées de d formes, et chaque sous-espace a exactement |GL(d,2)| = 2^{d²} ∏_{j=1}^d (1−2^{−j}) listes qui le définissent. Le produit excède 1/4. Pour d ≥ 2, ses deux premiers facteurs donnent 3/8 et le produit des suivants est au moins 1 − ∑_{j≥3} 2^{−j} = 3/4.

Pour un sous-espace donné, la probabilité que les m colonnes y appartiennent vaut 2^{−dm}. Par réunion sur les sous-espaces puis sur les au plus 2^{2m} choix de bloc, la probabilité d’avoir un mauvais bloc est inférieure à 4 × 2^{2m−d²} ≤ 1/2. Il existe donc H dont chaque bloc a un rang supérieur à m−d. Comme r ≤ m, sur **chaque** coupure m | m le rang de la table de Hx = 0 est au moins 2^{m−2d+2}. Cela donne, à toute taille suffisamment grande, un minimum de rang d’au moins 2^{m−O(√m)}. Le choix asymptotique de H est existentiel.

## Conséquence pour la recherche

Pour H, x et b fournis, vérifier Hx = b coûte O(m²) opérations binaires pour ces dimensions. Pour H et b fournis, Gauss décide la compatibilité et donne le nombre de solutions, zéro ou 2^{2m−r}, en temps polynomial. Un seuil de rang élevé sur toutes les coupures équilibrées peut donc coexister avec ces algorithmes et avec un petit circuit de vérification pour chaque H fixé. Il reste à identifier une classe de représentations dont ce rang borne le coût, et à prouver le passage à la classe d’algorithmes visée.

Ces coupures portent uniquement sur les variables d’origine. Transformer chaque équation de parité en chaîne de contraintes 3-CNF introduit des variables auxiliaires. Même si chaque solution a une extension unique et si le comptage est préservé, l’ensemble des coupures équilibrées change. L’expérience ne fournit aucune borne de rang sur toutes les coupures d’une telle 3-CNF.

## Liaisons

- prolonge : [[1 - Fiches de fond/15-controles-representation|Deux formules qui changent de taille quand on change de représentation]] (renforce le contre-exemple à une seule coupure présenté dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/16-coupures-affines.md`](../../../fiches/16-coupures-affines.md)
