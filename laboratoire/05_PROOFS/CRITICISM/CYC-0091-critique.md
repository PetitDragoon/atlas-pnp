<!-- CYC-0091 · contradicteur (phase 7) · 2026-12-08 · modèle claude-opus-5-5 · contexte neuf : je n'ai écrit ni les explorations, ni la démonstration, ni l'expérience.
Lus : 01_PROBLEM/cycle-0091/spec.md (en entier) ; 05_PROOFS/DRAFTS/CYC-0091.md (530 lignes, en entier) ; 07_EXPERIMENTS/CYC-0091/redacteur/ (coupe_dual.c, verif_redacteur.py, rejeu_*.txt, sorties/), rejoués ; 05_PROOFS/CRITICISM/CYC-0090-critique.md (gabarit seulement) ; extraction locale de Buss-Grigoriev-Impagliazzo-Pitassi 2001, p. 5 et 11 à 18 ; extraction locale de Krajíček 2000, p. 5 à 8 et 28-29 ; dans le carnet, la fiche du cycle 87 (en entier), la section « Une référence manquait » de la veille pequalnp du 28 novembre, l'en-tête et les sections « Antériorité » à « Décision de recherche » du cadrage T1.
Non lus (consigne) : explorations A, B, C et leurs dossiers (y compris B/sorties et les programmes de B), confrontation, carte, notes de la direction, expérience de la phase 6 (experience.md et experience/), memoire/evaluation/. Le dossier Médias n'a pas été touché.
Programmes neufs : laboratoire/07_EXPERIMENTS/CYC-0091/contradicteur/ (noté cri/ ci-dessous). Ils n'importent rien du rédacteur, de B ni du cycle 87. -->

# CYC-0091 · Critique de la démonstration (contradicteur, phase 7)

## Questions et réponses

**Un résultat déclaré démontré est-il faux ?** Non. Aucune objection bloquante. Le pont vers Tseitin (théorèmes 6.2 et 6.4, lemme 6.3), la surface, B1, δ(t), la question 2 et la monotonie tiennent. Trois énoncés demandent une correction de rédaction : la proposition 7.2 (le noyau peut agir sur les couleurs, et le support d'un indice va jusqu'à s²), l'énoncé de la proposition 5.3 (quantificateur sur μ) et la description de la preuve de BGIP au § 6.3. Une phrase des « Questions et réponses » est fausse telle qu'écrite : « ≥ 5 sur tout corps de caractéristique ≠ 2 » oublie k ≥ 2, et G_{1,1} a un degré 4 sur ℚ et sur 𝔽₃.

**Le pont vers Tseitin dit-il quelque chose sur la coloration ?** Pas dans les cas calculables. J'ai calculé exactement le degré NS de Tseitin sur le dual pour quatorze couples : il vaut de 10 à 18, et 20 pour G*_{4,3}. La borne d_col ≤ 2·d_Ts est donc vraie avec une grande marge. Côté NS, elle ne peut pas être fine. Le minorant 6.4 ne dépasse 4 qu'à partir de min(k, r) = 8, soit au moins 153 faces : aucun témoin calculé n'est possible.

**Qu'est-ce qui reste sans contre-épreuve de ma part ?** La valeur G_{4,3} = 7 : le degré 6 sans réfutation et la réfutation de degré 7. Je ne l'ai pas recalculée : elle passe par un rang d'environ 12 millions, au-delà de mon plafond, et les sorties de B sont hors de mes pièces. Restent aussi les faits admis du cycle 87 : (F4) structure de K, (F5) marches D_i, borne 4r + 7. Je n'ai pas relu la preuve de B1 au-delà du calcul. Je l'ai refait avec mon propre programme.

## Ce que le carnet savait déjà

Requêtes lancées le 8 décembre 2026 depuis la racine, avant d'écrire. Index par le sens : `~/.cache/second-cerveau/pnp`, disponible.

