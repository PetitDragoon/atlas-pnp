# Passe « objet manquant » : rapport de G-C, écrit sans carnet

*11 décembre 2026. Contexte neuf, intervenant seul, sans carnet, sans littérature ni recherche web. Travail purement mathématique. Toute référence est citée de mémoire et porte la mention « de mémoire, non vérifiée ».*

## Questions et réponses

**Une lecture de la structure locale d'un calcul peut-elle garder ∃ sans faire reparaître une somme ?**
Pas dans le cadre le plus naturel, celui des lectures homomorphes à valeurs dans un semi-anneau commutatif. Une telle lecture prend l'une de trois formes. Elle compte (troisième écueil). Elle est booléenne en coulisse et ne voit plus que la fonction calculée, pas le calcul. Ou elle est monotone (proposition 1). Pour s'en sortir, il faut quitter ce cadre : passer au non commutatif (proposition 6) ou à une multiplicité tronquée (proposition 5).

**Pourquoi l'arithmétisation dispose-t-elle d'outils, et pas sa version idempotente ?**
L'outil fort de l'arithmétisation, Schwartz–Zippel, transforme un désaccord en un seul point en un désaccord presque partout. Dans un treillis distributif dont les éléments s'écrivent en poly(n) bits, le désaccord de deux extensions reste au plus poly(n) fois le désaccord booléen. Pour un seul point du milieu du cube, il vaut 1/C(n, n/2) (proposition 2). Garder ∃ fait perdre la distance. C'est démontré pour les treillis distributifs ; pour les autres semi-anneaux idempotents, cela reste une conjecture (conjecture 2.4).

**Où un théorème fort peut-il servir ?**
Pas comme théorème d'existence appliqué à l'image des instances de SAT : on retombe alors dans TFNP ou dans NP ∩ coNP (proposition 4). Il doit porter sur l'image des calculs polynomiaux, comme théorème de structure, c'est-à-dire comme borne inférieure. Cette borne doit être locale, intensionnelle, et d'une intensionnalité qu'une boîte noire ne peut pas imiter (proposition 3).

---

## 0. Cadre et conventions

**0.1 Circuits.** Un circuit est en *forme normale de négation* (NNF) s'il n'a que des portes ∧ et ∨, des constantes 0 et 1, et des littéraux x_i, x̄_i en entrée. Tout circuit de taille s se met en NNF avec une taille au plus 2s, par De Morgan et en dédoublant les fils. Un *vérificateur* est un circuit C(x, y), avec x ∈ {0,1}^n l'entrée et y ∈ {0,1}^m le témoin, et L_C = {x : ∃y C(x,y) = 1}. Le tableau de Cook–Levin est un circuit de ce type, à portes de fan-in borné disposées en grille.

**0.2 Lectures homomorphes.** Soit (S, ⊕, ⊗, 0, 1) un semi-anneau commutatif. On choisit une valeur v(ℓ) ∈ S pour chaque littéral. La lecture C^S ∈ S remplace ∧ par ⊗, ∨ par ⊕ et chaque littéral par sa valeur. Le quantificateur se lit (∃y C)^S = ⊕_{w ∈ {0,1}^m} C^S[y ← w], où « y_j ← w_j » donne au littéral y_j la valeur 1 ou 0, et à ȳ_j la valeur complémentaire. C'est le format de toutes les arithmétisations : IP = PSPACE, le comptage, la parité, et le cas booléen lui-même.

**0.3 Garder ∃.** Une lecture *garde ∃* si elle est invariante par *rembourrage existentiel* : (∃z C)^S = C^S dès que z n'apparaît pas dans C. Ajouter une variable de témoin inutile ne change pas l'existence d'un témoin ; cela double leur nombre. Cette définition sépare donc exactement « il existe » de « combien ».

**0.4 Les trois barrières, telles que je les emploie.** *Relativiser* : l'argument reste valable si l'on ajoute à la base des portes-oracle A_k d'arité non bornée, pour tout oracle A (proposition 3). *Algébriser* : il reste valable quand l'oracle est donné avec une extension de bas degré (de mémoire, non vérifiée : Aaronson et Wigderson, 2008, « Algebrization: a new barrier in complexity theory »). *Naturaliser* : la propriété des tables de vérité qui sépare est large et constructive (de mémoire, non vérifiée : Razborov et Rudich, 1994/1997, « Natural proofs »).

**0.5 Plan.** Les propositions 1, 2 et 4 sont des impossibilités démontrées dans des cadres définis. La proposition 3 est un critère pour juger si une lecture relativise : trois lemmes démontrés, puis une carte heuristique. Les propositions 5 et 6 sont des constructions placées hors des cadres où les impossibilités valent. Pour chacune, on donne le dictionnaire, le théorème visé, le statut vis-à-vis de ∃ et des barrières, et le trou qui reste.

---

## Proposition 1 (impossibilité). Une lecture homomorphe compte, ou bien ne voit plus le calcul

**Énoncé.** Soit S un semi-anneau commutatif et C ↦ C^S une lecture homomorphe (§ 0.2).

**(a) Factorisation universelle.** Soit X l'ensemble des symboles de littéraux et ℕ[X] le semi-anneau commutatif libre sur X. Toute lecture se factorise de façon unique sous la forme C^S = ev_v(C^{ℕ[X]}), où C^{ℕ[X]} est le « polynôme de provenance » du circuit. Aux valeurs booléennes, C^ℕ compte les arbres d'acceptation du circuit déplié, et (∃y C)^ℕ en fait la somme sur les témoins. La somme est donc toujours en amont : la question n'est pas d'éviter la somme, mais de savoir par quel quotient on la regarde.

**(b) Garder ∃ revient à l'idempotence.** La lecture garde ∃ si et seulement si 1 ⊕ 1 = 1 dans S, c'est-à-dire si le sous-semi-anneau engendré par les valeurs est idempotent (a ⊕ a = a). Aucun anneau non nul n'est idempotent, et il n'existe aucun homomorphisme non nul d'un semi-anneau idempotent vers un anneau. Toute lecture à valeurs dans un anneau compte donc ; c'est le troisième écueil, et il est forcé.

