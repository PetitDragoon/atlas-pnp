<!-- CYC-0087, formaliseur. Session Claude (Opus 5.5, claude-opus-5-5), 7 décembre 2026, contexte neuf, rôle distinct des explorateurs, du rédacteur, du contradicteur et de l'auditeur. Pièces lues : cible figée (cible.lean.txt, cible-explication.md), rapport C (03_EXPLORATION/CYC-0087-C.md, en entier), programme 07_EXPERIMENTS/CYC-0087/C/certificat_cocycle.py (lu, pas exécuté), fonction correspondance_lean de laboratoire/labo.py, modèle de forme 06_LEAN/CYC-0086/formalisation.md. La démonstration rédigée (05_PROOFS/DRAFTS/CYC-0087.md) n'existait pas pendant ce travail. Non lus : rapports A et B, confrontation, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement, aucune installation. -->

# Formalisation du cycle CYC-0087 : majorant d_NS^{𝔽₂}(G_{k,r}) ≤ 3

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** La cible figée, en entier et pour tous k, r ≥ 1. Pour chaque couple, il existe une liste de termes « coefficient entier × monôme × axiome de P(G_{k,r}) », chacun de degré au plus 3. La somme de ces termes vaut 2·T(C₀)(x) − (2k + 1) en toute valeur entière x. Le théorème `Cyc87.majorant_F2` de [Certificat.lean](Certificat.lean) a pour type le texte de [cible.lean.txt](cible.lean.txt), copié tel quel. Le fichier compile avec le code 0 sous `-DwarningAsError=true`, sans `sorry`, sans `native_decide` et sans importation.

**Par quelle preuve ?** Celle du rapport C, §2 à §4, écrite pour l'orientation montante de la cible : t(u→w) = Σ_a x_{u,a}·x_{w,a+1}. Les deux identités locales E1 (arête) et E2 (2-chemin) sont prouvées sur ℤ. Le lemme de déformation vaut pour des marches fermées quelconques de longueur 2n. La chaîne 2C₀ = W₀ → W₁ → … → W_r → Z fait monter la marche d'un niveau à chaque pas, puis l'amène à l'étoile autour de z, que E1 ramène à n. Le certificat n'utilise que les axiomes S (étiquette 0) et A (étiquette 1).

**Qu'est-ce qui reste hors de Lean ?** Le passage de la cible à la conclusion d_NS^{𝔽₂} ≤ 3. Une égalité en tout point de ℤ^m donne une égalité dans ℤ[x], qu'on réduit ensuite modulo 2. Ce passage est classique (§ 3). Le minorant d_NS ≥ 3 n'est pas dans la cible.

## Ce que le carnet savait déjà

- **Recherche par les mots** dans `laboratoire/06_LEAN/`, hors CYC-0087 :
  - « Nullstellensatz » et « coloration » : aucune occurrence.
  - « certificat » : CYC-0012, 0019, 0051, 0058 et 0084, avec d'autres objets (substitutions, pas, obstructions), sans certificat algébrique.
  - « grind » : CYC-0051, 0058 et 0088.
  - « foldl » et « List.range » : CYC-0002, 0033, 0051, 0084 et 0086. CYC-0086 (`Concentration.lean`) emploie des sommes sur listes du même genre que celles de la cible.
  - « Fin 3 » : CYC-0079 (`Forcage.lean`), dans un autre contexte.
  
  Aucune formalisation antérieure ne porte sur un certificat Nullstellensatz ou sur une identité polynomiale de 3-coloration. Les lemmes de sommes de ce fichier (`foldl_add_init`, `sumL_append`, `fs_*`) sont écrits à neuf, dans l'esprit des sommes de CYC-0086.
- **Recherche par le sens** (`mots_sens.py`, index `~/.cache/second-cerveau/pnp`, k = 10). Question posée : « Quelle formalisation Lean d'un certificat Nullstellensatz ou d'une identité polynomiale sur les entiers existe déjà ? » Réponses : la fiche [méthode polynomiale](../../../fiches/2026-11-29-methode-polynomiale.md) du 29 novembre, qui cite le Nullstellensatz comme système de preuve sans formalisation ; la fiche des relevés thêta itérés ; les veilles OpenAI 103, 119, 160 et 348 ; la fiche du blocage « une borne qui tombe quand le système monte d'un cran » du 6 décembre ; deux relevés pequalnp ; la fiche 12 (VP ≠ VNP). Aucune ne donne une formalisation réutilisable ici.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Certificat.lean](Certificat.lean), 587 lignes, SHA-256 `b1e28526a8eae3b9271b9e3cde2cf92b7aa474adcc325d7f9a0431b4734513d4` |
| Cible | [cible.lean.txt](cible.lean.txt), non modifiée, SHA-256 `bb8d8f682d747db916e802c28f821587b2e58706e04af897a78b04223f207e9e` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613eb9b6d4ec95db23e3e00af9ac6657f24b, Release), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`. C'est le binaire des cycles 83 à 86. |
| Bibliothèques | aucune importation : le préambule `Init` seul |
| Commande | depuis `laboratoire/06_LEAN/CYC-0087/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Certificat.lean` |
| Résultat | code de sortie 0 sur trois compilations. Temps réel : 4,13 s, 3,33 s et 3,65 s (environ 7,5 s de temps processeur). |
| Interdits | `grep -nE '\bsorry\b\|\badmit\b\|native_decide\|decide \+kernel\|\baxiom\b\|^import'` : aucune occurrence. La seule ligne qui contient « axioms » est le `#print axioms` final. |
| Options | aucune (`set_option` absent) |
| Contrôle officiel | `labo.py controler-lean` n'a pas été lancé : la direction s'en charge. La correspondance a été reproduite localement (§ 2.1). |

