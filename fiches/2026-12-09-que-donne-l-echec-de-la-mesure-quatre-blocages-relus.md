# Que donne l’échec de la mesure ? Les blocages des quatre routes relus comme des paris à deux issues

Statut — Lecture transversale, sans cycle. Écrite le 9 décembre 2026 par le lead de la route « Recombiner les blocs » (Claude), à la demande de l’auteur du carnet, après une question de discussion du 8 décembre. Un seul lecteur, aucun contradicteur, rien au registre. Les rapprochements sont des `[Inférence]` du lead. La fiche corrige deux phrases dites en discussion (section « Corrections »). Suite du 11 décembre 2026 : la recherche des théorèmes de fermeture dans toutes les branches est faite ; elle corrige la ligne de la route des blocs et précise l'ingrédient (section « Suite »).  
Relevé — 2026-12-09  
Mots-clés — pari à deux issues, dichotomie, issue rigide, issue souple, théorème de fermeture, hiérarchie en temps, diagonalisation, Williams, VP ≠ VNP, MA_EXP, mesure d’une écriture, valeurs sur les bits, rang stabilisateur, degré de réfutation, minrang, défaut de repliement, preuves naturelles, largeur d’une propriété, gabarit des fiches de blocage ; quand la mesure est petite, qu’obtient-on, contre quel théorème bute-t-on  
Concepts — barriere, borne, transfert, meta, modele

## Questions et réponses

**Quand une mesure de difficulté échoue, c’est-à-dire reste petite, cet échec fournit-il quelque chose d’utilisable ?** Dans les trois résolutions du carnet qui passent au moins deux barrières, oui : l’hypothèse « c’est facile » y fournit un objet (des témoins courts, un effondrement de classes, un raccourci), et cet objet vient buter contre un théorème déjà démontré, une hiérarchie ou une diagonalisation. Dans nos quatre routes, l’échec fournit parfois un algorithme, mais cet algorithme ne contredit rien.

**Quel ingrédient manque, en une phrase ?** Un théorème de fermeture à la bonne échelle : un énoncé déjà démontré contre lequel l’issue « la mesure est petite » vient buter. Les seuls que le carnet possède sont les hiérarchies en temps, en espace et en taille de circuit, et la diagonalisation de Kannan. Aucun ne parle de nombre de termes, de degré de réfutation ou de circuits justes seulement sur les bits.

**Que change cette lecture pour le carnet ?** Elle ajoute deux questions à poser à chaque blocage, sans ouvrir de cycle : « si la mesure est petite, qu’obtient-on ? » et « contre quel théorème démontré cela bute-t-il ? ». Elle montre aussi que la route « Accélérer 3-SAT » a déjà joué le pari dans le sens algorithme vers borne (fiche 08), ce que le lead avait oublié en discussion.

## En mots simples

Pour montrer qu’un calcul est forcément long, on invente d’habitude une règle graduée, et on espère qu’elle affiche « grand ». Quand elle affiche « petit », on range la règle et on écrit « blocage ».

Les rares preuves qui ont franchi les barrières font autrement. Elles parient des deux côtés. Si la règle affiche « grand », c’est gagné. Si elle affiche « petit », c’est qu’il existe un raccourci, et ce raccourci permettrait d’aller plus vite que ce qu’un théorème ancien autorise. C’est donc gagné aussi. Le marin ne sait pas d’où viendra le vent, mais ses deux voiles sont prêtes.

Nos quatre bateaux ont chacun une règle graduée. Deux d’entre eux savent même ce que donne « petit » : une façon de calculer. Ce qui leur manque à tous, c’est le théorème ancien contre lequel ce calcul viendrait buter.

## Ce que le carnet savait déjà

Recherche par le sens (`mots_sens.py`, -k 6 à 8, index antérieur à la remise du 8 décembre sur les chevauchements), neuf questions en deux passes :

