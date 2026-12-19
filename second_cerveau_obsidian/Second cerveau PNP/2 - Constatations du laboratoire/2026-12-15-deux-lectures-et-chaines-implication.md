---
aliases:
  - "Deux lectures et des chaînes d’implications · Réserver des variables avant d’attribuer les clauses"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-deux-lectures-et-chaines-implication.md"
---

# Deux lectures et des chaînes d’implications · Réserver des variables avant d’attribuer les clauses

Statut — Cadrage exploratoire interne, sans cycle ni niveau de validation. Démonstration à contre-auditer, antériorité du rapprochement à étudier.  
Relevé — 2026-12-15  
Mots-clés — Mission Floki, 3-SAT stricte, séparateur, copies d’une variable, désaccord, deux lectures de parité, arbre de décision, degré, intersection, sous-espace affine, couplage, Hall, implications, garde, Nullstellensatz, jeu de cailloux réversible  
Concepts — borne, transfert, verification, decision  
Format — 2026-12-15, Codex

## Questions et réponses

**Savoir où les copies d’une donnée diffèrent, puis poser deux questions bien choisies, suffit-il à garder une preuve courte ?** Sur deux paires de chaînes d’implications, le degré nécessaire est au moins la longueur d’une chaîne plus un. En posant des questions successives sur des bits individuels, un nombre logarithmique de questions suffit à obtenir un degré logarithmique.

**Comment rendre vraies plusieurs règles tout en préservant les réponses à des questions déjà posées ?** Réserver une variable pivot par question linéaire indépendante. Donner à chaque règle une variable distincte parmi les autres, puis ajuster les pivots. Un critère de couplage garantit que cette attribution existe.

**Ce surcoût rend-il la formule difficile à décider ?** Non. Fixer la garde expose deux chemins menant chacun d’une valeur à son contraire. La preuve porte sur la manière de représenter une séparation entre deux ensembles de mots.

## En mots simples

Un lecteur vérifie que toutes les copies sont identiques. Un autre accepte lorsque chacune des clauses est satisfaite, même avec des copies différentes. Un séparateur doit donner des réponses opposées sur ces deux ensembles.

Pour forcer un lecteur à se tromper, on lui laisse choisir ses questions. Une fois les réponses données, on change des valeurs d’origine sans modifier les écarts entre copies ni les réponses. Sur la famille ci-dessous, cela permet de transformer tous les mots ayant peu de littéraux faux en mots qui satisfont chaque clause. Le séparateur est donc forcé de s’annuler sur tout un voisinage. Cette annulation impose un degré élevé.

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes

## Ce que le carnet savait déjà

Recherche par les mots « Hall variables clauses », « appariement clauses », « expansion degré Nullstellensatz » et « écarts degré copies ». Le [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|cycle 37]] donne un groupe distinct à chaque règle. Le [[2 - Constatations du laboratoire/2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees|cadrage sur les copies]] transforme un séparateur en identité polynomiale. Par le sens, sur dix résultats :

- « Quand peut-on réserver deux variables et satisfaire toutes les clauses en attribuant à chacune une variable différente ? » retrouve le cycle 37 en troisième position et la fiche 65 sur les arbres en deuxième.
- « Comment prouver une contradiction entre deux longues chaînes d'implications en les coupant par le milieu ? » retrouve la largeur en résolution, mais ne propose pas le jeu réversible sur un chemin.

Le premier outil s’applique après avoir réservé les pivots des questions. La preuve du jeu réversible complète la comparaison avec un accès libre aux valeurs.

## Modèle

Un mot brut donne un bit à chaque occurrence avant négation. $P$ est l’ensemble des mots cohérents $p(x)$ où toutes les copies d’une variable ont la même valeur. $Q$ regroupe les mots qui satisfont toutes les clauses avec leurs propres bits. Un séparateur est une fonction $h$ valant 1 sur $P$ et 0 sur $Q$, libre ailleurs. On mesure son degré multilinéaire global sur $\mathbb F_2$.

