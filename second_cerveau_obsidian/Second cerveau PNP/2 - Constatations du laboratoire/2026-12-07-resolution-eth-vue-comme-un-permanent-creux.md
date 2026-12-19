---
aliases:
  - "Résolution · Peut-on calculer le permanent d’une matrice creuse, et donc compter les solutions d’une 3-CNF, en temps sous-exponentiel ?"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-resolution-eth-vue-comme-un-permanent-creux.md"
---

# Résolution · Peut-on calculer le permanent d’une matrice creuse, et donc compter les solutions d’une 3-CNF, en temps sous-exponentiel ?

Statut — Résultat annoncé. Cette fiche rapporte un exposé, non relu par des pairs, d’un résultat lui-même annoncé : Ryan O’Donnell, « Some exposition of “The Exponential Time Hypothesis Is False” », 30 octobre 2026, 20 pages, qui réécrit le manuscrit d’OpenAI d’octobre 2026 (révisé le 25 octobre). La note de titre dit l’exposé produit avec des modèles de langage. Les 20 pages ont été lues sur l’image par un agent Claude le 7 décembre 2026 ; aucune vérification par un mathématicien.  
Relevé — 2026-12-07  
Mots-clés — ETH, #3SAT, comptage exact, permanent, matrice creuse, degré borné, formule de Ryser, permanent de petit rang, comptage par couleurs, petits blocs plus petit rang, formule d’addition du permanent, dérivées par sous-matrices, interpolation d’Hermite, étiquettes par mots, cube booléen, produit tensoriel, matrice i-sympathique, transformée de Hadamard, polynôme qui coïncide avec la parité, queue binomiale, correction de petit rang, espace polynomial, sparsification, polynôme probabiliste du OU, réduction de Valiant, algébrisation, décomposition, une somme sur tous les appariements devient facile en quelques points voisins  
Concepts — transfert, comptage, asymptotique, decision

## Questions et réponses

**Comment calculer exactement la somme pondérée des appariements parfaits d’un graphe biparti où chaque sommet a peu de voisins, sans parcourir tous les sous-ensembles de sommets ?** En déformant la matrice. On construit une famille de matrices, de degré faible en un paramètre, égale à la matrice donnée en zéro et, en quelques points spéciaux, égale à des blocs diagonaux plus une correction de petit rang. En ces points, la somme et ses premières dérivées se calculent vite ; on revient à zéro par interpolation. Le gain vient de ce que le degré de la famille est petit devant le nombre de points.

**Comment l’exposé d’O’Donnell 2026 réécrit-il la réfutation de l’hypothèse du temps exponentiel ?** Il ne passe ni par les formes linéaires déformées ni par les mesures entières du manuscrit (OpenAI 2026), mais par le permanent. Son théorème 6.1 calcule exactement et de façon déterministe le permanent d’une matrice rationnelle n × n à au plus Δ coefficients non nuls par ligne et par colonne en temps 2^{O(n(log log n)²/√log n)}, ce qui compte les solutions d’une 3-CNF à n variables et O(n) clauses dans le même temps. L’annexe A met l’algorithme en espace polynomial ; l’annexe B traite toute 3-CNF par un algorithme aléatoire en 2^{O(n(log log n)³/√log n)}.

**Que dit l’exposé des limites de la méthode ?** Une seule minoration : sans correction de rang, la déformation doit être de degré au moins ℓ, le nombre de points, et ne fait alors rien gagner (section 5.1). Il ne minore pas le rang de la correction pour un degré donné et ne dit rien de l’optimalité de l’exposant. Il obtient un exposant moins bon que le manuscrit et renvoie à celui-ci pour le cas général déterministe.

## En mots simples

On veut calculer une grande somme sur toutes les façons d’apparier deux rangées d’objets, quand chaque objet n’a que peu de partenaires permis. Le calcul direct coûte une exponentielle de la taille. On remarque que deux cas sont faciles : un tableau fait de petits carrés séparés, et un tableau qui ne contient que peu d’information indépendante ; leur somme reste facile si l’on traite les carrés un par un. On fait alors glisser le tableau donné, par une famille qui dépend doucement d’un paramètre, de sorte qu’en quelques valeurs du paramètre il soit de cette forme facile. On calcule là la somme et ses premières variations, puis on revient par interpolation à la valeur de départ, qui est le tableau d’origine.

