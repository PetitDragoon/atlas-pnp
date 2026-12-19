# CYC-0042 · Contrôle de formalisation mathématique

28 novembre 2026. Relecture du [brouillon de démonstration](../../05_PROOFS/DRAFTS/CYC-0042.md) au regard de [l’énoncé figé](../../01_PROBLEM/cycle-0042/spec.md). Le présent contrôle porte sur les quantificateurs, la multiplicité, les corps, l’obstruction à deux états et la complétude sous projections.

## Projection et bijection

Écrivons $V_n,E_n$ pour les sites et les arêtes du tore de période paire $n\ge 2$. Pour chaque $u\in V_n$, soit $\mathcal P_u$ l’ensemble des six paires de ports entrants. Les $W_{u,P}$ sont autant d’indéterminées distinctes. Le polynôme $Z_n\in\mathbb Z[W]$ associe à toute orientation de glace son produit d’un poids par site et somme ces produits.

Il existe un algorithme déterministe qui, pour tout entier $m\ge1$, produit $n=2m+4$ et une application

$$
\pi_m:\{W_{u,P}\}\longrightarrow\{0,1\}\cup
\{X_{ji}:1\le j,i\le m\}.
$$

Dans $\mathbb Z[X]$, son extension à un morphisme d’anneaux vérifie $\pi_m(Z_n)=\operatorname{per}_m(X)$. Pour tout $u$, le support formel $S_{m,u}=\{P:\pi_m(W_{u,P})\ne0\}$ a au plus trois éléments. Le support est fixé avant toute évaluation numérique de la matrice. L’algorithme fournit une bijection entre $\mathfrak S_m$ et les orientations compatibles avec tous ces supports. Chaque permutation $\sigma$ a pour poids $\prod_jX_{j,\sigma(j)}$. La mention « unique prolongement » porte sur ces orientations du tore entier, avec les ports, les retours et les sites extérieurs prescrits. Une spécialisation numérique peut annuler certaines contributions.

L’invariant de ligne force le premier et unique transfert, et le bilan entier de colonne en exige exactement un. Les retours occupent d’abord des abscisses distinctes, puis des ordonnées distinctes à chaque étage. Une fois la permutation prescrite, tous les segments sont déterminés et chaque port non parcouru garde sa direction de référence. Ces deux sens de la construction établissent la bijection pour tout $m$. La construction alternative réalise la même identité en période $2m$, avec un support maximal de cinq. La preuve de cette construction s’appuie sur les bilans opposés $d_{ij}-z_{ij}$ et $z_{ij}-d_{ij}$ et sur les bits imposés à la diagonale de chaque circuit. Les deux bornes sur la période et le support correspondent aux deux tables décrites dans le brouillon.

La sortie principale comprend $12n^3$ entrées pour $2n^3$ sites et $4n^3$ arêtes. Le parcours du volume suivi de l’écriture des prescriptions prend $O(n^3)$ opérations sur mots de $O(\log(m+1))$ bits. La sortie avec indices binaires occupe $O(m^3\log(m+1))$ bits. L’identité entière se transporte à tout corps par le morphisme canonique.

## Deux états et irréductibilité

Pour tout corps $K$, toute période paire $n\ge2$ et toute famille de supports **fixés** $S=(S_u)_{u\in V_n}$ avec $|S_u|\le2$, formons $Z_{n,S}$ en mettant à zéro les entrées hors support et en conservant des variables indépendantes sur les entrées permises. Le système d’accord des bits est soit incohérent, donnant $Z_{n,S}=0$, soit décomposé en composantes munies d’une ou de deux affectations. On obtient dans $K[W_S]$ un produit de sommes d’au plus deux monômes. Les composantes sont calculables en $O(|V_n|+|E_n|)$. Une formule arithmétique de $O(|V_n|)$ opérations suffit ensuite pour ce support, y compris en cas de résultat nul. L’algorithme lit la liste combinatoire $S$ une fois pour construire cette formule.

Pour tout $m\ge3$, toute application $\rho:W_S\to K\cup\{X_{ji}\}$ envoie chaque facteur sur un polynôme ayant au plus deux monômes, même si des poids s’identifient ou si certains coefficients s’annulent. Si leur produit était $\operatorname{per}_m$, son irréductibilité dans l’anneau cible $K[X]$ forcerait tous les facteurs sauf un à être des scalaires non nuls. Le seul facteur restant aurait encore au plus deux monômes. Le permanent en a $m!$, chacun de coefficient 1 dans $K$.

