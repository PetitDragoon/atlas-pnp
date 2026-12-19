<!-- CYC-0097, formaliseur (phase 7). Session Claude (Opus 5.5, claude-opus-5-5), 15 décembre 2026, contexte neuf, rôle distinct des explorateurs, du rédacteur, de l'expérimentateur, du contradicteur et de l'auditeur. Pièces lues : AGENTS.md, 00_GOVERNANCE/QUALITY_GATES.md, énoncé (01_PROBLEM/cycle-0097/spec.md), démonstration (05_PROOFS/DRAFTS/CYC-0097.md, énoncé du théorème, § 0, § 1 et § 2.1 à 2.3), recette 06_LEAN/README.md, verifier.py, noyaux.json, code de `controler-lean` dans labo.py, modèles de forme 06_LEAN/CYC-0095/Plancher.lean (en-tête) et la formalisation de CYC-0096. Non lus : explorations, confrontation, carte, critique, notes de la direction, programmes du rédacteur, dossier Médias. Aucune opération git, aucun téléchargement, aucune requête réseau. Appels à labo.py : statut, controler-lean, lire. -->

# Formalisation du cycle CYC-0097 : le noyau d'ordre du prolongement idempotent masqué

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** Le noyau algébrique des parties 1 et 2 de la démonstration, dans un développement autonome, [Noyau.lean](Noyau.lean) (521 lignes, 43 théorèmes, préambule `Init` seul). Une structure `SAI` y décrit un semi-anneau commutatif à addition idempotente, avec l'ordre x ≼ y :⇔ x ⊞ y = y. Sont démontrés : les lemmes d'ordre L0.1 à L0.4, l'irrédondance (lemme 1.1), l'injectivité des sous-sommes d'une famille irrédondante et la borne 2^m ≤ |S| (lemme 1.2), « admissible ⇒ irrédondante » (ν ≤ β), la localisation (lemme 2.1), le carré d'une somme de préfixe et le test d'un préfixe (lemme 2.2, forme abstraite). Une dernière section instancie ces lemmes aux objets de l'énoncé : u_a comme produit des rails, H comme somme sur les couples ordonnés d'indices distincts, G_a et f̂.

**Le théorème du cycle est-il démontré formellement ?** Non. Aucune cible n'a été figée pour ce cycle, et ce développement ne revendique aucune correspondance avec l'énoncé du cycle. **Le niveau 4 n'est pas revendiqué.** Les bornes par cas (a) à (d), les exemples (Λ, 𝒫(ℤ₃), 𝒫(ℤ₄), ℤ_max, parties finies de ℤ), le circuit de H, le compte des tests, et toutes les parties 3 à 7 (jeux, restitution, version interactive, 3-SAT, nécessité des ingrédients) restent hors de Lean. La liste complète est au § 4.

**Quels axiomes ?** 17 déclarations n'emploient aucun axiome, 5 emploient `propext` seul, 16 `propext` et `Quot.sound`, 5 les trois axiomes admis. Le théorème principal `Cyc97.SAI.irredondance` emploie `propext` et `Quot.sound`. `labo.py controler-lean` l'a contrôlé avec le binaire approuvé et a enregistré son reçu.

## Ce que le carnet savait déjà

