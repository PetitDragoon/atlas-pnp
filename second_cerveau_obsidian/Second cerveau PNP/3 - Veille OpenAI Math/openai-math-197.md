---
aliases:
  - "Famille 197 · Un inverse à droite peut manquer à gauche dans une algèbre de groupe"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-197/README.md"
---

# Famille 197 · Un inverse à droite peut manquer à gauche dans une algèbre de groupe

Statut — Lecture de quatre prépublications. Appui local à la reconstruction d’un mot manquant dans CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — finitude directe, algèbre de groupe, caractéristique deux, déterminant de Fuglede–Kadison, parité gardée, omission unique  
Concepts — comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 34)

## Questions et réponses

**Peut-on trouver deux sommes d’éléments d’un groupe dont le produit vaut un dans un ordre et diffère de un dans l’autre ?** Dans le premier exemple, le groupe est sans torsion et les coefficients sont pris dans le corps à deux éléments. Le produit des deux sommes vaut un dans un ordre seulement. Une troisième somme non nulle, annulée à gauche par la première, empêche le produit inverse de valoir un.

**Quel témoin exclut un inverse à gauche lorsque $ab=1$ dans l’exemple sans torsion ?** Le manuscrit construit aussi $c\ne0$ avec $ac=0$ dans $\mathbb F_2[G]$. Si $ba=1$, on aurait $c=(ba)c=b(ac)=0$, une contradiction.

**Comment retrouver les bits du mot manquant par une soustraction entière ?** Si le support $R$ résulte du retrait d’un seul mot $w$ au modèle $T$, alors $w_i=N_i(T)-N_i(R)$, où $N_i$ compte les mots dont le bit $i$ vaut 1. Cardinal et marge fournissent $N_i(R)$. Des échanges de mots peuvent préserver les mêmes comptes hors promesse.

## En mots simples

On cherche deux facteurs dont l’ordre change le résultat de la multiplication, même quand un des produits vaut un. Pour le voir, on construit un troisième élément qui disparaît quand on le multiplie à gauche par le premier. Si l’ordre inverse donnait aussi un, on pourrait défaire cette multiplication et retrouver cet élément. Or il est non nul. Il suffit donc de protéger ce témoin tout en imposant les deux produits voulus.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — algèbre
- **Transformation** — Dans M1, prescrire les produits en contrôlant la parité des composantes d’un graphe de couples. Les autres constructions et la conséquence sur le déterminant sont détaillées dans les notices M2 à M4.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Les pas simultanés gardent le terme du produit constant dans une composante. — ancrage : « Le terme du produit reste constant dans chaque composante de ce graphe de paires. »
- **Hypothèse qui rend l’outil applicable** — En caractéristique deux, la parité de la taille de chaque composante détermine sa contribution. — ancrage : « Une composante de taille paire s’annule en caractéristique deux. »
- **Forme d’obstacle levé** — Il fallait distinguer les deux ordres du produit tout en protégeant un témoin non nul. — ancrage : « Le témoin $c$ exclut $ba=1$, car cette égalité donnerait $c=(ba)c=b(ac)=0$. »
- **Autres résultats de la famille** — M2 réalise une paire matricielle en caractéristique deux puis la plonge dans une algèbre de groupe. M3 part de cette paire pour obtenir un déterminant strictement compris entre zéro et un. M4 construit sa propre paire pour un premier impair déterminé, par factorisation matricielle et produits d’idempotents.
- **Ce que l’outil ne donne pas** — La construction de M4 porte sur un premier impair particulier.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Quand peut-on inverser l’ordre d’un produit ?

La conjecture de finitude directe de Kaplansky demande si $ab=1$ entraîne $ba=1$ pour tout corps $K$, tout groupe $G$ et tous éléments $a,b$ de l’algèbre $K[G]$. Un élément de cette algèbre est une somme finie d’éléments du groupe, affectés de coefficients dans $K$. Lorsque $G$ est fini, la multiplication agit sur un espace de dimension finie, où un inverse d’un côté suffit. Trois manuscrits construisent des contre-exemples pour des groupes infinis. Le quatrième déduit du cas de caractéristique deux un contre-exemple à une conjecture sur les déterminants. [M1, p. 1, introduction] [M2, p. 1, théorème 1.1] [M3, p. 2, théorèmes 1.1 et 1.2] [M4, p. 1, théorème 1.1]

**M1 · Le groupe peut être sans torsion.** Il existe un groupe $G$ de présentation finie, sans élément d’ordre fini autre que l’identité, et trois sommes $a,b,c$ dans $\mathbb F_2[G]$ telles que $ab=1$, $ac=0$ et $c\ne0$. Le témoin $c$ exclut $ba=1$, car cette égalité donnerait $c=(ba)c=b(ac)=0$. Pour obtenir les deux produits prescrits, les auteurs font avancer simultanément deux sommets de graphes par une arête de même étiquette. Le terme du produit reste constant dans chaque composante de ce graphe de paires. Une composante de taille paire s’annule en caractéristique deux. Pour $ab$, une seule composante a une taille impaire et contribue l’identité. Pour $ac$, toutes s’annulent. Une construction topologique protège les racines, ce qui garantit $c\ne0$, et fournit un espace classifiant fini de dimension deux. La preuve sélectionne des graphes finis par un argument probabiliste. [M1, p. 1, théorème 1.1, p. 3–4, proposition 2.1, p. 30, §7] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/direct-finiteness.pdf)

