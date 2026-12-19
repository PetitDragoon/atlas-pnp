# CYC-0090 · Expérience indépendante (phase 6) : contre-épreuve de E1 à E9

Rôle : expérimentateur du cycle (experimentateur-cyc90). Date : 7 décembre 2026.
Code réécrit de zéro à partir du seul énoncé figé (`laboratoire/01_PROBLEM/cycle-0090/spec.md`), sans ouvrir les dossiers des explorateurs A, B, C, de la rédaction, ni `03_EXPLORATION`, `05_PROOFS`, `02_LITERATURE`, et sans recherche sur le web.

## Questions et réponses

**Les résultats des explorateurs tiennent-ils avec un code qui ne doit rien au leur ?**
Oui. Les neuf affirmations E1 à E9 sont confirmées. Toutes les décisions sont prises en arithmétique exacte (entiers et rationnels de Gauss), par des recherches exhaustives sans réduction par symétrie.

**Combien d'écritures à trois termes de C₂ ⊗ C₂ existe-t-il ?**
Exactement deux, celles annoncées dans E3 : { −δ⊗δ, ½·1⊗1, ½·v⊗v } et { δ⊗δ, ½·v⊗1, ½·1⊗v }. Aucune écriture à un ou deux termes.

**Que faut-il retenir pour la suite du cycle ?**
Les minorations locales tiennent : Ψ = C₂ ⊗ (3,4), (1 − δ) ⊗ (2 − δ) et (1,2) ⊗ (1,2) ⊗ C₂ demandent au moins 4 termes, et (1,2) ⊗ (1,2) ⊗ (3,4) en demande au moins 5. Ce sont des résultats sur des fonctions fixées, petites. Ils ne donnent pas à eux seuls R(3, 2).

## Ce que le carnet savait déjà

Par consigne de la direction, cette contre-épreuve est indépendante. Je n'ai interrogé ni le carnet ni la littérature, et je n'ai lu aucune fiche ni aucun rapport du cycle. Seul l'énoncé figé a été lu. Aucune requête n'a été faite au second cerveau. Ce rapport ne cite aucun travail publié.

## Tableau des verdicts

| Affirmation | Verdict | Programme et commande (depuis `laboratoire/07_EXPERIMENTS/CYC-0090/experience/`) | Temps mur (12 processus) | Sortie |
|---|---|---|---|---|
| E1 : 6, 60, 1 080, 36 720 termes ; 4, 24, 240, 4 320 réels | **confirmée** | `python3 -B e1_compter.py 4` | 5,5 s | `sorties/e1.txt` |
| E2 : C₂⊗C₂ n'a aucune écriture à ≤ 2 termes | **confirmée** | `python3 -B executer.py C2xC2 3` | 0,3 s (niveaux 1 et 2) | `sorties/recherche-C2xC2.txt` |
| E3 : exactement deux écritures à 3 termes | **confirmée (2 écritures)** | même exécution | 135,1 s | `sorties/recherche-C2xC2.txt` |
| E4 : Ψ = C₂⊗(3,4) n'a aucune écriture à ≤ 3 termes | **confirmée** | `python3 -B executer.py Psi 3` | 0,4 s | `sorties/recherche-Psi.txt` |
| E5 : (1−δ)⊗(2−δ) n'a aucune écriture à ≤ 3 termes | **confirmée** | `python3 -B executer.py E5 3` | 131,9 s | `sorties/recherche-E5.txt` |
| E6 : (1,2)⊗(1,2)⊗C₂ n'a aucune écriture à ≤ 3 termes | **confirmée** | `python3 -B executer.py E6 3` | 144,8 s | `sorties/recherche-E6.txt` |
| E7 : (1,2)⊗(1,2)⊗(3,4) n'a aucune écriture à ≤ 4 termes | **confirmée** | `python3 -B executer.py E7 4` | 195,6 s | `sorties/recherche-E7.txt` |
| E8 : identités C₃⊗C₃ et C₂^{⊗3}, termes élémentaires | **confirmée** | `python3 -B e8_e9_identites.py` | 0,1 s | `sorties/e8-e9.txt` |
| E9 : contractions vers Ψ et (1−δ)⊗(2−δ) | **confirmée** | même exécution | 0,1 s | `sorties/e8-e9.txt` |

