---
aliases:
  - "Blocage · Entre n^{2/3} et n/√log n, quel argument peut encore trancher ?"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee.md"
---

# Blocage · Entre n^{2/3} et n/√log n, quel argument peut encore trancher ?

Statut — Blocage ouvert, avec une question locale nommée. Cadrage du lead de la route « Accélérer 3-SAT », 11 décembre 2026, après la clôture du cycle 95. Deux dossiers rendus par deux agents Claude Opus distincts, lus par le lead ; deux sondages du lead, non audités. Aucun cycle n’est ouvert : la suite attend l’accord de l’auteur du carnet.  
Relevé — 2026-12-11  
Mots-clés — 3-SAT, #SAT, comptage par interpolation, schéma à produit de clauses, chute de rang, famille d’occurrences, déterminant, théorème de Bézout, ordre d’annulation, puissance symbolique, idéal déterminantiel, constante de Waldschmidt, constante de Seshadri, méthode des multiplicités, conception équilibrée, géométrie affine, plans parallèles, laplacien, concentration matricielle, rigidité matricielle, rigidité de bord, plancher d’exposant, transformation  
Concepts — barriere, comptage, borne, asymptotique, modele, transfert, coupure

## Questions et réponses

**Pourquoi le plancher démontré pour les schémas à produit de clauses s’arrête-t-il à n^{2/3} ?** Parce que son outil ne peut rien prouver de plus. L’outil compte, pour une famille d’occurrences, les points où son déterminant doit s’annuler. Or il existe un jeu de partages, les plans parallèles d’une géométrie affine, qui respecte ce comptage pour toutes les familles à la fois, avec des groupes, des lignes de mesure et des ordres de dérivation tous de l’ordre de n^{2/3}. Ce jeu de partages n’est pas un schéma : personne ne sait s’il existe des formes qui le réalisent.

**Existe-t-il un outil plus fort de la même espèce ?** En principe oui : on peut remplacer le déterminant par n’importe quel polynôme et compter ses zéros avec leur ordre. En un seul point, deux théorèmes publiés disent que cela ne donne rien de plus que les déterminants. Pour plusieurs points à la fois, la littérature ne dit rien, et un sondage sur 2 113 petits cas ne trouve aucun polynôme qui fasse mieux.

**Que faudrait-il pour trancher ?** Une de trois choses. Un polynôme qui ne soit pas un produit de déterminants et qui s’annule fortement pour plusieurs partages à la fois : le plancher monterait. Des formes qui réalisent les partages par plans parallèles : ce serait un schéma en 2^{O(n^{2/3})}, meilleur que celui du manuscrit. Ou un argument d’une autre nature qu’un comptage de zéros.

## En mots simples

On a une grille de nombres qui change au fil d’étapes numérotées, chaque case suivant une courbe simple. Au départ la grille est la plus rigide possible. À chaque étape on voudrait qu’elle soit presque vide, à quelques cases permises près, qui changent d’une étape à l’autre. Le cycle 95 a montré que cela coûte cher, en comptant combien de fois une certaine quantité, calculée sur un choix de lignes, est forcée de s’annuler : une courbe simple ne peut pas s’annuler trop souvent. Ce cadrage montre que ce compte est à bout. Si l’on range les variables en plans parallèles et qu’on tourne la direction des plans d’une étape à l’autre, tous les choix de lignes passent le compte en même temps. Il faut donc soit une quantité plus fine à compter, soit construire pour de bon la grille que le compte laisse passer.

## Ce qui manquait

L’affirmation [C-547](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-547) laisse ouverte la vraie valeur du coût des schémas à produit de clauses, entre n^{2/3} et n·(log log n)²/√log n, sur les formules expansives 𝓕(λ₀), pour le coût de type produit de Dias 2026.

**Ce que le cycle 95 donne.** Une matrice P(T) de polynômes de degré ≤ R, à 3n lignes (les occurrences) et n colonnes (les variables), vaut en zéro la matrice d’incidence E. En chaque point t, les colonnes sont partagées en groupes, chaque clause a son groupe, et le bloc (occurrences dont la clause est hors du groupe h) × (colonnes de h) a un rang ≤ d_{t,h}. Pour une famille F de k occurrences de variables distinctes, le déterminant de la sous-matrice correspondante est un polynôme non nul de degré ≤ kR, qui s’annule en t à l’ordre au moins ch_F(t), la « chute garantie ». D’où Σ_t ch_F(t) ≤ kR. Avec une famille tirée au hasard, le cycle en tire un compromis entre trois paramètres : la taille S̄ des groupes, le nombre ρ̄ de lignes de mesure et l’ordre q̄ des données de Taylor vérifient S̄·ρ̄·(q̄ + 1) > θ³n²/8192, hors des cas où l’un d’eux est déjà linéaire en n (corollaire 14 de la [démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md)).

