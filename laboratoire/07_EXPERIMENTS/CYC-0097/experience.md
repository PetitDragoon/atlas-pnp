# CYC-0097 · Expérience

Statut : rapport de l'expérimentateur du cycle, rédigé le 15 décembre 2026 dans un contexte neuf (modèle claude-opus-5-5). Ont été lus : l'énoncé figé, la confrontation et les rapports A, B et C, pour leurs valeurs annoncées seulement. Aucun programme des explorateurs n'a été lu, importé ni exécuté. Les programmes sont neufs, écrits en Python 3 standard (`python3 -I -B`) et en C (`cc -O2`). Ils se trouvent dans `laboratoire/07_EXPERIMENTS/CYC-0097/experience/`, avec une sortie `sortie_*.txt` par expérience et les journaux du calcul en C dans `journaux/`. Toute l'arithmétique est exacte : tables finies, entiers et `Fraction`.

## Questions et réponses

**Une valeur annoncée tombe-t-elle ?** Non, aucune valeur scientifique annoncée n'est contredite. Les six tables témoins se retrouvent à l'identique : max |D(z)|, ν, β, erreurs de décision et de restitution pour q = 1, 2, 3. Se retrouvent aussi « Fano contre triples », l'exemple où l'adaptativité aide la restitution, les comptes de non-détermination et les 3, 16 et 100 semi-anneaux. Un seul compte annoncé n'est pas retrouvé : les « environ 8n » portes de la récurrence de A. Écrite telle quelle, cette récurrence coûte 10n − 5 portes binaires. Le compte 7n − 5 est retrouvé par un circuit écrit ici. C'est un compte de portes, sans effet sur un énoncé.

**Le test décisif : max |D(z)| vaut-il 2 dans 𝒫(ℤ₄) pour n = 3, alors que ν = 3 ?** Oui. L'énumération porte sur les 16⁶ = 16 777 216 points, sans réduction. Elle a été faite deux fois, en C et par le module Python générique, avec le même histogramme : 21 600 points ont |D| = 2 et aucun n'a |D| = 3. ν(𝒫(ℤ₄)) = 3, et ses deux seules familles de taille 3 sont ({0}, {2}, {1,3}) et ({1}, {3}, {0,2}). Une réduction par symétries, justifiée plus bas, étend le constat à n = 4.

**Que donnent les autres 𝒫(ℤ_m) ?** ν n'est pas atteint pour m = 4, 5 et 7, alors qu'il l'est pour m = 6 dès n = 2.

| m | ν | max \|D\| | portée de l'énumération |
|---|---|---|---|
| 4 | 3 | 2 | n = 2 et 3 exhaustifs ; n = 4 réduit |
| 5 | 3 | 2 | n = 2 et 3 exhaustifs (2³⁰ points) ; n = 4 réduit |
| 6 | 4 | 4 | n = 2 et 3 exhaustifs (64⁶ ≈ 6,9·10¹⁰ points) |
| 7 | 4 | 2 | n = 2 exhaustif ; n = 3 réduit |

Sur les familles de singletons, ν coïncide avec la plus grande partie de ℤ_m sans solution de x + y = 2w avec x ≠ y, pour m = 3 à 7 : 2, 2, 2, 4 et 3. Dans 𝒫(ℤ₇), le maximum observé (2) est même inférieur à cette taille sur les singletons (3).

## Conventions communes

- Un point est z = (Z_{1,0}, Z_{1,1}, …, Z_{n,0}, Z_{n,1}). L'indice a = (a₁, …, a_n) est numéroté dans l'ordre lexicographique.
- H se calcule par la définition brute : somme sur les couples ordonnés a ≠ b. On a D(z) = {a : H ⊕ u_a² ≠ H}.
- Les semi-anneaux sont construits depuis leur définition : ensembles, plats affines, couples (a, b) pour a + bε. Leurs tables sont ensuite contrôlées par `verifier_axiomes` (idempotence, neutres, 0 absorbant, commutativité, associativité, distributivité) dans `commun.py`.
- **Jeux** (`jeux.py`). Les entrées sont f ≡ 0 et les N fonctions δ_a. Un arbre déterministe adaptatif à au plus q évaluations est représenté par l'ensemble des entrées où il répond juste. L'arrêt anticipé et la réponse sans évaluation sont compris.
  - Tous ces ensembles réalisables sont énumérés par récursion sur la classe des entrées encore compatibles et sur le budget restant, en ne gardant que les ensembles maximaux.
  - Le jeu matriciel « entrée contre arbre » est résolu exactement par un simplexe en `Fraction` (règle de Bland).
  - Chaque solution est contrôlée par son certificat : loi de l'algorithme, loi adverse et égalité des deux valeurs.
  - κ_q se calcule par le même simplexe, sur des lois **quelconques** de réunions d'au plus q ensembles D(z). La valeur passe par l'empilement fractionnaire, avec un certificat primal et dual.
  - La version non adaptative fixe q points d'avance et répond selon la classe commune.

