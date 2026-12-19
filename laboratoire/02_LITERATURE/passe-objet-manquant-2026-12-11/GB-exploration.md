# Passe ciblée sur l'objet manquant · G-B, l'explorateur : construire la lecture existentielle, ou démontrer qu'elle n'existe pas

Statut — Remise de l'agent G-B (Claude Opus, contexte neuf), 11 décembre 2026. Carnet et inventaire lus, sans recherche web. Six contrôles par script sur de petits cas. Tout ce qui n'est ni démontré ici ni lu dans le carnet est marqué `[de mémoire]` ou `[Inférence]`. Rien n'est inscrit au registre, aucune piste n'est déclarée.  
Relevé — 2026-12-11  
Mots-clés — objet manquant, lecture locale, quantificateur existentiel, semi-anneau, image de ℕ, quotients de ℕ, seuil et période, semi-anneau idempotent, max-plus, tropical, fidélité d'un mélange, épreuve de somme, treillis distributif, Stone, Birkhoff, transparence, algèbre de Heyting, polytope de Newton, somme de Minkowski, complexité d'extension, complémentarité, extension sommatoire d'un oracle, tropicalisation, Chevalley–Warning  
Concepts — barriere, transfert, meta, modele, verification

## Questions et réponses

**Existe-t-il une lecture locale du calcul qui ne relativise pas, garde « il existe » et aboutit dans une branche où un théorème fort s'applique ?** Oui, en un sens faible. Je propose une lecture du calcul par des polytopes, construite porte par porte. Une porte OU devient l'enveloppe convexe d'une réunion, une porte ET une somme de Minkowski, et l'on obtient le polytope de Newton du circuit (construction K-N). Elle garde ∃ exactement, puisque la somme y est idempotente. Elle dépend du circuit et pas seulement de la fonction calculée. Elle aboutit en combinatoire des polyèdres, où des bornes inconditionnelles de complexité d'extension existent. Mais elle se heurte à la moitié facile d'une barrière de « tropicalisation » (théorème E), et son énoncé d'arrivée quantifie sur tous les polytopes qui représentent la fonction. Cette quantification est la tautologie de la loi 2, sous une autre forme.

**Peut-on démontrer qu'une telle lecture n'existe pas ?** Pas en général, mais dans un cadre précis, oui. On prend une lecture à valeurs dans un semi-anneau commutatif, qui lit chaque porte par une extension de sa table et ∃ par la somme sur les points booléens. Quatre énoncés sont démontrés ici.
- La valeur lue est toujours l'image du nombre de témoins dans un quotient de ℕ (théorème A). Elle garde ∃ exactement si et seulement si l'addition est idempotente.
- Dans un semi-anneau idempotent totalement ordonné, aucun mélange additif de deux branches n'est fidèle à chacune (théorème B).
- Dans un treillis distributif, la lecture est transparente, donc elle relativise (théorème C). Un mélange fidèle de N branches y demande alors au moins 2^N éléments.
- Toute convention qui étend les oracles par une somme calculable en espace polynomial subit la moitié facile de la barrière (théorème E).

**Que corrige cette passe dans les trois lois de l'inventaire ?** La loi 3 est inexacte telle qu'écrite. Arithmétiser en caractéristique nulle, ou modulo un premier plus grand que 2^m, ne perd pas ∃ : on lit le nombre exact de témoins, donc on lit trop. La perte vers ⊕P n'arrive qu'en petite caractéristique. La forme démontrée est une trichotomie : la lecture compte exactement (elle lit trop), ou elle compte modulo q (elle perd ∃), ou elle est idempotente. Dans ce dernier cas, elle perd la fidélité qui fait marcher l'épreuve de somme (théorèmes A, B, C).

## Ce que le carnet savait déjà

Recherche par le sens (`mots_sens.py --index ~/.cache/second-cerveau/pnp -k 10`), 11 décembre 2026, cinq questions :
- « lecture locale d'un calcul qui ne relativise pas et garde le quantificateur existentiel » : familles OpenAI 261, 378, 307, 018, 098, 199, 243 (sans rapport direct) ; [l'inventaire](../../../fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md) (section « Ce qui reste à faire ») ; [IP = PSPACE](../../../fiches/2026-12-01-resolution-ip-pspace-par-l-arithmetisation.md) ; [la méthode de vérification locale](../../../fiches/2026-12-01-methode-verification-locale.md).
- « vérification locale Cook-Levin tableau ingrédient non relativisant Arora Impagliazzo Vazirani » : la méthode de vérification locale en tête, puis IP = PSPACE, PCP par amplification de l'écart, le dépôt Breuker, la veille CIKP 2008, le blocage des horaires partiels, le [blocage algébrique](../../../fiches/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md).
- « semi-anneau booléen ou tropical, existence plutôt que comptage, arithmétisation sur un semi-anneau idempotent » : fiche 12 (VP ≠ VNP), fiche 08, le panorama, l'inventaire, les problèmes à promesse booléens. **Aucune fiche ne traite d'un semi-anneau idempotent comme lieu d'arrivée.**
- « théorie des modèles élimination des quantificateurs et complexité, NP comme projection » : [le cadrage T1](../../../fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md), la dichotomie des CSP, pequalnp (circuits et parités), le dépôt Breuker.
- « pourquoi toute technique algébrique passe par une somme et aboutit au comptage modulaire » : l'inventaire (Q&R), la parité hors de AC⁰[p], le blocage algébrique (« trois transformations candidates »), deux fiches 3-SAT, Weil II.

Par les mots (`grep` dans `fiches/` et `memoire/bibliographie.csv`) : « tropical », « Newton », « Heyting », « Kolokolova », « Chevalley ». Le carnet cite Jukna 2012 pour la combinatoire des circuits. Il a au registre maître Impagliazzo–Kabanets–Kolokolova 2009, Yannakakis 1991, Fiorini et al., Rothvoss (couplage), Jerrum–Snir 1982, Chevalley 1935, Göös et al. 2019. Aucune fiche ne les relie à l'objet manquant.

