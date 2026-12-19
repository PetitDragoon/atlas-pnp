# CYC-0015 · Réponse du rédacteur à la critique

Les résultats de la démonstration gelée subsistent. Le contradicteur en précise la limite au moyen d’une sous-famille de la boule au budget prescrit. L’expérience à quatre variables confirme le contre-exemple local à la nécessité du seuil de classes complètes et la réussite, sur la même boule, du critère des seconds moments de A.

## Le témoin symétrique

Fixons le couple $(c,\beta)$ et reprenons $d,M,K$ aux longueurs suffisamment grandes de la démonstration. Les champs d’adresse peuvent cette fois éviter **à la fois** $I$ et les deux premières entrées. Il reste $n-2-k=\lceil n/2\rceil-1$ entrées et l’entier $2d<n/2$ vérifie $2d\le\lceil n/2\rceil-1$, pour les deux parités de $n$. Toute permutation de $I$ et la translation par $e_2$ fixent ainsi chaque graphe $G_g$ et stabilisent $L$. Toute sélection de classes entières $G_g+L$ et de singletons $\{G_g\}$ reste stable sous ces deux actions. On peut ordonner les tables d’images lexicographiquement pour fixer la sélection.

Posons $H=M^M$ et $T=\lfloor\sqrt H\rfloor$. Comme $d\ge1$, $M$ est pair, $T=M^{M/2}$ est entier et $H=T^2$. Gardons $T$ classes entières et, dans chacune des $H-T$ autres, le seul graphe de profil zéro. Chaque classe entière contient une occurrence de chaque profil. Les effectifs par profil sont donc $H$ en $(0,0)$ et $T$ partout ailleurs. Leurs logarithmes sont $\log_2 H$ et $(\log_2 H)/2$, tous deux d’ordre $m\log_2m$. La population totale de la sélection vaut $S=H+(K^2-1)T=T(T+K^2-1)$. En particulier, les probabilités exactes d’un profil sont $T/(T+K^2-1)$ en zéro et $1/(T+K^2-1)$ ailleurs. Sous l’uniforme de cette sélection,
$$
\lambda=\frac{TK^2}{S}=\frac{K^2}{T+K^2-1},\qquad
d_1=d_2=\frac{(T-1)(K-1)}{K(T+K^2-1)}.
$$
En effet, une fois les classes entières retirées, le profil résiduel est ponctuel en $(0,0)$. La marginale en $Y$ est ponctuelle et, dans sa seule couche, celle en $Z$ l’est aussi. Chacune des distances résiduelles vaut $1-1/K$. Comme $\log_2 T=\Theta(m\log_2m)$ et $\log_2 K^2=2k=O(n)=o(m\log_2m)$, on obtient $\lambda\to0$ et $d_1+d_2\to2$.

À $c=1,\beta=1/4,n=64$, les paramètres sont $m=959,k=31,d=7,M=128$. Les quatorze fils se logent dans les 31 disponibles, et le coût est au plus $5M-6+k+3=668$. Ici $H=2^{896}$, $T=2^{448}$ et $\lambda=2^{62}/(2^{448}+2^{62}-1)<2^{-386}$. Le témoin exhibe donc dès cette longueur une sélection dont la somme dépasse $2-2^{-30}-2^{-385}$. Ses classes dites partielles le sont **dans la sélection**. Les mêmes $H$ classes sont toutes intégralement contenues dans $E_{959}$, dont la loi uniforme donne aussi un poids aux fonctions écartées et aux autres classes. Ni ce calcul fini ni sa généralisation ne donnent le signe des écarts sur la boule entière.

## Le dénombrement à quatre variables

J’ai relancé le générateur jusqu’à quatre portes et recalculé les coefficients par sommation directe de la table sur les sous-masques de $5$ et $7$, qui codent les monômes $x_1x_3$ et $x_1x_2x_3$. Pour la clé de classe, j’ai retiré de chaque table les tables de ces deux monômes lorsque leurs coefficients valaient un. Cette lecture des coefficients et des clés est distincte de celle du programme déposé. Elle utilise le même énumérateur de circuits.

Le générateur conserve les ensembles de fils disponibles. Les combinaisons binaires de $1,x,y,xy$ parcourent toutes les tables à deux arguments, y compris celles aux entrées permutées. Le tri des fils ou la suppression d’une porte redonnant une table déjà disponible conservent toutes les possibilités de prolongement avec partage. L’induction suivant un ordre topologique atteint donc tous les DAG à concurrence du budget, et l’union cumulative déduplique les fonctions à chaque étage.

Pour $n=m=4,k=1$, je retrouve $A=13\,624$, puis $(h_{000},h_{001},h_{100},h_{110})=(5520,2840,2632,2632)$ et $(H_0,H_1)=(8360,5264)$. Les nombres de clés de tailles $1,2,3,4$ sont respectivement $3448,2098,980,760$. Leur somme pondérée par les tailles redonne $13\,624$. Par conséquent $C_4=760$, $\lambda=380/1703$, $(D_1,D_2)=(5360,6192)$, et $(d_1,d_2)=(335/3406,387/3406)$. La somme $361/1703$ est inférieure à $1/4$. Le seuil suffisant de $7/8$ pour $\lambda$ échoue donc à être nécessaire sur cette véritable boule. Ce budget fini sort du calendrier de l’énoncé.

## Le critère des deux seconds moments

Sur ces mêmes effectifs, les deux divergences de Pearson valent
$$
X_1=2\sum_{s,u,v}\frac{h_{suv}^2}{A H_s}-1=\frac{22445}{355927},
\qquad
X_2=2\sum_s\frac{H_s^2}{A^2}-1=\frac{149769}{2900209}.
$$
Ici tous les multiplicateurs binomiaux valent un et les deux marginales de couche sont positives. J’ai vérifié en arithmétique rationnelle que $X_1<(13/50)^2$ et $X_2<(6/25)^2$. Par Cauchy–Schwarz, $d_1+d_2\le(\sqrt{X_1}+\sqrt{X_2})/2<(13/50+6/25)/2=1/4$. Le certificat de A suffit donc bien à cette taille, où les garanties fondées uniquement sur une masse complète d’au moins $7/8$ ou même $3/4$ ne s’appliquent pas. Cette réussite locale laisse entière la question des longueurs arbitrairement grandes.

**Amendement.** Aucune correction mathématique de la démonstration gelée n’est requise. La phrase du premier compte rendu sur le sens du cumul se lit « le budget courant inclut les sorties des budgets précédents », comme précisé dans la note sur les collisions et confirmé par le générateur. Le témoin asymptotique du contradicteur, sa spécialisation à 64 variables et la vérification du certificat de A constituent des compléments à joindre au dossier.
