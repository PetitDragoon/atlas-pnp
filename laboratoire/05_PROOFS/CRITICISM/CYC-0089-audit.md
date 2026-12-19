# CYC-0089 · Audit de la démonstration, version 2

Auditeur : agent Claude Opus, contexte neuf, 7 décembre 2026. Je n’ai produit aucune pièce de ce cycle. J’ai lu, dans l’ordre prescrit, l’énoncé figé, la version 1, la critique, la réponse de l’auteur, la version 2 en entier, l’expérience et ses deux programmes, la formalisation et `Potentiel.lean`, la liste des programmes du contradicteur et le début de la confrontation, ainsi que `QUALITY_GATES.md`. Je n’ai pas lu `notes-direction.md` et je n’ai fait aucune recherche sur le web. Mes propres programmes sont dans `laboratoire/07_EXPERIMENTS/CYC-0089/auditeur/`. Ils emploient la bibliothèque standard seule et ont été écrits sans consulter le code des autres intervenants.

## Questions et réponses

**Le résultat tient-il ?** Oui. J’ai relu chaque preuve de la version 2 et refait seul les points les plus exposés : le théorème du potentiel, le lemme 5 et le théorème 6, la chaîne (P1)–(P9) du plancher avec ses constantes et son seuil, le nouveau théorème 15 (contraintes, majorations, constante 4, seuil 2^{2^{16}}) et le théorème 19. Je n’ai trouvé aucune étape fausse dans un énoncé qui sert à la conclusion. J’ai trouvé une seule affirmation fausse, introduite par la version 2 et utilisée nulle part : la proposition 10 (iii) lue sur 𝔽_p. Le témoin est donné plus bas.

**Quel niveau ?** Niveau 3 pour les questions 1 et 2 : la démonstration est complète, critiquée, auditée, et sa portée est précisée. Pour la question 2, cette portée est le modèle de coût de l’énoncé, sur ℚ. Niveau 2 pour la question 3 : le résultat est partiel, l’obligation ouverte O1 est nommée, et l’énoncé autorisait ce rendu. Le niveau 4 est exclu, car aucune cible Lean n’a été figée.

**Quelle réserve principale ?** Une réserve de portée, pas de preuve. Certaines phrases de la version 2 annoncent un peu plus que ce qui est démontré :
- « réfuté pour R > Q(1 − 2/r) », à propos des étiquettes partielles : seuls des points isolés sont réfutés, et la zone ouverte est plus large que celle que le texte déclare ;
- « on ne gagne qu’une constante », à la question 1 : c’est une constante dans l’exposant de c, pas un facteur constant sur c ;
- trois restes de rédaction : la proposition 10 (iii) sur 𝔽_p, une ligne périmée dans « Hypothèses réellement employées », et l’affirmation « ordre inverse » au théorème 9 (iv).

## Pièces examinées

| Pièce | SHA-256 |
|---|---|
| `laboratoire/01_PROBLEM/cycle-0089/spec.md` | `8766d7bd1867b735327496bac9dc7316578c9de658d195a3e13f15138192b30e` |
| `laboratoire/05_PROOFS/DRAFTS/CYC-0089.md` (v1) | `89f26de03fdf53c10b161168cb007a8635a8461c00ccb795e2b755b757fa28e3` |
| `laboratoire/05_PROOFS/CRITICISM/CYC-0089-critique.md` | `2e603e9eb0e2e95d06023c3770e60e5f591dbf344da4f0b3f0a460366a3c9e7d` |
| `laboratoire/05_PROOFS/CRITICISM/CYC-0089-reponse.md` | `75cca08f34c8f7dd20e3d4aa4b5eb3c51f6aa38ab80315dd4c51cb49be7a3b46` |
| `laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md` (**auditée**) | `2eb4aa57aff8c3a81e490ab468d8c45809b8ffb8367a2814bd0f7eca26dcd8ba` |
| `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0089-experience.md` | `8059e66fad8850af8f2fc0f695d1d53ad11e14788ae1af6ae3daeb472d1af8fe` |
| `laboratoire/07_EXPERIMENTS/CYC-0089/experience.py` | `183df9170096cba7e80d0792c5e433a2f9549e002ffe3bd0d2846c439d5f294a` |
| `laboratoire/07_EXPERIMENTS/CYC-0089/sortie_experience.txt` | `6df7139092b07744d455307e8f7d2cdde6023394e1900bea07daa5a03cccedf4` |
| `laboratoire/07_EXPERIMENTS/CYC-0089/experience_v2.py` | `5524afb546cc538e7eaa2be59e41cd6aa40b41fef29430a7674014b93911afd3` |
| `laboratoire/07_EXPERIMENTS/CYC-0089/sortie_experience_v2.txt` | `be379f8774b9ce0d69ad673a1fa6012ddb09821707e5d1c5e251dce176adeb24` |
| `laboratoire/06_LEAN/CYC-0089/formalisation.md` | `fd85b30ea3edd3f206dc776921481c4d8f896375e56c1ba77a063635ce140d62` |
| `laboratoire/06_LEAN/CYC-0089/Potentiel.lean` | `2da2ee39396b5a5ed5223041b04a25b235be953dd0410f1d9c35485640791ab4` |
| `.outils/lean-4.24.0-darwin_aarch64/bin/lean` | `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437` |
| `laboratoire/03_EXPLORATION/CYC-0089-confrontation.md` | `a09be088ec4756873eedf1ea94318b5f04b6e1090b6030b75b61e956767db644` |
| `contradicteur/plancher.py` | `fc028d605f821688d12f8afa6ee8f95291f3f3250c64a5b27c5752f39c023823` |
| `contradicteur/petits_cas.py` | `b0194463945f35698e182b5f08286eb3b4d89f34cd310380d721e44bbea334d0` |
| `contradicteur/inegalites.py` | `b7abbd28a26cbd68d917b6b128fd43b109d9b59731396e6908f98cf27bffd75f` |
| `contradicteur/etiquettes.py` | `9420ffe2d53dd4020712f8be4fe420d052104f154831e667e3d4061abc6a7f4a` |
| `contradicteur/lemme5_exact.py` | `71590ba854cf6a73184f9fba7318dc086958595fa47894c51e0ce15d67f81bf6` |
| `contradicteur/c9_controle.py` | `2a8467ac29197756168edb6074b7cc5fbc9e58c061d6635d97f7c282b3ac335a` |
| `contradicteur/c322_recherche.py`, `c322_glouton.py` | `b62bbcff…c335a`, `b0f34ac3…93f1` |
| `auditeur/audit_petits_cas.py` | `d601a385211d6bd1e5e76847f6d5e865900d7aa417f2e9e0a3537ef41dd1d910` |
| `auditeur/audit_bornes.py` | `8043e81323413e43fa59f81e6d4be0e131d913d433d675cfb07ca1eee2400bdf` |
| `auditeur/audit_plancher.py` | `df5c514475bd25d19344033e97435a9188b78d131ec14eba22be49890b5c70b5` |
| `auditeur/audit_etiquettes.py` | `fefb423aeb4ed845ec060fe6a6ed3af9c4fe270b4fffeb0742e1d2a9cb4e15e2` |

