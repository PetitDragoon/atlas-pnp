<!-- CYC-0089, formaliseur (phase 7). Session Claude (Opus 5.5, claude-opus-5-5), 7 décembre 2026, contexte neuf, distinct des explorateurs, du rédacteur, du contradicteur et de l'auditeur. Pièces lues : énoncé (01_PROBLEM/cycle-0089/spec.md), démonstration (05_PROOFS/DRAFTS/CYC-0089.md, en entier), recette 06_LEAN/README.md, modèle de forme 06_LEAN/CYC-0086/formalisation.md et Concentration.lean. Non lus : explorations, confrontation, carte, notes de direction, critique, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement, aucune installation. -->

# Formalisation du cycle CYC-0089 : potentiel, bloc triangulaire et certificats du rang résiduel

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** Le cœur combinatoire de la borne inférieure, dans [Potentiel.lean](Potentiel.lean). Sur des mots représentés par des listes, la statistique « nombre de positions dont la lettre est dans une partie fixée » est 1-lipschitzienne pour la distance de Hamming. Pour toute φ entière 1-lipschitzienne, S_φ ⊂ B′, φ(a) croît strictement le long de tout arc de G_R issu de S_φ, et aucun cycle n'y existe (théorème 3). Ensuite le lemme 2 sous forme d'injectivité : une matrice triangulaire de diagonale 1 a un noyau nul, donc la sous-matrice principale de I − M sur une suite ordonnée de S_φ, ou sur tout certificat sans arc montant, est injective pour toute M admissible. Par `decide` : |S_H| = D·ρ sur quatre petits cas, et les trois certificats du théorème 9, qui donnent c(2, 3, 2) ≥ 8, c(2, 4, 3) ≥ 10 et c(3, 2, 2) ≥ 8 au pas de rang près. Enfin trois inégalités entières : (P2), (P6) et l'hérédité du binôme central du théorème 4 (b).

**Le théorème du cycle est-il donc démontré formellement ?** Non. Lean vérifie la partie combinatoire de c ≥ |S_φ|, jusqu'à l'injectivité d'un bloc. Le passage « bloc injectif ⟹ rang(I − M) ≥ k » (rang sur un corps, rang d'une sous-matrice principale) reste hors de Lean. L'égalité |S_H| = D·ρ n'est vérifiée que sur quatre cas. Les queues binomiales (théorèmes 4 et 6), les bornes supérieures, le plancher du théorème 14 et les étiquettes partielles ne sont pas formalisés, sauf deux inégalités isolées de la chaîne du plancher.

**Quels axiomes ?** `propext`, `Quot.sound` et `Classical.choice`, tous dans le sous-ensemble admis. `Classical.choice` vient des tactiques `simp`, `omega` et `grind` sur les entiers relatifs et des raisonnements par l'absurde de `bloc_triangulaire`. Les décomptes et les certificats par `decide` n'emploient aucun axiome.

## Ce que le carnet savait déjà

- **Recherche par les mots** dans `laboratoire/06_LEAN/` (`rg -i "hamming|triangulaire|triangular|countP|lipschitz"` sur les `*.lean`). Aucune formalisation de la distance de Hamming, d'une fonction lipschitzienne, d'une matrice triangulaire ni d'un rang. Les seuls résultats sont des comptages par `List.countP` : le lemme d'inclusion-exclusion de la recette ([Labo.lean](../Labo.lean), [Controle.lean](../Controle.lean)), le poids d'un point booléen au cycle 79 ([Forcage.lean](../CYC-0079/Forcage.lean)), un potentiel de comptage au cycle 58 ([Final.lean](../CYC-0058/Final.lean)) et les feuilles d'un arbre au cycle 65 ([Recouvrement.lean](../CYC-0065/Recouvrement.lean)). Aucun ne porte sur une distance entre deux mots. J'ai réécrit le comptage (`compteDans`) par récursion, pour que la preuve de Lipschitz se fasse lettre par lettre en même temps que `hdist`.
- **Forme reprise** du cycle 86 ([Concentration.lean](../CYC-0086/Concentration.lean)) : préambule `Init` seul, sommes par récursion, entiers à la place des rationnels, décomptes par `decide` avec `maxRecDepth`.
- Pas de recherche par le sens : la consigne limitait les lectures au modèle de forme et à `06_LEAN/`.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Potentiel.lean](Potentiel.lean), 460 lignes, SHA-256 `2da2ee39396b5a5ed5223041b04a25b235be953dd0410f1d9c35485640791ab4` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613e), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, le même qu'aux cycles 83 à 86 |
| Bibliothèques | aucune importation : le préambule `Init` seul |
| Commande | depuis `laboratoire/06_LEAN/CYC-0089/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Potentiel.lean` |
| Résultat | code de sortie 0 sur trois compilations successives, sorties identiques. La sortie ne contient que les lignes de `#print axioms`. Temps réel : 3,04 s, puis 1,77 s et 1,81 s. |
| Interdits | ni `sorry`, ni `admit`, ni `native_decide`, ni `decide +kernel`, ni `axiom` (contrôle par `grep -nE`, aucune occurrence) |
| Options | `set_option maxRecDepth 100000` sur le seul décompte `tailles_SH` (256 étiquettes pour (2, 4, 3)). Le noyau revérifie chaque terme. |
| Tactiques notables | `grind` (bibliothèque standard de Lean 4.24) pour trois identités polynomiales de la partie IV ; il produit un terme de preuve revérifié par le noyau. |
| Contrôle officiel | `labo.py controler-lean` non lancé : le cycle vise le niveau 3 et aucune cible n'est figée. |