- « ce qui manque pour une percée, ce que les trois barrières ont en commun » : [résolution Williams](2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md), [formes de P contre NP](2026-11-29-formes-de-p-contre-np.md), [fiche 02](02-relativisation.md), [IP = PSPACE](2026-12-01-resolution-ip-pspace-par-l-arithmetisation.md), [blocage des preuves](2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md).
- « bornes inférieures obtenues à partir d’algorithmes » : [magnification](2026-12-01-methode-magnification.md), [fiche 08](08-comptage-bornes.md), résolution Williams, [fiche 06](06-williams.md).
- « résultats de 2026 qui séparent des classes » : [blocage de la partie multilinéaire](2026-11-29-blocage-partie-multilineaire.md), [fiche 12](12-vp-vnp.md), [deux preuves de VP ≠ VNP](2026-11-29-deux-preuves-de-vp-vnp-par-la-methode.md), [branche de rejeu](2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit.md), [blocage algébrique](2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md).
- « si la mesure échoue, l’échec donne un algorithme : argument gagnant des deux côtés, dichotomie » : résolution Williams, [fiche 04](04-algebrisation.md), [dichotomie des CSP](2026-12-03-resolution-dichotomie-csp-par-l-algebre-universelle.md), deux preuves de VP ≠ VNP (section « une dichotomie géométrique », rang 1 par le sens).
- « soit la structure résiste soit elle se comprime », « pourquoi une mesure facile à calculer ne peut pas séparer », « une borne valable pour une écriture mais pas pour toutes les représentations » : [fiche 03](03-preuves-naturelles.md), [fiche 15](15-controles-representation.md), blocage algébrique, [blocage des horaires partiels](2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md), [cadrage T1](2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md).

Recherche par les mots (`memoire.py mots`) : « dichotomie » rend sept fiches, dont les deux fiches sur VP ≠ VNP et le cadrage de la route des blocs ; « Karp Lipton » rend la seule [résolution MA_EXP](2026-12-01-resolution-maexp-hors-de-ppoly.md) ; « win-win » et « gagnant-gagnant » ne rendent rien ; « Kabanets Impagliazzo » rend la veille CIKP 2008 et la résolution Williams. Catalogue d’outils : sept lignes pour « hierarchy theorem » (temps, espace, temps non déterministe, circuits : OUT-01238, OUT-01242, OUT-01243, OUT-15706, OUT-19275, OUT-19287, OUT-26309).

Lues en entier : les fiches de blocage des routes [algébrique](2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md), [des preuves](2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md), [3-SAT](2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md) et [des blocs](2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md) ; la fiche 08 ; les deux preuves de VP ≠ VNP. Lues en partie : la résolution Williams (jusqu’aux sources), la résolution MA_EXP (jusqu’à « Ce qui avait échoué avant »), la branche de rejeu (jusqu’au tableau des résultats), la fiche 03 (jusqu’à « Résultat »). Questions et réponses seulement : le cadrage T1 et les trois blocages du 8 décembre ([requêtes du rejeu](2026-12-08-blocage-grouper-les-requetes-du-rejeu.md), horaires partiels, [pas vers les couleurs](2026-12-08-blocage-relever-les-pas-vers-les-couleurs.md)).

Bilan.

- Le carnet avait la forme à deux issues, écrite pour un seul cas : la fiche des deux preuves de VP ≠ VNP dit « aucune des deux ne sait lequel des deux cas est vrai, la preuve couvre les deux ».
- Il avait un diagnostic commun aux quatre routes : il leur manque « une borne qui reste vraie à toutes les tailles et à tous les niveaux à la fois » (cadrage T1, 7 décembre).
- Il avait le sens algorithme vers borne, avec un résultat annoncé : un langage de E^NP qui exige plus de c·n·√log n portes à une infinité de longueurs, tiré du comptage de 3-SAT (fiche 08).
- Il n’avait ni la question « que donne l’échec de la mesure ? » posée route par route, ni le nom de l’ingrédient commun du côté de l’issue souple.

## Le pari à deux issues, dans trois résolutions du carnet

`[Inférence]` du lead : les trois résolutions ci-dessous ont la même charpente. On suppose que l’objet est facile. Cette hypothèse fournit un objet concret. On en tire une vitesse ou une inclusion qu’un théorème déjà démontré interdit.

