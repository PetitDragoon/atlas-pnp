# Du profil de CYC-0059 à P, orientation par orientation

Depuis la racine du dépôt, exécuter la commande suivante avec Python 3 et un compilateur C++17.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0064/reproduire.py
```

Le [pilote](reproduire.py) vérifie l’empreinte du noyau de CYC-0056, compile le [calcul du quotient](profil.cpp) dans un répertoire temporaire et lui transmet les 256 couples du générateur d’origine. Les quatre cardinaux de couches de chaque masque de départ sont comparés séparément au calcul indépendant par [matrices de ligne](b_comptage.py). Les 6 864 comparaisons retrouvent les mêmes quadruplets d’entiers. [Sortie conservée](../RESULTS/CYC-0064-profil.txt)

## Domaine compté

Écrire les interfaces (U,U,V,V), avec V = U XOR 0x0401. U et V contiennent chacun une des positions 0 et 10 et se partagent les mêmes sept positions supplémentaires dans un ensemble de quatorze. La couche 0 impose le bit observé 1 à la liaison d’étiquette 0. Les positions et les couches restent étiquetées.

| Colonne parmi 0 et 10 qui appartient à U | Masques U réalisables | Classes produits au poids huit | Orientations complètes au poids huit |
|---|---:|---:|---:|
| 0 | 3 432 | 19 126 | 249 708 928 574 |
| 10 | 3 432 | 19 902 | 935 872 198 154 |
| **Total** | **6 864** | **39 028** | **1 185 581 126 728** |

Les classes sont des produits de quatre composantes connexes horizontales aux bords prescrits. Le produit des effectifs compte les orientations étiquetées, et des produits différents sont disjoints. Les deux affectations du tableau sont calculées séparément. La liaison observée et la verticale de sa colonne sont deux liaisons différentes.

## Deux façons de vérifier le raccord

Les 903 supports simples cachés comprennent les quatorze octogones droits des colonnes communes. On retient pour le graphe auxiliaire ces quatorze supports et les cycles horizontaux. Les réglages de couches sont indépendants. Une transition de colonne est inscrite lorsque les quatre couches admettent simultanément un témoin pour cet octogone précis. Avant et après le XOR, les quotas aux sommets de l’octogone forcent une entrante et une sortante le long du cycle. Il est donc dirigé au moment de l’inversion. Dans une classe, tout représentant atteint les quatre témoins en préparant les couches successivement. Cette propriété se compose le long d’un chemin de classes.

Aux poids intermédiaires, le calcul inclut tous les masques de la forme indiquée, avec un nombre quelconque de positions communes. Parmi les 144 416 classes produits obtenues, exactement deux composantes touchent les départs. Dans chacune il y a une classe de poids 1 et une de poids 15 au moins. CYC-0056 rattache à P tout état complet de ces secteurs. Le contrôle final trouve zéro classe initiale et zéro orientation initiale hors raccord. [Comparaison par colonne exceptionnelle](c.md) · [Théorème sur les poids extrêmes](../../05_PROOFS/DRAFTS/CYC-0056.md)

Le [calcul A](a.cpp) donne aussi un départ précis pour sortir de chaque composante vers quatre masques égaux. La préparation conserve le profil et D = 4. Dans la première composante le suffixe est le chemin de CYC-0059. Dans la seconde, chaque étiquette de ce chemin est translatée de (2,2) dans sa couche. Cette translation déplace l’observation. Le mot traduit est donc contrôlé avec la vraie lecture, et les quatre cycles traduits sont vérifiés dans le catalogue caché d’origine et dans le sens courant. Les désaccords du tableau sont calculés sur le tour complet des quatre interfaces.

| Étape du suffixe | Quatre masques du premier témoin | Quatre masques du second témoin | D |
|---:|---|---|---:|
| 0 | 522f 522f 562e 562e | 8f58 8f58 8b59 8b59 | 4 |
| 1 | 522f 522f 52ae 562e | 8f58 8f58 ab58 8b59 | 6 |
| 2 | 522f 522f 52ae 52ae | 8f58 8f58 ab58 ab58 | 4 |
| 3 | 522f 522f 522f 52ae | 8f58 8f58 8f58 ab58 | 4 |
| 4 | 522f 522f 522f 522f | 8f58 8f58 8f58 8f58 | 0 |

Pour reproduire cette seconde voie, compiler et exécuter depuis la racine. L’état de départ du suffixe est explicitement rattaché à sa composante par ses quatre mots horizontaux. Chacun des deux états terminaux a quatre masques égaux. Le programme exige que les deux sorties couvrent des composantes distinctes et épuisent celles de tous les départs. [Rapport et numérotation des classes](a.md)

```sh
c++ -std=c++17 -O3 laboratoire/07_EXPERIMENTS/CYC-0064/a.cpp -o /tmp/pnp64-sorties
python3 -B -c 'from experiences.reseau_glace import reseau; print("\n".join(f"{a} {b}" for a,b in reseau(4)[1]))' | /tmp/pnp64-sorties
```
