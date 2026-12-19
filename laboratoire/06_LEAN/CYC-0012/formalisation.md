# CYC-0012 · Projection des copies privées

Le théorème principal `SubstitutionPrivee.projection_copies` établit la conservation du support sur le bord initial après une substitution simultanée. Le mot visible $b$ est fixé. Les valeurs privées conservées forment $p$ et les valeurs privées éliminées forment une famille $x$, indexée par $i$. Le certificat exigé affirme que chaque modèle de la formule entière $F(b,p,x)$ vérifie $x_i=r_i(b,p)$ pour tout $i$. Sous cette hypothèse, Lean démontre l’équivalence suivante. [Source Lean](Substitution.lean)

$$
(\exists p\,\exists x\; F(b,p,x)) \iff (\exists p\;F(b,p,r(b,p))).
$$

De gauche à droite, l’égalité des familles permet de conserver le témoin $p$. De droite à gauche, $r(b,p)$ fournit toutes les valeurs manquantes. Deux noms visibles liés entre eux conservent chacun leur coordonnée dans $b$. Les dépendances de $r$ portent uniquement sur les valeurs conservées. Cette hypothèse permet de traiter en une passe une famille de constantes, de copies et de copies complémentaires. Le lemme `projection_fibre` donne la même preuve pour une valeur privée d’un type quelconque, notamment un seul booléen.

Pour deux formes affines de partie linéaire commune $q$ et de constantes $c,d$, `signe_copie` vérifie que la première vaut la seconde décalée de $c\oplus d$. Une forme de partie linéaire nulle se réduit à sa constante. Le lemme `recuperer_clause` démontre $(C\lor h)\land(C\lor\neg h)\iff C$, y compris si $C$ est une implication. Le lemme `xor_ou_et` vérifie $u\oplus v=(u\lor v)\land\neg(u\land v)$.

La preuve porte sur la sémantique de la réécriture sous le certificat donné. Son application au programme suppose que l’extraction des paquets et la paramétrisation de Gauss produisent ce certificat, et que la réécriture réalise la substitution dans toutes les clauses du nœud. La terminaison et le coût relèvent de l’analyse de l’algorithme.

## Reproduction

Depuis la racine du projet, le 27 novembre 2026, la commande suivante a réussi avec le code 0.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0012/Substitution.lean
```

Lean 4.24.0, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`. Les sorties de `#print axioms` indiquent que `projection_copies` utilise `Quot.sound` via l’extensionalité des fonctions. Les quatre autres déclarations sont sans axiome. Empreinte SHA-256 du source `73ec756442714b8727626a6ef3b2d6722a7d41c975ff9f7456b9bc0b402070f9`.
