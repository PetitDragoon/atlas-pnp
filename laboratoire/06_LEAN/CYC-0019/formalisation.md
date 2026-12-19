# CYC-0019 · Suppression d’une autarcie privée

Pour toute formule finie $F$, le théorème `AutarciePrivee.fibre_privee` fixe les valeurs $s$ hors d’un domaine $D$. Soit $T$ la liste des clauses de $F$ contenant au moins un nom de $D$. Un témoin commun $a$ doit fournir, dans chaque clause de $T$, un littéral de $D$ dont il satisfait le signe. Lean établit alors

$$
  \bigl(\exists u,\ u|_{V\setminus D}=s|_{V\setminus D}
                  \ \land\ u\models F\bigr)
   \iff s\models F\setminus T.
$$

La formule est une liste de clauses, chaque clause une liste de littéraux signés. Le prédicat `touche` parcourt leurs noms et `residu` filtre la liste des clauses. Les valeurs $s$ et $a$ sont représentées par des fonctions totales sur les noms. Seules les valeurs de $a$ sur $D$ entrent dans le certificat et seules celles de $s$ hors de $D$ entrent dans le membre droit de l’équivalence. Une clause vide reste dans le résidu et empêche toute satisfaction des deux côtés. Le théorème s’applique également à une formule vide. [Source Lean](Autarcie.lean)

Le lemme `AutarciePrivee.modele_ecrase` construit explicitement $u$ à partir de $s$ en lui donnant les valeurs de $a$ sur $D$. Tout littéral du résidu garde sa valeur, car son nom est hors de $D$. Dans chaque clause touchée, le littéral du certificat prend la valeur requise.

Le corollaire `AutarciePrivee.projection_bord` quantifie sur un bord $B$ disjoint de $D$ et sur un mot $b$. Il démontre que $b$ admet un prolongement à $F$ si et seulement s’il admet un prolongement au résidu. Le même prédicat de bord figure dans les deux membres, y compris pour un nom devenu inactif ou pour le bord vide. L’hypothèse de disjonction garantit que l’écrasement conserve le mot fixé.

La preuve formelle couvre un tour de suppression dès que le témoin satisfait le certificat. Le manuscrit applique ce résultat à la suite de suppressions, établit le coût de la recherche, analyse les familles d’instances et justifie l’appel au compilateur. [Règle figée](../../01_PROBLEM/cycle-0019/regle.md) · [Manuscrit, § 2 à 8](../../05_PROOFS/DRAFTS/CYC-0019.md)

## Vérification du 28 novembre 2026

Commandes exécutées depuis la racine du projet.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0019/Autarcie.lean
shasum -a 256 laboratoire/06_LEAN/CYC-0019/Autarcie.lean
```

Lean 4.24.0, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, a terminé avec le code 0. Pour chacune des trois déclarations, `#print axioms` relève `propext` et `Quot.sound`. Le SHA-256 de `Autarcie.lean` est `8c40b7f27914a9ab6813018b0cbfe53ea31e6a77f1fb4e4559ba37853be8257c`.
