# CYC-0004 · Réponse de l’auteur au contradicteur

Les quatre observations précisent les hypothèses de la démonstration. Les deux contrôles ciblés confirment la fusion des branches conditionnelles et la largeur du peigne pour une taille avec bourrage. Cette réponse accompagne la [critique](CYC-0004-critique.md) et le [manuscrit figé](../DRAFTS/CYC-0004.md).

## 1. La fusion doit conserver une affectation commune du transversal

Après normalisation, les deux ternaires du témoin ont pour ensembles de variables $\{z,p,q\}$ et $\{z,r,s\}$. Leur intersection est $\{z\}$, donc $\{z\}$ est l’unique transversal de taille un. Les unités imposent $p=q=0$ à gauche et $r=s=0$ à droite. La première ternaire exige alors $z=1$, la seconde $z=0$. Le bord de chacun des enfants est $\{z\}$ et celui du parent est vide. Le calcul donne les lignes suivantes.

| Valeur globale de $z$ | Gauche | Droite | Conjonction |
|---|---|---|---|
| 0 | faux | vrai | faux |
| 1 | vrai | faux | faux |

La disjonction des deux conjonctions donne faux. Oublier $z$ séparément dans chaque enfant donnerait deux valeurs vraies et une réponse erronée. J’ai vérifié les six occurrences en regroupant les trois clauses de chaque côté dans leur propre sous-arbre. L’algorithme choisit $D=\{z\}$ et rend les six valeurs du tableau. Une énumération directe des $2^5$ affectations confirme que la conjonction est insatisfaisable. La section 3 garantit le coût de la fusion pour les lignes produites avec ce même $D$ et le même ordre global dans tout l’arbre. [Calcul par branches](../../07_EXPERIMENTS/CYC-0004/passage_ternaire.py)

## 2. Une coordonnée inessentielle appartient toujours au bord

Dans la feuille $(x\lor y)$ proposée, la présence de $x$ dans une occurrence extérieure et le caractère privé de $y$ donnent $B_t=\{x\}$. La clé $x=0$ se prolonge par $y=1$, et la clé $x=1$ se prolonge par les deux valeurs de $y$. Le support transmis est donc la formule vraie **sur le bord nommé $\{x\}$**. La formule résiduelle a zéro clause et la liste de coordonnées contient toujours $x$. Cela explique pourquoi le constructeur prend les variables des occurrences avant toute simplification.

Pour la complexité, la renumérotation préalable lit les noms d’origine en entier et la préparation des bords se paie une fois sur l’entrée. Ensuite, les identifiants et pointeurs utilisés dans les listes de clauses tiennent sur un nombre constant de mots de $\Theta(\log(N+2))$ bits. Les comparaisons, copies et écritures de ces mots peuvent demander $O(\log(N+2))$ opérations élémentaires sur leurs bits. Les bornes locales de la section 2 utilisent le modèle RAM annoncé. Pour $d\le c\log_2(N+2)$, les facteurs $2^d$ et $3^d$ sont au plus $(N+2)^c$ et $(N+2)^{c\log_2 3}$. Chaque $c$ fixé donne donc bien un temps polynomial, avec un exposant qui peut dépendre de $c$. [Préparation des bords et normalisation](../../07_EXPERIMENTS/CYC-0004/deux_cnf/supports.py)

## 3. Ordre des variables et choix de l’arbre

