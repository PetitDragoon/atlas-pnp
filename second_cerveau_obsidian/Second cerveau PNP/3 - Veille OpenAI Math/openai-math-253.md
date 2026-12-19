---
aliases:
  - "Famille 253 · Un groupe simple infini à présentation finie et un test d’intersection"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-253/README.md"
---

# Famille 253 · Un groupe simple infini à présentation finie et un test d’intersection

Statut — Prépublication mathématique. Appui local vérifié sur les témoins de CYC-0032 et CYC-0018.
Relevé — 2026-11-28
Mots-clés — moyennabilité, présentation finie, permutations conditionnelles, commutateur, intersection de trois événements, construction, probabilités, presque-invariance
Concepts — transfert, verification, comptage, decision
Repasse — 2026-11-29, Claude (agent de repasse 2) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Comment construire un groupe infini, décrit par un nombre fini de générateurs et de relations, sans sous-groupe normal autre que lui-même et l’identité, et qui possède pour toute famille finie de déplacements un ensemble fini presque inchangé par chacun ?** Le manuscrit part d’un groupe d’échanges par translations de morceaux polygonaux de plusieurs copies d’un carré et prend le sous-groupe engendré par des permutations paires de morceaux, qui est infini et simple. Les ensembles presque inchangés viennent de partitions aléatoires dont les cellules restent dans les domaines de translation, appariées par forme. Pour un nombre de copies assez grand, l’homologie de degré deux est de type fini et le groupe est quotient d’un groupe de présentation finie par un noyau central, ce qui donne la présentation finie.

**Peut-on réunir simplicité, infinitude, moyennabilité et présentation finie dans un seul groupe ?** Le manuscrit construit un sous-groupe alterné d’un groupe d’échanges polygonaux qui satisfait ces quatre conditions.

**Que détecte le commutateur itéré des trois permutations conditionnelles de CYC-0032 ?** Il agit non trivialement sur les étiquettes exactement lorsque le mot appartient aux trois événements de violation. Le test retrouve l’intersection triple une fois le mot et les événements accessibles.

## En mots simples

On veut un groupe infini qui réunisse trois autres propriétés : une description finie, aucune façon de le réduire à un quotient plus simple, et la présence, pour tout ensemble fini de déplacements, d’un ensemble fini que ces déplacements modifient à peine. Le groupe choisi agit en échangeant des morceaux polygonaux de plusieurs carrés. Pour trouver les ensembles presque inchangés, on découpe au hasard et l’on apparie les morceaux de même forme. La description finie demande un argument supplémentaire, qui montre que les relations manquantes se ramènent à un nombre fini. Le résultat est une existence, sans coût de calcul associé.

## Ce qui a débloqué