Python 3.14.8, bibliothèque standard seule, machine à 12 cœurs. Pendant toutes ces exécutions, un autre calcul du laboratoire tournait en parallèle (`classification_c2c2.py`, 11 processus). Les temps mur en sont gonflés.

## Pièces

Dossier `laboratoire/07_EXPERIMENTS/CYC-0090/experience/` :

| Fichier | Rôle | SHA-256 |
|---|---|---|
| `termes.py` | énumération littérale, arithmétique de Gauss exacte, test exact `representer`, cibles | `cedf5a16eed146b58f964e91002128ef7d8f322c295312e1163aee9da5cb55af` |
| `e1_compter.py` | E1 | `a3aa3f6c4e4f707dfcc75633cbb09d028f8e54a261290622e451dc55506a4b2e` |
| `recherche.py` | recherche exhaustive exacte r = 1, 2, 3, 4 | `13a007c0b1fc888bc315dc4add3d3ef550deb95c4ab4ba22a8e10de96eff0be3` |
| `executer.py` | lance la recherche sur une cible, imprime et vérifie chaque écriture | `5fd104c8afe06a970e47e9499315a6d222cc4d24a962ddfa25a6787557be21d1` |
| `nommer.py` | nomme un terme de 𝔽₂⁴ comme produit de δ, 1, v | `ab4081638a0cbd0382457ba30019e4150a67750000eb3a007d799c9351959569` |
| `e8_e9_identites.py` | E8, E9 | `7e9e2981e0911578495c768ec7d9ace6dded6c3805696161367ee9f368ffc4dd` |
| `controles.py` | contrôles positifs et contre-épreuves par force brute | `70593a90efc3767cb61e529f99ebe22213147f2f31105966b3d6785193439a99` |
| `sorties/termes-n1.txt` … `termes-n4.txt` | listes des termes énumérés, une ligne par terme | n1 `985ff7db…`, n2 `7f7775a0…`, n3 `045428ad…`, n4 `be527fb7…` (empreintes complètes dans `sorties/e1.txt`) |

**Codage des termes.** Un point de 𝔽₂ⁿ est l'entier x = x₁ + 2x₂ + … + 2ⁿ⁻¹xₙ. Un terme, pris à un scalaire près, est écrit comme une chaîne de 2ⁿ caractères, du point 0 au point 2ⁿ − 1 : `.` hors de A, et sinon l'exposant e de la valeur iᵉ. La chaîne est normalisée pour que l'exposant vaille 0 au plus petit point de A. Deux termes sont égaux à un scalaire près si et seulement si leurs chaînes normalisées coïncident, car leurs valeurs sur A sont des racines quatrièmes de l'unité.

**Conventions des cibles** (`termes.CIBLES`) : sur 𝔽₂⁴, le premier bloc de deux variables occupe les bits 0 et 1, le second les bits 2 et 3. Pour Ψ, x₁ et x₂ sont les bits 0 et 1, y le bit 2. Pour E6, a = bit 0, b = bit 1, z = bits 2 et 3. Pour E7, les bits 0, 1 et 2 portent les facteurs (1,2), (1,2) et (3,4). L'ensemble des termes est stable par permutation des coordonnées, donc ce choix de disposition ne change aucune existence d'écriture. Les valeurs des cibles sont imprimées en tête de chaque sortie.

## E1 : nombre de termes

**Méthode.** L'énumération suit la définition à la lettre (`termes.enumerer_termes`) :
- A parcourt tous les sous-espaces affines. Ils sont trouvés en testant les 2^(2ⁿ) parties de 𝔽₂ⁿ : une partie non vide est retenue si elle est stable par (x, y, z) ↦ x + y + z.
- ℓ parcourt les 2ⁿ formes linéaires.
- q parcourt les 2^(1 + n + n(n−1)/2) polynômes à coefficients sur 1, x_j et x_j x_k.

Pour chaque triplet, la valeur g(x) = iᵉ⁽ˣ⁾ avec e = ℓ + 2q mod 4 est calculée sur A, puis normalisée. Les termes réels sont ceux obtenus avec ℓ = 0.

