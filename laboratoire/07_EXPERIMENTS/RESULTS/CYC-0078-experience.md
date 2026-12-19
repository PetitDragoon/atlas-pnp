# CYC-0078 · Expérience : polymorphismes de (R, NAE₄) et lemmes de la démonstration, exécutés

Scripts : `laboratoire/07_EXPERIMENTS/promesses/r_nae4.py` (calculateur, écrit avant la démonstration) et `laboratoire/07_EXPERIMENTS/CYC-0078/lemmes.py` (contrôles des lemmes, écrit après lecture de la démonstration). Sorties : `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0078-polymorphismes.txt` et `CYC-0078-lemmes.txt`. Exécutés par la direction le 29 novembre 2026, Python 3 sans dépendance, environ 4 et 9 minutes. Le script de la section 6 de la démonstration n’a pas été exécuté tel quel ; les mêmes faits sont obtenus ici par un code distinct.

## Relecture de la preuve de H par la direction

La direction a relu la preuve du lemme H ligne à ligne. Chaque quadruplet invoqué est admissible : (∅, ∅, Z, X) quand Z ∪ X = U ; (A₁, A₂, U∖A, ∅) ; (A, B, W, W) ; (A∖X, B∖X, W, X). Chaque valeur annoncée découle de la minimalité de A et de B. Aucune lacune relevée. Cette relecture ne remplace ni la critique ni l’audit.

## Énumération

| Fait | Résultat |
|---|---|
| Polymorphismes normalisés, arités 1 à 5 | 1, 3, 15, 158, 6 891 |
| Solveur contre énumération, arités 4 et 5 | 158 et 6 891 solutions, toutes valides |
| Symétrie dans deux blocs (m, m+1) | oui pour m = 1, 2, 4 ; non pour m = 3 |
| d ∨ (c ∧ parité de r variables), r de 1 à 4 | polymorphisme ; r + 2 arguments essentiels |
| h = [a + b + c > t] | polymorphisme, aucune coordonnée dominante |
| « Au moins deux parmi cinq » | polymorphisme ; « parmi six » ne l’est pas |

## Recherche de contre-exemples par arité

« Aucun » signifie que la propriété vaut pour tous les polymorphismes normalisés de cette arité (recherche complète par le solveur).

| Propriété | Arités 4 à 8 | Arité 9 |
|---|---|---|
| H : deux uns (ou un seul) forcent 1 | aucun contre-exemple | aucun |
| Une coordonnée dominante | contre-exemple dès l’arité 4 | non testé |
| Un 1, ou un 1 et un 0, force 1 | contre-exemple dès l’arité 5 | non testé |
| Deux zéros forcent 0 | contre-exemple dès l’arité 4 | non testé |
| Affectation fixante de taille au plus 2 | aucun contre-exemple | non testé |
| Au plus trois singletons vrais | aucun contre-exemple | aucun |

## Lemmes de la démonstration, arités 1 à 5, tous les polymorphismes normalisés

| Lemme | Résultat |
|---|---|
| H | 7 068 sur 7 068 |
| Toute paire transversale à deux supports vrais minimaux disjoints force 1 | 7 068 sur 7 068 |
| Jamais trois ensembles forçants deux à deux disjoints, toutes tailles | 7 068 sur 7 068 |
| I(f) non vide, de taille au plus 4, rencontrant tout ensemble forçant de taille au plus 2 | 7 068 sur 7 068 |
| π(I(f)) rencontre I(f^π), le mineur étant un polymorphisme normalisé | 287 695 sur 287 695 |
| Sans singleton vrai, arités 5, 6, 7 : toujours « au moins deux parmi cinq coordonnées » | 1, 6 et 21 fonctions, toutes conformes |

Pour les mineurs : toutes les applications surjectives [n] → [m] aux arités 1 à 4 ; quarante applications tirées au hasard par polymorphisme à l’arité 5 (graine fixée). Les applications non surjectives ne sont pas testées.

## Instance à sept variables

Un quadruplet par partie de taille quatre : toute affectation rend un quadruplet monochrome (vérifié sur les 128 affectations). Les poids (2, 2, 1, 1, 1)/7 donnent la marginale 2/7 à chaque position ; les poids entiers (0, 0, 1, 1, −1), de somme 1, donnent la marginale 0. Les deux relaxations acceptent cette instance NON.

