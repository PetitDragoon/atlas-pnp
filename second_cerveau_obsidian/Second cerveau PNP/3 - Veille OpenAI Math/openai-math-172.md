---
aliases:
  - "Famille 172 · Quelles figures reviennent dans tout coloriage euclidien ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-172/README.md"
---

# Famille 172 · Quelles figures reviennent dans tout coloriage euclidien ?

Statut — Appui local au témoin de CYC-0032 sur les comptages par paires  
Relevé — 2026-11-28  
Mots-clés — géométrie de Ramsey, tenseur, projection, histogramme des violations, cercle signé  
Concepts — comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 31)

## Questions et réponses

**Comment décider si une figure finie doit réapparaître tout entière d’une couleur, sans que la copie déforme aucune distance ?** On fixe le nombre de couleurs avant de choisir la dimension où chercher la copie. Pour une figure qui engendre l’espace considéré, l’existence d’une copie monochrome dans tout coloriage en dimension suffisante équivaut à l’existence d’une matrice qui satisfait des équations exactes sur ses coordonnées.

**Dans quel ordre choisit-on la dimension et le coloriage pour une figure euclidienne de Ramsey ?** Une fois la figure et le nombre de couleurs fixés, il doit exister une dimension dans laquelle tout coloriage contient une copie monochrome conservant toutes les distances. La dimension peut dépendre du nombre de couleurs.

**Pourquoi toutes les observations sur deux clauses coïncident-elles pour les deux formules du cycle 32 ?** La différence des histogrammes est $(z_6-1)(z_7-1)(z_8-1)$. Oublier une clause revient à mettre sa variable à un. Toute projection sur deux indices annule donc le produit, tandis que son terme constant révèle un écart d’une solution.

## En mots simples

On voudrait reconnaître une figure qui réapparaît avec toutes ses distances dès qu’on colorie un espace de dimension assez grande. Savoir que ses points sont sur une même sphère laisse échapper certaines relations entre leurs coordonnées. On garde séparés les deux facteurs de chaque produit dans un premier calcul. On demande ensuite que leur multiplication restitue l’identité sur les directions de l’espace. L’existence d’une matrice qui satisfait ces deux exigences caractérise les figures cherchées.

## La famille et son résultat

Un triangle dessiné avec des longueurs précises peut-il réapparaître tout entier d’une seule couleur, quelle que soit la façon de colorier l’espace ? Le manuscrit unique M1 répond pour toute figure finie non vide. On fixe la figure $A$. Pour **chaque** nombre de couleurs $r\ge2$, il doit exister une dimension $D\ge1$ telle que **tout** coloriage de $\mathbb R^D$ en $r$ couleurs contienne une copie monochrome de $A$ conservant exactement toutes les distances. Le choix de $D$ précède celui du coloriage. Même les coloriages non mesurables sont admis. [M1, p. 1–2, § 1]

Le singleton a toujours cette propriété. Pour $s\ge2$ points distincts qui engendrent affinement $\mathbb R^d$, posons $p_i=(1,a_i)^{\mathsf T}$. Soit $F$ le corps engendré sur $\mathbb Q$ par les $sd$ coordonnées des points, $B=F\otimes_{\mathbb Q}F$ et $m_F(x\otimes y)=xy$. Le théorème 1.1 caractérise la propriété de Ramsey par l’existence d’une matrice $P$ de taille $(d+1)\times(d+1)$ sur $B$ vérifiant

$$
(p_i\otimes1)^{\mathsf T}P(1\otimes p_i)=0\quad(1\le i\le s),
\qquad
m_F(P_{\alpha\beta})=\delta_{\alpha\beta}\quad(1\le\alpha,\beta\le d).
$$

La première famille d’égalités porte sur les tenseurs eux-mêmes. La seconde impose l’identité au bloc spatial après multiplication, en laissant libre la ligne et la colonne d’indice zéro dans cette seconde condition. Multiplier la première égalité donne une équation de sphère, qui perd une partie de l’information. Le critère utilise les relations exactes entre coordonnées. Aucune complexité en bits pour des coordonnées réelles approchées n’en découle. [M1, p. 2, théorème 1.1, et p. 3, § 1.2]