**Sortie** (`sorties/e1.txt`) :

| n | sous-espaces affines | ℓ | q | triplets (A, ℓ, q) | termes | réels | supports (taille : nombre) |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 2 | 4 | 24 | 6 | 4 | 1 : 2, 2 : 4 |
| 2 | 11 | 4 | 16 | 704 | 60 | 24 | 1 : 4, 2 : 24, 4 : 32 |
| 3 | 51 | 8 | 128 | 52 224 | 1 080 | 240 | 1 : 8, 2 : 112, 4 : 448, 8 : 512 |
| 4 | 307 | 16 | 2 048 | 10 059 776 | 36 720 | 4 320 | 1 : 16, 2 : 480, 4 : 4 480, 8 : 15 360, 16 : 16 384 |

Verdict : **confirmée** pour n = 1, 2, 3, 4. Temps : 5,2 s pour n = 4.

## E2 et E3 : C₂ ⊗ C₂ sur 𝔽₂⁴

Sortie `sorties/recherche-C2xC2.txt` :
- Niveau 1 : 36 720 termes testés, aucune écriture.
- Niveau 2 : 36 720 images Q(g), aucune collision, donc **aucune écriture à 2 termes**. E2 est confirmée.
- Niveau 3 : 36 720 choix de g₁ et 674 160 840 images. On obtient 8 690 402 paires candidates. Parmi elles, 8 690 400 sont des relations linéaires entre trois termes et sont écartées exactement. Aucune collision de clé n'était accidentelle, aucun joker n'est apparu et aucun repli n'a été nécessaire. Restent **2 écritures**, chacune vérifiée sur les 16 points :

```
f = -1 * d(x)d  [terme 11475 = 0...............]  +  1/2 * 1(x)1  [terme 17119 = 0000000000000000]  +  1/2 * v(x)v  [terme 30303 = 0222200020002000]
f =  1 * d(x)d  [terme 11475 = 0...............]  +  1/2 * 1(x)v  [terme 17505 = 0000222222222222]  +  1/2 * v(x)1  [terme 30127 = 0222022202220222]
```

Ici d = δ (indicatrice de 0 ∈ 𝔽₂²), v = 1 − 2δ. Le premier facteur porte sur les bits 0 et 1. Les coefficients sont donnés pour les fonctions nommées, la normalisation interne des termes étant convertie par `nommer.py`.

Verdict E3 : **confirmée**. Il y a exactement deux écritures à trois termes, ce sont celles de l'énoncé, et il n'y en a pas d'autre. Les trois termes de chaque écriture sont libres, et la liste est complète au sens de la preuve donnée plus bas. La forme de l'écriture est déterminée par l'ensemble des trois termes : comme ils sont libres, les coefficients sont uniques. La recherche parcourt tous les ensembles et ne s'arrête pas au premier trouvé.

Effectif : 674 160 840 images, soit la somme sur g₁ de (36 720 − indice − 1). Temps : 134,6 s pour le niveau 3, 135,1 s au total.

## E4 : Ψ = C₂ ⊗ (3, 4) sur 𝔽₂³

Sortie `sorties/recherche-Psi.txt` : 1 080 termes. Niveaux 1 et 2 : aucune écriture. Niveau 3 : 582 660 images, 65 520 paires candidates, toutes des relations entre trois termes, donc **aucune écriture**. Verdict : **confirmée**, avec R(Ψ) ≥ 4. Temps : 0,4 s.

## E5 : (1 − δ) ⊗ (2 − δ) sur 𝔽₂⁴

Sortie `sorties/recherche-E5.txt`. Valeurs : [0,1,1,1, 0,2,2,2, 0,2,2,2, 0,2,2,2]. Niveaux 1 et 2 : aucune écriture. Niveau 3 : 674 160 840 images, 8 690 400 paires candidates, toutes des relations, donc **aucune écriture**. Verdict : **confirmée**. Temps : 131,9 s.

## E6 : (1, 2) ⊗ (1, 2) ⊗ C₂ sur 𝔽₂⁴

