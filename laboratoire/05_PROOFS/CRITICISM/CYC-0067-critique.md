**L’écart exponentiel est démontrable pour une variante de C-427, et on peut le ramener de \([N,2^{9N}]\) à \([N,N2^N]\) sans perte sur la borne entière.** Pour le solveur test \(T(v)=2^{\lceil\sqrt v\rceil}\), l’intervalle \([N,N^2\lceil\log_2(N+2)\rceil]\) tient également. Le facteur logarithmique correspond à un coût réel pour une preuve qui énumère les descriptions de circuits. Cela laisse ouverte la cible \([N,N^2]\) par une autre méthode.

Ces résultats utilisent le **transfert local** décrit dans la démonstration. L’énoncé « une infinité de \(n\) » de C-427, pris isolément, ne suffit pas. Deux témoins permettent de préciser cette distinction.

## 1. Deux témoins pour attaquer la preuve

**Une source séparée peut laisser vide un intervalle entier \([N,2^{9N}]\), infiniment souvent.** Voici une construction unaire. Prenons \(m_1=16\), \(h_j=2^{9m_j}\) et \(m_{j+1}=2^{10h_j}\). Affectons aux blocs \([m_j,h_j]\) une énumération effective simple de machines binaires non déterministes dans laquelle chaque machine revient infiniment souvent. Seuls les mots \(1^i\) de ces blocs peuvent appartenir à la source.

Dans le bloc \(j\), notons \(a_i\) la réponse de la machine affectée sur \(1^i\), sous l’horloge \(2^{7i}\). Posons \(L(1^i)=a_{i+1}\) pour \(m_j\le i<h_j\), puis \(L(1^{h_j})=1-a_{m_j}\). La source est dans \(NE\). À l’intérieur du bloc, une simulation non déterministe suffit. Au terme, l’énumération des suites de choix coûte \(2^{2^{7m_j}+O(m_j)}\), ce qui tient dans \(2^{O(h_j)}\). Pour repérer le bloc d’une entrée de longueur \(i\), on peut arrêter le calcul des bornes dès qu’elles dépassent \(i\).

Toute machine de temps \(O(2^{6i})\) retrouve un bloc où son horloge la couvre. L’accord sur tout ce bloc entraînerait \(a_{m_j}=1-a_{m_j}\). La source possède donc la séparation requise. Pourtant, pour \(N=h_j+1\) et \(j\) assez grand, on a \(2^{9N}<m_{j+1}\). Toutes les tranches de cet intervalle sont vides. Le tableau y est nul et le circuit de \(W\) y a exactement \(2n-1\) portes, par le même argument de parité que dans C-429. Si \(B(n)\ge 2n-1\) dans l’intervalle, **aucun** de ses indices n’est difficile. C’est notamment le cas pour la borne du solveur test, sous l’hypothèse de son existence.

**Le logarithme du cas quadratique résiste à un simple recodage.** Prenons \(p=\lfloor N/2\rfloor\) entrées de données et un champ d’adresse sélectionnant l’une de \(m\) feuilles, où \(m\) est une puissance de deux de l’ordre de \(N^2\). À chaque feuille, choisissons indépendamment l’une des \(p\) entrées. Un arbre de multiplexeurs réalise chacune des fonctions obtenues avec \(O(m)\) portes. Deux choix distincts donnent deux fonctions distinctes, comme on le voit en fixant une adresse où ils diffèrent. La constante dans \(m\) peut être choisie assez petite pour respecter le plafond \(\lfloor N^2/K\rfloor\).

Il y a ainsi \(p^m=2^{\Omega(N^2\log N)}\) fonctions distinctes sur au plus \(dN\) entrées. Même une énumération qui élimine toutes les descriptions redondantes ne peut les parcourir en \(2^{O(N^2)}\) pas. **La limite concerne l’énumération de tous les circuits admissibles.** Elle laisse la possibilité d’exploiter la structure des véritables tableaux ou de décider l’acceptation initiale sans les énumérer.

