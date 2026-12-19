# CYC-0089 · Réponse du rédacteur à la critique et aux remarques de la formalisation

Rédacteur (agent Claude Opus), 7 décembre 2026. Répond à la [critique](CYC-0089-critique.md) (objections O1 à O7) et à la section « Remarques » de la [formalisation](../../06_LEAN/CYC-0089/formalisation.md). Les corrections sont dans la [version 2](../DRAFTS/CYC-0089-v2.md) ; la [version 1](../DRAFTS/CYC-0089.md) reste figée. Nouveaux contrôles : `laboratoire/07_EXPERIMENTS/CYC-0089/experience_v2.py`, sortie `sortie_experience_v2.txt` (D1 à D5, tous passent, 12 s, Python 3.14.8). J’ai lu les programmes du contradicteur (`contradicteur/plancher.py` et sa sortie) ; je ne les ai pas rejoués.

## Questions et réponses

**L’objection majeure est-elle levée ?** Oui. La version 2 démontre la majoration dans le modèle par un choix admissible explicite (théorème 15) : E\*(n) ≤ 4·n·λ²/√ℓ pour n ≥ 2^{2^{16}}. Avec le plancher, n·λ²/(4√ℓ) ≤ E\*(n) ≤ 4·n·λ²/√ℓ pour n ≥ 2^{2^{27}}, sans référence extérieure.

**Quelles objections sont contestées ?** Aucune. Toutes sont acceptées. O3 l’est avec une précision : la condition juste est « p impair et p ≥ R » pour la construction.

**Le certificat (3, 2, 2) était-il faux ?** Non : l’ensemble était bien acyclique, mais l’énumération écrite n’était pas un ordre sans arc vers l’avant (11 arcs). La version 2 donne l’ordre correct.

## Objections du contradicteur

| Objection | Verdict | Où c’est traité dans la version 2 |
|---|---|---|
| O1 (majeure) : Θ du corollaire 15 | **acceptée** | Théorème 15, corollaire 15′, section 8, contrôle D1 |
| O2 : « dès que R ≥ √Q » | **acceptée** | Théorème 12 (iii) étendu à √Q ≤ R ≤ Q, contrôle D3 |
| O3 : corps | **acceptée**, (b) avec la condition précisée | Proposition 10, théorème 11 (ii), section 9, contrôle D4 |
| O4 : k = 1 au théorème 16 (iv) | **acceptée** | Théorème 16 (iv) |
| O5 : constante absolue du théorème 12 (iii) | **acceptée** | Théorème 12 (iii), minoration x/4 |
| O6 : ordre du certificat (3, 2, 2) | **acceptée** | Théorème 9 (iv), contrôle D5 |
| O7 : portée de « quelle que soit M₀ » | **acceptée** | Théorème 14, remarque « Portée » |

**O1.** Le témoin est juste. Avec r = √log n/(log log n)² et Q = log n/log log n pris à constante 1, 4Q log₂ r/ℓ tend vers 2 : la contrainte 12D² ≤ M est violée. Le « O » de la version 1 reposait donc sur des constantes que ni l’énoncé ni la démonstration ne fixaient.

J’avais deux voies :
- (a) les paramètres du manuscrit lus par la direction ;
- (b) un choix du type proposé par le contradicteur.

J’ai vérifié (a) par calcul (D2). Les propriétés annoncées tiennent : log₂ D ≤ λ₀/128, R ≥ 32, R²/(8Q) ≥ 256ν, et 6R ≤ Q. Mais 6R ≤ Q n’a lieu qu’à partir de λ₀ ≈ 2^34 sur une grille de puissances de 2. Et le terme de Taylor y vaut environ 768·ν²/√λ₀, d’où une constante ≈ 768.

J’ai donc retenu (b), rédigé complètement avec mon propre choix de R :
- r = 2^{⌈λ/2⌉} ;
- Q = ⌊(ℓ − 6)/(4 log₂ r)⌋ ;
- R = ⌈√(2Q ln(12ℓ²))⌉ ;
- M₀ = V₀ f(W₀) sur la fenêtre du théorème 11 (iii).

La preuve, étapes (Q1) à (Q6) du théorème 15, procède ainsi :
- elle vérifie 12D² < n ≤ M, 2Qr² ≤ n et R ≤ Q/6 ;
- elle majore h par 2M/D et c par 2D·e^{−R²/(2Q)} ;
- elle majore C_q par (q + 1)·2^q·(en/q)^q ;
- les deux facteurs A(λ) et B(λ) qui contrôlent 3R/Q sont décroissants, ce qui donne un seuil explicite.