| Résolution | Ce que fournit l’hypothèse « c’est facile » | Ce qu’on en fait | Théorème de fermeture | Échelle atteinte |
|---|---|---|---|---|
| Williams 2014 (publié) | des témoins décrits par de petits circuits (Impagliazzo 2002) | un algorithme de satisfaisabilité un peu plus rapide que l’exhaustif les vérifie trop vite | hiérarchie en temps non déterministe (Seiferas 1978) | NEXP contre ACC⁰ ; NQP chez Murray 2018 |
| Buhrman 1998 (publié) | un effondrement : le comptage tombe dans MA, puis le deuxième niveau exponentiel tombe dans MA_EXP (Toda 1991, rembourrage) | on compare avec une classe déjà séparée | diagonalisation de Kannan 1982 | MA_EXP contre P/poly |
| VP ≠ VNP (annoncé en novembre 2026, deux manuscrits, non vérifié par un mathématicien) | si les distances lues sur le circuit se contractent : un raccourcissement | rejouer le circuit supposé à l’intérieur de lui-même, plus vite qu’il ne s’exécute | une diagonalisation construite sur le circuit supposé | circuits algébriques, polynôme formel |

Deux remarques, tirées des fiches.

- Seule la troisième part d’une mesure (des rangs sur des coupures, lus comme des distances) et traite les deux affichages, « rigide » et « contracté ». Les deux premières n’ont pas de mesure : elles n’ont que l’issue souple et sa fermeture. La partie commune aux trois est donc la fermeture, pas la mesure.
- Dans la fiche des deux preuves, l’issue souple fournit aussi l’uniformité : « une accélération obtenue à une seule échelle se propage à toutes les échelles plus grandes ». `[Inférence]` Le manque nommé par le cadrage T1 (l’uniformité) et celui nommé ici (la fermeture) seraient les deux faces de la même issue.

## Les quatre blocages relus

Sans classement entre les routes. Chaque ligne répond aux deux questions avec les seules pièces des fiches.

| Route | Ce que lit la mesure | Si elle est grande | Si elle est petite : ce que l’échec donne | Contre quoi cela bute | État du pari |
|---|---|---|---|---|---|
| Recombiner les blocs | une écriture : le nombre de termes élémentaires pour m clauses disjointes | un plancher dans le modèle « somme de termes » | un compteur : chaque terme se somme en temps polynomial, donc le compte coûte le nombre de termes | rien : aucun théorème n’interdit de compter plus vite *(corrigé le 11 décembre : la hiérarchie en temps, pour une classe voisine de termes, voir « Corrections », point 3)* | ouvert des deux côtés |
| Accélérer 3-SAT | un schéma : l’exposant d’une famille d’algorithmes | un plancher du schéma (cycles 89 et 93) | l’algorithme lui-même, et la borne de circuits qu’on en tire | la hiérarchie, par le transfert de la fiche 08 | joué dans le sens algorithme vers borne ; résultat annoncé |
| Importer une séparation algébrique | une écriture : des coefficients de l’expression formelle | la borne algébrique annoncée | sur les bits : un circuit juste sur 0 et 1 dont les coefficients lus sont faux | rien de connu ; la conversion est circulaire | issue souple vide |
| Montrer qu’une réfutation est longue | une preuve dans un système donné : degré, profondeur | une borne dans ce système | un algorithme : au degré fixé, la réfutation se trouve en temps polynomial | rien sur une famille structurée ; P ≠ NP lui-même sur toutes les formules | issue souple explicite, sans fermeture |

**Recombiner les blocs.** La mesure est R(k, m), le plus petit nombre de termes pour m clauses disjointes de largeur k ([cycle 90](2026-12-08-deux-clauses-ternaires-exigent-quatre-termes.md) : R(3, 2) = 4). Si elle double à chaque clause (conjecture C-518), on a un plancher pour cette écriture seulement. Si elle ne double pas, on a un compteur en 2^(c·m) pour une constante c < 1 ; l’issue « moins qu’exponentielle en m » est déjà exclue par Ryan 2026, constante non calculée. `[Inférence]` Ce compteur ne bat l’énumération des affectations que si c·m < n, donc pour moins d’une clause par variable à peu près, et le schéma de Williams demande un gain sur des circuits de taille polynomiale : l’issue souple ne s’y branche pas. Les deux issues restent donc à l’intérieur du même modèle.

