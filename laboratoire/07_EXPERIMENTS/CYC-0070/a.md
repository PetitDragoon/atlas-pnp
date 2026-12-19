# Exploration A · Raccord par déplacement d’une interface

## Objectif

Raccorder un produit de composantes horizontales qui n’atteint aucune ancre par les tours droits de colonnes communes. Commencer par un profil où la colonne 0 est commune. Chercher des chemins vérifiables jusqu’à quatre masques égaux, y compris pour les orientations qui n’admettent aucun tour droit après préparation horizontale.

## Résultats connus

CYC-0056, proposition v1, § 1–3, rattache à P chaque état dont les quatre masques sont égaux, ou dont le poids vaut 1 ou 15, avec la lecture 1 de la liaison 0. Les couches à bords fixés se règlent indépendamment. CYC-0064 utilise cette indépendance pour relever les chemins d’un quotient de composantes horizontales. Son calcul complet de connexité des classes produits concernait les jonctions 1 et 3 pour les colonnes échangées 0 et 10. Lorsque la colonne 0 est commune, le tour droit prévu pour elle passe par la liaison lue. Même les treize autres tours droits de colonnes communes peuvent être simultanément bloqués après toute préparation horizontale, comme le montre l’expérience ci-dessous.

## Approche

Régler une interface à la fois. Pour l’interface active k, fixer les deux masques extérieurs L et R des interfaces k−1 et k+1. Contracter les composantes horizontales des couches k−1 et k. Un sommet de bande vaut (M,h,g), où M est le masque en k, h une classe horizontale de bords (L,M) et g une classe de bords (M,R). Pour chaque cycle court caché ayant deux verticales de la seule interface k, changer ses deux bits opposés et calculer les classes horizontales d’arrivée dans les deux couches touchées. Deux bords de bande quelconques peuvent donner un graphe non connexe. La recherche s’arrête seulement sur un chemin effectivement construit, avec pour objectif un masque déjà présent ailleurs dans la pile.

## Dérivation

Pour chaque couche active, retenir une paire de mots horizontaux qui diffèrent sur le support horizontal du même cycle, avant et après changement des verticales. Les deux mots de départ se préparent indépendamment dans les classes courantes, depuis n’importe quelle orientation du produit. Puis les deux configurations complètes satisfont les quotas. Le cycle simple joint donc une entrée et une sortie à chacun de ses sommets. Son retournement est dirigé. Les deux autres couches gardent leur mot. La composition de ces étapes conserve tous les masques extérieurs. Après avoir réglé successivement les interfaces qui diffèrent du masque cible, la pile appartient à l’ancre uniforme de CYC-0056. Le programme reconstruit des retournements horizontaux effectifs entre les témoins successifs. Un second calcul Python rejoue directement chaque cycle, avec sa liste de liaisons étiquetées, depuis le mot complet indiqué.

Pour le profil de jonctions {0,1} et de colonnes {1,4}, les quatre masques sont (s,s⊕18,s,s), et la colonne 0 est commune. Pour chaque classe de chaque couche, on réunit les colonnes communes c≠0 pour lesquelles le bit horizontal de type 0 peut être opposé au bit vertical commun. Un tour droit peut être préparé dans un produit exactement quand c appartient aux quatre ensembles. Sur les 6 864 masques possibles de poids huit, le calcul trouve exactement douze produits où cette intersection est vide. Chacun est une composante singleton du quotient restreint aux mouvements horizontaux et aux tours droits de colonnes communes. Ils contiennent ensemble **132 496 orientations**. Les douze rejoignent les masques égaux par la recherche de bande. Depuis les représentants canoniques, huit témoins utilisent un mouvement, deux en utilisent deux et deux en utilisent neuf. Depuis un autre représentant, il faut ajouter la préparation horizontale nécessaire.

