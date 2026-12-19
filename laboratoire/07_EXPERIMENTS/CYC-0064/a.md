# Rapport scellé A · Fibre du profil 0401 au poids huit

**Oui.** Les 1 185 581 126 728 orientations complètes du domaine rejoignent P. La réunion de composantes horizontales par les octogones des colonnes communes donne deux composantes auxiliaires. Chacune contient le départ d'un chemin de quatre retournements vers quatre masques égaux. Ces quatre pas commencent après la préparation du témoin dans sa composante.

## Domaine et quotient

Écrire les quatre masques sous la forme (i,i,j,j) avec j = i XOR 0x0401. Le poids huit de i et de j impose une seule unité de i sur les colonnes 0 et 10. Il existe donc 2 × C(14,7) = 6 864 masques initiaux possibles. Pour les trajets auxiliaires, autoriser les 2 × 2^14 choix qui gardent exactement une unité sur la paire et conservent la différence prescrite. Les quotas imposent, dans la couche k, un poids horizontal de 2 moins le bit de l'interface k en chaque A, et de 2 moins le bit de l'interface k+1 en chaque B. Le bit de la liaison 0 vaut 1 dans la couche 0.

Appliquer à chaque paire de bords la procédure de [CYC-0056](../CYC-0056/colonnes.md). Elle énumère toutes les orientations horizontales satisfaisant les quotas, puis calcule par parcours leurs composantes sous les cycles horizontaux cachés de longueur au plus huit. Chaque quadruplet de composantes de couches est un produit connexe. À masques fixés les couches ont des choix indépendants et les mouvements horizontaux d'une couche préservent les trois autres. Les effectifs de leurs produits dénombrent exactement les orientations complètes.

## Réunions par une colonne commune

Pour chaque c hors de la paire {0,10}, retourner ensemble les quatre verticales et les quatre horizontales de type 0 de la colonne c. Le programme vérifie la présence de chacun de ces quatorze octogones au catalogue des cycles simples cachés de longueur au plus huit. À la source de masques (i,i,j,j), la destination retourne le bit c dans chacun des quatre masques. Pour chaque couche, relier deux classes lorsqu'un mot horizontal dans la première, après XOR au bit 4c, appartient à la seconde avec les nouveaux bords. Une arête entre produits exige les quatre relations pour le même octogone. On choisit simultanément un témoin dans chaque couche, puis on les atteint à partir de tout état du produit par des mouvements horizontaux. La source et la destination respectent les quotas. À chaque sommet de l'octogone elles diffèrent sur deux liaisons qui doivent porter des bits opposés en orientation A vers B. Les bits alternent donc tout autour du cycle biparti, ce qui permet effectivement le retournement. La relation et ses chemins sont réversibles.

L'union exhaustive donne le tableau suivant. La taille des deux composantes inclut les poids intermédiaires. L'absence d'arête entre elles dans ce sous-graphe suffit pour le décompte et ne constitue pas un invariant du graphe complet.

| Ensemble énuméré | Effectif |
|---|---:|
| Masques initiaux réalisables | 6 864 |
| Classes produits au poids huit | 39 028 |
| Orientations au poids huit | 1 185 581 126 728 |
| Classes produits tous poids dans le domaine auxiliaire | 144 416 |
| Classes dans la composante du témoin CYC-0059 | 73 880 |
| Classes dans celle du témoin translaté | 70 536 |

## Deux sorties vers P

Le [témoin de CYC-0059](../../05_PROOFS/DRAFTS/CYC-0059.md) part de i = 0x522f. Son deuxième exemplaire est translaté de (2,2) dans chaque couche. Cette translation échange les colonnes 0 et 10. Comme elle déplace aussi la liaison observée, le programme vérifie explicitement dans le modèle original le bit observé du second départ ainsi que le caractère caché de chacun des quatre supports translatés. Pour les deux départs, il retrouve la classe de chaque mot horizontal parmi les mots réalisables. Il contrôle ensuite le sens dirigé des cycles au moment de chacun des quatre retournements et l'égalité des quatre masques à l'arrivée. Le premier départ est dans la classe produit n°48 435, le second dans la n°81 122. Les numéros sont indexés à partir de zéro sur le domaine auxiliaire en ordonnant les i croissants, puis les quatre identifiants locaux lexicographiquement, chaque classe locale étant ordonnée par son plus petit mot. Les deux témoins épuisent les deux composantes auxiliaires. Le théorème de CYC-0056 rattache leurs arrivées à P. La conclusion porte uniquement sur la famille initiale spécifiée pour la période quatre.

## Reproduction

Depuis la racine du projet, le [vérificateur](a.cpp) se compile en C++17 avec Apple Clang. Il réutilise directement la construction du graphe, le catalogue des cycles et les routines de partition et de transfert du [vérificateur validé de CYC-0056](../CYC-0056/colonnes.cpp).

```sh
c++ -std=c++17 -O3 -Wall -Wextra -pedantic laboratoire/07_EXPERIMENTS/CYC-0064/a.cpp -o /tmp/pnp64a-check
python3 -B -c 'from experiences.reseau_glace import reseau; print("\n".join(f"{a} {b}" for a,b in reseau(4)[1]))' | /tmp/pnp64a-check
```

La dernière ligne vaut `Classes initiales restant à rattacher : 0`. La mesure de l'exécution après compilation est de 7,63 s écoulées (7,12 s CPU utilisateur et 0,24 s système). La mémoire maximale n'a pas été mesurée.
