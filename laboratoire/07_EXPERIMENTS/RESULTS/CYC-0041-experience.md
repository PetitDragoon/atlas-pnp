# Expérience CYC-0041 du 28 novembre 2026

Le programme `laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py` se rejoue depuis la racine avec `python3 -B laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py`. Il utilise la bibliothèque standard et l’énumérateur C++17 de CYC-0039. Les minima des 65 536 tables sur quatre entrées sont recalculés. Le relevé `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt` est identique octet pour octet sur deux exécutions. Le dernier rejeu a pris 2,96 secondes murales, compilation comprise.

## Les 240 partenaires

Avec x en bit de poids faible, b★ vaut 0x89. L’orbite obtenue en permutant et polarisant les entrées et en complémentant la sortie contient 48 octets de taille trois. L’énumération des 30 octets à deux variables essentielles et des huit basculements donne 144 partenaires de taille deux et 96 de taille trois. Ces derniers appartiennent tous à l’orbite de b★. Ils proviennent à parts égales des sources affines et des autres. Six sources ont degré zéro et les 24 autres ont degré six lorsque le fond du cycle assure que la première classe de partenaires est à M+1 et la seconde à M+2.

Une épreuve distincte porte sur chacun des dix fonds bivariés essentiels, de coût un. Pour chacun des 2 400 couples fond–incidence, la cible dépend de cinq variables. Tout DAG à quatre portes sur cinq variables essentielles est un arbre où chaque variable apparaît une fois, par le décompte des fils. Le programme construit toutes ses tables normalisées en combinant les partitions disjointes de chaque support et les cinq portes binaires normalisées. Il reconnaît exactement les 1 440 cibles d’incidence ternaire de taille deux. Les 960 restantes coûtent exactement cinq, la réalisation par deux sous-circuits et un XOR donnant la borne haute. Ces tests ne quantifient que sur les fonds bivariés.

## Connexité du panel et audit du solde

Les 72 différences extérieures fortes du panel à 49 dépendent chacune des trois pivots. Dans l’écriture b⊕wd, chaque pivot apparaît donc dans au moins un monôme contenant w. La transformée de Möbius et la fusion des supports le confirment sur les 18 432 positions de ces 72 orbites. Parmi elles, 10 192 sources sont de taille locale six. Les effectifs de degrés 0, 1, 2, 3, 4, 6 et 7 valent respectivement 6 544, 1 824, 1 440, 96, 240, 16 et 32.

À n=M=4, p=2, la boule a 13 624 fonctions et la sphère 10 624 sources, toutes admises dans R. Les 114 orbites fortes contiennent 5 896 sources. Avec le dénominateur commun 8V=108 992, les numérateurs sont 9 056 pour les 5 584 sources en bloc de quatre, 864 pour les 240 sources de type 2+1, et 576 pour les 72 sources à une fictive. Les autres secteurs sont vides. Le solde total vaut 164/1703. Les 72 sources à une fictive atteignent j=8. Sur les 65 536 tables, tous les découpages des quatre triples en blocs communs, 2+1, 1+1+1 et nombres de fictives concordent avec les coefficients de comptage. Sur les tables multivariées, au rayon propre de chacune, les 30 cas à deux fictives du triple ont j=0 et tous les cas à une fictive ont j pair.

## Code sur les supports marqués

À n=M=3 les 4 320 messages de tous les couples (k,r) tels que 2≤kr≤3 sont décodés sans collision. À n=M=4, les couples (1,2), (2,1) et (2,2) donnent ensemble 20 352 messages décodés. Dans 960 cas, l’image présente deux composantes de la taille recherchée. La marque du support distingue le remplacement, y compris lorsque la décomposition initiale a plusieurs blocs de taille deux. Chaque image appartient à la boule. Par un autre comptage sur les tables, la borne de moment utilisant le nombre réel de blocs de taille kr est vérifiée pour tous les couples admissibles à n=4 et pour tous les rayons de 4 à 7.

Pour k=1,2,3,4, les populations étiquetées connexes normalisées sont 1, 4, 96 et 31 840. La somme exacte des majorants de queue, avec C(v,3)=0 pour v<3, donne les plafonds suivants, arrondis vers le haut à six décimales. La dernière colonne provient de l’addition des fractions avant arrondi.

| n | k=1 | k=2 | k=3 | k=4 | k=1 ou 2 |
|---|---:|---:|---:|---:|---:|
| 49 | 0,160967 | 0,266299 | 0,700918 | 1,000000 | 0,427265 |
| 52 | 0,154543 | 0,252250 | 0,674226 | 1,000000 | 0,406793 |

Les coefficients du bloc de quatre dans la sphère sont 6/2303 et 1/425. Pour les trois singletons essentiels, les bornes sur la boule sont 1/27636 et 1/31200. Les fractions exactes de tous les plafonds de contact figurent dans le relevé.

## Blocs de taille au moins cinq et interpolation

La récurrence avec variables fictives donne D₄(h) identique au dénombrement direct pour h=0,…,4. Aux rayons prescrits, le minorant de volume issu des couches alternées de CYC-0039 donne D₄₉(3)/V₄₉<2⁻⁴⁸, puis D₅₂(3)/V₅₂<2⁻⁵³. Pour les arbres ET/OU monotones, l’énumération directe par partitions disjointes donne 2, 8 et 52 fonctions monotones sur deux, trois et quatre variables, puis 8, 64 et 832 fonctions unates en autorisant les polarités. Les coûts exacts sont 1, 2 et 3. Dans la récurrence d’arbres de la démonstration, F₀=F₁=1 et Fₙ=2cₙ pour n≥2. En comparant Dₙ(4) à 2ⁿ⁺¹cₙ par produits entiers, la masse sans bloc de taille au moins cinq est strictement inférieure à 1/256 puis 1/512. Les fractions exactes de ces majorations se trouvent dans le relevé. Les évaluations utilisent des minorants prouvés de V, sa valeur à chacun des deux grands repères reste inconnue.

L’identité de Taylor utilisée pour le déficit sur les grands blocs est linéaire en la table. À quatre entrées, ses deux membres concordent sur les 16 indicatrices, les 16 points de base et les 16 déplacements, soit 4 096 comparaisons. RM(3,4) est l’hyperplan des tables de poids pair. Sur toutes les tables impaires, la distance relative vaut 1/16 et la somme des quatre minorités de face vaut 2. Sur toutes les tables paires, ces deux quantités s’annulent. Cette épreuve finie est distincte du contrôle de l’argument pour n arbitraire. Le solde total aux deux grands repères et le passage au seuil η restent ouverts.
