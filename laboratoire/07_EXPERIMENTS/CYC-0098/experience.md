# CYC-0098 · Expérience : vérification indépendante de la table, du théorème B et du minorant par blocs, et prédiction décisive D₂(7) = 10

Statut — rapport de l'expérimentateur du cycle (contexte neuf, modèle claude-opus-5-5), rédigé le 16 décembre 2026.
- Lus : l'énoncé figé, la confrontation, les trois explorations A, B et C, et leurs pièces dans `07_EXPERIMENTS/CYC-0098/{A,B,C}/`. Les notes de la direction n'ont pas été ouvertes. Le second cerveau n'a pas été interrogé : le mandat limite les lectures aux pièces du cycle.
- Tous les programmes de contrôle sont neufs, écrits ici sans reprendre de code des explorateurs, en Python standard (`python3 -I`) et en C (`cc -O2`), dans `07_EXPERIMENTS/CYC-0098/experience/`. Aucun paquet, aucun accès réseau, aucune opération git.
- Seuls programmes d'explorateurs exécutés : `kunisky.py` de A, pour régénérer une pièce que A a retirée de son dossier (le contrôle reste fait par mes programmes).

## Questions et réponses

**La table n ≤ 6 de la confrontation tient-elle sur des vérificateurs indépendants ?**
Oui, case par case. 116 contrôles portent sur les pièces des trois explorateurs, avec au moins une pièce par explorateur et par case calculée. Il faut y ajouter les gros certificats contrôlés à part : les certificats H-équivariants de B, le déterminantiel n = 6 et les certificats de C dans l'anneau Q, traduits en certificats ordinaires. Tous sont vérifiés, et aucun écart de valeur n'apparaît. En particulier, D₃(6) = 10 tient : le certificat de B (5 053 482 termes) est vérifié sans le groupe, et les quatre témoins au degré 8 (A, B, B-H, C) sont contrôlés.

**La prédiction décisive tient-elle ?**
Oui, sur le premier cas proposé. **D₂(7) = 10.** C'est le cas n + 1 = 8 = 2³, que ni la retenue de Lucas ni Cayley–Hamilton ne couvrent.
- Le certificat de degré 10 (5 588 143 termes) a été trouvé par réduction sous un groupe d'ordre 441, impair. Il a ensuite été développé et vérifié sur 𝔽₂ sans le groupe.
- Le témoin de C au degré 8 est contrôlé.
- La loi F et la conjecture C2 de A prédisaient exactement cette valeur. D₃(8) et D₅(9) sont hors de portée de mes moyens (§ 4.4).

**Un écart de fond ?**
Un seul. Le minorant par blocs de C (§ 4 de son rapport) passe par le morphisme X ↦ [X₁ | X₂]. Celui-ci exige que les deux facteurs aient le **même** nombre de lignes, n₁ + n₂ + 1. Or le degré décroît quand on ajoute des lignes.
- Sans la conjecture C3, la borne ne s'applique donc qu'avec des minorants valables à n₁ + n₂ + 1 lignes.
- D₃(6) ≥ 10 et D₃(7) = 12 restent établis, grâce aux témoins directs et au témoin I₁₀ de A.
- En revanche, e₃(10) ≥ 7, e₃(11) ≥ 8 et e₃(12) ≥ 9 (C) ne sont pas établis sans C3 : la version stricte donne e₃ ≥ 6 sur 8 ≤ n ≤ 16.

## 0. Les outils

Écrits pour ce contrôle (empreintes SHA-256 complètes dans `experience/journaux/outils.sha256`) :