## Ce qui a débloqué

- **Familles** — algébrisation, décomposition
- **Sphère de départ** — complexité et algorithmes (comptage exact de 3-SAT, permanent d’une matrice creuse)
- **Transformation** — remplacer le permanent de A par celui d’une famille polynomiale A(t) = L(I_C ⊗ J(t))R′ de degré O(√log n), égale à A en t = 0, qui devient « petits blocs plus petit rang » aux points t = 1, …, ℓ
- **Sphère d’accueil** — algèbre (permanent, rang, produits tensoriels, interpolation d’Hermite), probabilités (queue binomiale), combinatoire et graphes (étiquetage glouton, appariements parfaits)
- **Outil** — l’algorithme du permanent pour une matrice « petits blocs plus petit rang » (lemme 2.1), les dérivées tirées des permanents de sous-matrices (lemme 3.1), et la famille J(t) bâtie sur un polynôme qui coïncide avec la parité sauf sur une fraction ℓ^{−100} des motifs de signes (théorème 5.1) — ancrage : « Le permanent d’une matrice « petits blocs plus petit rang » se calcule en enregistrant, bloc par bloc, combien d’extrémités reçoivent chaque couleur de la correction. »
- **Hypothèse qui rend l’outil applicable** — matrice à au plus Δ = O(1) coefficients non nuls par ligne et par colonne, pour que l’étiquetage glouton par mots existe ; et degré d petit devant le nombre ℓ de points, pour que l’ordre h des dérivées reste loin de n — ancrage : « Aux ℓ points spéciaux, chaque matrice de la famille est une somme de blocs diagonaux de taille au plus 3n/q et d’une même correction de rang au plus M/ℓ^100. »
- **Forme d’obstacle levé** — il fallait une grande somme sur tous les appariements, alors qu’on ne savait la calculer vite que pour des tableaux en petits carrés séparés ou des tableaux de peu d’information indépendante — ancrage : « On remarque que deux cas sont faciles : un tableau fait de petits carrés séparés, et un tableau qui ne contient que peu d’information indépendante ; leur somme reste facile si l’on traite les carrés un par un. »
- **Ce que l’outil ne donne pas** — un temps polynomial ; l’exposant O(n/√log n) du manuscrit à densité bornée ; un algorithme déterministe pour une 3-CNF quelconque ; les k-CNF pour k > 3 ; une borne inférieure sur le rang de la correction
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Comment la preuve marche

D’après l’exposé (O’Donnell 2026), pages lues sur l’image.