L’irréductibilité utilisée est celle de l’expression générique en les $m^2$ indéterminées indépendantes de la **cible**. Dans une factorisation, les degrés minimaux et maximaux par ligne s’ajoutent parce que $K[X]$ est intègre. L’homogénéité de degré un par ligne attribue chaque ligne à un facteur, et de même pour les colonnes. La présence de chaque variable exige que sa ligne et sa colonne appartiennent au même facteur. Toutes sont donc dans un seul facteur. Cette preuve reste valable en caractéristique deux. Elle n’a besoin d’aucun résultat sur la conservation de l’irréductibilité par un morphisme de spécialisation.

Pour $m=0$, une référence fixée partout et de poids 1 convient dès $n=2$. Pour $m=1$, remplacer par $X_{11}$ le poids imposé à un site suffit. Pour $m=2$, le circuit de quatre sites alternant $s,x$ sur la couche paire de période 2 se ferme, avec quatre sites distincts. Donner à ses deux orientations les produits de la diagonale et de l’antidiagonale de la matrice comme au §3 du brouillon réalise le permanent. Un support maximal un admet au plus un produit. Le minimum du support maximal vaut ainsi 1, 2 et 3 respectivement pour $m=1$, $m=2$ et $m\ge3$.

## Familles algébriques et complétude

Fixons un corps $K$. Soit $F_t=Z_{2t}$ pour $t\ge1$. Soit $G_m=Z_{2m+4,S_m}$ pour $m\ge1$, avec **une indéterminée indépendante par état permis** du support explicite de la construction principale. Pour tout $m$, $\operatorname{per}_m$ est une projection de $F_{m+2}$ et de $G_m$. Les deux morphismes conservent le poids variable des transferts, fixent les poids auxiliaires à 1 et mettent à zéro les entrées hors support lorsqu’elles sont présentes.

Pour la période $n$, un témoin comporte $4n^3$ bits, un pour chaque arête. À un site, le test d’un motif est le produit de quatre littéraux qui valent chacun 0 ou 1 sur le cube booléen. Le sélecteur local est une somme d’au plus six termes, chacun étant le produit d’un poids par ce test. Le produit des $2n^3$ sélecteurs a un circuit de taille $O(n^3)$ et de degré total au plus $10n^3$ en les poids et les bits. Sa somme sur le cube égale $Z_n$ puisque chaque orientation a un unique témoin. Le polynôme générique en les seuls poids a degré $2n^3$. Mettre à zéro les variables hors $S_m$ donne le témoin de même taille pour $G_m$. On a donc $F,G\in\mathrm{VNP}_K$.

Sur $K=\mathbb Q$, la VNP-dureté de $F$ et $G$ suit par composition des p-projections avec la complétude du permanent. Pour une famille $H\in\mathrm{VNP}_\mathbb Q$ obtenue par projection depuis $\operatorname{per}_{p(r)}$, les indices nécessaires sont $p(r)+2$ pour $F$ et $p(r)$ pour $G$. Ils sont polynomialement bornés. Il s’agit de la complétude algébrique usuelle de familles de polynômes. Le tronçon du permanent vers le tore dispose en outre de l’algorithme uniforme ci-dessus. Le théorème du permanent donne aussi cette complétude sur les autres corps de caractéristique différente de deux. En caractéristique deux, la projection et le seuil local subsistent. Le permanent y coïncide avec le déterminant, et la dureté des deux familles demande un argument supplémentaire. [L. G. Valiant, *Completeness classes in algebra*](https://doi.org/10.1145/800135.804419). [Application du théorème selon le corps et la notion de réduction](https://www.sciencedirect.com/science/article/pii/S0020019017301655).

## Verdict de formalisation

Les obligations mathématiques de la projection, de son seuil et de la complétude sur $\mathbb Q$ sont satisfaites dans le brouillon examiné. Les contrôles exécutables antérieurs corroborent la bijection sur les petites dimensions. Ce contrôle est une relecture sur papier pour le niveau 3. Aucune proposition Lean figée ni preuve vérifiée par un noyau Lean n’a été fournie pour ce contrôle. L’attribution finale du niveau relève de l’audit distinct du cycle.