- **Par les mots, dans `laboratoire/06_LEAN/`** : `grep -rliE "idempot|irr[ée]dond"` sur les `.lean` et les `.md`. Réponses : CYC-0082 et CYC-0083, où « idempotent » qualifie un polymorphisme booléen (f(0ⁿ) = 0), sans rapport avec un semi-anneau. Aucune formalisation antérieure d'un semi-anneau idempotent ni de son ordre naturel.
- **Par les mots, dans le carnet** : `memoire.py mots "irrédondance idempotent semi-anneau Lean"` rend une seule fiche, celle du masque (15 décembre 2026), qui énonce la proposition et ne contient pas de développement formel. `memoire.py mots "Lean semi-anneau"` rend la même fiche et des familles de veille sans rapport.
- **Par le sens** : non lancée dans ce rôle. Les requêtes de fond du cycle sont celles de la démonstration (section « Ce que le carnet savait déjà »).
- **Forme reprise** des cycles 95 et 96 : préambule `Init` seul, sommes finies écrites à neuf, axiomes imprimés en fin de source, contre-épreuves par mutation hors du dépôt.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Noyau.lean](Noyau.lean), 521 lignes, SHA-256 `a93660ec025723dcb52b265a4869f919749dc9d9763762ea6ba0b2c0b8a2c342` |
| Noyau | Lean (version 4.24.0, arm64-apple-darwin23.6.0, commit 797c613eb9b6d4ec95db23e3e00af9ac6657f24b, Release), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, celui que fixe `noyaux.json` (binaire approuvé) |
| Bibliothèques | aucune importation ; ni Mathlib ni `Std` |
| Commande | depuis `laboratoire/06_LEAN/CYC-0097/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Noyau.lean` |
| Résultat | code de sortie 0, 15 décembre 2026, 0,5 s de temps réel. La sortie se compose des 43 lignes de `#print axioms` reproduites au § 3, et de rien d'autre (aucun avertissement). |
| Interdits | `grep -c "sorry\|native_decide\|^axiom\|^import" Noyau.lean` : 0. Aucune option `set_option`. |
| Contrôle officiel | depuis la racine : `python3 -B laboratoire/labo.py controler-lean --modele-rapporte claude-opus-5-5 CYC-0097 formaliseur-cyc97 "$PWD/.outils/lean-4.24.0-darwin_aarch64/bin/lean" laboratoire/06_LEAN/CYC-0097/Noyau.lean Cyc97.SAI.irredondance`. Réponse : « Preuve contrôlée par Lean et reçu enregistré. » Reçu (`labo.py lire CYC-0097 journal-lean`) : déclaration `Cyc97.SAI.irredondance`, axiomes `propext`, `Quot.sound`, SHA-256 de la source `a93660ec…c342`, SHA-256 du binaire `9544be23…b437`. Aucune cible n'est figée : le reçu ne contient pas de correspondance de cible. |

### Contre-épreuves par mutation

Quatre copies mutées, compilées hors du dépôt (`/tmp/session`), sont toutes rejetées (code 1).

| Mutation | Énoncé modifié | Rejet |
|---|---|---|
| M1 | `irredondance` sans l'hypothèse des termes croisés | la preuve n'a plus d'appui (identifiant `hcroise` inconnu) |
| M2 | `borne_cardinal` avec 2^(m+1) au lieu de 2^m | erreur de type à la conclusion |
| M3 | `localisation` sans l'hypothèse sur les termes hors de D | la preuve n'a plus d'appui |
| M4 | `scission` avec « ou » au lieu de « et » | preuve rejetée |

M1 et M3 montrent seulement que la preuve emploie l'hypothèse retirée, pas que l'énoncé muté est faux. Aucune négation d'énoncé muté n'a été démontrée.

## 2. Table des déclarations et correspondance avec la démonstration

Notations du source : `⊞` pour ⊕, `⊠` pour ⊗, `≼` pour l'ordre naturel (notations locales, pour éviter `⊕`, réservé au type somme dans le cœur de Lean). `somme l f` est ⊕_{a∈l} f(a), définie par `List.foldr` ; la somme vide vaut `zero`.

### 2.1 Structure

```lean
class SAI (S : Type u) where
  add : S → S → S
  mul : S → S → S
  zero : S
  one : S
  add_assoc : ∀ x y z : S, add (add x y) z = add x (add y z)
  add_comm : ∀ x y : S, add x y = add y x
  add_zero : ∀ x : S, add x zero = x
  add_idem : ∀ x : S, add x x = x
  mul_assoc : ∀ x y z : S, mul (mul x y) z = mul x (mul y z)
  mul_comm : ∀ x y : S, mul x y = mul y x
  mul_one : ∀ x : S, mul x one = x
  mul_add : ∀ x y z : S, mul x (add y z) = add (mul x y) (mul x z)
  mul_zero : ∀ x : S, mul x zero = zero
  zero_ne_one : zero ≠ one

def le (x y : S) : Prop := x ⊞ y = y
```

