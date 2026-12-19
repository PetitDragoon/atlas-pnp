---
aliases:
  - "Famille 247 · Un groupe infini où chaque élément a un ordre fini"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-247/README.md"
---

# Famille 247 · Un groupe infini où chaque élément a un ordre fini

Statut — Fiche de lecture. Appui local au comptage des mots publics de CYC-0047.

Relevé — 2026-11-28

Mots-clés — groupe périodique, finitude résiduelle, algèbre nil, automate à préfixes, mots sans zéros consécutifs

Concepts — comptage, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 39)

## Questions et réponses

**Peut-on décrire un groupe infini par un nombre fini de règles tout en ramenant chaque élément à l’identité après un nombre fini de répétitions ?** Le second manuscrit construit un groupe de présentation finie ayant ces propriétés. Le premier en extrait un sous-groupe encore infini où les ordres sont des puissances de deux et où tout élément non trivial reste visible dans au moins un quotient fini.

**Un groupe infini résiduellement fini peut-il avoir une présentation finie et seulement des éléments d’ordre puissance de deux ?** Oui selon la construction. Le sous-groupe de type 2 obtenu a des ordres d’éléments non bornés malgré la présentation finie.

**Quels mots publics du cycle 47 admettent le découpage par les morceaux 1 et 01 ?** Après ajout d’un 1 terminal, chaque zéro doit être suivi d’un 1 qu’il consomme. Les mots prolongeables sont exactement ceux qui évitent 00, et chaque découpage est alors unique.

## En mots simples

Répéter le même élément finit toujours par ramener au point de départ. Pourtant, en choisissant des éléments différents, on peut continuer à former de nouveaux produits. La construction donne des règles en nombre fini qui permettent ces deux comportements. Dans le sous-groupe étudié ensuite, on peut encore distinguer chaque élément de l’identité en passant à un groupe fini choisi pour lui.

## Les deux constructions

Peut-on définir un groupe infini avec un nombre fini de générateurs et de relations, alors que répéter n’importe quel élément assez de fois ramène à l’identité ? M2 construit un tel groupe. M1 en extrait un sous-groupe où le nombre de répétitions nécessaire est toujours une puissance de deux et où chaque élément différent de l’identité reste détectable dans un groupe fini.

**M2, 23 septembre 2026.** Le groupe construit est le groupe de Steinberg $\Gamma=\mathrm{St}_{12}(R)$ sur une algèbre graduée $R=\mathbb F_2\oplus I$. Il est infini, de présentation finie ordinaire et périodique [M2, p. 1, théorème 1.1]. Son ingrédient algébrique distingue deux façons de prendre des puissances. Pour toute taille $\ell\ge1$ et toute matrice $T$ de taille $\ell$ à coefficients dans $I$, il existe un entier $N\ge1$, propre à la matrice, tel que $T^N=0$. Pourtant, pour tout $m\ge1$, il existe dans $I$ un produit de $m$ facteurs qui survit. Ce dernier fait vient de mots non nuls de longueurs arbitrairement grandes. L’algèbre associative sans unité $I$ est ainsi de présentation finie, de dimension infinie et nil, avec $I^m\ne0$ pour tout $m$ [M2, p. 24, théorème 3.7 et preuve, puis p. 25, corollaire 3.8]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/paper.pdf)

**M1, 5 octobre 2026.** Le manuscrit reprend $\Gamma$ et établit sa finitude résiduelle. Pour chaque $g\ne1$, il existe un degré $d\ge1$ tel que l’image de $g$ reste distincte de l’identité dans le groupe fini $\mathrm{St}_{12}(R/R_{\ge d})$, où l’on efface les degrés au moins égaux à $d$ [M1, p. 23, proposition 8.1]. Le point délicat concerne les éléments invisibles dans la représentation matricielle. Pour un élément central qui échapperait à toutes les troncatures, les positions des longs mots modulo un entier impair $L$ convenablement choisi donnent $g^L=1$. Dans le noyau stable relatif, son ordre est déjà une puissance de deux. Ces deux conditions forcent $g=1$ [M1, p. 3, aperçu de la preuve, et p. 18, théorème 6.4]. Le sous-groupe $G=\ker(\Gamma\to\mathrm{St}_{12}(\mathbb F_2))$ est d’indice fini, infini, de présentation finie et résiduellement fini. Les ordres de ses éléments sont des puissances de deux non bornées [M1, p. 1, résumé et théorème 1.1]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/residually-finite-torsion.pdf)

