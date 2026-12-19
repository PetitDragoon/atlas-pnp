# CYC-0033 · Expérience de décision sur le même fichier

## Dernière référence sur les tores

La référence compte les occurrences signées avant toute normalisation. Elle relie les noms de même score qui coexistent dans une clause et soumet les composantes maximales obtenues au vérificateur signé historique. Sur le fichier modifié, l'occurrence 9 885 contient 4 et 11 tous deux positifs. Les occurrences brutes sont mémorisées avec leurs indices. La référence est aussi exécutée sur les 20 présentations déjà archivées du cycle précédent. [Détecteur par comptage](comptage.py) · [Détail des résultats sur les tores](reference_tore.md) · [Fichier modifié](tore-9885.cnf)

| Fichier entier | Auxiliaires de H | Retraits sur H par comptage | Retraits sur H par CYC-0030 | Union des retraits du comptage, quatre ports protégés |
|---|---:|---:|---:|---:|
| 9 884 occurrences | 121 | 1 211 | 1 211 | 1 219 |
| 9 885 occurrences | 121 | 1 212 | Domaine absent | 1 220 |

Avec les ports protégés, les résidus du comptage ont chacun 8 665 occurrences. La voie structurelle laisse 8 673 occurrences sur l'original et toutes les 9 885 sur le fichier augmenté, où elle ne propose plus de candidat.

Former l'union compte une seule fois les occurrences communes à deux certificats. Sans protéger le bord, d'autres retraits atteindraient la garde 4, ce qui modifierait la question projetée. Les rapports de détection sur H et les rapports de décision au bord distinguent ces situations. [Relevé et indices contrôlés](reference_tore.json)

## Instance de décision et protocole

Un mot de n bits fixe les ports publics x dans un cycle XOR de n états privés y. L'arête i exige que le changement d'état entre i et i+1 soit égal au bit x_i. On ajoute k paires privées a_j=b_j avec les clauses de garde de l'énoncé. Un mot se prolonge si et seulement si son poids est pair. Le générateur sérialise une unique présentation et le banc relit ce DIMACS dans son ordre brut. Les trois voies reçoivent la même entrée et le même mot. Protection du bord, certification et politique de retrait sont communes aux voies de prétraitement. La procédure finale unique substitue les valeurs du mot, construit le graphe d'implications puis mesure au niveau des itérateurs chaque visite d'arc des deux parcours de Kosaraju. Elle produit un verdict et, en cas OUI, une affectation résiduelle. Le banc contrôle ensuite les modèles relevés sur le DIMACS initial. [Spécification avant campagne](../../01_PROBLEM/cycle-0033/spec.md) · [Solveur commun](decision.py) · [Campagne](comparaison.py)

## Travail effectivement exécuté

Dans les huit présentations, le comptage n'a émis aucun certificat utilisable. Le retrait structurel enlève exactement les 3k occurrences incidentes aux paires privées. Les deux colonnes centrales donnent le cumul des visites des parcours aller et retour pour une requête, que son verdict soit OUI ou NON.

| n | k | Fichier entier | Direct et comptage, premier bit 0 | Direct et comptage, premier bit 1 | Structure, chaque mot |
|---:|---:|---:|---:|---:|---:|
| 3 | 19 | 69 | 252 | 176 | 24 |
| 5 | 51 | 173 | 652 | 448 | 40 |
| 8 | 129 | 419 | 1 612 | 1 096 | 64 |
| 12 | 289 | 915 | 3 564 | 2 408 | 96 |

La campagne a vérifié les 8, 32 et 256 mots aux trois premières tailles et quatre mots couvrant les deux verdicts et les deux valeurs du premier bit à la quatrième taille. Elle a répété chaque contrôle après renommage signé et permutation des occurrences. Cela donne 600 couples présentation–mot et 1 800 décisions accompagnées des compteurs. [Mesures reproductibles](comparaison.json) · [Préparation et temps des appels de cette campagne](chronos.json)

## Coût complet sur 4 096 mots distincts

À n=12, k=289, le fichier canonique compte 915 occurrences et a pour SHA-256 `d26b72b6830951630ed809d10aa7a01503dd2ca21c8a5b803a65f1e445f2ef96`. Le deuxième banc parcourt cette fois les 4 096 mots dans l'ordre lexicographique. Chaque voie recommence par lire le même DIMACS. Elle paie sa préparation une seule fois et décide ensuite chaque mot sans cache de réponses entre requêtes. Trois rotations changent son ordre d'exécution. Le temps englobe la lecture, la préparation, la substitution et les deux parcours de chaque requête. L'évaluation externe du lot et la relecture des modèles OUI sur le fichier original sont des contrôles distincts. [DIMACS du lot](cycle-12.cnf) · [Code de chronométrage](amortissement.py) · [Mesures brutes des neuf passages](amortissement.json)

| Voie | Visites SCC par lot | Préparation CPU médiane | Décisions CPU médianes | Total CPU médian | Total écoulé médian |
|---|---:|---:|---:|---:|---:|
| Directe | 12 230 656 | 0,0006 s | 5,0730 s | 5,0736 s | 5,1117 s |
| Comptage | 12 230 656 | 0,0718 s | 5,0979 s | 5,1683 s | 5,2135 s |
| Structure | 393 216 | 1,5547 s | 0,1533 s | 1,7082 s | 1,7215 s |

Les neuf passages rendent 2 048 OUI et 2 048 NON dans le même ordre. Les médianes sont calculées colonne par colonne. Les durées sont propres au matériel, à la version Python et au lot consignés dans le reçu. Le gain net observé pour ce lot est distinct de la condition asymptotique suffisante démontrée.

## Contrôles indépendants et reproduction

L'oracle énumère les prolongements sur trois tailles plus petites et vérifie le transport de leurs ensembles de modèles sous renommage signé. Il éprouve séparément la référence de comptage en présence de doublons, de scores nuls et de ternaires mélangeant les scores. Une clause dupliquée fait aussi varier effectivement les visites des deux parcours. [Oracle indépendant](oracle.py) · [Résultats de l'oracle](oracle.json)

Depuis la racine du projet PNP, les commandes suivantes reproduisent les contrôles.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0033/reference_tore.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0033/comparaison.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0033/oracle.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0033/amortissement.py
```

On peut aussi comparer directement les trois voies sur le DIMACS du lot pour un seul mot. Sur le même fichier, remplacer le dernier zéro par un donne un NON.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0033/comparaison.py --cnf laboratoire/07_EXPERIMENTS/CYC-0033/cycle-12.cnf --bord 1 2 3 4 5 6 7 8 9 10 11 12 --mot 000000000000
```
