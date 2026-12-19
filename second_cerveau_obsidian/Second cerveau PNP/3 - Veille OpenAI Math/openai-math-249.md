---
aliases:
  - "Famille 249 · Un groupe de dimension algébrique deux qui exige trois dimensions géométriques"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-249/README.md"
---

# Famille 249 · Un groupe de dimension algébrique deux qui exige trois dimensions géométriques

Statut — Prépublication lue. Appui local à la fermeture des cycles de CYC-0044 et au transport du témoin de CYC-0026.

Relevé — 2026-11-28

Mots-clés — Eilenberg–Ganea, groupe de Bestvina–Brady, produit le long d’une boucle, parité, quotient fini

Concepts — modele, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 39)

## Questions et réponses

**Un groupe de dimension cohomologique deux peut-il exiger trois dimensions pour réaliser son espace classifiant ?** Oui. Le manuscrit construit un groupe de dimension cohomologique deux pour lequel une réalisation en dimension deux forcerait tous les petits étiquetages plats sur les triangles à se fermer sur chaque boucle. Un étiquetage contredit cette condition, si près de l’identité qu’on le choisisse.

**Les dimensions géométrique et cohomologique peuvent-elles différer pour un groupe résiduellement fini de type fini ?** Les auteurs exhibent un tel groupe de dimension cohomologique entière deux mais dont tout espace classifiant possède une dimension au moins trois.

**Quels tests de fermeture suffisent aux contraintes XOR de CYC-0044 ?** Choisir des états le long d’un arbre et vérifier chaque arête restante revient à fermer son cycle fondamental. Lorsque ces parités sont compatibles, les états prolongent les contraintes sur tout le graphe.

## En mots simples

On étiquette les arêtes d’un espace de sorte que le produit des étiquettes autour de chaque triangle ramène au point de départ. Sur une boucle plus longue, ce retour peut échouer. La preuve construit des étiquettes qui s’écartent aussi peu qu’on veut de l’identité tout en gardant cette différence. Un espace classifiant de dimension deux imposerait au contraire le retour sur toutes les boucles dès que l’écart est assez petit.

## Le résultat de la famille

Deux façons de mesurer un groupe discret donnent-elles la même dimension ? La dimension cohomologique entière est la longueur minimale d’une résolution projective du module trivial sur l’anneau du groupe. La dimension géométrique est la plus petite dimension d’un espace connexe ayant ce groupe fondamental et un revêtement universel contractile. Une construction géométrique fournit une résolution algébrique. La question d’Eilenberg–Ganea était de savoir si, lorsque la dimension algébrique vaut deux, on peut toujours réaliser le groupe sur un espace de dimension deux.

M1, seul manuscrit de la famille, construit **un groupe de type fini, résiduellement fini, de dimension cohomologique entière 2 et de dimension géométrique 3**. Un nombre même infini de cellules ne suffit pas pour réaliser ce groupe en dimension deux. Le groupe construit est le noyau de l’application de hauteur d’un groupe d’Artin à angles droits. Il possède un ensemble fini de générateurs, mais n’admet pas de présentation finie. L’énoncé porte sur ce groupe déterminé et ne comporte aucune taille d’entrée algorithmique. [M1, p. 1, théorème 1.1 et p. 2, conséquence sur la présentation.] [Manuscrit à la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finitely-generated-counterexample-to-the-Eilenberg-Ganea-conjecture-September-23-2026/paper.pdf)

Le complexe de départ a pour relations $x^2=y^5=(xy^{-1})^3$. Les sommes d’exposants des deux relations donnent les lignes $(2,-5)$ et $(-1,3)$. Le déterminant vaut $2\cdot3-(-5)(-1)=1$. Son homologie réduite entière s’annule, bien que son groupe fondamental ait une représentation non triviale dans le groupe des quaternions unitaires $\mathrm{SU}(2)$. De ce complexe, les auteurs construisent le groupe de hauteur nulle et un complexe de niveau $X$ dont les triangles fournissent une base libre du module des cycles du graphe. [M1, pp. 13–14, lemme 4.1 et pp. 18–19, proposition 4.5.]