## E1 · Indices distingués

Commande : `python3 -I -B e1_indices.py > sortie_e1.txt` (1,2 s). Énumération de **tous** les points pour n = 1, 2 et 3, soit jusqu'à 8⁶ = 262 144 points pour 𝒫(ℤ₃). ν et β se calculent par recherche exhaustive : les deux propriétés sont héréditaires.

| S | ν | β | ⌊log₂\|S\|⌋ | max \|D\| pour n = 1, 2, 3 | annoncé |
|---|---|---|---|---|---|
| 𝔹 | 1 | 1 | 1 | 1, 1, 1 | 1, 1 (n = 1, 2) |
| C₃ | 1 | 1 | 1 | 1, 1, 1 | 1, 1 |
| 𝔹² | 2 | 2 | 2 | 2, 2, 2 | 2, 2 |
| Λ | 1 | 2 | 2 | 1, 1, 1 | 1, 1 |
| Π₃ | 2 | 2 | 2 | 2, 2, 2 | 2, 2 |
| 𝒫(ℤ₃) | 2 | 3 | 3 | 2, 2, 2 | 2, 2 |

- **Irrédondance.** En chaque point, on a contrôlé que u_a n'est pas sous ⊕_{b≠a} u_b pour a ∈ D(z), la somme portant sur **tous** les b ≠ a. Aucune violation n'apparaît.
- **Histogrammes.** Ils sont dans la sortie. Pour 𝒫(ℤ₃) à n = 3, on compte 256 808 points avec |D| = 0, 4 040 avec |D| = 1 et 1 296 avec |D| = 2. Le programme C de E2 donne le même histogramme.
- **Π₃.** β(Π₃) = 2 au sens de l'irrédondance ; la « largeur » 3 de C est celle des antichaînes. La chaîne max |D| ≤ ν ≤ β ≤ ⌊log₂|S|⌋ tient dans les six cas.
- **Verdict : confirmé**, exhaustif pour n ≤ 3.

## E2 · 𝒫(ℤ₄) et 𝒫(ℤ_m), m = 3 à 7

**Commandes et durées.**
- `python3 -I -B e2_nu.py > sortie_e2_nu.txt` (0,2 s) : ν, ses familles maximales, β, ν sur les singletons et la plus grande partie sans progression de trois termes.
- `python3 -I -B e2_nu_controle.py` (9,5 s) : contrôle de ν par force brute, sans élagage.
- `sh e2_lancer.sh`, puis `python3 -I -B e2_synthese.py > sortie_e2.txt` : programme C `e2_pzm.c`, binaire dans `bin/`.
- `python3 -I -B e2_controle_python.py` (68 s) : recoupement de 𝒫(ℤ₄), n = 3, par le module Python.

**Réduction (mode « réd. » seulement).** |D(z)| ne change pas sous trois opérations :
- l'échange des rails d'une coordonnée, qui translate D(z) ;
- une permutation des coordonnées ;
- la translation des deux rails d'une coordonnée i par un même t_i. On a alors u_a ↦ u_a + T, H ↦ H + 2T et u_a² ↦ u_a² + 2T, avec T = Σ t_i, et x ↦ x + 2T est une bijection qui respecte l'inclusion.

On énumère donc une paire canonique par orbite des deux dernières opérations par coordonnée (40 paires pour m = 4, 108 pour m = 5, 362 pour m = 6, 1 182 pour m = 7), puis les multi-ensembles de n paires. Partout où les deux modes ont tourné (m = 4, 5 et 6, n = 3), la réduction redonne le maximum exhaustif.

