**Le transfert par comptage est correct sous l’hypothèse annoncée.** Il donne un même langage dans \(NE\) et dans \(E^{NP[1]}\), avec la borne de C-427 à facteur constant près. Sa force vient de l’ordre des quantificateurs. Pour chaque entrée positive, il suffit qu’une valeur du compteur fournisse un circuit de tableau valide. Le décideur qui vérifie ce circuit peut ignorer la valeur du compteur.

Deux précisions renforcent le résultat. On peut retirer la borne sur le **nombre total** de tableaux si une sous-famille convenable peut être désignée par \(O(n)\) bits. Et, pour le langage \(A_M\) précis de la démonstration, on peut caractériser **dans les deux sens** l’hypothèse qui donne \(NE\cap coNE\).

### Épreuve du choix du témoin

Considérons trois témoins dont les projections sur trois positions sont \(001,010,100\), dans cet ordre. Avec \(h=2\), les premiers témoins possibles d’une liste croissante de deux éléments sont \(001\) et \(010\). Pour \(z=0^{2n}\), les trois tests existentiels effectués séparément donnent donc \(011\). Aucun témoin n’a cette projection. Avec \(h=1\), on obtient \(111\). Avec \(h=3\), on obtient bien \(001\).

Plus généralement, pour \(r\) témoins dont les projections sont les \(r\) vecteurs unitaires, une liste de taille \(h<r\) peut commencer par chacun des \(r-h+1\) premiers témoins. La projection assemblée a au moins deux bits à \(1\). **Une borne supérieure sur le compte ne peut donc pas être inscrite à la place du compte exact** dans cette preuve. Ce contre-exemple réfute la règle de sélection adresse par adresse. Il laisse ouverte l’existence d’un autre sélecteur.

### R0 · Énoncé consolidé et seuil

Écrivons \(N_6=\mathrm{NTIME}(2^{6n})\). L’acquis C-427 du document `spec` fixe un langage \(W\in E^{NP}\) et des entiers \(d,K\ge1\) tels que, pour toute fonction \(T\), si un solveur déterministe exact décide en temps \(T(v)\) au pire cas toute 3-CNF à \(v\) variables déclarées et au plus \(5v\) clauses, alors
\[
 C_W(dn)>\left\lfloor U_T(n)/K\right\rfloor
 \quad\text{pour une infinité de }n,\qquad
 U_T(n)=\max\bigl(\{0\}\cup\{v\in\mathbb N:1\le v\le2^n,\ T(v)\le2^n\}\bigr).
\]
On note \(G(\mathcal C)\) cet énoncé avec \(W\in\mathcal C\). Le langage et les deux constantes précèdent le quantificateur sur \(T\).

Le champ de parité donne déjà \(C_W(dn)\ge 2n-1\). Comme l’inégalité de transfert est stricte et la taille entière, elle améliore cette garantie dès que \(\lfloor U_T(n)/K\rfloor\ge 2n-1\), aux longueurs où elle s’applique. **Le cas d’égalité corrige la réserve du `spec`.** Pour \(T(v)=2^{cv}\), la condition \(c<1/(2K)\) améliore le *coefficient* linéaire. À \(c=1/(2K)\), on a encore \(U_T(n)=2Kn\) pour tout \(n\) assez grand, donc \(C_W(dn)\ge 2n+1\) infiniment souvent. Ce seuil se rapporte à la garantie des \(2n\) bits de parité de cette construction.

### R1 · Ce que demanderait une descente dans \(E\)

Pour la méthode du tableau cohérent, avec libre choix de la machine source, la condition exacte est
\[
 D_6\qquad E\setminus N_6\ne\varnothing.
\]