**(c) Booléen en coulisse.** Supposons S idempotent et la lecture fidèle aux deux identités x ∨ ¬x ≡ 1 et x ∧ ¬x ≡ 0, c'est-à-dire v(x_i) ⊕ v(x̄_i) = 1 et v(x_i) ⊗ v(x̄_i) = 0. Alors :
1. les éléments complémentés de S forment une algèbre de Boole B(S), dans laquelle ⊕ est le sup et ⊗ l'inf ;
2. toutes les lectures C^S et (∃y C)^S tombent dans B(S) ;
3. pour tout homomorphisme χ : B(S) → 𝔹, on a χ(C^S) = f_C(χ∘v(x)) et χ((∃y C)^S) = [∃w f_C(χ∘v(x), w)] ;
4. par conséquent, C^S ne dépend que de la fonction f_C, pas du circuit.

La lecture évalue la table de vérité en parallèle aux points de l'espace de Stone. Elle a perdu toute la structure locale du calcul.

**(d) La branche monotone.** Si S est idempotent sans relations de complément, alors C^S = ev_v(Mon(C)), où Mon(C) est l'ensemble des monômes de C^{ℕ[X]}, élément du semi-anneau 𝔹[X] des ensembles finis de monômes, avec la réunion comme somme et la somme de Minkowski comme produit. Mon(C) dépend du circuit : x ∧ x donne {x²}, et x ∧ x̄ donne le *monôme fantôme* {x x̄}.

**(e) La relation manquante est la résolution.** Dans 𝔹[X], imposer x ⊕ x̄ = 1 entraîne, pour tout monôme A, que xA ⊕ x̄A = A : c'est exactement la règle de résolution (fusion). Entre 𝔹[X], lecture intensionnelle et monotone, et l'algèbre de Boole, lecture extensionnelle, les quotients intermédiaires sont donc engendrés par des fragments de la règle de résolution.

**Preuve.**
(a) ev_v : ℕ[X] → S est l'unique homomorphisme de semi-anneaux qui prolonge v, et une lecture est une expression polynomiale ; on conclut par récurrence sur le circuit.

(b) Prenons pour C la constante 1 : on a (∃z 1)^S = 1 ⊕ 1, qui doit valoir 1. Réciproquement, a ⊕ a = a ⊗ (1 ⊕ 1) = a. Dans un anneau, 1 + 1 = 1 entraîne 1 = 0. Si h : S → R est un homomorphisme et S est idempotent, alors h(1) = h(1 ⊕ 1) = 2h(1), donc h(1) = 0 et R = 0.

(c) Notons ab pour a ⊗ b et ≤ l'ordre naturel (a ≤ b si et seulement si a ⊕ b = b). C'est un ordre, et ⊕ en est le sup. B(S) est l'ensemble des a pour lesquels il existe ā avec a ⊕ ā = 1 et aā = 0.
- *Idempotence multiplicative.* a = a(a ⊕ ā) = a² ⊕ aā = a².
- *Stabilité par produit.* Le produit ab a pour complément ā ⊕ ab̄. En effet, ab ⊕ ā ⊕ ab̄ = a(b ⊕ b̄) ⊕ ā = 1, et ab(ā ⊕ ab̄) = 0.
- *Stabilité par somme.* D'abord, a = ab ⊕ ab̄, d'où a ⊕ ab = a, c'est-à-dire ab ≤ a. Ensuite b = ab ⊕ āb, d'où a ⊕ b = a ⊕ y avec y = āb ∈ B(S) et ay = 0. Comme y = (a ⊕ ā)y = āy, on obtient (a ⊕ y) ⊕ āȳ = a ⊕ ā(y ⊕ ȳ) = a ⊕ ā = 1 et (a ⊕ y)āȳ = 0.
- *⊗ est l'inf.* On a vu ab ≤ a et ab ≤ b. Si z ≤ a, c'est-à-dire z ⊕ a = a, alors d'une part (z ⊕ a)ā = aā = 0, d'autre part (z ⊕ a)ā = zā ⊕ aā = zā ; donc zā = 0 et z = z(a ⊕ ā) = za. De même z = zb, donc z = zab. Enfin z ⊕ 1 = z ⊕ z ⊕ z̄ = 1, d'où z ⊕ ab = ab(z ⊕ 1) = ab, c'est-à-dire z ≤ ab.

B(S) est donc un treillis borné (0 en bas, 1 en haut puisque z ⊕ 1 = 1), distributif (⊗ distribue sur ⊕) et complémenté : c'est une algèbre de Boole. Par hypothèse, les valeurs des littéraux sont dans B(S), et les constantes aussi. Par stabilité et récurrence, toutes les lectures y sont, y compris la somme sur les témoins.

Un homomorphisme χ : B(S) → 𝔹 respecte ⊕, ⊗ et les compléments, qui sont uniques dans un treillis distributif ; en particulier χ(v(x̄_i)) = ¬χ(v(x_i)). Un circuit en NNF évalué dans 𝔹 calcule f_C, d'où le point 3. Par le théorème de représentation de Stone (lemme de l'ultrafiltre dans le cas infini), les χ séparent les points, d'où le point 4.

(d) Le semi-anneau commutatif idempotent libre sur X est ℕ[X]/(1 + 1 = 1), c'est-à-dire 𝔹[X].

(e) (x ⊕ x̄)A = A. ∎

**Ce que cela dit de la question posée.** Dans ce cadre, les trois écueils sont forcés, et un quatrième apparaît.
- Un ⊕ non idempotent compte : c'est l'écueil 3.
- Un ⊕ idempotent avec négation fidèle donne un invariant de la fonction, qui ne lit plus le calcul. Toute séparation obtenue ainsi est une propriété des tables de vérité, donc exposée à la barrière des preuves naturelles si cette propriété est large et constructive.
- Un ⊕ idempotent sans négation donne une lecture monotone, intensionnelle à travers Mon(C).

Dans le dernier cas, toute mesure de Mon(C) qui ignore les monômes fantômes est une mesure monotone. Or l'écart entre complexités monotone et générale est exponentiel pour une fonction de P (de mémoire, non vérifiée : Tardos, 1988, « The gap between monotone and non-monotone circuit complexity is exponential »). De même, les circuits tropicaux pour le problème d'affectation sont de taille exponentielle, alors que ce problème est polynomial (de mémoire, non vérifiée : Jerrum et Snir, 1982, « Some exact complexity results for straight-line computations over semirings »). Les monômes fantômes x x̄ sont l'ombre idempotente de la soustraction : ils s'annulent sur la diagonale exactement comme x − x.

