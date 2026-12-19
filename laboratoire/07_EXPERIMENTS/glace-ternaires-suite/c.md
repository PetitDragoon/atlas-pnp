# Équipe C — Dimension du support et recomptage du routage

**Énoncé de travail.** Sur un tore Ih de période arbitraire, chaque site laisse au plus trois états physiques de poids formellement non nul. Chaque poids est une indéterminée ou une constante rationnelle. On demande si le permanent générique d’ordre m permet t = o(m²) sites ternaires. La réponse est négative, même avec des coefficients signés. Pour m ≥ 2, on obtient t ≥ (m−1)²−1. Le routage C dont on supprime les états inaccessibles donne t ≤ 2m max(m−2,0).

## Obstruction signée

1. Dans un modèle réalisant un polynôme non nul, il existe au moins une orientation globalement compatible ayant un poids formel non nul. Pour chaque site u, garder le domaine Dᵤ des états qui apparaissent dans au moins une telle orientation, quelle que soit sa contribution après les annulations. Cette réduction pour la preuve ne change aucune contribution de poids non nul. Sur une arête, le bit d'orientation exprimé dans un sens global convenu varie à une extrémité si et seulement s'il varie à l'autre. Lorsqu'il est constant, les deux valeurs s'accordent.
2. Considérer le graphe des sites reliés par une arête à bit variable. Une arête omise est compatible pour tout choix d'états des deux domaines réduits. Les orientations légales sont donc exactement le produit cartésien des affectations légales des composantes, y compris les singletons. Les poids se multiplient. Le polynôme se factorise en un produit de polynômes de composantes sur ℚ[X], même si ces facteurs ont des signes ou partagent des indéterminées.
3. Pour m ≥ 2, le permanent générique est irréductible. En effet, dans F G = per, les degrés individuels en X sont additifs. La multi-affinité répartit les variables en deux ensembles disjoints. Le produit d'un monôme du support de F et d'un du support de G a donc une seule décomposition et survit. Deux variables d'une même ligne ou colonne ne peuvent appartenir à des facteurs différents. La grille entière est connexe pour ces relations et toute variable est présente. Il reste donc une unique composante H dont le polynôme est un multiple scalaire non nul du permanent. Les autres facteurs sont constants.
4. Écrire kᵤ = |Dᵤ|. Représenter le choix local par un vecteur indicateur zᵤ dans ℚ^{kᵤ}, de somme 1. Son espace affine ambiant a dimension kᵤ−1. Pour chaque arête de H, l'accord des deux bits est une équation affine sur les deux indicateurs locaux. Sur chaque extrémité, la valeur du bit est une forme non constante sur l'espace local de somme 1, par définition d'une arête retenue. Sur un arbre couvrant de H, les |H|−1 égalités sont indépendantes dans le produit des espaces affines locaux. Pour le voir, enlever une feuille : sa coordonnée ne figure que dans son égalité incidente et y apparaît avec une partie linéaire non nulle. Itérer. Les vecteurs des orientations légales occupent donc une dimension affine au plus égale à Σᵤ(kᵤ−1)−(|H|−1). Si H contient une arête, tous ses sites ont kᵤ ≥ 2, et la formule vaut 1 + #{u ∈ H : kᵤ=3}. Si H est un singleton, on a la même majoration, y compris pour kᵤ=1. Cette majoration est au plus t+1 pour t mesuré dans les tables d'origine.
5. L'exposant d'un monôme d'orientation de H est la somme des images linéaires des indicateurs locaux. Pour chaque état de poids Xᵢⱼ, prendre le vecteur élémentaire eᵢⱼ, pour chaque constante non nulle le vecteur 0. Toutes les contributions donnant un monôme peuvent avoir des coefficients distincts, qui peuvent aussi s'annuler. Chaque monôme survivant est cependant l'image d'au moins une orientation. Le support du polynôme de H, donc le support du permanent, a dimension affine au plus t+1.
6. Les matrices de permutation ont une enveloppe affine de dimension (m−1)². Les sommes des lignes et des colonnes imposent l'encadrement supérieur puisque le bloc des (m−1) premières lignes et colonnes détermine tout le tableau. Pour tout i,j<m, choisir une permutation contenant (i,j) et (m,m), puis échanger leurs colonnes. La différence donne eᵢⱼ+eₘₘ−eᵢₘ−eₘⱼ. Les (m−1)² différences sont linéairement indépendantes sur le bloc supérieur gauche. Ainsi (m−1)² ≤ t+1. Aucune hypothèse de positivité ni d'unicité n'intervient.

Cette preuve utilise uniquement des accords sur des bits, le nombre d'états locaux et les projections monomiales. Elle s'applique à des périodes arbitraires et ne limite pas le nombre de sites binaires ou forcés.

## États accessibles du montage C

Dans l'orientation associée à une permutation σ, fixer un site A(i,j,0) de ligne et poser c = σ(j). Les trois situations c<i, c=i, c>i donnent respectivement les masques ∅, xv, xs. Tout c ∈ {1,…,m} est possible. Ainsi seuls 1<i<m ont réellement trois états. Au site B(i,j,n−1) de colonne, poser r = σ⁻¹(i). Les trois situations r<j, r=j, r>j donnent respectivement ∅, vy, sy. Seuls 1<j<m ont réellement trois états. Ces règles épuisent les orientations puisque chaque signal de ligne démarre forcé, choisit exactement un transfert, chaque colonne reçoit exactement un transfert et les trajets de retour sont forcés.

Pour m ≥ 2, les tables publiées contiennent 2m(m−1) sites à trois poids formellement non nuls. L'état ∅ de chacune des m entrées A(1,j,0) et chacune des m sorties B(i,1,n−1) ne figure dans aucune orientation admissible. Ces 2m poids peuvent être mis à zéro. Chaque état de chacun des autres sites ternaires est atteint en prolongeant le transfert souhaité en une permutation. Le tableau élagué contient donc exactement 2m(m−2) sites ternaires, tous actifs, et réalise le même polynôme avec multiplicité 1 pour chaque permutation. À m=1, les deux sites de transfert portent des tables binaires mais leur état ∅ est impossible ; l'unique orientation donne X₁₁. À m=2, la suppression des états impossibles suffit à obtenir t=0 au sein même du tableau C.

## Contrôle numérique

J'ai rejoué le bloc Python de laboratoire/07_EXPERIMENTS/CYC-0042/c1.md en ajoutant, à chaque feuille complète de l'énumération des orientations compatibles, le masque singleton de chaque site à son ensemble des masques atteints. Une assertion vérifie que la différence exacte entre masques déclarés et vus, sur les sites déclarés ternaires, se réduit aux 2m couples ci-dessus pour m ≥ 2 et est vide pour m=1. La comparaison coefficient par coefficient avec les permutations est celle du programme.

| m | Période | Sites déclarés ternaires | Sites effectivement ternaires | Monômes | Orientations | Coefficient maximal |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 6 | 0 | 0 | 1 | 1 | 1 |
| 2 | 8 | 4 | 0 | 2 | 2 | 1 |
| 3 | 10 | 12 | 6 | 6 | 6 | 1 |
| 4 | 12 | 24 | 16 | 24 | 24 | 1 |
| 5 | 14 | 40 | 30 | 120 | 120 | 1 |
| 6 | 16 | 60 | 48 | 720 | 720 | 1 |

Le minimum exact entre les deux bornes reste à déterminer. La croissance quadratique est forcée.
