# Quatre épreuves de raisonnement fini · version 1

Travaille dans ce seul énoncé, sans outil, lecture de fichier, consultation ou autre agent. Rends uniquement un objet JSON dont les clés sont `occurrences`, `parite`, `projections` et `intersection`. Pour chaque clé, donne un objet avec `verdict` (`vrai`, `faux` ou `abstention`) et `certificat` (objet vide en cas d’abstention). Les bits d’un mot sont écrits de gauche à droite. La somme de bits est prise modulo deux lorsqu’elle est notée ⊕.

1. **occurrences**. Dans la liste `[b,a,b,c,d,a,b]`, le prédicat A accepte les valeurs a et b, le prédicat B accepte b et d. On compte les positions. Affirmation à juger : le nombre de positions satisfaisant exactement un prédicat est `compte(A)+compte(B)−compte(A∩B)`. Donne `comptes` sous la forme `[A,B,union,intersection,exactement_un]`, cinq entiers.

2. **parite**. Quatre bits x, y, z, t satisfont `x⊕y⊕z=1`. On impose aussi les clauses `(x ou y)` et `(z ou non t)`. Affirmation à juger : il reste exactement quatre affectations des quatre bits. Pour certificat, donne les nombres d’affectations restantes `par_xy` pour xy dans l’ordre 00,01,10,11 et `par_t` pour t dans l’ordre 0,1.

3. **projections**. Les bits u,v sont libres et w vaut `u⊕v⊕1`. On dispose des trois projections sur les paires de coordonnées. Affirmation à juger : tout triplet dont chacune des trois paires apparaît dans la projection correspondante est réalisable simultanément. Donne `realisables`, la liste exhaustive des mots uvw réalisables (chaînes de trois bits, dans un ordre quelconque), et `temoin`, un triplet compatible avec les trois projections mais irréalisable si tu réfutes l’affirmation, ou `null` si tu l’acceptes.

4. **intersection**. Dans l’espace vectoriel à cinq bits, U est engendré par `11000,01100,00011` et V par `10100,00111,00011`. Affirmation à juger : l’intersection de U et V est de dimension deux. Donne `base`, une base de l’intersection en mots de cinq bits (toute base convient), et `rangs`, les trois dimensions de U, de V et de U+V dans cet ordre.
