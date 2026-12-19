# CYC-0045 · Déductions de largeur quatre sur clauses anonymisées

Le cas NON de départ instancie la scission du §3.4 de DeJesse, Lyudovyk et Pai sur les seize clauses signées de quatre variables. Le fichier a 32 clauses et 20 variables. Retirer la première clause, `19 15 -8`, donne le cas OUI. Les variables vraies sont 2, 4, 5, 6, 8 et 10. Le vérificateur évalue les 31 clauses. Chacun des 32 retraits a aussi été contrôlé. Sur le cycle à trois arêtes, un second couple vérifié contient 204 puis 203 clauses. Son modèle a été trouvé par recherche générique en 502 nœuds. [Témoins DIMACS, modèles et réfutations](temoins/)

## De la CNF à la preuve

Le générateur permute les variables, les clauses et les littéraux et complémente indépendamment les variables. Le solveur reçoit uniquement les triples relus dans le fichier DIMACS. Il construit l’index des occurrences et lit les signes des cellules. Ces comptes comprennent donc la découverte de tous les appariements, même dans le mode sélectif. Le coût moyen sur les noms entiers en mémoire est linéaire avec des tables de hachage. Un tri comparatif des occurrences suivi d’un classement compact des noms fournirait une variante déterministe en O(k log k) comparaisons. Le générateur, le solveur et le vérificateur sont dans trois modules distincts. [Générateur](instances.py) · [Solveur](solveur.py) · [Vérificateur indépendant](verifier.py)

| Entrée | Occurrences lues | Clauses à quatre utilisées, systématique / sélectif | Résolutions dans la preuve, systématique / sélectif |
|---|---:|---:|---:|
| Cube | 96 | 16 / 1 | 31 / 42 |
| Cycle k = 3 | 612 | 102 / 6 | 251 / 287 |
| k = 4 | 816 | 136 / 8 | 335 / 383 |
| k = 8 | 1 632 | 272 / 16 | 671 / 767 |
| k = 16 | 3 264 | 544 / 32 | 1 343 / 1 535 |
| k = 32 | 6 528 | 1 088 / 64 | 2 687 / 3 071 |

Les trois graines par taille valent 45000 + 100k + s, pour s = 0, 1, 2. Le cube utilise la graine 45017. Le vérificateur a recalculé chaque résolvante et remonté les ancêtres de la clause vide. Ici toutes les clauses de largeur quatre générées et tous les axiomes contribuent au vide. Pour k = 3 et la première graine, 90 chemins d’une arête et six chemins de trois arêtes sont indexés, et la recherche finale lit 16 arcs d’implication. Les compteurs détaillés séparent la découverte des étapes de résolution. [Mesures complètes](mesures.json)

## Contrôles reproductibles

Depuis ce répertoire, avec Python standard, lancer les commandes suivantes. Le premier appel régénère les deux familles de preuves en mémoire, vérifie les archives existantes et compare les mesures. Le deuxième contrôle deux points fixes ternaires et rejette onze certificats ou entrées altérés. Les suivants vérifient séparément le NON et le OUI, sans appeler le solveur. Le dernier reproduit le calcul fini intervenant dans le minorant sur toute la famille.

```sh
python3 -B essai.py | cmp - mesures.json
python3 -B verifier.py autotest
python3 -B verifier.py preuve temoins/non.cnf temoins/non.selective.json
python3 -B verifier.py modele temoins/oui.cnf temoins/oui.modele.json
python3 -B verifier.py cloture temoins/residu.cnf
```

La clôture du cube contient 160 triples. Celle du résidu privé contient 185 triples et une binaire. Chacune atteint son point fixe sans clause vide. L’extension à toute longueur repose sur le lemme de restriction et la disjonction des variables privées. [Démonstration du minorant](../../05_PROOFS/DRAFTS/CYC-0045.md) · [Schéma publié, §3.4](https://arxiv.org/html/2510.22985v1#S3.SS4)
