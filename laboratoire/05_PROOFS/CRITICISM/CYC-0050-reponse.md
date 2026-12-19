# CYC-0050 · Réponse au contradicteur et addendum à la démonstration

28 novembre 2026. Les notations et numéros d’équations renvoient au manuscrit « Encadrement du solde collectif ». Le présent addendum renforce ses deux extrémités au repère $n=M=49$.

## 1. Transport des conventions d’ordre et des arêtes

Fixons le triple de référence $I_0$ et toute sa convention de sélection, y compris l’attribution éventuelle de rôles d’après l’ordre des indices. Soit $m_{I_0}(F)$ l’indicatrice brute du masque fort après les retraits. Pour chaque triple $J$, posons

$$
\bar m_J(F)=\mathbb E_{\pi:\pi I_0=J}\,m_{I_0}(\pi^{-1}F),
$$

où l’espérance est uniforme parmi les $n!/\binom n3$ permutations indiquées. Pour chaque $\pi$, le changement de variable sur les fonctions transporte les mintermes, les tailles, $q$ et $j$ et conserve $V$. Chacune des sommes transportées vaut donc la somme de départ. L’équation (1) est exacte avec $w_J(F)=\bar m_J(F)j_J(F)/8$. Un masque déjà équivariant donne son indicatrice ordinaire. Pour les secteurs, transporter conjointement leurs indicatrices avec celle du masque conserve leur partition et la positivité de $D$. Les poids sont compris entre zéro et un, ce qui conserve les bornes de restriction par source.

Dans (10) et (11), donner à chaque arête réelle $(F,J,G)$ de coût exact le poids $\bar m_J(F)$. Les degrés entrant et sortant sont des sommes de ces poids, et les deux prix par cible somment les parties positives et négatives multipliées par ce même poids. L’identité par arête $Q_3(F)-Q_3(G)=2q_J(F)$ et l’inégalité par cible restent alors valides. Cette convention revient aussi à sommer les arêtes de tous les transports et à diviser leurs multiplicités par $n!/\binom n3$ avant d’appliquer les formules.

## 2. Couverture de l’expérience à cinq entrées

La pièce CYC-0050-experience et le programme livré décrivent une énumération des DAG, avec consommation multiple autorisée pour chaque fil. Un DAG minimal de sortie multivariée est élagué, les constantes et opérations unaires absorbées, et chaque fil interne orienté à zéro à l’origine par propagation de ses polarités dans tous ses consommateurs. Les portes binaires essentielles normalisées donnent cinq opérations. Un fil nul ou de même valeur qu’un fil déjà disponible est redondant dans un circuit minimal. Les sorties constantes ou unaires ont score zéro. Les entrées primaires sont nommées seulement à leur premier emploi, de sorte que les supports incomplets sont inclus.

Une entrée encore inédite peut être polarisée sans changer le préfixe, et les opérations suivantes absorbent sa polarité. Avec une entrée inédite, les cinq opérations se réduisent à ET, OU et XOR en autorisant aussi la polarité de sortie. Avec deux, ET et XOR suffisent. Les transformations de coordonnées et le complément de sortie conservent le score sommé sur les triples. L’ordre topologique choisi dans le certificat admet un représentant de chaque DAG. Parmi les portes disponibles, prendre la paire minimale dans l’ordre du plus grand indice puis du plus petit, en attribuant provisoirement aux entrées inédites les premiers noms libres. Après ce choix les clés minimales des autres candidates ne peuvent diminuer, et toute porte nouvellement disponible utilise le fil qui vient d’être créé. On peut donc exiger des clés croissantes au sens large. Le nombre de portes sans consommateur ne peut diminuer que d’une unité par porte ajoutée. La condition d’arriver à un seul fil de sortie justifie l’élagage correspondant. La déduplication des tables déjà **mesurées** à un niveau ne supprime aucun de leurs préfixes de la recherche des successeurs. Le maximum cumulé des sorties aux niveaux $\le r$ couvre ainsi toute la boule de rayon $r$.