**ν(𝒫(ℤ_m)) et familles de taille maximale.** Le contrôle sans élagage confirme qu'il n'existe aucune famille de taille ν + 1 pour m = 3 à 6.

| m | ν | familles de taille ν | β | ν sur les singletons | plus grande partie de ℤ_m sans x + y = 2w (x ≠ y) |
|---|---|---|---|---|---|
| 3 | 2 | 6 | 3 | 2 | 2 |
| 4 | 3 | 2 : ({0},{2},{1,3}), ({1},{0,2},{3}) | 4 | 2 | 2 |
| 5 | 3 | 5 | 5 | 2 | 2 |
| 6 | 4 | 6, dont ({0},{1},{3},{4}) | 6 | 4 | 4 |
| 7 | 4 | 7, dont ({0},{3,4},{2,5},{1,6}) | 7 | 3 | 3 |

- β vaut m. La valeur est calculée pour m ≤ 5. Pour m = 6 et 7, on a seulement l'argument : chaque membre d'une famille irrédondante a un point hors des autres, et les singletons atteignent m.
- Sur les familles de singletons, ν égale la taille de la plus grande partie de ℤ_m sans progression de trois termes au sens de ℤ_m, pour les cinq valeurs de m.

**Maximum de |D(z)|.** Le maximum de ν n'est atteint que pour m = 6.

| S | n | énumération | points ou représentants | max \|D\| | ν |
|---|---|---|---|---|---|
| 𝒫(ℤ₄) | 2 | exhaustive | 65 536 | **2** | 3 |
| 𝒫(ℤ₄) | 3 | **exhaustive** (C et Python) | 16 777 216 | **2** | 3 |
| 𝒫(ℤ₄) | 4 | réduite | 123 410 | 2 | 3 |
| 𝒫(ℤ₅) | 2 | exhaustive | 1 048 576 | 2 | 3 |
| 𝒫(ℤ₅) | 3 | exhaustive | 1 073 741 824 | 2 | 3 |
| 𝒫(ℤ₅) | 4 | réduite | 5 989 005 | 2 | 3 |
| 𝒫(ℤ₆) | 2 | exhaustive | 16 777 216 | **4** | 4 |
| 𝒫(ℤ₆) | 3 | exhaustive | 68 719 476 736 | 4 | 4 |
| 𝒫(ℤ₇) | 2 | exhaustive | 268 435 456 | 2 | 4 |
| 𝒫(ℤ₇) | 3 | réduite | 275 932 384 | 2 | 4 |

- **𝒫(ℤ₄), n = 3.** L'histogramme exhaustif compte 16 720 936 points avec |D| = 0, 34 680 avec |D| = 1 et 21 600 avec |D| = 2. Il est identique en C et en Python. Le maximum 2 est atteint par exemple en ({1}, {0}, {0}, ∅, {0}, ∅).
- **𝒫(ℤ₆).** |D| = 4 est atteint en z = ({3}, {0}, {1}, {0}), où les u_a sont les singletons {4}, {3}, {1} et {0}, sans progression de trois termes dans ℤ₆. Il y a 576 points avec |D| = 4 pour n = 2.
- **Durées.**
  - 𝒫(ℤ₄), n = 3 : 0,6 s en C, 68 s en Python.
  - 𝒫(ℤ₅), n = 3 : 15 s sur 4 processus.
  - 𝒫(ℤ₆), n = 3 : 5 min 49 s sur 8 processus.
  - 𝒫(ℤ₇), n = 3 réduit : environ 5 s sur 4 processus.
- **Verdict : confirmé.** Annoncé : 2 pour n = 2 exhaustif et pour n = 3 partiel. Obtenu : 2 pour n = 2 **et n = 3 exhaustifs**, et pour n = 4 par réduction.

## E3 · Localisation et préfixes

Commande : `python3 -I -B e3_localisation.py > sortie_e3.txt` (4,1 s). Couverture : tous les points et toutes les f pour n = 1 et 2 ; pour n = 3, 3 000 points tirés par témoin (graine 97), toutes les f.

