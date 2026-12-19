<!-- CYC-0084, formaliseur (phase 7). Session Claude (Opus 5.5, claude-opus-5-5), 4 décembre 2026, contexte distinct de la rédaction, de la critique et de l'audit. Pièces lues : énoncé (01_PROBLEM/cycle-0084/spec.md), démonstration (05_PROOFS/DRAFTS/CYC-0084.md, en entier), recette 06_LEAN/README.md, modèle de forme 06_LEAN/CYC-0083/formalisation.md et début de Cycliques.lean, début de 06_LEAN/CYC-0082/formalisation.md. Non lus : critique en cours, explorations, notes de direction, memoire/evaluation/, programme de l'expérience, dossier Médias. Aucune opération git, aucun téléchargement. -->

# Formalisation du cycle CYC-0084 : cible Lean proposée, lacune, et pièces compilées

## Questions et réponses

**Le théorème principal est-il formalisé ?** Non. Le cycle vise le niveau 3 et aucune cible n'a été figée. Ce dépôt propose une cible Lean sans réels, la forme multiplicative N^p·|E(m − d)| ≤ L^p·|E(m)|. Il liste ce qui manque pour la prouver dans ce dépôt et estime l'effort.

**Qu'est-ce qui est compilé ?** [Pas.lean](Pas.lean), 166 lignes, préambule `Init` seul, compile avec le code 0, sans `sorry` ni `native_decide`. Il contient l'identité d = n·p pour tout n, le passage entier de l'isopérimétrie au pas, l'itération des pas (squelette du théorème 1) et l'arithmétique du cas n = 103, où θ₁₀₃ ≤ 2^(−412 241) découle du seul pas.

**Où est la lacune principale ?** L'isopérimétrie des arêtes, sous sa forme entière exacte 2^e⃗(S) ≤ |S|^|S|, et le modèle de circuits avec le coût n d'un minterme. Avec la borne |E(m)| ≤ 2^L du lemme 7, ces pièces portent tout le contenu de la proposition 3, qui reste ici une hypothèse nommée `pas`.

## 1. Cible proposée

### Forme retenue : multiplicative, sans logarithme réel

Le théorème 1 dit |Eₘ₋d|/|Eₘ| ≤ (log₂|Eₘ|/N)^p. Le logarithme et le quotient disparaissent si l'on se donne un entier L avec |Eₘ| ≤ 2^L. Pour tout entier L tel que |Eₘ| ≤ 2^L, la cible devient :

  (2ⁿ)^p · |Eₘ₋d| ≤ L^p · |Eₘ|.

C'est équivalent au théorème 1 à l'arrondi de L près : avec L = ⌈log₂|Eₘ|⌉, on perd au plus un facteur (1 + 1/log₂|Eₘ|)^p. Le pas (proposition 3) devient lui aussi entier : N·|Eⱼ₋ₙ| ≤ L·|Eⱼ| pour n ≤ j ≤ m.

Esquisse de l'énoncé, avec Mathlib (absente du dépôt, voir § 2.2) :

```lean
/-- Circuit à s portes, numéroté dans un ordre topologique : la porte i lit deux
nœuds parmi les n + 2 sources (0, 1, x₁, …, xₙ) et les i portes précédentes ;
l'acyclicité est donc dans le type. `op i : Fin 16` code la table de φ ∈ B₂. -/
structure Circuit (n s : ℕ) where
  op     : Fin s → Fin 16
  entree : (i : Fin s) → Fin (n + 2 + i) × Fin (n + 2 + i)
  sortie : Fin (n + 2 + s)

def Circuit.eval {n s} (C : Circuit n s) : (Fin n → Bool) → Bool := …

/-- E(j) : fonctions calculées avec au plus j portes. -/
def E (n j : ℕ) : Finset ((Fin n → Bool) → Bool) :=
  (Finset.range (j + 1)).biUnion fun s => Finset.univ.image (Circuit.eval (n := n) (s := s))

def d (n : ℕ) : ℕ := 2 * n.choose 2 + 3 * n.choose 3

theorem Cyc84.principal (n m L : ℕ) (hn : 2 ≤ n) (hd : d n ≤ m)
    (hL : (E n m).card ≤ 2 ^ L) :
    (2 ^ n) ^ n.choose 2 * (E n (m - d n)).card ≤ L ^ n.choose 2 * (E n m).card
```

