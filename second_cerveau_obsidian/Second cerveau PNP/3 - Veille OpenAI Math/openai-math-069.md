---
aliases:
  - "Famille 069 · Correspondance géométrique de Langlands quantique au niveau irrationnel"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-069/README.md"
---

# Famille 069 · Correspondance géométrique de Langlands quantique au niveau irrationnel

Statut — Appui explicatif au critère de parité de CYC-0009, par un analogue fini du lemme 2.1.  
Relevé — 2026-11-28  
Mots-clés — Langlands géométrique, niveau irrationnel, caractère de Kummer, masque affine, test de parité  
Concepts — transfert, affine, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 22)

## Questions et réponses

**Comment écarter des familles de fibrés trop instables quand on compare les objets différentiels de deux espaces de fibrés ?** Sur une strate, une symétrie centrale agit sur la droite de torsion avec un poids entier. Lorsque le produit du poids et de l’exposant de torsion n’est pas entier, la cohomologie du facteur correspondant s’annule. La strate ne porte alors aucun objet de la catégorie tordue.

**Quand la moyenne d’un caractère de parité sur le groupe des masques affines s’annule-t-elle ?** Dès qu’un masque multiplie le caractère par −1, sa translation apparie tous les masques en termes opposés. Si le caractère est trivial, chaque terme vaut +1.

**Quelles propriétés du support rendent sa parité invariante sous tous les masques affines ?** Le support doit avoir une taille paire pour neutraliser le bit constant et le XOR de ses adresses doit être nul pour neutraliser toutes les formes linéaires.

## En mots simples

On veut comparer des objets différentiels sur deux espaces de fibrés. Certaines parties de ces espaces semblent ajouter des objets à la comparaison. Une symétrie y impose un poids qui devrait être entier pour qu’une contribution subsiste. Quand cette condition échoue, toute la contribution de la partie considérée disparaît.

## Ce qui a débloqué

- **Familles** — transformation, réduction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — M1 échange le groupe et son dual et transforme le niveau pour identifier les deux catégories de modules différentiels tordus. Le lemme 2.1 permet de supprimer certaines strates avant cette comparaison.
- **Sphère d’accueil** — algèbre
- **Outil** — Exploiter l’inversibilité de la différentielle sur les monômes du groupe multiplicatif. — ancrage : « Dans la preuve, sur chaque monôme de Laurent $t^n$ avec $n\in\mathbb Z$, la différentielle du facteur de Kummer agit par $n-sm$, un scalaire inversible. »
- **Hypothèse qui rend l’outil applicable** — Dans le lemme 2.1, le produit de l’exposant de torsion par le poids central n’est pas entier. — ancrage : « Si l’exposant de torsion $s$ vérifie $sm\notin\mathbb Z$, la catégorie tordue $D_Z(L^s)$ est nulle. »
- **Forme d’obstacle levé** — Éliminer des strates trop instables de la comparaison des catégories. — ancrage : « Ce critère sert ensuite à écarter des strates de fibrés trop instables. »
- **Ce que l’outil ne donne pas** — Le calcul de parité identifie les supports préservés et laisse leur biais initial libre.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

M1, seul manuscrit de la famille, compare deux façons de faire du calcul différentiel sur des espaces de fibrés. Pour toute courbe complexe lisse, projective et connexe $X$, tout groupe algébrique complexe simple et connexe $G$ et tout niveau décalé $c\in\mathbb C\setminus\mathbb Q$, le théorème 1.1 énonce l’équivalence

$$D_c(\mathrm{Bun}_G(X))\simeq D_{-1/(rc)}(\mathrm{Bun}_{G^\vee}(X)).$$

$\mathrm{Bun}_G(X)$ paramètre les fibrés principaux de groupe $G$ avec leurs automorphismes. L’équivalence identifie les catégories dérivées de tous les $D$-modules tordus indiqués, avec leurs morphismes. Le groupe dual $G^\vee$ dépend de la donnée radicielle entière de $G$. Le nombre $r\in\{1,2,3\}$ dépend des longueurs des racines. La construction fixe des épinglages duaux et une caractéristique thêta sur $X$. Elle couvre les niveaux non réels et toutes les composantes connexes. Ces données géométriques sont les paramètres de l’énoncé, qui ne fixe aucune longueur d’entrée binaire. [M1, p. 3, théorème 1.1 et formule (1.2), PDF figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf)

