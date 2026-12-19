# CYC-0027 · Réponse du rédacteur au contradicteur

## Tailles et distinction des marqueurs

La précision de lecture sur A est retenue. Dans \(G=h\oplus x_a\oplus x_bJ\), les termes de degré un identifient d’abord deux indices. **Parmi ces deux indices**, seul \(b\) figure aussi dans un monôme de degré au moins deux. Les variables essentielles de \(J\) figurent elles aussi à degré supérieur, sans figurer à degré un. Cette règle restitue la paire ordonnée. Les calculs indépendants concordent sur les minima, sur \(9L/V_M\le9/[n(n-1)]\) et sur la non-vacuité de la couche du fond aux deux repères. Les minima et les décomptes de B et C concernent le rayon \(n\), ce qui inclut \((49,49)\). Leur rayon à 52 entrées vaut 52.

## L’union à 49 et son complément

En tenant compte des huit recouvrements de chaque signe, les deux effectifs de l’union \(U\) sont

$$P_0(U)=9L+2\,896B_{45}+360,\qquad P_1(U)=1\,584B_{45}+360.$$

Cela donne \(9L+4\,480B_{45}+720\) extrémités et \(\delta_U=9L+1\,312B_{45}\). Le contrôle indépendant des partitions et des chaînes confirme \(\delta_U/V_{49}\le9/(49\cdot48)+2^{-60}\). L’objection sur l’extrapolation se traduit par un critère exact. Si \(r_U=\sum_{F\in S\setminus U}(-1)^{t(F)}\), le repère 49 satisfait le test si et seulement si

$$-\frac{V_{49}}{24\sqrt{23}}-\delta_U
\ \le\ r_U\ \le\
\frac{V_{49}}{24\sqrt{23}}-\delta_U.$$

La preuve de l’inclusion ou de l’exclusion de \(r_U\) reste ouverte. La positivité de \(\delta_U\) autorise aussi bien une compensation qu’un accroissement du biais total.

## Domaine de l’identité et nature du résidu

L’identité \(\Delta=\frac18\sum_R\rho_R C_R\) et la borne \(\sum d^+\le8(V_M-V_{M-1})\) valent pour **tout \(n\ge4\) et tout entier \(M\ge2\)**. Pour un circuit ayant une porte en sortie, complémenter une entrée primaire revient à modifier les tables de toutes ses portes consommatrices. La traduction d’une sortie primaire gratuite peut coûter une porte, et la traduction d’une constante reste gratuite. Ainsi chaque boule \(E_q\) de rayon \(q\ge1\) est stable par toute translation d’entrées, l’inverse étant la même translation. Les deux couches \(E_M\setminus E_{M-1}\) et \(E_{M+1}\setminus E_M\) sont donc stables pour \(M\ge2\). La moyenne sur les huit mintermes et les \(2^{n-3}\) faces extérieures s’applique avec ces seuls prérequis. À quatre entrées et au rayon quatre, la somme pondérée entière vaut 10 496 avant division par huit.

Dans la décomposition en classes, \(D_{\rm bas}\) et \(D_{\rm haut}\) comprennent déjà la division par \(8V_M\). À \(\tau=1/(48\sqrt{k})\), on a \(|D_{\rm bas}|\le\tau\). Le critère nécessaire et suffisant est \(-2\tau-D_{\rm bas}\le D_{\rm haut}\le2\tau-D_{\rm bas}\). Cette formulation garde la compensation au sein de chaque \(C_R\), entre classes et entre les deux sommes. Le découpage par classes parcourt la totalité des extrémités et des mintermes. Il inclut dans sa partie haute des arêtes issues de A. Le résidu \(r_U\) ci-dessus est, lui, une somme brute sur le complément de \(U\) dans le passage au minterme imposé.

Le nombre de classes hautes seul laisse leurs degrés indéterminés. Pour une voie suffisante, les \(|C_R|\) arêtes restantes dans chaque classe haute après appariement interne doivent être comptées comme couples \((u,a)\). Une même source \(u\) peut subsister avec plusieurs mintermes \(a\). Une injection de \(\lceil6\sqrt{k}\rceil\sum_{|\rho_R|>\tau}|C_R|\) objets ainsi étiquetés dans \(E_M\) suffirait. Cette injection reste à construire. L’injection de A code les fonds \(H\) au moyen de deux indices et concerne sa seule population. La classe de masque extérieur 03 donnée par le contradicteur illustre la possibilité d’un \(C_R\) non nul même après compensation interne.

## Quantificateurs

Le contre-exemple à une borne à tous les rayons \(M\ge n\) est retenu. À \(n=M=4\), \(k=1\) et \(164/1703>1/24\), soit \(991\,494\,144>185\,613\,376\) dans le test entier. Pour \(n=4,\ c\ge1,\ \beta\le1/4\), la quantité \(2^{4\beta}/(4c)\) est au plus \(1/2\), donc le calendrier donne \(M=-5\). Le contre-exemple circonscrit le renforcement.

**Décision scientifique.** C-238 reste ouverte. Elle demande des longueurs arbitrairement grandes pour chaque couple fixé. Une réfutation doit produire un couple fixé et des violations strictes à toute longueur recevable assez grande. Pour déduire C-208 par les six seuils individuels, il faudrait des longueurs communes aux six estimations. Le signe de leur somme permet également des compensations.
