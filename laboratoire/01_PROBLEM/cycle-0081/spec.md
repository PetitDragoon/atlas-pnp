# CYC-0081 · Rejeu à degré D(n) : jusqu’où la diagonalisation de la preuve d’OpenAI de VP ≠ VNP tolère-t-elle le degré ?

## Question

La preuve d’OpenAI de VP ≠ VNP (manuscrit du 23 novembre 2026, *VP and VNP are different*) borne les circuits arithmétiques qui calculent la composante de degré n d’une famille explicite f_n. Sa branche « raccourcissement » conclut par un rejeu : le circuit supposé est rejoué à l’intérieur d’un réseau, et une requête coûte environ son degré, parce qu’on suit un seul arbre d’analyse (introduction, et sections 3 et 6 à 9). Un circuit booléen, une fois arithmétisé, calcule un polynôme qui coïncide avec la cible sur {0,1}ⁿ mais dont le degré formel peut atteindre 2^(taille). Ce cycle demande **pour quelle croissance du degré D(n) l’argument donne encore une borne superpolynomiale, et quelle inégalité casse la première** quand D(n) grandit.

## Modèle et conventions

- **Source fixée.** Le texte TeX du 23 novembre, copie locale `laboratoire/02_LITERATURE/veille-vp-vnp/sources-openai/Paper.tex` (dépôt public openai/math, révision 3344da59). Les numéros de section, de lemme et d’équation renvoient à ce texte. La formalisation Lean suit une autre rédaction : ne pas mélanger les numérotations.
- **Famille de degré D.** Pour D = D(n) ≥ n, on appelle f_{n,D} une famille construite comme f_n mais de degré D : D facteurs Z_{i,x_i} par monôme, avec 2D variables et les mêmes coefficients de comptage. Toute autre généralisation proposée par un intervenant doit être définie en entier et comparée à celle-ci.
- **Ce qui change avec D.** Le degré des paramètres de l’application d’analyse (2n − 1 dans le texte), le coût d’une requête dans le rejeu, et toute borne de degré de Bézout, de Heintz ou de Hadamard où n intervient comme degré.
- **Ce qui reste fixé.** Le modèle : circuits arithmétiques non uniformes, portes +, −, ×, constantes libres, polynômes formels, circuits exacts d’abord, circuits de bord ensuite.
- **Taille visée.** Borne « superpolynomiale » : plus grande que tout polynôme en le nombre de variables 2D. La borne du texte pour D = n est exp(Ω((log n)^(5/4))).

## Résultats attendus

- **R1 · Antériorité et carnet.** Ce que le carnet savait déjà (section obligatoire). Puis le résultat connu le plus général sur les bornes inférieures de circuits arithmétiques pour des polynômes de grand degré, et sur les bornes « fonctionnelles » (circuits qui coïncident avec un polynôme sur {0,1}ⁿ seulement).
- **R2 · Budgets.** Les inégalités de budget des sections 3 et 6 à 9 réécrites avec D à la place du degré n, chacune avec son renvoi au texte. Pour chacune : la condition sur D(n) qui la maintient.
- **R3 · Seuil.** La plus grande croissance D*(n) pour laquelle toutes les inégalités tiennent encore, avec la borne obtenue, ou un encadrement ; et la première inégalité qui casse au-delà.
- **R4 · Branche sans raccourcissement.** Le même examen pour l’argument de rang sur les coupures équilibrées (section 2.1) : dépend-il du degré ?
- **R5 · Passage au booléen.** Ce que le seuil D*(n) dit du passage au booléen. Un circuit booléen de taille s donne un degré au plus 2^s : où se situe ce régime par rapport à D*(n) ? Dire ce qui, en plus du degré, sépare encore le cas booléen (partie multilinéaire, termes en x² − x, comptage modulo p).
- **R6 · Expérience.** Un programme exécutable, bibliothèque standard, qui évalue numériquement les budgets de R2 pour des valeurs de n et des croissances de D(n) (n, n log n, n², n^(log n), 2^n) et repère le premier budget qui devient négatif. Les constantes non explicites du texte sont des paramètres, et le programme montre la sensibilité du seuil à leur choix.

## Exemples limites à traiter

- D(n) = n : redonner la borne du texte.
- D(n) = n·polylog(n) et D(n) = poly(n) : la famille reste dans VNP ; la borne survit-elle ?
- D(n) = 2^n : le régime d’un circuit booléen de taille linéaire.
- Un polynôme dont la composante de degré n est la cible et qui contient en plus des termes de grand degré (cas d’un circuit booléen arithmétisé).

## Hors périmètre

Toute conclusion sur P contre NP au-delà de ce que dit R5. La validité de la preuve d’OpenAI elle-même n’est pas l’objet du cycle : on la prend comme annoncée, et l’on signale toute inégalité qui paraît fausse dès D = n.

## Réussite

Niveau 3 visé : budgets réécrits, seuil établi ou encadré, critiqués et audités, avec l’expérience numérique. Si le texte ne permet pas d’isoler le rôle du degré, le cycle le dit et donne la première étape où il devient illisible.