1. **Plan** (section 1, p. 1–2). On récupère per(A) en interpolant le polynôme d’une variable P(t) = per(A(t)). Neuf étapes : permanents structurés, dérivées, famille à nombreux points faciles, interpolation, étiquettes par mots, factorisation par des copies du cube booléen, une coordonnée laissée seule, correction de petit rang, polynôme tiré de la parité.
2. **Permanents structurés** (section 2, p. 3–5). La formule de Ryser 1963 coûte O(n2ⁿ). Pour E = UVᵀ de rang r, chaque arête choisie prend l’une de r couleurs, et une programmation dynamique sur les nombres d’extrémités de chaque couleur coûte O(r·C(n+r, r)) = n^{O(r)} (Barvinok 1996, sous forme de programmation dynamique ; formules 2.3 à 2.5). Le permanent d’une matrice « petits blocs plus petit rang » se calcule en enregistrant, bloc par bloc, combien d’extrémités reçoivent chaque couleur de la correction. Lemme 2.1 : si B a des blocs diagonaux correspondants de taille au plus s et rang(E) ≤ r, le permanent de A = B + E et celui de toute sous-matrice carrée coûtent poly(n)·2^{O(s)}·n^{O(r)} opérations (formule 2.6). L’exposé note que B et E, faciles chacun, ne rendent pas leur somme facile d’eux-mêmes : c’est le traitement bloc par bloc des tables de comptage qui le fait.
3. **Dérivées par sous-matrices** (section 3, lemme 3.1, p. 5–6). Si tout permanent de sous-matrice carrée de A(t₀) coûte T, alors P(t₀), …, P^{(h−1)}(t₀) coûtent ensemble T·poly(n)·(n/h)^{O(h)} pour 1 ≤ h ≤ n/2. La formule d’addition per(B + C) = Σ per(B[Sᶜ, Tᶜ])·per(C[S, T]) (formule 2.2), appliquée à Δ(z) = A(t₀ + z) − A(t₀), dont chaque terme est divisible par z, ne garde que |S| = |T| < h (formule 3.1) : les grands permanents restent ceux de sous-matrices de A(t₀), les petits se calculent sur ℚ[z]/(z^h).
4. **Retour à zéro** (section 3.1, proposition 3.2, p. 6). Si deg A(t) ≤ d, deg P ≤ nd ; les dérivées d’ordre 0 à h − 1 en ℓ points distincts déterminent P dès que ℓh > nd (interpolation d’Hermite). Avec h = ⌊nd/ℓ⌋ + 1 ≤ n/2, per(A) coûte poly(n)·2^{O(s + r log n + h log(n/h))} (formule 3.2). Toute borne connue sur deg P peut remplacer nd, ce que sert l’annexe B.
5. **Une couleur par ligne et par colonne** (section 4.1, p. 6–8). Avec q = Θ(√n) couleurs, A se lit comme une grille de blocs à au plus un coefficient non nul chacun, de diagonale nulle (formule 4.1). On écrit A = LR avec une coordonnée intermédiaire par paire ordonnée de couleurs, on insère l’identité, puis on retourne chaque paire de lignes de R : A = LR = LIR = L𝒥R′ avec 𝒥 = diag(X, …, X), X la matrice d’échange 2 × 2 (formule 4.3). Remplacer 𝒥 par I donne B = LIR′, diagonale par blocs de taille O(√n) (formule 4.4). Mais une seule matrice facile ne suffit pas : interpoler linéairement de B à A donne un polynôme de degré n.
6. **Étiquettes par mots** (sections 4.2 et 4.3, p. 8–9). Lignes et colonnes reçoivent des mots α(u), β(v) de [q]^ℓ, Q = q^ℓ, avec (i) chaque mot porte au plus ⌈2n/Q⌉ lignes et autant de colonnes, (ii) deux coefficients non nuls ont des paires d’étiquettes distinctes, (iii) les deux étiquettes d’un coefficient non nul diffèrent en chaque position. Lemme 4.1 : un étiquetage glouton déterministe existe en temps polynomial si 4Δ√n ≤ Q = q^ℓ ≤ n et q ≥ 4Δℓ. Les classes par symbole en une position ont au plus 3n/q éléments (formule 4.5). Les coordonnées intermédiaires, paires de mots en désaccord partout, sont au nombre de M = (q(q − 1))^ℓ et se rangent en copies du cube {0, 1}^ℓ (formule 4.6) ; on obtient A = L𝒥R′ avec 𝒥 = I_C ⊗ X^{⊗ℓ} (formule 4.7).
7. **Une coordonnée laissée seule** (section 4.4, p. 9–10). K, indexée par {0, 1}^ℓ, est i-sympathique (« i-nice ») si elle s’écrit I₂ ⊗ B une fois le facteur i placé en tête (définition 4.2, formule 4.8). Lemme 4.3 : alors L(I_C ⊗ K)R′ a des blocs diagonaux indexés par le i-ème symbole, chacun d’au plus 3n/q lignes et colonnes. Si K = K_i + E avec rang(E) ≤ ε2^ℓ, la correction en sortie a un rang au plus εM (formule 4.9).
8. **Le polynôme matriciel** (section 5, p. 10–12). Théorème 5.1 : pour ℓ assez grand, il existe J(t) de degré d = O(√(ℓ log ℓ)), constructible en temps polynomial en 2^ℓ, avec J(0) = X^{⊗ℓ} et J(i) = K_i + E pour i = 1, …, ℓ, chaque K_i i-sympathique et la même E, de rang au plus 2^ℓ/ℓ^{100} ; l’exposant 100 peut être remplacé par toute constante, au prix de la constante du degré. Construction : avec la transformée de Hadamard, conjuguer une fonction diagonale g en H_ℓ D_g H_ℓ = g(X₁, …, X_ℓ), et rang(H_ℓ(D_g − D_h)H_ℓ) = nombre de motifs x de {−1, 1}^ℓ où g(x) ≠ h(x) (formule 5.4). On interpole p(ℓ − 2k) = (−1)^k sur d + 1 entiers consécutifs centrés en ℓ/2, avec d = ⌈100√(ℓ log ℓ)⌉ ; p coïncide avec la parité x₁⋯x_ℓ hors d’une fraction au plus 2exp(−d²/(8ℓ)) ≤ ℓ^{−100} (formules 5.5 et 5.6). Puis J(t) = X^{⊗ℓ} + p(Σ(1 − t/j)X_j) − p(ΣX_j) (formules 1.3 et 5.7) : en t = i le coefficient de X_i s’annule, d’où K_i = p(Σ_{j≠i}(1 − i/j)X_j) i-sympathique, et H_ℓ E H_ℓ est diagonale, d’entrées x₁⋯x_ℓ − p(x₁ + ⋯ + x_ℓ) (formule 5.8).
9. **Paramètres** (section 6, p. 12–13). Avec q = ⌈(log n)^{10}⌉, ℓ = ⌈log_q(16Δ√n)⌉, d = ⌈100√(ℓ log ℓ)⌉ (formule 6.1) et A(t) = L(I_C ⊗ J(t))R′ (formule 6.2) : A(0) = A, deg A(t) ≤ d, et A(i) = B_i + E_out. Aux ℓ points spéciaux, chaque matrice de la famille est une somme de blocs diagonaux de taille au plus 3n/q et d’une même correction de rang au plus M/ℓ^100. La proposition 3.2 donne le théorème 6.1. L’arithmétique exacte reste de taille polynomiale.
10. **De la 3-CNF au permanent** (section 6, p. 13). Les réductions pondérées de Valiant 1979 et de Ben-Dor et Halevi 1993 envoient une 3-CNF à n variables et O(n) clauses sur une matrice de dimension O(n), à O(n) coefficients entiers bornés, dont le permanent est un multiple connu non nul du nombre de solutions. Un sommet de degré k devient un chemin de 2k − 1 sommets, ce qui ramène le degré maximal à trois sans changer la somme.

