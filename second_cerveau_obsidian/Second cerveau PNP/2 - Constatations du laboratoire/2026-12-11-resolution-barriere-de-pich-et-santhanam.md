---
aliases:
  - "Résolution · Peut-on démontrer efficacement qu'une formule tirée au hasard n'a pas de preuve courte ?"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-resolution-barriere-de-pich-et-santhanam.md"
---

# Résolution · Peut-on démontrer efficacement qu'une formule tirée au hasard n'a pas de preuve courte ?

Statut — Résultat publié (Pich et Santhanam, FOCS 2019, p. 1305–1324 d'après la bibliographie du carnet ; version FOCS non vue). Lu en entier le 11 décembre 2026 dans la version du dépôt Oxford ORA datée du 5 avril 2019 (34 pages), par un lecteur (agent Claude Opus) ; PDF téléchargé avec l'accord de l'auteur du carnet (« Oui, télécharge-les »). Aucun contradicteur. Cette fiche sert à l'étape 0 du cadrage de T2.  
Relevé — 2026-12-11  
Mots-clés — barrière de Pich et Santhanam, analogue des preuves naturelles, complexité des preuves, programme de Cook–Reckhow faisable, formules de borne inférieure de preuve, lb_R, formules de table de vérité, tt(f, s), conjecture de Rudich, demi-bits, MCSP, hypothèse de Feige non déterministe, 3-CNF aléatoires de densité linéaire, MKTP, complexité KT, ensembles touchants succincts, tautologies touchantes, tautologies pseudo-aléatoires, système de preuve avec conseil, Frege étendu, théorème à double perte, dérandomisation, Klivans–van Melkebeek, système optimal infiniment souvent, réflexion  
Concepts — barriere, borne, meta, transfert  
Repasse — 2026-12-11, lecteur de l'étape 0 T2 (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Peut-on démontrer efficacement qu'une formule tirée au hasard n'a pas de preuve courte ?** Pas dans tous les cas, et l'article le démontre sans hypothèse pour une loi précise. Il existe un système de preuve (avec quelques bits de conseil) tel qu'aucun système, quel qu'il soit, ne prouve en taille polynomiale, pour la plupart des fonctions booléennes tirées au hasard, que la formule « cette fonction n'a pas de petit circuit » est difficile pour ce système. La preuve ne dit pas quel est ce système.

**Que démontrent Pich et Santhanam, exactement ?** Trois énoncés.
- Le théorème 1 (théorème 5) : la conjecture de Rudich n'admet pas de preuves propositionnelles faisables, sans condition.
- Le théorème 2 (corollaire 3) : sous la conjecture de Rudich, l'hypothèse de Feige non déterministe, qui dit que les 3-CNF aléatoires à ⌈ΔN⌉ clauses sont difficiles, n'en admet pas non plus.
- Le théorème 3 (théorèmes 7 et 8) : sous la conjecture de Rudich, ou bien Frege étendu ne prouve efficacement aucune borne de circuits tt(f_n, n^k), ou bien il existe des tautologies difficiles pour Frege étendu dont aucun système ne prouve efficacement la difficulté. Avec une hypothèse de dérandomisation, ces tautologies forment un ensemble engendré en temps polynomial.

**Une famille explicite, comme le principe du rang ou Tseitin, tombe-t-elle sous cette barrière ?** Non, d'après l'article lui-même. Pour toute suite de tautologies calculable efficacement, il suffit d'ajouter ses formules de borne inférieure comme axiomes pour obtenir un système qui les prouve en une ligne (p. 6). La barrière ne vaut que pour des lois aléatoires et pour une large part de leurs tirages. `[Inférence du lecteur]` Elle ne dit donc rien d'une famille explicite unique ; elle dit seulement qu'une méthode qui marcherait aussi pour presque toutes les tables de vérité serait vouée à l'échec.

## En mots simples

On veut prouver qu'une formule n'a pas de preuve courte. Les auteurs posent la question en sens inverse : ce genre d'affirmation, « cette formule n'a pas de preuve courte », est-il lui-même facile à prouver ?

Ils prennent la formule la plus naturelle : « la fonction tirée au hasard n'a pas de petit circuit ». Elle est vraie presque toujours, par comptage. La conjecture de Rudich dit qu'elle est aussi presque toujours difficile à prouver.

Le résultat est un piège à deux portes.
- Si la conjecture de Rudich est fausse, un système bien choisi prouve vite une bonne part de ces formules. Les formules « pas de preuve courte » sont alors fausses, et aucun système correct ne les prouve.
- Si la conjecture est vraie, on fabrique des tables de vérité qui ressemblent à des tables aléatoires pour tout test non déterministe, mais dont la formule a une preuve courte. Un système qui prouverait vite « pas de preuve courte » pour presque toutes les tables fournirait un test qui les distingue.

Dans les deux cas, la difficulté ne se démontre pas efficacement. La conjecture de Rudich se défait d'elle-même : sa vérité entraîne son indémontrabilité faisable.

C'est l'exact décalque des preuves naturelles. Un test rapide et vrai pour beaucoup de tables ne peut pas écarter toutes les tables pseudo-aléatoires. Ici, « rapide » veut dire « vérifiable par un circuit non déterministe », et les tables pseudo-aléatoires sont celles qui ont une preuve courte.

Dans la métaphore de Floki, on ne peut pas dresser efficacement la carte des récifs d'un océan tiré au hasard : certains récifs sont des leurres posés exprès, indiscernables des vrais.

## Ce qui a débloqué

- **Familles** — logique, contradiction
- **Sphère de départ** — logique et preuve (complexité des preuves : peut-on prouver efficacement qu'une tautologie n'a pas de preuve courte dans un système donné)
- **Transformation** — l'ensemble des tables de vérité y pour lesquelles un système S prouve brièvement « tt(fn(y), n^c) n'a pas de R-preuve courte » devient une propriété des tables, dense et décidable par circuits non déterministes de taille polynomiale ; la correction de S l'oblige à éviter un ensemble touchant de tables faciles pour R, ce qu'interdit la conjecture de Rudich
- **Sphère d’accueil** — complexité et algorithmes (pseudo-aléa : ensembles touchants succincts contre les circuits non déterministes, MCSP, preuves naturelles NP/poly), information (complexité de Kolmogorov bornée en temps KT, pour la variante des 3-CNF)
- **Outil** — les tautologies touchantes faciles pour R (définition 11 et lemme 2), confrontées à la correction de S — ancrage : « Un système qui prouverait vite « pas de preuve courte » pour presque toutes les tables fournirait un test qui les distingue. »
- **Hypothèse qui rend l’outil applicable** — la conjecture de Rudich, employée trois fois : la table de MCSP[n^c] n'a pas de petit circuit, ce qui rend R correct ; des ensembles touchants succincts existent (proposition 3) ; une table aléatoire a rarement une R-preuve courte (condition v) — ancrage : « La conjecture de Rudich dit qu'elle est aussi presque toujours difficile à prouver. »
- **Forme d’obstacle levé** — on ne sait pas si les formules de borne inférieure de preuve sont des tautologies ; le pari à deux issues sur la conjecture de Rudich rend le résultat inconditionnel — ancrage : « Dans les deux cas, la difficulté ne se démontre pas efficacement. »
- **Ce que l’outil ne donne pas** — un système nommé (le système R du théorème 1 existe sans être identifié) ; une barrière pour une suite explicite de tautologies ; une barrière pour la résolution, Frege de profondeur bornée ou un système algébrique ; une borne inférieure de preuve pour une tautologie connue ; la conclusion pour Frege étendu sans le théorème à double perte
- **Rapport aux barrières** — relativisation : non analysé (citée p. 2 comme historique, Baker, Gill et Solovay 1975) ; preuves naturelles : sans objet (l'article établit l'analogue de cette barrière en complexité des preuves, il n'y est pas soumis comme méthode) ; algébrisation : non analysé (absente du texte)

## Définitions exactes

- **Système de preuve propositionnel** (définition 1). Une relation R(x, y) calculable en temps polynomial telle que x ∈ TAUT si et seulement s'il existe y avec R(x, y). TAUT est l'ensemble des DNF tautologiques. **Avec conseil** (définition 2) : R(x, y, z), avec pour chaque n un mot w_n de longueur a(n) qui rend R correct et complet à la longueur n. Proposition 2 : NP ⊆ coNP/poly si et seulement s'il existe un système polynomialement borné à conseil polynomial.
- **tt(f, s)** (définition 3). La DNF de taille Õ(2ⁿ s³) sur Õ(s) variables qui dit que f, donnée par sa table, n'a pas de circuit booléen de taille s.
- **lb_R(φ, s)** (définition 4). La DNF de taille poly(|φ| + s) qui dit que φ n'a pas de R-preuve de taille s. Avec conseil : lb_R(φ, s, w) (définition 5).
- **Conjecture de Rudich** (section 2.3). Il existe c > 0 tel que tout langage L ∈ NSIZE(poly) contenu dans le complémentaire de MCSP[n^c] est 1/N^{ω(1)}-clairsemé. Ici N est la longueur de la table et n = ⌊log N⌋. Le surlignement du complémentaire est perdu dans l'extraction, mais le texte le confirme : un tel ensemble ne contient que des tables de fonctions difficiles.
- **Hypothèse de Feige non déterministe** (section 2.3, attribuée à O'Donnell). U_{Δ,N} tire ⌈ΔN⌉ clauses de 3 littéraux, chaque littéral uniforme et indépendant parmi les 2N littéraux. Pour toute constante Δ > 0, tout L ∈ NSIZE(poly) contenu dans les 3-CNF insatisfaisables vérifie Pr_{φ∼U_{Δ,N}}[L(φ) = 1] = o(1).
- **Preuves faisables de la conjecture de Rudich** (définition 7). Pour tout entier d assez grand et tout système R à conseil polynomial, il existerait un système S tel que, pour une fraction 1 − o(1) des f_n, lb_R(tt(f_n, n^d), m^d, w_m) ait des S-preuves de taille polynomiale, avec m = |tt(f_n, n^d)|. S peut dépendre de R. La définition 8 fait de même pour U_{Δ,N} ; la définition 15 pour la formule random(y, s), qui dit que KT(y) > s.
- **Ensemble ε-touchant** (définition 9). H_N ⊆ {0,1}^N rencontre tout ensemble ε-dense calculable par circuits (non déterministes) de taille t. Il est **s-succinct** si chaque y ∈ H_N est la table d'une fonction à circuits de taille s.
- **Tautologies touchantes faciles pour R** (définition 11). W = ∪_N f(H_N), avec f calculable en temps polynomial et H_N touchant, telle que : presque tous les éléments de W sont des tautologies ; ils ont des R-preuves de taille s ; f(y) est une tautologie avec probabilité 1 − 1/N^{ω(1)} pour y uniforme ; f(y) a une R-preuve de taille s avec probabilité o(1) seulement.

## Les énoncés

- **Théorème 1 (théorème 5), sans condition.** « Rudich's Conjecture does not admit feasible propositional proofs. » Autrement dit, il existe un système R à conseil polynomial et un d tels qu'aucun système S ne prouve en taille polynomiale lb_R(tt(f_n, n^d), m^d, w_m) pour une fraction 1 − o(1) des fonctions f_n uniformes. Les auteurs ajoutent, après la preuve, que l'impossibilité s'étend aux systèmes S à conseil polynomial.
  - Loi : f_n uniforme sur les fonctions à n entrées, c'est-à-dire une table uniforme de N = 2ⁿ bits.
  - Formule : tt(f_n, n^d), de taille m = Õ(2ⁿ n^{3d}).
  - Borne visée : R-preuves de taille m^d.
- **Lemme 3, sous la conjecture de Rudich.** « If Rudich's Conjecture holds, then Rudich's Conjecture does not admit feasible propositional proofs. » Le système R est celui du lemme 2, sans conseil. Il accepte la preuve exponentielle par table de vérité de toute tautologie, et accepte en plus le code d'un circuit C de taille n^c comme preuve de tt(fn(z_N ⊕ y), n^c) quand fn(y) = f_C. Ici z_N est la table de MCSP[n^c] elle-même. On prend d = c, la constante de la conjecture.
- **Corollaire 2 (corollaire 1).** Sous la conjecture de Rudich, il existe un système R et une suite échantillonnable de lois D_N : on tire f_n uniforme et l'on sort tt(f_n, n^k). Avec probabilité 1 − 1/N^{ω(1)}, la formule est une tautologie sans R-preuve de taille poly(N), « but there is a constant k such that no pps S has polynomial-size proofs of lb_R(φ_N, |φ_N|^k) ».
- **Théorème 2 (corollaire 3).** « Assuming Rudich's Conjecture, Nondeterministic Feige's Hypothesis does not admit feasible propositional proofs. »
  - Loi : U_{Δ,N}, 3-CNF à N variables et ⌈ΔN⌉ clauses. La densité est linéaire et la largeur vaut 3 ; le résumé dit « k-CNFs » mais le corps ne traite que k = 3.
  - Chaîne de preuve :
    - lemme 4 : codage des 3-CNF en mots, pour Δ entier assez grand et N puissance de 2 ; une 3-CNF satisfaisable a KT ≤ |g(φ)| − ΔN/12 ;
    - lemme 5 : des preuves faisables de Feige donnent des preuves faisables de l'hypothèse MKTP[N − γN/log N], pour γ < 1/(200Δ) ;
    - théorème 6 : pour 1/2 > γ > 0, il existe δ > 0 tel que, si l'hypothèse MKTP[δN/log N] est vraie, l'hypothèse MKTP[N − γN/log N] n'admet pas de preuves faisables ;
    - proposition 5 : la conjecture de Rudich implique l'hypothèse MKTP[s] pour s = (log N)^{ω(1)}.
  - Note 2 : une hypothèse beaucoup plus faible suffirait, le problème ouvert 3 de Rudich 1997 sur l'étirement des demi-bits.
- **Théorème 7 (double perte, forme probabiliste).** Sous la conjecture de Rudich, au moins une des deux assertions est vraie :
  1. aucune suite {f_n} n'a de EF-preuves de taille polynomiale de tt(f_n, n^k) pour tout k ;
  2. aucun système Q ne prouve en taille polynomiale lb_EF(tt(f_n, n^k), m^k) pour une fraction 1/2^{O(n)} des f_n, pour toutes les constantes k et tout n assez grand.
- **Théorème 8 (double perte, forme explicite ; théorème 3).** On suppose la conjecture de Rudich et E ⊄ io-NSIZE(2^{εn}) pour un ε > 0. Alors, ou bien l'assertion 1 ci-dessus est vraie, ou bien, pour tout k et tout système Q, un algorithme polynomial sur l'entrée 1^N sort un ensemble S_N de tables tel que, pour tout N assez grand, il existe F ∈ S_N vérifiant trois conditions : tt(fn(F), n^k) est une tautologie ; elle n'a pas de EF-preuve de taille N^k ; lb_EF(tt(fn(F), n^k), N^k) n'a pas de Q-preuve de taille N^{k²}. Les auteurs disent que la même preuve donne le résultat pour Frege.
- **Lemme 6 (ou exclusif).** Une EF-preuve de taille s de tt(f_n, 3n^k) et un circuit de taille n^k pour g_n donnent une EF-preuve de taille 2s + K·2ⁿ de tt(f_n ⊕ g_n, n^k). Les auteurs notent que le lemme vaut aussi pour la résolution.
- **Théorème 9 (d'après Cook).** Pour P et Q qui simulent EF, P n'a pas de preuves de taille polynomiale de lb_Q(n^{log n}, φ_n), sauf si toute suite de tautologies à Q-preuves polynomiales a des P-preuves de taille n^{O(log n)}.
- **Théorèmes 10 et 11.**
  - L'échec du programme de Cook–Reckhow faisable (un système P dont aucun système Q ne prouve brièvement les bornes lb_P(φ_n, n^t), pour aucune suite de tautologies et aucun t ∈ ω(1)) entraîne l'existence d'un système optimal infiniment souvent.
  - Si aucun système optimal n'existe, alors pour tout Q il existe P dont Q ne prouve brièvement aucune borne lb_P(φ_n, n^t).

## Comment la preuve marche

1. **Le système R du lemme 2.** Sous la conjecture de Rudich, la table z_N de MCSP[n^c] n'a pas de circuit polynomial. Par la proposition 3, il existe des ensembles 1/N^k-touchants H_N formés de tables à circuits de taille n^c, contre les circuits non déterministes de taille N^k. Leur translaté H′_N = H_N ⊕ z_N est encore touchant.
   - Chaque table de H′_N est difficile, car fn(z_N) = fn(y ⊕ z_N) ⊕ fn(y).
   - Le circuit de y en est donc une preuve courte, que R accepte.
   - W = f(H′_N), avec f(x) = tt(fn(x), ⌊log |x|⌋^c), est un ensemble de tautologies touchantes faciles pour R.
   - Les tables aléatoires ont rarement une R-preuve courte. Sinon, l'ensemble des y dont f(y) a une R-preuve courte serait une propriété dense, NP et utile, contre la conjecture de Rudich.
2. **Le lemme 3.** Supposons que S prouve brièvement lb_R(f(y), …) pour une fraction 1 − o(1) des y. L'ensemble L_S de ces y est dense et décidable en NSIZE(N^k) : on devine la S-preuve et on la vérifie. Il rencontre donc H′_N. Mais pour y ∈ H′_N, f(y) a une R-preuve courte : lb_R(f(y), …) est faux, et S, correct, ne le prouve pas. Contradiction.
3. **Le théorème 1, par deux cas.** Si la conjecture de Rudich est vraie, le lemme 3 conclut. Si elle est fausse, un langage NP/poly de tables difficiles est 1/N^a-dense infiniment souvent. Une amplification par blocs le rend (1 − 1/e)-dense : on concatène N^a blocs et l'on accepte si un bloc est accepté. Il en sort un système R à conseil N² qui prouve en taille quadratique tt(fn(u), n²) pour une fraction 1 − 1/e des u. Les formules lb_R correspondantes sont alors fausses pour une part constante des tables, et aucun S correct ne les prouve pour une fraction 1 − o(1).
4. **Le théorème 2.** On réduit au cas de la complexité KT : une 3-CNF satisfaisable se comprime (lemme 4), donc « φ est KT-aléatoire » implique « φ est insatisfaisable ». Le reste suit le schéma des lemmes 2 et 3 avec des ensembles touchants de mots de faible KT.
5. **Le théorème 3.** Si EF prouve tt(f_n, n^k) pour une suite f_n, le lemme 6 permet de prendre R = EF dans le lemme 2. Le générateur de Klivans et van Melkebeek (théorème 4) dérandomise ensuite les trois conditions, car chacune se teste par un circuit co-non déterministe de taille polynomiale.

## Le sens exact de « analogue des preuves naturelles »

Correspondance lue dans la preuve du lemme 3 :

| Preuves naturelles (Razborov et Rudich 1997) | Pich et Santhanam 2019 |
|---|---|
| propriété des fonctions | L_S : les tables y pour lesquelles S prouve brièvement lb_R(tt(fn(y), n^c), m^c) |
| largeur : la propriété contient une fraction 1/N^{O(1)} des tables | la définition 7 demande une fraction 1 − o(1) des tables ; la preuve n'utilise qu'une densité qui dépasse 1/N^k (ensemble 1/N^k-touchant) |
| constructivité : décidable en temps poly(N) | L_S ∈ NSIZE(N^k) : S-preuves de taille N^a, vérifiées par un circuit ; c'est la constructivité « NP/poly » de Rudich 1997, pas la constructivité déterministe |
| utilité : exclut les fonctions de petits circuits | correction de S : L_S évite les tables dont la formule est facile pour R, c'est-à-dire les éléments de H′_N |
| hypothèse : générateurs pseudo-aléatoires, fonctions à sens unique | conjecture de Rudich, équivalente par la proposition 3 à l'existence d'ensembles touchants succincts contre NSIZE ; les objets pseudo-aléatoires sont les tautologies touchantes, « analogues des fonctions pseudo-aléatoires » (p. 9) |

`[Inférence du lecteur]` Le décalage essentiel tient en deux points. La constructivité est non déterministe, et la propriété porte sur des formules plutôt que sur des fonctions. Ce que la barrière réfute, ce n'est pas une technique de preuve dans R : c'est la possibilité qu'un système S quelconque certifie brièvement la difficulté pour R d'une large part d'une loi naturelle. Le pseudo-aléa ne se trouve ni dans R ni dans S. Il se trouve dans l'ensemble des tables touchantes, qui sont faciles pour R et que S ne distingue pas des tables aléatoires.

## Ce que la barrière interdit et ce qu'elle laisse passer

**Interdit, d'après l'article :**
- pour un système R construit (théorème 1, avec conseil, non identifié ; lemme 3, sans conseil, sous la conjecture de Rudich), tout système S, même à conseil, qui prouve en taille polynomiale les bornes lb_R pour une fraction 1 − o(1) des formules tt(f_n, n^d) aléatoires ;
- sous la conjecture de Rudich, la même chose pour les 3-CNF aléatoires de densité linéaire ;
- pour Frege étendu, la même chose si EF prouve brièvement au moins une famille de bornes de circuits tt(f_n, n^k) pour tout k (théorème 7). Avec la dérandomisation, l'interdit vaut aussi pour au moins un élément d'un ensemble de taille polynomiale, engendré en temps polynomial (théorème 8).

**Laissé passer, d'après l'article :**
- **Toute suite explicite unique.** Ajouter lb_R(φ_n, |φ_n|^k) comme axiomes à Frege étendu donne un système correct qui les prouve (p. 6). Les auteurs en concluent qu'il faut des tautologies difficiles non calculables efficacement, d'où le choix de lois aléatoires.
- **Les bornes déjà faisables.** Cook et Pitassi 1990, puis Bellantoni, Pitassi et Urquhart 1991 : Frege étendu prouve efficacement les bornes de la résolution et de Frege de profondeur bornée pour le principe des tiroirs (p. 5–6).
- **Les preuves de taille superpolynomiale** de la difficulté, et les raisonnements hors du cadre propositionnel faisable. Les auteurs suggèrent de « sortir d'un état d'esprit finitiste » (p. 10).

`[Inférence du lecteur]` **Pour nos familles.**
- Le principe du rang, la 3-coloration des graphes de Mycielski généralisés et Tseitin sont des suites explicites, une formule par taille. La barrière, dans sa forme démontrée, ne s'applique à aucune d'elles.
- Le système R visé est fort : il doit au moins accepter le circuit d'une table comme preuve de sa difficulté. Rien n'est dit pour la résolution, le calcul polynomial ou AC⁰[p]-Frege.
- Ce qu'elle interdit, c'est une preuve qui marcherait aussi pour presque toutes les instances d'une loi naturelle, si cette loi est celle des tables de vérité ou des 3-CNF aléatoires.
- Une méthode de borne de Tseitin qui ne regarde que la structure du graphe n'est pas visée. Elle le serait si elle s'étendait telle quelle aux 3-CNF aléatoires contre un système fort à conseil.
- Le théorème 8 resserre l'écart. Même un ensemble de taille polynomiale engendré en temps polynomial contient une instance dont la difficulté n'est pas faisablement démontrable. « Explicite », au sens d'une formule unique et nommée par taille, reste hors d'atteinte de la barrière.

`[Inférence du lecteur]` **Les formules diagonales.**
- L'article est antérieur aux formules itérées de Santhanam et Tzameret 2021 et aux formules diagonales de Lu, Santhanam et Tzameret 2025 ; il n'en parle pas.
- Ces formules sont explicites, une par taille : la remarque des axiomes ajoutés s'y applique, et elles échappent à l'énoncé de la barrière.
- Mais elles sont elles-mêmes des formules lb, le type d'objet dont la barrière parle. Le lemme 3 est déjà un résultat de difficulté pour des formules lb_R, obtenu par un pari à deux issues. Santhanam et Tzameret le lisent ainsi : les tables aléatoires sont un point fixe de lb²_R.
- Le théorème 9 est une barrière d'un autre type, pertinente pour ces formules. Un système ne prouve pas brièvement les bornes d'un système plus fort que lui, sauf s'il le simule presque.

## Le « lemme 3 » et ce que Santhanam et Tzameret en renforcent

- **Lemme 3, ici.**
  - Pour le système R fixé du lemme 2, sous la conjecture de Rudich, aucun système S ne prouve brièvement lb_R(tt(f, n^c), m^c) pour une fraction 1 − o(1) des f.
  - Comme ces formules sont des tautologies sous la même conjecture, on en tire que lb_R(lb_R(tt(f, n^c), m^c), poly) est une tautologie pour la plupart des f, avec S = R.
- **Santhanam et Tzameret 2021**, lus dans leur introduction (théorème 1.3, et la phrase qui dit que Pich et Santhanam ont montré « implicitly » que la loi des tables aléatoires est un point fixe de lb²_R pour tout système non uniforme assez fort qui simule Frege étendu), et par la [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|fiche des formules itérées]] pour le théorème 4.12.
  - Ils passent d'un seul cran de lb à tout nombre fixe k de crans.
  - Ils prennent un système concret qui simule Frege étendu, au lieu du système construit du lemme 2.
  - Leur conclusion porte sur R lui-même et non sur tout système S.
- `[Inférence du lecteur]` Les deux résultats ne sont pas comparables terme à terme.
  - Le lemme 3 quantifie sur tous les systèmes S, mais ne vaut que pour un cran.
  - Le théorème 4.12 vaut pour tous les crans, mais seulement contre R.
  - La numérotation « k = 2 » de la fiche voisine compte lb⁰ = φ : la formule lb² est vraie exactement quand lb¹ n'a pas de R-preuve courte.
  - Le passage au système « tout système assez fort » de leur introduction est une extension. L'argument du lemme 3 se transporte à tout R′ qui simule le R du lemme 2, car les tautologies touchantes restent faciles pour R′.

## Ce que les auteurs laissent ouvert

L'article n'a pas de liste formelle de problèmes. Il laisse, dans le texte :
- l'identité du système R du théorème 1 : « we are unable to say what R is » (p. 10) ;
- laquelle des deux branches du théorème à double perte vaut pour Frege étendu et pour Frege ;
- le problème ouvert 3 de Rudich 1997 (étirer les demi-bits), qui suffirait pour le théorème 2 et « seems within reach of current techniques » (note 2) ;
- la construction de tautologies pseudo-aléatoires ou touchantes à partir de l'hypothèse de Feige non déterministe : « we have no idea how to do this » (p. 11) ;
- le lien entre les conjectures sur les générateurs de complexité des preuves et des hypothèses de complexité, qualifié de non connu (p. 12) ;
- la propriété de disjonction faisable pour Frege et Frege étendu, « not well understood » (p. 12) ;
- la preuve, sans condition, que la théorie PV₁ ne prouve pas la conjecture de Rudich, renvoyée à une version complète (p. 12) ;
- l'adaptation à la version plus faible de l'hypothèse de Feige, annoncée sans preuve (p. 15) ;
- la question de Beame et Pitassi 1998 sur un analogue des preuves naturelles en complexité des preuves, à laquelle l'article répond dans un cadre précis.

## Ce que cela donne pour la route des preuves

`[Inférence du lecteur]`
- **La ligne « preuves naturelles : soumis » du cadrage de T2 doit être nuancée.** La barrière est démontrée pour des lois aléatoires et pour un système fort construit, pas pour une famille explicite. Les questions (a) et (b) du cadrage portent sur une famille explicite, le principe du rang, dans un système fixé (le Nullstellensatz ou PCR). Elles ne tombent pas sous la barrière telle qu'elle est démontrée.
- **Le piège à éviter est précis.** Une méthode de borne qui s'appliquerait aussi aux 3-CNF aléatoires de densité linéaire, contre un système aussi fort que celui du lemme 2, serait visée. Une méthode qui exploite une structure algébrique propre à la famille, le rang ou une obstruction topologique, ne l'est pas.
- **Le pari à deux issues revient pour la troisième fois.** Il apparaît ici, dans les formules itérées, puis dans les formules diagonales. La carte à quatre cases du cadrage gagne un lien : la case « formules diagonales » hérite de ce mécanisme, et sa difficulté pour les tables aléatoires est démontrée sous la conjecture de Rudich.
- **Pour Frege étendu, le théorème à double perte met un prix sur les générateurs.** Si Frege étendu prouvait brièvement une seule famille de bornes de circuits, alors la difficulté de ses tautologies aléatoires deviendrait indémontrable faisablement. La conjecture de Razborov sur les générateurs, qui interdit ces preuves, est donc la branche « optimiste » pour le programme de Cook–Reckhow.

## Travaux antérieurs employés

Razborov et Rudich 1997 (preuves naturelles) ; Rudich 1997 (super-bits, demi-bits et preuves naturelles NP/qpoly ; conjecture et problème ouvert 3) ; Razborov 1995 (indémontrabilité des bornes de circuits) ; Cook et Reckhow 1979 ; Cook et Krajíček 2007 (systèmes à conseil) ; Feige 2002 ; O'Donnell 2016 (communication personnelle) ; Hirahara et Santhanam 2017 (réduction en moyenne de SAT à MCSP, théorème 38) ; Allender 2001 (complexité KT) ; Klivans et van Melkebeek 2002 (générateur, théorème 4) ; Nisan et Wigderson 1994 ; Cook et Pitassi 1990 ; Bellantoni, Pitassi et Urquhart 1991 ; Krajíček 2019 (théorème 8.4.3, réflexion) ; Krajíček et Pudlák 1989 (théorème 5.1, d'après Cook) ; Cook 1975 ; Grochow et Pitassi 2018 ; Alekhnovich, Ben-Sasson, Razborov et Wigderson 2004 ; Krajíček 2011 ; Krajíček 2004 ; Razborov 2015 ; Aaronson 2003 ; Beame et Pitassi 1998 ; Müller et Pich 2017 ; Krajíček et Pudlák 1998 ; Bonet, Pitassi et Raz 2000 ; Baker, Gill et Solovay 1975. Tous sont cités d'après l'article `[non lus]`.

## Ce que le carnet savait déjà

Requêtes tapées le 11 décembre 2026.
- `mots_sens.py -k 10`, trois questions.
  - « analogue des preuves naturelles en complexité des preuves : un système ne prouve pas efficacement les bornes inférieures pour des tautologies aléatoires ». Rendu : la fiche des formules itérées, le blocage du 6 décembre, le cadrage de T2, la fiche 09, la fiche de Lu, Santhanam et Tzameret, puis Williams, la géométrie de la complexité, MA_EXP, la magnification et la taille par la largeur.
  - « conjecture de Rudich : la plupart des fonctions booléennes n'ont pas de preuve courte de difficulté, demi-bits, MCSP ». Rendu : la [[1 - Fiches de fond/03-preuves-naturelles|fiche 03 des preuves naturelles]] au rang 1, la veille Liu–Pass, la sensibilité par le spectre, deux notes de concepts, le blocage de la séparation algébrique, et la fiche des formules itérées.
  - « hypothèse de Feige non déterministe : réfuter des 3-CNF aléatoires de densité linéaire ». Rendu : l'ETH vue comme un permanent creux (section « Non vérifié »), la fiche des formules itérées, la taille par la largeur, l'ETH par déformation, et la fiche de Lu et coauteurs.
- `rg -i "pich"` sur `fiches/` : 20 fichiers. Les mentions de cet article se trouvent dans le [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|blocage du 6 décembre]] (T2, « preuves naturelles : soumis », `[résumé seulement]`), le [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|cadrage de T2]] (antériorité et barrières), la fiche des formules itérées (lemme 3 et théorème 4.12) et la fiche de Lu, Santhanam et Tzameret (une seule citation). Les autres fichiers portent sur la magnification d'Oliveira, Pich et Santhanam.
- `rg -il "rudich"` : 11 fiches, dont la fiche 03 ; aucune ne traite la conjecture de Rudich sur les preuves de difficulté. `rg -il "feige"` : trois fiches, sur les PCP et IP = PSPACE, sans l'hypothèse de Feige.
- Lues en entier : le cadrage de T2, le blocage du 6 décembre, la fiche 03, la fiche 09, la fiche des formules itérées et la fiche de Lu, Santhanam et Tzameret.
- **Bilan.** Le carnet connaissait l'article par un résumé d'une phrase et le classait comme barrière de T2. Il ne connaissait ni les énoncés exacts, ni le rôle des systèmes à conseil, ni le pari à deux issues du théorème 1, ni la remarque des axiomes ajoutés qui exclut les familles explicites, ni le théorème à double perte pour Frege étendu.

