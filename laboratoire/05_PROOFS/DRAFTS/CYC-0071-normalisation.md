# CYC-0071 · Simulation de tout cycle caché par normalisation vers P

**Théorème du 29 novembre 2026.** Sur le réseau étiqueté de glace Ih de période quatre avec la seule lecture 0 de A vers B, toute orientation à deux entrées et deux sorties par site rejoint \(P\) par retournements de cycles simples cachés dirigés de longueur six ou huit. Par conséquent, dans toute orientation compatible, on peut retourner exactement les arêtes de tout cycle simple caché dirigé, quelle que soit sa longueur. La suite construite peut modifier temporairement des arêtes extérieures au cycle.

## Deux réductions

Pour un décagone à corde cachée, ses deux arcs ont chacun cinq arêtes car le réseau est de maille six. Dans l’état courant la corde ferme en cycle dirigé l’un des arcs. Après ce premier hexagone son sens est inversé et elle ferme le second arc. Le deuxième hexagone restaure la corde et achève l’inversion. Les deux mouvements sont minimaux. Pour le support sans corde de CYC-0056, la [preuve par le passage 144–149](CYC-0071.md) prépare un chemin dirigé de deux liaisons depuis chaque extérieur compatible, inverse les deux parties et défait la préparation. Elle s’applique aux deux sens du décagone.

Cette première preuve couvre 2 393 supports sur 5 166. Il existe même 375 supports dont le masque ne s’écrit pas comme la différence symétrique de deux supports courts. La preuve qui suit traite simultanément ces 375 et les autres supports. Elle donne un chemin jusqu’à un état de référence commun.

## Règles de descente

Codons l’orientation par le mot de 256 bits \(x\), un bit 1 représentant une flèche de A vers B. Le numéro d’arête est sa position à partir du bit faible. Dans \(P\), les types 0 et 1 pointent vers B, soit \(P_e=1\) pour \(e\bmod4\in\{0,1\}\). Le générateur et le vérificateur contrôlent les quotas et la lecture de \(P\). Avec \(z=x\mathbin{\mathrm{xor}}P\), ordonnons les états par le couple
\[
       \rho(x)=(\mathrm{popcount}(z),z)
\]
dans l’ordre lexicographique, le second terme étant un entier non signé. La première composante compte les flèches qui diffèrent de \(P\). La deuxième départage deux mots à même distance.

Une règle contient une liste de un à cinq cycles courts et précise leur sens au moment de chaque pas. Les supports viennent du parcours des cycles simples du [graphe marqué](../../07_EXPERIMENTS/CYC-0071/b_supports.py) après retrait de 0. Leur ordre dans le fichier est celui des masques numériques croissants, avec indices à partir de un. Un indice positif prescrit le motif alterné dont les positions paires sont à un dans le parcours canonique. Un indice négatif prescrit son complément.

Soit \(S\) l’union des supports de la liste. Pour reconstruire le motif initial \(b\) sur \(S\), défaire en pensée les changements de bits des pas précédents dans chaque sens prescrit. Si une arête revient, les valeurs initiales ainsi requises doivent coïncider. Le [vérificateur](../../07_EXPERIMENTS/CYC-0071/normalisation.py) contrôle cette cohérence, puis rejoue les pas sur \(b\). Il vérifie leur directivité et la baisse stricte de \((\mathrm{popcount},\mathrm{entier})\) pour le désaccord restreint à \(S\) entre le début et la fin de la liste. Chaque mot complet qui vérifie \(x\mathbin{\&}S=b\) autorise exactement le même trajet sur \(S\). Les bits extérieurs sont identiques au début et à la fin. Leur contribution s’ajoute aux deux poids et, sur les positions disjointes, aux deux entiers. La comparaison locale implique donc \(\rho(x_{\mathrm{fin}})<\rho(x)\). Le rang peut évoluer librement entre ces deux instants. Chaque pas préserve les quotas parce qu’il touche une flèche entrante et une sortante par sommet du cycle.

| Longueur de la liste | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Règles contrôlées | 903 | 23 894 | 18 752 | 8 614 | 1 824 |

