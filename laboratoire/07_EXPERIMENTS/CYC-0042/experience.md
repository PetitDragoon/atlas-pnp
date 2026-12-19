# Calcul indépendant sur tous les sites du tore

Le programme [glace_projection_permanent.py](../../../experiences/glace_projection_permanent.py) implante une grille de 2m lignes et 2m colonnes sur le réseau de période 2m. Il se sert des deux paires de types de liaison (0,1) et (2,3). Aux intersections qui portent les variables, un transfert du bit vertical vers le bit horizontal porte Xᵢⱼ. Les m lignes et m colonnes supplémentaires contiennent chacune deux transferts imposés en sens opposés. Ils ferment les parcours sans choix supplémentaire. Toutes les liaisons hors des circuits servent de fond fixé.

Le vérificateur génère les six poids du site comme une table indexée par la paire des liaisons entrantes. Il utilise les vraies arêtes du générateur. Il élimine une possibilité si les deux extrémités d’une liaison la déclarent toutes deux entrante ou toutes deux sortante. Il branche sur chaque site encore ambigu après propagation puis enregistre le monôme de chaque orientation restante. La comparaison est une égalité de dictionnaires de monômes avec multiplicités. La génération des permutations intervient seulement du côté du résultat attendu.

| Ordre m | Période | Sites contrôlés | Monômes distincts | Coefficient de chacun |
|---|---:|---:|---:|---:|
| 1 | 2 | 16 | 1 | 1 |
| 2 | 4 | 128 | 2 | 1 |
| 3 | 6 | 432 | 6 | 1 |
| 4 | 8 | 1 024 | 24 | 1 |
| 5 | 10 | 2 000 | 120 | 1 |

Au contrôle adverse, on libère une ligne horizontale du fond disjointe des colonnes actives, à la couche 0 et y=1, pour m=2. Les deux monômes attendus apparaissent alors chacun deux fois. La géométrie périodique exige bien de fixer ces cycles. [Mesures brutes](../RESULTS/CYC-0042-projection.json)

```sh
python3 -B experiences/glace_projection_permanent.py
```

## Contrôles du seuil de deux à trois états

[glace_trois_etats.py](../../../experiences/glace_trois_etats.py) reconstruit la table physique de C pour chaque site du tore historique et soumet ces tables au même énumérateur générique. Pour les ordres 1 à 5, les monômes du permanent apparaissent une fois chacun. À l’ordre cinq, 5 398 des 5 488 sites sont forcés, 50 autorisent deux états et 40 trois états. Le binôme C a aussi effectué un calcul indépendant par parité et par filtrage. [Mesures du support trois](../RESULTS/CYC-0042-trois-etats.json) · [Recalcul par parité](c2.md)

[glace_deux_etats.py](../../../experiences/glace_deux_etats.py) évalue un support de taille deux par composantes de bits. Sur le tore de période 2, 48 jeux de poids signés, dont 24 avec un état global garanti admissible, ont été comparés à l’énumération exhaustive. Trois matrices supplémentaires valident la boucle binaire réalisant le permanent d’ordre deux, dont une avec un poids nul. La factorisation et la preuve d’irréductibilité règlent toutes les tailles de manière analytique.

```sh
python3 -B experiences/glace_trois_etats.py
python3 -B experiences/glace_deux_etats.py
```
