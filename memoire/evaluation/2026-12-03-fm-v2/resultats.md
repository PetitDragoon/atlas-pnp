# Résultats · pilote de la version 2 des lignes « Fournit » et « Manque » (3 décembre 2026)

Application du [protocole gelé](../2026-12-03-fournit-manque-v2-protocole.md) (empreinte 588b6059…), avec ses deux précisions écrites avant toute ligne lue.

## Questions et réponses

**Nommer l'objet mathématique dans les lignes fait-il trouver des ponts nouveaux ?** Non. Sur 30 propositions de la version 2, le juge à l'aveugle n'en trouve aucune forte, mais 18 « attendues » : des liens vrais, déjà évidents, le plus souvent entre deux étapes d'une même série.

**Les fiches entières, sans aucune ligne, font-elles mieux ?** À peine : 1 pont fort sur 30, aucun parmi les 15 leurres.

**Que décide la table gelée ?** Aucun bras n'atteint 30 % : on abandonne les lignes, et l'on note la cause et la condition de réexamen.

## Résultats

| Bras | Paires | Fortes | Attendues | Faibles |
|---|---|---|---|---|
| 1 · version 2 (objet nommé) | 30 | 0 (0 %) | 18 | 12 |
| 2 · fiches entières, sans ligne | 30 | 1 (3,3 %) | 11 | 18 |
| 3 · leurres | 15 | 0 | 0 | 15 |

Trois paires appartenaient aux deux premiers bras ; 72 paires ont été jugées. La décision est la troisième ligne de la table : abandonner les lignes. La règle R12 reste suspendue, et la réécriture du carnet n'a pas lieu.

## Le pont fort

**P14** : la fiche openai-math-249 fournit à la fiche openai-math-177 le test qui lui manque. Les tests de parité sur les triangles de 177 ne voient pas un défaut global sur un anneau sans triangle. Le test de 249 fixe les états le long d'un arbre couvrant, puis vérifie la fermeture de chaque cycle fondamental. Le groupe de 249 est aussi un exemple exact du cas que l'expansion de cobord de 177 exclut. Pont inscrit au registre des relations, comme pont jugé et non démontré.

## Ce que le pilote apprend ([Inférence] de la direction)

- **Nommer l'objet rend le rapprochement précis, mais vers le connu.** 18 des 30 paires de la version 2 sont « attendues », contre 5 sur 30 en version 1 et 11 sur 30 pour les fiches entières. L'objet nommé retrouve surtout les fiches voisines de la même série : la précision monte, la nouveauté non.
- **Entre les fiches de ce carnet, les ponts nouveaux sont rares, quelle que soit la méthode.** On en compte 2 sur 30 en version 1, 0 sur 30 en version 2, 1 sur 30 pour les fiches entières et 0 sur 45 parmi les leurres. Le carnet est fait de séries de laboratoire très liées entre elles et de fiches de veille dispersées dans des branches éloignées. Le repère de 13 sur 40, mesuré sur un autre coffre, ne se transporte pas.
- **Le juge est fiable** : aucun leurre n'a été classé fort, dans aucun des deux tests.

## Condition de réexamen

On rouvrira la question quand l'un de ces trois appariements sera possible :
1. un « Manque » de blocage confronté à un catalogue d'outils tirés des livres et des articles (`memoire/catalogue-outils.csv`, aujourd'hui 1 087 outils d'un seul livre), et non à d'autres fiches ;
2. des paires dont la même série du laboratoire est exclue avant le jugement ;
3. un vivier d'au moins plusieurs milliers d'entrées, réparties sur des branches variées.

## Pièces et coût

Pièces : `echantillon.json`, `lignes.jsonl` (601 lignes v2), `defauts.json`, `bras2-fiches-entieres.json`, `paquet-juge.json`, `verdicts.json`, `cle.json`, `relations-au-gel.json`, `lots/`, `journaux/`. Le programme est `memoire/reecrire_lignes_v2.py`.

Coût :
- réécriture : 38 appels de GPT (37 lots et un renvoi), environ 1 h de calcul ; tokens non mesurés ici, à lire dans `journaux/` ;
- juge : environ 320 000 tokens ;
- reste : local.