Le **lemme 2.1** isole une annulation exploitable. Supposons qu’un groupe multiplicatif central de l’inertie d’un champ algébrique $Z$ agisse sur une droite $L$ avec un poids entier fixé $m\ne0$. Si l’exposant de torsion $s$ vérifie $sm\notin\mathbb Z$, la catégorie tordue $D_Z(L^s)$ est nulle. Dans la preuve, sur chaque monôme de Laurent $t^n$ avec $n\in\mathbb Z$, la différentielle du facteur de Kummer agit par $n-sm$, un scalaire inversible. Sa cohomologie s’annule. L’équivariance identifie alors, après intégration, un facteur nul et un facteur constant qui détecte tout objet non nul. Ce critère sert ensuite à écarter des strates de fibrés trop instables. [M1, p. 7, lemme 2.1 et p. 8, proposition 2.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf#page=7)

## Quelle étape de CYC-0009 s’en éclaire ?

Le laboratoire ajoute à une table booléenne $F$ sur $n$ bits un masque affine uniforme $h(x)=d+a\cdot x$, avec les opérations dans $\mathbf F_2$. Il cherche quels tests de parité sur les $2^n$ adresses gardent un signal après ce tirage. À trois bits, son audit identifie les quatorze plans affines et le cube entier comme les seuls supports non vides dont la parité est préservée. [Démonstration du cycle](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0009.md) · [Audit et témoins](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009-audit.md)

**Inférence de transfert.** Dans les deux preuves, on intègre une quantité qui se transforme suivant un caractère. Sur le groupe fini des masques, l’intégrale devient une moyenne. Pour un support $S$, la parité signée de $F$ est multipliée par $\chi_S(h)=(-1)^{d|S|+a\cdot(\bigoplus_{x\in S}x)}$. Si un masque $h_0$ donne le signe $-1$, la translation $h\mapsto h+h_0$ apparie les termes opposés et la moyenne vaut zéro. Elle vaut un exactement lorsque $|S|$ est pair et que la somme binaire des adresses de $S$ est nulle. Cette preuve finie explique la sélection des tests. Le lemme géométrique lui-même porte sur la cohomologie d’un système local sur le groupe multiplicatif et ne s’applique pas directement aux tables.

**Contrôle effectué.** Pour $n=3$, j’ai sommé les signes sur les 16 masques pour chacun des 255 supports non vides. La somme vaut 16 pour 14 supports de taille quatre et pour le support de taille huit. Elle vaut zéro pour les 240 autres. Un caractère préservé transmet le biais initial de $F$ sur son support, qui peut lui-même être nul. Le calcul laisse donc ouverte la borne d’avantage pour tous les circuits de test aux longueurs admissibles arbitrairement grandes.

**Portée de la lecture.** Dans le texte paginé de 119 pages, j’ai rapproché l’énoncé et le plan de preuve (p. 3–5), le lemme et son emploi (p. 7–8), puis la construction des inverses (p. 110–111). J’ai relu sur les images des p. 3 et 7 à 200 dpi le signe du niveau dual et la condition exacte $sm\notin\mathbb Z$. L’index Lean fourni ne répertorie pas ce manuscrit. Aucun théorème de M1 n’a été recompilé ici. La contre-lecture et le calcul fini ont été effectués par le même lecteur, sans audit indépendant de cette fiche ni vérification intégrale de la preuve géométrique.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques de [M1, p. 116–119](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf#page=116) et les passages qui les emploient. Les pages indiquées dans le tableau sont celles des PDF. Le [relevé complet des 35 travaux](../../../laboratoire/02_LITERATURE/langlands-quantique-niveau-irrationnel-travaux-anterieurs.md) précise les autres emprunts.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Tomoyuki Arakawa et Edward Frenkel, *Quantum Langlands duality of representations of W-algebras* | 2019 | Concentre en degré zéro la réduction d’un module de Weyl au niveau irrationnel. [M1, p. 77, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf#page=77) | à verser |
| Justin Campbell, Gurbir Dhillon, Sam Raskin, *Fundamental local equivalences in quantum geometric Langlands* | 2021 | Transporte le calcul local aux modules de Whittaker par équivalence sphérique. [M1, p. 25, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf#page=25) | à verser |
| Joakim Færgeman et Sam Raskin, *Non-vanishing of geometric Whittaker coefficients for reductive groups* | 2022 | Détecte les objets non nuls par les coefficients géométriques de Whittaker. [M1, p. 44, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf#page=44) | à verser |
| Boris Feigin et Edward Frenkel, *Duality in W-algebras* | 1991 | Identifie les deux algèbres W aux niveaux duaux. [M1, p. 72, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf#page=72) | à verser |
| Dennis Gaitsgory et Sam Raskin, *Proof of the geometric Langlands conjecture V: the multiplicity one theorem* | 2024 | Fournit l’équivalence géométrique non tordue utilisée pour l’objet du vide. [M1, p. 50, réf. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf#page=50) | à verser |
| Sam Raskin, *W-algebras and Whittaker categories* | 2021 | Identifie les modules du vide avec leurs vecteurs cycliques sous la dualité locale. [M1, p. 72, réf. 32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf#page=72) | à verser |

## Liaisons

- résout : [[1 - Fiches de fond/38-quotient-et-tests-tables-masquees|Que distingue un circuit sur les tables masquées de Gap-MCSP ?]] (explique par la moyenne des caractères la survie des tests de parité du)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-069/README.md`](../../../fiches/openai-math-069/README.md)
