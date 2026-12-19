<!-- CYC-0085, formaliseur (phase 7). Session Claude (Opus 5.5, claude-opus-5-5), 4 décembre 2026, contexte distinct des explorateurs, du rédacteur, du contradicteur et de l'auditeur. Pièces lues : énoncé (01_PROBLEM/cycle-0085/spec.md), démonstration v1 (05_PROOFS/DRAFTS/CYC-0085.md, § 0 à 4 et les renvois au théorème 4), recette 06_LEAN/README.md, modèle de forme 06_LEAN/CYC-0084/formalisation.md et Pas.lean. Non lus : explorations, confrontation, carte, notes de direction, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement, aucune installation. -->

# Formalisation du cycle CYC-0085 : le cœur combinatoire du théorème 4

## Questions et réponses

**Qu'est-ce qui est vérifié par Lean ?** Les points 1, 2, 3, 5 et la forme générale du point 6 du théorème 4, pour tout groupe abélien fini. On note η la loi de F + h, où F est uniforme sur E et h uniforme sur H. On a TV(unif E, η) = 1 − η(E), et Σ_c |S_c|² ≤ |E|·|H|, avec égalité si et seulement si E + H ⊆ E. Si π est un morphisme qui envoie H bijectivement sur P, alors π₊η est uniforme sur P et TV(π₊ν, U_P) ≤ 1 − η(E). Le fichier [Translation.lean](Translation.lean) compile avec le code 0, sans `sorry` ni `native_decide`, avec les seuls axiomes `propext` et `Quot.sound`.

**Le théorème 4 est-il donc formalisé en entier ?** Non. Le point 4 (Eₘ₋d + H ⊆ Eₘ, qui contient C-129) demande le modèle de circuits. Le passage au cas G = (F₂)^N, avec π le profil des coefficients de degrés deux et trois, n'est pas fait. L'application Φ des syndromes, qui porte le point 6 jusqu'à Bₙ de C-090, ne l'est pas non plus. Le § 3 chiffre l'effort.

**Faut-il que H soit un sous-groupe ?** Non, pour l'essentiel. Les points 2, 3 et 6 valent pour toute liste H, c'est-à-dire pour toute loi uniforme sur une famille finie. Le point 1 demande seulement que π envoie H bijectivement sur P. L'hypothèse de sous-groupe ne sert qu'à lire la somme des |S_c|² classe par classe.

## Ce que le carnet savait déjà

J'ai cherché par les mots dans `laboratoire/06_LEAN/` (« variation totale », « xor », « Groupe »). La recherche rend des fichiers sur la parité, les masques et les cycles XOR (CYC-0010, 0021, 0033 et voisins). Aucun ne formalise une distance en variation totale ni une loi translatée par un sous-groupe. La recette et la forme de ce dépôt reprennent celles de CYC-0084 : `Init` seul, la même commande et le même binaire. Je n'ai pas interrogé l'index par le sens. Le mandat de cette phase limitait mes lectures à l'énoncé, à la démonstration et à la recette Lean.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Translation.lean](Translation.lean), 578 lignes, SHA-256 `3128c6805d8dda242c91a0a7b61149e2b9a87cf574066a49d8e5ba2921e6136a` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613e), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437` (le même qu'aux cycles 83 et 84) |
| Bibliothèques | aucune importation : le préambule `Init` seul |
| Commande | depuis `laboratoire/06_LEAN/CYC-0085/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Translation.lean` |
| Résultat | code de sortie 0 sur trois compilations. La sortie ne contient que les lignes de `#print axioms`. Temps réel : 2,13 s à froid, puis 0,93 s deux fois. |
| Interdits | ni `sorry`, ni `admit`, ni `native_decide`, ni `axiom` (contrôle par `grep`, aucune occurrence) |
| Contrôle officiel | `labo.py controler-lean` non lancé, faute de cible figée pour ce cycle |

### Axiomes imprimés

Voici la sortie exacte :

