**Le théorème candidat est correct.** Pour \(n\ge 5\), avec \(n\) encodé en unaire, des positions étiquetées et des clauses signées de trois positions distinctes à supports deux à deux disjoints, le comptage est \(\#P\)-complet sous réductions de Turing polynomiales non adaptatives. La réduction donne même la dureté pour chacune des deux parités de \(n\) prise séparément.

Le point décisif est la bijection à l’écart formel zéro. Les gardes y fixent deux valeurs et les jonctions déterminent le second bit de chaque état. Aux écarts physiques, les copies d’une variable peuvent effectivement différer.

## 1. Deux témoins pour attaquer la réduction

Prenons \(F=(x\lor y\lor y)\). À \(\ell=1\), en numérotant depuis zéro, les groupes occupent successivement les positions
\[
\{0\},\quad \{1,2,3\},\quad \{4,5,6\},\quad
\{7,8\},\quad \{9,10,11\},\quad \{12,13,14\}.
\]
Le mot circulaire \((001)^5\) satisfait toutes les fenêtres. La clause source lit \(0,0,1\) aux positions \(0,7,8\), et chaque garde lit un triplet mixte. C’est un témoin physique avec **deux valeurs différentes pour les deux occurrences de \(y\)**. Il traite simultanément une variable à occurrence unique, un littéral répété, un cercle impair et l’écart un. À zéro, la prédiction est \(Z(0)=3\), le nombre d’affectations satisfaisant \(x\lor y\).

On peut aussi faire coïncider deux comptes physiques malgré des comptes sources différents. Prenons les deux formules, écrites avec des clauses unitaires avant répétition des littéraux,
\[
F_+=(x)\land(x),\qquad F_-=(x)\land(\neg x).
\]
À \(\ell=1\), les deux constructions ont douze positions. Chacune des quatre clauses physiques porte sur trois positions consécutives avec trois signes identiques. Toute fenêtre mixte la satisfait. Les deux instances ont donc **exactement le même ensemble de mots**, de cardinal \(\operatorname{tr}(U^{12})\). Leurs comptes contractés valent respectivement \(1\) et \(0\). Une lecture directe de la réponse à l’écart un échoue déjà sur cette paire.

## 2. Réduction et bijection à zéro

Soit une 3-CNF sur \(q\) variables explicitement dénombrées. Une clause vide donne directement zéro. Pour \(q=0\), la formule sans clause a un modèle. Dans les autres cas, on complète les clauses de longueur un ou deux par répétition d’un littéral, ce qui préserve chaque affectation satisfaisante.

Pour \(q\ge1\), on place les groupes dans l’ordre cyclique \(x_i,u_i,v_i\), pour \(i=1,\ldots,q\). Le groupe \(x_i\) reçoit une marque privée par occurrence, ou une marque libre si la variable est absente. Les trois marques de \(u_i\) portent une clause entièrement négative, celles de \(v_i\) une clause entièrement positive. Avec \(r_g\) marques dans le groupe \(g\), on pose
\[
s=\sum_g(r_g-1),\qquad N(\ell)=3q+s\ell .
\]
Les \(s\) intervalles internes ont longueur \(\ell\), les \(3q\) jonctions ont longueur un, fermeture comprise. Pour **tout** \(\ell\ge1\), ces distances positives placent les marques à des positions distinctes. Chaque occurrence possède sa marque, même après répétition dans une clause. Les gardes donnent \(s\ge4q\), donc \(N(\ell)\ge7\).

À chaque marque \(p\), l’état est le couple \(e_p=(w_p,w_{p+1})\). Si \(A(e)\) vérifie les clauses sur les premiers bits, et si \(D,J\) désignent les intervalles internes et les jonctions, le compte physique est
\[
Z(\ell)=\sum_e A(e)
 \prod_{(p,r)\in D}(U^\ell)_{e_p,e_r}
 \prod_{(p,r)\in J}U_{e_p,e_r}.
\]
Chaque puissance compte les chemins entre deux états fixés. Leur raccordement vérifie les recouvrements de bits et une fenêtre par transition. L’origine étiquetée donne une seule représentation par mot. Le même raisonnement sans clause donne \(\operatorname{tr}(U^n)\).

**À zéro, on évalue cette expression avec \(U^0=I_4\).** Ce choix identifie les deux composantes de toutes les marques d’un groupe. Il reste un état \((a_g,b_g)\) par groupe. La jonction sortante impose \(b_g=a_{g+1}\). En appliquant aussi cette égalité au groupe suivant, sa condition de fenêtre devient « \(a_g,a_{g+1},a_{g+2}\) sont mixtes ». Toutes les secondes composantes sont ainsi déterminées, fermeture comprise.

Les clauses des gardes deviennent \(\neg a_{u_i}\) et \(a_{v_i}\). Dans la suite contractée \(x_1,0,1,\ldots,x_q,0,1\), chaque fenêtre contient un zéro et un un, y compris celles qui passent de \(x_q\) à \(x_1\). Cela vaut aussi pour \(q=1\), où la contraction a trois groupes et où aucune instance de taille trois n’est interrogée. Les clauses restantes évaluent exactement la formule source. Une variable inutilisée garde ses deux choix. Chaque modèle fournit un terme de poids un et chaque terme non nul fournit un modèle. Ainsi \(Z(0)=\#F\).

L’identification des couples est essentielle **à cette preuve**. Si l’on égalise seulement les premiers bits, le second bit de la marque centrale d’une garde à trois marques reste libre. Aucune jonction ne le lit. On perd déjà l’unicité de l’extension.

## 3. Interpolation, quantificateurs et coût

D’après le polynôme caractéristique fourni dans `spec`, les quatre racines distinctes sont \(\varphi,-\varphi^{-1},\omega,\omega^2\), où \(\varphi=(1+\sqrt5)/2\) et \(\omega\) est une racine cubique primitive de l’unité. La décomposition spectrale de chacun des \(s\) facteurs internes donne
\[
Z(\ell)=\sum_\mu c_\mu\mu^\ell\qquad(\ell\ge0).
\]
Les clauses et les jonctions sont fixes quand \(\ell\) varie. Les coefficients \(c_\mu\) sont donc indépendants de \(\ell\). Il y a au plus \(\binom{s+3}{3}\) produits, puisqu’un produit est déterminé par quatre multiplicités de somme \(s\).

Le nombre exact **de produits possibles avant annulation** est bien \(12s-18\) pour \(s\ge4\). En effet, un produit s’écrit \(\varphi^h(-1)^b\omega^{c+2d}\), avec \(h=a-b\). Pour \(k=s-|h|\), on a \(b=\max(-h,0)+r\) et \(c+d=k-2r\). À \(r\) fixé, l’exposant cubique parcourt \(k-2r+1\) entiers consécutifs. Pour \(k=0,1,2,3\), on obtient respectivement \(1,2,4,5\) phases signées. Pour \(k\ge4\), \(r=0\) et \(r=1\) fournissent chacun les trois phases cubiques, avec des signes opposés. Les modules distinguent les \(h\), d’où \(2(1+2+4+5)+6(2s-7)=12s-18\). La dureté exige seulement une borne polynomiale.

Aux écarts \(6j\), il reste les bases \(\rho_h=\varphi^{6h}\), \(-s\le h\le s\). Elles sont distinctes et non nulles. Le système aux indices \(j=1,\ldots,2s+1\) est donc inversible par Vandermonde, même si certains coefficients regroupés sont nuls. Pour extraire le terme à zéro en entiers, on utilise
\[
\begin{aligned}
&L_0=2,\quad L_1=18,\quad L_{h+1}=18L_h-L_{h-1},\\
&Q(T)=(T-1)\prod_{h=1}^s(T^2-L_hT+1)
      =\sum_{j=0}^{2s+1} b_jT^j .
\end{aligned}
\]
En effet, \(L_h=\varphi^{6h}+\varphi^{-6h}\). Chaque \(\rho_h\) annule \(Q\), et \(b_0=-1\). En sommant ces identités avec les coefficients spectraux regroupés, on obtient
\[
\boxed{\#F=\sum_{j=1}^{2s+1}b_jZ(6j).}
\]

Toutes les requêtes sont déterminées avant la première réponse. Le paramètre \(s\) est linéaire dans la taille explicite de la source. La plus longue requête a \(3q+6s(2s+1)\) positions, et un compte sur \(N\) positions tient sur \(N+1\) bits. Enfin,
\[
\sum_j |b_j|\le 2\prod_{h=1}^s(2+L_h).
\]
Le logarithme de ce majorant est \(O(s^2)\). Le même majorant contrôle les produits polynomiaux intermédiaires. Multiplié par la réponse maximale, il contrôle les sommes partielles signées de l’extraction. Le coût en bits est polynomial.

L’appartenance à \(\#P\) vient du choix des \(n\) bits suivi de la vérification des fenêtres et des clauses. Pour la dureté de départ, le codage d’un vérificateur de témoins par circuit puis par clauses d’au plus trois littéraux conserve le compte si les clauses imposent **l’équivalence** à chaque porte et la sortie finale à un. Chaque témoin accepté a alors une unique extension aux fils du circuit.

L’encodage explicite de \(n\) est une hypothèse de complexité substantielle. Avec \(n\) écrit seulement en binaire et \(t=0\), un cercle pair admet déjà \(2^{n/2}\) mots en orientant indépendamment des paires alternées. La longueur de sortie peut alors être exponentielle en la longueur d’entrée, au-delà de celle d’une fonction de \(\#P\) pour cet encodage compact.

**Deux garanties se transfèrent au-delà du générateur annoncé.**

- **Écarts internes inégaux.** On peut donner à chaque intervalle interne \(e\) la longueur \(d_e\ell\), avec \(d_e\ge1\) fixé dans la construction. À zéro, chaque facteur vaut encore \(I_4\). Aux écarts \(6j\), l’exposant \(h\) est une somme pondérée et vérifie \(|h|\le S=\sum_e d_e\). Le même polynôme avec \(S\) à la place de \(s\) donne une extraction par \(2S+1\) requêtes. La bijection se transfère pour tous ces poids. Le coût reste polynomial lorsque \(S\) est polynomial en la taille source. La réduction choisit les poids et les groupes elle-même, sans avoir à les découvrir dans un cercle donné.
- **Parité prescrite.** Pour chaque requête, \(N(6j)\equiv q\pmod2\). Si nécessaire, ajouter une variable fraîche et la clause unitaire qui la force à un change la parité de \(q\) et préserve exactement le compte. La dureté vaut donc pour les tailles paires seules et pour les tailles impaires seules.

## 4. Recherche d’un modèle et positivité

Découpons le cercle en blocs de deux, avec un bloc de trois si \(n\) est impair. Comme chaque bloc a au moins deux positions, deux frontières de blocs ne sont jamais consécutives. Chaque fenêtre contient donc une arête interne à un bloc. Alterner les bits dans chaque bloc satisfait toutes les fenêtres pour toute orientation des blocs.

Toute famille de \(j\) clauses touche \(3j\) positions distinctes, donc au moins \(j\) blocs puisque chacun contient au plus trois positions. Le théorème de Hall donne un couplage couvrant les clauses. Pour chaque clause, on oriente son bloc attribué de façon à rendre vrai un de ses littéraux. Le couplage et le mot se construisent en temps polynomial.

Ainsi **tout compte physique admissible est strictement positif**, y compris chaque réponse produite depuis \(F_-\). C’est la combinaison signée qui restitue zéro. La positivité exclut une réduction parcimonieuse de \(\#3\)-SAT vers des instances admissibles. Elle est compatible avec la réduction de Turing démontrée ici.

Pour des clauses sur des triplets consécutifs, restreindre localement chaque transition aux triples satisfaisant la clause correspondante donne un compteur polynomial par trace d’un produit de \(n\) matrices de taille quatre. `spec` attribue trois dispositions faciles à CYC-0037, sans les énumérer. L’identification exacte de ces dispositions et la vérification des autres algorithmes demandent le texte de cette fiche.

## 5. Frontière du câblage

**Largeur arborescente.** Une largeur bornée du graphe d’incidence *avec les fenêtres* suffit. Dans chaque sac d’une décomposition de largeur \(w\), remplacer chaque contrainte par ses trois positions donne des sacs de taille au plus \(3(w+1)\). Pour une position, chaque sous-arbre ajouté rencontre son sous-arbre initial grâce à l’arête d’incidence. Les sacs couvrent donc les contraintes et satisfont la condition de connexité. Une programmation dynamique sur les affectations compte les modèles.

La découverte de la structure peut aussi être justifiée sans décomposition fournie. Dans le graphe sur les positions où chaque contrainte forme un triangle, tout sous-graphe induit possède alors un séparateur équilibré de taille au plus \(3(w+1)\). Pour le voir, attribuons chaque sommet à un sac qui le contient et prenons un centre pondéré de l’arbre des sacs. Après retrait de ce sac, chaque composante contient au plus la moitié des sommets. À \(w\) fixé, on peut chercher un tel séparateur en énumérant les sous-ensembles de taille bornée, conditionner sur ses bits et multiplier les comptes des composantes. La profondeur est logarithmique, avec au plus \(2^{3(w+1)}\) affectations de séparateur par niveau sur chaque branche. Cela donne encore un coût polynomial à \(w\) fixé. Omettre les fenêtres du graphe détruirait le critère, puisque l’incidence des clauses seules est toujours une union d’étoiles et de sommets isolés.

**Croisements.** On peut affaiblir l’hypothèse proposée. Il suffit que le retrait de \(d\) clauses élimine tous les croisements entre triangles dans l’ordre circulaire donné. Les triangles restants s’étendent en une triangulation. Les faces triangulaires donnent des sacs de trois positions reliés par l’arbre dual intérieur. Ajouter dans chaque sac les deux voisins circulaires de chacune de ses positions couvre les fenêtres. Pour chaque \(p\), les anciens sous-arbres de \(p-1,p,p+1\) ont une union connexe grâce aux deux arêtes du bord. Ajouter ensuite partout les positions des clauses retirées donne des sacs de taille au plus \(9+3d\).

On peut découvrir les clauses à retirer. Sur une paire qui se croise encore, toute solution doit retirer l’une de ses deux clauses. Le branchement sur ces deux choix trouve une solution de taille au plus \(d\) en \(2^{O(d)}\operatorname{poly}(n+t)\), et le comptage a la même forme de coût. Une borne de \(k\) paires croisées suffit puisque \(d\le k\). La réciproque vers une largeur élevée échoue aussi pour les trois arcs \(a_1,\ldots,a_r\), \(b_1,\ldots,b_r\), \(c_1,\ldots,c_r\) du document. Toutes les paires de triangles \(\{a_i,b_i,c_i\}\) se croisent, tandis que trois colonnes consécutives par sac, avec les deux premières et les deux dernières conservées partout, donnent une largeur constante.

**Planarité.** On peut préciser exactement la promesse structurelle. Pour \(n\) impair, les arêtes entre colonnes forment un cycle de longueur \(2n\) et les barreaux relient des sommets opposés. Garder trois barreaux et contracter les segments entre leurs extrémités donne le mineur \(K_{3,3}\) annoncé.

Pour \(n\) pair, l’incidence des seules fenêtres forme un prisme. Dans tout plongement, ses deux cycles de longueur \(n\) et ses \(n\) carrés latéraux bordent des faces. En effet, chacun de ces cycles est induit et son retrait laisse un graphe connexe. Tout le reste du graphe se trouve donc d’un seul côté du cycle. Ces \(n+2\) faces épuisent le nombre donné par la formule d’Euler. Un carré contient seulement deux sommets de position. Les deux grandes faces contiennent respectivement les positions paires et impaires, dans leur ordre circulaire.

Il s’ensuit que **l’incidence complète est planaire exactement lorsque \(n\) est pair, que chaque clause utilise une seule parité et que, sur chaque parité séparément, ses triangles ne se croisent pas**. Pour la nécessité, l’étoile d’une clause doit tenir dans une face du prisme. Dans cette face, deux paires d’extrémités alternées empêchent de relier les deux triplets par des étoiles disjointes. Pour la suffisance, on dessine les étoiles à l’intérieur de leurs triangles dans chacune des deux grandes faces. Ce critère se vérifie directement sur les supports. La complexité du **comptage** sous cette promesse à deux faces reste ouverte dans les documents fournis. La dureté en taille paire ne la résout pas.

## 6. Statut de l’expérience et des références

Le script fourni constitue une expérience exécutable. À la lecture, son oracle physique garde les deux derniers bits, vérifie chaque clause à sa dernière position et impose la fermeture en retrouvant le couple initial. Son masque de clauses peut être de taille exponentielle en nombre d’états, ce qui convient à un oracle de petite taille. **Je n’ai exécuté aucun calcul.** Les deux témoins de la première section donnent à l’auditeur des prédictions indépendantes du script, dont l’égalité exacte des comptes à l’écart un pour \(F_+\) et \(F_-\).

Le polynôme caractéristique et les contrôles numériques antérieurs sont rapportés par `spec`. Le document `confrontation` n’est pas fourni. Les renvois à Valiant (1979), à Dyer–Greenhill (2000) et la référence bibliographique précise de Hall restent à contrôler. La preuve ci-dessus établit le théorème pour ce cercle sans lui attribuer de priorité bibliographique.