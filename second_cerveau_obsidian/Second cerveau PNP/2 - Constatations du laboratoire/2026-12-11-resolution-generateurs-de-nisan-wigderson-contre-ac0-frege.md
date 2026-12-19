---
aliases:
  - "Résolution · Pourquoi un système de preuve peu profond ne sait-il pas montrer qu'un mot échappe à un générateur de Nisan et Wigderson bâti sur une fonction symétrique ?"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-resolution-generateurs-de-nisan-wigderson-contre-ac0-frege.md"
---

# Résolution · Pourquoi un système de preuve peu profond ne sait-il pas montrer qu'un mot échappe à un générateur de Nisan et Wigderson bâti sur une fonction symétrique ?

Statut — Résultat publié (Khaniki, CCC 2022, LIPIcs 234, article 17 ; version de conférence non vue). Lu en entier le 11 décembre 2026 dans ECCC TR22-023 (version du 19 février 2022, 17 pages), par un lecteur (agent Claude Opus) ; PDF téléchargé avec l'accord de l'auteur du carnet (« Oui, télécharge-les »). Aucun contradicteur. Contexte relu dans l'extraction locale de Krajíček 2019, p. 427–440. Cette fiche sert à l'étape 0 du cadrage T2.  
Relevé — 2026-12-11  
Mots-clés — générateurs de complexité des preuves, formules τ, Nisan–Wigderson, conjecture de Razborov, AC⁰-Frege, Frege de profondeur bornée, fonction symétrique, parité, majorité, NP ∩ coNP, définition Σ¹₁ ∩ Π¹₁, théorème de Fagin, traduction de Paris–Wilkie, modèle non standard, V⁰₁, principe des tiroirs bijectif, Ajtai, borne de Chernoff, matrice creuse, systèmes linéaires aléatoires sur 𝔽₂, problème 19.4.5, problème 19.6.1, itérabilité, bornes (NP ∩ coNP)/poly, Count_p  
Concepts — borne, transfert, modele, barriere  
Repasse — 2026-12-11, lecteur de l'étape 0 T2 (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Si une machine qui allonge les mots calcule chaque bit de sortie par une fonction qui ne dépend que du nombre de uns d'un morceau de l'entrée, un système de preuve peu profond peut-il prouver brièvement qu'un mot donné n'est pas une de ses sorties ?** Non, pour une écriture naturelle de la fonction. La fonction doit être symétrique, dans NP ∩ coNP, et difficile pour les circuits de profondeur 2. Elle doit aussi être écrite par une formule existentielle du second ordre, traduite en logique propositionnelle de la manière standard. Alors aucune preuve courte n'existe, à aucune profondeur fixée. La raison profonde est le principe des tiroirs : un système peu profond ne sait pas exclure qu'un ensemble de taille v soit en bijection avec un ensemble de taille v + 1. Or une fonction symétrique ne voit que le nombre de uns.

**Que démontre Khaniki ?** Le théorème 3.1 pose une hypothèse : f est symétrique, dans NP ∩ coNP, et demande des circuits de profondeur 2 de taille 2^{n^{Ω(1)}}. Sous cette hypothèse, deux résultats valent à toute profondeur d.
- **Étirement polynomial.** Pour toute matrice n^c × n dont chaque ligne a exactement ⌊n^ε⌋ uns, les formules τ_b(NW_{f,A}) n'ont pas de F_d-preuves sous-exponentielles.
- **Étirement exponentiel.** Pour toute matrice 2^n × n^s dont chaque ligne a n^t uns, avec t ∈ [s/r, s], ces formules n'ont pas de F_d-preuves de taille polynomiale.

Deux applications suivent. Les formules aléatoires, où la matrice et b sont tirés au hasard, sont des tautologies difficiles avec probabilité 1 − o(1) (corollaire 5.1). Certaines formalisations de « f_n ∉ (NTime(n^k) ∩ coNTime(n^k))/poly » sont difficiles pour AC⁰-Frege.

**Qu'est-ce que l'article ne donne pas ?** Il ne donne rien pour AC⁰[p]-Frege, ni pour Frege, ni pour Frege étendu. Il ne traite ni une fonction non symétrique, ni une autre écriture de f (DNF, circuit), ni une matrice dont les lignes ont un nombre constant de uns. Il ne répond donc qu'en partie aux problèmes 19.4.5 et 19.6.1 de Krajíček 2019. La difficulté de calcul de f ne sert qu'à trouver un poids de Hamming central où f change de valeur. Tout le poids de la borne repose sur le principe des tiroirs d'Ajtai.

