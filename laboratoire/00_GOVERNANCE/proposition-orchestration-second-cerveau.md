# Proposition · Faire lire le second cerveau avant d’agir

Proposition de la direction, 29 novembre 2026, **appliquée le même jour** à la demande de l’auteur du carnet, qui a demandé de conserver l’atelier 3D. L’index par le sens du point 5 s’ajoute à l’atelier ; sa première construction attend la fin de la compilation en cours.

## Constat

- Le protocole du laboratoire **écrit** dans le second cerveau (fiche datée, `memoire.py indexer`) mais ne demande jamais de le **lire**. La phase 2 vise la bibliographie extérieure.
- Le lanceur `conduire.py` interdit aux explorateurs toute lecture de fichier : ils ne voient que les pièces déposées.
- Le workflow `workflow-agentique` impose bien la recherche par les mots et par le sens avant tout plan, mais il vise les sprints logiciels et PNP n’a pas d’adaptateur : il n’a jamais été chargé.
- La règle des questions-réponses existe dans les faits (`memoire.py` en tire son signal principal, le modèle de fiche de blocage y renvoie) mais n’est écrite dans aucune instruction. 18 fiches sur 527 n’ont pas cette section.
- La commande de recherche par le sens du workflow (`mots_sens.py`) ne trouve pas d’index pour PNP : elle attend un dossier construit par `index_vectoriel.py` (`manifeste.json`, `fragments.jsonl`, `vecteurs.f32`), absent de la machine. L’atelier 3D a ses propres vecteurs, dans un autre format.

## 1. Adaptateur du workflow · nouveau fichier `.claude/workflow-agentique.md`

```markdown
# Adaptateur workflow-agentique — PNP

Autorités : instructions de l’utilisateur, AGENTS.md, laboratoire/00_GOVERNANCE/RESEARCH_PROTOCOL.md. Responsable : l’auteur du carnet.
Circuits : un cycle du laboratoire vaut circuit standard ; une piste visant P contre NP vaut circuit critique ; une correction de fiche vaut circuit court.
Rôles : Research = bibliothécaire (phase 2) ; Planning = direction (carte) ; Execution = explorateurs et démonstrateur ; Review = contradicteur, formalisateur, auditeur.

## Second cerveau (modèle B)
- Source : fiches/ et memoire/ (point d’entrée README.md) — écriture par fiche datée, sans accord préalable.
- Dérivés : coffre second_cerveau_obsidian/Second cerveau PNP, index memoire/par-mots.md et par-sens.md, carte atelier_3d.
- « À jour » : la date de memoire/par-sens.md est postérieure à la dernière fiche modifiée.
- Mots : `python3 -B memoire.py mots "<termes>"`, puis `rg -n "<terme>" fiches/`.
- Sens : `python3 -B memoire.py sens "<question>"` ; `python3 -I ~/.claude/skills/second-cerveau-ia/scripts/mots_sens.py --index ~/.cache/second-cerveau/pnp "<question>" -k 5` dès que l’index existe ; pour les blocages, `second_cerveau_obsidian/atelier_3d/Ponts des blocages.md`.
- Fin de cycle, dans l’ordre : fiche datée avec questions-réponses, relations, `python3 -B memoire.py indexer`, `second_cerveau_obsidian/mettre_a_jour.sh`.

## Droits et interdits
Accès aux dossiers personnels hors du projet interdit. Aucun commit, push ni merge sans demande explicite. Pas de donnée du projet dans une requête externe.

## Remise
Section « Ce que le carnet savait déjà » obligatoire dans tout dépôt de littérature, toute carte et toute synthèse.
```

## 2. AGENTS.md · nouvelle section, après le premier paragraphe

> **Interroger le second cerveau d’abord.** Avant toute synthèse, tout état de l’art, tout choix de piste et toute ouverture de cycle, chercher dans le carnet par les mots et par le sens (commandes dans `.claude/workflow-agentique.md`), formuler deux à quatre questions, lire en entier les fiches retenues. Le livrable porte une section « Ce que le carnet savait déjà » avec les requêtes et ce qu’elles ont rendu. La mémoire d’entraînement d’un modèle ne remplace pas le carnet : pour les résultats de 2026, le carnet fait foi.
>
> **Questions et réponses.** Chaque fiche commence par une section « Questions et réponses » : deux ou trois questions en gras, posées simplement, chacune suivie d’une réponse courte. Cette section est le signal principal de la recherche par le sens.

## 3. Protocole du laboratoire · phase 2, nouvelle rédaction

> **2 · Littérature.** Interroger d’abord le carnet par les mots et par le sens et rendre la section « Ce que le carnet savait déjà ». Chercher ensuite à l’extérieur le théorème antérieur le plus général susceptible de donner la cible. Déposer dans `litterature` les deux parties : ce que le carnet contient, puis la source originale, sa version, ses hypothèses, la traduction dans le modèle du cycle et la déduction ou la première implication non justifiée.

Et en phase 3 : la carte reprend la section du carnet utile aux obligations.

## 4. Lanceur · aucune modification de code

Les explorateurs du lanceur ne peuvent pas interroger le carnet. Ils le reçoivent par les pièces : A par `litterature`, B par `carte`. C reste sur l’énoncé seul, par construction de l’exploration indépendante. Le contradicteur et l’auditeur reçoivent la section par la démonstration et la littérature.

## 5. Index par le sens pour `mots_sens.py`

Construire une fois l’index du coffre, après la fin de la compilation en cours (Ollama et `bge-m3` locaux) :

```bash
python3 -I ~/.claude/skills/second-cerveau-ia/scripts/index_vectoriel.py construire "second_cerveau_obsidian/Second cerveau PNP" --sortie ~/.cache/second-cerveau/pnp
```

L’ajouter ensuite à `mettre_a_jour.sh`. Raison : le 29 novembre, `memoire.py sens` n’a pas retrouvé la fiche 36 pour une question sur deux lois indiscernables, alors que la carte par le sens l’a trouvée.

## 6. Hors du projet, à décider par l’auteur

La description de `workflow-agentique` ne vise que le développement logiciel. L’étendre aux projets de recherche, ou lui faire charger l’adaptateur dès qu’un fichier `.claude/workflow-agentique.md` existe, éviterait qu’il reste inactif ailleurs.