**Contrôles.**
- f̂(z) = H(z) ⊕ ⊕_{a∈D(z), f(a)=1} u_a(z)² : aucun écart.
- D(z) se retrouve par l'arbre des préfixes, U_p = ⊗_{i≤k} Z_{i,pᵢ} ⊗ ⊗_{i>k}(Z_{i,0} ⊕ Z_{i,1}) avec le test U_p² ⊕ H ≠ H : aucun écart.
- Nombre de tests ≤ 1 + 2n|D(z)| : jamais dépassé. Les maxima observés sont 1, 3, 5 et 7 pour (n, |D|) = (·, 0), (1, 1), (2, 1) et (2, 2), puis 7 et 11 pour n = 3 et |D| = 1 et 2.
- La profondeur minimale d'un arbre de requêtes à f qui calcule f̂(z) vaut |D(z)| en tout point, pour n ≤ 2. Elle est calculée par récursion sur les affectations partielles.

**Points où f̂(z) ne détermine pas f sur D(z).**

| S | n = 1 | n = 2 | n = 3 (échantillon de 3 000) |
|---|---|---|---|
| 𝔹, C₃, 𝔹², Λ | 0 | 0 | 0 |
| Π₃ | 6 sur 25 | 72 sur 625 | 139 |
| 𝒫(ℤ₃) | 6 sur 64 | 72 sur 4 096 | 6 |

**Verdict : confirmé.** Ce sont les comptes de A (6/25, 72/625, 6/64, 72/4 096).

## E4 · Circuit de H

Commande : `python3 -I -B e4_circuit_H.py > sortie_e4.txt` (6,7 s).

**Circuit écrit ici.** Il suit le dernier rang où a et b diffèrent :
- s_k = Z_{k,0} ⊕ Z_{k,1}, T_k = s_k ⊗ s_k et F_k = Z_{k,0} ⊗ Z_{k,1} ;
- A₁ = T₁ et D₁ = F₁ ;
- D_{k+1} = D_k T_{k+1} ⊕ A_k F_{k+1}, A_{k+1} = A_k T_{k+1}, et H = D_n.

**Vérification.**
- Le circuit est égal à la définition **dans le semi-anneau libre commutatif idempotent 𝔹[X]** (polynômes vus comme ensembles de monômes), pour n = 1 à 7. Pour n = 7, H a 2 059 monômes distincts. Cette égalité vaut donc dans tout semi-anneau commutatif idempotent.
- Contrôle numérique dans les six témoins pour n = 1 à 4 : tous les points quand |S|^{2n} ≤ 300 000, sinon 20 000 points tirés. Aucun écart.

**Comptes de portes binaires.**
- Circuit ci-dessus : 0 porte pour n = 0, 1 pour n = 1, et **7n − 5 pour n ≥ 2**. On obtient 9, 16, 23 … 65 pour n = 2 à 10.
- Récurrence A_{k+1} = A_k(Z₀² ⊕ Z₁²), B_{k+1} = B_k(Z₀ ⊕ Z₁)² ⊕ A_k Z₀Z₁, en repliant les constantes : **10n − 5** portes (6, 15, 25 … 95). Elle est elle aussi égale à la définition dans 𝔹[X].

**Verdict.** 7n − 5 est confirmé pour n ≥ 2 ; pour n = 1, une porte suffit. « Environ 8n » n'est pas retrouvé pour la récurrence telle qu'elle est écrite. En écrivant (Z₀ ⊕ Z₁)² = (Z₀² ⊕ Z₁²) ⊕ Z₀Z₁, ce qui est permis par l'idempotence, on descend à 9 portes par coordonnée, compte fait à la main et non exécuté. L'écart est mineur et ne touche aucun énoncé.

## E5 · Jeu de décision

**Commandes.**
- `python3 -I -B e5_e7_temoins.py > sortie_e5_e7_temoins.txt` (0,2 s) : 𝒵 = S²ⁿ.
- `python3 -I -B e5_aleatoire.py > sortie_e5_aleatoire.txt` (1 s) : ensembles 𝒵 non symétriques.

