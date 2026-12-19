# Outillage du protocole 3, de la mobilisation et de l'utilité de la mémoire

Note de l'agent Outillage, 11 décembre 2026 (chantiers 5 et 6). Elle décrit ce que `labo.py` contrôle depuis cette date. Le texte du protocole reste celui de [la méthode de travail](RESEARCH_PROTOCOL.md), rédigé par la direction.

Fichiers modifiés : `laboratoire/labo.py`, `laboratoire/conduire.py`, `laboratoire/carte/carte.js` (libellés des deux nouveaux dépôts), `laboratoire/test_protocole_c.py` (une ligne). Fichier ajouté : `laboratoire/test_protocole_3.py`. Sauvegarde préalable de `labo.py` et de la base : `.sauvegardes/2026-12-11-outillage-protocole-3/`.

## Protocole 3

`PROTOCOLE_COURANT = 3` : tout cycle créé sans option suit le protocole 3. `creer --protocole` accepte 1, 2 et 3 : `--protocole 2`, valide avant ce changement, le reste. Le protocole 3 reprend le protocole 2 à l'identique (phases, dépôt anticipé de C, `recherche-c`, rubrique « ## Idée de C », `usage-c`). Il y ajoute deux dépôts facultatifs. Les phases 6 à 8 ne changent pas.

### Propositions : `propositions-1`, `propositions-2`, `propositions-3`

```sh
python3 -B laboratoire/labo.py deposer CYC-0096 propositions-1 generateur-1 propositions.md
```

- **Quand.** Phase 2 ou 3, donc après le gel de `spec` et avant le passage en phase 4. Le dépôt est facultatif : `avancer` ne l'attend jamais.
- **Forme.** De 10 à 20 propositions, chacune sous un intertitre `### P<n>` à numéro distinct. Chaque proposition contient une seule fois chacun des cinq champs « Transformation — », « Mécanisme — », « Hypothèse décisive — », « Conséquence vérifiable — » et « Expérience d'invalidation — », et aucun n'est vide. Le contenu d'un champ peut suivre le tiret ou continuer sur les lignes suivantes. L'outil admet l'apostrophe droite comme l'apostrophe typographique, ainsi qu'une puce ou du gras autour du nom du champ.
- **Auteurs.** L'auteur des propositions est distinct de l'auteur de `exploration-c`, dans les deux ordres de dépôt. Les trois dépôts viennent de trois générateurs distincts. Une même session déclarée pour deux de ces rôles est refusée, comme ailleurs.
- **Plusieurs dépôts : choix des genres numérotés.** La table `depots` a pour clé primaire `(cycle, type)`, et des déclencheurs y interdisent toute modification ou suppression. Elle ne peut donc garder qu'un seul texte par genre et par cycle. Trois genres numérotés, un par générateur, évitent de toucher à cette clé, aux déclencheurs, aux empreintes du journal, à `verifier` et à `provenance`. Chaque dépôt garde son auteur, son empreinte et sa provenance. Une table à part aurait laissé ces dépôts hors de `verifier`. Une clé élargie aurait exigé de reconstruire la table des dépôts dans une base que d'autres sessions utilisent en même temps. Le plafond de trois générateurs se règle par la constante `GENERATEURS`.
- **C ne lit jamais les propositions.**
  - `labo.py lire CYCLE propositions-N` est refusé tant que `exploration-c` n'est pas déposée. C ne remet qu'un seul rapport : une fois celui-ci figé, aucune lecture ne peut plus influencer C.
  - L'option `--lecteur NOM` est facultative. Elle refuse toujours les propositions à l'auteur de `exploration-c`, quelle que soit la casse.
  - Dans le lanceur `conduire.py`, le dossier de C reste `spec` seule. `dossiers()` refuse tout dossier de C qui contiendrait des propositions, à tous les protocoles.
  - Le lanceur n'envoie jamais de mission pour `propositions-N` ni pour `recuperation` : ces dépôts restent manuels.
  - `statut`, `journal`, `provenance` et la carte n'affichent que le nom du genre et l'empreinte, jamais le contenu.

### Récupération : `recuperation`

```sh
python3 -B laboratoire/labo.py deposer CYC-0096 recuperation lecteur-r recuperation.md
```

- **Quand.** En phase 5 seulement, et avant `confrontation`. Une fois la confrontation déposée, la récupération est refusée.
- **Exigence.** Le dépôt est facultatif. Mais si au moins un dépôt `propositions-N` existe, `confrontation` est refusée sans `recuperation`. `statut` place alors `recuperation` parmi les pièces à déposer, devant `confrontation`. Le lanceur attend la récupération et la transmet à la mission de confrontation, avec une phrase de consigne.
- **Forme.** Six rubriques, chacune présente une seule fois et non vide. Une rubrique peut dire « aucun ». Les six rubriques sont « ## Lemme récupérable », « ## Transformation réutilisable », « ## Hypothèse inutilement restrictive », « ## Contre-exemple généralisable », « ## Résultat secondaire autonome » et « ## Combinaison de deux échecs ». L'ordre est libre.
- **Auteurs.** L'auteur est distinct des auteurs de `exploration-a`, `exploration-b`, `exploration-c` et des propositions.