Supposons qu’il existe un espace classifiant de dimension deux. La finitude résiduelle et la condition de base libre entraîneraient alors l’existence d’un seuil $\eta>0$ valable pour **tout** étiquetage des arêtes par des quaternions à distance strictement inférieure à $\eta$ de l’identité. Si le produit vaut 1 autour de chaque triangle, il devrait valoir 1 sur chaque chemin fermé. Or, **pour tout** $\varepsilon>0$, les auteurs construisent un étiquetage à distance strictement inférieure à $\varepsilon$ qui vérifie toutes les équations triangulaires et dont le produit sur au moins un chemin fermé diffère de 1. Prendre $\varepsilon=\eta$ exclut le modèle de dimension deux. Le quotient d’un complexe cubique contractile de dimension trois fournit le modèle annoncé. [M1, p. 7, théorème 3.1, p. 19, proposition 5.1 et p. 24, conclusion.]

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — algèbre
- **Transformation** — Tester la dimension géométrique par les produits d’étiquettes sur les triangles et les chemins fermés.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Construire des étiquettes proches de l’identité qui séparent le test sur les triangles du test sur toutes les boucles. — ancrage : « Or, **pour tout** $\varepsilon>0$, les auteurs construisent un étiquetage à distance strictement inférieure à $\varepsilon$ qui vérifie toutes les équations triangulaires et dont le produit sur au moins un chemin fermé diffère de 1. »
- **Hypothèse qui rend l’outil applicable** — Sous l’hypothèse d’un modèle de dimension deux, la finitude résiduelle et la base libre imposeraient un seuil uniforme. — ancrage : « La finitude résiduelle et la condition de base libre entraîneraient alors l’existence d’un seuil $\eta>0$ valable pour **tout** étiquetage des arêtes par des quaternions à distance strictement inférieure à $\eta$ de l’identité. »
- **Forme d’obstacle levé** — Exclure toute réalisation en dimension deux, même avec une infinité de cellules. — ancrage : « Un nombre même infini de cellules ne suffit pas pour réaliser ce groupe en dimension deux. »
- **Ce que l’outil ne donne pas** — Le groupe témoin est de type fini, sans présentation finie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce qui se transfère au laboratoire

