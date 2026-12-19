# CYC-0066 · Réponse au contradicteur, verdicts par classe et obligation de formalisation

## 1. Réponse aux objections

- **Compte exact — acceptée.** Pour les projections \(001,010,100\), les réponses obtenues adresse par adresse donnent \(111\) pour \(h=1\), \(011\) pour \(h=2\) et \(001\) pour \(h=3\). Une surestimation du compte rend toute liste impossible. Je retiens donc l’exhaustivité comme garantie de cohérence. Le contre-exemple réfute la sélection existentielle indépendante à chaque adresse. La possibilité d’un autre sélecteur reste ouverte.
- **Sous-famille désignable — acceptée.** Il suffit qu’un paramètre court désigne une famille non vide assez petite sur chaque entrée positive assez longue. Le paramètre et son compte peuvent dépendre de l’entrée, mais doivent être communs à toutes ses adresses. Cela affaiblit l’exigence pour une machine fixée. L’existence d’une source dure convenable reste ouverte.
- **Complément de \(A_M\) — acceptée.** Sous ambiguïté globalement bornée, certifier le compte exact caractérise l’appartenance de ce langage précis à \(NE\cap coNE\), y compris lorsque le compteur fourni est faux. La nécessité pour un transfert quelconque demeure inconnue.
- **Source déterministe et seuil de parité — acceptées.** La nécessité de \(D_6\) s’étend aux sélecteurs avec paramètre court. Au seuil de parité, la stricte inégalité de C-427 procure encore un gain entier. Les deux corrections sont précisées ci-dessous.
- **Vérification et pertes — acceptées.** La preuve réutilise le vérificateur local de C-427 et doit respecter le nombre de variables déclarées pour un \(T\) non monotone. Les exemples numériques rapportés dans `experience` illustrent les inversions. Leur portée est arithmétique. L’existence d’un lemme quantitatif de témoins faciles reste à établir.

## 2. Verdicts par classe

Posons \(N_6=\mathrm{NTIME}(2^{6n})\) sur machines multirubans. \(H(T)\) signifie qu’un solveur déterministe exact décide en au plus \(T(v)\) pas toute 3-CNF à \(v\) variables déclarées et au plus \(5v\) clauses. Écrivons
\[
U_T(n)=\max(\{0\}\cup\{1\le v\le2^n:T(v)\le2^n\}),\qquad B_{T,K}(n)=\lfloor U_T(n)/K\rfloor .
\]
Dans chaque ligne, la borne signifie qu’il existe \(W\) dans la classe et des entiers \(d,K\ge1\) fixés **avant** \(T\) tels que, pour tout \(T\) satisfaisant \(H(T)\), \(C_W(dn)>B_{T,K}(n)\) pour une infinité de \(n\). Les constantes peuvent changer entre constructions.

- \(D_6\) signifie \(E\setminus N_6\ne\varnothing\).
- \(H_s\) signifie qu’il existe une machine \(M\) de temps \(2^{O(n)}\), avec \(L(M)\notin N_6\), des entiers \(b,c\ge1\) et un prédicat \(P(x,a,\tau)\) vérifiable en temps \(2^{O(n)}\) tels que, pour tout \(x\in L(M)\) assez long, il existe \(|a|\le cn\) sélectionnant par \(P\) entre \(1\) et \(2^{bn}\) tableaux acceptants distincts, où \(n=|x|\).
- \(H_c\) signifie qu’il existe une telle machine dure et un entier \(b\ge1\) avec, pour tout \(x\), un compte total \(r(x)\le2^{bn}\) et un graphe \(\{(x,h):h=r(x)\}\) dans \(NE\).

| Classe | Verdict | Hypothèse supplémentaire | Borne stricte, infiniment souvent | Rapport aux problèmes ouverts |
|---|---|---|---|---|
| \(E\) | transfert démontré sous l’hypothèse nommée \(D_6\) | \(D_6\) | \(B_{T,K}\) | \(D_6\) suffit à séparer \(NP\) et \(EXP\), question ouverte. Équivalence à contrôler. |
| \(NE\cap coNE\) | transfert démontré sous l’hypothèse nommée \(H_c\) | \(H_c\) | \(B_{T,K}\) | Existence ouverte dans les pièces, sans conséquence classique identifiée. |
| \(NE\) | transfert démontré sous l’hypothèse nommée \(H_s\) | \(H_s\) | \(B_{T,K}\) | Même statut pour \(H_s\). |
| \(E^{NP}\) à une requête | transfert démontré sous l’hypothèse nommée \(H_s\) | \(H_s\) | \(B_{T,K}\) | Même statut. |
| \(E^{NP}\) non adaptatif | transfert démontré sous l’hypothèse nommée \(H_s\) | \(H_s\) | \(B_{T,K}\) | Même statut. |
| \(E^{NP}\) | transfert démontré sans hypothèse supplémentaire | Aucune au-delà de \(H(T)\) | \(B_{T,K}\) | Acquis C-427 du `spec`. |

## 3. Énoncés corrigés et sens des implications

**Seuil de C-427.** Aux longueurs de transfert, \(B_{T,K}(n)\ge2n-1\) suffit et constitue le seuil exact pour améliorer la garantie des \(2n\) bits de parité. Pour \(T(v)=2^{cv}\), \(c<1/(2K)\) suffit à améliorer le coefficient linéaire. À l’égalité, \(U_T(n)=2Kn\) finalement, donc \(C_W(dn)\ge2n+1\) infiniment souvent.