## Ce qui n’est pas exécuté

- La réduction depuis Label Cover : aucune instance construite. Sa correction repose sur la preuve et sur le contrôle des mineurs ci-dessus.
- L’énoncé externe G (dureté de Label Cover à écart (1, 1/32), alphabets bornés, projections) : non relu dans une source.
- H au-delà de l’arité 9 : seule la preuve le couvre.
- L’algorithme paramétré de l’annexe : non programmé.

## Annexe · Exploration algorithmique indépendante

Session GPT-6.2 Astra distincte, qui n’a reçu que l’énoncé du cycle, avec la consigne de chercher un algorithme sans supposer la dureté. Texte reproduit tel quel.

# CYC-0078 · Exploration algorithmique indépendante

J’obtiens un algorithme polynomial lorsque les paires formées par les deux dernières positions admettent une couverture de taille logarithmique. Il construit une coloration NAE sur tout OUI de ce domaine. Le choix des positions à conserver reste l’obstacle dans le cas général.

## Réécriture et élimination

Sur les bits, \(R(a,b,c,d)\) équivaut à \(a+b+(c\lor d)=1\), avec addition entière. Ainsi \((x,x,y,z)\) impose \(x=0\) et \(y\lor z=1\). En particulier, \((x,x,y,y)\) fixe aussi \(y=1\). Deux contraintes \((a,b,u,u)\) et \((a,b,v,v)\) imposent \(u=v=1-a-b\).

On peut identifier les variables ainsi prouvées égales, en conservant les contraintes sur le quotient. Tout témoin fort passe au quotient et toute coloration NAE du quotient se relève. Des constantes contradictoires autorisent le rejet. Par exemple, \((x,x,y,y)\) et \((y,y,x,x)\) imposent des valeurs contradictoires pour \(x\), tandis que \(x=0,y=1\) satisfait NAE. Cette instance est hors promesse.

On peut aussi retirer une contrainte contenant une variable absente de toutes les autres contraintes et distincte d’au moins une autre variable du quadruplet. Au retour, en ordre inverse, on lui donne la couleur opposée à celle de cette autre variable. Cette élimination préserve la possibilité de colorier et conserve tout OUI dans l’instance réduite. Un quadruplet \((x,x,x,x)\) autorise le rejet immédiat.

## Relaxations linéaire et affine

Prenons sept variables et, pour chaque partie de taille quatre, son quadruplet en ordre croissant. Toute coloration donne la même couleur à au moins quatre variables. L’instance est donc NON.

Notons \(e_i\) les quatre mots unitaires. Sur chaque contrainte, les poids locaux \((2,2,1,1,1)/7\) sur \((e_1,e_2,e_3,e_4,0011)\) donnent partout la même marginale \(2/7\). La relaxation linéaire de base accepte. La relaxation affine entière accepte également. Les coefficients signés \((0,0,1,1,-1)\) ont somme un et donnent le vecteur nul sur chaque quadruplet. Ce témoin vaut aussi sur tout corps après passage des coefficients dans ce corps. Enfin, restreindre la relaxation affine au support positif de la solution linéaire conserve les cinq mots. Cette combinaison accepte donc le même NON.

## Choisir un triplet, puis arrondir

Dans tout témoin fort \(\sigma\), on peut choisir \(s\in\{c,d\}\) de valeur maximale sur chaque quadruplet. Le triplet \((a,b,s)\) contient alors exactement un vrai. Par conséquent, \(x_v=3\sigma(v)-1\) satisfait simultanément les équations homogènes
\[
x_a+x_b+x_s=0.
\]

**Pour un choix fixé**, calculons par élimination de Gauss une base rationnelle du noyau de ces équations. Soit \(B_v\) le vecteur des valeurs en \(v\) des éléments de base. Acceptons ce choix si chaque triplet contient un \(B_v\ne0\). Colorions chaque variable selon le signe de la première coordonnée non nulle de \(B_v\), et arbitrairement si \(B_v=0\). Dans chaque triplet, les trois vecteurs ont somme nulle. À la première coordonnée où l’un est non nul, un terme est positif et un autre négatif. Le quadruplet est donc NAE, répétitions comprises. Pour le choix issu de \(\sigma\), tous les \(B_v\) sont non nuls puisque \(3\sigma(v)-1\ne0\).

