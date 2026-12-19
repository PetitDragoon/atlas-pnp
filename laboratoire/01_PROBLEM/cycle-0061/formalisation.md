# CYC-0061 · Contrôle du transfert pour le seul écart $R_n$

**Texte relu.** Sections 2 et 3 de la [démonstration](../../05_PROOFS/DRAFTS/CYC-0061.md), empreinte SHA-256 `20ea25ff9e34e41857efca71f5e731ce8f2699687195cd2cbbe7aef4fb1834c5`. La preuve ci-dessous porte sur les lecteurs ordinaires de la base binaire complète, à constantes gratuites.

### Coût entier du masque

Fixons $c\ge1$ et $0<\beta\le1/4$. Posons $k=\lceil n/2\rceil$, $K=2^k$, $a=\lfloor 2^{\beta n/2}/(cn)\rfloor$, $A=\lfloor 2^{\beta k}/(ck)\rfloor$ et $m=a-n-1$. Pour $n\ge3$, on a $n/k\ge3/2$. Comme $k\ge n/2$, le réel dont $A$ est le plancher est au moins $(n/k)a$. La monotonie du plancher et l’intégralité de $a$ donnent

$$
A-a\ \ge\ \lfloor(n/k-1)a\rfloor\ \ge\ \lfloor a/2\rfloor .
$$

Pour $n-k\ge2$, fixer deux variables de la partie complémentaire à 1 et les autres à 0 écarte tous les pivots. Les $K$ fils de cette face sont distincts. Sous $\eta$, les valeurs y proviennent de $F\oplus L_F\oplus H$. Les constantes restreignent gratuitement le circuit de $F$. Dans le polynôme restreint de $L_F\oplus H$, on calcule au plus $\binom{k}{2}$ produits. En partant de la sortie du circuit de $F$, on ajoute par XOR chacun des produits présents, chacun des termes linéaires présents et la constante si nécessaire. Cela coûte au plus $2\binom{k}{2}+k+1=k^2+1$ portes. La marge exacte entre le seuil OUI et ce majorant vaut donc

$$
A-(m+k^2+1)=(A-a)+n-k^2\ \ge\ \lfloor a/2\rfloor+n-k^2 .
$$

La condition suffisante $a\ge2k^2$ est acquise pour tout $n$ assez grand à $c,\beta$ fixés, car $2^{\beta n/2}/n^3\to\infty$. Elle entraîne aussi $m\ge n$ aux longueurs considérées. Le rang peut dépendre de $c,\beta$.

Contrôle indépendant en entiers pour $c=10,\beta=1/4$. Les planchers de $2^{n/8}$ et $2^{k/4}$ s’obtiennent respectivement par trois et deux racines carrées entières successives, avant la division euclidienne par $10n$ et $10k$.

| $n$ | $k$ | $a$ | $m$ | $A$ | $A-(m+k^2+1)$ |
|---:|---:|---:|---:|---:|---:|
| 160 | 80 | 655 | 494 | 1 310 | −5 585 |
| 240 | 120 | 447 392 | 447 151 | 894 784 | 433 232 |
| 241 | 121 | 485 860 | 485 618 | 1 055 290 | 555 030 |

La première ligne vérifie $m\ge n$ alors que le majorant dépasse le seuil court. Elle justifie la précaution sur le rang et laisse ouverte la possibilité d’un circuit moins coûteux à cette longueur.

### Quantificateurs et portée

Écrivons $R_n(c,\beta/2)=d_{n2^n}(\eta,U)$ et $\delta_k=|E^{(k)}_{\lfloor 2^{\beta k}\rfloor}|/2^K$. Pour tout $n$ assez grand, **chaque** séparateur court de taille au plus $n2^n$ fournit un lecteur du quotient long par simple câblage sur la face. Ce lecteur accepte avec probabilité 1 sous $\eta$ et au plus $\delta_k$ sous $U$, puisque la face sous $U$ est uniforme. D’où $R_n\ge1-\delta_k$. Par contraposition, la stricte inégalité $R_n<1-\delta_k$ exclut tous ces séparateurs. Le dénombrement de la section 1 donne $\delta_k\to0$, donc $R_n\le1/4$ suffit à partir d’un certain rang.

Prenons le $c$ universel du théorème 1.4. L’hypothèse suffisante demande, **pour chaque** $\beta>0$ assez petit fixé, et **pour tout** rang $M$, une longueur source $n\ge M$ telle que $R_n(c,\beta/2)\le1/4$. Ces longueurs peuvent dépendre de $\beta$. Pour tout multiplicateur $C>0$ et toute longueur minimale $k_0$, on peut alors choisir $n$ assez grand pour avoir simultanément la marge ci-dessus, $\delta_k<3/4$, $k\ge k_0$ et $k-1/2>C$. Pour $n=2k$ ou $2k-1$, le budget $n2^n$ est respectivement $2kK^2$ ou $(k-1/2)K^2$. À ce $k$, tout séparateur dépasse $CK^2$. Un seul exposant $\varepsilon=1$ convient ainsi pour tous les petits $\beta$, y compris si $\mathrm{Circuit}[K^{1+\varepsilon}]$ autorise une constante multiplicative dépendant de $\beta$. [Oliveira, Pich et Santhanam, théorème 1.4](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf#page=6)

### Corollaire pour un entier $t$ fixé

Avec $t\ge2$, $\gamma=\beta/t$ et $k=\lceil n/t\rceil$, les inégalités $t(k-1)+1\le n\le tk$ donnent $n2^n\ge2^{1-t}nK^t$. Comme $\beta k\ge\gamma n$, la borne $A-a\ge\lfloor(n/k-1)a\rfloor$ demeure valable, cette fois pour $a=\lfloor2^{\beta n/t}/(cn)\rfloor$. À $t,c,\beta$ fixés, $n/k\to t$ et $a/k^2\to\infty$. On retrouve donc, aux rangs assez grands, la marge de $k^2+1$ portes et la face hors pivots.

Fixons maintenant $c=1$ et $\beta=1/4$. Le même langage total sert pour tous les $t$. Il rejette les longueurs qui ne sont pas des puissances de deux et accepte une table de longueur $K=2^k$ si elle admet un circuit d’au plus $b=\lfloor K^{1/4}\rfloor$ portes. Le seuil est la racine quatrième entière de $K$. La description d’un circuit a $O(b\log(k+b))$ bits et le vérificateur peut le simuler aux $K$ adresses en temps polynomial en $K$. Ce langage de NP sépare donc la promesse courte. Pour une famille supposée de taille $\le CK^d$ aux grandes longueurs, fixons d’abord un entier $t\ge\max(2,d)$. C-090 pleine à $\gamma=1/(4t)$ fournit ensuite des $n$ non bornés. À l’un de ces rangs, $2^{1-t}n>C$ et le transfert exige une taille $>2^{1-t}nK^t>CK^d$. Cela exclut toute famille polynomiale pour ce langage sous l’hypothèse indiquée.

**Portée du contrôle.** Les deux déductions conditionnelles et leur marge entière disposent d’une preuve en langage mathématique pour la revue de niveau 3. L’existence des longueurs requises pour $R_n$ reste une hypothèse. Les trois calculs finis contrôlent les arrondis. Aucune déclaration Lean ni certification de niveau 4 n’a été produite.
