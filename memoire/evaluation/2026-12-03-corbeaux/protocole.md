# Protocole · test des corbeaux : les manques des blocages face au catalogue des outils (gelé le 3 décembre 2026)

Décision de l'auteur du carnet, le 3 décembre 2026 : « Oui, lance les corbeaux ». Ce test est le volet 3 de la Mission Floki. Il remplit la première condition de réexamen du test « Fournit / Manque » : confronter un manque de blocage à un catalogue d'outils tirés des livres, et non à d'autres fiches ([résultats du pilote v2](../2026-12-03-fm-v2/resultats.md)). Ce protocole est écrit et gelé avant la lecture des manques et avant toute recherche dans le catalogue. Les règles de décision ne changeront pas après le calcul.

## Questions et réponses

**Que teste-t-on ?** On teste si le catalogue de 27 914 outils, tirés de 41 sources, contient pour certains blocages un outil qui fournit une étape précise de l'ingrédient manquant. On mesure aussi si ce résultat bat le hasard et le simple classement automatique.

**Comment éviter de se convaincre soi-même ?** Les rôles sont séparés : un rédacteur écrit les manques sans voir le catalogue, un trieur choisit les candidats, et un juge d'une autre famille (GPT) note sans connaître l'origine des paires. Des leurres tirés au hasard sont mêlés aux candidats.

## Les manques (requêtes)

- **Rédacteur** : un contexte Claude Opus neuf. Il lit les neuf fiches de blocage, la grille (`laboratoire/02_LITERATURE/schema-transportable/GRILLE.md`) et la confrontation aux blocages de la grammaire version 2. Il ne lit ni le catalogue ni ce dossier.
- **Ce qu'il écrit pour chaque blocage** : le manque, une requête de deux ou trois phrases, des mots-clés en anglais et en français, un test de reconnaissance, et un ancrage dans la fiche. Le tout va dans `manques.json`.
- **Ce qui lui est interdit** : glisser un outil candidat dans le manque.
- **Après le gel** : les manques sont copiés dans ce dossier sans retouche. Un manque infidèle à sa fiche peut être renvoyé une fois au rédacteur, avant la recherche, avec la raison notée ici.

## Recherche

`python3 -I memoire/catalogue/corbeaux.py chercher manques.json candidats.json --k 80`, sur le catalogue fusionné du 3 décembre 2026 (27 914 lignes, sauvegarde datée avant tout changement) :
- **Index par le sens** : bge-m3 en local, normalisé, sur le texte « Outil. Énoncé. Fournit. Hypothèses. Cadre ».
- **Index par les mots** : BM25 sur la requête et les mots-clés.
- **Fusion** : par les rangs (RRF, k = 60). On garde les 80 premiers candidats par blocage.

## Les trois bras

1. **Triés (T)** : un contexte Claude Opus neuf, distinct du rédacteur et du juge, reçoit pour chaque blocage le manque et ses 80 candidats, sans scores. Il choisit **au plus 4** outils qui pourraient fournir une étape de l'ingrédient, et en donne la raison en une phrase. Zéro est permis. Il ne lit pas le carnet au-delà de la fiche du blocage.
2. **Rang brut (R)** : les 4 premiers candidats de la fusion, sans tri.
3. **Leurres (L)** : 2 outils par blocage, tirés au hasard dans tout le catalogue (`random.Random(20261203)`, dans l'ordre des blocages), distincts des bras T et R.

Une paire présente dans T et R n'est jugée qu'une fois et compte pour les deux bras. Au plus 90 paires.

## Juge

- **Qui** : GPT (`gpt-6.2-astra`, effort de raisonnement maximal), sans outils ni accès au disque (codex en lecture seule, entrée standard). C'est une autre famille que le trieur.
- **Ce qu'il voit** : pour chaque blocage, le manque et le test de reconnaissance, puis la liste mélangée de ses paires (graine 20261203). Chaque outil est présenté sous un code neutre, avec Outil, Type, Énoncé, Fournit, Hypothèses, Cadre, Source et Page.
- **Ce qu'il ne voit pas** : le bras d'origine, les scores, les rangs et les raisons du trieur.
- **Classement** :
  - **fort** : l'outil, tel qu'il est énoncé, fournit une étape précise vers l'ingrédient. Le juge doit écrire la traduction (quel objet du blocage joue quel rôle dans l'outil) et le lemme qui resterait à démontrer. Sans traduction écrite, la paire n'est pas forte.
  - **attendu** : l'outil touche le sujet et il est vrai, mais il n'apporte rien de précis au-delà de ce que dit le manque.
  - **faible** : ressemblance de mots ou de thème seulement.
- **Coût prévu** : neuf appels, environ 40 000 tokens en entrée chacun.

## Contrôle après jugement (ne change aucun verdict du juge)

- **Déjà connu.** Pour chaque paire forte, la direction cherche le nom de l'outil et la clé de sa source dans la fiche du blocage et dans la section de la grammaire version 2 consacrée à ce blocage. Si on les y trouve, la paire est comptée « forte, déjà connue ». Elle reste dans le rapport mais ne compte pas comme corbeau.
- **Lecture sur la page.** Pour chaque paire forte restante, un relecteur Claude neuf lit la page de la source, rendue en image. Il vérifie que l'outil y est énoncé comme le dit la ligne du catalogue. Une ligne infidèle à sa page fait tomber la paire, et la cause est notée.

On appelle **corbeau** une paire forte, non déjà connue, confirmée sur la page.

## Règles de décision

Notons F_T, F_R et F_L les parts de paires fortes (avant les contrôles) dans chaque bras, et B le nombre de blocages qui ont au moins un corbeau venu du bras T.

| Constat | Décision |
|---|---|
| B ≥ 3, F_T ≥ 3 F_L et au plus 1 leurre fort | Le catalogue rapporte des corbeaux. Chaque corbeau est proposé à l'auteur comme piste possible (`pilotage.py piste --methode-de`, s'il l'accepte). Le test est répété sur les manques qui restent après le prochain cycle. |
| B = 1 ou 2, avec les deux autres conditions | Corbeaux isolés. Chacun est proposé à l'auteur, mais la méthode n'est pas généralisée. On note les blocages sans corbeau. |
| B = 0, ou F_T < 3 F_L, ou au moins 2 leurres forts | Pas de corbeau. On écrit une fiche datée avec la cause (liste fermée de `labo.py`), l'ingrédient qui manque au test lui-même, et la condition de réexamen. On ajoute aux lectures nécessaires les branches à cataloguer en priorité. |

Lecture complémentaire, qui ne décide pas : si F_R ≥ F_T − 10 points, le tri n'ajoute rien au classement automatique. Avec 36 paires au plus par bras, l'incertitude sur une part est d'environ ± 8 points.

## Ce que le test ne dit pas

Un corbeau n'est pas une preuve. Il signale un outil dont l'emploi reste à démontrer, et une transformation qui reste à essayer dans un cycle. Un échec ne dit pas que l'ingrédient n'existe pas en mathématiques. Il dit seulement que ces 41 sources, décrites ainsi, ne le livrent pas à cette méthode. On ne classe aucun blocage par sa proximité supposée avec P contre NP.

## Pièces prévues

`manques.json`, `candidats.json`, `tri.json`, `paquet-juge/`, `cle.json` (origine des paires, écrite avant le juge et non transmise), `verdicts.json`, `controles.json`, `resultats.md`, `journaux/`.
