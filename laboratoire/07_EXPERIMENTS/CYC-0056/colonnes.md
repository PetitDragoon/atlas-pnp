# Toutes les orientations à colonnes uniformes rejoignent P

Sur le graphe étiqueté `reseau(4)`, appelons *uniforme* une colonne dont les quatre liaisons de type 3 portent le même bit. Avec la liaison 0 fixée de A vers B et les deux entrées et sorties imposées à chaque sommet, **les 28 258 703 286 185 orientations dont les seize colonnes sont uniformes appartiennent à la composante de P** sous le plafond huit. P est l’orientation dont les bits valent 1 pour les types 0 et 1. Certains chemins de la preuve passent par des orientations à colonnes mixtes. L’accessibilité depuis une orientation mixte arbitraire reste ouverte. [Énoncé figé](../../01_PROBLEM/cycle-0056/spec.md) · [Vérificateur C++17](colonnes.cpp).

## Dénombrer la sous-fibre

Le masque vertical \(I\) a seize bits, numérotés par cellule \(a=x+4y\). À masque uniforme fixé, les quatre couches horizontales se choisissent indépendamment. Dans une couche \(k\), le bit vertical incident au sommet \(A(a,k)\) est celui de l’interface \(k\), et le bit incident à \(B(b,k)\) vient de l’interface \(k+1\) modulo quatre. Pour chaque A, on choisit un des trois mots horizontaux de poids \(2-I_a\). Pour chaque B, on impose le poids horizontal \(2-I_b\). Le bit horizontal observé vaut 1 en couche 0. Le vérificateur visite les seize A à tour de rôle et rejette un préfixe dès qu’un B dépasse son quota ou qu’il ne reste plus assez de liaisons pour l’atteindre. Toute orientation admissible suit une branche complète unique.

Le programme lit les 256 couples d’extrémités dans l’ordre du générateur. Il parcourt en profondeur le graphe privé de la liaison 0, en imposant un sommet de départ minimal, des sommets distincts et un seul sens de lecture. Il retrouve 250 cycles de longueur six et 653 de longueur huit. Dans chaque couche, un parcours exhaustif des orientations admissibles regroupe celles que relient les cycles horizontaux du catalogue. Lorsqu’un état et son XOR par un cycle simple sont admissibles, le mouvement est dirigé. En effet, à chaque sommet du cycle, exactement deux bits ont changé, et la conservation du quota impose qu’un bit initial vaille 0 et l’autre 1. Ces bits alternent tout au long du cycle biparti.

Pour chacun des \(65\,536\) masques verticaux, le produit cartésien de quatre classes horizontales forme une classe connexe de poids égal au produit des quatre effectifs. Le programme vérifie sur l’entrée l’égalité des destinations horizontales et des catalogues de cycles des couches 1 et 3 après renumérotation locale. Ces deux couches n’ont aucune lecture fixée. Leurs partitions sont identiques pour les mêmes masques de bord, et les deux classes dans un produit se choisissent indépendamment. Les données de la couche 0 gardent la contrainte d’observation.

La décomposition donne **478 619 classes produits**. Dans une couche, le numéro d’une classe suit l’ordre croissant de son plus petit mot horizontal, bit local \(4a+t\) pour le type \(t\) de la cellule \(a\). Les classes produits sont numérotées à partir de zéro selon le masque \(I\) croissant, puis selon le quadruplet des numéros de classes en ordre lexicographique.

## Mouvements qui conservent l’uniformité