**Ce qu’il laissait.** La proposition 16 du cycle dit que l’argument s’arrête vers n^{2/3}·√log n, mais seulement pour des familles tirées avec une même probabilité. Elle laissait trois portes : des familles choisies d’après la conception, le fait qu’un même espace de mesure sert toutes les familles, et le fait que les valeurs d’une forme en plusieurs points sont celles d’un même polynôme.

**L’ingrédient, en une phrase.** Il manque soit un polynôme G en les coefficients des formes, non nul en E, dont la somme des ordres d’annulation le long des variétés V_t des matrices admises dépasse, à degré égal, celle de tout produit de déterminants de familles ; soit une courbe de degré R issue de E qui rencontre les V_t d’une conception équilibrée ; soit un argument qui ne soit pas un comptage de zéros le long de la courbe.

**Ce que le polynomial demanderait.** Rien ne change : un schéma en 2^{n^{2/3}} resterait très loin d’un temps polynomial, et la route compte exactement, ce qui est plus fort que décider.

## Témoin

- **Première porte fermée : les familles choisies** `[inférence du lead ; identité contrôlée en entiers pour p = 3, 5 et 7 ; démonstration non relue]`. Soit p premier et n = p³. On identifie les variables aux points de l’espace affine de dimension trois sur le corps à p éléments. On fixe un couplage μ qui associe à chaque clause une de ses variables, toutes différentes (il existe, le graphe d’incidence étant biparti et régulier). La conception a un point par direction de plans, soit p² + p + 1 points ; en chaque point, les groupes sont les p plans parallèles de cette direction, de taille p² ; le groupe d’une clause e est le plan de μ(e) ; chaque groupe reçoit d lignes.
  - Deux variables distinctes sont dans le même plan pour exactement p + 1 directions. Pour une famille F, notons x son vecteur indicateur sur les arcs « variable de l’occurrence → variable couplée à sa clause », et ∂ la matrice d’incidence sommets × arcs. Alors Σ_t Σ_h (m_h − b_h)² = p²·‖∂x‖², exactement.
  - Comme (z − d)₊ ≤ z²/(4d) et ‖∂x‖² ≤ 3|F| (au plus un arc sortant et deux arcs entrants par variable) : Σ_t ch_F(t) ≤ 3p²·|F|/(4d) pour toute famille.
  - L’inégalité de chute de rang est donc satisfaite par toutes les familles dès que R ≥ 3p²/(4d). Avec d = p, le compte des conditions de Hermite demande q de l’ordre de 9p²/4. Les trois paramètres valent alors s = ρ = n^{2/3} et q ≈ 2,25·n^{2/3}.
  - **Portée.** C’est une conception de dimensions, pas un schéma : rien ne dit que des formes P_o la réalisent. Elle montre seulement que l’inégalité de chute de rang, même appliquée à toutes les familles, ne prouve rien au-dessus de l’ordre n^{2/3}, et que le compromis S̄·ρ̄·q̄ ≳ n² du cycle 95 est le bon à une constante près pour cet outil. Aux petites tailles, q dépasse n/2 : l’énoncé est asymptotique.
  - [Programme](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-11/sondage_conception_equilibree.py) · [Sortie](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-11/sondage_conception_equilibree.txt). Le programme vérifie l’identité case par case en entiers (n = 27, 125, 343) et les deux bornes sur 60 familles par taille. Il mesure aussi, en flottants, des partages tirés au hasard : la plus grande valeur propre de la moyenne reste entre 10 et 17 pour n = 216, 512 et 1000, dès que le nombre de points atteint la taille des groupes.