Sortie `sorties/recherche-E6.txt`. Valeurs : [0,0,0,0, 1,2,2,4, 1,2,2,4, 1,2,2,4]. Niveaux 1 et 2 : aucune écriture. Niveau 3 : 674 160 840 images, 8 690 400 paires candidates, toutes des relations, donc **aucune écriture**. Verdict : **confirmée**. Temps : 144,8 s.

## E7 : (1, 2) ⊗ (1, 2) ⊗ (3, 4) sur 𝔽₂³

Sortie `sorties/recherche-E7.txt`. Valeurs : [3, 6, 6, 12, 4, 8, 8, 16].
- Niveaux 1, 2 et 3 : aucune écriture. Le niveau 3 compte 582 660 images et 65 520 relations.
- Niveau 4 : 582 660 paires (g₁, g₂) et 209 369 160 images. On obtient 52 691 712 paires candidates, toutes des relations entre les quatre termes. Il y a 65 520 jokers nuls : des termes de span(g₁, g₂), écartés à juste titre (voir la preuve). Aucun repli n'a été nécessaire. Résultat : **aucune écriture**.

Verdict : **confirmée** sans réduction par symétrie, avec R ≥ 5 pour cette fonction. Temps : 195,1 s pour le niveau 4.

## E8 et E9 : identités et contractions

Sortie `sorties/e8-e9.txt`. Toutes les égalités sont vérifiées en rationnels exacts sur toutes les valeurs.
- C₃ ⊗ C₃ = 1⊗1 − δ⊗1 − 1⊗δ + δ⊗δ sur les 64 points de 𝔽₂⁶ : OK.
- C₂^{⊗3} = ¼(1⊗1⊗1 + 1⊗v⊗v + v⊗1⊗v + v⊗v⊗1) − δ⊗δ⊗δ sur les 64 points : OK.
- Chaque terme est construit à partir d'un témoin (A, ℓ, q) et évalué par la formule littérale 1_A · i^ℓ · (−1)^q. Le programme vérifie que A est un sous-espace affine (stabilité par x + y + z) et que q est de degré au plus 2. Pour v = (−1)^δ, on prend q = δ(z₁, z₂) = 1 + z₁ + z₂ + z₁z₂, de degré 2, et le programme contrôle v = 1 − 2δ. Les témoins sont :
  - 1⊗1 et 1⊗1⊗1 : A = 𝔽₂⁶, ℓ = 0, q = 0 ;
  - δ⊗1 et 1⊗δ : A = {x = 0} ou {y = 0}, de 8 points ;
  - δ⊗δ et δ⊗δ⊗δ : A = {0} ;
  - 1⊗v⊗v et ses analogues : A = 𝔽₂⁶, ℓ = 0, q = somme de deux δ de bloc.
- E9 (a) : avec x₃ = 0 et la somme sur y₂, y₃ de C₃ ⊗ C₃, on obtient Ψ sur les 8 points : OK.
- E9 (b) : avec x₃ = 0 et la somme sur y₃, on obtient (1 − δ) ⊗ (2 − δ) sur les 16 points : OK.

Verdicts : **E8 confirmée, E9 confirmée.**

## Méthode et preuve de complétude des recherches

Aucune réduction par symétrie n'est employée, pour aucune cible. Aucun nombre flottant n'intervient. Les entiers de Gauss sont des couples d'entiers Python et les rationnels de Gauss des couples de `Fraction`. Aucun filtre modulaire n'est utilisé.

On note T l'ensemble des termes, en classes à un scalaire près, et f la cible. Deux classes distinctes donnent des vecteurs non proportionnels.

**Test final exact.** La fonction `representer(f, G)` fait une élimination de Gauss sur ℚ(i). Elle répond soit « G lié », soit « G libre et f ∉ span G », soit « G libre et f = Σ c_j g_j » avec les c_j exacts. Chaque écriture annoncée est en outre revérifiée point par point (`verifier_somme`).

**Forme canonique projective exacte.** Pour w ∈ ℤ[i]^N non nul, on multiplie w par le conjugué de sa première coordonnée non nulle, puis on divise toutes les parties réelles et imaginaires par leur pgcd. Si u = c·w avec c ∈ ℚ(i)*, les deux résultats sont égaux, car c conj(c) = |c|² est un rationnel positif. La forme canonique est donc un invariant exact de la droite engendrée par w.