Les liaisons verticales forment un couplage. Un cycle de longueur au plus huit en contient au plus quatre. S’il préserve l’uniformité tout en changeant une colonne, il doit en retourner les quatre verticales. Les quatre autres liaisons du cycle raccordent donc les deux sommets de la même cellule dans chaque couche. Elles ont type 0 et forment, avec les verticales, l’octogone de la colonne. Celui de la cellule 0 contient la liaison observée. Les quinze autres sont essayés pour toute paire de masques \(I,I'\) différant sur la colonne considérée.

Dans chaque couche, la relation de transition d’un octogone relie deux classes s’il existe un état source dont le XOR horizontal appartient à la classe cible, avec les quotas du nouveau masque. Les quatre choix de témoins se combinent, car les couches sont indépendantes avant comme après le retournement. Toute classe produit autorise un chemin horizontal jusqu’à un tel quadruplet de témoins. Un calcul d’union des classes reliées donne donc exactement les composantes du graphe induit par les orientations à colonnes uniformes.

| Composante du graphe induit | Classe de la référence | Classes produits | Orientations |
|---|---:|---:|---:|
| P, types 0 et 1 orientés de A vers B | 0 | 265 486 | 22 044 179 527 104 |
| R, types 0 et 3 orientés de A vers B | 478 363 | 212 865 | 6 214 522 148 989 |
| 268 autres composantes | | 268 | 1 610 092 |
| **Total** | | **478 619** | **28 258 703 286 185** |

## Réunir les 270 composantes dans la fibre de l’énoncé

**De P à R.** Leur désaccord contient exactement les types 1 et 3. Sur l’entrée du générateur, le vérificateur retrouve dans le catalogue seize octogones dont les étiquettes alternent entre les types 1 et 3 et dont les supports partitionnent le désaccord. Dans P ils sont tous dirigés. Leur disjonction sur les liaisons autorise les seize retournements successifs et donne R. Les deux premières lignes du tableau fournissent ainsi **28 258 701 676 093** orientations dans la même composante.

**264 rattachements par une interface.** Un cycle caché ayant deux liaisons verticales sur la seule interface \(k\) peut échanger les bits opposés de deux colonnes sur cette interface. Il modifie les quotas horizontaux des couches \(k\) et \(k-1\). Le programme recalcule leurs partitions avec les nouveaux masques de bord. Il compose la relation d’entrée vers ces classes intermédiaires avec la relation de sortie d’un second cycle, susceptible d’être le même, qui retourne la même paire de verticales sur la même interface. Entre ces deux mouvements, chaque couche peut parcourir librement sa classe horizontale pour préparer le témoin de sortie. Les deux autres couches gardent leur classe. Un rattachement est accepté seulement si la classe de destination est déjà reliée à P. Cette construction rattache 264 petites composantes. Il reste alors quatre orientations.

**Les quatre derniers états.** Chacun constitue seul une classe produit. En partant de son mot complet, le programme essaie quatre retournements de la forme \(S,H_1,H_2,S\). Le cycle \(S\) utilise des verticales et les deux \(H\) sont horizontaux. Le vérificateur teste les bits le long du cycle avant chaque pas. Le dernier retournement rétablit le masque vertical initial. Les quatre arrivées sont dans des classes déjà reliées à P. Les étiquettes des quatre cycles de chaque chemin sont imprimées par la commande de reproduction.

| Masque du départ singleton | Classe produit de l’arrivée vérifiée |
|---:|---:|
| 14 790 | 117 305 |
| 25 500 | 191 328 |
| 40 035 | 291 745 |
| 50 745 | 361 572 |

## Reproduire le certificat

Depuis la racine du dépôt, fournir au vérificateur les couples issus du [générateur historique](../../../experiences/reseau_glace.py).

```sh
c++ -O3 -std=c++17 -Wall -Wextra -pedantic laboratoire/07_EXPERIMENTS/CYC-0056/colonnes.cpp -o /tmp/pnp56-colonnes
python3 -B -c 'from experiences.reseau_glace import reseau; print("\n".join(f"{a} {b}" for a, b in reseau(4)[1]))' | /tmp/pnp56-colonnes
```

La dernière ligne doit indiquer `États uniformes restant hors certificat : 0`. Le programme vérifie la cohérence de la numérotation, la couverture du pont entre références et l’absence de dépassement de capacité lors du dénombrement.

La version déposée, compilée avec Apple Clang 21.0.0 en optimisation O3, a utilisé 15,85 s de temps écoulé, 12,29 s de temps processeur utilisateur, 0,34 s de temps système et un pic de 485 408 768 octets de mémoire résidente. La mesure commence après compilation, avec les 256 couples déjà exportés. Les sorties ont également été comparées octet par octet à celles d’une exécution antérieure du calcul.
