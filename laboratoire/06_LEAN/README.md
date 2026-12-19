# Vérification formelle du lemme d’inclusion-exclusion

Le projet utilise Lean 4.24.0 et sa bibliothèque standard. Pour tout type, deux prédicats décidables et une liste finie, la somme des deux comptes individuels vaut le compte de l’union plus celui de l’intersection. Chaque position contribue, y compris les répétitions. [Théorème](Labo.lean) · [Énoncé cible avec le comptage natif de Lean](Controle.lean)

## Rejouer la recette

Depuis le dossier PNP, exécuter la commande suivante.

```sh
python3 laboratoire/06_LEAN/verifier.py
```

Le script sélectionne la distribution Apple Silicon placée dans `.outils` ou une installation de Lean accessible dans le PATH. La variable `PNP_LEAN_BIN` permet de désigner le dossier qui contient `lean` et `lake`. Le projet fixe la version dans [lean-toolchain](lean-toolchain). Les sources n’importent que la bibliothèque standard. Lake peut construire ce projet localement sans télécharger de paquets.

Le programme compile le projet, contrôle la définition native `List.countP` dans un second fichier, puis lit les axiomes du théorème. Il accepte un sous-ensemble des trois axiomes usuels de Lean, `propext`, `Classical.choice` et `Quot.sound`. Enfin il compile un exemple vrai sur deux positions identiques puis retire le terme d’intersection. Le second énoncé implique 4 = 2. Le contrôle exige la réfutation de cette proposition par la tactique `decide`.

## Provenance de la distribution

L’installation locale utilise l’archive officielle `lean-4.24.0-darwin_aarch64.tar.zst`. Son SHA-256 publié par GitHub est `17ee554702c199fc03f37b1c3708245671c93f5d932dcff55a03fa6cdb5e5adf`. Les métadonnées de la publication indiquent 445 109 541 octets pour cette archive. Sur un autre système, la même publication fournit les binaires adaptés à la machine. [Publication officielle de Lean](https://github.com/leanprover/lean4/releases/tag/v4.24.0) · [Métadonnées et empreintes](https://api.github.com/repos/leanprover/lean4/releases/tags/v4.24.0)

Le [reçu de recette](RECETTE.txt) conserve la version du compilateur, les axiomes effectivement imprimés et l’empreinte de la source vérifiée le 27 novembre 2026.