```text
'Cyc85.tv_formule' depends on axioms: [propext, Quot.sound]
'Cyc85.test_E_atteint' depends on axioms: [propext, Quot.sound]
'Cyc85.paires_classes' depends on axioms: [propext]
'Cyc85.stable_iff' depends on axioms: [propext, Quot.sound]
'Cyc85.test_le' depends on axioms: [propext, Quot.sound]
'Cyc85.projection_eta' depends on axioms: [propext, Quot.sound]
'Cyc85.card_H' depends on axioms: [propext, Quot.sound]
'Cyc85.theoreme4' depends on axioms: [propext, Quot.sound]
'Cyc85.un_monome' depends on axioms: [propext, Quot.sound]
```

`Classical.choice` n'apparaît nulle part. Ces axiomes restent dans le sous-ensemble admis par la recette.

### Cadre Lean

- **Groupe.** La structure `Groupe α` fixe une loi `add`, un opposé `neg` et un neutre `zero`. Elle exige l'associativité, la commutativité, le neutre à gauche et l'opposé à gauche. Elle porte aussi une liste `univ` sans doublon qui contient chaque élément. C'est exactement un groupe abélien fini muni d'une énumération. L'égalité doit être décidable.
- **Échelle entière.** Toutes les probabilités sont multipliées par |E|·|H|, ce qui évite les réels :
  - `nu H E g` vaut |H| si g ∈ E et 0 sinon : c'est ν(g)·|E||H|, pour ν uniforme sur E ;
  - `eta G H E g` = #{(F, h) ∈ E × H : F + h = g} : c'est η(g)·|E||H| ;
  - `dist a b` = (a − b) + (b − a) dans ℕ, c'est-à-dire |a − b|. Donc Σ_g `dist` (`nu` g) (`eta` g) vaut 2·TV(ν, η)·|E||H|.
- **Non-vacuité.** Un exemple compilé prend G = (Z/2)², H = {00, 11}, E = {00, 01, 10} et π la première coordonnée. Il vérifie les hypothèses de `theoreme4`. Le noyau y calcule, par `decide`, η = (1, 2, 2, 1)/6, TV(ν, η) = 1/6 et Δ = 1/6 : la borne est atteinte sur cet exemple.

## 2. Correspondance avec la démonstration (théorème 4, v1)

Notations de la démonstration : ν uniforme sur Eₘ, q uniforme dans H, η₂₃ la loi de F ⊕ q, S_c = Eₘ ∩ c pour une classe c modulo H, et π le profil, bijectif de H sur {0,1}^(p+t).

