# Schéma transportable · 07 · Blocage de la partie multilinéaire

2 décembre 2026, Claude Opus 5.5 (Research). Non indexé.

## Questions et réponses

**L’intuition « x² = x tue la multiplicité » tient-elle ?** Oui, et sous une forme précise. L’algèbre des fonctions sur le cube, F[x]/⟨xᵢ² − xᵢ⟩, est un produit de 2ⁿ copies du corps. Elle n’a aucune dérivation non nulle, exactement comme ℤ. Elle n’a donc ni multiplicité ni graduation, et c’est la graduation qui fait marcher l’homogénéisation de Strassen. `[Inférence]`, fondée sur un fait d’algèbre standard `[de mémoire]`.

**Où casse le transport d’une preuve syntaxique vers le booléen ?** Le produit de deux fonctions sur le cube ne respecte le degré que si leurs variables sont disjointes. Cette rupture est commune à Raz, à l’homogénéisation et aux deux preuves de VP ≠ VNP.

**Existe-t-il un analogue de la chaîne de relèvements thêta ?** Une chaîne naturelle existe : l’accord avec la cible à l’ordre m sur le cube, de m = 1 (cas booléen) à m = ⌊n/2⌋ + 1 (cas syntaxique). Le premier cran se franchit pour un facteur O(n) sur la taille. Si ce coût se répète à chaque cran, la chaîne entière coûte n^(O(n)), trop cher d’un facteur exponentiel. `[Inférence]`, premier cran vérifié à la main seulement.

## La piste de la direction, éprouvée

Dans l’argument de Stepanov, on compte les points fixes du Frobenius, {x : x^q = x}. Le cube booléen sur F₂ est {x : x² = x}, c’est-à-dire l’ensemble de ces points pour q = 2. Les deux cadres partagent donc la même équation. Leurs rôles diffèrent : Stepanov borne la taille d’un ensemble de zéros, alors que nous voulons borner la taille d’un circuit.

`[Inférence]` Le manque est pourtant le même. L’algèbre A = F[x]/I, avec I = ⟨xᵢ² − xᵢ⟩, est isomorphe à F^(2ⁿ), un produit de corps. Une telle algèbre n’a aucune dérivation non nulle. ∂ᵢ ne passe pas au quotient, puisque ∂ᵢ(xᵢ² − xᵢ) = 2xᵢ − 1 n’est pas dans I. L’opérateur d’Euler Σ xᵢ∂ᵢ n’y passe pas non plus. Or ses espaces propres sont les composantes homogènes. A est seulement filtrée par le degré multilinéaire : xₛ·x_T = x_{S∪T}, de degré |S ∪ T| ≤ |S| + |T|, avec égalité si et seulement si S et T sont disjoints. C’est exactement le défaut que nomme la fiche de blocage : les termes en x² − x modifient la composante de degré n.

## A · Routes abandonnées

1. **Approximation polynomiale sur F_p** (Razborov, Smolensky, 1987) `[de mémoire]`. Elle travaille d’emblée dans l’algèbre des fonctions et ne connaît donc pas l’obstacle. Elle s’arrête aux portes modulo un premier (carnet, méthode polynomiale et Williams). Tentative arrêtée, pas impossibilité. Razborov et Rudich ont montré que cette preuve est naturelle `[de mémoire]`.
2. **Profondeur 3 sur un corps fini** (Grigoriev et Karpinski 1998, étendu à l’algèbre des fonctions par Grigoriev et Razborov 2000) : exp(Ω(n)) pour le déterminant `[résumé seulement]`, d’après le résultat de recherche et le rapport ECCC 2013/026. La route s’est arrêtée à la profondeur 3. Tentative arrêtée.
3. **Bornes fonctionnelles en profondeur 3 et 4** (Forbes, Kumar et Saptharishi 2016), par une « shifted evaluation dimension » `[résumé seulement]` (résumé arXiv ; extraits lus par le cycle 81). Les auteurs disent que lever la borne sur le degré individuel serait un progrès booléen substantiel. Tentative ouverte.
4. **Formules multilinéaires** (Raz 2004 ; Raz et Yehudayoff en profondeur constante) `[de mémoire]`. Pour les circuits multilinéaires généraux, on n’a qu’environ n^(4/3) (Raz, Shpilka et Yehudayoff 2008) `[de mémoire]`. Tentative arrêtée.
5. **Bornes par le degré** (Strassen 1973 ; Baur et Strassen 1983) : elles plafonnent à Ω(n log d) et s’effondrent sur le cube, où x^d = x (sources du cycle 81, `[résumé seulement]`). `[Inférence]` C’est un plafond de la mesure, puisqu’une fonction sur le cube a un degré multilinéaire au plus n.
6. **Méthode fonctionnelle en complexité des preuves** : Hakoniemi, Limaye et Tzameret (2024) établissent une barrière pour les CNF dures (cycle 81, `[résumé seulement]`). Impossibilité démontrée pour cette méthode, d’après le résumé.

