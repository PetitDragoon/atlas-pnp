---
aliases:
  - "Famille 321 · Pourquoi les cellules de dimension trois résistent à la réduction de Wall"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-321/README.md"
---

# Famille 321 · Pourquoi les cellules de dimension trois résistent à la réduction de Wall

Statut — Appui local à CYC-0021 pour certifier la disparition du dernier vecteur du noyau d’incidence.  
Relevé — 2026-11-28  
Mots-clés — problème D(2) de Wall, homologie à coefficients locaux, revêtement cyclique, mineur, autarcie  
Concepts — modele, verification, affine, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 46)

## Questions et réponses

**Comment montrer qu’un espace fini a vraiment besoin de cellules de dimension trois quand les groupes censés détecter ces cellules s’annulent ?** On cherche une propriété que tout modèle fini de dimension deux devrait respecter. Dans l’exemple construit, un caractère est non trivial sur un élément d’ordre deux alors que la deuxième homologie calculée avec ce caractère est nulle.

**Les deux annulations homologiques de Wall suffisent-elles pour obtenir un complexe fini de dimension deux ?** Le manuscrit construit un complexe fini connexe de dimension trois qui satisfait ces annulations et dont aucun complexe fini de dimension au plus deux n’a le type d’homotopie.

**Quel certificat vérifiable atteste le rang de la matrice du détecteur sur le tore masqué ?** On désigne les lignes et les colonnes d’une sous-matrice carrée de déterminant non nul sur le corps à deux éléments. Après la clause impliquée ajoutée, le rang plein explique la disparition du vecteur des auxiliaires.

## En mots simples

Deux tests peuvent ne rien détecter au-dessus de la dimension deux sans que l’on puisse éliminer les cellules de dimension trois. Pour le voir, on attribue des facteurs aux boucles de l’espace et on recalcule son homologie avec ces facteurs. En dimension deux, si le deuxième groupe ainsi calculé est nul, toute boucle d’ordre fini doit recevoir le facteur un. L’espace construit passe les tests initiaux, mais une boucle d’ordre deux y reçoit le facteur moins un alors que ce deuxième groupe est nul.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Tester tout modèle de dimension deux par son homologie à coefficients tordus et la valeur d’un caractère sur la torsion.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Une tour de revêtements cycliques infinis relève successivement une application depuis un complexe simplicial fini. — ancrage : « La preuve relève une application depuis un complexe simplicial fini connexe $F$ de premier nombre de Betti rationnel nul dans une succession de revêtements cycliques infinis. »
- **Hypothèse qui rend l’outil applicable** — Le groupe fondamental de l’exemple contient un élément d’ordre deux sur lequel le caractère vaut moins un. — ancrage : « Dans ce quotient, $x_1$ a son carré égal à l’identité, et $\rho(x_1)=-1$ prouve que son ordre est exactement deux. »
- **Forme d’obstacle levé** — Exclure tout modèle fini de dimension deux malgré les deux annulations exigées. — ancrage : « Le manuscrit construit un complexe fini connexe de dimension trois qui satisfait ces annulations et dont aucun complexe fini de dimension au plus deux n’a le type d’homotopie. »
- **Ce que l’outil ne donne pas** — Le mineur transféré certifie le rang sur une instance donnée. Le coût de la découverte d’un domaine sur une formule arbitraire reste sans amélioration établie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le contre-exemple de Wall

Peut-on remplacer un espace construit avec un nombre fini de cellules par un autre qui a le même type d’homotopie et dont toutes les cellules ont dimension au plus deux ? Wall demandait si deux conditions algébriques suffisent. M1 construit un espace connexe fini $X$ de dimension trois qui les remplit et qui échappe à **tout** modèle fini de dimension au plus deux. Son groupe fondamental $G$ est infini. Sur le revêtement universel $\widetilde X$, on a $H_i(\widetilde X;\mathbb Z)=0$ pour tout $i>2$. Sur $X$, on a $H^3(X;M)=0$ pour tout module à gauche $M$ sur l’anneau de groupe $\mathbb ZG$, y compris les modules qui ne sont pas de type fini. La condition de Wall ne demandait cette dernière annulation que pour les modules de type fini. Il s’agit d’un témoin d’existence de taille fixe. [M1, p. 1, formule (1) et théorème 1.1] [Manuscrit unique de la famille, OpenAI, 6 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Walls-D2-Problem-October-6-2026/wall-d2-counterexample.pdf)

**Ce qui exclut le modèle de dimension deux.** À chaque boucle, un caractère $\rho$ du groupe fondamental associe un facteur complexe non nul. Pour tout complexe cellulaire fini connexe $Y$ de dimension au plus deux, si l’homologie $H_2(Y;\mathbb C_\rho)$ calculée avec ces facteurs est nulle, alors $\rho(g)=1$ pour chaque élément $g$ d’ordre fini. La preuve relève une application depuis un complexe simplicial fini connexe $F$ de premier nombre de Betti rationnel nul dans une succession de revêtements cycliques infinis. Si le caractère ramené à $F$ était non trivial, le nombre de simplexes de chaque image augmenterait strictement tout en restant borné par celui de la triangulation fixée de $F$. [M1, p. 4, théorème 2.2, p. 5, figure 1 et p. 6, corollaire 2.3]