## En mots simples

Une machine prend un mot court et en fabrique un long. Chaque lettre du mot long se calcule en regardant un morceau du mot court et en appliquant une fonction f. Ici f ne regarde que le nombre de uns du morceau, comme la parité ou la majorité. Un mot long qui n'est jamais fabriqué donne une formule vraie : « ce mot n'est pas une sortie ». On veut montrer qu'aucune preuve courte et peu profonde de cette formule n'existe.

L'astuce est de construire un monde imaginaire où la formule est fausse, mais où le système de preuve ne peut pas voir la différence. Dans ce monde, on sait déjà qu'il existe une bijection entre v + 1 objets et v objets : un système peu profond ne peut pas l'exclure, c'est le théorème d'Ajtai sur les tiroirs. Dans ce monde, « avoir u uns » et « avoir u + 1 uns », c'est donc la même chose à une bijection près. Comme f ne voit que le nombre de uns, elle peut y valoir 0 et 1 à la fois. Chaque lettre du mot long devient alors fabricable, et la formule « ce mot n'est pas une sortie » tombe.

## Ce qui a débloqué

- **Familles** — logique, compacité et limite
- **Sphère de départ** — logique et preuve (complexité des preuves : formules τ d'un générateur de Nisan–Wigderson dans Frege de profondeur bornée)
- **Transformation** — on remplace « τ_b n'a pas de F_d-preuve courte » par « il existe un modèle de V⁰₁, bâti sur une coupure non standard, où τ_b est fausse ». Puis on remplace la valeur d'une fonction symétrique sur chaque fenêtre par un nombre de uns. Ce nombre cesse d'être bien défini dans un modèle où le principe des tiroirs bijectif échoue.
- **Sphère d’accueil** — logique et preuve (théorie des modèles de l'arithmétique bornée : modèles non standard de l'arithmétique vraie, extension (M_{n^t}, χ′) ⊨ V⁰₁ contenant une bijection de [l] sur [l − 1] ; invariance des formules du premier ordre par bijection), probabilités (borne de Chernoff et borne de l'union pour équilibrer les poids des fenêtres)
- **Outil** — le transport des témoins par bijection : une fenêtre de poids γ(i) est mise en bijection, à l'intérieur du modèle, avec le mot 1^u0^{n^t−u} et avec le mot 1^{u+1}0^{n^t−u−1}, et le lemme 2.1 transporte les témoins des deux définitions — ancrage : « Dans ce monde, « avoir u uns » et « avoir u + 1 uns », c'est donc la même chose à une bijection près. »
- **Hypothèse qui rend l’outil applicable** — f est symétrique et définie par une paire de formules Σ¹₁ dont la partie du premier ordre est invariante par permutation de l'univers ; les F_d-preuves du principe des tiroirs ont une taille exponentielle, ce qui, par le théorème 2.3 de Krajíček 1995, donne un modèle de V⁰₁ où ce principe échoue — ancrage : « un système peu profond ne sait pas exclure qu'un ensemble de taille v soit en bijection avec un ensemble de taille v + 1 »
- **Forme d’obstacle levé** — il fallait une borne pour un générateur de Nisan–Wigderson contre AC⁰-Frege, où l'interpolation faisable échoue sous hypothèse cryptographique ; aucune n'était connue, et les seuls générateurs difficiles pour ce système étaient ceux de Krajíček 2009 et 2011a — ancrage : « Alors aucune preuve courte n'existe, à aucune profondeur fixée. »
- **Ce que l’outil ne donne pas** — une borne pour AC⁰[p]-Frege, ni pour Frege ; un exposant explicite en fonction de d ; une borne pour une fonction non symétrique ou une autre écriture de f ; une matrice à lignes de poids constant ; un lien entre la difficulté de calcul de f et la difficulté des preuves, au sens où l'entend la conjecture de Razborov
- **Rapport aux barrières** — relativisation : non analysé (absente du texte) ; preuves naturelles : non analysé (absente du texte ; l'article cite seulement Pich et Santhanam 2021 sur l'indémontrabilité des bornes) ; algébrisation : non analysé (absente du texte)

## Définitions exactes

- **Matrice l-creuse et générateur** (§ 2.1). A est une matrice m × n à coefficients 0 ou 1 dont chaque ligne a exactement l uns, et J_i(A) est l'ensemble des colonnes où la ligne i vaut 1. Le générateur NW_{f,A} envoie a ∈ {0,1}^n sur le mot dont le i-ème bit est f(a|J_i(A)). L'extraction écrit « {0,1}^l → {0,1}^m » pour le domaine, ce qui semble une coquille. **Aucune condition de design** (intersections bornées des J_i) n'est demandée.
- **Représentation** (§ 2.1). Une paire (σ₀(p, q), σ₁(p, r)) avec |p| = n, des variables disjointes, ¬σ₀ ∨ ¬σ₁ tautologique, et f_n(a) = i si et seulement si σ_i(a, ·) est satisfaisable.
- **Formule τ** (§ 2.1). τ_b(NW_{f,A}) est la disjonction des ¬σ₁(p|J_i(A), q_i) pour b_i = 1 et des ¬σ₀(p|J_i(A), q_i) pour b_i = 0, avec des q_i disjoints. C'est une tautologie si b ∉ Rng(NW_{f,A}).
- **Définition Σ¹₁ ∩ Π¹₁** (§ 2.1.1). Une formule Σ¹₁ ∃Ȳ ϕ(X, Ȳ), avec X unaire, définit f si f_n(a) = 1 exactement quand ([0, n), a) ⊨ ∃Ȳ ϕ. Par le théorème de Fagin 1974, les fonctions ainsi définissables sont exactement les fonctions symétriques de NP. Une paire (∃Ȳ ϕ₁, ∃Z̄ ϕ₀) définit f si la première définit f et la seconde ¬f. Exemple donné : la négation de la parité, définie par l'existence d'un appariement parfait des positions à 1.
- **Traduction de Paris–Wilkie** (Paris et Wilkie 1985). ⟨ϕ⟩_n(p, q) est la formule propositionnelle de profondeur constante obtenue en bornant les quantificateurs du premier ordre par n. On peut la supposer CNF avec des variables d'extension. Dans les théorèmes, l'univers a la taille de la fenêtre : ⌊n^ε⌋ ou n^t.
- **F_d et S_{AC⁰₂}.** F_d est AC⁰-Frege de profondeur d. S_{AC⁰₂}(f) est la taille minimale d'un circuit AC⁰ de profondeur 2 pour f.
- **Modèles** (§ 2.2.1). M est un modèle non standard de l'arithmétique vraie, n ∈ M \ ℕ, et M_n = {a ∈ M : a < 2^{n^{1/b}} pour un b ∈ M \ ℕ}. On considère des paires (M_n, χ) ⊨ V⁰₁, où V⁰₁ est une arithmétique bornée à deux sortes et χ une famille de parties de M_n.

## Les énoncés

- **Théorème 1.1** (forme informelle, recopiée) : « Let f ∈ NP∩CoNP be a symmetric function that requires 2^{n^{Ω(1)}} depth two AC0 circuits. Then for any Σ¹₁∩Π¹₁ pair (ϕ0,ϕ1) that defines f, any suitable matrix A, and any b ∉ Rng(NWf,A), τb(NWf,A) requires superpolynomial (exponential) AC0-Frege proofs when the Paris-Wilkie translation of (ϕ0,ϕ1) is used to form the formula τb(NWf,A). »
- **Théorème 3.1** (forme exacte). On suppose f ∈ NP ∩ coNP symétrique, S_{AC⁰₂}(f) = 2^{n^{Ω(1)}}, et (ϕ₀, ϕ₁) une définition Σ¹₁ ∩ Π¹₁ de f. Alors, pour tout d :
  1. pour tout c ∈ ℕ positif, tout 0 < ε < 1, tout n assez grand, toute matrice n^c × n qui est ⌊n^ε⌋-creuse et tout b ∉ Rng, τ_b(NW_{f,A}) écrite avec (⟨ϕ₀⟩_{⌊n^ε⌋}, ⟨ϕ₁⟩_{⌊n^ε⌋}) n'a pas de F_d-preuves sous-exponentielles ;
  2. pour tout r ∈ ℕ positif, tout s assez grand, tout t ∈ [s/r, s], tout n assez grand et toute matrice 2^n × n^s qui est n^t-creuse, τ_b(NW_{f,A}) écrite avec (⟨ϕ₀⟩_{n^t}, ⟨ϕ₁⟩_{n^t}) n'a pas de F_d-preuves de taille polynomiale. La condition b ∉ Rng n'apparaît pas dans l'extraction pour la partie 2.
- **Paramètres.** Les matrices sont **quelconques** dans le théorème : toute matrice creuse du format indiqué convient, sans condition de design et sans tirage au hasard. Le hasard n'apparaît que dans le corollaire 5.1. L'étirement va de n à n^c dans la partie 1 et de n^s à 2^n dans la partie 2.
- **Ce que veut dire « cadre naturel ».** L'article ne le définit pas formellement. D'après le théorème 1.1, c'est la condition sur l'écriture : f est représentée dans τ_b par la traduction de Paris–Wilkie d'une définition Σ¹₁ ∩ Π¹₁, l'univers ayant la taille d'une fenêtre. L'auteur note aussi que le résultat impose « different conditions on τ_b(NW_{f,A}) » (p. 5).
- **Exemples couverts.** La parité et la majorité remplissent les hypothèses (p. 4 et p. 8). L'auteur conclut que NW_{f,A} est un générateur difficile pour AC⁰-Frege même avec un étirement exponentiel.
- **Corollaire 5.1** (applications aux formules aléatoires). On reprend les hypothèses sur f et (ϕ₀, ϕ₁). Pour tout d, tout c > 1 et tout 0 < ε < 1, si n est assez grand, F ∼ 𝓕(ϕ₀, ϕ₁, n^c, n, ⌊n^ε⌋) est une tautologie avec probabilité 1 − o(1) et exige des F_d-preuves exponentielles. Pour former F, on tire m = n^c parties J_i ⊆ [n] de taille l = ⌊n^ε⌋, indépendantes et uniformes, puis b ∈ {0,1}^m uniforme, et l'on pose F = τ_b(NW_{f,A}) écrite avec (⟨ϕ₀⟩_l, ⟨ϕ₁⟩_l). L'auteur dit que cela répond **en partie** au problème 19.4.5.
- **Bornes (NP ∩ coNP)/poly** (§ 5). On suppose f ∈ NTime(n^k) ∩ coNTime(n^k) et A, de format 2^n × n^s et n^t-creuse, effectivement constructible. Chaque w ∈ {0,1}^{n^s} définit alors C_w(i) = f(w|J_{n(i)}(A)), une fonction de (NTime(n^k) ∩ coNTime(n^k))/poly. Si τ_b est une tautologie, la fonction de table de vérité b n'a aucun « circuit » C_w. La partie 2 du théorème rend donc difficiles pour AC⁰-Frege « certain (NP∩coNP)/poly lower bounds ». L'auteur précise que ces formules couvrent « a lot of possible natural formalizations (but not all) » du principe, qui n'a pas d'écriture propositionnelle évidente, contrairement à f_n ∉ SIZE(n^k).

## Comment la preuve marche

L'auteur prouve la partie 2 et dit que la partie 1 se prouve de la même façon (§ 4).

1. **Un poids central où f change de valeur** (lemme 4.1). Supposons que f soit constante sur les poids de Hamming compris entre r = n^δ et n − r. Elle a alors une DNF de taille au plus 2n·(en/r)^r, ce qui contredit S_{AC⁰₂}(f) = Ω(2^{n^ε}) pour δ = ε/2. Il existe donc u ∈ [n^{ε/2}, n − n^{ε/2}] tel que f(1^u0^{n−u}) ≠ f(1^{u+1}0^{n−u−1}). **C'est le seul usage de la difficulté de f.**
2. **Cadre non standard.** On suppose, par l'absurde, qu'un énoncé arithmétique H, « des F_d-preuves de taille |τ|^c existent pour une infinité de n », est vrai dans ℕ. On prend alors M, un modèle non standard dénombrable de l'arithmétique vraie, avec n et t non standards, A, b et une preuve π dans M. On pose χ, l'ensemble des parties bornées de M_{n^t} codées dans M, et v = min(u, n^t − u).
3. **Des fenêtres équilibrées** (lemme 4.2). On choisit chaque bit de l'entrée au hasard avec probabilité v/n^t. La borne de Chernoff, puis la borne de l'union sur les 2^n lignes, donnent un mot α ∈ χ dont chaque fenêtre α|J_i(A) a un poids γ(i) proche de v. La formule de l'intervalle est abîmée dans l'extraction : je la lis comme v(1 ± v^{−1/3}), d'où un écart au plus v^{2/3} + 1. On ajoute les permutations ω(i, ·) qui trient chaque fenêtre en 1^{γ(i)}0^{n^t−γ(i)} (lemme 4.3).
4. **Faire échouer le principe des tiroirs** (théorème 4.4 et lemme 4.5). Par Ajtai 1994, Krajíček, Pudlák et Woods 1995, et Pitassi, Beame et Impagliazzo 1993, PHP^{n+1}_n exige des F_d-preuves de taille 2^{Ω(n^{ε_d})}. Le théorème 2.3 de Krajíček 1995 étend alors χ en χ′, avec (M_{n^t}, χ′) ⊨ V⁰₁, qui contient une **bijection σ de [l] sur [l − 1]**, où l = ⌊v^{1/4}⌋ est non standard.
5. **Recoller des copies de σ** (lemme 4.6). En recollant w ≤ (v − 1)/l copies de σ, on obtient pour chaque i, et simultanément, des bijections F(i, a, ·) de [v + a] sur [γ(i)] et de [v + a, n^t) sur [γ(i), n^t), pour a ∈ {−1, 0, 1}. Elles sont définissables à partir de γ et σ, donc présentes dans χ′.
6. **Transporter les témoins.** On suppose, sans perte de généralité, f(1^u0^{n^t−u}) = 0. On prend λ₀ tel que ϕ₀(1^u0…, λ₀) et λ₁ tel que ϕ₁(1^{u+1}0…, λ₁). On pose X = α, Y_i = ω(i, F(i, 0, λ₀)) et Z_i = ω(i, F(i, 1, λ₁)). La composée ω(i, F(i, a, ·)) est une bijection de l'univers [n^t] sur lui-même. Le lemme 2.1, qui dit que les formules du premier ordre sont invariantes par bijection, donne alors ϕ₀(X|J_i, Y_i) et ϕ₁(X|J_i, Z_i) pour **toutes** les fenêtres. τ_b est donc fausse dans (M_{n^t}, χ′), pour tout b. Si u = n^t − v, on prend le complément de α.
7. **Conclure.** Par le théorème 2.2 (Krajíček 1995), τ_b n'a pas de F_d-preuve dans (M_{n^t}, χ′). Or |π| ≤ 2^{e·n^{√t/2}}, la formule étant abîmée dans l'extraction, donc π ∈ χ′. C'est la contradiction cherchée.

## Ce que l'auteur laisse ouvert

L'article n'a pas de section de questions ouvertes. On y lit, ou l'on en déduit :
- **La conjecture de Razborov** pour Frege étendu (conjecture 1.1, Razborov 2015). L'article en démontre « a form » pour AC⁰-Frege, sous trois changements : une difficulté de f en profondeur 2 au lieu d'une difficulté en moyenne pour P/poly, une fonction symétrique, et l'écriture de Paris–Wilkie.
- **AC⁰[p]-Frege.** Il n'est cité qu'en introduction : « We do not even know superpolynomial lower bounds for AC0(⊕)-Frege ». L'article ne propose rien pour ce système. Il mentionne Krajíček 2015, une réduction de la complexité des preuves à la complexité de calcul pour AC⁰[p]-Frege, sans s'en servir.
- **Les deux problèmes de Krajíček 2019**, traités en partie seulement (voir plus bas).
- **Le rôle de l'écriture de f**. C'est l'une des quatre sources possibles de difficulté énumérées p. 5, avec la complexité de f, la matrice A et la chaîne b. L'article cite Sokolov 2021 sur une autre écriture en résolution.

## Les deux questions de Krajíček 2019

- **Problème 19.4.5 (p. 429).** Le texte de Krajíček demande si l'application linéaire du lemme 19.4.4 est aussi exponentiellement difficile pour AC⁰-Frege. Cette application est donnée par une matrice n × n² dont chaque ligne a un nombre constant ℓ de uns, et elle est difficile pour la résolution. Une réponse positive rendrait difficiles pour AC⁰-Frege les CNF aléatoires d'une largeur constante. Khaniki le reformule comme « whether random systems of linear equations over F2 are hard for AC0-Frege ». Le corollaire 5.1, avec f = parité, est sa réponse partielle. Les lignes ont n^ε uns, et non un nombre constant. La parité y est écrite par la traduction de sa définition Σ¹₁, et non par des équations linéaires ni par sa DNF.
- **Problème 19.6.1 (p. 440).** Le texte de Krajíček demande si l'application linéaire du problème 19.4.5, ou le générateur à gadget du lemme 19.4.7, est exponentiellement itérable pour AC⁰-Frege. Si oui, la fonction table de vérité serait difficile pour ce système, et V⁰₁ ne prouverait pas de bornes superpolynomiales de circuits. Khaniki ne démontre aucune itérabilité. Sa réponse partielle porte sur la conséquence : il obtient la difficulté de bornes de type (NP ∩ coNP)/poly, au lieu de SIZE(n^k), par la partie 2 du théorème 3.1.

## Ce que cela donne pour la route des preuves

`[Inférence du lecteur]`
- **La méthode ne monte pas d'un cran. Elle bute exactement sur le mur du principe des tiroirs, et même sur sa forme la plus fragile.** L'objet que le modèle doit contenir est une bijection σ de [l] sur [l − 1] : c'est le principe des tiroirs bijectif (« onto »). Le lemme 15.4.1 de Krajíček 2019 (p. 320, extraction locale) le dérive de Count_m pour tout m ≥ 2, en arithmétique bornée. Le corollaire 11.1.2 (p. 212) donne à Count_m des preuves de taille polynomiale dans AC⁰[m]-Frege. Un modèle de la théorie qui correspond à AC⁰[p]-Frege ne peut donc pas contenir σ. Le levier du lemme 4.5 disparaît dès qu'on ajoute les portes modulo p. Ce n'est pas seulement l'absence de borne connue pour le principe des tiroirs dans AC⁰[p]-Frege : la forme bijective y est facile. Il reste à vérifier que la traduction propositionnelle du lemme 15.4.1 est courte dans AC⁰[p]-Frege.
- **La difficulté de calcul de f est presque décorative.** Elle sert seulement à garantir un poids central où f change de valeur (étape 1 de la preuve). Ni la difficulté en moyenne, ni la structure de design de A n'interviennent. Le résultat ne relève donc pas du schéma « difficulté de calcul ⇒ difficulté de preuve » visé par la conjecture de Razborov : c'est un transport du théorème d'Ajtai par la symétrie de f. Cela rejoint la remarque de Krajíček 2019 (p. 439) : pour des fonctions de NP ∩ coNP, les formules τ peuvent être difficiles indépendamment de la difficulté de calcul de f.
- **Une borne superpolynomiale, mais pas plus, dans la partie 2.** Avec une entrée de longueur n^s et m = 2^n sorties, une preuve par cas sur toutes les entrées a une taille de l'ordre de 2^{n^s}, multipliée par le coût d'une fenêtre. Cela fait 2^{(log m)^{O(1)}}, quasi polynomial en la taille de la formule. La borne « pas de taille polynomiale » ne peut donc pas devenir exponentielle dans ce régime. Cela demande de vérifier que la réfutation d'une fenêtre à entrée fixée coûte au plus 2^{poly(n^t)}.
- **Condition de réexamen du 6 décembre.** Le [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|blocage du 6 décembre]] posait cette condition : « Un générateur reçoit une borne contre Frege de profondeur bornée valable à toutes les profondeurs : T2 devient prioritaire. » Khaniki 2022 la remplit à la lettre, pour chaque profondeur d fixée. Mais l'exposant dépend de d, et il n'est pas explicite. Rien ne montre qu'il franchisse le seuil δ = ω(1/d). L'article ne dit pas non plus si les τ_b ont des preuves Frege courtes, comme le principe des tiroirs. La condition de réexamen doit donc être précisée avant d'être appliquée.
- **Pour le pivot du cadrage T2, le principe du rang.** Le schéma de Khaniki se décompose en trois pièces : une fonction invariante par un groupe (ici les permutations), un principe combinatoire dont l'échec rend ambigu l'invariant (ici le cardinal), et un modèle où ce principe échoue. Un analogue « linéaire » prendrait une fonction invariante sous l'action de GL, qui ne dépend que d'un rang. Il prendrait aussi un modèle où une matrice de rang m se factorise à travers n < m, c'est-à-dire où le principe du rang échoue. Ce serait une voie pour transporter de futures bornes du principe du rang (Garlík 2026a) en bornes de générateurs. Ce n'est qu'une question à poser, pas un résultat.

## Travaux antérieurs employés

Pièces maîtresses : Ajtai 1994, Krajíček, Pudlák et Woods 1995, Pitassi, Beame et Impagliazzo 1993 (principe des tiroirs en profondeur bornée) ; Krajíček 1995 (livre : théorèmes 2.2 et 2.3, lien entre AC⁰-Frege et V⁰₁) ; Paris et Wilkie 1985 ; Fagin 1974 ; Nisan et Wigderson 1994. Cadre et contexte : Razborov 2015 ; Alekhnovich, Ben-Sasson, Razborov et Wigderson 2004 ; Krajíček 2009 ; Krajíček 2011a (livre sur le forcing) ; Krajíček 2011b (générateur de Nisan–Wigderson sur une fonction de NP ∩ coNP, cohérence avec PV) ; Pich 2011 ; Krajíček 2019 ; Sokolov 2021 ; Bonet, Domingo, Gavaldà, Maciel et Pitassi 2004 ; Krajíček et Pudlák 1998 ; Krajíček 2010 ; Krajíček 2015 ; Pudlák 2021 ; Ben-Sasson et Impagliazzo 2010 ; Krajíček 2004b ; Pich et Santhanam 2021. Tous sont cités d'après l'article `[non lus]`, sauf Krajíček 2019, lu dans l'extraction locale aux p. 212, 320, 427–440.

## Ce que le carnet savait déjà

Requêtes tapées le 11 décembre 2026.
- **Par le sens** (`mots_sens.py -k 10`) :
  - « générateur de Nisan et Wigderson difficile pour Frege de profondeur bornée, conjecture de Razborov » : le [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|cadrage T2]] (« Ce qui manquait ») et le [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|blocage du 6 décembre]] (section T2) viennent en tête. Suivent [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|Lu, Santhanam et Tzameret]], le [[2 - Constatations du laboratoire/2026-12-03-resolution-lemme-de-commutation-par-codage|lemme de commutation]], les [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|formules itérées]], la clique monotone, la parité hors de AC⁰[p], la fiche 10 et le cadrage T1.
  - « argument par modèles non standard et principe des tiroirs pour borner des preuves de profondeur constante » : la fiche 10, le cadrage T2 (« Antériorité »), le lemme de commutation (« Ce qui se transporte »), le blocage du 6 décembre (« Témoin »), Lu et coauteurs, la taille par la largeur, la parité hors de AC⁰[p], et le cadrage T1.
  - « systèmes linéaires aléatoires sur F2 et CNF aléatoires difficiles pour AC0-Frege, itérabilité, bornes de circuits » : les formules itérées, le cadrage T2, la méthode de magnification, le lemme de commutation, Lu et coauteurs, la parité hors de AC⁰[p], le blocage du 6 décembre, Williams, ETH et la partie multilinéaire.
