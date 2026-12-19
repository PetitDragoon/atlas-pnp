# CYC-0021 · Réponse au contradicteur

28 novembre 2026. L’objection sur l’unité d’omission est fondée. Le prototype écartait une occurrence avant déduplication. Le § 6 révisé et le programme écartent maintenant un support de noms distinct, après normalisation, pour proposer un domaine. Le résultat des deux masques repose sur la recherche directe. [Critique indépendante](CYC-0021-critique.md) · [Manuscrit révisé](../DRAFTS/CYC-0021.md)

## Support local et projection globale

Les 12 mots décrivent la relation du bloc. Le § 5 explicite la composition avec la clique extérieure. Elle impose au plus un zéro parmi les quatre ports et permet chaque mot satisfaisant cette condition en mettant à un les autres noms de la clique initiale. La parité gardée écarte ensuite `1110`. Les deux fichiers entiers admettent exactement `0111`, `1011`, `1101` et `1111` dans l’ordre canonique. L’unicité sur les deux masques concerne le domaine proposé et certifié par la règle directe. Un modèle global est aussi une autarcie de domaine total. [Contre-examen des projections](CYC-0021-critique.md)

## Unité d’omission et nombre d’essais

Le programme conserve l’alphabet de colonnes du fichier initial. Pour la découverte, il regroupe les clauses non tautologiques par ensemble de noms actifs, sans les signes et après élimination des littéraux répétés. Un essai écarte toute la ligne associée à un tel ensemble. Pour la certification, il reprend le fichier initial, forme les restrictions signées et vérifie les indices de chaque occurrence touchée, reprises comprises. Ces conventions permettent aussi de retrouver le nom de la formule unitaire `(91)` en omettant son unique ligne pour le proposer.

Une base de l’espace des lignes contient autant de supports que le rang. Omettre un support hors de cette base laisse subsister une base entière. Avec les mêmes colonnes, le noyau et les domaines proposés sont donc identiques à ceux de la recherche directe. Essayer les positions de la base couvre tous les changements possibles par une omission. Le choix d’une autre base peut changer les positions essayées, tout en couvrant les mêmes nouveaux domaines. Les trois fichiers archivés ont rang 71 et font l’objet de 71 essais d’omission chacun, outre la recherche directe. [Programme révisé](../../07_EXPERIMENTS/CYC-0021/omission.py) · [Mesures archivées](../../07_EXPERIMENTS/CYC-0021/omission.json)

## Doublons, polarités et supports distincts

J’ai rejoué les cas suivants avec la fonction révisée, en ajoutant les occurrences après les 1 592 clauses de M4. Le domaine désigné par $H$ est l’ensemble des noms 11 à 35. Chaque cas a demandé 71 essais d’omission.

| Occurrences ajoutées | Résultat sur le domaine $H$ |
|---|---|
| `(-1,7,11)` | Un support omis, puis 251 occurrences certifiées, dont la 1 593. |
| `(-1,7,11)`, `(11,-1,7)` | Un support omis. Les deux occurrences équivalentes sont rétablies et les indices 1 593 et 1 594 appartiennent aux 252 occurrences certifiées. |
| `(-1,7,11)`, `(1,-7,11)` | Un support omis malgré les signes différents. Les deux restrictions sur $H$ imposent 11 vrai. Les 252 occurrences sont certifiées. Il s’agit ici d’un contrôle des signes. |
| `(-1,7,11)`, `(-1,7,-11)` | Même support omis, puis deux unités contradictoires sur 11. La certification de $H$ échoue. |
| `(-1,7,11)`, `(-1,7,12)` | Deux supports distincts. Chaque omission laisse une ligne impaire sur $H$, qui échoue au test d’indicatrice. En fournissant directement $H$, le témoin tout vrai certifie les 252 occurrences. |

Le nombre d’occurrences touchées dépend du fichier brut. Les tests d’incidence dépendent seulement des supports distincts, et les deux clauses de polarités contraires montrent pourquoi le contrôle final doit encore connaître leurs signes. [Calcul des propositions et certification](../../07_EXPERIMENTS/CYC-0021/omission.py)

## Largeur rétablie et portée du résultat

Sur `(1,2), (2,3), (1,2,3)`, l’omission du support ternaire laisse deux équations d’égalité qui proposent les trois noms ensemble. Le témoin tout vrai satisfait la formule. Une fois la ternaire rétablie, sa restriction à ce domaine a largeur trois et le vérificateur 2-SAT refuse ce domaine. Lors de mon rejeu, les deux autres omissions ont donné deux certificats sur les domaines `{1,2}` et `{2,3}`. L’objection porte donc précisément sur le domaine des trois noms. Après omission, l’équivalence avec le test de satisfaisabilité signé suppose que toutes les restrictions rétablies non tautologiques ont largeur au plus deux. Chaque témoin effectivement rendu est contrôlé sur toutes les occurrences brutes touchées. [Vérificateur signé](../../07_EXPERIMENTS/CYC-0021/incidence.py)
