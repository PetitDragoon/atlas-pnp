---
aliases:
  - "Famille 251 · Moyennabilité, représentations unitaires et certificat de Hall"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-251/README.md"
---

# Famille 251 · Moyennabilité, représentations unitaires et certificat de Hall

Statut — Appui de méthode au certificat d’impossibilité de CYC-0046.  
Relevé — 2026-11-28  
Mots-clés — groupes discrets, moyennabilité, unitarisabilité, stabilité forte d’Ulam, couplage de Hall, réseau de glace  
Concepts — modele, uniforme, verification, coupure, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 39)

## Questions et réponses

**Comment savoir si toute famille d’opérateurs dont les produits suivent la loi du groupe et dont les normes sont uniformément bornées peut préserver un même produit scalaire équivalent ?** Le premier manuscrit caractérise exactement les groupes discrets pour lesquels c’est possible pour chaque représentation. Lorsqu’il manque une moyenne invariante, il construit une représentation qui résiste à tout changement de produit scalaire, même avec des normes arbitrairement proches de un par leur borne supérieure.

**La stabilité forte d’Ulam exige-t-elle de considérer les espaces de Hilbert de dimension infinie ?** Oui dans cette caractérisation. Pour un groupe discret dénombrable, la moyennabilité équivaut à la stabilité des quasi-représentations unitaires sur tout espace de Hilbert complexe.

**Comment un défaut de Hall certifie-t-il l’impossibilité d’orienter les liaisons du cycle 46 ?** On relie chaque liaison aux places de tête que ses lectures autorisent, à raison de deux places par site. Si certaines liaisons ont moins de places accessibles que leur nombre, aucune orientation compatible ne peut toutes les affecter.

## En mots simples

On cherche une façon de mesurer les longueurs que toutes les opérations d’une même famille respectent. Quand le groupe possède une moyenne invariante, on peut s’en servir pour définir cette mesure. Quand une telle moyenne manque, la preuve construit une famille pour laquelle aucune mesure équivalente ne convient. Dans le cas dénombrable, un second texte fait apparaître le même obstacle en construisant des opérations qui respectent presque la multiplication, mais restent à distance de toute solution exacte.

## Ce que démontrent les manuscrits

Une moyenne sur un groupe est dite *invariante* si translater une fonction ne change pas sa moyenne. Sur un groupe fini, la moyenne arithmétique sur tous les éléments en donne un exemple. Un groupe discret est *moyennable* lorsqu’il possède une telle moyenne sur ses fonctions bornées, linéaire, positive et valant 1 sur la constante 1. Les deux manuscrits caractérisent cette propriété en étudiant des opérateurs sur des espaces de Hilbert complexes.

