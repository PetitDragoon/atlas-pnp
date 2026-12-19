# Rapport B — obstruction par la dimension affine

**Proposition.** Pour tout réseau fini du modèle, quel que soit son graphe, si le polynôme projeté est le permanent générique d’ordre m ≥ 2, alors le nombre `t` de sites ayant trois états de poids formellement non nul vérifie

$$
t ≥ (m−1)² − 1 = m² − 2m.
$$

Le résultat vaut pour les constantes rationnelles signées, les variables répétées et un nombre arbitraire de sites binaires. La preuve ne requiert aucune injectivité de la lecture des monômes sur les orientations.

## 1. Factoriser suivant les composantes qui communiquent

Pour chaque site `s`, soit `S_s` son ensemble d’états formellement non nuls. Si un ensemble est vide, le polynôme est nul et l’hypothèse est impossible. Pour un port `e` du site, sa fonction d’entrée vaut 1 ou 0 sur chacun de ses états, selon que le port est entrant ou sortant. La cohérence sur une arête impose que la somme des deux fonctions d’entrée correspondantes vaille 1.

Construire un graphe auxiliaire sur les sites en gardant les arêtes entre sites distincts dont **les deux** fonctions d’entrée sont non constantes sur les ensembles d’états correspondants. Une arête omise se traduit par une contrainte constante ou unaire. Une boucle donne également une condition sur un seul site. Une incompatibilité constante rendrait le polynôme nul. Les contraintes unaires peuvent être conservées au site sans avoir à recalculer les composantes.

L’ensemble des affectations admissibles se décompose donc en produit cartésien sur les composantes auxiliaires. Le polynôme total est le produit des polynômes `F_C` de ces composantes, chaque `F_C` étant la somme des produits des poids sur ses affectations admissibles. Cette identité a lieu dans ℚ[Xᵢⱼ], y compris quand une même indéterminée étiquette plusieurs sites ou composantes.

## 2. Borner la dimension d’une composante

Dans une composante `C`, représenter chaque état choisi par son vecteur indicateur dans ℚ^{S_s}, avec somme des coordonnées égale à 1 pour chaque site. L’espace affine ambiant a dimension D_C = Σ_{s ∈ C} (|S_s| − 1). Une fonction d’entrée est affine dans ces coordonnées. Pour `n=|C|`, choisir un arbre couvrant. Les `n-1` équations d’arête de l’arbre ont des parties linéaires indépendantes sur l’espace des variations de ces coordonnées. En effet, dans toute relation linéaire nulle, restreindre aux variations d’un site feuille et fixer les autres à zéro. Seule l’arête de la feuille intervient, avec une forme non nulle par construction du graphe. Son coefficient s’annule. Retirer l’arête et itérer.

Il s’ensuit que les affectations admissibles ont une enveloppe affine de dimension au plus (D_C-`n-1`). Si `t_C` est le nombre de sites ternaires dans la composante, alors D_C ≤ n + t_C. L’exposant du produit des poids est une application linéaire des vecteurs indicateurs, un poids rationnel contribuant le vecteur nul. Après regroupements et annulations, le support de `F_C` est inclus dans l’image des affectations. On a donc

$$
dim aff(supp F_C) ≤ t_C + 1.
$$

pour chaque composante de polynôme non nul, y compris une composante isolée.

## 3. Spécialiser au permanent

Le permanent générique `P_m` est irréductible sur ℚ. Pour le voir, dans une factorisation `P_m=FG`, fixer une ligne de variables et prendre les degrés minimum et maximum des composantes homogènes non nulles. Les degrés extrêmes s’additionnent exactement dans ce domaine intègre. Puisque le permanent a degré homogène 1 dans cette ligne, chacun des facteurs est homogène dans la ligne et l’un d’eux a degré 1, l’autre 0. Répéter pour toutes les lignes et toutes les colonnes. Chaque ligne et chaque colonne est attribuée à un seul facteur. L’occurrence de `X_{ij}` dans le permanent impose que sa ligne et sa colonne soient attribuées au même facteur, puisqu’un facteur contenant `X_{ij}` a degré positif à la fois dans la ligne et la colonne. Toutes les lignes et colonnes sont donc attribuées au même facteur, l’autre étant une constante.

Par cette irréductibilité, exactement une composante auxiliaire a un polynôme non constant. Son support est le support de `P_m`, toutes les autres composantes contribuant un rationnel non nul. Les matrices de permutation satisfont les équations de sommes de lignes et colonnes égales à 1, qui donnent une borne supérieure (m−1)² sur leur dimension affine. La borne est atteinte. Pour chaque `i,j<m`, choisir une permutation envoyant `i` sur `j` et `m` sur `m`, puis échanger leurs deux images. La différence

$$
E_{ij}+E_{mm}-E_{im}-E_{mj}
$$

appartient à l’espace des variations du support et ces (m−1)² différences sont indépendantes, leurs restrictions au coin supérieur gauche étant les matrices élémentaires distinctes. La composante non constante vérifie alors (m−1)² ≤ t_C + 1 ≤ t + 1.

## Portée et cas limites

- La borne est non triviale à partir de `m=3`. Pour `m=2`, la dimension vaut 1 et l’inégalité fournit t ≥ 0.
- Les réunions de plusieurs orientations dans un même monôme, y compris leur annulation complète, réduisent seulement le support retenu dans l’image affine.
- Le facteur d’une composante libre peut se simplifier en constante par annulation. Le raisonnement tient compte de ce cas.
- La preuve subsiste si l’on restreint initialement `S_s` aux états réalisés dans au moins une orientation admissible de poids non nul. En effet toutes les orientations initialement admissibles subsistent, et toute affectation admissible après restriction l’était déjà avant. Ainsi l’inégalité vaut même pour le nombre de sites où trois états sont globalement réalisables, si « utilisé » est pris dans ce sens. La présence d’un monôme dans le polynôme final est une autre notion en présence d’annulations.
- L’énoncé et la carte fournis ne détaillent pas la construction C. Cette démonstration s’applique à elle, mais son nombre exact de sites ternaires demande une lecture de la construction.