**Accélérer 3-SAT.** Ici la route cherche l’algorithme, et la « mesure » est ce qu’un schéma peut atteindre. Le pari est déjà joué dans l’autre sens : le manuscrit d’octobre (OpenAI 2026) tire de son comptage à densité bornée une borne de circuits pour un langage de E^NP (fiche 08, corollaire annoncé ; la réduction locale est Jahanjou 2013). Le plancher démontré par la route ([cycle 89](2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation.md)) est une mesure d’écriture de plus : il borne un schéma, pas le problème, et la fiche de blocage le dit (« l’ingrédient est hors de ces modèles »). Une question lisible reste : la loi qui transporte l’exposant de l’algorithme vers la taille de la borne. La fiche 08 n’en donne qu’un point (exposant n/√log n, borne n·√log n) et appelle elle-même à relire ce maillon.

**Importer une séparation algébrique.** La mesure lit des coefficients (C-495 : le circuit n’entre qu’une fois, en structure). Sur les bits, elle échoue dès le degré n + 1 (C-498). Ce que cet échec donne est un circuit juste sur le cube dont le « défaut de repliement » n’est pas nul. Le retirer par conversion revient à prouver la borne cherchée (cycle 88), et multilinéariser coûte cher si VP ≠ VNP (Hrubeš 2016). Le [blocage du 8 décembre](2026-12-08-blocage-grouper-les-requetes-du-rejeu.md) reformule : il faudrait, pour tout circuit, un représentant de petit degré et de taille polynomiale. `[Inférence]` Si ce représentant n’existe pas, on obtient une fonction à petits circuits sans représentant de bas degré : c’est un énoncé de borne, pas un objet qu’on puisse faire tourner. La seule sortie connue de « petits circuits pour un comptage » est un effondrement de classes, et il ne bute contre Kannan 1982 qu’à l’échelle exponentielle (résolution MA_EXP).

**Montrer qu’une réfutation est longue.** C’est la seule route où l’issue souple donne un algorithme polynomial explicite : au degré fixé, une réfutation algébrique se trouve en temps polynomial (Krajíček 2019, lemme 18.3.2, cité par la fiche de la route). Le cycle 87 a trouvé le degré 3 sur 𝔽₂ pour toute la famille des graphes de Mycielski généralisés (C-503 réfuté). `[Inférence]` Ces graphes se certifient donc non 3-coloriables en temps polynomial par algèbre linéaire sur 𝔽₂. Cela ne contredit rien, puisque leur nombre chromatique est déjà connu. Sur la famille de toutes les formules sans solution, un degré borné donnerait coNP dans P : la fermeture serait P ≠ NP lui-même, donc circulaire. C’est la forme de l’annonce démentie par pequalnp ([fiche du 6 décembre](2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np.md)). L’ingrédient autoréférent existe pourtant dans cette sphère : un système qui réfute l’existence de ses propres preuves courtes (Davis 2026, lu par son résumé dans la fiche de la route), et le passage de bornes pour Frege étendu à P ≠ NP (Pich 2023, résumé seulement).

## Ce qui manquait

**L’ingrédient, nommé.** Un théorème de fermeture à l’échelle des objets de chaque route : un énoncé déjà démontré que l’issue souple contredirait.

- Le catalogue en a sept, tous du type « plus de ressource donne strictement plus » pour le temps, l’espace, le temps non déterministe et la taille de circuit. La diagonalisation de Kannan 1982 est dans la résolution MA_EXP.
- Aucun ne porte sur un nombre de termes, sur le niveau d’un système de preuve, ni sur les circuits justes seulement sur le cube. Aucune fiche ne recense ces théorèmes comme une famille d’outils.
- `[Inférence]` Pour la route des blocs, l’issue souple n’a même pas de candidat : le carnet enregistre un comptage sous-exponentiel annoncé ([fiche 11](11-sat-sous-exponentiel.md)), donc « compter plus vite » ne heurte rien.

