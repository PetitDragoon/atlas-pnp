**Le théorème résiste à l’audit sur papier.** Sous les acquis de CYC-0073 énoncés dans `spec`, le comptage est **#P-complet sous (B), puis sous (A)**, pour \(n\) en unaire et sous réductions de Turing polynomiales. Le passage décisif est l’extraction d’une valeur formelle à partir de plusieurs comptes réels. Une réduction parcimonieuse vers un seul cercle de (B) se heurte à une obstruction effective dès que la source est insatisfaisable.

J’ai relevé une lacune dans le validateur expérimental, une hypothèse d’ordre indispensable à la construction et deux généralisations démontrables. Les résultats ci-dessous sont déduits sur papier. Aucune expérience n’a été exécutée.

## 1. Un témoin indépendant au plus petit écart

Prenons la formule contradictoire \((x)\land(\neg x)\). Plaçons la première clause à l’intérieur et la seconde à l’extérieur. Après répétition des littéraux, les quatre groupes ont chacun trois positions. À l’écart \(d=2\), en partant de la position \(1\), on obtient le cercle suivant.

| Groupe | Positions | Clause physique |
|---|---|---|
| \(H_0\) | \(1,3,5\) | trois littéraux négatifs |
| \(H_a\) | \(6,8,10\) | trois littéraux positifs |
| \(H_b\) | \(11,13,15\) | trois littéraux positifs, par inversion du signe de \(\neg x\) |
| \(H_1\) | \(16,18,0\) | trois littéraux positifs |

Ici \(n=20\). Chaque support a une seule parité et les quatre supports occupent des intervalles circulaires disjoints. Le critère de `spec` donne (B).

Un mot réel s’obtient en donnant la valeur \(10\) à toutes les paires \((0,1),(2,3),\ldots,(18,19)\), sauf à \((10,11)\), qui reçoit \(01\). Chaque fenêtre contient une paire complémentaire. Les positions \(1,6,11,0\) satisfont respectivement les quatre clauses.

À l’écart formel zéro, les constantes imposent au contraire un bloc \((0,a,b,1)\). Les fenêtres imposent \(b=\neg a\), et les deux clauses de lecture imposent \(a=b=1\). La valeur formelle est donc **zéro**. Ce témoin vérifie simultanément le signe extérieur, la lecture des deux côtés, les répétitions dans un groupe et la différence entre le compte réel et la valeur interpolée.

## 2. Du problème source à la courbe des variables

**La dureté de la source planaire se déduit des documents.** Chaque fenêtre du problème général de CYC-0073 se traduit par les deux clauses ternaires indiquées, sur les bits d’origine. Le gadget NAND impose sa sortie de manière unique. Les quatre NAND du XOR ont des triangles d’intérieurs disjoints dans le dessin donné. Au croisement, les trois XOR imposent \(w=x\oplus y\), puis \(x'=x\) et \(y'=y\). Chacune des quatre affectations d’entrée possède exactement une extension interne.

Cette unicité vaut aussi pour tout le dessin. Dans un modèle, chaque fil transporte la valeur de sa variable d’origine à travers tous ses croisements. Une fois ces valeurs fixées, les auxiliaires de chaque disque sont déterminés. Le raisonnement reste valable si deux fils se croisent plusieurs fois. Avec \(E\) incidences, le routage introduit \(O(E^2)\) croisements et fournit le plongement. Cela établit le maillon parcimonieux vers **#3-SAT à incidence planaire**, avec clauses d’une à trois lectures. Les variables isolées doivent rester dans la liste, car chacune double le compte.

**Le nombre de variables ajoutées au passage suivant est exactement \(m-v_+\).** Ici \(m\) compte les couples distincts variable–clause de la formule plane, et \(v_+\) ses variables de degré positif. Pour une variable de degré \(r\), les \(r\) ports du contour remplacent une variable, d’où \(r-1\) variables supplémentaires. Les \(r-1\) égalités utilisent \(2(r-1)\) clauses binaires. Répéter un littéral dans une clause ne crée aucune incidence distincte à cette étape.

L’argument géométrique consomme un **plongement avec ses ordres circulaires**. Les arcs auxiliaires empruntent des secteurs consécutifs autour des clauses et des flancs opposés le long d’une incidence partagée. Ils relient les variables de chaque composante. Un voisinage suffisamment mince de leur arbre couvrant évite les clauses et coupe chaque incidence une seule fois, près de sa variable. À l’intérieur du contour, relier les ports successifs de chaque étoile donne un chemin d’égalités sans croisement. La constance sur ce chemin prouve la bijection des modèles. Les composantes peuvent occuper des intervalles disjoints, et une variable isolée conserve une place et ses deux valeurs. Pour une entrée planaire sans dessin fourni, il faut obtenir le plongement par un algorithme de planéité constructif. La planarisation précédente le fournit déjà sur les instances de la réduction.

