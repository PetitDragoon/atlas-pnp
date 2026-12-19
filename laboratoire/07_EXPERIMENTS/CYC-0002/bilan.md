# Contrôle des tables de clauses et de parités

Relevé du 27 novembre 2026, CYC-0002. Le recollement a donné le compte exact sur les 20 138 passages d’une entrée avec son arbre. L’oracle a retrouvé les 135 069 valeurs de case, dont 42 800 zéros, dans 73 425 tables. Le total compte plusieurs passages lorsqu’une même entrée est traitée avec plusieurs arbres. [Résultats et détails des témoins](resultats.json)

## Périmètre de l’exhaustion

| Famille | Entrées et arbres | Passages | Tables | Cases |
|---|---|---:|---:|---:|
| Couples ordonnés de clauses | 3 variables. Chaque variable peut être absente, positive ou négative dans une clause. Toutes les 27² paires, avec répétition. Un arbre. | 12 393 | 34 992 | 70 048 |
| Triplets ordonnés d’unitaires | 3 variables. Toutes les 6³ listes de trois littéraux. Deux parenthésages ordonnés de chaque liste. | 7 344 | 34 560 | 51 072 |
| Témoins fixés | 20 entrées avec comptes prédits, y compris des contrôles des constantes, du rang et de la dépendance collective. | 20 | 66 | 202 |
| Échantillons | 96 entrées sur 4 à 8 variables avec 4 à 8 clauses, graines 20261127, 83 et 452. | 381 | 3 807 | 13 747 |

Pour les deux premières lignes, chaque liste de clauses est associée aux 17 descriptions de système possibles avec zéro ou une équation à trois coefficients binaires et second membre binaire. Cela inclut la ligne 0 = 0 et la contradiction 0 = 1. Deux descriptions peuvent définir le même ensemble de solutions. La clause vide et les clauses dupliquées figurent dans les couples. L’ordre des littéraux dans une clause y est fixé par l’ordre des variables. Les répétitions de littéraux et les tautologies internes sont traitées par des témoins ou des échantillons.

Les arbres du dernier groupe comprennent un arbre équilibré, deux peignes d’ordres opposés et un arbre équilibré à feuilles permutées. Après dédoublonnage, 93 entrées ont quatre arbres et trois en ont trois. Les comptes sont égaux pour tous les arbres d’une même entrée. La largeur varie avec l’arbre pour 15 entrées. Sur la campagne entière, 1 199 passages s’arrêtent à l’incompatibilité de H et quatre à la conjonction vide compatible. Les largeurs observées des autres arbres vont de 0 à 5. [Générateur et assertions de couverture](campagne.py)

## Deux calculs sur les entrées originales

Le compteur réduit H sur le corps à deux éléments, garde les translations, construit les espaces locaux et extérieurs puis leurs intersections. Aux feuilles, il énumère le dual de l’espace local. Aux nœuds à deux enfants, il énumère le dual de la somme de leurs bords et ajoute les produits aux indices du parent. À la racine, il multiplie par le nombre de prolongements dans les directions invisibles. [Compteur](recollement.py)

L’oracle a examiné 207 650 affectations x au total, répétitions entre passages comprises. Il teste directement H et les clauses originales. Les coordonnées des variables libres indiquées par le compteur servent à nommer les points. L’oracle contrôle la bijection avec toutes les solutions de H, puis reconstruit les constantes et les parties linéaires en observant les points zéro et unités. Pour chaque coupure, il engendre matériellement les deux ensembles de vecteurs et les intersecte pour contrôler le bord annoncé. Pour chaque indice du bord, il compte les projections distinctes des x satisfaisant les clauses du sous-arbre sur leurs variables d’origine. Ces projections déterminent exactement les évaluations locales, y compris en présence de variables fixées et de clauses répétées. Les zéros sont contrôlés case par case. [Oracle](oracle.py)

Les 202 cases des témoins fixes reçoivent un calcul supplémentaire par inclusion-exclusion sur leurs clauses. Chaque terme impose sur les x les équations de H, l’indice du bord et la fausseté de tous les littéraux sélectionnés. Une élimination distincte, à pivots de poids faible, donne le nombre de solutions. La division exacte par la taille de la fibre locale convertit la somme en nombre d’évaluations distinctes.

## Témoins et sensibilité

- Avec t = u ⊕ v et un bit invisible, imposer u, v et t vrais donne zéro. Les droites des trois feuilles ont des intersections deux à deux nulles. Le produit des trois comptes isolés, multiplié par le facteur invisible 2, donne pourtant 2. En regroupant u et v, la table intermédiaire vaut [1, 0] aux indices 0 et 1 de la forme u ⊕ v. Imposer t faux donne deux solutions. Les deux clauses mixtes de la fiche 22 en donnent quatre. [Témoin initial](../../../fiches/22-fusion-clauses-parites.md)
- En regroupant quatre copies indépendantes de la relation précédente dans trois sous-arbres (tous les u, tous les v, tous les t), on observe une coupure de largeur 4 et une fusion de dimension 8, soit 256 valeurs de θ pour cette fusion. Les unitaires choisies imposent tous les u et v vrais et tous les t faux. Le compte est 1. [Données du témoin « largeur_quatre »](resultats.json)
- Deux erreurs sont injectées séparément en mémoire pour éprouver les contrôles. Remplacer [1, 0] par [0, 0] dans le premier témoin laisse son compte final à zéro, mais le contrôle du sous-arbre détecte la première case erronée. Omettre le facteur invisible dans le témoin des clauses dupliquées produit 7 au lieu de 14, détecté dès le contrôle du compte global. Ces deux injections sont exclues des 20 138 passages.

## Rejeu et portée

Cette commande compare le résultat au relevé archivé depuis la racine du projet, avec Python 3.10 ou ultérieur et sa bibliothèque standard.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0002/campagne.py | cmp - laboratoire/07_EXPERIMENTS/CYC-0002/resultats.json
```

Avec Python 3.14.8, un passage a pris 1,79 s de temps écoulé, dont 1,61 s de temps processeur utilisateur. Un second passage a donné un JSON identique octet par octet. Son empreinte SHA-256 est `84fc8ae6667b1ac6e8ccf99f22f987a582d027445600424d99529cc3964cfadd`. Le code accepte des arbres enracinés fournis, avec un ou deux enfants par nœud interne. Les petites tailles permettent à l’oracle d’énumérer tous les x et tous les vecteurs d’un espace. Le parcours récursif du prototype est soumis à la profondeur de pile de Python. La portée expérimentale se limite aux familles décrites. La borne binaire en toute taille relève de la démonstration du cycle. [Énoncé gelé](../../01_PROBLEM/cycle-0002/spec.md)