**Variante sans Mathlib.** On code une table par un entier t < 2^N, avec le bit x de t pour valeur en x. On remplace `card` par `(List.range (2 ^ 2 ^ n)).countP` et un prédicat « calculable avec au plus j portes ». La décidabilité est classique, ou obtenue par énumération finie des circuits. C'est faisable avec `Init` seul, comme au cycle 83, mais plus lourd (§ 2.2).

### Cibles secondaires

- **Théorème 2, point 1, en entiers.** On prend L = 4m + (2m + 1)·⌈log₂(a + 1)⌉, avec a défini sans réel comme le plus grand entier tel que (a·c·n)^v ≤ 2^(u·n), pour β = u/v et c entier. La cible est alors (2ⁿ)^p·|Eₘ₋d| ≤ L^p·|Eₘ|. Il faut le lemme 7 (§ 2.5).
- **Corollaire 3, valeur témoin.** La cible est 2^412241·|E(6 716)| ≤ |E(547 775)| à n = 103. Sa partie arithmétique est déjà prouvée (§ 3).
- **Asymptotique (point 2, θₙ → 0).** Une forme sans réel : pour β = u/v rationnel et c entier, ∀ k, ∃ n₀, ∀ n ≥ n₀, m ≥ d → 2^k·|Eₘ₋d| ≤ |Eₘ|. La forme avec oₙ et log₂(2β/c) demande `Real.logb`, donc Mathlib, et n'apporte rien de plus pour la décision du cycle.

## 2. Ce qui manque, pièce par pièce

Les estimations d'effort s'entendent pour un agent formaliseur qui connaît Lean 4 ; elles sont des ordres de grandeur, non des mesures.

### 2.1 Modèle de circuits de B₂ et sémantique

- **À écrire.** La structure ci-dessus, avec l'évaluation par récurrence sur les portes, en tableau des valeurs des n + 2 + i premiers nœuds. φ est lu dans les bits de `op`, comme les colonnes au cycle 83.
- **Points délicats.** Les indices dépendants `Fin (n + 2 + i)` sont exacts mais lourds dans les preuves de recâblage. Une alternative est un circuit-liste avec la condition « lit des nœuds antérieurs » en prédicat : ce sont les descriptions du lemme 7, avec un filtre.
- **Fidélité à l'énoncé du cycle.** Sources gratuites, sortie sur n'importe quel nœud, une porte peut lire deux fois le même nœud. Le comptage « au plus j » est assuré par l'union sur s ≤ j. La croissance de E(j) en j en découle directement.
- **Effort.** 150 à 250 lignes, une demi-journée à une journée.

### 2.2 E(j) comme image d'un Finset, et Mathlib

- **Avec Mathlib.** `Finset.image` sur `Finset.univ` exige une instance `Fintype (Circuit n s)`. On l'obtient par une équivalence avec un produit de types `Fin`, ou en remplaçant la structure par un sous-type d'un produit fini.
- **Le dépôt n'a pas Mathlib.** `lakefile.toml` ne déclare aucune dépendance, et la recette exige de construire sans télécharger de paquets. Ajouter Mathlib implique un téléchargement important ; cette décision revient à l'auteur du carnet.
- **Sans Mathlib.** Il faut redéfinir à la main le cardinal d'une image : liste sans doublon des tables atteintes, ou `countP` sur les codes. Il faut aussi les lemmes de cardinal du § 2.5, dont `card_image_le` et le cardinal d'un produit. Cela ajoute 300 à 500 lignes.

### 2.3 Coût du minterme (lemme 2)