**M2 · Un autre exemple en caractéristique deux.** Ici $K$ est un corps fini de caractéristique deux dont la taille peut dépasser deux. Le groupe, de présentation finie, contient un élément d’ordre premier impair. Des identités de sommes matricielles sur des points et des droites produisent d’abord des matrices inverses d’un seul côté. Un plongement dans une algèbre de groupe plus grande fournit ensuite deux éléments ordinaires $a,b$ avec $ab=1$ et $ba\ne1$. La prescription finie termine selon la preuve. Les auteurs indiquent ne pas l’avoir exécutée. Ils en déduisent aussi que $G$ est non sofique et qu’un automate cellulaire de règle locale finie sur les configurations $K^G$ est injectif et omet au moins une configuration. [M2, p. 1, théorème 1.1, p. 2, conséquence sur la soficité, p. 6, théorème 3.1, p. 26, corollaire 7.3] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/paper.pdf)

**M3 · Un déterminant strictement compris entre zéro et un.** Le manuscrit prend le contre-exemple de M2 comme hypothèse démontrée par son compagnon. Si $d$ est le degré du corps de M2 sur $\mathbb F_2$, il construit un nouveau groupe $G_D$ de type fini et une matrice carrée $A$ de taille $2d+1$ à coefficients dans $\mathbb Z[G_D]$, inversible dans $\mathbb Q[G_D]$. Son déterminant de Fuglede–Kadison est celui de l’opérateur de multiplication associé sur un espace de Hilbert. Il vaut $q^{-\theta}$ pour une puissance de deux $q>1$ et un réel $\theta>0$. L’intégrale logarithmique est donc finie et strictement négative, ce qui contredit la borne conjecturée. [M3, p. 2, théorèmes 1.1 et 1.2, p. 8, équations (5.1) et (5.2)] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-the-Group-Ring-Determinant-Conjecture-September-23-2026/paper.pdf)

**M4 · Un premier impair déterminé.** Posons $m=\binom{1200}{600}$ et prenons pour $p$ le plus petit diviseur supérieur à un de $(m!)^2+1$. Pour ce premier impair particulier, M4 spécifie un corps de cardinal $p^4$, un groupe de type fini avec torsion et deux sommes finies donnant $ab=1$ et $ba\ne1$. La preuve est indépendante de M2. Elle combine une factorisation matricielle attachée à un graphe sans triangles et des produits d’idempotents qui s’annulent dans un ordre prescrit. Le calcul triangulaire qui en résulte fournit un vecteur témoin du défaut d’inversion. La généralisation à tout premier impair excéderait l’énoncé. [M4, p. 1, théorème 1.1, p. 2, présentation de la construction, p. 18–19, lemmes 6.1 et 6.2] [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/paper.pdf)

## Retrouver le mot absent de CYC-0013

**Dans M2.** La preuve attribue un poids matriciel $W_v$ à chaque point $v$ d’un espace affine fini. La somme sur l’espace entier est nulle. Aux points retirés, les poids sont les projections sur les différents axes et leur somme est l’identité. Par soustraction, la somme sur les points conservés est donc l’opposé de l’identité. Le geste réutilisable consiste à mesurer la contribution des absents par la différence entre deux sommes de poids. [M2, p. 5–6, preuve de la proposition 2.3, équation (2.2)]

**Dans le laboratoire.** Pour un bord à $k\ge4$ bits, le cycle construit l’ensemble $R$ des mots qui admettent une extension satisfaisant les clauses. Il compare $R$ à un modèle $T$ dont une valeur de garde impose une parité et dont l’autre laisse les données libres. Le détecteur dispose déjà du cardinal de $R$ et des marges de ses $k$ coordonnées. Si un seul mot manque au modèle candidat, le cycle le trouve en parcourant les désaccords de deux diagrammes, le remet, puis contrôle l’égalité exacte. [Démonstration de CYC-0013](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md) · [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Fiche du cycle]]

**Transfert.** Remplaçons le poids matriciel de M2 par le vecteur entier des bits du mot. Si $R=T\setminus\{w\}$, alors, pour chaque coordonnée $i$, $w_i=N_i(T)-N_i(R)$, où $N_i(U)$ compte les mots de $U$ ayant un 1 en position $i$. La marge $d_i$ déjà disponible dans le cycle donne $N_i(R)=(|R|+d_i)/2$. Le modèle candidat fournit $N_i(T)$ directement. Les $k$ soustractions livrent donc un candidat sans parcourir les désaccords. L’intérêt porte sur sa reconstruction une fois les marges connues. Le contrôle exact de la réparation et le coût de la projection initiale subsistent.