| Outil | Rôle | Empreinte (16 car.) |
|---|---|---|
| `vcert.c` | Vérifie un certificat. Il reconstruit f_ij = Σ_k x_ik y_kj − δ_ij à partir de n et N seuls, développe Σ g·f en arithmétique exacte (mod p, ou entiers de 128 bits avec contrôle de débordement pour ℚ), exige la somme 1 et deg g + 2 ≤ D. Le développement peut se faire en plusieurs passes. | eb6f955ec2cb78fe |
| `temoin.py` | Contrôle un témoin par le support, avec l'argument de complétude écrit en tête du fichier (ci-dessous). | 54e44f10b0bb87cb |
| `brut.c` | Contrôle un témoin sur **tous** les monômes de degré ≤ Dp − 2 en toutes les variables, sans graduation ni symétrie. | ac5cbffc55f6d763 |
| `conv.py` | Convertit chaque format d'explorateur au format canonique. Il se contente de renommer les variables, sauf pour les deux traductions de C (§ 1 de C), écrites ici d'après l'énoncé et contrôlées ensuite dans le système d'origine. | 1dc3d3872c27c282 |
| `table.py` | Rejoue toute la table et écrit `journaux/table.jsonl`. | 47ca18ea9f521b7b |
| `lucas.py`, `lemme2.py` | Le théorème B de A (§ 2). | be4a3708863cad0e, 0dc2edb3cf8b451c |
| `jordan.c`, `loiF.py` | Les blocs et la loi F (§ 3). | 8fffc59b49648426, 562115514913d150 |
| `orbites2.c` | Solveur sur 𝔽₂ réduit par un groupe d'ordre impair (§ 4). | c4c4cd03416d11bc |
| `qconv.py` | Traduit un certificat de C dans l'anneau Q en certificat ordinaire. | 3a2fa387a7b97161 |
| `ns_q.py` | Solveur direct sur 𝔽_q, q ∈ {2, 3, 4, 5, 7, 9}, pour XY = A quelconque (§ 5). | 1989ea0980014504 |
| `compte.py` | Compte les monômes et les couples de la formulation homogène (§ 4). | 7626997a388aa99e |

**Complétude du contrôle par le support.**
- L(m f_ij) = Σ_k L(m x_ik y_kj) − δ_ij L(m) ne peut être non nul que si un des monômes m x_ik y_kj, ou m quand i = j, est dans le support S.
- `temoin.py` engendre donc, pour chaque s ∈ S, tous les couples (m, i, j) avec s = m·x_ik·y_kj, et, si deg s ≤ Dp − 2, les couples (s, i, i).
- Un couple non engendré a tous ses termes hors de S, donc vaut 0. Les couples engendrés sont tous recalculés en entier.
- Le programme contrôle aussi deg s ≤ Dp et L(1) ≠ 0.

**Contrôles négatifs** (tous rejetés, comme attendu) :
- un coefficient modifié dans le certificat H de D₃(6) : 7 monômes en défaut ;
- le même certificat annoncé au degré 8 : rejeté par le degré ;
- une ligne retirée du certificat D₂(7) : 8 monômes en défaut ;
- le témoin de A pour D₃(6) contrôlé au degré 10 : 324 422 échecs ;
- une valeur modifiée dans le témoin de C pour D₃(6) : 3 échecs ;
- une valeur modifiée dans le témoin de A pour D₃(5) : 7 échecs, trouvés à l'identique par `brut.c` et par `temoin.py`.

## 1. La table n ≤ 6

**Commande.** `python3 -I table.py`, depuis `experience/`. Durée : 99,7 s, contrôles bruts compris. Le détail des 116 lignes (pièce, empreinte SHA-256, taille, verdict, contrôle brut) est dans `journaux/table.jsonl` et `journaux/table.md`. **Les 116 contrôles sont conformes à la case annoncée.**

**Les cases prioritaires.**

| Case | Pièce | Empreinte (16 car.) | Taille | Résultat |
|---|---|---|---|---|
| **D₃(6) ≤ 10** | B `H_I7_F3_D10.cert.txt.gz` | 4595defcee750eee | 5 053 482 termes | VÉRIFIÉ sans le groupe ; 11 286 024 monômes produits, tous nuls sauf la constante 1 ; 8,7 s, 2,3 Go |
| D₃(6) > 8 | A `D3_n6_temoin8.json` | 92e15dd8d2375a88 | support 47 877 ; 107 343 couples | VÉRIFIÉ (support) |
| D₃(6) > 8 | B `I7_F3_D8.txt` | 3908ecec46b06047 | support 31 317 ; 69 283 couples | VÉRIFIÉ (support) |
| D₃(6) > 8 | B `H_n6_p3_D8.txt` (H-invariant) | 80ed89f3aa67cde0 | support 125 917 ; 245 966 couples | VÉRIFIÉ (support) |
| D₃(6) > 8 | C `php_n6_p3_e4.txt`, relevé puis déshomogénéisé | 6a20dd15068ffc44 | support 7 494 ; 17 734 couples | VÉRIFIÉ (support) |
| D₃(5) = 8 | certificats A `D3_n5_cert8`, B `I6_F3_D8`, C `cert_n5_p3_e4` | 05b6865c…, bee61422…, a507c820… | 10 211 ; 6 771 ; 21 391 termes | VÉRIFIÉS |
| D₃(5) > 6 | témoins A, B, C | 404a6c85…, 185f7cae…, 80ae325a… | supports 1 194, 1 194, 571 | VÉRIFIÉS, support **et brut** (635 376 monômes, 114 367 680 produits chacun) |
| D₅(5) ≤ 10 | A `B_p5_n5` ; B `I6_ch_F5_D10` et `H_I6_F5_D10` ; C `qcert_n5_p5_e5` traduit | af926dcf…, e00949f6…, 382e8250…, 6e2b3ddf… | 40 603 ; 1 423 729 ; 980 976 ; 1 364 729 termes | VÉRIFIÉS |
| D₅(5) > 8 | témoins A, B, C | 137dd3b7…, 763d113e…, 08154b9b… | supports 6 480, 41 905, 2 401 | VÉRIFIÉS (support) ; brut : voir ci-dessous |
| D₂(3) = 6 | certificats A, B, C ; témoins A, B, C | a749e889…, e5e35235…, 71f3fb7d… ; 14d3ea17…, a0d3bfec…, f74baab6… | 115, 91, 243 termes ; supports 27, 27, 24 | VÉRIFIÉS ; témoins aussi en brut (325 monômes, 15 600 produits) |
| D₅(6) ≤ 10 | A `B_p5_n6` ; B `H_I7_F5_D10` ; C `qcert_n6_p5_e5` traduit | e4b6abdf…, 64aa9db9…, 2f1a7bbf… | 273 137 ; 5 429 228 ; 10 863 372 termes | VÉRIFIÉS |
| D₅(6) > 8 | témoins A, B, C | ae2ce466…, 09e7c97b…, ce6db4f3… | supports 23 320, 71 002, 4 096 | VÉRIFIÉS (support) |

