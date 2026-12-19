## Objectif

Mesurer le second moment sur toutes les cibles du contrôle à quatre entrées, puis comparer au seuil uniforme à 49 la masse minimale des cibles pures construites et le maximum que pourrait fournir toute leur famille.

## Résultats connus

Le générateur CYC-0039 certifie le coût minimal de chaque table à quatre entrées, jusqu'au coût 7. CYC-0052 établit la validité des greffes mixtes sur arbres aux rayons locaux 4, 5 et 6 ainsi que leurs multiplicités et les deux bornes du volume V à 49. Le présent calcul reprend ces primitives et recalcule le flux en partant des sources. Il n'appelle aucune recherche des 1 920 noyaux du calendrier.

## Approche

Un triple I laisse une coordonnée w. Pour chaque source de la couche examinée, le programme calcule la différence des deux sections selon w et énumère les huit bascules. Les sources de même différence appartiennent à la même classe. Le test fort compare 36kK² à N² dans les classes de différence de poids pair. Les autres ont poids signé nul. Les degrés aux positions hors source valent zéro. Pour les greffes du repère 49, le test de classe utilise toutes les cibles au rayon suivant, puis le cumul conserve les cibles localement connexes des trois populations de CYC-0052. À quatre entrées, une seconde lecture applique les dérivées aux tables cibles sur les quatre triples.

## Dérivation

Dans le contrôle intégral, V=13 624, A=435 968, |R|=10 624. Les filtres direct et masqué ne retirent aucune source. Chacun des quatre triples compte 114 classes fortes de poids non nul. Les colonnes de masse et de second moment du tableau sont les numérateurs sur A.

| Cibles atteintes | Nombre | P | N | Masse | Solde | A·J |
|---|---:|---:|---:|---:|---:|---:|
| Pures positives | 4 912 | 32 384 | 0 | 32 384 | 32 384 | 32 384 |
| Pures négatives | 384 | 0 | 2 688 | 2 688 | −2 688 | 2 688 |
| Mixtes | 5 120 | 23 808 | 11 520 | 35 328 | 12 288 | 159 616/15 |
| Toutes | 10 416 | 56 192 | 14 208 | 70 400 | 41 984 | 685 696/15 |

Les cibles pures représentent 331/651 des cibles atteintes et 137/275 de leur masse. Leurs masses normalisées sont u₊=253/3406 et u₋=21/3406, avec u=137/1703. Sur les mixtes, J_mix=1247/51090 et X_mix=48/1703. On obtient v=275/1703, X=164/1703 et J=5357/51090. Ainsi |X|≈0,096301 et √(vJ)≈0,130122. Les parties positive et négative des soldes par cible ont masses brutes 46 976 et 4 992. Leur compensation supplémentaire vaut 9 984/A=3/131.

Les 384 pures négatives et 112 pures positives, ces dernières de masse brute 512, ont le même signe d'arrivée possible sur les quatre triples. Pour les 4 800 autres pures positives, les directions portant le signe opposé ne donnent aucune arrivée admissible. Il y a 2 112 de ces cibles avec deux directions positives (masse brute 12 672) et 2 688 avec trois directions positives (masse brute 19 200).

Pour I=(0,1,3), w=x₂, d=0x11, exactement 40 sources à quatre essentielles de coût 3 sont reconnues. Chacune a une arête vers l'ensemble des 72 tables de coût 4 à quatre essentielles ayant une section de type b★. Les 88 arêtes atteignent 48 de ces 72 tables. Les 72 tables ont toutes degré sortant nul comme sources au rayon M de la greffe. Avec 40 degrés positifs et 72 degrés nuls parmi 256, l'écart entre les deux demi-sommes triées vaut au moins 40. En effet, les 40 plus petites valeurs sont nulles et les 40 plus grandes sont positives ; on peut apparier les autres dans l'ordre. Ainsi K≥40, N≤184 et 36·23·40²>184². Le même test s'applique dès que k est assez grand.