## 2. Le maillon local et un écart plus court

Pour une source fixée, le maillon consommé est l’existence, pour chaque solveur \(A\), d’**une même machine** \(M_A\) telle que, pour tout \(n\) assez grand,
\[
 C_W(dn)\le B(n)\quad\Longrightarrow\quad L(M_A)_n=L_n.
 \tag{1}
\]
La preuve décrite demande deux garanties distinctes. Sur un oui, le bon circuit et un nombre déclaré de variables convenable donnent une branche acceptante dans le délai. Sur un non, aucune branche ne doit pouvoir faire valider un faux tableau. La première garantie utilise l’existence d’une bonne taille \(v\). La seconde porte sur **toutes les tailles essayées**. La machine peut deviner \(v\) sans calculer \(U_T(n)\), même pour \(T\) non monotone.

Le point à contrôler dans C-427 est quantitatif. Le test de faute doit tenir au nombre de variables et de clauses permis par la taille choisie, et la préparation, la devinette et la simulation bornée doivent tenir dans l’horloge de \(M_A\). La spécification donne le principe de ce vérificateur. Elle ne reproduit pas sa réduction détaillée. Une fois (1) admis, le sens logique est précis : un désaccord de tranche **suffit** à la dureté. Un accord ne fournit aucun circuit.

On peut limiter les choix **au seul point initial de la chaîne**. Soit \(f(t)\le 2^t\) un plafond explicite, tel que ceux ci-dessous. Écrivons le vérificateur de façon qu’il devine d’abord la taille du circuit, puis les portes effectivement utilisées. Une bonne branche utilisant au plus \(f(t)\) portes consomme au plus
\[
 b(t)=O\!\left(t+f(t)\log_2(t^2+f(t)+2)\right)
\]
choix binaires. Le terme \(t\) paie notamment le champ de taille déclarée. Le logarithme paie les deux prédécesseurs de chaque porte. La majoration \(dt\le t^2\) pour \(t\) assez grand permet de fixer le budget avant de connaître la constante \(d\) de la variante. Après la devinette, le contrôle est déterministe.

Prenons une longueur terminale constructible \(h(N)>N\) telle que \(b(N)=O(h(N))\). Sur la chaîne de code bourré commençant en \(w\), de longueur \(N\), la source simule la machine codée sur l’entrée suivante à chaque point intérieur. Au terme, elle inverse son acceptation sur \(w\) **tronquée à \(b(N)\) choix** et à l’horloge exponentielle. Cette inversion coûte \(2^{b(N)+O(N)}\), donc \(2^{O(h(N))}\). La source reste dans \(NE\). On peut réserver le préfixe \(0\) à la source séparée de C-427 et le préfixe \(1\) aux chaînes pour conserver la séparation ordinaire.

Fixons maintenant le code de \(M_A\). Si \(C_W(dN)\le\min(B(N),f(N))\), les versions complète et tronquée de \(M_A\) répondent toutes deux correctement sur \(w\). Si, de plus, tous les indices \(N<i\le h(N)\) sont faciles à borne entière, (1) propage cette réponse jusqu’au terme, où elle est inversée. On obtient donc la disjonction
\[
 C_W(dN)>\min(B(N),f(N))
 \quad\text{ou}\quad
 \exists i\in(N,h(N)]\quad C_W(di)>B(i).
 \tag{2}
\]
Cela retire une hypothèse de la preuve proposée. **Pour garantir un indice difficile à borne entière dans cet intervalle, il suffit que \(B(N)\le f(N)\) au départ.** Aucune majoration par \(f(i)\) n’est requise aux points intérieurs.

