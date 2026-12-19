# CYC-0075 · Rejeu indépendant du certificat de mobilité

Le 29 novembre 2026, le DIMACS et la trace LRAT établissent qu’en période six chaque orientation admissible possède un cycle dirigé caché de longueur au plus douze. L’orientation P atteint douze. La conclusion porte sur le premier mouvement de chaque orientation. [Énoncé](../../01_PROBLEM/cycle-0075/spec.md) · [Démonstration examinée](../../05_PROOFS/DRAFTS/CYC-0075.md)

| Pièce examinée | SHA-256 |
|---|---|
| Énoncé | `6db187f421a03a767adca74bf8401d3c1fba76b085944216c134b5ec45716746` |
| Démonstration | `2cd66e4b349bb85a8b9fb338b3c96e95a934117aae26d17bbd39333a743ce5b1` |
| DIMACS, 864 variables et 115 171 clauses | `16f94f46a1356a0fbd8f20450dca19c2239d3dff3c8e1978108f3968a0d54f2c` |
| Trace LRAT | `243ac71992e601a7290c1c9846a3403460d53e7e717dd9f6ebd72e342409e075` |

## Des clauses aux mouvements

Le vérificateur relit le fichier DIMACS et les extrémités étiquetées de `reseau(6)`. Il contrôle la clause unitaire de lecture puis, pour chacun des 432 sites, évalue les huit clauses de quota sur les seize affectations de ses quatre liaisons. Les affectations acceptées ont toutes exactement deux bits vrais, et toutes celles qui ont deux bits vrais sont acceptées. Ce contrôle inclut la liaison 0 à ses deux extrémités. [Vérificateur du DIMACS](verifier_dimacs.py)

Pour chaque clause suivante, le vérificateur oriente ses liaisons de manière à rendre faux chacun de ses littéraux. Chaque sommet rencontré possède une entrée et une sortie dans ces arcs. Partant d’un sommet et suivant les sorties, le vérificateur revient au départ après avoir visité autant de sommets distincts que de littéraux. La liaison 0 est absente. Ce test utilise les arcs obtenus, indépendamment de l’ordre des littéraux dans le fichier. Chaque support apparaît exactement deux fois et les deux ensembles de signes sont complémentaires. Les deux clauses correspondent donc exactement aux deux sens du retournement de ce cycle simple caché.

Un second comptage part du plus petit site d’un cycle de longueur paire `2k`. Le site opposé le découpe en deux chemins simples de longueur `k`, sans sommet intérieur commun. Réciproquement, toute paire non ordonnée de tels chemins, dont tous les autres sites sont supérieurs au départ, détermine exactement un cycle. Le programme compte ces paires pour `k` de 2 à 6 après retrait de la liaison 0. La bipartition exclut les longueurs impaires, et l’absence de liaisons parallèles exclut deux arcs distincts de retour immédiat. Le nombre de supports validés dans le DIMACS coïncide ainsi à chaque longueur avec le nombre total de cycles simples cachés.

| Longueur | Cycles simples cachés | Dirigés dans P |
|---:|---:|---:|
| 4 | 0 | 0 |
| 6 | 858 | 0 |
| 8 | 1 284 | 0 |
| 10 | 10 248 | 0 |
| 12 | 43 467 | 781 |

La dernière colonne résulte de l’évaluation directe des clauses sur P, où les types 0 et 1 sont orientés de A vers B. Le vérificateur contrôle aussi ses quotas. Le comptage complet redonne donc douze pour le plus court mouvement de P.

## De la trace LRAT à la clause vide

Le contrôleur C++ de CYC-0071 a été compilé dans une copie temporaire avec les seules substitutions `256 → 864` et `257 → 865`, pour le domaine des variables et la taille du tableau indexé par variable. Cette implémentation lit la CNF et suit les identifiants de prémisses encore actives. Pour chaque clause ajoutée, il faut que la négation de ses littéraux, puis les propagations unitaires indiquées, conduisent à un conflit. **313 969 ajouts RUP vérifiés** conduisent à la clause vide. Une affectation admissible dépourvue de mouvement satisferait les clauses de quota, de lecture et de blocage. La clause vide en exclut l’existence. [Contrôleur C++](../CYC-0071/verifier_rup.cpp)

Deux contrôles négatifs ont été exécutés séparément. Dans une copie du DIMACS, inverser le premier signe de la première clause de cycle a produit deux sorties au même sommet et le contrôle s’est arrêté. Remplacer la trace par la seule proposition de clause vide avec la prémisse `(1)` a été rejeté pour absence de contradiction.

## Reproduction

Depuis la racine du projet, avec le CaDiCaL fourni sur macOS arm64 et un compilateur C++17, les commandes suivantes régénèrent les pièces dans un répertoire temporaire. Le code de sortie 20 de CaDiCaL signifie que la formule est insatisfiable.

```sh
dossier=$(mktemp -d)
serie=laboratoire/07_EXPERIMENTS/CYC-0075
python3 -B "$serie/mobilite.py" --cnf "$dossier/mobilite.cnf"
python3 -B "$serie/verifier_dimacs.py" "$dossier/mobilite.cnf"
.outils/lean-4.24.0-darwin_aarch64/bin/cadical -q --lrat --no-binary \
  "$dossier/mobilite.cnf" "$dossier/mobilite.lrat" || test "$?" -eq 20
sed -e 's/256/864/g' -e 's/257/865/g' \
  laboratoire/07_EXPERIMENTS/CYC-0071/verifier_rup.cpp > "$dossier/verifier_rup.cpp"
c++ -std=c++17 -O2 "$dossier/verifier_rup.cpp" -o "$dossier/verifier_rup"
"$dossier/verifier_rup" "$dossier/mobilite.cnf" "$dossier/mobilite.lrat"
```