Aucune affirmation du registre ne porte ces énoncés. Cette fiche n’en inscrit aucune.

## Corrections

Deux phrases dites par le lead en discussion le 8 décembre, avant cette relecture.

1. **« Notre goût pour les petits cas calculables nous pousse sous la barrière des preuves naturelles. »** Trop rapide, pour deux raisons.
   - La barrière porte sur une propriété des tables de vérité, reconnaissable en temps polynomial en la longueur de la table et vraie pour une fraction au moins inverse-polynomiale des tables (fiche 03, Razborov 1997). Les mesures des quatre routes portent sur des écritures dans des modèles déclarés, et leurs fiches notent la barrière « sans objet ».
   - D’après la résolution Williams, qui rapporte Williams 2016, toute borne contre NEXP équivaut à une propriété constructible et utile, « où seule la largeur de la propriété peut tomber ». La sortie connue est donc la rareté de la propriété, pas la difficulté de la calculer.
   - Ce qui reste de la remarque : le critère de faisabilité oriente vers des résultats de portée locale, donc vers des mesures d’écriture. C’est le constat de la section précédente, sans lien démontré avec la barrière.
2. **« Presque tout le monde s’arrête quand la mesure casse. »** Le carnet montre deux contre-exemples chez nous : la route 3-SAT, dont le manuscrit source tire une borne de l’algorithme (fiche 08), et la route algébrique, qui a demandé ce que lit la branche souple de la preuve d’OpenAI (cycle 88).
3. **Correction du 11 décembre 2026, sur la route des blocs.** Cette fiche écrivait que le compteur par termes « ne se branche pas » sur le schéma de Williams et ne bute sur rien. C’est faux pour une classe voisine. Williams 2018b (résumé relu le 11 décembre) joue exactement ce pari pour des combinaisons linéaires de polynômes de degré borné sur 𝔽_p : une fonction de E^NP en exige 2^{Ω(n)}. Savoir sommer un terme en temps polynomial est l’algorithme d’analyse que le schéma demande. Deux réserves demeurent : nos termes, avec leur support affine et leur phase i^ℓ, ne sont pas couverts par le résumé ; et la cible est une fonction de E^NP, pas une formule nommée. *Précision du même jour, après lecture du texte (PDF téléchargé avec l’accord de l’auteur) : le théorème général de l’article, le théorème 1.5, ne demande qu’un calcul rapide de la « somme-produit » de quatre fonctions de la classe. `[Inférence]` Nos termes réels 1_A·(−1)^q le fournissent en temps polynomial, donc pour tout k une fonction de NP n’a pas de combinaison de n^k tels termes ; la phase i^ℓ et la version exponentielle ne sont pas couvertes. Déduction du lead, à faire relire.*

## Suite · la recherche des théorèmes de fermeture (11 décembre 2026)

Quatre bibliothécaires ont cherché, dans la logique, l’algèbre, la complexité fine et les autres branches, des théorèmes démontrés contre lesquels une issue souple viendrait buter. [Dossier](../laboratoire/02_LITERATURE/route-blocs-2026-12-11-theoremes-de-fermeture.md).

