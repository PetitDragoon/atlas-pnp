# CYC-0071 · Comment reproduire le retournement et sa limite

Depuis la racine du dépôt, sous Python 3.10 ou ultérieur, exécuter les commandes sans l’option d’optimisation. Le contrôle principal utilise le CaDiCaL livré avec la distribution locale de Lean pour macOS arm64. La trace LRAT au format texte est régénérée dans un répertoire temporaire et sa dérivation de la clause vide est relue intégralement. Les vérifications du témoin à sept pas, de la géométrie et des transports marqués demandent seulement la bibliothèque standard de Python.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/historique.py --prouver
python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/historique.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/b_supports.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/portee.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/b_verifier.py
```

Le second appel écrit, dans l’ordre, les cycles dirigés à retourner depuis le mot de CYC-0056. L’option `--mot HEX` accepte toute orientation complète dans laquelle ce même support est dirigé. Le bit de poids faible représente la lecture 0 et vaut un. Chaque entrée est contrôlée aux 128 sites. Le programme vérifie l’égalité finale sur les 256 bits. L’ordre de descente choisi donne 42 pas sur le mot par défaut. Ce nombre caractérise cet algorithme et cet exemple. CYC-0056 donne déjà un chemin en quatre pas pour ce mot.

## Couverture des extérieurs du support historique

| Élément contrôlé | Valeur |
|---|---:|
| Hexagones et octogones cachés du réseau | 250 et 653 |
| Hexagones et octogones sans arête commune avec le décagone | 210 et 515 |
| Conditions suffisantes pour un, deux ou trois pas depuis un puits | 16, 1 152 et 128 498 |
| Variables et clauses testant l’existence d’un puits qui échappe à toutes ces conditions lorsque le passage est bloqué | 256 et 131 428 |
| Ajouts justifiés par propagation unitaire jusqu’à la clause vide sur la formule livrée | 506 876 |

Le [contrôleur des indications LRAT](verifier_lrat.py) refait la propagation pour chaque ajout. La [formalisation indépendante](formalisation.md) décrit aussi la reconstruction du catalogue et de la formule. L’autre sens du décagone a les mêmes restrictions et les mêmes mouvements sur l’extérieur. Une fois le passage dirigé, l’ordre des deux mouvements centraux se choisit à partir du sens effectivement présent.

## Inventaire des supports

On part de chaque site minimal, sans répétition de sommet, en interdisant la liaison 0. On ferme le chemin à la longueur demandée et conserve un seul sens de parcours par comparaison des voisins du site initial. Ce choix élimine seulement les différentes écritures cycliques du même support. Il conserve les étiquettes et toutes les positions relatives à la flèche observée.

| Plus court chemin extérieur caché permettant deux cycles de taille au plus huit | Supports | Universellement couverts ici |
|---|---:|---:|
| Une liaison | 2 389 | 2 389 |
| Deux liaisons | 2 026 | 4 |
| Trois liaisons | 376 | 0 |
| Aucun | 375 | 0 |
| **Total** | **5 166** | **2 393** |

Neuf décagones n’ont pour seule corde que la liaison observée. Ils sont classés selon leurs chemins utilisables. Le programme contrôle en outre l’absence de toute paire de supports de différence donnée pour les 375 de la dernière ligne, sans supposer une forme particulière de l’intersection entre les deux cycles.

## Témoins et portée des détours

Pour le décagone `(1,12,13,8,9,4,7,193,192,3)`, le vérificateur [rejoue les sept cycles](b_verifier.py), contrôle les quotas, la lecture, l’alternance et la cible exacte. Le mot de départ figure aussi dans le [contrôle géométrique](portee.py). Les boules fermées de rayon trois autour du départ et de l’arrivée comptent respectivement 137 379 et 147 621 mots distincts. Leur intersection est vide. Chaque voisin est obtenu en testant sur le mot courant les 903 supports. Le minimum de sept mouvements concerne ce seul couple départ–arrivée. L’absence de décomposition en deux supports vaut pour tous les extérieurs du décagone.

Deux contrôles complémentaires s’exécutent avec `python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/a_verifier.py` et `python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/c_exterieur.py`. Ils reproduisent des distances exactes de deux à sept sur un même support historique, et un témoin où un seul circuit extérieur préparant le passage doit avoir au moins quatorze arêtes. Le second témoin autorise deux octogones de préparation. L’universalité historique provient de la preuve sur les puits, indépendamment de ces exemples.
