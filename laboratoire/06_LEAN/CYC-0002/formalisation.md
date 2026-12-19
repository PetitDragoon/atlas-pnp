# Recollement, compatibilité et récurrence de fusion dans Lean

Vérification du 27 novembre 2026 avec Lean 4.24.0 et sa bibliothèque Std. Le [source de la preuve](Recollement.lean) formalise le nœud de fusion pour une dimension ambiante et trois sous-espaces binaires arbitraires.

## Théorèmes vérifiés

- `bijection_recollement` construit les deux applications inverses entre les formes linéaires sur A+B et les paires de formes sur A et B qui coïncident sur A∩B. Pour recoller f et g, on écrit x=a+b et on prend f(a) XOR g(b). Si x=c+e, alors a+c=b+e appartient à l’intersection. L’accord y assure l’indépendance de la décomposition choisie.
- `bord_parent` prouve l’inclusion R⊆P+Q, où R=(A+B)∩O, P=A∩(B+O) et Q=B∩(A+O). Tout vecteur x=a+b de R vérifie a=b+x∈B+O et b=a+x∈A+O. La restriction d’un indice joint à R est donc définie.
- `decomposition_fibre` fixe une forme θ sur R et deux prédicats de satisfaction sur les formes de A et de B. La fibre des formes parentes qui satisfont les deux prédicats et se restreignent à θ est en bijection avec la réunion disjointe, sur les formes j de P+Q qui se restreignent à θ, des produits des fibres enfants d’indices j|P et j|Q. Lean vérifie les deux compositions des applications `ventiler` et `rassembler`. En particulier, chaque forme parente détermine un unique j, même lorsque plusieurs j ont pour restriction θ.

Les vecteurs ont pour type `Fin d → Bool`. Un sous-espace contient le vecteur nul et est stable par XOR composante par composante. Une forme additive à valeurs dans Bool est linéaire sur ce corps, et son annulation en zéro est prouvée. Les prédicats de satisfaction peuvent inclure des constantes affines, des clauses vides ou des littéraux répétés. La bijection vaut également en dimension zéro.

## Classes du noyau et représentants de la cible

Le [fichier Interfaces.lean](Interfaces.lean) travaille directement sur les listes de bits. Ses définitions reprennent les mots binaires de longueur n, le filtrage par les équations homogènes, les projections par occurrences, le test de compatibilité par `any` et le choix par `find?` du [texte figé](cible.lean.txt). Les théorèmes portent sur des listes de lignes et de feuilles arbitraires et sur des mots y,z appartenant au noyau K. Aucun énumérateur ni principe de relèvement n’est supposé. `mem_noyau` caractérise l’appartenance à K et `ferme_plus` établit la stabilité de K par XOR.

- `compat_iff_somme` prouve que les observations gauches de y et droites de z ont un relèvement commun dans K exactement si y XOR z = u XOR v pour deux mots de K, avec u nul sur les coordonnées gauches et v nul sur les coordonnées droites. Les choix de coordonnées peuvent inclure des répétitions.
- `compat_equivalence` prouve la réflexivité, la symétrie et la transitivité du test sur K. La preuve construit les témoins dans K par XOR.
- `trouve_representant` prouve que la recherche du premier représentant réussit pour tout mot de K. `representants_egaux_iff` prouve que deux mots de K reçoivent le même représentant exactement lorsqu’ils sont compatibles.

## Portée par rapport à la cible

Par passage aux cardinalités finies, le troisième théorème donne la somme des produits des effectifs enfants utilisée dans la récurrence. Le type dépendant de cette réunion disjointe et ses deux bijections inverses sont formalisés. La traduction en une égalité arithmétique portant sur les listes de la cible reste à prouver. La construction de l’inverse utilise le choix classique d’une décomposition d’un vecteur. Elle établit l’existence et l’unicité du recollement.

La [cible complète du cycle](cible.lean.txt) exige une machine déterministe, le calcul du noyau et d’un point affine, l’identification des classes de compatibilité des listes avec les formes sur le bord géométrique, les tables de toutes les coupures, le compte global y compris les paramètres invisibles, la sérialisation des résultats et un temps en transitions borné par C·4^w·(N+1)^e. Ces obligations restent ouvertes dans Lean.

## Reproduction

Depuis la racine du projet, exécuter les commandes suivantes.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean --version
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0002/Recollement.lean
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0002/Interfaces.lean
```

Sortie des commandes `#print axioms` avec un code de retour nul.

```text
'Recollement.bijection_recollement' depends on axioms: [propext, Classical.choice, Quot.sound]
'Recollement.bord_parent' depends on axioms: [propext, Quot.sound]
'Recollement.decomposition_fibre' depends on axioms: [propext, Classical.choice, Quot.sound]
'Interfaces.compat_iff_somme' depends on axioms: [propext, Classical.choice, Quot.sound]
'Interfaces.compat_equivalence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Interfaces.trouve_representant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Interfaces.representants_egaux_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Toutes les dépendances d’axiomes listées appartiennent au socle standard de Lean.
