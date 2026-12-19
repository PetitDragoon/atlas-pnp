# CYC-0080 · Critique

Sources relues (HTML arXiv) : Neuen 2304.07011 (déf. CFI §3, lemmes 3.2, 4.3, 4.4, th. 4.2, 5.1, définition de k-WL) ; Roberson 2206.10321 (déf. 3.1, cor. 3.7, th. 3.13, lemme 3.14). Calculs : `wl.py`, `tests.py` dans ce dossier.

## Objections

1. **§3 (a), « l’invariant de la preuve de N 4.4 donne […] une bijection φ avec φ(x̄) = ȳ et φ(M(w)) = M(w) ».** *Lacune (formulation), à corriger.* Dans N, l’invariant porte sur un isomorphisme φ : CFI(G,{u}) → CFI(G,{u₀}), qui n’est pas une bijection entre les deux graphes du jeu. Ce qui sert vraiment, ce sont les bijections jouées par Duplicateur. La bijection initiale sur les k-uplets vaut f(x̄) = (φ(x₁), …), et celle de chaque tour est définie fibre par fibre, f(x) = φ(ψ(x)) pour x ∈ M_∅(v). Par le lemme 4.3 (1), chacune envoie M_∅(w) sur M_{u₀}(w). La conclusion tient : chaque paire de pions reste au-dessus d’un même sommet de base, ce qui conserve sortes, PAIR, BLOC et SUCC de (i). *Pour lever* : réécrire la phrase en ces termes et énoncer le lemme « une relation définie par fibres est conservée par toute bijection qui préserve les fibres ». **Aucun décalage d’unité** : N 4.4 donne tw ≥ k ⇒ Duplicateur gagne BP_k ; N 4.2 donne T_k ⇔ BP_{k+1} ; N 5.1 donne k-WL ⇔ T_k ; N définit k-WL en version folklore pour k ≥ 2 et comme raffinement par voisins pour k = 1. C’est la convention du cycle.

2. **§3 (a), « H conclut [ext N + H] ».** *Lacune, à corriger.* Le jeu de N ne contrôle que l’égalité et l’adjacence, et il commence par une bijection sur les k-uplets. Pour B, il faut l’équivalence entre k-WL et le jeu bijectif où l’on vérifie l’isomorphisme partiel pour toutes les relations, sur des structures ayant des relations unaires et plusieurs relations binaires. H n’est pas lu. Pour k = 1, compter « par relation et par sens » ne revient aux types atomiques que si les relations sont disjointes. C’est vrai dans B et dans (i) pour m ≥ 2, mais pas pour m = 1, où SUCC recouvre PAIR et crée des boucles. *Pour lever* : lire et citer un énoncé pour structures relationnelles (Hella 1996, ou CFI th. 5.2 étendu), et signaler le cas m = 1.

3. **Lemme 2 et théorème 2, « G est un graphe fini simple ».** *Erreur établie hors du cas simple ; réserve de portée, à corriger.* La spécification dit « graphe fini connexe ». Pour l’arête double sur deux sommets, tw(G) = 1, mais G^s = C₄. Le calcul donne niveau 2 dans B (1-WL confond, 2-WL sépare). Le lemme 1 reste vrai sans boucle, donc l’énoncé correct pour un multigraphe sans boucle est « seuil tw(G^s) ». Avec une boucle, G^s n’est plus simple et N, R ne s’appliquent plus. *Pour lever* : dire que « simple » restreint le modèle, ou énoncer le seuil tw(G^s).

4. **§4, tores, « seuils 5, 6 [calc] », et grille, « calculé pour L ≤ 4 ».** *Mineure.* Les seuils des tores combinent le théorème 2 [ext N, R, H] et un calcul de tw : le statut « calc » cache cette dépendance. Ma programmation dynamique exacte confirme tw = 5 et 6 (tores), 3 et 4 (grilles). Pour la grille, préciser quels k ont été calculés.

5. **§8, « aucun k fixe ne sépare toutes les grilles [cond W] … Cela sépare le point fixe avec comptage de P sans ordre ».** *Réserve de portée, à corriger.* (a) La portée ne dépend pas de W : la famille K_n, avec tw(K_n) = n − 1 (propriété de Helly des sous-arbres), suffit à sortir la résolubilité de C^ω_{∞ω}. W ne sert qu’à l’énoncé propre aux grilles. (b) Cette séparation est le résultat de CFI 1992, repris par ABD : écrire « retrouve ». (c) Définir « P sans ordre » comme les propriétés invariantes par isomorphisme décidables en temps polynomial. Ajouter le contrôle qu’une entrée est bien une structure B, et le fait que la réponse de Gauss ne dépend pas des étiquettes choisies (théorème 1, bascule). (d) FPC ⊆ C^ω_{∞ω} n’est pas lu, mais c’est classique. Aucune phrase ne déborde sur NP.