| Plafond au départ | Intervalle garanti à borne entière |
|---|---|
| \(f(N)=2^N\) | \([N,N2^N]\) pour tout \(N\) assez grand, puisque \(B(N)\le 2^N\) pour tout \(T\). |
| \(f(N)=N^k\), \(k\ge1\) fixé | \([N,N^k\lceil\log_2(N+2)\rceil]\) dès que \(B(N)\le N^k\). Un majorant polynomial éventuel de \(U_T\) permet de fixer un tel \(k\). |
| \(T(v)=2^{\lceil\sqrt v\rceil}\) et \(f(N)=N^2\) | Le même intervalle avec \(k=2\), puisque \(T(v)\le2^N\) équivaut à \(v\le N^2\) et que \(N^2\le2^N\) finalement. |

Pour chaque plafond fixé, l’ordre est \(\exists W,d,K\ \forall(A,T)\ \exists N_0\ \forall N\ge N_0\), avec \(W\in E^{NP}\) et les constantes de **cette variante**. Le seuil dépend notamment du code du vérificateur et de son horloge. La densité des codes intervient exactement au choix de \(w\) de longueur \(N\). Elle donne un point de départ pour chaque \(N\), sans révéler l’indice difficile à l’intérieur de l’intervalle. Le témoin unaire montre ce qui peut arriver si l’on conserve la séparation et que l’on perd cette couverture. Pour le \(W\) original, le codage reste à vérifier.

Il existe aussi une voie à borne entière lorsque \(T(v)\le 2^{O((\log(v+2))^q)}\), pour \(q\ge1\) fixé et un retard constructible. L’acceptation sous horloge au départ s’encode par un tableau de calcul et une 3-CNF de taille \(2^{O(N)}\). Le bourrage en variables déclarées assure la limite de \(5v\) clauses. **Le solveur décide alors l’acceptation de départ** en \(2^{O(N^q)}\), ce qui permet à la source d’inverser la réponse à \(h(N)=\lceil N^q\rceil\). Pour \(q=1\), elle l’inverse sur le code de départ lui-même. Cette source utilise le solveur dans sa définition. La seule \(H(T)\), sans cette majoration temporelle, ne donne pas ce coût. Un écart polynomial ou linéaire à borne entière pour \(U_T\) général reste sans preuve ici.

## 3. Verdict à toute longueur

**Par la source.** Une hypothèse suffisante est qu’il existe \(L\in NE\) telle que, pour chaque machine non déterministe \(M\) de temps \(O(2^{6n})\), il existe \(n_M\) tel que **chaque** \(n\ge n_M\) admette un \(x\) de longueur \(n\) où \(M\) se trompe. Le témoin peut dépendre de \(M\) et de \(n\). Pour un solveur donné, seul le désaccord avec son \(M_A\) est consommé. La hiérarchie reproduite dans la spécification donne des désaccords arbitrairement tardifs. Le passage à chaque longueur est une hypothèse supplémentaire.

Sous \(NE=coNE\), le complément de l’acceptation universelle sous horloge appartient à \(NE\). Des codes bourrés à chaque longueur donnent alors la propriété suffisante. Son statut inconditionnel comme problème ouvert publié, dans le modèle multiruban précis, est **à contrôler**. Une source unaire échoue nécessairement à cette propriété : parmi les deux machines décidant \(\varnothing\) et \(1^*\), l’une est exacte sur une infinité de tranches entières. Pour la source vide aux longueurs impaires de C-429, l’égalité \(B(n)=2n-1\) suffit déjà à faire échouer la dureté stricte aux indices impairs. En dessous de ce seuil, la parité donne directement la borne.

**Par dénombrement dans \(E^{NP}\).** La borne affaiblie proposée tient pour un autre langage \(V_A\). Une table de \(\Theta(s\log(s+2))\) bits, avec une constante assez grande, peut échapper à tous les circuits de \(s\) portes sur ses bits d’adresse. Pour une table fixée, la formule « un circuit réalise toutes ses lignes » partage la description du circuit et utilise \(O(s^2)\) portes de vérification par ligne. Cela donne \(O(s^3\log(s+2))\) variables et clauses après conversion.