**Niveau 1.** f est proportionnelle à g si et seulement si leurs formes canoniques sont égales. Les 36 720 (ou 1 080) termes sont tous testés.

**Niveau 2, complet sans filtre.** On fixe p avec f_p ≠ 0 et on pose Q(g) = f_p·g − g_p·f. C'est une application ℤ[i]-linéaire de noyau exactement span(f). Si f = a g₁ + b g₂ avec a, b ≠ 0, on a a Q(g₁) + b Q(g₂) = 0. De plus Q(g_j) ≠ 0, sinon f serait proportionnelle à un terme. Les deux images sont donc proportionnelles et ont la même forme canonique. Réciproquement, si Q(g₁) = k Q(g₂), alors g₁ − k g₂ = α f avec α ≠ 0, puisque g₁ et g₂ ne sont pas proportionnels, et f appartient à span(g₁, g₂). Il suffit donc de regrouper tous les termes par forme canonique de Q(g). Chaque collision est ensuite confirmée par `representer`.

**Niveau 3.** Hypothèse : le niveau 2 a montré que f n'a aucune écriture à au plus 2 termes. Alors toute écriture f = a₁g₁ + a₂g₂ + a₃g₃ a ses trois termes libres et ses trois coefficients non nuls. On indexe les termes de 0 à |T| − 1 et on prend pour g₁ celui des trois qui a le plus petit indice. Pour chaque terme g₁ (indice a), on choisit p avec f_p ≠ 0 et q avec D = f_p g₁_q − f_q g₁_p ≠ 0. On définit

  Q_a(g)_x = det [[f_p, f_q, f_x], [g₁_p, g₁_q, g₁_x], [g_p, g_q, g_x]], pour x = 0, …, 2ⁿ − 1.

C'est une application ℤ[i]-linéaire, et son noyau est exactement span(f, g₁) : si Q_a(g) = 0, tous les mineurs 3 × 3 contenant les colonnes p et q s'annulent alors que D ≠ 0, donc la matrice est de rang 2. Pour une écriture, on obtient a₂ Q_a(g₂) + a₃ Q_a(g₃) = 0 avec Q_a(g₂), Q_a(g₃) non nuls, sinon on aurait une écriture à 2 termes ou deux termes proportionnels. Les deux images sont donc proportionnelles.

*Clé de regroupement.* On fixe deux formes linéaires entières λ et μ (aléatoires dans [−2³⁰, 2³⁰], graine 20261207). La clé d'un terme g d'indice supérieur à a est le point projectif exact (λ(Q_a g) : μ(Q_a g)). Il est mis sous forme canonique comme rationnel de Gauss réduit, avec un symbole à part pour l'infini. Deux images proportionnelles ont la même clé. Le calcul est rapide parce que λ(Q_a g) = g_p·Σλ_xA_x − g_q·Σλ_xB_x + D·λ(g) : les valeurs λ(g) sont calculées une seule fois, et g_p, g_q sont des unités ou 0.

*Jokers.* Si λ(Q_a g) = μ(Q_a g) = 0, on calcule Q_a(g) en entier.
- S'il est nul, g est dans span(f, g₁) et ne peut entrer dans aucune écriture avec g₁. C'est un « joker nul ».
- Sinon, le regroupement de cet indice a est refait avec les formes canoniques complètes, ce qui est exact. C'est un « repli ». Il n'y en a eu aucun.

*Tri exact de chaque paire (b, c) de même clé.*
1. On compare les formes canoniques complètes de Q_a(g_b) et Q_a(g_c). Si elles diffèrent, aucune écriture n'est possible.
2. Si elles sont égales, on pose h = Q_b[x₀] g_c − Q_c[x₀] g_b. Ce vecteur vérifie Q_a(h) = 0, donc h = α f + β g₁, et la règle de Cramer sur les colonnes p et q donne α D = h_p g₁_q − h_q g₁_p.
3. Si α = 0, c'est une relation linéaire entre les trois termes, ce qui exclut une écriture. Si α ≠ 0, f appartient à span(g₁, g_b, g_c). L'écriture est alors résolue et vérifiée par `representer`, avec une assertion de cohérence.