Lues en entier : l'inventaire ; le rapport F ; la lecture des PDF du 11 décembre ; Riemann par relèvements thêta itérés ; IP = PSPACE ; les quatre blocages relus ; la méthode de vérification locale ; les notes de la direction de la passe. Lue en partie : le blocage algébrique (trois transformations candidates, antériorité, filtre des barrières).

Ce que le carnet savait, en bref :
- **La vérification locale de Cook–Levin ne relativise pas, avec un accès à l'oracle par bande de requête.** Arora, Impagliazzo et Vazirani 1992, rapportés par Fortnow 1994. Elle relativise si la machine peut désigner un passage de la preuve comme requête (Fortnow, théorème 5.5).
- **L'arithmétisation ne relativise pas, mais algébrise.** IP = PSPACE ; Aaronson et Wigderson.
- **Le comptage « ne dit rien de la décision ».** Trois arithmétisations aboutissent à ⊕P (rapport F, lemme 1 : le produit de Cauchy garde P si et seulement si Mod_q P = P).
- **La multiplicité de Stepanov est le geste transformé dans Riemann.** L'édition lisible la loge dans la divisibilité des jets de fonctions thêta à multiplication complexe ; chaque relèvement en apporte une copie.
- **Il manque un théorème de fermeture à la bonne échelle** (quatre blocages relus).

Le carnet n'avait ni définition de « lecture locale », ni classification de ce que peut lire la somme sur un semi-anneau, ni rien sur les semi-anneaux idempotents, les polytopes de Newton ou la logique intuitionniste comme lieux d'arrivée.

## 1. Définitions

On fixe des circuits booléens. Pour les lectures sans négation, on prend la forme normale négative sur 2n littéraux x₁, …, x_n, x̄₁, …, x̄_n, traités comme des entrées indépendantes ; au point booléen x, on pose x̄_i = 1 − x_i. Une relation de NP est donnée par une famille de circuits C(x, w) de taille polynomiale, avec w ∈ {0,1}^m.

**D1 · Structure d'arrivée.** Un semi-anneau commutatif (S, ⊕, ⊗, 0, 1), avec 0 ≠ 1, éventuellement muni d'opérations en plus (une négation, par exemple). On identifie les booléens 0 et 1 aux éléments 0 et 1 de S.

**D2 · Lecture locale.** Une lecture ρ associe à chaque type de porte g : {0,1}^k → {0,1} une fonction ĝ : S^k → S qui prolonge g sur {0,1}^k. La lecture d'un circuit C est la fonction Ĉ : S^n → S obtenue en composant les ĝ porte par porte. Elle est *locale* parce que chaque porte est lue par une donnée finie et fixe, et que le circuit est lu par composition. Elle est *intensionnelle* si deux circuits de même table peuvent avoir des lectures différentes, et *extensionnelle* sinon. Elle est *polynomiale* si chaque ĝ est un polynôme de S[X₁, …, X_k].

**D3 · Lecture de ∃, et la garder.** La lecture de ∃w C(x, w) est Ẑ_C(x) := ⊕_{w ∈ {0,1}^m} Ĉ(x, w), la somme portant sur les seuls points booléens. La lecture *garde ∃* s'il existe un décodeur δ : S → {0,1} tel que δ(Ẑ_C(x)) = [∃w C(x, w) = 1] pour tout C et tout x. Elle garde ∃ *exactement* si Ẑ_C(x) ne dépend que de ce bit, c'est-à-dire vaut toujours 0 ou 1.

**D4 · Relativiser.** Trois niveaux, du plus faible au plus fort.
- (R0) *Oracle booléen* : un argument relativise s'il reste valable quand les circuits et les machines ont des portes d'oracle A, lues sur {0,1}^m par A. Le résultat dépend du mode d'accès : bande de requête ou pointeurs (carnet, méthode de vérification locale).
- (R1) *Convention d'extension* 𝓔 : à chaque oracle A, la convention associe une famille d'extensions admissibles Ã : S^m → S qui prolongent A. L'argument « 𝓔-ise » s'il reste valable quand les portes d'oracle sont lues par un Ã admissible et que les machines peuvent interroger Ã. Pour S un corps et Ã une extension de bas degré, c'est l'algébrisation d'Aaronson et Wigderson.
- (R2) *Convention sommatoire* : Ã(a) = ⊕_{x ∈ {0,1}^m} A(x) ⊗ K(x, a), où le noyau K se calcule en temps polynomial. C'est le cas de l'extension multilinéaire, avec K(x, a) = Π(x_i a_i + (1 − x_i)(1 − a_i)), et de toutes les extensions rencontrées dans cette passe.

« Ne pas relativiser », au sens de la question, signifie ici échapper à R0 *et* à la convention naturelle de la lecture elle-même (R1). Sans la seconde exigence, la question a une réponse triviale (proposition 0).

**D5 · Transparence.** Une lecture est *transparente* si S se plonge dans une puissance 𝔹^X, avec ses opérations, de sorte que chaque ĝ agit coordonnée par coordonnée comme g. Pour chaque a ∈ S^n et chaque x ∈ X, la coordonnée x de Ĉ(a) vaut alors C(a(x)), où a(x) ∈ {0,1}^n. Sinon, la lecture est *opaque*.

**D6 · Théorème fort applicable.** L'énoncé d'arrivée qui traduit P ≠ NP, ou un énoncé qui l'entraîne, a la forme de la conclusion d'un théorème connu de la branche d'arrivée. Les hypothèses de ce théorème se lisent sur l'image *de la classe P*, pas sur une seule instance.

**D7 · Mélange fidèle.** Soit (S, ⊕) et des valeurs de branches u₁, …, u_N ∈ S. Un *mélange additif* est M(u) = ⊕_i A_i(u_i), où les A_i : S → S sont additives (A(u ⊕ u′) = A(u) ⊕ A(u′), A(0) = 0) ; toute application additive de S^N dans S est de cette forme. Le mélange est *fidèle sur U₁ × ⋯ × U_N* si, pour tout i et toute valeur fixée des autres branches, u_i ↦ M(u) est injective sur U_i. C'est la propriété qu'utilise l'épreuve de somme : un mensonge sur une branche, quelle qu'elle soit, se voit dans le mélange.