- **L’outil généralisé** `[inférence du lead ; ingrédients lus par le bibliothécaire S]`. Soit V_t la variété des matrices admises au point t, et G un polynôme en les entrées, avec G(E) ≠ 0, qui s’annule à l’ordre ≥ m_t en tout point de V_t. Alors G∘P est un polynôme non nul en T, de degré ≤ R·deg G, qui s’annule à l’ordre ≥ m_t en t (Dvir 2009, proposition 6 ; Dao 2018, théorèmes 2.9 et 2.11). Donc Σ_t m_t ≤ R·deg G. Le cycle 95 est le cas où G est le déterminant d’une famille.
- **Deuxième porte, fermée en un point** `[déduction du bibliothécaire S, à partir de deux énoncés lus ; deux faits standard donnés de mémoire]`. Pour un seul partage, V_t est un produit de variétés déterminantielles en variables disjointes. Les fonctions qui s’y annulent à l’ordre m sont engendrées par les produits de mineurs pris dans les blocs, chaque mineur de taille j comptant pour (j − d_h)₊ (Bruns 2003, proposition 2.2, sur tout corps ; Hà 2020, théorème 3.4). En un point, aucun G ne bat donc les mineurs. La borne d’absorption du cycle 95, ⌊kR/(k − d)⌋ points pour k occurrences et d lignes, est la constante de Waldschmidt k/(k − d) d’un idéal déterminantiel (Kumar 2024, théorème 4.1) : c’est pourquoi elle est atteinte.
- **Deuxième porte, entrouverte pour plusieurs points.** La littérature ne dit rien du plus petit degré dans une intersection de puissances symboliques d’idéaux déterminantiels pris sur des partages différents de la même matrice `[bibliothécaire S : requêtes listées dans son dossier]`. Les seuls cas décrits sont les idéaux emboîtés d’une même matrice (Bisui 2026) et le cas où toutes les dimensions sont nulles, qui est monomial.
- **Sondage sur de petites matrices** `[calcul du lead, modulo p = 2³¹ − 1, sur des points tirés au hasard ; non audité]`. Matrices k × k, k = 4, 5 et 6, deux à quatre points tirés (partage, affectation des lignes, dimensions), multidegrés jusqu’à (2, 2, 2, 2). Pour chaque cas, on compare la plus grande somme d’ordres d’annulation atteinte par un produit de déterminants de familles à celle atteinte par un polynôme quelconque de même multidegré, non nul en E. Sur 2 113 cas, aucun polynôme ne bat les familles sur la somme. Le test n’est pas vide : dans 340 de ces cas, les maxima atteignables point par point, mis bout à bout, dépassent la meilleure somme des familles. Dans tous les cas, l’ordre d’annulation du déterminant d’une famille est exactement sa chute garantie. [Programme](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-11/sondage_bezout_au_dela_des_mineurs.py) · [Sortie](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-11/sondage_bezout_au_dela_des_mineurs.txt)
- **Ce que le sondage ne dit pas.** Les tailles sont minuscules, le calcul est modulaire, et il compare des sommes à multidegré fixé. Il n’exclut pas un polynôme meilleur à plus grande taille : pour les points gras du plan, les produits de formes linéaires ne réalisent pas non plus la constante en général `[remarque du bibliothécaire S, de mémoire]`.
- **Troisième porte : construire.** Aucune construction publiée de matrice « rang faible + creux » ne groupe ses cases modifiées en blocs, aucune ne porte sur une courbe de matrices, et sur ℚ seules celles d’Alman 2017 et d’Alman 2021 valent `[bibliothécaire N, théorèmes lus]`. La seule notion publiée de rigidité par blocs, celle de Mittal 2021, a un autre motif.
- **Un piège relevé** `[bibliothécaire N, lu]`. La rigidité n’est pas semi-continue : une matrice rigide peut être limite de matrices qui ne le sont pas (Kumar 2009, section 5.1). Un argument le long d’une courbe doit donc porter sur l’adhérence des matrices admises, ce que fait le comptage de zéros.

## Ce que le carnet savait déjà

Requêtes du lead, 10 et 11 décembre 2026, depuis la racine du projet.