1. Par le sens, `mots_sens.py --index ~/.cache/second-cerveau/pnp -k 6 "Un minorant de degré pour Tseitin en calcul polynomial vaut-il sans expansion, avec des coupes équilibrées seulement ?"`. Résultats, dans l'ordre : la veille pequalnp « circuits, coupures et parités » (section « Une référence manquait… »), la fiche « résolution : taille par la largeur », le cadrage T1 (« Antériorité »), la fiche PCP par amplification, le blocage T3 (« Ce qui manquait ») et la fiche du cycle 87.
2. Par le sens, `… -k 6 "Une substitution de degré deux transporte-t-elle une réfutation de Tseitin en réfutation de la 3-coloration ?"`. Résultats : la fiche du cycle 87 (« Résultat ») au rang 1, puis le concept « Transporter un résultat entre deux problèmes », le cadrage T1 (« Liaisons »), le blocage T3, le concept « Borner les ressources » et la fiche « taille par la largeur ».
3. Par le sens, `… -k 6 "Le groupe des automorphismes d'un système de polynômes empêche-t-il qu'il soit uniforme au sens de Krajíček ?"`. Résultats : le cadrage T1 (« Antériorité ») au rang 1, puis la fiche « clique monotone », le blocage T3 (section T1), la famille OpenAI 049 et la fiche « parité hors de AC⁰[p] ».
4. Par les mots, `memoire.py mots "Tseitin coupe dual"` : aucune fiche ne contient tous les mots. Les plus proches : grilles de parités (CYC-0080), taille par la largeur, familles 180 et 185, blocage T3. `memoire.py mots "Mycielski Tseitin"` : le blocage T3 et la fiche du cycle 87. `memoire.py mots "Buss Grigoriev Impagliazzo Pitassi"` : aucune fiche avec tous les mots ; en tête, la fiche du cycle 87 et le blocage T3.

**Ce que j'en retiens.**
- La fiche du cycle 87 donne d_NS^ℚ(G_{1,1}) = 4. C'est le témoin de l'objection O1 ci-dessous ; je l'ai recalculé.
- La même fiche rappelle que des familles de degré linéaire existent déjà pour la coloration (Lauria 2017). L'intérêt de la famille est le mécanisme qui sépare les caractéristiques, pas la borne.
- La veille pequalnp signale des résultats de Pang 2026 sur Tseitin en résolution linéaire selon la caractéristique. C'est un autre système de preuve : rien sur NS ou PC.
- Le cadrage T1 dit que la famille, à deux paramètres et avec un ordre sur les niveaux, n'entre peut-être pas dans le cadre uniforme. La proposition 7.2 le confirme pour la coïncidence stricte.
- Aucune fiche ne donne un minorant de Tseitin par les coupes équilibrées sans expansion, ni une étude de la non-uniformité de P(G_{k,r}).

## 1. Objections

### O1 · À corriger · « Questions et réponses », première réponse : « ≥ 5 sur tout corps de caractéristique ≠ 2 »

La phrase omet l'hypothèse k ≥ 2 du théorème 3.1. Contre-exemple calculé : d_NS(G_{1,1}) = 4 sur ℚ et sur 𝔽₃ (`cri/designs.py`, sorties `cri/sorties/designs_G11.txt` ; sur 𝔽₃, groupe trivial, donc sans hypothèse d'inversibilité). La valeur sur ℚ est aussi celle de la fiche du cycle 87. Le théorème 3.1 est juste ; seule la phrase de tête est à corriger (« pour k ≥ 2 »).

### O2 · À corriger · Proposition 7.2, trois étapes

1. *« A_m fixe donc chaque variable ».* Il ne s'ensuit pas de ce qui précède. Le noyau du morphisme S_m → Aut(G_{k,r}) fixe chaque bloc {x_{v,1}, x_{v,2}, x_{v,3}}, mais il peut permuter les couleurs dans un bloc. Les permutations de couleurs x_{v,a} ↦ x_{v,π(a)} préservent P(G) et fixent tous les blocs : le noyau de l'action sur les blocs n'est donc pas trivial en général. *Réparation* : une permutation de variables qui préserve P(G) et fixe les blocs induit une permutation π_v des couleurs de chaque sommet. Les axiomes (A) forcent π_u = π_v sur chaque arête, donc une seule π ∈ S₃ (G connexe). Le groupe des permutations de variables qui préservent P(G) est donc une extension d'un sous-groupe de Aut(G) par un sous-groupe de S₃, résoluble. Le noyau de S_m → ce groupe contient A_m, et A_m fixe alors chaque variable. La conclusion ne change pas.
2. *« on choisit b, c ∈ M ∖ C hors de l'indice (m ≥ s + 2) ».* Dans la définition 1.4 de Krajíček 2000 (p. 6), un indice k-aire est un k-uplet de parties de taille au plus k : son support a jusqu'à k² éléments. Il faut m ≥ |supp| + 2, donc m ≥ s² + 2 avec les notations du brouillon. Il suffit d'ailleurs d'un seul élément b hors du support, et de c quelconque.
3. *« Seul un nombre fini de G_{k,r} ».* La proposition ne traite que m ≥ max(5, s² + 2). Pour m plus petit, le nombre d'indices est borné par une fonction de |C| et s : il faut le dire pour conclure.

Le lemme 7.1 tient. |Aut(G_{k,r})| = 2n pour (2,1), (2,2), (2,3), (3,2), (3,4), (4,3), par recherche exhaustive (`cri/surface.py aut`). Pour k = 1, on trouve |Aut| = 6 = 2n, mais z a alors le degré 3 des sommets du niveau r, et le lemme exclut ce cas à juste titre.