Le [catalogue compressé](../../07_EXPERIMENTS/CYC-0071/descentes.txt.gz) fournit les 53 987 listes. Des transformations de coordonnées et des recherches de chemins ont servi à les découvrir. Chaque liste livrée est contrôlée sur le graphe étiqueté original avec l’arête 0 retirée. La preuve n’identifie aucun état par symétrie.

## Exhaustivité du catalogue sur les orientations complètes

Une formule à 256 variables encode un état hypothétique qui échappe à la descente. La variable DIMACS \(e+1\) représente le bit \(x_e\).

| Clauses | Nombre | Traduction |
|---|---:|---|
| Lecture | 1 | Fixer \(x_0=1\). |
| État autre que \(P\) | 1 | Une disjonction exige au moins un bit différent de sa valeur dans \(P\). |
| Quotas | 1 024 | À chaque site, pour chaque triplet de ses quatre incidences, interdire trois zéros et trois uns. Il reste exactement deux bits à un. |
| Aucune règle applicable | 53 987 | Pour chaque motif \(b\) sur \(S\), une clause exige au moins un bit de \(S\) différent de \(b\). |

La CNF de 55 013 clauses a pour SHA-256 `0c85ba361db2dd4079962da88cc966e2480dc6eb6d6126fa1dc82635e501ce81`. Elle est insatisfiable. La [procédure de reproduction](../../07_EXPERIMENTS/CYC-0071/normalisation.py) reconstruit les clauses depuis les listes signées, fait produire la trace LRAT par CaDiCaL et la transmet au [contrôleur C++](../../07_EXPERIMENTS/CYC-0071/verifier_rup.cpp). Pour chaque clause ajoutée, ce dernier pose la négation de ses littéraux, vérifie les propagations unitaires indiquées et exige un conflit avant d’accepter l’ajout. La dérivation de la clause vide conclut. Le [compte rendu de contrôle](../../07_EXPERIMENTS/CYC-0071/formalisation.md) donne une vérification indépendante.

Ainsi, tout état compatible différent de \(P\) admet au moins une règle. Sa dernière orientation reste compatible et a un rang strictement moindre. Une descente infinie est impossible sur cet ensemble fini. Tant que \(P\) n’est pas atteint on peut continuer. Le seul état terminal est donc \(P\).

## Restauration exacte et portée

Soit \(C\) un cycle simple caché dirigé dans \(x\) et \(y=x\mathbin{\mathrm{xor}}m_C\). Puisque chaque site de \(C\) y porte une entrée et une sortie, \(y\) respecte les quotas. Comme \(0\notin C\), il respecte encore la lecture. Normaliser \(x\) vers \(P\), puis parcourir à l’envers le chemin de normalisation de \(y\) vers \(P\). Un cycle qui vient d’être retourné reste dirigé dans le sens opposé. Le deuxième trajet est donc légal à chaque pas. Le point d’arrivée est \(y\), qui coïncide bit pour bit avec \(x\) hors de \(C\).

Le raisonnement couvre les 5 166 supports décagonaux pour leurs deux sens et tout extérieur compatible. Il s’étend à toute longueur de cycle sur ce réseau et à toute paire d’états de cette fibre. La limite de cinq porte sur une règle de descente. Un chemin peut en appliquer plusieurs. La distance minimale entre deux états, la hauteur optimale des détours au poids huit et l’extension à d’autres périodes demandent des arguments distincts.

## Reproduction depuis la racine

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/normalisation.py --prouver
python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/normalisation.py --mot 3333333333333339333333333333333a333333333333333a36653666555366c3 --cycle 1,12,13,8,9,4,7,193,192,3
```

La seconde commande contrôle et imprime les 31 mouvements obtenus pour le témoin sans décomposition en deux supports. Son chemin le plus court a sept mouvements. Le calcul de couverture et le chemin vers \(P\) ne supposent aucune borne préalable sur le nombre de pas. [Sept mouvements et certificat de distance](../../07_EXPERIMENTS/CYC-0071/b_verifier.py)
