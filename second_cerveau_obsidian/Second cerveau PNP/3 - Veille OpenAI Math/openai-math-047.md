---
aliases:
  - "Famille 047 · Annulation de Zariski et fibrations affines sur les complexes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-047/README.md"
---

# Famille 047 · Annulation de Zariski et fibrations affines sur les complexes

Statut — Aucun appui établi pour une conclusion P/NP.  
Relevé — 2026-11-28  
Mots-clés — cylindre algébrique, coordonnée stable, fibre, projection booléenne  
Concepts — affine, transfert, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 20)

## Questions et réponses

**Peut-on retrouver un espace affine en retirant une droite de son produit avec cette droite ?** Les coordonnées du produit peuvent mélanger les deux facteurs. Le manuscrit construit un espace de dimension quatre dont le produit avec une droite admet cinq coordonnées polynomiales indépendantes, alors que l’espace initial n’en admet pas quatre qui l’identifient à l’espace affine.

**Un anneau A dont l’extension polynomiale A[w] est un anneau de polynômes est-il lui-même polynomial ?** Le contre-exemple complexe a dimension quatre et n’est pas un anneau de polynômes, alors que A[w] est isomorphe à l’anneau de polynômes en cinq variables.

**Pourquoi le défaut de coordonnées de cette fibration diffère-t-il d’un mot public sans témoin privé ?** Les fibres des morphismes considérés ont déjà un point sur leur corps résiduel. La difficulté porte sur des coordonnées variant algébriquement avec la base. Le cycle 38 doit décider la non-vacuité de chaque fibre booléenne.

## En mots simples

