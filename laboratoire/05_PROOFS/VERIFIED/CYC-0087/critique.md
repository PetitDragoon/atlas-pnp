<!-- CYC-0087 · contradicteur · 2026-12-07 · modèle claude-opus-5-5 · contexte neuf, distinct des explorateurs, du bibliothécaire, de la seconde recherche, du rédacteur, du formaliseur et de l'auditeur · lus : 01_PROBLEM/cycle-0087/spec.md, 05_PROOFS/DRAFTS/CYC-0087.md (en entier, 520 lignes), 07_EXPERIMENTS/CYC-0087/experience.md, programmes du rédacteur (outils.py, certificat_lean.py, colonne_k.py, dcol_certificat.py, dloc_certificat.py) et en-tête de C/ns_degre.py (choix du groupe de symétrie) · modèle de forme : 05_PROOFS/CRITICISM/CYC-0086-critique.md · rejeu dans 07_EXPERIMENTS/CYC-0087/contradicteur/rejeu/ (sorties à part, aucun fichier du rédacteur modifié) · programme propre : contradicteur/controles.py · recherche web : deux requêtes (résultats de recherche seulement, aucune page ni aucun PDF ouvert) · non lus : explorations A, B, C, confrontation, notes de la direction, memoire/evaluation/, dossier Médias · aucune opération git, aucun téléchargement -->

# CYC-0087 · Critique adverse de la démonstration

## Questions et réponses

**La démonstration contient-elle une faute qui renverse un énoncé ?** Non. J'ai refait à la main le lemme 1.1, les corollaires 1.2 et 1.3, les lemmes 1.4 à 1.7, la proposition 1.8, le lemme 2.1, la proposition 2.4, le lemme 2.5, la proposition 2.6 et la proposition 3.1. Tous sont justes. Le théorème 1 (degré exactement 3 sur 𝔽₂, pour NS et pour PC) tient. Les certificats rejoués et mes contrôles indépendants concordent.

**Qu'est-ce qui est trop affirmé ?** La nouveauté. Sur 𝔽₂, le critère de Li, Lowenstein et Omar (Li 2016) caractérise déjà le degré un, au codage de Bayer, par des 4-cycles sans corde qui couvrent les arêtes un nombre pair de fois. La chaîne de marches de la proposition 1.8 en est, à vue, une instance. La démonstration ne cite pas cet article, et elle parle d'un « contraste démontré » entre caractéristiques là où seuls deux ou trois petits cas sont exacts sur ℚ.

**Que manque-t-il à la portée ?** Un fait simple que la démonstration n'emploie pas : le degré décroît le long des homomorphismes de graphes. Il étend aussitôt le théorème 1 et les majorants du théorème 2 à M_r(G) pour tout G non biparti. Il montre aussi que, à r fixé, d_NS^F(G_{k,r}) croît avec k et se stabilise sous r + 5. Cela change la forme du lemme ouvert L(d).

## Objections

### Objection 1 · majeure · § 5 « Portée » (« Ce qui est neuf ») et § 10 · antériorité sur 𝔽₂

**Argument.** La démonstration déclare neuve « l'application aux graphes de Mycielski généralisés des cycles impairs ». Deux sources, déjà dans la bibliographie maîtresse, rendent cette revendication fragile.
- Li, Lowenstein et Omar (Li 2016, arXiv:1503.04680) donnent, sur GF(2) et au codage de Bayer, un critère combinatoire exact du degré un : une famille de 3-cycles partiels orientés et de 4-cycles sans corde orientés, avec une condition de parité sur chaque arête. Le résumé lu dans les résultats de recherche précise aussi que le degré minimal au codage de Bayer est le plus petit quand le corps est GF(2). La proposition 1.8 déforme le double du cycle de base à travers des faces carrées de G_{k,r}, qui sont des 4-cycles sans corde. Elle est très probablement une instance de ce critère, ou de celui de De Loera, Hillar, Malkin et Omar (De Loera 2010).
- De Loera, Lee, Malkin et Margulies (De Loera 2008, arXiv:0801.3788) rapportent, d'après le résumé, des certificats de degré un pour les graphes de Mycielski testés. Je n'ai pas pu confirmer, sans ouvrir le PDF, le corps employé pour ces essais.

La démonstration cite De Loera 2010 comme « contrôle croisé », mais ne cite pas Li 2016 au § 10. Elle ne dit pas non plus comment se transportent un certificat de degré un au codage de Bayer et un certificat de degré 3 au codage booléen.

