# Carnet de recherche sur P contre NP

> Document historique. Pour consulter cette édition sur Windows, macOS ou Linux, suivez le [guide d’accès rapide](acces-rapide/README.md). Certaines commandes ci-dessous dépendent du poste de travail d’origine.

[Ouvrir le laboratoire, ses cycles et ses résultats vérifiés](laboratoire/README.md)

**État au 27 novembre 2026.** Le Clay Mathematics Institute classe P contre NP parmi les problèmes ouverts. Deux avancées assistées par IA déplacent des frontières voisines. Les manuscrits d’octobre donnent un algorithme sous-exponentiel pour compter les solutions de formules à largeur fixée. Ceux des 23 et 24 novembre annoncent des bornes superpolynomiales pour des circuits arithmétiques. La question qui reste pour SAT est celle du temps polynomial au pire cas pour un algorithme de décision uniforme. [Statut officiel](https://www.claymath.org/millennium/p-vs-np/) · [Manuscrit sur le comptage](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex) · [Manuscrit sur les circuits arithmétiques](https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md)

**Retrouver un résultat** · [Par mots, auteurs et théorèmes](memoire/par-mots.md) · [Par sens et relations entre résultats](memoire/par-sens.md)

## Où la recherche bute

| Approche | Ce qu’elle permet | Ce qui manque pour trancher |
|---|---|---|
| Accélérer 3-SAT | Pour chaque largeur fixée, les travaux d’octobre annoncent un comptage exact en temps sous-exponentiel en nombre de variables, avec un facteur polynomial en la longueur de l’entrée. | Une garantie polynomiale sur la longueur totale de chaque entrée. Le gain dans l’exposant et la portée exacte de Lean sont détaillés en [fiche 11](fiches/11-sat-sous-exponentiel.md). CYC-0057 réduit la précision après un premier minimum exact et arrête certaines sélections plus tôt. L’ordre de l’exposant général demeure inchangé. [Fiche 66](fiches/66-precision-decision-compteur-de-zeros.md) CYC-0058 construit un contrôle avec un nombre polynomial de requêtes par tour. Le coût des interpolations et du découpage reste à réduire. [Fiche 67](fiches/67-selection-deterministe-des-controles.md) La disjonction des feuilles peut être levée en décision ; les deux arbres atteignent le même ordre de visites sur des entrées NON. [Fiche 68](fiches/68-sparsification-partition-et-recouvrement.md) À densité cinq, une contribution tensorielle déformée peut être non nulle sur NON ; la somme signée à l’origine reste décisive. [Fiche 69](fiches/69-existence-et-annulations-dans-la-contraction.md) |
| Prouver des bornes de circuits booléens | L’élimination de portes donne de nouvelles bornes linéaires en circuits généraux. Des bornes plus fortes sont accessibles pour d’autres classes de langages ou de circuits. | Pour la voie non uniforme, un langage de NP qui échappe à **tout** exposant polynomial. [Circuits](fiches/05-circuits.md) · [Williams](fiches/06-williams.md) · [Comptage et bornes](fiches/08-comptage-bornes.md) Au passage 49→50, des compensations sont certifiées dans la boule entière. Il reste à borner les grands blocs non appariés et les pivots répartis aux mêmes longueurs. [CYC-0043](laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0043.md) Au repère 49, le secteur de deux monômes à dérivée triple constante coûte au plus 1/392 de la boule. Le prix pondéré du complément demeure ouvert. [CYC-0048](laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048.md) À 49, le reste signé appartient à [−0,823915153, 0,999919114]. [CYC-0050](laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0050.md) Une masse opposée strictement positive aboutit aux mêmes cibles à 49 et aux rayons prescrits. [CYC-0052](laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0052.md) À 49, le second moment reste indécidé au seuil de C-238. Le poids des deux orientations sur des cibles distinctes reste à comparer. [CYC-0055](laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0055.md) C-238 reste en pause. Sur la piste distributionnelle, restreindre la table à une face donne sous C-090 la prémisse quadratique de magnification. Il reste à borner l’avantage des lecteurs ordinaires entre η et l’uniforme à des exposants arbitrairement petits. [Transfert entre longueurs](fiches/2026-11-28-gap-mcsp-restriction-entre-longueurs.md) C-411 se ramène exactement à la densité minimale des côtés de DAG ordinaires qui couvrent tout le support masqué. [Marge et reste](fiches/2026-11-28-marge-stricte-couverture-support-masque.md) |
| Importer une séparation algébrique | Les travaux sur VP et VNP étudient le calcul d’un polynôme formel. | Un argument qui contrôle une décision sur des bits, y compris ses représentations alternatives. Sur les matrices 0–1, la positivité du permanent entier se décide déjà par couplage biparti. [Passage au booléen](fiches/12-vp-vnp.md) |
| Montrer qu’une réfutation est longue | Certaines formules ont de longues réfutations, même dans des systèmes capables de manipuler des parités. | Exclure tous les systèmes de preuve polynomialement bornés suffirait à séparer NP et coNP, donc P et NP. Une famille difficile pour un seul système donne un résultat de portée plus étroite. [Cook et Reckhow](fiches/09-complexite-preuves.md) · [Braun et développements ultérieurs](fiches/10-parites.md) |
| Recombiner les blocs SAT à états partagés | Une 2-CNF de relations exactes suffit pour un mot. Les fermetures de parité se réutilisent sur les lots. | Les cercles XOR sont clos. Sur les arbres de clauses, compter les incidences depuis le DIMACS produit la même frontière que la résolution, avec le même coût total. Piste arrêtée. [Cercles XOR](fiches/64-recollement-des-blocs-et-decision-par-parite.md) · [Arbres de clauses](fiches/65-projection-des-arbres-de-clauses.md) Compter par termes stabilisateurs gagne en largeur deux (publié) ; en largeur trois, deux clauses sans variable commune exigent quatre termes, sans gain par paires. [CYC-0090](fiches/2026-12-08-deux-clauses-ternaires-exigent-quatre-termes.md) |

Trois résultats permettent aussi d’examiner une idée avant de s’y engager. L’oracle de Baker, Gill et Solovay teste les arguments qui s’appliqueraient inchangés dans des mondes où les réponses diffèrent. Razborov et Rudich identifient, sous hypothèse de pseudo-aléa, un obstacle aux propriétés constructives, fréquentes et utiles contre les petits circuits. Aaronson et Wigderson renforcent le test des oracles en autorisant des prolongements de faible degré. Une tentative doit identifier précisément quelle hypothèse de la barrière elle satisferait. [Relativisation](fiches/02-relativisation.md) · [Preuves naturelles](fiches/03-preuves-naturelles.md) · [Algébrisation](fiches/04-algebrisation.md)

## Ce que les expériences permettent déjà d’écarter

- **Un rang élevé peut accompagner un calcul facile.** Une coupe partage les variables en deux et mesure, par le rang d’une table, les dépendances à travers cette séparation. Nous donnons une preuve élémentaire d’existence de systèmes de parité dont le rang est exponentiel sur **toutes** les coupes en deux moitiés de même taille. Gauss compte pourtant leurs solutions en temps polynomial. Sur une matrice de huit colonnes, les 70 choix de moitié donnent 14 rangs égaux à 4 et 56 égaux à 16. Le programme vérifie aussi 16 384 cas de rang sur des systèmes de dimension inférieure. L’argument porte sur les variables d’origine. [Preuve, construction finie et résultats](fiches/16-coupures-affines.md)
- **Supprimer un auxiliaire peut faire grossir la formule.** À huit entrées, notre chaîne de parité tient en 29 clauses avec auxiliaires. Il en faut exactement 128 sans auxiliaires. La démonstration explique l’écart pour toute taille. [Expérience sur les représentations](fiches/15-controles-representation.md)
- **L’indépendance deux à deux ne suffit pas à recombiner des comptes.** Trois groupes de clauses peuvent être indépendants deux à deux et encore partager une contrainte collective. Notre exemple possède exactement 42 solutions. [Contre-exemple et comptage de référence](fiches/17-clauses-mixtes.md)

## Piste à discuter

Sur une formule mêlant équations de parité et clauses ordinaires, Gauss élimine la partie linéaire. Peut-on identifier à faible coût les quelques combinaisons de bits qu’il faut conserver pour compter correctement quand on réunit deux groupes de clauses ? Le premier objectif serait une garantie de coût sur une famille décrite à l’avance. L’IA pourrait proposer des découpages et leurs contre-exemples. Les comparaisons devraient payer la recherche du découpage, la construction des tables intermédiaires et leur combinaison, sur des cas satisfiables comme insatisfiables. L’énumération et l’inclusion-exclusion donnent déjà deux calculs de référence indépendants. [Protocole et identité exacte](fiches/17-clauses-mixtes.md) · [Limites de l’interpolation](fiches/14-limites-compression.md)

Le comptage de clauses et de parités bénéficie déjà d’une garantie quand la largeur du graphe d’incidence est faible. La cible intéressante serait une famille à largeur croissante où des résumés affines, peu coûteux à construire, offrent un avantage démontrable même face au prétraitement classique. [Comparaison aux méthodes existantes](fiches/19-comptage-structure.md)

Deux précédents expliquent ce choix. Les recherches par IA sur les graphes de Ramsey ont livré des témoins finis contrôlables. Les vérifications publiques de la preuve de Riemann montrent, à l’autre extrême, comment comparer un théorème généré à un énoncé indépendant avant de contrôler sa preuve. Pour notre question, la cible devrait préciser l’encodage, les hypothèses sur la famille, le compte exact ou la décision, et le temps au pire cas. [Découverte par IA](fiches/13-decouverte-ia.md) · [Contrôle de l’énoncé](fiches/18-audit-formel.md)

## Utiliser et prolonger les deux mémoires

Les fiches datées dans [fiches](fiches/) alimentent les deux mémoires. La commande `mots` cherche dans le texte intégral avec SQLite FTS5. La commande `sens` reconnaît les expressions du vocabulaire et rapproche la demande des questions en tête des fiches annotées. Elle tient compte des mots de la réponse et du titre, ainsi que de variantes françaises comme « direction » et « orientation ». Une question retenue apparaît à côté du titre pour aider à choisir la fiche. Les renvois qui suivent sont les relations documentées des trois premières fiches. Les deux recherches fonctionnent hors ligne.

Depuis le dossier PNP, avec Python 3.10 ou ultérieur et SQLite FTS5 :

```sh
python3 memoire.py mots interpolation
python3 memoire.py sens "réponse instantanée"
python3 memoire.py sens "combiner deux groupes"
python3 memoire.py sens "Une flèche cachée peut-elle changer de direction ?"
python3 memoire.py statut "niveau 3"
python3 memoire.py relations réfute
python3 memoire.py indexer
```

Les recherches `mots` et `sens` couvrent l’ensemble du carnet par défaut. Avec `--origine veille`, elles explorent la collection OpenAI Math. Avec `--origine laboratoire`, elles explorent les autres fiches, bibliographie comprise. Par exemple, `python3 -B memoire.py sens --origine laboratoire --renvois-croises "combiner deux groupes"` garde les résultats du laboratoire et affiche aussi les relations documentées de ses premières fiches vers la veille. Le [rejeu par origine](memoire/evaluation/resultats.md) indique les questions et les rangs observés.

Si aucune fiche ne contient tous les mots d’une question, `mots` rend les dix fiches les plus proches et le signale. La lecture décide ensuite si elles répondent. La commande `statut` retrouve les fiches dont la ligne Statut contient une expression. La commande `relations` liste les liens d’un type, ou les types et leurs effectifs quand on ne précise rien. Le type est proposé d’après le verbe du libellé selon la [table des types](memoire/types-relations.json), que l’on complète quand un nouveau verbe apparaît. Le libellé rédigé reste la justification du lien.

`indexer` tient aussi le [registre des sources](memoire/sources.csv), avec une ligne par adresse citée dans les fiches. La référence y reprend le libellé du premier lien, à normaliser. La licence et le statut de lecture valent « non renseigné » tant que personne ne les a remplis. Les colonnes remplies à la main sont conservées à chaque reconstruction. Un [jeu de questions jugées](memoire/evaluation/resultats.md) permet de remesurer les recherches après un changement.

Pour consigner une constatation, ajouter une fiche sur le modèle de la [fiche initiale](fiches/01-probleme.md) avec date, statut, mots-clés, concepts, sources et portée. Si un résultat évolue, dater la nouvelle constatation et la relier à l’ancienne pour conserver la chronologie. Le [vocabulaire](memoire/concepts.json) associe des formulations françaises aux concepts. Le [registre des relations](memoire/relations.json) explique le lien entre deux fiches. La commande `indexer` reconstruit les deux mémoires.

Pour annoter une fiche, placer `## Questions et réponses` après les métadonnées, écrire deux paragraphes de la forme `**Question ?** Réponse.`, puis ouvrir la section suivante avec un titre de niveau 2. Formuler les questions comme un agent qui cherche un résultat à réutiliser. La première peut nommer l’objet et le mécanisme recherché, la seconde demander sous quelles hypothèses il se transfère, ou quel témoin le met en défaut. Dans une fiche de veille, préciser dans la réponse ce qui vient du manuscrit et ce qui a été vérifié au laboratoire lorsque cette distinction change la conclusion. La [fiche sur le recollement SAT](fiches/64-recollement-des-blocs-et-decision-par-parite.md) en donne un exemple.

## Tester les règles d'un réseau de lampes

Le [solveur par quotas](experiences/solveur_quotas.py) cherche un réglage qui satisfait toutes les clauses et les observations. Pour reproduire l'exemple des 100 lampes, puis imposer que les lampes 1 et 2 soient éteintes, lancer les deux commandes suivantes.

```sh
python3 -B experiences/solveur_quotas.py --demo
python3 -B experiences/solveur_quotas.py --demo --imposer -1 -2
```

La [fiche du solveur](fiches/2026-11-28-solveur-quotas-et-branchements.md) détaille l'entrée DIMACS et le budget d'essais par flot. Si le plan dépasse ce budget, le solveur cherche aussi à [éliminer les lampes qui ont au plus deux voisines après une coupure](fiches/2026-11-28-deux-voisins-apres-coupure.md).

## Reproduire les calculs

```sh
python3 experiences/representations.py
python3 -B experiences/coupures_affines.py
python3 experiences/clauses_mixtes.py
```

Chaque commande écrit son résultat à côté du programme. Les calculs utilisent des entiers exacts et la bibliothèque standard. Les tests finis complètent les démonstrations présentes dans les fiches. Les portées des développements Lean extérieurs sont documentées d’après les sources et les journaux cités. Les exécutions locales de ce dossier portent sur les programmes Python.
