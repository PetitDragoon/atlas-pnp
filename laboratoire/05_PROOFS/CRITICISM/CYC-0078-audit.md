# CYC-0078 · Audit

## Verdict

**Niveau recommandé : 3**, pour le théorème conditionnel « H, (D), (I), puis réduction correcte depuis Label Cover ; donc NP-dur sous G ». **Décision : poursuivre.** Je n'ai trouvé aucune erreur mathématique, ni à la relecture ni au calcul. Deux choses restent hors du dossier : G n'a été relu dans aucune source, et l'antériorité n'est pas établie. Le résultat ne doit pas être annoncé comme nouveau, ni comme NP-dureté inconditionnelle. Rien ici ne porte sur P contre NP.

## Maillons

| Maillon | Statut | Raison |
|---|---|---|
| H | redémontré, recalculé | Quatre quadruplets admissibles ; cas limites couverts ; aucun contre-exemple jusqu'à l'arité 8 |
| Paire transversale, trois singletons vrais au plus | redémontré, recalculé | Conséquences directes du second cas de H |
| (D) | redémontré, recalculé | (T₁, T₂, D, D) avec D ⊇ T₃, toutes tailles |
| (I), borne 4 | redémontré, recalculé | Vaut pour tout choix de famille maximale, des deux côtés |
| Mineurs, π quelconque | redémontré, recalculé | Applications non surjectives et non injectives comprises |
| Extension non normalisée | redémontré, recalculé | (f^π)° = (f°)^π ; les négations sont des polymorphismes |
| (Red) construction, OUI → OUI, NON → NON | redémontré, contrôlé sur petits cas | Sens f_v = f_u^π correct ; 1/16 correct |
| Élimination des répétitions (sept copies) | redémontré | Majorité portée par quatre copies au moins ; six copies échouent |
| G | seulement lu | Reconnu de mémoire comme standard, non relu |
| Minimalité de R pour H | redémontré, recalculé | Parité impaire ; seuil k+1 sur 3k+1 |
| Cas « tous les singletons faux » | redémontré, recalculé | Arités 5, 6, 7 |
| Sept variables, blocs (3,4) | recalculé | 128 affectations ; marginales exactes |
| Annexe, arrondi par le noyau | redémontré, recalculé | Correct tel qu'énoncé |
| Transferts | redémontré | Identité, permutation, complément |
| Symétrie par blocs m = 1, 2, 4 ; arité 9 ; les 287 695 intersections ; numéros 5.13, 21 et 10 | seulement lu | Non refaits |

## Points de preuve vérifiés

- **H.** Les quatre quadruplets sont admissibles ; le seul recouvrement est en positions 3 et 4. A∖X est une partie stricte de A, éventuellement vide, d'où l'usage de la normalisation. W peut être vide. Les cas n = 1, A = U et U∖A vide tombent dans le premier cas. B ne rencontre jamais A.
- **(I).** π(T) est forçant pour f^π et de taille au plus deux, donc rencontre toute famille maximale de f^π. Le choix arbitraire est sans effet.
- **(Red).** Ni pliage, ni idempotence, ni absence de répétition ne sont supposés. Les tables non normalisées passent par f°. Un alphabet de taille un donne l'arité un.

## Mes valeurs (code propre, entiers)

- Polymorphismes normalisés, arités 1 à 5 : **1, 3, 15, 158, 6 891**, conformes à la direction. Contrôle par énumération brute aux arités 1 à 4. Arité 6 : **7 888 947**, énumération complète, tous avec un témoin H.
- H, (D) toutes tailles, transversalité, trois singletons vrais au plus, I : 7 068 sur 7 068. Taille maximale de I : 4. Les 35 471 familles maximales sont conformes.
- Mineurs, toutes les applications [n] → [m] : n ≤ 4 et m ≤ 5, 158 237 couples dont 146 182 non surjectifs ; n = 5 et m ≤ 5, 30 492 675 couples. Chaque mineur est un polymorphisme normalisé, et toutes les paires de choix se rencontrent.
- Contre-exemple à H : recherche complète avec propagation, sans brisure de symétrie, aux arités 1 à 8. Aucune solution. Le même chercheur trouve 454 627 tables sans témoin à l'arité 5 pour R privé de 0011, parité comprise, et un contre-exemple à l'arité 7 pour R privé de 1000.
- h : polymorphisme ; a, b, c vrais, aucun singleton forçant ; a = t donne b ∨ c. Deux parmi cinq : polymorphisme, dix paires forçantes, transversal minimal 4. Deux parmi six : non. d ∨ (c ∧ parité), r de 1 à 5 : polymorphisme, r + 2 arguments essentiels, {d} forçant.
- Retraits : parité d'arité 3, 5, 7 sans 0011, seul [n] force. Seuils 2 sur 4 et 3 sur 7 pour chacun des quatre retraits.
- Sept variables : 128 affectations fautives sur 128, marginales 2/7 puis 0.
- Tous les singletons faux : 1, 6, 21 fonctions, toutes « deux parmi C ».
- Annexe : 1 442 instances ; 2 626 colorations acceptées, toutes NAE.
- Réduction : 40 petites instances. 160 étiquetages parfaits donnent 160 solutions fortes. 5 192 solutions NAE décodées, f_v = f_u^π sur 20 768 arêtes.

## Énoncé G (de mémoire, non relu)

La forme utilisée est standard : théorème PCP puis répétition parallèle de Raz. Pour tout ε > 0, un alphabet de taille constante rend NP-dur de distinguer valeur 1 et valeur au plus ε, en biparti, avec projections et complétude parfaite. Aucune différence de forme ne casse la réduction. La citation de Dinur, Guruswami, Khot et Regev n'est pas la source naturelle.

## Réserves

1. G n'est relu nulle part : la NP-dureté reste conditionnelle.
2. Antériorité non établie ; le mémoire de Daoud n'a pas été lu. Le schéma « choix borné compatible avec les mineurs » est connu ; seul le classement de ce couple pourrait être nouveau.
3. Mes contrôles de la réduction portent sur des alphabets de taille 3 au plus : ils valident le sens des identifications, pas la borne 1/16.
4. Aucune formalisation Lean : niveau 4 exclu.

## Affirmations examinées

- H : **recevable**.
- (D) : **recevable**.
- (I) : **recevable**.
- (Red) : **recevable**.
- Conclusion conditionnelle (NP-dur sous G) : **recevable**, la condition étant correctement posée ; la référence de G est **à corriger**.

## Ce qui reste ouvert

- Lire et citer l'énoncé exact de G.
- Recherche d'antériorité par un lecteur extérieur.
- Optimalité de quatre pour la seule intersection entre mineurs.
- Complexité des sous-relations strictes de R.
- Cas algorithmique général au-delà de τ = O(log N).