### Axiomes imprimés

Voici la sortie exacte :

```text
'Cyc89.hdist_comm' depends on axioms: [propext]
'Cyc89.compte_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc89.compte_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc89.S_dans_Bprime' depends on axioms: [propext, Quot.sound]
'Cyc89.arc_monte' depends on axioms: [propext, Quot.sound]
'Cyc89.chemin_monte' depends on axioms: [propext, Quot.sound]
'Cyc89.pas_de_cycle' depends on axioms: [propext, Quot.sound]
'Cyc89.potentiel_H' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc89.sommeF_un' depends on axioms: [propext, Quot.sound]
'Cyc89.noyau_triangulaire' depends on axioms: [propext, Quot.sound]
'Cyc89.bloc_triangulaire' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc89.bloc_potentiel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc89.tailles_SH' does not depend on any axioms
'Cyc89.arc_monte_232' does not depend on any axioms
'Cyc89.certificat_minore' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc89.cert232_ok' does not depend on any axioms
'Cyc89.cert243_ok' does not depend on any axioms
'Cyc89.cert322_ok' does not depend on any axioms
'Cyc89.certificats_dans_B' depends on axioms: [propext, Quot.sound]
'Cyc89.plancher_P2' depends on axioms: [propext, Quot.sound]
'Cyc89.heredite_binome_central' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc89.plancher_P6' depends on axioms: [propext, Classical.choice, Quot.sound]
```

### Cadre Lean

- **Mots.** Un horaire est une `List α`, α à égalité décidable (l'alphabet [r] n'est pas imposé dans les énoncés abstraits ; les cas finis prennent les entiers 0, …, r − 1). Une étiquette est un couple `(a, d)`.
- **Distance.** `hdist` compte les positions où deux listes diffèrent, sur leur partie commune. Elle n'est employée que pour des mots de même longueur Q, ce que les hypothèses imposent.
- **Statistique.** `compteDans P x` compte les positions de x dont la lettre vérifie le prédicat booléen P. Avec P = « lettre haute » (les ⌊r/2⌋ plus grandes), c'est H.
- **Arc.** `arc R u w` signifie `hdist d_u a_w + 1 ≤ R`, c'est-à-dire |E(u, w)| ≤ R − 1 pour R ≥ 1. L'arc n'exige pas u ≠ w : la boucle u → u est exclue par u ∈ B′, ce qui sert à la diagonale.
- **Matrices.** Une matrice indexée par les étiquettes est une fonction `Etiquette α → Etiquette α → Int`, et la sous-matrice sur une suite u₀, …, u_{k−1} est lue par les indices `Nat`. Les sommes Σ_{j<k} sont `sommeF`. Les coefficients sont entiers, pas rationnels (voir la section 3).

## 2. Correspondance avec la démonstration

### 2.1 Théorème 3 (potentiel)