**𝒵 = S²ⁿ, six témoins, n = 1, 2, q = 1, 2, 3 (36 cas).** La valeur exacte du jeu, calculée sur tous les arbres adaptatifs et aléatoires, égale (1 − κ_q)/(2 − κ_q) et (N − C_q)/(2N − C_q) dans les 36 cas, avec κ_q obtenu par programme linéaire sur des lois quelconques. L'optimum non adaptatif est égal à l'optimum adaptatif.

| S | n = 1 : q = 1, 2, 3 | n = 2 : q = 1, 2, 3 | C_q (n = 2) | κ_q (n = 2) |
|---|---|---|---|---|
| 𝔹, C₃, Λ | 1/3, 0, 0 | 3/7, 1/3, 1/5 | 1, 2, 3 | 1/4, 1/2, 3/4 |
| 𝔹², 𝒫(ℤ₃), Π₃ | 0, 0, 0 | 1/3, 0, 0 | 2, 4, 4 | 1/2, 1, 1 |

C'est la table annoncée par A et C.

**Ensembles 𝒵 tirés au hasard** (graine 20261215).
- 300 ensembles de 1 à 6 points, dont 271 ne sont pas stables par les échanges de rails. Six témoins, n = 1 ou 2, q = 1, 2, 3 : 900 cas.
- La valeur du jeu égale (1 − κ_q)/(2 − κ_q) dans **les 900 cas**.
- Elle diffère de (N − C_q)/(2N − C_q) dans 411 cas. Exemple : 𝔹², n = 1, 𝒵 = {(2,2), (1,1), (0,2)} donne κ = 0 et une valeur 1/2, alors que la formule en C_q donne 1/3.

**Balayage exhaustif pour n = 1.** Pour chaque témoin, on a pris toutes les familles d'au plus 4 « types » de points, un type étant la partition des entrées par les valeurs rendues. Cela fait 243 cas, sans aucun écart.

**Recherche d'une meilleure stratégie.** Le jeu est résolu sur **tous** les arbres déterministes, arrêt anticipé et réponse à l'aveugle compris, et sur leurs mélanges. Aucune stratégie ne passe sous (1 − κ_q)/(2 − κ_q).

**Verdict : confirmé.**

## E6 · Fano contre triples

Commande : `python3 -I -B e6_fano.py > sortie_e6_fano.txt` (5 s). On prend 𝔹³ avec n = 3, et l'indice a s'identifie à 4a₁ + 2a₂ + a₃.

**Réalisation de toutes les petites parties.** L'énumération des 8⁶ = 262 144 points donne exactement 93 ensembles D(z) distincts : toutes les parties d'au plus 3 indices, et aucune autre. Histogramme : 175 616 points avec |D| = 0, 76 616 avec |D| = 1, 9 576 avec |D| = 2 et 336 avec |D| = 3.

**Familles comparées.** A est formée des 7 droites {x, y, x ⊕ y} sur {1, …, 7} et de {0}. B est formée des 35 triples et de {0}.

| famille | κ₁ | κ₂ | κ₃ | erreur exacte, q = 1, 2, 3 | annoncé |
|---|---|---|---|---|---|
| A (Fano) | 3/10 | 5/9 | 7/9 | 7/17, 4/13, 2/11 | κ₁ = 3/10, κ₂ = 5/9, 7/17, 4/13 |
| B (triples) | 3/10 | 3/5 | 7/8 | 7/17, 2/7, 1/9 | κ₁ = 3/10, κ₂ = 3/5, 7/17, 2/7 |

L'erreur exacte est la valeur du jeu sur tous les arbres adaptatifs. Elle égale (1 − κ_q)/(2 − κ_q) dans les six cas. Les deux familles ont le même C₁ = 3 et des C₂ différents (5 et 6).

**Verdict : confirmé.**

## E7 · Restitution

Commandes : les mêmes que E5, plus `python3 -I -B e7_exemple.py > sortie_e7_exemple.txt` (0,01 s).

**𝒵 = S²ⁿ, 36 cas.** La valeur exacte, calculée sur tous les arbres adaptatifs, égale dans les 36 cas la formule en (M_q, M′_q) :
- (N − M_q)/(N + 1) si M′_q = M_q + 1 ;
- 1 − M_q/N si M′_q = M_q.