C'est la structure de l'énoncé : commutatif, 0 ≠ 1, 0 absorbant, x ⊕ x = x. La distributivité à droite et le neutre à gauche s'en déduisent (`add_mul`, `zero_add`). Aucun théorème du fichier n'emploie `zero_ne_one`, `mul_assoc` ni `mul_one` ; ces champs ne servent qu'à rendre la structure fidèle à l'énoncé.

### 2.2 Lemmes d'ordre (§ 0)

| Nom Lean | Énoncé Lean | Passage | Écart |
|---|---|---|---|
| `le_refl`, `le_antisymm`, `le_trans`, `zero_le` | x ≼ x ; x ≼ y → y ≼ x → x = y ; x ≼ y → y ≼ w → x ≼ w ; zero ≼ x | L0.1 | aucun |
| `le_iff_absorbe` | `x ≼ h ↔ h ⊞ x = h` | L0.3, première phrase | aucun |
| `monotonie` | `(w : S) (h : x ≼ y) : w ⊠ x ≼ w ⊠ y` | L0.2 | aucun ; `monotonie_droite` donne x ⊠ w ≼ y ⊠ w |
| `scission` | `x ⊞ y ≼ h ↔ (x ≼ h ∧ y ≼ h)` | L0.3 | aucun |
| `scission_somme` | `somme l f ≼ h ↔ ∀ a ∈ l, f a ≼ h` | L0.3, famille finie | famille indexée par une liste quelconque (répétitions permises) |
| `le_somme`, `mul_somme`, `somme_add`, `somme_filtre_mono` | f a ≼ somme l f si a ∈ l ; w ⊠ Σ = Σ w ⊠ · ; Σ(f ⊞ g) = Σf ⊞ Σg ; p ⇒ q sur l donne Σ_{filter p} ≼ Σ_{filter q} | outils | — |
| `distingue_iff` | `H ⊞ x ≠ H ↔ ¬ (x ≼ H)` | L0.4 | forme abstraite ; avec x = u_a ⊠ u_a c'est a ∈ D(z) ⇔ u_a² ⋠ H |

### 2.3 Irrédondance (§ 1.1)

```lean
theorem irredondance {α : Type} [DecidableEq α] (l : List α) (u : α → S) (H : S) (a : α)
    (hcroise : ∀ b ∈ l, b ≠ a → u a ⊠ u b ≼ H)
    (hcarre : ¬ (u a ⊠ u a ≼ H)) :
    ¬ (u a ≼ somme (l.filter (fun b => b ≠ a)) u)
```

Correspond au lemme 1.1 : si a ∈ D(z), alors u_a ⋠ ⊕_{b≠a} u_b. Écarts : la famille est indexée par une liste l quelconque, sans hypothèse d'absence de répétition et sans exiger a ∈ l ; H est un élément quelconque ; l'hypothèse ne porte que sur les produits croisés u_a u_b avec ce a (la démonstration utilise L0.5 sur tous les couples). L'hypothèse est donc plus faible que celle du texte, et la conclusion la même. La preuve suit le texte : monotonie (L0.2), distributivité de u_a sur la somme, scission (L0.3). Elle n'emploie pas la commutativité du produit.

| Nom Lean | Énoncé en mots | Passage |
|---|---|---|
| `irredondance_famille` | hypothèse croisée sur tous les couples distincts de l ; tout a ∈ l de carré hors de H est irrédondant | 1.1 |
| `distincts_de` | u a ⊠ u b ≼ H et u a ⊠ u a ⋠ H donnent u a ≠ u b | 1.1, premier tiret |
| `non_nul_de` | y ⊠ y ⋠ H donne y ≠ zero | 1.1, premier tiret |

### 2.4 Sous-sommes injectives et borne (§ 1.2)

```lean
def Irredondante {α : Type} [DecidableEq α] (l : List α) (u : α → S) : Prop :=
  ∀ a ∈ l, ¬ (u a ≼ somme (l.filter (fun b => b ≠ a)) u)

theorem sous_sommes_injectives {α : Type} [DecidableEq α] (l : List α) (u : α → S)
    (hirr : Irredondante l u) (I J : α → Bool)
    (heq : somme (l.filter I) u = somme (l.filter J) u) :
    ∀ a ∈ l, I a = J a

theorem borne_cardinal [DecidableEq S] (u : Nat → S) (m : Nat)
    (hirr : Irredondante (List.range m) u)
    (univ : List S) (huniv : ∀ x : S, x ∈ univ) :
    2 ^ m ≤ univ.length
```