On obtient la tour ℕ[X] → 𝔹[X] → 𝔹^{Stone}. La première flèche oublie les multiplicités, c'est-à-dire le comptage ; la seconde oublie le calcul. Dans le monde commutatif, l'objet manquant ne peut vivre que strictement entre les deux, dans un quotient de 𝔹[X] par un fragment de la résolution (point e).

**Relativisation.** C'est un énoncé sur une classe de lectures, pas une technique : la question ne se pose pas. **∃.** C'est précisément l'objet de l'énoncé. **Parenté (de mémoire, non vérifiée).** Green, Karvounarakis et Tannen, 2007, « Provenance semirings », pour la factorisation par ℕ[X] ; l'analyse idempotente de Maslov et Litvinov (années 1990), où max apparaît comme limite de log Σ exp ; Stone, 1936, pour la représentation. Les points (c) et (e), sous cette forme, ne me sont pas connus. Ils sont élémentaires et ont pu être écrits ailleurs.

---

## Proposition 2 (impossibilité quantitative). Pas de Reed–Muller idempotent dans les treillis distributifs

Ce qui rend l'arithmétisation non relativisante dans IP = PSPACE, c'est la *distance* de l'extension de bas degré. Deux polynômes distincts de degré ≤ d sur 𝔽_q diffèrent sur une fraction au moins 1 − d/q des points (Schwartz–Zippel). On se demande si une extension idempotente, qui garde donc ∃, peut avoir une telle distance.

**Définitions.** f : {0,1}^n → {0,1} est monotone, Min f est l'ensemble de ses ensembles vrais minimaux, et f^♯(x) = ⋁_{S ∈ Min f} ⋀_{i ∈ S} x_i est son extension en polynôme de treillis, avec ⋀∅ = 1 et ⋁∅ = 0. Pour deux fonctions f et g, D = {a : f(a) ≠ g(a)} est l'ensemble de désaccord. On note μ_k(D) la densité de D dans la couche k (la proportion des a ∈ D avec |a| = k), μ_p la mesure produit de biais p, et Δ(D) = max_p μ_p(D).

**Théorème 2.1 (chaîne continue, formule exacte).** Prenons x uniforme dans [0,1]^n, avec max et min comme opérations. Alors
Pr[f^♯(x) ≠ g^♯(x)] = λ(D) := Pr_σ[la chaîne maximale C_σ = {∅, {σ1}, {σ1,σ2}, …, [n]} rencontre D],
où σ est une permutation uniforme. Ainsi max_k μ_k(D) ≤ λ(D) ≤ Σ_k μ_k(D) ≤ (n+1)² Δ(D). En particulier, si D = {a}, on a exactement λ = 1/C(n, |a|), soit environ √(πn/2) · 2^{−n} pour |a| = n/2.

**Théorème 2.2 (tout treillis distributif fini).** Soit L un treillis distributif fini, et x uniforme dans L^n. Alors
Pr[f^♯(x) ≠ g^♯(x)] ≤ log₂|L| · Σ_k μ_k(D) ≤ log₂|L| · (n+1)² · Δ(D).
Si les éléments de L s'écrivent en poly(n) bits, la distance des extensions vaut donc au plus poly(n) fois la distance booléenne biaisée. Il n'y a aucune amplification.

**Contraste 2.3.** Pour les extensions multilinéaires sur 𝔽_q, Pr[f̃(x) ≠ g̃(x)] ≥ 1 − n/q pour toutes f ≠ g. Un désaccord en un seul point du milieu du cube devient donc, côté corps, un désaccord presque partout ; côté treillis, il reste de l'ordre de 2^{−n}.

**Preuve de 2.1.** Pour t ∈ (0,1], f^♯(x) ≥ t si et seulement s'il existe S ∈ Min f avec min_{i∈S} x_i ≥ t, si et seulement si f(𝟙[x ≥ t]) = 1, par monotonie. Les seuils commutent donc avec f. Presque sûrement, les coordonnées de x sont distinctes ; soit σ l'ordre décroissant. Quand t descend, l'ensemble 𝟙[x ≥ t] parcourt la chaîne S_k = {σ1, …, σk}. Par suite, f^♯(x) = x_{σ(k_f)} avec k_f = min{k : f(S_k) = 1}, en posant f^♯ = 1 si k_f = 0 et f^♯ = 0 si k_f n'existe pas. Comme k ↦ f(S_k) est une marche 0…01…1, on a f^♯(x) = g^♯(x) si et seulement si f et g coïncident sur la chaîne, c'est-à-dire si la chaîne évite D. Sous la mesure de Lebesgue, σ est uniforme. On a Pr[S_k ∈ D] = μ_k(D), puisque S_k est uniforme dans la couche k, d'où l'encadrement par une borne d'union. Pour la dernière inégalité, μ_{k/n} charge la couche k avec une probabilité au moins 1/(n+1) (mode de la loi binomiale), donc μ_k(D) ≤ (n+1)Δ(D). Si D = {a}, la chaîne passe par a avec probabilité |a|!(n−|a|)!/n!. ∎

**Preuve de 2.2.** Soit J l'ensemble des éléments sup-irréductibles de L. Comme L est distributif, chaque h_j(u) = [j ≤ u] est un homomorphisme L → 𝔹, et ces homomorphismes séparent les points (Birkhoff). Puisque h_j(f^♯(x)) = f(h_j(x)), on a f^♯(x) ≠ g^♯(x) si et seulement s'il existe j ∈ J avec h_j(x) ∈ D.

Recouvrons J par w chaînes, w étant la largeur de J (Dilworth). Sur une chaîne j_1 < … < j_r, les ensembles A_t = {i : x_i ≥ j_t} sont emboîtés, donc prennent au plus n+1 valeurs distinctes, au plus une par taille. Comme les x_i sont indépendants et de même loi, la loi jointe des A_t est invariante par permutation des coordonnées. Sachant qu'il existe un A_t de taille k, cet ensemble est donc uniforme dans la couche k. La probabilité que la chaîne rencontre D est ainsi au plus Σ_k μ_k(D).

