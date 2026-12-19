# Formalisation du forçage

`Cyc79.forcage` reprend la cible de `cible.lean.txt` octet pour octet. Il couvre tout entier naturel `n`, y compris zéro.

## Correspondance avec la preuve

- **(a) Recouvrement.** `colonnes` choisit une ligne admissible pour chaque coordonnée. Quatre égalités de fonctions obtenues par `funext` identifient les colonnes de la matrice. L’hypothèse `Poly` interdit alors que leurs quatre images soient égales. `recouvrement` applique ce lemme aux colonnes ∅, ∅, Z, X. Avec Z vide et X plein, le point plein est vrai.
- **(b) Minimalité.** `minimum` procède par induction bien fondée sur une mesure naturelle. `poids_strict` coupe la liste `List.finRange n` à une coordonnée présente dans le grand point et absente du petit. Les deux morceaux contribuent chacun une inégalité large au décompte, et la coordonnée distinguée donne l’inégalité stricte. `extraire_minimal` extrait ainsi, de tout point vrai, un sous-point vrai dont chaque sous-point strict est faux. Appliqué au point plein, il fournit A. `coordonnee_vraie` utilise la normalisation pour obtenir un indice vrai de A.
- **(c) Complémentaire faux.** `difference_fausse` montre que A ∖ X est faux dès que X contient un indice de A. Dans `complement_faux`, on choisit un tel indice i et son singleton U. Les colonnes U, A ∖ U, complémentaire de A, ∅ imposent que U soit vrai. Par minimalité, i est le seul indice de A. Le recouvrement donne alors le couple (i, i).
- **(d) Complémentaire vrai.** `complement_vrai` applique `extraire_minimal` au complémentaire de A pour obtenir B, puis `coordonnee_vraie` fournit j dans B. Les colonnes A, B, W, W imposent que W, complémentaire de A ∪ B, soit faux. Si X contient i et j, `difference_fausse` s’applique à A ∖ X et B ∖ X. Avec W et X comme dernières colonnes, `colonnes` impose que X soit vrai.

Les choix de lignes sont vérifiés par `decide` sur les bits d’une seule coordonnée. En (c), la preuve établit directement que le singleton est vrai avant d’appliquer le recouvrement.

## Compléments et contrôles

`Cyc79.projection_est_polymorphisme` vérifie la projection normalisée en arité un. `Cyc79.parite_sans_derniere_ligne` vérifie la parité sur les 64 matrices à trois lignes choisies parmi les quatre premières. Pour réfuter chaque couple, le témoin éteint une coordonnée hors du couple et allume les deux autres. Toute la preuve de référence et les deux compléments sont formalisés.

La commande `./lean -DwarningAsError=true Forcage.lean` termine avec le code 0. Sa sortie est vide. Un fichier séparé important `Forcage` compile également `theorem PnpCorrespondance : <CIBLE> := @Cyc79.forcage` avec la cible originale. La sortie exacte de `#print axioms Cyc79.forcage` est

```text
'Cyc79.forcage' depends on axioms: [propext, Classical.choice, Quot.sound]
```
