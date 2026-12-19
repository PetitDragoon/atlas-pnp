---
aliases:
  - "Famille 342 · Rendre une forme symplectique compatible en dimension quatre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-342/README.md"
---

# Famille 342 · Rendre une forme symplectique compatible en dimension quatre

Statut — Appui méthodologique au certificat de coupure déjà établi dans CYC-0016  
Relevé — 2026-11-28  
Mots-clés — conjecture de Donaldson, forme symplectique, séparation convexe, certificat de coupure, glace  
Concepts — coupure, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 48)

## Questions et réponses

**Comment imposer une symétrie à une forme qui mesure des aires tout en la gardant positive et fermée ?** Faire la moyenne assure la symétrie, mais peut détruire la fermeture. En dimension quatre, le manuscrit montre que, sur une variété fermée et connexe, l’existence d’une forme symplectique domptante suffit pour obtenir une forme compatible.

**Que garantit une forme symplectique qui dompte une structure presque complexe en dimension quatre ?** Sur une variété lisse compacte connexe sans bord, le manuscrit obtient une forme symplectique compatible avec cette structure.

**Pourquoi cinq sorties déjà fixées sur les huit liaisons de la coupe interdisent-elles une orientation équilibrée ?** Les trois liaisons libres fournissent au plus trois entrées. Le flux sortant net reste donc au moins égal à deux.

## En mots simples

On part d’une mesure des aires qui est positive sur certaines directions. On voudrait la rendre symétrique sans perdre la condition de fermeture. La moyenne la plus simple conserve le signe, mais peut faire perdre cette condition. Si aucune forme ne convenait, un même test devrait donner zéro sur les formes fermées et une valeur strictement positive sur celle du départ. Le travail de la preuve consiste à montrer que le test possède bien ces deux propriétés.

## Ce qui a débloqué

- **Familles** — contradiction, transformation
- **Sphère de départ** — géométrie et topologie (formes symplectiques)
- **Transformation** — L’absence d’une forme compatible se traduit par l’existence d’un courant séparateur dont la valeur sur la forme initiale conduit à une contradiction.
- **Sphère d’accueil** — analyse (séparation par des courants)
- **Outil** — Séparation du cône des formes positives par une fonctionnelle linéaire et correction de cette fonctionnelle. — ancrage : « Une fonctionnelle linéaire positive non nulle $P$ s’annule alors sur ce sous-espace. Pour arriver à une contradiction, les auteurs doivent étendre cette annulation à toutes les formes fermées. Ils introduisent une correction $Q$ telle que $P+Q$ les annule. »
- **Hypothèse qui rend l’outil applicable** — L’absence de forme compatible rend disjoints les deux ensembles à séparer. — ancrage : « Supposer qu’il n’existe aucune forme compatible rend disjoints le cône ouvert des formes invariantes positives et le sous-espace des formes invariantes fermées. »
- **Forme d’obstacle levé** — Il fallait concilier la fermeture et la positivité alors que la moyenne seule peut perdre la première. — ancrage : « L’obstacle est que cette moyenne peut perdre la condition de fermeture $d\omega=0$. »
- **Ce que l’outil ne donne pas** — L’existence d’une forme compatible ne garantit pas qu’elle représente n’importe quelle classe domptante.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat du manuscrit

Une structure presque complexe $J$ joue sur chaque espace tangent le rôle de la multiplication par $i$. Une 2-forme $\omega$ mesure une aire orientée. Elle *dompte* $J$ lorsque $\omega(v,Jv)>0$ pour tout vecteur tangent non nul $v$. Pour être *compatible*, elle doit aussi vérifier $\omega(Ju,Jv)=\omega(u,v)$ pour tous les couples de vecteurs au même point. Prendre la moyenne de la forme et de sa transformée par $J$ assure cette symétrie et conserve la positivité. L’obstacle est que cette moyenne peut perdre la condition de fermeture $d\omega=0$.

**M1**, unique manuscrit de la famille, démontre que pour toute variété lisse, compacte, sans bord, connexe et de dimension réelle quatre, et toute structure presque complexe lisse $J$ domptée par une forme symplectique, il existe une forme symplectique lisse compatible avec ce même $J$. Il s’agit de données lisses, sans taille d’entrée en bits ni coût de construction spécifié. [M1, p. 1, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026/paper.pdf)

Peut-on prescrire la classe de cohomologie de la forme obtenue ? Avec l’orientation induite par $J$, soit $V$ l’orthogonal, pour le produit d’intersection, des classes représentées par des formes fermées anti-invariantes. Soit $C$ l’ensemble des classes de $V$ représentées par des formes symplectiques domptant $J$. Une classe $a$ admet un représentant compatible exactement lorsque $a\in C$ et que $a\cdot y>0$ pour tout $y$ non nul de l’adhérence de $C$ dans $V$. Le tore de l’exemple 8.6 porte deux classes domptantes $[U+V_0]$ et $[U-V_0]$ appartenant à $C$. Leur intersection vaut zéro puisque $U^2=V_0^2$. Chacune empêche donc l’autre de satisfaire l’inégalité stricte, alors que $[U]$ a un représentant compatible. [M1, p. 1, théorème 1.2, et p. 22, exemple 8.6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026/paper.pdf)

