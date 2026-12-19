# CYC-0009 · Rejeu de la confrontation à trois variables

L’expérience compare les prédictions des trois rapports aux **256 tables** à n=3. Les paramètres m=1 et m=2 sont des calibrations indépendantes des seuils a,b de la conjecture. E₁ est dédupliqué après énumération des premières portes. E₂ autorise pour la seconde porte toutes les sources et la valeur intermédiaire de la première. Toutes les tables réalisables à coût zéro, un ou deux figurent ainsi dans l’ensemble correspondant. Pour chaque table intérieure distincte, on compte ensuite séparément les seize masques. Depuis le dossier PNP, exécuter `python3 -B laboratoire/07_EXPERIMENTS/quotient_tables_masquees.py`. [Programme](../quotient_tables_masquees.py) · [Sortie complète](CYC-0009-confrontation.txt)

| Test extérieur | Portes | Avantage, m=1 | Avantage, m=2 |
|---|---:|---:|---:|
| A, parité entière partagée entre deux produits | 10 | 1/4 | 3/76 |
| B, ET des parités de deux plans | 6 | 1/4 | 7/76 |
| C, NOR des parités des mêmes plans | 6 | 25/76 | 5/76 |
| Parité entière | 7 | 1/2 | 3/38 |
| Circuit partagé de l’ouverture | 8 | 41/76 | 9/76 |
| Test des quatre coefficients de degré ≥2 | 17 | 3/4 | 13/76 |

À m=1, les trois classes de normale des plans affines donnent 8, 16 et 24 tables de parité impaire, sur 38. À m=2, elles en donnent 64, 80 et 80 sur 152. La parité entière donne respectivement 0 et 64 tables impaires avant masquage. Le masque préserve ces parités. Les 255 parités non vides ont également été rejouées par le script d’ouverture. [Programme d’ouverture](../distinction_gap_mcsp.py) · [Relevé numérique](CYC-0009-ouverture.txt)

Pour chaque table et chaque paramètre, l’expérience vérifie la bijection pivots–syndrome et l’identité entre sa multiplicité après masquage et le nombre de tables de base dans sa classe modulo les fonctions affines. À m=1, douze classes sont vides, trois contiennent huit tables et une en contient quatorze. À m=2, une classe est vide, onze en contiennent huit et quatre en contiennent seize.

Soit V l’événement « masse strictement supérieure à 1/256 ». La somme des excès de masse sur V est la variation totale, donc un majorant d’avantage valable pour toute fonction de décision. Un seul DAG accepte exactement V pour les deux valeurs de m, ce que le programme vérifie sur les 256 entrées. Il calcule les coefficients de la forme algébrique normale en douze XOR, puis accepte si le coefficient cubique est nul et au plus un des trois coefficients quadratiques est non nul, en cinq portes supplémentaires. Sous U il accepte 64/256, sous la loi masquée 608/608 puis 1 024/2 432. Ainsi les deux dernières valeurs 3/4 et 13/76 sont aussi les **maxima exacts sous le budget de 24 portes**. La minimalité du coût de 17 portes n’est pas requise.

L’inégalité locale d’avantage au plus 1/4 est donc fausse à m=1 et vraie à m=2. Ces deux conclusions portent sur un unique n jouet. Elles n’établissent aucune fréquence de succès ou d’échec aux longueurs admissibles du lemme.