### Les paramètres, relus sur l’image

| Quantité | Valeur (cas creux, section 6) |
|---|---|
| alphabet q | ⌈(log n)^{10}⌉ |
| nombre de points ℓ | ⌈log_q(16Δ√n)⌉ = Θ(log n/log log n) |
| nombre de mots Q = q^ℓ | 16Δ√n ≤ Q < 16Δq√n |
| degré d de A(t) | ⌈100√(ℓ log ℓ)⌉ = Θ(√log n) |
| dimension intermédiaire M | ≤ Q² = O(n log^{20} n) |
| taille des blocs s | ≤ 3n/q = O(n/log^{10} n) |
| rang de la correction r | ≤ M/ℓ^{100}, et r log n = O(n(log log n)^{100}/(log n)^{79}) = o(n/log^{10} n) |
| coût d’un permanent de sous-matrice en un point | 2^{O(n/log^{10} n)} |
| ordre des dérivées h | ⌊nd/ℓ⌋ + 1 = Θ(n log log n/√log n) |
| terme dominant h log(n/h) | O(n(log log n)²/√log n) |
| temps total (1.1) | 2^{O(n(log log n)²/√log n)} |

Les conventions (section 2, p. 3) disent que, dans les descriptions informelles, l’exposant s’écrit n/√log n en omettant les puissances de log log n ; les bornes affichées les gardent.