- **\(D_6\) suffit.** Un décideur déterministe exponentiel d’un tel langage fournit son propre tableau. On en calcule chaque bit en temps \(2^{O(n)}\). La vérification de C-427 donne \(G(E)\). La source déterministe supprime ainsi tout problème de choix, au prix d’une séparation plus exigeante que la séparation nondéterministe fournie.
- **\(D_6\) est nécessaire pour cette méthode.** Si un langage de bits de \(E\) fournit un tableau acceptant cohérent sur chaque entrée positive de la source dure, on lit ses \(2^{O(n)}\) bits et on vérifie le tableau entier en temps \(2^{O(n)}\). Sur une entrée négative, aucun tableau ne passe la vérification. Cela donne un décideur de \(E\) pour cette source. L’argument vaut encore si, sur chaque entrée positive, il faut fixer un paramètre inconnu de \(O(n)\) bits. Un décideur déterministe peut essayer toutes ses valeurs dans le même budget exponentiel.
- **La réciproque \(G(E)\Rightarrow D_6\) reste sans preuve.** Une minoration de circuits pour un langage de \(E\) ne fournit, à elle seule, aucun décodage de tableaux d’une source hors de \(N_6\). Prouver \(D_6\) séparerait \(NP\) et \(EXP\), puisque \(NP\subseteq N_6\) et \(E\subseteq EXP\). Le rattachement à cette question ouverte est précis. Une identification bibliographique de \(D_6\) à un problème connu équivalent reste à contrôler.

**Cas polynomial.** On peut ajouter des variables déclarées inutilisées pour ramener toute 3-CNF au format à au plus \(5v\) clauses avec un accroissement polynomial. Un solveur polynomial pour ce format donne donc \(P=NP\). Un nombre \(2^{O(n)}\) de requêtes NP, chacune de longueur \(2^{O(n)}\), se simule alors en temps déterministe \(2^{O(n)}\), y compris avec adaptativité. **Le \(W,d,K\) de C-427 eux-mêmes conviennent dans \(E\)**, pour tous les \(T\) de l’énoncé. Dans ce cas, la même simulation place aussi la source initiale de \(NE\) dans \(E\), ce qui retrouve \(D_6\).

La variante par bourrage de la démonstration est également valide. Sous un solveur de temps \(2^{O((\log v)^k)}\), pour \(k\ge1\) entier fixé, le calcul de \(W\) prend \(2^{O(n^k)}\). On choisit un codage qui conserve l’entrée d’origine et la complète par des zéros jusqu’à la longueur \(dm\), où \(m=n^k\). Le langage bourré est dans \(E\), et fixer ces zéros restitue \(W\). Le seuil transmis est \(\lfloor U_T(m^{1/k})/K\rfloor\) infiniment souvent sur les longueurs ainsi codées. Pour \(T(v)=2^{(\log_2 v)^k}\), cela donne \(2^{\Omega(m^{1/k^2})}\). La perte porte ici sur la longueur.

### R2 · Classes intermédiaires et hypothèses réellement utilisées

Pour \(A_M\), la limite \(h\le 2^{bn}\) intervient à deux étapes distinctes. Elle permet de vérifier en \(2^{O(n)}\) pas une liste triée de \(h\) tableaux, ce qui place \(A_M\) dans \(NE\). La borne sur l’ambiguïté de **la machine source** garantit ensuite que, pour chaque \(x\) positif, le choix \(h=r(x)\) est représentable. À cette valeur seulement, la liste est exhaustive et son premier tableau est commun à toutes les adresses. La branche \(h=0\) assure la restriction à la parité.

Si le circuit de \(A_M\) est petit à **toutes les longueurs assez grandes**, fixer \(x,h=r(x),z=0^{2n}\) donne donc un petit circuit acceptant pour **chaque entrée positive assez longue**. Le décideur nondéterministe devine ce dernier circuit. La vérification locale et son coût en \(N_6\) sont ceux de C-427 pour la machine fixée. Cette étape consomme la construction du vérificateur, au-delà du seul énoncé numérique de la minoration. Elle doit aussi respecter les *variables déclarées* puisque \(T\) peut être non monotone. On peut deviner une taille de bourrage \(v\le 2^n\) et borner la simulation du solveur à \(2^n\) pas. Une branche peut ainsi utiliser la taille réalisant \(U_T(n)\), sans algorithme pour calculer \(U_T\). Sur une entrée négative, aucun bourrage ne rend valide un faux tableau.

**Généralisation à une sous-famille.** Fixons un prédicat \(P(x,a,\tau)\) vérifiable en temps \(2^{O(n)}\), avec \(|a|=O(n)\). Il suffit que pour chaque \(x\in L\) assez long il existe un \(a\) tel que
\[
 1\ \le\ \bigl|\{\tau:\tau\text{ est un tableau acceptant de }M(x)
                       \text{ et }P(x,a,\tau)\}\bigr|\ \le\ 2^{bn}.
\]
On ajoute \(a\) à l’entrée de \(A_M\) et on impose \(P\) à chaque tableau de la liste. Pour le bon \(a\), fixer le compte exact de cette sous-famille redonne la preuve précédente. Les autres valeurs de \(a\) peuvent désigner des familles arbitrairement grandes.

