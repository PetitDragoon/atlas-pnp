# CYC-0028 · Expériences sur le DIMACS entier

Le détecteur prend pour seul argument les occurrences signées du fichier. La campagne construit ou lit la formule entière, en permute éventuellement les noms, les polarités, les occurrences et les littéraux, puis lance le détecteur. Ensuite seulement elle compare les candidats au domaine attendu, transporte les certificats dans les deux sens, vérifie les indices et chaque signe sur les occurrences d'origine et interroge les seize mots du bord. Les scripts emploient la bibliothèque standard Python et les outils déjà présents au laboratoire. [Détecteur](sonde.py) · [Campagne positive](campagne.py) · [Couverture des sondes](controle_sonde.py)

### Les trois fichiers historiques

| Occurrences | Provenance | Sondes | Rang / dimension | Domaine découvert | Indices bruts retirés, en base un |
|---:|---|---:|---|---:|---|
| 1 594 | Deux ajouts impliqués dans le bloc | 3 849 | 68 / 3 | 25 | 47 à 298 inclus, soit 252 |
| 1 596 | Quatre clauses gardées, sans le pont | 3 913 | 70 / 5 | 25 | 47 à 296 inclus, soit 250 |
| 1 597 | Quatre clauses gardées et leur pont | 3 920 | 70 / 5 | 25 | 47 à 296 inclus et 301, soit 251 |

Les indices sont ceux des présentations canoniques. Le fichier de 1 596 est reconstruit à partir du DIMACS de 1 597 en retirant l'occurrence 301 et en ajustant l'en-tête. La campagne le sérialise, le relit et vérifie le contenu sur la base ternaire historique. Sans le pont, p ∨ q est déjà vraie dans tous les modèles, mais ses deux littéraux ne coexistent dans aucune clause. Avec le pont, la première passe récuse p=q=0 sur les binaires restantes. Au point fixe, les deux fichiers ont les mêmes deux unités acquises. Le nombre de paires passe de 759 à 760. [DIMACS de 1 594](../CYC-0025/tore-1594.cnf) · [DIMACS de 1 597](../CYC-0025/tore-1597.cnf) · [Résultats avec tous les indices](campagne.json)

### Familles croissantes

| Systèmes activés | Noms communs utilisés au total, hors gardes | Occurrences totales | h canonique | Sondes | Retraits sur H |
|---|---:|---:|---:|---:|---:|
| Unités opposées, avec répétitions | 1 | 1 598 | 19 | 3 878 | 251 |
| Égalités en chaîne et extrémités opposées | 5 | 1 603 | 23 | 3 974 | 251 |
| Arbre d'égalités, cycles et répétitions | 12 | 1 625 | 30 | 4 118 | 251 |
| Égalités en chaîne et extrémités opposées | 24 | 1 641 | 35 | 4 316 | 251 |

Dans chaque famille, un contrôle SAT vérifie indépendamment la satisfaisabilité séparée et l'incompatibilité conjointe. Dans l'exemple à unités répétées, la règle délivre en outre un second certificat valide. La conclusion générale porte sur la présence de H. Elle vient de la preuve sur A et B arbitraires. [Données des sept entrées](campagne.json) · [Preuve uniforme](../../05_PROOFS/DRAFTS/CYC-0028.md)

### Occurrences et seize mots sous renommage

Chaque ligne des deux tableaux a été vérifiée en présentation canonique et sous les graines 25 et 1594. La relecture porte sur les positions d'origine de chaque occurrence, y compris les doublons, et sur l'affectation signée du domaine. Une fois ramenés aux coordonnées initiales, unités, paires, tours, rangs, classes et domaines certifiés coïncident. Pour les 21 présentations positives, les 1 344 décisions SAT portent sur le bloc et l'entier, avant et après retrait. Dans l'ordre lexicographique de 0000 à 1111, la table du bloc est `1101011101111101` et celle de l'entier est `0000000100010101`. Les tables ont 12 et 4 entrées vraies. [Tables et certificats signés](campagne.json)

### Adversaire indépendant à deux XOR

Le petit témoin de l'équipe C a 112 modèles sur 1 024 affectations. Parmi ses 54 sous-clauses strictes distinctes, seule p ∨ q est impliquée. Le gadget greffé au tore donne une entrée entière de 1 605 occurrences. Sur les trois présentations, la sonde p=q=0 échoue au premier tour et au point fixe. La ternaire de jonction est toujours dans la vue. Les 4 000 sondes s'achèvent avec un rang de 73 et une dimension de 5. Les deux classes proposées échouent au contrôle signé. Fournir H après le calcul certifie les indices canoniques 47 à 296 et 309. Sur les trois présentations les 192 décisions SAT supplémentaires confirment les mêmes tables. Les huit ternaires de parité se partagent une sortie et imposent deux valeurs opposées de cette sortie quand les deux gardes sont fausses. Les quatre binaires, seules, sont compatibles. [DIMACS complet](tore-1605.cnf) · [Rejeu](adverse.py) · [Résultats](adverse.json)

### Reproduction

Depuis la racine du projet, les deux campagnes sans option comparent leurs résultats aux fichiers archivés à l'octet près. Le contrôle supplémentaire compare les sondes à une propagation par balayage et à une énumération exhaustive des valuations des clauses courtes résiduelles sur de petites formules. Ses 7 112 tests concordent. [Détail des contrôles](controle_sonde.json)

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0028/campagne.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0028/adverse.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0028/controle_sonde.py | cmp - laboratoire/07_EXPERIMENTS/CYC-0028/controle_sonde.json
python3 -B laboratoire/07_EXPERIMENTS/CYC-0028/sonde.py --cnf laboratoire/07_EXPERIMENTS/CYC-0025/tore-1597.cnf
```