**Contrôle brut de D₅(5) > 8.** Les trois témoins (A, B, C) passent sur tous les monômes de degré ≤ 6 en 60 variables : 90 858 768 monômes et 16 354 578 240 produits chacun, 0 échec, de 320 à 342 s par témoin (`journaux/brut_D5_n5.txt`). La case D₅(5) = 10 est donc contrôlée sans recours au support des deux côtés : les certificats par développement complet, les témoins sur tous les monômes.

**Les autres cases.**
- **𝔽₂, n = 2 à 6.** Elles sont vérifiées par trois certificats (A, B, C) et trois témoins par case. Tous les témoins passent aussi en brut, jusqu'à 685 575 660 produits pour n = 6 (10 s par témoin).
- **𝔽₃, n = 2 à 4.** Elles sont vérifiées par trois certificats et trois témoins par case, ces derniers en brut. Pour n = 2 sur 𝔽₃, le témoin de C est la formule « application » de son § 3, engendrée ici.
- **p > n et ℚ.**
  - Les certificats déterminantiels entiers sont vérifiés sur ℤ, donc sur tout 𝔽_p : A pour n = 2 à 5 ; B pour n = 2 à 6, dont `I7_det_D14` (4 193 473 termes, 12 887 533 monômes produits).
  - Les certificats de C pour p = 5 et 7, n ≤ 4, sont traduits depuis la forme homogène et vérifiés.
  - Les témoins sont la forme L_n de Kunisky 2026, relevée (A), les témoins multilinéaires (B) et la formule de C. Ils sont contrôlés par le support pour n ≤ 6, sur 𝔽₅, 𝔽₇ et sur ℤ (L(1) = n!). En brut, ils sont contrôlés pour n ≤ 3, et pour n = 4 sur 𝔽₅ et ℤ (936 681 900 produits, 18 s par témoin, six témoins).
  - Le témoin entier K₆ de A (`K_p0_q6_n6_D12`), retiré de son dossier, a été régénéré par `kunisky.py 0 6 6 12` : support 262 144, 1 011 465 couples, L(1) = 720, VÉRIFIÉ.
- **Certificats de C dans l'anneau Q.**
  - `qconv.py` déshomogénéise (s = 1) et substitue w_ab = Σ_i y_ai x_ib.
  - Le générateur W2 devient Σ_{i,j} y_ai f_ij x_jb, identité exacte.
  - Le générateur E_k devient e_k(I + F) − e_k(I), écrit Σ g f par télescopage des mineurs principaux.
  - Les cinq certificats traduits sont VÉRIFIÉS : (n, p) = (4, 3), (5, 2), (6, 2), (5, 5) et (6, 5).
- **Question 4 de A.** Les deux certificats et les deux témoins (I₈ sur 𝔽₂ avec n = 4, I₁₀ sur 𝔽₃ avec n = 5) sont VÉRIFIÉS (`journaux/temoins_N_grand.txt`).

## 2. Le théorème B de A (retenue de Lucas)

Le théorème B repose sur le théorème de Lucas sur les binomiaux modulo p (Lucas 1878).