- **Par les mots** (`rg -i`) :
  - « khaniki » sur `fiches/` et `laboratoire/02_LITERATURE/` rend le blocage du 6 décembre, qui cite Khaniki 2022 « dans un cadre naturel », `[résumé seulement]`. Il rend aussi le cadrage T2 `[résumé seulement]`, la liste des lectures nécessaires (lignes « Générateurs de complexité des preuves » et « cadrage T2 ») et le panorama des bornes. Ce dernier ne mentionne qu'un autre travail, Arteche, Khaniki, Pich et Santhanam 2024.
  - « nisan.wigderson » : seulement le blocage du 6 décembre et le cadrage T2.
  - « ajtai » : le blocage du 6 décembre, la parité hors de AC⁰[p], le lemme de commutation, le cadrage T1, et les familles openai-math 170 et 184.
  - « paris.wilkie|non standard » : le blocage du 6 décembre et le cadrage T1.
- **Lus** : le cadrage T2 en entier ; le blocage du 6 décembre en entier ; le lemme de commutation pour ses questions, « Ce qui a débloqué », « Comment la preuve marche » et « Ce qui se transporte » ; les lignes du cadrage T1 sur Ajtai et le forcing ; le début de la fiche de Lu, Santhanam et Tzameret.
- **Bilan.** Le carnet connaissait Khaniki 2022 par son résumé, comme « une forme » pour AC⁰-Frege. Il ignorait trois choses : la méthode par modèles non standard, le fait que la difficulté vient tout entière du principe des tiroirs bijectif, et l'absence de toute condition de design sur A. Il ignorait aussi que les deux problèmes de Krajíček ne reçoivent qu'une réponse partielle.

