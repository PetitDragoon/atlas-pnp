# Repasse des fiches existantes : ce qu’on exige d’une fiche

La repasse met les fiches déjà écrites au niveau des [fiches de résolution](modele-fiche-resolution.md) et des [fiches de blocage](modele-fiche-blocage.md), pour que la recherche par le sens et l’atelier des ponts les rapprochent. Elle ne change aucun résultat. Le [vocabulaire des transferts](familles-methodes.md) fixe les mots employés. Le programme [`verifier_repasse.py`](verifier_repasse.py) contrôle les exigences vérifiables par machine.

## Règle numéro 1

On ne sait rien de ce qui est proche ou loin de P contre NP tant que le problème n’est pas résolu. Une repasse n’ajoute aucun jugement de proximité (« utile pour PNP », « éloigné du problème », « plus important que »). On peut dire qu’une fiche sert un cycle quand c’est un fait daté, jamais qu’elle sert plus ou moins le problème.

## Ce qui ne change pas

- Le nom du fichier, donc l’identifiant : `relations.json` et les liens en dépendent.
- Les lignes `Statut`, `Relevé`, `Mots-clés`, `Concepts`. On peut seulement ajouter à `Mots-clés` des termes du vocabulaire des transferts et des termes neutres de la forme de l’obstacle.
- Le corps de la fiche : résultats, formules, citations, contrôles, verdicts. **La repasse ajoute et déplace ; elle ne retire aucune information et ne change aucun résultat.** Un résultat validé ne se modifie que par une nouvelle version auditée (AGENTS.md). Une erreur trouvée en chemin est signalée à la direction, pas corrigée pendant la repasse. La comparaison mot à mot de la fiche avant et après ne doit montrer que des ajouts et des déplacements.
- Le titre, sauf s’il ne contient aucun mot compréhensible hors du laboratoire ; dans ce cas, le signaler plutôt que le changer.

## Exigences pour toutes les fiches

| Code | Exigence | Contrôle |
|---|---|---|
| R1 | Une ligne `Repasse — AAAA-MM-JJ, <auteur>` juste après la ligne `Concepts` | machine |
| R2 | « Questions et réponses » : deux ou trois questions, dans l’ordre 1 blocage, 2 contenu, 3 au choix limite ou usage au laboratoire | machine pour le nombre ; lecture pour les types |
| R3 | La question 1 est posée comme un chercheur bloqué la poserait, avec les mots du problème : aucun nom d’auteur, de méthode, de théorème, de cycle (`CYC-`, `C-123`), de famille ni de vocabulaire propre au laboratoire (« lampes », « cercle signé », « glace » au sens du laboratoire) | machine : échec pour un numéro de cycle ou d’affirmation ; noms propres, sigles et vocabulaire du laboratoire signalés « à relire » |
| R4 | Une ligne de familles, avec une ou deux familles et les sphères tirées du vocabulaire des transferts | machine |
| R5 | Rien de nouveau sans source : toute phrase ajoutée renvoie à une pièce déjà citée dans la fiche, ou porte `[de mémoire]` | lecture |
| R6 | Aucune phrase de proximité au sens de la règle numéro 1 | lecture |
| R7 | Une section « En mots simples » de quatre à six phrases, sans symbole ni nom propre, qui décrit la forme de l’obstacle surmonté ou rencontré, dans le registre du [modèle de blocage](modele-fiche-blocage.md) | machine pour la présence ; lecture pour le registre |
| R9 | Si la fiche porte un champ « Rapport aux barrières » : les trois barrières, chacune avec une valeur permise (`échappe`, `soumis`, `non analysé`, `sans objet`), et une source entre parenthèses pour `échappe` ou `soumis` ; voir le [gabarit](modele-fiche-resolution.md) | machine |
| R8 | Aucune information retirée : chaque phrase de la version d’avant se retrouve dans la version d’après, éventuellement déplacée | comparaison mot à mot par l’évaluation |
| R10 | Ancrage mot pour mot des champs « Outil », « Hypothèse qui rend l’outil applicable », « Forme d’obstacle levé », « Fournit » et « Manque » (voir plus bas) | machine pour la présence de la phrase ; lecture pour son contenu |
| R11 | Aucun identifiant `10.5555/…` (voir « Identifiants bibliographiques ») | machine |
| R12 | **Suspendue le 3 décembre 2026** (lignes retirées le 3 décembre 2026 : le test gelé a échoué sur T2 (2 ponts forts sur 30, seuil 30 %) ; [résultats](evaluation/2026-12-03-fournit-manque-resultats.md), archive des lignes dans `evaluation/2026-12-03-fournit-manque-lignes-retirees.jsonl`). Règle d'origine : une ligne « Fournit » dans toute section « Ce qui a débloqué », une ligne « Manque » après « Ce que l’outil ne donne pas » et dans toute section « Ce qui manquait » ou « Ce qui débloquerait » ; chacune décrite par sa fonction, ancrée ou marquée `[Inférence]` (voir « Fournit et Manque ») | machine pour la présence, l’ancrage ou la marque ; noms propres signalés « à relire » ; lecture pour la fonction |

