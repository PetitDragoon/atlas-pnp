<!-- CYC-0086 · rédacteur · réponse à la critique (phase 7) · 2026-12-06 · modèle claude-opus-5-5 · lus : 05_PROOFS/CRITICISM/CYC-0086-critique.md (en entier), 05_PROOFS/DRAFTS/CYC-0085-v2.md (théorème 4, points 1 à 7), 01_PROBLEM/cycle-0086/spec.md (R2, R4) · contrôles nouveaux : 07_EXPERIMENTS/CYC-0086/complement_v2_ck.py et complement_v2_ro_ord.py, sortie sorties/complement_v2.txt · aucune opération git, aucun téléchargement, aucun dépôt -->

# CYC-0086 · Réponse du rédacteur à la critique

## Questions et réponses

**Le rédacteur accepte-t-il les objections ?** Oui. Il en accepte huit telles quelles et deux en partie. Il n'en rejette aucune. Les deux acceptations partielles portent sur le modèle jouet surjectif (objection 2) et sur une nuance de l'objection 8. Aucune ne touche un énoncé démontré.

**Qu'est-ce qui change dans la portée ?** Trois choses.
1. L'issue (c) devient un résultat partiel démontré à k fixé (proposition 12 bis : P(δ ≠ 0) → c_k > 0) et reste ouverte au niveau m.
2. Le recâblage n'est plus dit « fermé », mais « réduit à une question de stabilité de E⁼ⱼ, sans gain démontré sur C-490 ».
3. Le corollaire 20 se renforce sans le facteur 2^(n+1). Le test de H devient possible à n de 7 à 10.

**Où est la version corrigée ?** Dans `05_PROOFS/DRAFTS/CYC-0086-v2.md`. La v1 déposée n'est pas modifiée.

## Réponse objection par objection

### Objection 1 · majeure · issue (c) · **acceptée**, et le minorant à k fixé est démontré

L'objection est juste. La proposition 10, point 2, est une identité à Γ fixé, pas un minorant sous le tirage de référence. La v1 la présentait à tort comme un « minorant démontré ».

Le minorant que propose le contradicteur se démontre. C'est la **proposition 12 bis** de la v2. On note P_k(n) la probabilité que δ ≠ 0 sous le tirage de référence, en comptant δ = 0 quand Γ n'a pas de porte « ET ». On note c_k la même quantité pour F uniforme dans RO_{k+1}. Alors, pour k ≥ 2 et n ≥ 3k + 2 :

  |P_k(n) − c_k| ≤ (2k)^(2k)(k + 1)/(n − k),  et  c_k ≥ (2/7)·16·binom(k+1, 3)/|RO_{k+1}| > 0.

*Preuve, en bref.*
- Sur la tranche, Γ et tous les Γ_{v,θ} ne lisent que V, et π(e) ≠ 0 si et seulement si e a un monôme de degré 2 ou 3 dans V. La probabilité conditionnelle g(F) ne dépend donc que de la classe de F dans RO_V, à renommage près.
- La tranche est une réunion de blocs RO_V isomorphes, de même taille. Donc E_tranche[g] = c_k, quel que soit n ≥ k + 1. Comme g ∈ [0, 1], |P_k(n) − c_k| ≤ q, et q est borné comme au théorème 8.
- Pour la positivité, prenons F = ℓ₁ℓ₂ℓ₃ ⊕ x₄ ⊕ … ⊕ x_{k+1} ⊕ c, où les ℓᵢ sont trois littéraux. Il y a 16·binom(k+1, 3) telles fonctions. Tout Γ ∈ R(F) a exactement deux portes « ET ». La plus haute lit un produit de deux littéraux et un littéral, et sa dérivée ∂ᵥF vaut 1. Donc u₂ = π(Y) ≠ 0, et P(δ ≠ 0 | Γ, v) ≥ 4/7. Il vient g(F) ≥ 2/7.

**Valeurs exactes (calculées, `complement_v2_ck.py`)** :