Je n’ai pas exécuté les programmes du contradicteur, et je n’en ai lu que les noms et les empreintes. Seuls les deux programmes du laboratoire ont été rejoués.

## Vérification par énoncé

J’ai vérifié les hypothèses et le modèle avant les preuves. Les définitions de la version 2 sont bien celles de l’énoncé :
- E(u, w) et |E(u, w)| = dist(d_u, a_w) ;
- l’admissibilité, avec la diagonale libre si et seulement si dist(a_u, d_u) ≤ R − 1 ;
- le rang de I − M, pris sur ℚ ; c = c_ℚ, et les autres corps sont annoncés comme tels ;
- l’équilibre de K ;
- le modèle de coût : C_q avec q = ⌊3nR/Q⌋, L = r·h·c, M/D ≤ h ≤ 2M/D, 12D² ≤ M, 2Qr² ≤ n, n ≤ M ≤ 3n.

Aucune hypothèse n’est ajoutée en silence. Le théorème 14 n’emploie que h ≥ M/D. Le théorème 15 n’emploie que h ≤ 2M/D et M ≥ n. Tout le reste est déclaré dans « Hypothèses réellement employées ».

| Énoncé (v2) | Verdict | Ce que j’ai refait moi-même |
|---|---|---|
| Th. 1 (réduction au minrang) | vérifié | Les deux sens ont été relus. Le prolongement de A en M est admissible, et le rang est conservé ligne par ligne. |
| Lemme 2 (bloc triangulaire) | vérifié | Relu. Contrôle A1 et A7 : les certificats et le plus grand ensemble acyclique. |
| Th. 3 (potentiel), y compris le renforcement « w quelconque » et le sens du rangement | vérifié | Preuve relue. Rangées par φ(a) décroissant, les étiquettes ne présentent aucun arc u_i → u_j pour i < j, donc la sous-matrice est triangulaire inférieure. Contrôle A6 : \|S_H\| = D·ρ en entiers exacts, S_H ⊂ B′ et H(a) croissant le long des arcs, sur 36 triplets (r ≤ 5, Q ≤ 4). |
| Th. 4 (a) | vérifié | Calcul refait : χ ≥ 1 − 4s ≥ 0 ; 1 − cos θ ≥ 2θ²/π² ; intégrale √π/(4√(sQ)) ; constante 0,23499 < 0,2350. Contrôle B1 : 61 050 triplets, en Decimal à 60 chiffres. |
| Th. 4 (b), (c) | vérifié | Hérédité 4Q³ + 8Q² + 5Q + 1 ≥ 4Q³ + 8Q² + 4Q refaite. (√Q − 1)² ≥ 9Q/16 ⇔ Q ≥ 16, et e^{−64/9}/2 = 4,07·10⁻⁴. Contrôle B2 : 24 420 cas, r pair. |
| Lemme 5 (i)–(iii) | vérifié | Rapports consécutifs, bornes de k₀ et positivité refaites. Contrôle B3 : p_H pour 10 valeurs de r, et sept p rationnels dont 1/7 et 19/20, Q ≤ 150, b(k) exacts. |
| Th. 6 (a)–(d) | vérifié | Somme des deux exposants : (1 + 1/(1 − α))/s = (2 − α)/((1 − α)s). Constantes 0,4604 (≤ 0,4605), 2,8536, 2,5322, puis 2,854 × 2,533 × 9/4 = 16,27 < 16,3 ; et J ≤ 2R, α < 3/4, 5·6·9/4 = 67,5. Contrôle B4 : 150 514 comparaisons, m ∈ {1, 2, ⌈√Q⌉}. |
| Exposant 1/(4s) | vérifié | Limite de (b). |
| Th. 7 (R = 1) | vérifié | Contrôle A3 : rang de I − V₀ = N(N − 1)/2 sur ℚ et 𝔽₂, ensemble acyclique de même taille, sur 7 couples. |
| Prop. 8 (cliques, codes) | vérifié | Les preuves (i) et (ii) ont été relues. Contrôle A2 : matrices construites, admissibles, de rangs 8, 10 et 9 sur ℚ, 𝔽₂, 𝔽₃ et 𝔽₅, et c(2, Q, Q) ≤ 1 pour Q ≤ 4. |
| Th. 9 (i)–(iii) | vérifié | D·s^Q = (⌊r/2⌋⌈r/2⌉)^Q. Certificats rejoués (A1). |
| Th. 9 (iv) | vérifié avec réserve (rédaction) | L’ordre écrit en v2 est valide : il est dans B′ et ne présente aucun arc vers l’avant (A1). En revanche, ce **n’est pas** « l’ordre inverse de l’énumération de la version 1 », comme le texte l’annonce : l’inverse exact est 11\|22, 10\|22, 01\|22, 01\|12, 00\|22, 00\|21, 00\|12, 00\|11. Cet inverse est valide lui aussi ; c’est celui de `cert322` en Lean. Le maximum acyclique 8 a été recalculé par recherche exhaustive (A7). |
| Prop. 10 (i), (ii) sur ℚ et 𝔽_p, p impair | vérifié | Contrôle A4 : 60 constructions explicites de Π_s, V₀, W₀ et f(W₀) sur ℚ, 𝔽₃ et 𝔽₅. Dans chaque cas, la matrice est admissible et son rang égale la formule spectrale. |
| Prop. 10 (iii) | **faux sur 𝔽_p pour p ≤ Q** ; vrai sur ℚ | Témoin (A5) : 𝕂 = 𝔽₃, f = X + 1 (degré 1, donc R = 2), Q = 6. Alors A_f = {0, 1, 6}, qui contient deux pairs (0 et 6) au lieu d’un au plus. La v2 a étendu l’en-tête de la proposition à 𝔽_p sans restreindre (iii). Aucune autre preuve n’emploie (iii). |
| Non-optimalité de V₀ f(W₀) | vérifié | Valeurs 10 et 13 de la famille (C2 rejoué), contre 8 et 10 certifiés. |
| Th. 11 (i)–(iii) | vérifié | Chernoff entropique et Taylor relus, et choix de la fenêtre refait. Contrôle B5 : fenêtre exacte ≤ forme à deux termes ≤ 2e^{−x/2}, et D·ρ ≤ min(fenêtre, \|B′\|/2) ≤ (D − √D)/2, sur 61 050 cas. La condition p ≥ R (p impair) pour 𝔽_p a aussi été relue. |
| Th. 12 (i), (ii), (iv) | vérifié | Relu ; contrôle B7 de cohérence pour (iv). |
| Th. 12 (iii) | vérifié | Minoration : x ≥ 1 et max(ln 2, x/2 − ln 2) ≥ x/4. Majoration : 67,5 + ln 16 ≤ 70,3 et 64 ln(9/2) = 96,26 ≤ 96,3. Contrôle B6 : 53 900 cas, √Q ≤ R ≤ Q. La minoration x/4 vaut sur ℚ (et sur 𝔽_p, p impair ≥ R), comme le texte le dit. |
| Prop. 13 | vérifié avec réserve (lemme cité) | La preuve est juste, McDiarmid 1989 restant cité. La proposition ne sert à aucune autre preuve. |
| Th. 14 (plancher), avec les étapes (P1)–(P9) et le seuil | vérifié | Chaque étape a été relue, avec ses quantificateurs. Constantes recalculées en Decimal (contrôle P) : 0,495 ; 0,249975 ; 149,8857 ; α₁ < 0,0134783 ; coefficient 1,006932 ≤ 1,007 ; ln(log₂100/8) = −0,185749 ; 0,295612 ; 0,481362 ≤ 0,4814 ; 10,41939 ; 9,68354 ; 0,003798 ; 13,9649. Seuil : h(24) = 0,48207 et racine de h′ en 9,4134. ε₀ ≥ λ²/(4√ℓ) dès λ ≥ 24, et ≤ 1/50 dès λ ≥ 27. Contrôle G, sans valeur de preuve : le minorant ponctuel reste au-dessus du plancher sur une grille, pour λ ∈ {16, …, 28}. |
| Remarque « Portée » (O7) et facteur polynomial | vérifié | — |
| Th. 15 (majoration dans le modèle) | vérifié | (Q1)–(Q6) relus. Les factorisations de A et B se retrouvent, avec (λ/√ℓ)·B = (2λ + 4)/(ℓ − 2λ − 10). Monotonie relue, et contrôlée au pas 1/50 sur [16, 56]. A(16) = 2,634702, B(16) = 0,008795, κ₁ = 7,930489 ≥ 2e. κ₁/2 + 4/256 < 3,981 ≤ 4, et y₁ ≤ 0,4957 < ½. Contrôle T : pour 1 041 valeurs de λ (pas 1/20 sur [16, 40], entiers de 41 à 600), Q et R sont calculés exactement, puis contrôlés : log₂12 + 4Q·log₂r ≤ ℓ, log₂(2Q) + 2 log₂ r ≤ ℓ, 6R ≤ Q. Le majorant terme à terme est ≤ 3,427·λ²/√ℓ. |
| Corollaire 15′ (Θ dans le modèle, sur ℚ) | vérifié | Il découle des théorèmes 14 et 15. Les constantes asymptotiques sont 13,9(ln 2)²/4 = 1,6696 et 3√(8 ln 2)/2 = 3,5322. ε₀/ψ ne vaut encore que 1,19 à λ = 200 : la constante 1,67 est approchée très lentement. |
| « Paramètres du manuscrit (voie écartée) » | vérifié (algèbre de 6R ≤ Q) | 6R ≤ Q ⇔ √λ₀ ≥ 3072ν. Rien n’est fondé dessus. |
| Th. 16 (i)–(iv) | vérifié | (iv) : k ≥ 2 ; cas k = 1 réglé ; exemple produit contrôlé en E4. |
| Th. 17 (grappes) | vérifié | Nouvel exemple (E2) : grappes de tailles 2, 3, 1 ; ensemble acyclique de 11 = rang 11 de la matrice d’échange = (36 − 14)/2. |
| Prop. 18 (i)–(iv) | vérifié | E3 : (ii) avec Q = 6 (équilibré, diamètre 4) ; (iv) : clique, rang 1, et 1/36 < 9/256. |
| Prop. 18 (v) et leur résumé « réfuté pour R > Q(1 − 2/r) » | vérifié avec réserve (portée) | (v) est juste comme condition nécessaire. Mais aucun énoncé ne réfute le transport **sur toute** la plage R > Q(1 − 2/r) (voir N4). |
| Th. 19 | vérifié | E1 : l’identité E_ξ Var_K φ_ξ = Σ_t (1 − Σ_g p_{tg}²)/4 a été vérifiée **exactement en Fraction, sur tous les ξ** (512 et 4 096 tirages), pour 9 ensembles K équilibrés aléatoires. Elle contient la nullité en moyenne des covariances. Paley–Zygmund relu ; conclusion vérifiée sur une instance r = 4, Q = 8. |
| Section 9 (corps) | vérifié avec réserve | Les trois blocs sont justes, et la remarque fondée sur Plotkin 1960 est juste comme borne sur la construction (2^{k_m} ≤ 2R pour m ≥ 2R − 1). Réserve : la proposition 10 (iii) sur 𝔽_p (N1) et la ligne périmée de « Hypothèses » (N2). |