- `memoire.py mots "degré de la déformation nombre de points compromis"` : le [[2 - Constatations du laboratoire/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n|cadrage du 9 décembre]] seul.
- `memoire.py mots "rigidité matricielle"` et `"rigidité Valiant"` : les cadrages du [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|7]] et du 9 décembre, la fiche sur les deux preuves de VP ≠ VNP.
- `memoire.py mots "puissances symboliques"`, `"Waldschmidt"`, `"idéaux déterminantiels"`, `"facteurs invariants entrelacement sous-matrice"`, `"concentration matricielle Chernoff"`, `"discrépance système d’ensembles déséquilibre"` : rien qui porte sur la question (des familles de la veille sans rapport).
- `memoire.py mots "constante de Seshadri"` et `"Bézout multiplicité courbe"` : la [[3 - Veille OpenAI Math/openai-math-039|famille 039]] (conjecture de Nagata), la [[2 - Constatations du laboratoire/2026-12-03-resolution-stepanov-bombieri|résolution de Stepanov et Bombieri]].
- `memoire.py mots "méthode des multiplicités"` : le [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|blocage du 6 décembre]], sur un autre sujet.
- Par le sens, « Le coût minimal d’un schéma d’interpolation dépend-il du degré de la déformation ? » : la [[1 - Fiches de fond/14-limites-compression|fiche 14]], les cadrages des 8 et 9 décembre, la fiche du cycle 93.
- Par le sens, « Existe-t-il toujours un sous-ensemble très déséquilibré par rapport à beaucoup de partitions à la fois ? » : rien qui réponde (résolutions sans rapport direct).
- Par le sens, « Quel est le plus petit degré d’un polynôme qui s’annule à un ordre donné le long de plusieurs variétés à la fois ? » : la [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]], la résolution de Kakeya sur les corps finis, la famille 039.
- Par le sens, « Une courbe de bas degré peut-elle rencontrer en beaucoup de points des matrices qui sont rang faible plus creux ? » : la famille 039, le cadrage du 9 décembre.
- Par le sens, « Une somme de matrices aléatoires indépendantes est-elle proche de son espérance en norme d’opérateur ? » : des familles de la veille, rien au laboratoire.
- Dans les pièces du cycle 95 : la question de rigidité y est nommée trois fois (explorateurs A, B et C, puis la démonstration), et le dossier I du 7 décembre recense la non-rigidité en résumé.
- **Lus en entier** : la [[2 - Constatations du laboratoire/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers|fiche du cycle 95]], le cadrage du 9 décembre, les sections 0, 3.2 et 3.3 de la démonstration du cycle 95. **Lus par extraits** : la famille 039 (questions, résumé, énoncés M1 à M4), la méthode polynomiale, la résolution de Stepanov et Bombieri.
- **Bilan.** Le carnet avait la question de rigidité, nommée, et l’idée qu’une section non nulle ne peut pas s’annuler trop fort en beaucoup de points (famille 039, Stepanov). Il n’avait ni les puissances symboliques des idéaux déterminantiels, ni la conception par plans parallèles, ni la lecture du lemme de chute de rang comme un cas d’un comptage de zéros avec ordres.

## Les transformations examinées

Trois transformations, non classées par proximité avec P contre NP. Les détails sont dans les dossiers [S](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-11/S-puissances-symboliques-et-ordre-d-annulation.md) et [N](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-11/N-non-rigidite-et-concentration-matricielle.md).

| | Sphère d’accueil | Reformulation | Théorème importé et hypothèses | Antériorité | Ce qu’elle donnerait |
|---|---|---|---|---|---|
| Y1 | Algèbre commutative (puissances symboliques, idéaux déterminantiels, constantes de Waldschmidt) | Lire tout plancher par comptage de zéros comme le plus petit degré d’un polynôme, non nul en E, dans une intersection de puissances symboliques ∩_t I_t^{(m_t)} | Bruns 2003, proposition 2.2 (tout corps, matrice rectangulaire) ; Hà 2020, théorème 3.4 et corollaire 3.8 (variables disjointes) ; Dao 2018, théorèmes 2.9 à 2.12 ; Dvir 2009, proposition 6. Hypothèses vérifiées par S pour un seul partage | Rien pour plusieurs partages d’une même matrice ; rien sur une courbe de matrices (Gesmundo 2016 décrit des équations sans ordre d’annulation) | Soit un plancher au-dessus de n^{2/3}, soit la preuve que toute cette classe d’arguments s’y arrête |
| Y2 | Combinatoire (plans résolubles, géométries affines), théorie spectrale des graphes | Lire la chute de toutes les familles comme une forme quadratique : la somme des carrés des flux sortant des groupes, moyennée sur les partages | Propriété d’incidence des plans parallèles (chaque paire de points réunie p + 1 fois) ; à défaut, Tropp 2012, corollaire 5.2 (Chernoff matriciel, matrices positives indépendantes, norme bornée) | Calcul direct du lead ; le bibliothécaire N retrouve la même moyenne exacte pour les droites d’un plan affine | Fermer la porte des familles : le compromis S̄·ρ̄·q̄ ≳ n² est exact pour cet outil |
| Y3 | Rigidité matricielle (non-rigidité par la méthode polynomiale, rigidité de bord) | Lire un schéma comme une courbe de degré R issue de E qui passe, en N ≫ R points, par des matrices « rang faible + blocs » | Alman 2017 et Alman 2021 (tout corps, cases éparses) ; Dvir 2019 (Dvir et Edelman, corps finis) ; Kumar 2009 (non semi-continuité). Hypothèses non satisfaites : blocs, courbe, partage qui change | Aucune construction par blocs, aucune sur une courbe ; rigidité par blocs de Mittal 2021 à un autre motif | Un schéma en 2^{O(n^{2/3})}, s’il existe ; aucun théorème n’est importable en l’état |

