# Inventaire des transformations globales · B, la face cachée : les hypothèses que tout le monde fait sans le dire

Statut — Dossier d'exploration de l'agent B (Claude Opus, contexte neuf), 9 décembre 2026, inventaire des transformations globales de Mission Floki. Travail de réflexion à partir du carnet seul, sans recherche web ni téléchargement. Tout ce qui n'est pas lu dans une fiche du carnet est marqué `[Inférence]` ou `[de mémoire]`. L'antériorité reste à vérifier par un autre agent. Rien n'est inscrit au registre. Les notes de la direction rangées dans ce dossier n'ont pas été ouvertes.
Relevé — 2026-12-09
Mots-clés — hypothèses implicites, face cachée, transformation globale, dictionnaire, groupe des symétries calculables de SAT, scission d'un groupe, compactification de Stone des ensembles de P, séries formelles en caractéristique positive, Christol, Cobham, Furstenberg, Deligne, réécriture, Squier, 2-cellules entre exécutions, fonction de Dehn, corps pseudofinis, mesure galoisienne, relations logiques, Plotkin, monodromie, murs de codimension un, problème 17 de Smale, entropie des sous-décalages, E contre NE, oracles génériques, point spécial
Concepts — barriere, transfert, meta, modele, recherche

## Questions et réponses

**Quelles hypothèses, partagées par toutes les approches de P contre NP, personne ne nomme-t-il ?** J'en relève vingt et une. Trois me semblent les moins nommées. On ne regarde jamais SAT avec son groupe de symétries calculables. On ne compare jamais entre elles deux exécutions différentes d'un même calcul. On ne regarde jamais comment les témoins se transportent quand l'instance varie. Les autres hypothèses ont presque toutes déjà été niées par une approche connue, que je nomme.

**Ces négations donnent-elles des transformations avec un vrai dictionnaire ?** Huit transformations sont proposées. Quatre ont un dictionnaire complet, avec une équivalence exacte ou une implication démontrée ici en quelques lignes : le groupe de SAT (TA), les séries formelles (TB), les corps pseudofinis (TD) et les entropies (TK). TK n'atteint que E ≠ NE, un énoncé plus fort que P ≠ NP. Trois ont un dictionnaire partiel, où l'image du calcul polynomial manque : la réécriture (TC), la non-définissabilité (TE) et la monodromie (TH). Une est une métaphore, dite comme telle (TF).

**Qu'apprend-on en route, indépendamment des transformations ?** Deux constats `[Inférence]`, à faire relire. Les relations logiques extensionnelles à la Plotkin ne séparent rien au premier ordre : elles ne mordent que si on les indexe par la taille, et l'on retombe alors sur le manque d'uniformité du cadrage T1. Sur un corps pseudofini, P ≠ NP se démontre gratuitement par une mesure galoisienne, mais cette séparation vit hors du cube booléen. On retombe exactement sur le blocage « lire une séparation algébrique sur les bits ».

## En mots simples

Tous les bateaux qui cherchent le passage partent du même port avec la même carte. Les cartes diffèrent par les routes tracées, pas par les conventions : le nord en haut, la mer plate, une seule traversée à la fois. Ce dossier relève ces conventions, une par une. Pour chacune, il demande si quelqu'un a déjà navigué en la retournant. Quand personne ne l'a fait, il essaie de dessiner la carte retournée. Sur certaines, les côtes se lisent : on sait ce que devient chaque port. Sur d'autres, on ne voit qu'une forme de côte, sans les ports, et le dossier le dit.

## Ce que le carnet savait déjà

**Recherche par le sens** (`mots_sens.py --index ~/.cache/second-cerveau/pnp -k 10`), trois questions tapées le 9 décembre 2026 :

- « reformuler P contre NP comme un système dynamique ou une évolution dans le temps plutôt qu'un objet statique » : [formes de P contre NP](../../../fiches/2026-11-29-formes-de-p-contre-np.md) au rang 1, puis la fiche 01, le [cadrage T1](../../../fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md), Szemerédi par la récurrence multiple, la fiche 09, les concepts « transporter un résultat » et « choisir le modèle de calcul », la bibliothèque transversale, la fiche 08. Aucune fiche ne lit le calcul comme une évolution.
- « hypothèse implicite commune à toutes les approches de P contre NP, taille n fixée, pire cas d'une seule fonction » : veille Hirahara 2018, fiche 07 (magnification), cas 16, fiche 01, cadrage T1, blocage « point d'appui qui grandit », dépôt 45ck, veille Liu–Pass 2020. Aucune fiche ne recense des hypothèses implicites.
- « transformation globale de P contre NP vers la géométrie, la topologie, l'analyse ou la physique, dictionnaire instance témoin » : [panorama](../../../fiches/2026-11-28-panorama-p-contre-np.md) au rang 1 (transfert de Fournier et Koiran), [bibliothèque transversale](../../../fiches/2026-11-29-bibliotheque-transversale-des-methodes.md), dépôt Breuker, familles 360, 035 et 074, méthode GCT, fiche 02, « prouver une absence », fiche 07.

**Recherche par les mots** (`grep` dans `fiches/`, `laboratoire/02_LITERATURE/` et `memoire/bibliographie.csv`, hors évaluation et repasse) :

