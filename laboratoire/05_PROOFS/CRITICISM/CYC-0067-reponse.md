# CYC-0067 · Réponse au contradicteur, verdicts par voie et obligation de formalisation

## 1. Réponse point par point

1. **Maillon local — objection acceptée.** Le quantificateur « infiniment souvent » de C-427 ne donne aucun écart explicite. J’utilise son vérificateur de construction. Pour chaque solveur \(A\), une **même** machine \(M_A\), de temps \(O(2^{6n})\), est exacte sur toute tranche assez grande où le circuit est petit. La bonne taille déclarée fournit une branche acceptante sur un oui. La sûreté de toute réponse « insatisfiable » utilisée exclut les faux tableaux. Les budgets précis de variables, de clauses et de temps de la réduction restent à contrôler dans C-427.

2. **Portée de la séparation — objection acceptée.** Dans le témoin unaire par blocs, chaque machine rapide rencontre un bloc où l’inversion terminale force une erreur. Pourtant, des intervalles entiers \([N,2^{9N}]\) restent vides. Le circuit y coûte exactement \(2n-1\) portes, comme aux indices impairs de C-429. La dureté stricte y échoue dès que \(B(n)\ge2n-1\), égalité comprise. J’attribue donc l’écart à la variante dont les codes bourrés sont décodables à chaque grande longueur. Ce point reste à vérifier pour le \(W\) original.

3. **Troncature au départ — correction acceptée.** Pour \(f(N)\) portes, le vérificateur utilise \(b(N)=O(N+f(N)\log_2(N^2+f(N)+2))\) choix binaires. Le terme \(N\) couvre notamment la taille déclarée. Au terme de la chaîne, inverser l’acceptation initiale tronquée coûte \(2^{b(N)+O(N)}\). Les simulations intérieures gardent leur budget complet. Cela ramène l’extrémité à \(N2^N\) et, pour un plafond polynomial, retire la condition sur les tailles intérieures.

4. **Facteur logarithmique — objection acceptée dans sa portée exacte.** Avec \(m=\Theta(N^2)\) feuilles adressables choisissant chacune parmi \(\lfloor N/2\rfloor\) entrées, on obtient \(2^{\Omega(N^2\log N)}\) fonctions distinctes sous le plafond quadratique convenablement dimensionné. C’est un **obstacle démontré** à leur énumération exhaustive en \(2^{O(N^2)}\). L’intervalle \([N,N^2]\) par une autre méthode reste **ouvert** ici.

5. **Toute longueur — distinctions acceptées.** Une source unaire échoue à la propriété de désaccord ci-dessous, car l’un des décideurs de \(\varnothing\) et de \(1^*\) est exact sur une infinité de tranches. Le dénombrement change de langage. Sa garantie dans \(E^{NP}\) dépasse la parité en ordre de croissance lorsque \(u/\log(2+u)=\omega(n^3)\). Pour \(u=n^2\), elle reste sous le seuil linéaire. Cette comparaison est asymptotique.

6. **Solveur rapide à une infinité de tailles — correction acceptée.** Pour un ensemble garanti \(G\), on restreint le maximum aux \(v\in G\). Sa seule infinitude ne donne aucun taux de croissance explicite. Hors de \(G\), une expiration peut fermer la branche, mais un faux « insatisfiable » peut la faire accepter à tort. Le dénombrement à champ \(v\) fixé conserve sa garantie sur une bonne taille.

## 2. Tableau final des verdicts

La base \(H(A,T)\) désigne un solveur déterministe exact en temps \(T(v)\) pour toute 3-CNF à \(v\) variables déclarées et au plus \(5v\) clauses. Posons \(u(n)=\max(\{0\}\cup\{1\le v\le2^n:T(v)\le2^n\})\) et \(B(n)=\lfloor u(n)/K\rfloor\), avec le \(K\) de chaque variante. « Sans hypothèse supplémentaire » est relatif à cette base. Son statut dépend de la vitesse prescrite.