## Relations proposées à l'orchestration

| Cible | Libellé |
|---|---|
| `2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md` | précise la case des générateurs : la borne de Khaniki 2022 contre AC⁰-Frege transporte le principe des tiroirs bijectif par la symétrie de f et ne passe pas à AC⁰[p]-Frege |
| `2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md` | précise l'antériorité de T2 et la condition de réexamen sur les générateurs : borne à chaque profondeur fixée, exposant non explicite, hors du seuil δ = ω(1/d) |
| `2026-12-03-resolution-lemme-de-commutation-par-codage.md` | s'appuie sur le minorant exponentiel du principe des tiroirs en profondeur bornée dont la fiche décrit le transport par restrictions adaptées |
| `2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante.md` | compare deux voies vers des formules difficiles en profondeur bornée : transport du principe des tiroirs par un modèle non standard, ou diagonalisation appuyée sur une borne de circuits |

## Non vérifié

- La condition « b ∉ Rng » dans la partie 2 du théorème 3.1 : elle est absente de l'extraction, et je l'infère du contexte.
- Le sens exact de « sub-exponential » dans la partie 1 et l'exposant obtenu en fonction de d. Le texte ne les précise pas, et la partie 1 n'est pas prouvée séparément.
- L'intervalle du lemme 4.2, v(1 ± v^{−1/3}), et la borne finale |π| ≤ 2^{e·n^{√t/2}} : ces formules sont abîmées dans l'extraction.
- La version du principe des tiroirs utilisée par le théorème 4.4 avec le théorème 2.3. Le lemme 4.5 demande une bijection, donc la forme bijective, mais l'énoncé 4.4 écrit seulement PHP^{n+1}_n.
- Les inférences du lecteur sur AC⁰[p]-Frege (Count_m ⇒ forme bijective, en preuves propositionnelles courtes) et sur la borne quasi polynomiale de la partie 2.
- La version CCC 2022 (LIPIcs) n'a pas été vue ; elle peut différer de la version ECCC lue.

