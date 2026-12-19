---
aliases:
  - "Famille 158 · Pourquoi cinq couleurs ne suffisent pas pour le plan"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-158/README.md"
---

# Famille 158 · Pourquoi cinq couleurs ne suffisent pas pour le plan

Statut — Fiche de lecture. Appui local à la projection d’une égalité conditionnelle dans CYC-0036.

Relevé — 2026-11-28

Mots-clés — coloration du plan, distance unité, fuseau de Moser, égalité forcée, projection existentielle

Concepts — decision, verification, transfert, comptage
Repasse — 2026-12-02, GPT (repasse complète, lot 30)

## Questions et réponses

**Peut-on colorier tous les points du plan avec cinq couleurs sans que deux points distants d’une unité aient la même couleur ?** Le manuscrit exclut un tel coloriage, même pour des classes de couleurs arbitraires. Il passe à une version mesurable du problème et montre que chacune des trois longueurs possibles d’un cycle de couleurs conduit à une contradiction.

**Comment un gadget de coloration projette-t-il l’égalité conditionnelle g ∨ (x=y) ?** Avec trois couleurs, des pointes différentes laissent une seule couleur aux deux sommets adjacents internes, ce qui est impossible. Lorsque la garde autorise une quatrième couleur, deux couleurs restent et les deux pointes deviennent libres.

**La projection du gadget de couleurs préserve-t-elle les multiplicités du bloc SAT qu’il représente ?** L’énumération certifie les six triplets visibles admissibles. Le nombre de prolongements privés dépend du gadget et demande une comparaison distincte si l’on veut compter.

## En mots simples

Deux points séparés par la distance prescrite doivent avoir des couleurs différentes. Un coloriage quelconque peut être si irrégulier qu’on ne sait pas directement mesurer la région occupée par une couleur. La preuve le remplace par un coloriage mesurable où les violations sont négligeables lorsqu’on tire une position et une direction. Avec cinq couleurs, les frontières imposent un cycle de couleurs, et chacune de ses longueurs possibles mène à une impossibilité.

## Ce qui a débloqué

- **Familles** — transformation, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — On étudie les frontières d’un coloriage mesurable faible pour obtenir des configurations interdites dans le plan.
- **Sphère d’accueil** — analyse
- **Outil** — Passer d’un coloriage arbitraire à un coloriage mesurable faible par les symétries et la rigidité spectrale. — ancrage : « Le passage vers la version mesurable utilise les symétries du plan algébrique et une rigidité spectrale. »
- **Hypothèse qui rend l’outil applicable** — Pour cinq couleurs, les frontières du coloriage faible imposent un cycle de longueur trois, quatre ou cinq. — ancrage : « Avec cinq couleurs, l’hypothèse d’un coloriage faible force un cycle de trois, quatre ou cinq couleurs associé à des ensembles connexes de frontière. »
- **Forme d’obstacle levé** — Traiter toutes les longueurs possibles de ce cycle. — ancrage : « Les trois longueurs conduisent à une contradiction. »
- **Ce que l’outil ne donne pas** — Le pavage à sept couleurs et l’impossibilité à cinq laissent une valeur intermédiaire à examiner.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le problème de Hadwiger–Nelson

Colorions chaque point du plan. Deux points distants d’exactement une unité doivent recevoir des couleurs différentes. Combien de couleurs faut-il ? Le manuscrit unique de la famille prouve en ZFC que, pour **tout** coloriage à cinq couleurs, même si ses classes sont arbitraires, **il existe** une paire de même couleur à distance un. Un pavage hexagonal fournit un coloriage à sept couleurs. Il reste donc à départager six et sept. L’objet est le plan entier, avec une contrainte par paire à distance un. Le théorème ne prend aucune instance finie de taille variable en entrée. [M1, p. 1–3, théorème 1.1 et construction hexagonale] [Manuscrit M1, OpenAI, 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf)

La preuve établit d’abord que, pour tout entier fini $k\ge 1$, l’existence d’un coloriage propre à $k$ couleurs équivaut à celle d’un coloriage mesurable *faible*. Dans ce dernier, pour tout rayon $R>0$, les couples formés d’un point du disque de rayon $R$ centré en zéro et d’une direction unité donnant la même couleur aux deux extrémités ont mesure produit nulle (aire et longueur d’arc normalisée). Le passage vers la version mesurable utilise les symétries du plan algébrique et une rigidité spectrale. Dans le sens inverse, les points de densité un de chaque classe évitent strictement la distance unité. On translate chaque configuration finie dans l’ensemble des points typiques, puis on applique la compacité. [M1, p. 2, définition 1.2 et théorèmes 1.3–1.4, p. 3, aperçu, p. 25–26, lemme 4.3 et preuve du théorème 1.3]

Avec cinq couleurs, l’hypothèse d’un coloriage faible force un cycle de trois, quatre ou cinq couleurs associé à des ensembles connexes de frontière. Les trois longueurs conduisent à une contradiction. Dans le cas de longueur trois, le manuscrit place les sept sommets du **fuseau de Moser** dans des voisinages où seules trois couleurs subsistent presque partout. Une même petite translation évite les sept ensembles exceptionnels et conserve les distances. C’est là qu’intervient un certificat fini d’impossibilité à **trois** couleurs. L’existence d’un graphe fini impossible à **cinq** couleurs se déduit séparément de la compacité. [M1, p. 42–43, proposition 7.1, p. 52 et 54, propositions 8.2 et 8.5, p. 56–58, lemmes 8.8–8.9 et proposition 8.10, p. 5, preuve du corollaire 1.5]

## Comment deux triangles certifient une égalité