| Voie et langage | Ordre de fixation | Hypothèse exacte et lien avec une question ouverte | Garantie obtenue | Verdict |
|---|---|---|---|---|
| Écart exponentiel, \(W\in E^{NP}\) | \(W,d,K\) avant \(A,T\) | Base seule | Un \(n\in[N,N2^N]\), \(C_W(dn)>B(n)\) | transfert démontré sans hypothèse supplémentaire |
| Écart polynomial, \(W_k\in E^{NP}\) | \(k\ge1\) entier, puis \(W_k,d,K\), avant \(A,T\) | \(H_k\) signifie \(B(N)\le N^k\) finalement. Ce plafond est compatible avec la recherche exhaustive | Un \(n\in[N,N^k\lceil\log_2(N+2)\rceil]\), borne entière \(>B(n)\) | transfert démontré sous l’hypothèse nommée \(H_k\) |
| Écart sous solveur quasi polynomial, \(W_{A,q}\in E^{NP}\) | \(q,A\) avant la source et \(W_{A,q},d,K\) | \(H_q\) signifie \(T(v)\le2^{O((\log(v+2))^q)}\), \(q\ge1\) fixé, retard constructible. Cela entraîne \(NP\subseteq\mathrm{QP}\), question ouverte, et \(P=NP\) si \(q=1\) | Un \(n\in[N,\lceil N^q\rceil]\), borne entière \(>B(n)\) | transfert démontré sous l’hypothèse nommée \(H_q\) |
| Toute longueur par source, \(W_L\in E^{NP}\) | \(L,W_L,d,K\) avant \(A,T\) | \(H_S\), désaccord défini en partie 3. L’égalité ouverte \(NE=coNE\) suffit à \(H_S\). Le statut publié de \(H_S\) reste à contrôler | \(C_{W_L}(dn)>B(n)\) finalement | transfert démontré sous l’hypothèse nommée \(H_S\) |
| Toute longueur par dénombrement, \(V_A\in E^{NP}\) | \(A\) avant \(V_A\), pour tout \(T\) admissible | Base seule | \(\Omega((u(n)/\log(2+u(n)))^{1/3})\), \(n=\lfloor\ell/D\rfloor\), pour \(u(n)\) assez grand | transfert démontré sans hypothèse supplémentaire |
| Toute longueur par dénombrement, \(F\in E^{\Sigma_2^P}\) | \(F\) fixé indépendamment de tout solveur | Inconditionnel | \(C_F(\ell)>\lfloor a2^\ell/\ell\rfloor\) finalement | transfert démontré sans hypothèse supplémentaire |
| Toute longueur par dénombrement, \(F\in E\) | Même \(F\) canonique fixé avant le solveur | \(H_P\) signifie qu’un solveur polynomial existe. Par bourrage de 3-SAT, \(H_P\) équivaut à la question ouverte \(P=NP\) répondue positivement | Même borne, supérieure à \(B(n)\) pour \(\ell=2n\) assez grand | transfert démontré sous l’hypothèse nommée \(H_P\) |

## 3. Énoncés corrigés et sens des implications

**Écarts.** Pour chacun des couples \((f,h)\) des deux premières lignes, avec \(f(N)=2^N\) ou \(N^k\) respectivement, il existe \(W,d,K\) tels que pour tout \((A,T)\) admissible il existe \(N_0\) tel que, pour tout \(N\ge N_0\),
\[
 C_W(dN)>\min(B(N),f(N))
 \quad\text{ou}\quad
 \exists i\in(N,h(N)]\quad C_W(di)>B(i).
\]
L’accord de tranche est **nécessaire seulement** à l’existence du petit circuit. Sous le double plafond initial, le vérificateur tronqué et le vérificateur complet donnent la même réponse correcte au départ. L’accord à chaque indice suivant propagerait ce bit jusqu’à son complément. Ainsi \(B(N)\le f(N)\) au seul départ **suffit** à la borne entière. Pour \(T(v)=2^{\lceil\sqrt v\rceil}\), \(v\le N^2\) caractérise le délai et \(u(N)=N^2\) finalement. Pour tout solveur satisfaisant \(H_q\), décider la 3-CNF d’acceptation initiale de taille \(2^{O(N)}\) en \(2^{O(N^q)}\) **suffit** à inverser au terme annoncé, au départ même si \(q=1\). L’écart polynomial ou linéaire à borne entière pour \(u\) général reste ouvert ici.

**Source.** \(H_S\) affirme \(\exists L\in NE\,\forall M\) non déterministe de temps \(O(2^{6n})\,\exists n_M\,\forall n\ge n_M\,\exists x\in\{0,1\}^n,\ M(x)\ne L(x)\), où \(M(x)\) désigne son bit d’acceptation. Le désaccord avec le seul \(M_A\) **suffit** pour chaque solveur fixé. La hiérarchie fournit des désaccords arbitrairement tardifs. Sous \(NE=coNE\), complémenter l’acceptation sous horloge sur un code bourré de chaque longueur **suffit** à établir \(H_S\).

**Dénombrement.** Pour chaque \(A\), il existe \(V_A,D\) donnant la borne du tableau à chaque longueur admissible. Fixer \(v=u(n)\) **suffit** à certifier par requêtes NP de préfixe une table difficile dont le test de petit circuit utilise \(O(s^3\log(s+2))\) variables et clauses. Le report par sélecteur **suffit** aussi à obtenir \(>B(\lfloor(\log_2 n)/9\rfloor)\) à longueur \((d+1)n\), par restriction et monotonie de \(u\). La borne entière générale dans \(E^{NP}\) reste ouverte ici. Enfin, il existe \(a>0\) et un langage \(F\) sélectionnant la première table échappant aux circuits de taille \(\lfloor a2^\ell/\ell\rfloor\) à chaque grande longueur. Un test de complétion en \(\Sigma_2^P\) **suffit** à cette sélection en temps exponentiel avec oracle. \(P=NP\) **suffit** à rendre ce test polynomial en taille de table.

## 4. Obligation de formalisation

Aucun Lean n’a été compilé dans ce cycle. Le plus petit lemme utile porte sur une chaîne booléenne finie. Pour tous \(a:\mathbb N\to\mathrm{Bool}\) et \(N\le h\), si \(a_h=\neg a_N\), il existe \(i\) avec \(N\le i<h\) et \(a_i\ne a_{i+1}\). Une induction sur \(h-N\) suffit. Le transfert local, la troncature, les horloges, les codages et le dénombrement resteraient hors formalisation.

C-427 et C-429 sont identifiables dans la spécification fournie. La *Carte des obligations*, la *Confrontation* et les attributions à Žák, Seiferas–Fischer–Meyer, Fortnow–Santhanam et Chen–Lyu–Williams restent à contrôler.