### O3 · De forme · § 6.3, description de la preuve de BGIP

Le brouillon écrit qu'on « construit un opérateur de réduction R » qui tue les multiples d'axiomes et garde R(1) ≠ 0. Ce n'est pas la preuve de Buss 2001. J'ai relu les p. 11 à 18. Le théorème 10 y est un corollaire du théorème 6 : si une relation d-laurentienne ≡_d contient les axiomes et que 1 n'est équivalent à aucune autre unité, il n'y a pas de réfutation PC de degré d. Les lemmes 7 à 9 le démontrent, par réécriture des combinaisons de binômes, sans opérateur de réduction. La localisation des usages de l'expansion est juste : la transitivité (lemme 12, par la proposition 11) et la dernière étape (1 ≢ −1). Ma lecture lève aussi l'`[Inférence]` du brouillon : le théorème 6 et les lemmes 7 à 9 n'emploient aucune propriété du graphe, et le lemme 13 non plus. Seuls le lemme 12 et la fin du théorème 10 en emploient une.

### O4 · De forme · Proposition 5.3, énoncé

« Soient λ et μ. Le polynôme … est une constante si et seulement si λ est un 2-cycle » est faux tel qu'écrit : λ = 0 et μ ≠ 0 donnent un polynôme non constant. Il faut écrire « il existe μ tel que … si et seulement si λ est un 2-cycle ; μ est alors déterminé (μ_e = −λ_Q sur les arêtes cohérentes, 0 sur les autres) ». La preuve établit bien cette forme. Contrôle : la dimension de l'espace des couples (λ, μ) qui donnent une constante vaut 1, 0, 0 sur 𝔽₂, 𝔽₃, 𝔽₅ pour (1,1), (2,1), (2,2), (3,3), (4,3) (`cri/surface.py q1d`).

### O5 · De forme · Remarque 4.3 et condition N4 : l'atteinte des valeurs de K n'est pas justifiée

Le lemme 4.2 a deux moitiés : (i) les valeurs de K′ sont des multiples impairs de 3 de valeur absolue ≤ 2k + 1 ; (ii) toutes sont atteintes. La moitié (ii) utilise le fait que G[U] n'a qu'une arête. La remarque 4.3 transporte « le même argument » à K en n'admettant que la structure (F4) : un pas impair et r + 1 pas de poids 2. Elle ne dit pas que les r + 2 sommets de K n'induisent que l'arête du pas impair. Sans ce fait, seule l'inclusion (i) suit.
- L'inclusion suffit pour la branche r du théorème A′.
- L'atteinte sert à N4 (« K atteint ±3p dès que 2r + 3 ≥ 3p ») et à la remarque 3.2 de A.

Il faut une phrase sur le sous-graphe induit par le support de K, ou bien restreindre N4 à K′, pour lequel j'ai vérifié l'atteinte sur le graphe réel pour k ≤ 9 (`cri/surface.py kprime`).

### O6 · De forme · Proposition 8.1, sens (⇒)

L_𝒫(d) affirme l'existence d'un design. Le sens (⇒) passe de « d_NS > d » à « il existe un design ». C'est la réciproque du lemme 0.3, que le brouillon n'écrit pas. Elle tient par dualité : si 1 ∉ I_d, une forme linéaire L nulle sur I_d avec L(1) = 1 donne λ(α) = L(x_α). Ce λ vérifie les relations du lemme 0.3, par (S) multiplié par x_α et par (A). Une ligne suffit. Il faut aussi poser f(m) = 0 pour m ≤ 2.

## 2. Verdicts point par point

### 2.1 Théorème 6.2 (d_col ≤ 2·d_Ts, sans constante, NS et PC) et réduction par σ_e — **tient**

*Étapes relues.*
- La substitution t_e ↦ σ_e est un morphisme d'anneaux.
- σ_e² − σ_e ∈ I₄ (lemme 0.4, h = 2).
- π_Q(σ) ∈ I₈ (lemme 0.4 sur les 4 sommets de la face). Le fait clé : sur une coloration propre d'un 4-cycle, quatre pas ±1 de somme ≡ 0 (mod 3) ont une somme nulle, donc exactement deux pas montants. D'où Σ_{∂Q} σ_e ≡ 2 − c_Q ≡ c_Q.
- deg(g·a) = deg g + deg a dans un anneau intègre, ce qui donne le degré 2d en NS.
- En PC, la multiplication par σ_e se fait en deux multiplications, et d ≥ 4.
- Pour k = 1, B_j a une corde (j − 1, 0)(j + 1, 0). Le lemme 0.4 s'applique quand même : les colorations propres de G[U] sont parmi celles du 4-cycle.
- Le programme du rédacteur restreint d'ailleurs l'adjacence aux quatre arêtes de la face, ce qui est plus prudent.

