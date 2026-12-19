---
aliases:
  - "Famille 135 · Multiplier des matrices en cinq couches de calcul"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-135/README.md"
---

# Famille 135 · Multiplier des matrices en cinq couches de calcul

Statut — Appui à l’étape de comptage par blocs du cycle 37. La borne inférieure porte sur un modèle arithmétique restreint.
Relevé — 2026-11-28
Mots-clés — multiplication matricielle itérée, homogénéité syntaxique, rang, matrices de transfert, Gap-MCSP
Concepts — modele, borne, restriction, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 28)

## Questions et réponses

**Quelle taille faut-il pour calculer exactement une case d’un long produit de matrices en cinq couches homogènes ?** Le manuscrit associe un rang au polynôme calculé. Les petits circuits imposent un plafond à ce rang, tandis que le comptage des chemins du produit de matrices impose un plancher. Leur comparaison donne la borne de taille en caractéristique zéro.

**Quel polynôme représente le coefficient (1,1) d’une multiplication matricielle itérée ?** Chaque monôme de cette case représente un chemin d’indices qui commence et finit à 1. La somme donne le polynôme formel dans les entrées des matrices.

**Pourquoi la multiplication des matrices de transfert compte-t-elle les parcours compatibles sur le cercle de lampes ?** Une fois l’état au raccord choisi, les choix intérieurs des deux blocs sont indépendants. On multiplie leurs nombres de parcours puis on somme sur l’état commun, avec fermeture au retour.

## En mots simples

Une case du produit additionne les contributions de tous les chemins entre deux indices. Même si des calculs intermédiaires sont partagés, on veut montrer que cinq couches homogènes demandent beaucoup de portes. On mesure combien de directions indépendantes une application linéaire peut produire. Le produit de matrices en exige davantage que ce que permet un petit circuit.

## Ce qui a débloqué

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Transformer une composante du polynôme en application linéaire et comparer le rang permis par le circuit au rang exigé par les chemins.
- **Sphère d’accueil** — algèbre
- **Outil** — À bidegré fixé, différencier avec un groupe de variables et multiplier avec l’autre. — ancrage : « Il conserve les termes d’un bidegré donné, remplace les variables du premier groupe par des dérivations et celles du second par des multiplications. »
- **Hypothèse qui rend l’outil applicable** — Les portes de somme du circuit homogène ne mélangent que des entrées de même degré formel. — ancrage : « Une somme prend une combinaison linéaire d’entrées de même degré formel. »
- **Forme d’obstacle levé** — Obtenir pour la cible un rang assez grand pour contredire le plafond des petits circuits. — ancrage : « Pour le polynôme cible, le dénombrement pondéré de chemins et de quadruplets de chemins donne une borne de rang en sens inverse, par les deux premiers moments de trace. »
- **Ce que l’outil ne donne pas** — Le modèle arithmétique restreint ne donne pas de minoration pour le séparateur booléen considéré.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le coût des cinq couches

**M1, unique manuscrit de la famille.** On multiplie $n$ matrices carrées de côté $n$, dont toutes les entrées sont des variables commutatives distinctes. Le but est de calculer exactement la case $(1,1)$ du produit, comme polynôme formel. Chaque terme décrit un chemin qui part de l’indice 1 et y revient après $n$ pas. Le polynôme $\mathrm{IMM}_{n,n}$ est de degré $n$ dans un espace ambiant de $n^3$ variables, même si certaines entrées des matrices extrêmes n’y figurent jamais. [M1, p. 2, équation (1)] [Manuscrit du 25 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026.pdf)

Le circuit comporte cinq couches successives, somme, produit, somme, produit, somme, avec une seule sortie. Une somme prend une combinaison linéaire d’entrées de même degré formel. Un produit additionne les degrés de ses facteurs avec multiplicité. Les variables ont degré un et les constantes degré zéro. Une annulation conserve le degré attribué à la porte. Le nombre fini d’entrées et de sorties par porte est libre, les portes peuvent être partagées et les formes linéaires du bas peuvent lire toutes les variables. La taille compte les sommets, feuilles incluses. [M1, p. 2, §1.1]

Il existe un seuil absolu $n_0$ tel que, pour **tout** corps de caractéristique zéro et **tout** $n\ge n_0$, chaque circuit de ce modèle calculant $\mathrm{IMM}_{n,n}$ a une taille d’au moins $n^{\sqrt n/400}$. Le théorème initial porte sur $\mathbb C$. Son extension utilise les mineurs entiers d’une matrice de l’opérateur de preuve, dont le rang est le même sur tout corps de caractéristique zéro. Dans l’autre sens, pour tout corps et tout $n\ge2$, il existe un circuit du modèle de taille au plus $n^{\sqrt n+4}$. La complexité en caractéristique zéro est ainsi $n^{\Theta(\sqrt n)}$. Le manuscrit rappelle que le calcul à profondeur libre admet des circuits de taille polynomiale. [M1, p. 2, théorème 1.1 et paragraphe suivant] [M1, p. 19, corollaire 6.1 et proposition 6.2]

**Comment la preuve obtient le minorant.** Le manuscrit sépare les couches matricielles en deux groupes de variables. Il conserve les termes d’un bidegré donné, remplace les variables du premier groupe par des dérivations et celles du second par des multiplications. Il mesure le rang de l’application linéaire obtenue sur un espace de bidegré fixé. Pour un petit circuit, la décomposition des produits par bidegré fait passer les termes par des espaces intermédiaires de dimension contrôlée. Pour le polynôme cible, le dénombrement pondéré de chemins et de quadruplets de chemins donne une borne de rang en sens inverse, par les deux premiers moments de trace. Le paramètre de taille du circuit apparaît en comparant ces deux estimations. [M1, p. 5, équation (2)] [M1, p. 7, proposition 3.1 et lemme 3.2] [M1, p. 11, proposition 4.1 et équation (13)] [M1, p. 19, preuve du théorème 1.1]

