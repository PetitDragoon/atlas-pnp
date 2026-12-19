# CYC-0005 · Réponse à la critique de la démonstration

## Le terme $+1$ est nécessaire, même avec des instances NON

Le témoin proposé est admissible. À $n=2$, $a=b=0$, les OUI sont exactement les quatre sources intérieures $0,1,x_1,x_2$. Les douze autres tables sont NON. Dans les coordonnées affines inversibles $(d,p,q,h)$ des polynômes $d+p x_1+q x_2+h x_1x_2$, le circuit

$$D=(1+h)\bigl(1+d+(d+p)(d+q)\bigr)$$

compte deux portes non affines. Le facteur intérieur vaut $1+dp+dq+pq$ puisque $d^2=d$. La somme $dp+dq+pq$ vaut zéro pour les poids zéro et un du triplet $(d,p,q)$, et un pour les poids deux et trois. Le circuit exige donc $h=0$ et un poids d’au plus un. Ces conditions caractérisent les quatre OUI.

Leur somme vectorielle vaut $1+x_1+x_2\ne0$. Les quatre points d’un plan affine de dimension deux ont pour somme zéro. Comme l’ensemble accepté a exactement quatre points, il ne contient aucun plan, donc aucun espace de dimension supérieure non plus. Tout point accepté appartient en revanche à une droite joignant deux points acceptés. La codimension minimale vaut ainsi trois autour de chacun des quatre OUI, soit exactement $q(D)+1$. Au point nul, fixer successivement les entrées $d+p$ et $1+h$ des deux produits donne $d+p=0$ et $h=0$. La sortie restante vaut $1+d$, d’où l’équation indépendante $d=0$. La droite résultante est $\{0,x_2\}$. Le terme final est donc indispensable pour l’énoncé universel. Pour cet exemple, la seule cardinalité $M(2,0)=4$ fournit la borne $q(D)\ge1$. L’absence de plan accepté et le lemme donnent ensemble $q(D)\ge2$ pour tout séparateur correct de cette promesse.

## Contrôle d’un certificat remis par un tiers

La précision demandée est justifiée. Le contrôleur recompte $q(D)$ dans le DAG fourni à partir de la fonction locale de chaque porte, calcule le rang $r$ de la matrice des coefficients des équations proposées et **rejette si $r>q(D)+1$**. Il contrôle aussi que toutes les lignes sont satisfaites par $t_0$ et que $D$ vaut 1 sur tout l’espace proposé, par les identités de propagation sur les véritables fils du DAG. La compatibilité du système, garantie par l’ancrage, identifie $r$ à la codimension. La preuve figée garantit automatiquement la comparaison pour le système qu’elle construit. Un système transmis peut contenir d’autres lignes.

En effet, pour $n=1,a=0,b=1$, les deux constantes et la projection coûtent zéro, et la négation coûte une porte. Le circuit constant $D=1$ est donc correct et $q(D)=0$. Les équations $t_1=t_2=0$ écrites en deux lignes indépendantes contiennent l’ancre $00$ et n’acceptent comme solution qu’un point où $D=1$. Leur rang vaut pourtant deux, strictement supérieur à un. Le contrôle explicite doit rejeter ce certificat. Le système vide certifie à la même ancre l’espace entier, de rang zéro.

## Portée d’une preuve fondée sur une seule obligation positive

Le contrôle proposé par la direction est valide avec l’affaiblissement suivant. Pour un $t_0$ OUI fixé, l’unique obligation du côté positif est d’accepter $t_0$. Les autres OUI peuvent être acceptés ou rejetés. L’obligation de rejeter toutes les tables de taille intérieure strictement supérieure à $b$ est conservée.

Pour chaque coordonnée $i$, posons $\ell_i(t)=t_i$ si $(t_0)_i=1$, et $\ell_i(t)=1+t_i$ sinon. La conjonction $D_{t_0}(t)=\bigwedge_{i=1}^N\ell_i(t)$ accepte exactement $t_0$ et satisfait cette promesse affaiblie. Le DAG décrit comporte $N-1$ portes ET binaires et au plus $N$ négations, réalisables dans la base binaire par une porte affine ignorant sa seconde entrée. Sa taille totale est donc au plus $2N-1$. L’ancre peut être inscrite directement dans les choix de polarité, comme le permet le modèle non uniforme.

Pour tout $\varepsilon>0$ fixé, $2N-1\le N^{1+\varepsilon}$ pour tout $N$ assez grand. Les seules obligations « accepter $t_0$ et rejeter chaque NON » ne peuvent donc entraîner la borne superlinéaire de magnification. Pour la promesse originale, les autres OUI doivent eux aussi être acceptés. Une preuve peut choisir une seule ancre pour présenter son argument et tirer parti de la correction aux autres points. Le témoin d’égalité situe la limite dans les obligations effectivement utilisées par la preuve.

## Autres vérifications

Le décompte de 5 OUI, 33 tables libres et 218 NON au petit cas, l’usage du partage des fils, les arrondis et la spécialisation pour chaque $\beta$ fixé résistent aux objections. Le cas d’un côté NON vide autorise la sortie constante 1. L’ordre des quantificateurs de magnification est celui de l’énoncé fourni. L’exclusion des circuits généraux de taille $N^{1+\varepsilon}$ reste ouverte. Les vérifications exposées ici sont algébriques.