Toutes les écritures sont donc trouvées, et seules de vraies écritures sont rendues.

**Niveau 4 (E7).** Hypothèse : aucune écriture exacte à au plus 3 termes, établie dans la même exécution. On utilise la même construction avec la paire (g₁, g₂) des deux plus petits indices des quatre termes, des pivots (p, q, r) tels que D = det(f, g₁, g₂ ; p, q, r) ≠ 0, et

  Q_{a,b}(g)_x = det 4 × 4 sur les colonnes (p, q, r, x) = −g_p·d₁(x) + g_q·d₂(x) − g_r·d₃(x) + g_x·D (développement de Laplace).

Son noyau est span(f, g₁, g₂). Pour une écriture minimale, a₃ Q(g₃) + a₄ Q(g₄) = 0 avec des images non nulles, sinon il y aurait une écriture à au plus 3 termes ou les quatre termes seraient liés. Un joker nul vérifie g ∈ span(f, g₁, g₂) : ou bien f appartient à span(g₁, g₂, g), ce qui est exclu, ou bien g appartient à span(g₁, g₂), et l'ensemble est lié. Il est donc écarté à juste titre. Le tri exact se fait par α D = det[h; g₁; g₂] sur (p, q, r). Seuls les termes d'indice supérieur à celui de g₂ sont regardés, ce qui est légitime puisque g₁ et g₂ sont les deux plus petits indices de l'écriture. Effectif : 209 369 160 images.

**Remarque de cohérence.** Au niveau 3, sur 𝔽₂⁴, le nombre de paires candidates écartées comme relations vaut 8 690 400 pour chacune des trois cibles C₂⊗C₂, (1−δ)⊗(2−δ) et (1,2)⊗(1,2)⊗C₂. Sur 𝔽₂³, il vaut 65 520 pour Ψ et pour E7. C'est attendu : ce nombre ne dépend pas de la cible, car il compte les triplets de termes liés, chacun vu une fois depuis son plus petit indice.

## Contrôles positifs et contre-épreuves

Tous les contrôles sont lancés par `python3 -B controles.py …` et leurs sorties sont dans `sorties/controle-*.txt`. Une cible « plantée » est une somme de r termes tirés au hasard, avec des coefficients de Gauss non nuls dans [−3, 3] + i[−3, 3]. Une contre-épreuve « par force brute » énumère tous les ensembles de 1 à r termes et teste chacun avec `representer`. Elle ne garde que les écritures dont tous les coefficients sont non nuls, et elle s'arrête au premier niveau non vide, comme la recherche.

| Contrôle | Commande | Résultat | Temps |
|---|---|---|---|
| 𝔽₂², 60 termes : 5 cibles aléatoires et 12 cibles plantées (r = 1, 2, 3, 4, trois de chaque) | `controles.py petit` | Les ensembles d'écritures de la recherche et de la force brute sont **identiques dans les 17 cas**. Par exemple, au niveau 3, 22, 379, 391, 417 et 448 écritures concordent. **OK** | 51 s |
| 𝔽₂³, 1 080 termes : force brute sur les 582 660 paires, pour 1 cible aléatoire, 2 cibles plantées à 2 termes et 1 cible plantée à 1 terme | `controles.py paires3` | Résultats identiques : 0/0, 3/3, 1/1, et 182/182 écritures à 2 termes autour d'un terme planté. **OK** | 10 min 47 s |
| 𝔽₂³, sous-familles de 60 termes tirées au hasard, cible plantée à 4 termes, force brute jusqu'à r = 4 (environ 524 000 ensembles par cible), comparée à la recherche restreinte à la même sous-famille | `controles.py sous4 3` | Niveaux 1 à 3 vides des deux côtés. Niveau 4 : 1/1, 3/3 et 1/1 écritures, identiques. **OK.** C'est la contre-épreuve directe du niveau 4, jokers nuls compris. | 18 min 30 s |
| 𝔽₂⁴, cible plantée à 2 termes (graine 11) | `controles.py plante 4 2 11` | Ensemble planté retrouvé, ainsi que 2 autres écritures à 2 termes, toutes vérifiées. **OK** | 0,8 s |
| 𝔽₂⁴, cible plantée à 3 termes (graine 11) | `controles.py plante 4 3 11` | Ensemble planté retrouvé, parmi 3 écritures à 3 termes. On compte 8 690 403 candidats = 8 690 400 relations + 3 écritures. **OK** | 3 min 43 s |
| 𝔽₂⁴, cible plantée à 3 termes (graine 12) | `controles.py plante 4 3 12` | Ensemble planté retrouvé, seule écriture. **OK** | 3 min 57 s |
| 𝔽₂³, cible plantée à 3 termes (graine 11) | `controles.py plante 3 3 11` | Ensemble planté retrouvé, parmi 22 écritures. **OK** | 0,7 s |
| 𝔽₂³, cible plantée à 4 termes (graine 11) | `controles.py plante 3 4 11` | **Non concluant** : la somme plantée admet aussi une écriture à 3 termes, et le niveau 4 n'est donc pas lancé, comme prévu. | 0,6 s |
| 𝔽₂³, cible plantée à 4 termes (graine 12) | `controles.py plante 3 4 12` | Aucune écriture à au plus 3 termes. Au niveau 4, l'ensemble planté (292, 550, 716, 971) est retrouvé, parmi **187 écritures à 4 termes**, toutes résolues exactement. On compte 52 691 899 candidats = 52 691 712 relations + 187. **OK** | 2 min 49 s |