### Annexes

- **Annexe A, espace polynomial** (p. 14–15). Les tables de comptage du lemme 2.1 peuvent demander un espace superpolynomial. On écrit per(B + UVᵀ) = 𝓛_r(F), où F est un produit sur les blocs de polynômes F_b(z, w) et 𝓛_r la forme linéaire qui envoie z^ν w^ξ sur ν! si ν = ξ et sur 0 sinon (formules A.1 à A.3). On applique 𝓛_r par interpolation de Lagrange coordonnée par coordonnée, sur (n + 1)^{2r} points de grille évalués un à un (formules A.4 et A.5) : temps 2^{O(s)}·n^{O(r)}·poly(n), espace polynomial. Le théorème 6.1 tient donc en espace polynomial.
- **Annexe B, toute 3-CNF** (p. 15–19). Théorème B.1 : un algorithme aléatoire rend toujours un majorant du nombre de solutions, exact avec probabilité au moins 3/4, en temps 2^{O(n(log log n)³/√log n)} et espace polynomial. Étapes : la sparsification de comptage sous forme disjointe (Dell, Husfeldt, Marx, Taslaman et Wahlén 2014, annexe A, avec les bornes de Calabro, Impagliazzo et Paturi 2006, section 6) donne 2^{O(n/√log n)} feuilles à n polylog(n) clauses ; dans chaque feuille, des ensembles T_j de clauses tirés à O(log log n) échelles, d’après le polynôme probabiliste du OU (Beigel, Reingold et Spielman 1991 ; Tarui 1993 ; Bhandari, Harsha, Molli et Srinivasan 2018, section 2), isolent une violation de chaque affectation fausse ; Z = Σ_x Π g_{T_j}(x)² vaut le compte en cas de succès et le majore toujours, avec R = O(n log log n) facteurs cubiques (formules B.2 et B.3). Ce produit court est codé comme un permanent par une construction à la Valiant : per A(V, W) = 2^a·Z (formules B.6 à B.9) ; des niveaux 0 → 1 → 2 → 3 → 0 bornent le degré par deg_t per A(V, W(t)) ≤ 4Rd (formule B.11), bien en dessous de la dimension. Le lemme B.2 refait la construction en gardant ensemble des groupes de taille polylogarithmique : d = O(√log b), ℓ = Θ(log b/log log b), s + r log N = O(b/log² b). Avec h = ⌊4Rd/ℓ⌋ + 1 = O(R log log n/√log n), on obtient la borne annoncée. Les trois facteurs log log n viennent de trois sources : les échelles d’échantillonnage, le rapport d/ℓ, et log(N/h). L’exposé dit qu’une extension déterministe est possible avec des arguments supplémentaires de comptage et de codage du manuscrit, qu’il ne développe pas.

### Une conséquence sur le temps non déterministe

L’exposé (p. 13) applique l’algorithme aux formules d’un codage « conditionné par l’horaire » attribué à Subercaseaux 2026b, un message sur un réseau social, et en tire NTIME(T) ⊆ DTIME(2^{O(T(log log T)³/√log T)}) pour les bornes constructibles usuelles. Il précise que l’ingrédient non trivial est ce codage, distinct de l’algorithme du permanent. Non vérifié ici.

## Ce qui distingue l’exposé du manuscrit

D’après cet exposé et la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|fiche du manuscrit]].