### Sortie exacte

```text
'Cyc87.majorant_F2' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Ces trois axiomes sont ceux qu'admet la recette (`AXIOMES` dans `labo.py`). `Classical.choice` vient des tactiques de la bibliothèque standard (`omega`, `grind`, `simp`), pas d'une hypothèse ajoutée.

## 2. Correspondance énoncé ↔ cible

### 2.1 Contrôle de correspondance reproduit

Dans le dossier temporaire `/tmp/session`, j'ai reconstruit les trois fichiers de `correspondance_lean` caractère pour caractère :
- `PnpCible` élabore la cible par le parseur, sous `import Lean` et `import Std` ;
- `PnpPreuve` est `Certificat.lean` ;
- `PnpVerification` contient `theorem PnpCorrespondance : PnpPropositionFigee … := @Cyc87.majorant_F2` et exige que la valeur soit la constante seule.

Chacun a été compilé avec `-DwarningAsError=true -o …olean`, avec le même `LEAN_PATH` que le script. Les trois rendent le code 0. Sortie du dernier :

```text
'PnpCorrespondance' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Un script Python confirme en plus que le texte entre `theorem majorant_F2 :` et `:= by` est identique au contenu de `cible.lean.txt`, sans son saut de ligne final.

### 2.2 Lecture de la cible

| Point | Cible | Commentaire |
|---|---|---|
| Quantificateurs | ∀ k r, 1 ≤ k → 1 ≤ r → ∃ cert, (validité de chaque terme) ∧ ∀ x, (somme) = (membre de droite) | Le certificat est choisi avant x : c'est une identité uniforme en x, pas un témoin point par point. |
| Domaine des valeurs | x : ℕ → Fin 3 → ℤ, quelconque | Toutes les valeurs entières, pas seulement les 0/1 : c'est ce qui permet le passage à ℤ[x] (§ 3). |
| Sommets | (v, i) ↦ i·(2k + 1) + v pour v < 2k + 1 et i ≤ r ; z ↦ (r + 1)(2k + 1) | Dans la preuve, (v, i) s'écrit `n * i + v` (n = 2k + 1), le même entier. Le cycle C₀ occupe les indices 0, …, 2k. |
| Degré | longueur(m) + (1 si étiquette 0, sinon 2) ≤ 3 | Les termes S du certificat ont des monômes de longueur ≤ 2, les termes A des monômes de longueur ≤ 1. Le degré 3 est atteint, par exemple par t(u→v)·S_w dans E2. |
| Arêtes | les trois cas de la cible : cycle de base au niveau 0, niveaux voisins, z relié au niveau r | `edge_lv` produit le premier cas, `edge_z1` et `edge_z2` les deux autres. |
| Étiquettes 2 et 3 (U, B) | permises | Non utilisées : le certificat n'emploie que S et A, comme le dit le rapport C (H1). |
| Cas limites | k ≥ 1, r ≥ 1 | L'hypothèse k ≥ 1 n'est pas utilisée : la preuve vaut pour tout k, y compris k = 0. L'hypothèse r ≥ 1 sert au dernier pas : le niveau r − 1 doit être relié au niveau r. L'imparité de n ne sert pas à l'identité entière, seulement à sa réduction modulo 2 (§ 3). |
| Membre de droite | 2·Σ_{v<n} Σ_a x_{v,a}·x_{v+1 mod n, a+1} − (2k + 1) | Orientation montante. Le rapport C oriente par a − 1. La preuve est réécrite directement dans l'orientation de la cible, sans passer par (E1). |

### 2.3 Structure de la preuve Lean