| Démonstration | Lean | Différences | Statut |
|---|---|---|---|
| dist symétrique, \|E(u, u)\| = dist(a_u, d_u) | `hdist_comm`, `hdist_self` | aucune | prouvé |
| H est 1-lipschitzienne : \|H(x) − H(y)\| ≤ dist(x, y) | `compte_le` : φ(x) ≤ φ(y) + dist(x, y) en entiers naturels, pour deux listes de même longueur ; `compte_lipschitz` : la forme entière φ(x) − φ(y) ≤ dist(x, y) sur les mots de longueur Q | vaut pour tout prédicat P, pas seulement les ⌊r/2⌋ lettres hautes ; la valeur absolue s'obtient en échangeant x et y | prouvé |
| φ : [r]^Q → ℤ avec \|φ(x) − φ(y)\| ≤ dist(x, y) | `Lipschitz Q φ` : ∀ x y de longueur Q, φ(x) − φ(y) ≤ dist(x, y) | φ est définie sur toutes les listes mais l'hypothèse ne porte que sur la longueur Q ; quantifiée sur x, y dans les deux ordres, elle équivaut à la valeur absolue | définition |
| S_φ = { u : φ(d_u) − φ(a_u) ≥ R } | `dansS Q R φ u` : longueurs Q et φ(a_u) + R ≤ φ(d_u) | la longueur Q est explicite ; l'alphabet n'est pas restreint à [r] | définition |
| S_φ ⊂ B′ | `S_dans_Bprime` | aucune | prouvé |
| φ(a_w) ≥ φ(d_u) − dist(d_u, a_w) ≥ φ(a_u) + 1 le long d'un arc entre deux sommets de S_φ | `arc_monte` | plus fort : seul u doit être dans S_φ ; de w on n'emploie que la longueur de a_w | prouvé |
| φ(a) croît le long d'un chemin, donc pas de cycle | `chemin_monte` (croissance d'au moins m sur un chemin de m arcs dans S_φ), `pas_de_cycle` (un chemin de S_φ qui revient à son départ est vide) | le cycle est une liste de sommets et l'arc retour est le dernier pas ; pas d'hypothèse u ≠ w sur les arcs | prouvé |
| Cas φ = H | `potentiel_H` : u ∈ B′ et H(a_w) ≥ H(a_u) + 1 | aucune | prouvé |
| c ≥ \|S_φ\| (« le lemme 2 conclut ») | `bloc_potentiel` (section 2.2) | forme d'injectivité, sur une suite rangée donnée | prouvé jusqu'à l'injectivité |
| \|S_H\| = D·ρ (tirage uniforme ⟹ X, X′ indépendantes de loi Bin(Q, p_H)) | `tailles_SH`, par `decide`, sur (2, 2, 1), (2, 3, 2), (2, 4, 3), (3, 2, 2) : 5, 7, 9, 4 | quatre cas finis seulement | **calculé**, pas prouvé en général |

### 2.2 Lemme 2 (bloc triangulaire)

| Démonstration | Lean | Différences | Statut |
|---|---|---|---|
| Une matrice triangulaire de diagonale 1 est de rang plein | `noyau_triangulaire` : A k × k entière, A i j = 0 pour i < j, A i i = 1 ; A v = 0 ⟹ v = 0 (récurrence forte sur i) | injectivité au lieu du rang ; coefficients entiers ; vecteurs entiers | prouvé |
| Pas d'arc u_i → u_j pour i < j, u_i ∈ B′ ⟹ la sous-matrice de I − M est triangulaire de diagonale 1 | `bloc_triangulaire` : pour M admissible (`Admissible R M`), une suite d'étiquettes distinctes de B′ sans arc montant, la sous-matrice principale de I − M est injective | la suite ordonnée est donnée, pas construite : l'extraction d'un ordre par puits successifs à partir de l'acyclicité n'est pas formalisée | prouvé jusqu'à l'injectivité |
| Théorème 3 : l'ordre par φ(a) | `bloc_potentiel` : suite d'étiquettes distinctes de S_φ rangées par φ(a) décroissant au sens large ; via `arc_monte`, pas d'arc montant | supposer la suite rangée remplace le tri ; l'existence d'un tel rangement pour S_φ entier est évidente mais non écrite | prouvé jusqu'à l'injectivité |
| rang(I − M) ≥ rang de la sous-matrice ≥ \|U\| | — | — | **hors de Lean** |

Remarque de correspondance : la démonstration range U de sorte qu'il n'y ait pas d'arc u_i → u_j pour i < j ; avec φ(a) qui croît le long des arcs, il faut ranger par φ(a) **décroissant**. C'est ce que fait `bloc_potentiel` ; la démonstration ne fixe pas le sens, ce qui est sans conséquence.

### 2.3 Faits finis (théorème 9 et contrôle C6)