**Régénération par la formule.** `lucas.py p n` écrit le certificat
  Σ_{S⊆A} (−1)^{|S|} [Φ_{S,K−s}(M) − Φ_{S,K−s}(I)] ≡ −1 (mod p)
directement à partir de l'énoncé E3–E5 de A, sans `cert_B.py`.
- Φ_{S,j}(B) est calculé sous la forme Σ_{|R|=K} det [[0, y_{S,R}], [−x_{R,S}, B_R]]. Cette forme découle du complément de Schur et de la multi-affinité en t ; je l'ai contrôlée numériquement avant usage.
- La décomposition dans l'idéal se fait par télescopage : premier facteur pris dans F, facteurs antérieurs I, facteurs postérieurs M.
- Une première version a été rejetée par `vcert` sur 𝔽₃ : le signe (−1)^{sK}, dû au rangement des lignes de bord, manquait. L'erreur était la mienne, pas celle de A. La version corrigée passe partout.

| (p, n) | N = m·p^T + c | Degré | Termes | Durée | Verdict |
|---|---|---|---|---|---|
| (3, 3) | 1·3 + 1 | 6 | 119 | < 0,1 s | VÉRIFIÉ |
| (3, 4) | 1·3 + 2 | 6 | 521 | < 0,1 s | VÉRIFIÉ |
| (2, 4) | 1·4 + 1 | 8 | 1 653 | < 0,1 s | VÉRIFIÉ |
| (5, 5) | 1·5 + 1 | 10 | 40 603 | 0,6 s | VÉRIFIÉ |
| (3, 6) | 2·3 + 1 | 12 | 1 386 203 | 30,8 s (0,8 Go) + 1,8 s | VÉRIFIÉ |
| en plus : (2, 5), (2, 6), (5, 6), (5, 7) | | 8, 8, 10, 10 | 9 467 ; 42 205 ; 273 137 ; 1 410 339 | ≤ 55 s | VÉRIFIÉS |

- Les nombres de termes coïncident exactement avec ceux de A. Le certificat de (5, 7) redonne D₅(7) ≤ 10.
- Empreintes : `journaux/lucas.sha256`.

**Le lemme des discriminants mixtes** (E3 (i) et (ii)) est contrôlé numériquement par `lemme2.py`, en arithmétique exacte.
- Les matrices X et Y sont entières et aléatoires, avec n = 1 à 4, N = n + 1 et n + 2, trois tirages chacun, et tous les couples (S, j) possibles.
- Φ est extrait **par sa définition**, par inclusion–exclusion sur t ∈ {0, 1}^S. La multi-affinité qui justifie cette extraction est contrôlée à part (237 différences secondes nulles).
- Résultat : 1 128 égalités contrôlées, 0 échec, 0,6 s.

## 3. Le minorant par blocs et la loi F de C

**Les blocs contre Jordan.** La confrontation rapproche la formule de C de la plus grande part de Jordan de J_r ⊗ J_s (Glasby 2016, lemme 9 (c)). `jordan.c` compare, pour p ∈ {2, 3, 5, 7} et 1 ≤ r, s ≤ 20, la formule N_p(r, s) de C à l'indice de nilpotence, c'est-à-dire la plus grande part de Jordan, de deux matrices :
- S = J_r(0) ⊗ I + I ⊗ J_s(0) ;
- U = J_r(1) ⊗ J_s(1) − I.

L'indice est obtenu en formant les puissances de ces matrices, de taille rs × rs, modulo p jusqu'à la puissance nulle. Les binomiaux de la formule sont calculés par le triangle de Pascal, et non par Lucas.
- Résultat : 1 600 cas, **0 désaccord** pour S comme pour U, en 2,4 s.
- Le test discrimine : dans 832 cas sur 1 600, l'indice est inférieur à r + s − 1.

**La loi F face aux bornes démontrées** (`loiF.py 100`, n ≤ 100, p ∈ {2, 3, 5, 7}, 1 s).
- Majorants employés :
  - le déterminant ;
  - Cayley–Hamilton si p | n ;
  - le théorème B ;
  - la table ;
  - D₅(7) ≤ 10 (A) et D₂(7) ≤ 10 (§ 4) ;
  - la monotonie.
- Minorants employés :
  - le témoin « p > n » ;
  - 2p ;
  - ⌈(n + 2)/4⌉ pour e (Galesi 2023, théorème 3.5, cité et non revérifié) ;
  - la table, et e₂(7) ≥ 5 ;
  - les blocs ;
  - les deux monotonies.