Le premier contrôle positif de E3 est E3 lui-même : la recherche retrouve les deux écritures connues. Le même programme, sans modification, ne trouve rien pour E2 et pour E4 à E7. Sur les 1 080 et 36 720 termes, le nombre de relations écartées est le même avec ou sans écriture plantée. Seules les vraies écritures s'y ajoutent. Les collisions de clés n'ont donc ni masqué ni inventé d'écriture.

## Limites

- Les minorations obtenues portent sur des fonctions fixées sur 𝔽₂³ et 𝔽₂⁴. Elles ne disent rien directement de R(3, 2) sur 𝔽₂⁶, ni de R(3, m). Les contractions de E9 transportent une écriture de C₃ ⊗ C₃ vers Ψ ou vers (1 − δ) ⊗ (2 − δ). Encore faut-il qu'une contraction (restriction affine puis somme partielle) envoie un terme sur un multiple d'un terme, ou sur zéro. Je ne l'ai pas vérifié ici, car ce n'était pas demandé. C'est l'hypothèse dont dépend tout passage de E4 et E5 à une borne sur R(3, 2).
- Le complexe seulement : la version réelle R_ℝ n'a pas été recherchée séparément. Une écriture réelle est un cas particulier d'écriture complexe, donc les minorations complexes la couvrent.
- Les contre-épreuves par force brute ne portent que sur 𝔽₂² et sur des sous-familles de 60 termes de 𝔽₂³. Sur les familles complètes, la complétude repose sur la preuve ci-dessus et sur les contrôles plantés, pas sur une énumération naïve de tous les ensembles, qui est hors de portée.
- Les temps mesurés ont été pris sur une machine partagée avec un autre calcul. Ce ne sont pas des temps de référence.

## Incident à signaler

Lors de l'arrêt de mon premier essai trop lent (`recherche.py C2xC2 3`, première version du tri des candidats), j'ai lancé `kill` sur tous les processus dont la ligne de commande contenait « multiprocessing ». Cette commande a aussi touché les 10 processus de travail d'un autre calcul du laboratoire, le processus 40001 `classification_c2c2.py 10`, lancé hors de mon mandat. Son pool a recréé des processus de travail, mais les tâches en cours dans les processus tués sont peut-être perdues, et ce calcul peut rester bloqué ou rendre un résultat incomplet. **Il faut contrôler ce calcul avant d'utiliser sa sortie, et le relancer s'il le faut.** Ce processus s'est terminé depuis. J'ignore s'il a fini normalement, et je n'ai pas lu ses sorties. Mes propres exécutions définitives ont toutes été lancées après cet incident et ne sont pas concernées. Pendant les exécutions définitives, j'ai partagé la machine avec ce calcul : les temps mur sont plus longs qu'ils ne le seraient sur une machine dédiée.