**Fidélité de la liste « Changements depuis la version 1 ».** J’ai comparé la v1 et la v2 ligne à ligne. Les sept points annoncés correspondent aux modifications effectives, et je n’ai trouvé aucune modification de fond non annoncée. Deux écarts relèvent de la rédaction :
- l’extension de l’en-tête de la proposition 10 à 𝔽_p n’a pas été répercutée sur (iii) (N1) ;
- la première puce de « Hypothèses réellement employées » garde la condition de la v1 (N2).

## Objections et réponses

| Objection | Levée ? | Objection résiduelle |
|---|---|---|
| O1 (majeure) : Θ sans majoration dans le modèle | **levée** | Aucune. Le théorème 15 est juste, avec sa constante 4 et son seuil 2^{2^{16}}, et je l’ai recalculé exactement (T). La constante démontrée (3,981) est moins bonne que l’estimation 3,5 du contradicteur, ce qui n’a pas d’importance. |
| O2 : « dès que R ≥ √Q » | **levée** | Aucune : le théorème 12 (iii) couvre maintenant √Q ≤ R ≤ Q. |
| O3 (a) : corps des majorations, caractéristique 2 | **levée** | Ce qui reste ouvert est dit (section 9, point 5 de « Ce qui reste ouvert »). |
| O3 (b) : condition p ≥ R | **levée** | Une conséquence non voulue : la proposition 10 (iii), étendue à 𝔽_p sans précaution, y devient fausse (N1). |
| O4 : k = 1 | **levée** | Aucune. |
| O5 : constante absolue de 12 (iii) | **levée** | Aucune. |
| O6 : ordre du certificat (3, 2, 2) | **levée** | L’ordre donné est valide. La phrase « c’est l’ordre inverse de l’énumération de la version 1 » est inexacte (N3). |
| O7 : portée de « quelle que soit M₀ » | **levée** | Aucune. |
| Formaliseur 1 : théorème 3 avec w quelconque | **levée** | Aucune. |
| Formaliseur 2 : ordre (3, 2, 2) | **levée** | Voir N3. |
| Formaliseur 3 : sens du rangement | **levée** | Aucune. |
| Formaliseur 4 : les minorations n’emploient que l’anneau | notée | Aucune. |