Enfin, une antichaîne de w sup-irréductibles engendre 2^w idéaux d'ordre distincts, d'où w ≤ log₂|L|. ∎

**Conjecture 2.4 (pas de Reed–Muller idempotent).** Soit (S_n) une famille de semi-anneaux commutatifs idempotents *absorbants* (1 ⊕ s = 1), avec log|S_n| ≤ poly(n), munis d'une loi ν_n. On conjecture que, pour toutes f ≠ g monotones, Pr_{x ∼ ν_n^{⊗n}}[f^♯(x) ≠ g^♯(x)] ≤ poly(n) · Δ(D).

Le théorème 2.2 la démontre lorsque ⊗ est l'inf, c'est-à-dire pour les treillis distributifs. Elle reste ouverte quand ⊗ n'est pas idempotent :
- le semi-anneau de Viterbi ([0,1], max, ×) ;
- le semi-anneau tropical ;
- les semi-anneaux d'idéaux (Id(R), +, ·), qui sont idempotents et absorbants puisque I + R = R.

Heuristique en faveur de la conjecture : si ⊕ est sélectif (a ⊕ b ∈ {a, b}), la valeur est celle d'un « gagnant », et un désaccord en un point n'est visible que si ce point gagne, ce qui arrive avec une probabilité d'environ 1/(nombre de concurrents symétriques). Heuristique contre : dans Id(k[z_1..z_d]) avec d ≥ n et des ℓ_i génériques, une seule évaluation détermine Min f. La distance y est donc maximale, mais les éléments ont une description exponentielle. La conjecture affirme que distance et description courte sont incompatibles dès qu'on garde ∃.

**Ce que cela dit de la question posée.** Si la conjecture 2.4 est vraie, le troisième écueil n'est pas un accident de l'arithmétisation : il est le prix de la distance. Il n'y aurait pas de protocole à la sum-check avec ∃ à la place de Σ. Si elle est fausse, le contre-exemple serait exactement l'ingrédient fabriqué que la question appelle de ses vœux, au sens où la multiplicité l'a été dans le travail que cite l'énoncé : une extension idempotente, courte, à grande distance.

**Relativisation, ∃.** Comme pour la proposition 1 : énoncé sur une classe de lectures ; ∃ est gardé par hypothèse. **Parenté (de mémoire, non vérifiée).** La preuve de 2.1 est l'argument des chaînes aléatoires de Lubell (1966, « A short proof of Sperner's lemma ») : la distance idempotente est la mesure de Lubell de l'ensemble de désaccord. Il y a aussi l'extension de Lovász (1983) et les polynômes de treillis (travaux de Marichal sur les intégrales de Sugeno, vers 2009). Schwartz (1980) et Zippel (1979). Je ne connais pas les théorèmes 2.1 et 2.2 sous cette forme ; ils sont élémentaires.

---

## Proposition 3 (critère). Relativiser équivaut à être aveugle à l'arité ; carte des issues

**Cadre.** Une *base* est un ensemble de fonctions booléennes d'arités quelconques. Une *lecture de circuits* L associe à tout circuit C, sur une base quelconque, un objet L(C) ∈ Ω. Un *critère inductif de taille* est une famille croissante (Φ_s) de parties de Ω, relative à un ensemble 𝒢 de portes admissibles, qui vérifie deux conditions :
- (I1) L(g) ∈ Φ_1 pour tout circuit réduit à une porte g ∈ 𝒢 ;
- (I2) si C s'obtient en branchant C_1 dans C_2, avec L(C_1) ∈ Φ_s et L(C_2) ∈ Φ_t, alors L(C) ∈ Φ_{s+t}.

Une *borne inférieure par L* pour une famille (f_n) affirme que tout circuit C qui calcule f_n vérifie L(C) ∉ Φ_{s(n)}. Le critère est *aveugle à l'arité* si 𝒢 contient toutes les fonctions booléennes. Il *relativise* si (I1) et (I2) valent pour 𝒢_0 ∪ {A_k : k ≥ 1}, quel que soit l'oracle A. C'est la transposition aux circuits de la relativisation des machines : le tableau de Cook–Levin d'une machine à oracle contient des contraintes A_k d'arité polynomiale. La lecture est *extensionnelle* si L(C) = L(C') chaque fois que C' s'obtient de C en remplaçant un sous-circuit à une sortie par une porte unique de même fonction.

**Lemme 3.1 (boîte noire).** Un critère aveugle à l'arité ne donne aucune borne s(n) ≥ 1. *Preuve.* Le circuit réduit à une porte f_n vérifie L ∈ Φ_1. ∎

**Lemme 3.2.** Un critère qui relativise est aveugle à l'arité. *Preuve.* Toute fonction h d'arité k est égale à A_k pour un oracle A bien choisi, donc L(h) ∈ Φ_1. ∎

**Lemme 3.3.** Une lecture extensionnelle est un invariant de la fonction calculée : L(C) = L(f_C). *Preuve.* On substitue le circuit entier par une porte. ∎

**Carte des issues (heuristique, pas un théorème).** Par les lemmes 3.1 à 3.3, une lecture qui cherche à séparer doit être *locale* : elle pénalise l'arité. Selon qu'elle est aussi extensionnelle ou non, on obtient quatre cas.

| | aveugle à l'arité | locale |
|---|---|---|
| **extensionnelle** | relativise (lemmes 3.1 et 3.2) | invariant de table de vérité (3.3), exposé aux preuves naturelles si la propriété est large et constructive |
| **intensionnelle** | si les boîtes noires reçoivent une présentation canonique (extension de bas degré), on est dans le cadre de l'algébrisation | **la case cherchée**, à condition que la présentation exploitée ne puisse pas être imitée par une boîte noire |

La non-relativisation formelle est donc bon marché : toute lecture qui pénalise le fan-in l'a déjà, et c'est le point d'Arora, Impagliazzo et Vazirani sur la vérifiabilité locale (de mémoire, non vérifiée : 1992, « Relativizing versus nonrelativizing techniques: the role of local checkability »). Le vrai test d'une construction est de savoir si son intensionnalité survit au remplacement d'une sous-partie par une boîte noire munie d'une présentation canonique. Les propositions 5 et 6 sont jugées à cette aune.

---