- **Énoncé à prouver.** Si F ∈ E(j) et x₀ ∈ {0,1}ⁿ, alors F ⊕ e_{x₀} ∈ E(j + n), pour n ≥ 2.
- **Construction.** On ajoute n − 1 portes (u ⊕ a) ∧ (v ⊕ b), puis une porte XOR avec l'ancienne sortie. Il faut les quatre codes `op` de ces portes, et le XOR, vérifiés par `decide`. Il faut aussi le plongement des indices de l'ancien circuit dans le nouveau, et l'invariant « la porte s + k calcule ℓ₁ ∧ … ∧ ℓ_{k+2} ».
- **Difficulté.** C'est la pièce la plus lourde du côté des circuits : il faut prouver qu'un circuit prolongé calcule toujours les mêmes fonctions sur ses anciens nœuds. La version « t points » (F ⊕ 1_T ∈ E(j + tn)) suit par récurrence ; elle ne sert qu'à l'annexe A.
- **Effort.** 200 à 350 lignes, une à deux journées.

### 2.4 Isopérimétrie des arêtes (lemme 1), forme exacte en entiers

**Forme recommandée.** e⃗(S) compte les arêtes orientées : les couples (x, i) avec x ∈ S et x ⊕ eᵢ ∈ S. On a donc e⃗(S) = 2e(S). La cible est

  2^e⃗(S) ≤ |S|^|S|, pour toute partie S ⊆ {0,1}^k (avec 0^0 = 1).

Elle équivaut exactement à e(S) ≤ ½·|S|·log₂|S| : 2e ≤ s·log₂ s si et seulement si 2^(2e) ≤ s^s. Il n'y a donc aucune perte. Elle vaut aussi pour S vide, ce qui supprime l'hypothèse « non vide ». Les arêtes orientées évitent en outre le double comptage de la proposition 3 : chaque point de A ⊆ S qui a ses N voisins dans S apporte N couples, d'où N·|A| ≤ e⃗(S) directement.

**Plan de preuve entièrement dans ℕ.** J'ai vérifié chaque inégalité ci-dessous en Python, en entiers exacts, sur de petites plages : a ≤ b < 60, b ≤ a < 80, et z, y < 30, k < 15 pour (i). Aucune n'est encore formalisée.

1. **Bernoulli entière.** Pour k ≥ 1 : (z + y)^k ≤ z^k + k·y·(z + y)^(k−1). Récurrence sur k.
2. **Monotonie de (1 + 1/x)^x.** Pour 1 ≤ a ≤ b : (a + 1)^a·b^b ≤ (b + 1)^b·a^a. Le pas de a à a + 1 est (a + 2)^(a+1)·a^a ≥ (a + 1)^(2a+1). On applique (1) avec z = a(a + 2), y = 1 et z + y = (a + 1)². On conclut par (a² + a + 1)(a + 2) ≥ (a + 1)³, qui se réduit à 2 ≥ 1.
3. **Inégalité clé (H(x) ≥ 2x sur [0, ½]).** Pour b ≤ a : 4^b·a^a·b^b ≤ (a + b)^(a+b). Par (2) appliqué à (x, x + b), la quantité (x + b)^(x+b)/x^x croît en x. Sa valeur en x = b est (2b)^(2b)/b^b = 4^b·b^b. En entiers, on prouve (a + b)^(a+b)·b^b ≥ (2b)^(2b)·a^a par récurrence sur a ≥ b, puis on simplifie par b^b. Pour b = 0, l'inégalité est triviale.
4. **Récurrence sur la dimension.** On coupe S selon la dernière coordonnée en S₀ et S₁. On a e⃗(S) = e⃗(S₀) + e⃗(S₁) + 2·|S₀ ∩ S₁| et |S₀ ∩ S₁| ≤ min(s₀, s₁). L'hypothèse de récurrence et (3) concluent.

`Cyc84.pas_entier` (§ 3) fait déjà le passage de cette forme au pas : il prend « N·a ≤ 2e » ; avec e⃗, l'hypothèse devient N·a ≤ e⃗ et 2^e⃗ ≤ s^s.

