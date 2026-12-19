---
aliases:
  - "Famille 194 · La multiplicité de Lech et le comptage des prolongements"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-194/README.md"
---

# Famille 194 · La multiplicité de Lech et le comptage des prolongements

Statut — Appui local au comptage de CYC-0037 par un argument de la preuve.  
Relevé — 2026-11-28  
Mots-clés — multiplicité de Hilbert–Samuel, platitude, monômes dominants, cercle de lampes, prolongements  
Concepts — comptage, borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 34)

## Questions et réponses

**La multiplicité d’un anneau peut-elle diminuer quand on l’agrandit et que la croissance se mesure avec un nouvel idéal maximal ?** Pour un morphisme local plat entre anneaux locaux noethériens non nuls, la multiplicité de la cible est au moins celle de la source. Une borne de longueur traite le cas de caractéristique résiduelle positive. Le transport d’un éventuel contre-exemple à l’aide d’équations polynomiales traite le cas restant.

**Dans quel sens varie la multiplicité de Hilbert–Samuel sous un morphisme local plat ?** Pour tout morphisme local plat $R\to S$ entre anneaux locaux noethériens non nuls, $e(R)\le e(S)$. Les anneaux peuvent avoir des dimensions différentes et chacun utilise les puissances de son propre idéal maximal.

**Pourquoi le mot de ports 110 a-t-il trois prolongements et le mot 111 un seul ?** Pour 110, les relations sur les bits internes réduisent tout monôme à une combinaison de $1,v,w$. Trois affectations réalisent la borne. Pour 111, chaque bit interne est entouré de deux uns, ce qui le force à zéro.

## En mots simples

On mesure la croissance autour d’un point avant et après un agrandissement. La règle qui définit la taille du voisinage change avec l’anneau. Comparer les deux mesures demande donc plus que de transporter les anciens voisinages. Une borne sur la longueur permet la comparaison dans un premier cas. Dans le cas restant, une baisse de la multiplicité se transporterait dans le cas déjà traité.

## Ce qui a débloqué

- **Familles** — réduction, algébrisation
- **Sphère de départ** — algèbre
- **Transformation** — Encoder une baisse stricte par des équations qui conservent les deux inégalités dans les sens voulus lors du changement de caractéristique.
- **Sphère d’accueil** — algèbre
- **Outil** — Borne sur l’homologie de degré zéro en caractéristique résiduelle positive, puis transport d’un contre-exemple en caractéristique nulle. — ancrage : « En caractéristique résiduelle positive, la preuve utilise une borne uniforme sur la longueur de l’homologie de degré zéro d’un complexe libre. En caractéristique résiduelle nulle, elle transporte un hypothétique contre-exemple strict en caractéristique positive. »
- **Hypothèse qui rend l’outil applicable** — Le morphisme est local et plat entre deux anneaux locaux noethériens non nuls. — ancrage : « Pour tout morphisme local plat $R\to S$ entre anneaux locaux noethériens non nuls, $e(R)\le e(S)$. »
- **Forme d’obstacle levé** — Il fallait comparer des croissances définies par deux idéaux maximaux différents. — ancrage : « La platitude renseigne sur les puissances de celui de $R$ étendu à $S$, alors que la multiplicité de $S$ utilise les puissances de son propre idéal maximal. »
- **Ce que l’outil ne donne pas** — Dans l’application au comptage, seules les trois variables internes du petit exemple sont traitées.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Quand on agrandit un anneau local, que devient la croissance des voisinages infinitésimaux de son point fermé ? Pour un anneau local noethérien non nul $A$ de dimension $d$, d’idéal maximal $\mathfrak a$, cette croissance se mesure par la multiplicité de Hilbert–Samuel
$$
e(A)=\lim_{N\to\infty}\frac{d!\,\ell_A(A/\mathfrak a^N)}{N^d},
$$
où $\ell_A$ désigne la longueur comme $A$-module. En dimension zéro, $e(A)$ est la longueur de l’anneau. Le seul manuscrit de la famille, signé OpenAI et daté du 23 septembre 2026, démontre que **pour tout** homomorphisme local plat $R\to S$ d’anneaux locaux noethériens non nuls, $e(R)\le e(S)$. La platitude signifie ici que l’extension des scalaires conserve les suites exactes. Les dimensions peuvent différer et les corps résiduels et caractéristiques sont libres. La difficulté vient des deux idéaux maximaux. La platitude renseigne sur les puissances de celui de $R$ étendu à $S$, alors que la multiplicité de $S$ utilise les puissances de son propre idéal maximal. $N$ est un ordre de troncature. Le théorème ne fixe aucune taille d’entrée informatique. [M1, p. 1, théorème 1.1, et p. 39, § 8] · [Manuscrit original, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Lechs-multiplicity-conjecture-September-23-2026/paper.pdf)

En caractéristique résiduelle positive, la preuve utilise une borne uniforme sur la longueur de l’homologie de degré zéro d’un complexe libre. En caractéristique résiduelle nulle, elle transporte un hypothétique contre-exemple strict en caractéristique positive. Un pas de ce transport se prête à un usage plus élémentaire. Partant d’un morphisme local fini libre $R_0\to S_0$ d’anneaux locaux complets de même dimension $d>0$, avec un même corps de coefficients et corps résiduel infini $L$, le lemme 7.2 construit un système polynomial fini. Pour tout corps $K$, chaque solution dans $K[{}[t_1,\ldots,t_d]{}]$ fournit un nouveau morphisme de même type avec $e(R)\ge e(R_0)$ et $e(S)\le e(S_0)$. Pour la seconde borne, des relations de coefficient dominant un conservent leurs monômes dominants. L’idéal initial transféré contient donc l’idéal monomial initial d’origine. Les monômes qui échappent à ce dernier engendrent chaque nouvelle pièce graduée et en majorent la dimension. Des relations supplémentaires peuvent la réduire. [M1, p. 3–6, aperçu et théorème 2.1 ; p. 34–35, lemme 7.2 ; p. 37, formules (7.5)–(7.6)]