Correspondent à l'argument « β(S) ≤ ⌊log₂|S|⌋ si S est fini » du lemme 1.2. Écarts :
- les parties de {1, …, m} sont des prédicats booléens sur la liste d'indices ; l'injectivité est énoncée comme « I et J coïncident sur l » ;
- la finitude de S s'écrit par une liste `univ` qui contient tous les éléments de S (répétitions permises, la borne est alors plus faible) ; l'égalité décidable sur S est supposée ;
- la famille est indexée par 0, …, m − 1 ; la preuve passe par la liste `masques m` des 2^m mots binaires de longueur m (`length_masques`, `nodup_masques`, `mem_masques_length`, `masque_ext`), leur image par I ↦ ⊕_{i∈I} u_i, sans répétition (`nodup_map_inj`), et un lemme des tiroirs (`tiroirs`).

```lean
def croises {α : Type} [DecidableEq α] (l : List α) (u : α → S) : S :=
  somme l (fun a => somme (l.filter (fun b => b ≠ a)) (fun b => u a ⊠ u b))

theorem admissible_irredondante {α : Type} [DecidableEq α] (l : List α) (u : α → S)
    (hadm : ∀ a ∈ l, ¬ (u a ⊠ u a ≼ croises l u)) : Irredondante l u
```

Correspond au tiret « ν(S) ≤ β(S) » du lemme 1.2. `croises l u` est la somme sur les couples ordonnés d'indices distincts. `croise_le` en est la version de L0.5.

### 2.5 Localisation (§ 2.1) et préfixes (§ 2.2)

```lean
theorem localisation {α : Type} (l : List α) (g : α → S) (H : S) (p : α → Bool)
    (hors : ∀ b ∈ l, p b = false → g b ≼ H) :
    H ⊞ somme l g = H ⊞ somme (l.filter p) g

theorem localisation_egal {α : Type} (l : List α) (g : α → S) (H : S) (p f f' : α → Bool)
    (hors : ∀ b ∈ l, p b = false → g b ≼ H)
    (hD : ∀ a ∈ l, p a = true → f a = f' a) :
    H ⊞ somme (l.filter f) g = H ⊞ somme (l.filter f') g
```

Correspondent au lemme 2.1, premier point : f̂(z) = H(z) ⊕ ⊕_{a∈D(z), f(a)=1} u_a(z)², donc la valeur ne dépend que de f sur D(z). Le prédicat p joue D(z), ou tout ensemble qui le contient ; g joue a ↦ u_a². `localisation_f` donne la forme intermédiaire (filtre par f ∧ p). Le second point du lemme 2.1 (la valeur dépend de f(a) pour chaque a ∈ D(z)) n'est couvert que par `distingue_iff` (G_a ≠ H) ; l'égalité f̂ = G_a pour f = δ_a n'est pas formalisée.

```lean
theorem carre_somme {α : Type} (E : List α) (u : α → S) (H : S)
    (hcroise : ∀ a ∈ E, ∀ b ∈ E, a ≠ b → u a ⊠ u b ≼ H) :
    H ⊞ (somme E u ⊠ somme E u) = H ⊞ somme E (fun a => u a ⊠ u a)

theorem prefixe_vivant_iff {α : Type} (E : List α) (u : α → S) (H : S)
    (hcroise : ∀ a ∈ E, ∀ b ∈ E, a ≠ b → u a ⊠ u b ≼ H) :
    H ⊞ (somme E u ⊠ somme E u) ≠ H ↔ ∃ a ∈ E, ¬ (u a ⊠ u a ≼ H)
```

Correspondent aux deuxième et troisième tirets du lemme 2.2, avec E = ext(p) et U_p remplacé par ⊕_{a∈E} u_a. L'égalité U_p = ⊕_{a∈ext(p)} u_a (premier tiret, distributivité du produit des rails), le procédé de descente et le compte exact des tests ne sont pas formalisés.

