# Approcher la taille minimale d’un circuit à partir de tables uniformes

## Questions et réponses

**Que relie le théorème de Hirahara sur MCSP ?** Deux tâches diffèrent par leurs entrées et par leur exigence de précision. L’une approxime la taille minimale d’un circuit pour toute fonction donnée par sa table de vérité. L’autre décide, sur des tables tirées uniformément, si cette taille est inférieure ou égale à un seuil fixé. En 2018, Hirahara démontre que l’existence d’algorithmes probabilistes efficaces pour ces deux tâches est équivalente, sous les garanties détaillées ci-dessous. [Théorème 3, p. 5](https://eccc.weizmann.ac.il/report/2018/138/download/#page=5)

**Une bonne proportion de réponses correctes sur des tables aléatoires suffit-elle ?** L’algorithme doit aussi limiter son risque de verdict erroné à $1/8$ sur **chaque** table. Il peut dire « je ne sais pas ». La deuxième condition limite la fraction de tables sur lesquelles il donne souvent cette réponse. [Définition 48, p. 25](https://eccc.weizmann.ac.il/report/2018/138/download/#page=25)

**Que représente le facteur d’approximation ?** Si la plus petite réalisation comporte $k$ portes et si la table comporte $N$ bits, le circuit recherché peut utiliser jusqu’à $N^{1-\varepsilon}k$ portes pour une constante $\varepsilon>0$. Il doit donner la valeur prescrite à **chacune** des $N$ adresses. [Définition 45, p. 25](https://eccc.weizmann.ac.il/report/2018/138/download/#page=25)

## Un seuil fourni au pire cas, un seuil fixé en moyenne

Notons $T$ la table entière d’une fonction de $n$ variables, $N=2^n$ sa longueur et $C(T)$ le nombre minimal de portes d’un circuit qui la calcule. Pour $0<\varepsilon\le1$ fixé, la décision approchée reçoit $(T,s)$, avec $s$ entier. Elle répond OUI pour $C(T)\le s$ et NON pour $C(T)>N^{1-\varepsilon}s$. Dans l’intervalle $s<C(T)\le N^{1-\varepsilon}s$, les deux réponses sont permises. Ainsi, à $n=8$, $\varepsilon=1/2$ et $s=2$, les seuils sont 2 et 32. Une taille égale à 32 appartient encore à l’intervalle libre. À $\varepsilon=1$, les seuils coïncident et on retrouve MCSP exact. [Définition 44, p. 25](https://eccc.weizmann.ac.il/report/2018/138/download/#page=25)

Au cas moyen, l’entrée contient seulement $T$. Chacun de ses $N$ bits est tiré indépendamment à pile ou face, ce qui donne la loi uniforme $U_N$ sur les $2^N$ tables. Pour une constante $0<\alpha<1$, la question exacte est $L_\alpha(T)=\mathbf1[C(T)\le 2^{\alpha n}]$. La partie entière du seuil donne le même verdict. Le coût polynomial se mesure en la longueur explicite de l’entrée, soit $N$ pour cette tâche. [Définition 47, p. 25](https://eccc.weizmann.ac.il/report/2018/138/download/#page=25)

L’heuristique $A$ peut retourner OUI, NON ou $\bot$ pour s’abstenir. Deux tirages interviennent, celui de la table et celui des bits aléatoires $r$ de l’algorithme.

| Garantie exigée | Ce qu’elle mesure |
|---|---|
| Pour tout $T$, $\Pr_r[A(T;r)\notin\{L_\alpha(T),\bot\}]\le 1/8$. | La probabilité de donner le mauvais verdict pour cette table précise. |
| À toute longueur $N=2^n$, $\Pr_{T\sim U_N}[\Pr_r[A(T;r)=\bot]>1/8]\le\delta(N)$. | La masse uniforme des tables sur lesquelles l’abstention dépasse $1/8$. |

Sur chaque table en dehors de cette seconde exception, la probabilité de donner la bonne réponse vaut au moins $3/4$. L’appellation *randomized errorless heuristic* de l’article recouvre précisément ces deux inégalités. Dans $\mathrm{AvgBPP}$, pour tout entier $d\ge1$, une heuristique polynomiale atteint $\delta(N)=N^{-d}$, l’algorithme pouvant dépendre de $d$. Exemple de piège de mesure, le décideur qui dit toujours NON se trompe sur une fraction uniforme tendant vers zéro, puisque les circuits de $N^\alpha$ portes n’ont que $2^{o(N)}$ descriptions de taille bornée dans le codage usuel. Mais sur la fonction constante zéro, sa probabilité d’erreur vaut un pour tout $n$ assez grand. [Définition 48 et comptage du lemme 49, p. 25–26](https://eccc.weizmann.ac.il/report/2018/138/download/#page=25)

## Dans quel sens s’applique la réduction ?

Les théorèmes 3 et 50 rendent équivalentes les affirmations suivantes. Chaque exposant est choisi une fois pour toutes les longueurs et séparément dans chaque affirmation. [Théorème 3, p. 5](https://eccc.weizmann.ac.il/report/2018/138/download/#page=5) · [Théorème 50, p. 26](https://eccc.weizmann.ac.il/report/2018/138/download/#page=26)

1. Pour un $\varepsilon>0$, la décision au pire cas est dans Promise-BPP. Un algorithme probabiliste polynomial répond correctement avec probabilité au moins $2/3$ pour chaque couple promis.
2. Pour un $\varepsilon'>0$, un algorithme probabiliste polynomial construit sur chaque table, avec probabilité de succès constante, un circuit correct de taille au plus $N^{1-\varepsilon'}C(T)$. On peut vérifier ce circuit sur la table et le comparer à $N^{1-\varepsilon'}s$ pour obtenir une décision en Promise-RP, avec rejet certain des NON promis.
3. Pour un $0<\alpha<1$, la décision exacte au seuil $N^\alpha$ sous $U_N$ appartient à $\mathrm{AvgBPP}$. Est aussi équivalente l’existence de constantes $\alpha,\delta$ dans $(0,1)$ pour lesquelles les deux garanties du tableau sont atteintes.

Du pire cas vers le cas moyen, on interroge le décideur au seuil $2^{\varepsilon n/2}$, à l’arrondi près. Les réponses NON permettent de reconnaître de nombreuses tables grandes, puisque presque toutes dépassent le seuil supérieur $2^{(1-\varepsilon/2)n}$. Dans l’autre sens, l’heuristique fournit un test efficace qui reconnaît une proportion positive des tables uniformes et écarte toutes les fonctions de petite taille avec erreur bornée. La reconstruction exploite la **description** du circuit qui réalise le test. Elle produit une première approximation de la fonction, puis corrige les désaccords à partir de la table complète pour obtenir un circuit exact. Ce passage explique pourquoi une simple fréquence de réussite, sans algorithme effectif qui la réalise, ne fournit pas de circuit sur une table arbitraire. [Définition 41, p. 23](https://eccc.weizmann.ac.il/report/2018/138/download/#page=23) · [Lemme 49, théorèmes 50–51 et lemme 52, p. 26–28](https://eccc.weizmann.ac.il/report/2018/138/download/#page=26)

## Le résultat distinct sur la complexité de Kolmogorov

La quantité $K^t(x)$ minimise la longueur d’un programme qui imprime toute la chaîne $x$ dans un délai $t$. Pour un seuil de longueur proche de $|x|$, le théorème 1 suppose une heuristique déterministe sans verdict erroné sur des couples $(x,1^t)$. À longueur totale $m$, la loi choisit $t$ uniformément dans $\{1,\ldots,m\}$ puis $x$ uniformément parmi les chaînes de longueur $m-t$. La fraction d’abstentions permise est $1/(6m)$. La recherche obtenue est aléatoire sans erreur. Pour $k=K^t(x)$, elle produit un programme de longueur au plus $k+O(\log |x|\sqrt{k}+(\log |x|)^2)$ qui imprime $x$ en temps polynomial en $|x|$ et $t$, ou s’abstient avec probabilité au plus $1/2$. La réciproque indiquée au corollaire 2 emploie l’hypothèse Promise-ZPP = Promise-P. Pour MCSP, l’approximation est multiplicative et l’équivalence probabiliste des théorèmes 3 et 50 est inconditionnelle. Appliquer cette dernière à toute NP demanderait de prouver une dureté supplémentaire pour la version approchée considérée. [Distribution, p. 4](https://eccc.weizmann.ac.il/report/2018/138/download/#page=4) · [Théorème 1 et corollaire 2, p. 5](https://eccc.weizmann.ac.il/report/2018/138/download/#page=5) · [Définition 12, p. 11](https://eccc.weizmann.ac.il/report/2018/138/download/#page=11) · [Programme proposé, § 1.7](https://eccc.weizmann.ac.il/report/2018/138/download/#page=7)

Shuichi Hirahara, *Non-black-box Worst-case to Average-case Reductions within NP*, rapport original ECCC TR18-138 du 10 août 2018. [Notice bibliographique et versions](https://eccc.weizmann.ac.il/report/2018/138/)
