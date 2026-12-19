# Exploration B · CYC-0070 · 29 novembre 2026

## Objectif

Déterminer le dénominateur exact des orientations complètes de départ, le répartir entre les 720 profils étiquetés et caractériser ce que la préparation par octogones droits autorise lorsque la colonne 0 est commune. Ce contexte a reçu l’énoncé et la carte des obligations.

## Résultats connus

CYC-0056 identifie une orientation de masques fixés à un quadruplet de mots horizontaux indépendants satisfaisant les quotas aux deux extrémités de chaque couche. Il rattache à P tout état complet de poids 1 ou 15 et tout quadruplet de masques égaux. CYC-0064 traite les jonctions 1 et 3, les colonnes 0 et 10 et donne dans cette fibre étiquetée 1 185 581 126 728 orientations de poids huit.

## Approche

Écrivons Jₖ = Mₖ XOR Mₖ₊₁, l’indice étant pris modulo quatre. Puisque les poids des quatre masques sont égaux, chaque Jₖ est de cardinal pair. Leur XOR est nul. Si D = 4, un seul désaccord de cardinal quatre est donc impossible. Deux jonctions distinctes portent le même ensemble de deux colonnes {p,q}. À chacune des jonctions, une colonne sort et l’autre entre, car la cardinalité est préservée. Choisissons j₁ < j₂, p < q, sept colonnes communes positives parmi les quatorze autres et la colonne de {p,q} présente dans M₀. Ces choix déterminent tout le quadruplet par propagation et se lisent en retour sur lui. Il existe 6 × 120 profils et 2 × C(14,7) = 6 864 quadruplets candidats par profil. Les quotas horizontaux peuvent rendre certains choix irréalisables.

Pour chaque bord horizontal (a,b), trancher la couche en quatre lignes périodiques et calculer sa multiplicité par la trace d’un produit de matrices. Le calcul ne fait appel à aucun mouvement ou quotient de composantes, ni à une identification de profils par symétrie.

## Dérivation

Dans la ligne y, pour chaque A d’abscisse x, choisir le mot horizontal (h₀,h₁,h₂) dont la somme est 2 − a(x,y). Les trois bits pointent vers les B des cellules (x,y), (x+d,y), (x,y+d), avec d = −1 aux couches paires et +1 aux impaires. Le bit sortant de ligne est h₂(x). Le quota au B d’abscisse x exige un bit entrant égal à 2 − b(x,y) − h₀(x) − h₁(x−d). Éliminer le choix si une valeur sort de {0,1}. Chaque choix restant augmente d’une unité l’entrée de matrice associée aux deux masques de quatre bits, entrant et sortant. La ligne 0 de la couche 0 impose de plus h₀(0) = 1. On multiplie les quatre matrices dans l’ordre y = 0,d,2d,3d et on prend la trace. La trace ferme la dernière interface de ligne sur la première, sans choix d’un point d’origine supplémentaire. Le produit des multiplicités des quatre couches étiquetées donne exactement les orientations du quadruplet de masques. La somme porte sur des quadruplets disjoints.

| Colonne 0 | Profils | Quadruplets candidats | Quadruplets réalisables | Orientations complètes |
|---|---:|---:|---:|---:|
| Commune | 630 | 4 324 320 | 4 245 564 | 769 225 622 956 000 |
| Échangée | 90 | 617 760 | 609 032 | 109 889 374 708 000 |
| Ensemble | 720 | 4 942 080 | 4 854 596 | **879 114 997 664 000** |

Lorsque 0 est commune, 608 399 100 481 454 orientations ont son bit vertical égal à 0 et 160 826 522 474 546 ont son bit vertical égal à 1. La lecture imposée porte dans les deux cas sur la liaison *horizontale* d’étiquette 0. Le fichier de dénombrement donne les 720 lignes séparément, avec dans chacune le choix de phase à M₀ et la valeur du bit vertical de la colonne 0.