## 2. Une remarque préalable : la condition 1 seule est bon marché

**Proposition 0** `[carnet, d'après Fortnow 1994 qui rapporte Arora–Impagliazzo–Vazirani 1992]`. La lecture du tableau de Cook–Levin par un vérifieur local remplit les conditions 1 et 2 au sens R0 avec accès par bande. Ce vérifieur à quantification universelle examine chaque fenêtre en temps logarithmique, d'où NP = PF-CHK(log n). Il garde ∃, puisque la preuve π est quantifiée existentiellement, et la caractérisation ne relativise pas. Avec un accès par pointeurs, elle relativise (théorème 5.5 de Fortnow).

Conséquence. Une réponse à la question doit échapper à la convention naturelle de sa propre lecture (R1), pas seulement aux oracles booléens. C'est ce qu'on exige dans toute la suite.

## 3. Énoncés d'impossibilité démontrés

### Théorème A · La somme ne lit que le nombre de témoins

**Énoncé** `[démontré ici]`. Soit ρ une lecture locale (D2) à valeurs dans un semi-anneau commutatif S, et ι : ℕ → S l'unique morphisme de semi-anneaux. Pour tout circuit C et tout x booléen, on a Ẑ_C(x) = ι(N_C(x)), où N_C(x) est le nombre de témoins.
- (A1) Ẑ ne dépend ni du circuit, ni des extensions ĝ, ni de l'oracle. Pour toute extension Ã d'un oracle, l'identité vaut encore.
- (A2) L'image ι(ℕ) est isomorphe à ℕ, ou à un quotient ℕ_{t,q} (t ≥ 0, q ≥ 1), où n ≡ n′ si n = n′, ou si n, n′ ≥ t et n ≡ n′ mod q.
- (A3) La lecture garde ∃ si et seulement si ι est injective ou t ≥ 1. Elle garde ∃ exactement si et seulement si S est additivement idempotent : a ⊕ a = a pour tout a.
- (A4) Si S est un anneau non nul, elle garde ∃ si et seulement si ι est injective (caractéristique nulle). Elle lit alors le compte exact. En caractéristique p, elle garde ∃ seulement sur les instances qui ont moins de p témoins possibles, et y lit encore le compte exact.
- (A5) Si t ≥ 1 et ι n'est pas injective, aucun élément de S n'est l'opposé de 1. Et ι(ℕ_{t,q}) se plonge dans ℕ_{t,1} × ℤ/q par n ↦ (min(n, t), n mod q) : le facteur à seuil porte ∃, le facteur modulaire le perd.

**Preuve.**
- *Identité.* Sur les points booléens, Ĉ = C, par récurrence sur les portes, car chaque ĝ prolonge g. Donc Ĉ(x, w) ∈ {0, 1}, et la somme vaut N copies de 1, soit ι(N). La même récurrence vaut avec des portes d'oracle lues par n'importe quelle extension de A, d'où (A1).
- *(A2).* Le noyau de ι est une congruence de semi-anneau sur ℕ. Soit ≡ une congruence additive non triviale. Soit t le plus petit entier qui a un équivalent distinct de lui, et q le plus petit d > 0 tel que t ≡ t + d. En ajoutant n − t, on obtient n ≡ n + q pour tout n ≥ t. Les entiers < t sont seuls dans leur classe, par minimalité de t. Supposons a ≡ b avec t ≤ a < b < t + q. En ajoutant t + q − b, on obtient t ≡ t + (a + q − b), avec 0 < a + q − b < q, ce qui contredit la minimalité de q. Les classes sont donc bien celles de ℕ_{t,q}. Réciproquement, chaque ℕ_{t,q} est compatible avec le produit : si n, n′ ≥ t et n ≡ n′ mod q, alors cn, cn′ ≥ t et cn ≡ cn′ mod q pour c ≥ 1. Contrôle par script (test 1) : sur [0, 9], toute congruence engendrée par une paire (a, b) est celle de ℕ_{a, b−a}.
- *(A3).* Garder ∃ revient à séparer ι(0) de tous les ι(n), n ≥ 1, ce qui équivaut à « ι injective ou t ≥ 1 ». Garder ∃ exactement revient à ι(ℕ) = {0, 1}, c'est-à-dire 1 ⊕ 1 = 1. Alors a ⊕ a = a ⊗ (1 ⊕ 1) = a. La réciproque est immédiate.
- *(A4).* Dans un anneau, ι se factorise par ℤ. Son image est ℤ, ou ℤ/p, ce qui donne t = 0.
- *(A5).* Si 1 ⊕ u = 0, alors q·1 = (t + q)·1 ⊕ t·u = t·1 ⊕ t·u = t·(1 ⊕ u) = 0, ce qui force t = 0 dans ℕ_{t,q}. Le plongement est un morphisme injectif : les deux coordonnées séparent les classes de ℕ_{t,q}. ∎

**Lecture.**
- La loi 3 de l'inventaire, sous une forme exacte : la somme sur un semi-anneau commutatif ne lit que ι(N).
- Il n'y a que trois issues. La lecture compte exactement : c'est #P, elle lit trop. Elle compte modulo q : elle perd ∃. Elle est idempotente, ou mixte selon (A5).
- L'arithmétisation d'IP = PSPACE, sur 𝔽_p avec p > 2^m, est du premier type. Elle garde ∃, et la loi 3 se trompe en disant qu'elle le remplace par une somme qui le perd. Le défaut est l'excès : une borne inférieure pour cette lecture est une borne pour #P, pas pour NP.
- (A1) dit aussi que la somme sur les points booléens ne voit rien de l'extension. Toute non-relativisation de l'arithmétisation vient donc de l'évaluation *hors du cube*, c'est-à-dire de l'épreuve de somme. C'est là qu'il faut chercher.