| Démonstration (rapport C) | Lean | Statut |
|---|---|---|
| Cadre : « f ∈ I₃ » (identité entière Σ g_p·p = f avec deg ≤ 3) | `InI3 n r f` : il existe une liste de termes valides dont la somme vaut f(x) pour tout x. Clôtures : `InI3.add`, `InI3.neg`, `InI3.sub`, `InI3.somme` (sommes finies), `InI3.congr` (égalité point par point) | prouvé |
| Termes de base m·S_u et m·A_{uv,a} | `iS`, `iA` (validité, dont la condition d'arête, et valeur) | prouvé |
| §2 (E1) : t(u→v) + t(v→u) − 1 = X_u·S_v + S_u − Σ_a A_{uv,a} | `E1` : 7 termes, identité par `grind` | prouvé pour toute arête codée uv |
| §2 (E2) : t(u→v) + t(v→w) − Ψ(u, w) ∈ I₃, Ψ(u, w) = Σ_a x_{u,a}x_{w,a} + 2·t(w→u) | `E2` : 12 termes S et 15 termes A (les R = Σ coef·x_u x_v x_w réécrits en A_{uv,a}·x_{w,c} et x_{u,a}·A_{vw,b}), identité par `grind` | prouvé pour tout 2-chemin codé u–v–w |
| §3 lemme de déformation | `deform` : pour W, W' : ℕ → ℕ qui coïncident hors des positions de parité p et dont les pas modifiés sont des arêtes, T(W) − T(W') ∈ I₃. Il s'appuie sur `T_pair` (regroupement des 2n pas en n paires centrées sur la parité p, avec décalage cyclique `fs_cyc` quand p = 0). | prouvé, pour toute marche fermée de longueur 2n, n ≥ 1 |
| §4 chaîne W₀ → … → W_r | `Ws n s j = n·lev(s, j) + j mod n`, avec lev(s, j) = s si j ≡ s (mod 2), et s − 1 sinon. `step` : T(W_s) − T(W_{s+1}) ∈ I₃ pour s + 1 ≤ r. Télescopage par récurrence dans `main`. | prouvé |
| §4 dernier pas vers z | `Zw` et `last` : T(W_r) − T(Z) ∈ I₃ | prouvé |
| §4 étoile : T(Z) = n + Σ(E1) | `star` : T(Z) − n ∈ I₃ | prouvé |
| T(W₀) = 2·T(C₀) | `T_init` (découpage de 2n en n + n), `range_foldl` (somme `List.range` de la cible = `fs`) | prouvé |
| Assemblage | `main`, puis `majorant_F2`, dont l'énoncé est la cible | prouvé |

Taille du certificat construit : 54·n termes par pas de déformation (n paires, deux E2 de 27 termes), r + 1 pas, plus 7·n termes pour l'étoile. On obtient (54(r + 1) + 7)·n termes. Les termes ne sont pas regroupés, ce qui ne change rien à la cible.

## 3. Ce qui reste hors de Lean

1. **Des points entiers à ℤ[x].** La cible dit que deux polynômes à coefficients entiers, Σ c·m·p et 2T(C₀) − (2k + 1), prennent la même valeur en tout x : ℕ → Fin 3 → ℤ. Ils ne font intervenir qu'un nombre fini de variables. Comme ℤ est un anneau intègre infini, leur différence est le polynôme nul de ℤ[x_{v,a}].
2. **Réduction modulo 2.** On réduit l'égalité dans ℤ[x] modulo 2. Le membre de droite devient 1, car 2T(C₀) ≡ 0 et −(2k + 1) ≡ 1. On obtient Σ (c mod 2)·m·p = 1 dans 𝔽₂[x], où chaque m·p est de degré ≤ 3 et chaque p est un axiome de P(G_{k,r}) : S_u, ou A pour une arête codée.
3. **Le codage du graphe.** Les arêtes de la cible doivent être celles de M_r(C_{2k+1}). La direction l'a contrôlé par programme pour 1 ≤ k, r ≤ 5, avant le gel (cible-explication.md). Lean ne le revérifie pas : la cible est prise telle quelle.
4. **Les conclusions dérivées.** d_PC ≤ d_NS ≤ 3, l'égalité d = 3 (avec le minorant du §1 du rapport C) et l'extension à tout corps de caractéristique 2 sont hors de la cible.

Les étapes 1 et 2 sont l'argument standard que la cible-explication confie à l'auditeur. Les écrire en Lean demanderait une théorie des polynômes à plusieurs variables, absente de la bibliothèque standard sans Mathlib.

## 4. Remarques pour la critique et l'audit

1. **L'identité entière ne dépend ni de l'imparité de n ni de k ≥ 1.** Elle vaut pour toute longueur de cycle de base n ≥ 1. Seule la réduction modulo 2 utilise l'imparité, qui rend −n ≡ 1. Ce point est cohérent : pour n pair, 2T(C₀) − n ≡ 0 ne réfute rien.
2. **L'orientation ne compte pas.** La preuve suit l'orientation montante de la cible, avec Ψ(u, w) = Σ_a x_{u,a}x_{w,a} + 2·t(w→u). Le rapport C prévoyait une correction par (E1) ; elle n'est pas nécessaire.
3. **Seuls S et A servent**, sans les axiomes booléens ni U. L'identité est exacte sur ℤ et vaut pour toutes les valeurs entières, pas seulement les 0/1.
4. **Le lemme de déformation est général.** `deform` ne suppose rien sur le graphe au-delà des quatre arêtes autour de chaque position modifiée. Il resservira tel quel pour d'autres familles (graphes de Mycielski d'autres cycles, autres marches), au prix de la seule condition d'arête codée.
5. **Coût mesuré.** Environ 3,3 à 4,1 s de compilation. La limite de 300 s de `correspondance_lean` est loin.
