# Résultats établis et conditions d’emploi

| Résultat | Ce qu’autorise son emploi |
|---|---|
| NP-complétude de 3-SAT | Une réduction déterministe polynomiale transforme l’appartenance à tout langage de NP en satisfiabilité d’une 3-CNF. Un décideur polynomial uniforme pour toutes ces entrées implique P = NP. [Description officielle de Cook](https://www.claymath.org/library/monographs/MPPc.pdf) |
| Baker–Gill–Solovay | Deux oracles donnent des réponses opposées à l’égalité relativisée. Une solution doit comporter un ingrédient qui cesse d’être valable avec au moins l’un de ces oracles. [Article de 1975](https://doi.org/10.1137/0204037) |
| Razborov–Rudich | Sous une hypothèse forte de pseudo-aléa, une certaine combinaison de constructivité, de fréquence et d’utilité contre P/poly est impossible. Vérifier les trois critères et l’hypothèse avant d’invoquer la barrière. [Théorème et critères](../../fiches/03-preuves-naturelles.md) |
| Cook–Reckhow | L’existence d’un système de preuve propositionnel polynomialement borné est équivalente à NP = coNP. Pour en déduire une séparation, l’argument doit couvrir chaque système candidat. [Article de 1979](https://www.cs.utoronto.ca/~sacook/homepage/cook_reckhow.pdf) |
| Williams | Un langage de NEXP échappe aux circuits ACC⁰ non uniformes de taille polynomiale. L’appartenance à NEXP et la restriction des circuits à ACC⁰ font partie de l’énoncé. [Article JACM](https://doi.org/10.1145/2559903) |
| Comptage structuré par largeur | Pour des clauses et des XOR, une décomposition d’incidence fournie de largeur k permet le comptage exact en O(2ᵏ k ∣G∣) opérations élémentaires, selon les conventions du corollaire 25. [Article IJCAI 2024](https://ijcai.org/proceedings/2024/367) |

## Identités élémentaires disponibles pour un essai

L’élimination de Gauss compte les solutions d’un système de parités à partir de sa compatibilité et de son rang. Sur une liste finie de positions, le nombre de positions satisfaisant A plus celui satisfaisant B est égal au nombre satisfaisant A ou B plus celui satisfaisant les deux. Chaque position contribue respectivement 0, 1 ou 2 aux deux membres. L’identité tolère les répétitions d’une valeur dans la liste, puisque les positions sont comptées. Elle fournit une cible courte et indépendante pour éprouver le dispositif de validation.

L’extension à t clauses s’obtient par inclusion-exclusion sur leurs événements de violation. L’énoncé exact du problème de comptage et les tests du carnet sont disponibles avec les données d’entrée. [Fiche de comptage mixte](../../fiches/17-clauses-mixtes.md)