*Hypothèses réellement utilisées.*
- Caractéristique ≠ 2, pour la division par 2 dans π_Q.
- Chaque face est un 4-cycle du graphe, et chaque arête est dans exactement deux faces : cela définit la référence et la charge.
- Trois couleurs.

L'imparité de n et la structure de Mycielski ne servent pas. Le plan projectif ne sert qu'à rendre la charge totale impaire, donc l'inégalité non vide.

*Ce qui se transporte.* Pour tout graphe muni d'une famille de 4-cycles qui couvre chaque arête exactement deux fois (toute quadrangulation d'une surface fermée), d(P(G)) ≤ 2·d(Ts₂(G*, c)) en NS et en PC. Si Σ c est pair, Ts₂ a une solution et la borne est vide.

*Témoin.* Je calcule exactement d_NS(Ts₂(G*_{k,r})) en caractéristique ≠ 2 (`cri/tseitin.py`). La valeur ne dépend pas du corps.
- Le calcul se réduit à des parcours sur les parties de faces : d_NS = 4 + W, où W est le plus petit maximum, le long d'une suite de bascules de faces qui va de ∅ à toutes les faces, de min(|E(S)|, |E(S′)|).
- Cette caractérisation est contrôlée par algèbre linéaire directe sur 𝔽₅ pour G*_{1,1}, G*_{1,2} et G*_{2,1} : 10, 10 et > 10, conformes.
- Résultats : 10 pour (1,1), (1,2), (1,3) ; 12 pour (2,1) ; 14 pour (2,2), (2,3), (2,4), (3,1), (4,1), (5,1) ; 16 pour (3,2) ; 18 pour (3,3), (4,2) ; 20 pour (4,3).

La borne d_col ≤ 2·d_Ts est donc vraie, avec 2·d_Ts ≥ 20 face à d_col ∈ {4, 5, 7}. Le degré NS de Tseitin croît même avec k à r = 1 (10, 12, 14, 14, 14), là où d_col reste à 5. Côté NS, le pont ne peut pas être fin. Côté PC, je n'ai pas de valeur.

### 2.2 Lemme 6.3 (coupes du dual) et contrôle exhaustif — **tient**

*Étapes relues.*
- La parité de b vient de la 4-régularité.
- Les r + 2 membres de 𝒵 sont disjoints en arêtes et connexes. Un membre non coupé, Z, est donc d'un seul côté. Une diagonale non coupée rencontre Z, donc elle est de ce côté.
- Double comptage : 2·|autre côté| ≤ b(r + 1).
- (L2) : b ≤ min(k, r) et b pair donnent b/2 ≤ ⌊k/2⌋, puis ⌊k/2⌋(r + 1) < (2k + 1)(r + 1)/4. L'inégalité est stricte, et c'est la forme stricte qu'exige la transitivité de BGIP.

*Hypothèses utilisées.*
- G* est 4-régulier.
- Les familles 𝒵 et diagonales ont les propriétés énoncées au § 5.3.
- n est impair, pour que H_r et les zigzags Z_i soient chacun un seul cycle (pas 2 sur ℤ/n). C'est le seul endroit où l'imparité de n sert au lemme.

*Ce qui se transporte.* Tout graphe 4-régulier qui admet ces deux décompositions vérifie (L1). La borne est linéaire en le nombre de membres de 𝒵 non coupables, et non en une expansion.

*Contrôle indépendant.* `cri/coupes.c` lit un dual reconstruit à partir des faces, et non de la formule du § 5.3. Il parcourt toutes les parties par code de Gray.
- 22 couples avec N ≤ 30, contre 18 au rédacteur : (L1) et (L2) stricte sont vrais partout.
- Les valeurs de b* coïncident avec celles du rédacteur sur les couples communs : 6 pour k = 1 ; 8 ou 10 sinon.
- La coupe minimale non vide vaut 4, sans coupe de taille 2.
- L'énoncé plus fort « b ≤ 2·min(k, r) ⇒ un côté < N/4 » est vrai sur les 22 couples. Il doublerait le minorant 6.4, mais min(k, r) ≤ 3 dans ces cas : c'est un indice faible, pas un témoin.

J'ai aussi recompilé et rejoué `redacteur/coupe_dual.c` sur six couples : mêmes verdicts (`cri/sorties/rejeu_coupe_dual.txt`).

### 2.3 Théorème 6.4 (Tseitin ≥ max(4, ⌊min(k, r)/2⌋ + 1), 𝔽₃ compris) — **tient avec correction de forme (O3)**