## Sources

- E. Khaniki, « Nisan–Wigderson generators in Proof Complexity: New lower bounds », ECCC TR22-023, 19 février 2022, https://eccc.weizmann.ac.il/report/2022/023/ ; CCC 2022, LIPIcs 234, article 17, doi:10.4230/LIPIcs.CCC.2022.17. Copie locale dans `bibliotheque/03-complexite-des-preuves/khaniki-2022/` (hors git, SHA-256 a05d59a7…48b842851) `[lu]`. Texte extrait par Ghostscript.
- J. Krajíček, *Proof Complexity*, Cambridge University Press, 2019, extraction locale `bibliotheque/.extraits/krajicek-2019/pages/`, fichiers p0229 (corollaire 11.1.2), p0337 (lemme 15.4.1), p0445 à p0457 (§ 19.4 à 19.6, problèmes 19.4.5 et 19.6.1) `[lu]`.
- Les autres références de l'article, citées d'après lui `[non lu]`.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|Cadrage T2 · une famille difficile pour tous les crans : générateurs, principe du rang et formules diagonales]] (précise la case des générateurs : la borne de Khaniki 2022 contre AC⁰-Frege transporte le principe des tiroirs bijectif par la symétrie de f et ne passe pas à AC⁰[p]-Frege)
- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (précise l'antériorité de T2 et la condition de réexamen sur les générateurs : borne à chaque profondeur fixée, exposant non explicite, hors du seuil δ = ω(1/d))
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-03-resolution-lemme-de-commutation-par-codage|Résolution · Pourquoi un circuit peu profond s’effondre-t-il quand on fixe au hasard la plupart de ses entrées, et comment le prouver par un simple comptage ?]] (s'appuie sur le minorant exponentiel du principe des tiroirs en profondeur bornée dont la fiche décrit le transport par restrictions adaptées)
- compare : [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|Résolution · Peut-on montrer sans hypothèse qu'une formule n'est pas facile à prouver, sans savoir si elle est vraie ?]] (compare deux voies vers des formules difficiles en profondeur bornée : transport du principe des tiroirs par un modèle non standard, ou diagonalisation appuyée sur une borne de circuits)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-resolution-generateurs-de-nisan-wigderson-contre-ac0-frege.md`](../../../fiches/2026-12-11-resolution-generateurs-de-nisan-wigderson-contre-ac0-frege.md)
