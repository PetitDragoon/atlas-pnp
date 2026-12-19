# Inventaire des transformations globales · A · Carte du rivage : ce qui a déjà été évoqué

Statut — Rapport de l'agent A (« cartographe du rivage »), inventaire des transformations globales de P contre NP, 9 décembre 2026. Agent Claude Opus, contexte neuf, rôle Research. Sources lues par leur résumé, leur notice ou une page HTML ; aucun PDF ouvert, aucun fichier téléchargé. Chaque ligne porte son niveau de lecture. Rien n'est audité ni inscrit au registre des affirmations.
Relevé — 2026-12-09
Mots-clés — transformation globale, reformulation, transfert, P contre NP, NP contre coNP, P/poly, barrières, complexité descriptive, complexité des preuves, structures pseudofinies, ultrafiltres, BSS, τ-conjecture, GCT, faisceaux constructibles, catégories, semi-groupes, fonctions de Dehn, CSP à gabarit infini, extensions linéaires, sommes de carrés, transitions de phase, verres de spins, propriété du trou de recouvrement, systèmes dynamiques, entropie topologique, EDO polynomiales, mesure à ressources bornées, méta-complexité, MSC 2020, zones vides
Concepts — transfert, barriere, recherche, meta, modele

## Questions et réponses

**Dans quelles branches a-t-on déjà reformulé P contre NP, ou un de ses voisins, en entier ?** Le relevé compte 58 transformations évoquées. Elles se trouvent surtout en logique (complexité descriptive, longueur des preuves, structures pseudofinies, ultrafiltres, indépendance), en algèbre et en géométrie algébrique (VP contre VNP, géométrie de la complexité, machines sur ℂ et ℝ, τ-conjecture, faisceaux et catégories, semi-groupes, groupes), en optimisation, en physique statistique et en systèmes dynamiques. Huit d'entre elles sont des équivalences démontrées avec une question de complexité, et deux autres des équivalences partielles. Les autres sont des implications, des traductions par NP-complétude ou de simples analogies.

**Quelles sections de la classification MSC 2020 restent vides dans les sources consultées ?** Dix-sept sur 63 : K-théorie (19), fonctions d'une variable complexe (30), théorie du potentiel (31), plusieurs variables complexes (32), fonctions spéciales (33), équations aux différences (39), suites et séries (40), analyse harmonique euclidienne (42), transformations intégrales (44), équations intégrales (45), analyse fonctionnelle (46), analyse globale (58), mécanique des particules (70) et des solides (74), astronomie (85), géophysique (86), enseignement (97). La liste et les requêtes sont dans « Zones vides ».

**Que valent ces constats de vide ?** Ils sont faibles. Une partie des sections vides n'a reçu qu'une requête groupée, et plusieurs aucune requête dédiée, car le quota de recherche web a été atteint au milieu du travail. « Rien trouvé » veut dire « rien dans les sources consultées » ; la section « Limites » dit lesquelles.

## En mots simples

On cherche les endroits de l'océan où personne n'a encore jeté l'ancre. Pour cela, ce rapport dresse d'abord la carte des mouillages déjà occupés : toutes les fois où quelqu'un, mathématicien ou amateur, a dit « P contre NP, c'est en fait une question de logique », « de groupes », « de physique », « de dynamique ». Pour chacune, on note ce que deviennent l'énoncé du problème, la solution à vérifier et le calcul rapide, qui l'a dit, et si le lien est un vrai théorème ou une ressemblance. On passe ensuite la classification des mathématiques, section par section, pour voir où la carte reste blanche.

## Ce que le carnet savait déjà

**Fiches lues en entier** : [formes de P contre NP](../../../fiches/2026-11-29-formes-de-p-contre-np.md), [panorama](../../../fiches/2026-11-28-panorama-p-contre-np.md), [quatre pistes de transformation](../../../fiches/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art.md), [bibliothèque transversale](../../../fiches/2026-11-29-bibliotheque-transversale-des-methodes.md), [prouver une absence](../../../fiches/2026-11-29-prouver-une-absence.md), [carte des transformations et barrières](../transformations-et-barrieres/2026-12-01-carte.md) et son [relevé d'écarts](../transformations-et-barrieres/ECARTS.md), [barrières retournées](../barrieres-retournees.md). **Lues en partie** : [variantes de modèle](../panorama-p-np/variantes.md) (en entier sauf la fin), [blocage du 6 décembre](../../../fiches/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md) (T1 à T3), [cadrage T1](../../../fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md) (jusqu'à la question proposée), et la section « Questions et réponses » de quatre fiches : [arbres algébriques](../../../fiches/2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes.md), [géométrie de la complexité](../../../fiches/2026-12-01-methode-geometrie-de-la-complexite.md), [Kneser](../../../fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md). Je n'ai pas ouvert `laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/notes-direction.md`, que je n'ai pas écrit.

**Par le sens** (`mots_sens.py --index ~/.cache/second-cerveau/pnp -k 10`), huit questions :

| Question | Ce qui revient en tête |
|---|---|
| « reformuler P contre NP en géométrie » | formes de P contre NP, cadrage T1, panorama, fiche 12 (VP ≠ VNP), famille 049, fiches 02, 01, 04, bibliothèque transversale, résolution de Williams |
| « P contre NP en logique » | formes (« deux formes à ouvrir »), forme logique sur les cercles, concept « Étudier la difficulté de mesurer la complexité », fiches 01, 02, panorama, blocage « indiscernables seulement sans noms », grilles de parités, fiches 09, 04 |
| « P contre NP en topologie » | panorama, formes, fiches 01, 02, Williams, fiche 09, arbres algébriques (rang 7), cadrage T1, concept « Transporter un résultat », fiche 04 |
| « P contre NP en physique statistique » | panorama, formes, fiches 01, 02, 04, 09, bibliothèque, deux concepts, Quigley |
| « P contre NP et théorie des modèles » | panorama (section « Résultat » sur Fournier et Koiran), formes, fiche 02, 01, blocage du 6 décembre (section T1), cadrage T1, dépôt 45ck, famille 009, concept « Choisir le modèle de calcul », lemme de forçage |
| « P contre NP et systèmes dynamiques » | formes, panorama, fiche 09, 02, résolution de Szemerédi par la récurrence multiple (rang 5), fiche 01, deux concepts, blocage du 6 décembre, Williams |
| « P contre NP en théorie des nombres » | panorama, fiche 01, formes, fiche 02, cadrage T1, concept « Transporter », fiche 04, familles 026 et 009, fiche 09 |
| « P contre NP et théorie des catégories » | panorama, formes, fiche 01, cadrage T1, fiche 02, famille 009, dichotomie CSP par l'algèbre universelle, famille 317, Williams, fiche 04 |

