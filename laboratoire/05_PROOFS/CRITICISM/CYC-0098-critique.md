# CYC-0098 · Critique

Contradicteur du cycle (`contradicteur-cyc98`, contexte neuf, modèle claude-opus-5-5), 16 décembre 2026.
- Lus : l'[énoncé figé](../../01_PROBLEM/cycle-0098/spec.md), la [démonstration](../DRAFTS/CYC-0098.md), lue ligne à ligne, et le [rapport d'expérience](../../07_EXPERIMENTS/CYC-0098/experience.md). Ni les notes de la direction ni la confrontation n'ont été ouvertes.
- Pièces consultées : les témoins et certificats cités, dans `07_EXPERIMENTS/CYC-0098/{A,B,C,redacteur,experience}/`, comme données. Aucun programme d'explorateur, du rédacteur ou de l'expérimentateur n'a été exécuté.
- Second cerveau : non interrogé, car le mandat limite les lectures à l'énoncé, à la démonstration et à leurs pièces.
- Programmes neufs, en Python standard (`python3 -I`) et en C, dans `07_EXPERIMENTS/CYC-0098/contradicteur/` (liste, empreintes et sorties à la fin). Aucune opération git, aucun téléchargement. Calcul cumulé : moins de 5 minutes.

## Questions et réponses

**La démonstration tient-elle ?** Oui. J'ai refait toutes les déductions : la réduction homogène, la monotonie, le déterminant, le témoin multilinéaire, les discriminants mixtes, la retenue de Lucas, Cayley–Hamilton, l'adjointe, le relèvement des pigeons et le morphisme par blocs. Aucun pas n'est faux. Les cas limites de la retenue (c = p^T − 1, m = p − 1, T ≥ 2) passent, en arithmétique et sur l'identité polynomiale. Les 36 formes de base du § 3.4 passent un second vérificateur, écrit sans lire celui du rédacteur. Aucune objection n'est bloquante.

**Le minorant par blocs dépend-il de la conjecture C3 ?** Non, plus depuis le § 3.4. Les valeurs D₃(10) ≥ 14, D₃(11) ≥ 16 et D₃(12..16) = 18 reposent sur 36 formes calculées, valables à N lignes pour 6 ≤ N ≤ 41, et non sur C3. Sans ces formes, il ne reste que D₃(n) ≥ 12 pour n ≥ 7. L'énoncé principal (iii) doit toutefois dire la borne N ≤ 41 et le recours au calcul (objection M2).

**Jusqu'où les résultats se transportent-ils ?** La frontière (i)-(ii) se transporte à toute matrice A de rang ≥ n + 1, à N > n + 1 lignes et à 𝔽_q. Dix tests hors du générateur le confirment. Elle **ne** se transporte **pas** aux variables booléennes : avec x² = x, le degré vaut 4 pour n = 2 sur 𝔽₂, 𝔽₃, 𝔽₅ et 𝔽₇, et 6 pour n = 3 sur 𝔽₅, bien que p > n. Enfin, la démonstration ignore D₂(7) = 10, que le rapport d'expérience établit et que j'ai revérifié (objection M1).

## Verdicts, énoncé par énoncé

Liste fermée : juste / juste après correction / non démontré / faux.