**Descente déterministe.** \(D_6\) suffit par simulation de l’unique calcul du décideur choisi. Réciproquement, un sélecteur dans \(E\) pour une source dure suffit à établir \(D_6\) en essayant tous les paramètres de \(O(n)\) bits et en vérifiant chaque tableau reconstruit en temps \(2^{O(n)}\). Cette nécessité porte seulement sur la méthode. La réciproque du transfert général vers \(D_6\) reste ouverte. \(NP\subseteq N_6\) et \(E\subseteq EXP\) expliquent le sens de la séparation du tableau.

Un solveur polynomial suffit à obtenir \(P=NP\) par ajout de variables inutilisées, puis \(E^{NP}=E\) par simulation des requêtes. Les \(W,d,K\) de C-427 conviennent alors tels quels. Pour tout entier fixé \(k\ge1\), un solveur en \(2^{O((\log v)^k)}\) suffit à simuler \(W\) en \(2^{O(n^k)}\). Bourrer jusqu’à \(dm\), \(m=n^k\), donne dans \(E\) le seuil \(B_{T,K}(m^{1/k})\), soit \(2^{\Omega(m^{1/k^2})}\) pour \(T(v)=2^{(\log_2 v)^k}\).

**Comptage.** Sous \(H_s\), pour \(1\le h\le2^{bn}\), le langage accepte \((x,a,h,j,z)\) si une liste strictement croissante de \(h\) tableaux sélectionnés a pour premier élément \(\tau\) avec \(\tau(j)\oplus\mathrm{parité}(z)=1\). Pour \(h=0\), il rend la parité des \(2n\) bits de \(z\). Vérifier la liste en temps exponentiel suffit pour \(NE\), donc une requête NP de longueur exponentielle suffit. Pour chaque \(x\) positif assez long, fixer un bon \(a\), son compte exact et \(z=0^{2n}\) suffit à extraire un circuit de tableau. Une majoration finalement valable fournirait ces circuits pour chaque tel \(x\). Le vérificateur de C-427 devine le circuit et le bourrage \(v\le2^n\), puis limite le solveur à \(2^n\) pas. La branche réalisant \(U_T(n)\) suffit à la contradiction avec \(L(M)\notin N_6\).

**Compte et complément.** Sous la borne globale, le graphe dans \(NE\) suffit pour certifier les deux réponses de \(A_M\) par la liste exhaustive. Pour \(1\le h\le r\), ses \(r-h+1\) premiers éléments sont exactement les têtes possibles. Réciproquement, \(\overline{A_M}\in NE\) suffit pour certifier \(r<h\) par deux refus à parités opposées. Présenter \(h\) tableaux et certifier \(r<h+1\) donne l’égalité, borne globale au dernier seuil comprise. Pour une source non ambiguë, \(h=1\) suffit sur les entrées positives et le graphe est dans \(NE\) exactement si \(L\in coNE\). Pour un sélecteur total général, \(L\in coNE\) est **nécessaire seulement** au vu de cet argument, par certification de tous les bits puis de l’invalidité du tableau.

Développer l’arbre des réponses suffit à paralléliser \(O(n)\) requêtes. Inversement, une dichotomie sur le nombre de réponses positives puis une requête certifiant leurs indices distincts suffit à simuler le lot en \(O(n)\) requêtes. Aucune inclusion stricte n’en découle.

**Témoins faciles.** Il suffit de fixer avant \(T\) un langage \(A\), \(d\) et le vérificateur tels que, pour tout budget \(s\), \(C_A(dn)\le s(n)\) finalement fournisse à chaque entrée positive assez longue un circuit accepté de taille \(F(n,s(n))\le B_{T,K_0}(n)\). Alors \(C_A(dn)>s(n)\) infiniment souvent. À longueur conservée, l’hypothèse illustrative \(F(n,s)\le as^p\), \(a>0,\ p\ge1\) fixes, donne dans les cinq régimes demandés les seuils respectifs, à facteur constant près,
\[
(n\sqrt{\log n})^{1/p},\quad(n\log n)^{1/p},\quad n^{1/(\delta p)},\quad 2^{n^{1/k}/p},\quad 2^{n/(kp)}.
\]
Pour \(p>1\), la première garantie devient sous-linéaire. Le comptage conserve le gain du manuscrit. La version qualitative pour le vérificateur fixé d’*In Search of an Easy Witness*, d’Impagliazzo, Kabanets et Wigderson, reste à contrôler, ainsi que l’attribution à Murray et Williams et le « corollaire 1.4 ». Aucun \(p\) n’est établi.

## 4. Obligation de formalisation

Aucun Lean n’a été compilé dans ce cycle. Le plus petit lemme utile porte sur l’exhaustivité. Pour tout ensemble fini \(S\) et toute liste sans doublon \(\ell\) à éléments dans \(S\), \(|\ell|=|S|\) suffit à conclure que \(\ell\) énumère \(S\). Si \(S\) est non vide et \(\ell\) strictement croissante, sa tête est donc \(\min S\), indépendamment de l’adresse interrogée. Les machines, les circuits, les coûts du vérificateur et l’existence des sources resteraient hors de cette formalisation.