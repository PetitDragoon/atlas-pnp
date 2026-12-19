# CYC-0087 · Expérience (phase 6, rédacteur)

Rédacteur du cycle, 7 décembre 2026. Rôle distinct des explorateurs, du bibliothécaire, de la seconde recherche et de la direction. Toutes les commandes sont lancées avec `python3 -B` : aucun fichier `.pyc` n'est écrit dans les dossiers des explorateurs.

Organisation :
- Programmes des explorateurs : **rejoués sans modification**, chacun depuis son dossier (`A/`, `B/`, `C/`).
- Programmes du rédacteur : `redacteur/`, bibliothèque standard seulement, entiers et fractions exacts.
- Sorties brutes : `redacteur/sorties/`.
- Scripts de rejeu : `redacteur/rejouer.sh` (rapides) et `redacteur/rejouer_long.sh` (G_{3,2} sur 𝔽₃ et sur ℚ, `timeout 3600` par cas).

Machine : macOS, Python 3.14, un cœur par processus. Les durées sont des durées murales mesurées.

## 1 · Rejeu des programmes des explorateurs

| Commande (dossier) | Durée | Sortie | Concordance |
|---|---|---|---|
| `certificat_cocycle.py 12 12` (C) | 6 s | 144 couples : identité exacte sur ℤ, degré max 3, réduction mod 2 égale à 1 ; 351 à 2 276 multiplicateurs à k = 12 | identique au rapport C (§ 5) |
| `local_cert.py` (A) | < 1 s | S(F) sur 𝔽₂ : degré minimal 3, 42 termes ; W(F) sur ℚ : degré 3, 59 termes (2 sur 𝔽₂ et 𝔽₃) ; arête : degré 2 ; w² − 1 : degré 4 sur ℚ | identique au rapport A (D3, D4) |
| `dcol.py 2 6` (B) | < 1 s | D_col(1) = 4, D_col(2) = 4, sur 𝔽_{1000003} et sur ℚ | identique à B (D6) ; retrouvé par `dcol_certificat.py` |
| `ns_degre.py 2 1 2 3` (C) | < 1 s | G_{2,1}, 𝔽₂ : degré 2 non (33 orbites, rang 14) ; degré 3 oui (233, rang 207) ; d = 3 | identique |
| `ns_degre.py 3 2 2 3` (C) | < 1 s | G_{3,2}, 𝔽₂ : degré 3 oui (1 736 orbites, rang 1 454) ; d = 3 | identique |
| `ns_degre.py 2 1 3 5` (C) | 1 s | G_{2,1}, 𝔽₃ : degré 4 non (875, rang 827) ; degré 5 oui (2 389, rang 2 369) ; d = 5 | identique |
| `ns_degre.py 2 1 0 5` (C) | < 1 s | G_{2,1}, ℚ exact : degré 4 non (312, rang 289) ; degré 5 oui (829, rang 823) ; d = 5 | identique à A, B, C |
| `ns_degre.py 1 1 0 4` (C) | < 1 s | G_{1,1}, ℚ exact : degré 3 non (34, rang 29) ; degré 4 oui (60, rang 60) ; d = 4 | identique |
| `ns_orbites.py 2 1 1000003 5` (B) | 1 s | degré 4 non (312, rang 289) ; degré 5 oui (829, rang 823) | identique |
| `ns_orbites.py 2 1 0 5` (B) | < 1 s | même chose sur ℚ exact | identique |
| `ns_orbites.py 3 2 1000003 5` (B) | 24 s | degré 4 non (5 627, rang 4 821) ; degré 5 oui (46 273, rang 44 424) | identique |
| `ns_orbites.py 3 2 0 5` (B) | 29 s | même chose sur **ℚ exact** | identique ; A (fractions, 704 s) et C concordent |
| `ns_degre.py 3 2 3 5` (C) | 35 s | G_{3,2}, 𝔽₃ : degré 4 non (16 403, rang 14 468) ; degré 5 oui (137 655, rang 131 131) ; d = 5 | identique à C et B |
| `ns_degre.py 3 2 0 5` (C) | 35 s | G_{3,2}, ℚ exact : degré 4 non (5 627, rang 4 821) ; degré 5 oui (46 273, rang 44 424) | identique à B |

