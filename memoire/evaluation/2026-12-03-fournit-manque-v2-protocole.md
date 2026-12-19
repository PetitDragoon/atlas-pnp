# Protocole · pilote de la version 2 des lignes « Fournit » et « Manque » (gelé le 3 décembre 2026)

Décision de l'auteur du carnet, le 3 décembre 2026 : « Oui, lance le pilote ». La version 1 a échoué ([résultats](2026-12-03-fournit-manque-resultats.md)). Ce protocole est écrit et gelé avant toute réécriture de ligne. Les règles de décision ne changeront pas après le calcul.

## Questions et réponses

**Que teste le pilote ?** Il teste si des lignes qui nomment l'objet mathématique trouvent des ponts, mieux que le hasard, et mieux que les ponts cachés entre fiches entières, qui n'exigent aucune ligne.

**Comment juge-t-on sans biais ?** Les trois sources de paires sont mélangées. Le juge ne voit que deux fiches, sans ligne, sans score et sans origine. Il dit si l'une comble un manque de l'autre.

## Ce qui change par rapport à la version 1

- **Format.** Une ligne par champ :
  `- **Fournit** — objet : <objet mathématique nommé> ; propriété : <ce qui est garanti> ; cadre : <hypothèses> ; MSC : <code à deux niveaux> — ancrage : « <phrase exacte de la fiche> »`.
  La ligne « Manque » a le même format, avec « propriété : <ce qui est voulu> ». L'objet et la propriété se nomment avec leurs mots mathématiques (« projection existentielle sur les ports », « revêtement fini »). Restent interdits les noms propres, les théorèmes éponymes, les sigles de méthodes et les numéros de cycle. L'ancrage est une phrase exacte de la fiche ; une ligne « Manque » qui n'est écrite nulle part porte `[Inférence]` à la place.
- **Rédacteur.** GPT (`gpt-6.2-astra`, effort très élevé), une autre famille que le juge, sans outils ni accès au disque. Il reçoit le texte des fiches dans sa consigne, et ni les lignes de la version 1 ni les résultats du test.
- **Lignes hors des fiches.** Les lignes de la version 2 sont rangées dans `2026-12-03-fm-v2/lignes.jsonl`, et non dans les fiches.

## Échantillon

- **Fournit** : une ligne pour chacune des 521 fiches qui portaient une ligne « Fournit » en version 1. Ce sont les candidats.
- **Manque** : une ligne pour 80 fiches tirées au hasard parmi les 535 qui portaient une ligne « Manque » en version 1, avec la graine 20261203 (`random.Random(20261203).sample`, sur la liste triée des chemins). Ce sont les requêtes.

## Les trois bras

1. **Version 2** : `rapprocher_manques.py propositions` sur une copie des fiches où seules les lignes de la version 2 sont ajoutées. On exclut les paires présentes dans `memoire/relations.json` au gel de ce protocole, dans les deux sens. On garde les 30 premières paires, au plus 3 par fiche « Manque », par score décroissant.
2. **Ponts cachés** : `ponts_caches.py` de la skill du second cerveau, sur le coffre et l'index par le sens du 3 décembre (sans lignes), avec ses réglages par défaut. On ne garde que les paires dont une fiche est dans l'échantillon des 80, sans relation au registre. On prend les 30 premières par score décroissant, au plus 3 par fiche de l'échantillon.
3. **Leurres** : 15 paires (une fiche de l'échantillon, une fiche du vivier), tirées avec la graine 20261203, sans relation au registre et distinctes des deux autres bras.

Une paire présente dans deux bras n'est jugée qu'une fois et compte pour les deux.

## Juge

- **Qui.** Un contexte Claude Opus neuf, qui ne connaît ni ce protocole ni l'origine des paires. Toutes les paires sont mélangées avec la graine 20261203.
- **Ce qu'il fait.** Pour chaque paire, il lit les deux fiches et la classe :
  - **forte** : l'une comble un manque de l'autre, ou un outil de passage précis se nomme ;
  - **attendue** : le lien est vrai mais déjà évident dans le carnet ;
  - **faible** : rien de plus qu'une ressemblance.
- **Ce qu'il ne voit pas.** Aucune ligne, ni de la version 1 ni de la version 2, n'apparaît dans son paquet. Il juge sur les fiches seules, sans le registre des relations ni ses voisins.

## Règles de décision

Notons F_v2, F_pc et F_l les parts de paires fortes dans chaque bras.

| Constat | Décision |
|---|---|
| F_v2 ≥ 30 %, F_v2 ≥ 3 F_l et F_v2 > F_pc + 10 points | Proposer à l'auteur la réécriture de tout le carnet au format 2 |
| F_pc ≥ 30 %, F_pc ≥ 3 F_l et F_v2 ≤ F_pc + 10 points | Pas de lignes : adopter « ponts cachés puis juge » comme routine du second cerveau |
| Aucun bras n'atteint 30 % et trois fois les leurres | Abandonner les lignes ; noter la cause et la condition de réexamen dans une fiche datée |

Avec 30 paires par bras, l'incertitude sur une part est d'environ ± 9 points : d'où l'écart exigé de 10 points.

## Contrôle de forme (avant le rapprochement, ne décide pas)

Lignes au format, ancrage retrouvé mot pour mot dans la fiche ou marque `[Inférence]` (« Manque » seulement), code MSC présent dans `memoire/msc2020.tsv`, aucun nom propre signalé par `verifier_repasse.noms_propres`. Une ligne défectueuse est renvoyée une fois au rédacteur, puis écartée et comptée.

## Coût prévu

Réécriture : environ 2 millions de tokens GPT (6,4 Mo de fiches). Juge : 75 paires au plus, soit environ 360 000 tokens d'après la mesure du 3 décembre (environ 4 800 par paire). Le reste est local.

## Précision du 3 décembre 2026, avant tout calcul du pilote

Un essai de format sur deux fiches, mis ensuite à la corbeille, a montré que `noms_propres` signale des notations mathématiques (« U_1 », « U_i »). Le contrôle de forme retire donc les formules avant de chercher les noms propres : les passages entre `\(` et `\)` ou entre `$`, et les mots qui contiennent un chiffre, un `_` ou un `^`. Aucune autre règle ne change. Aucune ligne du pilote n'avait été produite à cette date.

## Seconde précision du 3 décembre 2026, avant toute ligne du pilote et avant le juge

Le bras 2 (« ponts cachés ») est vide dans ce coffre. Avec les réglages par défaut, les 39 ponts relient tous une fiche de veille à une note de concept, aucun deux fiches. En abaissant le seuil à 90 %, on n'obtient que 9 paires entre fiches, dont 3 touchent l'échantillon. Les notes de concept relient presque toutes les fiches, et l'outil écarte les paires à voisin commun. Le bras 2 devient donc la méthode déjà employée par l'atelier pour les ponts des blocages : « fiches entières, sans ligne ».

Pour chaque fiche de l'échantillon, sa section « En mots simples » sert de requête à `mots_sens.py -k 20` sur l'index du 3 décembre, qui ne contient aucune ligne. Les candidats sont les autres fiches du vivier, hors relations au gel dans les deux sens. On garde au plus 3 candidats par fiche, puis les 30 meilleures paires par score fusionné décroissant. Une fiche sans section « En mots simples » utilise sa section « Questions et réponses ». Les règles de décision sont inchangées, F_pc désignant désormais la part de ce bras. Aucune ligne de la version 2 n'avait été lue à cette date ; la réécriture tournait sans que ses sorties aient été ouvertes.