*Source relue.* Buss 2001 :
- Définition et forme polynomiale de TS_n(2), p. 5.
- Théorème 6 et lemmes 7 à 9, p. 12 à 14.
- Théorème 10, proposition 11, définition de ≡_d, lemmes 12 à 14, p. 15 à 17.
- Généralisation modulo p, p. 17-18.

*Adaptation.*
- La relation reprend celle de la p. 16, avec la charge c(S) au lieu de |S|. L'additivité c(S₁ Δ S₂) ≡ c(S₁) + c(S₂) rend la transitivité compatible avec les signes.
- Transitivité (lemme 12) : les deux témoins S₁, S₂ ont |E(S_i)| ≤ 2d ≤ min(k, r). Par (L2) stricte, leur petit côté a moins de N/4 sommets ; comme |S_i| < N/2, c'est S_i lui-même. Donc |S₁ Δ S₂| < N/2.
- Lemme 14 : S = {Q}, avec 1 < N/2.
- Fin de la preuve : E(S) = ∅ avec |S| < N/2 force S = ∅ par connexité, et c(∅) = 0.
- La source dit que le théorème 10 vaut sans restriction de caractéristique. Il n'a de contenu qu'en caractéristique ≠ 2, où 1 ≠ −1 : 𝔽₃ est donc couvert.
- « 4 » : toute réfutation emploie un axiome de parité de degré 4.

*Hypothèses utilisées.* Connexité de G*, (L2) stricte, caractéristique ≠ 2, N ≥ 3.

*Ce qui se transporte.* L'énoncé général suivant, qui est la preuve de BGIP sans changement. Soit H un graphe connexe à N sommets. Si toute coupe de taille ≤ 2d a un côté de moins de N/4 sommets, alors Tseitin₂(H) à charge impaire n'a pas de réfutation PC de degré d en caractéristique ≠ 2. L'expansion n'en est qu'une condition suffisante.

*Ce qui n'est pas testé.* La borne dépasse 4 seulement si min(k, r) ≥ 8 (N ≥ 153). Mes valeurs NS (≥ 10) sont compatibles, mais NS ≥ PC : elles n'éprouvent pas l'énoncé PC.

### 2.4 Q1-c (certificat de degré 3 sur 𝔽₂) — **tient**

- Φ(a, c) + Φ(c, a) = 2X_aX_c vérifié symboliquement.
- L'identité de la proposition 5.2, Σ f_Q − Σ_coh E1 = n(2r − 1) + 2(Σ_incoh σ − n(r + 1)), vérifiée comme égalité de polynômes pour (1,1), (1,4), (2,1), (2,2), (3,2), (4,3), (5,5), (6,2) (`cri/surface.py q1c`).
- Le compte n(2r − 1) d'arêtes cohérentes, vérifié pour les 100 couples k, r ≤ 10.

Ce qui se transporte : toute quadrangulation dont le nombre d'arêtes cohérentes est impair admet un certificat de degré 3 sur 𝔽₂. C'est le critère de De Loera 2010, d'après la fiche du cycle 87.

### 2.5 Q1-d — **tient avec correction de forme (O4)**