**Essai et contre-épreuve.** Sur quatre bits écrits dans l’ordre garde puis données, imposons la parité paire quand la garde vaut zéro. Les 12 mots du modèle donnent les comptes $(8,6,6,6)$. Après retrait de $0101$, les 11 mots restants donnent $(8,5,6,5)$. La différence restitue $0101$. Échangeons ensuite $0000$ et $0011$ contre $0001$ et $0010$. Le cardinal et les quatre comptes restent identiques, mais réinsérer $0101$ laisse deux intrus. Ce cas explique la nécessité de vérifier l’égalité finale avec $T$. Une énumération locale a aussi retrouvé chaque omission pour chaque position de garde et les deux valeurs de chacune des polarités (garde et parité), sur tous les bords de quatre à huit bits, soit 10 656 essais.

**Verdict.** La soustraction des contributions dans M2 fournit au cycle 13 une dérivation sur les entiers d’un décodage déjà connu pour une omission unique. Les familles 006 et 196 le dérivent par parité. Les quatre résultats sur les groupes ne donnent ni une borne sur le coût de projection des clauses ni une conclusion sur P contre NP. [[3 - Veille OpenAI Math/openai-math-006|Décodage par les comptes modulo deux]] · [[3 - Veille OpenAI Math/openai-math-196|Preuve par appariement]]

**Portée des contrôles.** Lecture ciblée des textes paginés de la révision indiquée dans les liens, avec relecture sur rendus PDF à 200 ppp de M1 p. 1, M2 p. 1 et 6, M3 p. 8 et M4 p. 1. Les pages indiquées sont les pages PDF. L’index Lean fourni répertorie les déclarations de résultat principal de M2, M3 et M4. Aucune entrée correspondant au titre de M1 n’y a été trouvée. Le contrôle local a porté sur les énoncés, le calcul de l’omission et sa contre-épreuve. Les constructions de groupes n’ont pas été rejouées. Aucun journal de compilation par un tiers n’a été examiné et aucune compilation Lean n’a été effectuée ici. Cette lecture et sa contre-lecture sont du même lecteur. [Index Lean de la révision](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui emploient ces travaux. [M1, p. 30–31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/direct-finiteness.pdf#page=30) · [M2, p. 27–28](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/paper.pdf#page=27) · [M3, p. 8–9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-the-Group-Ring-Determinant-Conjecture-September-23-2026/paper.pdf#page=8) · [M4, p. 24–25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/paper.pdf#page=24). [Liste complète des 28 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/finitude-directe-algebres-de-groupes-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Richard J. Lipton et Robert Endre Tarjan, *A separator theorem for planar graphs* | 1979 | M1, réf. LT79, p. 22 · Le séparateur planaire borne le nombre de sommets à retirer pour fractionner un arrangement. | à verser |
| OpenAI, *A Torsion-Free Group Algebra with Zero Divisors* | 2026 | M1, réf. Ope26b, p. 24 · Le critère des cônes fournit le schéma de preuve pour l’asphéricité et la protection des racines. M1 reprend les chirurgies en détail. | [[3 - Veille OpenAI Math/openai-math-196\|Famille 196]] |
| Ken Dykema et Kate Juschenko, *On stable finiteness of group rings* | 2015 | M2, réf. DJ15, p. 13 · Un bloc matriciel dans une algèbre de groupe finie et son projecteur complémentaire convertissent la paire matricielle en paire scalaire. M4, réf. DJ15, p. 20 · L’adjonction du complément du bloc matriciel donne les deux éléments de l’algèbre de groupe. | à verser |
| Paul Erdős et László Lovász, *Problems and results on 3-chromatic hypergraphs and some related questions* | 1975 | M2, réf. EL75, p. 20 · Le lemme local permet d’éviter simultanément les événements interdits dans le choix probabiliste. | à verser |
| Bent Fuglede et Richard V. Kadison, *Determinant theory in finite factors* | 1952 | M3, réf. 4, p. 7 · Le calcul de la dérivée logarithmique sous la trace permet d’évaluer le déterminant. | à verser |
| OpenAI, *A Counterexample to Kaplansky’s Direct-Finiteness Conjecture in Characteristic Two* | 2026 | M3, réf. 8, p. 2 · La paire scalaire dont le produit dépend de l’ordre est l’hypothèse algébrique du contre-exemple au déterminant. | [[3 - Veille OpenAI Math/openai-math-197\|Famille 197]] |
| Ishay Haviv, *On minrank and the Lovász theta function* | 2018 | M4, réf. Hav18, p. 4 · La spécialisation de la construction polynomiale donne la matrice adaptée au seuil d’intersection. | à verser |
| Tomasz Prytuła, *Graphical complexes of groups* | 2024 | M4, réf. Pry24, p. 8 · Le critère d’injectivité locale des complexes de groupes guide la preuve donnée par cartes sphériques. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-197/README.md`](../../../fiches/openai-math-197/README.md)