`[Inférence]` Le sens ramène presque toujours les mêmes six fiches générales : le carnet n'a pas de fiche dédiée à une reformulation de P contre NP en topologie, en physique, en dynamique, en théorie des nombres ou en catégories.

**Par les mots** (`memoire.py mots`), 25 termes. « Mulmuley » : méthode GCT, deux fiches VP ≠ VNP, famille 138. « verre de spins » : familles 281, 234, 227, 217 (physique, sans lien affirmé avec P contre NP). « ultraproduit » : familles 201, 308, 296 et cadrage T1. « catégories » : familles 317, 208, 054, 069, 312, 319, 198 (aucune sur la complexité). « ergodique » : Szemerédi par récurrence, familles 293, 150, 146, 152, 147. « Yannakakis » : blocage du 6 décembre seul. « sommes de carrés » : familles 075, 182, 268, 074, 095, 020, parité hors de AC⁰[p]. « thermodynamique » : familles 267, 221 (Mézard–Parisi), 281, 364, 090. « Immerman » : forme logique sur les cercles, grilles de parités, blocage des indiscernables, famille 243. « Woeginger » : panorama seul. « Ben-Or » : arbres algébriques, cadrage C-496, ETH comme permanent creux. « Landauer » : famille 376 (un écoulement visqueux qui exécute un programme). « Razborov » : sept fiches de bornes inférieures. « pseudofini » : cadrage T1 seul. « quantique » : veille « rumeur P = BQP », familles 284, 283, 069, 279, 267, 276. Aucune fiche ne contient tous les mots pour « Blum Shub Smale », « Fagin ». « o-minimal », « Björner », « Smale », « Kolmogorov », « Basu », « chirurgie », « nœuds » ne rendent que des fiches sans rapport, ou la bibliothèque transversale.

**Catalogue des outils** (`grep -ci` ciblés dans `memoire/catalogue-outils.csv`) : « Smale » 2 lignes, « Mulmuley » 2, « Cook.*Reckhow » 8, « Fagin » 3, « Ising » 26 ; zéro pour Freedman, accidental, Lutz, Sapir, Birget, Bodirsky, Maymin, Gurevich, Poizat, Basu, Monasson, Gamarnik, Hartmanis, Ben-David, τ-conjecture.

**Ce que le carnet établissait.** Les douze formes du problème (circuits, algorithme donne borne, permanent contre déterminant, complexité des preuves, méta-complexité, cryptographie, symétries des contraintes, PCP, communication, difficulté contre hasard, forme logique, comptage). Les quatre pistes (polymorphismes, composition KRW, fonctions tranches, holographie), dont deux fermées telles quelles. Le statut de neuf arguments face aux trois barrières, et leur décomposition en hypothèses. Le transfert exact de Fournier et Koiran, et sept variantes de modèle (machines de temps infini, groupes, catégories, structures du premier ordre). Les trois transformations T1 (structures pseudofinies), T2 (générateurs en complexité des preuves) et T3 (topologie et coloration). Ce que le carnet n'avait pas : un relevé des reformulations hors de la logique et de l'algèbre, une grille par sections MSC des reformulations (la [carte MSC](../../../memoire/carte-transformations-msc.tsv) du carnet compte des documents co-classés dans zbMATH, pas des reformulations), et la page de Woeginger lue entrée par entrée.

## Méthode

