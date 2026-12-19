# CYC-0025 · Équivalence des modèles après remplacement des clauses

## Remplacement simultané

Le théorème `ClausesImpliquees.remplacement_simultane` indexe les occurrences de la formule d’origine $F$ par un type arbitraire $I$. Pour chaque occurrence $C_i$, la vue contient une liste non vide $R_i$ de sous-clauses. Une occurrence intacte donne $R_i=[C_i]$. La liste peut aussi contenir plusieurs sous-clauses issues de la même occurrence. Chaque littéral d’une sous-clause doit appartenir à $C_i$, et chaque modèle de **toute la formule d’origine** doit satisfaire chacune des sous-clauses retenues. [Source Lean](Clauses.lean)

Sous ces hypothèses, pour toute valuation $v$, Lean établit

$$
v\models F \quad\Longleftrightarrow\quad
\forall i\in I,\ \forall D\in R_i,\ v\models D.
$$

Le sens direct applique l’implication globale à chaque sous-clause. Pour le retour, on fixe une occurrence $C_i$. Sa liste contient au moins une clause $D$. La satisfaction de $D$ fournit un littéral vrai, et son appartenance à $C_i$ prouve que l’occurrence d’origine est satisfaite. L’argument s’applique aussi aux unités et aux clauses vides. La liste $[\varnothing]$ représente une occurrence vide conservée.

Dans la règle du cycle, la correction de la propagation et l’induction sur les tours doivent fournir l’hypothèse d’implication globale. La formalisation porte sur la transformation qui suit cette étape. La découverte du domaine par le noyau, la vérification sur occurrences brutes et la borne polynomiale relèvent de la démonstration du cycle. [Règle de découverte](../../01_PROBLEM/cycle-0025/regle.md) · [Énoncé](../../01_PROBLEM/cycle-0025/spec.md)

## Projection du témoin à deux gardes

Le prédicat `Gardes p q a b` est la conjonction des quatre clauses $(p\lor\neg a\lor b)$, $(p\lor a\lor\neg b)$, $(q\lor a\lor b)$ et $(q\lor\neg a\lor\neg b)$. Le théorème `ClausesImpliquees.sens_des_gardes` établit que les deux conditions $p=0\Rightarrow a=b$ et $q=0\Rightarrow a\ne b$ caractérisent exactement cette conjonction.

Le théorème `ClausesImpliquees.projection_des_gardes` établit que la paire $(p,q)$ admet un prolongement si et seulement si $p\lor q$ vaut vrai. La paire $(0,0)$ impose simultanément l’égalité et l’inégalité. Dans les trois autres cas, le choix $a=0$, $b=\neg q$ fournit un prolongement. Ces deux déclarations portent sur le gadget à quatre variables. Sa combinaison avec le tore et le comportement de la règle de découverte sur le fichier complet font l’objet des vérifications du cycle.

## Vérification du 28 novembre 2026

Depuis la racine du projet, les deux commandes suivantes reproduisent le contrôle et le calcul de l’empreinte.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0025/Clauses.lean
shasum -a 256 laboratoire/06_LEAN/CYC-0025/Clauses.lean
```

Lean 4.24.0 (révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`) termine avec le code 0. Les trois commandes `#print axioms` rapportent que chaque déclaration est indépendante de tout axiome. Le SHA-256 du fichier Lean est `195913c54efb210accb36391a32f9d76ac0dfcfd7bb5b65bf8a4506342b024ee`. La déclaration principale pour `controler-lean` est `ClausesImpliquees.remplacement_simultane`.