## Calculs indépendants

Tous mes programmes sont dans `laboratoire/07_EXPERIMENTS/CYC-0089/auditeur/`, et chacun a sa sortie `*_sortie.txt`. Ils se terminent tous par « FIN : tous les contrôles … passent ».

- **`audit_petits_cas.py`** (2,3 s). Rangs exacts sur ℚ (Fraction) et sur 𝔽_p.
  - A1 : les trois certificats de la v2, dans l’ordre écrit. La v1 (3, 2, 2) a 11 arcs vers l’avant ; l’ordre de la v2 n’est pas l’inverse exact de celui de la v1 (N3).
  - A2 : les matrices de cliques (codes, et paires non ordonnées) ont les rangs 8, 10 et 9 sur ℚ, 𝔽₂, 𝔽₃ et 𝔽₅.
  - A3 : théorème 7 sur 7 couples (r, Q).
  - A4 : proposition 10 (i), (ii) sur 60 cas, sur ℚ, 𝔽₃ et 𝔽₅.
  - A5 : témoin contre la proposition 10 (iii) sur 𝔽₃.
  - A6 : |S_H| = D·ρ sur 36 triplets.
  - A7 : le plus grand sous-ensemble induit acyclique pour (3, 2, 2) vaut 8, par séparation et évaluation exhaustive sur les 36 sommets de B′.