Constante démontrée : κ₁/2 + 4/256 < 3,981 ≤ 4 pour λ ≥ 16. La constante asymptotique est 3√(8 ln 2)/2 ≈ 3,53, en accord avec l’estimation 3,5 du contradicteur. D1 rejoue les paramètres exacts pour 691 valeurs de λ ∈ [16, 400] : le majorant terme à terme reste ≤ 3,384·λ²/√ℓ.

**O2 et O5.** Accepté. Pour R ≥ Q/8 : ρ ≥ P[X = Q, X′ = 0] = s^Q ≥ (2/9)^Q, donc ln(D/c) ≤ Q ln(9/2) ≤ 64 ln(9/2)·x ≤ 96,3·x. Pour R ≤ Q/8, la condition √Q ≤ R impose Q ≥ 64, et le théorème 6 (d) donne au plus 67,5x + ln 16 ≤ 70,3x. Côté bas, max(ln 2, x/2 − ln 2) ≥ x/4 pour x ≥ 1, et le minimum 1/4 du rapport est atteint en x = 4 ln 2. Énoncé de la version 2 : x/4 ≤ ln(D/c) ≤ 96,3·x pour tout r ≥ 2, tout Q ≥ 1 et √Q ≤ R ≤ Q. La minoration x/4 vaut sur ℚ et sur 𝔽_p pour p impair ≥ R.

**O3.**
(a) Accepté. La formule « 12 (minorations) » de la version 1 était ambiguë : le théorème 12 (i) borne c par le haut via V₀ f(W₀). La section 9 est réécrite en trois blocs :
- établi sur tout corps ;
- établi sur ℚ et 𝔽_p pour p impair ≥ R ;
- ouvert en caractéristique 2 et pour p < R.

J’y reprends l’argument du contradicteur fondé sur Plotkin 1960 (cité ; registre `-contradicteur.csv`), en le limitant à ce qu’il établit. La construction par codes de la proposition 8 (i) ne descend pas sous D·P[Bin(Q, ½) ≥ 2R − 1]/(2R). Cela ne dit rien des autres matrices sur 𝔽₂. L’ordre Θ n’est démontré que sur ℚ. Le plancher vaut sur tout corps.

(b) Accepté. La condition « caractéristique 0 ou > Q » était trop forte. Seuls servent l’inversibilité de 2 et des R points d’interpolation distincts modulo p. La version 2 écrit la proposition 10 sur 𝕂 = ℚ ou 𝔽_p, p impair, avec l’ensemble d’accord calculé dans 𝕂 ; la base propre ne demande pas que 0, …, Q restent distincts. Le théorème 11 (ii) vaut alors pour p ≥ R. Contrôle D4 : 33 cas sur 𝔽₃ et 𝔽₅, admissibilité et rang ≤ D − Σ_{j ∈ 𝓘} mult(j).

**O4.** Accepté. La version 2 impose k ≥ 2. Le cas k = 1 n’est possible avec l’équilibre que pour r = 2 : K est un seul mot et c_X = 0.

**O6.** Accepté. Voir la remarque 2 du formaliseur ci-dessous.

**O7.** Accepté. Le théorème 14 dit désormais « dans le modèle de coût de l’énoncé ». La remarque « Portée » ajoute qu’aucune affirmation n’est faite sur le coût réel d’une routine qui emploierait une M₀ quelconque.

## Remarques du formaliseur

| Remarque | Verdict | Traitement |
|---|---|---|
| 1. Le théorème 3 tient avec w quelconque | **acceptée** | Dans la preuve du théorème 3, φ(a) croît le long de tout arc qui part de S_φ. L’appartenance de w n’est pas utilisée. |
| 2. Ordre du certificat (3, 2, 2) à l’envers | **acceptée** | Ordre correct : 11\|22, 10\|22, 01\|22, 00\|22, 01\|12, 00\|12, 00\|21, 00\|11. Aucun arc de u_i vers u_j pour i < j ; c’est l’ordre inverse de l’énumération de la version 1, qui en avait 11 (D5). Les ordres (2, 3, 2) et (2, 4, 3) sont revérifiés dans le sens écrit. |
| 3. Sens du rangement au théorème 3 | **acceptée** | Rangement par φ(a) décroissant, sous-matrice triangulaire inférieure (le sens croissant donne la triangulaire supérieure). Contrôlé sur cinq cas (D5). |
| 4. Les minorations n’emploient que l’anneau | **notée** | Elle confirme la section 9 ; rien à corriger. |

## Ce qui reste fragile

Les constantes du théorème 15 viennent de bornes calculées en flottant avec marge : A(16) < 2,6348, B(16) < 0,0088, κ₁ < 7,931. La décroissance de A et de B est démontrée facteur par facteur, et rejouée sur la grille D1. Le seuil λ ≥ 16 est choisi pour que 3R/Q ≤ ½ ; à λ = 15, la marge tombe à 0,663 ≤ 2/3.