## Relations proposées à l'orchestration

| Cible | Libellé |
|---|---|
| `03-preuves-naturelles.md` | prolonge la barrière des preuves naturelles à la complexité des preuves, avec une constructivité non déterministe et des tautologies touchantes à la place des générateurs |
| `2026-12-11-resolution-formules-de-borne-inferieure-iterees.md` | éclaire le théorème 4.12 : le lemme 3 en est le premier cran, contre tout système vérificateur mais pour un système construit |
| `2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md` | précise le rapport aux barrières de T2 : la barrière vaut pour des lois aléatoires et un système fort, pas pour une suite explicite comme le principe du rang |
| `2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md` | précise la ligne « preuves naturelles : soumis » de T2, lue jusque-là par résumé |
| `09-complexite-preuves.md` | prolonge le programme de Cook–Reckhow par sa version faisable et par l'obstacle démontré pour des tautologies aléatoires |

## Non vérifié

- **Écarts possibles avec la version FOCS 2019**, que je n'ai pas vue : numérotation des théorèmes (la version ORA a des doublons, théorème 1 = théorème 5, théorème 2 = corollaire 3, théorème 3 = théorème 8), présence de la preuve pour PV₁, de la section 6 (systèmes optimaux) et du lemme 6. Les pages 1305–1324 viennent de la bibliographie du carnet.
- **Formules abîmées par l'extraction.** Le surlignement des complémentaires est perdu dans les énoncés de la conjecture de Rudich et de l'hypothèse de Feige (je les ai rétablis d'après le texte voisin). Plusieurs exposants sont perdus. Dans le lemme 2, la table z_N est dite « de MCSP[m^c] » alors que le contexte demande n^c.
- **La fraction du théorème 7 (2).** L'extraction donne « 1/2^{O(n)} ». C'est cohérent avec la propriété 1/N^k-touchante employée dans la preuve, mais un signe « 1 − » perdu n'est pas exclu.
- **Théorème 3 contre théorème 8.** L'énoncé de l'introduction dit « most φ ∈ S_N » et semble rendre S_N indépendant du système S. Le théorème 8 dit « there is F ∈ S_N » et fait dépendre S_N de k et de Q ; la preuve donne « most F in S_N ».
- **Coquilles relevées.** « S to depend on S » (p. 6, lire R) ; « analogous to the proof of Theorem 2 » (p. 11, lire théorème 1) ; « using Definition 14 » dans le lemme 2 (lire définition 3) ; « applying Lemma 5 » dans la preuve du corollaire 3 (lire théorème 6) ; « |g(u)| − N₀/12 » dans le lemme 5 au lieu de ΔN₀/12.
- **Le résumé annonce des « k-CNFs »**, le corps ne traite que des 3-CNF ; le lemme 4 exige Δ entier assez grand alors que l'hypothèse porte sur tout Δ > 0.
- **Le corollaire 2** dit « no pps S has polynomial-size proofs » sans préciser la fraction des φ_N ; le lemme 3 ne donne que l'échec sur une fraction 1 − o(1), ou, d'après la preuve, sur toute fraction qui dépasse 1/N^k.
- **Santhanam et Tzameret 2021** : je n'ai lu que leur introduction, dans une extraction faite pour l'occasion ; la section 4, où se trouve le théorème 4.12, est illisible dans l'extraction. La mention explicite du « lemme 3 » vient de la fiche voisine.
- **La clé « Rudich 1997 »** de la bibliographie du carnet renvoie aux preuves naturelles de Razborov et Rudich ; l'article « Super-bits, Demi-bits, and NP/qpoly-natural Proofs » demande une clé distincte.

## Sources

- J. Pich et R. Santhanam, « Why are Proof Complexity Lower Bounds Hard? », FOCS 2019 ; version du dépôt Oxford ORA du 5 avril 2019, https://ora.ox.ac.uk/objects/uuid:b038d171-928d-4dfe-abf5-a6fdb03217b2 ; copie locale dans `bibliotheque/03-complexite-des-preuves/pich-santhanam-2019/` (hors git, SHA-256 f6d0147c…6e2b858) `[lu]`. Texte extrait par Ghostscript.
- R. Santhanam et I. Tzameret, ECCC TR21-138, introduction relue pour le lien avec le lemme 3 `[lu en partie]`.
- Les références de l'article, citées d'après lui `[non lu]`.

## Liaisons

- prolonge : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (prolonge la barrière des preuves naturelles à la complexité des preuves, avec une constructivité non déterministe et des tautologies touchantes à la place des générateurs)
- éclaire : [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|Résolution · Une formule qui dit « la précédente n'a pas de preuve courte » peut-elle être facile ?]] (éclaire le théorème 4.12 : le lemme 3 en est le premier cran, contre tout système vérificateur mais pour un système construit)
- précise : [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|Cadrage T2 · une famille difficile pour tous les crans : générateurs, principe du rang et formules diagonales]] (précise le rapport aux barrières de T2 : la barrière vaut pour des lois aléatoires et un système fort, pas pour une suite explicite comme le principe du rang)
- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (précise la ligne « preuves naturelles : soumis » de T2, lue jusque-là par résumé)
- prolonge : [[1 - Fiches de fond/09-complexite-preuves|Quelle borne sur les preuves suffirait à séparer P et NP ?]] (prolonge le programme de Cook–Reckhow par sa version faisable et par l'obstacle démontré pour des tautologies aléatoires)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-resolution-barriere-de-pich-et-santhanam.md`](../../../fiches/2026-12-11-resolution-barriere-de-pich-et-santhanam.md)
