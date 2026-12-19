---
aliases:
  - "Résolution · Faut-il de longues preuves pour voir qu'une matrice de grand rang ne passe pas par un goulot plus étroit ?"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams.md"
---

# Résolution · Faut-il de longues preuves pour voir qu'une matrice de grand rang ne passe pas par un goulot plus étroit ?

Statut — Résultat publié (Garlík, Gryaznov, Ren et Tzameret, STOC 2026, dont l'article dit présenter une version préliminaire ; actes non vus) / prépublication arXiv:2608.08760v1 du 9 août 2026, 101 pages. Lu en entier le 11 décembre 2026 dans arXiv:2608.08760v1 (texte extrait par Ghostscript, 6 988 lignes), par un lecteur (agent Claude Opus) ; PDF téléchargé avec l'accord de l'auteur du carnet (« Oui, télécharge-les »). Aucun contradicteur. Cette fiche sert à l'étape 0 du cadrage de T2.  
Relevé — 2026-12-11  
Mots-clés — principe du rang faible, WRank, principe du rang, principe des tiroirs faible, principe des tiroirs fonctionnel, oddtown, générateurs de complexité des preuves, générateur fonctionnel, itération de Goldreich–Goldwasser–Micali, PCR sur 𝔽₂, Sherali–Adams, pseudo-espérance, substitutions aléatoires généralisées, degré par colonnes, degré par lignes, codage algébrique, codage par couplage parfait, codage bamboo-tree, corps exprimé, corps de base, caractéristique 2, réductions algébriques de bas degré, programmes de branchement algébriques non commutatifs, bornes NC², théorie V⁰(p), Smolensky, AC⁰[p], arithmétique bornée  
Concepts — borne, transfert, meta  
Repasse — 2026-12-11, lecteur de l'étape 0 T2 (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Peut-on démontrer qu'aucune preuve courte ne montre qu'une matrice de grand rang n'est pas le produit d'une matrice haute et étroite par une matrice large et basse ?** Oui, pour deux systèmes de preuve précis. Sur le corps à deux éléments, le calcul polynomial avec résolution (PCR) demande une taille 2^{Ω(n)}, où n est la largeur du goulot, quel que soit le nombre m de lignes. Sherali–Adams demande aussi une taille 2^{Ω(n)} pour un codage en clauses. Ces bornes valent pour toute matrice A à coefficients 0 ou 1.

**Que démontrent Garlík, Gryaznov, Ren et Tzameret ?** Quatre choses.
- Trois codages du principe du rang faible sont difficiles pour PCR sur 𝔽₂ : algébrique, par couplage parfait (pour A = I seulement) et « bamboo-tree ». Le produit XY donne donc un générateur d'étirement presque quadratique (2mn bits vers m² bits), et l'itération donne un générateur fonctionnel. C'était un problème ouvert d'Alekhnovich et coauteurs 2004 et de Razborov 2015.
- Une variante du codage bamboo-tree est un générateur pour Sherali–Adams, alors que le principe des tiroirs y est facile en taille.
- PCR sur 𝔽₂ ne prouve brièvement aucune borne inférieure de circuits booléens. Plus généralement, un système algébrique clos par réductions de bas degré qui ne prouve pas le principe du rang faible ne prouve aucune borne de circuits, y compris contre NC².
- Pour p premier impair, la théorie V⁰(p) augmentée de l'axiome WRank_p prouve la borne de Smolensky : MOD₂ n'est pas calculé par les circuits AC⁰[p].

**Qu'est-ce que l'article ne donne pas ?** Aucune borne de taille pour le principe du rang quand le produit XY est calculé sur 𝔽_p impair ou sur ℚ. Rien contre AC⁰[p]-Frege ni contre les sommes de carrés : les auteurs les proposent comme cibles. Aucune borne de degré propre sur un corps quelconque : ils renvoient au principe des tiroirs. Aucun lien avec un principe du rang tensoriel, que le texte ne mentionne pas.

## En mots simples

Le principe des tiroirs dit qu'on ne loge pas m pigeons dans n trous, un par trou, si m > n. Le principe du rang faible en est la version algébrique : une matrice A de taille m×m et de rang au moins n + 1 ne s'écrit pas XY avec X de taille m×n et Y de taille n×m. Quand les lignes de X sont des vecteurs unités, on retombe sur les pigeons.

Pour montrer qu'une réfutation est longue, les auteurs reprennent un geste classique, le tamis aléatoire.
- On prend une preuve courte supposée et on la passe au hasard dans un tamis : chaque colonne de la matrice est gardée, remplie de uns ou remplie de zéros.
- Les termes qui touchent beaucoup de colonnes meurent presque sûrement, et l'instance restante est encore un principe du rang, plus petit.
- Le hasard ne doit pas changer la nature du problème : sur le corps à deux éléments, un nombre pair de colonnes de uns ne change aucun produit.
- On remplace enfin Y par le transposé de X multiplié par A.
- Ce qui reste est une petite preuve, de faible degré, d'un principe des tiroirs, et ces preuves-là sont connues pour ne pas exister.

Le gain est réel, car le principe des tiroirs, lui, n'a aucune borne de taille connue quand les pigeons sont arbitrairement nombreux. Le rang emprunte au principe des tiroirs sa borne de degré, mais il obtient seul ses bornes de taille.

Dans la métaphore de Floki, le principe du rang est un récif plus large que celui des tiroirs. Les bateaux moyens (PCR sur 𝔽₂, Sherali–Adams) s'y échouent, alors qu'ils contournent celui des tiroirs. Un bateau plus fort, AC⁰[p]-Frege, n'a pas encore été essayé dessus.

## Ce qui a débloqué

- **Familles** — réduction, probabilités
- **Sphère de départ** — logique et preuve (complexité des preuves : principe des tiroirs faible, générateurs de complexité des preuves, PCR et Sherali–Adams)
- **Transformation** — remplacer « m pigeons n'entrent pas dans n trous » par « une matrice de rang supérieur à n ne s'écrit pas XY avec un goulot de largeur n », puis ramener toute preuve courte du second énoncé, par substitutions aléatoires et par la substitution Y := XᵀA, à une preuve de faible degré du premier
- **Sphère d’accueil** — algèbre (algèbre linéaire sur 𝔽₂ : rang, produit de matrices, matrices de rang plein), probabilités (substitutions aléatoires généralisées, bornes de Chernoff)
- **Outil** — une substitution aléatoire qui envoie chaque variable sur 0, 1 ou une variable fraîche, éventuellement niée, et qui fait d'une réfutation de petite taille une réfutation de petit degré « relâché » d'une instance plus petite du même principe — ancrage : « On prend une preuve courte supposée et on la passe au hasard dans un tamis : chaque colonne de la matrice est gardée, remplie de uns ou remplie de zéros. »
- **Hypothèse qui rend l’outil applicable** — le principe est auto-réductible sous la substitution : en caractéristique 2, les colonnes fixées à 1 s'annulent si leur nombre est pair, et les variables d'extension, qui calculent des sommes partielles modulo 2, se substituent linéairement — ancrage : « Le hasard ne doit pas changer la nature du problème : sur le corps à deux éléments, un nombre pair de colonnes de uns ne change aucun produit. »
- **Forme d’obstacle levé** — pour le principe des tiroirs avec arbitrairement plus de pigeons que de trous, les techniques de taille fondées sur le degré s'effondrent au-delà de n² pigeons, et il n'existe pas d'expanseur bipartite aux bons paramètres ; le principe du rang permet d'éviter les expanseurs — ancrage : « le principe des tiroirs, lui, n'a aucune borne de taille connue quand les pigeons sont arbitrairement nombreux »
- **Ce que l’outil ne donne pas** — une borne quand le produit est calculé sur 𝔽_p impair ou sur ℚ ; une borne pour un système qui simule le rang, comme NC²-Frege, où le principe a des preuves de taille polynomiale ; une borne contre AC⁰[p]-Frege ou les sommes de carrés ; la borne de couplage parfait sur 𝔽₂ pour A quelconque, annoncée mais non rédigée
- **Rapport aux barrières** — relativisation : non analysé (absente du texte) ; preuves naturelles : non analysé (absente du texte ; Pich et Santhanam 2019 n'est pas cité) ; algébrisation : non analysé (absente du texte)

## Définitions exactes

Notations : J_{k,ℓ} est la matrice k×ℓ de uns ; m > n partout.

- **WRank** (§ 1). Pour X et Y symboliques de tailles m×n et n×m, et pour toute matrice scalaire A de rang au moins n + 1, l'équation XY = A est insatisfaisable, avec m « arbitrairement plus grand » que n. Le principe du rang (fort) est le cas m = n + 1. Toutes les bornes sont exprimées en n et sont indépendantes de m.
- **Codage algébrique Rank^m_n(A)** (équation 8). Sur un corps F, 2mn variables x_{i,k} et y_{k,j}, et les m² équations de degré 2 A_{i,j} − Σ_{k∈[n]} x_{i,k}y_{k,j}, pour i, j ∈ [m]. Les axiomes booléens ne font pas partie de la définition, mais PCR les ajoute (définition 4.5). On note Rank^m_n pour A = I_m.
- **Oddtown OT^m_n(A)** (équation 9). C'est le cas Y = Xᵀ, avec A symétrique : A_{i,j} − Σ_k x_{i,k}x_{j,k} pour i ≤ j.
- **Codage par couplage parfait PMRank^m_n(A)** (définition 5.8). C'est une CNF. Chaque équation dit qu'il existe un couplage parfait des monômes x_{i,k}y_{k,j} qui valent 1. Quand A_{i,j} = 1, on ajoute un point supplémentaire n + 1, pour que l'ensemble couplé soit de taille paire. Variables d'extension z_{i,j,{k,ℓ}} (si A_{i,j} = 0) ou w_{i,j,{k,ℓ}} sur les paires de [n + 1] (si A_{i,j} = 1). Clauses (10)–(13) et (14)–(21). La borne sur 𝔽₂ n'est rédigée que pour A = I, par la version oddtown PMOT^m_n (définition 5.9).
- **Codage bamboo-tree BTRank^m_n(A)** (définition 5.19). Variables d'entrée x_{i,k} et y_{k,j}, variables d'extension z_{i,j,k} et u_{i,j,k}. Les axiomes sont les suivants :
  - z_{i,j,k} = x_{i,k}y_{k,j} (« Binary AND », trois clauses) ;
  - u_{i,j,1} = z_{i,j,1} ;
  - u_{i,j,k} = u_{i,j,k−1} ⊕ z_{i,j,k} pour k = 2, …, n (quatre clauses) ;
  - la clause u_{i,j,n} si A_{i,j} = 1, et ¬u_{i,j,n} si A_{i,j} = 0.

  Les u forment pour chaque (i, j) un arbre binaire totalement déséquilibré, le « bambou ». Ce codage correspond à un circuit au sens d'Alekhnovich et coauteurs 2004 et de Razborov 2015 : c'est celui qui sert pour les formules de bornes de circuits.
- **Variante BT•Rank^m_n(A)** (définition 6.1), utilisée pour Sherali–Adams. Elle n'a pas de variables z : u_{i,j,1} = x_{i,1}y_{1,j} et u_{i,j,k} = u_{i,j,k−1} ⊕ x_{i,k}y_{k,j} (six clauses). La forme restreinte BT•Rank′ ajoute une ligne et une colonne m + 1 de uns à A (équation 35), ce qui force une somme 1 sur chaque ligne de X et chaque colonne de Y.
- **Condition sur A.** Le principe affirme l'insatisfaisabilité pour rang A > n. Les bornes inférieures sont énoncées pour toute A ∈ {0,1}^{m×m} (vides si la formule est satisfaisable), ce qui fait du produit XY un générateur : aucun point A n'a de preuve courte de non-appartenance à l'image.
- **WRank_p** (§ 9.2.1). C'est un axiome de la théorie à deux sortes : pour A ∈ 𝔽_p^{2n×n} et B ∈ 𝔽_p^{n×2n} codées par des chaînes, il existe x, y ∈ [2n] tels que Σ_{z∈[n]} a_{x,z}b_{z,y} ≢ δ_{x,y} (mod p). Ici m = 2n et le second membre est l'identité. Les auteurs notent que V⁰(p) + WRank_p prouve la version 1 + ε pour toute constante ε > 0.
- **Corps de base et corps exprimé** (§ 2.1). Le premier est celui du système de preuve, le second celui où le produit XY est calculé. Les auteurs jugent le cas 𝔽₂/𝔽₂ le plus naturel et le plus difficile.

## Les énoncés

Sauf mention contraire, « refutation » s'entend dans PCR sur 𝔽₂ avec lignes multilinéaires, et la taille compte les monômes distincts.

- **Théorème 5.7 (codage algébrique).** Pour m > n ≥ 2 et A ∈ {0,1}^{m×m}, toute réfutation de Rank^m_n(A) a une taille au moins (3/2)^{(n−1)/12}(1 − e^{−(n−1)/24}) = 2^{Θ(n)}.
- **Lemme 5.3 (degré par colonnes).** Pour m > n > 0 et A booléenne, toute réfutation de Rank^m_n(A) a un terme qui mentionne au moins n/2 + 1 colonnes.
- **Théorème 5.10 (couplage parfait, A = I).** Pour m > n ≥ 15, avec 5 | n et n/5 impair, toute réfutation de PMOT^m_n, donc de PMRank^m_n(I_m), a une taille au moins (10/9)^{n/20}.
- **Théorème 5.18 (couplage parfait, autres systèmes).** Pour toute A booléenne, PMRank^m_n(A) demande une taille 2^{Ω(n)} dans PCR sur un corps de caractéristique différente de 2 et dans les sommes de carrés. Il demande 2^{n^{Ω(1)}} dans AC⁰-Frege. La raison est une réduction au principe du couplage parfait Count²_n (lemme 5.17, avec X := J et Y := J) : la difficulté vient alors du codage.
- **Théorème 5.20 (bamboo-tree).** Pour m > n ≥ 16, 8 | n et A ∈ {0,1}^{m×m}, toute réfutation de BTRank^m_n(A) a une taille au moins 2^{(log₂ e/512)·n − 2}. La constante est reconstruite d'une formule abîmée, de façon cohérente avec le calcul de la preuve.
- **Théorème 5.44 (algébrique itéré).** Pour κ > 0, m > n ≥ 16 + 192(κ + 2) et 192(κ + 2) | n − 16, toute réfutation de IRank^m_n(A, κ, Σ) a une taille 2^{Ω(√(n/κ))}. Les matrices A^{(π)} y sont indexées par un arbre q-aire de profondeur κ ; leurs coefficients sont des constantes ou des variables de X^{(π′)} avec |π′| > |π|.
- **Théorème 5.51 (bamboo-tree itéré).** Les hypothèses sont N = 8n + 8, m = 16(N + 2), κ ≤ n^α avec α < 1, et G un expanseur sans perte de paramètres (n^δ, d), de degrés à gauche entre 50 log n et 150 log n, avec δ > 4α. Alors toute réfutation de ψ_{P(H(G))}(A, κ) a une taille 2^{Ω((n^δ/κ)^{1/3})}. Ici m = O(n) et Y est creuse, portée par G.
- **Théorèmes 2.1 et 2.4.** Les deux codages, algébrique et bamboo-tree, sont des générateurs d'étirement 2nm → m², et leurs itérés sont des générateurs fonctionnels d'étirement 2^{n^{Ω(1)}}.
- **Lemme 6.4 et théorème 6.11 (Sherali–Adams).** Pour m > n et A ∈ {0,1}^{m×m}, toute réfutation Sherali–Adams de BT•Rank′^m_n(A) a un degré par lignes au moins n − 1. Pour m > n ≥ 20 avec 16 | n − 4, toute réfutation Sherali–Adams de BT•Rank^m_n(A) a une taille au moins (√(8/7))^{(n−4)/8 − 1}.
- **Théorème 7.1 (amplification).** Pour m > 2n et d = O(ε^{−1} log(m/n)), il existe une réduction algébrique de degré d de Rank^{(1+ε)n}_n vers Rank^m_n. Les constructions par blocs (théorèmes 7.2 et 7.3) n'utilisent aucune propriété du corps.
- **Lemme 7.4.** Si A est de rang r > n, il existe une réduction de degré 1 de BT•Rank^m_n(I_m) vers BT•Rank^m_n(A). Les identités sont écrites en caractéristique 2.
- **Théorème 8.2 et corollaire 8.4 (nécessité).** Sur un corps F, il existe une réduction de degré 2 de Rank^N_r vers les équations « f n'a pas de programme de branchement non commutatif de largeur r », avec N = nᵈ. Pour toute f à n variables, si sa complexité de circuit dépasse s = O(nr²), il existe une réduction algébrique de degré O(n²) de Rank^{2r}_r vers lb(f, s).
- **Remarque 8.5.** Le circuit Coeff est dans NC². On obtient donc aussi une réduction de degré O(n²) de Rank^{2r}_r vers les bornes contre NC², avec s = poly(n, r). Tout système clos par réductions de bas degré qui ne prouve pas le principe du rang ne prouve donc aucune borne contre NC².
- **Théorème 8.7.** Toute réfutation de ncABP(f, r⃗) a une taille 2^{Ω(√(r/d))}.
- **Théorème 8.9.** Il existe α > 0 tel que, pour n assez grand, s ≥ n⁵ et toute f, toute réfutation de lb^⊕(f, s) a une taille 2^{Ω((s^{α/5}/n)^{1/3})}. Les circuits sont dans la base ¬, ∧, ∨, ⊕.
- **Théorème 9.12 (suffisance).** Dans V⁰(p) + WRank_p, à d fixé : soit n ∈ Log, s = 2^{n^{1/2d}/(20p)} et C une chaîne qui code un circuit AC⁰[p] de profondeur d et de taille s ; alors il existe x ∈ {0,1}ⁿ tel que Eval_d(C, x) ≠ MOD₂(x). L'énoncé informel (théorème 2.9) dit « pour tout premier p > 2 » et une taille 2^{o(n^{1/(2d)})}.

## Comment la preuve marche

**Bornes PCR sur 𝔽₂, codage algébrique** (§ 5.1).
1. *Degré.* La substitution τ(x_{i,k}) = (AP)_{i,k} et τ(y_{k,j}) = p_{j,k} envoie chaque colonne k sur le trou k. L'axiome (i, j) devient une combinaison de degré 2 des axiomes de trous et de l'axiome du pigeon j. Une réfutation de degré par colonnes d devient une réfutation de FPHP^m_n dont chaque terme mentionne au plus d trous. Or Razborov 1998 impose au moins n/2 + 1 trous, sur tout corps et même modulo les axiomes de trous et de fonctionnalité (théorème 4.10).
2. *Taille.* La substitution σ (définition 5.4) tire chaque colonne k < n dans {∗, 1, 0} avec probabilité 1/3. La dernière colonne fixe à 0 la parité du nombre de colonnes de uns. Un terme qui mentionne K colonnes survit avec probabilité au plus (2/3)^{|K|}, et l'instance restante est Rank^m_{ñ}(A) avec ñ ≥ (n − 1)/6 avec forte probabilité. La borne de l'union conclut.

**Codage par couplage parfait** (§ 5.2). On substitue d'abord Y := Xᵀ. Puis une restriction ρ attribue à chaque ligne l'un des cinq types donnés par la matrice B de l'équation (31) : un bloc laissé libre, un bloc de uns, des blocs nuls. Un terme qui mentionne I lignes survit avec probabilité au plus (9/10)^{|I|/2}. Une substitution σ remplace ensuite la dernière colonne de chaque bloc par une colonne de uns. Elle inverse les parités et rend une instance PMOT^{m̃}_{n/5−1}. On conclut par une réduction de FPHP de degré par lignes n/2 + 1 (lemme 5.16).

**Codage bamboo-tree** (§ 5.3).
1. *Une première substitution ρ* (définition 5.21, 4m bits aléatoires) comprime chaque ligne de X et chaque colonne de Y de n à (n − 4)/4 colonnes, par blocs décalés. Un terme dont les u mentionnent I lignes « gauches » survit avec probabilité au plus (3/4)^{|I|} (lemme 5.23).
2. *Une seconde substitution σ* (définition 5.25) garde (n − 1)/2 colonnes tirées au hasard et fixe les autres à des bits aléatoires. Les u reçoivent les parités préfixes o_k. Un terme qui mentionne K colonnes survit avec probabilité au plus exp(−|K|/16) + 2^{−|K|/4} (lemme 5.27).
3. *Le degré relâché* additionne le nombre de lignes gauches mentionnées par les u et le nombre de colonnes mentionnées par x, y et z. Les auteurs le jugent proche de la limite de ce qu'une auto-réduction aléatoire peut faire baisser.
4. *La substitution finale* est τ(y) = XᵀA, τ(z) = τ(x)τ(y) et τ(u_{i,j,k}) = Σ_{ℓ≤k} τ(z_{i,j,ℓ}). Modulo les axiomes de trous, τ(u) vaut b + A_{i,j}Σ_{ℓ≤k} x_{i,ℓ}. Elle donne une réfutation de FPHP^m_{ñ} de degré au plus 2d + 3 < ñ/2, ce qui contredit Razborov 1998.

**Itération** (§ 5.4). On suit le schéma en arbre de Goldreich, Goldwasser et Micali 1986, déjà employé par Razborov 2015. Deux substitutions font baisser le degré par lignes puis le degré par colonnes. La réduction τ(X^{(π)}) = A^{(π)}X ramène tout à une seule copie Rank^m_n(I_m), en multipliant le degré par au plus κ + 2. Dans le codage bamboo-tree, Y est portée par un expanseur, et Mikša et Nordström 2024 donnent le degré de FPHP(G). Les étoiles de variables z sont contractées vers leur centre (définition 5.62).

**Sherali–Adams** (§ 6).
1. *La pseudo-espérance.* Pour I, J ⊆ [m] avec |I| + |J| ≤ n − 2, la loi D_{I,J} est uniforme sur les couples de matrices de rang plein M ∈ {0,1}^{(I∪{m+1})×[n]} et N ∈ {0,1}^{[n]×(J∪{m+1})} tels que MN = Ã_{I∪{m+1},J∪{m+1}}, avec la ligne m + 1 de M et la colonne m + 1 de N égales à 1. Les u reçoivent les produits scalaires partiels modulo 2. Pour un terme t de lignes (I, J), on pose R(t) = Pr[ρ_{I,J}(t) = 1], puis on étend par linéarité. R(1) = 1, R ≥ 0 sur les termes, et R s'annule sur axiome × terme, parce que chaque couple tiré satisfait les axiomes.
2. *La cohérence des marges* (lemme 6.7). Pour ajouter une colonne j₀, on tire v avec Mv = Ã_{I∪{m+1},j₀} et [N v] de rang plein. Le nombre de choix, 2^{n−|I|−1} − ν avec ν ≤ 2^{|J|+1}, ne dépend pas de (M, N). La loi obtenue est donc D_{I,J∪{j₀}}.
3. *L'incompatibilité avec les tiroirs.* La famille utilisée contre FPHP (Dantchev, Martin et Rhodes 2009) est uniforme sur les couplages partiels des pigeons de I. Si l'on prend ici toutes les affectations qui respectent les axiomes de A_{I,J}, la condition de marges échoue. Les auteurs imposent donc en plus l'indépendance linéaire des lignes de X d'indices I et des colonnes de Y d'indices J. Ces affectations violent les axiomes de FPHP, même dans le cas oddtown A = I_m, Y = Xᵀ : une ligne de rang plein n'est pas un vecteur unité.
4. *De la taille au degré.* La substitution ρ de la définition 6.8 (matrices D et E de taille 4×8, bits α_i et β_j) tue un terme de lignes (I, J) avec probabilité au moins 1 − (√(7/8))^{|I|+|J|}. Elle rend une instance BT•Rank′ avec ñ = (n − 4)/8, sans augmenter le degré par lignes.

**Nécessité** (§ 8). Le chemin passe par la caractérisation de Nisan 1991 : la taille d'un programme de branchement non commutatif est donnée par des rangs de matrices. Le programme « brute force » M^{bf} se factorise par XY, et une somme télescopique écrit chaque équation comme combinaison des entrées de XY − I (théorème 8.2). Le circuit qui évalue les coefficients est en NC², ce qui donne la remarque 8.5.

**Suffisance** (§ 9). La preuve de Smolensky est réécrite pour que le principe du rang ne serve qu'une fois.
1. *Le pas de dimension.* La matrice A[x, m] = m(x) évalue les monômes de degré au plus n/2 + 0,1√n. La matrice B(P) reconstruit les coefficients ; elle utilise ((p + 1)/2)ⁿ = 2^{−n} dans 𝔽_p. Si |S| ≥ 0,999·2ⁿ, le principe du rang donne une entrée où AB ≠ I, donc un point où P(z) ≠ Π zᵢ (affirmations 9.3 et 9.4).
2. *Le recollement.* L'approximation de Razborov et Smolensky est rendue déterministe par un code correcteur, une concaténation de Reed–Muller et de Hadamard dont la correction est prouvée dans V⁰(p) (théorème 9.9). Les L polynômes sont mis en blocs diagonaux, et les entrées fautives sont corrigées en agrandissant la dimension intermédiaire de K = |Bad| ≤ 0,001N.
3. *Le changement de base* x ↦ 1 − 2x et son inverse (p − 1)/2·(x − 1) supposent 2 inversible.

## La caractéristique 2 : où elle sert, ce qui se transporte

**Où la preuve se sert de 𝔽₂**, d'après le texte :
1. Dans σ (lemme 5.6), chaque colonne de uns ajoute 1 à chaque produit scalaire. Le nombre de ces colonnes est forcé pair pour qu'il s'annule. Le même geste revient dans le lemme 5.37 : les blocs (1, 1) contribuent ñ·1 = 0 par le choix de n, et les matrices D et E ont un nombre impair de couples (∗, ∗).
2. Le codage bamboo-tree calcule des sommes partielles modulo 2. τ(u) = Σ τ(z) n'est une substitution linéaire que parce que l'addition de 𝔽₂ est le OU exclusif. Les identités du lemme 7.4 sont écrites en caractéristique 2.
3. Dans le codage par couplage parfait, la parité sert à inverser les équations (lemme 5.15). Les auteurs soulignent que le couplage parfait est facile pour PCR sur 𝔽₂ : la difficulté ne vient donc pas du codage.
4. Le lemme 5.3 utilise A_{i,j} = −A_{i,j} sur 𝔽₂ pour un signe.

**Ce que disent les auteurs sur les autres corps.**
- Pour le principe du rang fort (m = n + 1, et même m ≤ n²), on a des bornes de taille PCR sur tout corps, par réduction au principe des tiroirs et compromis taille–degré.
- Quand le corps exprimé est 𝔽_p avec p ≠ 2, les systèmes linéaires ne sont plus booléens. Il faut alors coder les éléments du corps, ce qui rend la borne « formally easier but conceptually less meaningful », parce que la difficulté viendrait du codage (§ 2.1).
- 𝔽₂ est d'ordinaire, selon eux, le cas le plus difficile pour les systèmes algébriques et semi-algébriques, par exemple pour le Nullstellensatz (§ 2.1).
- Le théorème 5.18 en est l'illustration : en caractéristique impaire, le codage par couplage parfait est difficile, mais à cause du principe du couplage.

**Ce qu'ils ne disent pas.** Ils n'énoncent aucune borne, et n'affirment rien sur le transport, pour Rank^m_n(A) avec un corps exprimé 𝔽_p ou ℚ, ni pour BTRank dans PCR sur 𝔽_p. Leurs « Future directions » ne posent pas cette question explicitement.

`[Inférence du lecteur]` Le pas de degré (lemme 5.3) semble indépendant du corps pour A booléenne : la dérivation de l'axiome (i, j) s'écrit avec des signes, et la borne de Razborov 1998 vaut sur tout corps. Le pas de taille, lui, dépend de la parité. Sur 𝔽_p, on pourrait corriger le nombre de colonnes de uns modulo p avec p − 1 colonnes fixées à la fin. Sur ℚ, ce nombre devrait être nul, et σ ne tuerait plus les littéraux niés. Cette piste reste à vérifier. Et elle ne concerne que le principe à variables booléennes : la preuve de Smolensky emploie WRank_p avec des coefficients quelconques de 𝔽_p, par exemple ((p + 1)/2)ⁿ.

## Ce que les auteurs laissent ouvert

- Le principe du rang comme famille de tautologies pour les systèmes où le principe des tiroirs est facile, ou sans générateur connu. L'instance XY = I est le premier pas, puis XY = A pour tout A de rang > n, puis l'itération (§ 3).
- Des théories d'arithmétique bornée fondées sur WRank, au-delà de V⁰(p) + WRank_p. Les auteurs conjecturent que beaucoup de résultats de combinatoire s'y formalisent.
- Le principe du rang comme candidat pour des bornes contre AC⁰[p]-Frege, où aucune borne n'est connue, et contre les sommes de carrés. La raison donnée est que NC² capturerait la complexité de l'algèbre linéaire.
- L'extension de la méthode Sherali–Adams aux sommes de carrés, jugée plausible et non tentée.
- La borne de couplage parfait sur 𝔽₂ pour A quelconque, annoncée faisable et non rédigée.
- Le rapport entre principe du rang faible et principe du rang fort, donc avec les identités matricielles difficiles, n'est pas entièrement compris, selon les auteurs.
- La conjecture que Frege n'a pas de preuves de taille polynomiale de WRank. La meilleure borne supérieure connue est NC²-Frege, via le lemme 7.4, Soltys et Cook 2004, et Hrubeš et Tzameret 2015.

## Ce que cela donne pour la route des preuves

`[Inférence du lecteur]`
- **La question (b) du cadrage n'est pas une lecture.** L'article ne traite pas la caractéristique impaire du corps exprimé, et il la juge moins significative. Or c'est elle que demande le théorème 9.12. Deux formulations doivent être séparées avant tout cycle :
  - (b1) le codage CNF, toujours sur 𝔽₂, réfuté dans PCR sur 𝔽_p. La difficulté y viendrait probablement des chaînes de parité, comme pour le couplage parfait (théorème 5.18) ;
  - (b2) le principe sur 𝔽_p lui-même, avec codage des éléments de 𝔽_p. C'est celui qui sert à la borne de Smolensky.
- **Le cadrage avait vu juste sur le mécanisme, à corriger sur l'héritage.** La substitution par une affectation des pigeons est bien le moteur des bornes de degré : X := AP et Y := Pᵀ, ou Y := XᵀA. Mais les bornes de taille ne sont pas héritées du principe des tiroirs, qui n'en a aucune dans ce régime. Elles viennent de l'auto-réductibilité du rang sous les substitutions aléatoires.
- **Les matrices non diagonales servent bien pour Sherali–Adams.** La pseudo-espérance utilise des lignes de rang plein, pas des vecteurs unités : c'est la sortie du principe des tiroirs que le cadrage pressentait.
- **Le pont vers AC⁰[p]-Frege est conditionnel et non démontré.** Si AC⁰[p]-Frege prouvait brièvement les traductions de WRank_p, on attendrait, par la correspondance de Cook et Nguyen entre V⁰(p) et AC⁰[p]-Frege, de courtes preuves des bornes de Smolensky. Les auteurs ne l'énoncent pas sous cette forme. Ils disent seulement que le principe est un candidat naturel.
- **Pour nos familles**, Tseitin et les Mycielski en caractéristique impaire : le principe du rang n'apporte pas d'outil direct de degré, puisque son degré se lit dans le principe des tiroirs. Il apporte le patron « auto-réduction aléatoire, puis réduction à un principe dont le degré est connu ».

## Travaux antérieurs employés

Cités d'après l'article `[non lus]`, sauf mention.
- Razborov 1998 : borne de degré de FPHP sur tout corps ; pièce maîtresse de toutes les bornes PCR.
- Razborov 2015 et Alekhnovich, Ben-Sasson, Razborov et Wigderson 2004 : générateurs, codages en circuit, itération ; ils posent le problème ouvert résolu ici.
- Krajíček 2009 : générateur fondé sur le principe des tiroirs, et premier usage implicite du principe du rang.
- Krajíček 2004 : itérabilité.
- Goldreich, Goldwasser et Micali 1986 : schéma d'itération en arbre.
- Soltys et Cook 2004, et Soltys et Urquhart 2004 : identités matricielles et réduction du principe des tiroirs à ces identités.
- Galesi, Grochow, Pitassi et She 2023 : principe du rang pour A = I, bornes de degré PC.
- Hrubeš et Tzameret 2015, et Tzameret et Cook 2021 : algèbre linéaire dans NC²-Frege et dans VNC².
- Bonet, Buss et Pitassi 1995 : candidats d'algèbre linéaire difficiles pour Frege.
- Dantchev, Martin et Rhodes 2009 : degré Sherali–Adams de FPHP.
- Mikša et Nordström 2024 : degré PC de FPHP(G) sur expanseurs.
- Buss, Grigoriev, Impagliazzo et Pitassi 2001 ; Clegg, Edmonds et Impagliazzo 1996 ; Impagliazzo, Pudlák et Sgall 1999 : Count² hors caractéristique 2, et compromis taille–degré.
- Grigoriev 2001, Schoenebeck 2008 et Atserias et Hakoniemi 2019 : sommes de carrés.
- Krajíček 1995 : AC⁰-Frege.
- de Rezende, Göös, Nordström, Pitassi, Robere et Sokolov 2021 : réductions algébriques de bas degré.
- Nisan 1991 : rang et programmes non commutatifs.
- Smolensky 1987 et Razborov 1987 : bornes AC⁰[p] ; fiche du carnet `[lu par manuels]`.
- Müller et Pich 2020 : formalisation antérieure dans APC₁.
- Cook et Nguyen 2010 : théories V⁰(p).
- Razborov 1995 : métamathématique de Razborov–Smolensky laissée ouverte.
- Pitassi, Rossman, Servedio et Tan 2016, et Håstad 2021 : substitutions aléatoires non booléennes.
- Raz 2004, et de Rezende, Nordström, Risse et Sokolov 2025 : principe des tiroirs faible en résolution.
- Maciel, Pitassi et Woods 2002 : principe des tiroirs faible dans Res(log n).
- Khaniki 2022 et Sokolov 2022 : autres générateurs.
- Andrews et Forbes 2022 : {det X = 0, XY = I} dans IPS.
- Austrin et Risse 2023 : bornes de circuits difficiles pour les sommes de carrés.

## Ce que le carnet savait déjà

Requêtes tapées le 11 décembre 2026.
- **Par le sens**, avec `mots_sens.py -k 10` :
  - « principe du rang faible : une matrice de grand rang ne s'écrit pas comme produit XY avec un rang intermédiaire plus petit, bornes de taille en calcul polynomial sur F2 ». Rang 1 : le [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|cadrage T2]]. Puis VP–VNP par la géométrie métrique, la fiche 16, le blocage n^{2/3} de la route 3-SAT, la famille 135, la [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|fiche de Lu, Santhanam et Tzameret]], les schémas à produit de clauses et le [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|blocage du 6 décembre]].
  - « générateur de complexité des preuves difficile pour le calcul polynomial sur le corps à deux éléments, restrictions aléatoires, principe des tiroirs fonctionnel ». Rang 1 : le cadrage T2. Puis la [parité hors de AC⁰[p]](2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md), IP = PSPACE, la fiche 10, la fiche 03, la [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|fiche des formules itérées]], la famille 112, la clique monotone, le lemme de commutation et la section T2 du blocage du 6 décembre.
  - « Sherali-Adams pseudo-espérance distribution sur des matrices de rang plein, principe des tiroirs facile en taille ». Le cadrage T2, la fiche 16, les problèmes à promesse, le critère faux à la seule longueur, Hirahara 2018, la famille 239, le concept « limite de méthode », le cadrage T1 et la fiche des formules itérées. Aucune pseudo-espérance de rang.
  - « borne de Smolensky formalisée en arithmétique bornée, théorie V0(p), caractéristique impaire, AC0[p] ». La partie multilinéaire, Stepanov–Bombieri, le pont vers Tseitin, la famille 005, la fiche des formules itérées, la fiche 12 et le dépôt khanukov. Aucune formalisation de Smolensky.
- **Par les mots**, avec `rg -il` sur `fiches/` :
  - « rang faible|weak rank|principe du rang » : le cadrage T2, la fiche de Lu et coauteurs, et le blocage n^{2/3}, où « rang faible » désigne la rigidité, pas ce principe ;
  - « Garlík » : le cadrage T2, les fiches de Lu et coauteurs et des formules itérées, et le cadrage T1 (Garlík 2015, sans rapport) ;
  - « oddtown|Soltys » : le cadrage T2 seulement ;
  - « Sherali » : quatre fiches, sans pseudo-espérance de rang ;
  - « Smolensky » : six fiches, dont la fiche de la parité hors de AC⁰[p].
- **Lues en entier** : le cadrage T2, la fiche de Lu, Santhanam et Tzameret, et la fiche de la parité hors de AC⁰[p].
- **Bilan.** Le carnet avait l'énoncé du principe par un résumé relu (cadrage T2), et une mention du principe du rang itéré en PCR sur 𝔽₂ dans la fiche de Lu et coauteurs. Il n'avait ni les codages, ni les techniques, ni la pseudo-espérance, ni la formalisation de Smolensky. La fiche de la parité hors de AC⁰[p] décrit exactement le pas de dimension (étape 5) que le théorème 9.2 confie au principe du rang. Le cadrage disait que le principe du rang « hérite des bornes » du principe des tiroirs. C'est vrai pour le degré et faux pour la taille (voir plus haut).

## Relations proposées à l'orchestration

| Cible | Libellé |
|---|---|
| `2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md` | précise le pivot du cadrage : le principe du rang emprunte au principe des tiroirs fonctionnel ses bornes de degré, par substitution, mais ses bornes de taille sur 𝔽₂ et pour Sherali–Adams ne viennent d'aucune borne de taille du principe des tiroirs ; la caractéristique impaire n'est pas traitée |
| `2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md` | précise la transformation T2 : le principe du rang donne des générateurs difficiles pour PCR sur 𝔽₂ et pour Sherali–Adams, et il suffit, dans V⁰(p), à dériver la borne de Smolensky |
| `2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md` | reprend la preuve de Smolensky et isole le pas de dimension comme le seul usage du principe du rang faible sur 𝔽_p |
| `2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante.md` | éclaire les corollaires 1.4 et 1.5, qui invoquent le principe du rang itéré en PCR sur 𝔽₂ (identité des manuscrits non vérifiée) |

## Non vérifié

- La constante du théorème 5.20, 2^{(log₂ e/512)·n − 2}, est reconstruite d'une formule abîmée. Elle est cohérente avec d = (16/log₂ e)(log s + 1) < n/32 − 16/log₂ e dans la preuve.
- Les cas des définitions 5.21, 5.53, 6.8 et 5.57 sont abîmés dans l'extraction. Ils sont résumés ici par leur structure, pas recopiés.
- Le lemme 6.7 suppose |I| + |J| < n − 2, alors que D_{I,J} est défini pour |I| + |J| ≤ n − 2. Le raccord exact au degré n − 1 du lemme 6.4 n'a pas été vérifié.
- Les deux manuscrits « Garlík et coauteurs 2025 » de la fiche de Lu et coauteurs : sont-ils cet article ? Non vérifié.
- La mention STOC 2026 vient de la note de l'article ; les actes n'ont pas été vus.
- L'inférence sur le transport du lemme 5.3 et de σ à 𝔽_p n'est vérifiée par personne.
- Le théorème 9.12 suppose n ∈ Log, c'est-à-dire que 2ⁿ est un nombre de la théorie. Les objets manipulés ont la taille d'une table de vérité.
- L'article ne mentionne ni le principe du rang tensoriel, ni le rang limite, ni l'autre « Weak Rank Principle », celui de Kunisky 2026 sur XYᵀ = A.

## Sources

- M. Garlík, S. Gryaznov, H. Ren et I. Tzameret, « The Weak Rank Principle: Lower Bounds and Applications », STOC 2026, arXiv:2608.08760v1 [cs.CC], 9 août 2026, https://arxiv.org/abs/2608.08760. Copie locale dans `bibliotheque/03-complexite-des-preuves/garlik-gryaznov-ren-tzameret-2026/` (hors git, SHA-256 f5d690a7…e4b9ea) `[lu]`. Texte extrait par Ghostscript.
- Les références de l'article, citées d'après lui `[non lu]`.

## Pièces

- [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|Cadrage T2]].
- [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|Fiche de Lu, Santhanam et Tzameret]].
- [Fiche de la parité hors de AC⁰[p]](2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md).

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|Cadrage T2 · une famille difficile pour tous les crans : générateurs, principe du rang et formules diagonales]] (précise le pivot du cadrage : le principe du rang emprunte au principe des tiroirs fonctionnel ses bornes de degré, par substitution, mais ses bornes de taille sur 𝔽₂ et pour Sherali–Adams ne viennent d'aucune borne de taille du principe des tiroirs ; la caractéristique impaire n'est pas traitée)
- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (précise la transformation T2 : le principe du rang donne des générateurs difficiles pour PCR sur 𝔽₂ et pour Sherali–Adams, et il suffit, dans V⁰(p), à dériver la borne de Smolensky)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes|Résolution · Un circuit de profondeur constante muni de compteurs modulo un premier peut-il calculer la parité ou un autre compteur modulaire ?]] (reprend la preuve de Smolensky et isole le pas de dimension comme le seul usage du principe du rang faible sur 𝔽_p)
- éclaire : [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|Résolution · Peut-on montrer sans hypothèse qu'une formule n'est pas facile à prouver, sans savoir si elle est vraie ?]] (éclaire les corollaires 1.4 et 1.5, qui invoquent le principe du rang itéré en PCR sur 𝔽₂ (identité des manuscrits non vérifiée))

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams.md`](../../../fiches/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams.md)
