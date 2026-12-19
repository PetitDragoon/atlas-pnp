# CYC-0063 · Contrôle mathématique de la marge et des coûts

**Version contrôlée.** Sections 1 à 6 de la [démonstration](../../05_PROOFS/DRAFTS/CYC-0063.md), empreinte SHA-256 `f472d2b8a3cb1ddff28b65f72b3b5eba806d66ee0362cbcfae930d8931291be1`.

Le modèle et ses paramètres sont ceux de [l'énoncé gelé](spec.md). On fixe $c=10$, $0<β≤1/4$ et $γ=β/2$ avant de faire tendre $n$ vers l'infini. Les logarithmes sont en base deux. Écrivons $S=\operatorname{supp}η$, $A=2^p|E_m^{(n)}|$, $T=K-\log V$. Les deux côtés d'un lecteur $D$ sont les fibres $D^{-1}(e)$ pour $e=0,1$.

### Maille et ordre des quantificateurs

Pour chaque côté $C$, le risque orienté est $η(C^c)+U(C)$. Le minimum sur les deux côtés vaut $1-|η(D=1)-U(D=1)|$. Cette identité s'applique également à une sortie directement câblée sur une entrée. Le minimum sur tous les lecteurs est atteint, le cube et la famille des DAG du budget étant finis. Si $S\nsubseteq C$, une paire $(F,H)$ de probabilité $1/A$ fournit un point de $C^c$. Si $S\subseteq C$, le risque vaut $U(C)$. Pour $u_*=\min_{C\supseteq S}U(C)$, le côté plein assurant que la famille est non vide, on obtient

$$\min(1/A,u_*)\le 1-R\le u_*.$$

En complétant un DAG à exactement $j$ portes et en choisissant le fil de sortie, on obtient

$$\log |E_j^{(v)}|\le \log(v+j+2)+j(4+2\log(v+j+2)).$$

Ainsi $\log A=O_β(2^{γn}+n^2)$, $\log V=O_β(n2^{βk})$, et leur somme est $o(K)$. À tout $n$ assez grand, $m≥n$, $r≥K$ et $1/A>δ$. Dès ce rang, $1-R>δ$ équivaut à $u_*>δ$. À $β$ fixé, la négation de la cible exige donc un rang après lequel, **à chaque longueur admissible**, un lecteur du budget possède un côté contenant $S$ de cardinal **au plus** $V2^{r-K}$. Le lecteur et le côté peuvent dépendre de $n$. La négation pour l'intervalle fixé requiert un $0<β≤1/4$ ayant cette propriété. La négation pour un intervalle initial de taille libre requiert de tels $β$ arbitrairement près de zéro.

### Coût d'un producteur de poids faible

À un rang où $s=\lfloor γn/2\rfloor≥1$, partitionnons les variables en $q=\lceil n/s\rceil$ blocs de $s$ bits, le dernier ayant entre un et $s$ bits. Sur un bloc de $v≥1$ bits, le premier littéral positif est un fil et son complément coûte une porte. Pour chaque longueur $2≤i≤v$, on fabrique les $2^i$ indicatrices de préfixes par une porte chacune. Sa table binaire prend en charge le signe du nouveau littéral. Le total est $1+\sum_{i=2}^v2^i=2^{v+1}-3$, y compris pour $v=1$. Une allocation commune suffisante est donc $C_0=q(2^{s+1}-2)$.

Pour $j≥1$ adresses prescrites hors des pivots, $j(q-1)$ conjonctions assemblent les indicatrices des adresses à partir de la bibliothèque partagée, puis $j-1$ disjonctions calculent leur réunion. Le coût est au plus $C_0+qj-1$. Le mot nul est une constante. Dès que $m≥C_0$, prenons $h=\min(r,\lfloor(m-C_0)/q\rfloor)$. Chaque mot de poids $≤h$ s'étend par zéro sur les pivots et possède ce producteur. Son interpolant et le masque choisi sont nuls, donc ce mot appartient à $S$. Pour $β$ fixé, $q=O_β(1)$, $C_0=O_β(2^{γn/2})=o(m)$ et $h=Θ_β(m)=o(K)$. Ces affirmations sont asymptotiques. L'admissibilité seule ne fournit pas la marge nécessaire à la bibliothèque aux premières longueurs.

### Rang des cellules et taille du lecteur

Tout système affine compatible de rang $j≤h$ possède une solution de poids au plus $j$. Retenir $j$ lignes indépendantes, choisir $j$ colonnes qui y forment une base et résoudre en posant à zéro les autres inconnues fournit cette solution. Le cas $j=0$ donne le mot nul. Chaque cellule de codimension $≤h$ rencontre donc $S$.

Considérons un arbre de parités de profondeur $d$ pour un côté $C\supseteq S$. Les requêtes déterminées peuvent être effacées sur leur branche. Les cellules non vides à profondeur $j$ ont alors codimension $j$ et masse $2^{-j}$. Coupons chaque branche à la première feuille ou à profondeur $h$. Si $d≤h$, toutes les feuilles rencontrent $S$, et $C$ est plein. Sinon, chaque feuille obtenue avant la coupure est acceptante. Chaque cellule coupée à profondeur $h$ contient un point de $S$, donc au moins une feuille acceptante de masse conditionnelle $≥2^{-(d-h)}$. La partition donne

$$ U(C)\ge 2^{-\max(0,d-h)}. $$

Le gain $h$ dans l'exposant utilise le support du producteur. Si le cône de sortie du lecteur contient $g$ portes binaires non affines, on traite ses portes en ordre topologique. Sur chaque cellule courante, les deux opérandes sont affines. Fixer par une requête le premier opérande d'une porte non affine laisse une fonction unaire du second, affine sur chacune des deux branches. Les successeurs d'un fil partagé héritent de cette propriété. Une dernière requête affine décide la sortie. Ainsi la profondeur minimale $d$ vérifie $d≤g+1$ et elle est aussi bornée par le nombre de coordonnées essentielles. La ligne unaire emploie l'arité deux du lecteur. Elle ne s'applique pas à la porte d'appartenance au support projeté sur $K$ fils.

Comme $T>0$ aux grands rangs, $d<T+h$ suffit à la marge stricte pour chaque côté couvrant. L'égalité $d=T+h$ reste dans le cas à examiner. Un témoin d'échec aurait $d≥\lceil T+h\rceil$, au moins autant de coordonnées essentielles, et $g≥\lceil T+h\rceil-1$ dans toute représentation ordinaire. Ces minorants sont d'ordre $K$. Le budget total est $2kK^2$ pour $n=2k$, et $(k-1/2)K^2$ pour $n=2k-1$.

### Recouvrement des lois, degré et oracle

La boule prouve $|S|\ge\binom rh\ge(r/h)^h$ aux rangs où $1\le h\le r$. Comme $h=\Theta_β(2^{γn}/n)$ et $\log(r/h)=\Theta_β(n)$, la borne de comptage supérieure sur $A$ donne $\log|S|=\Theta_β(2^{γn})$. Quand $A\le2^r$, tout point du support a masse sous $η$ au moins égale à $2^{-r}$. La somme des moindres masses ponctuelles entre les deux lois vaut alors $|S|/2^r$. L'indicatrice de $S$ atteint cette marge si la taille est libre. Le rapport de cette quantité à $δ$ tend vers zéro, car son logarithme vaut $-r+K+O_β(2^{γn})-\log V$.

Dans l'expansion polynomiale du lecteur en ordre topologique inverse sur $\mathbb F_2$, chaque variable interne apparaît à puissance au plus un dans chaque monôme après réduction. La substitution d'une porte affine conserve le majorant de degré, celle d'une porte binaire non affine l'augmente d'au plus un. Le partage n'impose aucune seconde substitution. Il en résulte $\deg D\le g+1$ pour toute sortie non constante. Un monôme de degré maximal $e$ reste présent après toute fixation des variables extérieures, puisque tout monôme le contenant strictement aurait un degré supérieur à $e$. Chaque fibre non vide a donc densité au moins $2^{-e}$. Le degré des deux indicatrices de côté est le même pour $D$ non constant. Un témoin ordinaire a nécessairement $\deg D\ge\lceil T\rceil$.

Enfin, la relation d'appartenance au support projeté sur $K$ fils couvre $S$ à une densité au plus $A/2^K$. Pour vérifier $A<V$, le codage des producteurs donne $\log A\le(\beta/10+o(1))b$, car $2^{γn}\le b+1$ et $p=o(b)$. Sur une table courte, poser $J=2^{\lfloor\log(b/3+1)\rfloor}$. Chaque fonction sur $\log J$ variables se calcule avec $3(J-1)\le b$ portes en sélectionnant les feuilles constantes d'un arbre binaire. On en tire $\log V\ge J>b/6$. Comme $\beta/10\le1/40$, l'oracle franchit strictement la borne dans le sens opposé à la cible ordinaire. L'union des deux projections associées à $n=2k-1$ et $n=2k$ coûte au plus un bit supplémentaire dans le majorant de leur logarithme, ce qui donne un seul oracle par $β$ pour toutes les longueurs.

### Contrôle entier indépendant

Pour $β=1/4$, les trois racines carrées entières successives de $2^n$ donnent $\lfloor 2^{n/8}\rfloor$, et deux racines de $2^k$ donnent $b$. La division euclidienne du premier entier par $10n$ précède la soustraction de $n+1$. Le dernier bloc de $n=321$ a un seul bit. La colonne de droite vérifie le budget même avec l'allocation $C_0$ commune à tous les blocs.

| $n$ | $s$ | $q$ | $m$ | $C_0$ | $h$ | $m-(C_0+qh-1)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 320 | 20 | 16 | 343 597 062 | 33 554 400 | 19 377 666 | 7 |
| 321 | 20 | 17 | 373 528 005 | 35 651 550 | 19 875 085 | 11 |

À $n=320$, majorer chaque logarithme d'adresse par la longueur binaire de son argument donne $\log A≤21\,303\,068\,913$ et $\log V≤94\,557\,999\,988\,777$. Leur somme est strictement inférieure à $K=2^{160}$. À $n=256$, la longueur de bloc vaut 16, $m=1\,677\,464<C_0=2\,097\,120$. Ce jeu de constantes ne certifie alors aucun rayon positif par la bibliothèque.

### Hypothèse de fonctions pseudo-aléatoires

On suppose une famille à sortie binaire sur $λ$ bits d'entrée, évaluable, clé fixée, par des circuits de taille $O(λ^a)$ pour un exposant fixe $a$, et sûre contre toute famille non uniforme d'observateurs à oracle de taille polynomiale en $λ$. La sécurité signifie que l'avantage contre une fonction aléatoire est négligeable en $λ$. Une famille à sortie longue peut être projetée sur un bit. La comparaison par accès à l'oracle est celle de Goldreich, Goldwasser et Micali. La sécurité non uniforme est une hypothèse du présent corollaire. [Article original](https://doi.org/10.1145/6490.6503)

Pour chaque $β$ fixé, choisir un entier $L$ tel que $Lγ>a$, puis $n(λ)=\lfloor L\log λ\rfloor$. À partir d'un rang, $n≤λ$, $N≤λ^L$ et $2^{γn}≥2^{-γ}λ^{Lγ}$, d'où $m/λ^a\to\infty$. Compléter chaque adresse de $n$ bits par des zéros et fixer la clé donne donc un producteur $F\in E_m^{(n)}$. Il suffit de prendre le masque nul pour que $Q(F)\in S$.

Pour chaque $λ$, choisir par conseil un lecteur et le côté de densité $u_*$ couvrant $S$. L'observateur interroge l'oracle sur les $N$ adresses complétées, forme $Q$ à partir des pivots et évalue l'indicatrice de ce côté. Le nombre de requêtes et la taille totale, y compris la description des adresses, restent polynomiaux en $λ$. Avec la clé aléatoire, le côté est accepté avec certitude. Avec l'oracle uniforme, conditionnellement aux bits des pivots, les autres bits sont indépendants uniformes. Les XOR des valeurs d'interpolation préservent cette loi, donnant une acceptation de probabilité $u_*$. Ainsi $1-u_*(n(λ))$ est négligeable en $λ$. Les incréments de $L\log λ$ sont strictement inférieurs à un pour $λ$ assez grand et $n(λ)\to\infty$. Toutes les longueurs assez grandes sont donc atteintes. Sous l'hypothèse indiquée, $u_*>1/2>δ$ à ces longueurs, ce qui ferme la réduction de maille. Aucune distribution uniforme sur les fonctions distinctes du producteur n'est simulée par l'observateur.

Pour le dernier paragraphe de la section 5, supposons qu'infiniment souvent un côté $C$ de densité $≤1/2$ contienne tout le support conditionnel à un masque donné $H$. Le couple $(C,H)$ dépend de la longueur et constitue un conseil polynomial en $λ$. Câbler dès la construction les $r$ bits du masque sur les fils hors pivots suffit, ce qui coûte au plus $r$ négations après calcul du quotient. La translation préserve la loi uniforme. Toutes les clés donnent en revanche un élément du côté choisi. La contradiction avec la sécurité non uniforme élimine donc **simultanément** tout tel couple à partir d'un rang. Pour chacun des masques, au moins une fonction distincte du producteur manque alors $C$. L'uniformité et l'indépendance de $F$ conditionnellement au masque donnent $η(C^c)\ge1/|E_m^{(n)}|$ après moyenne. Les côtés de densité supérieure à $1/2$ satisfont la même borne de risque, puisque les deux fonctions constantes assurent $|E_m^{(n)}|\ge2$. Cela justifie la suppression complète du facteur $2^p$ dans la marge conditionnelle.

### Implication opposée par des faces disjointes

Fixons d'abord un entier $d≥2$, puis $0<γ<1/(2d)$ dans la plage gelée. Écrivons $j=\lfloor n/(2d)\rfloor$, $Q=2^j$ et $t=m+j^2+1$. Supposons qu'à chaque grande longueur il existe un lecteur de taille $≤C Q^d$ pour une constante $C$, acceptant toutes les tables de $E_t^{(j)}$ et de densité uniforme $≤1/2$.

Les faces qui laissent les $j$ premières variables libres et fixent les $n-j$ autres à un suffixe de poids au moins deux sont deux à deux disjointes, et chacune évite $P$. Leur nombre $2^{n-j}-(n-j+1)$ atteint au moins $K$ aux grands rangs, car $j≤n/4$ et $k=\lceil n/2\rceil$. Pour tout point du support $S$ et toute telle face, substituer le suffixe dans $F$ préserve la taille $≤m$. Le polynôme restreint de $L_F\oplus H$ a au plus $\binom j2$ monômes quadratiques, $j$ termes linéaires et une constante. Calculer les produits puis tout ajouter à la sortie de $F$ coûte au plus $2\binom j2+j+1=j^2+1$ portes. Chaque sous-table appartient donc à $E_t^{(j)}$.

La conjonction de $K$ copies du lecteur sur $K$ faces accepte $S$. Sur le cube uniforme, les sous-tables sont indépendantes puisque leurs ensembles de fils sont disjoints, donc la densité est au plus $2^{-K}<δ$. La dernière inégalité utilise $V≥2$, grâce aux deux constantes. La taille est au plus $KC2^{dj}+K-1≤2C N+K-1≤nN$ dès que $n$ est assez grand. Le même lecteur court peut servir sur chacune des faces à la longueur $n$, et son choix peut dépendre de $n$.

Supposons maintenant le langage de décision MCSP exact, pour cette base, dans $\mathrm{P/poly}$. Fixons une fois l'encodage d'une table et de son seuil binaire, de longueur $O(Q)$ pour un seuil de $O(\log Q)$ bits. Il existe un entier $d≥2$ et un $C$ donnant une taille $≤CQ^d$ pour l'instance dont le seuil est câblé en constante. L'exposant est choisi avant $γ$. Pour $j=\lfloor n/(2d)\rfloor$ et $γ<1/(2d)$, on a $\log (j+t)=O(n)$ et $t\log(j+t)=O(2^{γn}+n^3)=o(Q)$, car $Q≥2^{n/(2d)-1}$. Le comptage du premier paragraphe donne $\log|E_t^{(j)}|=o(Q)$, donc la densité du lecteur exact est finalement $≤1/2$. Le câblage du seuil particulier dépendant de $n$ est permis par la non-uniformité. L'hypothèse MCSP exact dans $\mathrm{P/poly}$ implique ainsi un témoin ordinaire à **chaque** grande longueur pour tout $γ$ fixé dans cet intervalle. Son contrapositif implique, si la cible initiale vaut pour tous les petits $β$ fixés, que ce langage précis de MCSP sort de $\mathrm{P/poly}$.

Ce contrôle est une preuve mathématique en langage courant pour la revue de niveau 3. La comparaison simultanée pour le budget ordinaire entier reste ouverte sans hypothèse supplémentaire. Aucune cible Lean n'a été compilée.