| s | s⊕18 | Produits isolés | Orientations |
|---:|---:|---:|---:|
| 14 790 | 14 804 | 2 | 56 784 |
| 25 500 | 25 486 | 2 | 56 784 |
| 40 035 | 40 049 | 4 | 9 464 |
| 50 745 | 50 731 | 4 | 9 464 |

Par exemple, dans les bords (50745,50731,50745,50745) et les classes (0,0,1,2), l’octogone de liaisons (22,21,83,80,66,65,68,71) atteint directement quatre copies de 50745 depuis le représentant canonique. Pour un deuxième profil, jonctions {1,3} et colonnes {5,15}, la classe (0,0,0,0) des bords (255,255,32991,32991) contient 375 693 120 orientations. Un trajet de onze mouvements depuis son représentant canonique prend les deux interfaces divergentes l’une après l’autre et rejoint le masque uniforme 255. L’ordre initial des colonnes et des couches est conservé dans les deux contrôles.

## Hypothèses

Le calcul utilise le graphe étiqueté reseau(4), la lecture 1 sur la liaison 0, les quotas de glace ainsi que les cycles simples de longueur au plus huit. La factorisation suppose que tous les masques verticaux extérieurs sont fixés pendant chaque recherche de bande. Le rejoueur contrôle les quotas du départ, la lecture, la simplicité, l’orientation courante de chaque support et les quatre masques finaux. Les indices de classes commencent à zéro et suivent l’ordre du plus petit mot de couche établi par CYC-0056. Un autre index doit être converti par un mot témoin de chaque facteur.

## Points de rupture

L’absence de tours droits donne un obstacle réel à la préparation restreinte et suffit à invalider la conjecture que toute telle composante de poids huit contient déjà un poids extrême. Un produit ayant un tour droit autorisé peut encore appartenir à une composante entière sans ancre. La liste des douze produits ne compte que les sommets de degré zéro du profil testé. Les témoins relèvent ces douze obstructions. La recherche de bande borne son nombre de sommets examinés, essaie un chemin par réglage intermédiaire et quelques ordres de réglage. Son échec pour un autre produit laisserait sa connexité ouverte. Il n’y a ni argument d’optimalité des longueurs ni extrapolation aux 720 profils.

## Références

Résultats locaux v1 de [CYC-0056](../../05_PROOFS/DRAFTS/CYC-0056.md) et [CYC-0064](../../05_PROOFS/DRAFTS/CYC-0064.md). [Recherche de bande](a_bandes.cpp), SHA-256 `8a2c9fe3d02ddb2e34ec3e77a1f0ceed69d4a5a99c873a1cde43a53115357dad`. [Énumération ciblée et rejeu sur les liaisons](a_bandes.py), SHA-256 `53673d70659aaf357d87eb98bbfdca0d2b01ccca6ea9eef502e93a1f4622485a`.

## Prochaine expérience

Extraire une classe initiale de chaque composante de préparation sans ancre, en conservant les indices canoniques et les quatre bords. Appliquer `a_bandes.py --liste fichier` à ces représentants. Chaque ligne du fichier contient les quatre masques décimaux puis les quatre numéros de classe. Si la recherche bornée échoue, choisir un autre représentant de la même composante ou autoriser de modifier d’abord une interface déjà conforme. Pour reproduire les deux contrôles ci-dessus, depuis la racine du projet, exécuter les deux commandes suivantes.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0070/a_bandes.py --profil 0 1 1 4 --detail
python3 -B laboratoire/07_EXPERIMENTS/CYC-0070/a_bandes.py --classe 255 255 32991 32991 0 0 0 0 --detail
```

## Confiance argumentée

Le relèvement vaut pour toute classe pour laquelle le programme produit un chemin. Les comptages des douze classes et de leurs orientations reposent sur l’énumérateur fini de CYC-0056. Le contrôle indépendant des chemins physiques ne dépend pas de son catalogue de cycles. Ce rapport fixe le mécanisme et les deux profils explorés avant confrontation avec les deux autres équipes. La couverture globale reste à mesurer par la direction.