Elle est toujours ≥ (N − C_q)/(N + 1), avec égalité partout sauf dans trois cas de Π₃ : n = 1 avec q = 1, et n = 2 avec q = 1 et 2.

| S | n = 1 : q = 1, 2, 3 | n = 2 : q = 1, 2, 3 | (M_q, M′_q) pour n = 2 | borne (N − C_q)/(N + 1), n = 2 |
|---|---|---|---|---|
| 𝔹, C₃, Λ | 1/3, 0, 0 | 3/5, 2/5, 1/5 | (1,2), (2,3), (3,4) | 3/5, 2/5, 1/5 |
| 𝔹², 𝒫(ℤ₃) | 0, 0, 0 | 2/5, 0, 0 | (2,3), (4,4), (4,4) | 2/5, 0, 0 |
| Π₃ | **1/3**, 0, 0 | **3/5, 1/5**, 0 | (1,2), (3,4), (4,4) | 2/5, 0, 0 |

**Valeurs annoncées dans Π₃.** 1/3, 0, 0 pour n = 1 et 3/5, 1/5, 0 pour n = 2 : **confirmé**. Sur ces témoins, la restitution non adaptative égale la restitution adaptative.

**Exemple où l'adaptativité aide.** On prend Π₃, n = 2 et z_pair = (∅, {0}, {0}, {1}). On a alors H = {1}, D = {10, 11} et G₁₀ = G₁₁ = 𝔽₃.

| 𝒵 | q | adaptatif | non adaptatif | décision |
|---|---|---|---|---|
| 4 translatés et 4 points cohérents | 1 | 3/5 | 3/5 | 1/3 |
| | 2 | **1/5** | **2/5** | 0 |
| | 3 | **0** | **1/5** | 0 |
| translatés seuls | 2, 3, 4 | 1/2 | 1/2 | 0 dès q = 2 |

Ce sont les valeurs annoncées par C (1/5 contre 2/5, puis 0 contre 1/5, et 1/2 pour les translatés seuls).

**Ensembles 𝒵 tirés au hasard** (900 cas, E5). Aucune minoration n'est violée : la restitution est toujours ≥ (N − C_q)/(N + 1) et ≥ la décision. Elle égale (N − C_q)/(N + 1) dans 459 cas. Dans ces 900 cas et dans les 243 du balayage pour n = 1, l'adaptativité n'a jamais amélioré la restitution : il faut un 𝒵 construit, comme celui de l'exemple.

**Verdict : confirmé.**

## E8 · 3-SAT

Commande : `python3 -I -B e8_sat.py > sortie_e8.txt` (151 s).

**Formules.**
- Neuf cas dégénérés : formule vide, clause vide seule, clause vide et (x₁), tautologie (x₁ ∨ ¬x₁), variable répétée (x₁ ∨ x₁ ∨ ¬x₂), clauses répétées, (x₁)(¬x₁), (x₁ ∨ x₁)(¬x₁ ∨ ¬x₁), et une tautologie avec (¬x₁)(x₁).
- 320 formules aléatoires, graine 333, avec r ≤ 6 et environ 5 % de clauses vides ; 239 sont satisfaisables.

**Circuits.** Un circuit pour chaque objet :
- P_F = ⊗_x(⊗_{i∈O_x} Z_{i,0} ⊕ ⊗_{i∈O_x} Z_{i,1}) ;
- Q_F = ⊗_C ⊕_{β satisfaisant C} ⊗_{i∈O_C} Z_{i,βᵢ} ;
- H par le circuit de E4.

**Contrôles.**
- **Circuits contre définitions brutes** (sommes sur A_F, B_F et les couples) : aucun écart. Dans 𝔹, tous les points sont contrôlés. Dans C₃, 𝔹², Λ, Π₃, 𝒫(ℤ₃) et ℤ_max (éléments {−∞, −3, …, 3}), 40 points sont tirés par formule.
- **G_F = H ⟺ F insatisfaisable** : vrai pour les 329 formules, à la fois comme identité dans 𝔹[X] et comme fonctions sur tous les points de 𝔹. Aucun point distinguant n'a été trouvé pour une formule insatisfaisable, dans aucun des sept semi-anneaux.
- **Extraction par variable.** On éteint les rails Z_{i,1−c} dans P_F et Q_F seulement, puis on teste h ⊕ P′Q′ ≠ h.
  - 9 552 extractions ont été faites : 511 dans 𝔹 (depuis tous les points distinguants), 1 346 dans C₃, 1 608 dans 𝔹², 1 194 dans Λ, 1 448 dans Π₃, 1 349 dans 𝒫(ℤ₃) et 2 096 dans ℤ_max.
  - Chaque extraction rend une affectation satisfaisante, avec **exactement v tests**.
