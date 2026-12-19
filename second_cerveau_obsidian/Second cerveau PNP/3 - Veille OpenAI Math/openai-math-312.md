---
aliases:
  - "Famille 312 · Ajouter une cellule sans changer le type d’homotopie"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-312/README.md"
---

# Famille 312 · Ajouter une cellule sans changer le type d’homotopie

Statut — Appui méthodologique au certificat de prolongement du cycle 19.  
Relevé — 2026-11-28  
Mots-clés — hypothèse d’homotopie de Grothendieck, expansion élémentaire, bord fixé, autarcie privée  
Concepts — modele, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 45)

## Questions et réponses

**Comment ajouter une cellule et une liaison à un espace sans que les nouveaux composés changent sa forme à déformation près ?** On ajoute librement une cellule parallèle à une cellule choisie et une cellule de dimension supérieure qui les relie. Pour comparer le modèle agrandi au modèle initial, on remonte chaque test avec son bord exact et avec un témoin reliant les deux cellules.

**Quel ajout cellulaire préserve les groupes d’homotopie du modèle étudié ?** On ajoute librement une cellule parallèle à une cellule de dimension n et une cellule de dimension n+1 les reliant. L’inclusion préserve les composantes et tous les groupes d’homotopie basés.

**Comment remonter un modèle du résidu après suppression de clauses par une affectation privée certifiée ?** On réinstalle les valeurs privées qui satisfont à elles seules chaque clause retirée. Chaque bit visible reste inchangé, ce qui préserve l’ensemble des mots prolongeables.

## En mots simples

Ajouter un point relié à un ancien par une flèche paraît inoffensif. En dimension supérieure, les cellules ajoutées se combinent avec les anciennes et engendrent bien d’autres cellules. Pour chacune des comparaisons exigées, il faut retrouver un témoin dans le modèle de départ en gardant exactement son bord. On garde assez de dimensions pour que la liaison qui justifie la comparaison reste elle aussi visible.

## Ce que démontre le manuscrit

Les points, les chemins entre points et les déformations entre chemins donnent une description d’un espace à plusieurs niveaux. Peut-on retrouver sa théorie de l’homotopie en ne manipulant que des cellules et des règles pour les composer ? M1, l’unique manuscrit de la famille, répond pour les ∞-groupoïdes globulaires faibles définis par un cohérateur de Grothendieck dans la convention d’Ara–Henry. Un tel cohérateur spécifie librement des opérations qui remplissent des bords compatibles. Pour chaque opération génératrice de dimension de sortie $j>0$, la forme sur laquelle elle s’applique est de dimension au plus $j$. Cette restriction porte sur les générateurs et peut cesser d’être vraie pour leurs composés. [M1, p. 4, définition 2.1]

Fixons un tel cohérateur $C$, un modèle cellulaire $X$, un entier $n\geq 0$ et une cellule quelconque $a$ de dimension $n$ dans $X$, y compris un composé. On ajoute librement une cellule parallèle $a'$ et une cellule de dimension $n+1$ qui va de $a$ à $a'$. L’inclusion du modèle initial dans le modèle agrandi induit une bijection sur les composantes et des isomorphismes sur tous les groupes d’homotopie basés. Pour $n=0$, cela revient à ajouter un point et une flèche qui le relie au point choisi. La difficulté est de contrôler aussi tous les composés que cet ajout crée. La présentation de $X$ peut être transfinie. Le théorème ne suppose donc aucune taille d’entrée finie. [M1, p. 2, théorème 1.1]

Ce résultat fournit l’hypothèse manquante dans la comparaison de Henry. Pour chaque $C$ admis, la réalisation géométrique et le foncteur du groupoïde fondamental de dimension infinie donnent une équivalence de Quillen entre la catégorie de semi-modèles de ces objets algébriques et les espaces topologiques. C’est en ce sens que les deux descriptions donnent la même théorie de l’homotopie. [M1, p. 24–25, corollaire 5.2] [Manuscrit d’OpenAI, 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Grothendieck-homotopy-hypothesis-via-elementary-expansions-September-24-2026/paper.pdf)

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Tester la conservation des groupes d’homotopie par des relèvements à bord fixé dans une troncature qui conserve aussi la liaison.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Tester chaque cellule au-dessus du bord prescrit et la relier à l’image du relèvement. — ancrage : « Le morphisme est une équivalence faible si et seulement si chaque test admet une cellule $x$ de bord **exactement** $b$ ainsi qu’une cellule de dimension $k+1$ allant de $f(x)$ à $y$. »
- **Hypothèse qui rend l’outil applicable** — Le modèle de départ est cellulaire et la cellule choisie peut être composée. — ancrage : « Fixons un tel cohérateur $C$, un modèle cellulaire $X$, un entier $n\geq 0$ et une cellule quelconque $a$ de dimension $n$ dans $X$, y compris un composé. »
- **Forme d’obstacle levé** — Il fallait contrôler les compositions engendrées par l’ajout libre. — ancrage : « La difficulté est de contrôler aussi tous les composés que cet ajout crée. »
- **Ce que l’outil ne donne pas** — La troncature contrôle la dimension du test.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1, références p. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Grothendieck-homotopy-hypothesis-via-elementary-expansions-September-24-2026/paper.pdf#page=26)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Dimitri Ara, *On the homotopy theory of Grothendieck ∞-groupoids* | 2013 | Donne le critère d’équivalence faible par relèvement à bord prescrit et le changement de bord. (réf. 1, p. 7) | à verser |
| Michael Barr et Charles Wells, *Toposes, Triples and Theories* | 1985 | Assure les propriétés de finitude des modèles algébriques et des cellules libres. (réf. 3, p. 5) | à verser |
| Clemens Berger, *A cellular nerve for higher categories* | 2002 | Donne les arités de recollement des théories globulaires utilisées pour les cellules. (réf. 4, p. 4) | à verser |
| Simon Henry, *Algebraic models of homotopy types and the homotopy hypothesis* | 2016 | Convertit l’équivalence de chaque expansion élémentaire en comparaison avec les espaces. (réf. 8, p. 25) | à verser |
| Mark Hovey, *Model Categories* | 1999 | Fournit la version cellulaire de l’argument du petit objet. (réf. 10, p. 5) | à verser |
| Edoardo Lanari, *Towards a globular path object for weak ∞-groupoids* | 2020 | Fournit la construction de cellules de chemins au moyen de cylindres coglobulaires. (réf. 12, p. 16) | à verser |
| Georges Maltsiniotis, *Infini groupoïdes d’après Grothendieck* | 2007 | Fixe la formulation par cohérateurs et les foncteurs de réalisation. (réf. 13, p. 1) | à verser |
| Georges Maltsiniotis, *Grothendieck ∞-groupoids, and still another definition of ∞-categories* | 2010 | Précise la définition des modèles globulaires et du groupoïde fondamental. (réf. 14, p. 1) | à verser |
| Daniel G. Quillen, *Homotopical Algebra* | 1967 | Permet d’adjoindre successivement les cellules pour résoudre les problèmes de relèvement. (réf. 15, p. 5) | à verser |

