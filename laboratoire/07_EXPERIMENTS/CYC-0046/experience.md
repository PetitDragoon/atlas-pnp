# Contrôle exhaustif des petites coupes et couplage du témoin

Graphe étiqueté de période 4 issu de `reseau(4)`, avec 128 sites, 256 liaisons et deux places entrantes par site. Les calculs utilisent la numérotation à partir de zéro. Pour une lecture sur une liaison ordonnée (A, B), le bit indique la tête, 0 pour A et 1 pour B. [Protocole du cycle](../../01_PROBLEM/cycle-0046/spec.md)

## Inventaire des coupes

Les deux paires de types de liaisons (0,1) et (2,3) partitionnent les arêtes en 32 cycles de huit. Le programme reconstruit ces cycles sur les extrémités du générateur et en contrôle la longueur et les degrés. Un cycle qui rencontre les deux rives traverse la frontière au moins deux fois. Pour une coupe de bord au plus 12, il y a donc au plus six cycles de ce type.

Le programme examine les 1 149 017 sous-ensembles de zéro à six cycles parmi 32. Pour chaque choix, il contracte toutes les liaisons des cycles déclarés monochromes. Il essaie les deux couleurs sur chaque composante contractée, en laissant le site 0 à l’extérieur. Ce choix retient exactement une des deux désignations de la coupe. Il compte une coloration si son bord a au plus douze liaisons et si chaque cycle choisi est effectivement bicolore. Une coupe détermine donc un unique choix de cycles et une unique coloration. Le calcul conserve les étiquettes des sommets et des axes. [Programme C++](petites_coupes.cpp)

| Liaisons du bord | 0 site | 1 site | 2 sites | 3 sites | 4 sites | 5 sites | 6 sites | Total |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 4 | 0 | 128 | 0 | 0 | 0 | 0 | 0 | 128 |
| 6 | 0 | 0 | 256 | 0 | 0 | 0 | 0 | 256 |
| 8 | 0 | 0 | 7 872 | 768 | 0 | 0 | 0 | 8 640 |
| 10 | 0 | 0 | 0 | 30 720 | 2 816 | 0 | 0 | 33 536 |
| 12 | 0 | 0 | 0 | 309 888 | 119 424 | 11 648 | 256 | 441 216 |

Les colonnes comptent les sites de la petite rive. Sur **483 776 coupes non triviales**, aucune petite rive ne dépasse six sites. Les autres valeurs du bord entre zéro et douze ont un effectif nul. Le calcul vérifie aussi que deux sites distincts ont au plus un voisin commun. La [démonstration](../../05_PROOFS/DRAFTS/CYC-0046.md) établit géométriquement le même résultat et explique pourquoi il couvre les prescriptions initiales suivies de cascades.

## Témoin et certificat indépendant

Le masque de CYC-0026 fixe `4=0, 16=0, 23=1, 25=0, 68=1, 80=1, 85=1, 151=0`. Les huit flèches sortent de la région {3, 9, 10, 11, 34, 40, 42, 43}. Ses 16 places entrantes n'ont que 15 liaisons candidates. Neuf sont internes, d’indices 20, 21, 22, 70, 71, 81, 83, 84 et 87. Six traversent le bord et restent libres, d’indices 9, 34, 38, 69, 82 et 86. La taille d’un couplage vaut donc au plus 255. Le calcul par chemins augmentants fournit un couplage de cette taille et vérifie chaque affectation. Le champ `place_par_liaison` permet de le contrôler indépendamment. La valeur −1 marque la liaison sans place, les numéros 2v et 2v+1 désignent les deux places entrantes du site v. [Certificat intégral](../RESULTS/CYC-0046-glace.json)

Le flot historique refuse le masque complet et accepte chacune des huit suppressions individuelles. La propagation stabilisée ajoute zéro flèche. Les douze tranches axiales passent, ainsi que la quatrième coupe (quatre entrées imposées, zéro sortie et soixante libres du côté h = 1). Les quatre fibres affinées de j passent également. [Vérification historique réutilisée](../../../experiences/glace_motif_transportable.py)

## Reproduction

Depuis la racine du dépôt, avec Python 3 et un compilateur C++17 disponible sous le nom `c++`. Le programme compile l’énumérateur dans un dossier temporaire.

```sh
python3 -B experiences/minimum_lectures_glace_quatre.py | cmp - laboratoire/07_EXPERIMENTS/RESULTS/CYC-0046-glace.json
```
