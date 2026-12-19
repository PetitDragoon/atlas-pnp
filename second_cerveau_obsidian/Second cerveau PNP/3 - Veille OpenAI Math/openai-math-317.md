---
aliases:
  - "Famille 317 · Recoller des catégories en conservant leur type d’homotopie"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-317/README.md"
---

# Famille 317 · Recoller des catégories en conservant leur type d’homotopie

Statut — Appui local d’interprétation pour le cycle 19, après vérification d’une autarcie privée.  
Relevé — 2026-11-28  
Mots-clés — catégories supérieures strictes, nerf de Street, rétraction, recollement, autarcie privée  
Concepts — modele, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 45)

## Questions et réponses

**À quelle condition peut-on recoller une nouvelle partie le long d’une partie commune sans changer le type d’homotopie, quelle que soit l’attache ?** Dans l’ordre qui décrit le recollement, la partie commune doit être fermée vers le bas. Si chaque élément admet sous lui un plus grand élément de cette partie, la rétraction ainsi obtenue permet de construire les déformations en gardant la partie commune fixe.

**Que modélisent les petites catégories globulaires strictes au moyen du nerf de Street ?** Le manuscrit obtient un modèle de la théorie homotopique des espaces en chaque dimension entière positive ainsi qu’en dimension infinie.

**Que préserve l’autarcie y = 1 pour la clause x ou y lorsque seul x est visible ?** Les deux valeurs de x restent prolongeables. Pour x = 1, le nombre de prolongements passe cependant de deux à un.

## En mots simples

Coller une pièce à un objet peut changer sa forme, même quand la pièce paraît simple. Ici la zone commune est décrite par un ordre. Sous chaque élément, on doit pouvoir choisir le plus grand élément de cette zone qui lui soit inférieur ou égal. Ce retour permet de déformer les morceaux en laissant la zone commune en place. On peut alors les réunir quelle que soit la façon dont cette zone a été attachée.

## Ce que démontre le manuscrit

Une catégorie ordinaire décrit des objets et des flèches qui se composent. Une catégorie supérieure ajoute des flèches entre flèches, puis entre celles-ci. Le **nerf de Street** en fait un ensemble simplicial, dont on peut étudier la forme à déformation près. M1, seul manuscrit de la famille, établit que les petites catégories globulaires strictes donnent un modèle de la théorie homotopique des espaces dans **toute dimension entière positive et en dimension infinie**. Les cellules de dimension positive peuvent être non inversibles. Le paramètre $n$ désigne une dimension. Les objets considérés peuvent être infinis et le théorème ne donne pas de temps de calcul en fonction d’un encodage fini. [M1, p. 2, théorème 1.1]

Plus précisément, la structure de modèles est propre et combinatoire. Le nerf $N_n$ détecte les équivalences faibles. Le nerf suivi de deux extensions, $\mathrm{Ex}^2 N_n$, détecte les fibrations de Kan. Il est l’adjoint droit de $c_n\mathrm{Sd}^2$, qui effectue deux subdivisions avant la catégorification. Cette adjonction est une équivalence de Quillen. Ainsi les deux modèles permettent les mêmes calculs à équivalence homotopique près. [M1, p. 2, formule (1.1) et théorème 1.1] [Manuscrit du 25 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/paper.pdf)

Le résultat intermédiaire pertinent concerne un ensemble ordonné $E$ et une partie $A$ fermée vers le bas. Supposons que, pour chaque $e\in E$, les éléments de $A$ inférieurs ou égaux à $e$ aient un plus grand élément $r(e)$. L’application $r$ est alors une rétraction adjointe à droite de l’inclusion. Écrivons $U_E=c_n N(E)$, où $N$ est le nerf ordinaire. Pour **tout** foncteur d’attache $U_A\to X$, le passage de $X$ à la somme amalgamée $X\amalg_{U_A} U_E$ est une équivalence de Thomason. La preuve construit d’abord, quand la partie ajoutée a un plus grand élément, des déformations qui fixent la partie commune tout au long du recollement. Elle traite ensuite un ordre fini en recollant des parties fermées vers le bas, puis un ordre quelconque par passage aux sous-ordres finis stables par la rétraction. [M1, p. 17, (5.1) ; p. 18, lemme 5.1 et théorème 5.2 ; pp. 19–20, démonstration]