### 2.6 Objets de l'énoncé

```lean
def uProd (Z : Nat → Bool → S) : Nat → List Bool → S
  | _, [] => one
  | i, c :: a => Z i c ⊠ uProd Z (i + 1) a
def uu (Z : Nat → Bool → S) (a : List Bool) : S := uProd Z 0 a
def H (n : Nat) (Z : Nat → Bool → S) : S := croises (masques n) (uu Z)
def G (n : Nat) (Z : Nat → Bool → S) (a : List Bool) : S := H n Z ⊞ (uu Z a ⊠ uu Z a)
def fchap (n : Nat) (Z : Nat → Bool → S) (f : List Bool → Bool) : S :=
  H n Z ⊞ somme ((masques n).filter f) (fun a => uu Z a ⊠ uu Z a)

theorem croise_le_H : a ∈ masques n → b ∈ masques n → a ≠ b → uu Z a ⊠ uu Z b ≼ H n Z
theorem D_iff (n) (Z) (a) : G n Z a ≠ H n Z ↔ ¬ (uu Z a ⊠ uu Z a ≼ H n Z)
theorem irredondance_objets (n) (Z) (a) (ha : a ∈ masques n) (hD : G n Z a ≠ H n Z) :
    ¬ (uu Z a ≼ somme ((masques n).filter (fun b => b ≠ a)) (uu Z))
theorem D_irredondante (n) (Z) (E : List (List Bool))
    (hE : ∀ a ∈ E, a ∈ masques n ∧ G n Z a ≠ H n Z) : Irredondante E (uu Z)
theorem localisation_objets (n) (Z) (p f f' : List Bool → Bool)
    (hp : ∀ a ∈ masques n, p a = false → G n Z a = H n Z)
    (hD : ∀ a ∈ masques n, p a = true → f a = f' a) :
    fchap n Z f = fchap n Z f'
```

Un point z est une famille de rails `Z : Nat → Bool → S`, Z i c étant Z_{i+1,c} (coordonnées comptées depuis 0) ; seules les coordonnées i < n servent. Un indice a ∈ {0,1}ⁿ est une liste de booléens de longueur n, et V = `masques n`. H est la somme, sur a ∈ V, de la somme sur b ∈ V, b ≠ a, de u_a u_b : c'est la somme de l'énoncé sur les couples ordonnés distincts. `D_iff` est L0.4, `croise_le_H` est L0.5, `irredondance_objets` est le lemme 1.1, `D_irredondante` sa conséquence « les u_a, a ∈ D(z), forment une famille irrédondante », et `localisation_objets` le premier point du lemme 2.1. Ces cinq énoncés n'emploient pas la forme produit de u_a : ils valent pour toute fonction a ↦ u_a.

## 3. Axiomes imprimés

