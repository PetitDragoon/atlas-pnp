<!-- CYC-0088 · rédacteur (phase 8) · réponse à la critique et aux écarts du formaliseur · 2026-12-07 · modèle claude-opus-5-5 · même contexte de rédacteur que la v1, distinct du contradicteur, du formaliseur et de la direction · lus : CRITICISM/CYC-0088-critique.md (en entier), 06_LEAN/CYC-0088/formalisation.md (en entier), contradicteur/q4_checks.py (en entier), Paper.tex l. 569–694 en plus des plages de la v1 · version corrigée : DRAFTS/CYC-0088-v2.md ; la v1 n'est pas modifiée · non lu : notes-direction.md · aucune opération git, rien écrit dans memoire/ -->
# CYC-0088 · Réponse du rédacteur à la critique et aux écarts du formaliseur

## Questions et réponses

**Quelles objections sont acceptées ?** Toutes les douze objections du contradicteur et les cinq écarts du formaliseur sont acceptés sur le fond ; aucun n'est rejeté. L'objection 12 porte sur une fiche que ce rôle ne modifie pas : elle est acceptée, mais transmise au lieu d'être appliquée. L'écart 4 du formaliseur est un constat qui ne demande aucune correction.

**Que change l'objection 3, la plus importante ?** En caractéristique fixe p, l'identité de Frobenius développe g^(q−1) en chemins de u(p − 1) indices, avec u = poly(M) : l'obstacle que la v1 plaçait à l'évaluateur de Kronecker disparaît, et la voie π∘Y passe `[Inférence]`. Il reste le coût d'une requête dans le rejeu, qui limiterait une réparation par les valeurs aux circuits de degré formel ≤ n^(1+2τ/3) environ, avec τ ≤ 10^(−7) : un gain réel sur le seuil « degré ≤ n », mais infime, et `[Inférence d'échelle]`. En caractéristique 0 hors constantes entières, p doit avoir poly(M) bits, les chemins deviennent exponentiels, et l'obstacle reste.

**La conclusion du cycle change-t-elle ?** Non sur le fond, oui sur la forme. L'étape d'identification reste la première qui casse, mais comme règle d'inférence : le témoin de petite taille est un circuit de n portes sur la cible m_(0…0). Pour f_n à la taille du théorème, l'étape équivaut à la borne fonctionnelle. La branche « ne s'applique pas » ; elle ne devient pas fausse.

## Décompte

| | Acceptées | Acceptées en partie | Rejetées |
|---|---|---|---|
| Objections du contradicteur (1 à 12) | 12 (dont la 12 transmise, non appliquée) | 0 | 0 |
| Écarts du formaliseur (1 à 5) | 5 (dont le 4 sans correction) | 0 | 0 |
| **Total** | **17** | **0** | **0** |

## Réponses aux objections du contradicteur

### Objection 1 · Taille des témoins — acceptée

**Argument.** Le contradicteur a raison. T1, C0 et T2 partent d'un circuit exact de f_n ; le seul circuit exact explicite est le circuit naïf, de taille de l'ordre de n·2ⁿ, bien au-delà de M = 2^⌈n^σ⌉. Dans le régime du théorème, aucun témoin explicite n'est donc donné pour f_n. Sous H1 et H2, c'est forcé : par C′, un circuit fonctionnel de f_n de taille ≤ M/O(n²) à petites constantes a automatiquement un motif faux. L'étape restreinte à cette taille vaut donc pour tous ces circuits si et seulement s'il n'y en a aucun, c'est-à-dire si la borne fonctionnelle est vraie.

Le bon énoncé distingue deux choses :

- l'étape 4 est une **règle d'inférence** qui n'utilise rien de propre à f_n ; elle est réfutée à petite taille par T1 appliqué à la cible m_(0…0) : un circuit de n portes, juste sur le cube, dont la case (0…0) vaut 0 au lieu de 1 ;
- pour f_n à la taille du théorème, les témoins ne réfutent rien ; ils illustrent la forme de la cassure à taille exponentielle.

Le complément `complement_v2.py` vérifie le témoin sur m_(0…0) (exhaustivement pour n = 2, 3, 4, sur 500 points pour n = 6).

**Endroit modifié dans la v2.** Première question de « Questions et réponses » ; ligne 4 de la table ; section « La première étape qui casse » (nouveau paragraphe « Témoin de petite taille », témoins sur f_n présentés comme illustrations) ; nouvelle section « Ce que les témoins réfutent, et ce qu'ils ne réfutent pas », qui énonce l'équivalence.

### Objection 2 · « Conversion générique exclue » par Hrubeš 2016 — acceptée

**Argument.** Hrubeš exclut, sous VP ≠ VNP, un passage bon marché au représentant multilinéaire. L'étape 4 ne demande qu'un défaut nul sur les supports du motif (B2), ce qui est bien plus faible. La v1 écrivait que le représentant « est exactement ce qui rendrait l'étape vraie » : il suffit, mais il n'est pas nécessaire. La conversion générique « fonctionnel → défaut nul » reste ouverte ; c'est la question SIZE ⊆ SML(VP) à perte modérée. Son existence entraînerait, sous H1 et H2 et avec un raccourcissement en caractéristique 2, une borne de la forme ⊕P ⊄ SIZE(2^(n^(Ω(σ)))) `[Inférence]`. J'écris Ω(σ) plutôt que la forme 2^(n^σ)/poly de la critique, parce que la perte polynomiale de la conversion se compose avec le seuil M/O(n²).

**Endroit modifié dans la v2.** § R1, puces « Déduction » et « Ce qu'il ne décide pas » ; § R4 (a), puces « Conversion vers le représentant multilinéaire » et « Conversion vers un défaut nul ».

### Objection 3 · La rupture (b1) en caractéristique fixe — acceptée, avec une précision

**Examen de l'identité sur le texte (l. 569–723).**

- Au § 5.1, chaque équation g_i entre par la puissance g_i^(q−1) (l. 599, 642). q est la première puissance de |E| au-dessus d'une borne de pôles simplement exponentielle (l. 663), donc q = p^u avec u = poly(M). Les entrées de W se calculent par orthogonalité sur (E′)^× (l. 699–722) ; seules les l. 714–716 évaluent les g_i dans un chemin.
- En caractéristique p, (Σ_α w_α)^(p^k) = Σ_α w_α^(p^k). Comme q − 1 = (p − 1)(1 + p + ⋯ + p^(u−1)), on a g^(q−1) = Π_{k<u} (Σ_α w_α^(p^k))^(p−1). En développant, c'est une somme sur des suites de u(p − 1) indices.
- Dans la voie π∘Y, l'identité (3) écrit chaque case comme somme de 2ⁿ évaluations du tableau homogène ; chaque g_i est donc une somme d'au plus 4ⁿ termes indexés par 2n bits. Un chemin devine u(p − 1)·2n bits et le point z de la l. 709, puis fait poly(M) opérations. **Si p est fixé, c'est poly(M), comme l'exige le lemme 3.2.**
- Le complément v2 vérifie l'identité dans GF(2⁸), GF(3²), GF(5²) et F₇, et le développement explicite en chemins (jusqu'à 6 561 chemins de 8 indices) : la somme sur les chemins redonne (Σ w)^(q−1) dans tous les cas.

**Caractéristique fixe et caractéristique 0, nettement séparées.**

- *Caractéristique p fixe* : l'évaluateur n'est pas un obstacle. La voie π∘Y passe pour les circuits de bord et les constantes de 𝔽̄_p, ce qui lève la réserve Q6 dans ce cas `[Inférence]` : l'identité est démontrée, mais je n'ai pas refait la déformation du § 4 pour π∘Y.
- *Caractéristique 0, constantes entières* : on réduit modulo un petit premier fixe p₀ hors de la liste exclue (l. 301–303) et l'on est ramené au cas précédent.
- *Caractéristique 0, constantes non entières ou circuits de bord* : le lemme 4.1 impose un p de poly(M) bits (l. 392–402). Le facteur p − 1 rend les chemins exponentiellement longs. L'obstacle reste, à ma connaissance ; c'est une difficulté de cette voie, pas une impossibilité démontrée.

**Précision que j'ajoute.** La v1 localisait mal (b1) dès le départ. Pour un circuit **exact** à constantes dans un petit corps, donc pour le cas booléen avec des constantes dans F₂, la proposition C′ et le lemme R n'utilisent ni les §§ 4–5 ni l'évaluateur : les poids scalaires ou la représentation régulière suffisent. L'évaluateur ne compte que pour les circuits de bord et les grandes constantes.

**Ce qui reste de la réparation par les valeurs.**

- Format Y^Σ : la coordonnée x est la somme des coefficients de support S_x, pour des circuits de degré formel ≤ D. Par B1 et B4, l'étape 4 tient alors pour tout circuit fonctionnel de degré ≤ D.
- Le rejeu doit deviner le degré t ≤ D et un arbre à t feuilles de support S_x : coût Õ(D) par case au lieu de Õ(n) (l. 863–864).
- Budget (l. 834, 1072–1078) : O(2^(−𝒯))·Õ(rD) + O(V₀) = o(r·n^(1−τ/3)), d'où D ≲ 2^𝒯·n^(1−τ/3) ≈ n^(1+2τ/3). Comme 2^𝒯 ≤ n^(10^(−7)) (l. 836), le gain sur l'exposant est infime. Si V₀ croît comme Õ(rD·n^(−0,2)), il faut aussi D ≲ n^(1,2−τ/3), condition plus faible.
- Classe couverte : circuits fonctionnels de f_n de degré formel ≤ n^(1+2τ/3) environ, à constantes dans 𝔽̄_p (ou de bord) en caractéristique fixe, ou entières en caractéristique 0.
- Statut : `[Inférence d'échelle]`. Elle n'est pas couverte par H1, qui porte sur le format Y : il faut un lemme 3.2 modifié pour Y^Σ (H1′), que je n'ai pas démontré.
- Ni surestimé ni sous-estimé : c'est un gain réel sur le seuil « degré ≤ n », démontré sous H1 et H2 ; ce n'est pas une borne booléenne générale, car un circuit booléen de taille M a un degré formel jusqu'à 2^M ; la chute (c) reste réelle pour un degré non borné.

**Endroit modifié dans la v2.** Troisième question de « Questions et réponses » ; ligne 13 de la table ; section « Jusqu'où la garantie se transporte » (ancienne « Ce qui reste `[Inférence]` », dont la puce « Autre voie, qui casse » est retirée) ; nouvelle section « Objection 3 · L'identité de Frobenius et ce qui reste de la réparation par les valeurs » ; § R4 (b) réécrit.

### Objection 4 · Verdict de T3 — acceptée

**Argument.** Lu à la lettre, le lemme 3.3 demande que c tout entier soit dans l'adhérence (l. 329). Pour T3, c′ ≠ c : l'étape 4 littérale casse aussi. On la répare sans coût en appliquant le lemme 3.3 en c′, puis H2 (proposition M). Le bon verdict est « tient après modification ».

**Endroit modifié dans la v2.** Section « La première étape qui casse », puce T3.

### Objection 5 · « Ne survit pas » — acceptée

**Argument.** La démonstration réfute l'inférence, pas le théorème pour les circuits fonctionnels. La bonne formule est : « la branche ne s'applique pas ; savoir si sa conclusion vaut pour les circuits fonctionnels reste ouvert, et équivaut, pour f_n, à la borne fonctionnelle ».

**Endroit modifié dans la v2.** Première et troisième questions de « Questions et réponses » ; fin de « Ce que les témoins réfutent » ; titre et premier paragraphe de « Échelle, si la branche s'appliquait ».

### Objection 6 · Lemme 3.2 « sans lecture du circuit » — acceptée

**Argument.** La colonne « lecture » était juste pour la preuve du théorème 3.1, où W vient du lemme 3.3, et fausse pour la proposition C′, où W = ρ(a^μ) encode les constantes du circuit. Le lemme R du contradicteur est juste ; je l'ai refait. Sens direct : si π(Y(a)) = π(c), H2 donne F(Y(a)) = F(c). Réciproque : F(y) = (y_ν − Y(a)_ν)/(c_ν − Y(a)_ν), de degré 1. Le complément v2 vérifie la réciproque modulo 2, 3, 5 et 7.

**Endroit modifié dans la v2.** Nouveau « Lemme R », après le corollaire ; ligne 14 de la table ; puce « Étape 14 » des dépendances en aval ; dernière puce des conséquences de C′.

### Objection 7 · Filtre d'algébrisation — acceptée

**Argument.** Ã est une extension de faible degré de l'oracle, pas du circuit supposé. L'algébrisation est une propriété d'une preuve entière relativement à (A, Ã), pas d'une étape, et personne n'a défini une version relativisée de la branche. Seul reste démontré, sur les définitions rapportées : une preuve de ⊕P ⊄ P/poly ne peut pas algébriser.

**Endroit modifié dans la v2.** Section « Filtre d'algébrisation », coupée en « Démontré » et « Heuristique » ; K4 marquée comme règle de conduite ; « Limites », nouvelle rubrique « Heuristique ».

### Objection 8 · H2 marquée `[Inférence]` — acceptée

**Argument.** Le texte l'impose (l. 731–732, 742–746, 843, 856, 858–860, 1292), et la raison de dénombrement (C(3n − 1, n) > 2ⁿ) exclut toute autre lecture.

**Endroit modifié dans la v2.** Section « Ce que lit F ([lu]) » ; ligne 14 de la table ; H2 retirée des `[Inférence]` restantes.

### Objection 9 · l. 1292 comme lieu de la rupture (b2) — acceptée

**Argument.** Ce qui lie, c'est le coût Õ(D) d'une analyse face au budget Õ(rn) d'une équipe (l. 863–864, 754). J'ajoute une raison plus simple que celle de la critique : il n'est même pas besoin de relever L. L'identité Rr(2D − 1) ≤ L = r² donne D ≲ r/(2R) = 2^(n^ρ)/n^(O(τ)), qui est exponentiel ; elle ne lie pas pour D polynomial.

**Endroit modifié dans la v2.** Section « Ce qui reste de la réparation par les valeurs », puce « La l. 1292 ne lie pas » ; § R4 (b) ; écart 5 de la v2.

### Objection 10 · Renvoi « 3^(O(n)) (l. 255) » — acceptée

**Argument.** La l. 255 parle de 3^(O(d)) pour d sommets de l'expandeur de la branche sans raccourcissement. La v1 en faisait un renvoi ; c'était une analogie. La phrase où il figurait est retirée avec la puce « Autre voie, qui casse », et l'analogie est signalée comme telle.

**Endroit modifié dans la v2.** « Ce que le cycle ne décide pas », dernière puce.

### Objection 11 · Échelle — acceptée

**Argument.** ⊕P ⊄ P/poly donnerait aussi, en uniforme, P ≠ ⊕P et P ≠ PSPACE. La traduction sur F₂ demande des constantes dans F₂, ou dans une extension de degré polynomial simulée bit à bit, et un raccourcissement en caractéristique 2.

**Endroit modifié dans la v2.** Section « Échelle, si la branche s'appliquait », puces « Sur F₂ » et « En caractéristique 0 ».

### Objection 12 · Fiche de cadrage, constat 2 — acceptée, transmise

**Argument.** Juste : dans l'exemple de la fiche, la cible a le degré 2n et l'ordre utilisé est 2n + 1, alors que le titre parle d'« ordre n + 1 ». Et un relèvement propre à la seule cible ML(g) suffit déjà à contredire VP ≠ VNP. Ce rôle ne modifie pas les fiches : la correction est transmise à la direction.

**Endroit modifié dans la v2.** Écart 6 de la section « Écarts ». La fiche `fiches/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md` n'est pas modifiée.

## Réponses aux écarts du formaliseur

### Écart 1 · Hypothèse de T2 et du point 3 du corollaire — accepté

**Argument.** hom_n([C]) = f_n ne rend pas C fonctionnel : [C] = f_n + 1 a la bonne composante de degré n et vaut f_n + 1 sur tout le cube. T2 coïncide avec C sur le cube ; il est donc fonctionnel si et seulement si C l'est. Le degré formel ≤ n + 1 demande deg [C] ≤ n + 1. Le complément v2 vérifie le contre-exemple pour n = 2, 3, 4 sur ℤ, F₂ et F₃. La conclusion du cycle n'en souffre pas, puisque les témoins partent d'un circuit exact.

**Endroit modifié dans la v2.** Corollaire, point 3, et sa remarque ; puce T2 des témoins.

### Écart 2 · Lemmes A et B sur tout anneau commutatif — accepté

**Argument.** Lean prouve les lemmes A et B sur tout anneau commutatif, pour toute cible multilinéaire et tout support. La v2 le dit ; la proposition C′ et la suite demandent toujours un corps.

**Endroit modifié dans la v2.** « Conventions » (anneau et variables) ; en-têtes du lemme A, du lemme B et du corollaire.

### Écart 3 · B1 par B4, sans unicité — accepté

**Argument.** L'identité `alt_eval`, (B0) dans la v2 et (4) dans la critique, vaut pour tout polynôme. Appliquée à P et à f_n, elle donne B1 sans passer par l'unicité du représentant multilinéaire. Cet ordre montre aussi que B1 est une donnée de sorte V. La preuve de A5 (sens direct) passe désormais par (B0).

**Endroit modifié dans la v2.** Lemme B réordonné : (B0) démontrée d'abord, puis B4, B1, B2, B3 ; preuve de A5.

### Écart 4 · (A2), le cas m = n est atteint — accepté, sans correction

**Argument.** C'est un constat : l'élément obtenu a alors Q = 1, et le signe (−1)^m·(−1)^m = 1 est vérifié. La v2 le mentionne.

**Endroit modifié dans la v2.** Énoncé de (A2).

### Écart 5 · (A5) réciproque demande n ≥ 2 — accepté

**Argument.** Un monôme non multilinéaire de degré n n'existe que si n ≥ 2 ; la condition est ajoutée à l'énoncé et à la preuve.

**Endroit modifié dans la v2.** Énoncé et preuve de (A5).

## Points de la critique hors objections

- **Question Q4.** Je reprends dans la v2 les réductions (R-a) à (R-d) : SML(VP) est compris entre VP_sml et VNP_sml (Valiant 1979, d'après la critique) ; une réponse positive pour f_n ne contredit rien de connu ; une réponse négative n'entraîne aucune borne booléenne connue ; la question test sur le produit de Hadamard. Q4 reste ouverte.
- **Avis sur le niveau.** La critique juge le niveau 3 atteignable après correction des objections 1 à 7, pour l'énoncé local du cycle. Ces corrections sont faites dans la v2. Comme le dit la critique, la proposition C′ (conditionnelle à H1), la voie π∘Y, l'extension au degré n^(1+2τ/3) et Q4 ne relèvent pas du niveau 3.
- **Contrôles nouveaux.** `laboratoire/07_EXPERIMENTS/CYC-0088/complement_v2.py`, bibliothèque standard, lancé avec `python3 -I` : 2 745 contrôles, code 0, 1,38 s mesurées ; sortie dans `laboratoire/07_EXPERIMENTS/CYC-0088/sorties/complement_v2.txt`. `experience.py` n'est pas modifié.

## Références

Les mêmes que la v2 : OpenAI 2026, Hrubeš 2016, Valiant 1979, Aaronson 2009, Bürgisser 2024, Lang 1954. Le détail des éditions et des statuts de lecture figure dans la table des références de `laboratoire/05_PROOFS/DRAFTS/CYC-0088-v2.md`.