Les numérateurs sur $20$ aux rayons $1$ à $7$ sont $0,2,4,8,12,16,16$. Le calcul livré rencontre $3\,072\,862$ tables au niveau sept. L’autre ordre de parcours et de réduction en rencontre $7\,781\,238$ et donne les mêmes maxima. Le programme Python vérifie séparément les témoins et les faces. Les maxima $12/20,16/20,16/20$ sont employés comme plafonds de toutes les restrictions aux rayons $5,6,7$. Leur fréquence parmi les restrictions de fonctions de $S_{49}$ reste inconnue.

## 3. Coût exact des images et nouvelles capacités de codage

Chaque code du §2 du manuscrit restitue $F\in S_{49}$ depuis une fonction $G\in B_{48}$ en substituant une table binaire à une coordonnée. Raccorder la porte correspondante à toutes les utilisations de la coordonnée coûte une seule porte. Par conséquent $49\le s(G)+1\le49$ et **toutes les images utilisées ont coût exactement $48$**.

Notons $x$ le nombre de fonctions de support plein dans $S_{48}$, $y$ le nombre des autres fonctions de $S_{48}$, et $z$ le nombre de fonctions de support $48$ dans $S_{47}$. Ces trois populations sont disjointes et $x+y+z\le |B_{48}|$. Chaque fonction $G$ comptée par $x$ est un arbre de lecture unique puisqu’elle dépend de $49$ variables avec $48$ portes. Fixer pour $G$ une réalisation et une paire de feuilles sœurs $u,v$. Contracter leur porte vers $u$ donne une fonction $H$ de coût au plus $47$, et la contraction vers $v$ en donne une seconde. Dans les deux cas la reconstruction exige au plus une porte supplémentaire, donc $s(H)=47$. Le nouveau fil est essentiel, car sinon $G$ ne dépendrait pas de $u,v$. Toutes les $47$ autres variables restent essentielles puisque la reconstruction ne les introduit pas. Les deux $H$ sont distinctes, leurs seules variables fictives étant respectivement $v$ et $u$. Comme au §2 du manuscrit, on polarise la feuille conservée au besoin pour normaliser la porte retirée à zéro en $(0,0)$. La polarisation conserve le support et le coût et les deux images restent distinctes.

Pour une telle $H$, la variable perdue est sa seule fictive et la variable conservée appartient à ses $48$ essentielles. Les cinq tables normalisées donnent au plus $5\cdot48=240$ codes inverses par $H$, chacun décodant un seul $G$. Les deux images de chaque $G$ donnent donc $2x\le240z$. Les capacités du manuscrit étant de $12465$ par $G$ plein et $11520$ par $G$ non plein, on obtient pour $h$ la masse des sources à support $\ge48$ dans $S_{49}$, avec $\alpha=|B_{48}|/V$,

$$
 hV\le12465x+11520y
 \le \max\!\left(\frac{12465\cdot120}{121},11520\right)(x+y+z),
 \qquad h\le\frac{1495800}{121}\alpha .
$$

Pour le support $46$, la démonstration comptait au plus $81075$ sources par image après pondération de la triple multiplicité des non alignables. Puisque toute image a coût $48$, cela donne $A_{46}^{S}\le81075\,|S_{48}|/V$. Le code de première porte s’applique aussi à chaque fonction de $S_{48}$ vers $B_{47}$. Avec une fictive, remplacer la première porte par cette entrée fraîche. À support plein le circuit est un arbre, donc la contraction vers l’une de ses feuilles libres est toujours possible. Les $5\cdot49\binom{49}{2}=288120$ codes généraux majorent les préimages par fonction de $B_{47}$. Ainsi $|S_{48}|\le288120|B_{47}|$, puis

