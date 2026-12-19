---
aliases:
  - "Les lignes neutres « Fournit » et « Manque » ne trouvent pas de ponts"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-lignes-neutres-fournit-manque-ne-trouvent-pas-de-ponts.md"
---

# Les lignes neutres « Fournit » et « Manque » ne trouvent pas de ponts

Statut — Test gelé avant les données, appliqué le 3 décembre 2026 ; résultat négatif sur le critère qui décide. Lignes retirées des fiches par script, après sauvegarde datée.  
Relevé — 2026-12-03  
Mots-clés — second cerveau, rapprochement, ponts, Fournit, Manque, juge à l'aveugle, plongements, recherche par le sens, évaluation, protocole gelé  
Concepts — verification, transfert, meta

## Questions et réponses

**Des étiquettes « ce que j'apporte » et « ce qui me manque », écrites sans nom de méthode, font-elles se rencontrer des fiches éloignées ?** Pas assez. Sur les 30 meilleures rencontres qu'elles proposent, un juge qui ignorait leur origine en trouve 2 vraiment utiles, contre un seuil fixé d'avance à 30 %. Parmi 15 rencontres tirées au hasard, il n'en trouve aucune.

**Gênent-elles la recherche ordinaire dans le carnet ?** Non. Avec ou sans elles, les questions de référence trouvent les mêmes fiches, aux mêmes rangs à peu de chose près.

**Pourquoi échouent-elles, et que tenter ensuite ?** Écrites sans nom, les lignes deviennent abstraites, et la ressemblance se fait sur des mots creux (« coût », « borne », « critère »). Les deux rencontres utiles nomment au contraire un objet précis. Une version 2 nommerait l'objet mathématique, tairait seulement les noms propres, et ferait trier les candidats par un juge. Elle reste à tester.

## En mots simples

On a collé sur chaque fiche deux étiquettes : ce que la fiche apporte, et ce qui lui manque. L'espoir : qu'une machine rapproche le manque d'une fiche de l'apport d'une autre, et révèle des ponts que personne n'avait vus. Pour éviter qu'elle ne rapproche que des homonymes, on avait interdit les noms de méthodes. Résultat : les étiquettes sont devenues si générales que la machine rapproche des phrases qui se ressemblent dans la forme, pas dans le fond. Un juge, qui ne savait pas d'où venaient les paires, n'a trouvé que deux vrais ponts sur trente.

## Ce qui manquait

- **Familles** — transformation, probabilités
- **Sphère de départ** — information (organisation d'un carnet de recherche)
- **Sphère d'accueil** — information (recherche par les mots et par le sens)
- **Outil** — Un rapprochement par les mots et par le sens entre les lignes « Manque » et les lignes « Fournit », jugé à l'aveugle contre des paires tirées au hasard. — ancrage : « Sur les 30 meilleures rencontres qu'elles proposent, un juge qui ignorait leur origine en trouve 2 vraiment utiles »
- **Hypothèse qui rend l’outil applicable** — Des lignes assez précises pour que deux lignes proches parlent du même objet mathématique. — ancrage : « Les deux rencontres utiles nomment au contraire un objet précis. »
- **Forme d’obstacle levé** — Aucun : le test montre que l'abstraction des lignes empêche le rapprochement d'atteindre le fond, alors que la recherche ordinaire n'en souffre pas. — ancrage : « la ressemblance se fait sur des mots creux »
- **Ce que l’outil ne donne pas** — Une proportion de ponts utiles assez forte pour justifier des lignes sur des milliers de travaux.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

| Test | Mesure | Verdict |
|---|---|---|
| T2, ponts nouveaux (décide) | 30 candidats : 2 forts, 5 attendus, 23 faibles ; 15 leurres : 0, 1, 14 | échoué (seuil 30 % et trois fois les leurres) |
| T1, liens déjà connus | rappel à 10 : 0,279 pour le rapprochement, 0,372 pour la recherche ordinaire | échoué (ne décide pas) |
| T3, gêne de la recherche ordinaire | réussite à 10 : 1,0 avec et sans ; MRR 0,796 avec, 0,787 sans | réussi |
| T4, forme | 0 ligne sur 1 058 avec nom propre, sigle ou sans source | réussi |

Un défaut de mesure a été trouvé et corrigé avant la conclusion : le témoin de T1 comparait des noms de notes du coffre à des noms de fiches et valait 0 par construction. Corrigé, il fait échouer T1 au lieu de le faire passer. Les deux ponts forts (projection d'un bloc sur ses ports pour un test de parité ; descente par revêtement fini et norme) sont inscrits au registre des relations, comme ponts jugés et non démontrés.

## Ce que le carnet savait déjà

La proposition de l'auteur du 2 décembre ([transformations conditionnelles](../../../memoire/proposition-transformations-conditionnelles.md)) et le protocole gelé ([protocole](../../../memoire/evaluation/2026-12-02-fournit-manque-protocole.md)). La skill du second cerveau rapportait 13 ponts forts sur 40 pour les ponts cachés entre fiches entières, sur un autre coffre : c'est le repère qui avait fixé le seuil de 30 %.

## Pièces

[Résultats complets](../../../memoire/evaluation/2026-12-03-fournit-manque-resultats.md) · [Lignes retirées, archivées](../memoire/evaluation/2026-12-03-fournit-manque-lignes-retirees.jsonl) · [Script de retrait](../../../memoire/retirer_fournit_manque.py) · [Rapprochement](../../../memoire/rapprocher_manques.py)

## Suite : le pilote de la version 2 (3 décembre 2026)

Le compromis de nommer l'objet mathématique a été testé sous un protocole gelé avant les données. GPT a réécrit 601 lignes ; un juge à l'aveugle a comparé trois bras. Résultats : version 2, 0 pont fort sur 30 (18 attendus) ; fiches entières sans ligne, 1 sur 30 ; leurres, 0 sur 15. Aucun bras n'atteint le seuil : les lignes sont abandonnées. Nommer l'objet rend le rapprochement précis, mais il retrouve surtout des fiches de la même série. Entre les fiches de ce carnet, les ponts nouveaux sont rares quelle que soit la méthode. La question se rouvrira quand un manque de blocage pourra être confronté à un catalogue d'outils tiré des livres, et non à d'autres fiches ([résultats du pilote](../../../memoire/evaluation/2026-12-03-fm-v2/resultats.md)).

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-lignes-neutres-fournit-manque-ne-trouvent-pas-de-ponts.md`](../../../fiches/2026-12-03-lignes-neutres-fournit-manque-ne-trouvent-pas-de-ponts.md)
