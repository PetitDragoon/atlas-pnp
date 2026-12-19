# Carte des obligations · CYC-0009

| Obligation | Travail attendu | Test qui pourrait mettre en défaut le raisonnement |
|---|---|---|
| Support intérieur | Donner le coût des masques constants et non constants, avec combinaison finale, et suivre la marge m=a−n−1. | Une borne en somme de portes qui oublie la dernière porte, un m négatif. |
| Uniformité et comptage | Distinguer la loi uniforme sur les fonctions, celle sur les descriptions et la loi résultant du masque. Compter toutes les descriptions intérieures pour une majoration du cardinal de Eᵦ. | Deux circuits calculent la même table ou plusieurs couples fonction–masque donnent la même sortie. |
| Avantage du séparateur | Relier les deux masses d’acceptation en utilisant les deux obligations de promesse. | Une table libre peut être acceptée sous U. |
| Coût des tests adverses | Chercher parités, corrélations de restrictions ou tests combinés. Pour un ensemble non vide I d’adresses, la parité des coordonnées coûte au plus un XOR de moins que le nombre de coordonnées. Examiner l’effet du masque sur le biais. | Un masque peut rendre les projections individuelles uniformes tout en laissant une parité exactement fixée. Une porte réutilisée se paie une fois. |
| Lemme ouvert | Contrôler tous les DAG à nN portes, ou construire assez de distingueurs pour la négation exacte. La cible est plus forte que l’échec de tous les séparateurs corrects à cette taille. | Un biais sur un petit n, un test efficace uniquement contre une autre loi ou une borne pour les formules laisse l’obligation générale ouverte. |
| Lien avec la séparation | Comparer nN à N^(1+ε) pour tout ε fixé et préciser les dépendances en c et β. | Un ε dépendant de n ne déclenche pas la magnification. |