### Ce qui s'affiche

`statut --json` gagne une clé `facultatifs`, au protocole 3 seulement. Elle liste les dépôts facultatifs encore possibles à la phase courante. `statut` et `reprendre` rappellent ces dépôts et leur consigne. La carte affiche « Propositions 1 » à « Propositions 3 » et « Récupération » parmi les pièces.

### Cycles des protocoles 1 et 2

Leur comportement reste le même. Sur une copie de la base réelle, `statut --json` donne une sortie identique, octet pour octet, avec l'ancien et le nouveau `labo.py` pour les 95 cycles. `cycles` et `bilan-c` aussi. Un cycle du protocole 1 ou 2 refuse `propositions-N` et `recuperation` (« ne correspond pas à la phase »). Sa confrontation n'exige pas de récupération. Les tests `Protocole2Inchange` et `Protocole1Inchange` le vérifient.

## Mobilisation exceptionnelle

```sh
python3 -B laboratoire/labo.py mobilisation CYC-0096 direction --critere "hypothèse centrale levée" \
  --objectif "Démontrer le lemme 3 dans le cas général." --budget 400000 \
  --arret "Arrêter si le lemme 3 résiste à deux attaques indépendantes."
python3 -B laboratoire/labo.py mobilisation-decision CYC-0096 auteur-du-carnet accordee "Critère vérifié sur la pièce."
python3 -B laboratoire/labo.py mobilisation-cloture CYC-0096 direction "Lemme 3 démontré, voir la démonstration."
python3 -B laboratoire/labo.py mobilisations
```

| Contrôle | Règle |
|---|---|
| Critère | Liste fermée `CRITERES_MOBILISATION` : hypothèse centrale levée, obstacle collectif réduit, résultat inattendu résistant, théorème devenu applicable, résultat autonome original, expérience départageant deux conjectures |
| Budget | Nombre entier de tokens, strictement positif |
| Proposition | Cycle ouvert ; une seule proposition en attente par cycle. Statut initial « proposée » (`MOB-0001`, etc.) |
| Décision | `accordee` ou `refusee`, avec un motif. Elle porte sur la proposition en attente du cycle. Son auteur doit être distinct de l'auteur de la proposition |
| Une seule ouverte | Une mobilisation est ouverte tant qu'elle est « accordée ». Le laboratoire n'en accepte qu'une à la fois : l'outil le contrôle, et un index unique partiel de la base le garantit aussi |
| Clôture | `mobilisation-cloture` ferme la mobilisation accordée du cycle (statut « close ») avec un bilan |
| Journal | Événements `mobilisation-proposee`, `mobilisation-decision` et `mobilisation-cloture` dans `evenements` |

La décision et la clôture restent permises après la clôture du cycle. Les trois commandes valent pour tout protocole : elles ne modifient aucune commande existante.

## Utilité de la mémoire (chantier 6)

```sh
python3 -B laboratoire/labo.py memoire-utile CYC-0096 direction --fiche 2026-12-03-resolution-these-de-tate.md \
  --requete "dualité locale et cohomologie galoisienne" --niveau "transfert démontré" \
  --effet "a modifié une démonstration" --piece "depot:CYC-0096/demonstration, étape 4"
python3 -B laboratoire/labo.py idee-c-absente CYC-0096 direction "Coder la contrainte par un graphe d'expansion."
python3 -B laboratoire/labo.py bilan-memoire
```

- **Niveaux** (`NIVEAUX_MEMOIRE`), liste fermée : proximité sémantique, analogie plausible, transfert démontré, transfert décisif.
- **Effets** (`EFFETS_MEMOIRE`), liste fermée : a modifié une démonstration, a évité une exploration déjà menée, a fourni un contre-exemple, a permis d'appliquer un théorème extérieur, a ouvert une transformation entre disciplines, a changé une décision de recherche, aucun effet. Les deux apostrophes sont admises.
- **Champs.** `--fiche`, `--requete` et `--piece` sont obligatoires et non vides. L'outil n'ouvre pas la fiche.
- **Idée de C absente.** `idee-c-absente` est refusée tant que `recherche-c` n'est pas déposée, et quand son verdict n'est pas « non retrouvée après la seconde recherche ». Le refus cite le verdict déposé. Un cycle peut conserver plusieurs idées.
- **Moment.** Les deux commandes restent permises après la clôture du cycle, comme `usage-c`.
- **Bilan.** `bilan-memoire` donne, pour chaque cycle qui a des entrées, le nombre d'usages, les comptes par niveau et par effet et les idées de C absentes du carnet. Il donne ensuite le total, avec toutes les valeurs des deux listes, zéros compris.
- **Journal.** Événements `memoire-utile` et `idee-c-absente`.