- Cobham, Squier, Knuth–Bendix, Poizat, Ko–Friedman : aucune mention.
- Christol : seulement Christol et Mebkhout 2001, sur les équations différentielles p-adiques, sans rapport avec les automates.
- Birget : deux titres dans le catalogue OpenAlex du panorama, non fichés. L'un s'intitule « Inverse monoids associated with the complexity class NP » (2019). Ce titre est le plus proche antécédent de TA.
- Seiller et Pellissier, « PRAMs over integers do not compute maxflow efficiently » (2018), et Bournez : titres seuls, dans le même catalogue.
- Schindler, Meer, Prunescu, Fournier et Koiran, Basu et Isik : présents et résumés dans [les variantes du panorama](../panorama-p-np/variantes.md). Cette fiche contient déjà le foncteur image de Basu et Isik et les séparations gratuites de Meer et Prunescu dans des groupes abéliens infinis.
- Bennett et Gill 1981 : une ligne de la bibliographie et une mention dans le panorama.
- Hochman et Plotkin : présents dans d'autres contextes (Kakeya, familles de veille, cycle 93), sans rapport avec les entropies ni la sémantique.
- « monodromie » : 24 fichiers, tous en théorie des nombres ou en géométrie, sans lien avec SAT.

**Lues en entier** : les sept fiches de blocage demandées, la lecture transversale du 9 décembre, le cadrage T1, les formes de P contre NP, les fiches 02, 03 et 04, les [barrières retournées](../barrieres-retournees.md), la bibliothèque transversale, le panorama et la fin de la fiche des variantes.

**Ce que le carnet savait.**

- Le carnet nommait déjà trois hypothèses de cette liste. La première est l'uniformité, avec « une seule structure pour toutes les tailles » (cadrage T1). La deuxième est la métrique de Hamming de type négatif : la fiche des horaires partiels écrit qu'un schéma à proximité non comptée « échapperait » au théorème. La troisième est la positivité des mesures : la fiche des couleurs propose des mesures signées.
- Le carnet avait aussi les séparations gratuites dans d'autres modèles : Meer, Prunescu et Schindler.
- Il n'avait ni recensement des hypothèses implicites, ni rien sur les symétries calculables de SAT, sur Squier, sur Christol au sens des automates, ni sur la monodromie des systèmes issus de SAT.

## Les hypothèses implicites

Le tableau dit où chaque hypothèse agit dans le carnet et qui l'a déjà niée. Les négations connues sont citées de mémoire, sauf mention contraire. « Non niée » veut dire : je ne connais aucune approche qui la nie. C'est une limite de ma mémoire, pas un fait vérifié.

