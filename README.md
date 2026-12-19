# Atlas P contre NP

**Français** · [English](README.en.md)

**Consultation en ligne, sans téléchargement du dépôt**

[Ouvrir le second cerveau](https://petitdragoon.github.io/atlas-pnp/) · [Carte des cycles](https://petitdragoon.github.io/atlas-pnp/carte/) · [Réseau 3D](https://petitdragoon.github.io/atlas-pnp/3d/) · [Bibliographie](https://petitdragoon.github.io/atlas-pnp/#sources)

Le bouton **FR / EN** ouvre la [version anglaise](https://petitdragoon.github.io/atlas-pnp/en/) en conservant la fiche, le cycle, la pièce ou le nœud 3D sélectionné. Les textes de recherche ont été traduits localement avec Bergamot et relus en partie. Certains passages techniques restent en français. Vérifiez les notations et les affirmations dans la version française, qui fait foi. Les fichiers Lean, les titres bibliographiques et les documents du dépôt restent dans leur langue d’origine.

Un carnet de recherche ouvert pour retrouver une idée, suivre les essais qui l’ont mise à l’épreuve et comprendre ce qui reste à démontrer.

**Commencer en deux minutes** · [Accès rapide](acces-rapide/README.md) · [Première fiche](fiches/01-probleme.md) · [Premier cycle](laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0001.md) · [Trouver les ouvrages](acces-rapide/ouvrages.md) · [Licences](LICENSE)

L’Atlas documente une démarche collective assistée par IA. On y trouve des hypothèses, des objections, des calculs et des preuves de portée locale. **Cette édition ne revendique aucune résolution de P contre NP.** Les niveaux de validation sont ceux du laboratoire. Ils ne constituent pas une évaluation indépendante de la communauté.

## Ouvrir le carnet hors ligne

1. Sur GitHub, choisissez **Code → Download ZIP**. Décompressez l’archive complète. Sous Windows, préférez un chemin court tel que `C:\Atlas`.
2. Dans [acces-rapide](acces-rapide/), ouvrez **[index.html](acces-rapide/index.html)** avec un navigateur récent. GitHub affiche le code de la page si vous cliquez depuis le site. Utilisez le fichier extrait sur votre ordinateur.
3. Choisissez **Second cerveau**, **Cycles** ou **Bibliographie**. Tapez une expression dans la barre de recherche. Le raccourci `/` place le curseur dans ce champ.

La consultation fonctionne hors ligne avec JavaScript activé. Elle ne demande ni compte, ni clé d’API, ni installation de Python, d’Obsidian ou de modèle local. Les liens vers des sources externes nécessitent une connexion. Gardez les dossiers ensemble.

Sur GitHub, vous pouvez également parcourir les [fiches Markdown](fiches/), le [registre des affirmations](laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md) et la [mémoire des échecs](laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md).

## Un premier parcours

**Comment examiner une affirmation du début à la fin ?** Ouvrez *Cycles*, recherchez `CYC-0001` et comparez la question du cycle avec le résultat obtenu. Dans *Pièces du cycle*, passez de l’énoncé à la critique, puis à l’audit. Le niveau 4 concerne ici une identité de comptage sur une liste finie. Le [compte rendu](laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0001.md) montre ce que cette vérification couvre.

**Comment retrouver ce qui a déjà été tenté ?** Dans *Second cerveau*, cherchez `relativisation`. Lisez la fiche de fond, ouvrez ses relations et distinguez une comparaison d’une réfutation. La [carte des cycles](laboratoire/carte/index.html) montre les filiations. L’[atelier 3D hors ligne](second_cerveau_obsidian/atelier_3d/app/hors-ligne.html) montre aussi des proximités calculées. Deux notes proches peuvent mériter une lecture commune sans que l’une démontre l’autre.

**Comment retrouver un article ?** Dans *Bibliographie*, cherchez `Cook`, un titre, un DOI ou un identifiant `BIB-`. Le filtre *Avec un lien* limite les résultats aux notices qui donnent une URL. Les mentions d’accès reflètent les relevés du carnet. Certains liens ont pu changer, et les versions peuvent différer.

## Contenu de l’édition du 19 décembre 2026

| Collection | Contenu | Pour aller plus loin |
|---|---|---|
| Second cerveau | 641 fiches, 24 concepts, 736 relations typées | [Par mots](memoire/par-mots.md) · [Par liens et questions](memoire/par-sens.md) |
| Laboratoire | 100 cycles dont 99 clos, 1 284 dépôts et 3 252 événements | [Tableau historique](laboratoire/README.md) · [Bilans](laboratoire/08_DECISIONS/SESSION_REPORTS/) |
| Évaluation | 521 affirmations, 555 qualifications et 468 pièces archivées | [Registre](laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md) · [Critères](laboratoire/00_GOVERNANCE/QUALITY_GATES.md) |
| Bibliographie | 8 961 notices, dont 7 245 avec une URL | [Bibliographie complète](memoire/bibliographie.csv) · [Liens cités](memoire/sources.csv) |
| Catalogue | 27 914 entrées documentant les outils et leurs sources | [Présentation](memoire/catalogue-outils.md) · [Catalogue CSV](memoire/catalogue-outils.csv) |
| Réseau | 667 notes, dont 24 concepts et 2 pages de navigation, 200 rapprochements présentés | [Coffre Obsidian](second_cerveau_obsidian/Second%20cerveau%20PNP/) · [Atelier 3D](second_cerveau_obsidian/atelier_3d/app/hors-ligne.html) |
| Archives techniques | Expériences, résultats, sources de formalisation et vérifications | [Expériences](laboratoire/07_EXPERIMENTS/) · [Lean](laboratoire/06_LEAN/) · [Premiers essais](experiences/) |

Les documents historiques comme le [carnet initial](CARNET.md) portent la date et les conventions de leur rédaction. Pour le suivi actuel des 100 cycles, utilisez l’accueil et la carte, reconstruits depuis le registre. Le cycle 81 est resté ouvert à la phase bibliographie.

## Lire les preuves et les limites

Le [protocole](laboratoire/00_GOVERNANCE/RESEARCH_PROTOCOL.md) sépare l’énoncé, la bibliographie, la décomposition, les explorations indépendantes, la confrontation, le calcul, la critique et l’audit. Les [rôles](laboratoire/00_GOVERNANCE/AGENT_ROLES.md) décrivent qui intervient. Les pièces peuvent contenir des propositions abandonnées ou contradictoires. Pour connaître la décision, remontez au bilan du cycle et à la version de l’affirmation.

| Niveau | Portée attribuée par le laboratoire |
|---|---|
| 0 | Intuition consignée |
| 1 | Piste argumentée |
| 2 | Démonstration partielle, obligations restantes explicites |
| 3 | Démonstration mathématique complète sur l’énoncé local, relue en interne |
| 4 | Formalisation vérifiée et adéquation à l’énoncé auditée |

Une dépendance mérite une nouvelle lecture. [C-502](laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-502) cite la version 1 de [C-501](laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-501), passée à la version 2. Ce signal indique un contrôle à refaire. Il ne suffit pas à réfuter l’affirmation.

## Windows, macOS et Linux

| Fonction | Conditions |
|---|---|
| Recherche, fiches, cycles et bibliographie | Navigateur récent, après extraction complète |
| Visualisation 3D précalculée | Navigateur prenant en charge WebGL, accélération graphique disponible |
| Coffre | Ouvrir le dossier `second_cerveau_obsidian/Second cerveau PNP` comme coffre dans Obsidian. Aucun module complémentaire requis pour lire les notes |
| Vérification des registres et reconstruction des index | Python 3.11 ou plus récent avec SQLite FTS5, en UTF-8. Commandes dans le [guide](acces-rapide/README.md) |
| Orchestration historique et expériences | Certains scripts supposent Unix, zsh, des logiciels spécialisés, un compilateur ou un environnement local particulier. L’orchestrateur `conduire.py` utilise `fcntl`. Sous Windows, envisager WSL pour ces scripts. Les appels propres à macOS, dont `open`, restent à adapter |
| Lean | Les anciennes vérifications utilisent une version et une empreinte approuvées. Le binaire de référence macOS ARM n’est pas livré. Un lanceur ou un binaire Windows peut avoir une empreinte différente |

**Ajustements possibles sous Windows.** Extrayez l’archive dans un dossier court. Depuis le dossier qui contient ce README, lancez `py -3 -X utf8 -B acces-rapide/verifier.py` dans PowerShell. Si le lanceur `py` manque, vérifiez la version de `python` puis utilisez cette commande à la place de `py -3`. Fermez les lecteurs SQLite et les fichiers CSV ouverts dans un tableur avant de reconstruire les index. Voir le [dépannage sous Windows](acces-rapide/README.md#dépannage).

Les pages hors ligne ont été testées dans Chrome sur macOS, y compris à 390 pixels de large. Les chemins ont été contrôlés pour les noms réservés Windows et les collisions de casse. Les essais natifs Windows et Linux restent à faire. Les 76 tests du carnet et du laboratoire ont réussi sur macOS avec le binaire Lean de référence. Ces tests vérifient l’outillage. Ils ne rejouent pas toutes les expériences scientifiques.

## Provenance et limites de l’archive

- Le registre [labo.sqlite3](laboratoire/08_DECISIONS/labo.sqlite3) est une reconstruction de diffusion. Les identifiants personnels connus et les traces locales sensibles ont été filtrés. Les empreintes et références affectées ont été recalculées dans cette édition. Elles authentifient la cohérence interne de la copie, sans certifier une identité octet pour octet avec le fonds original.
- La base [mots.sqlite3](memoire/mots.sqlite3) indexe le texte des fiches. Le graphe des questions, concepts et relations est conservé dans [sens.json](memoire/sens.json). Les distances de la carte 3D sont celles de l’instantané, filtré pour le présent corpus. Les vecteurs bruts, modèles et caches locaux restent en dehors du dépôt.
- Les livres, PDF téléchargés, copies brutes d’articles tiers, dossiers réservés à une publication, historiques privés, sauvegardes, exécutables compilés et configurations personnelles sont exclus. Certains renvois dans les journaux historiques désignent donc des fichiers absents. Les tableaux et scripts d’expériences sont des archives qui peuvent conserver des chemins neutralisés, des dépendances ou des erreurs d’origine.
- Les fichiers `PUBLICABLE.md` sont des variantes éditoriales de fiches. Ils ne sont pas comptés une seconde fois. Les extraits et citations appartiennent à leurs sources respectives.

## Réutiliser et contribuer

Les contributions d’origine sont proposées sous [CC0 1.0](LICENSES/CC0-1.0.txt) pour les textes et données et [0BSD](LICENSES/0BSD.txt) pour le code. Les deux autorisent la modification, la redistribution et l’usage commercial sans obligation d’attribuer ces contributions au projet. Les conditions de tiers continuent à s’appliquer, en particulier la [licence MIT de Three.js](second_cerveau_obsidian/atelier_3d/app/vendor/LICENSE-three.txt). Voir [LICENSE](LICENSE).

Pour signaler une erreur, indiquez la fiche ou le numéro du cycle, la version de l’affirmation, la ligne en cause et un témoin vérifiable. Pour ajouter une référence, donnez l’auteur, le titre, la version et un lien de consultation légitime. Conservez les sources et évitez d’ajouter des données personnelles ou des copies d’ouvrages.

Si vous souhaitez citer l’ensemble, utilisez *Atlas P contre NP, édition communautaire du 19 décembre 2026*, puis le numéro de cycle ou le chemin de la fiche et la révision du dépôt consultée.