`[Inférence]` L'énoncé est sans doute connu sous une autre forme : provenance sur les semi-anneaux (Green, Karvounarakis et Tannen 2007, où ℕ[X] est universel), comptage algébrique de modèles. La classification des congruences de ℕ est classique.

### Théorème B · Dans une chaîne idempotente, un mélange additif n'est jamais fidèle

**Énoncé** `[démontré ici]`. Soit S un semi-anneau additivement idempotent dont l'ordre naturel (a ≤ b ⟺ a ⊕ b = b) est total, et M(u, v) = A(u) ⊕ B(v), avec A, B additives. Pour tous u₁ < u₂ et v₁ < v₂, M n'est pas fidèle sur {u₁, u₂} × {v₁, v₂}.

**Preuve.** Une application additive est croissante : si u ≤ u′, alors A(u′) = A(u ⊕ u′) = A(u) ⊕ A(u′) ≥ A(u). Comme l'ordre est total, ⊕ est le maximum. La fidélité en u au point v₂ demande max(A(u₁), B(v₂)) ≠ max(A(u₂), B(v₂)). Comme A(u₁) ≤ A(u₂), cela force A(u₂) > B(v₂). La fidélité en v au point u₂ force symétriquement B(v₂) > A(u₂). Contradiction. ∎

Contrôle exhaustif sur une chaîne à 5 éléments, avec toutes les paires (A, B) croissantes nulles en 0 : aucune grille fidèle (test 2).

**Corollaire B′** `[démontré ici]`. Soit S idempotent quelconque, et φ : S → T un morphisme additif vers une chaîne idempotente T : une évaluation en un point, une fonction d'appui dans une direction, une valuation. Alors φ ∘ M n'est fidèle sur aucune grille 2 × 2 où φ ∘ A et φ ∘ B séparent les valeurs. En effet, φ ∘ A et φ ∘ B sont additives à valeurs dans T, et le théorème B s'applique.

**Proposition T · Le semi-anneau max-plus n'a pas de lemme de Schwartz–Zippel** `[démontré ici]`. Soit ℝ_max = (ℝ ∪ {−∞}, max, +), avec 0_S = −∞ et 1_S = 0. Pour toute partie finie D de ℝ_max, il existe deux polynômes univariés de degré ≤ 2 dont les sommes booléennes h(0_S) ⊕ h(1_S) diffèrent, et qui coïncident sur au moins (|D| − 2)/2 points de D.

**Preuve.** Soit g(X) = X, de somme booléenne 0. Soit c > 0, plus petit que tous les |a| pour a ∈ D ∖ {0, −∞}.
- f₁(X) = max(c, X) a pour somme booléenne c ≠ 0. Elle coïncide avec g sur D ∩ [c, ∞), qui contient tous les points positifs de D.
- f₂(X) = max(X, c + 2X) a pour somme booléenne max(0, c) = c. Elle coïncide avec g dès que c + 2a ≤ a, c'est-à-dire a ≤ −c, donc sur tous les points négatifs de D.

L'une des deux moitiés contient au moins (|D| − 2)/2 points. ∎

Contrôle : 2 000 ensembles D tirés au hasard ; la meilleure des deux tricheries coïncide toujours sur au moins 1/2 − 1/|D| de D (test 3).

**Lecture.** L'épreuve de somme repose sur un fait : deux polynômes de bas degré différents diffèrent presque partout sur D. Dans un monde idempotent totalement ordonné, ce fait est faux, quel que soit D, avec une erreur d'au moins 1/2 par tour. La version tropicale naïve de l'épreuve de somme, la déquantification de Maslov du protocole de Lund, Fortnow, Karloff, Nisan et Shamir, n'est donc pas sûre. Le produit ⊗ de max-plus, lui, est fidèle (c'est l'addition des réels). Mais sur des valeurs booléennes, ⊗ est le ET, qui lit ∀ et non ∃. `[Inférence]` Je n'ai pas trouvé cet énoncé au carnet ; il est élémentaire et peut-être connu.

### Théorème C · Dans un treillis distributif, la lecture est transparente et le mélange fidèle coûte 2^N

**Énoncé** `[démontré ici, à partir de Stone et Birkhoff, de mémoire]`.
- (C1) Soit S un treillis distributif borné (⊕ = ∨, ⊗ = ∧), et une lecture polynomiale de circuits en forme normale négative. Pour tout filtre premier p, avec χ_p : S → 𝔹 le morphisme associé, on a χ_p(Ĉ(a)) = C(χ_p(a)). Pour une algèbre de Boole, avec la négation lue comme complément, cela vaut pour tous les circuits. La lecture est donc transparente et extensionnelle.
- (C2) Dans 𝔹^k, l'extension coordonnée par coordonnée d'un oracle se calcule avec k requêtes. Un argument qui n'utilise que la lecture, avec cette convention, relativise.
- (C3) Prenons l'épreuve de somme pour ∃ dans 𝔹^k, sur {0,1}^n, avec un prouveur qui annonce 0 à chaque tour. Elle détecte, en moyenne sur un témoin unique x*, avec une probabilité au plus k·2^{−n}. Il existe donc un x* pour lequel la détection est ≤ k·2^{−n}, et une sûreté constante demande k ≥ c·2^n.
- (C4) Soit S un treillis distributif fini et M un mélange additif de N branches, fidèle en chaque branche entre 0 et e quand les autres valent e. Alors l'ensemble des sup-irréductibles J(S) contient une antichaîne de taille N, et |S| ≥ 2^N.

