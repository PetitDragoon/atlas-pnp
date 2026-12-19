# Résultats · les lignes « Fournit » et « Manque » servent-elles ? (3 décembre 2026)

Application du [protocole gelé le 2 décembre](2026-12-02-fournit-manque-protocole.md), avec sa précision du 3 décembre (registre au gel). Lignes mesurées : 522 « Fournit » et 536 « Manque » dans 542 fiches, après la repasse complète.

## Questions et réponses

**Les lignes « Fournit » et « Manque » trouvent-elles des ponts nouveaux ?** Pas au seuil fixé. Sur les 30 meilleures propositions du rapprochement ciblé, un juge à l'aveugle en trouve 2 fortes (7 %), contre un seuil de 30 %. Les leurres en ont 0 sur 15. Il y a un signal, mais très faible.

**Gênent-elles la recherche ordinaire ?** Non. Avec ou sans elles, la série a garde la même réussite à 10, et le MRR monte légèrement avec elles.

**Que décide la table du protocole ?** T2 échoue : un script retire les lignes, après une sauvegarde datée, et la mémoire des échecs note la cause et les conditions de réexamen. L'exécution attend l'accord de l'auteur.

## Résultats

| Test | Mesure | Règle | Résultat |
|---|---|---|---|
| T1 · liens connus (43 paires évaluées sur 46) | rappel à 10 : rapprochement ciblé 0,279 ; témoin 0,372 | ciblé ≥ témoin + 0,10 | **échoué** (non décisif) |
| T2 · liens nouveaux (30 candidats, 15 leurres, juge Opus à l'aveugle) | candidats : 2 fortes, 5 attendues, 23 faibles ; leurres : 0 forte, 1 attendue, 14 faibles | ≥ 30 % de fortes et ≥ 3 fois les leurres | **échoué** (6,7 %) |
| T3 · recherche ordinaire, série a (9 questions) | réussite à 10 : 1,0 avec et sans ; MRR : 0,796 avec, 0,787 sans | aucune baisse > 0,05 | **réussi** |
| T4 · forme | 0 ligne sur 1 058 avec nom propre ou sigle ; 0 sans ancrage ni [Inférence] | < 10 % signalées | **réussi** |

**Décision selon la table** : T2 échoué, donc retrait des lignes par script, après sauvegarde datée, et entrée dans la mémoire des échecs. T1 ne décide pas ; T4 ne corrige que la consigne.

## Défaut de mesure corrigé (T1)

Au premier calcul, le témoin valait 0,0. La cause : `mots_sens.py` rend des notes du coffre préfixées par leur dossier (« 2 - Constatations du laboratoire/x.md »), que `rapprocher_manques.py rappel` comparait telles quelles aux identifiants de fiches (« x »). Aucune note ne pouvait coïncider. Correctif : fonction `fiche_de_note` dans `memoire/rapprocher_manques.py`, qui ramène une note à son identifiant de fiche. Aucune règle de décision n'a changé. Le premier calcul aurait fait passer T1 à tort (0,279 contre 0,0) ; le calcul corrigé le fait échouer. Le rapprochement ciblé n'était pas touché par ce défaut.

## Les deux ponts forts (à garder quelle que soit la suite)

- **J21** : la fiche « parité, deux clauses impliquées » manque d'un test de parité insensible à l'ajout de clauses impliquées. La fiche 63 le fournit : tester la parité sur la projection existentielle du bloc sur ses ports, qui ne dépend que des solutions.
- **J28** : la fiche openai-math-036 manque du passage de la classe numérique à une puissance du fibré. La fiche openai-math-068 fournit la descente par revêtement fini et la norme, une fois la monodromie finie. Réserve du juge : 068 ne l'établit que pour −K_X avec une métrique semi-positive ; la finitude reste à vérifier pour le fibré adjoint de 036.

Le juge n'a classé qu'un leurre (J12) comme « attendu », et aucun comme fort.

## Lecture des faibles ([Inférence] de la direction)

La plupart des 23 paires faibles relient une fiche de la veille OpenAI à une fiche sans rapport, par des mots génériques (« coût », « codage », « critère », « borne »). La consigne de neutralité, qui interdit noms de méthodes et sigles, rend les lignes abstraites. La similarité par le sens se trouve alors sur la forme de la phrase plutôt que sur l'objet mathématique. Les deux ponts forts relient au contraire des fiches dont les lignes nomment un objet précis (projection sur les ports, revêtement fini).

## Pièces

`2026-12-03-fournit-manque-t1.json` (calcul corrigé), `-t2-propositions.json`, `-t2-paquet-juge.json` (ce que le juge a reçu), `-t2-verdicts.json`, `-t2-cle.json` (origine des paires, ouverte après les verdicts), `-t3.json`. Index : officiel `~/.cache/second-cerveau/pnp` reconstruit le 3 décembre (9 368 fragments) ; témoin sans lignes reconstruit dans le dossier de travail de la session (9 004 fragments, 1 058 lignes retirées).

## Coût mesuré

Juge à l'aveugle : environ 214 000 tokens. Index : environ 9 minutes de plongements locaux. Calculs T1, T3, T4 : quelques minutes, sans modèle de langage.