## Le contrôle qui se transpose

**Dans M1.** Pour tester une application $f:X\to Y$, on fixe une dimension $k\geq0$, un bord $b$ dans $X$ et une cellule $y$ de $Y$ de bord $f(b)$. Le morphisme est une équivalence faible si et seulement si chaque test admet une cellule $x$ de bord **exactement** $b$ ainsi qu’une cellule de dimension $k+1$ allant de $f(x)$ à $y$. Pour l’expansion d’indice $n$, le manuscrit effectue ce test en conservant les dimensions jusqu’à $q\geq\max\{n+1,k+1\}$. Ce seuil conserve à la fois l’expansion et le témoin qui relie les cellules. Il porte sur les dimensions, sans borner le nombre de cellules à traiter. [M1, p. 7–8, proposition 2.4, condition 3] [M1, p. 10, lemme 3.1] [M1, p. 22, fin de la preuve du théorème 1.1]

**Dans le laboratoire.** CYC-0019 retire les clauses touchées par une affectation de variables privées qui, à elle seule, satisfait chacune de ces clauses. Tout modèle initial se restreint à un modèle du résidu. Réciproquement, on prolonge tout modèle du résidu en remettant les valeurs privées certifiées. Chaque bit du bord garde sa valeur. Sur le fichier de 117 clauses, deux variables privées permettent ainsi le retrait de 20 clauses. [Preuve du cycle, § 2 et 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0019.md) · [Rapport du cycle 19](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0019.md)

**Inférence de transfert.** L’opération commune consiste à relever un témoin sans modifier son bord prescrit. On peut rendre le parallèle exact pour le *support*, l’ensemble des mots qui admettent un prolongement. Prenons pour objets les solutions et mettons une unique flèche entre deux solutions si elles ont le même mot visible. Les composantes de ce groupoïde sont exactement les mots du support. L’oubli des valeurs privées conserve le mot, et le certificat du cycle fournit un relèvement au-dessus de ce même mot. La bijection sur les composantes reformule ainsi la conclusion du cycle. Pour calculer ce relèvement, il faut encore trouver l’affectation privée et vérifier toutes les clauses touchées. L’expansion élémentaire de M1 ne fournit pas cette affectation.

**Épreuve sur deux bits.** Prenons la seule clause $b\lor h$, avec $b$ visible et $h$ privé. Pour $b=0$, l’unique prolongement est $h=1$. Pour $b=1$, les deux valeurs de $h$ conviennent. Après retrait de la clause et oubli de $h$, les deux mots visibles subsistent, avec le relèvement commun $h=1$. L’énumération compte trois solutions initiales pour deux mots visibles. Ce calcul sépare la conservation du support de celle des multiplicités.

**Verdict.** M1 éclaire la justification, mot par mot, d’un retrait déjà certifié dans CYC-0019. La découverte de nouvelles variables retirables et le coût du solveur restent à la charge de la méthode du laboratoire.

## Vérifications et portée

Lecture ciblée du texte paginé de M1, avec contrôle sur les images PDF des pages 2, 8, 22 et 24. La contre-lecture a porté sur l’hypothèse de cellularité, l’orientation du relèvement et la dimension nécessaire à son témoin. Les quatre affectations de l’exemple booléen ont été énumérées. L’index officiel de formalisation répertorie la déclaration Lean `OAI.Grothendieck.elementary_expansion`. Cette lecture vérifie son inscription. La compilation et la portée formelle du corollaire 5.2 n’ont pas été contrôlées ici. La contre-lecture et le calcul ont été effectués par le même lecteur, sans audit indépendant de la preuve du manuscrit.

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-312/README.md`](../../../fiches/openai-math-312/README.md)