- **L’objet.** Le manuscrit déforme les occurrences de variables d’une formule en formes linéaires et sépare la somme par des mesures entières partagées entre groupes. L’exposé travaille sur le permanent d’une matrice creuse et ne revient à la formule que par une réduction classique.
- **La structure aux points faciles.** Chez le manuscrit : des groupes de variables qui ne se parlent que par au plus 2τn mesures. Chez l’exposé : « petits blocs plus petit rang », B_i + E_out, et un algorithme du permanent à petit rang qui compte des couleurs au lieu de sous-ensembles.
- **Les dérivées.** Chez le manuscrit : coefficients de Taylor locaux par inclusion-exclusion. Chez l’exposé : par les permanents de sous-matrices de A(t₀), grâce à la formule d’addition ; d’où l’exigence du lemme 2.1 pour toute sous-matrice carrée.
- **Les étiquettes.** Mots de [q]^ℓ en désaccord partout, et coordonnées intermédiaires rangées en copies du cube {0, 1}^ℓ ; la matrice d’échange X^{⊗ℓ} porte toute la difficulté.
- **Le polynôme.** Un polynôme p d’une variable qui coïncide exactement avec la parité hors d’une fraction ℓ^{−100} des motifs de signes, et non une approximation uniforme ; la transformée de Hadamard fait du nombre de motifs en désaccord le rang de la correction (formule 5.4).
- **La nécessité de la correction.** Sans correction, chaque coefficient d’indice (x, x̄) vaut 1 en zéro et 0 aux ℓ points, donc le degré est au moins ℓ, ce qui demanderait environ n dérivées par point (section 5.1). La correction de petit rang est ce qui abaisse le degré.
- **Les exposants.** Manuscrit : O_k(n log log n/√log n) en général, déterministe, et O(n/√log n) à densité bornée par la contraction de son annexe. Exposé : n(log log n)²/√log n pour une 3-CNF creuse, déterministe ; n(log log n)³/√log n pour une 3-CNF quelconque, aléatoire. L’exposé ne traite que k = 3, ni les corollaires sur les circuits, ni la formalisation.

`[Inférence]` La correspondance entre les deux textes semble être : ℓ points ↔ Q points du manuscrit, degré d ↔ R, rang de la correction ↔ nombre de mesures, taille de bloc 3n/q ↔ 2n/r. La queue binomiale a la même forme dans les deux, exp(−d²/(8ℓ)) ici contre exp(−R²/(8Q)) dans le [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|cadrage de la route]]. Le plancher du [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|cycle 89]] porte sur le modèle des mesures du manuscrit ; qu’il s’applique tel quel à la correction de rang de l’exposé n’est ni dit par l’exposé ni vérifié ici.

## Ce que l’exposé dit, ou ne dit pas, des limites

- Il dit : la déformation exacte est de degré au moins ℓ (section 5.1) ; le gain vient seulement de d/ℓ ≪ 1, qui garde l’ordre des dérivées loin de n (section 1, étape 4) ; dans l’annexe B, augmenter le nombre R de facteurs augmente directement l’exposant, alors que les puissances polylogarithmiques des tailles sont sans effet (p. 19).
- Il ne dit pas : de minoration du rang de la correction pour un degré donné ; pourquoi d doit valoir √(ℓ log ℓ) plutôt que moins, au-delà de la queue binomiale employée ; si l’exposant √log n est optimal pour la méthode ; rien sur le minrang ou le codage d’index.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de l’exposé (p. 20), exhaustive : onze entrées.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *The Exponential Time Hypothesis Is False* | 2026 | Le manuscrit exposé ; renvoi pour l’extension déterministe de l’annexe B. | [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation\|résolution ETH]] |
| Herbert John Ryser, *Combinatorial Mathematics* | 1963 | Formule d’inclusion-exclusion du permanent, O(n2ⁿ), pour les blocs et les petits permanents. | non versé : outil classique |
| Alexander I. Barvinok, *Two Algorithmic Results for the Traveling Salesman Problem* | 1996 | Algorithme du permanent de petit rang (section 3, algorithme 3.2, théorème 3.3), sous forme de programmation dynamique. | à verser |
| Leslie G. Valiant, *The Complexity of Computing the Permanent* | 1979 | Réduction pondérée d’une 3-CNF au permanent ; construction de l’annexe B. | à verser |
| Amir Ben-Dor et Shai Halevi, *Zero-One Permanent Is #P-Complete, A Simpler Proof* | 1993 | Construction signée de taille linéaire (section 4) pour la même réduction. | à verser |
| Holger Dell, Thore Husfeldt, Dániel Marx, Nina Taslaman et Martin Wahlén, *Exponential Time Complexity of the Permanent and the Tutte Polynomial* | 2014 | Sparsification de comptage sous forme disjointe (annexe A) et réductions au permanent pondéré. | à verser |
| Chris Calabro, Russell Impagliazzo et Ramamohan Paturi, *A Duality between Clause Width and Clause Density for SAT* | 2006 | Bornes quantitatives de la sparsification (section 6). | à verser |
| Richard Beigel, Nick Reingold et Daniel A. Spielman, *The Perceptron Strikes Back* | 1991 | Polynôme probabiliste du OU, dont l’annexe B prend une spécialisation creuse. | à verser ; parent du tirage de sous-sommes de la [[2 - Constatations du laboratoire/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes\|fiche parité]] |
| Jun Tarui, *Probabilistic Polynomials, AC⁰ Functions, and the Polynomial-Time Hierarchy* | 1993 | Même rôle. | à verser |
| Siddharth Bhandari, Prahladh Harsha, Tulasimohan Molli et Srikanth Srinivasan, *On the Probabilistic Degree of OR over the Reals* | 2018 | Référence complémentaire pour le même polynôme (section 2). | à verser |
| Bernardo Subercaseaux, message sur un réseau social | 2026 | Codage conditionné par l’horaire, pour la conséquence sur NTIME(T). | non versé : source non lue, hors de la preuve principale |