On ajoute une direction libre à un espace et on réussit alors à lui donner des coordonnées ordinaires. Ces coordonnées peuvent mélanger la direction ajoutée avec les anciennes. Pour prouver que le mélange est indispensable, on examine ce qu’imposeraient des coordonnées sur l’espace de départ. Elles y entraîneraient une opération dont les poids possibles sont incompatibles avec les équations.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Construire les coordonnées du cylindre, puis chercher sur l’anneau gradué la conséquence qu’auraient quatre coordonnées avant stabilisation.
- **Sphère d’accueil** — algèbre
- **Outil** — Déduire de quatre coordonnées l’existence d’une dérivation et exclure son poids par rigidité. — ancrage : « Leur existence produirait, sur un anneau auxiliaire, une dérivation localement nilpotente non nulle de décalage de poids $q\leq 0$, dont le carré annule un élément fixé $v$. »
- **Hypothèse qui rend l’outil applicable** — Le décalage de poids forcé doit être non positif. — ancrage : « La condition sur le signe est indispensable puisque la remarque 5.3 exhibe une dérivation de décalage $+2$ dont le carré annule bien $v$. »
- **Forme d’obstacle levé** — Séparer l’existence de coordonnées sur le produit de leur existence avant l’ajout de la droite. — ancrage : « Le manuscrit construit un espace de dimension quatre dont le produit avec une droite admet cinq coordonnées polynomiales indépendantes, alors que l’espace initial n’en admet pas quatre qui l’identifient à l’espace affine. »
- **Ce que l’outil ne donne pas** — L’obstruction au choix de coordonnées ne décide pas si une fibre booléenne contient un témoin.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. Les repères entre crochets renvoient à la numérotation des sources. [M1, p. 27–29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-failure-of-complex-affine-space-cancellation-September-23-2026/paper.pdf#page=27)

Le tableau reprend 7 travaux décisifs. La [liste complète des 17 travaux](../../../laboratoire/02_LITERATURE/annulation-espace-affine-travaux-anterieurs.md) donne le rôle de chacun.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| H. Bass, E. H. Connell et D. L. Wright, *Locally polynomial algebras are symmetric* | 1976 | M1 [3] · Une algèbre localement polynomiale devient l’algèbre symétrique d’un module projectif (p. 27). | à verser |
| A. K. Dutta et A. Lahiri, *On residual and stable coordinates* | 2021 | M1 [6] · Une coordonnée résiduelle devient une coordonnée après un ajout de variable (p. 2 et 5). | à verser |
| E. Edo et S. Vénéreau, *Length 2 variables of A[x,y] and transfer* | 2001 | M1 [7] · Dernier transfert de coordonnées dans la construction du cylindre (p. 7). | à verser |
| Sh. Kaliman et L. Makar-Limanov, *AK-invariant of affine domains* | 2007 | M1 [15] · Passage d’une dérivation filtrée à une dérivation homogène (p. 11). | à verser |
| R. C. Mason, *Diophantine Equations over Function Fields* | 1984 | M1 [19] · Inégalité sur les degrés des polynômes dans l’argument de rigidité (p. 21). | à verser |
| W. W. Stothers, *Polynomial identities and Hauptmoduln* | 1981 | M1 [23] · Inégalité polynomiale démontrée par le wronskien (p. 21). | à verser |
| A. A. Suslin, *Projective modules over a polynomial ring are free* | 1976 | M1 [24] · Liberté du module projectif nécessaire pour exclure la trivialité locale (p. 27). | à verser |

## Ce que montre le manuscrit

Si le produit d'une variété $X$ avec une droite est un espace affine, peut-on en retirer la droite et conclure que $X$ était déjà un espace affine ? M1, unique manuscrit de la famille, donne un contre-exemple explicite sur les complexes. L'isomorphisme du produit peut mélanger les coordonnées. Il ne donne alors aucun moyen de retrouver la droite qui a été ajoutée. [M1, p. 1, équation (1.1) et introduction] [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-failure-of-complex-affine-space-cancellation-September-23-2026/paper.pdf)

Dans l'anneau $P=\mathbb C[p,s,u,F,J]$ à cinq variables indépendantes, on pose $x=s^2+u^3+p^2F$, puis $H=x^2F-(1+2sx)J-p^2J^2-pu$. L'hypersurface $X$ d'équation $H=0$ a pour anneau $A=P/(H)$. Cet anneau est intègre et de dimension quatre. Pour une indéterminée indépendante $w$, l'anneau $A[w]$ est isomorphe à un anneau de polynômes en cinq variables sur $\mathbb C$, alors qu'aucun isomorphisme de $\mathbb C$-algèbres n'identifie $A$ à un anneau de polynômes en quatre variables. Le même $H$ peut faire partie d'un système de coordonnées de $P[w]$, et d'aucun système de coordonnées de $P$. Une seule équation fixée témoigne de ces deux échecs. La dimension quatre est celle de $X$, sans paramètre de taille d'entrée. [M1, p. 2, équation (1.2), théorème 1.1 et corollaire 1.2]

Le manuscrit construit les cinq coordonnées du cylindre. Pour exclure quatre coordonnées sur $X$, il raisonne par l'absurde. Leur existence produirait, sur un anneau auxiliaire, une dérivation localement nilpotente non nulle de décalage de poids $q\leq 0$, dont le carré annule un élément fixé $v$. Une dérivation est localement nilpotente si, pour chaque élément, assez d'applications successives donnent zéro. L'argument de rigidité exclut cette combinaison de propriétés. La condition sur le signe est indispensable puisque la remarque 5.3 exhibe une dérivation de décalage $+2$ dont le carré annule bien $v$. [M1, p. 6–8, proposition 2.2 ; p. 19, proposition 5.2 ; p. 21, remarque 5.3 ; p. 22–25, proposition 6.3 et fin de la preuve]

Une autre conséquence concerne les projections $p:X\to\mathbb A^1$ et $(p,H):\mathbb A^5\to\mathbb A^2$. Elles sont lisses et surjectives. Pour **chaque** point $y$ de leur base, la fibre est un espace affine de dimension trois sur son corps résiduel $\kappa(y)$. Pourtant, pour chacune des projections, il est impossible de couvrir la base par des ouverts de Zariski sur lesquels la famille soit un produit avec l'espace affine de dimension trois. Ce sont les deux contre-exemples à la conjecture de Dolgachev–Weisfeiler donnés par M1. [M1, p. 26–27, corollaire 7.1]

## Ce que le laboratoire vérifie

Dans CYC-0038, une projection conserve les affectations des ports booléens qui admettent **au moins un** prolongement aux variables privées. Le rapport donne, pour son anneau, la condition $x_1\lor(x_2=x_3)$. On peut la contrôler sur les huit triplets. Si $x_1=0$, elle accepte 000 et 011. Si $x_1=1$, elle accepte les quatre triplets qui commencent par 1. Ce calcul retrouve six mots admis sur huit pour le bloc. Le rapport compare séparément les deux fichiers entiers, avant et après remplacement des 871 clauses du bloc par deux clauses, sur les 4 096 mots publics. [Rapport CYC-0038, « Référence de projection et coûts séparés »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md)

## Transfert et contrôles

**Verdict — Aucun appui établi.** L'objet commun est la fibre d'une projection quand les données visibles sont fixées. CYC-0038 décide si cette fibre contient un témoin booléen. Dans M1, chaque fibre des deux morphismes contient déjà un point sur son corps résiduel, et l'obstruction porte sur le choix de coordonnées qui varient algébriquement avec la base. Pour transporter ce résultat vers SAT, il faudrait notamment une traduction des formules en données algébriques qui préserve l'existence d'un témoin et dont le coût soit borné en fonction de la longueur de la formule. Le manuscrit ne fournit ni cette traduction ni une borne sur le coût de décision des formules.

**Contrôles effectués.** Le texte paginé compte 29 pages PDF. Les énoncés, signes et dimensions ont été confrontés aux images des pages 2, 7, 19, 22 et 26 rendues à 200 ppp. À la fibre $p=0$, le déterminant du changement de coordonnées se vérifie car, en posant $t=2s(s^2+u^3)$, on obtient $t^2+(1+t)(1-t)=1$. Cette vérification porte sur la fibre spéciale. La contre-lecture a aussi porté sur le signe du décalage et sur le corps de définition de chaque fibre. Les huit triplets booléens ont été réénumérés ici. Le banc de 4 096 mots est rapporté par le laboratoire. [M1, p. 6–7, équations (2.7) et (2.8)]

**Lean et portée de la lecture.** L'index officiel recense la déclaration `OAI.ComplexCancellation.main` dans `OAI/Algebra/AffineCancellation/Main.lean`. Cette lecture atteste son référencement. Aucun journal de compilation par un tiers n'a été examiné et aucune compilation locale n'a été exécutée. Les trois passes ont été conduites par le même lecteur, sans audit indépendant de la preuve. [Fichier Lean référencé dans la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Algebra/AffineCancellation/Main.lean)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-047/README.md`](../../../fiches/openai-math-047/README.md)
