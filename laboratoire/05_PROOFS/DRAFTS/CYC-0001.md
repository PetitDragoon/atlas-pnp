# Inclusion-exclusion sur les positions d’une liste

Étant donnés deux prédicats décidables P et Q, notons c(P,L) le nombre de positions de L où P est vrai. Pour chaque liste L, on a

    c(P,L) + c(Q,L) = c(P ∨ Q,L) + c(P ∧ Q,L).

Procédons par récurrence sur L. La liste vide donne 0 de part et d’autre. Supposons l’identité vraie pour la queue de la liste, et examinons sa tête x. Le supplément à ajouter au membre de gauche est la somme des indicatrices de P(x) et Q(x). Au membre de droite, il est la somme de celles de leur disjonction inclusive et de leur conjonction. Pour les cas faux/faux, vrai/faux, faux/vrai et vrai/vrai, les deux suppléments valent respectivement 0, 1, 1 et 2. L’hypothèse de récurrence et l’addition du même supplément donnent l’égalité pour la liste entière.

Une position commune aux deux prédicats explique le terme d’intersection. Chaque occurrence est un indice distinct, y compris si la même valeur figure deux fois. La décidabilité permet de calculer les indicatrices sur chaque élément.
