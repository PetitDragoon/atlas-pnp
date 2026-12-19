# Résultats · test des corbeaux (4 décembre 2026)

Application du [protocole gelé](protocole.md) (empreinte ea9e190b…, `EMPREINTE.txt`). Le [journal](journal.md) consigne chaque étape et les deux lectures strictes faites en cours de route.

## Questions et réponses

**Le catalogue des outils rapporte-t-il des corbeaux ?** Oui, à la lettre de la table gelée. Trois blocages reçoivent au moins un outil jugé fort à l'aveugle, que le carnet ne nommait pas et que la page confirme : la longueur 49, les recouvrements et le point d'appui. Aucun leurre n'est jugé fort.

**Faut-il nuancer ?** Oui. Au point d'appui, la fiche du blocage décrit déjà en mots le critère retrouvé, sans le nommer, et le cycle 78 l'a employé. Ce corbeau ne rapporte donc rien de neuf. En substance, il y a deux corbeaux, ce qui correspond à la deuxième ligne de la table (« corbeaux isolés »).

**Qu'apporte le plus net ?** Pour la longueur 49, deux outils élémentaires du catalogue et une inégalité classique du cube démontreraient que la masse θₙ tend vers zéro. La fiche ne portait qu'une estimation non vérifiée sur ce point. C'est un sous-problème, à vérifier dans un cycle.

## Chiffres

| Bras | Paires | Fortes | Attendues | Faibles |
|---|---|---|---|---|
| T · tri par un contexte Claude neuf | 8 | **5 (62,5 %)** | 1 | 2 |
| R · 4 premiers du classement automatique | 36 | 1 (2,8 %) | 27 | 8 |
| L · leurres | 18 | 0 | 0 | 18 |

- Aucune paire n'est commune à T et à R.
- Contrôle « déjà connu », à la lettre : aucune paire forte ne l'est.
- Lecture sur la page : les 5 outils forts du bras T sont fidèles ; l'outil fort du bras R est imprécis (un exposant laissé « [à compléter] » qui se lit sur la page).
- Lecture complémentaire : F_R = 2,8 % < F_T − 10 points, donc le tri ajoute beaucoup au classement automatique.

## Les corbeaux

| Blocage | Paire | Outil (source, page PDF) | Ce que le juge écrit | Avis du relecteur (ne décide pas) |
|---|---|---|---|---|
| 1 · longueur 49 | X001 | Modifier une valeur d'une table coûte au plus une constante fois n portes (Jukna 2012, p. 43) | Avec d de l'ordre de n³, chaque table de E_(m−d) a ses N voisins dans E_m. | Correct. Les définitions concordent avec C-129 et C-133. |
| 1 · longueur 49 | X007 | Au plus s^(3s) circuits de taille s (Arora 2009, p. 123) | log₂ \|E_m\| = O(m log m) = o(N). | Correct. |
| 5 · recouvrements | X031 | Arbre DPLL (Krajíček 2019, p. 112) | Les feuilles partitionnent les affectations en sous-cubes, chacun en violation d'une règle. | Correct. L'arbre peut être exponentiel `[Inférence]`. |
| 5 · recouvrements | X030 | Programme de branchement de taille au plus celle d'une réfutation par résolution (Krajíček 2019, p. 115) | Les sorties découpent les affectations en paquets disjoints. | Correct. Il suppose une réfutation courte, et les paquets ne sont pas des sous-cubes. |
| 8 · point d'appui | X051 | Sélection bornée qui se rencontre le long des chaînes de mineurs (Krokhin 2022, p. 22) | Le reste est d'exhiber une telle sélection pour (A, OU₅). | En partie : il faut justifier la restriction aux polymorphismes pliés et idempotents. **En substance déjà connu** (voir le journal). |

Paire forte hors bras T, qui ne compte pas pour la décision : X041, prédiction et indiscernabilité (Arora 2009, p. 210), pour le blocage des indiscernables. Le relecteur la juge correcte en partie : le reste demanderait un générateur pseudo-aléatoire inconditionnel, qui entraînerait déjà P ≠ NP `[Inférence]`.

**L'argument du blocage 1, tel que le relecteur l'a vérifié.**
1. Pour tout ensemble S non vide de sommets du cube de dimension D, le nombre d'arêtes internes est au plus (|S|/2)·log₂|S|. C'est l'inégalité isopérimétrique des arêtes (Harper 1964, Bernstein 1967, Hart 1976), citée de mémoire et non relue.
2. Appliquée à S = E_m avec D = N, elle donne N·|E_(m−d)| ≤ |E_m|·log₂|E_m|.
3. Donc θₙ = O(2^(−(1−β)n)), qui tend vers zéro.

Portée `[Inférence]` : cela vide la masse que garantit C-133, mais ne dit rien de B_n + R_n.

## Décision (table gelée)

| Lecture | B | Ligne de la table | Décision |
|---|---|---|---|
| À la lettre du protocole | 3 | Première | Le catalogue rapporte des corbeaux. Chaque corbeau est proposé à l'auteur comme piste possible. |
| En substance (point d'appui déjà connu) | 2 | Deuxième | Corbeaux isolés : chacun est proposé à l'auteur, et la méthode n'est pas généralisée. |

Les deux lectures mènent au même acte immédiat : proposer les corbeaux à l'auteur. La direction retient la seconde pour le bilan, parce qu'elle est la plus prudente. Elle ne la retient pas pour changer la règle. Blocages sans corbeau : 2 (seuil de magnification), 3 (somme signée), 4 (toute longueur), 6 (indiscernables), 7 (partie multilinéaire) et 9 (témoin par oracle).

## Ce que le test apprend `[Inférence]`

- **Le catalogue n'est pas une belle bibliothèque inerte.** Confronté à des manques précis, il ramène des outils que le carnet ne citait pas. Les corbeaux sont des outils élémentaires : compter des circuits, modifier une valeur, un arbre de recherche. Ce ne sont pas des théorèmes profonds.
- **La lecture fait le travail.** Le classement automatique seul ne donne presque que des outils « dans le sujet » (27 attendus sur 36). Le tri par un lecteur fait passer la part de paires fortes de 3 % à 62 %.
- **Le juge apporte parfois l'ingrédient décisif.** L'inégalité isopérimétrique du cube ne vient pas du catalogue ; GPT l'a ajoutée de lui-même. Les trois sources qui la donnent ne sont pas dans la bibliothèque.

## Coût mesuré

- Index par le sens : local (bge-m3, environ 15 minutes).
- Rédacteur des manques : 144 000 tokens.
- Trieur : 273 000 tokens.
- Juge GPT : 153 679 tokens en entrée et 17 675 en sortie, dont 11 162 de raisonnement.
- Relecteur des pages : 113 000 tokens.