Lorsque 0 est commune, il existe treize colonnes communes distinctes de 0 hors {p,q}. Seuls les tours droits de ces colonnes peuvent être dirigés et cachés. Les tours des colonnes p et q ont des verticales de sens non constant. Le tour droit de 0 contient l’arête observée. Pour une colonne commune c ≠ 0, de valeur verticale z dans les quatre couches, le tour est immédiatement dirigé si et seulement si le bit h₀(c) vaut 1−z dans chacune des couches. Après préparation par mouvements horizontaux, le tour est accessible dans une classe produit si et seulement si chacune des quatre composantes de couche contient un mot satisfaisant ce test. On peut alors préparer les quatre mots indépendamment depuis tout représentant. Une inversion change le poids de +1 ou −1 et conserve les deux colonnes échangées, la phase et les jonctions.

La préparation par mouvements horizontaux et droits conserve le bit vertical commun de 0. Si ce bit vaut 0, les poids algébriquement autorisés vont de 1 à 14. Seul le poids extrême 1 est admissible. Si ce bit vaut 1, la plage est de 2 à 15 et seul 15 est admissible. Les quatre masques ne peuvent devenir égaux par cette seule préparation, car les deux échanges ne changent pas. Lorsque 0 appartient à {p,q}, les quatorze colonnes communes portent un tour caché, et les deux poids extrêmes sont admissibles au niveau des masques. Ces plages découlent de l’addition d’une colonne exceptionnelle positive et des colonnes communes positives. La contrainte de composante intervient encore dans l’atteinte effective des bornes.

## Hypothèses

Les entiers du tableau supposent la période quatre, le réseau biparti de CYC-0056, la vraie liaison 0 orientée de A vers B et les départs de poids huit. L’incidence du générateur donne les décalages de ligne. L’ordre des jonctions est celui du bord A vers le bord B de la couche k. Le comptage du même bord pour les couches 1 et 3 est légitime car elles ont exactement les mêmes trois voisins horizontaux et aucune lecture.

## Points de rupture

Les 87 484 quadruplets vides interdisent de conclure à la réalisabilité à partir de la seule conservation du poids. Un test adverse fixe (M₀,M₁,M₂,M₃) = (0ed9,0ed3,0ed3,0ed9) en hexadécimal. Les multiplicités aux quatre couches sont (0,86,158,102). Le calcul de lignes antérieur de CYC-0064 reproduit ces quatre valeurs. Les treize supports admissibles en colonne 0 commune ne garantissent pas un tour dirigé dans toute classe. Une classe qui manque l’ancre extrême dans le graphe restreint exige d’autres mouvements. Ni ce manque ni une multiplicité nulle ne séparent une orientation existante de P dans le graphe entier.

## Références

[Générateur](../../../experiences/reseau_glace.py) · [Produit des couches et ancres](../../05_PROOFS/DRAFTS/CYC-0056.md) · [Témoin numérique de CYC-0064](../CYC-0064/b_comptage.py) · [Dénombrement C++](b_denombrement.cpp) · [720 profils, séparés par tabulations](b_profils.tsv).

## Prochaine expérience

Comparer le total de chaque ligne, puis les sous-totaux de phase et du bit vertical 0, aux sommes des multiplicités des classes de préparation, avant de conclure au raccord. Un programme qui calcule un recouvrement peut ainsi localiser un écart jusqu’à la paire de jonctions et de colonnes. Le dénombrement se reproduit depuis la racine avec les deux commandes suivantes.

```sh
c++ -std=c++17 -O3 laboratoire/07_EXPERIMENTS/CYC-0070/b_denombrement.cpp -o /tmp/pnp70-denombrement
/tmp/pnp70-denombrement | cmp - laboratoire/07_EXPERIMENTS/CYC-0070/b_profils.tsv
```

## Confiance argumentée

Les quatre facteurs de couche sont calculés par une bijection de lignes, avec contrôles des produits entiers. Trois bords de référence et le total de CYC-0064 sont testés dans le programme. Un quatrième contrôle calcule la couche 0 sans observation. La complémentation de toutes les arêtes échange les deux lectures, la colonne présente dans M₀ parmi {p,q} et le bit vertical en 0. Le total libre dans chaque sous-classe égale donc son total en lecture 1 augmenté du total en lecture 1 dans la sous-classe complémentaire. Le calcul le vérifie pour les 2 880 sous-classes. La complémentation intervient seulement dans ce contrôle de dénombrement. Aucun chemin vers P n’est transporté. Les deux exécutions produisent les mêmes octets. L’empreinte SHA-256 de la table vaut `0ae92220b9876f743e140d858b8cc5ac6e5b526b4c2089bfdceb7f5bf3e47948`.