Parmi les 48 tables atteintes, 24 ont b de poids pair, chacune avec exactement une de ces arêtes, de signe négatif. Le couple vérifié contient la cible 0x0198 et la source 0x0110. Le poids pair de b annule son coefficient cubique, donc b est quadratique. Après substitution w=Y sur trois feuilles, les six variables du noyau sont essentielles pour les 24 cibles. L'écart à b sur le noyau est Yd de densité 1/32. Comme le fond H est disjoint et de densité t≤1/32, la distance totale vaut 1/32+(15/16)t≤31/512. Le test de tous les cubes donne q_I(G)≥1−16·31/512=1/32 pour **tout** triple de la table complète. Avec chaque arrivée certifiée non nulle, ces cibles sont donc vraiment pures négatives. La transformation des 24 tables quaternaires par permutations des trois pivots et par les 16 translations d'entrée et les deux polarités de sortie donne 288 tables distinctes.

Pour le choix canonique des six places, des marqueurs et des variables de h, la minoration de la masse négative vaut 24 binom(n,6)S/(8TV). Au repère 49, e₃₃=347717494441208655889609784742705293689836535808. Une occurrence du noyau connexe 0x0198 à quatre essentielles et un arbre monotone de racine ET sur les 33 autres, avec polarités d'entrée, donnent S≥binom(37,4)2³³e₃₃=197267864401129477039513138403690946158224600810329983806341120. La borne V_DFS de CYC-0052 donne **J≥u₋≥1,00694·10⁻⁷²**, avec arrondi décimal inférieur.

La récurrence des partitions étiquetées donne (X_s,B_s)=(1,4),(13,44),(249,828) pour s=2,3,4. Ces trois couples concordent avec l'énumération exhaustive des tables normalisées à s essentielles et de coût s−1. Elle donne B₁₂=31 184 364 992 787 612. Pour le rayon 49, chaque cible apporte au plus 1/V et le comptage par composantes donne les plafonds suivants.

| Population de cibles | Plafond de sa contribution à J |
|---|---:|
| Marquages fixés | 176/377210410114563508587 ≤ 4,66584·10⁻¹⁹ |
| Tous les marquages et polarités retenus | 605552640/288744120303589 ≤ 2,09720·10⁻⁶ |

Le deuxième plafond représente environ 22,09962 % du seuil τ²/U≈9,489731680801·10⁻⁶. Au calendrier, le plafond des seules marques fixées est 24 binom(n,6)⌊n/12⌋/(binom(n,12)B₁₂)=O(n⁻⁵). Avec toutes les marques libres, le numérateur du majorant après simplification contient ⌊n/12⌋ et les autres facteurs sont constants.

Le déficit harmonique se calcule sur les trois populations disjointes de CYC-0052. Pour chaque ligne, les nombres sont sommés cible par cible, avant multiplication par la multiplicité B_r.

| Rayon local | Σ pn/(p+n) | Σ 4pn/(p+n) |
|---:|---:|---:|
| 4 | 92 576/15 | 370 304/15 |
| 5 | 8 420 208/455 | 33 680 832/455 |
| 6 | 67 328/21 | 269 312/21 |

Les greffes conduisent à δ=(Σ_r B_r·Σ4pn/(p+n))/(147392 V). Le numérateur de δV vaut 248388853971023840916183865860062788905835655716583527286268278322165434158016771594693640192/455. Avec les deux bornes volumétriques de CYC-0052, 1,22378·10⁻⁴⁸≤δ≤8,88704·10⁻⁶. La fonction 4pn/(p+n) est croissante dans chaque argument positif ou nul, avec prolongement nul à l'origine. La réintégration donne donc J≤v−δ≤U−δ sur **toute** la population.