```text
'Cyc97.SAI.add_left_comm' does not depend on any axioms
'Cyc97.SAI.zero_add' does not depend on any axioms
'Cyc97.SAI.add_mul' does not depend on any axioms
'Cyc97.SAI.le_refl' does not depend on any axioms
'Cyc97.SAI.le_antisymm' does not depend on any axioms
'Cyc97.SAI.le_trans' does not depend on any axioms
'Cyc97.SAI.zero_le' does not depend on any axioms
'Cyc97.SAI.le_iff_absorbe' does not depend on any axioms
'Cyc97.SAI.monotonie' does not depend on any axioms
'Cyc97.SAI.monotonie_droite' does not depend on any axioms
'Cyc97.SAI.scission' does not depend on any axioms
'Cyc97.SAI.le_add_gauche' does not depend on any axioms
'Cyc97.SAI.le_add_droite' does not depend on any axioms
'Cyc97.SAI.scission_somme' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.le_somme' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.mul_somme' does not depend on any axioms
'Cyc97.SAI.somme_add' does not depend on any axioms
'Cyc97.SAI.somme_filtre_mono' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.distingue_iff' depends on axioms: [propext]
'Cyc97.SAI.irredondance' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.irredondance_famille' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.distincts_de' does not depend on any axioms
'Cyc97.SAI.non_nul_de' does not depend on any axioms
'Cyc97.SAI.sous_sommes_injectives' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.length_masques' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.mem_masques_length' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.nodup_masques' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.tiroirs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc97.SAI.nodup_map_inj' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.masque_ext' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.borne_cardinal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc97.SAI.croise_le' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.admissible_irredondante' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.localisation' depends on axioms: [propext]
'Cyc97.SAI.localisation_f' depends on axioms: [propext]
'Cyc97.SAI.localisation_egal' depends on axioms: [propext]
'Cyc97.SAI.carre_somme' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc97.SAI.prefixe_vivant_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc97.SAI.croise_le_H' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.D_iff' depends on axioms: [propext]
'Cyc97.SAI.irredondance_objets' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.D_irredondante' depends on axioms: [propext, Quot.sound]
'Cyc97.SAI.localisation_objets' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Tous appartiennent au sous-ensemble admis par la recette (`propext`, `Classical.choice`, `Quot.sound`). `Classical.choice` vient de la tactique `omega` (`tiroirs`), de `by_cases` sur une égalité d'indices sans décidabilité (`carre_somme`) et de `Classical.byContradiction` (`prefixe_vivant_iff`, `localisation_objets`).

## 4. Ce qui n'est pas formalisé

- **Partie 1.** L0.6 (points cohérents), L0.7 (translation), L0.8 (extinction), L0.9 (monotonie en n). Les définitions de β, ν et ρ comme bornes supérieures, et la chaîne max |D(z)| ≤ ρ ≤ ν ≤ β ≤ ⌊log₂|S|⌋ comme énoncé sur ces invariants : seuls ses maillons « D(z) donne une famille irrédondante », « admissible ⇒ irrédondante » et « irrédondante de taille m ⇒ 2^m ≤ |S| » sont dans Lean, et le maillon « les valeurs sur D(z) forment une famille admissible » ne l'est pas sous ce nom. Les cas (a) chaînes, (b) applications séparantes et 𝔹^K, (c) le treillis 𝔹^K surmonté d'une chaîne, (d) treillis distributifs, Λ, 𝒫(ℤ₃), la proposition 𝒫(ℤ₄) (ν = 3, ρ = 2) et ses faits calculés, les parties finies de ℤ, ℤ_max.
- **Partie 2.** Le second point du lemme 2.1 (f̂ = G_a pour f = δ_a), l'égalité U_p = ⊕_{ext(p)} u_a, le procédé de descente et son compte exact de tests, la borne inférieure n + 1, le circuit de H en 7n − 5 portes (2.3), le nombre exact de requêtes |D(z)| et le critère de détermination de f sur D(z) (Π₃).
- **Parties 3 à 7** en entier : l'erreur optimale (1 − κ_q)/(2 − κ_q), κ_q et C_q, la symétrie des rails, la restitution (M_q, M′_q), la région (c, s) de la version interactive, l'identité de 3-SAT, les circuits de P_F, Q_F et G_F et l'extraction d'une affectation, la nécessité des ingrédients (sans masque, sans carrés, sans idempotence).
- **Les valeurs exactes sur les témoins finis** (énumérations pour n = 1 et 2) : aucune n'est rejouée dans Lean.

## Limites

- Le niveau 4 n'est pas revendiqué. Aucune cible n'est figée ; le reçu de `controler-lean` atteste la compilation de `Cyc97.SAI.irredondance` et de ses axiomes, pas une correspondance avec l'énoncé du cycle.
- Les énoncés formalisés sont des formes abstraites : famille indexée par une liste, élément H quelconque. Leur rapport aux énoncés français repose sur la lecture des tables du § 2, que seul l'auditeur peut valider.
- La finitude de S est exprimée par une liste exhaustive et l'égalité décidable sur S ; la borne `borne_cardinal` ne dit rien d'un S infini.
- Les contre-épreuves sont quatre mutations ; deux ne montrent que l'usage d'une hypothèse par la preuve. Aucune négation d'énoncé muté n'est démontrée.
- Le contrôle porte sur le binaire approuvé d'une seule machine (arm64, macOS) ; aucune copie indépendante n'a rejoué la compilation.