| Énoncé | Verdict | Hypothèses réellement utilisées, et à quelle étape | Contrôle |
|---|---|---|---|
| Lemme 0.1 (la caractéristique seule compte) | juste | Les coefficients de f sont dans le sous-corps premier, et le rang est invariant par extension. | Refait. |
| Prop. 0.2 (D = 2e, témoins ↔ λ) | juste | (1) I homogène, car s est de degré 2 : c'est l'identité **et** les variables libres qui le permettent ; (2) F[X, Y, t] intègre, pour simplifier par t ; (3) dualité de degré en degré. | Refait dans les deux sens. Le relèvement des formes ℓ en témoins **ordinaires** (non homogènes) les traverse de bout en bout (`releve.py`, ci-dessous). |
| Traduction des certificats de C (§ 0.3) | juste | Z₁₁^e − 1 = f₁₁·Σ Z₁₁^l. Seul ce sens sert aux majorants. | Refait. L'équivalence avec s^e ∈ I tient aussi : s ↦ Z₁₁ envoie I dans l'idéal de C. |
| Lemme 0.3 (a), (b), (c) | juste | Substitution de constantes ; sous-système. | Refait : (a) donne bien Z = diag(X′Y′, 1) et annule f_{iN} et f_{Nj}. |
| Th. 1.1 (déterminant) | juste | Cauchy–Binet sur le sous-bloc [n + 1] et les deux facteurs (rang ≤ n). Toute matrice de rang ≥ n + 1 s'y ramène. | Signe (−1)^{r_S(j)} refait sur le développement selon la première ligne. |
| Th. 1.2 (témoin multilinéaire) | juste | **Variables libres** : x_{ik}² rend un monôme non admissible, ce qui ne vaut pas modulo x² = x. Second membre δ_ij. n! inversible. N quelconque. | Refait. |
| Prop. 1.3.1 (dénominateurs) | juste | — | La forme est définie si et seulement si n! est inversible : trivial, puisque c_n = 1/n!. |
| Prop. 1.3.2 (rigidité) | juste, mais pour une forme particulière | Témoin porté par les monômes admissibles **diagonaux**, de valeur fonction de S seul, et p ≤ n. | Itération ζ(∅) = p!·Σ ζ(T) refaite. Voir le point 2 plus bas. |
| Prop. 1.3.3 (tous les témoins diagonaux) | juste | p ∤ N. Ne couvre donc jamais un trou, où p \| N. | (Σ ε_k)^p = p!·e_p(ε) = 0 et x^p − N^p = (x − N)·Q refaits. |
| Lemme 2.1 (discriminants mixtes) | juste | Identités dans ℤ[X, Y] ; (iii) est vraie dans R puisque Φ est polynomial en les entrées de B. | (i), (ii), (iii) refaits. L'identité combinée est testée numériquement aux cas limites (point 1 plus bas). |
| Th. 2.2 (retenue de Lucas) | juste | p premier (Lucas) ; 1 ≤ c < p^T ; \|A\| = c ≤ n ; \|[n] ∖ A\| < K. Valable pour tout N ≥ n + 1. | Lucas et la condition sur A sont contrôlés pour p ∈ {2, 3, 5, 7, 11} et p < N < 400 hors des trous : 1 918 cas, 0 échec. |
| Th. 2.3 (Cayley–Hamilton) | juste | **N = n + 1 exactement**, par e_k(W) = C(n + 1, k) s^k. | Somme alternée refaite : (−1)^{n+1} n. |
| Rem. 2.4, cor. 2.5, cor. 2.6 | juste | — | Écritures en base p refaites. |
| Lemme 3.1 (pigeons → R) | juste | Variables libres (x^A avec exposants > 1 admis) ; identité (terme s δ_ij). | Refait ; relèvement calculé sur 15 formes (ci-dessous). |
| Th. 3.2 (blocs) | juste | **Même N** dans les trois anneaux ; produit tensoriel **sur un corps** ; bigraduation. | Refait. La « mise en garde » du rédacteur est exacte. |
| § 3.4 (bases e₃(5, N) ≥ 4, 6 ≤ N ≤ 41) | juste | 36 formes calculées ; lemme 3.1. | Les 36 formes passent mon vérificateur par le support (0 échec, ℓ(r₁³) = 1). 8 d'entre elles, relevées en témoins ordinaires au degré 6, passent aussi (N = 7, 8, 10, 13, 17, 24, 32, 41). |
| Récurrence b_p, tables du § 3.6 | juste | Comme le th. 3.2. | Recalculées de façon indépendante : identiques pour p = 3 et p = 5, n ≤ 20. La formule de Glasby (i = a − 1 suffit) coïncide avec la définition de 𝒩_p pour p ≤ 7 et a, b < 30. |
| Th. 3.3 / énoncé (iii) | juste après correction | Ajouter la borne N ≤ 41 et le recours au calcul pour p = 3 ; le terme de Galesi est cité, non vérifié. | M2, m3. |
| Cor. 3.4 (D₃(7) = 12 ; D₃(12..16) = 18) | juste | Bases à N = 8 et N = 13..17 ; th. 1.2 pour e₃(2, N) ≥ 3 ; tête 6 et tête 9. | D₃(7) ≥ 12 est aussi obtenu sans les blocs : la forme `php_n7_m8_p3_e5`, relevée, donne un témoin ordinaire au degré 10 (support 116 180, 358 356 couples, 0 échec, L(1) = 2). |
| Table du § 4 (n ≤ 6) | juste | Pièces citées présentes, sauf celles marquées « régénérables » (m6). | Témoins de C relevés et vérifiés pour (p, n) = (2, 3), (2, 4), (3, 5) et (3, 6). |
| Prop. 5.1 (adjointe) | juste | N = n + 1 (adj d'un rang ≤ N − 2) ; p \| N pour la suite. | adj(sI − xy) = s^{N−2}((s − yx)I + xy) refait. |
| Prop. 5.2 | juste | m ≥ 2 ; \|A\| = p^T ≤ n. | Binomiaux : C(N, p^T) ≡ m et C(N − s, p^T) ≡ m − 1, contrôlés sur (3, 6), (3, 18), (5, 10), (5, 15), (3, 54). |
| Prop. 5.3 | juste après correction | Combinaisons **linéaires** à coefficients constants. | Lire « s^K·z_∅ = 0 » au lieu de « z_∅ = 0 » (m4). |
| § 7 (question 4) | juste | Bases à N = 2n ≤ 32. | Recoupé par les tests C3 du tableau des tests plus bas. |
| § 8, C-559 pour d = 2 | juste | Réduction par changement de base constant ; témoin × Π[a_k ≤ ρ] ; sous-bloc I_{r+1}. | Dix tests hors du générateur, tous conformes. |

## Les points sensibles du mandat

### 1. Discriminants mixtes et retenue de Lucas

- **Binomiaux.** Pour N = m·p^T + c, avec 1 ≤ c < p^T : C(N, c) ≡ 1, et C(N − s, c) ≡ 0 pour 1 ≤ s ≤ c. Contrôlé dans 1 918 cas, avec \|[n] ∖ A\| = K − 1 < K et c ≤ n − 1. Pour les cas demandés :

  | (p, n) | N | K | c | C(N − s, c) mod p, s = 0..c |
  |---|---|---|---|---|
  | (2, 6) | 7 = 4 + 3 | 4 | 3 | 1, 0, 0, 0 |
  | (3, 7) | 8 = 2·3 + 2 (m = p − 1) | 6 | 2 | 1, 0, 0 |
  | (3, 16) | 17 = 9 + 8 (c = p^T − 1, T = 2) | 9 | 8 | 1, 0, …, 0 |
  | (2, 14) | 15 = 8 + 7 (c = p^T − 1, T = 3) | 8 | 7 | 1, 0, …, 0 |

- **Les relations sont dans l'idéal au bon degré.** P_{S,j} = Φ_{S,j}(XY) − Φ_{S,j}(sI) est dans l'idéal engendré par les entrées de XY − sI, car Φ_{S,j} est un polynôme en les entrées de B. Elle est homogène de degré 2(\|S\| + j) = 2K.
- **La combinaison donne −1.** `lucas_num.py` calcule Φ **par sa définition**, comme coefficient de Π t_a par inclusion–exclusion sur {0, 1}^S. Il évalue E = Σ_{S⊆A} (−1)^{\|S\|} P_{S,K−\|S\|} en un point aléatoire, modulo 2⁶¹ − 1, et le compare à −Σ_S (−1)^{\|S\|} C(N − \|S\|, c) s^{K−\|S\|} d_S.
  - L'égalité tient pour (2, 2), (2, 6), (3, 7), (5, 7), (2, 14) et (3, 16).
  - Réduits modulo p, les coefficients sont (1, 0, …, 0) : E ≡ −s^K, donc E = −1 après déshomogénéisation.
  - Le contrôle négatif, qui remplace C(N − \|S\|, c) par C(N − \|S\|, c − 1), est rejeté.
- **L'ensemble A existe.** Pour N = n + 1, c ≤ N − p^T ≤ n − 1. Pour N quelconque, a = min(c, n) convient : si a = n, [n] ∖ A est vide et \|S\| ≤ n < c garde la nullité.

Le théorème 2.2 tient pour tout N ≥ n + 1, sans autre hypothèse que p premier et c ≥ 1.

### 2. Le témoin pour p > n

- **Licite exactement quand n! est inversible :** oui, et c'est trivial : c_s = (n − s)!/n!, et c_n = 1/n!.
- **Le sens « seulement si » de la frontière**, c'est-à-dire « p ≤ n entraîne qu'aucun témoin d'aucune forme n'existe au degré 2n », se démontre par trois voies :
  - hors des trous, par le **théorème 2.2**, qui donne un certificat de degré 2·tête ≤ 2n ; c'est une preuve pour tous les témoins ;
  - aux trous n + 1 = m·p^T, il n'est démontré que pour une **forme particulière** : les témoins portés par les monômes admissibles diagonaux et symétriques en S (prop. 1.3.2). La prop. 1.3.3, qui traite tous les témoins diagonaux, exige p ∤ N et ne s'applique donc jamais à un trou ;
  - aux trois trous calculés (2, 3), (3, 5) et (2, 7), par des certificats.

  L'énoncé (i), « aucun témoin de sa forme », est exact, mais « sa forme » doit être définie (m1).

### 3. Le minorant par blocs et C3

Le morphisme Ψ exige bien le même N (th. 3.2). Le rédacteur l'a vu (« mise en garde ») et a fourni des bases **à N lignes** (§ 3.4). L'écart signalé par l'expérimentateur, qui visait la récurrence de C, ne touche donc pas la démonstration, à condition que les 36 formes soient justes. Je les ai revérifiées. Dépendances exactes :

| Valeur | Sans C3 et sans les 36 formes | Avec les 36 formes (6 ≤ N ≤ 41), sans C3 |
|---|---|---|
| D₃(5) = 8, D₃(6) = 10 | tient : témoins directs au degré 6 et 8 (A, B, C), certificats | tient |
| D₃(7) = 12 | tient : témoin I₁₀ de A (e₃(5, 8) ≥ e₃(5, 10) ≥ 4, lemme 0.3 (c)), puis blocs 5 + 2 ; ou la forme `php_n7_m8_p3_e5`, relevée | tient |
| D₃(8), D₃(9) ≥ 12 | tient, par le lemme 0.3 (a) | tient |
| D₃(10) ≥ 14, D₃(11) ≥ 16 | **ne tient pas** : seulement ≥ 12 | tient (blocs 5 + 5 et 5 + 6) |
| D₃(12..16) = 18 | **ne tient pas** : seulement ∈ [12, 18] | tient (blocs 7 + 5 à N = 13..17) |
| D₃(n) ≥ 18 pour 17 ≤ n ≤ 30 | ne tient pas | tient |
| D₃(n) ≥ 18 pour n ≥ 31 | tient, par le terme de Galesi seul (2⌈(n + 2)/4⌉ ≥ 18), qui est cité | tient aussi par les blocs pour n ≤ 40 ; au-delà, Galesi seul |
| § 7 : D(I₁₀) = 8 (n = 5) | tient : témoin I₁₀ de A | tient |
| § 7 : D(I_{2n}) = D₃(n) pour n = 6, 7 et 12..16 | ne tient pas | tient (N = 12, 14, 24..32) |
| D₂(7) ≥ 10 | tient : forme de C à N = 8, relevée | sans objet |

Aucune valeur que la démonstration déclare démontrée ne dépend de C3. Les valeurs D₂(11..14) = 16, qui en dépendraient, n'y figurent pas.

### 4. La reformulation homogène

- **Certificat → s^e ∈ I.** Homogénéisation en t, puis séparation des parties paire et impaire. L'injectivité de s ↦ t² justifie le passage à F[X, Y, s]. Le cas D impair est bien traité.
- **s^e ∈ I → certificat.** On fait s = 1. Le degré de G·f est 2e.
- **Témoins dans les deux sens.** L(μ) = λ(μ·s^{e′ − deg μ/2}) en degré pair et 0 en degré impair ; réciproquement, λ(μ s^c) = L(μ). Les deux sens sont refaits.
- **Contrôle de bout en bout.** `releve.py` part d'une forme ℓ sur les pigeons, construit le témoin **ordinaire** L(x^A y^{Aᵀ}) = ℓ(δ^A r₁^{d − \|A\|}), et le vérifie sur l'énoncé figé (f_ij = Σ x y − δ_ij) par le support.
  - 14 formes passent, et la forme (p, n, N) = (3, 7, 8) au degré 10.
  - Les supports coïncident avec ceux de l'expérimentateur, qui a suivi un autre chemin : 24 pour (2, 3), 571 pour (3, 5), 7 494 pour (3, 6) et 12 168 pour (2, 7).
  - Une forme altérée donne 3 échecs.

### 5. La table n ≤ 6 et D₂(7)

- Les pièces citées au § 4 sont présentes, à deux réserves près (m6).
- J'ai vérifié de ma main les minorants des trois cases en gras, par les formes de C relevées, et le majorant de D₂(7) ≤ 10.
- La démonstration figée écrit D₂(7) ∈ [10, 16] (§ 5.1, § 5.3, § 8). Or le rapport d'expérience établit **D₂(7) = 10**. Mon vérificateur C indépendant (`vcert_ctr.c`) accepte le certificat déposé `experience/d27/cert_n7_e5.std.gz` :
  - 5 588 143 termes, 16 909 474 monômes produits ;
  - somme égale à 1, deg g ≤ 8 ;
  - empreinte b73f7b0a…54759fe5134, identique à celle de l'expérimentateur ;
  - deux contrôles négatifs rejetés.

  Le témoin `C/temoins/php_n7_p2_e4.txt`, relevé, passe au degré 8. Voir M1.

### 6. La portée

**Tests hors du générateur** (`ns_ctrl.py` : solveur neuf, système ordinaire, élimination creuse modulo p, restreint au poids intérieur nul, ce qui est licite). Le solveur retrouve D₂(2) = 4, D₃(2) = 6, D₂(3) = 6 et D₃(3) = 6. A est tirée au hasard sous la forme P·diag(I_r, 0)·Q, avec P et Q inversibles ; les graines sont dans les journaux.

| Système | Ce que prédit la démonstration | Calculé |
|---|---|---|
| 𝔽₃, n = 3, A 4 × 4 inversible, dense (graine 1) | 6 | **6** (rien au degré 4) |
| 𝔽₂, n = 3, A 4 × 4 inversible (graine 2) | 6 | **6** |
| 𝔽₅, n = 3, A 4 × 4 inversible (graine 11) | 8 | **8** (rien au degré 6) |
| 𝔽₃, n = 2, A 4 × 4 de rang 3 (graine 3) | 6 (C-559, sens « seulement si ») | **6** |
| 𝔽₅, n = 2, A 4 × 4 de rang 3 (graine 4) | 6 | **6** |
| 𝔽₂, n = 2, A 4 × 4 de rang 3 (graine 5) | 4 | **4** |
| 𝔽₃, n = 3, A 5 × 5 de rang 4 (graine 7) | 6 | **6** |
| 𝔽₅, n = 3, A 5 × 5 de rang 4 (graine 12) | 8 | **8** |
| 𝔽₂, n = 3, A 5 × 5 de rang 4 (graine 6) | dans [4, 6] : le minorant 6 de D₂(3) n'est **pas** transporté par la démonstration | **6** |
| 𝔽₂, n = 3, A 5 × 5 inversible (graine 13 ; C3 avec A ≠ I) | ≤ 6 | **6** |
| **Booléen** (x² = x, y² = y), n = 2, N = 3, sur 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇ | sans objet. Libre : 4, 6, 6, 6 | **4, 4, 4, 4** |
| **Booléen**, n = 3, N = 4, sur 𝔽₂, 𝔽₃, 𝔽₅ | sans objet. Libre : 6, 6, 8 | **5, 6, 6** |

Lecture :
- La frontière se transporte à toute A de rang ≥ n + 1 et à N > n + 1. C'est démontré au § 8 et confirmé ici, sur dix cas.
- 𝔽_q non premier : le lemme 0.1 suffit quand A est à coefficients dans 𝔽_p ; sinon, le changement de base constant s'applique. L'expérimentateur l'a contrôlé sur 𝔽₄ et 𝔽₉.
- **Avec les axiomes booléens, le degré chute même pour p > n.** La frontière (i) est donc propre aux variables libres. Elle tient à deux étapes :
  - le théorème 1.2, où x_{ik}² sort du support ;
  - la proposition 0.2, où le système est homogène. Les axiomes x² − x ne sont pas homogènes : le degré booléen peut être impair (5 sur 𝔽₂ pour n = 3).

## Objections

### Bloquantes

Aucune. Je n'ai trouvé ni énoncé faux ni preuve qui ne tienne pas.

### Majeures

**M1. D₂(7) = 10 n'est pas intégré, et quatre passages sont devenus inexacts.**
- *Références :*
  - Questions et réponses, première réponse : « la chute y est seulement calculée, pour (p, n) = (2, 3) et (3, 5) » ;
  - § 2, alinéa qui suit le corollaire 2.6 : « La chute y est calculée pour N = 4 (p = 2) et N = 6 (p = 3) seulement » ;
  - § 5.1, tableau : (2, 7), [10, 16] ;
  - § 5.3, dernier alinéa : « Le plus petit cas qui départagerait est (p, n) = (2, 7) » ;
  - § 8, Ouvert 1 : « Le plus petit cas non calculé est D₂(7) ∈ [10, 16] ».
- *Fait :* D₂(7) = 10. Le certificat de degré 10 est vérifié deux fois sans le groupe, par l'expérimentateur et par moi. Le témoin au degré 8 est vérifié par l'expérimentateur et, après relèvement, par moi.
- *Conséquences à écrire :*
  - C1 tient en un troisième trou, le premier avec T = 3 ;
  - C2 et la loi F y sont confirmées (e₂(7) = 5) ;
  - par le lemme 0.3 (a), **D₂(n) ≥ 10 pour tout n ≥ 7**, ce qui améliore (iii) pour p = 2 ;
  - le plus petit trou non résolu devient (p, n) = (3, 8), avec D₃(8) ∈ [12, 18].
- *Correctif :* une nouvelle version qui cite `experience/d27/cert_n7_e5.std.gz` (empreinte b73f7b0a…) et `C/temoins/php_n7_p2_e4.txt`, et qui met à jour les cinq passages.

**M2. L'énoncé principal (iii) ne dit ni la borne N ≤ 41 des bases ni qu'elles sont calculées.**
- *Références :* Théorème principal (iii), « calculé ici pour p = 3 jusqu'à n = 40 ; sans base calculée, il vaut min(p, n + 1) » ; § 3.4, récurrence de b_p ; Th. 3.3 ; Cor. 3.4.
- *Le problème :* la récurrence s'écrit sans N. Un lecteur qui la prolonge obtient b₃(n) = 9 pour tout n ≥ 12, alors que la base e₃(5, N) ≥ 4 n'est établie que pour N ≤ 41. Pour n ≥ 41, ce minorant prolongé ne résulterait donc pas de la preuve. Aucune valeur n'est fausse pour autant : dès n ≥ 31, le terme de Galesi donne déjà 18.
- *Autre lacune :* les minorants 2b₃(n) > 12 et les « valeurs nouvelles » du corollaire 3.4 et du § 7 sont des résultats **assistés par ordinateur**, qui reposent sur 36 formes calculées. L'énoncé principal ne le dit pas.
- *Correctif :*
  - écrire dans (iii) : « pour p = 3 et p − 1 ≤ n ≤ 40, b₃ est donné par la récurrence du § 3.4, dont la base e₃(5, N) ≥ 4 (6 ≤ N ≤ 41) est calculée et vérifiée par deux vérificateurs indépendants ; pour n ≥ 41, b₃(n) = 3 » ;
  - ajouter que D₃(n) ≥ 18 pour tout n ≥ 12, par les blocs jusqu'à n = 40 et par Galesi dès n ≥ 31 ;
  - joindre le tableau de dépendances du point 3 ci-dessus.

### Mineures

- **m1. « aucun témoin de sa forme ».** *Référence :* énoncé (i). « Sa forme » doit être définie : témoin porté par les monômes admissibles diagonaux, de valeur fonction de S seul (prop. 1.3.2). Ajouter que, aux trous, aucun résultat ne couvre les témoins diagonaux non symétriques. La prop. 1.3.3 exige p ∤ N, et le contrôle de A ne porte que sur trois points.
- **m2. La frontière ne vaut pas en booléen.** *Référence :* § 8, Portée, et premier encadré « Questions et réponses ». Ajouter la remarque, avec mes valeurs : avec x² = x, D = 4 pour n = 2 sur 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇, et D = 6 < 8 pour n = 3 sur 𝔽₅. Rien de (i) ne s'y transporte. Le minorant de Galesi, lui, s'y applique.
- **m3. Le minorant de Galesi est cité sans son énoncé.** *Références :* (iii), th. 3.3, § 3.6 (p = 5, n = 19 et 20), § 3.5 « Écart ». Recopier l'énoncé du théorème 3.5 avec son paramétrage : qui est r, quelle taille de matrice, s'il vaut pour N > n + 1, et le degré du calcul polynomial comparé au degré g·f. C'est le seul minorant actif de (iii) pour p = 5 à partir de n = 19, et pour p = 3 à partir de n = 41.
- **m4. Prop. 5.3.** « aucune combinaison … ne donne z_∅ = 0 » : il faut lire s^K·z_∅ = 0, et préciser « combinaison linéaire, sans produit de relations ».
- **m5. Lemme 3.1.** « s'annule sur (r_i − r_1)·S_N en degré e − 1 » : écrire (r_i − r₁)·(S_N)_{e−2}.
- **m6. Pièces absentes du dossier.**
  - `A/sorties/B_p3_n6` et `B_p5_n7` (§ 2.2) ne sont déposées que comme « régénérables ». L'expérimentateur les a régénérées avec son propre `lucas.py` et vérifiées.
  - `B/temoins/multi_n2_p5` et `multi_n2_p7` n'existent pas : la case n = 2 sur 𝔽₅ et 𝔽₇ ne repose que sur la pièce de A et sur le théorème 1.2.

  Le dire au § 4.
- **m7. Bibliographie.** `verifier_bibliographie.py` signale trois citations sans ligne : Sombra 1996, Glasby 2016 et Kummer 1852. Le livrable n'est pas fini tant qu'elles manquent. Les lignes sont à ajouter par la direction.

## Hypothèse → étape où elle sert → ce qui se transporte

| Hypothèse | Étapes où elle sert | Ce qui se transporte |
|---|---|---|
| Second membre identité, I_{n+1} | Th. 1.1 (sous-bloc de rang plein) ; th. 1.2 (δ_ij) ; lemme 2.1 (ii) et th. 2.2 (B = sI) ; th. 2.3 ; lemme 3.1 (s δ_ij) ; th. 3.2 | Toute A de rang ≥ n + 1, par changement de base constant puis sous-bloc (majorants) ou indicatrice Π[a_k ≤ ρ] (témoin). Dix tests conformes. Le th. 3.2 se transporte formellement à XY = sT, mais ses bases seraient à recalculer. |
| Variables libres, sans x² = x | Prop. 0.2 (homogénéité) ; th. 1.2 (x² non admissible) ; lemme 3.1 (exposants > 1) | **Ne se transporte pas** : le degré booléen vaut 4 pour n = 2 sur 𝔽₂ à 𝔽₇, et 6 pour n = 3 sur 𝔽₅. Seul le majorant (th. 1.1, 2.2) reste valable. |
| Deux facteurs (d = 2) | Cauchy–Binet (th. 1.1) ; e_k(XY) = e_k(YX) (lemme 2.1) ; Cayley–Hamilton ; adjointe | Rien pour d ≥ 3 (le § 8 le dit). |
| N = n + 1 | Th. 2.3 (e_k(W) = C(n + 1, k) s^k) ; prop. 5.1 (rang ≤ N − 2) ; prop. 5.2 et 5.3 (forme de N) | Th. 1.1, 1.2 et 2.2 valent pour tout N ≥ n + 1. Les majorants se transportent par le lemme 0.3 (c). Les minorants par blocs valent pour p = 3 jusqu'à N = 41 seulement, et C3 reste ouverte. |
| Même N dans les blocs | Th. 3.2 | Il faut des bases à N lignes : les 36 formes (N ≤ 41) ou les témoins indépendants de N (th. 1.2). |
| Corps de caractéristique p, p premier | Lemme 0.1 ; Lucas (th. 2.2) ; p! = 0 (prop. 1.3) ; produit tensoriel sur un corps (th. 3.2) | 𝔽_q non premier : oui (lemme 0.1 ; changement de base pour A hors de 𝔽_p). Sur ℤ/p^k ou sur un anneau, les minorants (dualité, th. 3.2) ne se transportent pas. |
| p ≤ n, n + 1 hors des trous | Th. 2.2 | Aux trous, seulement (2, 3), (3, 5) et (2, 7), par calcul. C1 reste ouverte. |
| Pièces calculées (36 formes ; certificats en gras ; D₂(7)) | § 3.4, cor. 3.4, § 7 ; table du § 4 | Vérifiées par au moins deux vérificateurs indépendants, dont les miens pour les formes, les relèvements et D₂(7). |
| Théorème 3.5 de Galesi 2023 (cité) | Terme 2⌈(n + 2)/4⌉ de (iii) | Vaut, selon la démonstration, avec ou sans axiomes booléens. Non revérifié ici (m3). |

## Pièces du contradicteur

Dossier `laboratoire/07_EXPERIMENTS/CYC-0098/contradicteur/`. Les commandes se lancent depuis ce dossier. Les empreintes SHA-256 complètes sont dans `journaux/outils.sha256`.

| Outil (empreinte, 16 car.) | Rôle | Journal |
|---|---|---|
| `ctrl_php.py` (60bb3559c3d5c15a) | Contrôle par le support d'une forme ℓ du lemme 3.1 (ℓ(μ(r_i − r₁)) = 0, ℓ(r₁^d) ≠ 0) | `ctrl_php_n5_p3.txt` (36 formes, 0 échec), `ctrl_php_autres.txt` (6 formes) ; contrôle négatif : 3 échecs |
| `releve.py` (aadf133ae4ac77cc) | Relève ℓ en témoin du système ordinaire et le vérifie | `releve.txt` (14 formes, plus 1 contrôle négatif), `releve_n7_m8.txt` |
| `bornes_ctrl.py` (17feb1f580d46816) | 𝒩_p, b_p, têtes, tables du § 3.6, Lucas (1 918 cas), prop. 5.2, Glasby, loi F dans les bornes (n < 120, 0 violation) | `bornes_ctrl.txt` |
| `lucas_num.py` (6ae6ccf9cd337856) | Identité polynomiale du th. 2.2, Φ par sa définition, modulo 2⁶¹ − 1 | `lucas_num.txt` (6 cas, plus 1 contrôle négatif) |
| `ns_ctrl.py` (5763247b917de669) | Solveur du degré pour XY = A, libre ou booléen | `ns_hors_generateur.txt`, `ns_rang.txt`, `ns_F5_n3_A.txt`, `ns_booleen.txt`, `ns_booleen_n3.txt` |
| `vcert_ctr.c` (3578236536b8bf3b) | Vérifie un certificat ordinaire mod p | `vcert_d27.txt` (D₂(7) ≤ 10 vérifié, 8,5 s, 0,85 Go ; 2 contrôles négatifs) |

**Limites de ces contrôles.** `ns_ctrl.py` n'exporte ni certificat ni témoin : ses verdicts « aucun certificat » reposent sur l'élimination, validée sur quatre valeurs connues. Les tests de portée portent sur n ≤ 3 seulement.

**Portée de cette critique.** Elle porte sur le sous-problème algébrique du cycle, le degré du Nullstellensatz de XY = I_{n+1} à variables libres. Rien ici ne touche P contre NP au-delà de cet énoncé.