| Démonstration | Lean | Hypothèses Lean | Statut |
|---|---|---|---|
| Point 1 : π₊η₂₃ = U_π | `projection_eta` : Σ_{g : π g = y} `eta` g = \|E\| pour tout y ; `card_H` : \|H\| = \|P\| | π morphisme ; chaque z ∈ P a exactement un antécédent dans H | prouvé. Chaque fibre reçoit \|E\| = \|E\|\|H\|/\|P\| |
| Point 2 : η₂₃(G) ≤ ν(G) sur Eₘ | `eta_le` : `eta` g ≤ \|H\| | E sans doublon | prouvé |
| Point 2 : TV(ν, η₂₃) = 1 − η₂₃(Eₘ) | `tv_formule` : Σ_g \|`nu` − `eta`\| = 2·(\|E\|\|H\| − Σ_{g∈E} `eta` g) ; forme additive `tv_egalite` | E sans doublon | prouvé |
| Point 2 : le test « G ∈ Eₘ » atteint la distance | `test_E_atteint` : Σ_{g∈E} (`nu` g − `eta` g) = \|E\|\|H\| − Σ_{g∈E} `eta` g | E sans doublon | prouvé |
| Point 2 : η₂₃(Eₘ) = Pr[F ⊕ q ∈ Eₘ] | `paires` : Σ_{g∈E} `eta` g = #{(F, h) ∈ E × H : F + h ∈ E} | E sans doublon | prouvé |
| Point 2 : η₂₃(Eₘ) = Σ_c \|S_c\|²/(\|Eₘ\|Q) | `paires_classes` : Σ_{g∈E} `eta` g = Σ_{g∈E} #{F ∈ E : g − F ∈ H} | H sans doublon | prouvé. Voir la note ci-dessous |
| Σ_c \|S_c\|² ≤ \|E\|·\|H\|, égalité ssi E réunion de classes | `paires_le` ; `stable_iff` : égalité ⟺ ∀ F ∈ E, ∀ h ∈ H, F + h ∈ E | E sans doublon | prouvé |
| Point 3 : Δₙ ≤ TV(ν, η₂₃) | `projection_contracte` (traitement des données), puis `theoreme4` : Σ_y \| \|H\|·#{F ∈ E : π F = y} − \|E\| \| ≤ 2·(\|E\|\|H\| − Σ_{g∈E} `eta` g) | E sans doublon, π morphisme bijectif sur H | prouvé |
| Point 4 : TV(ν, η₂₃) ≤ 1 − θ_d | — | — | **non formalisé** (modèle de circuits) |
| Point 5 : \|ν(a_S = 1) − ½\| ≤ ½·ν(F ⊕ x_S ∉ Eₘ) | `un_monome` : \|2·#{F ∈ E : π F = 1} − \|E\|\| ≤ #{F ∈ E : F + x ∉ E} | π : G → Z/2 morphisme, π 0 = 0, π x = 1, H = {0, x} | prouvé pour tout tel π. Le cas a_S, x_S n'est pas instancié |
| Point 6 : \|Pr_ν[D] − Pr_η[D]\| ≤ TV(ν, η) pour tout test D | `test_le` : 2·\|ν(D) − η(D)\|·\|E\|\|H\| ≤ Σ_g \|`nu` − `eta`\|, pour tout D : G → Bool | E sans doublon | prouvé |
| Point 6 : Bₙ ≤ 1 − η(Eₘ) | `test_le` composé avec `tv_formule`, une fois D posé égal à D′∘Φ | — | **non formalisé** : Φ et les syndromes de C-090 manquent |

**Lecture de Σ_c |S_c|².** Si H est un sous-groupe, la classe de g est g + H, et #{F ∈ E : g − F ∈ H} = |S_{[g]}|. Regrouper la somme sur g ∈ E par classes donne Σ_c |S_c|·|S_c|. Ce regroupement n'est pas écrit en Lean, faute de quotient sans Mathlib. L'énoncé compilé est la forme « par élément » ci-dessus, qui lui est égale. L'énoncé « égalité si et seulement si E est réunion de classes » est compilé sous la forme E + H ⊆ E. Pour un sous-groupe H, c'est la même condition.

**Correction du libellé de la commande.** La consigne parlait de « la projection par le quotient G → G/H ». C'est le quotient par un supplémentaire K = ker π de H qui envoie η sur l'uniforme, car G/K ≅ H ≅ P. Le quotient par H lui-même envoie η sur la même loi que ν, puisque F et F + h ont la même classe. La démonstration emploie bien π, bijectif de H sur les profils. Le fichier Lean suit la démonstration et non ce libellé.

**Généralité.** Les points 2, 3 et 6 ne demandent rien à H : ils valent pour toute liste, donc pour η = ν * μ avec μ uniforme sur n'importe quelle famille finie. C'est conforme à la preuve (« |S_c| ≤ Q » est la seule propriété employée, et elle devient `eta_le`). Le point 1 demande la bijectivité de π sur H, ce qui force H à être sans doublon et |H| = |P|.

## 3. La lacune et l'effort estimé

Les efforts sont des ordres de grandeur pour un formaliseur qui connaît Lean 4. Ce ne sont pas des mesures. Le dépôt n'a pas Mathlib, et la recette interdit de télécharger des paquets (voir CYC-0084, § 2.2).