- **`audit_bornes.py`** (36 s). Probabilités binomiales en entiers exacts ; exponentielles et logarithmes en Decimal à 60 chiffres. Domaine : r ∈ {2, 3, 4, 5, 7, 10, 11, 31, 64, 65}, Q ≤ 110, tous les R ; le lemme 5 aussi pour sept p rationnels, Q ≤ 150. Aucune violation :
  - B1 (th. 4 a) : 61 050 cas ;
  - B2 (th. 4 b, c) : 24 420 ;
  - B3 (lemme 5) : 80 137 ;
  - B4 (th. 6 a, b, c, d) : 150 514 ;
  - B5 (th. 11 i, iii) : 61 050 ;
  - B6 (th. 12 iii) : 53 900.
  - B7 : pour r = 2, ln(1/ρ)/x vaut 1,254, puis 1,104, puis 1,061 quand Q va de 400 à 1 600. C’est un contrôle de cohérence avec la limite 1 du théorème 12 (iv).
- **`audit_plancher.py`** (15 s). Decimal à 200 chiffres.
  - P : toutes les constantes de (P1)–(P9).
  - S : seuil h(λ) sur [24, 4 000] ; ε₀ par dichotomie pour λ = 16, …, 200.
  - T : théorème 15, sur 1 041 valeurs de λ, avec contraintes vérifiées en exposants exacts (log₂ r entier) et majorant ≤ 3,427·λ²/√ℓ.
  - G : cohérence du plancher sur une grille. Ce contrôle n’a pas valeur de preuve.
- **`audit_etiquettes.py`** (0,4 s).
  - E1 : identité de variance du théorème 19, exacte sur tous les ξ ;
  - E2 : grappes ;
  - E3 : proposition 18 (ii), (iv) ;
  - E4 : théorème 16 (iv).

Ce qui est calculé et ce qui est démontré : mes contrôles sur grilles finies ne prouvent rien au-delà de leur domaine. Les seules valeurs que je certifie par le calcul sont les faits finis, exhaustifs : les certificats, les rangs exacts et le maximum acyclique (3, 2, 2) = 8.

## Rejeu des pièces

- **Expérience.** `python3 -I laboratoire/07_EXPERIMENTS/CYC-0089/experience.py`, en 31,5 s : la sortie est identique octet pour octet à `sortie_experience.txt`, sauf la durée imprimée (31,3 s au lieu de 53,6 s). `experience_v2.py`, en 8,2 s : la sortie est identique à `sortie_experience_v2.txt`, sauf la durée (8,2 s au lieu de 12,0 s) et trois lignes `real/user/sys` ajoutées à la fin du fichier conservé, qui viennent de la commande `time` du rédacteur. Les deux programmes se terminent par « tous les contrôles passent ». Python 3.14.8.
- **Lean.** Commande : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Potentiel.lean`, depuis `laboratoire/06_LEAN/CYC-0089/`, avec Lean 4.24.0, commit 797c613e.
  - La compilation se termine avec le code 0, en 3,1 s.
  - Les 22 lignes `#print axioms` sont identiques au rapport : seulement `propext`, `Classical.choice` et `Quot.sound`. `tailles_SH`, `arc_monte_232`, `cert232_ok`, `cert243_ok` et `cert322_ok` ne dépendent d’aucun axiome.
  - `grep -nE 'sorry|admit|native_decide|axiom|decide \+kernel'`, une fois les lignes `#print axioms` exclues, ne renvoie rien.
  - Les empreintes SHA-256 de la source (`2da2ee39…1ab4`) et du binaire (`9544be23…bcb437`) sont conformes au rapport.