Tout sous-ensemble non vide d’une configuration euclidienne finie dont les isométries agissent transitivement est Ramsey. Il en va de même de tout ensemble de un à cinq points distincts sur un cercle. Cela inclut des quadrilatères qui ne plongent dans aucune configuration finie transitive. À l’inverse, le manuscrit construit neuf points d’un cercle à partir de neuf paramètres algébriquement indépendants sur $\mathbb Q$ pour lesquels la propriété échoue. [M1, p. 22, corollaire 7.2, et p. 23, corollaires 7.4–7.5 et proposition 7.6.] [Manuscrit M1, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf)

## Ce qui a débloqué

- **Familles** — algébrisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Exprimer l’existence de copies monochromes par des équations matricielles sur le carré tensoriel du corps des coordonnées.
- **Sphère d’accueil** — algèbre
- **Outil** — Imposer l’annulation avant multiplication et l’identité du bloc spatial après multiplication. — ancrage : « La première famille d’égalités porte sur les tenseurs eux-mêmes. La seconde impose l’identité au bloc spatial après multiplication, en laissant libre la ligne et la colonne d’indice zéro dans cette seconde condition. »
- **Hypothèse qui rend l’outil applicable** — Pour le critère matriciel, les points distincts engendrent affinement l’espace choisi. — ancrage : « Pour $s\ge2$ points distincts qui engendrent affinement $\mathbb R^d$, posons $p_i=(1,a_i)^{\mathsf T}$. »
- **Forme d’obstacle levé** — Détecter les contraintes que perd la seule équation d’une sphère. — ancrage : « Multiplier la première égalité donne une équation de sphère, qui perd une partie de l’information. »
- **Ce que l’outil ne donne pas** — Un coût en bits pour décider à partir de coordonnées approchées.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf) et les renvois dans sa démonstration.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Robert Ellis, *Distal transformation groups* | 1958 | [M1 réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf#page=15) · P. 15, construire un idempotent dans le semi-groupe compact d’ultrafiltres. | à verser |
| Paul Erdős, Ronald L. Graham, Peter Montgomery, Bruce L. Rothschild, Joel Spencer et Ernst G. Straus, *Euclidean Ramsey theorems. I* | 1973 | [M1 réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf#page=6) · P. 6 et 14, stratégie du coloriage par invariant et réduction à une dimension finie par compacité. | à verser |
| A. W. Hales et R. I. Jewett, *Regularity and positional games* | 1963 | [M1 réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf#page=16) · P. 16, obtenir une ligne combinatoire monochrome dans des mots de longueur finie. | à verser |
| Neil Hindman et Dona Strauss, *Algebra in the Stone–Čech Compactification: Theory and Applications* | 1998 | [M1 réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf#page=15) · P. 15, multiplication des ultrafiltres et existence d’un idempotent avec la convention de continuité retenue. | à verser |
| Imre Leader, Paul A. Russell et Mark Walters, *Transitive sets and cyclic quadrilaterals* | 2011 | [M1 réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf#page=23) · P. 23, existence de cerfs-volants cycliques sans prolongement transitif fini, utilisée dans le corollaire 7.5. | à verser |
| Imre Leader, Paul A. Russell et Mark Walters, *Transitive sets in Euclidean Ramsey theory* | 2012 | [M1 réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf#page=4) · P. 4 et 16, formulation en mots et groupes qui fait apparaître le nombre inconnu de positions variables. | à verser |
| Joseph Liouville, *Sur des classes très-étendues de quantités dont la valeur n’est ni algébrique, ni même réductible à des irrationnelles algébriques* | 1851 | [M1 réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf#page=24) · P. 24, constante transcendante donnant le paramètre explicite de la proposition 7.7. | à verser |
| Dömötör Pálvölgyi, *A cyclic non-Ramsey heptagon* | 2026 | [M1 réf. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf#page=23) · P. 23, interpolation par produits de deux équations de droites. Le manuscrit signale que l’argument antérieur pour sept points génériques figure dans une annexe indiquée comme non vérifiée. | à verser |
| Saharon Shelah, *Primitive recursive bounds for van der Waerden numbers* | 1988 | [M1 réf. 22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf#page=16) · P. 16, autre preuve de l’existence de la longueur des mots. Sa borne quantitative n’est pas nécessaire. | à verser |
| The Stacks Project Authors, *The Stacks Project* | 2026 | [M1 réf. 23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf#page=8) · P. 8, platitude de la complétion d’un anneau noethérien pour conserver l’injection de quotients. | à verser |

## Ce qui passe au cercle des lampes

**Dans la preuve de M1.** Le lemme 3.1 construit des poids rationnels signés à support fini sur un réseau $\mathbb Z^k$. Il suppose que le tenseur d’une matrice rationnelle symétrique $C$ s’annule après projection dans le carré tensoriel de chaque quotient par l’espace rationnel engendré par un sous-groupe donné. Les poids ont alors somme nulle dans chaque classe de chacun de ces sous-groupes, premier moment nul et second moment $C$. L’observation réutilisée ici se trouve au début de la preuve. Si l’exposant d’un monôme indique une configuration et son coefficient un poids, projeter les configurations additionne les coefficients qui ont la même image. Pour une projection qui oublie une coordonnée, cela revient à mettre la variable correspondante à $1$. [M1, p. 8, lemme 3.1, équations (9)–(10) et début de la preuve]

**Dans le laboratoire.** CYC-0032 donne deux formules $U$ et $S$ à six lampes et huit clauses supplémentaires. Sur les 20 mots licites du cercle, les effectifs de violation de chaque clause et de chaque paire coïncident. Le mot `001101` viole ensemble les clauses 6, 7 et 8 de $U$. Pour $S$, aucun mot ne viole les trois. Le nombre de solutions est zéro pour $U$ et un pour $S$. [Démonstration de CYC-0032, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Calcul de transfert.** Pour chacune des deux formules $F'$, attribuons à chaque mot licite le monôme dont les facteurs $z_i$ désignent les clauses qu’il viole. Leur somme $H_{F'}$ enregistre l’histogramme complet. En énumérant les $2^6=64$ mots, en écartant ceux qui ont trois bits identiques consécutifs sur le cercle et en appliquant les huit règles du témoin, on obtient exactement

$$H_U-H_S=(z_6-1)(z_7-1)(z_8-1).$$

Pour garder seulement deux indices de clauses, il faut mettre à $1$ au moins une des trois variables du produit. Le résultat est donc nul, quelle que soit la paire retenue. Ainsi les quatre cases de chacune des $\binom82=28$ projections coïncident. Le coefficient de $z_6z_7z_8$ vaut en revanche $+1$, et le terme constant vaut $-1$, l’écart entre les nombres de solutions. L’identité fournit un certificat court pour le témoin déjà construit. Produire un tel histogramme à partir de clauses quelconques reste une autre opération, dont le lemme ne borne pas le coût.

**Verdict.** Le calcul des sommes sur les fibres, repris de la preuve du lemme 3.1, explique exactement la perte d’information du cycle 32 et désigne le trio qui la rétablit sur ses deux formules. La classification géométrique et la construction générale d’un second moment prescrit ne sont pas nécessaires à ce calcul.

**Contrôles et portée.** Lecture ciblée du texte paginé, puis confrontation au PDF rendu à 200 dpi des pages 2, 8 et 23. La contre-lecture a vérifié l’ordre des quantificateurs, les deux domaines d’égalité et l’hypothèse d’indépendance du cas négatif. L’énumération locale a recalculé les huit coefficients signés non nuls, les 28 projections binaires et les deux nombres de solutions. L’index officiel répertorie la déclaration Lean `OAI.EuclideanRamsey.classification` dans `OAI/Combinatorics/EuclideanRamsey/Main.lean`. La consultation de cet index établit le référencement de la formalisation. Aucune compilation Lean, vérification des journaux de compilation tiers ni relecture indépendante de cette fiche n’a été effectuée.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Le trio qui distingue deux cercles de six lampes]] (exprime sous forme factorisée la différence entre les histogrammes complets du témoin de)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-172/README.md`](../../../fiches/openai-math-172/README.md)