- **Formule vide.** r = 0, H = 0 et G_F = 1, donc elle est satisfaisable et l'extraction fait 0 test. La clause vide donne G_F = H.

**Verdict : confirmé**, de façon non exhaustive (r ≤ 6).

## E9 · Nécessité des ingrédients

Commande : `python3 -I -B e9_necessite.py > sortie_e9.txt` (0,4 s). Pour chaque variante, D(z) = {a : la valeur de δ_a diffère de celle de f ≡ 0}. Les jeux sont exacts, avec 𝒵 = S²ⁿ.

**Sans masque (⊕_{f(a)=1} u_a).**
- Dans les six témoins, max |D| = N pour n = 1 et 2, et l'erreur de décision est 0 dès q = 1.
- Au point « tous les rails à 1 », la valeur est ≠ 0 si et seulement si f ≠ 0, pour toutes les f avec n ≤ 3 (4, 16 et 256 fonctions). Elle ne prend que deux valeurs, donc elle ne détermine pas f.

**Sans carrés (H ⊕ ⊕_{f(a)=1} u_a).**
- 𝔹, C₃ et 𝔹² ne changent pas (même |D|, mêmes erreurs).
- Λ et Π₃ ont max |D| = 4 pour n = 2, 𝒫(ℤ₃) aussi. Leur erreur de décision est 0 dès q = 1.
- Dans ℤ_max, au point Z_{i,0} = −K, Z_{i,1} = −K + 2^{i−1} avec K = 2^{n+1}, |D| = N pour n = 1, 2 et 3. Les N + 1 valeurs sont distinctes, et la décision comme la restitution ont une erreur 0 dès q = 1. Avec les carrés, le même point donne |D| = 1.
- Rails tous à −1 : |D| = N.
- Sur la boîte {−∞, −2, …, 2}, max |D| vaut 1 avec carrés, et 2 puis 4 sans carrés (n = 1, 2).

**Addition non idempotente.**
- Dans ℤ, au point Z_{i,0} = 1, Z_{i,1} = 2^{2^{i−1}}, f ↦ f̂(z) est injective sur toutes les f pour n ≤ 3.
- Dans 𝔽₂, avec tous les rails à 1, f̂ = H + |f| mod 2 pour toutes les f (n ≤ 3).
- 𝔽₂ et 𝔽₃ : max |D| = N, et l'erreur de décision est 0 dès q = 1.
- Comparaison : ℕ tronqué à 2 (1 + 1 = 2) donne max |D| = 1 et les erreurs de 𝔹 (3/7, 1/3 pour n = 2).

**Verdict : confirmé.**

## E10 · Petits semi-anneaux commutatifs idempotents

Commande : `python3 -I -B e10_semianneaux.py > sortie_e10.txt` (1,9 s).

**Énumération.** On énumère toutes les tables d'addition (demi-treillis de plus petit élément 0), tous les choix de 1 et toutes les tables de multiplication commutatives, avec 0 absorbant et 1 neutre. On garde celles qui sont associatives et distributives, puis on les classe à isomorphisme près par forme canonique sur les permutations qui fixent 0.

**Nombre de classes.**

| \|S\| | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| classes trouvées | 1 | **3** | **16** | **100** |
| annoncé | — | 3 | 16 | 100 |

**Contrôles sur chacun des 120 semi-anneaux.**
- max |D| ≤ ν ≤ β ≤ ⌊log₂|S|⌋ pour n = 1 et 2, sur tous les points.
- ν est atteint dès n = 2 partout. Tous ont ν ≤ 2.
- L'erreur de décision exacte égale (N − C_q)/(2N − C_q) pour q = 1 et 2.
- L'erreur de restitution exacte égale la formule en (M_q, M′_q).

