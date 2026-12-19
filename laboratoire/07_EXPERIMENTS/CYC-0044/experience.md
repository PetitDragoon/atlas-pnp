# Décision pour un mot et pour un lot

Le chemin témoin est le fichier à 19 occurrences de CYC-0040, avec les deux liaisons. Le grand cercle est conservé intégralement. Chacune des voies reçoit le même fichier et la même liste ordonnée de littéraux publics. Le banc connaît le générateur, les mots et leurs réponses pour l’évaluation. Aucun découpage ni aucune équation attendue n’entre dans les préparateurs. [Chemin original](../CYC-0040/chemin-deux-liaisons.cnf) · [Cercle à 780 clauses](cercle-r6-d13.cnf) · [Générateur](instances44.py)

## Comparaison avec le 2-SAT direct

La première voie lit le fichier puis restreint les clauses brutes et décide par 2-SAT à chaque mot. La deuxième utilise la découverte et les projections du cycle 40 puis résout la conjonction d’interface par le même 2-SAT. La troisième compile le graphe des équations d’interface et réutilise ses conditions publiques. Chaque passage chronométré recommence à la lecture du DIMACS. Les mots distincts sont préparés par le banc avant mesure. Six rotations pour un mot isolé, trois pour un lot, fichiers en cache système, aucun plan ni verdict réutilisé d’un passage à l’autre. Médianes locales de temps écoulé sous Python 3.14.8, en millisecondes, jusqu’au dernier verdict. [Décideurs](assemblage.py) · [Protocole](mesures44.py) · [Passages et temps de préparation séparés](chronos.json)

| DIMACS | Requête | 2-SAT brut | Interfaces + 2-SAT | Interfaces + compilation |
|---|---|---:|---:|---:|
| Chemin CYC-0040 | 1 OUI | 0,061 | 0,157 | 0,170 |
| Chemin CYC-0040 | 1 NON | 0,058 | 0,149 | 0,148 |
| Chemin CYC-0040 | 16 mots | 0,285 | 0,277 | 0,170 |
| Cercle r=6, d=1 | 1 OUI | 0,123 | 0,366 | 0,367 |
| Cercle r=6, d=1 | 1 NON | 0,119 | 0,387 | 0,387 |
| Cercle r=6, d=1 | 4 096 mots | 213,237 | 155,684 | 9,676 |
| Cercle r=6, d=13 | 1 OUI | 1,148 | 4,238 | 4,551 |
| Cercle r=6, d=13 | 1 NON | 1,107 | 4,492 | 4,135 |
| Cercle r=6, d=13 | 4 096 mots | 2 743,810 | 1 855,187 | 13,289 |

À 780 occurrences et 2 184 littéraux, on retrouve 78 cœurs et 78 blocs de liaison, avec 156 états partagés. Le direct construit 936 arcs d’implication par mot, l’interface 624. La compilation d’interface parcourt les 156 arêtes de son unique cycle et teste ensuite une parité sur douze noms publics. Les médianes du grand lot pour lecture et préparation, puis pour les seules décisions, valent 4,488 et 8,801 ms pour cette voie. Les médianes des parties et du total sont calculées séparément. Les deux cercles à douze bits admettent 2 048 mots chacun. Le chemin impose x₁=0 et x₂∨x₃, soit six OUI sur seize. [Comptage des opérations, empreintes et symétries](couts.json)

## Contrôle direct par compilation des clauses brutes

Chaque quartet complet fournit directement une arête entre ses deux états privés. Le programme conserve chaque autre occurrence pour le même compilateur d’égalités, d’oppositions et d’unités. Les clauses entièrement publiques restent des tests sur le mot. Aucun appel au localiseur de blocs ou au projecteur d’interface. Sur le cercle, le graphe brut a 3k arêtes, le graphe projeté en a 2k. Les deux ont une seule fermeture et obtiennent la même parité sur 2r ports. Les deux préparations coûtent Θ(k), dans le modèle RAM d’indices décodés et de hachage amorti en moyenne de la démonstration. Les deux lots coûtent Θ(k+Qr). Le bénéfice d’ordre vient ainsi de la compilation réutilisable. [Contrôle direct](direct_affine.py) · [Démonstration et modèle de coût](../../05_PROOFS/DRAFTS/CYC-0044.md)

Deuxième série, six passages alternés des deux compilations, mêmes fichiers et mêmes mots. Les chiffres suivants sont les médianes des totaux en ms. La comparaison entre les deux colonnes est appariée par scénario. [Banc apparié](controle_brut.py) · [Passages individuels](affine-brut.json)

| DIMACS | Requête | Compilation brute | Compilation après projection |
|---|---|---:|---:|
| Chemin CYC-0040 | 16 mots | 0,100 | 0,174 |
| Cercle r=6, d=1 | 4 096 mots | 9,147 | 9,214 |
| Cercle r=6, d=13 | 1 OUI | 2,110 | 4,066 |
| Cercle r=6, d=13 | 1 NON | 2,081 | 4,244 |
| Cercle r=6, d=13 | 4 096 mots | 10,809 | 12,898 |

## Contrôles des verdicts et de la portée

Les sept instances et leurs présentations renommées avec inversion cohérente des signes donnent 17 696 couples présentation–mot. Chaque voie concorde avec le verdict attendu sur chaque couple. En complément, l’oracle indépendant contrôle 806 couples, par énumération brute ou CaDiCaL sur les clauses d’origine. Il détecte un mot 0001 dont tous les blocs sont séparément satisfaisables et dont la conjonction est impossible. Deux cercles reliés peuvent chacun avoir une parité impaire alors que leur somme globale est paire. Une disjonction binaire entre blocs reste décidable par 2-SAT et sort de la voie affine. Les projections sur les trois paires de la clause ternaire privée laissent passer 000. [Oracle](oracle44.py) · [Résultats et limites](oracle.json)

Depuis la racine du projet, lancer les trois vérifications suivantes. Le banc de temps principal enregistre de nouveaux temps avec `--chronos`, et le banc des deux compilations avec la même option. Les versions sans option vérifient les résultats déterministes archivés.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0044/mesures44.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0044/controle_brut.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0044/oracle44.py
```