Y1 et Y2 portent sur le même côté, celui des planchers : Y2 dit où s’arrêtent les familles, Y1 dit si un autre polynôme va plus loin. Y3 porte sur l’autre côté, la construction.

## Filtre des barrières

Le filtre des [barrières retournées](../../../laboratoire/02_LITERATURE/barrieres-retournees.md) dit quelles barrières une transformation devra affronter ; il ne classe pas. Les trois transformations portent sur le coût d’un schéma déclaré, pas sur une séparation de classes.

| Transformation | F1 · oracle | F2 · prolongement | F3 · propriété |
|---|---|---|---|
| Y1 · ordres d’annulation | Sans objet : plancher d’un modèle déclaré | Le modèle fixe un prolongement de bas degré construit sur les clauses ; un plancher n’y dit rien d’un autre prolongement | Sans objet |
| Y2 · conception équilibrée | Sans objet | Idem | Sans objet |
| Y3 · construction | Sans objet : ce serait un algorithme | Sans objet | Sans objet |

## Recommandation

Ouvrir un cycle au protocole 2 sur Y1 et Y2 ensemble, en suite du cycle 95. La question est finie, elle se pose dans un modèle publié, et sa réponse peut aller dans les deux sens. Ce n’est pas un classement par proximité avec P contre NP.

**Question proposée, à figer à l’ouverture après relecture des définitions du cycle 95.**

> Dans le modèle des schémas à produit de clauses de Dias 2026, coût de type produit, sur 𝓕(λ₀) : (a) dire si l’inégalité de chute de rang du cycle 95, appliquée à toutes les familles, peut donner un plancher d’ordre supérieur à n^{2/3}, en donnant soit ce plancher, soit des partages, des affectations et des nombres de lignes qui la satisfont pour toute famille avec s, ρ et q d’ordre n^{2/3} ; (b) donner le meilleur plancher démontrable par un argument qui compte des zéros le long de la courbe T ↦ P(T), ou décrire exactement une classe d’arguments, contenant celui du cycle 95, qui ne dépasse pas n^{2/3} ; (c) sur de petites instances explicites, décider par calcul exact si les dimensions trouvées en (a) sont celles d’un vrai schéma.

- **Méthodes pressenties**, gardées hors de l’énoncé : la conception par plans parallèles, le comptage de zéros avec ordres pour un polynôme quelconque, les puissances symboliques des idéaux déterminantiels.
- **Réussite.** Niveau 3 visé pour (a) et pour le cas d’un seul point de (b) ; pour plusieurs points, un théorème ou un contre-exemple exact sur ℚ ; (c) peut rester ouvert, avec l’ingrédient nommé.
- **Si le cycle réussit**, la décision change ainsi. Si toute la classe s’arrête à n^{2/3}, la route cesse de chercher des planchers de cette espèce, et la seule question qui reste dans ce modèle est une construction : un cycle sur Y3 et sur le critère dual du 9 décembre. Si un polynôme bat les familles, le plancher monte, et le cycle dit jusqu’où.
- **Résultat qui ferait prendre une autre direction** : le calcul exact sur ℚ trouve un polynôme meilleur que les familles sur un petit cas, contre le sondage ; ou la conception par plans parallèles viole une contrainte du modèle que ce cadrage n’a pas vue.
- **Plafond d’appels motivé** : neuf appels, comme aux cycles 93 et 95. Le cycle 95 a coûté 2,35 millions de tokens : compter 2,2 à 2,6 millions.
- **Ce que le cycle ne fera pas** : il ne dira rien du coût de type programmation dynamique, de la 3-CNF aléatoire de la source, ni de la contraction.

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Un théorème de structure pour l’intersection des puissances symboliques d’idéaux déterminantiels pris sur des partages différents : engendrée ou non par des produits de mineurs.
- Une famille de courbes d’essai : toute courbe de degré R′ issue de E qui rencontre les V_t borne Σ_t m_t pour tous les polynômes à la fois. Le schéma par horaires en est une pour sa propre conception.
- Des formes qui réalisent la conception par plans parallèles, par exemple des fonctions de bas degré sur chaque plan d’une direction.
- Un argument qui emploie les ordres de dérivation q_t autrement que par leur somme.
- Familles : algébrisation, invariants · sphère de départ : complexité et algorithmes · sphère visée : algèbre (puissances symboliques, rigidité), combinatoire et graphes (plans, spectre).

