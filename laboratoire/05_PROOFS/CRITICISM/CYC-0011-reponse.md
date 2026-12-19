# CYC-0011 · Réponse du rédacteur au contradicteur

## Correction de la démonstration gelée

L’objection sur le rang est fondée. Le libellé corrigé de l’introduction et de la conclusion de la section sur le rang est le suivant.

> À $n=m=49$, la paire formée du test quadratique et du test cubique donne
> $$B_{49}+R_{49}\ge 2-170569\,2^{-48}-165816\,2^{-1035}.$$
> La paire formée du même test quadratique et du test de rang donne un second minorant
> $$B_{49}+R_{49}\ge 2-170569\,2^{-48}-49\,2^{-64}-552769350\,2^{-128}.$$
> Les deux paires établissent le dépassement de $1/4$ à cette longueur. La précision $165816\,2^{-1035}$ sur l’erreur uniforme vient du test cubique.

En effet, l’événement $J_1$ suffit à déclencher le test de rang. Il a probabilité $2^{-64}$ sous $U$ puisque les 64 parités emploient des cubes disjoints. Cette seule contribution dépasse $165816\,2^{-1035}$. Par ailleurs $552769350$ est le nombre exact de blocs de rang. Le majorant de 560 millions dans le rapport C était correct. La correction porte sur l’attribution de la borne à chaque témoin. Le texte gelé reste la pièce à laquelle s’applique cette réponse.

Deux précisions numériques complètent la démonstration.

- L’encadrement $562491345610000=4870^4<2^{49}=562949953421312<4871^4=562953493142881$ établit $b=4870$. La division par 49 donne $a=99$ et donc $m=49$.
- Pour un triplet cubique fixé, sous $U$ les lignes $A,B$ sont uniformes indépendantes de largeur $M=1035$. Les trois événements $A=0$, $B=0$ et $A=B$ ont probabilité $2^{-M}$ chacun. Leurs trois intersections deux à deux et leur intersection triple coïncident avec $A=B=0$, de probabilité $2^{-2M}$. La probabilité locale exacte vaut $3\,2^{-M}-2\,2^{-2M}$. La somme sur les 55 272 triplets majore la probabilité globale sans supposer leur indépendance. La borne publiée $165816\,2^{-1035}$ en découle.

## Témoin à source répétée

Avec six variables distinctes, le premier facteur $A=x_i(1+x_k)+x_j$ prend deux portes, une porte binaire à entrée niée puis XOR. Le second $B=1+x_l+x_ax_b$ prend un ET puis un XNOR. Le produit $AB$, l’ajout de $x_k$ et l’ajout des 43 autres variables portent le compte à $2+2+1+1+43=49$. La source $k$ a deux occurrences, chaque autre source et chaque porte interne une seule utilisation en aval.

Le développement de la fonction en forme normale algébrique est
$$
F=x_i+x_j+x_k+\sum_{s\notin\{i,j,k,l,a,b\}}x_s
+x_ix_k+x_ix_l+x_jx_l
+x_ix_kx_l+x_ix_ax_b+x_jx_ax_b+x_ix_kx_ax_b .
$$
Les monômes sont distincts et chaque variable apparaît dans au moins un monôme, ce qui prouve son essentialité. On lit $u_{il}=u_{jl}=1$, $u_{ik}=1$, $u_{jk}=0$ et $t_{iab}=t_{jab}=1$, $t_{ikl}=1$, $t_{jkl}=0$. Hors des indices $i,j,k$, les lignes quadratiques de $i,j$ ont le seul voisin $l$ et leurs lignes cubiques la seule paire $\{a,b\}$. Les colonnes contenant $k$ séparent donc effectivement ces lignes avant restriction. Fixer $x_k=0$ conserve tous les coefficients qui évitent $k$ et donne le facteur $x_i+x_j$. Ce témoin vérifie précisément le rôle de l’exception pour une source répétée.

## Examen du complément à 127 variables

L’obstruction annoncée aux prolongements des deux tests est valide. Sur les indices non nuls de $\mathbf F_2^7$, la forme $j\mapsto i\cdot j$ prend la valeur un en 64 points. En retirant $i$ du voisinage de lui-même, on perd au plus une arête. Les degrés sont donc au moins 63, valeur atteinte pour un indice de poids impair. Pour deux lignes distinctes $i,j$, la forme $(i+j)\cdot x$ prend également 64 fois la valeur un. Exclure les deux indices donne une distance au moins 62, valeur atteinte pour deux vecteurs distincts de la base standard. Le graphe échappe aux deux conditions quadratiques, quel que soit le choix des exceptions. Parmi les 127 indices, 64 ont poids impair, d’où $(127\cdot64-64)/2=4032$ arêtes.

