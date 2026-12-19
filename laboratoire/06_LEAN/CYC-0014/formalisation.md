# CYC-0014 · Substitution d’un groupe à trois ports

Le théorème principal `TroisPorts.substitution` fixe un mot du bord brut $b$. Les valeurs $s$ des autres noms conservés déterminent avec $b$ les trois bits $t$ de l’interface. Les valeurs privées $i$ figurent dans le groupe $G(t,i)$. Le résidu $R(b,s)$ peut réutiliser chacun des ports. Sous l’hypothèse que la table $Q$ est la projection exacte de $G$ pour chacun des huit mots, Lean démontre

$$
  (\exists s\,i,\ R(b,s)\land G(t(b,s),i))
  \iff (\exists s,\ R(b,s)\land Q(t(b,s))).
$$

Dans les deux sens, la preuve conserve le même $s$. Pour reconstruire les valeurs privées, elle utilise le témoin fourni par la table au mot effectivement lu sur les ports. L’équivalence vaut ainsi séparément pour chaque mot $b$, y compris pour le bord vide. [Source Lean](Projection.lean)

Le théorème `deux_groupes` construit deux témoins privés indépendants pour les mêmes valeurs $b,s$. Les trois ports d’un groupe peuvent recouper ceux de l’autre. Pour appliquer le théorème au détecteur, chaque groupe doit contenir toutes les clauses incidentes à son intérieur. Si deux groupes retenus partageaient un nom intérieur actif, une clause incidente à ce nom serait commune. Si un nom intérieur du premier était un port du second, une clause du second qui utilise ce port serait aussi dans le premier. La disjonction des ensembles de clauses retenus exclut ces deux situations. La même condition d’incidence assure que le résidu ne lit aucun intérieur éliminé. [Règle du cycle](../../01_PROBLEM/cycle-0014/regle.md)

| Déclaration | Énoncé vérifié |
| --- | --- |
| `quatre_clauses` | Les quatre clauses interdisant les mots de parité opposée à $q$ admettent exactement les triplets de parité $q$, pour les deux valeurs de $q$. |
| `projection_ou_et` | Après quantification des deux fils internes, les neuf clauses OU/ET du générateur admettent exactement les triplets de parité paire, soit $c=a\oplus b$. |
| `bits_opposes` | Pour tout littéral évalué $L$, la paire $h,\neg h$ satisfait les clauses $h\lor k\lor L$ et $\neg h\lor\neg k\lor L$. |
| `projection_garde` | L’affectation commune $h=0,k=1$ satisfait simultanément les deux clauses pour chaque $L$ d’une famille. La projection de la formule enrichie sur les anciens noms redonne la formule initiale. |

L’application au programme requiert que la recherche identifie les incidences, calcule les huit entrées de la table et maintienne le bord brut conformément à la règle. L’analyse de la recherche, sa complexité, la compilation de secours et les décisions mesurées aux nœuds relèvent des autres pièces du cycle. [Détecteur](../../07_EXPERIMENTS/CYC-0014/espaces.py)

## Vérification du 28 novembre 2026

Depuis la racine du projet, les commandes de reproduction sont

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0014/Projection.lean
shasum -a 256 laboratoire/06_LEAN/CYC-0014/Projection.lean
```

Lean 4.24.0, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, a terminé avec le code 0. Les six sorties de `#print axioms` indiquent une preuve sans axiome. L’empreinte SHA-256 du source est `3b43f701859770c9e45099695112f1d51e074438f3c53c9bbf2dc81c56d9c58a`.