Pour chaque variable, choisir une occurrence de référence. Le lecteur connaît tous les écarts avec cette référence. Il peut poser au plus $q$ questions, chacune donnant la parité d’un sous-ensemble des références. Le choix dépend librement des écarts et des réponses précédentes. Traitement déterministe exact. Le coût des écarts et le nombre de variables touchées par une question sont distincts du nombre de réponses.

## Lemme proposé pour une formule quelconque

Pour une formule insatisfaisable sans clause vide et à variables distinctes dans chaque clause, écrire $\Gamma(J)$ pour les variables touchées par un ensemble $J$ de clauses. Poser

$$\lambda_q=\min\{|\Gamma(J)|:\ J\ne\varnothing,\ |\Gamma(J)|< |J|+q\}.$$

Cet ensemble est non vide, car un couplage donnant à chaque clause sa propre variable rendrait la formule satisfaisable. Alors **tout séparateur à au plus $q$ questions a degré au moins $\lambda_q$**.

1. Prendre un mot $w$ avec moins de $\lambda_q$ occurrences de littéraux faux. Soit $S$ l’ensemble des variables qui portent au moins une telle occurrence. Toute clause ayant une variable hors de $S$ conserve un littéral vrai quand on modifie seulement les variables de $S$.
2. Exécuter le lecteur sur $w$. Une translation $w\mapsto w+p(x)$ ne change aucun écart. Pour conserver les réponses observées, imposer à $x$, nul hors de $S$, les équations homogènes des questions de cette exécution. Celles-ci suffisent par induction sur l’historique, même pour des questions adaptatives.
3. Réserver les colonnes pivots sur $S$, au plus $q$. Pour toute sous-famille non vide $J$ des clauses entièrement dans $S$, on a $|\Gamma(J)|<\lambda_q$, donc $|\Gamma(J)|\ge |J|+q$. Après réservation il reste au moins $|J|$ voisins. Le [théorème de Hall](https://doi.org/10.1112/jlms/s1-10.37.26) attribue une variable libre distincte à chaque clause intérieure.
4. Régler la translation de chaque variable attribuée pour rendre vrai son littéral dans sa clause. Fixer les autres variables libres et résoudre les pivots. Le nouveau mot appartient à $Q$, avec le même parcours du lecteur. Ainsi $h(w)=0$.
5. Le passage des bits bruts aux indicatrices de littéraux faux inverse éventuellement certains bits et conserve le degré. Comme $h$ s’annule sur tous les supports de taille inférieure à $\lambda_q$, tous ses coefficients de ces tailles sont nuls par inversion sur les sous-ensembles. Elle vaut 1 sur $P$, donc son degré est au moins $\lambda_q$.

Le choix adaptatif ne s’annule que le long d’une exécution donnée. Les pivots et le couplage peuvent dépendre du mot.

## Famille explicite, longueur $L\ge 3$

Prendre un bit de garde $z$. Pour $b=0,1$, prendre un pivot $u_b$ et deux chemins de $L$ implications, l’un de $u_b$ à $\neg u_b$, l’autre de $\neg u_b$ à $u_b$. Chaque chemin a $L-1$ variables internes neuves. Écrire chaque implication $a\to c$ de la branche $b$ comme une clause

$$[z\ne b]\ \lor\ \neg a\ \lor\ c.$$

Il y a $4L-1$ variables, $4L$ clauses ternaires sur des supports distincts, et $12L$ occurrences. Chaque valeur de la garde active deux chemins contradictoires. Pour rendre fausse une seule clause choisie, activer sa branche et donner au chemin correspondant les valeurs 1 jusqu’au saut choisi, puis 0. L’autre chemin peut passer de 0 à 1 sans descente. Cela prouve la minimalité par retrait.

**Deux lectures.** Hors garde, les supports sont deux paires de cycles simples de longueur $L$, chaque paire partageant seulement son pivot. Un sous-ensemble non vide d’arêtes sans cycle a au moins une extrémité de plus que d’arêtes, puis la garde ajoute une variable. Une sous-famille qui manque le seuil de Hall pour $q=2$ contient donc un cycle, et un tel cycle suffit. Ainsi $\lambda_2=L+1$. Pour le minimum $D_2$ de degré,

$$L+1\le D_2\le 8L+1.$$

La borne haute est le produit des tests d’égalité des copies avec leur référence, un facteur par occurrence non représentative. Il vaut 1 exactement sur $P$. Il ne demande aucune question après les écarts.

**Accès libre.** Poser $k=\lceil\log_2 L\rceil$. Pour un chemin, décomposer le défaut de ses extrémités en coupant au milieu $b'$ via

$$a(1+c)=(1+c)a(1+b')+a\,b'(1+c).$$

Les deux demi-chemins ajoutent au plus un facteur par niveau. À chaque feuille, multiplier la violation de l’implication par $[z=b]$ en utilisant les trois occurrences de la clause. Lire les facteurs des niveaux précédents sur des références. Additionner modulo deux sur les quatre chemins. Sur $Q$ chaque terme est nul. Sur $P$, les deux chemins actifs donnent $u_b$ et $1+u_b$ et les autres zéro. Le degré est au plus $3+k$.

**Seulement $2+k$ questions successives.** Lire $z$ puis le pivot actif via les références. Choisir le chemin qui commence à 1 et finit à 0. Lire le milieu et conserver une moitié allant de 1 à 0. À l’arrivée, les références rendent une clause fausse. Répondre 1 si ses trois copies effectives la rendent également fausse. Cette dernière vérification utilise seulement les écarts et les réponses déjà reçues. Le test vaut 1 sur $P$ et 0 sur $Q$. Comme polynôme sur les mots bruts, sommer les indicatrices des chemins de décision multipliées par la violation brute de leur clause. Le degré vaut au plus $5+k$. Ce lecteur diffère du polynôme précédent.

**Pourquoi le logarithme subsiste avec accès libre.** Si un séparateur a degré $d$, chacun de ses monômes en indicatrices de littéraux faux contient une clause entière. En effet, sur tout autre support, le mot et tous ses sous-supports appartiennent à $Q$. Regrouper les monômes par une clause qu’ils contiennent et identifier les copies donne $1=\sum_j v_j b_j$ sur les variables d’origine, où $v_j$ est le produit des trois indicatrices de la clause et $\deg b_j\le d-3$.

Fixer la garde, un pivot et les autres chemins pour laisser un seul chemin de 1 à 0. Avec $s=L-1$ variables intérieures, ses violations sont $1+x_1$, $x_i(1+x_{i+1})$ pour $1\le i<s$, et $x_s$. Après réduction booléenne, chaque terme issu d’un monôme multiplicateur est soit nul, soit une paire de monômes reliés par ajout ou retrait de la première variable ou d’une variable dont la précédente est présente, soit un monôme contenant $x_s$ pour le dernier terme. Tous ont degré au plus $d-1$ car la garde a disparu.

Relier les deux monômes de chaque paire, et chaque monôme terminal à un sommet spécial. L’identité force un chemin du monôme vide à ce sommet, par parité des degrés du multigraphe. En interprétant les indices présents comme des cailloux, on atteint $s$ avec au plus $d-1$ cailloux. Le [corollaire 2 de Li, Tromp et Vitányi](https://arxiv.org/pdf/quant-ph/9703009#page=7) donne $L-1\le 2^{d-1}-1$. Cela reprend le mécanisme de la [correspondance entre Nullstellensatz et cailloux réversibles](https://arxiv.org/abs/2001.02481). Ainsi

$$1+k\le D_{\rm libre}\le 3+k,\qquad 1+k\le D_{2+k}\le 5+k.$$

| Longueur | Variables | Clauses | Degré avec deux questions, au moins | Questions de la recherche par moitiés | Degré de cette recherche, au plus | Degré libre |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 63 | 64 | 17 | 6 | 9 | 5 à 7 |
| 256 | 1 023 | 1 024 | 257 | 10 | 13 | 9 à 11 |
| 1 024 | 4 095 | 4 096 | 1 025 | 12 | 15 | 11 à 13 |

## Transport de toute 3-CNF stricte

Le même argument s’applique sans garde commune. Soit $F$ une 3-CNF dont chaque clause utilise trois variables distinctes. Pour chaque clause $A\lor B\lor C$, installer un module indépendant formé de deux chemins opposés comme ci-dessus, avec pivot et variables intérieures propres. Pour chaque implication $a\to c$, écrire une clause $g\lor\neg a\lor c$. Distribuer les gardes parmi $A,B,C$, chacune au moins une fois. Pour fixer la présentation, choisir sur les trois premières implications du premier chemin les gardes $A,C,B$, puis répéter ces trois gardes périodiquement sur la liste des $2L$ implications. Appeler $F_L$ la formule obtenue. La taille est linéaire en $L$ fois le nombre de clauses.

**Projection exacte.** Si les trois gardes sont fausses, le module exige deux implications incompatibles. Sinon choisir une implication dont la garde est vraie. Orienter le pivot pour que son chemin parte de 1 et arrive à 0. Faire l’unique descente sur cette implication et rendre l’autre chemin croissant au sens large. Les extensions s’assemblent car les variables ajoutées sont privées. L’élimination existentielle de ces variables rend exactement $F$, mot par mot.

**Bornes proposées pour $F$ insatisfaisable.** Noter $D_q(F)$ le degré minimal à $q$ questions et $D_*(F)$ le minimum sans contrainte de lecture. Toujours avec $k=\lceil\log_2 L\rceil$,

$$D_2(F_L)\ge L+1,\qquad
\max(D_*(F),1+k)\le D_*(F_L)\le D_*(F)+2+k.$$

- Le minorant de Hall reste valable. Les arêtes privées sont une forêt dès que le nombre de variables touchées est inférieur à $L+1$. La moindre sous-famille non vide ajoute au moins une variable de garde, distincte de tous les sommets privés.
- En fait $D_q(F)\le D_q(F_L)$ pour tout $q$. Pour le voir, construire une application affine des mots bruts de $F$ vers ceux de $F_L$. Une garde recopie **l’occurrence** du littéral correspondant de sa clause d’origine, avec son signe. Noter $A,B,C$ les valeurs de vérité de ces littéraux. Donner au premier chemin les valeurs $1,1+A,B,0,\ldots,0$ et au second $0,\ldots,0,1$. Les descentes éventuelles du premier et du troisième saut sont protégées respectivement par $A$ et $B$. Le deuxième saut échoue exactement si $A=B=C=0$. Le second chemin n’a aucune descente. Cela envoie $Q$ dans $Q_L$ et $P$ dans $P_L$. La partie linéaire envoie les translations cohérentes dans les translations cohérentes. Les nouveaux écarts sont donc déterminés par les anciens, et chaque parité de références se simule par au plus une parité des anciennes références et une correction connue. La composition affine n’augmente pas le degré.
- Pour la borne $1+k$, fixer toutes les variables d’origine à un mot quelconque et tous les pivots à 1. Satisfaire les seconds chemins de façon monotone. Identifier les premiers chemins, position par position, à une seule chaîne de 1 vers 0. Dans l’identité polynomiale, chaque violation devient zéro ou l’une des violations de cette chaîne. Le même argument de cailloux s’applique.
- Pour la borne haute, partir d’un séparateur libre de degré $d$ pour $F$. En regroupant ses monômes, obtenir $1=\sum_j v_j b_j$ sur les mots cohérents avec $\deg b_j\le d-3$. Dans le module de $j$, appliquer la décomposition au milieu à ses deux chemins. À chaque feuille, multiplier la violation **brute** de l’implication gardée par les deux facteurs de fausseté des autres gardes. Sur les copies cohérentes, la somme du module est $v_j$, car chaque feuille porte désormais le produit des trois facteurs de fausseté et les deux défauts des chemins somment à 1. Sur $Q_L$ chaque feuille vaut zéro. Multiplier chaque module par son $b_j$ relevé sur des occurrences de référence des variables d’origine. Le degré total est au plus $(3+2+k)+(d-3)$. Les variables absentes de toute clause sont omises.

**Conséquence.** Prendre pour $F$ les huit clauses qui interdisent chacune une affectation de trois bits. Le XOR des huit violations est un séparateur de degré trois. Après transformation, le minimum libre est logarithmique en $L$ et le degré avec deux questions est linéaire en $L$, puisque le produit de cohérence donne aussi un majorant linéaire pour cette base fixe. Avec deux copies disjointes d’une telle base, aucune variable n’est commune à toutes les clauses. Cette dernière variante est déconnectée. Pour une base connexe sans variable commune, remplacer dans les huit clauses **une seule** clause $A\lor B\lor C$ par $(A\lor B\lor t)\land(\neg t\lor C\lor s)\land(\neg t\lor C\lor\neg s)$, avec $t,s$ neufs. La projection de ces trois clauses est exactement la clause remplacée. Il reste à éliminer la forte fréquence des variables d’origine si l’on veut une famille à occurrences bornées.

Cette transformation donne un test de robustesse pour les mesures de difficulté. Un grand degré à deux questions peut être créé en changeant seulement la présentation. Le passage par un tel degré ne fournit donc aucune borne intrinsèque sur le coût de décider la formule initiale.

## Contrôles et suite

[Programme](../../../experiences/lectures_chaines_implications.py) à lancer avec `python3 -B experiences/lectures_chaines_implications.py`. Aux longueurs 3 et 4, parcours des 7 807 et 213 053 mots de poids au plus $L$ en indicatrices de fausseté. Pour ceux hors de $Q$, le programme vérifie tous les noyaux de deux lignes sur les variables actives et cherche directement une translation acceptable. Cela donne respectivement 180 et 26 592 couples mot–noyau. Il vérifie aussi le seuil de couplage par recherche de sous-familles jusqu’à $L=6$, tous les mots cohérents jusqu’à $L=4$, des mots échantillonnés ensuite, chaque retrait et chaque feuille aux neuf longueurs choisies jusqu’à 1 024. Ce ne sont pas des calculs de degrés minimaux exacts.

**Limites.** La classification des [2-CNF minimalement incompatibles](https://arxiv.org/abs/2003.03639) est un précédent pour les bases. L’argument de cailloux est classique. L’antériorité du compromis dans ce modèle de copies et de questions n’est pas tranchée. Les bornes portent sur des fonctions de séparation attachées à des formules déjà connues comme impossibles. La garde suffit à décider facilement ces exemples.

Pour le transport, le programme vérifie les huit choix de signes et les huit mots bruts d’une clause aux neuf longueurs. Jusqu’à $L=6$, il énumère aussi toutes les extensions d’une clause, vérifie la projection et la valeur du polynôme du module sur les mots cohérents.

**Test suivant.** Pour trois questions, une seule clause donne déjà $\lambda_3\le 3$. Cela marque la limite de cet argument. Il reste à déterminer si trois questions suffisent pour un degré logarithmique sur les deux branches initiales, ou à construire une obstruction portant sur plusieurs clauses simultanément.

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Les 256 combinaisons du cercle : trouver un réglage et les compter tous]] (applique après réservation des variables pivots le couplage étudié dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees|Séparer des copies incohérentes · Combien de valeurs faut-il garder pour un certificat de faible degré ?]] (utilise le passage aux identités polynomiales sur les mots cohérents de)
- compare : [[2 - Constatations du laboratoire/2026-12-15-deux-lectures-et-rang-des-differences|Deux questions de parité sur les graphes cubiques · Rang des différences et choix successifs]] (compare l’effet des deux mêmes lectures sur des formules différentes de celles de)
- compare : [[1 - Fiches de fond/65-projection-des-arbres-de-clauses|Quand un arbre de clauses se résume-t-il à une clause de frontière ?]] (rapproche l’élimination des variables privées de la projection des clauses étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-deux-lectures-et-chaines-implication.md`](../../../fiches/2026-12-15-deux-lectures-et-chaines-implication.md)