- **Résultat :** la loi F reproduit les 20 cases de la table, croît, ne saute jamais de plus de 1 sur e, et ne viole aucune borne, dans les deux versions du minorant par blocs ci-dessous.

**L'écart sur les blocs.** Le morphisme R_{n₁+n₂} → R_{n₁} ⊗ R_{n₂}, X ↦ [X₁ | X₂], n'est défini que si X₁ et X₂ ont le même nombre de lignes, m = n₁ + n₂ + 1. Or e(n, m) décroît en m (C, § 2 d). La borne s'écrit donc correctement
  e(n₁ + n₂, m) ≥ N_p(e(n₁, m), e(n₂, m)), pour m ≥ n₁ + n₂ + 1,
et C l'applique avec e(n_i, n_i + 1). Cela revient à supposer C3. `loiF.py` calcule les deux versions :
- **« C3 »**, telle que C l'écrit. Les cases exactes sont n ≤ 7 et n = 11 à 14 pour p = 2 (D = 16), n ≤ 7 et n = 12 à 16 pour p = 3 (D = 18), n ≤ 8 pour p = 5, n ≤ 12 pour p = 7.
- **« stricte »**, qui n'emploie que des faits valables à m lignes :
  - les témoins indépendants de m (p > n) ;
  - la table et Galesi, à m = n + 1 seulement ;
  - les témoins de A vérifiés pour m > n + 1, soit e₂(4, 8) ≥ 4 et e₃(5, 10) ≥ 4 ;
  - les deux monotonies, e(n, m) ≥ e(n − 1, m) et e(n, m) ≥ e(n − 1, m − 1), et la décroissance en m.

  Les cases exactes sont alors n ≤ 7 pour p = 2 et p = 3, n ≤ 8 pour p = 5, n ≤ 12 pour p = 7.

Conséquences :
- **D₃(7) = 12 est établi.** Le minorant vient de e₃(7, 8) ≥ N₃(e₃(5, 8), e₃(2, 8)) = N₃(4, 3) = 6, où e₃(5, 8) ≥ e₃(5, 10) ≥ 4 par le témoin I₁₀ de A. Le majorant 12 vient de 2·tête₃(8).
- **Les autres minorants de C dépendent de C3** : e₃(10) ≥ 7, e₃(11) ≥ 8, e₃(12) ≥ 9, et les valeurs exactes D₂(11..14) = 16 et D₃(12..16) = 18 qu'on en déduirait. La version stricte ne donne que D₃(n) ≥ 12 pour 8 ≤ n ≤ 16, et D₂(n) ≥ 10 pour 7 ≤ n ≤ 18.

## 4. La prédiction décisive : D₂(7) = 10

### 4.1 Méthode

- **Formulation homogène de C (§ 1).** On cherche Z₀₀⁵ = Σ a_ij G_ij, avec G_ij = Z_ij (i ≠ j), G_tt = Z_tt − Z₀₀, et des a_ij de bidegré (4, 4).
- **Groupe.** H = F₂₁ × F₂₁, d'ordre 441, impair. Le premier facteur agit sur les indices extérieurs 1 à 7 et fixe l'indice 0 ; le second sur les indices intérieurs 0 à 6. F₂₁ = {x ↦ ax + b mod 7 : a ∈ {1, 2, 4}}.
- **Pourquoi la réduction est licite.**
  - Z₀₀⁵ est H-invariant, et J est stable par H.
  - Sur 𝔽₂ avec |H| impair, un certificat existe si et seulement s'il en existe un H-équivariant (moyenne sur H : lemme 0.2 de B).
  - Chaque stabilisateur est d'ordre impair, donc ≡ 1. La somme Σ_h h(μG) a donc, sur chaque orbite de monômes, la somme des coefficients des termes de μG tombés dans cette orbite.
- **Le système réduit.** Une colonne par orbite de couples (μ, G), dont le représentant est la clé minimale. On filtre d'abord sur le préfixe (relation, x), puis sur y sous son stabilisateur. Une ligne par orbite de monômes.
- **La résolution.** Élimination creuse sur 𝔽₂. Les coefficients λ sont reconstruits par le graphe des combinaisons, puis le résultat est contrôlé dans l'espace réduit.
- **Le certificat.** Il est écrit **étendu** (toutes les images distinctes de chaque couple retenu), traduit en certificat ordinaire par la formule de C (g₀₀ = −(1 + Z₀₀ + … + Z₀₀⁴) − Σ b_t), puis vérifié par `vcert`, **qui ignore tout du groupe**.

### 4.2 Validation du solveur sur des valeurs connues

