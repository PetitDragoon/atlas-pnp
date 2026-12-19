<!-- CYC-0094 · contradicteur (phase 7) · 11 décembre 2026 · modèle claude-opus-5-5, contexte neuf · lus en entier : spec.md, DRAFTS/CYC-0094.md ; Paper.tex (SHA-256 e67f1b60…41c2 recalculée) relu sur les l. 280–348 et 725–1317 en entier, y compris la preuve du lemme d'époque (l. 938–1054) que la démonstration ne cite pas ; CYC-0088-v2.md, l. 110–175 et 255–272 (lemme B, lemme R, proposition C′) ; experience.md, et experience.py relancé · non lus, comme demandé : explorations, confrontation, notes-direction.md · page /abs/ d'arXiv:2412.20114 seule, pas de PDF · aucune opération git -->
# CYC-0094 · Critique : la borne d'étirement au degré formel n^(1+ε)

## Questions et réponses

**La démonstration tient-elle ?** Oui, je n'ai trouvé aucune objection bloquante. Je l'ai relue à partir du texte, en lisant les l. 725–1295 en entier, et pas seulement les passages cités. Aucune seconde ligne des §§ 6–9 ne fait payer le degré du circuit sous D = 2n. La contrainte limitante est bien la longueur chargée (l. 1074–1078). E1, la marge en ε et le théorème 0 résistent aux contrôles. Trois points sont **à corriger** : la formulation de H1★, la lecture littérale « sans rechoisir ρ » et la portée sur F₂.

**Que vaut exactement le résultat ?** Il dit ceci : si la preuve d'OpenAI est juste pour le format Y, son budget accepte aussi le format par sommes de support jusqu'à D = n^(1+ε), avec ε < 2τ/3. La preuve des §§ 6–9 est supposée valide, ce qui est permis puisque l'énoncé met sa validité hors périmètre. Avec des poids scalaires, la proposition 6 équivaut au théorème final, comme le lemme R le montrait au cycle 88. H1★ porte donc tout le poids : le résultat mesure la marge de la preuve, et n'apporte pas de raison indépendante de croire la borne.

**Si ε est minuscule, qu'obtient-on ?** On a ε < 2τ/3 ≤ 6,7·10^(−8)/log₂ max(K₀, C_*, 2). Le facteur n^ε ne dépasse 2 qu'au-delà de n ≈ 2^(1,5·10^7). Le gain est donc qualitatif : le seuil n du cycle 88 vient de la lecture au motif, pas du budget. Toute fonction D = n·n^(o(1)), et D = 2n en particulier, passe grâce à la seule marge n^(2τ/3) de la l. 1077.

## Méthode

