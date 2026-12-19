---
aliases:
  - "Résolution · Quelle force de raisonnement faut-il pour démontrer qu'un polynôme n'a pas de petit circuit ?"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-resolution-meta-mathematiques-des-bornes-de-circuits-algebriques.md"
---

# Résolution · Quelle force de raisonnement faut-il pour démontrer qu'un polynôme n'a pas de petit circuit ?

Statut — Résultat publié (Garlík, Gryaznov, Lu, Santhanam et Tzameret, LICS 2026, LIPIcs 380, 49:1–49:25, DOI 10.4230/LIPIcs.LICS.2026.49) / prépublication arXiv:2610.33938v1 du 24 octobre 2026, version longue de 61 pages. Lu en entier le 11 décembre 2026 dans arXiv:2610.33938v1, par un lecteur (agent Claude Opus) ; PDF téléchargé avec l'accord de l'auteur du carnet (« Oui, télécharge-les »). Aucun contradicteur. C'est la version publiée du manuscrit « GGL+25 » cité par Lu, Santhanam et Tzameret. Texte extrait par Ghostscript : beaucoup de formules de la section 5 sont abîmées, elles ne sont pas reconstruites ici. Cette fiche sert à l'étape 0 du cadrage de T2.  
Relevé — 2026-12-11  
Mots-clés — méta-mathématique de la complexité algébrique, principe du rang tensoriel, principe du rang faible, principe du rang itéré, tenseur diagonal, formules de majoration de circuits algébriques, AlgCircuit, PCR, IPS de profondeur constante, VNC², NC²-Frege, arithmétique bornée, méthode du rang, rang relatif, polynômes de mots, set-multilinéarisation, identité de Binet–Minc, Limaye–Srinivasan–Tavenas, Forbes, permanent, conjecture de Krajíček–Razborov, générateur de complexité des preuves, principe des tiroirs, restriction aléatoire, 𝔽₂  
Concepts — borne, transfert, meta, barriere  
Repasse — 2026-12-11, lecteur de l'étape 0 T2 (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Quelle force de raisonnement faut-il pour démontrer qu'un polynôme n'a pas de petit circuit ?** Pour les meilleures bornes connues, celles qui interdisent au permanent les petits circuits algébriques de profondeur constante, un raisonnement qui sait calculer des rangs de matrices suffit : la théorie VNC² les démontre, d'où des preuves NC²-Frege de taille polynomiale. Un raisonnement beaucoup plus faible, le calcul polynomial avec résolution (PCR) sur 𝔽₂, ne démontre efficacement aucune borne superpolynomiale, pour aucun polynôme. Entre les deux, pour les preuves algébriques de profondeur constante, la réponse dépend d'une hypothèse sur un principe de rang tensoriel.

**Que démontrent Garlík, Gryaznov, Lu, Santhanam et Tzameret ?** Trois choses. Les preuves de Limaye, Srinivasan et Tavenas, et de Forbes, se formalisent dans VNC² (théorèmes 5.58 et 5.59). PCR sur 𝔽₂ ne réfute pas en taille polynomiale les formules AlgCircuit(f, s, ℓ) qui disent « f a un circuit de taille s », dès que s ≥ n^c (théorème 3.7), par réduction au principe du rang itéré de Garlík 2026a. Le principe du rang tensoriel, pour un tenseur diagonal, demande 2^{Ω(n)} monômes en PCR sur 𝔽₂ (théorème 4.2) ; s'il demande une taille 2^{K^ε} en IPS de profondeur constante sur 𝔽₂, alors les formules de profondeur constante AlgCircuit(f, s, nℓ, Δ) n'ont pas de réfutations IPS de profondeur constante de taille polynomiale (théorème 4.3, corollaire 4.4).

**Qu'est-ce que l'article ne donne pas ?** Toutes les bornes de preuve sont sur 𝔽₂. Les tenseurs traités, dans la borne PCR comme dans l'hypothèse, sont diagonaux, et la borne PCR passe par le principe des tiroirs. Rien n'est dit de la caractéristique impaire, de ℚ, du degré du Nullstellensatz, du rang limite, ni des tenseurs non diagonaux comme W ou la multiplication des matrices. Le lien avec les formules diagonales de Lu, Santhanam et Tzameret, écrites sur 𝔽_p, tient en une phrase conditionnelle de la discussion.

## En mots simples