La preuve par supports de monômes disjoints est juste. La portée (coefficients constants seulement, ce n'est pas un minorant) est correctement dite.

### 2.6 Question 2 (théorème 1.2, corollaire 1.3) — **tient**

- *NS.* L'argument des mineurs est juste.
- *PC.* La caractérisation par le plus petit sous-espace stable est celle du théorème 5 de Buss 2001 (pseudo-idéaux de degré d, p. 12). L'algorithme est déterministe, avec des tests d'égalité à 0, et le lemme 1.1 s'applique.
- *Hypothèses.* Aucune de la famille : seulement un système fini à coefficients entiers, sans solution.
- *Ce qui se transporte.* Tout système polynomial fini à coefficients entiers, en NS et en PC.
- La « Limite » (E(G) dépend de G) est juste, et c'est bien là que la question 1 reste ouverte.

### 2.7 Monotonie (proposition 2.1) et homomorphismes du § 2 — **tient**

`cri/surface.py homs` contrôle arête par arête 177 applications de pli et de marche, pour k ≤ 6 et r ≤ 7 : toutes sont des homomorphismes. La réduction à la diagonale est juste. N ≥ m − 2, et les marches demandent seulement N ≥ 1 à l'arrivée, ce qui tient pour m ≥ 3.

### 2.8 Minorant B1 (≥ 5 hors caractéristique 2, k ≥ 2) — **tient** (contre-épreuve indépendante)

Programme neuf, `cri/designs.py`. On cherche un design invariant par un groupe H, puis on vérifie la solution sur toutes les équations non réduites du lemme 0.3.

| Graphe | d | Corps | |H| | Orbites | Rang | Design | Équations non réduites vérifiées |
|---|---|---|---|---|---|---|---|
| G_{2,1} | 4 | ℚ | 60 | 312 | 290 (dont λ(∅) = 1) | oui, ppcm des dénominateurs 12 | 28 256 |
| G_{2,1} | 4 | 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ | 60 | 312 | 290 | oui | 28 256 |
| G_{2,1} | 4 | 𝔽₃ | 20 | 875 | 828 | oui | 28 256 |
| G_{2,2} | 4 | ℚ | 60 | 1 828 | 1 619 | oui, ppcm 12 | 165 331 |
| G_{2,2} | 4 | 𝔽₅, 𝔽₁₀₀₀₀₀₃ | 60 | 1 828 | 1 619 | oui | 165 331 |
| G_{2,2} | 4 | 𝔽₃ | 20 | 5 291 | 4 811 | oui | 165 331 |

- Les nombres d'orbites, les rangs homogènes (289 et 1 618), les comptes d'équations et le ppcm 12 coïncident avec le rejeu du rédacteur.
- Sur 𝔽₃, le groupe d'ordre 60 n'a aucun design invariant : 3 divise 60, et ce n'est pas une contradiction. Il faut descendre au groupe d'ordre 20, comme l'a fait B.
- Le transport (extension de corps, homomorphismes vers G_{2,1} ou G_{2,2}) est juste.

### 2.9 Majorant min(4r + 7, 6k + 3) — **tient, sous (F5) admis**

4r + 7 est admis du cycle 87, au niveau 3. Pour 6k + 3, la somme télescopique et l'emploi du lemme 0.4 sont justes. Une précision : φ_i doit être défini comme polynôme sur toutes les colorations de son support, nul là où w n'est pas entier. C'est sans effet sur la preuve. Je n'ai pas pu éprouver (F5), dont l'énoncé (marches D_i, homotopies sur trois niveaux) n'est pas dans mes pièces. Aucun calcul ne le teste ici : 6k + 3 ne mord que pour k = 1, où le degré vaut 4.

### 2.10 δ(t), théorème A′ et d = 5 pour k ∈ {2, 3} — **tient**

- Contrôles.
  - Table de δ et formule m(t) = ⌊(t + 2)/3⌋ recalculées.
  - Lemmes 0.5 et 0.6 relus : les degrés 2|V| + 1, max(2|V|, |U|) et ℓ + 3 sont justes.
  - Valeurs de K′ sur les colorations propres de G[U] du graphe réel, pour k ≤ 9 : exactement les multiples impairs de 3 de valeur absolue ≤ 2k + 1, et G[U] n'a qu'une arête pour k ≥ 2 (`cri/surface.py kprime`).
  - `verif_redacteur.py`, rejoué en entier : la réfutation (1/9)K′K′ − (1/9)(K′² − 9) se développe en 1, au degré 5, pour six couples ; la réfutation point par point de degré k + 4, pour quatre couples.
- d = 5 pour k ∈ {2, 3}, en caractéristique ∉ {2, 3} : majorant de petite maille et minorant B1, juste.
- *Ce qui se transporte.*
  - La branche k n'emploie de G_{k,r} que (F3), S(C₀) ∈ I₃^ℤ, et (F2), Ch ∈ I₃^ℤ sur tout chemin a–b–c. (F2) vaut dans tout graphe : Ch s'annule sur les colorations propres du chemin, puis lemme 0.4.
  - Pour tout graphe G et tout cycle impair C de longueur 2k + 1 avec S(C) ∈ I₃^ℤ, on a donc d_NS ≤ δ(k) et d_PC ≤ k + 3, en caractéristique 0 ou si 3p > 2k + 1. On a aussi d_NS ≤ 5 si k ≤ 3, en caractéristique ≠ 3.
  - Pour le majorant, seule l'inclusion des valeurs sert. Des arêtes de plus dans G[U] ne gênent pas.
- La branche r repose sur (F4), admis.

### 2.11 « G_{k,r} est une quadrangulation de ℝP² pour tous k, r » — **tient**

Preuve relue : deux faces par arête, liens en cycles, χ = 1, non-orientabilité par l'imparité de 3n. Contrôle indépendant (`cri/surface.py surface`), graphe reconstruit à partir de l'énoncé, pour les 100 couples k, r ≤ 10 :
- chaque face est un 4-cycle du graphe, et chaque arête est dans deux faces distinctes ;
- chaque lien de sommet est un seul cycle, et χ = 1 ;
- il y a n(2r − 1) arêtes cohérentes ;
- dim ker ∂₂ vaut 1, 0, 0 sur 𝔽₂, 𝔽₃, 𝔽₅ ;
- G* est simple, 4-régulier, connexe et conforme au § 5.3 ;
- les familles 𝒵 et les diagonales ont les propriétés du § 5.3.

*Hypothèses utilisées.* n impair, pour que le lien de z, de pas 2 sur ℤ/n, soit un seul cycle. Pour n pair, il se scinde en deux cycles, et le complexe n'est plus une surface en z. Il faut aussi n ≥ 3, pour que T_{a+1} ≠ T_{a−1}.

Le renvoi à Youngs 1996 reste `[Inférence]`, comme le brouillon le dit.

### 2.12 Non-uniformité au sens de Krajíček 2000 — **tient avec correction (O2)** ; argument K₄ — **le cas complet tient, les deux autres sont bien marqués ouverts**

Le résumé des définitions 1.3, 1.4, du lemme 1.7, de l'exemple 1.8 et du théorème 6.1 est fidèle aux p. 5 à 8 et 28 de l'extraction. Le « cas complet » de l'argument K₄ est juste. Avec un support jusqu'à s², la clique a ⌊(N − |C|)/s²⌋ sommets au lieu de ⌊(N − |C|)/s⌋, ce qui ne change rien. Pour des types différents, l'invariance ne donne en effet qu'un biparti complet entre les deux classes de type. Un H dont toutes les arêtes seraient de cette sorte serait biparti. Toute la difficulté se reporte donc sur les supports qui se rencontrent, le second cas ouvert. L'étiquette [ouvert] est juste.

### 2.13 Valeurs calculées

| Valeur | Programmes avant moi | Ma contre-épreuve | Statut après critique |
|---|---|---|---|
| G_{4,3} = 7 sur 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ | degré 6 sans réfutation : trois ; réfutation de degré 7 : un seul (B) | non rejoué : rang ≈ 12,4 millions, hors plafond, sorties hors de mes pièces | inchangé : ≥ 7 [calculé, trois programmes], ≤ 7 [calculé, un seul programme] ; ≤ 8 [démontré] (δ(4), p ≥ 5) |
| d_NS^{𝔽₃}(G_{2,1}) = 5 | explorateurs | design de degré 4 trouvé ; aucun design invariant de degré 5 avec \|H\| = 20, inversible modulo 3, donc aucun design (moyenne) | [calculé, deux programmes] |
| d_NS^{𝔽₃}(G_{2,2}) = 5 | explorateurs | idem (27 132 orbites, 478 s) | [calculé, deux programmes] |
| d_NS^{𝔽₃}(G_{3,1}) = 5 | explorateurs | design de degré 4 trouvé (\|H\| = 28) ; aucun design invariant de degré 5 (12 998 orbites, 97 s) | [calculé, deux programmes] |
| d_NS^ℚ(G_{2,1}) = 5 | B, rédacteur | aucun design invariant de degré 5 sur ℚ ni modulo 1 000 003 | [calculé, deux programmes] ; conforme au corollaire 4.5 |
| d_NS(G_{1,1}) = 4 sur ℚ et 𝔽₃ | cycle 87 (ℚ) | design de degré 3, aucun de degré 4 | ℚ : [calculé, deux programmes] ; 𝔽₃ : [calculé, un programme] ; témoin de O1 |
| d_NS(Ts₂(G*_{k,r})), 14 couples, dont 20 pour (4,3) | — | `cri/tseitin.py` | [calculé, un programme, plus un contrôle direct sur trois couples] |

Le brouillon marque à juste titre le degré 7 de G_{4,3} « un seul programme ». Je n'ai rien qui le porte à deux. Le degré NS de Ts₂(G*_{4,3}), noté [ouvert] au § 9 (point 4), est maintenant calculé en NS : d_NS(Ts₂(G*_{4,3})) = 20, sur tout corps de caractéristique ≠ 2, 𝔽₅ compris (18,5 millions d'états au dernier seuil). Le pont 6.2 n'en tire que d_col(G_{4,3}) ≤ 40. Le degré PC reste ouvert.