**Preuve.**
- *(C1).* χ_p est un morphisme de treillis borné (et d'algèbre de Boole dans le cas booléen), donc il commute avec les polynômes de treillis. Les filtres premiers séparent les éléments (Stone 1936, Birkhoff 1937 `[de mémoire]`), d'où le plongement dans 𝔹^{Spec S}.
- *(C2).* La coordonnée j de Â(a) est A(a^{(j)}).
- *(C3).* Contre le prouveur nul, la transcription ne dépend pas de x*, donc les points a₁, …, a_n tirés par le vérifieur non plus. Dans le cas de la formule [x = x*], la vérification finale détecte si et seulement si une coordonnée j suit x*, c'est-à-dire (a_r)_j = x*_r pour tout r. Pour une réalisation fixée, chaque coordonnée suit exactement un x*. La moyenne sur x* de Σ_j 1[j suit x*] vaut donc k·2^{−n}, et la borne de la réunion conclut.
- *(C4).* La fidélité en i, les autres valant e, donne A_i(e) ≰ ⋁_{j≠i} A_j(e). Dans un treillis distributif fini, il existe alors un sup-irréductible p_i ≤ A_i(e) avec p_i ≰ A_j(e) pour tout j ≠ i. Si p_i ≤ p_j, alors p_i ≤ A_j(e), ce qui est exclu. Les p_i forment donc une antichaîne. Ses 2^N parties engendrent des idéaux d'ordre distincts de J(S), d'où |S| ≥ 2^N par la représentation de Birkhoff. ∎

Contrôle de (C3) par simulation, k = 64 : détection mesurée 0,0629 pour n = 10 (borne 0,0625), et 0,0148 pour n = 12 (borne 0,0156), sur 20 000 essais chacun (test 4).

**Lecture.**
- Le contraste est net. Dans 𝔽₂, le mélange Σ u_i est fidèle partout avec deux éléments : c'est la simplification, qui demande une addition simplifiable, et elle mène à la parité. Dans un treillis, la fidélité coûte la table entière.
- Évaluer une lecture à valeurs dans un treillis, c'est faire des requêtes booléennes en parallèle. Elle relativise donc pour la raison même qui la rend inutile : elle est transparente.

### Synthèse des théorèmes A, B et C : la loi de la monnaie, sous forme démontrée

Dans le cadre D1–D3, avec D7 pour l'épreuve de somme, quatre cas se présentent.
1. Garder ∃ exactement équivaut à l'idempotence de l'addition (A3).
2. Idempotent et totalement ordonné : aucun mélange fidèle (B), pas de lemme de Schwartz–Zippel (T). Toute lecture scalaire d'un objet idempotent retombe dans ce cas (B′).
3. Idempotent et treillis distributif : lecture transparente, donc relativisante, et un mélange fidèle coûte 2^N (C).
4. Mélange scalaire fidèle : il existe dans les anneaux, grâce à la simplification. Mais ∃ n'y est gardé que par le compte exact (A4), et la simplification est incompatible avec l'idempotence (a ⊕ a = a = a ⊕ 0 force a = 0).

Le cas qui échappe à ces quatre est un semi-anneau idempotent, ni chaîne ni treillis, dont le produit ⊗ est simplifiable et qu'on ne lit pas par un scalaire. C'est exactement la place de la construction K-N ci-dessous.

### Théorème E · Toute extension sommatoire subit la moitié facile de la barrière

**Énoncé** `[démontré ici]`. Soit 𝓔 une convention d'extension (D4, R1) qui remplit deux conditions.
- (i) Pour tout A, Ã prolonge A : sur les points booléens, Ã = A.
- (ii) Pour A ∈ PSPACE, au moins une extension admissible se calcule en espace polynomial, en codant les éléments de S sur un nombre polynomial de bits.

Alors aucun argument qui 𝓔-ise ne démontre NP ⊄ P. La condition (ii) est remplie par toute convention sommatoire (R2) sur un semi-anneau dont les opérations se calculent en temps polynomial sur des éléments de taille polynomiale : extension multilinéaire sur un corps, extension tropicale, extension DNF dans une algèbre de Heyting finie.

**Preuve.** Soit A un langage PSPACE-complet et Ã une extension admissible calculable en espace polynomial. Alors NP^Ã ⊆ NP^PSPACE = PSPACE = P^A ⊆ P^Ã, la dernière inclusion venant de (i). Si l'argument 𝓔-isait, il donnerait NP^Ã ⊄ P^Ã. Contradiction. Pour une convention sommatoire, Ã(a) est une somme de 2^m termes calculables en temps polynomial, chacun utilisant une requête à A. On l'accumule en espace polynomial, d'où (ii). ∎

**Lecture.** C'est la moitié facile de Baker–Gill–Solovay, et celle d'Aaronson–Wigderson pour l'algébrisation, généralisée à toute convention sommatoire. `[Inférence]` Elle est sans doute implicite chez Aaronson et Wigderson, et dans l'approche axiomatique d'Impagliazzo, Kabanets et Kolokolova 2009. Son intérêt ici est son champ : *toute* lecture locale à valeurs dans un semi-anneau commutatif dont la convention d'oracle est une somme sur les points de l'oracle ne peut, seule, démontrer P ≠ NP. Cela vaut quel que soit le semi-anneau : anneau, max-plus, polytopes, Heyting.

**Ce que E laisse ouvert, nommé.** Pour satisfaire la condition 1 au sens fort, une lecture doit avoir une convention d'oracle **non sommatoire** : l'extension d'un oracle PSPACE ne se calcule pas en espace polynomial, ou elle n'est pas définie. Sinon, l'argument doit employer un ingrédient extérieur à la lecture, comme Williams emploie la hiérarchie en temps non déterministe. Je n'ai trouvé aucune lecture naturelle dont l'extension soit non sommatoire. `[Inférence]` Une extension qui code l'oracle dans un objet de taille doublement exponentielle, ou dans une limite non calculable, serait non sommatoire, mais je ne vois pas quel théorème fort s'y appliquerait.

## 4. Constructions

### K-N · La lecture par polytopes de Newton (proposition principale)

**Dictionnaire.**

| Objet du calcul | Image |
|---|---|
| Structure | 𝒫 : les polytopes à sommets entiers dans l'orthant ℝ^{2n}_{≥0}, plus ∅ ; P ⊕ Q = conv(P ∪ Q), P ⊗ Q = P + Q (somme de Minkowski), 0 = ∅, 1 = {0}. C'est un semi-anneau commutatif idempotent ; ⊗ distribue sur ⊕, et ⊗ est simplifiable (simplification de Rådström, P + R = Q + R ⟹ P = Q pour des convexes compacts, R non vide `[de mémoire]`) |
| Littéral x_i, x̄_i | le point e_i, le point e_{n+i} |
| Porte OU, porte ET | ⊕, ⊗ |
| Circuit C en forme normale négative | P_C, le polytope de Newton du polynôme qu'il calcule comme circuit arithmétique monotone |
| Point booléen x | le morphisme ev_x : 𝒫 → 𝔹, P ↦ [P ∩ F_x ≠ ∅], où F_x = {y : y_i = 0 pour tout littéral i faux en x} est une face de l'orthant |
| Calcul en temps polynomial, non uniforme | polytope donné par une expression ⊕/⊗ de taille polynomiale à partir des points unités (complexité tropicale) |
| Témoin w | un choix de faces : pour chaque j, la coordonnée w_j ou la coordonnée w̄_j est nulle (contrainte de complémentarité) |
| ∃w C(x, w) | P_C rencontre la réunion des 2^m faces F_{(x,w)}, réunion qui n'est pas convexe |
| P ≠ NP (non uniforme) | voir la proposition K-N2 |

**Lemme K-N1** `[démontré ici]`. ev_x est un morphisme de semi-anneaux, et C(x) = ev_x(P_C).

*Preuve.* La forme linéaire ℓ_x = Σ_{i faux} y_i est ≥ 0 sur l'orthant et nulle exactement sur F_x.
- Une combinaison convexe de points de P ∪ Q est dans F_x si et seulement si tous les points de poids non nul y sont. Donc conv(P ∪ Q) rencontre F_x si et seulement si P ou Q le rencontre.
- Comme ℓ_x(p + q) = ℓ_x(p) + ℓ_x(q), P + Q rencontre F_x si et seulement si P et Q le rencontrent tous deux.
- Pour les littéraux, ev_x(e_i) = 1 exactement quand le littéral i est vrai en x. On conclut par récurrence sur les portes. ∎

Contrôle sur 300 circuits aléatoires de forme normale négative, n = 4, par l'ensemble des exposants : l'équivalence tient partout (test 6).

**Propriétés.**
- *Garde ∃ exactement* : la lecture est idempotente (A3), et K-N1 donne la décision par un morphisme vers 𝔹.
- *Intensionnelle* : x₁ et x₁ ∨ (x₁ ∧ x₂) ont des polytopes différents ({e₁} et le segment [e₁, e₁ + e₂]), testé.
- *Opaque* : la fonction d'appui de P_C en un point réel dépend des monômes présents, non de quelques valeurs booléennes.
- *Elle échappe aux théorèmes B et C* : 𝒫 n'est ni une chaîne ni un treillis où ⊗ = ∧, et ⊗ y est simplifiable. Un mélange fidèle de N branches y existe sans 2^N éléments : on place les A_i(e) en N points en position convexe, et la fidélité se lit sur les sommets. Mais toute lecture *scalaire*, par une fonction d'appui dans une direction, retombe sous B′.

**Proposition K-N2** (traduction) `[démontrée pour les formules ; pour les circuits avec partage, de mémoire]`. Disons qu'un polytope P représente f si ev_x(P) = f(x) pour tout x.
- (⇐) Si f est représentée par un polytope de complexité d'extension polynomiale, à coefficients de taille polynomiale, alors f ∈ P/poly. En effet, décider P ∩ F_x ≠ ∅ est la faisabilité d'un programme linéaire de taille polynomiale (Khachiyan 1979 `[de mémoire]`).
- (⇒, formules) Si f a une formule de forme normale négative de taille s, alors P_C a une complexité d'extension O(s). Une réunion convexe s'écrit avec la formulation de Balas, dont la taille est la somme des tailles plus O(1) `[de mémoire]` ; une somme de Minkowski, avec la somme des tailles.
- (⇒, circuits) Pour les circuits avec partage, la borne linéaire viendrait des formulations de la programmation dynamique de Martin, Rardin et Campbell 1990 `[de mémoire, non vérifié]` ; le partage est l'endroit délicat.

D'où : NP ⊄ NC¹ si et seulement si tout polytope qui représente SAT (sous forme de formule) a une complexité d'extension superpolynomiale, à la taille des coefficients près.

**Théorème fort visé.** La complexité d'extension est le rang non négatif de la matrice d'écart (Yannakakis 1991). Il en existe des bornes exponentielles inconditionnelles : coupes, voyageur de commerce, corrélation (Fiorini, Massar, Pokutta, Tiwary et de Wolf 2012), polytope du couplage (Rothvoss 2014), 0/1-polytopes aléatoires (Rothvoss 2011) `[de mémoire]`.

**Ce qui coince, nommé.**
1. *La quantification « tout représentant ».* Les théorèmes connus bornent *un* polytope donné. Le polytope du couplage parfait a une complexité d'extension exponentielle alors que le couplage est dans P (Rothvoss). Une borne pour un représentant particulier ne sépare donc rien. Il manque un **lemme du représentant canonique** : un polytope qui représente f et dont la complexité d'extension minore celle de tout autre représentant. Sans lui, K-N2 est la tautologie de la loi 2 : la complexité minimale d'un représentant est la taille de formule, renommée.
2. *Où vit ∃.* Les projections sont gratuites pour la complexité d'extension. ∃ ne s'y écrit pas comme une projection, mais comme une contrainte de complémentarité y_{w_j} · y_{w̄_j} = 0 suivie d'une projection. P ≠ NP devient : *la complémentarité ne s'élimine pas à coût polynomial*. C'est la programmation disjonctive de Balas ; la difficulté des programmes linéaires avec complémentarité est classique `[de mémoire]`. Cette partie de la traduction est donc connue.
3. *La barrière.* La convention d'oracle naturelle est le polytope DNF de A, conv{χ_lit(x) : x ∈ A}, et la machine accède à l'optimisation linéaire sur ce polytope. Elle est sommatoire (max-plus), donc le théorème E s'applique : cette lecture seule ne peut pas démontrer P ≠ NP. Je l'appelle la moitié facile de la **barrière de tropicalisation**.

   Un trait la distingue de l'algébrisation : une seule requête à Ã décide si A rencontre un sous-cube donné. L'extension tropicale accorde donc ∃ sur l'oracle, là où l'extension algébrique accorde le comptage. `[Inférence]` L'autre moitié (un oracle B avec NP^B ⊄ P^{B̃}) devrait s'obtenir comme Σ₂ contre P^NP relativisés, mais ce n'est pas démontré ici.

   En revanche, une porte d'oracle n'a pas un petit polytope : un 0/1-polytope aléatoire demande une complexité d'extension exponentielle (Rothvoss 2011 `[de mémoire]`). Un argument qui borne la complexité d'extension porte par porte ne passe donc pas aux oracles. Au sens R0, la lecture ne relativise pas, comme le degré dans l'arithmétisation.

**Verdict sur les trois conditions.**

| Condition | Verdict |
|---|---|
| 2, garder ∃ | remplie exactement |
| 3, théorème fort | remplie en partie : la branche a des théorèmes inconditionnels, mais pour des polytopes donnés, pas pour « tout représentant » |
| 1, ne pas relativiser | remplie au sens R0, pas au sens R1, par le théorème E |

`[Inférence]` Les briques sont connues : circuits tropicaux (Jerrum–Snir 1982, Jukna 2016), programmation dynamique et formulations étendues (Martin–Rardin–Campbell 1990), Yannakakis 1991. Je n'ai pas vu au carnet l'assemblage « forme normale négative, morphismes ev_x sur les faces de l'orthant, ∃ comme complémentarité, barrière de tropicalisation ». Son antériorité est à chercher.

### K-H · La lecture de Heyting (idée étrange, négative)

**Dictionnaire.**
- Structure : une algèbre de Heyting H, par exemple les ouverts d'un espace topologique ou les parties héréditaires d'un cadre de Kripke.
- Portes : ET devient ∧, OU devient ∨, NON devient le pseudo-complément ¬a = a → 0.
- ∃ devient le sup sur les points booléens, et il est gardé exactement, car {0, 1} est une sous-algèbre booléenne.
- Lecture intensionnelle : x ∨ ¬x ≠ 1 en général (test 5, cadre en V).
- Théorèmes de la branche : complétude topologique de McKinsey et Tarski, complétude de Kripke, Glivenko (φ est une tautologie classique si et seulement si ¬¬φ est intuitionnistiquement valide). La validité intuitionniste propositionnelle est PSPACE-complète (Statman 1979) `[de mémoire]`. Comme les anneaux lisent #P, cette lecture lit au-delà de NP.

**Lemme K-H1** `[démontré ici]`. Sur un cadre de Kripke fini à K mondes, l'extension DNF d'un oracle se calcule avec une requête par monde, donc K requêtes. Cette extension est Ã(a) = ⋁_{x∈A} ⋀_i ℓ(x_i, a_i), avec ℓ(1, a) = a et ℓ(0, a) = ¬a.

*Preuve.* Au monde w, posons P_w = {i : w ∈ a_i} et N_w = {i : w ⊩ ¬a_i}. Ces deux ensembles sont disjoints. Un conjoint est forcé en w si et seulement si x_i = 1 ⟹ i ∈ P_w et x_i = 0 ⟹ i ∈ N_w. C'est possible seulement si P_w ∪ N_w = [m], et alors x = 1_{P_w} est le seul candidat. Le sup est forcé en w si et seulement si un conjoint l'est. ∎ Contrôle sur 300 oracles (test 5).

**Verdict.** La convention d'oracle naturelle de Heyting est transparente. La lecture relativise donc pour la même raison que les treillis (C2), malgré l'intensionnalité. La condition 1 échoue. `[Inférence]` Je ne connais pas d'extension opaque naturelle d'un oracle en logique intuitionniste. Le transfert de Glivenko, qui ramène le classique à l'intuitionniste par double négation, est extensionnel sur les éléments réguliers.

### K-W · Chevalley–Warning : quand le comptage voit l'existence (observation négative)

Le seul pont connu de « compter modulo p » vers « il existe » est le théorème de Chevalley et Warning `[de mémoire]` : si Σ d_i < n, le nombre de zéros communs sur 𝔽_q est divisible par p. Le second théorème de Warning ajoute que, s'il existe un zéro, il en existe au moins q^{n − Σ d_i}. C'est une forme de multiplicité, au sens de Stepanov : un témoin en force beaucoup.

**Observation K-W1** `[démontrée ici, à partir de Warning de mémoire]`.
- Si Σ d_i ≤ c·log n, le second théorème de Warning met la décision de ∃ dans RP. Un point tiré au hasard est un zéro avec une probabilité au moins q^{−c log n}, inverse polynomiale.
- Dans le régime Σ d_i < n, le compte modulo p ne sépare jamais N = 0 de N = p. Le pont ⊕ → ∃ n'y sert que si l'on connaît déjà un zéro, comme le zéro trivial d'un système homogène : on est alors dans TFNP, classe PPA_p (Papadimitriou 1994 ; Göös, Kamath, Sotiraki et Zampetakis 2019 `[de mémoire]`).
- Un tableau de Cook–Levin a autant d'équations que d'inconnues, d'où Σ d_i ≥ n : il est hors du régime.

`[Inférence]` On en tire une maxime, non démontrée en général : *toute multiplicité qui rend ∃ visible à un compte rend ∃ facile, ou total, dans son régime*. La multiplicité de Stepanov sert à majorer un nombre de points, pas à certifier une existence. Le geste de Riemann, copié tel quel, n'est donc pas l'objet manquant.

## 5. Conjecture et questions

**Conjecture G-B, la loi de l'excès ou de la transparence** `[Inférence]`. Toute lecture locale qui garde ∃ est dans l'un des trois cas suivants.
- (a) Elle est transparente, et relativise.
- (b) Elle lit trop : son extension naturelle d'un oracle accorde un quantificateur sur l'oracle. C'est le comptage pour les anneaux, ∃ pour max-plus et les polytopes, et pour Heyting un cas où la lecture des circuits lit PSPACE.
- (c) Sa convention d'oracle est non sommatoire.

Les cas (a) et (b) sont démontrés pour les semi-anneaux commutatifs (théorèmes A, C, E et lemmes K-N1, K-H1). Le cas (c) n'a aucun exemple connu de moi.

**Questions bien posées que la passe laisse.**
1. *Représentant canonique.* Pour f monotone, le polytope DNF conv{χ_x : x minterme} minore-t-il la complexité d'extension de tout représentant de f sans littéraux négatifs ? Si oui, Razborov (couplage parfait, circuits monotones) et Rothvoss (polytope du couplage) parleraient-ils du même objet ?
2. *Seconde moitié de la tropicalisation.* Existe-t-il un oracle B avec NP^B ⊄ P^{B̃}, où B̃ est l'optimisation linéaire sur le 0/1-polytope de B ?
3. *Sûreté tropicale non naïve.* Un protocole interactif peut-il, dans max-plus, tirer ses points hors d'une chaîne, par exemple dans des polytopes, et échapper à B′ sans devenir transparent ?
4. *Semi-anneaux non commutatifs.* Les énoncés A à E supposent ⊕ commutatif. Une lecture dans un monoïde non commutatif, des matrices max-plus ou un groupe, où ∃ ne serait pas une somme, n'est pas couverte.

## Limites

- **Cadre restreint.** Les théorèmes A à C portent sur des lectures à valeurs dans un semi-anneau commutatif, qui lisent ∃ par la somme sur les points booléens et l'épreuve par un mélange additif. Une lecture catégorique, topologique ou non commutative n'est pas couverte, pas plus qu'un argument qui n'emploie pas l'épreuve de somme. Le théorème E est plus général, mais il ne donne que la moitié facile de la barrière.
- **Simplicité.** Les preuves sont courtes, et plusieurs énoncés sont probablement connus : A (provenance, congruences de ℕ), C (Stone et Birkhoff), E (moitié facile d'Aaronson et Wigderson). Ce qui me semble nouveau est l'assemblage et la correction de la loi 3. B et T sont peut-être nouveaux sous cette forme, mais je n'ai pas cherché sur le web.
- **De mémoire.** Plusieurs énoncés ne sont pas vérifiés : la formulation de Balas ; la borne de Martin, Rardin et Campbell pour les circuits avec partage ; Rothvoss 2011 et 2014 ; Khachiyan ; Statman ; Chevalley–Warning ; PPA_p ; la simplification de Rådström. La direction (⇒, circuits) de K-N2 dépend de Martin, Rardin et Campbell, non vérifié. La direction (⇐) suppose des coefficients de taille polynomiale.
- **Scripts.** Ils éprouvent de petits cas ; ils ne démontrent rien. Le test 1 ne couvre que les congruences engendrées par une paire sur [0, 9]. Le test 4 ne couvre que le prouveur nul et la formule [x = x*].
- **Biais.** Je suis un modèle de la même famille que les agents de l'inventaire. J'ai reçu la question formulée par la direction, avec son vocabulaire (« garder ∃ », « relativiser »). Les définitions D2 à D7 sont mes choix ; un autre choix pourrait rendre la question plus facile ou plus dure.
- **Coût.** 21 appels d'outils, sans sous-agent ni recherche web. Tokens non mesurés.

## Pièces

Scripts et sortie, dans le bloc-notes de la session (non durable) : `/tmp/session` et `tests_gb.out`. Sorties utiles :

```
1. congruences de N engendrées par une paire (a,b), sur [0..9] : toutes de type (t,q)=(a,b-a) : True
2. chaîne à 5 éléments : grilles 2x2 où max(A(u),B(v)) est fidèle : 0 (attendu 0)
3. max-plus : la meilleure des deux tricheries coïncide sur au moins 1/2 - 1/|D| de D (2000 essais) : True
4. B^64, n=10 : détection mesurée 0.0629, borne k/2^n = 0.0625
4. B^64, n=12 : détection mesurée 0.0148, borne k/2^n = 0.0156
5. Heyting (cadre en V) : x ou non x différent de 1 pour un ouvert : True ; extension DNF = une requête par monde (300 oracles) : True
6. polytopes de Newton : f(x)=1 ssi une face de coordonnées est non vide (300 circuits) : True ; même fonction, supports différents : True
```

Bibliographie de la passe : [2026-12-11-passe-gb.csv](../../../memoire/bibliographie-a-integrer/2026-12-11-passe-gb.csv).

## Sources

Par le carnet : Arora–Impagliazzo–Vazirani 1992 et Fortnow 1994 (méthode de vérification locale) ; Aaronson–Wigderson 2009, Lund–Fortnow–Karloff–Nisan 1992, Shamir 1992 (IP = PSPACE) ; Alpöge 2026 (Riemann) ; Valiant–Vazirani 1986, Toda 1991 (rapport F) ; Baker–Gill–Solovay 1975.

De mémoire, non vérifiés : Green–Karvounarakis–Tannen 2007 ; Impagliazzo–Kabanets–Kolokolova 2009 ; Stone 1936 ; Birkhoff 1937 ; Rådström 1952 ; Balas 1979 ; Martin–Rardin–Campbell 1990 ; Yannakakis 1991 ; Fiorini–Massar–Pokutta–Tiwary–de Wolf 2012 ; Rothvoss 2011 et 2014 ; Khachiyan 1979 ; Jerrum–Snir 1982 ; Jukna 2016 ; Statman 1979 ; McKinsey–Tarski 1944 ; Glivenko 1929 ; Kripke 1965 ; Chevalley 1935 ; Warning 1935 ; Papadimitriou 1994 ; Göös–Kamath–Sotiraki–Zampetakis 2019 ; Kolokoltsov–Maslov 1997 (déquantification).