## Ce qui a débloqué

M2 construit le groupe périodique à partir de l’algèbre graduée. M1 utilise cette construction pour obtenir les quotients séparateurs et le sous-groupe dont tous les ordres sont des puissances de deux.

- **Familles** — construction, algébrisation
- **Sphère de départ** — algèbre
- **Transformation** — Construire le groupe à partir d’une algèbre graduée, puis séparer ses éléments dans des troncatures finies.
- **Sphère d’accueil** — algèbre
- **Outil** — Réduire le degré pour produire un quotient fini qui détecte un élément donné. — ancrage : « Pour chaque $g\ne1$, il existe un degré $d\ge1$ tel que l’image de $g$ reste distincte de l’identité dans le groupe fini $\mathrm{St}_{12}(R/R_{\ge d})$, où l’on efface les degrés au moins égaux à $d$ [M1, p. 23, proposition 8.1]. »
- **Hypothèse qui rend l’outil applicable** — Dans le modèle de départ, chaque matrice à coefficients dans l’idéal est nilpotente. — ancrage : « Pour toute taille $\ell\ge1$ et toute matrice $T$ de taille $\ell$ à coefficients dans $I$, il existe un entier $N\ge1$, propre à la matrice, tel que $T^N=0$. »
- **Forme d’obstacle levé** — Garder des produits non nuls de toute longueur alors que chaque matrice finit par s’annuler. — ancrage : « Pourtant, pour tout $m\ge1$, il existe dans $I$ un produit de $m$ facteurs qui survit. »
- **Ce que l’outil ne donne pas** — Le passage aux quotients ne chiffre pas la taille d’un témoin à chercher pour le transfert aux clauses.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Un lemme qui se transporte à CYC-0047

**Dans la preuve de M2.** Pour additionner les poids de tous les découpages d’un mot en morceaux autorisés, le lemme 3.5 garde comme état le préfixe du morceau en cours. Chaque retour au préfixe vide marque un morceau terminé. Sur un alphabet fini non vide de taille $s$, pour des étiquettes de longueur comprise entre $1$ et $b$ et des poids matriciels de dimension $d$, une dimension au plus $b s^b d$ suffit. Pour chaque longueur, un bloc fixe de dimension $d\times d$ restitue la somme recherchée. L’ingrédient réutilisé ci-dessous est la bijection entre chemins et découpages [M2, p. 22, lemme 3.5, formule (3.8) et preuve].

**Dans le laboratoire.** Sur la famille des $r$ arbres binaires de hauteur $h$ avec $r,h\ge1$, chaque arête privée figure deux fois sous des signes opposés. La projection des $r(2^{h+1}-1)$ clauses donne les $r$ conditions $x_j\lor x_{j+1}$ sur un mot public de $r+1$ bits. Un mot se prolonge donc exactement quand il évite deux zéros successifs. Le cycle obtient déjà sa récurrence en considérant les débuts de mot `1` et `01`. [Démonstration de CYC-0047](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0047.md)

**Transfert et calcul.** Prenons précisément les deux morceaux `1` et `01`, de poids un. Ajoutons un `1` à droite du mot public pour pouvoir fermer un éventuel zéro final. Le mot prolongé possède un découpage unique si et seulement si le mot public évite `00` : chaque zéro doit prendre le un qui le suit, et chaque un restant forme un morceau. L’automate du lemme utilise deux états, le préfixe vide et le zéro en attente. Avant l’ajout final, si $a$ et $b$ mots atteignent respectivement ces états, lire une lettre de plus donne les comptes $(a+b,a)$. Depuis $(1,0)$, dix étapes donnent $(89,55)$. La dernière lettre imposée ferme les deux états, soit **144 mots acceptés et 880 refusés**. On compte les chemins dans les entiers naturels. L’annulation en caractéristique deux utilisée dans la preuve de nilpotence perdrait ce total entier. [Résultat et banc de CYC-0047](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0047.md)