**Effort.** Partie numérique (1)–(3) : 120 à 200 lignes, une demi-journée à une journée, sans Mathlib, en arithmétique non linéaire faite à la main. `omega` ne traite les produits que comme des atomes. Partie ensembliste (4) : 200 à 400 lignes, une à trois journées. Avec Mathlib, l'indexation par `Fin k → Bool` et `Finset.filter` raccourcit le travail de moitié environ.

### 2.5 Comptage (lemme 7, et lemme 8 en option)

- **Lemme 7.** |E(m)| ≤ 16^m·(n + m + 2)^(2m+1). Avec le codage topologique, il y a exactement 16^m·∏_{i<m}(n + 2 + i)²·(n + 2 + m) circuits à m portes, ce qui est ≤ 16^m·T^(2m+1). Il faut aussi le lemme de bourrage : un circuit à s ≤ m portes devient un circuit à m portes de même sortie, par ajout de portes non lues. Avec lui, E(m) est l'image des seuls circuits à m portes, et card_image_le conclut. On passe à la puissance de 2 avec ⌈log₂(a + 1)⌉, par `Nat.log2` ou par une borne explicite. **Effort** : une journée avec Mathlib, deux sans.
- **Lemme 8 (comptage par m!), lemmes 6 et 10.** Le lemme 6 recâble les circuits minimaux. La complétion du lemme 8 passe par la forme normale algébrique : un ensemble stable par ∧ et ⊕ qui contient 0, 1, x₁, …, xₙ est tout. Le lemme 10 encadre k! par Stirling, avec des réels. Ces pièces ne servent qu'à l'annexe A et au cas β = 1, pas au théorème 1 ni au point 1 du théorème 2. **Effort** : trois à six journées.

### 2.6 Annexe A (Plünnecke)