- **Correspondance Lean.** La formalisation porte sur la v1, mais les énoncés qu’elle traduit n’ont pas changé en v2, sinon par un renforcement que Lean prouvait déjà (`arc_monte`). Lean vérifie ceci :
  - le cœur combinatoire du théorème 3, pour toute φ entière et 1-lipschitzienne sur les mots de longueur Q : S_φ ⊂ B′, la montée le long des arcs issus de S_φ, et l’absence de cycle ;
  - le lemme 2 **sous forme d’injectivité**, pour une suite **donnée** et une M admissible **à coefficients entiers** ;
  - l’égalité |S_H| = D·ρ sur quatre cas finis ;
  - la minoration de l’injectivité pour les trois certificats ;
  - (P2), (P6) et l’hérédité du binôme central.

  Le rapport dit correctement ce qui reste hors de Lean : le rang, les coefficients rationnels, l’extraction de l’ordre, |S_H| = D·ρ en général, toutes les queues binomiales, toutes les majorations, le plancher hors (P2) et (P6), et la question 3. Trois précisions s’y ajoutent.
  - (a) Les matrices Lean sont entières. Une M admissible rationnelle n’est donc pas couverte, même au pas d’injectivité près.
  - (b) Le certificat `cert322` suit un ordre différent de celui que la v2 écrit. Les deux ordres portent sur le même ensemble et sont valides (A1).
  - (c) La section 3, point 10, du rapport mentionne encore « le corollaire 15 dépend de la borne O du manuscrit ». Le texte date d’avant la v2 : le théorème 15 de la v2 est démontré en langage mathématique, et il est entièrement hors de Lean.

## Portée exacte

**Je certifie, au niveau 3, les énoncés suivants, avec leurs hypothèses.** Les notations sont celles de l’énoncé figé et de la v2 : N = r^Q, D = N², ρ(r, Q, R) = P[X − X′ ≥ R] avec X et X′ indépendantes de loi Bin(Q, ⌊r/2⌋/r), et x = R²/Q.

1. Pour tout corps 𝕂, tous r ≥ 2, Q ≥ 1 et 1 ≤ R ≤ Q, toute matrice M admissible pour R vérifie rang(I − M) ≥ D·ρ(r, Q, R). Plus généralement, rang(I − M) ≥ |S_φ| pour toute φ : [r]^Q → ℤ 1-lipschitzienne. Formes explicites : les théorèmes 4 (a), (b), (c) et 6 (a)–(d), avec les constantes écrites ; en particulier c > 0,265·D si R ≤ √Q/4, pour tout r et sur tout corps.
2. Sur ℚ, et sur 𝔽_p pour p impair et p ≥ R : c(r, Q, R) ≤ min(|B′|/2, 2D·e^{−R²/(2Q)}), sans condition (la borne |B′|/2 vaut sur tout corps). Pour tout r ≥ 2, tout Q ≥ 1 et √Q ≤ R ≤ Q : x/4 ≤ ln(D/c) ≤ 96,3·x.
3. Valeurs exactes, sur tout corps :
   - c(r, Q, 1) = N(N − 1)/2 ;
   - c(2, Q, Q) = 1 ;
   - c(2, 3, 2) = 8 et c(2, 4, 3) = 10 ;
   - 8 ≤ c(3, 2, 2) ≤ 9 ;
   - (⌊r/2⌋⌈r/2⌉)^Q ≤ c(r, Q, Q) ≤ (r(r − 1)/2)^Q.

   La famille V₀ f(W₀) n’est pas optimale : son meilleur rang vaut 10 en (2, 3, 2) et 13 en (2, 4, 3).
4. Dans le modèle de coût de l’énoncé, pris tel quel :
   - pour tout n ≥ 2^16, tout M ∈ [n, 3n] et tout choix admissible (r, Q, R, M₀), sur tout corps : E ≥ n·min(1/50, ε₀(log₂ n)) ; et E\*(n) ≥ n·λ²/(4√ℓ) pour n ≥ 2^{2^{27}} ;
   - pour n ≥ 2^{2^{16}}, le choix explicite du théorème 15, sur ℚ, donne E\*(n) ≤ 4·n·λ²/√ℓ ;
   - donc E\*(n) = Θ(n·(log log n)²/√log n) dans ce modèle, sur ℚ, avec les constantes et les seuils ci-dessus.
5. Pour les étiquettes partielles :
   - le transport par une φ lipschitzienne sur K (théorème 16 (iii)) ;
   - la valeur exacte pour les grappes (théorème 17) ;
   - les contre-exemples ponctuels de la proposition 18 (i)–(iv) ;
   - c_{K×K}(R) ≥ (1 − 2/r)|K|²/(16Q) pour r ≥ 3, K équilibré et 1 ≤ R ≤ ½√(Q(1 − 2/r)) (théorème 19).