On ramène l'énoncé « ce polynôme a un petit circuit » à un énoncé d'algèbre linéaire : « cette matrice, ou ce tenseur, se décompose en peu de termes ». Une réfutation courte du premier donnerait, par une simple substitution, une réfutation courte du second. Or le second est difficile pour le calcul polynomial sur 𝔽₂, parce qu'il contient le principe des tiroirs. C'est le sens « les systèmes faibles ne savent pas prouver les bornes de circuits ».

Dans l'autre sens, les preuves de Limaye, Srinivasan et Tavenas, et de Forbes, n'utilisent que du rang de matrices, des identités de permanents et des approximations rationnelles, que la théorie VNC² sait manier. Elles ne demandent donc pas la force de Frege étendu.

Pour Floki, l'article mesure le moteur qu'il faut pour atteindre une île déjà découverte, les bornes de profondeur constante. Un moteur de niveau NC² suffit. Le moteur PCR ne suffit pas. Pour le moteur intermédiaire, les preuves algébriques de profondeur constante, tout dépend d'un récif encore non sondé, le principe du rang tensoriel.

## Ce qui a débloqué

- **Familles** — réduction, logique
- **Sphère de départ** — logique et preuve (complexité des preuves : formules qui disent « f a un circuit algébrique de taille s », réfutations PCR et IPS de profondeur constante sur 𝔽₂)
- **Transformation** — l'énoncé « f a un petit circuit » est plongé, par une substitution des variables de topologie et de coefficients du circuit, dans le principe du rang itéré (pour PCR) ou dans le principe du rang tensoriel diagonal (pour IPS de profondeur constante) ; dans l'autre sens, la borne de profondeur constante devient un théorème de l'arithmétique bornée VNC²
- **Sphère d’accueil** — algèbre (rang matriciel et rang tensoriel : principe du rang itéré, principe du rang tensoriel, rang relatif), combinatoire et graphes (principe des tiroirs, restrictions aléatoires)
- **Outil** — un circuit explicite, de taille au plus 2n(L+1)³K³ (resp. de profondeur 4 et de taille au plus 2Kn(ℓ+1)²), qui prend les variables du principe du rang comme constantes et calcule f quand les axiomes de ce principe sont vrais ; on le plonge dans AlgCircuit, et chaque axiome substitué se dérive brièvement des axiomes du principe — ancrage : « Une réfutation courte du premier donnerait, par une simple substitution, une réfutation courte du second. »
- **Hypothèse qui rend l’outil applicable** — la substitution remplace chaque variable par une constante ou par une variable, ce qui ne fait pas croître la taille PCR ; pour la borne du principe tensoriel, l'identification des r copies ρ(x_{j,k,i}) = x_{i,k} envoie les axiomes diagonaux sur les axiomes des pigeons et les autres sur des conséquences des axiomes des trous — ancrage : « Or le second est difficile pour le calcul polynomial sur 𝔽₂, parce qu'il contient le principe des tiroirs. »
- **Forme d’obstacle levé** — démontrer sans hypothèse qu'un système de preuve ne prouve pas efficacement une borne inférieure de circuits algébriques ; les auteurs disent leur théorème 1.2 le premier de ce type — ancrage : « C'est le sens « les systèmes faibles ne savent pas prouver les bornes de circuits ». »
- **Ce que l’outil ne donne pas** — une borne pour un système plus fort que PCR sans hypothèse ; un corps autre que 𝔽₂ pour les bornes de preuve ; des tenseurs non diagonaux ; une borne pour le principe du rang tensoriel qui ne passe pas par le principe des tiroirs ; une formule qui soit une tautologie difficile connue de Frege
- **Rapport aux barrières** — relativisation : non analysé (citée p. 2 comme barrière classique, avec le constat qu'on ne sait pas ce qu'elle dit des classes de faible profondeur) ; preuves naturelles : non analysé (les auteurs opposent les barrières logiques, closes par implication démontrable dans la théorie, aux barrières par méthode, et rappellent que beaucoup de bornes algébriques se naturalisent d'après Forbes, Shpilka et Volk 2018, sans classer leurs propres preuves) ; algébrisation : non analysé (absente du texte)

## Définitions exactes

- **AlgCircuit(f, s, ℓ)** (définition 3.1, d'après Razborov 2015). Système polynomial qui dit que f, en n variables, a un circuit algébrique de taille s et de degré syntaxique ℓ. Variables (table 2), pour chaque porte v ∈ [s] : α_{M_i,v} (coefficient du monôme M_i dans le polynôme de v), α_{M_i,v,b} (idem pour la b-ième entrée), Type(v), InputType_b(v), InputType′_b(v), InputType″_b(v), InputVar_b(v, j), InputNode_b(v, v′). Les axiomes imposent la cohérence des entrées, la somme pour une porte +, le produit (limité aux ℓ premières entrées non constantes, remarque 3.2) pour une porte ×, la nullité des monômes de degré > ℓ, et α_{M_i,s} = coeff_{M_i}(f). Taille poly(s, n, N^ℓ), où N est le nombre de monômes de degré au plus ℓ. AlgCircuit(f, s, ℓ, Δ) ajoute la profondeur Δ.
- **Principe du rang faible RankP^m_n(A)** (définition 3.3, d'après Garlík 2026a). Corps 𝔽, m > n. Variables : 2mn entrées de X ∈ 𝔽^{m×n} et Y ∈ 𝔽^{n×m}. Équations de degré 2 : Σ_{k∈[n]} x_{i,k} y_{k,j} − A_{i,j}, pour i, j ∈ [m]. Insatisfaisable quand rang A > n.
- **Principe du rang itéré IRankP_{L,n,K}({A^(π)})** (définition 3.4). Alphabet Σ = {0, …, L}. Pour chaque mot π de longueur au plus n, une matrice X^(π) de taille (L+1)K × K ; une seule matrice Y de taille K × (L+1)K. Axiomes : X^(π)Y = [X^(π∗0) X^(π∗1) ⋯ X^(π∗L)] pour |π| < n, et X^(π)Y = A^(π) pour |π| = n. IRankPE ajoute des variables d'extension z^(π)_{i,j,k} = x^(π)_{i,k} y_{k,j} (définition 3.5).
- **Principe du rang tensoriel TRankP^m_n(r, A)** (définition 4.1). Corps 𝔽, m > n, A ∈ 𝔽^{m×⋯×m} d'ordre r. Variables : rmn, rangées en rn vecteurs x_{j,k} ∈ 𝔽^m, j ∈ [r], k ∈ [n]. Pour chaque (i₁, …, i_r) ∈ [m]^r, pas forcément distincts, l'équation de degré r : Σ_{k∈[n]} Π_{j∈[r]} x_{j,k,i_j} − A_{i₁,…,i_r}. Elle dit Σ_k ⊗_j x_{j,k} = A, donc que le rang tensoriel de A est au plus n ; insatisfaisable quand il dépasse n. Pour r = 2, c'est le principe du rang. La définition ne contient pas d'axiomes booléens : ils viennent du système de preuve (ci-dessous). Attention à la notation : m est la dimension, pas le rang de A, alors que Lu, Santhanam et Tzameret écrivent TRankP^r_{m,n}(A) avec m le rang.
- **PCR_𝔽** (définition 2.25, d'après Alekhnovich et coauteurs 2002). Lignes : polynômes en x_i et en variables jumelles x̄_i ; axiomes booléens pour toutes les variables et x_i + x̄_i = 1 ; règles combinaison linéaire et multiplication par une variable. Taille : nombre de monômes distincts. Les lignes sont réduites modulo les axiomes booléens, donc multilinéaires.
- **IPS booléen** (définition 2.26, d'après Grochow et Pitassi 2018). Un circuit C(x, y, z) avec C(x, 0, 0) = 0 et C(x, f₁, …, f_m, x₁² − x₁, …, x_n² − x_n) = p(x). Δ-IPS : C de profondeur au plus Δ.
- **VNC²** (définition 5.29, d'après Cook 2010, c'est-à-dire Cook et Nguyen 2010). V⁰ plus l'axiome d'évaluation des circuits booléens monotones en couches de profondeur |n|². Ses fonctions Σ^B₁-définissables sont celles de FNC² (théorème 5.30). Un théorème ∀Σ^B₀ se traduit en tautologies à preuves NC²-Frege de taille polynomiale.

## Les énoncés

- **Théorème 3.6** (d'après Garlík 2026a). Toute réfutation PCR sur 𝔽₂ de IRankPE_{L,n,K}({A^(π)}) a 2^{K^{Ω(1)}} monômes. L'énoncé vaut pour toute famille {A^(π)}.
- **Théorème 3.7** (théorème 1.2 de l'introduction). Il existe une constante c > 0 telle que, pour tout polynôme f de degré au plus ℓ sur 𝔽₂ en n variables et tout s ≥ n^c, toute réfutation PCR sur 𝔽₂ de AlgCircuit(f, s, ℓ) a un nombre superpolynomial de monômes. L'introduction écrit s ≥ (ℓn)^c. Les auteurs y voient une version faible de l'analogue algébrique de la conjecture de Krajíček–Razborov.
- **Théorème 3.8** (théorème 1.3, preuve esquissée). Pour toute constante c > 0, tout f de degré au plus ℓ sur 𝔽₂ en n variables et tout s ≥ N^{1/c}, toute réfutation PCR sur 𝔽₂ de AlgCircuit(f, s, ℓ, O(c)) a un nombre superpolynomial de monômes.
- **Remarque 3.10.** AlgCircuit(f, s, ℓ) se lit comme un générateur de complexité des preuves algébrique, « τ(s, ℓ) = b » avec b le vecteur des coefficients de f ; le théorème 3.7 en fait un générateur difficile pour PCR.
- **Théorème 4.2** (théorème 1.5). Soient m, n, r des entiers positifs, m > n, et J ⊆ [m] avec |J| > n. Soit A le tenseur d'ordre r avec A_{i₁,…,i_r} = 1 si i₁ = ⋯ = i_r ∈ J, et 0 sinon. Toute réfutation PCR sur 𝔽₂ de TRankP^m_n(r, A) a 2^{Ω(n)} monômes.
- **Théorème 4.3.** Soient n ≥ 1 et f ∈ 𝔽₂[u₁, …, u_n] de degré au plus ℓ ≥ 2. On pose D = nℓ, N = C(n+ℓ, ℓ), R = C(n+D, D) et K = ⌊√s⌋, et l'on suppose K < N, Δ > 4 et s ≥ 4n²(ℓ+1)⁴. Soit A le tenseur diagonal d'ordre n et de dimension N dont l'entrée (M, …, M) vaut coeff_M(f), les autres étant nulles. Si AlgCircuit(f, s, D, Δ) a une réfutation Δ′-IPS de taille S sur 𝔽₂, alors TRankP^N_K(n, A) a une réfutation (Δ′+5)-IPS sur 𝔽₂ de taille S + poly(s, n, ℓ, K, N^n, R^D).
- **Corollaire 4.4** (théorème 1.4). Pour une famille qui satisfait ces hypothèses, avec K → ∞ : si, pour un ε > 0 fixé et une constante d > 5, les systèmes TRankP^N_K(n, A) demandent des réfutations d-IPS sur 𝔽₂ de taille au moins 2^{K^ε}, et si log(sn) + n log N + D log R = o(K^ε), alors AlgCircuit(f, s, D, Δ) demande des réfutations (d−5)-IPS sur 𝔽₂ de taille |AlgCircuit(f, s, D, Δ)|^{ω(1)}.
- **Remarque 4.5.** Le tenseur du théorème 4.3 est diagonal ; sur 𝔽₂, sa restriction au support de f est un tenseur unité. Les bornes IPS de profondeur constante pour ces instances diagonales « remains the hypothesis of our conditional result ».
- **Théorème 5.58.** Pour tout polynôme s et toute constante Δ, il existe une constante N₁ telle que VNC² prouve : pour tout N ≥ N₁ et tout circuit (V, G, I, E) en les variables du permanent m(N) × m(N), dont la sortie est set-multilinéaire selon les lignes, de taille < s(m(N)) et de profondeur 2Δ, le vecteur des coefficients de degré au plus m(N) diffère de celui du permanent. Paramètres : n(N) = ⌊log₂ N⌋, d(N) = ⌊c log₂ n(N)⌋, k(N) = 10 d(N), m(N) = 2 + d(N)·2^{k(N)}, avec 0 < c < 1/20 fixé.
- **Théorème 5.59** (théorème 1.1). Pour tout polynôme s et toute constante Δ, les traductions propositionnelles de « le permanent n'a pas de circuit algébrique de taille au plus s(m) et de profondeur au plus 2Δ » ont des preuves NC²-Frege de taille polynomiale, sur le corps de coefficients fixé (ℚ ou un 𝔽_q fixé d'après la section 5.2 ; l'introduction parle de corps finis). Le tableau 1 en tire des preuves Frege de taille quasi polynomiale.

## Comment la preuve marche

1. **PCR et circuits généraux (théorème 3.7).** On construit un circuit C(u) qui calcule f en descendant un arbre de mots π ∈ Σ^{≤n} : les portes g_x[t, i, k] calculent Σ_{π∈Σ^{≤t}} x^(π)_{i,k} u^π, grâce aux axiomes X^(π)Y = [X^(π∗0) ⋯]. On pose A^(π)_{1,1} = coeff_{u^π}(f), toutes les autres entrées nulles. On fixe les variables de topologie de AlgCircuit selon C et l'on envoie les coefficients sur les variables du principe itéré. Une réfutation courte de AlgCircuit donnerait une réfutation de IRankPE de taille exp((ℓn)^{O(1)}), contre le théorème 3.6 si K est un assez grand polynôme en ℓn.
2. **Profondeur constante (théorème 4.3).** Le circuit est C = Σ_{k∈[K]} Π_{j∈[n]} Σ_{d≤ℓ} α_{j,k,d} u_j^d, de profondeur 4, avec α_{j,k,d} = Σ_{M∈T_f, deg_{u_j}M = d} x_{j,k,M}. Le coefficient de M dans C est Σ_k Π_j x_{j,k,M}, plus des termes hors diagonale que les axiomes hors diagonale annulent, et les axiomes diagonaux donnent coeff_M(f).
3. **PCR et principe tensoriel diagonal (théorème 4.2).** On se ramène à A = I_m. L'identification ρ(x_{j,k,i}) = x_{i,k} transforme les axiomes diagonaux en axiomes des pigeons Σ_k x_{i,k} − 1, et les autres en conséquences des axiomes des trous x_{i,k}x_{i′,k}. Par Razborov 1998 et Impagliazzo 1999, toute réfutation PCR sur 𝔽₂ du principe des tiroirs contient un terme qui mentionne au moins n/2 + 1 trous. Une restriction aléatoire fixe ensuite n/2 indices k à des constantes c_k de somme paire : les tenseurs tout-un ainsi créés s'annulent sur 𝔽₂, et l'on retombe sur TRankP^m_{n/2}. Par Chernoff et une borne de l'union, une preuve de taille exp(εn) perd tous ses termes larges, ce qui contredit la borne de largeur.
4. **VNC² (section 5).** Sept étapes : définir le rang relatif ; montrer que les polynômes de mots P_w ont un rang relatif élevé, 2^{−|s(w)|/2} ; calculer dans FNC² le vecteur tronqué des coefficients d'un circuit de profondeur constante ; set-multilinéariser à la Forbes par l'identité de Binet–Minc (Minc 1979) et la borne B_a ≤ a^a sur les nombres de Bell, plus faible que celle de Forbes ; majorer le rang relatif des petits circuits set-multilinéaires (lemme 5.55) ; en déduire une borne n^{Ω(d^{1/(2^Δ−1)}/Δ)} pour P_w (lemme 5.54) ; transférer au permanent par la projection qui suit un programme de branchement de largeur 2^b (lemme 5.57) et les couvertures par cycles. Trois difficultés sont levées :
   - les fonctions exp et ln, prises dans VTC⁰ ⊆ VNC² (Jeřábek 2023) par approximation rationnelle ;
   - l'approximation diophantienne de 1/√2, réduite à l'irrationalité de √2 ;
   - le rang, défini dans VNC² par Ken et Kuroda 2023 à partir de Mulmuley 1986 et de Tzameret et Cook 2021.

## Ce que les auteurs laissent ouvert

L'article n'a pas de liste formelle. Il laisse :
- les bornes IPS de profondeur constante pour le principe du rang tensoriel diagonal, hypothèse du résultat conditionnel (remarque 4.5) ;
- l'analogue algébrique de la conjecture de Krajíček–Razborov : VNC² ne prouverait aucune borne superpolynomiale contre les circuits algébriques généraux de degré polynomial (§ 1.2 et 1.4) ;
- l'optimalité du théorème 1.1, que les auteurs croient « proche » sans la démontrer ;
- l'existence d'une hypothèse de difficulté algébrique convaincante qui exclurait les preuves algébriquement naturelles contre les circuits généraux (§ 1).

## Ce que cela donne pour la route des preuves

`[Inférence du lecteur]`
- **Le pivot du cadrage se resserre.** Le cadrage dit « le principe du rang tensoriel est difficile pour PCR ». L'article ne le montre que pour des tenseurs diagonaux sur 𝔽₂, et par le principe des tiroirs. Le rang d'un tenseur diagonal se lit déjà sur un aplatissement, donc sur un rang de matrice. Ce sont des tenseurs mathématiquement simples.
- **L'hypothèse conditionnelle ne sort pas du principe des tiroirs.** La substitution de la preuve du théorème 4.2 (zéros hors de T_f, puis identification des copies) semble transporter aussi en IPS de profondeur constante. Elle changerait une réfutation de TRankP^N_K(n, A) en réfutation du principe des tiroirs à |T_f| pigeons et K trous, à profondeur et taille presque inchangées. Une borne 2^{K^ε} pour ce principe des tiroirs en IPS de profondeur constante sur 𝔽₂ suffirait donc à l'hypothèse du corollaire 4.4. C'est un problème ouvert connu : aucune borne superpolynomiale n'est connue pour le principe des tiroirs en AC⁰[p]-Frege, d'après le cadrage. Cela confirme l'inférence du cadrage : pour sortir vraiment du principe des tiroirs, il faut des tenseurs non diagonaux. Point à faire vérifier : la dérivation des axiomes (5) à partir des axiomes des trous en IPS de profondeur constante.
- **La difficulté pour PCR ne vient pas du rang élevé.** Dans la preuve du théorème 3.7, les matrices A^(π) n'ont qu'une entrée non nulle. La borne vient de la structure itérée, comme pour un générateur (remarque 3.10), et non d'un rang élevé.
- **Caractéristique.** Toutes les bornes de preuve sont sur 𝔽₂, et la restriction aléatoire du théorème 4.2 utilise l'annulation mod 2 d'un nombre pair de tenseurs tout-un. La question (b) du cadrage, une borne de taille en caractéristique impaire, reste entière. L'article ne dit pas si le théorème 4.3 vaut sur 𝔽_p, alors que sa preuve ne semble pas utiliser 𝔽₂. Or les formules de Lu, Santhanam et Tzameret vivent sur 𝔽_p, et la complétude du permanent demande une caractéristique différente de 2 (théorème 2.11). Le raccord entre les deux articles reste à écrire.
- **Degré et rang limite.** L'article ne mesure aucun degré du Nullstellensatz. Le seul degré employé est celui du principe des tiroirs, comme étape de la preuve du théorème 4.2. Le rang limite n'apparaît que dans la note 2 : une technique qui borne le rang tensoriel sans borner le rang limite n'est pas naturelle au sens algébrique. La question (a) du cadrage n'est pas touchée.
- **Sur l'inférence « barrière » du cadrage.** Le résultat dans VNC² porte sur la démontrabilité des bornes de circuits, pas sur celle des bornes de preuve. Il ne dit pas qu'une borne IPS obtenue par le principe du rang devrait sortir de VNC². La limitation que l'article en tire est conditionnelle : sous l'analogue algébrique de Krajíček–Razborov, aucune extension des méthodes du rang dont la correction reste démontrable dans VNC² ne donnera de borne superpolynomiale contre les circuits généraux.
- **Lien avec les preuves annoncées de VP ≠ VNP.** L'article ne les cite pas. La [[2 - Constatations du laboratoire/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique|fiche de géométrie métrique]] note que les méthodes de rang y échouent et qu'un point spectral vient du lemme de Zorn. Si l'analogue de Krajíček–Razborov est vrai, ces preuves ne peuvent pas être formalisables dans VNC², ce qui est cohérent avec leur caractère non explicite.

## Travaux antérieurs employés

Garlík 2026a (principe du rang faible et itéré, théorème 3.6) ; Limaye 2021 (Limaye, Srinivasan et Tavenas, version de revue JACM 2025) ; Forbes 2024 ; Lu 2026 (Lu, Santhanam et Tzameret) ; Santhanam 2021b (Santhanam et Tzameret) ; Grochow 2018 (Grochow et Pitassi) ; Razborov 2015 ; Razborov 1998 ; Impagliazzo 1999 (Impagliazzo, Pudlák et Sgall) ; Raz 2004 ; Raz 2010 ; Valiant 1979 ; Cook et Nguyen 2010 ; Tzameret et Cook 2021 ; Ken et Kuroda 2023 ; Jeřábek 2023 ; Mulmuley 1986 ; Minc 1979 ; Efremenko 2018 ; Garg 2019 (Garg, Makam, Oliveira et Wigderson) ; Forbes, Shpilka et Volk 2018 ; Grochow 2017 (Grochow, Kumar, Saks et Saraf) ; Müller et Pich 2020 ; Krajíček 2004b (principes des tiroirs faibles duaux) ; Razborov 1996 ; Smolensky 1987 ; Alekhnovich 2002 (Alekhnovich, Ben-Sasson, Razborov et Wigderson). Tous sont cités d'après l'article `[non lus]`, sauf Lu 2026 et Santhanam 2021b, qui ont leur fiche.

## Ce que le carnet savait déjà

Requêtes tapées le 11 décembre 2026.
- `mots_sens.py -k 10`, question « un système de preuve peut-il démontrer efficacement qu'un polynôme n'a pas de petit circuit algébrique » : clique monotone, Williams, la [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|fiche de Lu, Santhanam et Tzameret]] (Questions et réponses), PCP, méthode polynomiale, MA_EXP, parité hors de AC⁰[p], un dépôt extérieur, magnification, géométrie de la complexité. Seule la fiche de Lu et coauteurs est pertinente.
- Question « principe du rang tensoriel : un tenseur diagonal ne se décompose pas en peu de termes, difficulté pour le calcul polynomial et IPS de profondeur constante » : le [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|cadrage de T2]] au rang 1 (« Ce qui reste ouvert »), la fiche de Lu et coauteurs (« Ce que les auteurs laissent ouvert »), la piste T3 de la route 3-SAT (rang de bord), la veille 379, la fiche de VP ≠ VNP par la géométrie métrique, ETH vu comme un permanent creux, la [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|fiche des formules itérées]].
- Question « formaliser la méthode du rang de Limaye Srinivasan Tavenas en arithmétique bornée, théorie VNC2, Frege » : le cadrage de T2 (« Rapport aux barrières »), la fiche de Lu et coauteurs, la fiche des formules itérées, la fiche 10 sur les parités, le blocage du 6 décembre.
- `rg -i -l "garl[ií]k|gryaznov"` sur `fiches/` et `laboratoire/02_LITERATURE/` : le cadrage de T2, la fiche de Lu et coauteurs, la fiche des formules itérées, le cadrage de T1, le panorama des bornes, le dossier des théorèmes de fermeture et la liste des lectures. `rg -i "VNC"` sur `fiches/` : seul le cadrage de T2. `rg -i "rang tensoriel|tensor rank"` sur `fiches/` : le cadrage de T2, la fiche de Lu et coauteurs, la fiche de VP ≠ VNP (« les méthodes de rang échouent sur le rang tensoriel »), la veille 107 et la fiche des deux clauses ternaires.
- La bibliographie avait déjà la notice de Garlík 2026b (BIB-08497) et celle de Garlík 2026a (BIB-08496).
- Lus en entier : la fiche de Lu et coauteurs, le cadrage de T2 et la fiche des formules itérées. Relu dans la copie locale de Lu 2026 (extraction Ghostscript à l'écran, sans fichier écrit) : la section 6, pour comparer leur théorème 6.5 et leur corollaire 6.6 à la version publiée.
- **Bilan.** Le carnet connaissait ces résultats par un résumé (cadrage de T2) et par la présentation qu'en font Lu et coauteurs. La lecture corrige trois points :
  1. la borne PCR du principe tensoriel ne vaut que pour des tenseurs diagonaux sur 𝔽₂ ;
  2. l'hypothèse conditionnelle porte sur des tenseurs diagonaux d'ordre n, sur 𝔽₂, avec une condition de croissance ;
  3. l'énoncé publié de la réduction diffère du théorème 6.5 de Lu et coauteurs : codage AlgCircuit au lieu de SLP(AUB), degré syntaxique nℓ, coût additif polynomial au lieu d'un terme N^K, corps 𝔽₂ explicite.

## Relations proposées à l'orchestration

| Cible | Libellé |
|---|---|
| `2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md` | précise le pivot du cadrage : la borne PCR du principe du rang tensoriel ne vaut que pour des tenseurs diagonaux sur 𝔽₂ et passe par le principe des tiroirs |
| `2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante.md` | précise la réduction annoncée par Lu, Santhanam et Tzameret : dans sa version publiée, elle vaut sur 𝔽₂, pour des tenseurs diagonaux et le codage AlgCircuit |
| `2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md` | éclaire la transformation T2 : l'hypothèse tensorielle publiée découlerait d'une borne du principe des tiroirs en IPS de profondeur constante, donc ne dépasse pas ce principe |
| `2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique.md` | rapproche les méthodes du rang, formalisables dans VNC², des preuves annoncées de VP ≠ VNP, qui les quittent pour la géométrie |

## Non vérifié

- **Quantificateurs du théorème 3.7.** L'introduction écrit s ≥ (ℓn)^c, le théorème s ≥ n^c. La preuve conclut sur une taille « exp(K) », alors que le théorème 3.6 donne 2^{K^{Ω(1)}}. Le sens de « superpolynomial » par rapport à |AlgCircuit| = poly(s, n, N^ℓ) n'est pas chiffré : on ne voit pas comment c dépend du degré du polynôme visé.
- **Preuve du théorème 4.2.** Le seuil n/2 + 1 sert pour le système à n trous et pour le système restreint à n/2 trous. La substitution est indexée par j ∈ [d] au lieu de j ∈ [r]. Ma lecture de l'astuce de parité, propre à 𝔽₂, est une reconstruction.
- **Théorème 4.3.** Le résultat n'a de contenu que si K < |T_f|, sinon TRankP est satisfaisable (`[Inférence du lecteur]`). La condition K → ∞ figure dans l'introduction et le corollaire, pas dans le théorème. Que la preuve marche sur 𝔽_p n'est pas affirmé.
- **Section 5.** L'introduction de la section annonce le permanent et le déterminant, mais seul le permanent est formalisé. Les auteurs préviennent que la formule du théorème 5.59 diffère légèrement de AlgCircuit(perm_n, s, ℓ, Δ), tout en pouvant s'y ramener (p. 5). Le paramètre N de la formalisation est exponentiel en une puissance de m(N), puisque n(N) = log₂ N : la taille polynomiale s'entend en N. L'irrationalité de √2 est obtenue par le pgcd et la maximisation (p. 6), ou par la descente de parité dans V⁰ (p. 52) : deux versions. Le passage aux preuves Frege quasi polynomiales n'est pas démontré dans le texte.
- **Comparaison avec Lu 2026.** Leur théorème 6.5 exige s > n²ℓ⁴ et donne une taille O(N^n·S + N^K·|SLP(AUB)|) pour TRankP^n_{N,√s}(A). Leur corollaire 6.6 suppose une taille 2^{n^δ} et ne pose aucune condition de croissance. Le texte publié remplace ces énoncés par le théorème 4.3 et le corollaire 4.4 ci-dessus. Lu et coauteurs affirment que la difficulté du principe tensoriel en IPS de profondeur constante entraîne l'insatisfiabilité de leur formule Φ. La version publiée ne le démontre pas : sa discussion (§ 1.4) dit seulement que cette condition, combinée à Lu 2026, impliquerait des bornes pour AC⁰[p]-Frege.
- **Note des auteurs.** Les outils d'IA n'ont servi qu'à la présentation d'une partie de la section 5 et du tableau 1, et à des corrections locales.

## Sources

- M. Garlík, S. Gryaznov, J. Lu, R. Santhanam et I. Tzameret, « Meta-Mathematics of Algebraic Complexity », LICS 2026, LIPIcs 380, 49:1–49:25, https://doi.org/10.4230/LIPIcs.LICS.2026.49 ; version longue arXiv:2610.33938v1, https://arxiv.org/abs/2610.33938 ; copie locale dans `bibliotheque/03-complexite-des-preuves/garlik-et-al-2026-meta-mathematiques/` (hors git) `[lu]`. Texte extrait par Ghostscript.
- J. Lu, R. Santhanam et I. Tzameret, arXiv:2509.16824v1, section 6, relue dans la copie locale `[lu]`.
- Les autres références de l'article, citées d'après lui `[non lu]`.

## Pièces

- [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|Cadrage de T2]].
- [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|Fiche de Lu, Santhanam et Tzameret]].
- [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|Fiche des formules itérées]].

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|Cadrage T2 · une famille difficile pour tous les crans : générateurs, principe du rang et formules diagonales]] (précise le pivot du cadrage : la borne PCR du principe du rang tensoriel ne vaut que pour des tenseurs diagonaux sur 𝔽₂ et passe par le principe des tiroirs)
- précise : [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|Résolution · Peut-on montrer sans hypothèse qu'une formule n'est pas facile à prouver, sans savoir si elle est vraie ?]] (précise la réduction annoncée par Lu, Santhanam et Tzameret : dans sa version publiée, elle vaut sur 𝔽₂, pour des tenseurs diagonaux et le codage AlgCircuit)
- éclaire : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (éclaire la transformation T2 : l'hypothèse tensorielle publiée découlerait d'une borne du principe des tiroirs en IPS de profondeur constante, donc ne dépasse pas ce principe)
- compare : [[2 - Constatations du laboratoire/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique|Résolution · Le permanent exige-t-il un circuit arithmétique de taille superpolynomiale ?]] (rapproche les méthodes du rang, formalisables dans VNC², des preuves annoncées de VP ≠ VNP, qui les quittent pour la géométrie)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-resolution-meta-mathematiques-des-bornes-de-circuits-algebriques.md`](../../../fiches/2026-12-11-resolution-meta-mathematiques-des-bornes-de-circuits-algebriques.md)
