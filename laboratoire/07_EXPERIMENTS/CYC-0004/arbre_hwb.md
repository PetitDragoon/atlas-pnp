# Un peigne de largeur logarithmique pour la 3-CNF HWB

Pour tout entier $n \ge 1$, posons $q = \lfloor\log_2 n\rfloor+1$. La formule de [l’encodage HWB](encodage_hwb.py) possède un arbre de fusion de largeur au plus $3q+7$. La largeur désigne le maximum, sur tous les nœuds, du nombre de variables présentes à la fois sous le nœud et à l’extérieur. La construction conserve chaque occurrence signée de chaque clause, y compris les clauses extérieures.

## Ordre des occurrences

Plaçons d’abord les clauses unitaires des deux zéros du générateur. Parcourons ensuite, de gauche à droite, les feuilles du multiplexeur complet de hauteur $q$, d’indices $0,\dots,2^q-1$.

1. Pour $1 \le i \le n$, émettons la clause extérieure de $x_i$, puis toutes les clauses de l’incrément de $x_i$ dans leur ordre original, du bit faible au bit fort. Les feuilles d’indice zéro et d’indice supérieur à $n$ valent le zéro du multiplexeur.
2. Après chaque indice, émettons les portes dont le sous-arbre vient de s’achever, de la plus basse à la plus haute. Chaque porte conserve ses quatre clauses originales. À la fin de l’indice $i$, il s’agit exactement des blocs dyadiques de longueur $2^h$, avec $1 \le h \le q$, dont la borne droite exclusive vaut $i+1$.
3. Émettons la clause unitaire de sortie du multiplexeur, puis les $2q$ clauses qui identifient la dernière somme aux sélecteurs.

Chaque bloc d’incrément et chaque clause extérieure sont visités à leur indice. Chaque porte du multiplexeur est visitée à l’extrémité droite de son bloc dyadique. Avec les deux zéros, la sortie et les comparaisons, cela épuise exactement les occurrences de la concaténation originale. Le premier nœud du peigne est la première clause. Chaque fusion ajoute la clause suivante comme enfant droit. Les nœuds du peigne sont donc tous les préfixes et toutes les feuilles individuelles.

## Borne à chaque coupure

Une variable traverse la coupure suivant une clause si elle apparaît dans le préfixe et si une occurrence ultérieure l’utilise encore. Les variables qui peuvent la traverser sont couvertes par les cinq groupes suivants, même au milieu des clauses d’une porte.

| Variables | Maximum | Justification |
|---|---:|---|
| Sélecteurs | $q$ | Le même sélecteur sert à toutes les portes de son niveau et à la comparaison finale. |
| Bits stockés dans le compteur | $q+1$ | Les positions déjà actualisées gardent la nouvelle somme, les positions à venir gardent l’ancienne. Seule la position traitée peut requérir les deux versions, jusqu’à la dernière clause de sa porte ET. À la fin du dernier incrément, les $q$ résultats attendent leur comparaison. |
| Retenues | $2$ | Pour une position, la retenue entrante sert à la porte XOR puis à la porte ET. Seule la retenue sortante peut commencer à vivre avant la dernière occurrence de l’entrante. |
| Zéros des deux circuits | $2$ | Chacune des deux variables peut être réutilisée. |
| Valeurs du multiplexeur, dont les entrées $x_i$ | $q+2$ | Après $j<2^q$ feuilles entièrement traitées, les blocs dyadiques maximaux du préfixe ont des hauteurs distinctes. Leurs racines occupent au plus $q$ places. L’entrée courante, réservée dès sa clause extérieure, ajoute une place. Une fusion de blocs tient les deux fils déjà comptés et peut faire apparaître sa sortie avant leur dernier usage, soit une place supplémentaire. Chaque fusion terminée réduit d’une unité le nombre de places. Après la dernière feuille, seule la racine attend la clause de sortie. |

Une variable privée d’une clause extérieure a une unique occurrence et ne traverse aucune coupure. La somme des cinq majorants donne $3q+7$ pour tous les préfixes. Les autres nœuds sont des feuilles à au plus trois variables, et leur frontière est un sous-ensemble de ces variables. La racine a une frontière vide.

Sur ce peigne, une table explicite a au plus $2^{3q+7} \le 1024 n^3$ entrées. Lors d’une fusion, l’union des frontières de l’ancien préfixe et de la feuille a au plus $3q+10$ variables. Son énumération, suivie de la projection sur la nouvelle frontière, donne un algorithme polynomial pour cet encodage et cet arbre. Le sous-arbre qui regroupe le compteur et le multiplexeur avant l’ajout des clauses extérieures dans l’arbre initial a pour support la fonction HWB sur les variables $x_1,\dots,x_n$. Les clauses extérieures sont ici intercalées dans le calcul, et ce sous-arbre disparaît. La construction ne suppose aucune borne sur les interfaces d’une 3-CNF arbitraire.

## Mesures sur les occurrences du générateur

Depuis la racine du projet, exécuter `python3 -B laboratoire/07_EXPERIMENTS/CYC-0004/arbre_hwb.py`. Des tailles supplémentaires peuvent être passées en arguments. [Programme de mesure](arbre_hwb.py)

| $n$ | $q$ | Occurrences de clauses | Max. préfixes | Max. feuilles | Largeur du peigne | Borne $3q+7$ |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 3 | 151 | 12 | 3 | 12 | 16 |
| 16 | 5 | 665 | 17 | 3 | 17 | 22 |
| 32 | 6 | 1 547 | 20 | 3 | 20 | 25 |
| 40 | 6 | 1 867 | 20 | 3 | 20 | 25 |
| 64 | 7 | 3 533 | 23 | 3 | 23 | 28 |
| 128 | 8 | 7 951 | 26 | 3 | 26 | 31 |
| 256 | 9 | 17 681 | 29 | 3 | 29 | 34 |

Le programme vérifie que les indices forment une permutation des occurrences. Si $a_v,b_v$ sont les positions de la première et de la dernière occurrence de $v$, la variable traverse le préfixe qui se termine en $p$ exactement pour $a_v \le p < b_v$. Sur une feuille, une variable de la clause traverse l’interface exactement si $a_v < b_v$. Un contrôle séparé a recalculé les deux maxima par intersection directe avec le complément pour $1 \le n \le 12$. La bijection et la borne ont également été vérifiées pour chaque taille de $1$ à $128$.