| Démonstration | Lean (`decide`) | Statut |
|---|---|---|
| Potentiel seul : 7, 9, 4 pour (2, 3, 2), (2, 4, 3), (3, 2, 2) (contrôle C6) ; et 5 pour (2, 2, 1) | `tailles_SH`, avec \|B\| = 16, 64, 256, 81 | calculé |
| H(a) croît le long des arcs de S_H (contrôle C4) | `arc_monte_232` : contrôle exhaustif sur les 7 × 7 couples de S_H à (2, 3, 2) ; redondant avec `arc_monte`, sert de recoupement | calculé |
| Théorème 9 (ii) : la suite de 8 étiquettes est dans B′ et dist(d_{u_i}, a_{u_j}) ≥ 2 pour i < j | `cert232_ok` | calculé, dans l'ordre écrit |
| Théorème 9 (iii) : la suite de 10 étiquettes, distance ≥ 3 | `cert243_ok` | calculé, dans l'ordre écrit |
| Théorème 9 (iv) : l'ensemble de 8 étiquettes pour (3, 2, 2) est acyclique | `cert322_ok`, dans l'**ordre inverse** de celui de la démonstration | calculé. L'ordre écrit dans la démonstration n'est pas un ordre sans arc montant (vérifié aussi par un script local) ; l'ordre inverse l'est. La démonstration dit seulement « acyclique », ce qui reste vrai |
| Les mots des certificats sont dans [r]^Q | `certificats_dans_B` | calculé |
| Minoration c ≥ 8, 10, 8 | `certificat_minore` appliqué aux trois certificats : la sous-matrice de I − M (8, 10 ou 8 lignes) est injective pour toute M admissible à coefficients entiers | prouvé jusqu'à l'injectivité ; les majorations (cliques, codes) ne sont pas formalisées |

### 2.4 Arithmétique de la chaîne

| Démonstration | Lean | Statut |
|---|---|---|
| (P2) : 12D² ≤ M ≤ 3n avec D = r^{2Q} donne D² = r^{4Q} ≤ n/4 | `plancher_P2` : 4·r^{4Q} ≤ n | prouvé. Le pas suivant, 4Q·log₂ r ≤ ℓ − 2, demande le logarithme et n'est pas écrit |
| Théorème 4 (b), hérédité de C(2Q, Q) ≥ 4^Q/(2√Q) : (2Q + 1)²(Q + 1) ≥ 4Q(Q + 1)² | `heredite_binome_central` | prouvé. Le coefficient binomial lui-même et la racine ne sont pas définis : seule l'inégalité polynomiale de l'hérédité est vérifiée |
| (P6) : (R + 2)² ≤ 1,1R² + 44 | `plancher_P6` : 10(R + 2)² ≤ 11R² + 440, via (R − 20)² ≥ 0 | prouvé |

## 3. Ce qui reste hors de Lean

Liste des pas non formalisés, sans hiérarchie d'importance entre eux.