**Verdict.** Le lemme de M2 redonne le test et le nombre de mots publics prolongeables une fois la frontière connue. La découverte de cette frontière dans le fichier de clauses reste l’apport du cycle. L’existence du quotient séparateur de M1 ne fournit ni traduction des clauses en éléments du groupe ni borne polynomiale sur la taille d’un quotient à chercher. Aucun gain sur le coût de préparation de CYC-0047 ou sur SAT général n’est établi.

## Contrôles de lecture

Lecture ciblée des textes paginés des deux manuscrits, notamment M1 p. 1–5, 17–18 et 23, et M2 p. 1–5 et 19–25. Comparaison avec les pages PDF rendues à 200 ppp pour M1 p. 1 et 23 et M2 p. 1, 22 et 25. La contre-lecture a distingué le groupe $\Gamma$ de son sous-groupe $G$, l’exposant propre à une matrice de la puissance d’un idéal, et le compte entier de sa parité. Un calcul local a comparé mot par mot l’automate avec les clauses publiques adjacentes pour toutes les longueurs de 0 à 10, soit 2 047 mots. Ce contrôle porte sur la relation projetée. La construction intégrale des groupes et les solveurs du laboratoire n’ont pas été reproduits. Aucune entrée correspondante repérée dans l’index de formalisation fourni, aucune compilation Lean exécutée. Lecture par un seul intervenant, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 et M2 et leurs renvois dans les textes, à la révision citée dans la fiche. Les numéros entre crochets sont ceux des manuscrits. [M1, p. 24–25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/residually-finite-torsion.pdf#page=24) · [M2, p. 47–48](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/paper.pdf#page=47)

[Liste complète des 23 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-247-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Sava Krstić, James McCool, *Presenting GLn(k⟨T⟩)* | 1999 | M1 [8] · Le théorème 3 garantit une présentation finie du groupe de Steinberg sur un anneau unitaire de présentation finie (p. 2 et 24).<br>M2 [9] · M2 adapte l’induction sur les relations entre racines pour donner sa présentation finie explicite (§ 4.1). | à verser |
| OpenAI, *[An infinite finitely presented periodic group](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/paper.pdf>)* | 2026 | M1 [13] · M1 prend dans M2 l’algèbre et sa hiérarchie de mots, les identités de transfert et la présentation finie (§§ 2, 4 et 7). | [fiche de la famille 247](#les-deux-constructions) |
| I. Schur, *Über die Darstellung der endlichen Gruppen durch gebrochen lineare Substitutionen* | 1904 | M1 [15] · Le centre d’indice fini impose un sous-groupe dérivé fini, ce qui donne la finitude du quotient tronqué (p. 23). | à verser |
| C. A. Weibel, *Module structures on the K-theory of graded rings* | 1987 | M1 [18] · Les opérations de transfert gradué inspirent les substitutions matricielles et l’argument de torsion primaire (§ 4).<br>M2 [22] · Les substitutions dans une variable centrale réalisent des transferts gradués au niveau du groupe de Steinberg (§ 6). | à verser |
| E. I. Zel’manov, *[A solution of the restricted Burnside problem for 2-groups](<https://doi.org/10.1070/SM1992v072n02ABEH001272>)* | 1992 | M1 [20] · L’exposant d’un groupe infini de type fini, résiduellement fini et de type deux ne peut être borné (p. 2). | à verser |
| B. Durand, A. Romashchenko, A. Shen, *[Fixed-point tile sets and their applications](<https://doi.org/10.1016/j.jcss.2011.11.001>)* | 2012 | M2 [3] · L’autosimulation sert de modèle au point fixe et aux vérifications locales de la hiérarchie des mots (p. 3 et 15). | à verser |
| M. P. Schützenberger, *On the definition of a family of automata* | 1961 | M2 [14] · Les produits matriciels pondérés codent la somme sur les découpages par un automate à préfixes (lemme 3.5). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-247/README.md`](../../../fiches/openai-math-247/README.md)