| | k = 2 | k = 3 | k = 4 |
|---|---|---|---|
| c_k | 160/399 ≈ 0,4010 | 75008/113085 ≈ 0,6633 | 3245812/4185531 ≈ 0,7755 |
| P(δ ≠ 0 \| sortie « ET ») sur la tranche | 0,4156 | 0,5808 | 0,6241 |

- c_k est le même à n = 3, 4, 5 (k = 2) et à n = 4, 5 (k = 3), ce qui confirme qu'il ne dépend pas de n.
- L'écart |P_k(n) − c_k| mesuré vaut 0,019 à (4, 3), 0,010 à (5, 3) et 0,011 à (5, 4). Il est bien sous q (0,129 ; 0,069 ; 0,48).

**Ce qui reste ouvert :**
- l'issue (c) sous le tirage de référence au niveau m ;
- le comportement de c_k quand k → ∞. Les valeurs croissent de k = 2 à 4, mais le minorant explicite tend vers 0.

La proposition 10, point 2, garde son statut de lemme. La v2 ne présente plus comme un minorant que la proposition 12 bis.

### Objection 2 · majeure · « fermé » · **acceptée** ; remarque sur le modèle jouet **acceptée en partie**

J'accepte l'objection sur le fond. Le théorème 15 n'exclut que les arguments qui n'emploient que les quatre propriétés abstraites. La proposition 16, point 1, reste l'outil exact d'un argument plus fin, et le pas vers « équivalent en difficulté à η₂₃ » est une inférence. La v2 ne dit plus « fermé » nulle part : ni dans les questions et réponses, ni dans la conséquence du théorème 15, ni dans la proposition 16, ni au § 9. Elle dit partout **« réduit à une question de stabilité de E⁼ⱼ ; aucun gain démontré sur C-490 »**.

Sur le modèle jouet surjectif, j'accepte en partie. Telle qu'elle est écrite, la variante Ω = (A × [R]) ⊔ (Aᶜ × [1]) ne précise pas si un état est une « fonction » ou un « circuit », ni comment la chaîne passe d'une fibre de taille R à une fibre de taille 1.
- Si les états sont des circuits de fonctions y, alors r vaut R sur A et 1 ailleurs, et l'on perd Λ = 0.
- La v2 donne donc une variante explicite (théorème 15, point 2). Les « fonctions » sont les couples (y, j), avec j ∈ J(y), où |J(y)| = M si y ∈ A et 1 sinon. Chaque fonction a R circuits, donc Λ = 0, et π(y, j) = y est surjective. On propose δ uniforme non nul et j′ uniforme dans J(y ⊕ δ), puis on accepte avec la probabilité min(1, |J(y ⊕ δ)|/|J(y)|). Le noyau vaut min(1/|J(y′)|, 1/|J(y)|)/(2^q − 1) : il est symétrique, et la chaîne est réversible pour l'uniforme.
- On a TV = M|A|/(M|A| + 2^q − |A|) − |A|/2^q, qui tend vers 1 − |A|/2^q quand M → ∞. C'est la formule du contradicteur, avec M à la place de R.

Le rejet porte encore toute la non-uniformité : il dépend de l'état d'arrivée par la taille de la fibre.

### Objection 3 · majeure · corollaire 20 et seuils · **acceptée** (les trois arguments sont vérifiés)

**Argument 1.** Il est juste. Par le théorème 4, point 2, de CYC-0085-v2, η₂₃(G) ≤ ν(G) pour G ∈ Eₘ, et ce point vaut pour toute partie finie. Avec T = {|dens_{S₃(0)} − ½| ≥ ε} :

  η₂₃(Eₘ) ≤ ν(Eₘ ∖ T) + η₂₃(T) ≤ ν(…) + sup_F P_q(F ⊕ q ∈ T).