## Ce qui a débloqué

- **Familles** — local-global, construction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Contrôler la somme amalgamée de catégories par des rétractions sur des parties ordonnées fermées vers le bas.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Construire les déformations relatives puis recoller les parties fermées. — ancrage : « La preuve construit d’abord, quand la partie ajoutée a un plus grand élément, des déformations qui fixent la partie commune tout au long du recollement. Elle traite ensuite un ordre fini en recollant des parties fermées vers le bas, puis un ordre quelconque par passage aux sous-ordres finis stables par la rétraction. »
- **Hypothèse qui rend l’outil applicable** — La partie est fermée vers le bas et possède un plus grand élément sous chaque élément de l’ordre. — ancrage : « Le résultat intermédiaire pertinent concerne un ensemble ordonné $E$ et une partie $A$ fermée vers le bas. Supposons que, pour chaque $e\in E$, les éléments de $A$ inférieurs ou égaux à $e$ aient un plus grand élément $r(e)$. »
- **Forme d’obstacle levé** — Il fallait que les déformations des morceaux s’accordent sur la partie d’attache. — ancrage : « La preuve construit d’abord, quand la partie ajoutée a un plus grand élément, des déformations qui fixent la partie commune tout au long du recollement. »
- **Ce que l’outil ne donne pas** — Le passage à un ordre sur les solutions n’identifie pas la conjonction des clauses à une somme amalgamée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1, références p. 33](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/paper.pdf#page=33)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jiří Adámek et Jiří Rosický, *Locally Presentable and Accessible Categories* | 1994 | Fournit le cadre des catégories présentables de modèles d’une théorie essentiellement algébrique. (réf. 1, p. 9) | à verser |
| Jiří Adámek, Michel Hébert et Jiří Rosický, *On essentially algebraic theories and their generalizations* | 1999 | Décrit les opérations partielles pour construire les colimites des catégories strictes. (réf. 2, p. 9) | à verser |
| Dimitri Ara, *Théorie de l’homotopie des ∞-catégories strictes* | 2023 | Fournit le passage du cylindre au nerf simplicial. (réf. 3, p. 7) | à verser |
| Dimitri Ara et Georges Maltsiniotis, *Vers une structure de catégorie de modèles à la Thomason sur la catégorie des n-catégories strictes* | 2014 | Fournit le cadre de transfert et la comparaison de la subdivision avec l’identité. (réf. 4, p. 25) | à verser |
| Dimitri Ara et Georges Maltsiniotis, *Joint et tranches pour les ∞-catégories strictes* | 2020 | Construit le produit tensoriel fermé et sa compatibilité aux colimites. (réf. 6, p. 6) | à verser |
| Andrea Gagna, *Strict n-categories and augmented directed complexes model homotopy types* | 2018 | Fournit le modèle de concaténation positive des chaînes adapté aux parties fermées. (réf. 9, p. 10) | à verser |
| Paul G. Goerss et John F. Jardine, *Simplicial Homotopy Theory* | 1999 | Donne la diagonale sur les chaînes et l’équivalence du foncteur d’extension. (réf. 10, p. 25) | à verser |
| M. Hébert, J. Adámek et J. Rosický, *More on orthogonality in locally presentable categories* | 2001 | Décrit la présentation finitaire par opérations partielles. (réf. 12, p. 9) | à verser |
| Richard Steiner, *Omega-categories and chain complexes* | 2004 | Construit les foncteurs stricts à partir des morphismes de complexes dirigés. (réf. 14, p. 5) | à verser |
| Richard Steiner, *Orientals* | 2007 | Identifie les simplexes orientés et leur action cosimpliciale. (réf. 15, p. 6) | à verser |
| Ross Street, *The algebra of oriented simplexes* | 1987 | Fournit le nerf qui détecte les équivalences faibles. (réf. 16, p. 2) | à verser |
| R. W. Thomason, *Cat as a closed model category* | 1980 | Fournit la rétraction des subdivisions et le découpage des recollements. (réf. 17, p. 22) | à verser |

## Ce que le laboratoire avait déjà établi

Dans CYC-0019, une autarcie privée est une affectation $\alpha$ d’un ensemble $D$ de variables intérieures qui rend vrai au moins un littéral de chaque clause touchant $D$. Une fois ces clauses retirées, toute solution du résidu se prolonge en rétablissant $\alpha$ sur $D$. L’opération conserve donc exactement les réglages du bord qui admettent un prolongement. Dans le fichier de 117 clauses, deux auxiliaires fixés à des valeurs opposées certifient le retrait de 20 clauses. La preuve du laboratoire établit déjà la préservation du bord directement sur la formule. [Démonstration du cycle 19, § 2 et § 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0019.md) · [Rapport et portée de la formalisation locale](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0019.md)

## Transfert après certification

**Inférence.** On peut appliquer exactement la condition du théorème 5.2 au remplacement d’un témoin privé. Prenons pour $E$ les modèles complets du bloc d’origine et pour $A$ ceux qui utilisent $\alpha$. À chaque modèle $e$, associons $r(e)$ en écrasant seulement ses variables de $D$ par $\alpha$. Le certificat garantit que ce nouvel élément appartient à $A$. Ordonnons les modèles en posant $u\le e$ si $u=e$ ou $u=r(e)$. Pour chaque affectation extérieure admise, son prolongement par $\alpha$ est ainsi le minimum de sa fibre. Les modèles de fibres différentes restent incomparables. L’ensemble $A$ est fermé vers le bas et $r(e)$ est l’unique élément de $A$ sous $e$. Le théorème s’applique donc à cet ordre construit.

Cela explique en quel sens plusieurs témoins privés se ramènent à un représentant pour chaque affectation extérieure. Tout contexte booléen qui ne lit que ces valeurs extérieures sélectionne des fibres entières. Le même représentant y reste disponible. Cette dernière affirmation découle déjà de l’autarcie. Assimiler la conjonction de clauses à la somme amalgamée du théorème demanderait une traduction supplémentaire. L’ordre décrit ici suppose le certificat connu et peut avoir jusqu’à $2^v$ éléments pour $v$ variables. Il ne donne pas de procédure pour découvrir $D$.

**Contrôle élémentaire.** Pour la clause $x\lor y$, gardons $x$ visible et choisissons l’autarcie $y=1$. L’énumération donne les trois modèles $(0,1),(1,0),(1,1)$. Seul $(1,0)$ change sous $r$, devenant $(1,1)$. Pour $x=0$ et $x=1$, les nombres de témoins passent respectivement de 1 à 1 et de 2 à 1. Les deux valeurs visibles sont encore admises. Sur les six couples $(a,e)\in A\times E$, le calcul vérifie $a\le e\iff a\le r(e)$. Cet exemple distingue la préservation du support et celle du nombre de témoins.

**Verdict.** Le théorème 5.2 fournit une interprétation par rétraction de l’étape de CYC-0019 qui conserve un témoin par affectation extérieure. La découverte d’une autarcie, son coût et la décision de SAT sur une entrée générale restent hors de ce transfert.

**Contrôles de lecture.** Les numéros indiquent les pages du PDF de 35 pages. Lecture ciblée du texte de l’introduction et des passages de preuve cités, puis comparaison avec les images des pages 2 et 18. La contre-lecture a distingué le plus grand élément exigé au lemme 5.1 de l’hypothèse plus générale du théorème 5.2. Les deux sections locales citées ont été rapprochées du calcul exhaustif ci-dessus. L’index Lean fourni ne contient pas d’entrée au titre de M1. Aucune compilation Lean ni reproduction du banc de 117 clauses n’a été effectuée pour cette fiche. Ces contrôles relèvent d’une lecture unique, sans audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-317/README.md`](../../../fiches/openai-math-317/README.md)
