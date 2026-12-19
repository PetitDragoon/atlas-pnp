# Protocole · les lignes « Fournit » et « Manque » servent-elles ? (gelé le 2 décembre 2026)

Décision de l'auteur du carnet, le 2 décembre 2026 au soir : la repasse complète écrit les deux lignes, et on les teste après. Si le test est négatif, un script les retire. Ce protocole est écrit et gelé **avant** que la repasse produise une seule ligne. Les règles de décision ne changeront pas après le calcul. L'auteur de la repasse ne lit pas ce dossier (`memoire/repasse-des-fiches.md`, « Indépendance de l'évaluation »).

## Questions et réponses

**Comment savoir si les lignes « Fournit » et « Manque » servent à quelque chose ?** On fait quatre tests. Retrouvent-elles des liens que le carnet connaît déjà ? Proposent-elles des liens nouveaux qu'un juge à l'aveugle trouve solides ? Gênent-elles la recherche ordinaire ? Sont-elles écrites sans nom de méthode ? Les règles de décision sont fixées ici, avant les données.

**Que se passe-t-il si le test est négatif ?** Si les propositions nouvelles ne valent pas mieux que des paires tirées au hasard, un script retire les lignes. Si elles sont utiles mais gênent la recherche ordinaire, on les garde dans les fiches et l'index de recherche les ignore.

## Ce qu'on compare

- **Rapprochement ciblé** (à écrire par la direction après la repasse, sans regarder les résultats des tests) : chaque ligne « Manque » sert de requête. Les candidats sont les lignes « Fournit » des autres fiches. La recherche se fait par les mots et par le sens, avec la même fusion des rangs que `mots_sens.py` et le même modèle `bge-m3`. On garde les 10 premiers.
- **Témoin** : la même ligne « Manque » sert de requête à `mots_sens.py -k 10` sur les fiches entières, c'est-à-dire la recherche actuelle, sans les lignes « Fournit ».

## T1 · Liens connus (contrôle de bon fonctionnement)

- **Vérité terrain** : les 46 relations de type « résout » du registre au 2 décembre 2026. La fiche A obtient ce qui manquait à la fiche B. La liste est gelée dans [`2026-12-02-fournit-manque-paires-connues.json`](2026-12-02-fournit-manque-paires-connues.json), avec l'empreinte de `relations.json`.
- **Paires évaluées** : celles dont B porte une ligne « Manque » et A une ligne « Fournit » après la repasse. Leur nombre est publié avant le calcul.
- **Mesure** : rappel à 10, c'est-à-dire la part des paires où A figure parmi les 10 premiers candidats pour la ligne « Manque » de B. On la mesure pour le rapprochement ciblé et pour le témoin.
- **Règle** : T1 est réussi si le rappel à 10 du rapprochement ciblé dépasse d'au moins 10 points celui du témoin. Avec moins de 20 paires évaluées, le résultat est seulement indicatif.
- **Limite connue d'avance** : beaucoup de ces paires sont des suites de cycles. La fiche A cite souvent B, et le rédacteur de la repasse a pu reprendre les mots de B. T1 surestime donc la capacité à trouver des liens nouveaux. C'est un contrôle de bon fonctionnement, pas la mesure de la valeur.

## T2 · Liens nouveaux (le test qui décide)

- **Candidats** : les 30 premières paires (Manque, Fournit) du rapprochement ciblé, toutes fiches confondues, qui ne figurent pas déjà dans `relations.json`. Au plus 3 paires par fiche « Manque », pour la variété.
- **Leurres** : 15 paires tirées au hasard entre une ligne « Manque » et une ligne « Fournit » de fiches différentes, avec la graine 20261202.
- **Juge** : un contexte Claude Opus neuf. Le juge vient d'une autre famille que le rédacteur des lignes (GPT) et ne connaît ni ce protocole ni l'origine des paires. Les 45 paires sont mélangées. Pour chacune, il lit les deux fiches, puis classe la paire :
  - **forte** : la fourniture comble le manque, ou un outil de passage précis se nomme ;
  - **attendue** : le lien est vrai mais déjà évident dans le carnet ;
  - **faible** : les mots se ressemblent, le contenu non.
- **Règle** : T2 est réussi si au moins 30 % des 30 candidats sont jugés « forts » et si cette part dépasse au moins trois fois celle des leurres. Repère : 13 ponts forts sur 40 (32 %) pour les ponts cachés de la skill second-cerveau-ia, mesurés sur un autre coffre.

## T3 · Pas de gêne pour la recherche ordinaire

- **Mesure** : les questions de la série a, avec leurs fiches attendues, passent par `mots_sens.py -k 10` sur deux index. L'un est construit sur les fiches après la repasse, l'autre sur une copie dont un script retire les seules lignes « Fournit » et « Manque ». On compare la réussite à 10 et le MRR.
- **Règle** : T3 est réussi si aucune des deux mesures ne baisse de plus de 0,05 avec les lignes.
- La série b entrera dans T3 quand son jugement à l'aveugle sera fait.

## T4 · Forme

`verifier_repasse.py` compte les lignes qui contiennent un nom propre, un sigle ou un nom de méthode, alors qu'elles devraient décrire une fonction en mots neutres (garde-fou de l'« Avis de l'autre session »). Il compte aussi les lignes sans ancrage ni marque `[Inférence]`. **Règle** : T4 est réussi si moins de 10 % des lignes sont signalées. Sinon, la consigne est corrigée avant tout nouveau lot.

## Décision

| T2 | T3 | Décision |
|---|---|---|
| réussi | réussi | On garde les lignes. On écrit le registre des outils à fabriquer et les verbes « fournit à » et « demande l'outil », avec l'accord de l'auteur. |
| réussi | échoué | On garde les lignes dans les fiches. L'index de recherche ordinaire les ignore, et elles ne servent qu'au rapprochement ciblé. |
| échoué | — | Un script retire les lignes, après une sauvegarde datée. La mémoire des échecs note la cause et les conditions de réexamen. |

T1 ne décide pas : un échec de T1 avec un T2 réussi demande seulement une lecture des paires manquées. T4 corrige la consigne, il ne décide pas du sort des lignes.

## Coût prévu

T1, T3 et T4 sont des calculs locaux, sans modèle de langage. Les plongements tournent sur Ollama. T2 demande un contexte Opus, soit 130 000 à 180 000 tokens d'après les mesures du carnet. Le rapprochement ciblé est un script.

## Précision du 3 décembre 2026, avant tout calcul

Le 3 décembre 2026, l'autre session a ajouté 7 relations à `memoire/relations.json` (409 → 416) après la lecture des ponts de l'atelier. Plusieurs viennent justement d'une ligne « Manque » rapprochée d'une fiche qui fournit l'outil. Pour que T2 ne soit pas privé de ses meilleurs candidats, « ne figurent pas déjà dans `relations.json` » s'entend du registre **au gel du protocole**. Celui-ci est reconstitué dans [`2026-12-02-relations-au-gel.json`](2026-12-02-relations-au-gel.json) : ce sont les 409 premières relations du registre actuel. Les 7 nouvelles ont été ajoutées à la fin, et les paires « résout » de ce préfixe sont identiques à celles du fichier des paires connues. Les 7 relations ajoutées comptent comme des liens nouveaux, au même titre que ceux du rapprochement. Aucune autre règle ne change. Aucune mesure de T1 à T4 n'a été faite à cette date.