## Ce qui s’ajoute selon la sorte de fiche

| Sorte | Où la trouver | Ajout demandé |
|---|---|---|
| Famille de prépublications (`fiches/openai-math-*/README.md`) | Sections « Ce que démontre le manuscrit », « Résultat », puis un passage « Fait du laboratoire » | Une section « Ce qui a débloqué » sur le résultat du manuscrit, au minimum : Familles, Sphère de départ, Sphère d’accueil, Outil, Hypothèse qui rend l’outil applicable, Forme d’obstacle levé. Si le manuscrit ne change pas de sphère, la sphère d’accueil est la même que celle de départ. Puis la section « Travaux antérieurs employés » du gabarit, établie d’après la bibliographie du manuscrit (décision de l’auteur du carnet, 2 décembre 2026). |
| Fiche thématique numérotée (`fiches/NN-*.md`) | Section « Résultat » | Si la fiche rapporte un résultat obtenu par une méthode : la même section « Ce qui a débloqué ». Si elle décrit une barrière : une ligne `Familles` dans une section « Ce qui manquait » courte, au format des blocages. |
| Fiche de résultat du laboratoire (`fiches/AAAA-MM-JJ-*.md`) | Section « Résultat » | « Ce qui a débloqué » si le cycle a abouti ; si le cycle s’est arrêté et qu’aucune fiche de blocage n’existe, le signaler à la direction au lieu d’en écrire une pendant la repasse. |
| Veille extérieure (`fiches/veille-*/README.md` et dossiers de dépôts comme `fiches/DominicBreuker-p_versus_np/`) | Sections de résultat ou de lecture | Comme une famille de prépublications : « Ce qui a débloqué » si le travail obtient un résultat par une méthode ; sinon une ligne `Familles` dans « Ce qui manquait » si le travail échoue ou ne conclut pas. |
| Fiche de blocage | Déjà au format | Vérifier R2 et R3 seulement. |
| Fiche de résolution ou de méthode | Déjà au format | Pour une fiche de résolution, ajouter la section « Travaux antérieurs employés » du [gabarit](modele-fiche-resolution.md), décidée le 2 décembre 2026 et reportée par l’auteur du carnet à la repasse par GPT. |

Les deux formats de ligne de familles sont acceptés :

```markdown
- **Familles** — spectral, algébrisation
- Familles : spectral, construction · sphère de départ : … · sphère visée : …
```

Le premier va dans « Ce qui a débloqué », le second dans « Ce qui débloquerait » d’une fiche de blocage.

## Questions-réponses existantes

La plupart des fiches de famille ont deux questions : la première sur le résultat, en termes techniques, la seconde sur l’usage au laboratoire. La repasse :

1. écrit une question de blocage nouvelle et la place en tête ;
2. garde la question technique existante comme question 2 ;
3. garde la question d’usage au laboratoire comme question 3 ;
4. si la fiche avait déjà trois questions ou plus, garde la plus technique en 2 et la question de laboratoire en 3, et déplace les autres, avec leurs réponses intactes, dans une section « Autres questions » en fin de fiche. Rien n’est fusionné ni supprimé.

Le texte des réponses existantes ne change pas. La réponse à la question 1 est nouvelle : deux à quatre phrases tirées du corps de la fiche.

## Contrôles proposés pour la repasse complète

Proposition du 29 novembre 2026, à valider par l’utilisateur avant la repasse par GPT. Elle reprend une pratique du projet sur les maladies rares de pequalnp.com, décrite au point 7 de la [fiche sur son organisation](../fiches/2026-11-29-pequalnp-organisation-du-travail-et-memoire.md).

- **Ancrage mot pour mot.** Les champs « Outil », « Hypothèse qui rend l’outil applicable » et « Forme d’obstacle levé » renvoient chacun à une courte phrase exacte, entre guillemets, prise dans la fiche elle-même, avec sa page ou sa section quand la fiche la donne. On ancre dans la fiche plutôt que dans le manuscrit : aller chercher chaque manuscrit multiplierait le coût, et la fiche cite déjà ses pages.
  **Validé par l’auteur du carnet le 2 décembre 2026 pour la repasse par GPT** (R10). Forme : le champ se termine par ` — ancrage : « <phrase exacte> »`, la phrase étant recopiée telle quelle d’un autre endroit de la fiche, sans la modifier. `verifier_repasse.py` contrôle qu’elle s’y trouve. La phrase d’ancrage doit en outre contenir le fait principal du champ : une phrase exacte mais voisine, qui parle d’autre chose que la reformulation, ne compte pas (contrôle à la lecture ; cas relevé dans la fiche 12 au pilote GPT).
