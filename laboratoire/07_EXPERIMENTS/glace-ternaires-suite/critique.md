# Critique indépendante de la borne et du comptage

Relecture du 28 novembre 2026. Version examinée de `preuve.md`, SHA-256 `9f5edbd1d7a9f3eb0a359ba85b1e84fd6a608213426bd4689e6f98245c8f4923`. Pièces reçues pour la contradiction indépendante : l’énoncé figé et la preuve. J’ai également exécuté un comptage indépendant sur les permutations.

## Verdict

La minoration est démontrée. Pour m ≥ 2, une composante de toute projection réalisant le permanent contient au moins m(m−2) sites dont les trois états apparaissent dans des orientations de poids non nul. Cela exclut o(m²), y compris sur les rationnels signés et pour une période arbitraire.

Le comptage du montage C donne 2m(m−2) sites effectivement ternaires pour m ≥ 2 et zéro pour m = 1. La version examinée identifie les pièces du cycle antérieur utilisées pour la bijection, les poids physiques et les tables brutes. Les objections de traçabilité soulevées lors de la première lecture sont levées. Aucune lacune mathématique bloquante repérée. La constante asymptotique optimale entre les deux bornes reste ouverte.

## Tentatives de réfutation

1. **Variables partagées.** Des composantes peuvent employer la même variable avant la collecte. La distributivité donne la factorisation dans un même anneau. Après collecte, le degré en une variable est additif pour le produit de deux facteurs non nuls, car les coefficients appartiennent à un anneau intègre. La multiaffinité répartit donc les variables entre les facteurs. Sur des alphabets disjoints, la restriction d’un monôme aux deux alphabets détermine la paire de monômes qui l’a produit. Deux variables d’une même ligne ou colonne placées dans deux facteurs engendreraient un monôme interdit de coefficient non nul. La connexité des cases par lignes et colonnes force l’un des facteurs à être scalaire. Le polynôme d’une seule composante reste non constant après collecte et vaut le permanent multiplié par un rationnel non nul.

2. **Annulation d’orientations utilisées pour élaguer.** Considérons deux sites reliés par quatre arêtes parallèles. Donnons à trois états distincts du premier site les poids 1, X, X, et aux états complémentaires du second site les poids 1, 1, −1. Les trois orientations ont pour poids 1, X, −X. Le facteur se réduit à 1 malgré sa dépendance locale en X. Cet exemple du modèle local de degré quatre cible la partie algébrique de la preuve. La définition conserve les trois orientations puis accepte le facteur scalaire. Une variable peut ainsi réapparaître dans une autre composante sans invalider la minoration.

3. **Recollement.** Une arête fixe est orientée de la même façon dans tous les témoins. En coupant ces arêtes, les restrictions issues de témoins distincts se recollent. Tout choix d’états retenus compatible à l’intérieur d’une composante se prolonge en lui adjoignant des configurations témoins des autres composantes. Ainsi le produit cartésien décrit exactement les orientations de poids non nul. Les monômes identiques peuvent s’additionner ensuite.

4. **Rang de l’arbre couvrant.** Le rang est calculé sur le produit des espaces directeurs locaux avant l’imposition des contraintes d’arête. À une feuille, la différence entre deux indicatrices d’états pour lesquels le port change de sens teste le coefficient de son unique arête d’arbre. Cette différence sert à tester des formes linéaires sur l’espace ambiant. Elle peut ne correspondre à aucun changement réalisable isolément dans une orientation. L’élimination des feuilles établit le rang |C|−1, y compris le rang zéro pour une composante à un site. Si n₁ désigne le nombre de sites à un état dans C, l’expression obtenue avant majoration vaut exactement 1 + t_C − n₁.

5. **Dimension sous signes.** Le vecteur d’exposants d’une orientation est une image linéaire de ses indicatrices locales. Une constante rationnelle non nulle apporte le vecteur zéro, quel que soit son signe. La collecte ne peut créer un point hors de cet espace affine. Le multiple scalaire non nul du permanent conserve chacune des matrices de permutation. Pour i, j < m, compléter l’appariement i ↦ j, m ↦ m est possible sur les m−2 indices restants. En échangeant les deux images, on construit (m−1)² différences indépendantes par lecture du bloc supérieur gauche. La minoration de dimension subsiste donc en présence de tout mécanisme d’annulation.

## Comptage des états et des coefficients

Le virage de la case de ligne j et de colonne i porte Xⱼᵢ. Pour une permutation π, les deux tables de la version relue donnent les états suivants.

| Comparaison | A, comparer π(j) à i | B, comparer π⁻¹(i) à j |
|---|---|---|
| inférieur | ∅ | ∅ |
| égal | xv | vy |
| supérieur | xs | sy |

Pour A, les trois effectifs dans cet ordre valent (i−1)(m−1)!, (m−1)!, (m−i)(m−1)!. Pour B, j remplace i. Ces effectifs comptent des permutations utilisant un état. Chaque permutation donne son propre monôme, de coefficient +1. En effet, la preuve rappelle les départs et sorties imposés, le prolongement unique par les retours et le fond, le poids Xⱼᵢ au seul virage de la ligne j et le poids 1 ailleurs. Elle renvoie à la preuve et au générateur du montage. L’inventaire brut de 2m(m−1) tables ternaires pour m ≥ 2 est compatible avec le retrait des ∅ morts sur les m premiers A et les m derniers B, d’où 2m(m−2) tables effectivement ternaires. L’état supérieur est également inaccessible à l’autre extrémité de chaque axe, où la table brute est déjà au plus binaire.

- **m = 1.** Les deux comparaisons valent égalité. Seuls xv sur A et vy sur B sont utilisés. Les deux ∅ déclarés sont morts, aucun site ternaire n’est déclaré, le monôme unique est X₁₁ de coefficient +1. L’expression 2m(m−2) s’applique à partir de m = 2.
- **m = 2.** Les fréquences sont (0, 1, 1) en position 1 et (1, 1, 0) en position 2. Le passage des quatre tables brutes ternaires à zéro table ternaire conserve les monômes X₁₁X₂₂ et X₁₂X₂₁, chacun de coefficient +1. Le support a dimension un et les bornes se rencontrent en zéro.
- **Vérification indépendante exécutée.** L’énumération des permutations de m = 1 à 7, par image et image inverse à chaque case, donne successivement 0, 0, 6, 16, 30, 48, 70 sites ternaires au total. Elle vérifie les trois effectifs de chaque site et la multiplicité un de chaque mot de permutation. La portée de ce recomptage est le codage par permutations. Le contrôle des dictionnaires sur les orientations physiques de m = 1 à 6 est la pièce expérimentale distincte citée par la preuve.
