# Les cycles étiquetés, leur chemin et l’état extérieur

Les numéros partent de zéro. Le bit 1 signifie A → B. La liaison 0 reste à 1. Le programme lit les couples d’extrémités de `reseau(n)`, construit les deux références puis suit l’unique liaison sortante du désaccord à chaque site. Il démarre chaque composante au plus petit numéro de site encore disponible. Avant chaque inversion, il vérifie que les liaisons forment un cycle simple dirigé dans l’état courant et que la liaison 0 est absente. Après chaque pas, il recompte les entrées de chaque site. Il compare l’état final, bit à bit, à la seconde référence. [Programme](../../../experiences/glace_cycles_reference.py) · [Sortie complète](../RESULTS/CYC-0053-cycles.json)

## Un chemin optimal en période 4

Chaque ligne donne les huit liaisons dans leur ordre dirigé au moment du mouvement. Exécuter les lignes de haut en bas relie les deux états.

| Pas | Liaisons à retourner |
|---:|---|
| 1 | 1, 30, 29, 42, 41, 54, 53, 2 |
| 2 | 18, 17, 46, 45, 58, 57, 6, 5 |
| 3 | 22, 21, 34, 33, 62, 61, 10, 9 |
| 4 | 26, 25, 38, 37, 50, 49, 14, 13 |
| 5 | 65, 118, 117, 106, 105, 94, 93, 66 |
| 6 | 114, 113, 102, 101, 90, 89, 78, 77 |
| 7 | 69, 122, 121, 110, 109, 82, 81, 70 |
| 8 | 73, 126, 125, 98, 97, 86, 85, 74 |
| 9 | 129, 158, 157, 170, 169, 182, 181, 130 |
| 10 | 146, 145, 174, 173, 186, 185, 134, 133 |
| 11 | 150, 149, 162, 161, 190, 189, 138, 137 |
| 12 | 154, 153, 166, 165, 178, 177, 142, 141 |
| 13 | 193, 246, 245, 234, 233, 222, 221, 194 |
| 14 | 242, 241, 230, 229, 218, 217, 206, 205 |
| 15 | 197, 250, 249, 238, 237, 210, 209, 198 |
| 16 | 201, 254, 253, 226, 225, 214, 213, 202 |

Le programme construit aussi l’ensemble des mots binaires complets issus de tous les sous-ensembles de ces lignes. Il trouve **65 536 mots distincts** et vérifie, pour chacun, l’observation et le quota aux 128 sites.

Pour obtenir un mot extérieur, partir de la première référence et retourner le cycle dirigé **4, 71, 68, 135, 132, 199, 196, 7**. Il remonte la colonne (1,0), alternant les types 0 et 3. Le bit 4 passe de 1 à 0 alors que les seize lignes du tableau le laissent à 1. La vérification des quotas réussit et le test d’appartenance aux 65 536 mots échoue.

## Contrôle de la borne inférieure sur le graphe caché entier

Un parcours en largeur à partir de chaque site cherche le plus court retour dirigé à sa racine en excluant la seule liaison observée. Il examine les arcs de tous les types. Le minimum constaté donne la longueur nécessaire au premier mouvement. Les calculs ci-dessous sont des contrôles indépendants de la [preuve pour toute période paire](../../05_PROOFS/DRAFTS/CYC-0053.md).

| Période | Sites | Liaisons | Cycles du chemin | Longueur de chaque pas | Plus court cycle initial caché |
|---:|---:|---:|---:|---:|---:|
| 2 | 16 | 32 | 4 | 4 | 4 |
| 4 | 128 | 256 | 16 | 8 | 8 |
| 6 | 432 | 864 | 36 | 12 | 12 |
| 8 | 1 024 | 2 048 | 64 | 16 | 16 |

Depuis la racine du dépôt, la commande suivante compare le recalcul et le certificat à l’octet près.

```sh
python3 -B experiences/glace_cycles_reference.py | cmp - laboratoire/07_EXPERIMENTS/RESULTS/CYC-0053-cycles.json
```