- **Familles** — construction, probabilités
- **Sphère de départ** — algèbre (théorie des groupes, groupes simples de présentation finie)
- **Transformation** — réaliser le groupe comme sous-groupe alterné $A_m$ du groupe $F_m$ d’échanges par translations de morceaux polygonaux de $m$ copies d’un carré [M1, p. 3–8].
- **Sphère d’accueil** — géométrie et topologie (échanges polygonaux, homologie entière), probabilités (partitions aléatoires)
- **Outil** — partitions aléatoires dont les cellules restent dans les domaines de translation avec grande probabilité, puis appariement des cellules de même forme [M1, p. 17–19, lemme 4.6] ; second groupe d’homologie de type fini et noyau central d’un groupe de présentation finie [M1, p. 55, théorème 8.8, p. 56, lemme 9.1]. — ancrage : « Les ensembles presque inchangés viennent de partitions aléatoires dont les cellules restent dans les domaines de translation, appariées par forme. Pour un nombre de copies assez grand, l’homologie de degré deux est de type fini et le groupe est quotient d’un groupe de présentation finie par un noyau central, ce qui donne la présentation finie. »
- **Hypothèse qui rend l’outil applicable** — $m$ suffisamment grand, fixé pour toute la construction avant le choix d’un mot ou d’une partition ; pour que le commutateur itéré des trois permutations conditionnelles agisse non trivialement dans le calcul du laboratoire, cinq étiquettes (paragraphe « Inférence et calcul » ; l’identité des commutateurs conditionnels vaut pour toutes étiquettes). — ancrage : « Pour tout $m$ suffisamment grand, le second groupe d’homologie entière de $A_m$ est de type fini et $A_m$ est quotient d’un groupe de présentation finie par un noyau central. »
- **Forme d’obstacle levé** — il fallait, dans un groupe infini de description finie et sans quotient propre, trouver pour chaque famille finie de déplacements un ensemble fini presque inchangé, alors qu’aucun n’était donné ; des découpages aléatoires appariés par forme le fournissent. — ancrage : « Pour obtenir la quasi-invariance voulue, les auteurs construisent des partitions aléatoires dont les cellules restent dans les domaines de translation avec grande probabilité, puis apparient les cellules de même forme. »
- **Ce que l’outil ne donne pas** — un coût de décision en fonction de la longueur d’une entrée ; le théorème est existentiel.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Un groupe peut-il avoir une infinité d’éléments tout en se décrivant par un nombre fini de générateurs et de relations, être simple et être moyennable ? Le manuscrit unique M1 construit un tel groupe. La simplicité signifie que ses seuls sous-groupes normaux sont le groupe entier et le sous-groupe réduit à l’identité. La moyennabilité signifie ici que, pour toute famille finie de déplacements $K\subseteq G$ et toute tolérance $\varepsilon>0$, il existe un ensemble fini non vide $D\subseteq G$ tel que $|gD\mathbin{\triangle}D|<\varepsilon |D|$ pour **tout** $g\in K$. La différence symétrique compte les éléments qui entrent ou sortent sous le déplacement. [M1, p. 1, formule (1) et théorème 1.1]. [OpenAI, *An infinite finitely presented simple amenable group*, 23 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Infinite-Finitely-Presented-Simple-Amenable-Group-September-23-2026/paper.pdf)

Le groupe $F_m$ échange par translations des morceaux polygonaux de $m$ copies d’un carré. Les bords sont identifiés modulo des segments, et les découpes suivent quatre directions arithmétiques. Le sous-groupe $A_m$ est engendré par des permutations paires de morceaux disjoints identifiés par translation. Pour chaque entier $m\ge 1$, $A_m$ est infini et simple, et $F_m$ ainsi que ses sous-groupes sont moyennables. Pour obtenir la quasi-invariance voulue, les auteurs construisent des partitions aléatoires dont les cellules restent dans les domaines de translation avec grande probabilité, puis apparient les cellules de même forme. [M1, p. 3–8, théorèmes 3.3 et 4.1, p. 17–19, lemme 4.6.]