Les deux solveurs de rang, celui de B et celui de C, ont été écrits séparément. Ils donnent les mêmes nombres d'orbites et les mêmes rangs sur ℚ pour G_{3,2}. A n'a pas été rejoué sur G_{3,2} : 704 s annoncées, et le cas est déjà couvert deux fois. Aucune divergence.

## 2 · Programmes du rédacteur

### 2.1 `certificat_lean.py 12 12 2_1` : théorème 1, au format de la cible Lean

- **Durée** : 4,5 s.
- **Ce qu'il fait.**
  - Il construit la liste des termes (c, m, (étiquette, u, v, a, b)) de la proposition 1.8 de la démonstration : identités E1 et E2, chaîne W₀, …, W_r, Z.
  - Il vérifie pour chaque terme les conditions de la cible Lean, recopiées telles quelles : degré, indices, adjacence codée, a ≠ b pour U.
  - Il développe la somme sur ℤ et la compare à 2T(C₀) − n.
- **Sortie.** 144 couples (1 ≤ k, r ≤ 12), tous vrais :
  - conditions Lean vraies ;
  - identité exacte sur ℤ ;
  - degré maximal 3 ;
  - réduction mod 2 égale à 1.
  - Le nombre de termes vaut n(54r + 61) : 575 pour G_{2,1}, 17 725 pour G_{12,12}.
- **Contrôles annexes.**
  - E1, E2, et E2 avec u = w, sont exacts.
  - Le pont avec l'orientation descendante de C est vrai pour k, r ≤ 4.
  - L'identité 2T − n tient aussi pour n = 4, 6 et 8 (r = 1, 2, 3).
  - Contrôle négatif : un coefficient modifié casse l'identité, et une arête fictive z–(v, 0) est refusée par la condition d'adjacence.
- **Export** : `sorties/certificat_lean_k2_r1.txt`, le certificat complet de G_{2,1}, 575 termes, pour le formaliseur.

### 2.2 `colonne_k.py 6` : transfert de colonne en colonne (théorème 2 (a))

- **Durée** : 0,7 s.
- **Résultats.**
  - (Ch) est exacte sur ℤ, de degré 3.
  - Pour r ≤ 6 et n ∈ {3, 5, 7} :
    - K_m + K_{m+1} est la combinaison entière explicite −Σ Ch − Σ Ch' pour tout m ;
    - K_{m+1}, lu à rebours dans Γ_m, coïncide avec K_{m+1} lu dans Γ_{m+1} ;
    - K est le `poly_K` de B, importé en lecture seule ;
    - K₀ = ½ Σ (−1)^m (K_m + K_{m+1}) exactement.
  - Valeurs de K sur les états : {±3} pour r ≤ 2, {±3, ±9} pour r = 3, 4, 5, {±3, ±9, ±15} pour r = 6. Ce sont tous des multiples impairs de 3, de valeur absolue au plus 2r + 3.

### 2.3 `dcol_certificat.py` : théorème R et borne r + 5

- **Durée** : 48 s.
- **Extraction locale sur ℚ exact.**
  - r = 1 : le degré 3 échoue ; certificat de degré 4 de 242 termes ; K² − 9 ∈ I₄(P_loc) par un certificat **entier** de 229 termes (|c| ≤ 16) ; forme 1 = (1/9)K·K − (1/9)(K² − 9), 247 termes.
  - r = 2 : le degré 3 échoue ; certificat de 745 termes ; K² − 9 entier, 414 termes (|c| ≤ 20) ; forme en 1/9, 438 termes.
  - Chaque certificat est complété par ses termes (B), (U) et (A), puis vérifié par développement complet dans ℚ[x] : identité, degré ≤ 4, arêtes réelles.
- **Borne générale D_col(r) ≤ r + 4.** Le certificat de la preuve est construit et vérifié pour r = 1 à 4 (406, 1 579, 5 818 et 20 695 termes).
- **Composition globale**, vérifiée par développement complet dans ℚ[x] :
  - en degré 5 : G_{1,1}, G_{2,1}, G_{3,1}, G_{5,1}, G_{1,2}, G_{2,2}, G_{3,2} et G_{4,2}, de 9 949 à 58 734 termes ;
  - en degré r + 5 : G_{2,1} (6), G_{3,2} (7), G_{2,3} (8), G_{4,3} (8), avec 530 536 termes, et G_{3,4} (9), avec 1 551 109 termes, en 30 s.
- **Fichiers** : `certificat_K2moins9_r{1,2}.txt`, `certificat_dcol_r{1,2}.txt`, `dcol_certificat.txt`.