| | Hypothèse implicite | Où elle agit dans le carnet | Déjà niée ? |
|---|---|---|---|
| H1 | Chaque taille n est traitée à part ; l'uniformité s'ajoute après coup | Cadrage T1, « Ce qui manquait » ; blocage des preuves, « Ce qui manquait » (uniformité en niveau) | Oui : structures pseudofinies et forcing (Ajtai 1988 ; Krajíček 2011, lus par le carnet) ; complexité descriptive (Fagin 1974) ; magnification |
| H2 | Une entrée est un mot du monoïde libre ; un langage n'est ni un nombre, ni une série, ni un objet d'analyse | Fiche 03, « Résultat » (une table par longueur) ; formes de P contre NP, tableau | En partie : réels calculables (Ko 1982, de mémoire) ; langages unaires (Book 1974) ; automates et algébricité (Christol 1980), seulement en espace constant. → TB, TK |
| H3 | La difficulté est une mesure qui doit croître, et il faut la minorer | Lecture transversale du 9 décembre, tableau des routes ; blocs, R(k, m) ; 3-SAT, exposant | Oui : diagonalisation et pari à deux issues (Kannan 1982 ; Williams 2014), déjà nommés par le carnet |
| H4 | Le calcul est un objet statique (circuit, table, expression) | Blocage algébrique, deuxième question (« porte par porte ») ; fiche 03 | Oui : géométrie de l'interaction (Girard 1989, de mémoire) ; graphages et entropie (Pellissier 2018, titre au catalogue) ; P comme EDO polynomiales de longueur polynomiale (Bournez 2017, de mémoire) |
| H5 | On mesure le pire cas d'une seule fonction | Fiche 03 ; blocage algébrique, « Ce qui manquait » (cible explicite) | Oui : cas moyen (Levin 1986) ; méta-complexité (veille Hirahara du carnet) |
| H6 | L'espace de base est le cube, avec la distance de Hamming, de type négatif | Horaires partiels, « Ce que U1 ne donne pas » ; blocage algébrique, idéal (xᵢ² − xᵢ) | Le modèle oui : BSS (Blum 1989) ; groupes abéliens (Prunescu, carnet). La géométrie de la distance a été nommée par le carnet, sans être niée. → TH en partie |
| H7 | SAT est un ensemble ; on ne le regarde jamais avec son groupe de symétries calculables | Formes de P contre NP, ligne « symétries des contraintes » (symétries du gabarit, pas du langage d'instances) ; blocs, algèbre universelle sur les relations d'interface | Non niée à ma connaissance. Voisins : les isomorphismes polynomiaux (Berman 1977), Birget (titres 2018 et 2019 du catalogue ; groupes de Thompson, de mémoire). → **TA** |
| H8 | Deux exécutions différentes d'un même calcul ne sont jamais comparées : il n'y a pas de 2-cellules entre exécutions | Rejeu, « Ce qui manquait » (une requête est **un** chemin de comptage) ; 3-SAT, loi des trois coûts ; preuves (une réfutation est une suite de lignes) | Non niée pour P contre NP à ma connaissance. La réécriture la nie pour le problème des mots (Squier 1987), sans lien avec le temps polynomial. → **TC** |
| H9 | Une séparation se démontre sur des machines, pas comme une non-définissabilité dans un modèle sémantique | Barrières retournées, R4 (lecture axiomatique) | En partie : complexité implicite (Bellantoni 1992 ; Girard 1998 ; Lafont 2004), qui sert aux bornes supérieures. → TE |
| H10 | La caractéristique et le modèle de l'arithmétique sont fixés | Cadrage T1, passage de 𝔽_p à ℚ ; blocage des couleurs (𝔽₃, ℤ[1/2]) ; blocage algébrique (F₂) | En partie : BSS sur ℂ avec le principe de Lefschetz (Blum 1998) ; arithmétique bornée. Les corps pseudofinis : non vus. → **TD** |
| H11 | Les mondes à oracle ne servent que de contre-exemples ponctuels ; le monde réel n'est pas un point d'un espace de mondes | Fiches 02 et 04 ; barrières retournées, « Mondes témoins » | Oui : l'oracle aléatoire sépare (Bennett 1981) ; oracles génériques (Blum 1987, de mémoire) ; l'hypothèse de l'oracle aléatoire est fausse (Chang 1994). → TF, métaphore |
| H12 | Il faut quantifier sur toutes les machines | Fiche 02, « Ce qui manquait » | Oui : la recherche universelle de Levin. P = NP équivaut à ce qu'un programme **explicite** soit polynomial sur SAT (Levin 1973, de mémoire) |
| H13 | Les entrées et le temps sont finis | Partout | Oui : machines à temps transfini, où P ≠ NP est démontré (Schindler 2003, résumé dans le carnet) |
| H14 | Le quantificateur « il existe un témoin » est une opération propre à la complexité ; on ne la compare pas aux projections des autres branches | Variantes du panorama, section 8 (foncteur image) | En partie : ensembles boréliens et analytiques (Sipser 1983, de mémoire) ; foncteur image (Basu 2020, carnet) ; Tarski–Seidenberg. La projection en caractéristique p (diagonales) n'est pas vue. → TB |
| H15 | Le théorème de fermeture contre lequel bute l'issue « c'est facile » est un théorème de complexité (hiérarchie, diagonalisation) | Lecture transversale, « Ce qui manquait » (« sept, tous du type plus de ressource ») | En partie : évitement d'image et constructions explicites (Korten 2021, de mémoire ; Chen 2024, carnet) |
| H16 | Les instances sont isolées ; on ne regarde pas comment les témoins se déplacent quand l'instance varie (pas de fibré des solutions) | Blocs (on recolle les blocs d'**une** instance) ; couleurs (morceaux d'un même graphe) | Non niée pour SAT à ma connaissance. Voisins : la géométrie d'un seul espace de solutions (Gamarnik 2021, de mémoire), la continuation homotopique sur ℂ (Beltrán 2009 ; Bürgisser 2011 ; Lairez 2017). → **TH** |
| H17 | À chaque pas, le non-déterminisme choisit parmi un nombre fini d'options | Partout | Oui : BSS, témoins réels (Blum 1989) |
| H18 | La correction est exigée sur toutes les instances | Partout | Oui : complexité générique (Kapovich 2003, de mémoire) ; instances dures échantillonnables (Gutfreund 2007, de mémoire) |
| H19 | Le coût est additif, et la composition des algorithmes n'a pas de structure algébrique exploitée : P est un monoïde, pas un groupe | 3-SAT, loi des trois coûts ; blocs, nombre de termes | En partie : NC¹ par les groupes non résolubles (Barrington 1989) ; permutations à sens unique (Grollmann 1988) ; distorsion (Birget, de mémoire). → TA |
| H20 | P contre NP est une question de temps | Partout | Oui : nombre d'états des automates bidirectionnels pour L contre NL (Sakoda 1978 ; Kapoutsis 2014, de mémoire) ; fonctions de Dehn pour NP (Birget 2002, de mémoire) |
| H21 | La taille utile d'une instance est sa longueur, et la numération est indifférente | Partout | Oui pour la taille (complexité paramétrée). Pour la numération, TB montre qu'elle compte côté automates (théorème de Cobham) mais pas côté P |

Trois hypothèses me semblent les moins nommées : H7, H8 et H16. Pour H2, H6, H9, H10, H11 et H14, la négation est partielle ou ne touche qu'un voisin ; les transformations TB, TE, TD, TF et TK poussent la négation plus loin.

## Les transformations

Ordre de présentation : l'ordre des hypothèses. Aucun classement par chance de succès, par facilité de vérification ni par proximité supposée avec une solution. Chaque fiche donne le dictionnaire, la branche d'arrivée, l'étape manquante, le rapport aux trois barrières, et ce qui la rend étrange.

### TA · Le groupe des symétries polynomiales de SAT ne se scinde pas (nie H7 et H19)

**Objets.** Pour L ⊆ Σ*, on note G(L) le groupe des bijections g de Σ* telles que g et g⁻¹ se calculent en temps polynomial et que g(L) = L. On définit deux sous-groupes :

- N₊(L) : les éléments de G(L) égaux à l'identité hors de L ;
- N₋(L) : les éléments de G(L) égaux à l'identité sur L.

Ils sont distingués, et leur intersection est triviale, donc N₊N₋ ≅ N₊ × N₋.

**Proposition** `[Inférence, démontrée ici, à faire relire]`. P = NP si et seulement si G(SAT) = N₊(SAT) × N₋(SAT).

- *Sens direct.* Si SAT ∈ P et g ∈ G(SAT), on pose g₊ = g sur SAT et l'identité ailleurs. On définit g₋ de même. Les deux se calculent en temps polynomial, ainsi que leurs inverses, et g = g₊g₋.
- *Réciproque.* On fabrique une involution τ ∈ G(SAT) sans point fixe sur SAT. Soit k le nombre de clauses « marqueurs » (zᵢ ∨ ¬zᵢ), sur des variables neuves, à la fin de la formule. Si k est pair, τ ajoute un marqueur. Sinon, τ en retire un. τ est l'identité sur les mots qui ne sont pas des formules. Si τ = ab avec a ∈ N₊ et b ∈ N₋, alors a(φ) = τ(φ) ≠ φ pour φ ∈ SAT, et a(φ) = φ hors de SAT. Donc SAT = {φ : a(φ) ≠ φ}, un ensemble de P.

La même preuve vaut pour tout langage qui admet un tel τ, en particulier pour tout langage rembourrable.

**Dictionnaire.**

| Côté complexité | Côté groupes |
|---|---|
| une instance | un point de Σ*, sur lequel G(SAT) agit |
| un témoin | aucune image directe. Ce qui le remplace : un élément de N₊ dont le support contient φ. Le support de tout élément de N₊ est un ensemble de P inclus dans SAT |
| un calcul polynomial | un élément de G (une bijection polynomiale d'inverse polynomial) |
| P ≠ NP | le quotient Q(SAT) = G/(N₊N₋) n'est pas trivial. De façon équivalente, aucun élément de N₊ n'a pour support SAT tout entier |

**Variante topologique** `[Inférence]`. Les ensembles de P forment une algèbre de Boole B_P ; soit X_P son espace de Stone. Σ* s'y plonge en points isolés, et G(Σ*) agit par homéomorphismes. Pour tout L ⊆ Σ*, on a L ∈ P si et seulement si l'adhérence de L et celle de son complément sont disjointes dans X_P. Esquisse de preuve :

- Si L ∉ P, aucune réunion finie d'ensembles de P inclus dans L ou dans son complément ne recouvre Σ*. Sinon, L serait la réunion de ceux qui sont inclus dans L.
- Les complémentaires de ces ensembles « tranchés » engendrent donc un filtre.
- Un ultrafiltre qui le contient est dans les deux adhérences.

P ≠ NP dit alors que SAT a un **bord** non vide dans ce compact. Une question voisine me semble non triviale : B_P modulo les ensembles finis est-elle sans atome ? Couper une partie infinie de P en deux parties infinies de P demande parfois de trouver le premier mot de longueur donnée, ce qui ressemble à une recherche dans NP `[Inférence non vérifiée]`.

**Branche d'arrivée et théorèmes forts.** Ce sont les groupes de transformations et la dynamique topologique.

- Théorème de reconstruction de Rubin (Rubin 1989) : un groupe qui agit de façon « localement dense » détermine l'espace.
- Groupes pleins topologiques de Cantor et leur classification par des groupes de dimension (Giordano 1999), simplicité des sous-groupes dérivés (Matui 2006), moyennabilité (Juschenko 2013).
- Quasi-morphismes et cohomologie bornée, pour montrer qu'un élément n'appartient pas à un sous-groupe.
- Le groupe contient des remplacements de préfixes, donc des éléments de type Thompson.

**Étape manquante.** Elle se fait en marches, comme chez Alpöge et Claude, où la multiplicité est fabriquée ailleurs, pas à pas.

1. Pour un langage L rembourrable et complet pour EXP, Q(L) ≠ 1 est **déjà un théorème**, par la hiérarchie en temps. Il faut le redémontrer par un invariant de groupe : un homomorphisme ou un quasi-morphisme qui s'annule sur N₊N₋ et pas sur τ.
2. Il faut ensuite montrer que cet invariant est contrôlé par une propriété que SAT possède.

C'est le même mouvement que chez Alpöge et Claude : l'obstruction existe là où elle est connue, et on la transporte.

**Barrières.**

- *Relativisation : soumise.* L'équivalence se relativise mot pour mot avec G^A. Un argument qui ne lirait que le groupe abstrait, uniformément en A, contredirait l'oracle de Baker, Gill et Solovay. Il faut une propriété de G = G^∅ qui échoue pour certains G^A. Une candidate `[Inférence]` : G^∅ serait engendré par des éléments « locaux », au sens de la localité de Cook–Levin. Ce serait la même source de non-relativisation que celle relevée par Williams (barrières retournées, section 5).
- *Preuves naturelles : sans objet au départ*, car aucune propriété de table de vérité n'est en jeu. Le statut d'un invariant concret reste inconnu.
- *Algébrisation : inconnue.*

**Ce qui la rend étrange.** Le témoin disparaît du dictionnaire. P ≠ NP devient « un groupe dénombrable ne se scinde pas en produit direct » : une obstruction de type extension, qui vit dans un quotient. De plus, l'invariant cherché ne doit **pas** être un invariant du groupe abstrait seul.

**Antériorité, à vérifier.** Berman 1977 (isomorphismes polynomiaux des ensembles complets) ; Grollmann 1988 (le monoïde des permutations polynomiales est un groupe si et seulement s'il n'existe pas de permutation à sens unique, forme de mémoire) ; Birget, groupes de Thompson et circuits, distorsion et fonctions à sens unique, monoïdes inverses associés à NP (Birget 2018, Birget 2019, titres au catalogue, contenu non lu). La scission N₊ × N₋ n'est vue nulle part à ma connaissance.

### TB · Un langage comme série formelle en caractéristique q (nie H2 et H14)

**Objets.** On identifie Σ* à ℕ par la numération bijective en base 2. À une partie L ⊆ ℕ et à un premier q, on associe f_L^{(q)}(z) = Σ_{n∈L} zⁿ ∈ 𝔽_q[[z]]. Pour une relation R(n, w) de P, on associe F_R(z, y) = Σ_{(n,w)∈R} zⁿ yʷ.

**Dictionnaire.**

| Côté complexité | Côté séries |
|---|---|
| une instance | un exposant n |
| un témoin | un exposant w de la seconde variable, avec w < 2^{poly(log n)} |
| un calcul polynomial | une série dont le coefficient d'indice n se calcule en temps poly(log n) ; on note 𝒮_P cette classe |
| la vérification | F_R appartient à 𝒮_P en deux variables |
| NP | le support de la projection de F_R le long de y, dans le semi-anneau booléen. La spécialisation y = 1 dans 𝔽_q en donne l'ombre ⊕_q P |
| P ≠ NP | 𝒮_P n'est pas stable par projection booléenne. C'est une reformulation exacte, puisque tout langage est un ensemble d'entiers |

**Théorèmes forts déjà là, au niveau de l'espace constant** `[de mémoire]`.

- Christol (Christol 1980) : f ∈ 𝔽_q[[z]] est algébrique sur 𝔽_q(z) si et seulement si ses coefficients sont q-automatiques, c'est-à-dire calculés par un automate fini qui lit les chiffres.
- Furstenberg 1967, puis Deligne 1984 et Denef 1987 : en caractéristique p, la diagonale d'une série algébrique en plusieurs variables est algébrique. `[Inférence]` C'est le reflet algébrique de la clôture des langages rationnels par projection : au niveau des automates, « NP = P » est vrai, et ce fait s'écrit comme un théorème sur les diagonales.
- Cobham 1969 : un ensemble automatique dans deux bases multiplicativement indépendantes est ultimement périodique, et sa série est alors rationnelle.

**Étape manquante.** Il faut une caractérisation algébrique du **temps** polynomial, alors que Christol caractérise l'espace constant. Trois marches possibles :

1. Les branchements ordonnés de largeur w(m) sur m chiffres, liés à des approximations algébriques de degré contrôlé par w. C'est un énoncé à formuler `[Inférence]`.
2. Une contrainte forte vient de Cobham. Un changement de base se calcule en temps polynomial, donc 𝒮_P ne dépend pas de la base, alors que l'algébricité en dépend. La caractérisation cherchée doit porter sur **toute la famille** (f^{(q)})_q à la fois : un objet « adélique ».
3. Il faut enfin des équations fonctionnelles de type Mahler, f(z^q) relié à f(z), d'ordre croissant, et une théorie de la transcendance qui les sépare.

**Barrières.**

- *Relativisation : inconnue.* Un oracle donne une série arbitraire, et un argument de transcendance qui lit la structure de Frobenius d'une série précise pourrait ne pas se relativiser `[Inférence]`.
- *Preuves naturelles : soumise si l'on s'y prend mal.* « Être loin d'une série algébrique de bas degré » se teste par algèbre linéaire sur une troncature (constructif) et vaut pour presque toute série (large). Une telle propriété serait naturelle. La sortie est de caractériser P par une propriété **rare**, comme le fait la diagonalisation.
- *Algébrisation : inconnue.*

**Ce qui la rend étrange.** P contre NP devient une question de transcendance sur les corps de fonctions de caractéristique 2, où la théorie de la transcendance est bien plus puissante que sur ℚ. Le non-déterminisme y apparaît comme un passage à la diagonale. Enfin, Cobham force à travailler dans toutes les caractéristiques à la fois.

### TC · La réécriture et les 2-cellules entre exécutions (nie H8)

**Objets.** Un calcul non déterministe a plusieurs exécutions. Un calcul déterministe en a une, canonique. En réécriture, deux dérivations d'un même mot sont reliées par des 2-cellules, les diagrammes de confluence. On ne compare jamais ces 2-cellules dans P contre NP.

**Dictionnaire partiel.**

| Côté complexité | Côté réécriture |
|---|---|
| une instance | un mot dans une présentation finie de groupe ou de monoïde |
| un témoin | une dérivation vers le mot vide, c'est-à-dire un diagramme de van Kampen. Birget, Ol'shanskii, Rips et Sapir (Birget 2002, de mémoire) : le problème des mots d'un groupe de type fini est dans NP si et seulement si le groupe se plonge dans un groupe de présentation finie à fonction de Dehn polynomiale. NP correspond donc au remplissage en dimension 1 |
| un calcul polynomial | **manquant**. Candidat : un système de réécriture convergent, donc déterministe, de complexité de dérivation polynomiale. Il est connu que les interprétations polynomiales capturent FP (Bonfante 2001, de mémoire), mais pas qu'un plongement à la Birget et coauteurs existe de ce côté |
| P ≠ NP | candidat : un groupe à fonction de Dehn polynomiale dont aucun surgroupe de présentation finie n'admet de présentation convergente à dérivations polynomiales |

**Théorèmes forts.**

- Squier 1987 : un monoïde qui admet une présentation finie convergente est de type FP₃ et de type de dérivation fini. Il existe des monoïdes à problème des mots décidable **sans** présentation finie convergente. C'est une borne inférieure homologique contre une forme d'algorithme.
- Ces invariants ne dépendent pas de la présentation choisie (Squier 1994).
- Fonctions de Dehn supérieures, qui remplissent des sphères de dimension 2 (Alonso 1999).
- Complétion de Knuth–Bendix (Knuth 1970), qui rend une présentation confluente.

**Étape manquante.** Elle comporte trois marches.

1. Un Squier **quantitatif** : une présentation convergente à dérivations polynomiales donne une fonction de remplissage de dimension 2 polynomiale `[conjecture de cette fiche]`.
2. L'invariance de cette quantité par passage à un surgroupe.
3. Un groupe à fonction de Dehn polynomiale dont la fonction de dimension 2 est superpolynomiale de façon robuste.

**Barrières.**

- *Relativisation : inconnue.* Les invariants de Squier portent sur des présentations finies. Un oracle donne une présentation infinie, pour laquelle ils dégénèrent : l'argument pourrait ne pas se relativiser `[Inférence]`.
- *Preuves naturelles : sans objet au départ*, puisqu'il s'agit d'un invariant de présentation.
- *Algébrisation : inconnue.*

**Ce qui la rend étrange.** La difficulté n'est plus dans la longueur des exécutions, mais dans les **relations entre relations**, le π₂ du complexe de présentation. Déterminiser, c'est rendre confluent, et la complétion de Knuth–Bendix devient l'image de « passer de NP à P ».

### TD · Les corps pseudofinis et la mesure galoisienne de l'existence (nie H10)

**Objets.** K est un ultraproduit des 𝔽_p le long d'un ultrafiltre non principal sur les premiers. C'est un corps de caractéristique 0, pseudofini au sens d'Ax (Ax 1968). On considère des machines BSS sur K, avec égalité et un nombre fini de constantes. On note P_K et NP_K les classes correspondantes, et BP la « partie booléenne » d'une classe.

**Dictionnaire.**

| Côté complexité | Côté corps pseudofinis |
|---|---|
| une instance | un uplet de Kⁿ ; une instance booléenne est un point de {0,1}ⁿ |
| un témoin | un point de K^m |
| un calcul polynomial | une machine BSS sur K. Pour n et un temps fixés, le théorème de Łoś la transporte en une machine sur 𝔽_p pour presque tout p, au sens de l'ultrafiltre |
| ce qu'on obtient | P ⊆ BP(P_K) et SAT ∈ BP(NP_K), en codant xᵢ² = xᵢ. Donc « SAT ∉ BP(P_K) » entraîne P ≠ NP. C'est une implication, pas une équivalence |

**Une séparation gratuite** `[Inférence, à vérifier ; probablement connue dans le cadre de Poizat 1995]`. On pose SQ_n = {x ∈ Kⁿ : tout xᵢ est un carré}. SQ_n ∈ NP_K, avec pour témoin les racines carrées. Une machine à égalités de temps T accepte sur une partie A qui, pour presque tout p, est une combinaison booléenne de zéros de polynomes de degré au plus 2^T. Une telle partie a :

- soit au moins pⁿ − O(2^T pⁿ⁻¹) points (elle contient l'ouvert générique),
- soit au plus O(2^T pⁿ⁻¹) points.

Or SQ_n(𝔽_p) a environ pⁿ/2ⁿ points. Donc SQ_n ∉ P_K, et P_K ≠ NP_K. La « mesure » de Chatzidakis, van den Dries et Macintyre (Chatzidakis 1992) donne aux ensembles de NP_K des valeurs galoisiennes. Pour « un polynome de degré d a une racine », c'est la proportion de permutations de S_d qui ont un point fixe. Aux ensembles de P_K, elle ne donne que 0 ou 1. Ce mécanisme est de la même famille que ceux de Meer et de Prunescu, déjà au carnet (variantes du panorama, section 4).

**Étape manquante.** Le cube booléen est de mesure nulle : l'argument ne dit rien de BP(P_K). On retombe **exactement** sur le blocage « lire une séparation algébrique sur les bits » du 6 décembre. L'étape à fabriquer, à la manière d'Alpöge : un plongement de SAT dans des familles de systèmes sur K dont les instances booléennes portent la mesure galoisienne. Il faut que la signature « proportion strictement entre 0 et 1 » se transporte jusqu'au cube, marche après marche. Outils : Lang–Weil (Lang 1954), Chebotarev, stratification galoisienne, et la mise de Nullstellensatz dans AM sous GRH par réduction modulo p (Koiran 1996).

**Barrières.**

- *Relativisation : la séparation-jouet est évitée par construction pour les oracles sur K.* Avec SQ comme oracle, elle tombe, car l'argument lit le degré des tests. Pour la partie booléenne : inconnue.
- *Preuves naturelles : sans objet* pour la mesure sur K ; inconnue pour le cube.
- *Algébrisation : inconnue.* L'argument lit la structure de Zariski des tests, ce qui est plus que des évaluations.

**Ce qui la rend étrange.** L'ultrafiltre choisit un Frobenius profini. Le sens même de « il existe » dépend donc de la théorie de Galois : savoir si un entier donné est un carré dans K dépend de la classe de ce Frobenius, par réciprocité quadratique. P ≠ NP y est gratuit, et toute la difficulté reflue vers le cube.

### TE · La non-définissabilité à la Plotkin, et pourquoi elle s'effondre au premier ordre (nie H9)

**Objets.** En logique linéaire douce, les termes de type « mots ⊸ booléens » définissent exactement les fonctions de P (Lafont 2004). Un opérateur de choix non déterministe ajouté au calcul capture NP (de mémoire, auteurs à vérifier). P ≠ NP devient : la fonction SAT, définissable avec le choix, n'est pas définissable sans. La méthode de référence pour une non-définissabilité est celle de Plotkin pour le « ou parallèle » (Plotkin 1977) : une relation logique préservée par tous les termes et violée par la cible.

**Dictionnaire.** Une instance est un terme clos de type mot. Un témoin est l'argument de l'opérateur de choix. Un calcul polynomial est un terme typable. P ≠ NP est la non-définissabilité de SAT.

**Constat** `[Inférence de cette fiche, à faire relire]`. Prenons une relation logique **extensionnelle et finitaire** : une relation R_W sur des k-uplets de mots et une relation R_B sur des k-uplets de booléens. Toute fonction de P doit la préserver. Mais tout sous-ensemble d'un k-uplet fini de mots est un ensemble de P. R_B contient donc tous les motifs de valeurs, et SAT la préserve aussi. Une telle relation ne sépare **aucune** classe qui contient les fonctions à support fini. Pour mordre, elle doit être indexée par la taille, au sens d'une relation de Kripke à croissance. La séparation redevient un énoncé d'**uniformité en n** : c'est le manque nommé par le cadrage T1, retrouvé par une autre porte.

**Branche d'arrivée.** Sémantique dénotationnelle et réalisabilité quantitative. Les modèles de Dal Lago et Hofmann prouvent la *correction* polynomiale, c'est-à-dire des bornes supérieures (Dal Lago 2011, de mémoire). Ma source pour la géométrie de l'interaction et les graphages se limite à des titres du catalogue (Pellissier 2018).

**Étape manquante.** Construire un modèle quantitatif, dont les relations sont indexées par la taille, où l'opérateur de choix n'est pas réalisable en temps polynomial. Concrètement, il faut une relation de Kripke non uniforme qui tienne compte des constructions polynomiales.

**Barrières.**

- *Relativisation : soumise* pour toute relation extensionnelle. Le lemme fondamental vaut pour toute constante qui satisfait la relation, donc pour tout oracle qui la satisfait. La relation doit donc lire les codes, et pas seulement les fonctions.
- *Preuves naturelles : inconnue.*
- *Algébrisation : inconnue.*

**Ce qui la rend étrange.** L'outil célèbre de non-définissabilité est l'ombre sémantique de la relativisation. Le constat d'effondrement au premier ordre ne figure, à ma connaissance, dans aucune source lue.

### TF · Le monde réel comme point spécial d'un espace de mondes (nie H11, plus loin que l'oracle aléatoire) — métaphore

**Objets.** Ω = 2^{Σ*}, avec la mesure produit et la topologie de Cantor. On pose S = {A : P^A ≠ NP^A}. S est invariant par équivalence de Turing polynomiale et de mesure 1 (Bennett 1981). Le monde réel est le point A = ∅, le plus « spécial » qui soit : il est dans P. P ≠ NP dit que ce point spécial est dans S.

**Analogie.** En théorie des nombres, on oppose les propriétés de « presque tout point » à celles des points spéciaux. La normalité de π en est un exemple, et André–Oort en est le cas réussi, avec la méthode de comptage o-minimale (Pila 2011).

**Pourquoi c'est une métaphore.** Je n'ai **pas** de dictionnaire pour le théorème fort. Il n'existe aucun analogue de Pila–Wilkie sur Ω, et le transfert « générique vers spécial » échoue en général : l'hypothèse de l'oracle aléatoire est fausse (Chang 1994).

**Barrières.** La relativisation y devient un énoncé géométrique : S n'est ni vide ni plein. Les deux autres barrières sont inconnues.

**Ce qui la rend étrange.** Elle dit que les techniques non relativisantes sont celles qui exploitent la spécialité du point ∅, ce que fait l'arithmétisation quand elle lit la description de la formule. Elle n'apporte rien de démontrable aujourd'hui.

### TH · Les témoins se transportent, et la difficulté vit dans les murs de codimension un (nie H16 et, en partie, H6)

**Objets.** Une 3-CNF φ devient un système polynomial. Chaque clause donne Π(1 − ℓ̃ᵢ), où ℓ̃ vaut x ou 1 − x, et l'on ajoute xᵢ² − xᵢ. On la place comme un point spécial π_φ d'un espace de paramètres Π de systèmes carrés de mêmes degrés.

- Sur ℂ, le discriminant Δ est une hypersurface complexe, donc de codimension réelle 2. Son complémentaire est connexe, et les racines forment un revêtement fini au-dessus de Π ∖ Δ.
- Le groupe de monodromie de ce revêtement égale le groupe de Galois du problème (Harris 1979, de mémoire). Il est souvent symétrique tout entier.

**Dictionnaire partiel.**

| Côté complexité | Côté géométrie algébrique |
|---|---|
| une instance | un point π_φ de Π |
| un témoin | une racine booléenne au-dessus de π_φ, c'est-à-dire un feuillet du revêtement |
| un calcul polynomial | **manquant**. Candidat : un relèvement de chemin de longueur polynomiale, au conditionnement polynomial, depuis un point de base dont une racine est connue |
| P ≠ NP | candidat : aucun relèvement de longueur polynomiale n'aboutit au feuillet booléen. Le feuillet est loin, au sens de la longueur des mots du groupe de monodromie engendré par de petits lacets |

**Théorèmes forts.**

- Le 17ᵉ problème de Smale est résolu : trouver *une* racine d'un système carré prend un temps polynomial en moyenne par continuation (Beltrán 2009 ; Bürgisser 2011 ; Lairez 2017, déterministe). Trouver une racine sur ℂ est un problème **total**, car Bézout garantit l'existence. C'est le cousin complexe de TFNP.
- Zariski–van Kampen pour le groupe fondamental du complémentaire.
- Sur ℝ, à l'inverse, suivre un chemin peut être exponentiel. Pour Lemke–Howson, c'est démontré (Savani 2004), et trouver la solution qu'il atteint est PSPACE-complet (Goldberg 2013).

**Lecture** `[Inférence]`. Sur ℂ, les murs ont la codimension réelle 2 : on les contourne, et la continuation donne *une* racine. Sur les booléens ou sur ℝ, les murs ont la codimension 1 : les solutions naissent et meurent. Sur ℂ, la difficulté reflue vers le **choix du feuillet**, que le groupe de monodromie, transitif, ne privilégie pas algébriquement.

**Étape manquante.**

1. Traduire un algorithme polynomial, qui n'est pas continu, en une stratégie de relèvement. C'est le trou du dictionnaire.
2. Minorer la longueur des mots du groupe de monodromie qui mènent au feuillet booléen. Les bornes connues sur le diamètre des groupes symétriques sont des majorations (Helfgott 2014, de mémoire) et ne servent pas ici.
3. Première marche, là où la réponse est connue : retrouver par la monodromie le caractère exponentiel de Lemke–Howson.

**Barrières.**

- *Relativisation : inconnue*, mais l'outil lit le système polynomial en boîte blanche.
- *Algébrisation : inconnue.* La monodromie dépend du lieu des zéros entier, pas seulement de quelques évaluations ; reste à savoir si un prolongement de bas degré la livre.
- *Preuves naturelles : sans objet au départ.*

**Ce qui la rend étrange.** La difficulté est localisée dans la **codimension des murs**. En complexifiant, chercher devient facile et choisir devient difficile. NP y devient la sélection d'un feuillet.

### TK · Quels nombres sont des entropies : vers E ≠ NE, un énoncé plus fort que P ≠ NP (nie H2, voisin de H1)

**Objets.** Un langage unaire T correspond au réel α_T = Σ_{n∈T} 2⁻ⁿ.

- Un réel est P-calculable si son n-ième chiffre se calcule en temps poly(n). Il est NP-calculable si ce chiffre est un prédicat de NP en 1ⁿ.
- Book 1974 : tout langage unaire de NP est dans P si et seulement si NE = E.
- Par rembourrage, P = NP entraîne NE = E. Donc **E ≠ NE entraîne P ≠ NP**.

**Dictionnaire.**

| Côté complexité | Côté dynamique symbolique |
|---|---|
| une instance | une échelle n |
| un témoin | un motif sur un bloc n × poly(n) d'un sous-décalage de type fini qui simule le calcul. Les contraintes locales d'un tel sous-décalage sont le tableau de Cook–Levin |
| un calcul polynomial | le calcul des n premiers chiffres de l'entropie en temps poly(n) |
| E ≠ NE | deux classes de sous-décalages, l'une « à recollement polynomial », l'autre définie par projection (sofique), ont des ensembles d'entropies différents |

**Théorèmes forts.** Hochman et Meyerovitch : les entropies des sous-décalages de type fini de ℤ² sont exactement les réels positifs récursivement énumérables par la droite (Hochman 2010, de mémoire). Des travaux relient la vitesse de recollement au coût du calcul de l'entropie (Pavlov 2015 ; Gangloff 2019, de mémoire). Au niveau de la calculabilité, la projection ne change pas la classe : les entropies sofiques et de type fini coïncident. Au niveau de la complexité, elles pourraient différer.

**Étape manquante.** Une caractérisation à l'échelle polynomiale : quelles entropies réalisent les sous-décalages à recollement polynomial, et quelles entropies réalisent leurs projections.

**Barrières.**

- *Relativisation : soumise* a priori, puisque E contre NE a des oracles dans les deux sens. La sortie candidate est la localité des règles, comme chez Williams.
- *Preuves naturelles : sans objet.*
- *Algébrisation : inconnue.*

**Ce qui la rend étrange.** Une question de calcul devient « quels nombres réels peuvent être des entropies ». La transformation ne vise pas P ≠ NP lui-même mais un énoncé plus fort, et c'est la seule ici qui le fasse.

## Ce que l'inventaire laisse au carnet

- **Huit transformations.** TA, TB, TD et TK ont un dictionnaire complet. TC, TE et TH ont un dictionnaire partiel, où l'image du calcul polynomial manque. TF est une métaphore.
- **Deux retombées sur des blocages déjà nommés.**
  - TD retombe sur la lecture sur les bits.
  - TE retombe sur l'uniformité du cadrage T1.
  - `[Inférence]` Ce sont deux portes indépendantes qui mènent aux mêmes manques. Cela renforce leur statut d'ingrédients communs.
- **Trois énoncés courts, démontrés ici et à faire relire par un intervenant distinct.**
  - La proposition de scission de TA.
  - La caractérisation de P par le bord dans l'espace de Stone.
  - L'effondrement au premier ordre des relations logiques finitaires (TE).
- **Deux premières marches où la réponse est déjà connue**, dans l'esprit d'Alpöge et Claude :
  - redémontrer par un invariant de groupe que Q(L) ≠ 1 pour un langage complet pour EXP (TA) ;
  - retrouver par la monodromie le caractère exponentiel de Lemke–Howson (TH).
- **Lectures appelées** pour l'agent d'antériorité : Birget 2018 et Birget 2019 (TA), Christol 1980 et Cobham 1969 (TB), Squier 1987 (TC), Poizat 1995 et Chatzidakis 1992 (TD), Lafont 2004 et Plotkin 1977 (TE), Beltrán 2009 et Harris 1979 (TH), Hochman 2010 (TK).

## Limites

- **Aucune recherche web.** Toutes les antériorités et les négations connues sont citées de mémoire, sauf celles qui viennent du carnet. « Non niée » veut seulement dire : je ne connais pas de négation. Les plus fragiles :
  - le statut de la scission de TA face aux travaux de Birget, dont je ne connais que les titres ;
  - la séparation gratuite de TD, probablement connue dans le cadre de Poizat ;
  - l'opérateur de choix qui capture NP en logique douce (TE) ;
  - la forme exacte des théorèmes de Christol, Furstenberg, Deligne, Squier, Harris, Hochman et Meyerovitch, et de Birget, Ol'shanskii, Rips et Sapir.
- **Démonstrations non relues.** Les preuves courtes de TA (scission et bord de Stone), de TD (séparation par la mesure) et de TE (effondrement au premier ordre) sont de l'agent seul.
- **Équivalences presque tautologiques.** L'équivalence de TA et celle de TB sont des reformulations exactes : leur intérêt tient tout entier aux outils de la branche d'arrivée. Aucune ne déplace la difficulté vers un énoncé déjà démontré.
- **Dictionnaires incomplets.** TC, TE et TH n'ont pas d'image du calcul polynomial ; TF n'a pas de dictionnaire du tout.
- **Biais.** Un seul modèle de langue, avec sa mémoire d'entraînement. La consigne l'invitait à quitter ce qu'il a appris, et rien ne garantit qu'il y soit parvenu. Les hypothèses H1, H3, H4 et H5 étaient données en exemple par la consigne ; je les ai vérifiées, et toutes sont déjà niées.
- **Coût.** Environ trente appels d'outils, sans sous-agent ni téléchargement. Tokens non mesurés.

## Sources

Citées de mémoire, sauf mention contraire ; le détail est dans [la bibliographie à intégrer](../../../memoire/bibliographie-a-integrer/2026-12-09-inventaire-b.csv). Lues dans le carnet : Baker 1975, Razborov 1997, Aaronson 2009 (fiches 02 à 04) ; Ajtai 1988, Krajíček 2011 (cadrage T1) ; Kannan 1982, Williams 2014, Chen 2024 (barrières retournées) ; Schindler 2003, Meer 1992, Prunescu 2002, Basu 2020, Fournier 1999 (variantes du panorama) ; Bennett 1981 (bibliographie) ; Birget 2018, Birget 2019, Pellissier 2018 (titres du catalogue OpenAlex).