La présentation finie exige un choix supplémentaire. Pour tout $m$ suffisamment grand, le second groupe d’homologie entière de $A_m$ est de type fini et $A_m$ est quotient d’un groupe de présentation finie par un noyau central. Ensemble, ces deux propriétés assurent que le noyau a un nombre fini de générateurs. Ajouter les mots qui représentent ces générateurs aux relations de départ présente $A_m$. On fixe le même $m$ pour toute la construction, avant le choix d’un mot ou d’une partition. Le théorème est existentiel et ne donne aucun coût de décision en fonction de la longueur d’une entrée SAT. [M1, p. 19, théorème 5.1, p. 55, théorème 8.8, p. 56, lemme 9.1.]

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages des § 3–6 et 9 qui rattachent la construction polygonale, la moyennabilité ou la présentation finie à un travail antérieur. [M1, p. 57–58](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Infinite-Finitely-Presented-Simple-Amenable-Group-September-23-2026/paper.pdf#page=57).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Maksym Chornyi, Kate Juschenko et Volodymyr Nekrashevych, *On topological full groups of ℤᵈ-actions* | 2020 | M1 [2], p. 2 et 6. Le plan fendu le long de familles de droites donne le modèle géométrique des morceaux polygonaux ouverts et fermés. M1 emploie quatre directions arithmétiques. | à verser |
| Franz Gähler, John Hunton et Johannes Kellendonk, *Integral cohomology of rational projection method patterns* | 2013 | M1 [5], p. 3 et 26. Les modules de fonctions indicatrices polyédriques sous translations précèdent le calcul des coefficients du § 5. M1 en prouve la finitude par les données aux coins. | à verser |
| Allen Hatcher, *Spectral sequences in algebraic topology* | 2004 | M1 [9], p. 22. Le théorème 1.3 fournit la suite spectrale de la fibration des chemins employée pour transférer la finitude en bas degrés. | à verser |
| Wassily Hoeffding, *Probability inequalities for sums of bounded random variables* | 1963 | M1 [10], p. 12. La borne exponentielle pour une somme de variables indépendantes bornées contrôle les fluctuations sur chaque rangée du champ aléatoire. Le texte en redonne la preuve. | à verser |
| Kate Juschenko, Nicolás Matte Bon, Nicolas Monod et Mikael de la Salle, *Extensive amenability and an application to interval exchanges* | 2018 | M1 [11], p. 2 et 8. La moyennabilité extensive des échanges d’intervalles est un précédent pour la recherche de configurations presque invariantes. Les bords polygonaux imposent une construction propre au manuscrit. | à verser |
| Kate Juschenko et Nicolas Monod, *Cantor systems, piecewise translations and simple amenable groups* | 2013 | M1 [12], p. 2 et 8. Le théorème C motive l’emploi de configurations finies presque invariantes. Ici, leur loi vient de partitions polygonales corrélées. | à verser |
| Xin Li, *Ample groupoids, topological full groups, algebraic K-theory spectra and infinite loop spaces* | 2025 | M1 [14], p. 2–3 et 19. Le lien entre l’homologie des groupes pleins et les espaces de lacets donne le cadre du calcul. Le § 5 construit la comparaison en bas degrés pour les polygones. | à verser |
| Dusa McDuff et Graeme Segal, *Homology fibrations and the “group-completion” theorem* | 1976 | M1 [16], p. 22–23. La complétion en groupe identifie l’homologie de l’espace des lacets à l’homologie du monoïde localisée en ses composantes. | à verser |
| Jeremy Miller et Martin Palmer, *A twisted homology fibration criterion and the twisted group-completion theorem* | 2015 | M1 [17], p. 23. La preuve corrigée du théorème 4.1 justifie le passage par le télescope, ici en homologie entière ordinaire. | à verser |
| Volodymyr Nekrashevych, *Simple groups of dynamical origin* | 2019 | M1 [19], p. 6–7. Les multisecteurs réalisent les permutations paires locales. Le double commutateur à support contrôlé donne la simplicité une fois la comparaison d’aires établie. | à verser |
| Graeme Segal, *Categories and cohomology theories* | 1974 | M1 [20], p. 21. Les critères de réalisation pour la construction barre identifient les étages successifs aux espaces de lacets nécessaires au calcul stable. | à verser |
| Markus Szymik et Nathalie Wahl, *The homology of the Higman–Thompson groups* | 2019 | M1 [21], p. 2 et 19. Le § 5 reprend la stratégie qui combine stabilité homologique et catégorie monoïdale symétrique pour calculer l’homologie du groupe. | à verser |
| Charles A. Weibel, *An Introduction to Homological Algebra* | 1994 | M1 [22], p. 28, 32 et 56. La suite spectrale d’une extension, la construction de l’extension centrale universelle et la suite exacte à cinq termes relient le second groupe d’homologie au noyau central dont il faut borner le nombre de générateurs. | à verser |

## La règle de la preuve qui passe aux lampes

**Fait du manuscrit.** Sur une région $U$, la permutation conditionnelle $g_U$ applique $g$ aux étiquettes des copies. En dehors de $U$, elle les fixe. Pour $[g,h]=ghg^{-1}h^{-1}$, on a $[g_U,h_V]=[g,h]_{U\cap V}$. En effet, si l’une des deux conditions échoue, la permutation restante se compose avec son inverse. Si les deux réussissent, le commutateur entier s’applique. Le manuscrit utilise cette identité dans le groupe concret, sur un alphabet d’au moins cinq étiquettes, pour produire des permutations conditionnelles sur des combinaisons booléennes. [M1, p. 29–30, preuve du lemme 6.1.]

**Fait du laboratoire.** Dans CYC-0032, deux formules sur six lampes ont les mêmes nombres de violations simples et doubles. Parmi les 20 mots autorisés par les fenêtres du cercle, les événements de violation $E_6,E_7,E_8$ ont une intersection triple égale à $\{001101\}$ pour la formule U et vide pour la formule S. Le mot du premier cas viole les trois règles. Le modèle qui satisfait la seconde formule est un autre mot, `001001`. [Démonstration du cycle, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Inférence et calcul.** On remplace le point du carré par un mot autorisé du cercle, et on lui attache cinq étiquettes. Un événement de violation détermine si l’on permute ces étiquettes. Prenons $g=(1\,2\,3)$, $h=(3\,4\,5)$ et $t=(2\,4\,5)$, avec composition de droite à gauche. On calcule $[g,h]=(1\,4\,3)$ puis $[[g,h],t]=(3\,5\,4)$. Ainsi $[[g_{E_6},h_{E_7}],t_{E_8}]$ déplace une étiquette exactement sur les mots qui violent les trois règles. J’ai évalué ce mot de permutations sur les 20 mots de chacun des deux témoins. Il agit sur les étiquettes du seul mot `001101` pour U et fixe toutes les étiquettes pour S. Les deux tailles de support sur la base, 1 et 0, redonnent les comptes finaux du cycle par inclusion-exclusion, $20-29+10-1=0$ et $20-29+10-0=1$. [Données et oracle du cercle](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

La même règle à deux événements vérifie la case « deux sorties vraies » de CYC-0018. Sur les modèles complets du montage, prendre les ensembles où chacune des sorties vaut 1. Pour les formules sources $x$ et $x\land\neg x$, j’ai énuméré les modèles des clauses réellement émises. Chaque montage en a quatre, et chaque sortie vaut 1 deux fois. Le commutateur agit sur les étiquettes d’un modèle du premier montage et d’aucun du second. Plus généralement, la bijection déjà prouvée dans le cycle donne exactement un modèle du support par affectation satisfaisant la formule source. [Bijection du laboratoire](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md) · [Constructeur de clauses](../../../laboratoire/07_EXPERIMENTS/CYC-0018/lampes.py)

**Limite du transfert.** Le calcul a accès aux prédicats sur chaque mot candidat. Les nombres de recouvrements deux à deux ne permettent pas de construire à eux seuls le support triple, puisque les deux témoins ont les mêmes nombres. Le lemme 6.7 du manuscrit conserve les exclusions déjà établies et raffine des lois algébriques sur des affectations *formelles*. Il ne détermine pas quelles affectations sont réalisées à partir de comptes de paires [M1, p. 32 et 37]. Sur une formule fournie par ses clauses, détecter une action non triviale quelque part demande toujours de trouver un modèle qui réalise l’intersection. Le calcul sur cinq étiquettes donne une autre vérification ponctuelle, sans gain de complexité établi.

## Contrôles et verdict

Lecture ciblée du texte paginé et du PDF de 58 pages, avec vérification visuelle à 200 ppp des pages 1, 30, 37 et 56. La contre-lecture a porté sur le choix d’un même $m$, le sens strict de l’inégalité de Følner et la différence entre affectations formelles et réalisées. Les calculs de permutations et les deux essais de chaque cycle ont été exécutés en Python. L’index officiel signale la déclaration Lean `OAI.SimpleAmenable.main` et le fichier `OAI/GroupTheory/SimpleAmenable/Main.lean`. Son champ de revue porte la valeur `unchecked`. Je n’ai vérifié ni journal de compilation tiers ni compilation locale. Cette lecture ciblée a été faite par un seul lecteur. [Index de formalisation à la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

**Verdict.** La preuve fournit un test algébrique exact de coïncidence et retrouve le témoin triple de CYC-0032. La décision de cette coïncidence à partir d’une 3-CNF succincte conserve la difficulté établie par CYC-0018.

## Corrections

- 3 décembre 2026 : signalé par la repasse GPT (lot 56), vérifié sur le corps de la fiche et corrigé par la conduite du pilote Opus. Le champ « Hypothèse » rattachait les cinq étiquettes à l’identité des commutateurs conditionnels ; elles servent au calcul du laboratoire qui produit un commutateur itéré non trivial.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-253/README.md`](../../../fiches/openai-math-253/README.md)