Cette extension conserve **la conclusion et le taux** pour \(NE\), \(E^{NP[1]}\) et \(E^{NP}_{\parallel}\), avec de nouvelles constantes \(d,K\). **La découverte de \(a\) et du compte** n’est requise ni du langage de bits, qui les reçoit en entrée, ni du décideur de la source, qui devine le circuit déjà spécialisé. Avec des requêtes parallèles, on peut aussi découvrir un bon \(a\) en testant tous les \(a\) et tous les seuils jusqu’à \(2^{bn}+1\). Leur produit reste \(2^{O(n)}\). Le transfert à une requête ne donne pas cette procédure de découverte à une requête.

Un cas extérieur à la famille initiale s’obtient en ajoutant à une machine d’ambiguïté bornée un second mode qui, après acceptation, inscrit librement \(2^n\) bits dans son calcul. Sur les entrées positives, la nouvelle machine a au moins \(2^{2^n}\) tableaux acceptants, tandis que le premier mode fournit toujours la sous-famille voulue. Cela retire bien l’hypothèse globale pour une **machine fixée**. L’existence d’une première source dure convenable reste une hypothèse.

| Classe | Verdict |
|---|---|
| \(NE\) | La condition de sous-famille suffit à \(G(NE)\). Pour une source non ambiguë, \(h=1\) convient sur toute entrée positive. |
| \(E^{NP[q]}\), \(q\ge1\) | Le même langage convient dès une requête. Son calcul de \(NE\) se code en une instance NP de longueur \(2^{O(n)}\). Le budget nul correspond à R1. |
| \(E^{NP}_{\parallel}\) | Même transfert. Sous la borne globale d’ambiguïté, on peut en outre retrouver le bit canonique sans fournir \(h\), en interrogeant en parallèle les seuils réalisables et les valeurs possibles du bit pour chacun. |
| \(NE\cap coNE\) | Sous la borne globale, le graphe du compte exact dans \(NE\) suffit. Pour le langage \(A_M\) de la démonstration, cette condition est également nécessaire. |

**Preuve du dernier verdict.** Supposons \(r(x)\le B=2^{bn}\). Pour \(1\le h\le B\), fixons une adresse \(j\) et deux champs \(z_0,z_1\) de parités opposées. Alors
\[
 r(x)\ge h
 \quad\Longleftrightarrow\quad
 A_M(x,h,j,z_0)\ \lor\ A_M(x,h,j,z_1).
\]
Si \(\overline{A_M}\in NE\), deux certificats négatifs certifient donc \(r(x)<h\). Pour certifier \(r(x)=h\), on présente \(h\) tableaux distincts et on certifie \(r(x)<h+1\). Au bord \(h=B\), la borne de la machine remplace le second test. Au bord \(h=0\), la liste vide suffit pour le premier.

Réciproquement, si le graphe du compte est dans \(NE\), on devine et certifie \(r(x)\), puis on présente la liste triée exhaustive. Pour \(1\le h\le r(x)\), les premiers éléments possibles d’une sous-liste de taille \(h\) sont exactement les \(r(x)-h+1\) premiers de cette liste. Les parcourir permet de vérifier chacune des deux réponses possibles de \(A_M\) en temps \(2^{O(n)}\). Les cas \(h=0\) et \(h>r(x)\) se décident directement. On obtient ainsi l’équivalence pour \(A_M\), y compris sur les entrées où le compteur fourni est faux.

En particulier, pour une source non ambiguë, le graphe du compte est dans \(NE\) exactement lorsque \(L\in coNE\), puisque \(r(x)\in\{0,1\}\) et \(L\in NE\). Pour un sélecteur total de bits dans \(NE\cap coNE\), \(L\in coNE\) est aussi nécessaire à cette méthode. Une branche peut certifier la valeur de chacun des \(2^{O(n)}\) bits puis vérifier l’invalidité du tableau assemblé. La seule appartenance d’une source dure ambiguë à \(NE\cap coNE\) ne fournit pas dans les documents la certification de son compte.

