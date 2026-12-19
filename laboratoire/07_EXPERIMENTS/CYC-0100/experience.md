# CYC-0100 · Contrôles sur cubes et graphes

Depuis la racine, `python3 -B laboratoire/07_EXPERIMENTS/CYC-0100/verifier.py`, avec assertions actives. [Source](verifier.py), SHA256 d167ea883cec844d7ae1baa2bb9c441cc74770b4c2f98e6750ed33fd6944c8a3. Bibliothèque standard.

Sur trois bits abstraits, filtrage exhaustif des 4⁸ listes de rangs et 2⁸ listes binaires par croissance sur les arêtes du cube. Pour chacune des 887 applications de rang, le sélecteur redonne le mot et l’unique feuille sur chaque point. Pour les 17 740 couples avec les 20 sorties monotones, le nombre glouton de coupures égale le minimum sur les masques de frontières (élagage si le cardinal atteint le meilleur déjà obtenu). Le test indépendant rejette tout groupe avec un positif strictement avant un négatif. La reconstruction avec le pivot utilise les seuls monômes des positifs au pivot. Les six occurrences du maximum p=3 ont pourtant des sorties monotones sur trois bits.

Sur tous les graphes à v=4 et 5, pour chaque T jusqu’au plafond, le programme vérifie la partition de largeur ⌊b/2^T⌋+1, parcourt toutes les inclusions par sous-masques et mesure la dimension maximale à rang égal. Il contrôle aussi l’implication depuis la clique des k premiers sommets et les deux étiquettes par rang pour la projection sur le premier bit quand 2^T≤b.

```
Rangs isotones sur trois bits et histogramme p (887, [11299, 5946, 489, 6])
v T intervalles dimension_max
4 0 729 6
4 1 306 3
4 2 160 1
4 3 64 0
5 0 59049 10
5 1 17106 5
5 2 8259 2
5 3 3584 1
5 4 1024 0
```

Le cube à trois bits sert de test algébrique hors du domaine v≥4. Les essais ne mesurent ni taille minimale de circuits ni bornes asymptotiques. Les entiers du budget mobile reposent sur la preuve du cycle 92 et le calcul de la littérature.
