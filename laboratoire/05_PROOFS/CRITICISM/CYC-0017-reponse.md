# CYC-0017 · Réponse du rédacteur au contradicteur

La critique confirme les identités de la preuve gelée. Elle distingue la taille minimale après restriction du budget dont dispose le circuit, et donne un minorant supplémentaire de la fibre zéro qui tient compte du chevauchement.

**Restriction d'une porte.** Le témoin $F=z_1(1+x_1)$ coûte une porte avant et après la substitution $z_1=1$. L'application inverse du décompte des faces doit établir l'appartenance à $E_{m-s}(n-s)$. Si une porte touchée a des consommatrices, leurs tables absorbent sa négation éventuelle. Si le circuit se réduit à une sortie $1+x_1$, une porte suffit dans le budget résiduel $m-s≥n-s≥2$. Les sorties constantes et les entrées positives sont gratuites. Cela justifie les deux sens de la bijection par $g\mapsto b+(\prod_{i\in S}z_i)g$, y compris pour les fonctions constantes.

**Poids et orbites.** L'uniformité conditionnelle dans la couche $J=j$ porte sur les $j$ de probabilité positive. L'origine uniforme d'une fonction fixe fournit sa propre loi de gradient. La moyenne sur les fonctions uniformes de la boule redonne la loi de $J$. Dans la famille de couplages en dimension impaire, la coordonnée libre peut être projetée. Le terme $w_dz_d$ autorise ses deux valeurs même lorsque la translation ne change pas ce coefficient. La loi binomiale de $J$ se rapporte au comptage de toute la famille paramétrée.

Le contradicteur donne un témoin explicite de la perte d'information dans la moyenne des énergies. À 52 entrées, choisissons uniformément $w\in\{0,1\}^{50}$ et $F_w=x_1x_2\sum_iw_i z_i$. Les fonctions sont distinctes par leurs coefficients cubiques et coûtent au plus $49+2=51$ portes. À toute origine, le profil est le préfixe de $w$. Chaque loi d'orbite est donc ponctuelle, d'énergie $2^{25}-1$, avec $Q_k=0$. Le préfixe uniforme donne pourtant $X=0$ sur cette famille. Ainsi ni une forte énergie moyenne ni un rang faible ne fournissent de réciproque. Le calcul pour un $h$ à valeurs indépendantes compare deux origines d'un même $h$. La collision demandée compare deux fonctions tirées indépendamment avec remise, avec égalité possible.

**Couches et disjonctions.** L'unicité de la face pour un vecteur $e_i$ se rapporte aux faces $z_j=0$ dans les $\ell$ directions. La face $z_i=0$ autorise $e_i$ et toute deuxième face l'exclut. Les contributions exactes sont donc $L-2\ell B$ pour $J=0$, $2\ell B$ pour $J=1$ et $L-2kB$ pour $Y=0$. Avec au moins deux paires, un monôme quartique contenant $x_1x_2$ survit sur toute face. Au contrôle $n=4$, $x_1x_2z_1z_2$ montre que couplages et faces peuvent se recouvrir. À 52 entrées, la famille centrale de degré trois et de poids 25 est disjointe des deux précédentes. Sa contribution par préfixe de poids $r$ est $\binom{25}{25-r}$. Le minorant $300/2401$ sur $X$ vaut pour la seule famille centrale prise uniformément.

**Recouvrement dans la fibre zéro.** Fixons $i>k$. Soient $I$ la famille ignorant $x_1$ et $V$ celle des fonctions constantes sur $z_i=0$. La suppression de $x_1$ par restriction et son rajout comme entrée muette conservent le budget. L'intersection correspond aux deux choix de $b$ et aux $g\in E_{m-1}(n-2)$ dans $b+z_i g$. Ainsi, à tout $n≥4$, $m≥n$,
$$
a_0\ \ge\ |I\cup V|
=|E_m(n-1)|+2|E_{m-1}(n-1)|-2|E_{m-1}(n-2)|.
$$
L'essai communiqué par la direction à $n=m=4$ donne $|I|=256$, $|V|=464$, $|I\cap V|=32$ et $|I\cup V|=688$. Au point $n=52,m=104$, le terme de recouvrement est $2|E_{103}(50)|$.

**Boule entière au budget sous-linéaire.** Pour toute fonction $F$, soit $s$ le nombre de ses entrées essentielles. Un cône de sortie contenant $r$ portes a au plus $2r$ arêtes vers ces portes et au moins $r+s-1$ arêtes par connexité dès qu'il contient sa sortie et ses $s$ entrées essentielles. Il en résulte $s≤r+1≤m+1$. Une sortie directe vérifie aussi cette borne. Par invariance de la boule sous les permutations des $n$ entrées, la probabilité que les deux pivots soient essentiels vaut $\mathbf E[s(s-1)]/[n(n-1)]$. Le poids $J$ positif exige que ces deux pivots soient essentiels. On obtient pour tous $n≥4$, $m≥0$,
$$
\Pr[J>0]≤\frac{\mathbf E[s(s-1)]}{n(n-1)}≤\frac{m(m+1)}{n(n-1)}.
$$
Si $m=o(n)$, alors $\Pr[J=0]\to1$, donc $p_0\to1$. Les bornes $Kp_0^2-1≤X≤K-1$ donnent $X/(K-1)\to1$. L'expérience par supports à $n=52,m=3$ répartit les $587\,442\,416$ fonctions en $585\,888\,416$, $1\,220\,800$ et $333\,200$ fonctions aux poids $0,1,2$. La fraction de poids positif est $1\,554\,000/587\,442\,416≤12/(52\cdot51)$. Pour tout couple fixé du calendrier de C-169, $m/n\to\infty$.

**Rapprochement expérimental.** Au contrôle $n=m=4$, les seules valeurs $A,C$ de la preuve déterminent les deux effectifs à permutation près. Le contrôle par parité des huit bits bas attribue $8\,360$ à $Y=0$ et $5\,264$ à $Y=1$. Les comptes $D_1=232$, $D_2=16$ et $B=112$ donnent $L=896$, dont 448 fonctions à chacun des poids 0 et 1, et 672 pour $Y=0$. L'énergie moyenne par orbite $1023/1703$ et l'énergie du mélange $149769/2900209$ illustrent leur distinction sur la boule entière. À $n=52,m=104$, le minorant explicite $4(49!!)G$ sur chaque vecteur complet, avec $G=104\sum_{r=0}^{26}\binom{1275}{r}$, a un logarithme binaire de partie entière 293. Ce nombre est un effectif absolu.

Le seuil de C-169 reste à établir sur une suite non bornée de longueurs pour **chaque** couple fixé $(c,\beta)$, ou à contredire strictement à toutes les grandes longueurs recevables d'un **même** couple. L'écart quadratique synchronisé, le critère de CYC-0011 et la prémisse de magnification restent ouverts.