Fixer partout la troisième ou partout la quatrième position peut échouer. Sur \(\{1,2,3,4,t\}\), pour chaque \(i<j<k\le4\), prenons \((i,j,k,t)\) et \((i,j,t,k)\). Mettre \(t=1\) et les quatre autres variables à zéro satisfait \(R\). Chacun des deux choix uniformes impose les quatre sommes de triplets sur \(\{1,2,3,4\}\). Par soustraction, les quatre inconnues sont égales, puis nulles. Le test rejette chacun de ces choix.

**Recherche paramétrée.** Dans chaque composante connexe de l’instance réduite, formons le graphe des paires \(\{c,d\}\) avec \(c\ne d\). Pour une couverture de sommets \(C\), essayons les \(2^{|C|}\) affectations de \(C\). Sur chaque arête, prenons une extrémité couverte déterminée à l’avance. Si sa valeur supposée est un, sélectionnons-la, sinon sélectionnons l’autre. Pour \(c=d\), prenons \(c\). La branche correspondant à \(\sigma|_C\) sélectionne toujours un maximum. Tout OUI a donc une branche acceptée dans chaque composante. Sur un NON, accepter partout fournirait, par réunion et relèvement, une coloration interdite.

## Propriété uniforme des polymorphismes

Après normalisation de la sortie, **tout mineur ternaire** \(m\) obtenu en identifiant les arguments d’un polymorphisme d’arité quelconque vérifie \(p_i\le m\le p_i\lor p_j\) pour deux projections distinctes. L’identification préserve la propriété par duplication des lignes.

En notation ensembliste, les trois singletons prennent les deux couleurs, car les lignes \(e_1,e_2,0011\) donnent comme colonnes les trois singletons, le dernier répété. Deux ensembles de valeur zéro ne peuvent couvrir \([3]\), car ils formeraient avec deux premières colonnes vides un quadruplet monochrome. Si une paire vaut zéro, son indice manquant \(i\) n’appartient donc à aucun ensemble de valeur zéro. Sinon, tout singleton de valeur un donne aussi \(p_i\le m\). Enfin, omettre un singleton de valeur zéro donne la majoration par \(p_i\lor p_j\).

Réciproquement, cet encadrement suffit à toute arité. La ligne \(i\) garantit un un, et deux lignes de \(R\) ne couvrent jamais les quatre positions. Cela traite \(d\lor(c\land g)\), même pour \(g\) parité. La négation d’une projection se normalise en projection.

L’encadrement lui-même ne s’étend pas à toute fonction de cinq arguments. Le seuil « au moins deux sur cinq » ne majore aucune projection, mais préserve la promesse. Quatre sorties nulles totaliseraient au plus quatre uns sur cinq lignes. Quatre sorties positives exigeraient au moins six lignes dans les trois ensembles disjoints \(S_1,S_2,S_3\cup S_4\). Pour \(h=[a+b+c>t]\), quatre sorties nulles exigeraient que la ligne \(t\) couvre en multiplicité au moins trois uns. Quatre sorties positives exigeraient que les trois premières lignes couvrent tout, donc soient \(e_1,e_2,0011\) à permutation près. Chaque colonne aurait alors somme un avant \(t\), et un bit vrai de \(t\) empêcherait la stricte inégalité.

## Portée et obstacle

Un solveur pour une extension \(R'\supseteq R\) traiterait aussi \(R\), par inclusion des OUI et identité des NON. La réciproque ne découle pas de cette inclusion. Permuter les positions se défait sur les quadruplets. Complémenter tous les bits se défait sur le témoin et préserve NAE.

Le meilleur temps démontré est \(2^\tau\operatorname{poly}(N)\), où \(N\) est la taille d’entrée et \(\tau\) la plus grande taille de couverture **minimum** parmi les graphes construits. On trouve chaque minimum dans cette borne par budgets croissants, en branchant sur les deux extrémités d’une arête découverte. La garantie est polynomiale pour \(\tau=O(\log N)\). Sur tout OUI, l’existence de sélections permettant l’arrondi est démontrée. Il manque une méthode polynomiale pour en trouver une lorsque \(\tau\) est grand.