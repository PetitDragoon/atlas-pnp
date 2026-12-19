---
aliases:
  - "Famille 098 · Quand un compact résiste à la réduction de dimension"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-098/README.md"
---

# Famille 098 · Quand un compact résiste à la réduction de dimension

Statut — Prépublication étudiée. Appui conditionnel à l’analyse d’une représentation géométrique des clés de CYC-0003.  
Relevé — 2026-11-28  
Mots-clés — problème de Lang–Plaut, espace de Hilbert, doublement, plongement bi-lipschitzien, empilement  
Concepts — compression, borne, modele, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 25)

## Questions et réponses

**Si chaque boule se couvre par un nombre borné de boules deux fois plus petites, peut-on garder toutes les distances à un facteur fixe près avec un nombre fini de coordonnées ?** Le manuscrit construit un ensemble où le nombre de petites boules reste borné à toutes les échelles. Quels que soient la dimension choisie et le facteur de distorsion admis, un plongement de cet ensemble obligerait à loger trop de points séparés dans une boule. Le passage à un témoin compact utilise des sous-ensembles finis.

**Quelle contrainte d’empilement doit vérifier un codage euclidien des clés binaires de largeur w ?** Pour un codage dans ℝᵏ de distorsion D sur la racine de la distance de Hamming, les 2 puissance w images séparées imposent 2 puissance w au plus égal à (1+2D√w) puissance k.

**Cette contrainte métrique s’applique-t-elle à toute écriture d’une table de clés SAT ?** Elle suppose que le codage conserve les distances avec la distorsion prescrite. Le nombre d’enregistrements distincts à écrire est une obligation différente, traitée par le cycle 3.

## En mots simples