- Relecture ligne à ligne des l. 725–1295 du texte. J'ai recensé toutes les occurrences de n, rn, t, B, ℓ, V et de « polylog » (grep, puis lecture) et je les ai rapprochées des postes B1–B25. J'ai aussi relu la preuve du lemme d'époque (l. 938–1054) pour y chercher une dépendance en t, B ou au contenu des boîtes : je n'en ai trouvé aucune, hors de V_a, qui est fixé par ℓ.
- J'ai relancé `experience.py` : sortie identique à `sorties/experience.txt`, 10 097 contrôles, 0 échec, 0,6 s mesurées.
- Contrôles indépendants, écrits par moi : `laboratoire/07_EXPERIMENTS/CYC-0094/contradicteur/controle.py`, 10 718 contrôles, 0 échec, 0,28 s mesurées.
  - C1 : la forme close de (★), pour n ≤ 25.
  - C2 : la formule générale du lemme P2 sur des polynômes aléatoires sans borne de degré (exposants jusqu'à 4, monômes mixtes, blocs vides), en p = 2, 3 et 5. L'opérateur Q_k y est calculé par substitutions, pas par la formule.
  - C3 : un témoin juste aux points « un parmi deux » mais faux sur le cube.
  - C4 : la normalisation de la récurrence d'époque.

## Objections

Classement : **B** bloquante, **C** à corriger, **m** mineure.

### 1. (C) H1★ est auto-référente ; elle se ramène à une hypothèse permise et à une vérification par lecture

**Constat.** H1★ dit : « si toutes les inégalités où ce coût entre restent vraies (postes B1–B25), alors la preuve des §§ 6–9 reste valable ». La liste B1–B25 est dressée par la démonstration elle-même. Lue telle quelle, H1★ contient donc la complétude de l'inventaire R2, c'est-à-dire précisément ce qu'il faut vérifier, et elle ne se vérifie pas indépendamment. Elle ne découle pas non plus de H1, qui porte sur l'énoncé du lemme 3.2 et non sur sa preuve. La démonstration le dit, mais son titre (« la borne … tient … jusqu'au degré formel n^(1+ε) ») et sa première réponse taisent cette dépendance.

**Reformulation proposée, vérifiable.** H1★ = H1p ∧ L.
- **H1p** : la preuve des §§ 6–9 est correcte pour le format Y. L'énoncé l'autorise (« on la prend comme annoncée »).
- **L (inventaire fermé)** : dans les l. 725–1295, le format et l'algorithme par lots n'entrent que par les points suivants :
  - (a) l'exactitude du comptage par lots (l. 854–868, 1276–1291) ;
  - (b) le nombre de pas, à travers t, aux l. 754, 857, 864, 870, 1057, 1072, 1077, 1087–1095, 1121, 1216–1218, 1226, 1246–1248 et 1271 ;
  - (c) le degré en X, aux l. 316, 856 et 1292.

**Ce que j'ai vérifié (L, [lu]).** J'ai cherché activement une seconde ligne qui morde sous D = 2n :
- **l. 731–732 et 847** (« n bit ports », « all fields … fit the n ports ») : cela concerne le **côté vif** et la cible, inchangés. Le réseau primé n'est pas physique : il est placé dans l'hôte fenêtré (l. 880), sans contrainte de broches. Ces lignes ne mordent pas.
- **l. 845** (compilateur vif, t = r, B = n^(1−ξ/2)) et **l. 789, 796** (appels privés, B ≫ n^(1/2)) : côté vif seulement. Rien n'y dépend de D.
- **l. 856** (« total degree r(2n − 1) ») : c'est une description. Le contrôle des l. 1218–1221 porte sur des bornes fournies par le conseil. La variante rembourrée donne de toute façon un total exact de r(2D − 1). Pas de seconde ligne.
- **l. 1271** : O(rn^(0,95)) + Õ(X₀). La partie en D (reconstruction, étiquetage, appels) reste sous rn^(0,95) tant que ε < 0,08. Le terme Õ(X₀) vient du serrage, de charge O(X₀) (l. 1174), et ne dépend de D que par B9.
- **l. 1216** (grand livre ⌈rn^(0,90)⌉) : les profils sont en r·n^(0,82+ε), d'où un seuil à 0,08 (B14).
- **Une exigence W₀ = O(rn) exacte** : je n'en trouve aucune. Les seuls usages de W + λZ sont les l. 1072 et 1077, où la conclusion demandée est o(X₀), ou plus exactement ≤ X₀/22 (objection 2).
- **Les validateurs** (l. 823–826, 1250–1255) : chaque seau couvre B = n^(0,2) pas de mots de O(log nr) bits, indépendamment de D. Les mémoires plus grandes, en Õ(rD) adresses, tiennent dans les mots.
- **Absents de l'inventaire, mais sans effet** : l. 816 (O(log²(tB)) couches de Batcher : polylog), l. 899 (rayons O(log n) ≪ ℓ ≈ log t_b, encore plus vrai quand t_b grandit), l. 1112–1114 (variance O(RX₀·n^(0,25)) : largeur totale × charge par cellule, indépendante de D sous B9), l. 1218 (« polynomial in rn », vrai pour D polynomial).
- **La preuve du lemme d'époque (l. 938–1054)** n'emploie que V_a, les rayons et la géométrie fixe. Elle ne lit pas les boîtes (l. 884), ce qui confirme l'admission.

**Pour lever l'objection.** Remplacer H1★ par H1p ∧ L, avec la liste L écrite en toutes lettres. Mettre « en supposant juste la preuve des §§ 6–9 » dans le titre et dans la première réponse. Marquer L « [lu], relu par le contradicteur ».

### 2. (m) E1 (W + λZ) : la dérivation tient ; elle se déduit des affirmations du texte

Je l'ai refaite à partir des l. 911–915 et 1056–1078.
- Au rayon 0, les seaux sont placés à hauteur nulle par codage de Gray (l. 1058–1059). On a 2^(q(ℓ−2)) < t_b ≤ 2^(q(ℓ−1)), donc V₀ < 2^q·ℓ^q·t_b.
- Chaque seau a Õ(B) bits internes incidents (l. 802). Un site intermédiaire ne voit qu'un nombre polylogarithmique de seaux, et les routes ont une longueur polylogarithmique (l. 1064–1066).
- D'où W = Õ(t_b·B), z_x = Õ(B) sur Õ(t_b) sites, et Z = √V₀·(Σ z_x²)^(1/2) = Õ(t_b·B).
- Au texte, t·B = Õ(rn^(0,8))·n^(0,2) redonne exactement W + λZ = Õ(rn) (l. 1072). C'est une identité de construction, pas une estimation.

**La récurrence** (contrôle C4). Φ_(j+1) ≤ K₀(Φ_j/2 + cV), puis normalisation par R = K₀^T, donne 2^(−T)Φ₀ + O(T·2^(−T)·V₀). C'est la l. 1077.

**Ce que la l. 1077 exige vraiment.** Une longueur chargée par équipe ≤ γX₀ avec γ < 1/22 suffit, et pas o(X₀). Avec P ≤ RX₀(1/2 + γ), chaque paire reçoit (11/12)(1 + 2γ)X₀/R < X₀/R − rn^(0,90). Le seuil en exposant ne change pas.

**La D(n) restante est celle de la démonstration** : ε < 2τ/3 − κ.

**Nuance sur κ.** Le facteur ℓ^q, avec q = 2^(D_sh), vaut n^(qρ). Le coefficient c₁ dépend donc des données du raccourcissement, ce qui est cohérent avec la l. 304.

**Pour lever l'objection.** Reclasser E1 en « déduit des l. 802, 1058–1066 et 911–915 », même statut que le texte, et non `[Inférence d'échelle]`.

### 3. (m) E2–E4 et les appels de cellules : la linéarité est justifiée, et la marge la rend presque superflue

- **La reconstruction est linéaire en t_b.** Le travail public est quasi linéaire en nombre d'enregistrements plus V_a (l. 933–935). Ce nombre vaut ≤ V₀·C_*^T, sur O(RT) applications (l. 1089). Justifié.
- **La marge rend la question presque superflue.** Comme ε < 6,7·10^(−8), une croissance polynomiale de degré jusqu'à environ 1,1 en t_b laisserait encore les postes B13–B15 et B20 intacts (seuils de 0,08 à 0,149).
- **Deux corrections d'écriture :**
  - B20 doit valoir V₀·n^(0,001) + O(X₀) + O(Rrn^(0,2)), et non Õ(V₀). Le plafond de n^(1/2) mots par appel (l. 1248) ne se multiplie pas par le nombre de cellules : ce sont les arguments réels qui comptent, soit les descripteurs, les bits entre cellules et les champs de données. Le seuil reste ε < 0,149.
  - B15 compte ≤ R·V₀ cellules ; il y en a au plus V_(a_T) ≤ V₀ par terme sommé. La borne est surévaluée, mais sans effet.

**Pour lever l'objection.** Corriger B20 et B15. Les marquer « linéaires par les l. 933–935 », avec une marge qui supporterait une croissance polynomiale.

### 4. (C) La borne sur ε : « ρ après ε » est légitime, mais la lecture littérale « sans rechoisir ρ » ne l'est pas strictement

**L'ordre « ρ après ε » est permis.** J'ai relu toutes les mentions de ρ : l. 304, 755, 825–826, 836, 839, et l. 843 par M ≪ r. Toutes sont des exigences « ρ assez petit », monotones. Aucune ne borne ρ par en dessous : log poly(M) = O(n^(ρ/2)) ≤ w = O(n^ρ), et poly(M) ≪ r, valent pour tout ρ > 0. Le théorème a la forme « pour tout ε < 2τ/3, il existe ρ, puis σ′ ». σ′ dépend donc de ε, ce que l'énoncé permet. L'absorption κ = c₁ρ + o(1) est correcte : log r = n^ρ, et c₁ ne dépend pas de ρ.

**La lecture littérale à 199τ/300 « sans rechoisir ρ » ne se justifie pas telle quelle.** L'algorithme par lots modifié est un **nouvel** algorithme : deviner k_j, valider par le support, compter X_pad. La l. 838 (« the fixed powers of logs in our algorithms are independent of ρ ») et le ρ du texte portent sur les algorithmes du texte. Rien ne garantit que les puissances de log du nouvel algorithme soient celles pour lesquelles ce ρ a été choisi. La l. 837 vise « every fixed polylog overhead used in the construction ». Appliquée à la construction modifiée, elle demande de choisir ρ pour elle : c'est déjà « rechoisir ρ ».

**Pour lever l'objection.** Énoncer le seuil 199τ/300 sous la forme « avec ρ pris assez petit pour que les polylogs de la construction modifiée soient ≤ n^(ξ/100) ». Ou bien le supprimer : il est dominé par 2τ/3.

### 5. (m) Lemme 5 : le coût d'un nœud n'est pas O(1) pas

La convention du texte autorise « one binary choice » par pas (l. 786–787). Deviner un nom de porte ou de paramètre de O(log poly(M, D)) = O(n^σ) bits coûte donc O(n^σ) pas, pas un seul. Comme n^σ = (log r)^(1/2), c'est polylogarithmique en r, absorbé dans Õ : le total Õ(rD) est inchangé. Le texte dit d'ailleurs Õ(n) par analyse (l. 864), pas O(n).

**Pour lever l'objection.** Écrire « Õ(1) pas par nœud ».

### 6. (m) Théorème 0 : la preuve est complète

**Vérifié :**
- P1 : les trois spécialisations, la convention 0⁰ = 1, les blocs vides et mixtes tués.
- P2 : les antécédents de m_x avec coefficient exactement 1, et le comptage par (★). Je l'ai contrôlé (C2) pour des polynômes **de degré quelconque** : [m_x]Q_k(P) est la somme des coefficients de support S_x à au plus k blocs en excès. La forme renforcée est donc démontrée telle qu'énoncée.
- P3 : 3^(|J|) termes, des constantes 0, ±1 et w_m mod p, aucune division, donc valable en caractéristique 2.
- Le calcul log₂ s′ ≤ n^σ′ + c·n^σ + O(log n) < n^σ.

**Coût exact.** C'est celui de P3. **Seul point d'écriture** : la condition « e = Θ(n^σ/log n) » est une condition suffisante, pas un seuil. La démonstration ne prétend pas le contraire (§ 2, « Ce que la troncature exige »).

### 7. (m) Identification et homogénéisation tronquée : elles tiennent

- **Lemme 2.** Les relations hom_k(g₁g₂) = Σ_(i≤k) hom_i·hom_(k−i) sont exactes pour tout polynôme, quels que soient les degrés intermédiaires. Seuls des nœuds de degré ≤ D sont créés. Le degré syntaxique au-delà de D n'intervient pas.
- **Lemme 3.** Les termes hom₀(g₁)·(g₂, k) se développent en combinaisons des mêmes produits de paires (u, i)(w, k − i). Chaque paramètre de paire reçoit la somme des coefficients, ce qui est permis car tous les produits ordonnés de degrés complémentaires sont présents (l. 292–293).
- **Le rembourrage est correct.** X_pad^(2(D−k)) multiplié par un terme de degré 2k − 1 donne 2D − 1. On prend a_pad = 1, et la numérotation par complétion est prévue (l. 298–299).
- **Lemme 4 hors du motif.** Y^Σ ≡ 0 et c = 0 (l. 308).
- **Nuance.** La condition c₀·s·(D + 1)² ≤ M est large : il y a ≤ s nœuds par degré et h = O(D²s²)·poly(n) paramètres. Sans effet.

### 8. (C) Portée sur F₂ : préciser la fonction couverte et la frontière avec AC⁰[⊕]

**(a) La fonction couverte.** Le théorème porte sur a ↦ f_n(a) mod 2 **sur les 4ⁿ points** du cube. Pour a quelconque, f_n(a) est la parité de la somme des c_x sur un sous-cube. Ce n'est pas la fonction booléenne x ↦ c_x mod 2 dont parlait le cycle 88. Un circuit pour x ↦ c_x ne donne f_n que sur les points « un parmi deux ». Or la justesse sur ces points ne suffit pas : le témoin C3 (n = 2, p = 3) est juste aux 2ⁿ points un parmi deux, et sa somme de support (0,0) est fausse. Le lemme B emploie les points e_(x,T), qui ont des blocs entièrement nuls. La démonstration ne surestime rien sur ce point, mais elle doit le dire, pour qu'on ne lise pas le § 9 comme une borne sur x ↦ c_x mod 2.

**(b) La frontière avec AC⁰[⊕].** « AC⁰[⊕] n'est pas couvert » est inexact pour D ≥ 2n. Les circuits ⊕∘∧ de profondeur 2, avec des ∧ d'arité ≤ 2n, ont un degré ≤ 2n. Ils sont donc couverts, de façon triviale : le représentant multilinéaire de f_n mod 2 a autant de monômes qu'il y a de c_x impairs. Plus généralement, toute fonction booléenne a un représentant de degré ≤ 2n, de taille 2^(O(n)). La borne sur le degré restreint la **représentation**, pas la fonction calculée.

**(c) La mesure de taille.** Avec des ⊕ d'arité non bornée, compter les fils, ou les portes binaires après éclatement.

**Pour lever l'objection.** Ajouter (a), (b) et (c) au § 9.

### 9. (m) L'inventaire du § 6.1 est incomplet

Il manque les l. 816, 899, 1112–1114 et 1218 (voir l'objection 1). Elles sont toutes sans effet. Le passage « largeur entre cellules » doit aussi dire que le seuil réel est X₀/22, et non o(X₀) (objection 2).

### 10. (m) La formulation de la limite au § 8

« Le premier terme est au moins 2^(−T)·Ω(rD) » et « borne atteinte (K4) » minorent une **majoration** du texte, et le coût d'un algorithme particulier. Ce n'est pas une minoration de la longueur chargée réelle. La démonstration conclut correctement (« pas un témoin »), mais il faut dire « la majoration du texte dépasse X₀ ».

**Remarque supplémentaire.** La variante à ξ abaissé (ε < τ − ξ₀) me paraît plausible `[Inférence]`.
- Les usages de ξ aux l. 845 et 847 (broches : n^(1−ξ) + Õ(n^(1−ξ/2)) ≤ n) et à la l. 1271 (Õ(X₀) < rn^(1−ξ/2)/2) demandent seulement κ < ξ/2, que l'on obtient en prenant ρ petit.
- La l. 1228 donne X₀/R par paire et se met à l'échelle avec X₀.
- L'ordre Θ(τ) ne change pas.

### 11. (m) La barrière de Hakoniemi, Limaye et Tzameret 2024 `[Inférence]`

**Ce que j'ai lu.** Seulement la page /abs/ d'arXiv:2412.20114, pas le théorème 65. L'article vise la méthode fonctionnelle **en complexité des preuves** : réfuter dans IPS une équation sans solution booléenne revient à borner 1/f sur le cube. La barrière annoncée dit que cette méthode ne peut pas donner de bornes inférieures pour des instances booléennes difficiles, dont les CNF, dans un système assez fort.

**Mon inférence.** Cette barrière ne touche pas le présent résultat.
- Le présent résultat ne réfute aucune instance dans un système de preuve. C'est une borne contre le calcul d'une fonction précise par des circuits de degré formel borné, obtenue par diagonalisation et sous conditions.
- La leçon voisine reste exacte : sur F₂, une borne fonctionnelle contre des circuits **sans borne de degré** est une borne booléenne. C'est la restriction deg [C] ≤ n^(1+ε) qui sépare le résultat d'une borne booléenne générale, et la démonstration le dit au § 9.

### 12. (m) Questions de bilan

**Si la mesure est petite, qu'obtient-on ?** ε est au plus de l'ordre de 10^(−7)/log₂ max(K₀, C_*). Le contenu effectif est donc le suivant :
- la proposition « D = n·n^(o(1)) passe », dont D = 2n, D = cn et D = n·polylog n ;
- le diagnostic que la frontière du cycle 88 tient à la lecture au motif, et non au budget ;
- le dépassement du théorème 0, qui s'arrête à n + Θ(n^σ/log n).

Le résultat ne donne aucune information indépendante sur la validité de la preuve d'OpenAI. Avec des poids scalaires, la proposition 6 équivaut au théorème final (analogue du lemme R). Si le lemme 3.2 était faux, tout tomberait.

**Contre quel théorème démontré cela bute-t-il ?** Je n'ai trouvé aucune contradiction avec un résultat démontré. Les butées sont de deux sortes :
- **la méthode elle-même** : 2^T ≤ n^(10^(−7)) (l. 836), et le coût d'une requête au degré ;
- **l'absence de réduction de degré bon marché sur le cube.** Sans borne de degré, l'énoncé sur F₂ deviendrait une borne booléenne de taille 2^(n^σ′) pour une fonction de type ⊕P. C'est hors de portée des techniques connues, et la multilinéarisation est difficile en caractéristique 2 (Hrubeš 2016, d'après le carnet, non relu ici).

## Prouvé, testé, ouvert

| Garantie | Statut après critique |
|---|---|
| Théorème 0, forme renforcée (sous (R), H1, H2) | **prouvé** ; formule générale de P2 testée (C2) |
| Lemmes 1–5, variante rembourrée | **prouvés** (lemme 5 : Õ(1) pas par nœud, objection 5) |
| E1 | **déduit des affirmations du texte** (objection 2) |
| E2–E4, B20 | linéarité justifiée par les l. 933–935 ; marge ≥ n^(0,08) |
| L (inventaire fermé) | **[lu]** sur les l. 725–1295, relu indépendamment ; aucune seconde ligne |
| H1p (preuve des §§ 6–9 juste pour Y) | **ouvert**, hors périmètre par l'énoncé |
| Seuil ε < 2τ/3 avec ρ ≤ ρ₁(ε) | **prouvé sous H1p ∧ L** ; 199τ/300 « sans rechoisir ρ » non justifié (objection 4) |
| Au-delà de n^(1+2τ/3) | **ouvert** : la preuve, telle qu'écrite, cesse de s'appliquer, sans témoin |

## Verdict global

**Aucune objection bloquante.** Il y a 3 objections à corriger (1, 4, 8) et 9 mineures (2, 3, 5, 6, 7, 9, 10, 11, 12).

Une fois H1★ réécrite en H1p ∧ L et le titre précisé, le théorème final est démontré sous l'hypothèse explicite que la preuve des §§ 6–9 est juste pour Y :

> pour tout ε < 2τ/3 et ρ ≤ min(ρ₀, ρ₁(ε)), aucun circuit à constantes dans F_p, de degré formel ≤ n^(1+ε) et de taille ≤ 2^(n^σ′), n'est juste sur le cube pour f_n.

L'énoncé l'autorise. Le résultat dépasse l'état initial, confirmé par le théorème 0. Il convient au niveau 3 après les corrections, à condition que l'auditeur rapproche l'inventaire L des l. 725–1295.

Pièces : `laboratoire/07_EXPERIMENTS/CYC-0094/contradicteur/controle.py` (C1 à C4, 10 718 contrôles, 0 échec, 0,28 s mesurées) ; `experience.py` relancé, sortie identique à `sorties/experience.txt`.

## Références

| Clé | Œuvre | Usage | Lecture |
|---|---|---|---|
| OpenAI 2026 | *VP and VNP are different*, copie locale `Paper.tex`, révision 3344da59 | §§ 3, 6–9 | [lu] l. 280–348, 725–1317 |
| Hakoniemi, Limaye, Tzameret 2024 | *Functional Lower Bounds in Algebraic Proofs: Symmetry, Lifting, and Barriers*, arXiv:2412.20114 (STOC 2024) | objection 11 | page /abs/ seulement ; théorème 65 non lu |
| Hrubeš 2016 | *On hardness of multilinearization, and VNP completeness in characteristics two*, ACM ToCT 9(1) | objection 12 | non lu ; d'après le carnet |