**Je ne certifie pas :**
- la proposition 10 (iii) sur 𝔽_p (fausse pour p ≤ Q). Je la certifie sur ℚ ;
- que la constante de l’exposant κ (ln(D/c) ∼ κx) soit connue. Elle est seulement encadrée asymptotiquement entre r²/(2(r² − 1)) et 1/(4s) ;
- la valeur de c(3, 2, 2), qui vaut 8 ou 9 ;
- une décroissance e^{−Ω(x)} de c en caractéristique 2, ou pour 3 ≤ p < R ;
- quoi que ce soit hors du modèle de coût : un coût réel d’une routine de comptage, des étiquettes non toutes peuplées, h < M/D, une autre loi de coût, des schémas qui ne sont pas des comptages par interpolation ; ni rien sur l’ETH ou sur P contre NP ;
- que le transport à K × K soit réfuté « pour R > Q(1 − 2/r) » en général. Seuls des points isolés sont réfutés (N4). La zone ouverte dépasse √Q ≪ R ≤ Q(1 − 2/r) : pour r impair, elle s’étend au moins jusqu’à R − 1 < Q(1 − (2r − 1)/r²), soit 4Q/9 pour r = 3, car aucun K équilibré n’y a un diamètre ≤ R − 1 ;
- que « on ne gagne qu’une constante » s’entende d’un facteur constant sur c. Le gain possible porte sur la constante de l’exposant, entre 1/4 et 96,3 hors asymptotique, et dans un rapport au plus 2(r² − 1)/r² < 2 asymptotiquement.

## Affirmations à inscrire au registre

| # | Affirmation | Hypothèses | Statut proposé | Pièces |
|---|---|---|---|---|
| 1 | rang(I − M) ≥ \|S_φ\| ≥ … ; en particulier c_𝕂(r, Q, R) ≥ D·ρ(r, Q, R) | Tout corps ; r ≥ 2, 1 ≤ R ≤ Q ; φ 1-lipschitzienne à valeurs entières | démontrée | v2 th. 3 et lemme 2 ; Lean `bloc_potentiel` (injectivité, coefficients entiers) ; A6 ; C4 |
| 2 | c > 0,265·D si R ≤ √Q/4 ; c/D → ½ si R/√Q → 0 | Tout r ≥ 2, tout corps | démontrée | v2 th. 4 (a) ; B1 |
| 3 | c ≤ 2D·e^{−R²/(2Q)} (le 1/8 du manuscrit devient 1/2, sans R ≥ 32 ni 6R ≤ Q) | ℚ, ou 𝔽_p avec p impair ≥ R ; tout r, 1 ≤ R ≤ Q | démontrée | v2 th. 11 (iii) ; B5 ; C7 (vii) |
| 4 | x/4 ≤ ln(D/c) ≤ 96,3·x | ℚ (ou 𝔽_p, p impair ≥ R) ; tout r ≥ 2, Q ≥ 1, √Q ≤ R ≤ Q | démontrée | v2 th. 12 (iii) ; B6 ; D3 |
| 5 | r²/(2(r² − 1)) − o(1) ≤ ln(D/c)/x ≤ 1/(4s) + o(1) | ℚ ; R → ∞, R/Q → 0, x/ln Q → ∞ | démontrée | v2 th. 12 (iv) |
| 6 | c(r, Q, 1) = N(N − 1)/2 ; c(2, Q, Q) = 1 ; c(2, 3, 2) = 8 ; c(2, 4, 3) = 10 ; 8 ≤ c(3, 2, 2) ≤ 9 | Tout corps | démontrée (certificats exhaustifs) | v2 th. 7, 9, prop. 8 ; A1, A2, A3, A7 ; Lean `cert*_ok` |
| 7 | « La famille V₀ f(W₀) atteint c(r, Q, R) (est optimale) » | ℚ | **réfutée** | Témoins (2, 3, 2) : 10 > 8, et (2, 4, 3) : 13 > 10 ; v2 « Non-optimalité » ; C2 ; A2 |
| 8 | Plancher : E ≥ n·min(1/50, ε₀(log₂ n)) pour tout choix admissible ; E\*(n) ≥ n·λ²/(4√ℓ) pour n ≥ 2^{2^{27}} | Modèle de coût de l’énoncé ; n ≥ 2^16, M ∈ [n, 3n] ; tout corps ; toute M₀ admissible | démontrée | v2 th. 14 ; P, S ; C8 |
| 9 | E\*(n) ≤ 4·n·λ²/√ℓ par le choix explicite r = 2^{⌈λ/2⌉}, Q = ⌊(ℓ − 6)/(4 log₂ r)⌋, R = ⌈√(2Q ln(12ℓ²))⌉ et M₀ = V₀ f(W₀) | Modèle ; ℚ ; n ≥ 2^{2^{16}} | démontrée | v2 th. 15 ; T ; D1 |
| 10 | E\*(n) = Θ(n·(log log n)²/√log n), constantes asymptotiques dans [1,67 ; 3,53] | Modèle ; ℚ | démontrée | v2 cor. 15′ |
| 11 | « Les paramètres de la référence de l’énoncé (r ≈ √log n/(log log n)², Q ≈ log n/log log n), pris à constante 1, respectent 12D² ≤ M » | Modèle | **réfutée** pour ℓ grand (4Q log₂ r/ℓ → 2) | Critique O1 ; `contradicteur/plancher.py` ; réponse |
| 12 | c_{K×K}(R) ≥ (1 − 2/r)\|K\|²/(16Q) | r ≥ 3, K équilibré, 1 ≤ R ≤ ½√(Q(1 − 2/r)), tout corps | démontrée | v2 th. 19 ; E1 ; C11 |
| 13 | c_{K×K}(R) = (\|K\|² − Σ\|K_i\|²)/2 pour K en grappes | Grappes de diamètre ≤ R − 1, séparées d’au moins R ; tout corps | démontrée | v2 th. 17 ; E2 ; C11 |
| 14 | « La borne c ≥ D·ρ se transporte à X = K × K équilibré, normalisée par \|X\| » | r ≥ 3, K équilibré | **réfutée** | Témoin r = 4, Q = 4, R = 3, K = mots de poids 2 de {0, 1}⁴ : c_X/\|X\| = 1/36 < 9/256 ; v2 prop. 18 (iv) ; E3 |
| 15 | Existe-t-il, pour K équilibré, une φ entière et 1-lipschitzienne sur K avec P[φ(d) − φ(a) ≥ R] ≥ e^{−κR²/Q}/poly(Q) ? | r ≥ 3, √Q ≪ R | **ouverte** (O1 de la v2) | v2 §7 |
| 16 | La constante κ de ln(D/c) ∼ κx ; la valeur de c(3, 2, 2) ∈ {8, 9} ; une décroissance e^{−Ω(x)} de c sur 𝔽₂ et pour 3 ≤ p < R | — | **ouvertes** | v2 « Ce qui reste ouvert » 1, 2, 5 |
| 17 | Proposition 10 (iii) : « f non constante de degré ≤ R − 1 coïncide avec (−1)^j sur au plus R − 1 pairs et R − 1 impairs de [0, Q] » | Sur ℚ : démontrée. Sur 𝔽_p avec p ≤ Q : **réfutée** | démontrée sur ℚ / réfutée sur 𝔽_p | Témoin 𝔽₃, f = X + 1, Q = 6 : pairs 0 et 6 ; A5 |