## Ce qui avait échoué avant

- Le permanent général : Ryser et la programmation dynamique sur les sous-ensembles coûtent 2^{O(n)} ; le permanent de rang r coûte n^{O(r)}. Chacun seul ne suffit pas pour une matrice creuse, et leur somme n’est pas facile d’elle-même (section 2.3). Limites d’outils, pas impossibilités.
- Une seule matrice facile : remplacer 𝒥 par I donne une matrice diagonale par blocs, mais l’interpolation linéaire vers A est de degré n (section 4.1, « One easy matrix is not enough »).
- La déformation exacte de degré ℓ, ⊗((1 − t/j)X + (t/j)I₂) : correcte, mais sans gain, et tout J(t) exactement sympathique aux ℓ points est de degré au moins ℓ (section 5.1). C’est une impossibilité démontrée, pour cette variante sans correction.
- Les algorithmes exponentiels antérieurs pour #3SAT sont rappelés par la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|fiche du manuscrit]] ; l’exposé ne les discute pas.

## Ce que le carnet savait déjà

Recherche par les mots (`memoire.py mots`) :

- « permanent matrice creuse » : aucune fiche avec tous les mots ; les plus proches sont les familles 178 et 108, la glace pondérée, la méthode de magnification, la fiche 12 (VP contre VNP). Rien sur le calcul du permanent creux.
- « parité polynôme degré rang correction » : la [[2 - Constatations du laboratoire/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes|fiche parité]], la méthode polynomiale, le *cap set*, les deux preuves de VP ≠ VNP.
- « Ryser Barvinok petit rang permanent » : le [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|cadrage de la route 3-SAT]] (où Barvinok désigne l’interpolation par zéros, pas l’algorithme de petit rang), la résolution VP ≠ VNP, la famille 379.
- `rg "permanent" fiches/` : vingt-sept fichiers, dont la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|résolution ETH]] (seulement le titre de Dell et coauteurs 2014) ; aucun ne décrit l’approche par le permanent creux. `rg "O.Donnell"` ne rend que les deux fiches du 7 décembre et le dossier P, plus le livre d’analyse booléenne, sans rapport.

Recherche par le sens (`mots_sens.py`, -k 10) :

- « Comment calculer le permanent d’une matrice creuse en temps sous-exponentiel ? » : famille 108, résolution ETH, fiches 16 et 11, glace pondérée, concept « Borner les ressources », « prouver une absence », résolution VP ≠ VNP.
- « Quel polynôme de bas degré coïncide avec la parité sur presque tous les points du cube, et quel rang a la différence ? » : fiche parité en tête, puis familles 252, 127, 274, 192, 086, 159, *cap set*.
- « Comment récupérer la valeur d’un polynôme en zéro à partir de dérivées en quelques points faciles ? » : famille 003, méthode polynomiale, familles 020 et 049, résolution ETH, Deligne, fiche 69.

