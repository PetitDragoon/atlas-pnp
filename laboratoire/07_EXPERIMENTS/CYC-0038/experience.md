# CYC-0038 · Découverte et projection mesurées séparément

## Entrée et statut de la copie

Le fichier traité contient les 919 occurrences de CYC-0036, dans le même ordre, suivies de (−13,603) et (13,−603). Les ports publics sont 1 à 12. Le nom 13 est y₁, le premier état XOR, et 603 est sa copie fraîche. Les noms et indices attendus restent dans le générateur et le contrôleur. Les deux fonctions de découverte reçoivent les occurrences brutes relues du DIMACS et la liste publique. Elles ne reçoivent aucun identifiant d’état, de site ni de copie. Le tri et la simplification des clauses interviennent uniquement à la projection. [DIMACS de 921 clauses](cycle-12-copie-etat.cnf) · [Générateur réservé à l’évaluation](instances.py) · [Localiseur et projection de référence](blocs.py)

Le domaine initial de CYC-0036, calculé comme l’union des privés présents dans une binaire, inclut y₁ et 603. Une ternaire XOR touche y₁ et un autre état privé absent de l’union. Le localiseur historique refuse. Dans la variante qui copie plutôt le port x₂, il accepte 579 privés et 873 occurrences. Les deux binaires de copie sont alors incluses à tort dans les indices attribués au bloc. Le nouveau localiseur trouve exactement les 578 privés et 871 occurrences du bloc dans les deux cas. La version signée permute les noms, leurs signes, les occurrences et l’ordre des littéraux. Les listes publiques réordonnées et réorientées sont aussi testées. [Indices, tables et coûts déterministes](couts.json)

## Deux projections sur les mêmes indices

Sur le témoin canonique le bloc occupe les indices bruts 49 à 919 inclus. Les 48 ternaires XOR et les deux binaires de copie restent extérieures. La référence fixe la garde, normalise chaque clause résiduelle de largeur au plus deux, puis appelle directement `supports.projeter` de CYC-0004 sur les privés. Elle évalue la conjonction renvoyée sur les deux autres ports. Pour la garde fausse, la formule de sortie est (−3 ∨ 2) ∧ (−2 ∨ 3). Pour la garde vraie, c’est la conjonction vide. Les deux méthodes interdisent exactement 001 et 010. Elles produisent le même remplacement et le même fichier de 52 occurrences, dont les deux binaires de copie. [Projecteur historique](../CYC-0004/deux_cnf/supports.py) · [Tomographie de CYC-0036](../CYC-0036/interface.py)

| Mesure sur le bloc principal | Garde fausse | Garde vraie | Ensemble |
|---|---:|---:|---:|
| Pivots effectivement balayés, fiche 28 | 578 | 577 | 1 155 |
| Paires de parents résolues | 3 190 | 297 | 3 487 |
| Résolvantes non tautologiques avant déduplication | 2 891 | 4 | 2 895 |
| Clauses examinées dans la boucle des pivots | 254 602 | 167 054 | 421 656 |

Le dernier compteur est obtenu en dehors des chronométrages par traçage de la boucle historique, en ajoutant la taille de la formule à chaque pivot. La découverte fait 1 834 visites de voisins dans le graphe brut, en plus des passages sur les occurrences. La tomographie lit 1 742 occurrences dans ses deux tranches en plus du repérage de la garde, construit 2 906 implications et effectue 5 812 visites de voisins. Ces unités de travail décrivent des boucles différentes. [Recompter les balayages](balayages.py)

## Temps CPU de phase en phase

Chaque fichier est relu pour mesurer l’acquisition. Le nouveau localiseur et le localiseur historique utilisent la même formule et les mêmes ports. Pour les deux projections, le bloc complet est déjà découvert et c’est le **même objet** pour les deux méthodes. La tomographie historique conserve son contrôle de la garde. Les durées comprennent la formation du support sur les ports. La compilation finale, les contrôles d’égalité, la génération et les appels de l’oracle sont hors de ces quatre phases. Cinq rotations modifient l’ordre des opérations, avec contrôle des valeurs après la prise de temps. Les mesures utilisent le temps CPU du processus Python, après import des modules et avec cache disque ordinaire.

| Ports, couples | Présentation de la copie d’état | Lecture DIMACS | Découverte | Projection fiche 28 | Projection tomographique |
|---|---|---:|---:|---:|---:|
| 4, 3 | Canonique | 0,046 ms | 0,036 ms | 0,078 ms | 0,041 ms |
| 8, 129 | Canonique | 0,305 ms | 0,387 ms | 15,098 ms | 0,795 ms |
| 12, 289 | Canonique | 0,589 ms | 0,861 ms | 70,288 ms | 1,772 ms |
| 12, 289 | Signée et mélangée | 0,523 ms | 1,023 ms | 64,909 ms | 2,004 ms |

Le refus historique au dernier format coûte 0,058 ms en canonique et 0,146 ms après mélange. Il ne produit aucun bloc à projeter. Les 1 106 pivots et 2 040 paires de la présentation signée résultent d’un autre ordre numérique d’élimination. Le support est le même dans ses coordonnées transportées. [Rotations et médianes](chronos.json)

## Contrôles de découverte, d’unicité et de décision

Le banc de 46 présentations compare exactement les domaines, les indices bruts et les ports des candidats à l’étiquetage transporté après l’appel. Le localiseur historique a 12 résultats exacts, 12 fusions et 22 refus. Les 46 candidats produits par la nouvelle règle sur ce banc satisfont 368 comparaisons de réglages locaux. Sur les contrôles globaux, 1 216 mots-source et 1 216 comparaisons source/remplacement ont été examinés. Sur les cas sans candidat le mot est évalué en direct. Sur les jumeaux, chaque bloc est remplacé séparément.

Le banc comprend un recâblage d’une occurrence XOR par la copie, un contexte de binaires croissant, un contexte incompatible, une binaire purement publique, deux anneaux interchangeables et un pont qui fusionne les privés. Au maillon retiré, la référence de la fiche 28 admet une septième ligne, 010, et la tomographie signale une tranche déséquilibrée. Le bloc amputé est toujours découvert. L’oracle indépendant énumère tous les mots aux petites tailles, vérifie 32 autres contextes binaires aléatoires et effectue 160 appels CaDiCaL sur les grandes présentations. Un passage exhaustif distinct a décidé les 4 096 mots du fichier de 921 clauses et du résidu de 52. Les décisions concordent sur chaque mot, avec 1 536 OUI et 2 560 NON dans les deux fichiers. [Oracle indépendant](oracle38.py) · [Résultats de l’oracle](oracle.json) · [Banc déterministe](mesures38.py)

## Rejouer depuis la racine du projet

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0038/blocs.py laboratoire/07_EXPERIMENTS/CYC-0038/cycle-12-copie-etat.cnf --ports 1 2 3 4 5 6 7 8 9 10 11 12 --projection fiche28
python3 -B laboratoire/07_EXPERIMENTS/CYC-0038/mesures38.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0038/mesures38.py --lot-copie
python3 -B laboratoire/07_EXPERIMENTS/CYC-0038/balayages.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0038/oracle38.py
```

`mesures38.py --chronos` répète les rotations et remplace le fichier des mesures temporelles locales. Le mode ordinaire de mesures38.py et d’oracle38.py relit et compare les résultats déterministes archivés.