Le solveur retrouve chaque valeur connue de 𝔽₂ : certificat au degré exact, et aucun au cran inférieur.

| n | Groupe | Certificat au degré | Aucun certificat au degré |
|---|---|---|---|
| 3 | C₃ × C₃ (ordre 9) | 6 (vérifié sans groupe, 199 termes) | 4 |
| 4 | ordre 9 | 8 (vérifié, 4 655 termes) | 6 |
| 5 | C₅ × C₅ (ordre 25) | 8 (vérifié, 40 281 termes) | 6 |
| 6 | ordre 25 | 8 (vérifié, 170 634 termes) | 6 |
| 7 | F₂₁ × F₂₁ (ordre 441) | — | 8, d'accord avec le témoin de C |

### 4.3 Résultat pour n = 7, e = 5

Commande :
`./orbites2 7 5 d27/cert_n7_e5_etendu.txt E:0,2,3,4,5,6,7,1 E:0,1,3,5,7,2,4,6 I:1,2,3,4,5,6,0 I:0,2,4,6,1,3,5`

- **Taille du système.** Le système non réduit compterait 155 128 680 monômes et 136 568 782 couples. Le système réduit compte 310 726 colonnes (orbites), 353 164 lignes et 2 683 256 coefficients non nuls. Construction en 30,5 s.
- **Élimination.** 223 178 pivots, remplissage 46 149 204, en 673 s. La cible (3 orbites) est atteinte avec 10 325 colonnes retenues, et le contrôle réduit ne laisse aucune ligne en défaut. Total : 736 s de mur, 84 Mo de mémoire.
- **Certificat étendu.** 4 538 625 termes homogènes. Traduit (`conv.py cert-C … 7 2 5`), il compte **5 588 143 termes de degré 10** ; traduction en 69 s, 1,1 Go.
- **Vérification sans le groupe** (`./vcert d27/cert_n7_e5.std 4`) : 16 909 474 monômes produits, tous nuls sauf la constante 1, deg(g·f) ≤ 10. **VÉRIFIÉ**, en 9,8 s et 1,3 Go.
- **Empreintes.** `d27/cert_n7_e5.std` : b73f7b0a8cd6cc164fbfa270bfec41d96fbdf7782958532c1e5b954759fe5134 (déposé compressé, `cert_n7_e5.std.gz` : 91f56193e1108853…). Le fichier étendu (1 Go) est retiré du dossier ; son empreinte est 6e0cf42b…c00620, et `rejouer.sh --long` le régénère.
- **Reproductibilité.** Le calcul a été refait de bout en bout une seconde fois, le 16 décembre (691,6 s pour le solveur ; `journaux/d27_regen.log`). Il redonne les **mêmes empreintes** pour le fichier étendu et pour le certificat ordinaire, et `vcert` le vérifie de nouveau.
- **Minorant.** Le témoin de C `php_n7_p2_e4.txt` (62c34ca1efcd7e3d…) est relevé et déshomogénéisé : support 12 168, Dp = 8. Il est VÉRIFIÉ par le support. Le solveur réduit trouve aussi qu'aucun certificat de degré 8 n'existe.

**Donc D₂(7) = 10 < 16 = 2(n + 1).** C'est le troisième cas vérifié de chute avec n + 1 = m·p^T, après (2, 3) et (3, 5), et le premier avec T = 3.
- La valeur est celle que prédisent la loi F (e₂(7) = 5) et la conjecture C2 de A, D₂(7) ≤ D₂(6) + 2 = 10. Elle est aussi compatible avec le relèvement D(n + 1) ≤ D(n) + 2 de B.
- `[Inférence]` Le résultat ne démontre ni F ni C2. Il élimine seulement le premier cas où elles pouvaient échouer.

### 4.4 D₃(8) = 12 et D₅(9) = 12 : non tentés jusqu'au bout

- **D₃(8).** Pour n = 8 et e = 6, la formulation homogène compte 25 649 891 316 monômes et 24 586 209 216 couples (`python3 -I compte.py 8 9 6`, 22 s).
  - Il faudrait un groupe d'ordre premier à 3 de l'ordre de 3·10⁴, par exemple des 2-sous-groupes de Sylow de S₈ des deux côtés, avec la transposition τ, pour revenir à quelques centaines de milliers d'orbites.
  - Cela demande une canonisation par étapes (mon programme parcourt le groupe entier), une élimination sur 𝔽₃ et des clés de plus de 64 bits.
  - Non fait : la réécriture dépassait le temps de cette expérience.
- **D₅(9)** est plus gros encore.