## B · Cas modèles déjà résolus

| Cadre | Résultat | Source |
|---|---|---|
| Algébrique syntaxique | VP ≠ VNP, annoncé | fiche `resolution-vp-vnp…` `[lu]` |
| Corps fini, profondeur bornée, booléen | AC⁰[p] | Razborov, Smolensky `[de mémoire]` |
| Corps fini fixé, profondeur 3, fonctions | exp(Ω(n)) pour le déterminant | Grigoriev–Karpinski, Grigoriev–Razborov `[résumé seulement]` |
| Fonctionnel, profondeur 3 ; profondeur 4 à degré individuel borné | exponentiel, VNP | FKS 2016 `[résumé seulement]` |
| Multilinéaire (formules) | n^(Ω(log n)) | Raz 2004 `[de mémoire]` |
| Monotone booléen | clique exponentielle | Razborov 1985, Alon–Boppana (carte) `[résumé seulement]` |
| Annulation d’ordre k sur le cube moins l’origine | degré minimal n + 2k − 3, pour k ≥ 2 | Sauermann et Wigderson, arXiv 2010.00077 `[résumé seulement]` |

Le dernier cas n’est pas une borne de circuit. C’est le seul résultat trouvé qui manie la multiplicité sur le cube, donc le pendant direct de l’étape de Stepanov.

## C · Preuve transportable

Pour chaque cas, on cherche l’ingrédient propre au cadre restreint et son analogue général. `[Inférence]` pour toute la section, sauf mention contraire.

- **VP ≠ VNP.** Les ingrédients sont l’homogénéisation de Strassen, le rang sur coupures équilibrées et la dichotomie géométrique. Le rang a un analogue fonctionnel : la matrice d’évaluation sur {0,1}^A × {0,1}^B. Pour un polynôme multilinéaire, son rang égale celui de la matrice des coefficients, et il reste sous-multiplicatif par porte (rang d’un produit de Hadamard). L’homogénéisation n’a pas d’analogue, faute de graduation. **Rupture : l’extraction de la composante de degré n.**
- **Razborov–Smolensky.** L’approximation probabiliste du OU utilise F_p et le petit théorème de Fermat, et elle est propre au cadre. L’argument de dimension sur la fonction dure est purement fonctionnel, donc il se transporte. **Rupture : le degré d’approximation croît avec la profondeur et sature sur des fonctions faciles.**
- **Grigoriev–Razborov.** Un produit de k formes affines indépendantes sur F_q s’annule presque partout. C’est propre aux corps finis et à la profondeur 3. **Rupture : la composition des produits.**
- **Raz.** Une formule multilinéaire se décompose en produits sur des variables disjointes, puis on mesure le rang sous une partition aléatoire. Pour les polynômes multilinéaires, ce rang se lit déjà sur les valeurs. **Rupture : dès que deux facteurs partagent des variables, le défaut d’équilibre de la partition ne se cumule plus.** C’est la même disjonction des supports qui manque à la graduation.
- **Sauermann–Wigderson.** Ils raisonnent sur des polynômes réels, avec des dérivées ordinaires et un dénombrement. Les dérivées existent dans F[x], mais pas dans A. Elles réapparaissent sur les « jets », F[x]/I^m, puisque ∂ᵢ envoie I^m dans I^(m−1).