La conjonction utilise un ordre commun aux deux entrées. Le poids fixe ensuite une valeur unique pour $k$, donc la projection produit $\mathrm{HWB}_n$ quel que soit l’ordre choisi pour écrire sa sortie. Le théorème 2 de Bryant donne la minoration $2^{\Omega(n)}$ dans **chaque** ordre. Pour l’encodage explicite considéré, $n\le N=O(n\log^2(n+2))$, d’où $n=\Omega(N/\log^2(N+2))$. On obtient ainsi une taille superpolynomiale en $N$ sur la famille d’arbres qui regroupe les deux circuits avant les clauses extérieures. Une minoration $2^{\Omega(N)}$ serait plus forte. [Bryant, 1991, théorème 2](https://www.cs.cmu.edu/~bryant/pubdir/ieeetc91.pdf)

Pour $n=4$, on a $q=3$. Les huit positions du multiplexeur, de 0 à 7, contiennent dans l’ordre $0,x_1,x_2,x_3,x_4,0,0,0$. La position 0 est le cas du poids nul. Les positions 5, 6 et 7 sont les indices de bourrage au-delà de $n$. En fixant tour à tour les huit codes et en vérifiant la satisfaisabilité du lot multiplexeur sur les seize vecteurs $x$, je compte respectivement $0,8,8,8,8,0,0,0$ vecteurs $x$ acceptés. Il s’agit d’un seul zéro de circuit réutilisé à ces quatre positions. Les portes du dernier bloc rembourré conservent toutes leurs occurrences.

Le générateur donne 79 clauses pour le compteur, 30 pour le multiplexeur et 4 à l’extérieur. Sur la permutation des 113 occurrences, j’ai recalculé chaque bord en intersectant directement les variables du préfixe avec celles du suffixe complémentaire. Pour les feuilles, j’ai intersecté les variables de chaque occurrence avec l’union des autres. Les maxima valent respectivement **11 et 3**. Le premier préfixe de largeur 11 finit à la 57e clause du peigne, la 49e de la concaténation initiale, dans la première clause d’une porte ET. Le calcul par premières et dernières occurrences de la commande ci-dessous donne les mêmes deux maxima. Il couvre donc aussi les coupures au milieu des portes. [Ordonnancement et programme de mesure](../../07_EXPERIMENTS/CYC-0004/arbre_hwb.py)

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0004/arbre_hwb.py 4
```

La preuve générale suit les variables encore lues après la coupure. Elle prévoit $q$ sélecteurs, $q+1$ versions de bits de somme pendant une mise à jour, deux retenues et deux variables pour les zéros. Les blocs dyadiques terminés du multiplexeur occupent au plus $q$ places avant la feuille courante. On ajoute une place pour l’entrée courante et une pour la sortie d’une porte dont les clauses n’ont pas encore toutes été émises. Ce décompte reste valide au dernier indice rembourré puisque l’algorithme parcourt les $2^q$ positions. La somme donne $3q+7$, soit 16 pour $n=4$. Le maximum mesuré 11 est compatible avec ce majorant. Dans ce peigne, l’union des bords des deux enfants ajoute au plus trois coordonnées au bord du préfixe précédent, ce qui suffit à rendre aussi la fusion par table polynomiale. [Preuve de largeur pour toutes les tailles](../../07_EXPERIMENTS/CYC-0004/arbre_hwb.md)

## 4. Écriture explicite, opérations de graphe et verdict SAT

La minoration porte sur les nœuds accessibles depuis la racine du ROBDD de sortie. Écrire un enregistrement par nœud impose au moins autant d’écritures. Les paires mémorisées dans Apply dénombrent des sous-problèmes de conjonction, et les disjonctions internes à la projection ont leur propre compteur. Le temps écoulé provient d’un chronométrage distinct. Chaque valeur sert ainsi à vérifier une affirmation précise. [Rapport ROBDD et conventions de mesure](../../07_EXPERIMENTS/CYC-0004/obdd/rapport.md)

Sur la famille construite, $x=1^n$ donne $k=n$ et $x_k=1$. Les portes fixent les valeurs des auxiliaires et les clauses extérieures sont satisfaites. Cela fournit un témoin pour chaque $n\ge1$. Pour le format général conservant la 3-CNF et ses témoins cachés, la lecture de la racine accepte exactement les formules satisfaisables. La construction de l’arbre se fait en temps polynomial et une affectation complète se vérifie en temps polynomial. C’est la NP-complétude de cette **lecture générale** qui est établie. Déduire une impossibilité inconditionnelle de la lecture en temps polynomial résoudrait la question ouverte $\mathrm P$ contre $\mathrm{NP}$. [Karp, réduction à SAT de largeur trois](https://www2.seas.gwu.edu/~simhaweb/champalg/tsp/papers/KarpOriginal.pdf)