## 5. Les contrôles hors générateur

**𝔽₄ et 𝔽₉** (`ns_q.py`, système ordinaire, seule la graduation intérieure).
- A est tirée au hasard, inversible, avec des coefficients **hors du sous-corps premier**. Les graines sont 1 pour n = 2, 7 pour n = 3 sur 𝔽₄ et 𝔽₉, et 11 pour n = 4 et pour le témoin 𝔽₅ (`journaux/ns_q_*.jsonl`). Par le lemme 0.5 de B, XY = A équivaut à XY = I, mais les équations ne sont plus à coefficients dans 𝔽_p.
- Le certificat trouvé est re-développé indépendamment par le programme.

| Corps | n | Degré sans certificat | Degré avec certificat | Valeur de 𝔽_p attendue |
|---|---|---|---|---|
| 𝔽₄ | 2 | 2 | 4 | D₂(2) = 4 |
| 𝔽₄ | 3 | 4 | 6 | D₂(3) = 6 |
| 𝔽₄ | 4 | 6 | — (non lancé) | D₂(4) = 8 |
| 𝔽₉ | 2 | 4 | 6 | D₃(2) = 6 |
| 𝔽₉ | 3 | 4 | 6 | D₃(3) = 6 |
| 𝔽₉ | 4 | 4 | 6 | D₃(4) = 6 |
| 𝔽₅ (témoin, A aléatoire dans 𝔽₅) | 3 | 6 | 8 | D₅(3) = 8 |

La frontière suit la caractéristique sur ces cas. C'est attendu : le rang d'un système linéaire ne change pas par extension du corps, et la base est changée sans changer le degré. Le contrôle porte ici sur le code et sur le lemme 0.5, pas sur une question ouverte.

**La conjecture C3 (XY = I_N, N > n + 1)** : aucune chute observée en ajoutant des lignes.
- **Sur 𝔽₂** (`orbites2 … N:taille`, formulation homogène réduite, sans témoin exporté), il n'y a aucun certificat au cran D − 2 :
  - n = 3, e = 2 : N = 5, 6, 7, 8 ;
  - n = 4, e = 3 : N = 6, 7, 8 ;
  - n = 5, e = 3 : N = 7, 8.

  Un certificat existe au cran D pour n = 4, N = 8, e = 4.
- **Sur 𝔽₃** (`ns_q.py`, système ordinaire), il n'y a aucun certificat de degré 4 pour n = 3, N = 5 et 6, ni pour n = 4, N = 6. Le degré 6 suffit pour n = 3, N = 5.
- Les témoins exportés de A pour I₈ (𝔽₂, n = 4) et I₁₀ (𝔽₃, n = 5) sont vérifiés (§ 1).

Ces contrôles sont donc **compatibles avec C3**. Sur 𝔽₂, ce sont des calculs sans témoin exporté : ils reposent sur la réduction homogène de C et sur la moyenne par un groupe d'ordre impair.

## 6. Écarts avec les explorateurs

1. **Le minorant par blocs de C** exige des facteurs à m = n₁ + n₂ + 1 lignes (§ 3).
   - Ses conséquences e₃(10) ≥ 7, e₃(11) ≥ 8 et e₃(12) ≥ 9 dépendent de C3.
   - La confrontation reprend « D₃(7) ≥ 12, … ». D₃(7) ≥ 12 tient, mais par le témoin I₁₀ de A, et non par les seules valeurs à n + 1 lignes.
   - Remède possible : démontrer C3, ou exporter des témoins à m = n₁ + n₂ + 1 lignes. Les témoins de type « pigeons » de C ne sont écrits que pour m = n + 1.
2. **D₃(6).** A et C laissaient la case à [10, 12]. Le certificat de B tranche, **D₃(6) = 10**, confirmé ici.
3. **D₂(7).** C donnait e₂(7) ≥ 5, et ce minorant est confirmé. La valeur exacte D₂(7) = 10 est nouvelle (§ 4).
4. **Unités de comptage.** B compte les « produits » par couple (m, f_ij) : 3 270 915 648 = 90 858 768 monômes × 36 équations pour (5, 5). Je les compte par terme de f, soit × n. Il n'y a là aucun écart de fond.
5. **Aucune pièce rejetée, aucun écart de valeur** sur les 116 contrôles de la table ni sur les certificats contrôlés à part.

## 7. Ce qui n'a pas été fait, et pourquoi

