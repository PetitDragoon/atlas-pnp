# CYC-0014 · Parité locale, chaîne OU/ET et témoin de refus

Le moteur reçoit les clauses du nœud et la liste de ses variables visibles. Les mesures comparent son verdict au même nœud de l’arbre construit sur les occurrences brutes. L’oracle qui vérifie les essais dispose d’une implémentation DPLL séparée. Ses appels sont exclus du coût de la règle. [Règle figée](../../01_PROBLEM/cycle-0014/regle.md) · [Implémentation](espaces.py)

## Le fichier d’origine à 74 clauses

Le programme relit les 17 variables et les 74 occurrences du DIMACS de CYC-0012, compare les occurrences au générateur, puis donne la liste lue au sélecteur. Empreinte SHA-256 du fichier testé `370f42425ecc3d4bb0c730ac53693c7d814fc21f0792dd3d5bbfc692924c71d8`. Le nœud 117 regroupe les 19 clauses de la chaîne, avec les quatre noms visibles 1 à 4. L’ancienne compilation y refuse. Au plafond automatique de trois fils privés, le balayage visite 35 états, examine quatre tables et essaie 100 affectations locales complètes. Deux groupes sont retenus.

| Fils éliminés | Relation reconnue sur les trois ports |
|---|---|
| 7 et 8 | (x₁ ⊕ x₂ ⊕ x₅ = 0) |
| 9 et 10 | (x₃ ⊕ x₅ ⊕ x₆ = 0) |

La garde est la clause (x₄ ∨ ¬x₆). En éliminant les fils 5 et 6, on obtient « garde vraie ou parité paire des trois données ». DPLL accepte les huit mots de garde vraie et quatre des huit mots de garde fausse. À la racine, le mot vide est admis. [DIMACS d’origine](../CYC-0012/contre-exemple-3-donnees.cnf) · [Rejeu et assertions](chaine.py)

## Allongement et changement de portes

Les tailles sont 3, 4, 5, 8, 16 et 32 données, chacune sous deux présentations. Le second circuit utilise quatre portes NON-ET (NAND) par étage. Pour chacune des 24 formules le nœud, ses feuilles et son bord sont vérifiés, l’ancienne tentative refuse au bloc, la nouvelle donne les deux branches attendues et la racine accepte. Pour les quatre premières tailles, tous les mots du bord sont vérifiés contre DPLL. [Données par présentation](chaine.json)

| Circuit | Instances | Mots du bord testés | Admis | Clauses au bloc, 32 données | Étages reconnus |
|---|---:|---:|---:|---:|---:|
| OU/ET | 12 | 1 248 | 936 | 280 | 31/31 |
| NON-ET | 12 | 1 248 | 936 | 373 | 31/31 |

Sur chacune des deux présentations jusqu’à huit données, le premier circuit passe du refus au succès en faisant passer le plafond de un à deux privés. Pour le second cette transition a lieu de deux à trois. À 32 données en présentation canonique, 33 tables sont essayées dans chaque circuit, pour 825 affectations locales OU/ET et 1 889 NON-ET. La preuve uniforme de succès concerne le montage OU/ET. [Démonstration](../../05_PROOFS/DRAFTS/CYC-0014.md)

## Localisation en aveugle après recâblage

Un essai distinct part de la formule complète de 74 clauses dans les décors signés de la fiche 46. Il assemble deux certificats ternaires et une garde, puis vérifie les noms réellement partagés avec les autres clauses. Le repérage retrouve les 19 indices exacts, les quatre ports, la garde, sa valeur activante et la phase dans 24/24 présentations d’origine et 24/24 présentations recâblées. L’ancien sélecteur orienté en retrouve respectivement 24/24 et 0/24. Sur les 24 décors seuls le nouveau repérage ne propose aucun bloc. Le vérificateur examine 768 mots du bord. La fiche 47 retrouvait déjà ces recâblages en projetant directement le bloc entier sur quatre ports. Ici les certificats sont obtenus étage par étage. [Programme](recablage.py) · [Mesures](recablage.json) · [Méthode à quatre fils](../../../fiches/47-localiser-le-compteur-par-ses-quatre-fils.md)

## 3-CNF adverse

Le DIMACS à trois données comporte 21 variables et 117 clauses. Dans le nœud 195, ses 39 clauses ont les mêmes 12 mots admis sur 16 que le bloc historique. Le détecteur n’évalue aucune table et le secours refuse. Sur les 28 instances de 3 à 16 données, avant et après renommage, on compte 28 refus au bloc et zéro table, pour 4 039 états explorés. À la racine on compte 27 refus et un verdict SAT. Pour les tailles 3 à 8, 2 016 mots ont été comparés à DPLL, dont 1 512 admis. Une recherche séparée d’une affectation de deux privés qui satisfait à elle seule toutes leurs clauses incidentes rétablit les deux branches dans les 28 cas. [Témoin DIMACS](adversaire-3-donnees.cnf) · [Construction et réparation](adversaire.md) · [Mesures](adversaire.json)

## Contrôles indépendants et reproduction

L’énumération exhaustive des sous-ensembles retrouve les 674 mêmes candidats sur 360 petits graphes, sans doublon. La projection par énumération totale avant et après réécriture coïncide sur 1 515 mots couvrant 168 essais. Ceux-ci incluent deux certificats qui se disputent les mêmes clauses, des doublons, des tautologies, une clause vide et des noms binaires longs. Sur six essais le compilateur terminal refuse, tandis que la réécriture conserve le support vérifié. [Contrôles](controles.py)

Depuis la racine du projet, les quatre commandes rejouent les campagnes. Les trois premières produisent les mesures JSON sur la sortie standard. Python et sa bibliothèque standard suffisent.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0014/chaine.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0014/recablage.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0014/adversaire.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0014/controles.py
```