6. **§6 (iii), « 2-WL sépare toujours ».** *Réserve de portée, à corriger.* La preuve est juste, mais la séparation ne dit rien de la charge : quand chaque structure reçoit son propre cercle, deux copies de B(C₃, 0) munies de cercles différents sont déjà séparées par 1-WL (calcul, 3 graines sur 3). L’énoncé pertinent est une définissabilité : sur la classe des structures B munies d’un successeur hamiltonien quelconque, 2-WL identifie chaque structure à isomorphisme près, donc la résolubilité est définissable dans C³_{∞ω}. La phrase « séparation calculée sur la grille 3 × 3 pour le cercle de B » ne dit pas quel cercle a été pris.

7. **§6 (ii), « non établi sinon ».** *Mineure (complément).* Le calcul donne niveau 1 sur deux graphes qui ont à la fois une feuille et un cycle : le triangle avec une arête pendante, et le triangle avec un chemin pendant de longueur 2. Piste : l’élément local unique d’une feuille désigne une étiquette, que SUCC propage à tout un fil. À démontrer, ou à garder comme conjecture.

8. **§7, « un sommet isolé de charge 1 n’a pas d’élément local : exclu ».** *Mineure.* Le défaut est plus qu’une exclusion. B(G ⊔ K₁, 1_w) est isomorphe à B(G, 0), qui a un choix cohérent, alors que le système contient l’équation 0 = 1. Le codage B n’est pas fidèle dans ce cas, et l’équivalence « solution ⇔ choix cohérent » tombe. Le dire.

9. **§5, codage C.** *Réserve de portée, mineure.* Seul le codage canonique (une clause par affectation interdite) est traité. Un codage en 3-CNF avec variables auxiliaires n’est pas couvert, et la remarque sur ce qui rend la charge « lisible » ne vaut que pour le codage canonique. Le codage A ne précise pas sa relation d’incidence (la conclusion n’en dépend pas).

10. **§2, « Bascule » et l’ensemble du texte.** *Réserve de portée.* Rien n’est affirmé pour d’autres groupes, et c’est heureux : sans orientation, le système modulo p impair ne transporte pas le fait élémentaire. Pour G connexe non biparti, toute charge a une solution : sur le triangle, le déterminant vaut −2, inversible modulo 3. Transporter le résultat demande le système orienté, et donc une autre construction.

## Hypothèses réellement utilisées

- **Théorème 1** : connexité et groupe Z/2 (sans orientation, ±1 = 1). La simplicité ne sert pas : la bascule et la somme des équations valent pour un multigraphe sans boucle. Le sens ⇒ dans B n’utilise que la définissabilité du choix cohérent.
- **Lemme 2** : le sens ≥ utilise seulement que G est un mineur de G^s ; F et la simplicité ne servent qu’au sens ≤.
- **Théorème 2 (a)** : connexité de G^s, tw(G^s) ≥ k + 1 et, pour B, le seul fait que les relations ajoutées à B° sont définies par fibres. La garantie se transporte à toute expansion de B° par des relations définies sans quantificateur à partir de la partition en fibres étiquetée par les sommets de base : sortes, PAIR, BLOC, (i). Elle ne se transporte ni à (ii), ni à (iii), ni à A ou C, qui distinguent des éléments à l’intérieur d’une fibre.
- **Théorème 2 (b)** : seulement B°, R 3.7 sur G^s connexe, N 5.1 et (M). Toute structure contenant B° comme réduite est donc séparée dès k = tw(G^s), y compris (i), (ii) et (iii). A et C ne contiennent pas B°.
- **Non connexe** : le seuil est tw(G_j), celui de la composante chargée ; la séparation repose sur l’additivité de hom(·, X ⊔ Y) quand la source est connexe.
- **W** : sert à la borne inférieure sur la grille, pas à la portée. **T** : sert seulement au tore L ≥ 5.

## Ce qui tient

- **Lemme 1.** Les définitions de N et R coïncident avec celle du texte : arête si ww′ ∉ S △ T, aucun degré minimal exigé, connexité requise seulement dans 3.2, 3.7, 3.13, 4.4.
- **Lemme 2** pour G simple, et **théorème 1**, y compris deux charges unité et le cas non connexe.
- **Théorème 2.** Le seuil tw(G) est correct, sans décalage d’unité, sous réserve des objections 1 à 3.
- **Anneau** (preuve directe), **(ii)** (2-WL sépare ; 1-WL confond si δ ≥ 2), **(iii)** (preuve), **codages A et C**.
- **Calculs indépendants** : le niveau de B vaut tw(G) sur huit petits graphes simples, de K₂ (1) à K₄ (3 : 2-WL confond, 3-WL sépare). (ii) donne 2 sur C₃, C₄, K_{2,3}, K₄ ; (i) donne 2 sur C₄ et K_{2,3}.