**Dans M1.** Deux triangles partagent une arête $AB$. Les couleurs de $A$ et $B$ sont distinctes. Avec trois couleurs, les deux pointes opposées doivent donc porter la troisième. Une seconde copie du motif force une autre égalité. Une arête unité relie alors deux sommets forcés égaux, ce qui clôt la contradiction. [M1, p. 57, équation (8.5) et figure 3]

**Au laboratoire.** CYC-0036 a calculé ce qu’un anneau de contraintes booléennes autorise sur trois fils visibles après avoir oublié ses fils privés. Lorsque la garde $g$ est fausse, les deux attaches $x,y$ doivent être égales. Lorsque $g$ est vraie, elles sont libres. CYC-0038 retrouve cette même relation après ajout d’une copie extérieure. [Résultat de CYC-0036](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md) · [Projection de CYC-0038](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md)

**Transfert calculé.** Prenons les deux pointes comme attaches $x,y$, chacune limitée aux couleurs 0 et 1. Pour reproduire la garde du laboratoire, ajoutons au motif une quatrième couleur accessible à $A,B$ seulement lorsque $g=1$. La relation visible s’obtient en demandant s’il existe deux couleurs distinctes pour $A,B$ parmi celles que les pointes n’ont pas prises. L’énumération donne les nombres de prolongements suivants.

| Garde et palette intérieure | $xy=00$ | $01$ | $10$ | $11$ |
|---|---:|---:|---:|---:|
| $g=0$, trois couleurs | 2 | 0 | 0 | 2 |
| $g=1$, quatre couleurs | 6 | 2 | 2 | 6 |

Si les pointes diffèrent et que la palette a trois couleurs, une seule couleur reste pour les deux extrémités de l’arête commune. Avec quatre couleurs, il en reste deux, attribuables dans deux ordres. Les six cases positives sur huit donnent exactement $g\lor(x=y)$. **Verdict.** Le motif du manuscrit, muni de cette garde ajoutée, fournit un petit témoin pour tester la relation de décision obtenue par les agents. Les multiplicités de la table dépendent du motif. Retrouver les fils privés dans les clauses de l’anneau et borner le coût de ce repérage exigent toujours la preuve propre au laboratoire.

## Vérifications et portée

Lecture ciblée du texte paginé et contrôle sur les images des pages 2, 57 et 58. La contre-lecture a distingué les deux usages de la compacité et les deux nombres de couleurs du certificat. Sur les onze arêtes du fuseau, l’énumération exhaustive donne zéro coloriage parmi $3^7$ affectations et 384 parmi $4^7$. En arithmétique rationnelle, les quatorze coordonnées issues de (8.5)–(8.6) entrent dans les sept boîtes annoncées. Pour chaque boîte, les inégalités strictes des tableaux 1 et 2 assurent la condition (8.4) et un carré du rayon compris strictement entre zéro et quatre. [M1, p. 56–60, § 8.5–8.6]

L’index officiel répertorie la déclaration Lean `OAI.EuclideanFiveColor.no_proper_five_coloring` dans `OAI/Geometry/PlaneColoring/Five.lean`. Le contrôle effectué ici porte sur l’entrée de l’index, les calculs finis et la lecture ciblée. Il ne comporte ni compilation Lean locale, ni audit indépendant de la démonstration analytique, ni mesure de coût sur SAT.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf) et les passages du manuscrit qui reprennent ces travaux. Les numéros de référence sont ceux de chaque texte.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| B. Bekka, P. de la Harpe et A. Valette, *Kazhdan’s Property (T)* | 2008 | M1, réf. 1. Les annexes D et G fournissent les théorèmes spectraux et les critères de moyennabilité utilisés pour construire une loi invariante puis sa partie continue. | à verser |
| N. G. de Bruijn et P. Erdős, *A colour problem for infinite graphs and a problem in the theory of relations* | 1951 | M1, réf. 4. Le théorème 1 recolle les coloriages des configurations finies. Il donne aussi l’existence d’un témoin fini à la borne de six couleurs. | à verser |
| K. J. Falconer, *The realization of distances in measurable subsets covering Rⁿ* | 1981 | M1, réf. 8. La méthode des points de densité permet au § 4.2 de passer d’une exclusion en mesure à l’exclusion stricte sur des points typiques. | à verser |
| H. Furstenberg, *Ergodic behavior of diagonal measures and a theorem of Szemerédi on arithmetic progressions* | 1977 | M1, réf. 10. Les lemmes 6.6 et 7.2 inspirent la tour d’extensions compactes. Le lemme 3.2 refait l’induction de mélange faible relatif. | à verser |
| A. Hatcher, *Algebraic Topology* | 2002 | M1, réf. 14. Le point fixe planaire et la réduction des chemins d’un graphe servent à extraire les interfaces et à repérer les milieux d’arêtes d’un circuit. | à verser |
| L. Moser et W. Moser, *Solution to problem 10* | 1961 | M1, réf. 19. Le graphe à sept sommets de l’équation (8.5) exclut trois couleurs dans les voisinages obtenus au § 8.5. | à verser |
| G. Sokolov et V. Voronov, *On the chromatic number of the plane for map-type colorings* | 2025 | M1, réf. 25. Les propositions 1–2 et 9 fournissent les précédents de l’exclusion par une interface et des bandes à couleurs complémentaires. | à verser |

[Tableau complet des 21 travaux](../../../laboratoire/02_LITERATURE/openai-math-158-travaux-anterieurs.md)

La référence 19 situe la solution de Moser et Moser aux pages 187–189 d’une rubrique collective. Le DOI de la rubrique entière n’est pas repris pour cette solution.

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-158/README.md`](../../../fiches/openai-math-158/README.md)
