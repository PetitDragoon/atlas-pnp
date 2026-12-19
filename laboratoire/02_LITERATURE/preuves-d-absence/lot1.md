# Lot 1 · Bornes inférieures de calcul et réductions

Source unique : les fiches `fiches/openai-math-NNN/README.md`, elles-mêmes lectures d'un seul lecteur, sans audit indépendant. « Annoncé » = affirmé par la prépublication, non reproduit.

### 108 · Déterminant cubique pour le permanent
1. Aucun déterminant d'ordre n < m³/(5 529 600 e) n'approche (même en limite) le permanent m×m, pour m ≥ 1408.
2. Annoncé par un manuscrit ; facteur numérique recalculé par la fiche ; pas d'entrée Lean.
3. A10 : section affine lisse du permanent, puis comptage d'intersections avec des dérivées directionnelles ; le passage par la caractéristique deux contrôle le gradient.
4. Oui : une substitution affine fixe (section lisse) du permanent.
5. Formule « somme des chemins = déterminant » vérifiée sur le compteur de CYC-0037 (19 mots) ; aucun minorant transporté.
6. F3 : borne polynomiale, pas superpolynomiale. Verdict : **faible** pour P≠NP.

### 112 · Profondeur trois au-delà de 2^{A√n}
1. Un langage de P exige plus de 2^{A√n} portes OU–ET–OU, pour toute constante A, à toute longueur assez grande.
2. Prépublication ; preuve Lean déposée, compilation non reproduite.
3. A11 (restrictions aléatoires : une CNF de largeur k devient une combinaison signée de CNF étroites) puis A13 (corrélation exponentiellement faible avec toute CNF).
4. Oui : un langage explicite (évaluation dans F₂[Z]/(P)) et une partition des CNF (lemme 4.1).
5. CYC-0005, 0008, 0009 : transfert bloqué ; un seul XOR casse l'implication finale.
6. F1 : il faudrait contrôler les portes générales en profondeur libre. **Faible**.

### 126 · Rang semi-défini du couplage parfait
1. Toute formulation semi-définie exacte du polytope des couplages parfaits de K_n a une taille ≥ 2^{c₀n}.
2. Annoncé ; pas d'entrée Lean identifiée.
3. A10 (rang semi-défini de la matrice des écarts) ; la preuve code un graphe biparti auxiliaire aux contraintes de parité globalement incompatibles (A2).
4. Oui : un gadget de cellules dans K_n.
5. CYC-0020, CYC-0037 : aucun transfert ; la fiche montre que restreindre aux couplages bipartis efface la borne (taille ≤ |E|+1).
6. F9 : il faudrait un lien établi entre rang semi-défini et communication (non dit par la fiche). **Plausible**, mais loin de SAT.

### 135 · IMM en cinq couches homogènes
1. Tout circuit homogène somme-produit de profondeur cinq pour IMM_{n,n} a une taille ≥ n^{√n/400} (caractéristique zéro).
2. Annoncé ; borne serrée n^{Θ(√n)} ; pas d'entrée Lean.
3. A10 : rang d'un opérateur de dérivées partielles par bidegré, minoré par les moments de trace des chemins.
4. Le majorant construit (blocs de √n) est un objet positif ; la borne inférieure n'en exige pas.
5. La fusion par blocs justifie le comptage par matrice de transfert de CYC-0037 (271 vérifié).
6. F3 : profondeur bornée seulement. **Faible**.

### 274 · Parité hors de QAC⁰
1. Aucun circuit QAC⁰ de profondeur fixée et de taille polynomiale ne calcule la parité avec avantage constant.
2. Deux prépublications ; déclarations Lean référencées, non compilées.
3. A13 : M1 localise l'effet d'une projection (élément de matrice ≤ e^{−N^s}) ; M2 élague les portes faibles le long d'une trajectoire. Prise finale : le coefficient de Fourier de parité (A12 au sens large).
4. Non.
5. CYC-0009, 0014, 0005 : arbre CNOT de j couches, compatible ; aucun transfert.
6. F1 : il faudrait un analogue booléen à profondeur libre. **Faible**.

