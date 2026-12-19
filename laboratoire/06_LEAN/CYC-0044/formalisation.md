# CYC-0044 · Affectation commune sur un cercle de segments XOR

Le théorème **`Recollement44.cercle_repetition_impaire`** vérifie la fermeture de la famille principale. Pour toute liste de paires de bits publics `[(u₀,v₀), …]` et tout naturel `q`, le cercle formé en répétant ce motif `2*q+1` fois admet une affectation commune aux extrémités et un prolongement dans chaque chemin si et seulement si le XOR de tous les `uⱼ XOR vⱼ` vaut zéro. Chaque répétition réutilise les mêmes valeurs aux mêmes positions du motif. La preuve couvre en particulier la taille de motif `r ≥ 2` de l’énoncé. [Source Lean](Recollement.lean) · [Démonstration mathématique, § 4](../../05_PROOFS/DRAFTS/CYC-0044.md)

## Des équations de chemin au cercle

`segment ds g t` choisit successivement les valeurs des états sous les équations XOR de la liste `ds`, en partant de `g` et en terminant à `t`. Pour `ds = [uⱼ,vⱼ]`, la première transition choisit le milieu du chemin, la seconde atteint l’extrémité droite. La parité d’un segment vide vaut zéro et ses deux extrémités doivent coïncider.

`compatible blocs a etats b` exige exactement un couple d’états `(gᵢ,tᵢ)` par bloc. Le premier `g₀` vaut `a`, chaque `gᵢ₊₁` vaut `tᵢ` et la dernière droite vaut `b`. Chaque bloc doit en outre satisfaire `segment dsᵢ gᵢ tᵢ`. Une liste vide de blocs impose `a = b`. La définition de `cercle` choisit le point de départ et la liste entière des couples, puis exige le retour à ce point.

Par induction, `recollement_ouvert` construit une liste compatible dès que la différence entre `a` et `b` est le XOR des parités des blocs. À chaque étape il choisit le couple `(a, a XOR parite ds)` et transmet sa droite à la suite. Réciproquement, une liste compatible impose ce même XOR. En fermant le parcours, **`Recollement44.recollement_cercle`** donne l’équivalence avec une parité totale nulle pour toute liste de segments de longueurs quelconques. CYC-0040 traitait des sites de segments successifs dont les valeurs étaient déjà prescrites. Ici la liste complète des états d’interface appartient au témoin construit. [Formalisation de CYC-0040](../CYC-0040/formalisation.md)

Enfin `parite_deux_copies` retire deux répétitions du motif sans changer la parité. Pour un nombre impair de copies, il en reste une. Pour un nombre pair, `Recollement44.cercle_repetition_paire` construit une affectation compatible pour tout motif. Le cas pair donne le contrôle hors de la famille principale annoncé au § 4.

## Domaine vérifié

La correspondance commence avec les segments ordonnés, les liaisons d’égalité et les bits publics déjà fixés dans le repère de l’énoncé. Le décodage DIMACS, la reconnaissance des quartets et des liaisons, le cas des multigraphes à plusieurs circuits, la correction de l’implémentation Python et les bornes de coût sont traités dans les autres pièces du cycle. [Démonstration, § 2, 3 et 5](../../05_PROOFS/DRAFTS/CYC-0044.md)

## Reproduction

Le 28 novembre 2026, Lean 4.24.0 pour Apple Silicon, commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, a accepté la source d’empreinte SHA-256 `947f7f6cb33a5f97541d0cc46ab14bae046061479bcfe8d60dedb8a00c892c97`. Depuis la racine du projet, exécuter la commande suivante.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0044/Recollement.lean
```

```text
'Recollement44.recollement_cercle' does not depend on any axioms
'Recollement44.cercle_repetition_impaire' depends on axioms: [propext]
'Recollement44.cercle_repetition_paire' depends on axioms: [propext]
```

Deux instanciations supplémentaires ont été vérifiées avec trois copies d’un motif de taille deux. Le motif `[(1,1),(0,0)]` admet une affectation commune. Pour `[(1,0),(0,0)]`, Lean a vérifié la négation de cette existence.

Formalisation indépendante par **lean44**.