### 2.4 Test de la seconde recherche : `dloc.py r p dmax`, `dloc_certificat.py`

**Définition testée.**
- y est l'indicatrice d'un côté de la bipartition de T_r, relativement à la couleur de z. Le côté 0 est celui du plus petit état de chaque composante.
- d_loc(r) est le plus petit d tel que y_A + y_B − 1 ∈ I_d(P({z} ∪ colonne A ∪ colonne B)), A et B étant deux colonnes voisines.
- **Contrôle négatif** à chaque degré : y_A + y_B, qui vaut 1 partout, ne doit jamais entrer dans l'idéal, puisque la fenêtre est un cycle impair 3-coloriable.

| r | corps | T_r | d_loc | durée | borne composée max(r + 2 + d_loc, 2r + 4) | 3r + 5 (C) |
|---|---|---|---|---|---|---|
| 1 | ℚ, 𝔽₃ | 6 sommets, 5 arêtes, connexe | **3** | < 1 s | 6 | 8 |
| 2 | ℚ, 𝔽₃, 𝔽_{1000003} | 18 sommets, 21 arêtes, connexe | **4** | < 1 s | 8 | 11 |
| 3 | 𝔽₃ | 54 sommets, 85 arêtes, 2 composantes | **6** (degré 5 non ; degré 6 oui, rang 32 779) | 687 s | 11 | 14 |
| 3 | 𝔽₃, seconde composante retournée | idem | > 5 (degré 6 non testé) | 11 s | — | — |
| 3 | 𝔽_{1000003} | idem | > 5 ; **arrêté** au degré 6 | — | — | — |

- **Arrêt.** Le plafond de 20 minutes du test était presque atteint : environ 12 minutes de calcul pour r = 3 sur 𝔽₃. Le cas 𝔽_{1000003}, r = 3, a été arrêté par le rédacteur pendant l'élimination du degré 6. Sur ℚ, r = 3 n'a pas été lancé.
- **Certificats explicites** (`dloc_certificat.py`, 2 s).
  - y_A + y_B − 1 ∈ I_{r+2}, extrait sur ℚ : 88 termes pour r = 1, 198 pour r = 2. Tous les coefficients sont **entiers**.
  - Composés, ils donnent des réfutations **entières**, vérifiées par développement complet dans ℤ[x] :
    - degré 6 pour G_{1,1}, G_{2,1}, G_{3,1} et G_{5,1} (de 2 730 à 9 770 termes) ;
    - degré 8 pour G_{1,2}, G_{2,2} et G_{3,2} (de 17 409 à 39 585 termes).
  - Une identité entière vaut sur tout corps, donc aussi sur 𝔽₃.
- **Verdict du test** (critère de la seconde recherche : l'esquisse tombe si d_loc(r) > 2r + 3). Le critère est **passé** pour r = 1, 2 sur ℚ et 𝔽₃, et pour r = 3 sur 𝔽₃. La seule plus-value de l'idée 4 sur B, une borne uniforme en k en caractéristique 3, est confirmée pour r ≤ 3. En général, elle est démontrée sous la forme 4r + 7. La borne 3r + 5 de C n'est pas démontrée en général.

## 3 · Ce que l'expérience ne fait pas

- Elle ne calcule aucun cas hors du plafond. G_{4,3} au degré 6 n'est pas tenté : B l'a jugé hors de portée en Python pur, autour de dix millions d'orbites.
- Elle n'extrait pas la réfutation de degré 5 de G_{2,1} sur 𝔽₃, ni sur ℚ au-delà de la composition explicite du théorème R.
- Elle ne vérifie pas à la main le certificat de K² − 9. Ce certificat est entier, imprimé et vérifié par développement.

## 4 · Fichiers

- `redacteur/outils.py` : polynômes, axiomes, graphe au codage Lean.
- `redacteur/certificat_lean.py` : théorème 1.
- `redacteur/colonne_k.py` : lemme 2.1, proposition 2.4.
- `redacteur/dcol_certificat.py` : théorème 2 (b) et (c).
- `redacteur/dloc.py` et `redacteur/dloc_certificat.py` : proposition 2.6.
- `redacteur/rejouer.sh` et `redacteur/rejouer_long.sh` : rejeu des explorateurs.
- `redacteur/sorties/` : toutes les sorties citées, avec les durées (`durees.txt`, `durees_long.txt`).