- **Double extraction sur échantillon.** Sur un dixième des fiches, tiré au sort par l’évaluation avec une graine fixe et par sorte, un second extracteur indépendant remplit les mêmes champs sans voir le premier. L’échantillon n’est communiqué qu’après la première passe, pour que celle-ci ignore quelles fiches seront doublées. On mesure l’accord sur les familles et les sphères. En cas de désaccord, un lecteur tranche en revenant au texte.
- **Fidélité de la fiche à sa source, sur le même échantillon.** L’ancrage dans la fiche contrôle seulement que la repasse reste fidèle à la fiche. Sur ce dixième, le second extracteur ancre aussi les mêmes champs dans le manuscrit ou l’article. On en tire un taux de fidélité de la fiche à sa source, qui dira si une relecture plus large des manuscrits se justifie.

## Fournit et Manque

**Suspendu le 3 décembre 2026.** Le test gelé a échoué sur T2 : sur les 30 meilleures propositions, un juge à l'aveugle a trouvé 2 ponts forts, contre un seuil de 30 %. Les lignes ont été retirées des fiches par `memoire/retirer_fournit_manque.py`, après une sauvegarde datée, et `verifier_repasse.py` ne les exige plus. Une version 2, qui nommerait l'objet mathématique, est à tester avant toute réécriture ([résultats et suite](evaluation/2026-12-03-fournit-manque-resultats.md)). Ce qui suit décrit la version 1, pour mémoire.

Décision de l’auteur du carnet, 2 décembre 2026 : « Les inclure, tester après ». Ces deux lignes servent le rapprochement automatique des manques et des fournitures du carnet ([proposition](proposition-transformations-conditionnelles.md)). Un test, gelé avant toute donnée par l’autre session, dira si elles améliorent la recherche ; s’il est négatif, elles seront retirées par script. Elles tiennent donc chacune sur une seule ligne, au format exact ci-dessous.

```markdown
- **Fournit** — <ce que le travail fabrique, décrit par sa fonction> dans <cadre>, sous <hypothèse> — ancrage : « <phrase exacte de la fiche> »
- **Manque** — <ce qui rendrait le problème résoluble, décrit par sa fonction> — ancrage : « <phrase exacte de la fiche> »
```

- **Où.** « Fournit » va dans « Ce qui a débloqué », juste après « Forme d’obstacle levé ». « Manque » va juste après « Ce que l’outil ne donne pas » dans une fiche de résolution, à la fin de « Ce qui débloquerait » dans une fiche de blocage, et à la fin de « Ce qui manquait » dans une fiche de barrière ou de veille qui ne conclut pas. Une fiche de résolution porte les deux : elle fournit un outil et laisse un manque.
- **Par la fonction, pas par le nom.** Les deux lignes emploient les mots de [familles-methodes.md](familles-methodes.md) et des mots neutres, comme la question de blocage : aucun nom de méthode, de théorème, d’auteur ni de cycle. « Une multiplicité qui compte les zéros sur le cube {0,1}ⁿ », et non « une borne de Schwartz–Zippel » ; sinon le rapprochement ne trouverait que des homonymes.
- **Sourcée.** Chaque ligne se termine par un ancrage R10 dont la phrase contient le fait décrit, ou, si le manque n’est écrit nulle part dans la fiche, par la marque `[Inférence]` à la place de l’ancrage.
- **Pas de « Ressemble à »** dans les fiches : ce rapprochement est une inférence de pont, il va dans le registre des outils à fabriquer et dans `relations.json`.
- **Fiches sans ces lignes.** Une fiche qui ne rapporte ni résultat obtenu par une méthode ni manque (contre-audit, organisation du travail, inventaire) n’a ni « Ce qui a débloqué » ni « Ce qui manquait », donc aucune de ces deux lignes.

## Identifiants bibliographiques

Un identifiant n’entre dans une fiche ou dans `memoire/bibliographie.csv` que s’il résout vers le bon travail. Ne jamais écrire un `10.5555/…` comme DOI : c’est un numéro interne de la bibliothèque de l’ACM, que doi.org ne résout pas. Pour un livre, donner l’ISBN ; pour un acte de conférence, le DOI de l’éditeur des actes. Au pilote GPT du 2 décembre 2026, trois faux DOI de ce type ont été remplacés après vérification sur Crossref.

## Indépendance de l’évaluation

L’auteur d’une repasse ne lit pas les jeux de questions de [`evaluation/`](evaluation/) qui servent à mesurer la recherche. Sinon, les fiches seraient écrites pour réussir le test.

Il ne lit rien hors du dossier du projet et des sources en ligne citées par les fiches : ni `/private/tmp`, ni l’espace de travail d’une autre session, ni le dossier Médias. Le pilote GPT du 2 décembre 2026 a lu un texte d’article dans l’espace temporaire d’une autre session ; la consigne est explicite depuis.

## Après une repasse

```sh
python3 -B memoire/verifier_repasse.py <fiche> [<fiche> …]
python3 -B memoire.py indexer
```

Le coffre et l’atelier se régénèrent par `second_cerveau_obsidian/mettre_a_jour.sh`, une fois par lot.