## Objections résiduelles

- **N1 (mineure, nouvelle).** La proposition 10 (iii) est fausse sur 𝔽_p pour p ≤ Q, alors que l’en-tête de la v2 l’énonce pour 𝕂 = 𝔽_p. Témoin : 𝔽₃, f = X + 1, R = 2, Q = 6 donne A_f ∩ pairs = {0, 6}. Elle n’est employée par aucune autre preuve. Correction : restreindre (iii) à ℚ, ou à p > Q.
- **N2 (rédaction).** La première puce de « Hypothèses réellement employées » dit encore « caractéristique 0 ou > Q, différente de 2 », ce qui contredit la section 9 et le changement 3.
- **N3 (rédaction).** Au théorème 9 (iv) et dans la réponse, la phrase « c’est l’ordre inverse de l’énumération de la version 1 » est inexacte. L’ordre écrit est valide, mais l’inverse exact de la v1 (celui de `cert322` en Lean) est un autre ordre valide.
- **N4 (portée).** L17 (« réfuté pour R > Q(1 − 2/r) ») et la réponse 3 des « Questions et réponses » (« des contre-exemples quand R > Q(1 − 2/r) ») dépassent ce qui est prouvé, pour deux raisons.
  - Seuls des points sont réfutés : r = 2 ; r = 3 avec R > 2Q/3 ; r = 4 avec (Q, R) = (3, 3) et (4, 3).
  - Pour r impair, la borne Σ_g p² ≤ 2/r de la proposition 18 (v) n’est pas atteinte : le maximum vaut (2r − 1)/r². Le mécanisme du diamètre ne peut donc rien réfuter tant que R − 1 < Q(r − 1)²/r², soit 4Q/9 pour r = 3. La zone où la question 3 reste ouverte est donc plus large que « √Q ≪ R ≤ Q(1 − 2/r) ».
- **N5 (rédaction).** La première réponse des « Questions et réponses » dit « on ne gagne qu’une constante ». Il faudrait écrire « une constante dans l’exposant ln(D/c) ». Un tel gain change c d’une puissance, pas d’un facteur constant.
- **N6 (pièce Lean).** `formalisation.md` décrit la v1. Le point 10 de sa section 3 parle encore du corollaire 15 adossé au manuscrit, et l’ordre de `cert322` diffère de celui de la v2. Ni Lean ni la v2 n’en sont faux. Les matrices Lean sont entières, ce que le rapport dit (section 3, point 2).
- Remarque hors mathématiques : la v2 ne contient pas de section R1 (antériorité) et renvoie, pour le carnet, à la carte et à la confrontation. Je n’ai pas audité l’antériorité.

Aucune de ces objections n’atteint un énoncé qui sert à conclure aux questions 1 et 2.

Avis — accepté avec réserves (N1 à N6 : une affirmation accessoire fausse sur 𝔽_p, des débordements de portée et des points de rédaction ; aucune erreur dans les théorèmes 1 à 19 qui portent les réponses).

Niveau proposé — 3 pour l’énoncé du cycle (questions 1 et 2 : niveau 3 ; question 3 : niveau 2, résultat partiel admis par l’énoncé, obligation O1 nommée) ; niveau 4 exclu, faute de cible Lean figée.