### 284 · Séparation presque quartique R contre Q
1. Aucun exposant universel α < 4 ne vérifie R(f) ≤ C(1+Q(f))^α pour les fonctions totales.
2. Annoncé ; pas de compilation Lean ni de relecture.
3. A18 (fonctions F_{k,m} en colonnes) et A11 (couplage : effacer un zéro, deux exécutions identiques jusqu'à la première lecture modifiée).
4. Oui : la fonction F_{k,m} avec certificats et Forrelation.
5. CYC-0013 : coût randomisé exact N/2 de la détection d'omission, O(√N) quantique sous oracle cohérent ; coût de l'oracle non établi.
6. F9 : il faudrait un théorème de relèvement applicable à cette construction (non dit par la fiche). **Plausible**.

### 132 · Sensibilité contre sensibilité par blocs
1. Aucune borne bs(f) ≤ C·s(f)² n'est universelle ; exposant α > 2 atteint.
2. Annoncé ; déclaration Lean indexée, non compilée.
3. A18 : boules de Hamming emboîtées, tournois orientés, composition (lemme 4.2).
4. Oui : la fonction F_m.
5. CYC-0017 : la composition redonne la loi binomiale du poids cubique sur les couplages.
6. F1 : ressemblance de mesures de complexité. **Faible**.

### 127 · Influence des seuils polynomiaux
1. Aucun seuil de degré d n'a une influence totale > 8d√n (forme asymptotique de Gotsman–Linial).
2. Annoncé ; déclaration Lean indexée, correspondance non vérifiée.
3. A14 (inégalité universelle) ; la prise est la multiplication par la parité complète χ, qui échange arêtes sensibles et arêtes de signe égal.
4. Non pour la borne ; le corollaire 5 construit un algorithme d'apprentissage.
5. CYC-0040 (I ≤ 16√b sur tranches 2-CNF), CYC-0022 (condition nécessaire sur le degré de seuil moyen).
6. F5 : il faudrait relier cet apprentissage à une borne de circuits. **Faible**.

### 192 · Somme des corrélations linéaires
1. Aucune borne Σ f̂({i}) ≤ C√deg f n'est universelle (Gopalan–Servedio réfutée).
2. Annoncé ; aucune déclaration Lean.
3. A18 : amplification itérée d'une observation plus informative, puis signe d'une somme de scores.
4. Oui : la fonction témoin.
5. CYC-0009, 0022 : corrélations linéaires nulles sur le test de parité.
6. **Aucun** pont établi.

### 137 · Temps à un ruban en espace T^{2/5}
1. Indirectement : le langage d'arrêt en espace borné échappe au temps O(N^{5/2−ε}) à un ruban (corollaire 13).
2. Annoncé ; aucune exécution, aucune compilation.
3. Simulation économe (blocs décalés, rejeu par bloc), puis A5 (hiérarchie d'espace).
4. Oui : le simulateur.
5. CYC-0002 (décision en espace Õ(2^w poly N)) ; CYC-0036 (obstruction de factorisation des attaches).
6. F2 : même gabarit « simulation ⇒ borne par hiérarchie ». **Plausible**.

### 138 · Subset Sum et traduction de 3-SAT
1. Ne porte pas sur une absence : algorithmes 2^{0,49N} (M1) et espace 2^{0,199N} (M2).
2. Annoncé ; non exécuté ; pas de Lean.
3. Aucune d'absence ; A6 utilisé positivement (3-SAT → Subset Sum, N = 2v+2m).
4. Oui : la réduction, vérifiée sur 1 024 affectations.
5. CYC-0029 : l'exposant devient 2,94v + 0,98t, aucun gain.
6. F2 : il faudrait une réduction qui préserve N ≈ v. **Faible**.

### 378 · ETH réfutée, comptage sous-exponentiel
1. Principal : un algorithme (#SAT en 2^{o(n)}, espace polynomial), donc pas une absence ; corollaire 1.4 : un langage W ∈ E^NP a C_W(t) > c·t√log t pour une infinité de t.
2. Annoncé ; preuve Lean déclarée, imports non vérifiés, sans recompilation.
3. Corollaire : A6 + A5 (solveur rapide ⇒ contradiction avec la hiérarchie non déterministe), gabarit de Williams.
4. Oui : le solveur par contraction de tenseurs et un codage 3-CNF des circuits candidats (≤ 5V clauses).
5. CYC-0038 : projection existentielle 12 → 8 ; la table pondérée Σ b(p)h(p) redonne 12.
6. F2 : **plausible** ; transport exact mais minorant seulement superlinéaire.

### 379 · Tenseurs, VP ≠ VNP, tournesols
1. Annoncés : VF ⊊ VBP ⊊ VP ⊊ VNP sur tout corps (M2) ; minorant superpolynomial pour cycle hamiltonien et permanent (M3, car. ≠ 2) ; Fourier ≥ cJN√log N (M4) ; ω_F = 9/4 (M6) ; Ω(n√log n) pour la multiplication sur rubans sous Weak ETH (M5, conditionnel).
2. Sept prépublications ; Lean partiel (M2 : inclusions strictes oui, minorant explicite de grille non).
3. A3/A10 : prix spectral additif, multiplicatif, décroissant sous applications locales (M1→M2, M3) ; A6 (M6 par absurde sur le test d'absence de doublons ; M5 réduit à Weak ETH) ; A4 (M7).
4. Oui : les polynômes de sommes d'états sur chemins, arbres et grilles.
5. CYC-0003 : contraction pondérée exacte (545) ; remplacer un tournesol par son noyau perd 185 modèles.
6. F3 : **fort** pour F3 même (si VP ≠ VNP est confirmé) ; vers le P≠NP booléen, **faible**, la borne peut disparaître après substitution des tables.

## (a) Trois ponts prometteurs
1. **379 → F3.** Question : la déclaration `ClassSeparation.lean` compile-t-elle sans `sorry` ni axiome ajouté, et énonce-t-elle bien VP_F ⊊ VNP_F pour tout corps ?
2. **378 → F2.** Question : en rejouant le corollaire 1.4, quel exposant du solveur faudrait-il pour obtenir C_W(t) > t^{1+ε} au lieu de t√log t ?
3. **137 → F2.** Question : la proposition 11 (Õ(√T) à plusieurs rubans) donne-t-elle, par la même hiérarchie, une séparation analogue en modèle multiruban ?

## (b) Techniques absentes du lot
A1, A7 (sauf le Hall et l'orthogonalité côté laboratoire), A8, A9, A15, A16 (énumérations de contrôle seulement), A17, A19 (aucune barrière décrite).

## (c) Technique oubliée
**A20 · Monotone spectral multiplicatif** (spectre asymptotique de Strassen, M1 de 379) : additif sur les sommes, multiplicatif sur les produits, décroissant sous restrictions locales. Prise : un homomorphisme monotone. Proche de A10, mais il compare des termes dont la coupure varie.