### 2.14 Points non examinés en profondeur

E1 à E3, N1 et N2 n'étaient pas dans ma liste. Je les ai lus sans y trouver d'erreur. Pour N2, le théorème de finitude uniforme des structures o-minimales est cité de mémoire, comme le dit le rédacteur. Pour N4, voir O5. Le § 8.3 est conditionnel et correctement marqué.

## 3. Table récapitulative

| Point | Verdict | Étape en cause | Prouvé / testé / ouvert |
|---|---|---|---|
| Théorème 6.2 et σ_e | tient | — | prouvé pour toute quadrangulation, caractéristique ≠ 2 ; testé : d_NS(Ts) de 10 à 20 sur 14 couples, dont 20 pour (4,3), d'où une borne vraie mais loin d'être fine en NS |
| Lemme 6.3 | tient | — | prouvé ; testé exhaustivement sur 22 couples (dual issu des faces) ; β = 2 plausible, ouvert |
| Théorème 6.4 | tient avec correction de forme | § 6.3, description (O3) | prouvé (adaptation ligne à ligne relue sur la source) ; non testable au-delà de 4 |
| Q1-c | tient | — | prouvé ; identité vérifiée sur 8 couples, cohérence sur 100 |
| Q1-d | tient avec correction de forme | énoncé (O4) | prouvé ; noyaux 1, 0, 0 vérifiés |
| Question 2 | tient | — | prouvé, pour tout système fini |
| Monotonie et homomorphismes | tient | — | prouvé ; 177 applications contrôlées |
| Proposition 8.1 | tient avec correction de forme | sens (⇒) (O6) | prouvé après une ligne |
| B1 | tient | — | prouvé + calcul fini, refait par un second programme |
| Questions et réponses, « ≥ 5 » | faux tel qu'écrit | omission de k ≥ 2 (O1) | contre-exemple G_{1,1} = 4 sur ℚ et 𝔽₃ |
| min(4r + 7, 6k + 3) | tient sous (F5) admis | — | prouvé sous les faits du cycle 87 |
| δ(t), A′, d = 5 pour k ∈ {2, 3} | tient | — | prouvé ; valeurs de K′ vérifiées pour k ≤ 9 |
| Remarque 4.3 et N4 (partie K) | tient avec correction | atteinte des valeurs de K (O5) | inclusion prouvée ; atteinte à justifier |
| ℝP² | tient | — | prouvé ; vérifié pour 100 couples |
| Lemme 7.1 | tient | — | prouvé ; \|Aut\| = 2n vérifié sur 6 couples |
| Proposition 7.2 | tient avec correction | noyau et couleurs, taille du support, petits m (O2) | prouvé après réparation |
| Argument K₄ | cas complet tient | — | deux cas ouverts, bien marqués |
| G_{4,3} = 7 | non éprouvé | — | calculé, un seul programme pour le majorant 7 |