- **Le contrôle brut des témoins au degré 8 de n = 6** (D₃(6), D₅(6)). Il demanderait 622 614 630 monômes × 294 = 1,8·10¹¹ consultations par témoin, soit environ 45 min chacun ; seul le contrôle par le support, complet par l'argument du § 0, est fait. Je ne l'ai pas lancé : la machine est partagée, et le contrôle par le support lui est logiquement équivalent. Sur les contrôles négatifs, le brut et le support ont d'ailleurs trouvé les mêmes échecs.
- **D₃(8) et D₅(9)** : voir le § 4.4.
- **Le certificat Q de C pour D₃(6) ≤ 12** (`qcert_n6_p3_e6`, 9 913 lignes) n'est pas traduit : la case vaut 10 par le certificat de B.
- **Les cas 𝔽₄ et 𝔽₉ au-delà de n = 4.**

## 8. Coûts mesurés

Machine partagée : 12 cœurs, 17 Go, charge de 6 à 17 pendant le travail. Temps de mur ; un cœur par calcul.

| Calcul | Durée |
|---|---|
| Table complète (116 contrôles, bruts compris) | 99,7 s |
| Certificats H de B (𝔽₃ et 𝔽₅, n = 6), vérification | 8,7 s et 8,1 s (2,3 Go) |
| Certificat déterminantiel n = 6 de B : conversion, puis vérification | 77 s + 5,9 s |
| Témoins n = 4 en brut (six témoins) | 6 × 18 s |
| Certificats de Lucas, neuf cas | ≈ 95 s au total |
| Certificats Q de C : traduction et vérification (n = 6, p = 5 : 151 s + vérification) | ≈ 4 min |
| Lemme 2, Jordan, loi F | 0,6 s ; 2,4 s ; 1 s |
| D₂(7) : solveur réduit, traduction, vérification | 736 s + 69 s + 9,8 s |
| D₂(7) : second calcul complet (reproductibilité) | ≈ 13 min |
| Rejeu complet de `rejouer.sh` | 7 min 25 s |
| Validation du solveur (n = 3 à 7) et tests C3 sur 𝔽₂ | < 5 s au total |
| Solveur sur 𝔽_q (F₄, F₉, F₅, C3 sur 𝔽₃) | ≈ 80 s au total, dont 72 s pour 𝔽₅, n = 3, D = 8 |
| Contrôle brut des trois témoins de D₅(5) | 3 × 340 s |
| Taille du système pour n = 7 et 8 (`compte.py 7 8 5`, `compte.py 8 9 6`) | 23 s |
| Calcul lancé par erreur et arrêté : contrôle brut d'un témoin altéré à n = 6 | ≈ 3 min perdues |
| **Total machine** | **≈ 70 min de calcul cumulé**, dont 3 min perdues ; mémoire maximale 2,3 Go |

## Rejouer

Depuis la racine du projet :
- `sh laboratoire/07_EXPERIMENTS/CYC-0098/experience/rejouer.sh` rejoue les points 1, 2, 3 et 5, et la validation du solveur. Le rejeu complet a été fait le 16 décembre en 7 min 25 s : les 116 contrôles de la table sont conformes, les trois contrôles négatifs sont rejetés, et aucune erreur n'est apparue (`journaux/rejouer.log`) ;
- `sh laboratoire/07_EXPERIMENTS/CYC-0098/experience/rejouer.sh --long` ajoute :
  - le certificat Q de C pour D₅(6) ;
  - le contrôle brut des témoins de D₅(5) ;
  - la recherche de D₂(7) ≤ 10 et sa vérification sans le groupe (≈ 15 min).

Le certificat de D₂(7) est aussi déposé : `gunzip -k d27/cert_n7_e5.std.gz && ./vcert d27/cert_n7_e5.std 4`.

Les copies converties des pièces (`pieces/`) sont des fichiers régénérables. Les plus gros ont été retirés après contrôle, et leurs empreintes restent dans `journaux/`.

**Bibliographie.** `verifier_bibliographie.py experience.md` repère quatre citations : Galesi 2023, Kunisky 2026 et Lucas 1878 ont leur ligne ; Glasby 2016 n'en a pas. Cette citation est reprise de la confrontation, où le contrôle la signale déjà : ce n'est donc pas un manque nouveau. Le mandat interdit d'écrire dans `memoire/bibliographie.csv` ; la ligne reste à ajouter par la direction.

**Portée.** Les vérifications portent sur des cas finis du sous-problème algébrique du cycle : le degré du Nullstellensatz de XY = I. D₂(7) = 10 est une valeur exacte nouvelle, établie par un certificat vérifié et un témoin vérifié. Rien ici ne touche P contre NP au-delà de l'énoncé du cycle.