**Références à contrôler.** Le document identifie Hunt, Marathe, Radhakrishnan et Stearns, *The Complexity of Planar Counting Problems*. Les numéros 3.2 et 3.8, les conventions d’arité et l’énoncé exact de parcimonie restent à vérifier. La preuve par les gadgets suffit ici. L’attribution du corollaire 4.3 à De Fraysseix, Ossona de Mendez et Pach, ainsi que la borne d’une variable par clause mixte évoquée dans la démonstration, restent également à contrôler. La construction du contour établit sa propre borne \(m-v_+\).

## 3. Les hypothèses effectivement consommées par le cercle

**Parité et promesse.** Pour \(v\ge1\) variables de la formule à deux faces, il y a \(4v\) pas entre groupes, fermeture comprise, et \(s=\sum_H(|H|-1)\) écarts internes. Ainsi \(n=4v+sd\). Pour tout \(d\) pair positif, les groupes ont successivement les parités impaire, paire, impaire, paire. Comme \(s\ge4v\) grâce aux constantes, même le premier cercle réel a au moins douze positions. L’écart interne minimal est bien \(2\). À \(d=1\), les trois positions de \(H_0\) auraient des parités différentes. Les pas **entre** groupes, eux, valent bien \(1\).

**L’ordre des copies peut faire échouer la promesse à lui seul.** Prenons sur une même face \(C=(x,u,u)\) et \(D=(x,w,w)\), avec les variables dans l’ordre \(x,u,w\). Si l’on place au port de \(x\) la copie de \(C\) avant celle de \(D\), la suite des étiquettes devient \(C,D,C,C,D,D\). Elle contient une alternance \(C,D,C,D\), donc un croisement. Inverser les deux copies de \(x\) donne \(D,C,C,C,D,D\), compatible avec le dessin. La parité et la disjonction des supports sont identiques dans les deux cas. C’est précisément au remplacement d’une variable par plusieurs positions que la preuve a besoin de l’ordre du demi-disque, **sur chaque face séparément**. Étendre ensuite les écarts conserve cet ordre. Les triangles des constantes tiennent dans leurs propres intervalles, y compris à la fermeture.

**Contraction.** Seules les \(s\) matrices étirées deviennent \(I\). Chacune identifie les **deux** coordonnées des états de paire. Les \(4v\) matrices \(U\) restantes imposent alors des états \((y_j,y_{j+1})\) et toutes les fenêtres du cercle des groupes. Dans \((0,a,b,1)\), les deux fenêtres internes excluent \(a=b=0\) et \(a=b=1\). Chaque fenêtre de jonction contient déjà \(1\) et \(0\). Toute affectation des \(a\) détermine donc une unique marche candidate, même pour \(v=1\), et les clauses retiennent exactement les modèles grâce à l’inversion des signes sur \(b\). Remplacer aussi les pas entre groupes par \(I\) identifierait \(H_0\) et \(H_1\) et donnerait zéro même pour une source satisfaisable.

Un côté sans lecture conserve son groupe à une position, donc la même relation \(b=\neg a\). Une variable isolée donne deux choix. Trois lectures d’une même variable ont trois positions physiques distinctes, puis lisent la même valeur à la contraction, chacune avec son signe. L’étiquetage fixe le départ de la marche et écarte tout facteur de rotation.

**Interpolation et coût.** Pour \(d=6k\), les trois valeurs spectrales distinctes sont \(q^k,q^{-k},1\), où \(q=\varphi^6=9+4\sqrt5>1\). Les projecteurs sont fixes et leur somme vaut \(I\). Par multilinéarité dans les \(s\) écarts, les produits ont pour bases \(q^e\), \(-s\le e\le s\). Il y en a au plus \(2s+1\), toutes les bases de cette liste étant distinctes et non nulles. Les évaluations en \(k=1,\ldots,2s+1\) donnent donc une Vandermonde inversible après multiplication par une diagonale inversible.

L’extraction entière a le bon signe. Le polynôme \(P\) donné dans la démonstration annule toutes les bases et son terme constant vaut \(-1\), d’où \(A_0=\sum_{i=1}^{2s+1}p_iA_i\). Comme \(q+q^{-1}=18\), la récurrence entière des \(T_e\) est correcte. Les coefficients ont \(O((s+1)^2)\) bits, et chaque réponse a au plus \(4v+6s(2s+1)+1\) bits. Le nombre d’appels, leur encodage unaire et le coût binaire du post-traitement sont polynomiaux. La planéité intervient pour la **validité des appels**. L’identité spectrale repose sur les transferts et les écarts communs.

Enfin, deviner les \(n\) bits puis vérifier toutes les contraintes donne l’appartenance à #P. L’inclusion \((B)\subseteq(A)\) suffit pour transférer la dureté avec exactement les mêmes appels.

## 4. Frontière plus générale et découverte de la structure

