# Recompter les modèles des deux lampes sur les clauses émises

Le compilateur de [lampes.py](lampes.py) ne reçoit que les clauses et le nombre de noms source. Il n'utilise pas le nombre de solutions de F. L'oracle indépendant des portes lit les clauses produites, propage les unités puis sépare les affectations restantes en fixant un bit. Lorsque toutes les clauses sont satisfaites, chaque variable encore libre double le nombre d'extensions. Les cas d'au plus dix variables émises sont aussi énumérés directement, sans propagation.

Pour chacun des 2ⁿ réglages source, le banc vérifie que fixer la première lampe laisse exactement un modèle complet et qu'il a la valeur annoncée de la seconde lampe. Le banc recalcule aussi séparément les effectifs dans les quatre cases à partir de B. La valeur attendue de F(x) est évaluée sur les clauses sources. Les campagnes comprennent une 3-CNF par table de vérité sur zéro, une, deux et trois variables, soit 278 formules. Six entrées supplémentaires couvrent des clauses vides, des noms libres, des doublons, des entrées complémentaires, un résultat négatif et la paire illustrée. En tout, 284 formules et 4 316 couples (x,U) contrôlés.

La source (a) ∧ (b) ∧ (c) ∧ (a) a exactement une solution. Changer la dernière clause en (¬a) la rend contradictoire. Sur les deux montages de sortie, on compte 16 modèles complets, dont huit allument la première lampe et huit la seconde. Dans le premier montage les quatre effectifs sont (1,7,7,1), dans le second (0,8,8,0). [Mesures](mesures.json)

Depuis la racine de PNP, la commande suivante régénère le fichier à l'identique.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0018/lampes.py
```