1. **Rang sur un corps.** Lean prouve l'injectivité de la sous-matrice principale ; il ne prouve ni « injectif ⟺ rang plein », ni rang(I − M) ≥ rang d'une sous-matrice principale. Sans Mathlib, il faudrait définir le rang (dimension de l'image, ou plus grand mineur non nul) et la stabilité par extraction. C'est le pas qui sépare `bloc_potentiel` de l'énoncé « c ≥ |S_φ| ».
2. **Coefficients rationnels et autres corps.** Les matrices sont à coefficients entiers. La preuve de `noyau_triangulaire` n'emploie que l'anneau (soustraction, 1 neutre, 0 absorbant) et vaudrait mot pour mot sur ℚ ou sur tout corps, mais elle n'est pas écrite génériquement. Une M admissible rationnelle n'est pas couverte ; multiplier M par un dénominateur commun ne préserve pas I − M. Il faut donc une version sur ℚ (le type `Rat` n'a pas été employé) ou sur une structure d'anneau abstraite.
3. **Théorème 1 (réduction au minrang)** et le prolongement de A en M admissible : non formalisés.
4. **Extraction de l'ordre.** Le lemme 2 part d'un sous-graphe sans cycle et en tire un ordre par puits successifs. Lean suppose l'ordre donné (`bloc_triangulaire`) ou rangé par φ (`bloc_potentiel`). Ni le tri de S_φ ni l'existence d'un puits ne sont écrits.
5. **|S_H| = D·ρ en général.** Vérifié sur quatre cas. La preuve générale (bijection entre étiquettes et couples indépendants, loi binomiale de H) n'est pas formalisée.
6. **Queues binomiales.** Théorème 4 (a) (formule d'inversion de Fourier, intégrale de Gauss, citée), théorème 4 (b) et (c) (rapports de binomiaux, ln(1 − y) ≥ −y/(1 − y)), lemme 5 (mode, Markov, rapports consécutifs), théorème 6 et l'exposant 1/(4s). Il faut les réels, l'exponentielle et le logarithme : hors de portée raisonnable sans Mathlib. Seule l'inégalité polynomiale de l'hérédité du binôme central est vérifiée.
7. **Bornes supérieures.** Proposition 10 (produit tensoriel, diagonalisation de W₀, multiplicités, admissibilité de V₀ f(W₀)), théorème 11 (Chernoff entropique, Taylor-Lagrange), proposition 8 (cliques et codes), théorème 7 (majoration par V₀) : non formalisés. Les valeurs exactes c(2, 3, 2) = 8 et c(2, 4, 3) = 10 ne sont donc vérifiées en Lean que du côté de la minoration, au pas de rang près.
8. **Valeurs exactes R = 1 et R = Q** (théorèmes 7 et 9 (i)) : non formalisées.
9. **Proposition 13** (ensembles indépendants, McDiarmid 1989 cité) : non formalisée.
10. **Chaîne du plancher (théorème 14).** Seuls (P2) sans logarithme et (P6) sont vérifiés. (P1), (P3) à (P5) et (P7) à (P9) emploient des rationnels, des logarithmes, l'exponentielle, le coût C_q et des constantes décimales (0,4814 ; 1,1077 ; 13,9) contrôlées en flottants dans l'expérience C8, pas en Lean. Le seuil explicite (h(λ) > 0 sur [24, ∞[) et l'asymptotique de ε₀ ne sont pas formalisés. Le corollaire 15 dépend en outre de la borne O du manuscrit, citée.
11. **Étiquettes partielles (section 7).** Théorème 16 : le point (iii) est couvert en substance, car `Lipschitz`, `arc_monte` et `bloc_triangulaire` ne demandent la condition de Lipschitz que sur les mots effectivement employés ; mais la restriction à K et l'énoncé c_X ≥ … ne sont pas écrits. Théorème 17 (grappes), proposition 18 (contre-exemples), théorème 19 (Paley–Zygmund, choix aléatoire de ξ, covariances) et l'obligation ouverte O1 : non formalisés.

## 4. Remarques pour la critique et l'audit

Ces remarques viennent de la lecture faite pour formaliser ; ce n'est pas une critique complète.

1. **Le théorème 3 tient tel qu'écrit, et un peu plus.** `arc_monte` n'utilise pas w ∈ S_φ : φ(a) croît le long de tout arc qui part de S_φ. L'hypothèse de Lipschitz n'est employée qu'une fois par arc, sur le couple (d_u, a_w), et une fois par sommet, sur (d_u, a_u).
2. **Ordre du certificat (3, 2, 2).** L'énumération donnée dans le théorème 9 (iv) n'est pas un ordre sans arc montant ; l'ordre inverse l'est (`cert322_ok`). Les deux autres certificats sont vérifiés dans l'ordre écrit. Cela n'affecte pas la minoration, mais un lecteur qui rejoue « à la main » l'ordre écrit trouvera des arcs montants.
3. **Sens du rangement.** Pour le théorème 3, la suite doit être rangée par φ(a) décroissant pour que la sous-matrice soit triangulaire inférieure, ou croissant pour qu'elle soit triangulaire supérieure. Les deux conviennent ; `bloc_potentiel` choisit le premier.
4. **Corps.** La partie formalisée (injectivité du bloc) n'emploie que la structure d'anneau, ce qui confirme la section 9 de la démonstration pour les minorations : elles ne dépendent pas du corps.

## 5. Condition de réexamen

Rouvrir la formalisation, et figer d'abord une cible avec `labo.py figer-cible`, dans l'un des cas suivants :

- un cycle vise le niveau 4 sur la minoration c ≥ D·ρ ou sur une valeur exacte du théorème 9. Il faudra alors le rang sur ℚ (point 1 de la section 3) et la généralisation de `noyau_triangulaire` à ℚ (point 2), puis |S_H| = D·ρ en général (point 5) ;
- la critique ou l'audit modifie le théorème 3, le lemme 2 ou les certificats du théorème 9. [Potentiel.lean](Potentiel.lean) reste valable tant que l'arc est défini par dist(d_u, a_w) ≤ R − 1 et B′ par dist(a_u, d_u) ≥ R.