## Schéma ajouté

Le schéma n'est modifié que par ajout. Toutes les instructions sont en `CREATE … IF NOT EXISTS`, ajoutées à `SCHEMA` et appliquées par `labo.py` à chaque ouverture, comme le schéma d'origine. Aucune table ni colonne existante ne change.

- `mobilisations(id, cycle, auteur, critere, objectif, budget CHECK > 0, arret, proposee, statut CHECK IN ('proposée','accordée','refusée','close'), decideur, motif_decision, decidee, cloture_par, bilan, cloturee)` ;
  - index unique partiel `mobilisation_ouverte_unique ON mobilisations(statut) WHERE statut='accordée'` ;
  - déclencheur `mobilisation_delete`, qui interdit la suppression ;
  - déclencheur `mobilisation_proposition_figee`, qui interdit de modifier la proposition une fois déposée ; seuls le statut, la décision et la clôture changent.
- `memoire_utile(id, cycle, instant, auteur, fiche, requete, niveau, effet, piece)`, en ajout seul (déclencheurs `memoire_utile_update` et `memoire_utile_delete`).
- `idees_c_absentes(id, cycle, instant, auteur, resume)`, en ajout seul (déclencheurs `idees_c_absentes_update` et `idees_c_absentes_delete`).

**Vérification sur une copie de la base réelle.** La copie a été faite par l'API de sauvegarde de SQLite, en lecture seule sur l'original, dans `/tmp/session`. Résultats :

- la migration crée les trois tables, l'index et les cinq déclencheurs ;
- un second passage ne change rien : `cycles` rend deux fois la même sortie de 190 lignes ;
- `statut`, `cycles` et `bilan-c` fonctionnent, et leurs sorties sont identiques à celles de l'ancien code ;
- les nouvelles commandes fonctionnent ; `idee-c-absente` est bien refusée sur CYC-0095, dont le verdict est « déjà dans le carnet » ;
- `PRAGMA integrity_check` donne `ok`.

La base réelle n'a pas été modifiée. Elle recevra les nouvelles tables à la prochaine commande `labo.py` lancée sur elle.

## Tests

Commande : `python3 -B -m unittest discover -s laboratoire -p 'test_*.py'`, depuis la racine du dépôt. Tous les tests travaillent dans un dossier temporaire passé par `--racine` ; aucun n'ouvre la base réelle.

| | Tests | Résultat |
|---|---|---|
| Avant toute modification | 51 | OK, aucun échec préexistant, aucun test sauté |
| Après | 65 | OK, aucun test sauté |

Les 14 tests ajoutés sont dans `test_protocole_3.py` :

- protocole courant et dépôts facultatifs annoncés ;
- forme des propositions : 9 et 21 refusées, champ absent, champ vide, numéro répété, apostrophes, puces et gras ;
- propositions aux phases 2 et 3 seulement ;
- auteurs distincts de C et entre générateurs ;
- interdit de lecture pour C, par `lire`, `--lecteur` et le lanceur, avec un marqueur qui ne doit jamais atteindre C ;
- récupération exigée par la confrontation, avec sa forme et ses auteurs ;
- récupération facultative sans propositions et refusée après la confrontation ;
- compatibilité des protocoles 1 et 2 ;
- listes fermées et budget de la mobilisation ;
- une seule mobilisation ouverte, contrôlée par l'outil et par la base, et suppression refusée ;
- listes fermées et bilan de la mémoire ;
- idée de C seulement après le bon verdict ;
- migration additive et idempotente sur une base à l'ancien schéma.

`test_protocole_c.py` crée désormais son cycle avec `--protocole 2`. Ce fichier éprouve le protocole 2, qui n'est plus celui par défaut ; ses assertions sont inchangées.

## Limites

- **Lecture après le rapport de C.** Sans `--lecteur`, l'outil ne sait pas qui lit une fois `exploration-c` déposée. La séparation repose alors sur l'organisation, comme pour les autres lectures du poste partagé. C ne dépose qu'une fois, donc une lecture tardive ne peut plus influencer son rapport.
- **`affirmations.py`.** Ce fichier n'a pas été modifié. Il peut citer `depot:CYCLE/propositions-N` comme pièce : il en calcule l'empreinte, sans en afficher le texte.
- **`pilotage.py`.** Ce fichier n'a pas été modifié : sa liste `POSTES` ne contient pas les nouveaux genres, qui ne passent pas par le lanceur.