## Le raccord utilisé par le cycle 37

**Fait du manuscrit.** Pour construire le circuit du majorant, la proposition 6.2 découpe la chaîne en blocs consécutifs de longueur au plus $\lceil\sqrt n\rceil$. Chaque case du produit d’un bloc additionne les poids des chemins ayant les deux indices de bord prescrits. On multiplie ensuite les cases de blocs consécutifs et on somme sur les indices de raccord. Une même case calculée peut servir à plusieurs chemins. [M1, p. 19–20, proposition 6.2 et démonstration]

**Fait du laboratoire.** Dans le témoin périodique du cycle 37, un bloc contient six lampes. Chacune des fenêtres de trois lampes doit contenir les deux valeurs, et une clause positive impose qu’au moins une des lampes 1, 3 et 5 du bloc soit allumée. Les deux derniers bits lus donnent quatre états possibles. La case $B_{ij}$ compte les parcours qui satisfont le bloc depuis l’état $i$ jusqu’à l’état $j$. La fermeture du cercle demande de revenir à l’état de départ. La trace de $B^t$, pour $t$ blocs, compte chaque mot indexé une fois car ses deux derniers bits imposent son état de départ. [Démonstration du cycle 37, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Inférence de transfert et test.** La case de bloc du manuscrit devient un nombre entier de parcours entre deux états de bord. Pour deux blocs, le choix du premier parcours et celui du second sont indépendants une fois leur état commun fixé. Le produit $B_{ij}B_{ji}$ compte donc les parcours fermés ayant ces deux états aux raccords. La somme sur $j$ donne, pour les états initiaux $00,01,10,11$, respectivement $35,90,107,39$ parcours. Leur somme vaut **271**. Une énumération directe des $2^{12}=4\,096$ mots, en testant les douze fenêtres circulaires et les deux clauses, retrouve **271**. Cette identité justifie la fusion après construction de $B$. Obtenir un comptage polynomial pour tout câblage disjoint reste ouvert dans le cycle. [Rapport du cycle 37](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

## Jusqu’où va la comparaison avec les circuits booléens ?

Dans le cycle 37, la matrice $B$ a dimension quatre et ses entrées sont déjà des comptes. On répète cette même matrice. Spécialiser ainsi des entrées et fermer le chemin conserve l’identité de comptage, mais peut faire chuter le coût du calcul. La minoration de M1 exige des variables distinctes et une largeur qui grandit avec le nombre de matrices. Les cycles 5 et 7 visent encore un autre objet. Leur circuit extérieur lit les $N=2^m$ bits d’une table de vérité à $m$ variables et sépare deux classes promises de tables selon leur complexité intérieure. Il peut utiliser les seize portes booléennes binaires, réutiliser ses fils et choisir librement sa profondeur. Pour y transporter le minorant, il faudrait convertir un petit séparateur correct sur la promesse en un petit circuit arithmétique homogène à cinq couches calculant le polynôme formel. Aucune telle conversion n’apparaît dans les pièces lues. [Cycle 5, modèle et seuil de magnification](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0005.md) · [Cycle 7, partage des portes](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0007.md)

**Verdict.** La construction par blocs de M1 explique une fusion exacte déjà utilisée au cycle 37. Son minorant ne fournit aucune borne nouvelle pour les séparateurs booléens des cycles 5 et 7 ni pour P contre NP.

**Contrôles.** Lecture ciblée du texte paginé, avec contrôle sur le PDF rendu à 200 dpi des pages 2, 5, 11, 19 et 20. La contre-lecture a porté sur le corps, la profondeur, le partage, l’exposant et le passage d’une case à une trace. Le calcul sur douze lampes vérifie la spécialisation indiquée. L’index de formalisation fourni ne contient pas le titre de M1. Aucune compilation Lean locale ni reproduction intégrale de la preuve de rang. Cette fiche relève d’un seul lecteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. [M1, p. 20–22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026.pdf#page=20).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Noam Nisan et Avi Wigderson, *Lower bounds on arithmetic circuits via partial derivatives* | 1995 | M1, p. 4. Antécédent de la mesure de complexité par la dimension d’un espace de dérivées. | à verser |
| Neeraj Kayal, *An exponential lower bound for the sum of powers of bounded degree polynomials* | 2012 | M1, p. 4. Les dérivées décalées motivent l’association d’une dérivation et d’une multiplication. | à verser |
| Ankit Gupta, Pritish Kamath, Neeraj Kayal et Ramprasad Saptharishi, *Approaching the chasm at depth four* | 2014 | M1, p. 4. Autre développement de la mesure par dérivées décalées dont le manuscrit précise sa propre variante. | à verser |
| Prashanth Amireddy, Ankit Garg, Neeraj Kayal, Chandan Saha et Bhargav Thankey, *Low-depth arithmetic circuit lower bounds via shifted partials* | 2022 | M1, p. 4 et 7. Les écarts aux degrés entiers de la méthode des résidus bornent les dimensions intermédiaires dans la factorisation de l’opérateur. | à verser |
| V. Bargmann, *Remarks on a Hilbert space of analytic functions* | 1962 | M1, p. 11. La normalisation des monômes donne le produit scalaire utilisé pour les deux moments de trace. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-135/README.md`](../../../fiches/openai-math-135/README.md)
