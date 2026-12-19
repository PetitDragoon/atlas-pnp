# Contrôle supplémentaire du 27 novembre 2026 · Support universel

Le [script de contrôle](support_universel.py) conserve l'arbre renvoyé par `regle.selectionner` et les coordonnées du bord calculées par `executer.geometrie`. Après une feuille ou une fusion exhaustive, il remplace une table entièrement vraie par un drapeau. Deux drapeaux donnent un drapeau au parent. Tout mot du bord parent s'étend à l'union des bords enfants et les deux prolongements intérieurs sont compatibles. Le contrôle plafonne l'union à 12 variables pour matérialiser un drapeau dans une fusion mixte et à 16 pour fusionner deux tables.

| Variables publiques des parités | Bord maximal | Plus grande table construite | Affectations inspectées | Fusions de deux drapeaux |
|---:|---:|---:|---:|---:|
| 4 | 3 | 8 | 336 | 5 |
| 8 | 7 | 8 | 1 568 | 27 |
| 12 | 11 | 8 | 3 696 | 65 |
| 40 | 39 | 8 | 43 680 | 779 |
| 64 | 63 | 8 | 112 896 | 2 015 |
| 128 | 127 | 8 | 455 168 | 8 127 |

Les deux présentations, originale et permutée avec la graine 406 de la campagne, donnent SAT à chaque taille et les mêmes mesures. Le sélecteur regroupe d'abord les quatre clauses de chaque paire. Les quatre feuilles et les trois fusions locales énumèrent chacune les huit affectations du triplet. Après projection de la variable privée, tout couple public est admis. Les fusions restantes relient deux drapeaux. Les inspections comptées ici portent sur les affectations énumérées aux feuilles et aux fusions. La construction du plan, les masques de coordonnées et la détection des tables entièrement vraies demandent aussi du travail. Pour 4, 8 et 12 variables, le contrôle compare le support à la table DENSE officielle sur chacun des 47, 223 et 527 nœuds, dans les deux présentations.

**Triplets positifs.** Le premier pivot figure dans $\binom{n-1}{2}$ clauses. Le plus grand des deux enfants de ce bucket en contient au moins la moitié. Pour $n\ge4$, le pivot figure dans l'autre enfant et chaque autre variable figure dans un triplet extérieur au bucket. Toutes les variables de l'enfant sont donc sur son bord. Le mot tout à zéro échoue et le mot tout à un réussit. Si le bord a $s+1$ variables avec le pivot, il faut $\binom{s}{2}\ge\binom{n-1}{2}/2$ pour contenir ces paires distinctes. À ce nœud la variante stocke une table de $2^{s+1}$ cellules, avec $s=\Omega(n)$.

Le tri des clauses dans la règle donne une borne exacte pour $n\ge5$. Le graphe primal est une clique et le départage par identifiant donne le pivot 1. Si la largeur initiale déclenche la recherche d'un cœur, la clique entière constitue ce cœur et la règle conserve son ordre. Les $n-2$ premières clauses triées du bucket sont $(1,2,j)$ pour $j=3,\ldots,n$. L'enfant gauche contient les $\lfloor\binom{n-1}{2}/2\rfloor$ premières clauses, soit au moins $n-2$. Il a donc un bord de $n$ variables et un support non constant qui exige exactement $2^n$ cellules dans ce format.

À 8 variables, le calcul termine avec SAT, un pic de 256 cellules et 3 688 inspections. L'enfant gauche compte 256 cellules pour 10 clauses, l'enfant droit 128 pour 11 clauses. Les 111 supports du plan concordent avec DENSE. À 16 variables, l'enfant gauche compte 65 536 cellules pour 52 clauses, l'enfant droit 4 096 pour 53 clauses. Le pic observé atteint 65 536 cellules et le calcul effectue 696 320 inspections avant de rencontrer au nœud 1056 une fusion mixte sur 15 variables, hors plafond du test. Les résultats concordent entre les deux présentations.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0006/support_universel.py
```