Le supplément de contrôle structurel parcourt les segments vers la racine. Chaque lettre code le type XOR (X) ou non linéaire (N) et une latérale de taille 1 ou 2. On rejette XX, toute latérale de taille 2 strictement avant une N et les mots ayant au moins deux N dans le suffixe qui suit la première lettre. Pour les longueurs 0, 1, 2, 3, 4, 5, 6, les nombres admis sont 1, 4, 8, 10, 4, 0, 0. Les maxima de feuilles latérales sur les longueurs non vides sont 0, 2, 4, 5, 6. Le mot (N,1),(X,1),(N,2),(X,2) réalise six. Chaque motif rejeté persiste par extension à droite. La vérification de l'égalité avec les extensions des préfixes admis, et l'absence de mot de longueur cinq, épuisent ainsi toutes les longueurs.

Pour e=2, l'énumération des paramètres entiers t≥1, q≥0, t+q≤4 donne au plus 6(2t−1+q)+2q+2t≤50 feuilles dans l'ossature dépourvue des motifs témoins du manuscrit. Un DAG de 50 portes sur 49 entrées essentielles a 51 feuilles après développement. Le passage d'un DAG sans triple témoin à une telle ossature relève du lemme structurel démontré dans le manuscrit.

Le catalogue exact permet aussi d'examiner toutes les petites tables de module privé à s entrées essentielles, de coût s−1 et normalisées à zéro à l'origine. On teste d'une part l'existence d'une paire i,j avec Dᵢⱼf identiquement nul, d'autre part l'existence d'une coordonnée i d'influence Pr[Dᵢf=1]≤3/8. Parmi 57 tables à trois feuilles, 25 ont uniquement la première propriété et 32 uniquement la seconde. Parmi 1 077 tables à quatre feuilles, 149 ont uniquement la première, 416 uniquement la seconde et 512 les ont toutes les deux. La lecture directe des tables vérifie la disjonction dans les deux tailles. Dans un DAG extérieur, l'argument exige que toute influence des variables privées passe par le signal de sortie du module. Ni ce répertoire ni le comptage des segments ne mesurent la proportion de triples qui reçoivent des arrivées admissibles.

## Hypothèses

Les passages du calcul à 49 et au calendrier emploient les preuves de coût exact, la reconnaissance par les composantes XOR, l'admissibilité et la séparation des retraits des familles de la confrontation. Le test de signe sur toutes les directions est indépendant de ces hypothèses. Le dictionnaire emploie la décomposition canonique à la racine XOR et la factorisation unique des produits à supports disjoints. Pour le majorant élargi, les polarités et ordres supplémentaires peuvent inclure des cibles qui sortent de la classe pure.

## Points de rupture

Le seuil τ²/U suffit pour borner |X| par τ. Le calcul laisse ouverts J≤τ²/U, le test vJ≤τ² et le solde réel à 49. L'encadrement de δ porte sur la part certifiée du déficit ; son plafond ne borne pas le déficit fourni par le complément. À grande longueur, aucun contrôle de la masse restante pour J=O(η²) ni des compensations entre les cibles restantes ne découle de cette mesure.

## Références

Script et relevé dans laboratoire/07_EXPERIMENTS/desequilibre_cibles.py et laboratoire/07_EXPERIMENTS/RESULTS/CYC-0055-cibles.txt. Les coûts quaternaires proviennent de rarete_compensation_classes.py et couts_quatre_variables.cpp. Les bornes de volume et multiplicités sont calculées par volume_dag et compter_greffes de annulation_cibles.py. Rejeu depuis la racine avec python3 -B laboratoire/07_EXPERIMENTS/desequilibre_cibles.py. L'exécution complète locale a pris 3,63 s de temps écoulé.

## Prochaine expérience

Une estimation du solde sur toutes les cibles devrait mesurer les deux masses opposées de résidus après compensation locale. Le contrôle à quatre entrées donne une référence exacte pour comparer cette estimation. Le plafond de la famille élargie quantifie la limite de son usage au repère 49.

## Confiance argumentée

Les quatre triples et les 65 536 tables du contrôle sont parcourus. La cible fournit une vérification indépendante du signe attribué par la source. Les fractions proviennent d'entiers ou de sommes rationnelles exactes ; les arrondis des minorants et majorants sont dirigés. La dérivation structurelle reste nécessaire pour toute extrapolation au vrai rayon.
