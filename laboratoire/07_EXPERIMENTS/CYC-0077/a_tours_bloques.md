# Complément A · Un état bloque tous les tours bichromes

Le mot étiqueté inscrit dans [le vérificateur](a_tours_bloques.py) est une orientation de la tranche où toutes les arêtes de type 0 vont de A vers B. Chaque sommet a deux sorties. Dans cet état, les six feuillets sont immobilisés et les 105 tours bichromes cachés des types \((0,t)\), pour \(t=1,2,3\), sont tous bloqués.

Pour chaque type \(t\), les arêtes des types 0 et \(t\) forment un graphe de degré deux. Son exploration donne 36 composantes, chacune de 12 sites et 12 arêtes. L'une contient l'étiquette 0. Dans chacun des 35 autres tours, au moins une arête de type \(t\) a déjà le bit 1, de même que toutes les arêtes de type 0. Cette paire de valeurs empêche l'alternance sur le tour.

L'exploration dirigée du graphe privé de l'étiquette 0 part du sommet de plus faible indice de chaque cycle. Elle prolonge uniquement les préfixes simples jusqu'à longueur douze. Elle trouve respectivement 91, 91, 259 et 406 cycles dirigés aux longueurs 6, 8, 10 et 12. Chacun contient une arête de type 0, ce qui exclut tout premier mouvement interne, dans chacun des six feuillets. L'hexagone d'étiquettes \((5,4,151,148,145,147)\) fournit un premier mouvement autorisé.

Cette orientation oblige donc à employer un mouvement externe qui mélange au moins trois types. Tout protocole qui y commence par un déplacement interne, un tour bichrome caché ou deux tels tours exécutés successivement échoue au premier pas. La séparation de cette orientation et de P dans la fibre complète demeure indéterminée par ce témoin.

Commande de contrôle depuis la racine du projet : `python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/a_tours_bloques.py`.
