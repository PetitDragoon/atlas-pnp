# CYC-0038 · Localisation par composantes privées

Pour tout privé d’un bloc séparé du contexte, la composante accessible depuis ce privé est la même dans le bloc et dans la formule entière. Si le bloc est connexe et si chaque occurrence du bloc contient un privé, parcourir cette composante permet de retrouver tous ses privés, exactement ses indices d’occurrence et l’ensemble de ses ports. Le théorème principal est `Separation38.recuperation_bloc`. [Source Lean](Separation.lean)

## Modèle et hypothèses

Le type `I` représente les indices bruts. Deux lignes DIMACS identiques peuvent avoir deux indices distincts. Pour chaque indice `i`, `noms i` donne la liste ordonnée des valeurs absolues des littéraux privés de cette occurrence, avec les répétitions. Une liste vide représente notamment une ligne entièrement publique. La relation `publicDans i p` indique la présence du nom public `p`. La fonction `decouvrir` construit les arêtes en étoile depuis le premier nom privé, dans les deux sens, et ignore les boucles. `Etoile` reprend cette définition. Deux arêtes parallèles ont le même effet sur l’accessibilité. [Localiseur Python](../../07_EXPERIMENTS/CYC-0038/blocs.py)

Les prédicats `choisi i` et `interne x` désignent le bloc attendu pour énoncer sa récupération. Le parcours global utilise seulement les listes de noms. La condition `Separe` exige que chaque privé de chaque ligne choisie soit interne et que toute ligne qui contient un privé interne soit choisie. On fixe un privé interne `a`. Pour récupérer tout le bloc, on exige en plus que chacun de ses privés soit accessible depuis `a` dans les lignes choisies, et que chacune de ces lignes contienne au moins un privé. Une ligne entièrement publique échappe à ce mode de localisation.

## Chaîne de preuve

1. `Separation38.chemin_dans_bloc` procède par induction sur un chemin fini de longueur arbitraire, y compris nulle. Si l’extrémité courante est interne, l’occurrence à l’origine du prochain pas est choisie. Son autre extrémité est donc interne. Le chemin se reconstruit avec les seules arêtes du bloc.
2. `Separation38.composante_preservee` ajoute l’inclusion réciproque. Toute arête d’une ligne choisie appartient à la formule entière. Cette équivalence reste valable si le bloc possède plusieurs composantes.
3. `Separation38.recuperation_bloc` utilise la connexité pour identifier les sommets accessibles aux privés internes. Par séparation, toute ligne incidente est choisie. Le témoin privé de chaque ligne choisie assure la réciproque. En prenant les ports publics portés par ces mêmes indices, on obtient l’égalité des bords, port par port.

Les deux clauses qui copient un état privé extérieur vers un privé frais ne contiennent aucun privé interne. Les deux clauses qui copient un port vers un privé frais n’en contiennent pas davantage. Ces ajouts préservent donc la séparation. Une binaire reliant directement un privé du bloc à un privé extérieur viole cette hypothèse. L’application aux instances suppose que l’anneau initial est connexe et que chacun de ses indices touche un privé.

La formalisation commence avec les listes de noms privés déjà extraites et la relation d’incidence publique fournie. La lecture du DIMACS signé, l’exécution de la recherche en profondeur, l’ordre et les signes rendus aux ports, le filtre des gardes, le nombre de candidats, la projection par résolution et les coûts relèvent des autres pièces du cycle. Lorsque plusieurs blocs passent le filtre, le théorème s’applique à chacun de ceux qui satisfont ses hypothèses.

## Vérification

Le 28 novembre 2026, Lean 4.24.0, commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, a accepté le fichier d’empreinte SHA-256 `fe2f78154db1f6dafb300fe387509a4df2f026def1385adab3523a65c45fa409`. Depuis la racine du dépôt, la commande suivante traite tout avertissement comme une erreur.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0038/Separation.lean
```

```text
'Separation38.chemin_dans_bloc' does not depend on any axioms
'Separation38.composante_preservee' does not depend on any axioms
'Separation38.recuperation_bloc' does not depend on any axioms
```

Contribution de **lean38**, formaliseur indépendant pour CYC-0038.