Lecture du carnet, puis 63 consultations web environ (recherches et pages), jusqu'à épuisement du quota de recherche, puis une reprise de 15 consultations. Critère d'entrée fixé d'avance : un texte qui envoie P contre NP, NP contre coNP, P/poly contre NP, ou une barrière entière, vers une autre branche, par une équivalence, une implication ou une analogie revendiquée. J'ai ajouté une catégorie « traduction par NP-complétude » quand un problème propre à une autre branche est NP-complet : son appartenance à P équivaut alors à P = NP, mais la traduction n'apporte en général aucun outil de la branche d'arrivée. Les sections MSC viennent de `memoire/msc2020.tsv` (63 sections de premier niveau), dont le nombre est confirmé par [msc2020.org](https://msc2020.org/) (« 63 two-digit classifications »). Aucune transformation n'est classée par sa proximité avec une solution.

Abréviations du niveau de lecture : **[lu]** page lue ; **[résumé]** résumé ou notice ; **[moteur]** contenu restitué par le moteur de recherche à partir de sources secondaires ; **[carnet]** lu par le carnet, pas par moi ; **[mémoire]** de mémoire, non vérifié.

## Le tableau des transformations évoquées

Le « geste » dit ce que deviennent l'**instance**, le **témoin** et le **calcul polynomial**. « Lien » : équivalence prouvée, implication (dans quel sens), traduction par NP-complétude (équivalence au sens faible, sans outil transféré), analogie seulement.

### Logique et fondements (03)

| N° | Transformation | MSC | Geste | Qui, où | Statut | Lien |
|---|---|---|---|---|---|---|
| 1 | Complexité descriptive | 03C13 | instance → structure finie ordonnée ; témoin → relations quantifiées au second ordre existentiel ; temps polynomial → définissabilité en logique du premier ordre avec point fixe | Fagin 1974, Immerman 1986, Vardi 1982 [mémoire] ; énoncé lu dans [Wikipédia, « Logical characterizations »](https://en.wikipedia.org/wiki/P_versus_NP_problem) [lu] | programme actif ; bute sur l'ordre | équivalence prouvée : P = NP si et seulement si les deux logiques ont le même pouvoir sur les structures ordonnées |
| 2 | Une logique pour P sans ordre | 03C13 | même dictionnaire sur des structures sans ordre | Gurevich 1988 [moteur] ; logique sans choix, Blass, Gurevich et Shelah 1999 [mémoire] ; Lichter 2023 sépare la logique de rang de P [moteur, titre de mémoire] | programme actif | implication : s'il n'existe aucune logique pour P, alors P ≠ NP (par Fagin) |
| 3 | Paires indiscernables, jeux d'Ehrenfeucht–Fraïssé, Weisfeiler–Leman | 03C13, 05C60 | deux structures de réponses opposées que la logique faible confond | carnet : [forme logique sur les cercles](../../../fiches/2026-11-29-la-forme-logique-sur-les-cercles.md), CYC-0080 [carnet] | programme du carnet ; voie fermée au deuxième niveau sur les cercles | méthode d'absence pour le n° 1 ; analogie pour P contre NP |
| 4 | Longueur des preuves propositionnelles | 03F20 | instance → tautologie ; témoin → preuve ; calcul polynomial → vérificateur de preuves | Cook et Reckhow 1979 [moteur, par Wikipédia « Proof complexity »] ; [fiche 09](../../../fiches/09-complexite-preuves.md) | programme actif | équivalence prouvée : NP = coNP si et seulement s'il existe un système de preuve polynomialement borné |
| 5 | Arithmétique bornée | 03F30 | la borne de circuits devient un énoncé d'une théorie faible ; on étudie sa prouvabilité | Razborov 1995 [résumé] ; Pich et Santhanam 2019 [carnet] | barrière connue (conditionnelle) | implication : si des générateurs forts existent, l'existence de petits circuits pour SAT n'est pas réfutable dans un fragment de S₂² |
| 6 | Indépendance vis-à-vis de la théorie des ensembles | 03E35, 03F40 | P contre NP comme énoncé de ZF(C), éventuellement indécidable | Hartmanis et Hopcroft 1976 (versions relativisées indécidables) [résumé] ; Ben-David et Halevi 1991 [mémoire] ; Aaronson 2003 [résumé] ; amateurs : Argall 2003, da Costa et Doria 2003 (page de Woeginger, nos 8 et 9) | discuté ; seules des versions relativisées sont démontrées indépendantes | métathéorème pour les versions relativisées ; analogie pour l'énoncé lui-même |
| 7 | Structures pseudofinies et forcing avec variables aléatoires | 03C, 03H | toutes les tailles dans une seule structure non standard ; témoin → expansion pseudofinie | Krajíček 2011 [carnet] ; Krajíček 2019, lemmes 20.1.6 et 20.2.3 [carnet] ; Krajíček 2016 [résumé] ; carnet T1 | programme actif (Krajíček) ; aucune borne contre Frege n'en est sortie selon le carnet | équivalence prouvée : NP ≠ coNP si et seulement si certaines expansions existent ; implication conditionnelle (avec une permutation à sens unique) chez Krajíček 2016 |
| 8 | Limites par ultrafiltres | 03H, 54B | la suite des instances de taille n a une limite ultrafiltre ; P resterait décidable à la limite, un problème à limite indécidable serait hors de P | Freedman 1998a [résumé] ; Freedman 1998c, ICM [moteur] | programme proposé ; aucune suite repérée dans les sources consultées | analogie (paradigme), pas de théorème de transfert repéré |
| 9 | Analyse non standard | 03H05 | machines de Turing internes, temps *-polynomial | Loo 2004 [moteur] | annonce isolée | énoncé conditionnel dans un modèle non standard ; analogie |
| 10 | Machines de Turing de temps infini | 03D60 | entrée → suite infinie ; témoin → suite infinie ; temps → ordinal | Schindler 2003 ; Deolalikar, Hamkins et Schindler 2005 [carnet, variantes] | résultats acquis | analogie seulement : séparation dans un autre modèle, sans transfert |
| 11 | Calcul sur une structure quelconque | 03C10, 12H05 | entrée → éléments d'une structure ; opérations → fonctions de la structure ; témoin → éléments | Poizat 1995 [mémoire] ; Goode 1994 [moteur] ; Portier 1999 (P = NP sur un corps différentiellement clos ⇒ sur tout corps algébriquement clos) [moteur] ; Prunescu 2002 (P ≠ NP pour les groupes abéliens infinis) [carnet] ; Kirn et coauteurs 2025 [carnet] ; arXiv:2611.15773 (2026, structures où P = NP) [moteur] | programme actif | transferts entre structures prouvés ; analogie pour le cas booléen |
| 12 | Interprétation constructive | 03F | P contre NP lu comme question de vérifiabilité dans des théories « constructibles » | Hole 2024 (v13 de 2026) [résumé] | annonce non évaluée | analogie (l'auteur dit trancher sous une interprétation) |
| 13 | Barrières reformulées en axiomes | 03F, 68Q15 | une preuve relativisante est une preuve qui n'utilise que certains axiomes de P ; algébrisante, ces axiomes plus la vérifiabilité arithmétique | Arora, Impagliazzo et Vazirani 1992 ; Impagliazzo, Kabanets et Kolokolova 2009 ; Aydinlioğlu et Bach 2018 [carnet, barrières retournées] | barrière connue | équivalence prouvée (pour la relativisation) entre barrière et axiomatique |

### Algèbre, géométrie algébrique, réels (08, 11 à 20, 22, 26)

| N° | Transformation | MSC | Geste | Qui, où | Statut | Lien |
|---|---|---|---|---|---|---|
| 14 | VP contre VNP | 68Q17, 15A15, 12 | instance → polynôme ; témoin → terme d'une somme exponentielle ; calcul → circuit arithmétique | Valiant 1979 [mémoire] ; [fiche 12](../../../fiches/12-vp-vnp.md) ; deux annonces de novembre 2026 [carnet] | programme actif ; séparation annoncée, non vérifiée par un mathématicien | analogie ; passage au booléen ouvert (blocage de la partie multilinéaire) |
| 15 | Géométrie de la complexité (GCT) | 14L24, 20G05, 22E46 | polynôme → point d'un espace de formes ; classe → adhérence d'orbite ; obstruction → représentation du groupe des symétries | Mulmuley et Sohoni 2001 [moteur] ; Mulmuley 2007, 2009 [résumé], 2012 (« vers P contre NP » non uniforme) [moteur] ; Bürgisser, Ikenmeyer et Panova 2019 [carnet] ; Grochow et Rusek 2012 [résumé] | programme actif ; obstructions d'occurrence démontrées impossibles | implication visée : obstructions ⇒ séparation ; Mulmuley 2009 met l'hypothèse de Riemann dans son titre, le résumé n'explique pas le lien |
| 16 | Machines sur ℂ et Nullstellensatz | 14Q20, 13P15 | instance → système de polynômes complexes ; témoin → zéro commun ; calcul → opérations exactes sur ℂ | Blum, Shub et Smale 1989 [carnet] ; Smale 1998, problème 3 [moteur] | programme actif | analogie : Smale juge que les deux questions doivent être attaquées séparément [moteur] |
| 17 | τ-conjecture | 11C08, 12D10, 26C10 | nombre de racines entières (ou réelles) d'un polynôme à une variable ↔ longueur de son programme | Shub et Smale 1995 [résumé] ; Bürgisser 2009 [mémoire, résultat cité par Koiran] ; Koiran 2011 (τ réelle) [résumé] ; arXiv:2606.25121 (2026) [titre seulement] | programme actif | implication : τ ⇒ P ≠ NP sur ℂ, et τ ⇒ borne pour le permanent |
| 18 | Machines réelles additives ordonnées | 14P10, 68Q15 | instance → réels ; calcul → addition, soustraction, comparaison | Fournier et Koiran 2000 [carnet] | résultat acquis | équivalence prouvée avec la question booléenne (sans paramètres) ; avec paramètres, avec P/poly = NP/poly |
| 19 | Faisceaux constructibles | 32S60, 14F, 28 | VNP → intégration d'Euler de fonctions constructibles ; P → faisceaux « simples » ; hiérarchie de faisceaux | Basu 2015 [résumé] | programme proposé | analogie (analogues faisceautiques de P contre NP et de VP contre VNP) |
| 20 | Complexité catégorique | 18A, 18G | témoin → relation, NP → foncteur image ; coût → nombre de constructions (colimites) | Basu et Isik 2020 [résumé ; carnet, variantes] | programme proposé | analogie pour P contre NP ; équivalence prouvée avec la taille quasi polynomiale des circuits arithmétiques pour une famille de diagrammes |
| 21 | Homologie des problèmes | 18G, 55N | chaque problème reçoit un complexe de chaînes ; P aurait une homologie triviale | Tang 2025 [résumé] | annonce non évaluée | annonce de séparation |
| 22 | Polymorphismes des contraintes | 08A70 | gabarit → algèbre de ses symétries ; facile ⇔ opération presque unanime faible | Bulatov 2017, Zhuk 2017 [carnet] ; Feder et Vardi 1998 [moteur] | résultat acquis (dichotomie) | classe sans séparer : la dichotomie suppose P ≠ NP ; NP entier se plonge dans une classe logique avec ≠ qui n'a pas de dichotomie |
| 23 | CSP à gabarit infini | 08A70, 03C | tout problème de décision → CSP d'un gabarit infini, à équivalence polynomiale près | Bodirsky et Grohe 2008 [résumé] | programme actif (CSP infinis) | équivalence prouvée problème par problème ; `[Inférence]` P contre NP devient une question sur un CSP infini |
| 24 | Semi-groupe des fonctions polynomiales | 20M | fonctions partielles calculables en temps polynomial → semi-groupe fP ; fonctions à sens unique → éléments non réguliers | Birget 2015 [résumé] | résultat acquis | équivalence prouvée : P ≠ NP si et seulement si fP n'est pas régulier |
| 25 | Groupes et fonctions de Dehn | 20F10, 20F65 | problème de NP → problème du mot d'un groupe ; temps → fonction isopérimétrique | Birget, Ol'shanskii, Rips et Sapir 2002 ; Sapir, Birget et Rips 2002 [résumé] ; Birget 2004 (coNP, groupes de Thompson) [titre] | résultat acquis | caractérisation de NP prouvée ; `[Inférence]` un groupe de présentation finie à problème du mot NP-complet donne une traduction par NP-complétude |
| 26 | Équations diophantiennes quadratiques | 11D09 | instance → (a, b) ; témoin → solution entière de x² + ay − b = 0 | Manders et Adleman 1978 [moteur] | résultat acquis | traduction par NP-complétude |
| 27 | Algorithmes holographiques | 15A15, 05C70 | changement de base vers les couplages parfaits (pfaffiens) | Valiant 2006 [moteur] ; carnet, piste 4 | dichotomies acquises sur le booléen général | analogie ; Valiant écrit qu'une preuve de P ≠ NP devra expliquer ces algorithmes [moteur, citation tronquée] |
| 28 | Polynôme de degré 4, nombres de Grassmann | 26C, 49M, 15A75 | 3-SAT → zéro d'un polynôme positif de degré 4 ; cycle hamiltonien → puissance non nulle d'une matrice grassmannienne | Duda 2017 (v14, 2022) [résumé] | annonce isolée | équivalences par réduction annoncées |

### Géométrie, optimisation, combinatoire, information (05, 06, 43, 49, 51 à 53, 90, 94)

| N° | Transformation | MSC | Geste | Qui, où | Statut | Lien |
|---|---|---|---|---|---|---|
| 29 | Programmes linéaires de taille polynomiale | 90C05, 52B12 | instance → polytope ; calcul → programme linéaire | amateurs : Swart 1987, Diaby 2004 et suivants (Woeginger nos 1, 17, 29, 66, 98) ; Yannakakis 1991 [carnet] ; Fiorini et coauteurs 2015, Rothvoss 2017 [carnet] | réfuté (extensions linéaires de taille exponentielle) | barrière connue contre cette famille de tentatives |
| 30 | Sommes de carrés et hiérarchies | 90C22, 14P10 | instance → système polynomial ; calcul → relaxation semi-définie de degré borné | Barak et Steurer 2014 [résumé] ; amateur : Katkov 2010 (Woeginger n° 64) | programme actif (algorithmes, sous la conjecture des jeux uniques) | analogie ; pas de séparation visée |
| 31 | Géométrie métrique pour VP ≠ VNP | 51F, 53C23 | rang sur coupures → longueurs dans des espaces CAT(0) | annonces de novembre 2026 [carnet, carte du 1er décembre] | annoncé, non vérifié | analogie algébrique ; pas de passage au booléen |
| 32 | Courbure et incompatibilité géométrique | 53 | modèle réel de BSS et croissance des boules euclidiennes contre hyperboliques | preprints.org 202509.0022 (2025) [moteur] | annonce non évaluée ; l'auteur dit ne pas prouver P ≠ NP | programme proposé |
| 33 | Communication et composition | 94A05, 68Q11 | profondeur de circuit → complexité de communication d'une relation | Karchmer, Raz et Wigderson 1995 [mémoire] ; carnet, piste 2 | programme actif | implication : la conjecture KRW entraînerait P ⊄ NC¹ |
| 34 | Analyse de Fourier booléenne | 06E30, 43A | fonction booléenne → son spectre sur le groupe (ℤ/2)ⁿ | O'Donnell 2014 [carnet] | outil de bornes et d'approximation | en passant : aucune reformulation de P contre NP repérée (une requête) |
| 35 | Rang de coefficients dits SPDP | 68Q | calcul polynomial → largeur bornée d'un « intrication contextuelle » | Edwards 2025 (v5, janvier 2026) [résumé] | annonce non évaluée | annonce de séparation |

### Topologie (54, 55, 57)

| N° | Transformation | MSC | Geste | Qui, où | Statut | Lien |
|---|---|---|---|---|---|---|
| 36 | Topologie des algorithmes | 55R80, 20F36 | complexité topologique d'un algorithme → nombre de branchements, minoré par un genre de Schwarz | Smale 1987 [moteur] ; Vassiliev 1992 [mémoire] | résultats acquis pour la recherche de racines | analogie : aucun lien avec P contre NP repéré |
| 37 | Nombres de Betti et arbres de décision | 14P10, 52C35, 55 | profondeur → logarithme du nombre de composantes ou de Betti de l'ensemble décidé | Ben-Or 1983 [carnet] ; Björner, Lovász et Yao 1992 ; Björner et Lovász 1994 ; Yao 1997 [moteur] | résultats acquis dans un modèle restreint | analogie ; Arora et Barak notent l'absence d'implication pour P contre NP [carnet] |
| 38 | Théories quantiques des champs topologiques | 57K16, 81T45 | évaluation du polynôme de Jones (#P-difficile) → amplitude d'une théorie de Chern–Simons | Freedman 1998b [moteur] | programme proposé (calcul quantique topologique) | analogie (modèle physique de calcul) |
| 39 | Genre des nœuds | 57K10 | instance → nœud polygonal dans une variété de dimension 3 ; témoin → surface normale de petit genre | Agol, Hass et Thurston 2006 [résumé] | résultat acquis | traduction par NP-complétude |
| 40 | Borsuk–Ulam en complexité des preuves | 55M20, 03F20 | absence de coloration → obstruction topologique ; degré de réfutation à minorer | Lovász 1978 [mémoire] ; carnet T3, [Kneser](../../../fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md) | programme du carnet (cycle 87) | implication locale (bornes de degré) |
| 41 | Approches topologiques d'amateurs | 54, 55 | réductions Horn-CNF « topologiques » ; topologie de l'espace de Hamming | Kobayashi 2012, Fukuyama 2012 (Woeginger nos 86, 91) | annonces non évaluées | annonce de séparation |

### Physique, probabilités, dynamique, analyse (28, 34, 35, 37, 60, 76, 78, 80 à 83)

| N° | Transformation | MSC | Geste | Qui, où | Statut | Lien |
|---|---|---|---|---|---|---|
| 42 | Transitions de phase de K-SAT | 82B26, 60C05 | instance aléatoire → système de spins ; difficulté typique → ordre de la transition | Monasson et coauteurs 1999 [résumé] ; Mézard et Montanari 2009 [carnet] | programme actif (cas typique) | analogie |
| 43 | État fondamental d'un verre de spins | 82D30, 82B20 | instance → couplages d'Ising ; témoin → configuration d'énergie basse | Barahona 1982 [résumé] ; Lucas 2014 (les 21 problèmes de Karp en hamiltoniens d'Ising) [résumé] | résultat acquis | traduction par NP-complétude |
| 44 | Propriété du trou de recouvrement | 60C05, 82B44 | paysage des solutions proches de l'optimum ; distances entre bonnes solutions avec un trou | Gamarnik 2021 [résumé] | barrière connue pour les algorithmes stables | implication restreinte : exclut des classes d'algorithmes sur instances aléatoires, sans borne générale |
| 45 | Deolalikar 2010 | 82B, 03C13 | physique statistique de k-SAT et logique à point fixe | Deolalikar 2010 [moteur : réception par Lipton, Aaronson, Schneier] | réfuté (consensus en septembre 2010 selon le moteur) | annonce de séparation |
| 46 | La difficulté comme principe physique | 81P68, 83C, 92C40 | bulles de savon, repliement de protéines, courbes temporelles fermées, calcul anthropique | Aaronson 2005 [résumé] ; amateurs : Viana 2006, Youvan 2012, Song 2014 (Woeginger nos 36, 84, 104) ; hypercalcul relativiste, Andréka, Németi et Székely 2011 (sans P contre NP dans le résumé) | discuté | analogie (hypothèse de NP-difficulté prise comme contrainte physique) |
| 47 | SAT comme système dynamique continu | 34C, 37D45 | instance → champ de vecteurs ; solutions → attracteurs ; difficulté → chaos transitoire, bassins fractals | Ercsey-Ravasz et Toroczkai 2011 [résumé] ; Sahai 2020 (revue) [résumé] | programme actif (calcul analogique) | analogie |
| 48 | Dynamique ergodique et jeux uniques | 37A | instance insatisfiable → dynamique ergodique ; difficulté → poids de la mesure invariante | Sahai et Gnanasekaran 2024 [résumé] | conditionnel aux conjectures des auteurs | analogie |
| 49 | Problèmes téliques | 37B40, 37B10 | système dynamique → problèmes d'atteinte en temps fini, après un découpage grossier de l'espace des états | Everett 2026, § 1.1 et § 4.3 [lu en partie] | programme proposé | implication conditionnelle : si l'entropie topologique positive est préservée par l'équivalence de Turing (problème 1.4), il existe un problème télique difficile, donc P ≠ NP (proposition 4.8, lemme 4.7) |
| 50 | EDO polynomiales | 34A34, 68Q15 | calcul polynomial → solution d'une EDO polynomiale de longueur de courbe polynomiale | Bournez, Graça et Pouly 2017 [résumé] | résultat acquis | équivalence prouvée pour P seulement ; aucune caractérisation de NP repérée |
| 51 | Fluides Turing-complets | 35Q31, 76B | flot d'Euler stationnaire qui simule une machine de Turing | Cardona et coauteurs 2021 [moteur] ; famille 376 du carnet | acquis (pour la calculabilité) | en passant : vise l'explosion de Navier–Stokes, pas P contre NP |
| 52 | Mesure à ressources bornées | 28, 68Q15 | « NP n'est pas de p-mesure nulle » comme analogue de Lebesgue | Lutz 1998 (version arXiv 2011) [moteur] | programme des années 1990 ; statut actuel non relevé | implication : l'hypothèse de mesure entraîne P ≠ NP ; il existe un oracle où NP est de p-mesure nulle |
| 53 | Cinq mondes du cas moyen | 68Q87, 94A60 | P contre NP éclaté en cinq scénarios (Algorithmica, Heuristica, Pessiland, Minicrypt, Cryptomania) | Impagliazzo 1995 [résumé] | cadre de référence | classification, pas de transfert |
| 54 | Méta-complexité | 68Q30 | instance → chaîne ; difficulté → complexité de Kolmogorov bornée en temps | Liu et Pass 2020 [carnet] ; Hirahara 2022 [moteur] ; Hu, Lu et Oliveira 2025 [résumé] ; magnification [carnet] | programme actif | équivalences prouvées : fonctions à sens unique ⇔ difficulté moyenne de Kt ; MINnKT ∈ BPP ⇔ NP ⊆ BPP |
| 55 | Thermodynamique du calcul | 80A, 82C, 94A17 | coût de Landauer ou entropie d'un profil de calcul → borne de temps | amateurs et prépublications : Annila 2009 (Woeginger n° 54), arXiv:1309.3975 (2013), Neukart 2024 [moteur] | annonces non évaluées | conjecture ou analogie |
| 56 | Optique | 78A | sous-ensembles candidats → délais de propagation de la lumière | Oltean (arXiv:0708.1962) [moteur] | dispositifs à coût exponentiel | en passant : aucune revendication sur P contre NP |

### Économie, jeux, biologie, contrôle (91, 92, 93)

| N° | Transformation | MSC | Geste | Qui, où | Statut | Lien |
|---|---|---|---|---|---|---|
| 57 | Marchés efficients | 91G80 | efficacité faible d'un marché ↔ résolution des problèmes de NP ; « programmer » le marché | Maymin 2011 [résumé] | publié ; réception non relevée | équivalence affirmée par l'auteur |
| 58 | Calcul comme jeu | 91A, 06B35 | algorithme contre nature dans un domaine de Scott ; P contre NP → équivalence d'équilibres de Nash sous contraintes d'information et de temps | Bilokon 2025 [résumé] | annonce non évaluée | analogie |

**En passant seulement, hors numérotation.** Biologie : Kaznatcheev 2019 fait de la complexité une contrainte de l'évolution, à propos de la recherche d'optimum local, pas de P contre NP [résumé]. Contrôle : Ahmadi et coauteurs 2026 montrent la stabilisation par retour de sortie NP-difficile, donc impossible en temps polynomial sauf si P = NP [résumé] (traduction par NP-difficulté). Panoramas : Aaronson 2017 [résumé], Wigderson 2017 et 2019 (sections lues : nombres, géométrie combinatoire, opérateurs, géométrie métrique, groupes, physique statistique, analyse et probabilités, réseaux, invariants ; seule la section des invariants touche VP contre VNP) [lu en partie], Fortnow 2009 [notice], Grochow et Rusek 2012 (théorie des représentations, géométrie algébrique, théorie des nombres pour BSS) [résumé]. Woeginger 2016 recense 116 annonces : la majorité sont des algorithmes combinatoires ou des formulations linéaires. Les gestes « hors branche » y sont rares : logique ou indépendance (nos 5, 8, 9, 15, 22, 30, 44, 48), algèbre linéaire et algèbres de Lie (n° 12), physique ou thermodynamique (nos 36, 54, 84, 104), topologie (nos 86, 91), analyse d'intervalles (n° 52), probabilités bayésiennes (n° 90). Interne à 68 et déjà au carnet : algorithme donne borne, magnification, difficulté contre hasard, PCP, comptage ([formes de P contre NP](../../../fiches/2026-11-29-formes-de-p-contre-np.md)).

**Décompte.** 58 transformations numérotées. Par forme de lien : équivalence prouvée avec une question de complexité 8 (nos 1, 4, 7, 13, 18, 23, 24, 54), plus 2 partielles (n° 20, et n° 50 pour P seulement) ; implication 9 (nos 2, 5, 15, 17, 33, 40, 44, 49, 52) ; traduction par NP-complétude 4 (nos 25, 26, 39, 43) ; analogie, annonce ou programme sans théorème de transfert, le reste. Par statut : réfuté 2 (nos 29, 45), barrière connue 4 (nos 5, 13, 29, 44), annonces non évaluées 9.

## Grille MSC 2020

Valeurs : **évoquée** (une reformulation ou un transfert global, avec source) ; **en passant** (la branche apparaît comme outil, modèle ou traduction, sans reformulation globale) ; **rien trouvé** (avec les requêtes). Les requêtes web sont citées entre guillemets ; « carnet » renvoie aux requêtes de la section « Ce que le carnet savait déjà ».

| Section | Intitulé | Valeur | Sources ou requêtes |
|---|---|---|---|
| 00 | General and overarching topics | en passant | panoramas : Aaronson 2017, Wigderson 2017 et 2019, Fortnow 2009, Woeginger 2016 |
| 01 | History and biography | en passant | Aaronson 2017 (lettre de Nash) ; Hartmanis et Hopcroft 1976 ; aucune reformulation attendue |
| 03 | Mathematical logic and foundations | évoquée | nos 1 à 13 |
| 05 | Combinatorics | évoquée | circuits et approximation (carnet), Kneser (n° 40), paires indiscernables (n° 3), extensions (n° 29) |
| 06 | Order, lattices, ordered algebraic structures | en passant | fonctions booléennes (n° 34), domaines de Scott (n° 58) ; requête « P versus NP harmonic analysis OR Fourier » |
| 08 | General algebraic systems | évoquée | nos 22, 23 |
| 11 | Number theory | évoquée | nos 17, 26 ; Mulmuley 2009 (hypothèse de Riemann dans le titre) ; Grochow et Rusek 2012 ; amateurs sur la factorisation (Woeginger nos 15, 92) ; carnet « P contre NP en théorie des nombres » |
| 12 | Field theory and polynomials | évoquée | nos 11 (corps différentiels), 14, 17 |
| 13 | Commutative algebra | évoquée | nos 16 (Nullstellensatz), 20 (modules sur anneaux de polynômes), 40 |
| 14 | Algebraic geometry | évoquée | nos 15, 16, 18, 37 |
| 15 | Linear and multilinear algebra; matrix theory | évoquée | nos 14, 27, 28 ; Nam, Wang et Kim 2004 (Woeginger n° 12) |
| 16 | Associative rings and algebras | en passant | algébrisation avec des algèbres non commutatives (barrières retournées, § 3, Aaronson et Wigderson § 10.2) [carnet] |
| 17 | Nonassociative rings and algebras | en passant | Nam, Wang et Kim 2004, algèbres de Lie (amateur, Woeginger n° 12) ; GCT par algèbres de Lie (titre arXiv:2201.00135 vu dans une liste) |
| 18 | Category theory; homological algebra | évoquée | nos 20, 21 ; requête « P vs NP category theory reformulation categorical complexity image functor » ; carnet « P contre NP et théorie des catégories » |
| 19 | K-theory | rien trouvé | requête « "P versus NP" topos theory OR "homotopy type theory" OR "K-theory" reformulation » : aucun résultat sur la K-théorie |
| 20 | Group theory and generalizations | évoquée | nos 24, 25 ; groupe de symétries en GCT (n° 15) ; Prunescu (n° 11) ; requêtes « Birget Ol'shanskii Rips Sapir… », « "P versus NP" group theory reformulation… » |
| 22 | Topological groups, Lie groups | évoquée | n° 15 (représentations de groupes réductifs) |
| 26 | Real functions | en passant | nos 17 (τ réelle), 28 ; Zeilberger 2009 (Woeginger n° 52, poisson d'avril selon l'auteur) |
| 28 | Measure and integration | évoquée | n° 52 ; intégration d'Euler (n° 19) |
| 30 | Functions of a complex variable | rien trouvé | requête « "P versus NP" "complex analysis" OR "potential theory" OR "analytic functions" reformulation approach » : seuls BSS sur ℂ (algébrique, n° 16) et des reformulations réelles |
| 31 | Potential theory | rien trouvé | même requête que 30 |
| 32 | Several complex variables and analytic spaces | rien trouvé | même requête que 30 ; les faisceaux de Basu (n° 19) sont semi-algébriques, classés en 14 |
| 33 | Special functions | rien trouvé | aucune requête dédiée (quota atteint) ; aucun résultat dans les requêtes voisines ni dans le carnet |
| 34 | Ordinary differential equations | évoquée | nos 47, 50 |
| 35 | Partial differential equations | en passant | n° 51 ; requête « "P vs NP" partial differential equations reformulation OR "Navier-Stokes"… » : rien sur P contre NP |
| 37 | Dynamical systems and ergodic theory | évoquée | nos 47, 48, 49 ; requête « P versus NP ergodic theory OR "symbolic dynamics"… » |
| 39 | Difference and functional equations | rien trouvé | aucune requête dédiée (quota atteint) |
| 40 | Sequences, series, summability | rien trouvé | aucune requête dédiée ; Duda 2017 évoque la convergence d'une série pour la somme de sous-ensembles (en résumé), sans reformulation globale |
| 41 | Approximations and expansions | en passant | méthode d'approximation de Razborov et approximation polynomiale (carnet) ; titre arXiv:1708.03486 « On the approximation method and the P versus NP problem » vu dans une liste, non ouvert |
| 42 | Harmonic analysis on Euclidean spaces | rien trouvé | requête « "P versus NP" "harmonic analysis" OR "Fourier analysis"… » : seulement l'analyse sur le cube (classée 43 et 06) |
| 43 | Abstract harmonic analysis | en passant | n° 34 |
| 44 | Integral transforms, operational calculus | rien trouvé | aucune requête dédiée ; Duda 2017 parle d'une intégrale de type Fourier pour la somme de sous-ensembles (résumé), sans reformulation de P contre NP |
| 45 | Integral equations | rien trouvé | aucune requête dédiée (quota atteint) |
| 46 | Functional analysis | rien trouvé | aucune requête dédiée ; Wigderson 2017 (lu) ne relie l'analyse qu'à des algorithmes |
| 47 | Operator theory | en passant | Wigderson 2017, § 4 (Kadison–Singer, lien algorithmique) [lu en partie] |
| 49 | Calculus of variations and optimal control; optimization | évoquée | nos 28, 29, 30 ; bulles de savon chez Aaronson 2005 |
| 51 | Geometry | en passant | n° 31 (géométrie métrique) ; Wigderson 2017, § 5 |
| 52 | Convex and discrete geometry | évoquée | nos 29, 37 |
| 53 | Differential geometry | en passant | nos 31, 32 ; requête « "information geometry" "P vs NP"… » : une seule prépublication, sans métrique de Fisher |
| 54 | General topology | en passant | n° 8 (limites, type d'homéomorphie de la limite) ; n° 41 |
| 55 | Algebraic topology | évoquée | nos 21, 36, 37, 40 ; requête « P versus NP reformulation topology "Smale" topological complexity… Vassiliev » |
| 57 | Manifolds and cell complexes | évoquée | nos 38, 39 |
| 58 | Global analysis, analysis on manifolds | rien trouvé | aucune requête dédiée ; rien dans les requêtes topologiques |
| 60 | Probability theory and stochastic processes | évoquée | nos 42, 44, 53 |
| 62 | Statistics | en passant | Feldmann 2012 (amateur bayésien, Woeginger n° 90) ; requête « "P versus NP" "control theory" OR "systems theory" OR "statistical-computational gap" » : rien sur les écarts statistico-calculatoires |
| 65 | Numerical analysis | en passant | 17ᵉ problème de Smale et nombres de conditionnement (Bürgisser et Cucker), dans le modèle BSS, sans P contre NP [moteur] |
| 68 | Computer science | évoquée | branche de départ ; nos 35, 52, 53, 54 et les formes du carnet |
| 70 | Mechanics of particles and systems | rien trouvé | aucune requête dédiée (quota atteint) |
| 74 | Mechanics of deformable solids | rien trouvé | aucune requête dédiée (quota atteint) |
| 76 | Fluid mechanics | en passant | n° 51 |
| 78 | Optics, electromagnetic theory | en passant | n° 56 ; requête « optical computing NP-complete problems Oltean OR Dolev "P vs NP"… » |
| 80 | Classical thermodynamics, heat transfer | évoquée | n° 55 (annonces seulement) ; requête « thermodynamics of computation "P vs NP" entropy… Landauer » |
| 81 | Quantum theory | évoquée | nos 38, 46 ; veille du carnet sur la rumeur P = BQP |
| 82 | Statistical mechanics, structure of matter | évoquée | nos 42 à 45 ; Lucas 2014 |
| 83 | Relativity and gravitational theory | en passant | n° 46 (courbes temporelles fermées chez Aaronson 2005) ; requête « Malament-Hogarth spacetime hypercomputation NP-complete… » : Andréka et coauteurs 2011 ne parlent pas de P contre NP dans leur résumé |
| 85 | Astronomy and astrophysics | rien trouvé | aucune requête dédiée ; rien dans les requêtes physiques |
| 86 | Geophysics | rien trouvé | aucune requête dédiée |
| 90 | Operations research, mathematical programming | évoquée | nos 29, 30 |
| 91 | Game theory, economics, social and behavioral sciences | évoquée | nos 57, 58 |
| 92 | Biology and other natural sciences | en passant | Kaznatcheev 2019 ; repliement de protéines chez Aaronson 2005 |
| 93 | Systems theory; control | en passant | Ahmadi et coauteurs 2026 (traduction par NP-difficulté) ; même requête que 62 |
| 94 | Information and communication theory, circuits | évoquée | nos 33, 53 ; circuits (carnet) |
| 97 | Mathematics education | rien trouvé | aucune requête dédiée ; sans objet probable |

Bilan de la grille : 26 sections « évoquée », 20 « en passant », 17 « rien trouvé » (63 au total).

## Zones vides

Je dis seulement où le relevé ne trouve rien, et avec quelles requêtes. Je ne propose aucune transformation.

**Vides constatés par une requête web dédiée ou groupée.**
- **19 · K-théorie** : « "P versus NP" topos theory OR "homotopy type theory" OR "K-theory" reformulation ». Le moteur ne rend qu'un article sur les catégories de Picard, sans complexité.
- **30, 31, 32 · Analyse complexe, théorie du potentiel, plusieurs variables complexes** : « "P versus NP" "complex analysis" OR "potential theory" OR "analytic functions" reformulation approach ». Retour : BSS sur ℂ (algébrique), Duda 2017 (réel), Edwards 2025, Bilokon 2025. Rien d'analytique au sens de ces sections.
- **42 · Analyse harmonique euclidienne** : « "P versus NP" "harmonic analysis" OR "Fourier analysis" approach lower bounds Boolean functions survey O'Donnell ». Retour : l'analyse sur le cube seulement.
- **Topos et théorie homotopique des types (dans 18 et 03)** : même requête que pour 19. Retour : une prépublication de 2025 sur des endofoncteurs dans un « topos des calculs faisables », non relue ; aucun texte sur la théorie homotopique des types et la complexité.
- **Géométrie de l'information (dans 53 et 62)** : « "information geometry" "P vs NP" OR "P versus NP" Fisher metric complexity reformulation ». Retour : aucune reformulation par la métrique de Fisher.
- **o-minimalité (dans 03C64)** : « "P vs NP" o-minimal structures complexity… model theory ». Retour : rien qui fasse des structures o-minimales le cadre d'un analogue de P contre NP ; seulement la question « la réponse est-elle la même dans tout corps réel clos ? » (philpapers, page refusée).
- **Ultraproduits et analyse non standard (dans 03C20 et 03H)** : « nonstandard analysis OR ultraproduct OR hyperfinite "P versus NP"… ». Retour : Loo 2004 seulement, en plus de Freedman 1998a et de Krajíček 2016.
- **Écarts statistico-calculatoires (62)** : même requête que pour 93 ; rien.

**Vides non interrogés, constatés seulement par l'absence dans les requêtes voisines et dans le carnet** (le quota de recherche est tombé avant) : 33 (fonctions spéciales), 39 (équations aux différences), 40 (suites et séries), 44 (transformations intégrales), 45 (équations intégrales), 46 (analyse fonctionnelle), 58 (analyse globale), 70 et 74 (mécanique), 85 (astronomie), 86 (géophysique), 97 (enseignement). Ces vides sont les moins sûrs du relevé.

**Vides à l'intérieur de sections occupées** `[Inférence]`, constatés sur ce qui a été lu : en théorie ergodique (37A), aucun texte n'envoie P contre NP vers un théorème de récurrence ou de correspondance de type Furstenberg ; les textes repérés (nos 47 à 49) passent par le chaos, l'ergodicité de dynamiques construites ou l'entropie topologique. En théorie des nombres (11), aucune reformulation globale par les formes automorphes, les fonctions L ou les relèvements thêta n'a été vue ; les liens repérés sont la τ-conjecture (comptage de racines) et des traductions par NP-complétude. En topologie (55, 57), les textes portent sur des modèles algébriques ou de décision, sur le calcul quantique topologique, ou sur des traductions ; aucun ne transporte P contre NP vers un flot géométrique. Les requêtes « P versus NP ergodic theory OR symbolic dynamics », « P versus NP reformulation topology Smale… », et les recherches par le sens du carnet sont les seules sources de ce constat.

## Limites

- **Quota de recherche web atteint** au bout d'environ 63 consultations ; reprise de 15 consultations après la remise à zéro. Les sections 33, 39, 40, 44, 45, 46, 58, 70, 74, 85, 86 et 97 n'ont reçu aucune requête dédiée.
- **Pages refusées** : article de Fortnow dans *Communications of the ACM* (403) ; notice philpapers « CHASAS-4 » sur la complexité sur les anneaux ordonnés (403).
- **Sources en PDF seulement, non ouvertes** : Aaronson, « P =? NP » (texte complet) ; Wigderson, *Mathematics and Computation* ; Immerman, « capture.pdf » ; Smale 1998, liste de problèmes ; Smale 1987 ; Basu et Isik (PDF de l'éditeur) ; Razborov 1995 ; Agol, Hass et Thurston ; Monasson et coauteurs ; Cook et Reckhow ; Aaronson 2003 ; Fortnow 2009 ; Impagliazzo 1995 ; Oltean ; Fournier et Koiran ; Prunescu ; les manuscrits de Woeginger (amateurs).
- **Lues par le moteur seulement** : beaucoup de lignes marquées [moteur] reposent sur un résumé fait par le moteur à partir de sources secondaires ; elles sont à confirmer sur la page source (Freedman 1998b, Shub et Smale 1995, Feder et Vardi 1998, Lutz 1998, Gurevich 1988, Valiant 2006, Deolalikar 2010, Manders et Adleman 1978).
- **Non consultés malgré la consigne** : Sipser 1992 (« The history and status of the P versus NP question »), la description officielle de Cook pour le Clay Institute, les panoramas de Razborov et d'Allender, le chapitre de Wigderson au-delà des 100 000 premiers caractères, la fin de l'article d'Everett (46 000 caractères non lus). Les liens de Wigderson avec la topologie et l'algèbre géométrique au-delà de GCT restent donc non vérifiés.
- **Auteurs non relevés** pour quatre prépublications (arXiv:2611.15773, arXiv:2606.25121, arXiv:1309.3975, preprints.org 202509.0022) : leur clé bibliographique reste vide.
- **Biais du relevé** : la recherche par mots-clés anglais trouve plus facilement les annonces d'amateurs que les reformulations savantes rédigées sous un autre nom. Le vide d'une section veut dire « rien dans ces requêtes », pas « rien dans la littérature ».
- **Note non lue** : `notes-direction.md` dans le dossier de l'inventaire, laissée de côté pour garder ce relevé indépendant.

## Pièces

- Registre bibliographique d'attente : `memoire/bibliographie-a-integrer/2026-12-09-inventaire-a.csv` (130 lignes, une par travail cité).
- Pages principales : [page de Woeginger](https://wscor.win.tue.nl/woeginger/P-versus-NP.htm) · [Wikipédia, P versus NP](https://en.wikipedia.org/wiki/P_versus_NP_problem) · [Aaronson, ECCC TR17-004](https://eccc.weizmann.ac.il/report/2017/004/) · [Wigderson, arXiv:1710.09780](https://arxiv.org/abs/1710.09780) · [Grochow et Rusek, arXiv:1203.2888](https://arxiv.org/abs/1203.2888) · [Everett, arXiv:2601.09109](https://arxiv.org/abs/2601.09109) · [Birget, arXiv:1306.1447](https://arxiv.org/abs/1306.1447) · [Basu, arXiv:1309.5905](https://arxiv.org/abs/1309.5905) · [Krajíček, arXiv:1505.00118](https://arxiv.org/abs/1505.00118) · [Hu, Lu et Oliveira, ECCC TR25-203](https://eccc.weizmann.ac.il/report/2025/203/) · [Freedman, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC18137) · [Gamarnik, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC8521669) · [Bodirsky et Grohe](https://link.springer.com/doi/10.1007/978-3-540-70583-3_16) · [Maymin, arXiv:1002.2284](https://arxiv.org/abs/1002.2284) · [msc2020.org](https://msc2020.org/).

## Provenance

Agent A, Claude Opus, contexte neuf, le 9 décembre 2026. Environ 95 appels d'outils : 12 lectures et recherches dans le carnet, 63 consultations web avant le quota, 15 après, 5 pour écrire et contrôler les deux fichiers.