## Conditions de réexamen

- Une source décrit l’intersection de puissances symboliques d’idéaux déterminantiels de sous-matrices différentes, ou une constante de Waldschmidt à plusieurs idéaux de ce type.
- Un audit infirme l’identité des plans parallèles ou la borne ‖∂x‖² ≤ 3|F|.
- Une relecture montre que le comptage de zéros avec ordres demande une hypothèse que le modèle ne donne pas.
- Un calcul exact trouve un polynôme qui bat les familles.
- Un schéma du modèle est publié avec un coût sous 2^{n/√log n}, ou un plancher au-dessus de n^{2/3}.

## Lectures appelées

Ajoutées à la [liste des lectures](../../../laboratoire/02_LITERATURE/lectures-necessaires.md) : De Concini 1980 et Bruns 1988 (non lus : la source première des puissances symboliques des idéaux déterminantiels) ; Bruns 2003 en entier ; Hà 2020 ; Bocci 2016 (programme linéaire du cas monomial) ; Bisui 2026 ; Kumar 2020 (degré des équations des matrices non rigides, résumé seulement) ; Gesmundo 2016 après sa section 5 ; Mittal 2021 ; Tropp 2012.

## Relations proposées à l’orchestration

Non écrites dans `relations.json`. Source de chaque ligne : cette fiche.

- vers `2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers` : « précise pourquoi le plancher du cycle 95 s’arrête à n^{2/3} : une conception par plans parallèles satisfait l’inégalité de chute de rang pour toute famille, ce que ne disait pas »
- vers `2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n` : « prolonge le cadrage du 9 décembre après le cycle 95, en reformulant par les ordres d’annulation la question de rigidité que laissait »
- vers `openai-math-039/README` : « rapproche la somme des ordres d’annulation d’un polynôme le long d’une courbe de matrices des constantes de Seshadri à plusieurs points de »
- vers `2026-12-03-resolution-stepanov-bombieri` : « rapproche le comptage de zéros avec ordres le long d’une courbe de matrices du polynôme auxiliaire à multiplicité de »
- vers `2026-11-29-methode-polynomiale` : « applique le comptage de zéros avec multiplicité à une courbe de matrices et à plusieurs variétés à la fois, cas absent de »

## Provenance, coûts et limites

- **Rôles.** Le lead a interrogé le carnet, nommé l’ingrédient, proposé la conception par plans parallèles et le comptage de zéros généralisé, écrit les deux sondages et cette fiche. Deux bibliothécaires distincts (agents Claude Opus, contextes neufs) : S pour les puissances symboliques et l’antériorité côté complexité ; N pour la non-rigidité, la concentration matricielle et la discrépance. Aucun contradicteur ni auditeur : rien ici n’est au-dessus du niveau d’une inférence.
- **Coûts mesurés.** S : 156 087 tokens, 49 appels d’outils, 9 min 51 s. N : 186 297 tokens, 55 appels, 11 min 28 s. Total des deux : 342 384 tokens. La consommation de la session du lead n’est pas mesurée. Sondages : 9 min 5 s et 4 s de calcul.
- **Une même famille de modèles** a produit les dossiers, les sondages et la fiche : biais commun possible.
- **Accès.** Aucun téléchargement, aucun PDF ouvert, aucune donnée du projet dans une requête, aucun code tiers exécuté. Les sources ont été lues sur leurs pages HTML, à travers un outil de lecture qui rend le passage ou une paraphrase serrée.

## Non vérifié