On peut **retirer la promesse de deux pages** du résultat paramétré. Soit \(h\) le nombre minimal de clauses à retirer pour que les clauses restantes tiennent sur une page. Sur tout câblage à supports disjoints, le compte prend
\[
2^h\operatorname{poly}(n+t).
\]
L’inclusion-exclusion sur les \(h\) clauses retirées produit des comptes à une page où certains bits sont fixés. Restreindre le domaine d’un bit à un singleton conserve la décomposition de largeur bornée. Les clauses retirées peuvent se croiser entre elles.

**La découverte d’un ensemble optimal est elle-même polynomiale.** Coupons le cercle avant \(0\). Soit \(M(i,j)\) le nombre maximal de triangles compatibles entièrement contenus dans \([i,j]\), avec valeur zéro sur un intervalle vide. On peut ignorer \(i\), ce qui donne \(M(i+1,j)\). Si \(i\) commence un triangle \((i,b,c)\) avec \(c\le j\), l’autre choix vaut
\[
1+M(i+1,b-1)+M(b+1,c-1)+M(c+1,j).
\]
En effet, tout triangle disjoint compatible avec celui-ci doit se trouver entièrement dans l’un des trois arcs entre ses sommets. Les supports disjoints garantissent au plus un triangle candidat en \(i\). Le maximum des choix remplit \(O(n^2)\) cases et permet de reconstruire l’ensemble retenu. Ainsi \(h=t-M(0,n-1)\). Sous (A), \(h\le k\) pour toute seconde page de taille \(k\). Si l’on veut spécifiquement le **minimum de seconde page**, la bicoloration composante par composante du graphe de conflits, donnée dans la démonstration, le retrouve.

**Un petit \(k\) suffit à la facilité, sans être nécessaire.** Pour \(n=6r\), mettons dans chaque bloc de six positions une clause sur ses trois positions paires et une sur ses trois positions impaires. L’instance satisfait (B). Le graphe de conflits est formé de \(r\) arêtes disjointes, donc toute répartition a au moins \(r\) clauses sur sa plus petite page. Pourtant chaque clause reste dans son bloc. On peut énumérer les \(2^6\) mots de chaque bloc en gardant la paire de bits à la frontière, puis prendre la trace du produit des matrices de transfert. Cela coûte \(O(r)\) opérations arithmétiques sur des entiers de \(O(n)\) bits. Avec les blocs étiquetés comme ci-dessus, leur propriété se vérifie directement sur les supports. La dureté pour \(k\) libre est donc une conclusion de pire cas.

## 5. Cas sans clause, existence et statut expérimental

Pour \(t=0\), le compte vaut \(\operatorname{tr}(U^n)\) pour les deux parités. Le spectre donne \(L_n+2\) si \(3\mid n\), et \(L_n-1\) sinon. On en déduit \(10\) pour \(n=5\) et \(20\) pour \(n=6\). Les deux cercles satisfont (A), et le critère de (B) retient celui de taille paire.

La preuve d’existence s’étend aussi **aux tailles impaires et aux câblages quelconques**. Pour \(n\) pair, partageons le cercle en paires consécutives. Pour \(n\) impair, utilisons un bloc de trois positions et des paires sur le reste. Faisons alterner les bits à l’intérieur de chaque bloc. Toute fenêtre contient deux positions consécutives d’un même bloc. Par ailleurs, \(u\) clauses occupent \(3u\) positions distinctes et rencontrent donc au moins \(u\) blocs, chacun de taille au plus trois. Le critère de Hall attribue à chaque clause un bloc distinct. Orientons ce bloc pour satisfaire un de ses littéraux. Les autres blocs gardent chacun deux orientations, ce qui donne au moins \(2^{\lfloor n/2\rfloor-t}\) mots. Un couplage fournit un témoin en temps polynomial. Cela explique à la fois la cohérence avec CYC-0037 et l’obstacle à une réduction parcimonieuse depuis une source de compte nul.

**Le contrôle expérimental reste à faire.** Sur papier, le dernier cas du script a trois variables de degré deux, donc trois variables ajoutées et six blocs. Ses deux clauses excluent exactement \(000\) et \(111\), d’où six modèles attendus. Le test direct de planéité sur l’incidence complète est indépendant de la règle de parité du générateur. En revanche, `audit` suppose que les identifiants sont déjà des positions valides. Pour \(n=6\), une prétendue clause sur \(0,42,43\) passerait ses vérifications structurelles : elle ajoute à l’incidence des fenêtres un arbre attaché en \(0\), donc planaire. Pour contrôler indépendamment toute la convention d’entrée, il faut aussi vérifier \(n\ge5\) et \(0\le p<n\) pour chaque position. Le générateur garantit ces bornes dans la construction démontrée.

Le statut final est donc **théorème démontré sur les prémisses fournies**, avec témoins analytiques et coût polynomial vérifié sur papier. L’exécution de l’expérience, les attributions bibliographiques précises et l’antériorité du résultat de frontière restent à contrôler.