**Comment intervient la séparation ?** Supposer qu’il n’existe aucune forme compatible rend disjoints le cône ouvert des formes invariantes positives et le sous-espace des formes invariantes fermées. Une fonctionnelle linéaire positive non nulle $P$ s’annule alors sur ce sous-espace. Pour arriver à une contradiction, les auteurs doivent étendre cette annulation à toutes les formes fermées. Ils introduisent une correction $Q$ telle que $P+Q$ les annule. Des estimations de masse et d’angle permettent d’isoler la partie fermée de $P$ portée par les points de densité bidimensionnelle positive. Un dernier calcul force $Q=0$. Appliqué à la forme domptante initiale, $P$ aurait alors une valeur à la fois nulle par fermeture et strictement positive par positivité. [M1, p. 5, proposition 2.2, p. 10–11, théorème 5.1, et p. 17, fin de preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026/paper.pdf)

## Ce que cela apporte au cycle 16

**Fait du laboratoire.** Sur le réseau de glace à 3 456 sites, chaque site doit avoir deux entrées et deux sorties. Au rang 263, imposer le sens 1 à la liaison 6429 laisse cinq sorties observées, aucune entrée observée et trois liaisons libres au bord des sites 2927, 3214 et 3215. Le cycle extrait cette région par un parcours des liaisons cachées à partir d’une orientation témoin. [Argument du cycle 16](../../../laboratoire/01_PROBLEM/cycle-0016/reponse.md) · [Audit du témoin](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

**Inférence de transfert.** L’opération commune est de choisir une fonctionnelle linéaire qui vaut zéro sur les objets satisfaisant la contrainte et prend un signe strict sur tous les candidats imposés par les données. Pour la glace, on somme « sorties moins entrées » sur les sites de la région. Chaque liaison interne s’annule dans la somme. Même si l’on autorise chaque liaison libre à contribuer par tout réel entre $-1$ et $1$, les bilans possibles du bord restent dans $[5-3,5+3]=[2,8]$. La somme sépare donc du bilan nul jusqu’à la relaxation convexe des orientations. En régénérant le réseau et les 263 lectures de la graine 20262337, j’ai retrouvé les trois liaisons libres 5852, 6425 et 6430. L’énumération des huit orientations de ce bord donne les bilans $2,4,4,4,6,6,6,8$. [Données du cycle 16](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0016-glace.json)

**Verdict.** La séparation employée dans M1 explique pourquoi un seul bilan régional certifie le refus du cycle 16. Le choix effectif de la région et la vérification en temps fini viennent du graphe du laboratoire. Les estimations sur les courants ne donnent ici ni nouvel algorithme ni borne sur SAT.

**Portée des contrôles.** Lecture ciblée du texte paginé, confrontation aux images du PDF des pages 1, 5, 11 et 22, puis recalcul du bilan local. L’index Lean du dépôt recense la déclaration `OAI.TamingCompatibility.taming_implies_compatibility` et référence un manuscrit daté du 23 septembre, antérieur au PDF du 6 octobre lu ici. L’index seul ne certifie ni la compilation de cette révision ni la formalisation du théorème 1.2. Aucune compilation locale et aucun audit indépendant de cette fiche n’ont été effectués. [Index Lean de la révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Tedi Draghici et Weiyi Zhang, *A note on exact forms on almost complex manifolds* | 2012 | Fournit le précédent de correction linéaire globale pour le relèvement fermé. (M1, p. 4, réf. 3) | à verser |
| Fredj Elkhadhra et Souad Khemiri Mimouni, *Sur l’existence du nombre de Lelong d’un courant positif psh défini sur une variété presque complexe* | 2007 | Fournit la comparaison radiale utilisée pour établir l’existence de la densité. (M1, p. 11, réf. 5) | à verser |
| Reese Harvey et H. Blaine Lawson, Jr., *An intrinsic characterization of Kähler manifolds* | 1983 | Sépare le cône des formes positives par un courant. (M1, p. 5, réf. 7) | à verser |
| Juha Kinnunen, *Real analysis* | 2026 | Différencie la mesure du courant par rapport au volume dans les cartes. (M1, p. 14, réf. 8) | à verser |
| Mehdi Lejmi, *Strictly nearly Kähler 6-manifolds are not compatible with symplectic forms* | 2006 | Fournit l’opérateur elliptique projeté du relèvement. (M1, p. 4, réf. 10) | à verser |
| Tian-Jun Li et Weiyi Zhang, *Comparing tamed and compatible symplectic cones and cohomological properties of almost complex manifolds* | 2009 | Formule la dualité des cônes dans le cadre presque complexe. (M1, p. 5, réf. 12) | à verser |
| Matthias Ludewig, *Heat kernel asymptotics, path integrals and infinite-dimensional determinants* | 2018 | Identifie le terme dominant du noyau de la chaleur au voisinage de la diagonale. (M1, p. 8, réf. 15) | à verser |
| Matthias Ludewig, *Strong short-time asymptotics and convolution approximation of the heat kernel* | 2019 | Borne uniformément le reste et la partie gaussienne du noyau. (M1, p. 8, réf. 16) | à verser |
| Richard Melrose, *Introduction to microlocal analysis* | 2007 | Contrôle les normes du commutateur dans les espaces de Sobolev. (M1, p. 10, réf. 17) | à verser |
| Dennis Sullivan, *Cycles for the dynamical study of foliated manifolds and complex manifolds* | 1976 | Justifie la séparation par une fonctionnelle positive sur les directions tangentes. (M1, p. 5, réf. 19) | à verser |
| Michael E. Taylor, *Pseudodifferential Operators and Nonlinear PDE* | 1991 | Majore le noyau d’un opérateur d’ordre zéro hors de la diagonale. (M1, p. 6, réf. 23) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-342/README.md`](../../../fiches/openai-math-342/README.md)