Il y a un second excès dans la même liste : « le contraste démontré entre la caractéristique 2 (degré 3) et la caractéristique 0 ». Ce qui est démontré, c'est 3 sur 𝔽₂ pour tous k et r. Sur ℚ, seuls G_{1,1}, G_{2,1} et G_{3,2} ont une valeur exacte (4, 5, 5). Un écart constant de 2 sur trois graphes n'est pas un contraste au sens de la question 1. Des écarts de degré qui dépendent de la caractéristique sont connus depuis longtemps, et ils sont linéaires (Buss 2001, Tseitin modulo p).

**Ce qui manque.** Vérifier que G_{k,r} satisfait le critère de Li 2016. Il faudrait aussi établir, ou citer, un lien entre degré un au codage de Bayer sur GF(2) et degré 3 au codage booléen.

**Ce qui la lèverait.** Lire Li 2016 (accès libre sur arXiv : téléchargement à demander à l'utilisateur). Puis reformuler : « sur 𝔽₂, le résultat est attendu d'après Li 2016 et De Loera 2010 au codage de Bayer ; ce qui est propre au cycle est le codage booléen, le certificat explicite et entier, de n(54r + 61) termes, n'employant que (S) et (A), et sa forme Lean ». Remplacer « contraste démontré » par « écart constaté sur G_{2,1} et G_{3,2} (3 contre 5), sans minoration générale sur ℚ ».

### Objection 2 · majeure · § 3 (lemme L(d)), § 5 (question 3) et § 8 · un fait de monotonie absent

**Argument.** Si φ : G → H est un homomorphisme de graphes, la substitution x_{v,a} ↦ x_{φ(v),a} envoie chaque axiome de P(G) sur un axiome de P(H). En effet, une arête uv a pour image une arête φ(u)φ(v), avec φ(u) ≠ φ(v), et (B), (S), (U) vont sur (B), (S), (U). Le degré ne croît pas. Donc **d^F(H) ≤ d^F(G) pour NS comme pour PC, sur tout corps**. De plus, M_r est fonctoriel : (v, i) ↦ (φ(v), i), z ↦ z. Deux conséquences manquent à la démonstration.
1. **C_{2k+1} → C_{2k'+1} pour k ≥ k'.** On a donc G_{k,r} → G_{k',r}, et **d^F(G_{k,r}) est croissant en k à r fixé**. Avec le majorant r + 5 sur ℚ, la suite k ↦ d_NS^ℚ(G_{k,r}) est croissante et bornée : elle est **constante à partir d'un rang**, de limite D_r ≤ r + 5. La croissance sur la diagonale exige D_r → ∞. Toute minoration sur G_{j,r} se transporte à tous les G_{k,r} avec k ≥ j. Par exemple, le substitut « G_{4,3} ≥ 6 » vaudrait pour tout G_{k,3}, k ≥ 4. Le tableau du § 4 est compatible : 4, 5, 5 pour r = 1 ; 5, 5, 5, 5 pour r = 2 ; 5, 5, 5, puis ≥ 6 pour r = 3.
2. La remarque du § 5 (« A n'a pas d'homomorphisme G_{k,r} → G_{k,k−1} ») ne regarde que la direction en r. La direction en k, qui existe, n'est pas mentionnée.

**Ce qui manque.** L'énoncé de cette monotonie et sa conséquence sur la forme du reste à traiter. Avec elle, la question 1 sur ℚ contient la question : « D_r = lim_k d_NS^ℚ(G_{k,r}) tend-il vers l'infini ? ». Le premier test devient « G_{k,3} pour k grand », et pas seulement G_{4,3}.

**Ce qui la lèverait.** Ajouter un lemme de monotonie (deux lignes, démontré ci-dessus) au § 0 ou au § 3. Récrire L(d) et le § 8 avec D_r. Contrôle : `contradicteur/controles.py`, point 3, pousse le certificat de la proposition 1.8 de G_{k,r} vers G_{k',r} pour (k, k', r) = (2, 1, 1), (3, 1, 2), (3, 2, 2) et (4, 2, 3). Il vérifie que l'application est un homomorphisme et que l'image vaut 1 modulo 2.

### Objection 3 · mineure · proposition 2.4, point 2 (« sens inverse »)

**Argument.** La phrase « c'est la fenêtre construite pour la colonne m + 1 » est fausse à la lettre : Γ_{m+1} porte sur les colonnes m + 1 et m + 2, pas sur m + 1 et m. Ce que la preuve emploie est juste. Γ_m lu à rebours place la colonne m + 1 aux positions de parité r + 1, au niveau i à la position r + 1 − i si i est pair et r + 2 + i sinon : exactement comme la colonne m dans Γ_m. Comme K ne dépend que des niveaux, la marche de classe donne K_{m+1}. Le contrôle « lecture à rebours » de `colonne_k.py` vérifie bien cela (rejoué, vrai pour r ≤ 6 et n = 3, 5, 7).

**Ce qui la lèverait.** Écrire : « c'est la fenêtre construite sur le couple de colonnes (m + 1, m), dans le sens opposé du cycle ; la marche de classe de la colonne m + 1 y donne K_{m+1}, puisque la position d'un sommet ne dépend que de son niveau ».

### Objection 4 · mineure · § 2.4 · T_r et d_loc ne sont pas définis dans la démonstration

**Argument.** T_r n'est défini que par renvoi à C (« le T_r de C »). La définition des sommets (états de colonne relatifs à c(z) = 0, avec c_r ≠ c(z)) et des arêtes (états compatibles dans une fenêtre propre) doit figurer dans la démonstration. Sinon, la bipartition « par le signe de K » ne se lit pas sans les rapports. De plus, d_loc^F(r) dépend du choix du côté dans chaque composante de T_r. Le texte le reconnaît pour r = 3, mais la définition ne fixe pas ce choix. La phrase « d_loc vaut r + 2, r + 2, puis r + 3 » mêle une valeur indépendante du choix (r = 1, 2 : T_r connexe) et une valeur obtenue pour un choix (r = 3). Pour r = 3, on sait seulement : degré 5 refusé pour les deux choix, degré 6 accepté pour le choix par défaut. Le minimum sur les choix vaut donc bien 6, mais il faut l'écrire.

**Ce qui la lèverait.** Définir T_r dans la démonstration. Définir d_loc^F(r) comme le minimum sur les bipartitions, en notant que la proposition 2.6 vaut pour toute bipartition.

### Objection 5 · mineure · § 3, « Conséquences », deuxième point

**Argument.** « Le même argument en p = 3 n'ajoute rien aujourd'hui », parce que tout majorant connu sur 𝔽₃ est au moins égal à un majorant connu sur ℚ. Ce raisonnement compare des majorants. L'obstruction 3-adique porte sur les valeurs exactes : elle contraint les designs sur ℚ de degré d dès que d_NS^{𝔽₃}(G) ≤ d < d_NS^ℚ(G). On ignore, hors des petits cas, si d_NS^{𝔽₃} < d_NS^ℚ peut arriver. Pour G_{2,1} et G_{3,2}, les deux valeurs exactes coïncident (5 et 5) : là, l'argument est vide, à bon droit.

**Ce qui la lèverait.** « Sur les seuls cas où les deux valeurs exactes sont connues (G_{2,1}, G_{3,2}), d_NS^{𝔽₃} = d_NS^ℚ, et l'obstruction 3-adique y est vide ; en général, elle mord exactement quand d_NS^{𝔽₃} < d_NS^ℚ, ce qui est ouvert. »

### Objection 6 · mineure · statuts de quelques valeurs

**Argument.**
- § 2.3 : « La borne r + 4 est atteinte pour r = 3 et 4 ». Pour r = 4, D_col = 8 n'est qu'un substitut modulo 1 000 003.
- § 4 et § 5 : **d_PC^ℚ(G_{3,2}) = 4** est écrit en gras comme une valeur. Le majorant est démontré, le minorant n'est qu'un substitut, comme le texte le dit lui-même une ligne plus bas. Écrire « ≤ 4 (démontré), = 4 modulo p ».
- Rappel utile pour l'auditeur : un échec modulo p ne prouve pas un échec sur ℚ, et une réussite modulo p ne prouve pas une réussite sur ℚ. La note « substitut » du § 4 est juste, et elle vaut dans les deux sens.

**Ce qui la lèverait.** Ajuster ces trois mentions.

### Objection 7 · mineure · lemme 2.5 et théorème 2 (c) · hypothèse de corps trop forte

**Argument.** Le lemme 2.5 est énoncé « sur ℚ ». La preuve demande seulement que Q(c) soit inversible dans F pour toute coloration propre c de γ. Pour la branche r + 5, il faut de plus la caractéristique ≠ 2, pour le facteur ½ du théorème 2 (a). Les valeurs de K sont des multiples impairs de 3, de valeur absolue au plus 2r + 3 (lemme 2.3). La branche r + 5 vaut donc en toute caractéristique p ≥ 5 qui ne divise aucune valeur de K/3, par exemple pour tout p > (2r + 3)/3, p ≥ 5. De même, la branche 2k + 4 vaut pour p ≥ 5 dès que p > n/3. Ce n'est pas une faute, mais une garantie perdue : elle relie le cas ℚ à des corps finis calculables exactement.

**Ce qui la lèverait.** Énoncer le lemme 2.5 sur tout corps où les Q(c) sont inversibles, et donner la liste des caractéristiques couvertes.

## Vérification ligne à ligne : ce que j'ai refait

- **Lemme 1.1.** J'ai refait les sommes de lignes et de colonnes de M. J'ai revu les sept familles de produits de degré ≤ 2 : (B), (U) et (A) sans multiplicateur ; (S) avec multiplicateur constant, ou multiplié par une variable d'un sommet non adjacent, d'un sommet adjacent dans les deux orientations, ou du même sommet. La liste est complète, car (B), (U) et (A) sont de degré 2, et un produit de polynômes non nuls ne perd pas de degré. Contrôle indépendant (`controles.py`, point 1) : 160 graphes aléatoires, orientations et ℓ aléatoires, sur ℚ, 𝔽₂, 𝔽₃ et 𝔽₇. L_ℓ(1) = 1, et L_ℓ s'annule sur tous les produits de degré ≤ 2.
- **Corollaire 1.3.** L'induction est juste. Une ligne de degré ≤ 1, nulle sur l'espace affine 𝒜, est combinaison des S_v sur tout corps. Le changement de coordonnées et le test aux vecteurs de base le montrent sans hypothèse de caractéristique.
- **E1, E2, Ch.** Je les ai redéveloppées sans réutiliser `outils.py` (`controles.py`, point 2) : exactes, E2 avec u = w comprise. J'ai refait à la main le tableau des cas de coef(a, b, c) et l'algèbre de Ch.
- **Lemmes 1.6 et 1.7, proposition 1.8.** Sur ℤ/2n, des positions consécutives ont des parités différentes. Les positions d'une même parité ne sont donc jamais consécutives, et le lemme 1.6 s'applique. J'ai revu les adjacences, y compris le pas de 2n − 1 à 0 et les cas s = 1 et étape finale. T(W₀) = 2T(C₀). T(Z) − n = Σ E1. Le compte n(54r + 61) est juste. Réduction modulo 2 : −n ≡ 1 exige n impair, et c'est le seul usage de l'imparité.
- **Proposition 2.4.** La somme alternée est juste. Seul le libellé du point 2 est fautif (objection 3).
- **Théorème 2 (a), (b).** Les degrés sont justes : deg h_K ≤ D − 2, car deg K = 2. En PC, la ligne K₀ est dérivée en degré 3, puis multipliée. La forme 1 = K·K/9 − (K² − 9)/9 demande la caractéristique différente de 2 et de 3, comme dit.
- **Lemme 2.5.** La décomposition télescopique 1 = ΠX − Σ (Π_{i<j} X_i) S_j est juste, en degré ≤ L. La réduction de x_c·Q vers Q(c)·x_c emploie (B) et (U) en degré ≤ L + 2. Le terme x_c·Q emploie le certificat de Q en degré L + 3. Pour la branche r + 5, K est bien une combinaison de ρ sur des paires de {z} ∪ colonne. Les degrés PC (n + 2 et r + 4) sont justes.
- **Proposition 2.6.** La bipartition de T_r est démontrée **sans le Fait admis**. L'identité K_A + K_B ∈ I₃^ℤ, évaluée sur une coloration propre de la fenêtre, donne K_A = −K_B dans ℤ. Avec K ≠ 0 (lemme 2.3), le signe sépare deux états compatibles. L'argument ne dépend d'aucun corps. La somme alternée vaut 2y₀ − 1, car Σ_{m<n} (−1)^m = 1 pour n impair. L'identité 1 = (2y − 1)² − 4(y² − y) est exacte. y₀² − y₀ ∈ I_{2r+4}^ℤ, car deux états distincts diffèrent en un sommet, z compris. Pour d_loc ≤ 3r + 5 : (r + 2) + (2r + 3) = 3r + 5, avec des coefficients entiers. La borne 4r + 7 vaut donc sur tout corps, 𝔽₂ et 𝔽₃ compris.
- **Proposition 3.1.** Elle est juste et générale : tout graphe, tout premier p.
- **Lemme L(d).** L'équivalence avec la question 1 est juste, puisque la dualité linéaire est exacte en dimension finie. k₀(d) ≥ d − 3 se déduit de d_NS^ℚ ≤ k + 4.
- **Tableau des petits cas.** Les valeurs exactes sont 𝔽₂ partout (théorème 1), 𝔽₃ pour G_{1,1}, G_{2,1}, G_{3,1}, G_{4,1}, G_{2,2}, G_{3,2}, et ℚ pour G_{1,1}, G_{2,1}, G_{3,2}. Le reste est un substitut. Pour 𝔽₃, le programme de C choisit un groupe de symétrie d'ordre premier à p : rotations et réflexions du cycle, et seulement la transposition des couleurs, d'ordre 4n, premier à 3 pour n = 5 et n = 7. La réduction par orbites est donc licite dans les deux sens.

## Portée

### Hypothèses réellement employées

| Énoncé | Imparité de n | Structure de Mycielski | Sommet z | Corps |
|---|---|---|---|---|
| Lemme 1.1, corollaires 1.2 et 1.3 (≥ 3) | non | non (tout graphe) | non | tout corps |
| Proposition 1.8 (identité entière) | non (vaut pour n pair) | oui : arêtes croisées pour les déformations | oui : étoile finale | ℤ |
| Théorème 1 (= 3) | oui, réduction modulo 2 | via 1.8 | via 1.8 | caractéristique 2 |
| Lemme 2.1 (Ch) | non | non (deux arêtes ab, bc) | non | ℤ |
| Lemme 2.3 (valeurs de K) | non | colonnes sans arête interne | oui | aucun |
| Proposition 2.4 (K₀ ∈ I₃) | oui, somme alternée | fenêtres Γ_m | oui | caractéristique ≠ 2 pour diviser par 2 |
| Théorème 2 (b) | via 2.4 | oui | oui | caractéristique ≠ 2, 3 ; calcul fini pour r = 1, 2 |
| Lemme 2.5 | non | non (tout γ, tout Q) | non | Q(c) inversible (objection 7) |
| Branche 2k + 4 | oui (W(C₀) impair) | via 1.8 | via 1.8 | p ∤ W(c) |
| Branche r + 5 | via 2.4 | oui | oui | caractéristique ≠ 2, p ∤ K(c) |
| Proposition 2.6 (4r + 7) | oui, somme alternée | fenêtres, bipartition | oui | tout corps |
| Proposition 3.1 | non | non | non | tout premier p |

### Généralisations démontrées ici

1. **Monotonie (objection 2).** Si G → H, alors d^F(H) ≤ d^F(G), pour NS comme pour PC et sur tout corps. Toute borne supérieure se transporte de G vers ses images homomorphes. Toute borne inférieure se transporte en sens inverse. [démontré]
2. **M_r(G) pour G quelconque non biparti.** Si G contient un cycle impair de longueur 2k + 1, alors C_{2k+1} → G, donc G_{k,r} → M_r(G). D'où d^{𝔽₂}(M_r(G)) = 3 (minorant du lemme 1.1, valable pour tout graphe). Sur ℚ, d_NS^ℚ(M_r(G)) ≤ min(g + 3, r + 5), où g est la maille impaire de G. Sur tout corps, d_NS(M_r(G)) ≤ 4r + 7. L'hypothèse « G est un cycle » est donc superflue pour tous les majorants du cycle. [démontré]
3. **Toute image homomorphe de G_{k,r}.** Si G_{k,r} → H, alors d^{𝔽₂}(H) = 3. Exemple : K₄, puisque G_{1,1} est 4-colorable. [démontré]
4. **Quadrangulations du plan projectif (esquisse détaillée).** On note X₄(G) le complexe obtenu en collant un disque sur chaque 4-cycle de G.
   - Le lemme 1.6 traite une déformation à travers un carré. Un aller-retour u, v, u se retire au prix de s(u, v) + s(v, u) = 1 + E1(u, v).
   - Une homotopie combinatoire dans X₄(G) est une suite de ces deux mouvements. Pour toute marche fermée W homotope à un point dans X₄(G), on a donc T(W) − |W|/2 ∈ I₃^ℤ, car les déformations conservent la longueur.
   - Si G a une marche fermée C de longueur impaire dont le double est homotope à un point, alors 2T(C) − |C| ∈ I₃^ℤ, et d^{𝔽₂}(G) = 3.
   - C'est le cas de toute quadrangulation non bipartie du plan projectif (Youngs 1996) : un cycle impair n'y est pas contractile, et son double l'est, car π₁ = ℤ/2. La proposition 1.8 est le cas G = G_{k,r}.
   - Statut : esquisse dont chaque pas est élémentaire, non formalisée, non testée hors de la famille. Elle coïncide sans doute avec le critère de Li 2016 (objection 1).
5. **Corps finis de grande caractéristique (objection 7).** Les branches 2k + 4 et r + 5 valent sur 𝔽_p pour p ≥ 5 assez grand devant n et r. [démontré, à reformuler]

### Ce qui ne se transporte pas

- Le minorant 3 est le seul minorant démontré. Aucune minoration au-delà de 3 ne se transporte, faute d'exister, sauf les valeurs exactes des petits cas : elles remontent en k à r fixé (objection 2).
- Le théorème 1 ne dit rien d'un graphe non 3-colorable dont aucun cycle impair n'a un double contractile dans X₄. Par exemple, un graphe 4-chromatique de maille 5 n'a aucun 4-cycle. La voie de l'identité y est vide [ouvert, non testé].
- Aucun énoncé ne concerne P contre NP. Le texte le dit, à juste titre.

## Ce qui tient

- **Théorème 1** : d_NS = d_PC = 3 sur tout corps de caractéristique 2, pour tous k, r ≥ 1. La preuve est complète, et le certificat est entier, explicite et n'emploie que (S) et (A). Rejoué : `certificat_lean.py 6 6`, 36 couples, tout vrai, contrôle n pair compris. Mon propre développement de E1 et E2 concorde.
- **Lemme 1.1** sur tout graphe et tout corps, avec la matrice explicite. C'est un résultat propre et réutilisable. Contrôlé aléatoirement sur quatre corps.
- **Théorème 2 (a), (b), (c)** : les majorants min(2k + 4, r + 5) pour NS et min(2k + 3, r + 4) pour PC sur ℚ, et 5 pour r ≤ 2. Rejoué : `colonne_k.py 6` (tout vrai) et `dcol_certificat.py` (49 s, tout vrai, jusqu'à la réfutation de G_{3,4} en degré 9, de 1 551 109 termes).
- **Proposition 2.6** : la borne 4r + 7 sur tout corps, uniforme en k, et la bipartition de T_r sans le Fait admis. Rejoué : `dloc_certificat.py` (2 s, tout vrai). Réfutations entières de degré 6 (r = 1) et 8 (r = 2) vérifiées dans ℤ[x].
- **Proposition 3.1** et la mise en forme de L(d).
- La séparation entre « démontré », « calculé » et « substitut » est presque partout tenue. Les écarts sont relevés aux objections 4 et 6.

## Contrôles rejoués

Tous lancés depuis `07_EXPERIMENTS/CYC-0087/contradicteur/rejeu/`, sorties dans `rejeu/sorties/` :

| Commande | Durée | Résultat |
|---|---|---|
| `certificat_lean.py 6 6` | 0,4 s | 36 couples : conditions Lean, identité sur ℤ, degré 3, mod 2 = 1 ; n pair 4, 6, 8 : tout vrai |
| `colonne_k.py 6` | 0,7 s | Ch, K_m + K_{m+1}, lecture à rebours, K = `poly_K`, valeurs de K : tout vrai |
| `dcol_certificat.py` | 49 s | K² − 9 entier (r = 1, 2), D_col ≤ r + 4 (r ≤ 4), compositions en degré 5 et r + 5 : tout vrai |
| `dloc_certificat.py` | 2 s | certificats entiers de y_A + y_B − 1, réfutations entières de degré 6 et 8 : tout vrai |
| `contradicteur/controles.py` (programme propre) | 0,1 s | lemme 1.1 sur ℚ, 𝔽₂, 𝔽₃, 𝔽₇ ; E1, E2, E2 (u = w), Ch ; transport par homomorphisme : tout vrai |

Temps de calcul total : environ une minute, sous le plafond de 30 minutes.

## Sources consultées pour l'antériorité

Deux recherches web, résultats de recherche seulement, sans ouvrir de PDF. Elles ont rendu Li 2016 (arXiv:1503.04680, critère du degré un sur GF(2)), De Loera 2008 (arXiv:0801.3788, essais NulLA sur les graphes de Mycielski), Lauria 2017 et Conneryd 2023 (degré linéaire sur tout corps pour d'autres familles). Buss 2001 et De Loera 2010 sont dans la bibliographie maîtresse.