Pour F fixé, (F ⊕ q)(1_S) contient q_S en propre, donc les t valeurs sont i.i.d. uniformes. C'est le **corollaire 20′** de la v2, avec la queue binomiale exacte β_t(ε) et la borne de Hoeffding 2e^(−2ε²t). Il vaut à tout niveau j, pas seulement à m, puisque le théorème 4 de CYC-0085 vaut pour toute partie finie.

Valeurs recalculées de β_t(1/4) : 1,9·10⁻³ (n = 7), 2,3·10⁻⁴ (n = 8), 5,0·10⁻⁶ (n = 9). Elles sont identiques à celles du contradicteur.

**Argument 2.** Il est juste. On a E_q[(−1)^(q(x)⊕q(y))] = 1 si les vecteurs de monômes de degrés 2 et 3 de x et de y coïncident, et 0 sinon. Ils coïncident si et seulement si x = y, ou si x et y sont tous deux de poids au plus 1. Si |x| ≥ 2, les paires de son support déterminent ce support. D'où la variance ≤ ¼(2^(−n) + (n + 1)²4^(−n)), et Tchebychev donne le **corollaire 20″**.

**Argument 3.** Il est juste, et je l'améliore. L'union du théorème 18 porte sur les 2ⁿ vecteurs (aᵢ), et l'on peut y mettre la queue exacte. On obtient TV ≥ L(…) − 2ⁿβ_t(ε). À ε = 1/4, le terme d'erreur vaut :

| n | 7 | 8 | 9 | 10 |
|---|---|---|---|---|
| 2ⁿβ_t (queue exacte) | 0,24 | 0,060 | 2,5·10⁻³ | 3,9·10⁻⁵ |
| 2^(n+1)e^(−t/8) (Hoeffding) | 3,2 | 0,47 | 0,028 | 6,3·10⁻⁴ |

« n ≥ 19 » devient « n ≥ 19 à ε = 0,1 ; n ≥ 9 à ε = 1/4 (n ≥ 8 avec la queue exacte) ». Le test du § 8, point 3, est redéfini, et l'expérience à n de 7 à 10 est proposée, mais pas lancée (§ 8 de la v2).

**Réserve que j'ajoute.** À n fixé et k petit, une fonction de ν⁼ₖ lit au plus k + 1 variables. Si k + 1 ≪ n, elle est constante sur la plupart de S₃(0), donc très déséquilibrée. Le test ne dit quelque chose de H que pour des niveaux j où presque toutes les fonctions de Eⱼ dépendent des n variables. La v2 le précise dans le protocole proposé.

### Objection 4 · mineure · test de C · **acceptée**

C'est le **lemme 22** de la v2. La moyenne sur e de dens_{S₃(e)}(F) est dens(F). Comme |D_e| ≤ ½, on a P_e(|D_e| ≥ ε) ≥ (|b| − ε)/(½ − ε). Donc ν(|dens − ½| ≥ 2ε₀) ≥ c₁ entraîne la forme faible de H, avec (ε₀, 2ε₀c₁). La correction du § 5 dit désormais que C mesurait une **condition suffisante** de la forme faible de H, et non une statistique hors sujet.