À chaque échelle, il suffit de peu de petites boules pour recouvrir une grande boule de l’ensemble. Cette propriété pourrait laisser croire que quelques coordonnées suffisent aussi à représenter les points. Pourtant, à des échelles successives, la construction fait apparaître des directions différentes. Si on essaie de les représenter avec un nombre fixé de coordonnées, trop de points doivent rester séparés dans une même boule. Le volume disponible interdit cet empilement.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Comparer les volumes des boules disjointes autour des vecteurs de déplacement à celui de la boule qui les contient. — ancrage : « Des boules ouvertes de rayon $1/2$ autour de ces vecteurs sont disjointes et tiennent dans la boule de rayon $D+1/2$. »
- **Hypothèse qui rend l’outil applicable** — Espacer les niveaux pour qu’un seul niveau intermédiaire contribue au recouvrement à une échelle donnée. — ancrage : « Les niveaux décroissent si vite qu’à un rayon d’observation donné un seul niveau intermédiaire intervient dans le recouvrement. »
- **Forme d’obstacle levé** — Maintenir un recouvrement borné à toute échelle tout en excluant chaque dimension et chaque distorsion finies. — ancrage : « Quels que soient la dimension choisie et le facteur de distorsion admis, un plongement de cet ensemble obligerait à loger trop de points séparés dans une boule. »
- **Ce que l’outil ne donne pas** — L’argument de compacité extrait un témoin fini pour chaque couple dimension–distorsion sans en donner l’effectif.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages d’emploi de M1, p. 5–6 pour la différentiation et p. 11 pour le transfert des témoins finis.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J. Heinonen, *Lectures on Lipschitz Analysis* | 2005 | M1, p. 5–6. La différentiabilité presque partout et l’intégration le long des segments permettent de comparer les déplacements portés par deux bandes. [M1, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-doubling-Hilbert-subset-with-no-finite-dimensional-bi-Lipschitz-embedding-September-25-2026/main.pdf#page=13) | à verser |
| T. Tao, *245A, Notes 5: Differentiation theorems* | 2010 | M1, p. 5. La différentiation des intégrales donne un point où l’écart quadratique moyen des dérivées à leurs valeurs au point tend vers zéro. [M1, réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-doubling-Hilbert-subset-with-no-finite-dimensional-bi-Lipschitz-embedding-September-25-2026/main.pdf#page=13) | à verser |
| A. Dvoretzky, *Some results on convex bodies and Banach spaces* | 1961 | M1, p. 11. Le théorème de Dvoretzky place chaque témoin euclidien fini dans l’espace de départ choisi avec une distorsion strictement inférieure à deux. [M1, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-doubling-Hilbert-subset-with-no-finite-dimensional-bi-Lipschitz-embedding-September-25-2026/main.pdf#page=13) | à verser |
| F. Catrina, S. Ostrovska et M. I. Ostrovskii, *Dvoretzky-type theorem for locally finite subsets of a Hilbert space* | 2025 | M1, p. 11. Le théorème 1.1 est la formulation du résultat précédent employée pour ces témoins. [M1, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-doubling-Hilbert-subset-with-no-finite-dimensional-bi-Lipschitz-embedding-September-25-2026/main.pdf#page=13) | à verser |

## Ce que démontre le manuscrit

Peut-on décrire un nuage de points par un nombre fini de coordonnées en conservant toutes ses distances à un facteur près ? Le seul manuscrit de la famille, signé OpenAI le 25 septembre 2026, répond à la question de Lang–Plaut pour les ensembles à *doublement borné*. Cette hypothèse signifie que chaque boule se couvre par un nombre borné de boules de rayon moitié, centrées dans l’ensemble. Le théorème 1 construit un même ensemble $S$ de l’espace de Hilbert réel $\ell_2$, avec une constante de doublement d’au plus 76 800. Pour tout entier $k\ge 1$ et tout facteur fini $D\ge 1$, il est impossible de trouver une application $f:S\to\mathbb R^k$ et une échelle $a>0$ satisfaisant, pour chaque paire $x,y$, les deux inégalités $a\,d(x,y)\le\|f(x)-f(y)\|\le Da\,d(x,y)$. La distance $d$ est celle d’origine. [M1, p. 1, définition et p. 2, théorème 1]. [Manuscrit original](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-doubling-Hilbert-subset-with-no-finite-dimensional-bi-Lipschitz-embedding-September-25-2026/main.pdf)

La construction place des bandes colorées sur un plan. Chaque couleur autorise un déplacement dans une direction orthogonale propre au niveau et à la couleur. Les niveaux décroissent si vite qu’à un rayon d’observation donné un seul niveau intermédiaire intervient dans le recouvrement. Pour exclure un plongement proposé, on fixe sa dimension $k$ et sa distorsion $D$, puis on choisit un nombre de couleurs $N>(1+2D)^k$. Sur des lignes bien choisies, la comparaison des dérivées rend presque constants les déplacements relatifs des couleurs. Les croisements fournissent alors $N$ vecteurs de norme au plus $D$, deux à deux distants de plus de 1. Des boules ouvertes de rayon $1/2$ autour de ces vecteurs sont disjointes et tiennent dans la boule de rayon $D+1/2$. La comparaison des volumes impose $N\le(1+2D)^k$, d’où la contradiction. [M1, p. 4, proposition 2, p. 6, lemme 3 et (7), p. 7, proposition 4, p. 9, figure 1 et fin de preuve.]

Le témoin **compact** est un autre ensemble. Pour chaque $k$ et chaque $D$ fixés, la compacité d’un produit de boules fermées donne un sous-ensemble fini de $S$ qui exclut ce couple de paramètres. Cette étape ne chiffre pas le nombre de points nécessaire. L’auteur place ces témoins, à des échelles décroissantes, dans tout espace de Banach réel $B$ de dimension infinie et ajoute leur point limite. Le compact obtenu dépend de $B$, mais il exclut simultanément toute cible normée réelle de dimension finie à toute distorsion finie. Une constante universelle de doublement admissible est $1+6\,(76\,800)^8$. Séparément, le corollaire 5 réalise le premier ensemble $S$ isométriquement dans chaque espace de fonctions $L_p([0,1];\mathbb R)$ pour $1\le p<\infty$. [M1, p. 10, corollaires 5 et 6, p. 11, témoins finis, p. 12, borne de recouvrement.]

## Ce que mesure le laboratoire

CYC-0003 étudie une clause $(x_i\lor x_j\lor y_{ij})$ pour chaque paire parmi $n\ge3$ sommets, avec une variable $y_{ij}$ privée. Clauses et arbre de fusion occupent $\Theta(n^2\log n)$ bits. Quel que soit l’arbre, une coupure expose au moins $\lceil 2n/3\rceil$ variables communes. Chacune de leurs affectations se prolonge en mettant à 1 les variables privées. La récurrence qui écrit une case par clé positive doit donc écrire au moins $2^{\lceil 2n/3\rceil}$ cases. Un comptage par symétrie résout la même famille en temps polynomial. [Énoncé du modèle](../../../laboratoire/01_PROBLEM/cycle-0003/spec.md) · [Rapport de CYC-0003](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md)

## Quel argument se transporte ?

**Inférence.** On peut reprendre la comparaison de volumes de M1 pour tester une représentation précise. Les clés sur $w$ variables sont les $2^w$ sommets du cube binaire. Dans leurs coordonnées usuelles, la distance euclidienne est la racine du nombre de bits différents. Supposons qu’un codage de ces clés dans $\mathbb R^k$ conserve cette distance avec distorsion $D$. Après normalisation, les images sont deux à deux distantes d’au moins 1 et se trouvent toutes à distance au plus $D\sqrt w$ de l’image de la clé nulle. Le même argument des boules ouvertes donne

$$2^w\le (1+2D\sqrt w)^k.$$

**Test sur la coupure triangle–étoile du cycle, $n=4$.** L’énumération des trois bits du triangle et de ses trois variables privées donne, par ordre lexicographique des clés, les nombres de prolongements $1,4,4,8,4,8,8,8$. Les huit clés sont présentes. Leurs carrés de distances entre clés distinctes valent 1, 2 ou 3. Pour un codage isométrique sur une droite, la borne exigerait $8\le1+2\sqrt3\simeq4{,}46$. Un tel codage est donc impossible. En revanche, la table peut identifier chaque clé par sa simple écriture binaire et le compteur par symétrie peut regrouper des clés. Sa correction n’impose aucune conservation des distances.

**Verdict.** L’empilement de M1 fournit un test de dimension pour un codage métrique des clés. La borne d’écriture de CYC-0003 porte sur les enregistrements distincts et demeure justifiée par sa propre preuve. Aucun gain sur le coût de fusion ou de décision de SAT n’est établi.

## Contrôles et portée

Lecture du texte paginé de M1 (13 pages), puis contrôle visuel à 200 dpi des pages PDF 2, 9, 10 et 11. La contre-lecture a porté sur l’ordre des quantificateurs, la séparation stricte de la figure 1, la différence entre $S$ et le compact, et la portée du modèle local. Le calcul sur les huit clés a été effectué directement. L’index officiel signale les déclarations `OAI.DoublingHilbert.main` et `OAI.CompactBanach.main`. Cette lecture de l’index ne vérifie ni les sources Lean ni un journal de compilation. La comparaison a été menée par un seul lecteur, sans recompilation locale ni audit indépendant. [Index des formalisations](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-098/README.md`](../../../fiches/openai-math-098/README.md)