**Comment réaliser les deux propriétés incompatibles en dimension deux.** Le complexe de présentation $B$ a un sommet, cinq arêtes et quatre cellules de dimension deux. Deux éléments engendrent normalement un sous-groupe parfait. La construction « plus » ajoute deux cellules de dimension deux et deux de dimension trois. Elle donne les annulations voulues tout en conservant l’homologie pour les coefficients provenant du groupe quotient $G$. Dans ce quotient, $x_1$ a son carré égal à l’identité, et $\rho(x_1)=-1$ prouve que son ordre est exactement deux. Pour ce même caractère, la matrice du bord de $B$ présente ses quatre vecteurs en lignes. Le mineur des colonnes $x_1,a_1,x_2,s$ a pour déterminant $-4(1-\zeta^2)$, où $\zeta$ est une racine cubique primitive de l’unité. Ce nombre est non nul. Les quatre vecteurs sont donc indépendants et $H_2(B;\mathbb C_\rho)=H_2(X;\mathbb C_\rho)=0$. Tout modèle fini de dimension au plus deux hériterait de ce caractère et contredirait le corollaire. [M1, p. 6, proposition 3.1, p. 8, lemme 4.1 et p. 9, lemme 4.2, formules (15)–(16)]

## Un certificat pour le tore masqué de CYC-0021

**Fait du laboratoire.** Le détecteur associe un bit à chaque nom de variable. Un vecteur du noyau de sa matrice d’incidence sélectionne un nombre pair de noms dans chaque clause. Sur le tore masqué de 1 592 clauses et 71 noms, le seul vecteur non nul sélectionne les 25 auxiliaires. Ajouter la clause déjà impliquée $(-1,7,11)$ fait disparaître ce vecteur et empêche la découverte du domaine. Si le domaine est fourni, une affectation de ses variables satisfait encore toutes les clauses qui le touchent. [Règle de détection](../../../laboratoire/01_PROBLEM/cycle-0021/regle.md) · [Bilan et contre-épreuve](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0021.md)

**Transfert et recalcul.** Le procédé du lemme 4.2 consiste à donner les indices d’une sous-matrice carrée de déterminant non nul. Ce critère de rang vaut aussi sur le corps binaire. On forme ici la matrice à coefficients dans $\mathbb F_2$ directement depuis les noms de variables du DIMACS. En numérotant les clauses à partir de 1, prendre les lignes 1 à 5, 9, 17, 23, 26, 30, 38, 44, 47 à 66, 72 à 75, 297, 298, puis 307 à 400 de trois en trois. Sur toutes les colonnes sauf la 11, ce carré de taille 70 a déterminant 1 modulo deux. L’indicatrice des noms 11 à 35 a produit nul avec chacune des 1 592 lignes. Le rang est donc exactement 70 et cette indicatrice engendre le noyau. [Fichier DIMACS permettant de rejouer le calcul](../../../laboratoire/07_EXPERIMENTS/CYC-0021/tore-ternaire.cnf)

Rétablir la colonne 11 et joindre la ligne supplémentaire de support $\{1,7,11\}$ donne un carré de taille 71. Son déterminant vaut 1 modulo deux. En effet, la nouvelle ligne vaut 1 sur l’unique vecteur non nul que laissaient passer les 70 premières. Le détecteur perd ainsi son candidat. En revenant aux signes, fixer à vrai les noms 11 à 35 satisfait chacune des 250 clauses initiales qui les touchent, ainsi que la clause ajoutée par son littéral positif 11. Le retrait de 251 clauses possède donc toujours son témoin. [Résultats d’omission du cycle](../../../laboratoire/07_EXPERIMENTS/CYC-0021/omission.json)

**Verdict.** Le mineur fournit une pièce vérifiable pour l’échec précis du détecteur de CYC-0021. Cet emprunt porte sur une opération d’algèbre linéaire déjà accessible par élimination de Gauss. Il n’établit aucun gain de complexité pour la recherche d’un domaine sur une formule quelconque.

**Portée des contrôles.** Lecture du texte paginé de M1, pp. 1–9, puis de la bibliographie p. 10. Vérification visuelle des pp. 1 et 4–9, avec rendus à 200 ppp pour les pp. 4–9. La contre-lecture a porté sur la finitude des modèles, la quantification sur les coefficients, la stricte croissance des images et le corps du calcul. Les deux rangs binaires, le vecteur du noyau et l’affectation signée ont été recalculés sur le DIMACS. Aucun résultat D(2) de Wall repéré dans l’index Lean fourni, aucune compilation locale. Cette lecture et ces vérifications sont celles d’un seul lecteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages de démonstration de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Walls-D2-Problem-October-6-2026/wall-d2-counterexample.pdf). Les repères entre crochets reprennent les entrées de la bibliographie.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Martin R. Bridson et Michael Tweedale, *Deficiency and abelianized deficiency of some virtually free groups* | 2007 | [BT07] · La proposition 3.3 est l’antécédent cité au §4 pour les annulateurs premiers entre eux dans l’abélianisé. | à verser |
| Ralph H. Fox, *Free differential calculus. I. Derivation in the free group ring* | 1953 | [Fox53] · La dérivation des relations calcule la matrice du bord tordu dont le mineur est non nul. | à verser |
| James Howie, *On pairs of 2-complexes and systems of equations over groups* | 1981 | [How81] · La preuve du théorème 2.2 adapte la tour alternant sous-complexes images et revêtements cycliques infinis. | à verser |
| Larsen Louder et Henry Wilton, *Stackings and the W-cycles conjecture* | 2017 | [LW17] · Le §3 est la formulation citée du procédé des tours employé pour l’obstruction en dimension deux. | à verser |
| W. H. Mannan, *Quillen’s plus construction and the D(2) problem* | 2009 | [Man09] · Le §2 donne la construction finie dont le manuscrit reprend la décomposition cellulaire pour vérifier les annulations. | à verser |
| Daniel Quillen, *Cohomology of groups* | 1971 | [Qui71] · La construction plus tue le sous-groupe parfait en préservant l’homologie à coefficients provenant du quotient. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-321/README.md`](../../../fiches/openai-math-321/README.md)