- **Aucun ne ferme une de nos routes.** La recherche ne rouvre rien.
- **L’ingrédient se précise.** `[Inférence]` Il existe beaucoup de théorèmes de fermeture. Aucun n’a à la fois une cible nommée dans NP et un modèle général. Le comptage et la diagonale (hiérarchies, principe des tiroirs rendu constructif) atteignent les circuits généraux, mais la fonction difficile vit dans E^NP ou plus haut (Chen 2024, Li 2023, Jahanjou 2013). Les invariants (dimension, degré, topologie, information, localité) nomment leur cible, mais contre des objets restreints. L’autoréférence ferme des théories : au niveau propositionnel, Frege prouve sa propre cohérence en taille polynomiale (Cook 1975, Buss 1991), donc le mur de Gödel n’y tient pas.
- **Route 3-SAT.** La loi de transfert est écrite comme déduction à vérifier : un comptage en 2^{e(N)} exclut pour E^NP les circuits de taille réciproque de e. L’exposant n/√log n donne n·√log n, ce qui est le point de la fiche 08 ; un exposant n^δ donnerait n^{1/δ}.
- **Route des preuves.** Un pari à deux issues y est déjà publié (Santhanam 2021b, Lu 2026), non lu.
- **Route algébrique.** Les fermetures qui ne lisent que des valeurs existent en petite profondeur (Forbes 2016), avec une barrière publiée (Hakoniemi 2024).
- **Route des blocs, après lecture de deux textes.** Dans le modèle « somme de termes stabilisateurs », les deux familles coexistent. La hiérarchie (Williams 2018b) vaut pour toute la classe, avec une cible non nommée dans NP et une borne polynomiale. L’invariant (Liu 2026c, prépublication non relue par des pairs) nomme sa cible et donne une borne exponentielle : `[Inférence]` m clauses sans variable commune exigent au moins 2^{0,0656 m} termes, quelle que soit leur largeur. Cette borne porte sur l’écriture d’une formule dont le compte est immédiat : elle ne rouvre pas la route.

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture. Aucune n’ouvre un cycle.

- Deux lignes de plus dans le gabarit des fiches de blocage : « si la mesure est petite, qu’obtient-on ? » et « contre quel théorème démontré cela bute-t-il ? ». Proposition faite à l’auteur et à l’orchestration ; rien n’est modifié dans les fiches des autres routes ni dans le protocole.
- Un recensement des théorèmes de fermeture dans le second cerveau (hiérarchies, diagonalisations, arguments de comptage), avec pour chacun le modèle et l’échelle où il vaut. L’atelier apparie déjà « Manque » et « Fournit » ; il pourrait apparier « issue souple » et « théorème de fermeture ».
- Une lecture : la loi de transfert entre l’exposant du comptage et la taille de la borne, dans la réduction locale du manuscrit d’octobre (fiche 08, « Le maillon à examiner »).
- Familles : contradiction, construction · sphère de départ : complexité et algorithmes · sphères visées : logique et preuve (hiérarchies, diagonalisation), toutes celles où un théorème du type « plus de ressource donne strictement plus » existe.

## Conditions de réexamen

- Une relecture indépendante conteste la charpente commune prêtée aux trois résolutions, ou l’une des quatre lignes du tableau des routes.
- Une des routes trouve un théorème contre lequel son issue souple bute : la ligne correspondante devient une piste à déclarer avec `pilotage.py piste --methode-de`, en citant cette fiche.
- La loi de transfert de la fiche 08 est lue : dire alors ce qu’un meilleur exposant donnerait comme borne.
- Une des deux preuves annoncées de VP ≠ VNP est retirée ou corrigée : relire la troisième ligne du premier tableau.

## Relations proposées à l’orchestration

Non écrites dans `relations.json`. Source de chaque ligne : cette fiche.

- vers `2026-11-29-deux-preuves-de-vp-vnp-par-la-methode` : « s’appuie sur la dichotomie rigide ou contracté, où la preuve couvre les deux cas, décrite dans »
- vers `2026-12-01-resolution-williams-un-algorithme-donne-une-borne` : « s’appuie sur le schéma où un algorithme rapide bute contre la hiérarchie en temps non déterministe, exposé dans »
- vers `2026-12-01-resolution-maexp-hors-de-ppoly` : « rapproche l’effondrement fermé par la diagonalisation de Kannan des deux autres paris à deux issues, à partir de »
- vers `08-comptage-bornes` : « rapproche le transfert d’un comptage rapide vers une borne de circuits du pari à deux issues, déjà joué dans ce sens par »
- vers `2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles` : « complète le diagnostic d’uniformité commun aux quatre routes par celui du théorème de fermeture, absent de »
- vers `2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct` : « précise que les deux issues du nombre de termes restent dans le même modèle et ne butent sur aucun théorème, ce que ne disait pas »
- vers `2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran` : « précise ce que donne un degré borné, un algorithme polynomial de certification, et l’absence de théorème contre lequel le fermer dans »
- vers `2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits` : « précise que l’échec de la lecture sur les bits ne fournit aucun objet exploitable, seulement un énoncé de borne, pour »
- vers `2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant` : « compare le plancher du schéma, mesure d’une écriture, au transfert algorithme vers borne déjà obtenu par la source de »
- vers `03-preuves-naturelles` : « précise que les mesures des quatre routes ne sont pas des propriétés de tables de vérité au sens de »