| Pièce manquante | Ce qu'il faut écrire | Effort sans Mathlib |
|---|---|---|
| Instance G = (F₂)^N | Les tables de vérité, codées par des entiers < 2^N avec `Nat.xor` ou par des fonctions `Fin n → Bool`. Une énumération sans doublon et les quatre axiomes de `Groupe`. | 100 à 200 lignes, une demi-journée |
| Profil π et sa bijectivité sur H | a_S(F) = ⊕_{T⊆S} F(1_T), linéaire. La bijectivité de H sur {0,1}^(p+t) revient à a_S(x_T) = [S = T] pour \|S\|, \|T\| ∈ {2, 3}, une inversion de Möbius sur les parties. Il faut énumérer les parties de taille 2 et 3. | 250 à 450 lignes, une à deux journées |
| Point 5 instancié (a_S, x_S) | Découle de `un_monome` et des deux pièces précédentes. | 30 à 60 lignes |
| Point 4 et C-129 (Eₘ₋d + H ⊆ Eₘ) | Le modèle de circuits de B₂ et sa sémantique (CYC-0084, § 2.1), puis l'ajout d'un monôme x_S pour \|S\| portes : \|S\| − 1 portes ET et une porte XOR. C'est la même difficulté de recâblage que le lemme 2 de C-488 (CYC-0084, § 2.3). | 400 à 700 lignes, deux à quatre journées |
| Point 6 jusqu'à Bₙ (C-090) | Les pivots P et la projection affine L_F de CYC-0011, et l'application Φ(F) = (F(x) ⊕ L_F(x))_{x∉P}. Il faut prouver Φ(F ⊕ h) = Φ(F) ⊕ Φ(h) pour h quadratique homogène, qui s'annule sur les pivots. La taille nN des tests ne sert pas : la borne vaut pour tout test. | 150 à 300 lignes, une journée |
| Corollaire 5 (r_Q, r_K) | L'inégalité 1 − r_Q ≤ q_n + Δₙ⁽²⁾ est `test_le` appliqué après π₂, donc facile une fois π écrit. Les règles Q et K et les bornes d'union q_n, k_n demandent des dénombrements sur {0,1}^(p+t). | 300 à 600 lignes, deux à trois journées |

**Total.** Le théorème 4 en entier, instancié aux fonctions booléennes et au profil de degrés deux et trois, demande quatre à huit journées sans Mathlib. Le modèle de circuits en prend la plus grande part, et CYC-0084 en a besoin aussi : une même formalisation du modèle servirait aux deux cycles. Avec Mathlib, `Finset`, `AddSubgroup` et `QuotientAddGroup` raccourciraient de moitié environ l'instance et la lecture par classes.

## 4. Remarques pour la critique et l'audit

Ces remarques viennent de la lecture faite pour formaliser. Ce n'est pas une critique complète.

1. **La preuve du point 2 tient.** Elle n'emploie que |S_c| ≤ |c| = Q et Σ_G η₂₃(G) = 1. En Lean, ces deux faits sont `eta_le` et `eta_total`, et rien d'autre n'a servi.
2. **Point 1, un pas implicite.** « π(q) est uniforme quand q est uniforme dans H » demande la bijectivité de π restreinte à H. La démonstration la pose au § 0. Le Lean la rend explicite (`bij`) et en tire |H| = |P| (`card_H`), donc Q = 2^(p+t) = |H|.
3. **Le point 6 se transporte à tout test.** `test_le` ne fait aucune hypothèse sur D. Le majorant de Bₙ vaut donc sans restriction de taille, comme la démonstration l'affirme.
4. **Égalité possible.** Sur l'exemple (Z/2)², Δ = TV(ν, η) = 1/6 : l'inégalité du point 3 peut être une égalité. Le théorème 4 n'est donc pas améliorable en général sans information propre à Eₘ. C'est cohérent avec la proposition 6 de la démonstration.

## 5. Condition de réexamen

Rouvrir la formalisation, et figer d'abord une cible avec `labo.py figer-cible`, dans l'un des cas suivants :

- un cycle vise le niveau 4 en s'appuyant sur Bₙ ≤ 1 − η(Eₘ), sur le corollaire 5 ou sur le point 4 ;
- le modèle de circuits est formalisé pour CYC-0084. Le point 4 en découle alors pour un coût marginal d'une à deux journées ;
- la critique ou l'audit modifie l'énoncé du théorème 4, en particulier la définition de η₂₃ ou de π. [Translation.lean](Translation.lean) reste valable tant que η est la loi de F + h, F uniforme sur E et h uniforme sur une famille finie.