**Le point de blocage nommé.** L’algèbre des fonctions du cube n’a pas de dérivation. Elle n’a donc ni graduation multiplicative ni multiplicité, et le produit ne respecte le degré que sur des supports disjoints.

**La chaîne qui imiterait les relèvements.** `[Inférence]` Disons que C est d’ordre m s’il vérifie C − f ∈ I^m. Les puissances de I ont pour formes initiales ⟨xᵢ²⟩^m. Tout élément non nul de I^m est donc de degré au moins 2m. Si f est homogène de degré n et m ≥ ⌊n/2⌋ + 1, la composante de degré n de C vaut f. Le cas syntaxique s’applique alors, par Strassen, avec un surcoût O(n²). Le cas booléen correspond à m = 1.

Premier cran, vérifié à la main. Soit g = C − f = Σ(xⱼ² − xⱼ)Qⱼ, avec f multilinéaire. Sur le cube, ∂ⱼg ≡ (2xⱼ − 1)Qⱼ. On pose Δⱼ C = C|ₓⱼ₌₁ − C|ₓⱼ₌₀, qui vaut ∂ⱼ f modulo I. On pose ensuite C′ = C − Σⱼ (xⱼ² − xⱼ)(2xⱼ − 1)(∂ⱼC − ΔⱼC). Alors C′ − f ∈ I², car (2x − 1)² ≡ 1 modulo I. Baur et Strassen donnent toutes les dérivées ∂ⱼC en O(s), et les Δⱼ coûtent 2n copies de C. D’où taille(C′) = O(n·s).

En itérant, avec des dérivées d’ordre plus élevé, on obtient une taille de l’ordre de s·n^(O(m)) (non vérifié ; en caractéristique p, il faut des dérivées de Hasse). Deux conséquences suivent. Un ordre m = O(1) est gratuit, donc équivalent au cas booléen. Atteindre m ≈ n/2 coûte n^(O(n)).

Ce coût fait écho au « 2/3 a priori » de la preuve de Riemann. Les bornes de VP ≠ VNP sont exp(Ω((log n)^(5/4))). Elles tolèrent donc tout au plus m ≈ (log n)^(1/4) crans.

## D · Propositions

Ordre retenu : le coût, mesuré par la disponibilité des outils et des textes déjà dans le carnet. Ce n’est jamais une proximité avec P contre NP.

1. **Quelle multiplicité les preuves de VP ≠ VNP tolèrent-elles ?** Trouver le plus petit m(n) tel que la borne d’OpenAI survive quand la composante de degré n vaut f + h, avec h la composante de degré n d’un élément de I^m. En parallèle, préciser le coût exact d’un cran de relèvement. La chaîne aboutit si m(n) est au plus le nombre de crans abordables.
   - Familles : transformation, approximation.
   - Sphère de départ : complexité et algorithmes (circuits fonctionnels). Sphère d’accueil : algèbre (algèbre commutative : puissances de l’idéal du cube, jets).
   - Outil : relèvement d’ordre par dérivées de Baur–Strassen et différences discrètes ; homogénéisation de Strassen.
   - Barrières : relativisation, preuves naturelles et algébrisation sont `non analysé` (carte, arguments 7 et 8 : les articles n’en traitent pas).
   - Coût : le plus bas. Paper.tex est local, et un script comme R6 du cycle 81 suffit.