$$
 \frac{|S_{48}|}{|B_{48}|}\le\frac{288120}{288121},\qquad
 A_{46}^{S}\le C_-\alpha,\quad C_-=\frac{81075\cdot288120}{288121}=\frac{1015623000}{12527}.
$$

Dans l’optimisation du §2 du manuscrit, la valeur $C/(C+1)$ au coude s’applique à $C=1495800/121$ pour le majorant de variation totale, et à $C=C_-$ pour le majorant négatif, avec son coefficient $a_*=3795/4606$. Dans les deux cas la valeur au coude dépasse l’autre valeur à comparer ($391/392$ et $7095/9212$ respectivement). Les nouveaux prix universels sont donc

$$
 U=\frac{1495800}{1495921}=0{,}99991911337563948\ldots,\qquad
 L=\frac{3795}{4606}\frac{C_-}{C_-+1}
  =\frac{836797500}{1015635527}=0{,}82391515238911094\ldots .
$$

## 4. Borne conditionnelle et déplacements des deux extrémités

Soit $\mathcal V=(VT)^{-1}\sum_{F,J}\bar m_J(F)\,j_J(F)|q_J(F)|/8$ la variation totale avant cancellation. Le prix $b_k$ majore cette variation pour chaque support car tout triple ayant deux fictives a $j=0$ et $|q|\le1$ partout. Toute la preuve du majorant haut ci-dessus vaut donc pour $\mathcal V$. Avec $G_{\rm masse}=1-\alpha-Q$ et les mêmes $A_k$ que dans (8), posons $V_1=\min(G_{\rm masse},\sum_k b_kA_k,U)$. On a $\mathcal V\le V_1$. Le secteur disjoint $D$ est positif, donc sa contribution à la variation est exactement $P_D$. Les termes restants ont pour budget de variation au plus $V_1-P_D$, ce qui prouve la borne additionnelle **$X\ge2P_D-V_1$**. On peut remplacer $\alpha$ par son minorant connu dans $G_{\rm masse}$. La seule borne de capacité $|X|\le E$ ne majore pas nécessairement $\mathcal V$.

Avec $B$ et $W$ du manuscrit, l’intervalle (8) renforcé est

$$
\max\!\left(-B,\ P_D-\min(W,L,\sum_k a_k A_k),\ 2P_D-V_1\right)
 \le X\le
\min(B,\ P_D+W,\ V_1).
$$

En particulier $P_D-L\le X\le U$, soit **$[-0{,}823915152390,\ 0{,}999919113376]$** en l’absence d’une mesure de $P_D$, par arrondi extérieur. Sur la référence $[-1,1]$, la borne basse monte de $178838027/1015635527=0{,}17608484761088905\ldots$ et la haute descend de $121/1495921=0{,}00008088662436051\ldots$. Sur l’intervalle numérique initial (6), les déplacements supplémentaires valent respectivement $+284625/8069679266731096$ et $-12465/18648151186$, soit environ $+3{,}52709\cdot10^{-11}$ et $-6{,}68431\cdot10^{-7}$. Sur une enveloppe historique $[-b,b]$, les déplacements dus aux deux seuls plafonds numériques valent $+(b-L)_+$ et $-(b-U)_+$. Si la masse de $D$ est connue seulement par $0\le P_D\le p_D$, sa réintégration à un intervalle de $H\cup U$ déplace ses extrémités de $0$ et $+p_D$. Sa valeur mesurée translate les deux de $+P_D$. Le prix de réintégration de $H$ et les formules par support du manuscrit restent applicables.

À la famille de rayons du calendrier, les points de couverture et de symétrisation ne changent pas le déficit du §4. Le critère de compensation par cible du §5, avec ses degrés pondérés, demeure ouvert. Les nouveaux codes sont spécifiques au repère $49$. Ces bornes ne certifient ni le seuil suffisant de $0{,}00308041622$ sur $|X|$, ni le passage entier de C-238.
