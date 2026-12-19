# CYC-0025 · Plusieurs clauses impliquées sur le tore entièrement ternaire

Le fichier de départ contient 1 592 clauses. H désigne les 25 auxiliaires en numérotation de construction. Dans chaque cas, les trois détecteurs reçoivent exclusivement la liste entière des clauses. Les étiquettes servent ensuite à confronter les domaines et leurs indices aux résultats attendus. [Campagne et graines](campagne.py) · [Tables, empreintes et indices bruts](campagne.json)

| Cas canonique | Clauses | Premier passage, H trouvé | Point fixe des paires, H trouvé | Sous-clauses minimales, H trouvé | Retraits sur H vérifié |
|---|---:|---|---|---|---:|
| Tore de départ | 1 592 | Oui | Non | Oui | 250 |
| Deux clauses historiques | 1 594 | Oui | Non | Oui | 252 |
| Deux paires sur chacun des 25 noms | 1 642 | Oui | Non | Oui | 300 |
| Implication transitive avec le seul nom 11 | 1 593 | Non | Non | Oui | 251 |
| Trois paires sur chacun des 25 noms | 1 667 | Non | Non | Oui | 325 |
| Deux relations conditionnelles incompatibles et leur clause affaiblie | 1 597 | Non | Non | Non | 251 si H fourni |

Les paires positives de l’expérience sont (−1, 7), (1, −8) et (7, −8). Chacune est une conséquence du bloc avant ajout. Les deux premières proviennent du codage des portes. La troisième se déduit de la chaîne 8 → 1 → 7. L’algorithme au point fixe prouve cette dernière paire, mais la règle gelée conserve aussi les paires contenant un littéral déjà forcé. Sur le fichier entier, 4 et 7 sont vrais dans chaque modèle. Réintroduire leurs paires avec un seul nom du tore peut annuler son indicatrice dans le noyau. Dans la variante, les deux unités sont acquises et absorbent ces paires lorsqu’elles appartiennent à la même clause. [Règle initiale](../../01_PROBLEM/cycle-0025/regle.md) · [Variante](../../01_PROBLEM/cycle-0025/variante.md)

Sur les cinq entrées positives, le rang de la nouvelle vue est 68 sur 71 colonnes. Le noyau a dimension trois. Le groupe de 25 noms est le seul à fournir une affectation satisfaisant toutes ses occurrences. Les deux autres groupes, de taille deux chacun, sont refusés par la vérification signée. Le test exprès avec (−1, 7, 11) et (−1, 7, −11) conserve les modèles mais impose deux unités contradictoires sur le domaine fourni.

### Les 2⁷⁵ sous-familles du même catalogue

Soit T le catalogue de 75 clauses obtenues en ajoutant à chacune des trois paires l’un quelconque des 25 auxiliaires positifs. Pour chaque sous-famille S de T, les acquisitions du calcul sur F ∪ S sont comprises entre celles de F et celles de F ∪ T. Cela découle par induction de la monotonie de la propagation jusqu’au conflit, de l’inclusion des clauses explicites et des paires proposées.

Aux deux extrémités, les seules unités acquises sont 4 et 7. Le nombre des paires passe de 759 à 760. La seule différence est (−8, 7) qui contient l’unité 7. Par conséquent, pour chaque clause ancienne ou du catalogue, les sous-clauses minimales disponibles sont identiques aux deux extrémités et entre elles. Chaque clause de S contribue seulement la ligne (7) ou la ligne (−8, 1), déjà présentes dans la vue de F. La matrice dédoublonnée est donc identique pour toutes les sous-familles. Le témoin tout-vrai sur H couvre les 250 occurrences anciennes et chacune des |S| occurrences supplémentaires. Aucune ancienne classe rejetée ne devient satisfaisable par ajout de contraintes. Cela prouve la découverte et le nombre exact 250 + |S| pour les 2⁷⁵ choix sur ce DIMACS. Le programme vérifie les deux extrémités et leurs inclusions. [Certificat de la famille](famille.py) · [Relevé](famille.json)

### Contre-exemple de 1 597 clauses

Quatre clauses sur quatre noms frais p, q, a, b imposent a = b quand p est faux et a ≠ b quand q est faux. Le choix p = q = vrai prolonge tout ancien modèle. La cinquième clause (p, q, 11) est impliquée par les quatre premières. Sous p = q = faux, elles donnent quatre clauses binaires incompatibles sur a et b. Aucune ne contient de littéral unitaire. La cinquième clause propage 11 à vrai, ce qui est compatible avec le tore. Les projections sur les autres paires fraîches fournissent des contre-modèles aux autres apprentissages possibles. Par induction, même la saturation avec unités n’acquiert pas (p, q). La ligne conservée coupe H en un seul nom. Le noyau de dimension quatre livre deux classes candidates, toutes deux refusées. H fourni certifie bien 251 retraits. [DIMACS adverse](tore-1597.cnf) · [Démonstration](../../05_PROOFS/DRAFTS/CYC-0025.md)

### Parité, anonymisation et rejeu

Pour les 6 cas et leurs 3 présentations (canonique, graines 25 et 1594), un solveur DPLL vérifie les seize affectations des ports sur le bloc, le fichier entier et leurs résidus. Les 1 152 décisions sur les mots du bord donnent toujours 12 mots admis sur le bloc et 4 sur le fichier entier. Ce sont, pour l’entier, 0111, 1011, 1101 et 1111 dans l’ordre des trois données puis de la garde. Dans le cas adverse, la mesure après retrait utilise le certificat du domaine fourni. Les permutations mélangent les noms, leurs signes, les occurrences et l’ordre des littéraux. Chaque indice de retrait est comparé après transport.

Depuis la racine du projet, la campagne vérifie ses résultats archivés à l’octet. Les commandes de découverte prennent le fichier entier.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0025/controles.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0025/campagne.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0025/famille.py | cmp - laboratoire/07_EXPERIMENTS/CYC-0025/famille.json
python3 -B laboratoire/07_EXPERIMENTS/CYC-0025/minimales.py --cnf laboratoire/07_EXPERIMENTS/CYC-0025/tore-1594.cnf
python3 -B laboratoire/07_EXPERIMENTS/CYC-0025/minimales.py --cnf laboratoire/07_EXPERIMENTS/CYC-0025/tore-1597.cnf
```
