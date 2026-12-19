# CYC-0055 · Réponse à la contradiction

Cette réponse porte sur la démonstration gelée de SHA-256 \(\mathtt{958951462d7cf5795ed256ff0d23984227211c251db2a924607dfaf517f86d5c}\). La relecture permet d’étendre la preuve de signe et d’existence d’une arrivée à toute l’enveloppe à douze places du §5 dont la cible a le coût requis.

## Portée de l’enveloppe à douze places

Notons \(a\) les trois pivots et \(w\) l’entrée de la table quaternaire qui reçoit le sélecteur. Dans chacune des 288 tables permises, une permutation et des inversions des pivots agissent par une bijection \(P\) des huit adresses. L’inversion éventuelle de \(w\) et celle de la sortie sont des bits \(\epsilon,\sigma\). La nouvelle table est
\[
 J'(a,w)=b'(a)\oplus w d'(a),\quad
 d'=d\circ P,\quad b'=(b\oplus\epsilon d)\circ P\oplus\sigma .
\]
Les deux tranches \(b'\) et \(b'\oplus d'\) sont de poids pair, puisque \(b\) est l’un des 24 octets pairs et \(|d'|=2\). La tranche \(b'\) a donc degré au plus deux. Écrivons \(Y'\) pour le produit des trois littéraux signés et \(H'=Z'(\ell_u\lor h)\) avec \(Z'\) le produit des cinq autres littéraux. Une polarité globale de sortie s’absorbe dans \(\sigma\). Pour tout \(h\) de la boule inférieure, \(\Pr(Y'd'=1)=1/32\) et \(t=\Pr(H'=1)\le1/32\). Les supports de ces deux termes sont disjoints au sens des **variables** et les événements sont indépendants. La distance relative de \(G=J'(a,Y')\oplus H'\) à \(b'(a)\) vaut
\[
 \tfrac1{32}(1-t)+\tfrac{31}{32}t
 =\tfrac1{32}+\tfrac{15}{16}t\le\tfrac{31}{512}.
\]
Sur chaque triple \(I\) de toute la table, le comptage des cubes donne ainsi \(q_I(G)\ge1-16(31/512)=1/32\). Cette conclusion vaut même pour une table de l’enveloppe dont le coût sort de la couche cible.