## Ce que comptent les agents

CYC-0037 examine un cercle de six lampes binaires. Chaque fenêtre de trois lampes consécutives, y compris au raccord, doit contenir les deux valeurs. Une clause positive impose qu’au moins une des lampes aux positions 1, 3 et 5 soit allumée. Ces trois positions sont les ports. Le laboratoire obtient sept mots de ports autorisés, avec un prolongement pour $111$ et trois pour chacun des six mots mixtes. Une fois les ports fixés, il reste trois lampes à déterminer. Ce sont ces poids différents qui empêchent de multiplier le nombre de mots de ports par un poids commun. [Démonstration de CYC-0037, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Rapport du cycle et portée du comptage](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

## Transfert testé sur six lampes

**Inférence.** On peut reprendre la majoration par les monômes dominants pour certifier le poids d’une ligne de ports. On travaille sur les rationnels. À un ensemble fini de prolongements binaires, on associe l’espace des fonctions qu’y induisent les polynômes. Sa dimension égale le nombre de prolongements, puisque le produit des facteurs $x$ ou $1-x$ correspondant à un mot vaut un sur ce mot et zéro sur les autres.

Fixons les ports à $110$ et écrivons le cercle $(1,u,1,v,0,w)$. La fenêtre $(1,u,1)$ impose $u=0$. Celle qui entoure le port nul impose $(1-v)(1-w)=0$. Les autres fenêtres sont alors satisfaites. Sur les prolongements, on a ainsi les relations $u=0$, $v^2=v$, $w^2=w$ et $vw=v+w-1$. Leurs monômes dominants pour un ordre compatible avec le degré sont $u,v^2,w^2,vw$. Tout monôme se réduit donc à une combinaison de $1,v,w$. **Il y a au plus trois prolongements.** Les trois témoins $(u,v,w)=001,010,011$ atteignent cette borne. Pour $111$, chaque lampe intermédiaire est entourée de deux uns et vaut zéro. Les rotations de deux positions et la complémentation des fenêtres donnent le même nombre de prolongements pour tous les mots mixtes, qui satisfont tous la clause. Le total vaut $1+6\times3=19$.

**Verdict.** L’argument de monômes dominants de la page 37 fournit un certificat algébrique du contre-exemple à l’uniformité des prolongements de CYC-0037. L’application porte sur la dimension d’un espace de fonctions sur quelques points. L’inégalité locale de Lech, prise seule, ne compte pas ces points. Le calcul laisse ouverte la recherche de certificats de taille polynomiale pour des câblages disjoints arbitraires.

**Contrôles effectués.** Lecture ciblée du texte paginé, de l’introduction, des hypothèses du théorème 2.1, de la construction du lemme 7.2 et de l’assemblage final. Lecture des pages PDF 1, 34, 35 et 37 rendues à 200 ppp. La contre-lecture a vérifié les deux sens d’inégalité du lemme et distingué famille génératrice et base. Une énumération directe a testé les huit prolongements de chacun des sept mots de ports admissibles et retrouvé les poids $3,3,3,3,3,3,1$ dans l’ordre binaire croissant. Cette vérification concerne l’exemple à six lampes. L’index de formalisation fourni ne contient aucune entrée au titre de Lech. Aucune compilation Lean ni relecture indépendante de la preuve complète n’a été réalisée pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 39–41](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Lechs-multiplicity-conjecture-September-23-2026/paper.pdf#page=39) et les passages qui emploient ces travaux. [Liste complète des 19 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/multiplicite-de-lech-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M. Artin, *Algebraic approximation of structures over complete local rings* | 1969 | M1, réf. 1, p. 38 · L’approximation fait descendre les solutions des équations du transfert à un voisinage étale. | à verser |
| H. Cai, S. Lee, L. Ma, K. Schwede et K. Tucker, *Perfectoid signature, perfectoid Hilbert–Kunz multiplicity, and an application to local fundamental groups* | 2026 | M1, réf. 5, p. 19 · L’homologie positive a longueur normalisée nulle et la longueur du quotient par les paramètres vaut sa multiplicité. | à verser |
| D. Eisenbud et F.-O. Schreyer, *Betti numbers of graded modules and cohomology of vector bundles* | 2009 | M1, réf. 8, p. 11 · Le produit de droites projectives construit le fibré qui impose les signes des caractéristiques d’Euler. | à verser |
| R. C. Heitmann, *The plus closure in mixed characteristic* | 1997 | M1, réf. 11, p. 30 · La forme par extension entière de Briançon–Skoda contrôle les puissances de l’idéal dans la comparaison des multiplicités. | à verser |
| S. B. Iyengar, L. Ma et M. E. Walker, *Multiplicities and Betti numbers in local algebra via lim Ulrich points* | 2022 | M1, réf. 14, p. 21, 27 · La construction du complexe libre court et l’invariance sous changement de base servent à comparer les multiplicités. | à verser |
| L. Ma, *Lech’s conjecture in dimension three* | 2017 | M1, réf. 20, p. 22, 33 · La réduction finie libre prépare l’encodage polynomial d’un contre-exemple et son passage en caractéristique positive. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-194/README.md`](../../../fiches/openai-math-194/README.md)