Ce n'est pas un appui pour H aux tailles calculées : à n = 5, la part des fonctions de densité globale biaisée d'au moins 1/4 sous ν⁼ₖ décroît de 0,351 à 0,177 entre k = 2 et k = 5 (table du compte rendu d'expérience).

### Objection 5 · mineure · convention de comptage · **acceptée** et recalculée

J'ai recalculé indépendamment (`complement_v2_ro_ord.py`, e(Γ) = k!/∏ tailles des sous-arbres pour une formule). Λ_RO^ord vaut 96/475, 13832/44875 (= Λ_RO(4)) et 0,3673 en base B₂ pour N = 3 à 5 ; 1/4, 17/52 et 0,4297 en base « ET ». C'est exactement ce que donne le contradicteur.

Le théorème 8 reçoit un point 5. La conclusion qualitative ne dépend pas de la convention, mais les valeurs en dépendent dès N = 5. Pour la borne du point 2, q est inchangé. Pour q′, Σ_hors r_ord ≤ 2^k·k!·Σ_hors r et Σ_tranche r_ord ≥ 2^k·Σ_tranche r, d'où la borne multipliée par k!.

### Objection 6 · mineure · portée numérique de la borne · **acceptée**

La v2 ajoute une remarque après le théorème 8. C'est une convergence qualitative en O(1/n), qui ne couvre aucune valeur calculée (n ≥ 3k + 2). Elle peut se resserrer pour q′ en gardant la masse exacte de la tranche : q′ ≤ (2k²)^k·2(k + 1)/((n − k)(2k − 1)!!).

### Objection 7 · mineure · Σs au § 8 · **acceptée**

C'était une erreur d'un facteur 2. Σ_{normales} s = 5^(N−1)(2N − 3)!!, et Σ_{RO_N} s = 2·5^(N−1)(2N − 3)!!. Vérifié : 75 et 150 à N = 3, 1 875 normales à N = 4, 65 625 normales à N = 5. La v2 écrit les deux.

### Objection 8 · mineure · rédaction du lemme 1 · **acceptée** (point 1 et remarque), **acceptée en partie** (point 4)

1. Le point 1 renvoie désormais explicitement au point 3, dont la preuve n'emploie pas le point 1.
2. La v1 disait déjà que la classe est déterminée par l'ensemble des **triplets** (fonction, paire de fils, type), et non par l'ensemble des fonctions. Le théorème 2 et la proposition 9 n'emploient que l'implication « même classe ⇒ mêmes fonctions de portes », qui reste juste. J'accepte de préciser l'orientation du type et d'ajouter la remarque sur la bascule de type. Si un motif de (Y, Z) manque, une porte XOR et une porte « ET » calculent la même fonction, ce qui donne deux classes de même ensemble de fonctions et de squelettes différents. La remarque est ajoutée au lemme 1 et à la proposition 14, avec le renvoi au mécanisme M1.

### Objection 9 · mineure · contrôle du théorème 2 · **acceptée**

La v2 précise que la force brute à k = 3 (dix types) présuppose le lemme 1, point 2, et que seule celle à k ≤ 2 (seize types et constantes) en est indépendante. Elle cite aussi le contrôle de la tranche du contradicteur (`canon.py`, 0 désaccord, deux bases, N ≤ 5).

### Objection 10 · coquilles · **acceptée**

« {0, 4/7, 6/7] » devient « {0, 4/7, 6/7} ». Les confirmations sur r(¬xᵢ) et sur la plage de m sont notées.

### Section « La conjecture H et les barrières »

Je n'en rejette rien. La v2 en reprend deux points, attribués au contradicteur :
- H n'est pas une propriété utile au sens de Razborov 1997 ;
- une sortie XOR multiplie les biais, ce qui affaiblit l'heuristique de H sous ν, marquée `[Inférence]`.

## Ce qui change dans la portée (R2, R4)

- **R2 (c).** C'est désormais un résultat partiel démontré à niveau fixé : P_k(n) → c_k > 0, avec vitesse explicite. S'y ajoute le contre-exemple « dim D < p + t » pour k ≤ n − 2, déjà démontré. L'issue reste ouverte au niveau m.
- **R4, recâblage.** Il est « corrigé » (chaîne réversible, identité exacte), et sa voie autonome vers Δₙ → 0 est « réduite à une question de stabilité de E⁼ⱼ, sans gain démontré sur C-490 ». Il n'est plus dit « fermé ».
- **R4, C-490.** Le pendant démontré devient le corollaire 20′ : η₂₃(Eⱼ) ≤ ν_j(|dens_{S₃(0)} − ½| < ε) + β_t(ε), à tout niveau j, sans facteur 2^(n+1). S'y ajoute la variante globale 20″. Le test de H devient faisable à n de 7 à 10 pour η₂₃, et dès n = 8 ou 9 pour Δₙ.
- **Inchangés :** H reste une conjecture, et rien n'est décidé au niveau m.