## Proposition 4 (impossibilité). Le piège des théorèmes d'existence et des bonnes caractérisations

**Cadre.** Un *théorème d'existence* est un énoncé 𝒯 : ∀X ∈ 𝒦, ∃w R(X, w), avec 𝒦 décidable en temps polynomial et R une relation polynomiale équilibrée. Une *transformation fidèle* est une fonction τ calculable en temps polynomial telle que φ ∈ SAT si et seulement s'il existe w avec R(τ(φ), w). Elle garde ∃ exactement.

**Énoncé.**
(i) Si τ(φ) ∈ 𝒦 pour toute φ satisfiable (le théorème couvre l'image entière de SAT), alors SAT ∈ P.
(ii) Si le théorème ne sert que sur la partie de l'image qui tombe dans 𝒦, le problème de recherche associé est dans TFNP. De mémoire (non vérifiée : Megiddo et Papadimitriou, 1991, « On total functions, existence theorems and computational complexity »), un problème de TFNP NP-difficile entraîne NP = coNP.
(iii) Une *bonne caractérisation* est un énoncé 𝒯' : ∀X ∈ 𝒦, (∄w R(X,w)) ⇔ ∃v Q(X, v), avec Q polynomial. Si τ(φ) ∈ 𝒦 pour toute φ, alors NP = coNP.

**Preuve.**
(i) Si φ est satisfiable, alors τ(φ) ∈ 𝒦. Réciproquement, si τ(φ) ∈ 𝒦, le théorème fournit un w, donc φ est satisfiable par fidélité. Ainsi φ ∈ SAT si et seulement si τ(φ) ∈ 𝒦, ce qui se décide en temps polynomial.
(iii) UNSAT devient un problème de NP. ∎

**Ce que cela dit de la question posée.** Les grands théorèmes qui donnent ∃ gratuitement ne peuvent pas porter l'image de SAT :
- Chevalley–Warning (classe PPA, de mémoire : Papadimitriou, 1994) ;
- Brouwer et Sperner (PPAD) ;
- le principe des tiroirs (PPP) ;
- Lang–Weil en grande caractéristique ;
- le Combinatorial Nullstellensatz d'Alon ;
- Hall, König, la dualité de la programmation linéaire (NP ∩ coNP, les « bonnes caractérisations » d'Edmonds, 1965, de mémoire).

Deux usages restent possibles :
1. une dualité dont les obstructions sont *longues* (Nullstellensatz, Positivstellensatz). Elle donne alors des énoncés de complexité des preuves, qui visent NP ≠ coNP et non P ≠ NP ;
2. un *théorème de structure sur l'image de P*, de la forme « tout objet de complexité s possède la propriété Π_s », suivi de la preuve que l'image de SAT ne la possède pas.

Le second usage est une borne inférieure. C'est là que la proposition 3 s'applique. La transformation cherchée doit donc lire les calculs polynomiaux, et pas seulement l'instance de SAT.

**Relativisation, ∃.** Énoncé de complexité standard ; (i) et (iii) relativisent, sans objet ici. **Parenté.** Megiddo–Papadimitriou et Papadimitriou 1994 (de mémoire, non vérifiée). La lecture « orientation » (le théorème fort doit viser P) est la mienne.

---

## Proposition 5 (construction). Le cube épaissi : les témoins deviennent les hyperplans d'un cône tangent

*Idée.* On fabrique sur le cube booléen l'ingrédient qui lui manque, la multiplicité, en l'épaississant. On garde ∃ par un produit (un OU arithmétique), pas par une somme, et l'on regarde *l'ordre d'annulation* aux sommets du cube.

**Définitions.** k est un corps de caractéristique 0. L'*arithmétisation intensionnelle* P_C ∈ ℤ[x, y] d'un circuit C en NNF remplace ∧ par le produit, u ∨ v par u + v − uv, et x̄_i par 1 − x_i. Comme le fan-out est permis, P_C dépend du circuit : x ∧ x donne x², pas x. Pour w ∈ {0,1}^m, on pose P_w(x) = P_C(x, w) et

Q_C(x) = Π_{w ∈ {0,1}^m} (1 − P_w(x)),  E_C = 1 − Q_C (le OU sur les témoins).

Le *cube épaissi* d'ordre k est R_k = k[x]/J^k, où J = (x_i² − x_i)_i. Les idéaux maximaux m_a des sommets a ∈ {0,1}^n sont deux à deux comaximaux, donc J^k = ∩_a m_a^k et R_k ≅ Π_a k[x]/m_a^k. La lecture Λ_k(C) est la classe de Q_C dans R_k, c'est-à-dire la famille des jets d'ordre k − 1 de Q_C en tous les sommets. On note W(a) = {w : C(a, w) = 1}.

**Lemme 5.1 (∃ gardé sans somme).** Q_C(a) = 0 si et seulement si W(a) ≠ ∅. *Preuve.* Aux points booléens, P_w(a) = C(a, w) ∈ {0, 1}. ∎

**Lemme 5.2 (cône tangent).** Supposons qu'aucun facteur 1 − P_w ne soit le polynôme nul. Alors
ord_a Q_C = Σ_{w ∈ W(a)} ord_a(1 − P_w)  et  in_a(Q_C) = Π_{w ∈ W(a)} in_a(1 − P_w),
où in_a désigne la forme initiale (la partie homogène de plus bas degré en h = x − a). Si chaque témoin est *non dégénéré* (dP_w(a) ≠ 0), le cône tangent de l'hypersurface {E_C = 1} en a est l'arrangement des hyperplans {dP_w(a) = 0}, w ∈ W(a), compté avec multiplicités, et ord_a Q_C = |W(a)|.
*Preuve.* Le gradué de k[x] pour m_a est un anneau de polynômes, donc intègre : in(fg) = in(f) in(g) et l'ordre est une valuation. Les facteurs avec w ∉ W(a) valent 1 en a. ∎

**Corollaire 5.3 (le premier jet est Unique-SAT).** dQ_C(a) ≠ 0 si et seulement si |W(a)| = 1 et le témoin est non dégénéré. Le k-ième jet ne voit que les entrées qui ont au plus k témoins. On retrouve ainsi, sans aléa et comme objet géométrique, le phénomène d'isolement de Valiant et Vazirani (de mémoire, non vérifiée : 1986, « NP is as easy as detecting unique solutions »).

**Lemme 5.4 (les gradients extensionnels sont des sensibilités).** Si P_w est multilinéaire (on remplace C(·, w) par son extension multilinéaire), posons ε_i = 1 − 2a_i. Alors ∂_i P_w(a) = ε_i (C(a ⊕ e_i, w) − C(a, w)). Pour w ∈ W(a), l'hyperplan du témoin a donc pour normale l'indicatrice signée de Sens(w, a), l'ensemble des coordonnées dont le basculement tue w. De plus, la coordonnée i est sensible pour L_C en a ∈ L_C si et seulement si i ∈ ∩_{w ∈ W(a)} Sens(w, a) : la sensibilité du langage est l'*intersection*, opération idempotente, des sensibilités des témoins. Plus généralement, ord_a(1 − P_w) ≥ dist(a, {x : C(x, w) = 0}).
*Preuve.* Écrivons x_i = a_i + ε_i u_i. Le développement multilinéaire en u a pour coefficients les sommes de Möbius c_S = Σ_{T ⊆ S} (−1)^{|S∖T|} C(a ⊕ 𝟙_T, w), et le passage à h ne change que les signes. Si C(·, w) vaut 1 sur toute la boule de Hamming de rayon < d, tous les c_S(1 − C) avec |S| < d s'annulent. Pour la sensibilité du langage : a ⊕ e_i ∉ L_C si et seulement si tous les témoins meurent. ∎

**Lemme 5.5 (la somme cachée est tronquée, et NP l'absorbe).** Pour k constant, le prédicat « ord_a Q_C ≥ k », où C et a sont donnés, est dans NP. Pour k ≤ poly(n), il est dans ∃·coRP ⊆ MA.
*Preuve.* Par 5.2, ord_a Q_C ≥ k si et seulement s'il existe au plus k témoins distincts w_1, …, w_j de W(a) avec Σ min(ord_a(1 − P_{w_i}), k) ≥ k. Pour k constant, on vérifie ord_a(1 − P_w) ≥ r en calculant les dérivées partielles d'ordre < r par un développement de Taylor tronqué, en poly(|C| · n^r) opérations. Pour k polynomial, on restreint à une droite aléatoire a + tv et l'on calcule modulo t^r en poly(|C|, r) opérations. Si l'ordre est < r, la forme initiale est un polynôme non nul de degré < r en v, et Schwartz–Zippel détecte l'échec avec bonne probabilité. Si l'ordre est ≥ r, le test passe toujours : le test est donc de type coRP. ∎

**Dictionnaire.**
- *Porte* : opération d'anneau sur les jets (produit, u + v − uv), calculable localement sur les séries de Taylor tronquées.
- *Calcul polynomial* : élément de R_k produit par un circuit arithmétique de taille polynomiale. Pour un calcul déterministe (m = 0), l'ordre de Q en chaque point accepté est l'ordre d'un seul facteur.
- *Témoin* : facteur linéaire du cône tangent en a, c'est-à-dire un hyperplan.
- *Nombre de témoins* : degré du cône tangent, donc une somme, mais tronquée (5.5).
- *Structure de l'ensemble des témoins* : matroïde de l'arrangement des gradients des témoins.
- *P ≠ NP* : il existe des vérificateurs (ceux de SAT) dont l'hypersurface de OU coupe le cube selon un lieu qui n'est celui d'aucun champ *non ramifié* de taille polynomiale, c'est-à-dire d'ordre 1 et de cône tangent réduit à un seul hyperplan en chaque point accepté. Je le dis franchement : c'est une reformulation équivalente, pas encore un levier.

**Théorèmes forts visés.**
1. La *méthode des multiplicités* : Schwartz–Zippel avec multiplicités, Σ_{a ∈ S^n} mult(Q, a) ≤ deg Q · |S|^{n−1} (de mémoire, non vérifiée : Dvir, Kopparty, Saraf et Sudan, 2009, « Extensions to the method of multiplicities, with applications to Kakeya sets and mergers »).
2. La *théorie de Hodge des matroïdes* : log-concavité du polynôme caractéristique (de mémoire, non vérifiée : Adiprasito, Huh et Katz, 2018, « Hodge theory for combinatorial geometries »), le théorème de Zaslavsky (1975) et l'algèbre d'Orlik–Solomon (1980) pour les arrangements de témoins.
3. La semi-continuité supérieure de la multiplicité en famille, pour les déformations du circuit hors du cube.

**Statut vis-à-vis des barrières.**
- *Relativisation* : la partie extensionnelle relativise. Par 5.4, les jets d'ordre k de l'extension multilinéaire d'un oracle en a se calculent par des requêtes dans la boule de Hamming de rayon k. Seule la partie intensionnelle, qui vient du fan-out (x ∧ x donne x²), échappe à cet argument. Mais une boîte noire munie d'une extension de bas degré arbitraire peut imiter ce type de présentation : la construction *algébrise probablement*. Dans la carte de la proposition 3, elle est locale et intensionnelle, mais d'une intensionnalité imitable. Je ne sais pas en extraire une présentation non imitable.
- *∃* : gardé à l'ordre 0, par un produit, sans somme. La somme reparaît dans l'ordre d'annulation, puisque l'ordre d'un produit est la somme des ordres. Elle est toutefois *tronquée* à une hauteur polynomiale, et NP (ou MA) l'absorbe, car « au moins k témoins » est dans NP pour k ≤ poly. On évite ainsi #P et le comptage modulaire. C'est la seule manière que j'ai trouvée de laisser entrer une somme sans quitter NP.

**Le trou.** Appliquée directement, la méthode des multiplicités ne donne que des bornes triviales : deg Q_C ≤ 2^m deg P_C, et la somme des ordres compte les paires acceptantes. Il faudrait un invariant des champs d'arrangements (cône tangent en chaque sommet) qui décroisse le long des opérations de porte et qui distingue les champs ramifiés des champs non ramifiés à taille fixée. Je n'en ai pas.

**Parenté (de mémoire, non vérifiée).** Valiant–Vazirani (1986) ; la méthode des multiplicités (Dvir 2008 pour Kakeya, puis DKSS) ; la méthode des dérivées partielles en complexité algébrique (Nisan et Wigderson, 1996 ; dérivées partielles décalées de Kayal, 2012) ; le système de preuve Nullstellensatz. Le lemme du cône tangent (5.2) et l'identité « sensibilité du langage = intersection des sensibilités des témoins » (5.4) ne me sont pas connus sous cette forme.

---

## Proposition 6 (construction). Ombres et tranches dans le groupe engendré par les portes locales

*Idée.* On sort du cadre commutatif de la proposition 1 en rendant le calcul réversible. Le calcul devient un mot dans un groupe non commutatif, et ∃ devient une *projection* d'ensemble, sans somme.

**Définitions.** Soit N = n + m + c + 1, avec des blocs x (entrée), z (témoin), u (c bits auxiliaires) et un dernier bit b. G_N est le groupe des permutations de {0,1}^N engendré par les portes locales (NOT, CNOT, Toffoli sur des fils quelconques). Pour N ≥ 4, toutes ces portes sont paires et engendrent le groupe alterné Alt(2^N) (de mémoire, non vérifiée : Coppersmith et Grossman, 1975). ℓ(g) est la longueur de mot de g, et H = {b = 1} est le demi-cube. On définit :
- l'*ombre* de g : Om(g) = {x : ∃z, (x, z, 0^{c+1}) ∈ g·H} ;
- la *tranche* de g : Tr(g) = {x : (x, 0^m, 0^{c+1}) ∈ g·H}.

**Lemme 6.1 (dictionnaire exact, version non uniforme).**
(i) Om(g) = {x : ∃z, dernier bit de g^{−1}(x, z, 0) = 1} est reconnu par un vérificateur de taille O(ℓ(g)), et Tr(g) est décidé par un circuit de taille O(ℓ(g)).
(ii) Réciproquement, si L a un vérificateur de taille s, alors L = Om(g) avec ℓ(g) = O(s) et c = O(s) ; si L a un circuit de taille s, alors L = Tr(g) avec ℓ(g) = O(s).
(iii) Par conséquent, NP ⊆ P/poly si et seulement si toute ombre d'un mot court est la tranche d'un mot court. La version uniforme, avec des familles de mots engendrées en temps polynomial, donne P = NP.
*Preuve.* (i) g^{−1} est le mot renversé, de même longueur. (ii) Construction de Bennett : un circuit réversible R de O(s) portes de Toffoli, à auxiliaires propres, vérifie R(x, z, 0, b) = (x, z, 0, b ⊕ V(x, z)). On prend g = R^{−1}. Le cas déterministe s'obtient avec m = 0. ∎

**Lemme 6.2 (pourquoi la proposition 1 ne s'applique pas).** Dans le quantale non commutatif des relations sur un ensemble (réunion, composition, identité), les éléments complémentés au sens de la proposition 1 (a ∪ ā = id et a∘ā = ∅) sont exactement les sous-identités, c'est-à-dire les tests. Les tests forment une algèbre de Boole, comme dans l'algèbre de Kleene avec tests, mais les transitions ne sont pas complémentées, et la lecture d'un calcul est un mot, pas un élément d'une algèbre de Boole. La preuve de 1(c) utilisait la commutativité à chaque étape. *Preuve.* a ∪ ā = id force a, ā ⊆ id ; deux sous-identités de composée vide sont des parties disjointes de la diagonale, et leur réunion est la diagonale entière. ∎

**Remarque 6.3 (où la somme se cache, si on va la chercher).** Soit K le sous-groupe des permutations qui n'agissent que sur le bloc z. Alors Om(g) × {0,1}^m est la trace en u = 0, b = 0 du *support* de la moyenne e_K * 𝟙_{gH} dans l'algèbre de groupe. La valeur de cette moyenne est la proportion de témoins, donc un comptage ; l'ombre en est le support, par positivité. On retrouve la factorisation 1(a). Mais la construction elle-même n'a pas besoin de passer par l'algèbre de groupe.

**Dictionnaire.**
- *Porte* : générateur local de Alt(2^N).
- *Calcul polynomial* : mot court.
- *Témoin* : point de la fibre de la projection.
- *∃* : ombre (projection).
- *Déterminisme* : tranche (restriction à un sous-cube).
- *P ≠ NP* : il existe des ombres de mots courts qui ne sont les tranches d'aucun mot court.

Dualités : les tranches sont stables par complément, puisque le complément de Tr(g) est la tranche de g·H^c ; NP = coNP (non uniforme) équivaut à la stabilité des ombres courtes par complément.

**Théorèmes forts visés.**
1. L'expansion uniforme des groupes symétriques et alternés pour des générateurs bornés (de mémoire, non vérifiée : Kassabov, 2007, « Symmetric groups and expander graphs »).
2. Le mélange par mots locaux aléatoires et l'indépendance k à k approchée (de mémoire, non vérifiée : Gowers, 1996, « An almost m-wise independent random permutation of the cube » ; Brodsky et Hoory, 2008, « Simple permutations mix even better »).
3. Les bornes de diamètre (de mémoire, non vérifiée : Helfgott et Seress, 2014).
4. Kruskal–Katona et Loomis–Whitney pour la taille des ombres et des projections. Ce dernier contrôle les cardinaux, donc une somme.

**Statut vis-à-vis des barrières.**
- *Relativisation* : un oracle devient un générateur non local, (x, b) ↦ (x, b ⊕ A(x)). Tout critère qui pénalise le support des générateurs est local, donc formellement non relativisant. La lecture est intensionnelle : c'est le mot.
- *Algébrisation* : il n'y a pas de structure polynomiale, et le cadre d'Aaronson–Wigderson ne s'applique pas directement. Je ne sais pas si une version « groupe » de l'algébrisation existe.
- *Preuves naturelles* : c'est le vrai mur. Les théorèmes forts de cette branche disent que les mots courts aléatoires mélangent, et la conjecture cryptographique attenante (des mots locaux courts aléatoires forment des permutations pseudo-aléatoires, dans l'esprit de Gowers) est précisément ce qui interdit les propriétés larges et constructives. Les théorèmes de la branche servent le côté de la difficulté ; une borne inférieure devrait exploiter une propriété non large, propre aux ombres de SAT.
- *∃* : gardé exactement, par une projection, sans somme (6.3 montre seulement où la somme serait si l'on passait à l'algèbre de groupe).

**Le trou.** Il faudrait un invariant des parties de {0,1}^n, défini à partir de la structure de groupe (classes de conjugaison, stabilisateurs, orbites sous des sous-groupes locaux), qui croisse lentement le long des mots et qui distingue les ombres des tranches. Un indice d'analogie : à largeur bornée, Barrington lit NC¹ dans le groupe S_5, grâce à la non-résolubilité. À largeur bornée, ombres et tranches coïncident d'ailleurs à l'intérieur de NC¹, puisque les programmes sur un monoïde fini de relations restent dans NC¹ (de mémoire, non vérifiée : Barrington, 1989 ; Barrington et Thérien, 1988). La distinction n'apparaît qu'à largeur 2^N.

**Parenté (de mémoire, non vérifiée).** Bennett (1973, « Logical reversibility of computation ») ; Toffoli (1980) ; Coppersmith–Grossman (1975) ; Barrington (1989) ; Kozen (1997) pour l'algèbre de Kleene avec tests ; Krohn–Rhodes (1965), qui ne contrôle pas la longueur des mots relativement à des générateurs locaux, seule quantité en jeu ici. La formulation « ombres contre tranches » est la mienne ; son contenu est une reformulation de NP contre P/poly.

---

## Synthèse : portrait-robot de l'objet manquant

| Proposition | Type | Ne relativise pas ? | Garde ∃ ? | Somme cachée ? | Théorème fort | Statut |
|---|---|---|---|---|---|---|
| 1. Trilemme des lectures homomorphes | impossibilité | sans objet | par définition | toujours en amont (ℕ[X]) | Stone, provenance | démontrée |
| 2. Pas de Reed–Muller idempotent | impossibilité | sans objet | oui | non | Lubell, Birkhoff, Dilworth | démontrée pour les treillis distributifs ; conjecture 2.4 au-delà |
| 3. Boîte noire | critère | — | — | — | — | lemmes démontrés, carte heuristique |
| 4. Piège de l'existence | impossibilité | relativise | exactement | non | Megiddo–Papadimitriou | démontrée (iii) ; (ii) de mémoire |
| 5. Cube épaissi et cône tangent | construction | formellement oui ; extensionnellement non ; algébrise probablement | oui à l'ordre 0 | oui, dans l'ordre d'annulation, tronquée et absorbée par NP/MA | multiplicités, Hodge des matroïdes | lemmes démontrés, levier absent |
| 6. Ombres et tranches | construction | formellement oui | oui (projection) | non (seulement dans l'algèbre de groupe) | expansion, designs | dictionnaire exact, mur des preuves naturelles |

**Réponse à la question posée.** Je n'ai ni construction qui aboutisse, ni impossibilité générale. J'ai démontré deux choses.
1. Dans le cadre commutatif homomorphe, l'objet n'existe pas sous la forme demandée : une lecture idempotente, avec négation fidèle, ne lit plus le calcul (1c). Les seules niches commutatives restantes sont les quotients de 𝔹[X] par un fragment de la résolution (1e).
2. Garder ∃ dans un treillis distributif à éléments courts fait perdre la distance qui fait marcher l'arithmétisation (2.2).

Ce qui reste ouvert, et qui me paraît la question la plus nette de cette passe : **la conjecture 2.4**. Existe-t-il un semi-anneau idempotent absorbant, à éléments courts et à multiplication non idempotente (Viterbi, tropical, idéaux), dont l'extension des fonctions monotones ait une distance polynomiale ? Un oui fabriquerait l'ingrédient : un « Reed–Muller idempotent », sur lequel bâtir un sum-check en ∃. Un non transformerait le troisième écueil en théorème : pas d'amplification sans soustraction.

Les deux constructions vivent hors des cadres où les impossibilités valent : non commutativité pour la proposition 6, somme tronquée pour la proposition 5. Chacune bute sur un trou nommé : un invariant des champs d'arrangements pour la 5, un invariant de groupe distinguant ombres et tranches pour la 6. Pour la 6, la barrière qui mord est celle des preuves naturelles, pas la relativisation.

---

## Limites

- **Origine des références.** Tout ce qui est cité vient de ma mémoire d'entraînement, sans aucune vérification : auteurs, années, titres, et le contenu exact des résultats attribués (Tardos, Jerrum–Snir, Megiddo–Papadimitriou, Coppersmith–Grossman, Kassabov, Gowers, Brodsky–Hoory, DKSS, AHK, Barrington–Thérien, Arora–Impagliazzo–Vazirani). Les dates et les titres peuvent être inexacts.- **Preuves.** Les démonstrations sont élémentaires et faites à la main, sans contradicteur. Les passages les plus exposés à une erreur sont l'étape « ⊗ est l'inf » de 1(c), l'argument d'échangeabilité dans 2.2, la gestion des bits auxiliaires dans 6.1 (j'ai fixé les auxiliaires à 0 dans la définition de l'ombre pour éviter le problème des auxiliaires « sales » ; la variante à projection pure demanderait une construction à auxiliaires empruntés, que je ne vérifie pas) et les classes exactes de 5.5.
- **Nouveauté.** Je ne peux pas vérifier l'antériorité. Les énoncés 1(c), 1(e), 2.1, 2.2, la conjecture 2.4, les lemmes 5.2 et 5.4 et la formulation « ombres et tranches » ne me sont pas connus sous cette forme, mais ils sont assez simples pour avoir été écrits ailleurs. Une recherche d'antériorité est à faire avant toute annonce.
- **Portée.** Rien ici ne touche P contre NP lui-même. Les propositions 1, 2 et 4 délimitent des cadres. Les propositions 5 et 6 sont des reformulations munies d'un dictionnaire et d'un théorème visé, sans levier démontré.
- **Bibliographie du carnet.** Je n'ai ouvert aucun fichier du carnet. Les références ci-dessus n'ont donc pas de ligne dans la bibliographie du projet ; c'est à la direction de les vérifier et de les inscrire.
- **Cadrage de l'énoncé.** La mention du travail d'Alpöge et Claude sur Riemann provient uniquement de l'énoncé reçu ; je n'en connais pas le contenu et je ne l'ai utilisée que comme image (fabriquer un ingrédient absent).
