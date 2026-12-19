# Explorateur C — un objet tensoriel qui survive au cube, aux approximations, aux changements de représentation et aux annulations

Rapport scellé, 15 décembre 2026. Contexte neuf, sans carnet, sans littérature, sans web. Les résultats cités de mémoire sont marqués comme tels et n'ont pas été relus.
Scripts (Python, bibliothèque standard, `python3 -I`) : `C-scripts/s1_aplatissements.py`, `s2_fourier_anf.py`, `s3_relaxation_produit.py`, `s4_stabilisateurs_n3.py`.

Marques : `[Démontré]` (preuve donnée ici), `[Calculé]` (sortie d'un script de ce dossier), `[Inférence]` (raisonnement non vérifié en détail), `[De mémoire, non sourcé]`.

---

## Questions et réponses

**Un objet qui ne dépend que de la fonction booléenne échappe-t-il au blocage de l'idéal I ?**
Oui pour l'invariance, non pour le reste. Tout objet construit à partir de la table de vérité ne voit ni I, ni le degré formel, ni les annulations. La difficulté se déplace vers le contrôle porte par porte avec partage libre. Là, trois obstructions générales (O1 à O3, §1) ferment la plupart des voies avant tout calcul.

**Les mesures tensorielles classiques (rang, aplatissements, rang de bord, rang de tranches, spectre asymptotique) passent-elles le test des fonctions faciles ?**
Non. L'égalité EQ, calculable avec O(n) portes, a pour tenseur regroupé un tenseur unité (GHZ) de rang plein. IP et DISJ atteignent le rang d'aplatissement d'une fonction aléatoire `[Calculé]`. Ces mesures mesurent la profondeur 3 multilinéaire, pas la taille de circuit.

**Reste-t-il une transformation vivante ?**
Quatre survivent à mes réfutations, mais aucune ne fournit encore de borne : deux sont correctes mais plafonnées à une borne linéaire, deux sont des reformulations sans technique. La plus nette est la relaxation « produit » des projections booléennes (T8b). Elle est triviale en caractéristique p (elle contient NP via Valiant–Vazirani), non triviale en caractéristique 0. Toute preuve qui l'emprunte doit donc **distinguer la caractéristique 0 de la caractéristique p**. C'est un critère de tri concret.

---

## 0. Cadre et distinctions

- f : {0,1}ⁿ → {0,1}. Le tenseur de vérité est T_f ∈ (K²)^{⊗n}, avec T_f[x] = f(x). Le regroupement des n jambes en k blocs donne un tenseur d'ordre k et de format 2^{n/k} × … .
- Les mesures en jeu ne sont pas interchangeables : **rang tensoriel** (nombre minimal de termes produits), **rang de bord** et **coût géométrique** (adhérence d'orbite, degré d'une variété), **taille de circuit** (nombre de portes, avec partage), **taille de formule** (sans partage), **complexité multiplicative** (portes ET seules, XOR gratuits), **degré de réfutation** (mesure d'une preuve, pas d'un calcul), **coût d'une décision** (évaluer f(x)).
- Le blocage s'énonce ainsi `[Démontré]` : si C ≡ f modulo I, alors C − f̂ ∈ I, où f̂ est le représentant multilinéaire. Exemple : avec g₀ = x₁ et g_{k+1} = g_k ∧ g_k (produit), le circuit de taille k calcule x₁^{2^k} ≡ x₁. Toute composante homogène de degré ≥ 2 de C dépend du circuit, pas de f.

---

## 1. Quatre obstructions générales (avant toute proposition)

### O1. Tout transport algébrique exact se réduit à une restriction `[Démontré]`

Soit A = Fonctions({0,1}ⁿ, K) ≅ K^{2ⁿ} = K[x]/I, et φ : A → B un morphisme unitaire de K-algèbres commutatives. Les indicatrices e_x sont des idempotents orthogonaux de somme 1, donc les φ(e_x) aussi. Posons Q = {x : φ(e_x) ≠ 0}. Alors φ(g) = Σ_{q∈Q} g(q)·φ(e_q), et φ(A) ≅ K^Q.
Conséquence : tout objet obtenu par un morphisme exact (qui respecte ET = produit, NON = 1 − ·) ne contient que la restriction f|_Q. Calculer φ(f) dans B, même avec des constantes de B, revient à calculer f|_Q par un circuit arithmétique fonctionnel sur une extension de K (on passe à un corps résiduel de chaque composante ε_q B) `[Inférence pour cette dernière étape]`. **Une transformation utile doit donc perdre de l'information (approximation, relaxation) ou sortir du cadre « ET = produit ».**

### O2. Plafond linéaire des mesures multiplicatives `[Démontré]`

Soit μ une mesure sur l'état global d'un circuit (l'ensemble des fils), telle que :
(a) μ(entrées et constantes) ≤ c₀ ;
(b) μ(après une porte) ≤ c·μ(avant), partage compris (une copie est une porte) ;
(c) μ décroît quand on oublie des fils, et μ({f}) ≥ ν(f) ;
(d) ν(f) ≤ D^n pour toute f.
Alors s ≥ (log ν(f) − log c₀)/log c ≤ (n log D − log c₀)/log c = O(n).
Tout rang (tensoriel, de bord, de stabilisateur, d'aplatissement, booléen) d'un objet de taille D^n vérifie (d). **Aucune mesure de type rang, contrôlée multiplicativement, ne dépasse une borne linéaire en taille de circuit.** Pour aller au-delà, la mesure doit croître de façon additive porte par porte, sur un objet global de taille non bornée.

### O3. Mesures additives sur une seule fonction : elles bornent les formules, pas les circuits `[Démontré]`

Si μ(g ∘ h) ≤ μ(g) + μ(h) + 1, la récurrence sur un circuit avec partage compte chaque chemin. Elle borne la taille de la formule dépliée, qui peut valoir 2^s. Les mesures de Khrapchenko, de Nechiporuk ou de rang de Razborov sont de ce type `[De mémoire, non sourcé]`. Avec partage, il faut une mesure sur des **ensembles** de fonctions (état global), qui croisse de O(1) par porte.

### O4. Le quotient par I est exactement le monde booléen `[Démontré pour F₂, Inférence ailleurs]`

F₂[x]/I ≅ Fonctions(F₂ⁿ, F₂), avec + = ⊕ et × = ∧. Un circuit arithmétique sur F₂ lu modulo I **est** un circuit booléen sur la base {⊕, ∧, 1}, de même taille. Sur Q, un circuit arithmétique juste sur le cube se réduit modulo un premier p qui ne divise pas les dénominateurs, parce que la valeur vraie 0 ou 1 se conserve modulo p. On obtient un circuit booléen de taille s·polylog(p). Le contrôle de p est une `[Inférence]` (constantes quelconques : passage à un corps fini par morphisme d'anneau, taille non bornée ici). Forbes, Kumar et Saptharishi (2016) vont dans ce sens : une borne fonctionnelle pour des circuits généraux donnerait une borne booléenne `[De mémoire, non sourcé]`.
**Conséquence : se libérer de la représentation sans rien perdre ne coûte pas moins qu'une borne de circuit booléen.** O1 et O4 disent la même chose de deux façons.

### Barrières reconnues

- **Preuves naturelles** (Razborov–Rudich, 1994/1997) `[De mémoire, non sourcé]`. Toute propriété de T_f décidable en temps 2^{O(n)} et vraie pour une fraction 2^{−O(n)} des fonctions ne prouve pas de borne superpolynomiale si de bonnes fonctions pseudo-aléatoires existent.
- **Relativisation** (Baker–Gill–Solovay, 1975).
- **Algébrisation** (Aaronson–Wigderson, 2008) : elle concerne précisément les arguments qui évaluent l'extension multilinéaire hors du cube (T8b).

---

## 2. Les transformations

Pour chacune : (1) mécanisme ; (2) invariance ; (3) réfutation ; (4) première implication manquante ; (5) test et critère d'arrêt.

### T1. Tenseur de vérité regroupé et invariants de restriction

1. **Mécanisme.** T_f, regroupé en k blocs. On mesure le rang, le rang de bord, les rangs d'aplatissement (k = 2 : rang de la matrice de communication), le rang de tranches (Tao, 2016), le rang géométrique (Kopparty–Moshkovitz–Zuiddam, 2020), les points du spectre asymptotique de Strassen (fonctionnelles quantiques, Christandl–Vrana–Zuiddam, 2018), le rang booléen et la rigidité (Valiant, 1977) `[De mémoire, non sourcé]`.
   Contrôle par porte : NON donne 1 − T (rang + 1). ET donne le produit de Hadamard T_g ∘ T_h, c'est-à-dire T_g ⊗ T_h suivi, sur chaque jambe partagée, de la multiplication μ : K² ⊗ K² → K². C'est une restriction après regroupement, donc rang(T_{gh}) ≤ rang(T_g)·rang(T_h) `[Démontré]`. Le partage est gratuit (μ absorbe la copie), mais le contrôle est multiplicatif, donc soumis au plafond O2.
2. **Invariance.** Totale : l'objet ne dépend que de f.
3. **Réfutation.**
   - **EQ** (x = y par blocs, O(n) portes) : la matrice naturelle est l'identité, de rang plein sur Q et sur F₂ (128 sur 128 pour n = 14) `[Calculé, s1]`. Regroupée en k blocs, T_EQ est le tenseur unité ⟨2^{n/k}⟩. Le rang de tranches, le rang géométrique et les fonctionnelles quantiques y atteignent leur maximum `[Démontré pour le rang de tranches de l'unité, de mémoire pour les autres]`.
   - **IP** (AC⁰[⊕], profondeur 2) : rang rationnel 2^{n/2} − 1 contre 2^{n/2} pour une fonction aléatoire (127 contre 128 pour n = 14). Sur F₂, le même rang vaut seulement n/2 = 7 `[Calculé]`. Le choix du corps change tout.
   - **DISJ** (AC⁰) : rang plein `[Calculé]`.
   - Sur les 126 coupes équilibrées pour n = 10, EQ et DISJ ont le même maximum (32) que la fonction aléatoire `[Calculé]`.
   - Tableau `s1`, n = 10, max sur les coupes : PAR 2, AFF 2, MAJ 5, 2-CNF monotone sur le cycle 17, IP 31, DISJ 32, EQ 32, aléatoire 32.
   - Rang tensoriel d'ordre ≥ 3 : EQ n'en atteint pas le maximum, mais aucune borne inférieure explicite forte n'est connue. Raz (2010) : un rang ≥ n^{r(1−o(1))} pour un tenseur explicite d'ordre r = ω(1) donnerait des bornes pour les **formules arithmétiques** `[De mémoire, non sourcé]`. Son argument exploite le degré r et la structure ensemble-multilinéaire, que le calcul booléen ne conserve pas (le blocage lui-même).
   - **Réfutée** comme mesure de circuit. Elle mesure la complexité ΣΠ à facteurs univariés : rang sur Q = profondeur 3 multilinéaire ; rang sur F₂ = nombre minimal de sous-cubes dont le XOR vaut f.
4. **Manque.** Sans objet pour les circuits généraux. Utile pour les modèles en lecture unique (ROABP, ensemble-multilinéaire), où la restriction au cube commute avec le modèle. La dimension d'évaluation est alors exactement fonctionnelle, comme chez Forbes, Shpilka, Tzameret et Wigderson (2016) `[De mémoire, non sourcé]`.
5. **Test.** Déjà fait : EQ et DISJ égalent l'aléatoire. **Arrêt atteint.**

### T2. Approximations : degrés approchés, polynômes probabilistes, rangs approchés et de signe, norme de Fourier

1. **Mécanisme.**
   - Degré ε-approché réel ; degré probabiliste sur F_p (Razborov 1987, Smolensky 1987) : ET et OU de fan-in quelconque ont un degré probabiliste O(log 1/ε), l'erreur s'additionne sur les portes (partage compris) et le degré se multiplie par couche.
   - Rang approché, rang de signe.
   - Norme L1 de Fourier de (−1)^f, sous-multiplicative.
2. **Invariance.** Totale, par définition (la mesure porte sur f ou sur son voisinage).
3. **Réfutation.**
   - Le degré multiplicatif par couche ne contrôle que la profondeur constante (O2 par couche).
   - Fonctions faciles à grande mesure :
     - parité, degré approché réel n ;
     - MAJ, degré probabiliste Ω(√n) sur F₃ `[De mémoire]`, alors que MAJ est dans TC⁰ ⊆ NC¹ ;
     - IP, rang de signe 2^{n/2} (Forster, 2001) `[De mémoire]` et norme L1 de Fourier 2^{n/2}, **plus grande que celle d'une fonction aléatoire** (256 contre 204 pour n = 16) `[Calculé, s2]` ;
     - DISJ, rang approché 2^{Θ(√n)} (Razborov 2003, Sherstov 2008) `[De mémoire]`.
   - **Réfutée** au-delà de la profondeur constante.
4. **Manque.** Un contrôle additif du degré par porte, impossible pour un degré (le produit additionne les degrés) : c'est O3.
5. **Arrêt atteint** pour les circuits généraux. La voie reste valide pour AC⁰[p].

### T3. Décision = addition idempotente : semi-anneau booléen ou tropical

1. **Mécanisme.** Le problème de décision devient un polynôme sur ({0,1}, ∨, ∧) ou sur (min, +). Les mesures sont monotones (approximations de Razborov avec tournesols, rang booléen).
2. **Invariance.** Valide pour les circuits monotones seulement. La négation sort du semi-anneau.
3. **Réfutation.** Couplage parfait : bornes monotones n^{Ω(log n)} (Razborov, 1985), problème dans P. Tardos (1988) : écart exponentiel entre monotone et général pour une fonction de P `[De mémoire, non sourcé]`. Rang booléen de EQ = 2^{n/2} (ensemble trompeur de la matrice identité) `[Démontré]`. **Réfutée.**
4. **Manque.** Un traitement de la négation, ce qui revient à O4.
5. **Arrêt atteint.**

### T4. Décision → comptage (fonction de partition, polynôme d'homomorphisme, Holant)

1. **Mécanisme.** On remplace D_G(T) = ∨_σ ∧_e T_e(σ) par Z_G(T) = Σ_σ Π_e T_e(σ), dont chaque entrée de table est une indéterminée : c'est le cadre de départ du blocage.
2. **Invariance.** Z_G est un polynôme formel canonique. Mais il n'est pas un invariant de la fonction de décision : D = [Z > 0] sur les entrées 0/1.
3. **Réfutation.**
   - **Couplage parfait** : décider est dans P, compter est #P-complet, et le permanent est VNP-complet (Valiant, 1979) `[De mémoire]`.
   - **2-CNF monotones** : évaluer est trivial ; le comptage est #P-complet (Valiant, 1979) `[De mémoire]`.
   - Pour le cycle à n = 16, la forme normale algébrique a 835 monômes et un degré 16 sur F₂, pour une fonction de profondeur 2 `[Calculé, s2]`.
   - Une borne sur Z_G ne dit rien de la décision. **Réfutée** : c'est précisément le blocage.
4. **Manque.** Un lien de Z vers D qui ne passe pas par l'idempotence. O1 dit qu'il n'en existe pas d'exact.
5. **Arrêt atteint.**

### T5. Le circuit comme réseau de tenseurs : coupes et largeur arborescente

1. **Mécanisme.** On passe par le foncteur FinSet → Vect (ensemble X ↦ K^X, produit cartésien ↦ ⊗) : chaque porte est un tenseur 2 × 2 × 2 de 0 et de 1, chaque partage est le tenseur de copie δ (GHZ). T_f est la contraction du réseau sur les fils internes.
   Observation : un circuit déterministe donne, pour chaque x, **un seul** terme non nul dans la somme sur les fils internes. Le réseau est sans annulation et non ambigu `[Démontré]`. Pour une coupe (A|B) des entrées et un ensemble W de portes dont le retrait sépare A de B, on a rang(M_f^{A|B}) ≤ 2^{|W|} `[Démontré]`.
2. **Invariance.** Le membre de gauche ne dépend que de f. Le partage est compté une fois par porte, puisque W est un ensemble de sommets.
3. **Réfutation.** Plafond : log rang ≤ n/2. Au mieux, les séparateurs du graphe du circuit valent Ω(n), ce qui ne dit rien de la taille. **Correcte, plafonnée (O2).**
4. **Manque.** Une quantité additive sur la contraction (pas multiplicative). Le caractère non ambigu (un seul témoin par entrée) n'est exploité nulle part : c'est la seule propriété que les circuits ont et que les polynômes de comptage n'ont pas.
5. **Test.** Comparer, pour n ≤ 12, le séparateur minimal de circuits optimaux connus et log₂ rang. Arrêt : si l'écart est Θ(1), aucune information au-delà de la communication.

### T6. État de phase et rang de stabilisateur → complexité multiplicative

1. **Mécanisme.**
   - On associe à f l'état ψ_f = 2^{−n/2} Σ_x (−1)^{f(x)} |x⟩ ∈ (C²)^{⊗n} et son rang de stabilisateur χ (nombre minimal d'états stabilisateurs de somme ψ_f).
   - Circuit {∧, ⊕, ¬} à k portes ET → oracle de phase réversible :
     - les XOR sont des CNOT (Clifford) ;
     - le partage est un CNOT vers un ancilla |0⟩ (Clifford, donc gratuit) ;
     - chaque ET est une porte de Toffoli, appliquée au calcul puis au décalcul, soit 2k Toffoli.
   - CCZ = I − 2|111⟩⟨111|, et projeter un état stabilisateur sur un état de base de trois qubits donne un état stabilisateur ou 0. Chaque Toffoli multiplie donc χ par au plus 2. Les ancillas finaux |0⟩ ne changent pas χ.
   - D'où **MC(f) ≥ ½ log₂ χ(ψ_f)** `[Démontré]`.
2. **Invariance.** ψ_f ne dépend que de f. Annulations et représentations sont invisibles. Approximation : on remplace χ par un rang approché.
3. **Réfutation.**
   - Vérifié exhaustivement pour n = 3 : les 1080 états stabilisateurs sont engendrés ; ψ_f est stabilisateur **si et seulement si** deg_{F₂} f ≤ 2, pour les 256 fonctions `[Calculé, s4]`. Les cubiques ont χ = 2 (ψ = |+++⟩ − (2/√8)|111⟩).
   - Fonctions faciles :
     - parité et IP sont quadratiques, donc χ = 1 : la borne nulle est cohérente ;
     - MAJ₃ = x₁x₂ + x₁x₃ + x₂x₃ sur F₂ : χ = 1, MC = 1, pas de contradiction.
   - Aucune fonction facile ne la contredit, puisqu'elle est correcte.
   - Mais χ ≤ 2ⁿ, donc la borne est ≤ n/2 (O2), plus faible que la borne classique MC ≥ deg_{F₂} − 1 (Schnorr) `[De mémoire]` pour les fonctions de haut degré.
   - Même famille : rang non gaussien via les matchgates et les transformations holographiques de Valiant (2008), qui exploitent les annulations `[De mémoire]`.
   - **Survit comme outil correct, mort pour les bornes superlinéaires.**
4. **Manque.** Une fonction explicite de bas degré (cubique) avec log χ(ψ_f) = Ω(n), qui donnerait MC = Ω(n) là où le degré donne 2. Les bornes inférieures connues sur le rang de stabilisateur sont faibles (Peleg–Shpilka–Volk, vers 2022) `[De mémoire, non sourcé]`.
5. **Test.** n = 4 et 5 : χ de cubiques aléatoires contre MC exact (énumération). Arrêt : si log₂ χ ≤ 2 sur toutes les cubiques à n = 5, la mesure ne sépare rien d'intéressant à petite taille.

### T7. Variété graphe du circuit : systèmes quadratiques

1. **Mécanisme.**
   - À un circuit C, on associe le système en (x, w) ∈ K^{n+s} :
     - axiomes booléens sur x ;
     - w_g − w_a·w_b = 0 pour un ET ;
     - w_g + w_a − 1 = 0 pour un NON.
   - **Une porte = une équation et une variable, partage gratuit** (w_g est réutilisé). Le contrôle est **additif** : on échappe au plafond O2.
   - f est la coordonnée w_sortie sur la fibre, qui est unique au-dessus de chaque x du cube.
   - Mesure Q_uniq(f) : nombre minimal d'équations quadratiques (variables auxiliaires libres) dont la fibre au-dessus de chaque point du cube est un point unique, avec une coordonnée égale à f. Version existentielle Q_∃(f) : f⁻¹(1) est la projection de la variété.
2. **Invariance.** Q dépend de f seul.
3. **Réfutation.**
   - Q_∃ sur F₂ correspond aux circuits non déterministes : SAT a Q_∃ polynomial. **Q_∃ est réfutée** : la projection existentielle capture NP, pas P.
   - Q_uniq est compris entre la taille de circuit et la complexité (UP ∩ coUP)/poly. Elle n'est pas réfutée par les fonctions faciles, qui ont des systèmes triangulaires courts.
   - Le seul outil géométrique naturel, le degré de Bézout et de Strassen (1973), est plafonné : la fibre totale compte 2ⁿ points, donc log deg ≤ n (O2) `[Démontré pour le plafond]`.
   - **Survit comme reformulation, sans technique.**
4. **Manque.** Un invariant d'idéal (régularité, fonction de Hilbert relative à la projection) qui croisse d'au plus O(1) par équation ajoutée et ne soit pas borné par n.
5. **Test.** n ≤ 4 : comparer Q_uniq (recherche exhaustive sur F₂, systèmes à ≤ 6 équations) et taille de circuit. Arrêt : si Q_uniq < taille pour une fonction (un système non triangulaire plus court), la mesure n'est plus la taille de circuit et il faut la situer avant de continuer.

### T8. Projections booléennes vues comme restrictions de tenseurs (GCT sur les tables de vérité)

1. **Mécanisme.** Projections de Skyum et Valiant (1985) : f est une p-projection d'une famille universelle U_m, complète pour P/poly (évaluation de circuit) `[De mémoire]`. En tenseurs : T_f = (⊗_i Φ_i) T_{U_m}. Les jambes de U affectées à x_i sont fusionnées par la multiplication diagonale μ^{(G_i)} ; les jambes affectées aux constantes sont contractées avec e₀ ou e₁. Le cube est intégré : aucun idéal I, aucune représentation.
   - **T8a, relaxation linéaire** (Φ_i quelconque) : **triviale** `[Démontré]`. Pour U = EQ sur n blocs de n bits (O(n²) portes), T_EQ regroupé vaut Σ_v e_v^{⊗n}. On prend Φ_1(e_v) = f(v)e_{v₁} et Φ_i(e_v) = e_{v_i} : on obtient T_f pour **toute** f. C'est l'analogue de « l'unité tensorielle domine tout ».
   - **T8b, relaxation produit** (Φ_i = μ ∘ ⊗_{j∈G_i} M_j, avec des M_j ∈ M₂(K) quelconques, jambes libres contractées avec des vecteurs quelconques). On a alors T_f[x] = Σ_y U(x, y)·Π_j w_j(y_j) : c'est l'extension multilinéaire de U évaluée en des points produits, avec des substitutions affines y_j ↦ a_j + b_j x_{i(j)}. Le groupe GL₂^{×m} agit (orbite SLOCC de l'état |U⟩), suivi de fusions diagonales.
2. **Invariance.** Totale : seules les tables T_f et T_U interviennent. Correction : une projection booléenne est un cas particulier, donc taille relaxée ≤ taille de projection. Une borne inférieure relaxée est une borne de circuit `[Démontré]`.
3. **Réfutation.**
   - **Puissance des annulations** `[Calculé, s3]` : U = t ∨ (y₁ ∧ … ∧ y_n), de taille n + 1, a pour extension Û = t + (1 − t) Π y_j. Avec t := ½ et y_j := 1 − 2x_j, Û vaut NON-PARITÉ sur tout le cube (vérifié pour n ≤ 12 en arithmétique exacte). Aucune projection booléenne de U ne donne la parité (énumération pour n = 3). La relaxation transforme donc un OU de ET en parité, que AC⁰ ne calcule pas.
   - **Caractéristique p : triviale pour NP.** Sur F₂, contracter une jambe libre avec (1, 1) somme modulo 2 sur y. La relaxation contient donc ⊕P/poly. Or NP ⊆ ⊕P/poly (isolement de Valiant–Vazirani, 1986, amplifié non uniformément ; ⊕P est clos par ET et OU polynomiaux), et même PH ⊆ ⊕P/poly (Toda, 1991) `[Inférence fondée sur des résultats de mémoire]`. De même sur F_p avec Mod_pP. **Réfutée en caractéristique p.**
   - **Caractéristique 0 : non réfutée.** Avec les poids (1, −1), la contraction donne des différences de comptages, donc des fonctions GapP. La classe relaxée contient les fonctions booléennes égales à une fonction GapP, soit SPP/poly, qui contient UP (Fenner–Fortnow–Kurtz, 1994) `[Inférence]`. On ne sait pas si NP ⊆ SPP/poly ; cela aurait des conséquences fortes (PP^NP ⊆ PP) `[Inférence]`.
   - **Non-trivialité** : sur un corps fini de taille q, le nombre de fonctions atteintes par des U de taille ≤ m est ≤ 2^{poly(m)·log q}, contre 2^{2ⁿ} fonctions `[Démontré]`. Sur Q, il faudrait une borne du nombre de points du cube sur une variété de petite dimension et de degré contrôlé `[Inférence]`.
   - **T8b survit en caractéristique 0**, mais une borne pour SAT y entraînerait NP ⊄ SPP/poly : plus fort que P ≠ NP.
4. **Manque.**
   - Une fonction Φ sur les tenseurs telle que :
     - Φ décroît sous les applications locales et les fusions diagonales ;
     - Φ(T_{U_m}) ≤ poly(m) sur une famille P-complète, ce qui exclut tout rang (O2 et EQ) ;
     - Φ(T_SAT) est superpolynomial ;
     - Φ dépend de la caractéristique, puisqu'elle doit échouer sur F₂.
   - Piste : multiplicités de représentations de SL₂^{×m} dans l'adhérence d'orbite, à la manière de GCT. Pour permanent et déterminant, les obstructions d'occurrence n'existent pas (Bürgisser–Ikenmeyer–Panova, 2016) `[De mémoire]`. L'évaluation hors du cube est le cadre exact de l'algébrisation : une preuve par extension multilinéaire en boîte noire algébrise probablement `[Inférence]`.
5. **Test.** Pour n = 2 ou 3 et un U universel minuscule (m ≤ 6) :
   - énumérer les fonctions atteintes par projection booléenne ;
   - calculer celles atteintes par relaxation produit sur F₃, F₅ et Q, avec résolution exacte des systèmes ;
   - mesurer l'écart selon la caractéristique.

   Arrêt : si la relaxation sur Q atteint déjà toutes les fonctions de 3 bits à partir d'un U de taille O(1) (comme sur F₂ par la puissance ⊕), la relaxation produit est trop grossière en caractéristique 0 aussi. Abandonner T8b.

### T9. Le circuit en inconnue : réfuter « f a un circuit de taille s »

1. **Mécanisme.** Transformation à laquelle la question ne fait pas penser : la fonction devient une **constante** et le circuit l'**inconnue**. Variables :
   - sélecteurs de câblage et de type de porte ;
   - valeurs des fils pour chacune des 2ⁿ entrées.

   Équations quadratiques : cohérence des portes et sortie = f(x). On compte 2ⁿ·s équations, et T_f n'apparaît que linéairement dans les seconds membres. La propriété mesurée est le degré, ou la taille, d'une réfutation (Nullstellensatz, calcul polynomial, sommes de carrés).
2. **Invariance.** Le système quantifie sur **toutes** les représentations à la fois. Partage et annulations sont intégrés par construction. Approximations : on ajoute des variables d'erreur pour « juste sur une fraction 1 − ε ».
3. **Réfutation et précaution.**
   - C'est un degré de réfutation, c'est-à-dire une mesure de la **preuve** de la borne, pas un coût de décision. Ne pas les confondre.
   - Barrière : une réfutation de degré d se trouve en temps N^{O(d)} avec N = 2ⁿ. Pour d constant, la méthode est constructive au sens de Razborov–Rudich, et elle est large si elle marche pour les fonctions aléatoires. Elle est donc naturelle et bloquée par les fonctions pseudo-aléatoires `[Inférence]`. Il faut d = ω(1), et même d ≥ n^{Ω(1)} contre des fonctions pseudo-aléatoires fortes.
   - Résultats connus de difficulté de ces formules pour la résolution et le calcul polynomial : Razborov 1995 et Razborov 2015 (générateurs pseudo-aléatoires difficiles) `[De mémoire, non sourcé]`.
   - **Survit comme formulation**, sans technique, et sous une barrière naturelle quasi-polynomiale.
4. **Manque.** Un système de preuve pour lequel le degré nécessaire contre f aléatoire et contre f pseudo-aléatoire diffère, sans que la recherche de réfutation soit efficace.
5. **Test.** n = 2 ou 3, s = 1 ou 2, base {∧, ∨, ¬} : calculer le degré minimal de Nullstellensatz sur F₂ (algèbre linéaire) qui réfute « XOR₂ en une porte » ou « MAJ₃ en 2 portes ». Suivre la croissance du degré avec s − s_min. Arrêt : si le degré est constant quand l'écart grandit, aucune information quantitative.

---

## 3. Tableau des fonctions de réfutation (n = 16 sauf mention) `[Calculé, s1 et s2]`

| Fonction | Facile ? | rang aplat. Q (n = 14) | rang F₂ (n = 14) | deg_R | monômes Z | deg F₂ | monômes F₂ | L1 Fourier |
|---|---|---|---|---|---|---|---|---|
| PAR | AC⁰[⊕] | 2 | 2 | 16 | 65 535 | 1 | 16 | 1 |
| IP | AC⁰[⊕] | 127 | 7 | 16 | 255 | 2 | 8 | 256 |
| DISJ | AC⁰ | 128 | 128 | 16 | 256 | 16 | 256 | 51,9 |
| EQ | AC⁰ | 128 | 128 | 16 | 65 536 | 8 | 6 561 | 3,0 |
| MAJ | TC⁰ | 7 | 7 | 16 | 26 333 | 16 | 26 333 | 109,8 |
| 2-CNF cycle | AC⁰ | 4 | 4 | 16 | 835 | 16 | 835 | 40,7 |
| aléatoire | — | 128 | 126 | 16 | 61 200 | 16 | 32 699 | 204,2 |

Lecture : chaque colonne est maximale, ou presque, pour au moins une fonction facile. Le représentant multilinéaire de la parité sur Z est dense en monômes (2¹⁶ − 1 monômes), alors qu'elle est de rang 2 et de degré 1 sur F₂. Les mesures sur « l'expression formelle » se trompent dès la parité.

---

## 4. Bilan

**Neuf transformations proposées** (T1 à T9 ; T8 en deux variantes), plus quatre obstructions générales.

Réfutées : T1 (EQ, IP, DISJ), T2 (parité, MAJ, IP, DISJ), T3 (couplage, Tardos), T4 (couplage et permanent, 2-CNF monotones), T7-∃ (capture NP), T8a (EQ), T8b en caractéristique p (Valiant–Vazirani, Toda).

Survivantes :
- **T5** (coupes du réseau de tenseurs) : correcte, partage compris, plafonnée à n/2.
- **T6** (rang de stabilisateur de ψ_f) : correcte, MC ≥ ½ log₂ χ ; vérifiée à n = 3, plafonnée à n/2.
- **T7-unique** (systèmes quadratiques à fibre unique) : contrôle additif sans plafond, reformulation sans invariant connu.
- **T8b en caractéristique 0** (relaxation produit des projections) : correcte et non triviale sur corps finis par comptage. Elle contient la puissance des annulations (parité depuis OU∘ET) et SPP/poly. Toute preuve doit distinguer la caractéristique 0 de la caractéristique p et éviter l'algébrisation.
- **T9** (réfutation de « f ∈ SIZE(s) ») : invariante par construction ; mesure de preuve, sous barrière naturelle pour un degré constant.

**Ingrédient manquant commun** `[Inférence]` : une quantité **additive par porte sur un état global de taille non bornée** (pour échapper à O2 et O3). Elle doit ne dépendre que de f (pour échapper au blocage) et ne pas être à la fois constructive en temps 2^{O(n)} et large (pour échapper aux preuves naturelles). Pour T8b, elle doit de plus échouer en caractéristique p. Aucune mesure connue de moi ne remplit les quatre conditions. Le premier test le moins coûteux et le plus discriminant est celui de T8b (§2, T8.5) : il tranche si la relaxation produit en caractéristique 0 est déjà grossière à 3 variables.

Estimation de mes jetons : environ 60 000 (raisonnement compris), dont environ 10 000 en sorties de scripts et rédaction.