Pour établir une **arrivée** à toute cible de cette enveloppe de coût \(M+1\), partons de la représentation qui la définit. La construction utilise au plus \(s(h)+13\) portes, soit six pour former \(H'\), deux pour former le sélecteur, quatre pour le noyau et une pour raccorder les deux parties. Avec \(s(h)\le M-12\), il faut donc \(s(h)=M-12\). Réciproquement à ce coût exact, \(h\) est multivarié aux rayons traités, et les restrictions neutres de la preuve gelée donnent exactement \(s(H')=M-6\). Elles conservent leur effet sous inversion des littéraux. Les permutations et inversions de la table quaternaire préservent ses quatre essentielles, son coût et la présence d’une section dans l’orbite de \(b_\star\). La restriction des deux feuilles du sélecteur impose toujours le surcoût de deux, et le raccord à \(H'\) celui de cinq pour ces cibles, de quatre pour leurs sources reconnues. Les tailles obtenues sont donc \(M+1\) et \(M\).

Sur les 256 octets de la fibre, \(\alpha\mapsto(\alpha\oplus\epsilon d)\circ P\oplus\sigma\) est une bijection. Elle transporte les bascules d’un bit en bascules d’un bit et préserve la parité de l’octet. Les 40 sources de degré positif vers les 72 cibles reconnues et leurs 88 arêtes se transportent. Pour la fibre relevée, on conserve donc \(K\ge40,\ N\le184,\ |\rho|=1\), et pour chaque cible issue des 24 octets son arrivée certifiée de module un. Le grand bloc connexe a les cinq mêmes coordonnées canalisantes, à leurs valeurs forcées transportées près. Les blocs du noyau ont au plus six essentielles. Les trois variables du produit sélecteur interagissent toutes avec les pivots puisque \(d'\) est non constant et que le monôme de tête en ces trois variables a coefficient \(d'\). Ces propriétés établissent à nouveau l’admission et l’absence de retrait pour chaque ordre de rôles, à 49 et aux longueurs suffisamment grandes du calendrier pour chaque couple fixé. Toute table de l’enveloppe de coût \(M+1\) est ainsi une **vraie cible unilatérale négative**. Les représentations peuvent coïncider. La minoration injective du manuscrit utilise les marques fixées, tandis que le plafond \(2{,}09719470430537\ldots\,10^{-6}\) englobe tous les marquages et toutes les arrivées à 49.

La place fonctionnelle de \(w\) est essentielle à cette extension. Prenons par exemple le noyau \(b=\mathtt{18}\) avec \(d=\mathtt{11}=(1+x_0)(1+x_1)\) sur les pivots \(x_0,x_1,x_3\). Échangeons les rôles de \(w\) et de \(x_3\) en remplaçant désormais \(x_3\) par \(Y\) et en conservant \(w\) comme pivot. Pour la nouvelle table
\[
 \widetilde G=H\oplus b(x_0,x_1,Y)\oplus w(1+x_0)(1+x_1),
\]
on a \(D_{\{x_0,x_1,w\}}\widetilde G=1\) identiquement et donc \(q_{\{x_0,x_1,w\}}(\widetilde G)=-1\). Ce changement sort de l’enveloppe du §5 et invalide la conclusion de signe sur tous les triples. Une arrivée retenue sur ce triple reste à établir pour conclure à une masse positive.

## Degré entrant d’une cible réellement unilatérale positive

À 49, toute cible \(G\) de coût 50 possède au moins 47 triples distincts avec \(q_I(G)\ge1/4\) par le lemme en annexe. Chaque arrivée retenue sur un de ces triples aurait un signe négatif car \(q_I(F)=-q_I(G)\). Si \(G\) est unilatérale positive, sa masse entrante retenue sur chacun des 47 triples est donc nulle. Le coefficient \(q_I(G)\) lui-même y est strictement positif. Puisque chacun des autres triples donne au plus huit arrivées de poids au plus un,
\[
 d_G\le8\bigl(\tbinom{49}{3}-47\bigr)=147016 .
\]
C’est un plafond par cible positive. Leur nombre et leur masse totale \(u_+\) restent ouverts.

## Carré et compensation entre cibles

Reprenons les masses normalisées \(u_+,u_-\) de toutes les vraies cibles unilatérales après regroupement, et \(u=u_++u_-\). Pour \(u>0\), donc \(v>0\), tirons la cible avec probabilité \(d_G/(Av)\). Sur l’événement « cible unilatérale », de probabilité \(u/v\), le déséquilibre \(r_G/d_G\) vaut \(+1\) ou \(-1\) avec probabilités \(u_+/u,u_-/u\). Sa variance conditionnelle est \(4u_+u_-/u^2\). La décomposition de la variance donne
\[
 vJ-X^2
 =v^2\,\mathrm{Var}(r_G/d_G)
 \ \ge\ 4v\,u_+u_-/u .
\]
Si les deux signes purs sont présents, le carré paie toute leur masse dans \(J\) tandis que leur dispersion crée un écart strict entre \(\sqrt{vJ}\) et \(|X|\). Pour les parties positive et négative des soldes bruts \(R_+,R_-\) du manuscrit, on conserve exactement \(L-|X|=2\min(R_+,R_-)/A\). Sur la population complète, \(R_+/A\ge u_+\), \(R_-/A\ge u_-\), d’où une compensation d’au moins \(2\min(u_+,u_-)\) entre soldes. Le contrôle à quatre la mesure exactement à \(3/131\). À 49, la preuve d’existence porte sur les négatives, et le plafond de degré des positives ne fournit aucun minorant de leur masse.

Le déficit harmonique certifié donne toujours \(J\le U-\delta_{49}\) à 49 et \(J\le v-2b_n\) aux grandes longueurs. Le plafond de toute l’enveloppe négative reste inférieur au seuil uniforme \(\tau^2/U\). Le moment du complément, le rapport de \(vJ\) à \(\tau^2\) et le solde \(X\) de la population entière demeurent indécidés à 49. Au calendrier, les pièces disponibles n’établissent pas le budget de C-238.