**CYC-0044 · Décider si les états se referment.** Après fixation du mot public, chaque arête du graphe d’interface impose une égalité ou une opposition entre deux états booléens. Le laboratoire choisit un état à la racine de chaque arbre d’une forêt couvrante, propage les états, puis vérifie une condition de fermeture par arête hors forêt. [Rapport de CYC-0044](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

Le calcul de M1 qui se réutilise est le télescopage des différences de valeurs aux extrémités successives d’un chemin [M1, p. 23, équation (5.8)]. Dans le groupe à deux éléments, l’étiquette d’une arête $uv$ devient $b_{uv}=s_u\mathbin{\oplus}s_v$. En sommant le long d’une boucle, chaque état intervient deux fois et s’annule. Réciproquement, si toutes les fermetures fondamentales ont une somme nulle, la propagation dans la forêt satisfait aussi chaque arête hors forêt. C’est un certificat pour l’étape d’assemblage une fois les relations extraites. Le mécanisme propre au contre-exemple de M1, qui détecte une boucle malgré la platitude sur les triangles de $X$, requiert pour sa part une cible non commutative [M1, p. 19, après la proposition 5.1].

**Contrôle du transfert.** Pour le cercle de CYC-0044 à deux paires de ports, chacune utilisée une fois ($r=2$, $d=1$), j’ai énuméré les 16 mots et, pour chacun, les 64 affectations des six états privés. Les huit mots de somme paire ont exactement deux prolongements, correspondant aux deux valeurs de l’état de départ. Les huit mots de somme impaire en ont zéro. Ce calcul vérifie la fermeture sur les relations du petit cercle. La reconnaissance des blocs depuis le DIMACS et son coût relèvent du laboratoire. [Énoncé du cercle](../../../laboratoire/01_PROBLEM/cycle-0044/spec.md)

**CYC-0026 · Transporter huit flèches dans un quotient périodique.** M1 isole le support fini des prescriptions, puis choisit un quotient injectif sur les sommets de départ nécessaires pour que deux étiquettes incompatibles ne soient jamais identifiées [M1, pp. 12–13, preuve du théorème 3.1]. Dans le graphe de glace, la traduction consiste à conserver les types de sites et à réduire les coordonnées modulo la période paire $n$. Il faut distinguer les sites de la région **et** contrôler leurs voisins pour préserver le bord. Pour $n=4,6,8,10$, j’ai recalculé sur le quotient les 8 sites, 9 liaisons internes, 14 liaisons de bord et 16 extrémités distinctes des huit flèches sortantes. Le bord devrait avoir exactement sept sorties, d’où l’incompatibilité. M1 fournit ici la façon de vérifier les collisions pour un quotient choisi. Le passage à **toute** période paire $n\ge4$ et l’acceptation par les tests de tranches reposent sur les coordonnées et les bilans propres au cycle. [Preuve de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Verdict.** M1 éclaire deux étapes déjà closes, le certificat de fermeture des contraintes XOR et la conservation d’un témoin fini par projection périodique. Aucun gain de complexité pour SAT ni changement de niveau des cycles n’en découle.

**Portée des vérifications.** J’ai confronté le texte paginé au PDF, relu visuellement les pages 1, 7, 13, 14 et 23, contrôlé le déterminant, les quantificateurs du seuil et les deux calculs finis ci-dessus. Le catalogue Lean fourni ne contient aucune entrée au titre de M1. La contre-lecture a été faite par le même lecteur. La preuve topologique complète n’a fait ici l’objet ni d’une reproduction formelle ni d’un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et ses renvois dans le texte, à la révision citée dans la fiche. Les numéros entre crochets sont ceux des manuscrits. [M1, p. 24–25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finitely-generated-counterexample-to-the-Eilenberg-Ganea-conjecture-September-23-2026/paper.pdf#page=24)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Mladen Bestvina, Noel Brady, *[Morse theory and finiteness properties of groups](<https://doi.org/10.1007/s002220050168>)* | 1997 | M1 [1] · Le noyau de hauteur, le complexe cubique et le critère de présentation finie fournissent le groupe et son espace de niveau (§ 4). | à verser |
| Pierre Cartier, Dominique Foata, *Problèmes combinatoires de commutation et réarrangements* | 1969 | M1 [2] · Les traces et leur ordre d’occurrences permettent de suivre les lettres lors des commutations (p. 20). | à verser |
| Warren Dicks, Ian J. Leary, *[Presentations for subgroups of Artin groups](<https://arxiv.org/abs/1210.6585>)* | 1999 | M1 [3] · Les générateurs d’arêtes et les relations triangulaires décrivent le noyau de hauteur (p. 18). | à verser |
| Ralph H. Fox, *[Free differential calculus. II. The isomorphism problem of groups](<https://doi.org/10.2307/1969686>)* | 1954 | M1 [5] · La transformation des relations en opérations sur les chaînes de bord sert de modèle au lemme 3.2. | à verser |
| Kim A. Frøyshov, *[On the existence of representations of finitely presented groups in compact Lie groups](<https://doi.org/10.1016/j.topol.2013.08.003>)* | 2013 | M1 [6] · La formule de degré sans coefficients sert de point de départ à la localisation du degré (p. 3 et 5). | à verser |
| Murray Gerstenhaber, Oscar S. Rothaus, *[The solution of sets of equations in groups](<https://doi.org/10.1073/pnas.48.9.1531>)* | 1962 | M1 [7] · Le degré global d’une application de mots est le déterminant des exposants pour les quaternions unitaires (p. 5). | à verser |
| Elisabeth Ruth Green, *[Graph products of groups](<https://etheses.whiterose.ac.uk/id/eprint/236/>)* | 1990 | M1 [8] · Le produit de graphes est résiduellement fini et admet les formes normales reprises pour ses lettres signées (p. 14 et 20). | à verser |
| Allen Hatcher, *[Algebraic Topology](<https://pi.math.cornell.edu/~hatcher/AT/ATpage.html>)* | 2002 | M1 [9] · Classes d’orientation, recollements cellulaires et critères de contractilité interviennent aux pages 5, 7 et 16. | [[2 - Constatations du laboratoire/2026-11-29-bibliotheque-transversale-des-methodes\|notice du livre]] |
| James Howie, *[Bestvina–Brady groups and the plus construction](<https://doi.org/10.1017/S0305004199003928>)* | 1999 | M1 [10] · Les modules de relations libres de rang fini donnent le cadre de l’hypothèse de base du manuscrit (p. 2). | à verser |
| Tim Hsu, Daniel T. Wise, *[On linear and residual properties of graph products](<https://doi.org/10.1307/mmj/1030132408>)* | 1999 | M1 [11] · La séparation par rétraction intervient dans la preuve de finitude résiduelle (lemme 4.2). | à verser |
| John W. Milnor, *Topology from the Differentiable Viewpoint* | 1965 | M1 [13] · Les fibres régulières et l’invariance du degré par homotopie permettent le comptage signé (p. 5). | à verser |
| James R. Munkres, *Topology* | 2000 | M1 [14] · La compacité d’un produit arbitraire assemble les solutions des systèmes finis (§ 3.4). | à verser |

## Liaisons

- éclaire : [[3 - Veille OpenAI Math/openai-math-177|Famille 177 · Des tests de parité locaux pour reconnaître un cobord]] (éclaire, par un test qui fixe les états le long d'un arbre couvrant puis vérifie la fermeture de chaque cycle fondamental, le défaut global de parité sur un anneau sans triangle que ne voient pas les tests de parité de (pont jugé fort à l'aveugle au pilote du 3 décembre 2026, non démontré))

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-249/README.md`](../../../fiches/openai-math-249/README.md)