- La conception par plans parallèles et sa démonstration sont du lead seul. Le programme vérifie l’identité et les bornes, pas l’énoncé général ; la recherche de familles y est sommaire.
- La déduction « en un point, aucun polynôme ne bat les mineurs » est du bibliothécaire S ; deux de ses étapes sont de mémoire (le produit des idéaux est premier ; les puissances symboliques passent aux variables libres).
- Le sondage sur les petites matrices est modulaire et aléatoire. Un résultat positif aurait dû être redémontré sur ℚ ; le résultat négatif est une indication.
- De Concini 1980 et Bruns 1988 n’ont pas été lus : l’énoncé vient du survol Bruns 2003. Kumar 2020, Bocci 2016, Kivva 2021 : résumés seulement.
- Les déductions du bibliothécaire N (concentration pour des partages aléatoires, rigidité de bord le long d’une courbe, piste d’un sous-groupe chez Dvir et Edelman) ne sont pas relues.
- Trois clés bibliographiques sont ambiguës au registre maître (Valiant 1977, Shokrollahi 1997, Dvir 2019) : le bibliothécaire N les signale dans son registre, à trancher à l’import.
- L’antériorité repose sur une trentaine de requêtes par dossier.

## Sources

Statuts : `[lu]` page HTML ouverte, `[résumé seulement]` notice ou extrait, `[de mémoire]` non ouvert. Le détail par travail est dans les deux dossiers et dans les bibliographies à intégrer du 11 décembre ([S](../memoire/bibliographie-a-integrer/2026-12-11-route-3sat-s.csv), [N](../memoire/bibliographie-a-integrer/2026-12-11-route-3sat-n.csv)).

- **Modèle.** Dias 2026 `[lu au cycle 95 : définition 5.1, sections 5 à 9]`.
- **Puissances symboliques.** Bruns 2003 `[lu par S : section 2]` ; Hà 2020 `[lu par S : théorème 3.4, corollaire 3.8]` ; Dao 2018 `[lu par S : section 2]` ; Kumar 2024 `[lu par S : théorème 4.1]` ; Bisui 2026 `[lu par S : cadre et théorèmes]` ; De Concini 1980 et Bocci 2016 `[résumé seulement]` ; Bruns 1988 `[cité, non lu]`.
- **Multiplicités.** Dvir 2009 `[lu par S : section 2]`.
- **Rigidité.** Alman 2017, Alman 2021, Mittal 2021, Kumar 2009, Ramya 2020 `[lus par N]` ; Dvir 2019, pour l’article de Dvir et Edelman `[lu par N : théorème 1.3]` ; Gesmundo 2016 `[lu en partie]` ; Kumar 2020 et Kivva 2021 `[résumé seulement]`.
- **Concentration.** Tropp 2012 `[lu par N : théorèmes 1.1, 5.1, corollaire 5.2]`.

## Pièces

- Registre : [C-547](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-547), [C-538](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-538), [C-539](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-539).
- Dossiers du 11 décembre : [S · puissances symboliques et ordre d’annulation](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-11/S-puissances-symboliques-et-ordre-d-annulation.md), [N · non-rigidité et concentration matricielle](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-11/N-non-rigidite-et-concentration-matricielle.md).
- Sondages : [conception équilibrée](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-11/sondage_conception_equilibree.py) et sa [sortie](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-11/sondage_conception_equilibree.txt) ; [comptage de zéros au-delà des mineurs](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-11/sondage_bezout_au_dela_des_mineurs.py) et sa [sortie](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-11/sondage_bezout_au_dela_des_mineurs.txt).
- Fiches : [[2 - Constatations du laboratoire/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers|cycle 95]], [[2 - Constatations du laboratoire/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n|cadrage du 9 décembre]].

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers|Schémas à produit de clauses : le plancher monte de √n à n^{2/3}, et l’absorption à plusieurs lignes est bornée (cycle 95)]] (précise pourquoi le plancher du cycle 95 s'arrête à n^{2/3} : une conception par plans parallèles satisfait l'inégalité de chute de rang pour toute famille, ce que ne disait pas)
- compare : [[3 - Veille OpenAI Math/openai-math-039|Famille 039 · La conjecture de Nagata et les constantes de Seshadri maximales]] (rapproche l'inégalité Σ m_t ≤ R·deg G, borne de Bézout entre une courbe de degré R et une hypersurface à multiplicités imposées le long de plusieurs lieux, du même compromis entre degré et multiplicités que mesurent les constantes de Seshadri à plusieurs points, sans transport des énoncés sur des points très généraux, dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee.md`](../../../fiches/2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee.md)