## Coût mesuré

Temps mur et mémoire maximale mesurés par `/usr/bin/time -l`, sur la machine du carnet (12 cœurs, 16 Go). Plafond de 30 minutes par commande respecté.

| Commande (depuis `cri/`) | Temps mur | Mémoire max |
|---|---|---|
| `python3 -B surface.py surface q1c q1d kprime homs export` | 0,63 s | 19 Mo |
| `python3 -B surface.py aut` | 2,45 s | 18 Mo |
| `cc -O2 -o coupes coupes.c` puis `./coupes duaux/dual_k_r.txt`, 22 couples | ≈ 5,4 s au total (1,2 s au plus par couple) | 2 Mo |
| `bash lancer.sh …` (`designs.py`), G_{2,1} au degré 4, six corps | 0,4 à 0,7 s chacun | ≤ 22 Mo |
| idem, G_{2,2} au degré 4, quatre corps | 3,1 à 4,6 s chacun | ≤ 48 Mo |
| idem, G_{2,1} au degré 5, trois corps | 2,0 à 2,4 s chacun | ≤ 33 Mo |
| idem, G_{2,2} au degré 5 sur 𝔽₃ | 478 s | 220 Mo |
| idem, G_{3,1} aux degrés 4 et 5 sur 𝔽₃ | 2,1 s ; 97 s | 37 Mo ; 132 Mo |
| idem, G_{1,1}, degrés 3 à 5 | ≤ 0,24 s chacun | ≤ 20 Mo |
| `python3 -B tseitin.py direct` | 2,5 s | 150 Mo |
| `python3 -B tseitin.py …`, 13 couples, en trois lancements | 0,02 s ; 17,6 s ; 15,6 s | ≤ 238 Mo |
| `python3 -B tseitin.py 4 3` (plafond de 5 millions d'états, arrêt au seuil 16) | 81 s | 304 Mo |
| `LIMITE=40000000 python3 -B tseitin.py 4 3` | 274 s | 769 Mo |
| Rejeu de `redacteur/verif_redacteur.py` (toutes les parties) | 9,35 s | 74 Mo |
| Rejeu de `redacteur/coupe_dual.c`, recompilé dans le dossier de travail, 6 couples | 26 s au total | < 2 Mo |

- Appels d'outils : environ 50.
- Aucun téléchargement, aucune requête réseau, aucune opération git, aucun dépôt au registre. Seul code exécuté hors du mien : les programmes du rédacteur.
- Sorties : `cri/sorties/`.
- Bibliographie : les travaux cités (Buss 2001, Krajíček 2000, Lauria 2017, Youngs 1996, De Loera 2010, Pang 2026) ont déjà leur ligne dans `memoire/bibliographie.csv`. Aucun CSV d'attente n'a donc été créé.
