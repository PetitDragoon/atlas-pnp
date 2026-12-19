# CYC-0021 · Projection et incidence du masque M4

Le théorème `MasqueM4.projection` fixe une valuation des anciens noms à travers les valeurs qu’elle donne aux clauses. Un indice $i$ désigne une ancienne binaire, $x(i)$ et $y(i)$ les valeurs de ses deux littéraux signés, et la proposition `intactes` la satisfaction des autres clauses. La fonction $g(i)$ associe chaque binaire à un groupe. Les deux fonctions auxiliaires $s,t$ donnent une paire de bits frais à chaque groupe. Écrire $M$ pour la conjonction des quatre clauses du gadget. Lean établit alors

$$
\bigl(\exists s,t,\ \mathrm{intactes} \land
   \forall i,\ M(x(i),y(i),s(g(i)),t(g(i)))\bigr)
\quad\Longleftrightarrow\quad
\mathrm{intactes} \land \forall i,\ x(i)\lor y(i).
$$

Un gadget satisfait impose la vérité de son ancienne binaire. Réciproquement, poser $s=t=0$ dans tous les groupes donne un prolongement commun de toute valuation ancienne qui satisfait la formule initiale. Prendre deux groupes pour le bloc et l’extérieur donne exactement le partage de noms auxiliaires du manuscrit. Si aucune binaire n’est remplacée, l’équivalence se réduit à la satisfaction des clauses intactes. [Source Lean](Masque.lean) · [Manuscrit, § 3](../../05_PROOFS/DRAFTS/CYC-0021.md)

Le théorème `MasqueM4.incidence_nulle` porte sur les coordonnées des quatre noms dans une solution des équations d’incidence sur $\mathbb F_2$. Il établit que les quatre sommes $X+Y+S$, $X+Y+T$, $X+S+T$ et $Y+S+T$ sont simultanément nulles si et seulement si $X=Y=S=T=0$. La somme de trois bits est représentée par deux XOR successifs. Le noyau de Lean contrôle les seize quadruplets de bits.

La formalisation couvre la projection des gadgets partagés et leurs quatre équations d’incidence. Le manuscrit établit ensuite la dimension du noyau du tore entier, l’unicité du domaine, le coût du repéreur et le nombre d’occurrences retirées. L’énoncé gelé vise le niveau 3 sur ce résultat local. [Énoncé du cycle](../../01_PROBLEM/cycle-0021/spec.md) · [Règle du repéreur](../../01_PROBLEM/cycle-0021/regle.md)

## Vérification du 28 novembre 2026

Commandes exécutées depuis la racine du projet.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0021/Masque.lean
shasum -a 256 laboratoire/06_LEAN/CYC-0021/Masque.lean
```

Lean 4.24.0, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, termine avec le code 0. La commande `#print axioms` donne le résultat suivant pour chacune des déclarations.

```text
'MasqueM4.projection' does not depend on any axioms
'MasqueM4.incidence_nulle' does not depend on any axioms
```

Le SHA-256 du source est `f780b5d4d9129b9d9fc2415fdc10d629e4d4a293eea898d9edfdb0edbdd8ff52`. La déclaration principale pour `controler-lean` est `MasqueM4.projection`.