## Non vérifié

- La charpente commune aux trois résolutions est une lecture du lead, faite sur les fiches du carnet et non sur les articles. Aucun des articles (Williams 2014, Buhrman 1998, les deux manuscrits de VP ≠ VNP) n’a été rouvert pour cette fiche.
- La phrase prêtée à Williams 2016 vient de la résolution Williams du carnet, qui la tient d’un résumé.
- Les deux preuves de VP ≠ VNP et le corollaire de circuits de la fiche 08 sont des résultats annoncés.
- Les trois `[Inférence]` du tableau des routes (compteur qui ne se branche pas sur le schéma de Williams, certification polynomiale des graphes de Mycielski sur 𝔽₂, issue souple vide sur la route algébrique) n’ont été relues par personne. Les leads des trois autres routes n’ont pas été consultés.
- Quatre fiches n’ont été lues que par leurs questions et réponses, quatre autres en partie (liste plus haut).

## Provenance, coûts et limites

- **Rôles.** Le lead de la route des blocs a interrogé le carnet, lu les fiches et écrit celle-ci. Aucun sous-agent, aucune recherche web, aucun téléchargement, aucun calcul.
- **Coûts.** La consommation de la session n’est pas mesurée.
- **Biais.** Le même modèle a posé la question en discussion et y répond ici. La fiche lit des fiches écrites par des modèles de la même famille.

## Sources

Toutes citées à travers les fiches du carnet, sans relecture des textes.

- Williams 2014 ; Williams 2016 ; Murray 2018 ; Impagliazzo 2002 ; Seiferas 1978 : par la [résolution Williams](2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md).
- Buhrman 1998 ; Kannan 1982 ; Toda 1991 : par la [résolution MA_EXP](2026-12-01-resolution-maexp-hors-de-ppoly.md).
- Razborov 1997 : par la [fiche 03](03-preuves-naturelles.md).
- OpenAI 2026 (manuscrit d’octobre sur 3-SAT) ; Jahanjou 2013 : par la [fiche 08](08-comptage-bornes.md) et la [famille 378](openai-math-378/README.md).
- Hrubeš 2016 : par le [blocage algébrique](2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md).
- Krajíček 2019 ; Davis 2026 ; Pich 2023 : par le [blocage des preuves](2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md).
- Ryan 2026 : par la [lecture sur les chevauchements](../laboratoire/02_LITERATURE/route-blocs-2026-12-08-chevauchements.md).
- Suite du 11 décembre : Williams 2018b (lu par le lead : sections 1 à 3, théorème 6.1, conclusion, annexe A) ; Liu 2026c (lu en entier par le lead) ; Chen 2024, Li 2023, Jahanjou 2013, Cook 1975, Buss 1991, Santhanam 2021b, Lu 2026, Forbes 2016, Hakoniemi 2024, par le [dossier des théorèmes de fermeture](../laboratoire/02_LITERATURE/route-blocs-2026-12-11-theoremes-de-fermeture.md), où chaque source porte son statut de lecture.

## Pièces

[Blocage des blocs](2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md) · [Blocage 3-SAT](2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md) · [Blocage algébrique](2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md) · [Blocage des preuves](2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md) · [Cadrage T1](2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md) · [Deux preuves de VP ≠ VNP](2026-11-29-deux-preuves-de-vp-vnp-par-la-methode.md) · [Fiche 08](08-comptage-bornes.md) · [Barrières retournées](../laboratoire/02_LITERATURE/barrieres-retournees.md)
