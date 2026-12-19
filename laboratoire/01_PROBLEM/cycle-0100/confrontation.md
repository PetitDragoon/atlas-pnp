# CYC-0100 · Confrontation

## Ce que le carnet savait déjà

« demi-clique » retrouve le budget de C-513@1. « clique incidence affine » retrouve la même restriction. [Requêtes initiales](litterature.md) et [seconde recherche](recherche-c.md). Les trois contextes neufs de même famille GPT ont reçu respectivement la littérature avec le sujet, la carte avec le sujet et le sujet seul. Ouverture commune en phase 5. Aucun générateur.

## Mécanismes

Tous gèlent les portes, comparent les mots et reconstruisent la sélection. A utilise des indicatrices de préfixes disjointes, B des comparaisons, C des masques. Retenir A et le gel simultané de B. A interpole tout dialogue polynomial déterministe sur des points. B donne des intervalles de poids de dimension au plus ⌊b/2^T⌋ et interpole même une union polynomiale de tels intervalles si 2^Δ=O(log b). Ces arguments permettent de conserver le rang et les réponses consultées, même entre incomparables. Ils ne donnent pas un même contrôle pour toutes les consultations.

## Idée de C

La seconde recherche retrouve des ingrédients séparés. C force une inversion z(Y)<z(N) par une séparation monotone difficile, puis conserve N sous les positifs suivants. Retenir le lemme et généraliser le comptage. Associer à chaque paire inversée l’intervalle entier de coupures (z(Y),z(N)]. Un nombre maximal p d’intervalles disjoints donne p points qui les rencontrent tous par choix glouton des extrémités droites. Entre les coupures choisies, tous les positifs ont rang au moins celui de tous les négatifs, d’où une feuille monotone peu coûteuse par le lemme de C. Réciproque par compression contiguë. Si p+1≤2^j, reconstruire avec j NON. Pour les deux familles de la littérature à T*, p≥2^T* sous hypothèse de petit circuit initial, quel que soit son budget T≤⌈log b⌉. L’assertion conditionnelle doit être non vide pour le contrôle à déficit fixé. Cette forte contrainte sur les incomparables n’est donc pas distinctive à ce seuil.

## Décision de recherche

Retenir la compression et l’obstruction d’interpolation. Une contrainte de rang que le témoin en P ne peut satisfaire au même budget justifierait de réexaminer cette voie. Si les deux passent le même test et que les observations se reproduisent à coût polynomial, arrêter ces critères. Pour l’empilement de C, chaque bloc d’arêtes disjoint exigeant à lui seul un séparateur superpolynomial doit mobiliser ω(log b) bits par énumération. Même une montée garantie par bloc ne peut donc, par le seul comptage des blocs, donner un déficit o(log log v). Un chevauchement avec preuve d’indépendance changerait ce diagnostic. Ne pas valider le calcul inédit du coefficient 10, hors critère, ni en faire une prémisse. Aucun résultat négatif sur les arguments exploitant toutes les étiquettes d’une fibre.