Lues en entier : la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|résolution ETH]], la [[1 - Fiches de fond/11-sat-sous-exponentiel|fiche 11]], le [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|cadrage de la route]], la [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|fiche du cycle 89]], la [[2 - Constatations du laboratoire/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes|fiche parité]] jusqu’à « Ce qui se transporte », le [dossier P](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md).

Bilan. Le carnet connaissait le manuscrit par sa voie des mesures et savait, par le dossier P, que l’exposé passe par le permanent, avec la formule 5.4 et la remarque du degré au moins ℓ. Il ne connaissait ni l’algorithme du permanent « petits blocs plus petit rang », ni le calcul des dérivées par sous-matrices, ni les étiquettes par mots, ni les paramètres, ni les annexes A et B, ni la conséquence sur NTIME.

## Sources

- O’Donnell 2026, « Some exposition of “The Exponential Time Hypothesis Is False” », 30 octobre 2026, 20 pages ; PDF local `bibliotheque/12-comptage-sat-et-codage-d-index/odonnell-2026/`, pages en images `bibliotheque/.extraits/route-3sat/odonnell-2026-pages/` `[lu : pages 1 à 20 sur l’image, le 7 décembre 2026]`. La note de titre remercie, pour l’idée de centrer l’exposé sur le permanent, un message de Nutan Limaye sur un réseau social.
- OpenAI 2026, *The Exponential Time Hypothesis Is False*, 17 octobre 2026, révisé le 25 octobre `[non relu pour cette fiche ; d’après la fiche de résolution ETH]`.
- Ryser 1963, Barvinok 1996, Valiant 1979, Ben-Dor et Halevi 1993, Dell, Husfeldt, Marx, Taslaman et Wahlén 2014, Calabro, Impagliazzo et Paturi 2006, Beigel, Reingold et Spielman 1991, Tarui 1993, Bhandari, Harsha, Molli et Srinivasan 2018, Subercaseaux 2026b `[cités par O’Donnell 2026, non lus]`.
- [Dossier P de la route 3-SAT](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md) `[lu]`.

## Non vérifié

- Aucune preuve de l’exposé n’a été refaite : ni l’étiquetage glouton (lemme 4.1), ni les constantes de la section 6, ni le lemme B.2, ni l’argument d’échantillonnage de l’annexe B.
- La correspondance entre paramètres de l’exposé et du manuscrit, et la portée du plancher du cycle 89 pour la correction de rang, sont des inférences de cette fiche.
- La conséquence NTIME(T) ⊆ DTIME(…) repose sur un codage connu seulement par un message en ligne, non lu.
- L’attribution de l’exposé à Ryan O’Donnell vient de sa note de titre et de l’adresse de son site, pas d’une signature en tête.

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|Résolution · Peut-on compter les solutions d’une formule à clauses courtes en temps sous-exponentiel ?]] (reprend le schéma déformation puis interpolation du manuscrit en le portant sur le permanent d'une matrice creuse, avec une correction de petit rang à la place des mesures entières de)
- compare : [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|Aucune matrice ne fait mieux : le plancher du comptage par interpolation (cycle 89)]] (rapproche la correction X^{⊗ℓ} − p(X₁ + ⋯ + X_ℓ), de degré d en ℓ points, de la correction I − V f(W) des mesures partagées, de degré R − 1 en Q points : deux polynômes en involutions qui commutent, dont le rang compte les vecteurs propres hors de la fenêtre d'interpolation, d'où la même queue binomiale, sans que le plancher à support admissible se transporte, dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-resolution-eth-vue-comme-un-permanent-creux.md`](../../../fiches/2026-12-07-resolution-eth-vue-comme-un-permanent-creux.md)