À taille déclarée \(v\) fixée dans l’entrée, l’oracle NP peut deviner une complétion de table puis vérifier que \(A\) répond « insatisfiable » dans le délai. Le bourrage de la requête rend cette vérification polynomiale en sa longueur. Des requêtes de préfixe choisissent une même table pour tous ses bits. Fixer ensuite \(v=U_T(n)\) garantit que la sélection aboutit à une table difficile. Cette restriction n’exige ni monotonie de \(T\), ni algorithme découvrant le bon \(v\). Avec \(n=\lfloor\ell/D\rfloor\), elle donne à chaque longueur \(\ell\), pour \(U_T(n)\) assez grand,
\[
 C_{V_A}(\ell)=\Omega\!\left(
 \left(\frac{U_T(n)}{\log(2+U_T(n))}\right)^{1/3}\right).
\]
Pour le solveur test, cette garantie est inférieure à la borne linéaire déjà fournie par la parité. Le report par sélecteur est également valide : on fixe une tranche difficile entre \(m=\lfloor(\log_2 n)/9\rfloor\) et \(n\). Comme \(U_T\) est non décroissante même quand \(T\) ne l’est pas, la restriction donne \(>B(m)\) à la longueur \((d+1)n\). Ici encore, l’existence de la restriction suffit.

**Par dénombrement dans \(E\) si \(T\) est polynomial.** Sans hypothèse sur le solveur, le test de préfixe « il existe une complétion que tout circuit d’au plus \(s\) portes rate sur une ligne » est dans \(\Sigma_2^P\) en taille de table. Pour une table et un circuit fixés, toutes les lignes se parcourent en temps polynomial en cette taille. Le dénombrement permet \(s=\lfloor a2^\ell/\ell\rfloor\) avec une constante \(a>0\) assez petite. Le choix successif des bits donne la borne à **chaque** grande longueur dans \(E^{\Sigma_2^P}\).

Si \(T\) est polynomial, le bourrage de la 3-SAT générale au format \(5v\) donne \(P=NP\). L’existence d’un petit circuit pour une table explicite devient décidable en temps polynomial, de même que son complément. Le test existentiel de complétion devient alors lui aussi polynomial. **Le langage obtenu appartient à \(E\) et vérifie \(C(\ell)>\lfloor a2^\ell/\ell\rfloor\) pour toute \(\ell\) assez grande.** À \(\ell=2n\), cela dépasse \(B(n)\le2^n\). Le changement de longueur et le choix d’un nouveau langage font partie du résultat.

## 4. Solveur garanti seulement à une infinité de tailles

Si \(G\) est l’ensemble des tailles garanties, on peut remplacer \(U_T(n)\) par le maximum restreint aux \(v\in G\). Pour (1), l’exactitude complète hors de \(G\) peut même être relâchée : il suffit qu’**aucune réponse utilisée pour certifier l’absence de faute ne soit fausse**. Un dépassement de délai peut simplement fermer la branche. L’infinitude de \(G\) ne donne aucun taux explicite de croissance du maximum.

Si des réponses « insatisfiable » erronées sont possibles hors de \(G\), deviner la taille compromet la sûreté du transfert. Par exemple, un procédé exact aux tailles paires qui répond toujours « insatisfiable » aux tailles impaires peut valider une formule de faute satisfiable après bourrage impair. La construction directe par champ \(v\) garde en revanche sa garantie sur la **restriction à une bonne taille**. Les réponses sur les autres champs ne changent pas la table de cette restriction.

Les références identifiables dans le corpus sont C-427 et C-429 tels que reproduits dans la spécification. La *Carte des obligations* et la *Confrontation* sont mentionnées sans être fournies. Les attributions à Žák, Seiferas–Fischer–Meyer, Fortnow–Santhanam et Chen–Lyu–Williams restent à contrôler. Les témoins et les bornes ci-dessus relèvent d’arguments mathématiques, sans validation expérimentale revendiquée.