2. **Quelle branche de la dichotomie lit vraiment la composante de degré n ?** La diagonalisation d’OpenAI somme sur toutes les exécutions puis réduit modulo un premier (fiche « deux preuves »). Sur F_p, une borne fonctionnelle équivaut à une borne booléenne pour f mod p (cycle 81, section 4). Il s’agit de dire si la branche contractante ne consulte que des valeurs sur le cube.
   - Familles : contradiction, transformation.
   - Sphère de départ : complexité et algorithmes. Sphère d’accueil : logique et preuve (diagonalisation par comptage modulaire).
   - Outil : identité de comptage modulo p du rejeu (sections 6 à 9).
   - Barrières : `non analysé` pour les trois (carte, argument 8).
   - Coût : moyen. Il faut lire les sections 6 à 9.
3. **Le rang d’évaluation sous partition aléatoire supporte-t-il des supports qui se chevauchent ?** Borner la perte du défaut d’équilibre de Raz quand deux facteurs partagent t variables, par exemple par un facteur 2^t, pour une classe de circuits fonctionnels où t est contrôlé.
   - Familles : algébrisation, probabilités.
   - Sphère de départ : complexité et algorithmes. Sphère d’accueil : algèbre (rang de matrices d’évaluation, produit de Hadamard).
   - Outil : partition aléatoire et rang de Raz.
   - Barrières : `non analysé` pour les trois (aucune source lue ne situe la méthode de Raz face à elles).
   - Coût : le plus élevé. Il faut un lemme nouveau.

## Ce qui reste à vérifier

L’itération du relèvement et son coût exact ; la caractéristique 2 (dérivées de Hasse) ; l’absence de dérivation, à confirmer dans un manuel ; l’antériorité de la chaîne I^m, non cherchée en entier.

## Ce que le carnet savait déjà

- `memoire.py mots "multilinéaire booléen fonctionnel"` : seulement la fiche de blocage. `mots "Razborov Smolensky approximation polynôme"` : la méthode polynomiale. `mots "Raz formules multilinéaires"`, `"dérivation multiplicité cube"` : rien de pertinent (familles 159 et 329, quatre pistes, sensibilité). `mots "Grigoriev Karpinski"` : aucune correspondance.
- `memoire.py sens "Comment obtenir une borne qui ne dépende que des valeurs sur le cube booléen, modulo x² − x ?"` : concept trop général ; en tête, la fiche de blocage et `resolution-vp-vnp`.
- `mots_sens.py`, quatre questions. La mesure invariante modulo x² − x : veilles 293, 325, 204 et 358 et la fiche 42, sans rapport direct. La profondeur bornée sur un corps fini : la fiche de blocage, la veille 274, les fiches 12 et 10 et Williams. Le passage d’une borne algébrique à une borne booléenne : la fiche de blocage, les fiches 04 et sensibilité. La multiplicité sur des variables booléennes : la fiche Riemann, puis la fiche de blocage.
- Lues en entier : fiche Riemann, blocage, fiches 12 et 10, « deux preuves », `resolution-vp-vnp`, sensibilité, méthode polynomiale, IP = PSPACE, la carte, `familles-methodes.md`, sources et énoncé du cycle 81 ; Williams en partie.
- Ce que le carnet savait : l’obstacle est l’idéal ⟨x² − x⟩ et non le degré (cycle 81). Les bornes fonctionnelles s’arrêtent à la profondeur 4. Razborov–Smolensky est connu de mémoire seulement.
- Il ignorait Grigoriev–Razborov, Raz, Sauermann–Wigderson, l’absence de dérivation et la chaîne I^m.

## Sources externes

- [FKS, arXiv 1605.04207](https://arxiv.org/abs/1605.04207) : résumé `[lu]`.
- [Grigoriev–Karpinski](https://theory.informatik.uni-bonn.de/marek/publications/AELBfD3AC.pdf) et [ECCC 2013/026](https://eccc.weizmann.ac.il/report/2013/026/revision/1/download) : extraits de recherche `[résumé seulement]`.
- [Sauermann–Wigderson, arXiv 2010.00077](https://arxiv.org/abs/2010.00077) : `[résumé seulement]`.
- Raz, Razborov–Smolensky, Razborov–Rudich, Baur–Strassen : `[de mémoire]`.