Enfin, l’égalité \(E^{NP}_{\parallel}=E^{NP[O(n)]}\) annoncée est justifiée. Dans un sens, on développe l’arbre des \(O(n)\) réponses. Dans l’autre, on trouve par dichotomie le nombre de réponses positives du lot parallèle, puis une dernière requête en certifie autant à des indices distincts et vérifie la décision finale. Pour le \(W\) général de C-427, le bourrage linéaire donne un budget \(2^{\varepsilon m}\) à la nouvelle longueur \(m\), pour chaque \(\varepsilon>0\) fixé. Le budget \(O(m)\) reste sans preuve pour cette source. Aucune de ces appartenances n’établit une inclusion **stricte** dans \(E^{NP}\).

### R3 et R4 · Témoins faciles, perte et sens des implications

Le maillon quantitatif **suffisant** exige un langage \(A\), une longueur \(dn\) et un vérificateur de tableaux fixés avant \(T\). Pour tout budget \(s\), de petits circuits de \(A\) à toutes les longueurs \(dn\) assez grandes doivent fournir, pour **chaque** entrée positive assez longue, un circuit de tableau accepté de taille au plus \(F(n,s(n))\). Un témoin pour un autre vérificateur demanderait une conversion dont il faudrait compter le coût. Si \(F(n,s(n))\le\lfloor U_T(n)/K_0\rfloor\) finalement, la contradiction de C-427 donne \(C_A(dn)>s(n)\) infiniment souvent. Aucune nécessité de ce maillon pour \(G(\mathcal C)\) n’est établie.

Sous la **seule hypothèse illustrative** \(F(n,s)\le as^p\), avec \(a>0\), \(p\ge1\) fixes et sans perte de longueur, l’inversion donne les garanties suivantes, à facteurs multiplicatifs constants près.

| Budget de tableau | Seuil transmis |
|---|---|
| \(n\sqrt{\log n}\) | \(n^{1/p}(\log n)^{1/(2p)}\) |
| \(n\log n\) | \(n^{1/p}(\log n)^{1/p}\) |
| \(n^{1/\delta}\) | \(n^{1/(\delta p)}\) |
| \(2^{n^{1/k}}\) | \(2^{n^{1/k}/p}\) |
| \(2^{n/k}\) | \(2^{n/(kp)}\) |

**Pour le manuscrit, \(p>1\) fixe rend la garantie déduite sous-linéaire.** Cela détruit le gain que cette inversion permet de prouver. La majoration \(F\le as^p\) reste compatible avec un coût réel linéaire et ne réfute donc pas le taux recherché. La voie du compteur, lorsqu’elle s’applique, conserve \(n\sqrt{\log n}\) à facteur constant près.

La référence identifiable est *In Search of an Easy Witness: Exponential Time vs. Probabilistic Polynomial Time*, d’Impagliazzo, Kabanets et Wigderson, citée dans la `demonstration`. Le document `confrontation` auquel elle renvoie ne figure pas parmi les pièces fournies. **Restent à contrôler** la version pour tout vérificateur fixé, l’attribution du raffinement à Murray et Williams et le numéro « corollaire 1.4 ». Aucun exposant \(p\) du tableau n’est justifié par ces citations.

Conditionnellement à la version qualitative annoncée, \(NE\subseteq P/poly\) donnerait \(NEXP\subseteq P/poly\) par bourrage polynomial, puis des circuits témoins polynomiaux pour le vérificateur voulu. Dans chacun des deux derniers régimes, le budget de tableau domine finalement tout polynôme. La contradiction donnerait donc \(NE\not\subseteq P/poly\) sous l’hypothèse de solveur correspondante. Les taux précis des deux dernières lignes exigent toujours le maillon quantitatif.

Le point ouvert décisif pour la voie du comptage est l’existence d’une **source hors de \(N_6\)** ayant, sur chaque entrée positive assez longue, une sous-famille non vide, désignable et de taille \(2^{O(n)}\). La minoration conditionnelle, son coût et la caractérisation du compte pour \(A_M\) se démontrent sur les pièces fournies. Le témoin à trois projections éprouve la cohérence locale du choix. Il n’établit aucune séparation de classes.