**M1 · Changer le produit scalaire.** Une représentation $\pi$ respecte exactement la loi du groupe, mais ses opérateurs peuvent déformer les longueurs. Pour tout groupe discret $G$, la moyennabilité équivaut à la propriété suivante. Sur tout espace de Hilbert complexe, pour toute représentation telle que $\sup_{g\in G}\|\pi(g)\|<\infty$, il existe un produit scalaire équivalent que tous les $\pi(g)$ préservent. Ce produit peut dépendre de la représentation. Pour tout groupe discret non moyennable et tout $\varepsilon>0$, M1 construit une représentation avec $\sup_g\|\pi(g)\|\leq 1+\varepsilon$ pour laquelle ce changement est impossible. L’espace témoin peut être choisi séparable si $G$ est dénombrable. [M1, p. 1, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Unitarizability-Implies-Amenability-for-Countable-Groups-September-23-2026/paper.pdf#page=1)

L’étape réutilisable se trouve dans la construction du témoin pour $G$ dénombrable non moyennable. À partir d’une moyenne de translations de norme au plus $\rho<1$, prise sur $d\geq 2$ éléments, M1 forme les $n=d^\ell$ produits de longueur $\ell\geq1$, avec répétitions. Chaque arête étiquetée reliant une ligne à une colonne doit recevoir une place à l’une de ses deux extrémités. Chaque sommet offre $r=\lceil n\rho^\ell\rceil$ places. Une estimation de norme donne, pour tout ensemble fini d’arêtes, au moins autant de places voisines que d’arêtes. Le théorème de Hall fournit l’affectation, d’abord pour les familles finies par chemins augmentants, puis pour la famille dénombrable par passage à une branche infinie. Dans la suite de M1, l’affectation répartit les contributions entre lignes et colonnes. Des poids matriciels puis une somme directe donnent l’obstruction à l’unitarisation. [M1, p. 8–10, lemme 3.1 et proposition 3.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Unitarizability-Implies-Amenability-for-Countable-Groups-September-23-2026/paper.pdf#page=9) · [M1, p. 15, construction du témoin](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Unitarizability-Implies-Amenability-for-Countable-Groups-September-23-2026/paper.pdf#page=15)

**M2 · Corriger la multiplication.** Ici les opérateurs $\mu(g)$ préservent déjà les longueurs. Leur défaut est $\sup_{g,h\in G}\|\mu(gh)-\mu(g)\mu(h)\|$, en norme d’opérateur, avec $\mu(e)=I$. Pour un groupe discret **dénombrable**, la moyennabilité équivaut à la stabilité forte d’Ulam. Pour chaque précision $\varepsilon>0$, un même seuil $\delta>0$ convient à tous les espaces de Hilbert complexes, dimension infinie comprise. Sous un défaut au plus $\delta$, une représentation unitaire exacte sur le même espace approche $\mu$ uniformément à $\varepsilon$ près. Dans le sens nouveau, pour chaque groupe de ce domaine qui est non moyennable et tout $\delta>0$, M2 construit sur un espace séparable une application de défaut strictement inférieur à $\delta$, dont l’écart uniforme à **chaque** représentation exacte est strictement supérieur à $1/10$. [M2, p. 1, théorème 1.1 et équation (1.1)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-Ulam-Stability-Characterizes-Amenability-October-5-2026/strong-ulam-stability.pdf#page=1)

La preuve construit des transports presque multiplicatifs. Une forme quadratique de norme 1 vaut zéro sur le vecteur associé à toute représentation exacte et $1/2$ sur le vecteur cible. Pour deux vecteurs unitaires, la différence de ces valeurs est au plus deux fois leur distance. Les vecteurs sont donc distants d’au moins $1/4$. Incorporer l’erreur des transports donne le seuil $1/10$ pour les applications. Les deux articles quantifient sur des groupes et des représentations. Ils ne donnent ni codage fini de ces entrées ni coût de décision en leur taille. [M2, p. 17, lemme 6.2, et p. 18, fin de la preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-Ulam-Stability-Characterizes-Amenability-October-5-2026/strong-ulam-stability.pdf#page=17)

## Ce qui a débloqué

M1 change le produit scalaire. M2 étudie une autre opération sur les groupes dénombrables. Il construit, en l’absence de moyenne invariante, une application de défaut arbitrairement petit qui reste à distance de chaque représentation unitaire exacte.

- **Familles** — construction, transformation
- **Sphère de départ** — algèbre
- **Transformation** — Traduire l’absence de moyenne invariante en une obstruction portant sur des opérateurs, par le changement de produit scalaire dans M1 ou par le défaut de multiplicativité dans M2.
- **Sphère d’accueil** — analyse
- **Outil** — Distribuer les contributions entre lignes et colonnes, puis former un témoin par poids matriciels et somme directe. — ancrage : « Dans la suite de M1, l’affectation répartit les contributions entre lignes et colonnes. Des poids matriciels puis une somme directe donnent l’obstruction à l’unitarisation. »
- **Hypothèse qui rend l’outil applicable** — L’étape de répartition de M1 part, pour le groupe dénombrable non moyennable, d’une moyenne de translations de norme strictement inférieure à un. — ancrage : « À partir d’une moyenne de translations de norme au plus $\rho<1$, prise sur $d\geq 2$ éléments, M1 forme les $n=d^\ell$ produits de longueur $\ell\geq1$, avec répétitions. »
- **Forme d’obstacle levé** — Construire une représentation impossible à rendre unitaire même si la borne des normes est arbitrairement proche de un. — ancrage : « Pour tout groupe discret non moyennable et tout $\varepsilon>0$, M1 construit une représentation avec $\sup_g\|\pi(g)\|\leq 1+\varepsilon$ pour laquelle ce changement est impossible. »
- **Ce que l’outil ne donne pas** — Les deux caractérisations ne spécifient pas de procédure sur des descriptions finies.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que le laboratoire doit certifier

Dans CYC-0046, le réseau périodique de glace a 128 sites de degré quatre et 256 liaisons. Un prolongement des flèches déjà lues doit donner exactement deux entrées par site. Le cycle établit qu’en période quatre, huit lectures sont nécessaires et suffisantes pour qu’une prescription impossible échappe aux contrôles spécifiés. La borne supérieure emploie un témoin explicite. La borne inférieure demande aussi une analyse géométrique des petites coupes et de la propagation. [Énoncé de CYC-0046](../../../laboratoire/01_PROBLEM/cycle-0046/spec.md) · [Démonstration, §§1–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0046.md)

**Transfert et calcul.** On peut reprendre la construction du graphe d’incidence de M1 en restreignant les extrémités permises. Un site fournit deux places et une liaison peut choisir l’une des places de chacune de ses têtes autorisées. Une flèche lue restreint ce choix à une seule tête. Comme $2\times128=256$, affecter toutes les liaisons sans réutiliser de place remplit nécessairement toutes les places. On peut donc tester la condition de Hall du côté des places. Sur la rive $\{3,9,10,11,34,40,42,43\}$ du témoin local, j’ai repris le graphe du générateur et les huit lectures publiées. Le recomptage donne 9 liaisons internes et 14 liaisons de bord, dont 8 déjà dirigées vers l’extérieur. Les 16 places de la rive ont donc $9+14-8=15$ liaisons candidates. Ce déficit d’une liaison certifie l’impossibilité du prolongement. [Témoin et indices, §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0046.md) · [Contrôle historique du couplage](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0046-audit.md)

**Verdict.** L’argument fini de Hall dans M1 appuie directement le certificat à huit lectures déjà établi par le cycle 46. La non-moyennabilité sert à garantir assez de places dans le graphe infini de M1. Sur le graphe local, les orientations imposées permettent de constater le déficit par comptage. M1 ne fournit pas la borne inférieure de huit. Pour M2, le cycle ne fournit ni loi de groupe pour composer les prescriptions, ni application unitaire dont le défaut mesurerait le manque de têtes. Aucun appui supplémentaire au cycle ou à une conclusion générale sur P/NP n’est établi.

## Contrôles et limites de lecture

Lecture ciblée des textes paginés, puis contrôle visuel à 200 ppp des pages PDF 1 et 9 de M1 et 1 et 17 de M2. La contre-lecture a porté sur l’hypothèse de dénombrabilité, les inégalités strictes de M2 et la raison pour laquelle on peut échanger les deux côtés du couplage dans le calcul local. Le recomptage vérifie cette rive précise. La preuve géométrique d’optimalité et les preuves analytiques complètes n’ont pas été reproduites.

À la révision indiquée dans les liens, l’index de formalisation associe M1 à la déclaration Lean **OAI.Dixmier.current_main_theorem** dans **OAI/Analysis/Unitarizability/AllDiscrete.lean**. Aucune entrée correspondante à M2 n’a été repérée dans cet index. La déclaration est répertoriée, sans vérification ici d’un reçu de compilation externe ni compilation locale. La fiche et sa contre-lecture relèvent d’un seul lecteur.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 et M2 et leurs renvois dans les textes, à la révision citée dans la fiche. Les numéros entre crochets sont ceux des manuscrits. [M1, p. 18–19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Unitarizability-Implies-Amenability-for-Countable-Groups-September-23-2026/paper.pdf#page=18) · [M2, p. 18–19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-Ulam-Stability-Characterizes-Amenability-October-5-2026/strong-ulam-stability.pdf#page=18)

[Liste complète des 19 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-251-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jacques Dixmier, *[Les moyennes invariantes dans les semi-groupes et leurs applications](<https://acta.bibl.u-szeged.hu/13605/1/math_012_pars_a_213-227.pdf>)* | 1950 | M1 [4] · La construction du produit scalaire invariant s’applique à toute représentation uniformément bornée d’un groupe moyennable (p. 17). | à verser |
| Inessa Epstein, Nicolas Monod, *[Nonunitarizable representations and random forests](<https://arxiv.org/abs/0811.3422>)* | 2009 | M1 [6] · La répartition entre lignes et colonnes et le passage des cocycles aux représentations triangulaires sont repris aux propositions 2.2 et 3.2. | à verser |
| Philip Hall, *[On representatives of subsets](<https://doi.org/10.1112/jlms/s1-10.37.26>)* | 1935 | M1 [10] · La condition de voisinage permet d’attribuer une place distincte à chaque arête, d’abord sur les sous-familles finies (p. 9). | [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter\|application du critère de couplage]] |
| Gilles Pisier, *[Are unitarizable groups amenable?](<https://arxiv.org/abs/math/0405282>)* | 2004 | M1 [16] · L’induction étend une représentation du sous-groupe au groupe entier en conservant la borne uniforme (lemme 5.1). | à verser |
| H. Furstenberg, *Boundary theory and stochastic processes on homogeneous spaces* | 1973 | M2 [5] · La théorie du bord fournit l’action minimale fortement proximale non triviale qui lance la construction (§ 2). | à verser |
| P. Jordan, E. Wigner, *[Über das Paulische Äquivalenzverbot](<https://doi.org/10.1007/BF01331938>)* | 1928 | M2 [7] · Les chaînes de parité produisent les relations d’anticommutation utilisées dans (4.3). | à verser |
| D. Kazhdan, *[On ε-representations](<https://doi.org/10.1007/BF02761236>)* | 1982 | M2 [9] · Le sens moyennable du théorème 1.1 est la correction uniforme des presque-représentations (p. 18). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-251/README.md`](../../../fiches/openai-math-251/README.md)
