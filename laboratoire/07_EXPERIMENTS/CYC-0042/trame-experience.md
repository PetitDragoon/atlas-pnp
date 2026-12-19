# Implantation contrôlée par le programme

La période est n=2m. Numérotons 0, 1, 2, 3 les liaisons d'un A vers le B de sa cellule, le B décalé en x, le B décalé en y et le B de la couche précédente. Orientons par référence les types 0 et 2 de A vers B, les types 1 et 3 de B vers A. Chaque site appartient à deux parcours, le premier avec les types 0 et 1, le second avec les types 2 et 3. Un bit vaut 1 si la flèche physique suit ce sens de parcours.

Dans la couche k, gardons comme ligne Hₖ le premier parcours à y=−(k mod 2). Après deux pas, il change x d’une unité et visite tous les A de cette ligne. Pour chaque x, gardons une colonne Vₓ. Elle passe à chaque couche k par A(x,−(k mod 2),k), puis par son voisin B décalé en y et par le A de la couche suivante. Le B a pour ordonnée (k mod 2)−1. La colonne se referme après n couches. Les H et V se coupent exactement au A précisé pour chaque (k,x). Les deux ordonnées sont distinctes modulo n même pour n=2.

Écrivons (h,v) pour les bits sur les deux portions précédant un site et (h',v') pour les deux portions le suivant. La règle de glace est h+v=h'+v'. Ses six états sont les quatre transmissions sans changement et deux échanges opposés. Appelons S l’échange (0,1) vers (1,0) et T son inverse. En dehors des croisements actifs, autorisons seulement la transmission de poids 1 avec bit nul sur tout parcours inactif. Tous les poids non spécifiés valent zéro.

| Croisement Hₖ,Vₓ | États de poids non nul |
|---|---|
| k<m et x<m | Les quatre transmissions ont poids 1, S a poids Xₖₓ. |
| (k,x)=(i,m+i) ou (m+i,i), pour i<m | Seulement T, de poids 1. |
| (k,x)=(m+i,m+i), pour i<m | Seulement S, de poids 1. |
| Autres croisements | Seulement les quatre transmissions, de poids 1. |

Sur une ligne principale le bit monte de 0 à 1 à chaque S et redescend à l'unique T imposé. Le nombre de S sélectionnés vaut donc un. Sur une colonne principale, les signes sont inversés et le même comptage impose exactement un choix. Ainsi les indices des S variables forment une permutation. Réciproquement, sur chaque parcours actif, principal ou auxiliaire, une permutation prescrit un S et un T, qui imposent tous les bits sur les deux arcs de ce parcours, quel que soit leur ordre cyclique. Tous les parcours inactifs ont le bit 0. On obtient une seule orientation, de poids le produit des X choisis. La preuve inclut le fond et les raccords. La construction écrit six entrées sur chacun des 2(2m)³ sites en O(m³) opérations sur indices.

La somme générique appartient à VNP. On somme sur un bit par liaison. À chaque site et pour chacune des six configurations, l’indicatrice d’égalité à ses quatre bits est un produit de facteurs b ou (1−b). La somme locale de ces indicatrices multipliées par leurs poids donne le poids voulu, y compris zéro pour une configuration interdite. Le produit sur tous les sites possède un circuit et un degré de taille polynomiale dans n. Avec la projection ci-dessus et la VNP-complétude du permanent sur les rationnels, la famille à six poids indépendants par site est VNP-complète sur ce corps.