- **À formaliser.** Le résultat de Petridis 2012 (théorème 1.2 : |kB − lB| ≤ α^(k+l)|A|) dans (F₂)^N, l'inclusion A + G_p ⊆ E(m) par le lemme 2 en version « t points », et le fait que hB contient les indicatrices de taille hp. Il faut enfin les minorants du binôme : le lemme 11(a), binom(N, H)·H^H ≥ N^H, est entier ; les lemmes 11(b) et 12 demandent des réels ou Stirling.
- **Dans Mathlib.** [Inférence, mémoire d'entraînement, non vérifié dans ce dépôt] Mathlib contient une inégalité de Plünnecke–Ruzsa sous forme de cardinaux de sommes itérées, dans `Mathlib/Combinatorics/Additive/PluenneckeRuzsa.lean`, avec des quotients rationnels. Il faudrait vérifier son énoncé exact avant de s'appuyer dessus.
- **Effort.** Deux à quatre journées avec Mathlib. Sans Mathlib, c'est hors de portée raisonnable : la preuve de Petridis elle-même serait à formaliser.

### 2.7 Valeurs numériques

- **Faites ici, à n = 103.** a = 547 879 (encadrement en entiers), m = 547 775, p = 5 253, d = 541 059 ; ⌈log₂(a + 1)⌉ = 20, d'où L = 24 102 120. Le certificat est L^p·2^412241 ≤ N^p, avec un exposant serré pour ce L : 412 242 échoue.
- **Écart avec le corollaire 3.** La démonstration annonce 2^(−412 571,2) pour le point 1. Ce nombre emploie Lₙ réel, avec log₂(a + 1) ≈ 19,064, soit Lₙ ≈ 23 076 137. Le plafond entier 20 coûte p·log₂(24 102 120/23 076 137) ≈ 330 bits. **Ce n'est pas un défaut de la démonstration**, seulement le prix de la forme entière choisie ici. Pour retrouver environ 412 571 bits, il suffirait de prendre pour L la longueur binaire exacte de 16^m·(a + 1)^(2m+1), un entier d'environ 23 millions de bits que le noyau calcule avec GMP. Je ne l'ai pas tenté.
- **Restent à faire.** La persistance de m ≥ d pour n ≥ 103 (lemme 9) et la borne uniforme θₙ ≤ 2^(−411 047) pour tout n ≥ 103 demandent un énoncé pour tout n. Il faut une forme entière de 3n/4, par exemple en puissances quatrièmes, et la croissance de g(n), qui utilise 2^(β/4) : réels, ou un encadrement rationnel. **Effort** : une à deux journées.

### 2.8 Bilan de l'effort

| Portée de la formalisation | Pièces | Effort estimé |
|---|---|---|
| Théorème 1, forme multiplicative | 2.1, 2.2, 2.3, 2.4, plus `Pas.lean` | 4 à 8 journées avec Mathlib ; 6 à 12 sans |
| Théorème 2, point 1, et corollaire 3 à n = 103 | précédent, plus 2.5 (lemme 7) et 2.7 | une à trois journées de plus |
| Persistance pour tout n ≥ 103, et θₙ → 0 | 2.7 | une à deux journées de plus |
| Annexe A, cas β = 1 (lemmes 6, 8, 10 à 12) | 2.5 (lemme 8) et 2.6 | cinq à dix journées de plus, Mathlib nécessaire en pratique |

## 3. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Pas.lean](Pas.lean), 166 lignes, SHA-256 `d1b34b40d5a4e054473422e8a05b70ac9e9e3271b1315bb57e87179f4963fbaa` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613e), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437` (le même qu'au cycle 83) |
| Bibliothèques | aucune importation : le préambule `Init` seul |
| Commande | depuis `laboratoire/06_LEAN/CYC-0084/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Pas.lean` |
| Résultat | code de sortie 0 ; la sortie ne contient que les lignes de `#print axioms` ; 0,38 à 0,42 s de temps réel sur trois mesures |
| Interdits | ni `sorry`, ni `native_decide`, ni `axiom` (contrôlé par `grep`) |
| Contrôle officiel | `labo.py controler-lean` non lancé : aucune cible n'est figée pour ce cycle |

### Axiomes imprimés

Voici la sortie exacte de la compilation :

```text
'Cyc84.identite' depends on axioms: [propext, Quot.sound]
'Cyc84.d_eq' depends on axioms: [propext, Quot.sound]
'Cyc84.pas_entier' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc84.iteration' depends on axioms: [propext, Quot.sound]
'Cyc84.theoreme1_reduit' depends on axioms: [propext, Quot.sound]
'Cyc84.a_103' does not depend on any axioms
'Cyc84.d_103' depends on axioms: [propext, Quot.sound]
'Cyc84.certificat_103' does not depend on any axioms
'Cyc84.certificat_103_serre' does not depend on any axioms
'Cyc84.corollaire_103' depends on axioms: [propext, Quot.sound]
```

`Classical.choice` vient du lemme de bibliothèque `Nat.pow_le_pow_iff_right`, dont `#print axioms` imprime les trois mêmes axiomes ; `Nat.pow_le_pow_left` et `Nat.pow_le_pow_right` n'en utilisent aucun. Tout reste dans le sous-ensemble admis par la recette.

### Correspondance avec la démonstration

| Démonstration | Lean | Statut |
|---|---|---|
| Lemme 4 : d = n·p | `binom` (règle de Pascal), `binom_two` (2·binom(n,2) + n = n²), `identite`, `d_eq` | prouvé pour tout n |
| Proposition 3, passage de l'isopérimétrie au pas | `pas_entier` : si N·a ≤ 2e, 4^e ≤ s^s et s ≤ 2^L, alors N·a ≤ L·s | prouvé ; l'isopérimétrie 4^e ≤ s^s y est une **hypothèse** |
| Preuve du théorème 1 (produit télescopique) | `iteration` : des pas N·f(j − n) ≤ L·f(j) pour n ≤ j ≤ M donnent N^q·f(m − qn) ≤ L^q·f(m) | prouvé pour toute suite f |
| Théorème 1, forme multiplicative | `theoreme1_reduit` : (2ⁿ)^p·f(m − d) ≤ L^p·f(m) si d ≤ m et si le pas vaut jusqu'à m | prouvé **sous l'hypothèse `pas`** |
| Corollaire 3 (arithmétique) | `a_103`, `p_103`, `d_103`, `log_103`, `L_103`, `certificat_103`, `certificat_103_serre` | prouvé, par `decide` et `omega` |
| Corollaire 3 (conclusion) | `corollaire_103` : 2^412241·f(6 716) ≤ f(547 775) | prouvé **sous l'hypothèse `pas`** avec L = 24 102 120 |

**Ce que `pas` contient.** Avec f(j) = |E(j)|, l'hypothèse `pas` est la proposition 3 sous sa forme entière. Elle réunit le lemme 1 (§ 2.4), le lemme 2 (§ 2.3), la croissance de E(j), et la borne |E(m)| ≤ 2^L, c'est-à-dire le lemme 7 (§ 2.5). **Ces fichiers ne prouvent donc ni le théorème 1 ni le corollaire 3.** Ils prouvent la réduction du théorème 1 à son pas, et toute l'arithmétique du cas témoin.

**Seuil d'exponentiation.** `certificat_103` et `corollaire_103` emploient `set_option exponentiation.threshold 600000`. Cette option ne règle que l'évaluation par l'élaborateur. Le noyau vérifie l'inégalité sur des entiers d’environ 541 000 bits (N^p = 2^541059), avec ses opérations natives sur `Nat` ; il n'y a ni `native_decide` ni axiome ajouté, comme le confirme « does not depend on any axioms ».

## 4. Remarques pour la critique et l'audit

Ces remarques relèvent de la lecture faite pour formaliser, et non d'une critique complète.

1. **Le lemme 1 n'a pas besoin de « S non vide ».** La forme 2^e⃗(S) ≤ |S|^|S| vaut aussi pour S vide (1 ≤ 0^0 = 1). C'est sans effet sur la suite.
2. **L'hypothèse j ≥ n de la proposition 3 est bien satisfaite** à chaque pas du théorème 1 : j ≥ m − d + n ≥ n. Dans `iteration`, la condition est n ≤ j ≤ M ; elle n'est employée qu'aux indices m − in.
3. **Point 1 du théorème 2.** La valeur 412 571,2 utilise log₂ réel. Elle est exacte comme majorant réel, mais une vérification entière avec L = 4m + 20(2m + 1) ne certifie que 412 241. Les deux nombres sont des minorants justes de log₂(1/θ₁₀₃) ; le second est celui que le noyau a vérifié.

## 5. Condition de réexamen

Rouvrir la formalisation, et figer d'abord une cible (`labo.py figer-cible`) sur la forme du § 1, dans l'un des cas suivants :

- un cycle ultérieur vise le niveau 4 en s'appuyant sur θₙ → 0, ou sur le déclassement de C-133, C-129 ou C-128 qui en découle ;
- l'auteur décide d'ajouter Mathlib au projet Lean, ce qui divise environ par deux l'effort des § 2.2, 2.4 et 2.5 et rend l'annexe A accessible ;
- la critique ou l'audit modifie un énoncé que la cible reprend : coût n du lemme 2, forme du lemme 1, définition de E(j) ou valeur de L. `Pas.lean` reste valable tant que l'identité d = n·p et la forme multiplicative du pas ne changent pas.

## Références

- Harper 1964 · L. H. Harper, « Optimal assignments of numbers to vertices », *J. SIAM* 12. Non lu ; antériorité du lemme 1, d'après la démonstration.
- O'Donnell 2014 · R. O'Donnell, *Analysis of Boolean Functions*, CUP, arXiv:2105.10386. Théorème 2.39, d'après la démonstration ; non relu ici.
- Petridis 2012 · G. Petridis, « New proofs of Plünnecke-type estimates for product sets in groups », *Combinatorica* 32(6), arXiv:1101.3507. Énoncés repris de l'annexe A de la démonstration ; non relu ici.
- Shannon 1949 · C. E. Shannon, « The synthesis of two-terminal switching circuits », *Bell Syst. Tech. J.* 28. Origine du comptage, d'après la démonstration ; non lu.