Aucun écart. La taille 6 n'a pas été traitée : l'énumération brute des produits y est trop coûteuse en Python.

**Verdict : confirmé.**

## Récapitulatif

| Exp. | Annoncé | Obtenu | Écart |
|---|---|---|---|
| E1 | max \|D\| = 1, 1, 2, 1, 2, 2 ; ν = 1, 1, 2, 1, 2, 2 ; β = 1, 1, 2, 2, 2, 3 | identique, et aussi pour n = 3 (exhaustif) | aucun |
| E2 | ν(𝒫(ℤ₄)) = 3 ; deux familles ; max \|D\| = 2 pour n = 2 et 3 | identique ; n = 3 exhaustif (16 777 216 points, deux programmes) ; n = 4 réduit | aucun |
| E2 (m = 5, 6, 7) | non annoncé | ν = 3, 4, 4 ; max \|D\| = 2, 4, 2 | — |
| E3 | non-détermination 6/25, 72/625 (Π₃), 6/64, 72/4 096 (𝒫(ℤ₃)) ; tests ≤ 1 + 2n\|D\| ; \|D\| requêtes | identique | aucun |
| E4 | 7n − 5 ; « environ 8n » (récurrence de A) | 7n − 5 pour n ≥ 2 (1 pour n = 1) ; récurrence de A : 10n − 5 | compte « 8n » non retrouvé (mineur) |
| E5 | (1 − κ_q)/(2 − κ_q) ; tables 3/7, 1/3, 1/5 … | 36 cas symétriques, 900 cas aléatoires et 243 cas du balayage : égalité | aucun |
| E6 | κ₁ = 3/10 (les deux) ; κ₂ = 5/9 et 3/5 | identique ; erreurs 7/17, 4/13, 2/7 | aucun |
| E7 | Π₃ : 1/3, 0, 0 et 3/5, 1/5, 0 ; formule en (M, M′) ; exemple 1/5 contre 2/5 | identique dans les 36 cas et dans l'exemple | aucun |
| E8 | identité, équivalence, extraction en v tests | 329 formules et 9 552 extractions sans échec | aucun |
| E9 | sans masque : \|D\| = N ; sans carrés : \|D\| = N dans ℤ_max et Λ ; ℤ, 𝔽₂ : une évaluation | identique | aucun |
| E10 | 3, 16, 100 semi-anneaux ; chaîne et formule de décision | identique (et 1 à deux éléments) | aucun |

## Limites

- **Portée des énumérations.**
  - Les valeurs « exhaustives » portent sur tous les points de S²ⁿ pour les n indiqués, et seulement sur eux.
  - Pour n = 4 dans 𝒫(ℤ₄) et 𝒫(ℤ₅), et pour n = 3 dans 𝒫(ℤ₇), le maximum repose sur une réduction par symétries. La réduction est justifiée ci-dessus et recoupée là où les deux modes ont tourné.
  - Le calcul ne dit rien des n plus grands. La non-atteinte de ν dans 𝒫(ℤ₄) pour tout n reste l'affaire de la preuve.
- **Jeux.**
  - La valeur repose sur l'énumération des ensembles de réussite des arbres. Seuls les ensembles maximaux sont gardés, ce qui est légitime car l'erreur décroît avec la réussite.
  - Elle repose aussi sur un simplexe écrit ici. Chaque solution est contrôlée par son certificat primal et dual, mais le programme d'énumération n'a pas de second lecteur.
  - Les jeux sont calculés pour N ≤ 4, et pour N = 8 dans E6 seulement.
- **E8** n'est pas exhaustif : r ≤ 6 et 329 formules. Hors de 𝔹, les points distinguants sont tirés, au plus 20 extractions par formule et par semi-anneau.
- **E10** s'arrête à 5 éléments.
- **E4** contrôle l'égalité des circuits à la définition et compte leurs portes. Il ne prouve aucune minoration de taille, et 7n − 5 n'est pas montré optimal.
- **Portée.** Ces calculs éprouvent des énoncés locaux sur un prolongement en boîte noire. Ils ne disent rien de P contre NP.