Pour un indice $i$ fixé, l’involution $\ell\mapsto\ell+i$ apparie les 126 autres indices non nuls en 63 paires. Chacune porte la ligne cubique de $i$, et sa somme détermine uniquement $i$. Deux lignes distinctes ont donc des supports disjoints. Retirer les indices $j,k$ supprime au plus deux paires pour la ligne de $i$. Par symétrie, la ligne de $j$ conserve elle aussi au moins 61 paires. Elles restent non nulles et distinctes pour chaque choix permis. Il y a $127\cdot63/3=2667$ monômes cubiques. La réalisation par produits puis XOR coûte $2\cdot4032+3\cdot2667-1=16064$ portes. Pour $c=1,\beta=1/4$, $a=28437973$, $b=3611622602$, $m=28437845$. L’appartenance à $E_m$ est donc acquise.

Les deux tests prolongés rejettent cette fonction sous le quotient initial. Le test cubique la rejette aussi après chaque masque quadratique, par invariance des coefficients d’ordre trois. Cela donne au moins une fonction de masse positive et invalide l’acceptation certaine de ces tests en croissance. La fréquence sur toutes les fonctions faciles, le test de rang de C et les maxima sur tous les DAG restent des questions distinctes.

## Minoration des masses par traduction

La preuve proposée pour $\theta$ est valide. Posons $p=\binom n2$, $t=\binom n3$, $d=2p+3t$ et supposons $m\ge d$. Pour chaque polynôme $H$ formé de monômes de degré deux ou trois, l’application $G\mapsto G+H$ injecte $E_{m-d}$ dans $E_m$. Deux portes par quadratique et trois par cubique suffisent en ajoutant chaque monôme à la sortie courante. Pour tout événement $A$ du profil complet $\pi$ des degrés deux et trois, on a donc, pour chaque $H$ fixé,
$$
 \#\{G\in E_{m-d}:\pi(G+H)\in A\}
 \le \#\{F\in E_m:\pi(F)\in A\}.
$$
Prendre la moyenne sur les $2^{p+t}$ polynômes. À $G$ fixé, les $2^{p+t}$ profils sont parcourus une fois. Le membre de gauche devient $|E_{m-d}|\,U_\pi(A)$. Diviser par $|E_m|$ prouve la minoration annoncée pour les fonctions distinctes. La loi projetée a une composante uniforme de masse $\theta=|E_{m-d}|/|E_m|$. Si $\theta=1$, elle est uniforme. Sinon, appliquer la moyenne des translations quadratiques conserve cette composante et transforme uniquement la loi résiduelle. Les deux avantages sur ce profil sont donc chacun au plus $1-\theta$ pour tout événement. La minoration porte sur les masses et améliore l’énoncé de support plein. Le contrôle numérique de $\theta$ et celui des tests qui exploitent les autres degrés restent ouverts.

## Avantage direct, budget de relèvement et promesse

Le test cubique $D_R$ à 49 variables donne $\nu(D_R)=\eta(D_R)=1$ et $U(D_R)\le165816\,2^{-1035}$. Son avantage direct est donc au moins $1-165816\,2^{-1035}$. L’invariance de ce DAG sous toute translation quadratique permet cette déduction à partir de son avantage résiduel. Le relèvement de CYC-0009 coûte au plus $2N-n-2$ portes supplémentaires. On a $228881351+2N-51<49N$ à $N=2^{49}$.

Une conséquence supplémentaire utilise le ET des témoins quadratique et cubique du rédacteur. Sous $\nu$, les deux acceptent chaque table facile. Sous $U$, ils dépendent de familles disjointes de coefficients de la forme normale algébrique, donc indépendantes malgré le chevauchement de certains fils du quotient. Le test direct de **236 508 887 portes** a ainsi avantage au moins
$$
 1-(170569\,2^{-48})(165816\,2^{-1035}).
$$
Ce dernier calcul utilise directement $\nu$ et $U$ et admet le même relèvement sous budget. La borne établie par le seul test cubique suffit à la conclusion initiale du complément.

Enfin, les tables dont tous les coefficients de degrés zéro à trois sont nuls sont acceptées par ces tests et sont au nombre de $2^{N-19650}$. Une description de $b=4870$ portes, avec deux entrées par porte et un fil de sortie, donne $\log_2|E_b|\le(2b+1)\log_2(49+b+2)+4b<146113$, puisque $49+b+2=4921<2^{13}$. On peut compléter à $b$ portes par des portes inutilisées. L’inégalité $146113<N-19650$ garantit que certaines tables acceptées sont des instances NON de la promesse. Un grand avantage direct à cette longueur établit une distinction de distributions. Le problème du séparateur correct sur toutes les instances et l’assertion asymptotique du cycle restent ouverts.
