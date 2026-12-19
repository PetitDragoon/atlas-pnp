# De chaque orientation de désaccord quatre à une ancre

Le réseau périodique est construit par `reseau(4)` avec les 256 numéros de liaison d’origine. Le bit 1 indique le sens de A vers B. Le cycle commence par les 105 paires de colonnes qui ne contiennent pas 0. Le tour droit de la colonne 0 utilise l’arête horizontale observée. Une préparation se compose de cycles cachés horizontaux et des tours droits des colonnes communes distinctes de 0, soit treize supports de colonne si 0 est commune, quatorze sinon. Un support ne peut être retourné que dans un état où il est dirigé.

## Couverture

Le nom d’un profil est constitué des deux jonctions changées et des deux colonnes échangées. Les jonctions se lisent entre les interfaces k et k+1 modulo quatre. Une paire de jonctions voisines délimite une plage d’un étage et une plage de trois, une paire opposée deux plages de deux. Les quatre lignes suivantes répartissent des orientations étiquetées disjointes. Le nombre résiduel indique l’état avant les détours.

| Colonne 0 | Jonctions | Profils | Orientations complètes | Classes de départ sans ancre de préparation | Orientations dans ces classes |
|---|---|---:|---:|---:|---:|
| Commune | voisines | 420 | 540 925 762 834 128 | 2 408 | 26 492 032 |
| Commune | opposées | 210 | 228 299 860 121 872 | 84 | 658 480 |
| Échangée | voisines | 60 | 77 275 108 976 304 | 424 | 4 311 640 |
| Échangée | opposées | 30 | 32 614 265 731 696 | 18 | 366 432 |
| **Total** | | **720** | **879 114 997 664 000** | **2 934** | **31 828 584** |

Les 2 934 classes résiduelles donnent 1 083 sorties en un cycle, 1 559 en deux et 292 en trois. Parmi ces sorties, 971 aboutissent à quatre masques égaux et 1 963 à une classe dont la préparation atteint un poids extrême. Ces longueurs comptent les pas du représentant choisi jusqu’à une ancre ou une classe marquée. Les réglages horizontaux et la suite vers P peuvent prendre d’autres pas. Les 720 profils sont couverts en totalité.

## Vérifier depuis toute orientation

Les quadruplets de composantes horizontales forment une partition des orientations complètes à masques fixés. Les quatre réglages se font à bords prescrits, couche après couche. Pour une colonne donnée, le programme recherche exactement les paires de composantes qui contiennent un mot et son XOR de la liaison intérieure de cette colonne, avec les nouveaux bords. Le choix de quatre témoins locaux compatibles avec ce même tour donne une orientation complète source et une orientation complète destination. La conservation du quota au sommet où deux liaisons ont changé impose l’alternance sur l’octogone. Ainsi le tour est dirigé, et de tout représentant du produit on peut atteindre le bon témoin par des mouvements horizontaux. Le raisonnement s’itère le long de toute chaîne du quotient.

Dans chaque secteur, les colonnes échangées gardent leur phase. Lorsque 0 est commune, sa valeur verticale reste fixe. Le calcul d’unions relie les produits pour chaque tour disponible. Une composante est marquée dès qu’elle contient une classe de poids 1 ou de poids 15. Toutes ses orientations atteignent P par CYC-0056. Pour les composantes non marquées, l’inventaire extrait chaque classe produit initiale et prend le mot horizontal minimal dans chacune de ses quatre composantes de couche. La combinaison des quatre mots est une orientation réalisable à masques fixés. Ce point est accessible depuis tous les membres de la classe.

Les sorties sont testées contre le catalogue complet des supports. Une sortie se termine à quatre masques égaux, à un poids extrême, ou dans une classe du domaine initial déjà reliée à une ancre par la seule préparation. Le troisième test utilise l’inventaire **avant tout détour**, sur les 720 profils. Aucune sortie ne dépend du succès d’une autre sortie.

Le rejeu indépendant en Python reconstruit les supports comme unions de deux chemins de même longueur à intérieurs disjoints. Il vérifie le bit 0, les 128 quotas, la simplicité et le sens courant des cycles. Pour classer l’arrivée, il recalcule chaque composante horizontale par parcours direct des mots accessibles avec les cycles effectivement dirigés. Le minimum de chacune des quatre composantes donne une clé canonique. Le nombre de minima résiduels, leurs effectifs et les numéros de racines locales sont recoupés pour chacun des 2 700 secteurs. Le dénombrement indépendant par rangées donne les mêmes effectifs de départ secteur par secteur et les mêmes nombres de quadruplets réalisables profil par profil.

## Reproduire

Le premier appel ci-dessous vérifie les sorties sur les archives. Le second recalcule les 120 paires de colonnes depuis le générateur, compile le noyau de CYC-0056 après contrôle de son empreinte et reconstruit les deux archives dans le dossier indiqué. Les programmes utilisent Python 3.10 ou ultérieur, C++17 et leurs bibliothèques standard. Les quatre travailleurs se partagent les paires sans partager un calcul de composantes.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0070/verifier_detours.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0070/reproduire.py --emplois 4 --sortie /tmp/pnp70-rejeu
python3 -B laboratoire/07_EXPERIMENTS/CYC-0070/bilan.py
```

Chaque ligne de l’[inventaire par profil](../RESULTS/CYC-0070-profils.jsonl) donne les colonnes, les jonctions (masque de quatre bits) et les effectifs des secteurs. `bits_fixes` encode, au masque de l’interface 0, les deux bits exceptionnels et le bit de la colonne 0. Dans l’[archive des sorties](../RESULTS/CYC-0070-detours.jsonl), la racine est locale au profil et au secteur. Les quatre mots horizontaux sont écrits en hexadécimal, du bit fort au bit faible, avec bit local 4c+t pour la colonne c et le type t. Les masques reconstruisent les verticales. Les cycles donnent les numéros des liaisons d’origine dans leur ordre cyclique, avec possibilité de lire la liste dans l’un ou l’autre sens. [Calcul du quotient](profils.cpp) · [Recherche des sorties](detours.cpp) · [Dénominateur indépendant](b.md)
