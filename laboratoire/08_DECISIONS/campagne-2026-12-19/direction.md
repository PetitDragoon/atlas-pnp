# Direction et Faucheuse · Première vague du 19 décembre 2026

**Décision initiale.** Garder P contre NP comme question de référence. Aucun cycle nouveau ouvert par cette note. Le dernier cycle constaté est CYC-0098, clos. Les agents sont lancés par l’auteur dans des sessions distinctes. Les retours courts attendus sont des fichiers voisins de cette note. Leur lecture et l’arbitrage ont lieu dans la session de direction à sa reprise.

| Responsable | Périmètre confié | Première décision à prendre | État initial |
|---|---|---|---|
| Direction · axe 1 | Provenance des résultats annoncés | Peut-on citer les trois valeurs comme résultats reproduits ? | Non, pièces non retrouvées |
| [Astra 1](astra-1.md) · axe 2 | Revue documentaire | Quelle revendication possède un contrôle indépendant identifiable ? | Retour attendu dans `retour-astra-1.md` |
| [Astra 2](astra-2.md) · axe 3 | Bornes de circuits à négations limitées | Le mécanisme agit-il sur l’ordre du déficit ou en explique-t-il rigoureusement le plafond ? | Retour attendu dans `retour-astra-2.md` |
| [Astra 3](astra-3.md) · axe 4 | Limites de la simulation monotone | L’objection survit-elle aux témoins faciles et au partage libre ? | Retour attendu dans `retour-astra-3.md` |

## Axe 1 · Avis initial à contre-revoir


Le plan signale trois minima de 3, 5 et 7 pour des tailles de 6, 11 et 16 variables. Il décrit une vérification en mémoire. La recherche de « pivot fixé par triplet », « indications minimales » et de variantes sur les pivots dans les fiches, expériences, énoncés, bilans et registre des affirmations n’a pas identifié de pièce archivée correspondante. Le relevé n’est pas exhaustif. Les lignes sur Naor et Naor des cycles 17 et 22 ne documentent pas ces essais.

**Verdict de direction.** Conserver la mention « signalé par l’auteur, non reproduit ici ». Aucun niveau attribué. Aucun chiffre n’est déclaré faux. Une pièce datée correspondant aux trois cas et sa contre-revue changeraient ce statut. Ne pas confondre ces chiffres avec ceux du §5 de la [fiche des traces](../../../fiches/2026-12-15-traces-decision-et-conflits-de-lecture.md), qui porte sur une autre règle.

La prise en charge des axes 1 et 2 dans cette vague se limite au contrôle documentaire. Les travaux de construction du décodeur SAT et d’accélération algorithmique des contraintes mixtes sont hors mandat. Cette limite d’intervention ne constitue aucun verdict scientifique sur ces pistes.

## Arbitrage à chaque retour

1. **Ordre de relecture initial.** Examiner d’abord l’axe 3 si les deux rapports arrivent ensemble. Le cycle 92 donne déjà une mesure comparable. Une contradiction vérifiable sur un résultat utilisé pour décider passe avant tout le reste, quel que soit l’axe. L’ordre de lecture ne classe pas les transformations par proximité supposée avec P contre NP.
2. **Contradiction.** Relire la version exacte, formuler l’objection la plus forte et tenter de la vérifier sur les pièces. Identifier le quantificateur, le modèle ou le coût concerné. Conserver la réponse de l’auteur. La direction soumet également son propre avis à une contre-revue indépendante organisée par l’auteur du carnet.
3. **Réallocation.** Donner la prochaine priorité au résultat contrôlé qui change une obligation sur le domaine entier ou élimine une hypothèse décisive. En cas d’égalité, choisir le test qui départage les explications concurrentes au moindre coût. Une objection non résolue sur une prémisse impose de revoir cette prémisse avant d’en tirer d’autres conséquences.
4. **Arrêt dès le premier bilan.** Si le reste est inchangé ou inconnu, archiver le résultat local. Aucune relance pour un coefficient, un exemple de plus, un changement de vocabulaire ou une variation de taille. Rouvrir seulement sur une hypothèse nouvelle avec un test susceptible de renverser la décision. Si les deux pistes plafonnent, aucun deuxième cycle par défaut.
5. **Confrontation.** Après dépôt des retours indépendants, comparer les objets effectivement mesurés. Pour 1 et 4, distinguer les quantités annoncées et les certificats de trace. Pour 2 et 3, vérifier si les sources invoquées portent sur le même modèle. Aucune analogie ne compte comme transfert démontré.

À chaque arbitrage, ajouter une ligne datée avec la version de la pièce, l’objection, son issue, le reste avant et après, la décision et sa condition de révision. La question finale est « Si la méthode atteignait sa limite, quelle partie de P contre NP resterait entièrement ouverte ? »


## Ce que le carnet savait déjà

- « négations clique » et « Que préserve une partition ordonnée de CLIQUE avec peu de négations ? » retrouvent en tête la [comparaison du 7 décembre](../../../fiches/2026-12-07-clique-negations-a380-et-kardes.md). Le [bilan 92](../SESSION_REPORTS/CYC-0092.md) distingue un déficit en log log v du déficit constant. Le coefficient 16 n’est pas revendiqué optimal.
- « traces décision » et « Comment une trace justifie-t-elle plusieurs lectures négatives avec partage des fils ? » retrouvent la compilation des permissions et les traces. Fiches retenues et lues en entier, [traces](../../../fiches/2026-12-15-traces-decision-et-conflits-de-lecture.md) et [réutilisation](../../../fiches/2026-12-15-reutilisation-des-fils-et-decision-sat.md). Le contrôle sur 2-SAT et la distinction entre minimaux et décision complète sont déjà présents. Le [texte original sur 3-XOR-SAT, §1.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38.pdf) demande une vérification de la convention d’entrée et de sortie.

Les clés du registre sont Naor 1993 (BIB-04956), Kardeş 2026 (BIB-07947), OpenGoat 2026 (article BIB-07953 et unité BIB-07955) et Göös 2019 (BIB-08025). La vérification du codage de 3-XOR-SAT porte sur le §1.1 du texte original. Elle ne vaut pas audit de sa preuve.

Cette note organise la vague. Elle ne modifie aucun résultat validé.
