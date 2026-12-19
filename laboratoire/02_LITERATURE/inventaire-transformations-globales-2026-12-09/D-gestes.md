# Inventaire D · Les gestes des grandes résolutions, appliqués à P contre NP

Statut — Remise de l'agent D (phase 1 de l'inventaire des transformations globales), 9 décembre 2026. Travail sans web, à partir des fiches de résolution du carnet. Rien n'est audité ni inscrit au registre. Tout ce qui n'est pas lu dans une fiche est marqué `[Inférence]` (raisonnement de l'agent) ou `[de mémoire]` (connaissance du modèle, à vérifier par l'agent E).  
Relevé — 2026-12-09  
Mots-clés — geste de transformation, Alpöge et Claude, Stepanov, Perelman, Furstenberg, Deligne, Laumon, Kedlaya, Tate, Lovász, Navier–Stokes, δ-anneaux, dérivation arithmétique de Buium, tube 2-adique du cube, opérateurs de Dunkl, algèbre de Cherednik rationnelle, géométrie de complexité de Nielsen, flot de Ricci homogène, mesure de Loeb, structure de Furstenberg–Zimmer, méthode des corps finis, arrangements de sous-espaces, zéros et interpolation de Barvinok, échelle de régularité des oracles  
Concepts — transfert, barriere, borne, modele

## Questions et réponses

**Que veut dire « copier le geste, pas l'outil » pour P contre NP ?** On retire d'une grande preuve son vocabulaire et l'on garde sa manœuvre. Pour Riemann, la manœuvre est la suivante : on prend une preuve qui marche dans un monde modèle et l'on repère l'unique ressource qui manque dans le monde visé. On la fabrique ailleurs, une unité par maillon d'une chaîne, et la longueur de la chaîne doit retrouver le paramètre du modèle. On applique ensuite cette manœuvre à P contre NP, avec un dictionnaire précis. S'il n'y a pas de dictionnaire, on le dit : c'est une métaphore.

**Quelles transformations semblent n'avoir jamais été évoquées ?** Quatre, d'après la mémoire de l'agent et le carnet, en attendant la vérification de l'agent E. (1) Le cube booléen est exactement le lieu où s'annule la dérivation arithmétique de Buium δ₂(x) = (x − x²)/2 dans les entiers 2-adiques. L'ordre d'annulation, qui n'existe pas dans l'algèbre des fonctions sur le cube, devient alors une divisibilité par 2 (D1). (2) Une famille d'opérateurs de Dunkl relie la dérivée formelle et la dérivée booléenne ; c'est une déformation plate, celle des algèbres de Cherednik (D3). (3) On ferait évoluer par le flot de Ricci la métrique de complexité de Nielsen (D4). (4) Une correspondance de Furstenberg par mesure de Loeb, relative au facteur engendré par les petits circuits (D6). S'y ajoutent deux reformulations peut-être neuves sous cette forme : le polynôme χ_φ(q), dont la valeur en 2 compte les solutions et la valeur en 1 donne une caractéristique d'Euler (D7), et l'échelle de régularité de l'oracle, lue sur la force lisse de Navier–Stokes (D11).

**Qu'est-ce que l'exercice a appris, au-delà de la liste ?** Deux choses `[Inférence]`. Le geste de Riemann, appliqué au blocage de la partie multilinéaire, rouvre le relèvement que la grammaire jugeait impossible : l'obstacle I² = I disparaît si l'on remplace le corps des coefficients par ℤ₂. Mais la chaîne coûte un comptage à chaque maillon. Elle aboutit donc aux classes de comptage modulo 2^m, pas à NP. La plupart des autres gestes ont déjà leur version en complexité (méthode polynomiale, restrictions, structure contre hasard, spectre asymptotique, topologie des CSP à promesse). Là, ce qui manque est connu : le non-effondrement pour les circuits qui ne sont pas des arbres, la multiplicativité sous puissance tensorielle (fausse pour les circuits) et la densité de Zariski du cube (fausse).

## En mots simples

Les grandes preuves ne se ressemblent pas par leurs outils, mais par leurs manœuvres : déplacer le problème dans un monde où il se résout, faire évoluer un objet jusqu'à ce qu'il se simplifie, remplacer tous les cas finis par un seul objet idéal, compter des solutions comme des points fixes. Cette remise liste ces manœuvres, puis essaie chacune sur P contre NP en écrivant à chaque fois ce que deviennent l'instance, la solution et l'algorithme rapide. Quand une manœuvre est déjà connue en complexité, on le dit et l'on note où elle bute. Quand elle ne l'est pas, on écrit l'étape qui manque.

## Ce que le carnet savait déjà

Requêtes tapées (`mots_sens.py`, k = 10, index du 9 décembre présent) :

- « Quelle transformation reformule P contre NP en entier dans une autre branche des mathématiques ? » → bibliothèque transversale des méthodes, formes de P contre NP, panorama, cadrage T1 (structures pseudofinies), fiche 09, concept « Choisir le modèle de calcul », fiche 07, concept « Transporter un résultat », fiche 01, blocage « une borne qui tombe quand le système monte d'un cran ».
- « Un flot ou une évolution sur les fonctions booléennes dont les points fixes seraient les problèmes faciles » → famille 347, résolution de Poincaré, famille 328, quatre pistes de transformation (piste 4, changement de base holographique), résolution de la sensibilité, problèmes à promesse booléens. Aucune fiche ne propose un flot sur les fonctions booléennes ou sur les circuits.
- « Quelle étape de la preuve de VP différent de VNP ne passe pas aux circuits booléens ? » → blocage de la partie multilinéaire (rang 1), branche de rejeu, blocage « lire une séparation algébrique sur les bits », les deux preuves de VP ≠ VNP, fiche 12, cadrage C-496.
- « Imiter la multiplicité de Stepanov ou une chaîne de relèvements pour une borne inférieure de circuits » → résolutions de Riemann et de Stepanov, cercle et trio de règles, fiche 06, blocage de la partie multilinéaire (section « la multiplicité sans dérivée, examinée »), méthode de magnification.
- `rg` sur dix-neuf termes dans `fiches/` : « pseudofini » et « ultraproduit » ne sortent que dans le cadrage T1, le blocage du 6 décembre et des familles OpenAI ; « flot de Ricci » et « chirurgie » seulement dans la fiche de Poincaré, la bibliothèque transversale et des familles OpenAI ; « Buium », « Dunkl », « Cherednik », « Crapo », « Athanasiadis » et « Vassiliev » ne sortent nulle part, et aucun ne figure dans `memoire/bibliographie.csv`.

Fiches lues :

- **En entier** : résolution de Riemann par relèvements thêta itérés ; Stepanov–Bombieri ; Poincaré par le flot de Ricci avec chirurgie ; blocage de la partie multilinéaire.
- **Sans leurs sections Sources, Travaux antérieurs et « Ce que le carnet savait »** : Szemerédi par la récurrence multiple, Deligne (Weil I), Weil II par Fourier, thèse de Tate, Kneser par Borsuk–Ulam, VP ≠ VNP par la géométrie métrique, Navier–Stokes avec force lisse.
- **Par leurs lignes Transformation, Outil, Forme d'obstacle levé, Ce que l'outil ne donne pas et Rapport aux barrières** : les vingt autres fiches `*resolution-*`. Écart à la consigne : ces lignes ont été lues à la place des sections « Questions et réponses ».
- **Plan du navire** de la preuve Lean de Riemann : questions et réponses, § 2 par extraits, § 6 « Pour la grammaire des transformations » en entier.
- **Grammaire des transformations, version 2** : questions et réponses ; T7, T11, T26, T28, T33, T34 ; section « Les gestes face aux neuf blocages ».
- **Autres** : cadrage T1 (début) ; blocage « une borne qui tombe quand le système monte d'un cran » (T1 à T3) ; carte des transformations et des barrières (début) ; notes de la direction de l'inventaire.

Ce que le carnet savait :

- La **grammaire** (34 gestes) a déjà extrait les gestes des résolutions. Elle les a confrontés aux neuf blocages *locaux* du carnet, pas à P contre NP en entier.
- Le geste de Riemann a été essayé sur la partie multilinéaire et écarté sous sa forme naïve : dans l'algèbre des fonctions sur le cube, I² = I. La grammaire réclame un relèvement indépendant du représentant, et note qu'aucun lemme de ce genre n'existe.
- Le geste de Furstenberg est déjà au carnet sous la forme des structures pseudofinies de Krajíček (cadrage T1), et celui de Lovász sous la forme de la coloration des graphes de Mycielski (T3). Aucune fiche ne contient de flot sur des objets de complexité.
- Bilan : le carnet a les gestes et leur emploi local. Il n'a pas l'application de chaque geste à P contre NP en entier avec un dictionnaire, ce que cette remise ajoute.

## Le tableau des gestes

Chaque geste est écrit en une phrase sans le vocabulaire de son domaine. La source est la fiche du carnet, avec la section.

| Résolution | Geste abstrait | Source dans le carnet |
|---|---|---|
| Riemann (Alpöge et Claude, annonce) | Transplanter le squelette d'une preuve d'un monde modèle. Isoler la seule ressource locale qui manque dans le monde visé et la fabriquer dans un troisième monde, par une chaîne où chaque maillon en apporte une unité. Choisir la longueur de la chaîne pour retrouver le paramètre optimal du modèle (√q devient √X), puis conclure par une inégalité « taille contre divisibilité » (formule du produit). | fiche Riemann, « Ce qui a débloqué » et « Suite » ; plan du navire, § 6, gestes 1, 2, 4 |
| Riemann, gestes secondaires | Un objet auxiliaire bien plus gros que le problème ; une borne d'un seul côté suffit par positivité ; échanger l'ordre de deux constructions (seesaw) ; une torsion choisie premier par premier ; rendre l'objet fini et entier pour que la divisibilité ait un sens. | plan du navire, § 6, gestes 3, 6, 8, 9, 10 |
| Stepanov–Bombieri | Au lieu de raisonner sur un objet doublé, construire sur l'objet lui-même, en comptant les dimensions, une fonction qui s'annule à un ordre élevé en chaque point compté ; un budget global de pôles borne alors le compte. | fiche Stepanov, « Ce qui a débloqué » et étape 5 |
| Poincaré (Perelman) | Remplacer une classification statique par une évolution. Une quantité monotone interdit l'effondrement et donne la compacité ; les ruptures locales n'ont qu'une liste finie de modèles, qu'on excise par une chirurgie à effet connu ; une largeur monotone force l'extinction. | fiche Poincaré, « Comment la preuve marche », étapes 3 à 6 ; « Ce qui se transporte », dernier point |
| Szemerédi (Furstenberg) | Remplacer « pour toute taille finie, uniformément » par un seul objet limite muni d'une symétrie. Y prouver un énoncé qualitatif par une tour d'extensions, chacune structurée (on calcule) ou mélangeante (négligeable). | fiche Furstenberg, « Ce qui a débloqué », étapes 2 et 4 |
| Szemerédi quantitatif (Gowers) | Remplacer le test d'ordre un de l'écart au hasard par une hiérarchie de tests d'ordre supérieur ; un théorème inverse transforme l'échec d'un test en corrélation avec un objet structuré, d'où un incrément. | fiche Gowers, « Transformation » et « Outil » |
| Weil I (Deligne) | Réaliser les comptes comme traces d'un opérateur sur un espace linéaire ; faire varier l'objet dans une famille de symétrie maximale ; rendre tout positif par puissances tensorielles paires ; une perte fixe disparaît quand la puissance tend vers l'infini ; une dualité donne l'inégalité inverse. | fiche Deligne, « Comment la preuve marche », étapes 2 et 7 |
| Weil II (Laumon, Kedlaya) | Quand un outil n'existe pas dans le nouveau cadre, le remplacer par une transformation involutive définie algébriquement dans les deux cadres, qui préserve l'irréductibilité ; une autodualité fixe alors l'invariant (j + j = 2). | fiche Weil II, « Ce qui a débloqué », étape 5 |
| Thèse de Tate | Plonger l'objet global comme réseau discret et cocompact dans le produit de tous ses complétés locaux ; une seule formule de Poisson remplace toutes les fonctions spéciales ; la constante globale se coupe en facteurs locaux. | fiche Tate, « Ce qui a débloqué » et étape 6 |
| Kneser (Lovász) | Une solution bon marché donnerait une application équivariante d'un espace symétrique très connexe vers une petite sphère ; la topologie l'interdit ; la borne est invisible à toute relaxation fractionnaire. | fiche Kneser, « Ce qui a débloqué » ; « Ce qui se transporte », dernier point |
| VP ≠ VNP (Anthropic, OpenAI, annonces) | Changer une mesure qui plafonne en longueur dans un espace à courbure négative ou nulle, puis une dichotomie dont les deux branches gagnent : la rigidité force la taille, la contraction fait se simuler le petit calcul plus vite que lui-même. | fiche VP ≠ VNP, « Ce qui a débloqué » |
| Navier–Stokes avec force (OpenAI, annonce) | Choisir d'abord l'issue singulière voulue, déclarer que le défaut est la donnée permise, et faire de l'existence un problème d'annulation de la partie singulière du défaut par des corrections oscillantes nourries par le fond. | fiche Navier–Stokes, étape 1 et « Transformation » |
| ETH (trois fiches, annonces) | Déformer le problème par un paramètre pour qu'aux nœuds choisis il se découpe en morceaux indépendants, puis revenir au paramètre nul par interpolation. | fiches ETH, « Transformation » |
| Cap set, Kakeya | Un polynôme de petit degré s'annule sur l'ensemble ; la condition combinatoire devient le rang d'une matrice diagonale ou l'annulation de coefficients. | fiches cap set et Kakeya, « Transformation » |
| Sensibilité (Huang) | Signer une matrice d'adjacence pour que son carré soit scalaire ; l'entrelacement donne un sommet de grand degré dans tout gros sous-graphe. | fiche sensibilité, « Transformation » |
| IP = PSPACE ; MA_EXP ⊄ P/poly ; Williams | Prolonger en polynôme et évaluer hors du domaine ; effondrer sous hypothèse puis diagonaliser ; un algorithme un peu plus rapide contredit une hiérarchie. | fiches correspondantes, « Transformation » |
| Ben-Or ; clique monotone ; commutation ; Razborov–Smolensky ; largeur | Compter les composantes connexes en payant en variables ; approcher porte par porte dans un treillis simple ; compter les échecs par un codage ; approcher chaque porte par un polynôme de bas degré sur 𝔽_p ; minorer une quantité locale (la largeur). | fiches correspondantes, « Transformation » |
| Dichotomie des CSP | Remplacer chaque langage par l'algèbre de ses symétries ; la frontière devient l'existence d'une identité. | fiche CSP, « Transformation » |
| PCP (Dinur) | Une suite de réductions dont chacune double l'écart, à coût de taille linéaire. | fiche PCP, « Transformation » |
| Nombres premiers sans zéros | Une identité de convolution exacte, puis un argument d'extremum sur les densités limites, remplacent l'information analytique. | fiche Selberg–Erdős, « Transformation » |
| Codage d'index ; contraction pour 3-SAT | Lire une longueur de message comme un rang ; lire un algorithme comme un modèle de contraction de tenseurs. | fiches correspondantes, « Transformation » |

`[Inférence]` Un même geste revient d'une ligne à l'autre : la chaîne dont chaque maillon apporte une unité (Riemann, Dinur, ETH, et la compression itérée d'OpenAI pour VP ≠ VNP). C'est le geste T7 de la grammaire, qui n'a dans le corpus que des cas annoncés. Les transformations ci-dessous partent surtout des onze premières lignes, que la consigne désigne.

## Les transformations, geste par geste

Chaque entrée donne le dictionnaire (instance, témoin, calcul en temps polynomial, énoncé P ≠ NP), la branche d'arrivée et son théorème fort, l'étape manquante, le rapport aux trois barrières, l'évocation connue, et un premier test quand il existe. Rien n'est classé par chance de succès. L'ordre suit le tableau.

### D1 · Geste de Riemann : le cube comme lieu où s'annule la dérivation arithmétique δ₂

**Le monde modèle et l'étape qui manque.** Monde modèle : les circuits arithmétiques qui calculent un polynôme *formel*, où VP ≠ VNP est annoncé ([fiche](../../../fiches/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique.md)). Monde visé : les circuits booléens, justes seulement sur {0,1}ⁿ. D'après [le blocage](../../../fiches/2026-11-29-blocage-partie-multilineaire.md), la ressource qui manque est la lecture d'un représentant formel : un circuit booléen calcule la cible plus un élément de J = (x_i² − x_i). La grammaire a écarté la « multiplicité sans dérivée », parce que dans B = K[x]/J, produit de copies du corps K, tout idéal vérifie I² = I.

**L'observation qui change la donne** `[Inférence]`. Il ne faut plus prendre les coefficients dans un corps K, mais dans l'anneau ℤ₂ des entiers 2-adiques. La dérivation arithmétique de Buium pour p = 2, δ₂(x) = (x − x²)/2 `[de mémoire : Buium 2005 ; Joyal 1985 pour les δ-anneaux]`, est bien définie sur ℤ₂, car x(1 − x) est toujours pair. Ses zéros dans ℤ₂ sont exactement 0 et 1. Donc :

- le cube booléen {0,1}ⁿ est le lieu des **constantes arithmétiques**, c'est-à-dire des solutions de l'équation différentielle arithmétique δ₂x = 0 ;
- l'idéal qui ruine les bornes fonctionnelles s'écrit J = (2·δ₂(x_i)) ;
- tout point de ℤ₂ⁿ s'écrit b + 2y, avec b dans le cube et y dans ℤ₂ⁿ : le « tube » 2-adique du cube est ℤ₂ⁿ tout entier ;
- sur ce tube, x² − x = 2y(2y + 2b − 1) a une valuation 2-adique au moins 1. Un produit de k éléments de J est donc nul modulo 2^k. **L'ordre J-adique, invisible dans B, devient une divisibilité par 2.** C'est exactement le déplacement du geste de Riemann, où la multiplicité devient une divisibilité par des premiers (plan du navire, § 2).

Le niveau 0 (modulo 2) ne dépend que de la fonction : une fonction polynomiale modulo 2 ne voit que x modulo 2. Les niveaux suivants dépendent du circuit. C'est le test « x contre x² » de la grammaire : les deux circuits coïncident modulo 2 et diffèrent à l'ordre 1.

**La chaîne.** On ne cherche pas à rendre canonique la sortie du circuit. On calcule directement l'objet canonique A_m(f) = f_ml modulo 2^m, vu comme fonction sur ℤ₂ⁿ, où f_ml est le représentant multilinéaire de f.

- Avec m élévations au carré, x^(2^m) ≡ b modulo 2^(m+1) donne la partie booléenne b de x (représentant de Teichmüller).
- y = (x − b)/2 est une opération de type δ.
- Dans f_ml(b + 2y), un terme indexé par c ∈ {0,1}ⁿ porte un facteur pair par coordonnée où c diffère de b. Modulo 2^m, seuls comptent les c à distance de Hamming au plus m − 1 de b.
- Un circuit de taille s pour f donne donc un « δ-circuit » (opérations d'anneau sur ℤ₂ et division exacte par 2) de taille environ s·n^m pour A_m(f).

Chaque niveau de la chaîne gagne un ordre de divisibilité, comme chaque relèvement thêta chez Alpöge et Claude.

**Dictionnaire.**

- Instance : une CNF φ, ou l'entrée d'une fonction f de NP sur N bits.
- Témoin : un point de {0,1}^N, constante de δ₂.
- Calcul en temps polynomial : un circuit de taille poly(N), qui donne par la chaîne un δ-circuit de taille poly(N)·N^m pour A_m(f).
- Énoncé P ≠ NP visé : pour une fonction f de NP bien choisie et un m(N) bien choisi, tout δ-circuit qui calcule A_m(f) modulo 2^m sur ℤ₂^N a une taille supérieure à N^(m+ω(1)).

**Branche d'arrivée et théorème fort.** Géométrie différentielle arithmétique (espaces de δ-jets de Buium, ses théorèmes de finitude `[de mémoire]`) ; polynômes à valeurs entières et idéaux de polynômes nuls modulo p^m ; côté modèle, une version 2-adique de VP ≠ VNP.

**Étape manquante, avec le budget du modèle** `[Inférence]` :

1. *Une borne de type VP ≠ VNP pour les calculs « justes modulo 2^m sur ℤ₂^N ».* Les preuves annoncées travaillent sur un corps fini après réduction (fiche VP ≠ VNP, étape 5 d'Anthropic). Il faut une version sur ℤ/2^m.
2. *Le budget de degré.* Π_{i∈S}(x_i² − x_i) est nul modulo 2^{|S|} sur tout ℤ₂^N, et sa composante homogène de plus bas degré est ±x_S. Modulo 2^m, on peut donc modifier à volonté tout monôme multilinéaire de degré au moins m. La preuve modèle ne doit lire que des composantes de degré inférieur à m : la longueur de chaîne doit dépasser le degré lu, comme m ≈ √X devait retrouver p^μ ≈ √q.
3. *Le coût par maillon.* Le maillon d'ordre m somme f sur des boules de Hamming de rayon m : c'est un comptage. Pour m de l'ordre de N log N, A_m(f) en des points bien choisis (tous les x_i égaux à 3, par exemple) code des comptes pondérés de solutions, ce qui rendrait le calcul #P-difficile. La chaîne transporte donc une puissance de comptage modulo 2^m, pas une puissance NP. Si elle aboutissait, elle prouverait d'abord une borne contre les classes de comptage modulo 2^m (de type ⊕P ⊄ P/poly) à partir d'un VP ≠ VNP 2-adique. Pour atteindre NP, il manque un maillon de plus. L'isolement de Valiant et Vazirani va dans l'autre sens `[de mémoire]`. Alpöge et Claude ont rencontré la même tension, avec une chaîne qui « s'arrêterait à 2/3 » sans moyennage supplémentaire (fiche Riemann, étape 9).
4. *Le choix du premier.* Le permanent modulo 2^k se calcule en temps polynomial pour k fixé `[de mémoire : Valiant 1979]`. La cible à p = 2 ne peut donc pas être le permanent : il faut le polynôme des cycles hamiltoniens, ou un premier impair. Pour p = 3, les constantes de δ₃ dans ℤ₃ sont {0, 1, −1}, qui contiennent le cube ; c'est la « torsion premier par premier » du plan du navire, geste 8.

**Barrières.**

- Relativisation : inconnue. La chaîne lit les portes, mais le comptage sur les boules de Hamming relativise. Il faut que la borne modèle ne relativise pas, et les articles VP ≠ VNP ne l'ont pas analysé.
- Preuves naturelles : héritées du modèle. Anthropic dit ses points spectraux « pas explicites du tout », d'où peut-être une absence de constructivité ; inconnue.
- Algébrisation : probablement soumis `[Inférence]`. La chaîne ne lit que les valeurs du prolongement multilinéaire entier de f sur ℤ₂^N, et le cadre d'Aaronson et Wigderson fournit à tous ce prolongement pour un oracle `[de mémoire]`. Ce qui pourrait y échapper, c'est la borne modèle, pas la chaîne.

**Évocation.** Les δ-anneaux et la dérivation de Buium n'ont, à la connaissance de l'agent, jamais été reliés aux circuits booléens `[de mémoire]`. Voisins connus : le permanent modulo 2^k (Valiant 1979) ; la représentation des fonctions booléennes par des polynômes modulo un composé (Barrington, Beigel et Rudich 1994) ; les polynômes non classiques à valeurs dans ℤ/2^k sur 𝔽₂ⁿ (Tao et Ziegler 2012) ; les liens entre l'hypothèse de Valiant et celle de Cook (Bürgisser 2000) ; les Λ-anneaux de Borger (2011), qui portent des relèvements de Frobenius pour tous les premiers à la fois.

**Premier test.** Pour N ≤ 4, calculer exactement, sur ℤ/2^m pour m = 1, 2, 3, la plus petite taille d'un δ-circuit qui calcule A_m(f) pour les 2^(2^N) fonctions f. Il faut ensuite voir si l'écart avec la taille booléenne croît avec m comme N^m, comme le prévoit le point 3, ou moins vite. Un écart qui croît moins vite signalerait un maillon moins cher que le comptage.

### D2 · Geste de Stepanov : la fonction auxiliaire qui s'annule beaucoup sur l'ensemble d'accord

**Dictionnaire.** On fixe un petit circuit C et l'ensemble G des entrées où C coïncide avec la fonction cible f. On construit, en comptant les dimensions, un polynôme auxiliaire qui s'annule à un ordre élevé sur G. Un budget de degré borne alors |G|, d'où une borne de corrélation, et par amplification une borne de circuits.

**Déjà évoqué.** C'est la preuve de Smolensky : toute fonction sur G s'écrit en bas degré, donc |G| est borné ([fiche Razborov–Smolensky](../../../fiches/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md), « Outil »). La variante avec multiplicités est la méthode de Dvir, Kopparty, Saraf et Sudan (2009) `[de mémoire]`.

**Ce que le geste ajoute** `[Inférence]`. Chez Stepanov, la multiplicité est gratuite aux points fixes du Frobenius. Ici, les points du cube sont les points fixes de x ↦ x² dans 𝔽₂, mais 𝔽₂ est minuscule et la dimension grande : c'est le régime de Chevalley–Warning et d'Ax–Katz, des divisibilités p-adiques des comptes, pas celui de Weil. En petite caractéristique et grande dimension, la version utile de la multiplicité est donc 2-adique, ce qui ramène à D1. Pour les problèmes totaux, Chevalley–Warning est déjà étudié (Göös, Kamath, Sotiraki et Zampetakis 2020) `[de mémoire]`.

**Barrières.** Soumis aux preuves naturelles dès que la propriété est un rang calculable sur la table de vérité. Razborov et Rudich naturalisent la preuve de Smolensky (fiche, « Rapport aux barrières »).

**Verdict.** Ce geste est connu ; on ne le compte pas comme neuf.

### D3 · Geste de Laumon et Kedlaya : une déformation de Dunkl entre le monde formel et le monde booléen

**L'outil absent et la transformation définie dans les deux cadres.** Chez Kedlaya, l'outil absent (les cycles évanescents) est remplacé par la transformation de Fourier écrite comme automorphisme x ↦ ∂, ∂ ↦ −x de l'anneau d'opérateurs (fiche Weil II, étape 4). Ici, l'outil absent est la dérivée formelle : elle n'a pas de sens sur les fonctions du cube.

**Calcul de l'agent** `[Inférence]`. On prend y = 2x − 1 ∈ {−1, 1} et la réflexion s : y ↦ −y. L'opérateur de Dunkl du groupe ℤ₂ `[de mémoire : Dunkl 1989]` s'écrit T_c f(y) = f′(y) + c·(f(y) − f(−y))/y. Il vérifie [T_c, y] = 1 + 2c·s ; le calcul a été refait ligne à ligne. Posons U_λ = (1 − λ)∂ + λ(1 − s)/y, pour λ ∈ [0, 1] ; c'est T_c renormalisé, avec λ = c/(1 + c).

- En λ = 0, U₀ = ∂ : c'est la dérivée formelle du monde de VP.
- En λ = 1, U₁ = (1 − s)/y envoie a + by sur 2b : c'est deux fois la dérivée booléenne. U₁ préserve l'idéal (y² − 1)·g, puisque U₁((y² − 1)g) = (y² − 1)(g(y) − g(−y))/y. Il agit donc sur les fonctions du cube.
- Pour 0 < λ < 1, l'idéal n'est pas préservé : U_λ(y² − 1) = 2(1 − λ)y.
- Sur les fonctions de {0,1}, la dérivée booléenne D et la multiplication M vérifient [D, M] = σ, où σ échange 0 et 1. C'est la relation dégénérée de l'algèbre de Cherednik rationnelle de ℤ₂.

Le monde formel et le monde booléen sont donc les deux bouts d'une même famille d'algèbres à un paramètre. D'après le théorème PBW pour les algèbres de Cherednik rationnelles (Etingof et Ginzburg 2002), cette famille est **plate** `[de mémoire]`.

**Dictionnaire.**

- Instance et témoin : comme en D1, sur le cube {±1}^N.
- Calcul en temps polynomial : un circuit C et son polynôme P_C.
- Mesure : pour une coupure (A, B) des variables, μ_λ(P) est le rang de l'application α ↦ U_λ^α P, où α parcourt les multi-indices sur A.
  - En λ = 0, c'est la mesure des dérivées partielles de Nisan et Wigderson `[de mémoire]` pour le représentant formel.
  - En λ = 1 et modulo J, c'est le rang de la matrice des coefficients multilinéaires de f à travers la coupure : une quantité qui ne dépend que de f.
- Énoncé P ≠ NP visé : une mesure de ce type, majorée par une fonction polynomiale de la taille pour tout λ, et superpolynomiale en λ = 1 pour SAT.

**Branche d'arrivée et théorème fort.** Théorie des représentations des algèbres de Cherednik rationnelles et opérateurs de Dunkl : platitude PBW, commutation des opérateurs de Dunkl `[de mémoire]`. Outil élémentaire disponible : pour une famille polynomiale de matrices, le rang en un point spécial est au plus le rang générique (semi-continuité).

**Étape manquante** `[Inférence]` :

1. *Une règle de Leibniz tordue contrôlée.* Le calcul donne T(fg) = (Tf)g + (sf)(Tg) + (f − sf)g′. Chaque produit fait apparaître des réflexions : il faut borner la croissance du rang générique μ_gen(P_C) porte par porte.
2. *Le bon objet en λ = 1.* Pour les circuits généraux, un rang de coefficients ne peut pas suffire : le produit scalaire modulo 2 a un rang plein et des circuits linéaires. La semi-continuité donnerait donc, au mieux, des **bornes fonctionnelles** pour les modèles où la mesure des dérivées partielles marche déjà (formules, programmes à lecture unique, profondeur bornée). C'est la première ligne de « Ce qui débloquerait » du blocage de la partie multilinéaire. Pour P contre NP en entier, il faudrait déformer en λ le point spectral d'Anthropic, pas un rang.

**Barrières.**

- Preuves naturelles : soumis si la mesure en λ = 1 est un rang de la table de vérité, qui est constructif et grand pour une fonction aléatoire. Inconnue si l'on déforme un point spectral non explicite.
- Relativisation : sans objet pour la mesure, qui lit le polynôme calculé ; l'argument global en hérite.
- Algébrisation : inconnue.

**Évocation.** Opérateurs de Dunkl et algèbres de Cherednik : aucun emploi connu de l'agent en complexité des circuits `[de mémoire]`. Voisins : bornes fonctionnelles en profondeur 3 et 4 (Forbes, Kumar et Saptharishi 2016, déjà au carnet) ; Hakoniemi, Limaye et Tzameret 2024 (note du blocage) ; matrices signées de Huang, qui réalisent une algèbre de Clifford sur le cube.

**Premier test.** Pour les formules de lecture unique sur N ≤ 6 variables, calculer μ_λ(P_C) pour λ symbolique et vérifier la semi-continuité entre λ = 0, λ générique et λ = 1. Si μ_gen croît exponentiellement en la profondeur par l'effet des réflexions, le point 1 tombe.

### D4 · Geste de Perelman : le flot de Ricci de la métrique de complexité de Nielsen

**Dictionnaire.**

- Instance : une CNF de longueur N.
- Calcul : un circuit réversible qui réalise U_f : (x, b) ↦ (x, b ⊕ SAT(x)), matrice de permutation dans SU(2^M), avec ancillas.
- D'après Nielsen (2006) et Nielsen, Dowling, Gu et Doherty (2006) `[de mémoire]`, le nombre minimal de portes est polynomialement relié à la distance géodésique d_{g₀}(I, U_f), pour une métrique invariante g₀ qui pénalise fortement les directions non locales.
- Calcul en temps polynomial : d_{g₀}(I, U_f) = poly(N).
- Énoncé visé : d_{g₀}(I, U_SAT) superpolynomial. Cela donne NP ⊄ BQP/poly, donc P ≠ NP, sous la forme exacte du lien de Nielsen.

**Le flot.** Le flot de Ricci d'une métrique invariante à gauche sur un groupe de Lie compact est une équation différentielle **ordinaire** sur les produits scalaires de l'algèbre de Lie (flot de Ricci homogène, Isenberg et Jackson 1992 `[de mémoire]`). Les points fixes, à homothétie près, sont les métriques d'Einstein, parmi lesquelles la métrique bi-invariante, où toute direction coûte autant et où la complexité devient triviale.

Le geste demande trois choses `[Inférence]` :

1. *Une quantité monotone.* Si Ric ≥ −K le long du flot, alors d_{g(t)} ≤ e^{Kt} d_{g₀}, donc d_{g₀} ≥ e^{−Kt}·d_{g(t)}. Il faut une version de type « volume réduit » qui contrôle la distance avec une perte qui ne dépende pas de K.
2. *Les singularités.* Les directions dont la pénalité s'effondre ou explose en temps fini sont les « cous ». Il faut en classer les modèles.
3. *La chirurgie.* Retirer une famille de directions (passer à un sous-groupe) avec un effet connu sur la distance.

**Branche d'arrivée et théorème fort.** Flot de Ricci homogène sur les groupes de Lie compacts (dynamique en dimension finie, Einstein) ; monotonie de Perelman.

**Étape manquante.** Le point 1 en premier. Les métriques de complexité ont des courbures sectionnelles très négatives (Brown et Susskind 2018 `[de mémoire]`), donc K est énorme et la perte e^{−Kt} tue la borne, sauf pour t minuscule. C'est l'analogue exact du problème que le non-effondrement de Perelman a résolu. Il faut aussi rendre spécifique au calcul de U_SAT ce que le flot conserve ; sinon, l'argument vaut pour toute permutation et ne peut distinguer P de NP.

**Barrières.**

- Relativisation : inconnue. Un oracle ajoute une direction bon marché au générateur, ce qui change la métrique. Un argument sur la métrique non modifiée ne dit rien du monde à oracle, mais ne l'exclut pas non plus.
- Preuves naturelles : inconnue. La distance géodésique n'est pas calculable en temps poly(2^n) à la connaissance de l'agent, donc la constructivité pourrait manquer.
- Algébrisation : inconnue.

**Évocation.** La géométrie de complexité est connue (Nielsen, Brown et Susskind). Le flot de Ricci appliqué à cette métrique, avec chirurgie, n'est pas connu de l'agent `[de mémoire]`. À vérifier dans la littérature de la géométrie de complexité, de 2017 à 2026.

**Métaphore ou dictionnaire.** Dictionnaire pour les quantités. Le lien avec P ≠ NP passe par NP ⊄ BQP/poly, qui est plus fort.

### D5 · Geste de Perelman, version réflexe : restrictions et élimination de portes comme flot avec chirurgie

**Dictionnaire** (déjà évoqué) :

- le flot est la restriction aléatoire, avec pour temps la fraction de variables fixées ;
- la quantité monotone est la taille des formules, qui rétrécit comme p^Γ (exposant de rétrécissement de Håstad 1998 `[de mémoire]`) ;
- la classification des singularités est le lemme de commutation ([fiche](../../../fiches/2026-12-03-resolution-lemme-de-commutation-par-codage.md)) ;
- la chirurgie est l'élimination de portes : on fixe une variable, et chaque pas retire au moins un nombre fixé de portes, comme chaque chirurgie de Perelman retire un volume fixé.

**Ce qui manque, nommé par le geste** `[Inférence]`. Le non-effondrement. Les formules sont des arbres et rétrécissent ; les circuits ont des portes à grand éventail qui ne rétrécissent pas. La [fiche Poincaré](../../../fiches/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie.md) le dit dans « Ce qui se transporte » : sans classification locale des ruptures, le flot ne dit rien de la forme. Les limites connues de l'élimination de portes (Golovnev, Hirsch, Knop et Kulikov 2018 `[de mémoire]`) sont l'analogue d'une chirurgie sans contrôle du volume.

**Barrières.** Les propriétés de restriction sont naturelles (fiche commutation, « Rapport aux barrières »).

**Verdict.** Connu ; c'est le réflexe d'un modèle de langue que l'auteur annonçait.

### D6 · Geste de Furstenberg : correspondance par mesure de Loeb, relative au facteur des petits circuits

**Dictionnaire** `[Inférence]`.

- Instance : une loi échantillonnable D_n sur les instances de taille n, invariante sous un groupe G_n de symétries (permutations des variables, changements de signe des littéraux). Exemple : les 3-CNF aléatoires à densité fixée.
- On passe à l'ultraproduit selon un ultrafiltre non principal : on obtient un espace de probabilité de Loeb (Loeb 1975 `[de mémoire]`) où agit le groupe ultraproduit G, qui préserve la mesure.
- Calcul en temps polynomial : la tribu B_P engendrée par les ensembles internes {φ : C_n(φ) = 1}, où C est une famille de circuits de taille au plus n^k, k standard. Elle est invariante par G, puisque permuter les entrées d'un circuit ne change pas sa taille.
- Témoin : dans cette version en moyenne, l'événement S = « φ satisfaisable ».
- Énoncé visé : S n'est pas B_P-mesurable, ce qui donne une difficulté en moyenne de SAT contre P/poly le long de l'ultrafiltre, d'où P ≠ NP.

**L'apport du geste.** La théorie de structure de Furstenberg et Zimmer, *relative* au facteur B_P, coupe l'extension en une partie relativement compacte et une partie relativement faiblement mélangeante. Pour les groupes non dénombrables, la [famille 154](../../../fiches/openai-math-154/README.md) du carnet signale un correctif de 2026, cité par la fiche Furstenberg. P contre NP devient une alternative.

- *Branche structurée* : S a une composante dont l'orbite sous G est de « rang fini » sur B_P. SAT se ramènerait, en moyenne, à P plus un nombre borné de fonctions et de leurs images par symétrie.
- *Branche mélangeante* : S est pseudo-aléatoire relativement à P sous les symétries.
- Une borne P ≠ NP en moyenne revient à exclure que S soit tout entière dans la branche structurée.

**Branche d'arrivée et théorème fort.** Théorie ergodique (structure de Furstenberg et Zimmer, récurrence multiple) ; analyse non standard (mesure de Loeb).

**Étape manquante.** Il faut un théorème de récurrence dont la conclusion contredise le mélange relatif. La dynamique naturelle de SAT est l'autoréduction φ ↦ φ|_{x=0}, φ|_{x=1}. Elle ne préserve pas D_n, et Furstenberg a besoin d'une action qui préserve la mesure. Il faudrait une loi invariante par autoréduction, par exemple une loi de Galton–Watson sur les arbres de restrictions, et lui transporter la correspondance.

**Barrières.**

- Relativisation : soumis par construction. Le théorème de structure est abstrait et vaut pour B_{P^A} avec un oracle A. Il faut que l'étape de récurrence utilise le contenu des machines.
- Preuves naturelles : la branche mélangeante est la pseudo-aléa ; décider dans quelle branche on est n'est pas constructif. Inconnue.
- Algébrisation : inconnue.

**Évocation.** Voisins connus : le lemme de régularité de la complexité de Trevisan, Tulsiani et Vadhan (2009), le noyau dur d'Impagliazzo, les structures pseudofinies de Krajíček (cadrage T1 du carnet), le forcing d'Ajtai, et Freedman (1998), qui proposait des limites et des ultrafiltres pour P contre NP `[de mémoire]`. La correspondance de Loeb jointe à la structure *relative au facteur P* n'est pas connue de l'agent.

### D7 · Gestes de Weil et de Tate : le polynôme χ_φ(q), dont la valeur en 2 compte les solutions

**La construction** `[Inférence, calcul de l'agent]`. Pour une CNF φ sans clause tautologique, posons χ_φ(q) = nombre d'affectations dans {0, 1, …, q − 1}ⁿ qui satisfont φ. Un littéral x est vrai si x = 1, le littéral ¬x est vrai si x = 0, et toute autre valeur rend les deux faux. Alors :

- **Formule.** Par inclusion-exclusion sur les ensembles S de clauses violées, χ_φ(q) = Σ_S (−1)^{|S|} Π_i (q − c_i(S)), avec c_i(S) ∈ {0, 1, 2}. C'est un polynôme en q de degré au plus n.
- **Coefficients.** On a χ_φ(2 + t) = Σ_k s_k t^k, où s_k compte les faces de dimension k du cube contenues dans l'ensemble des solutions, c'est-à-dire les affectations partielles à k variables libres qui satisfont déjà toutes les clauses. Ces faces forment un sous-complexe cubique K_φ.
- **En q = 2**, χ_φ(2) = s₀ = #SAT(φ).
- **En q = 1**, χ_φ(1) = Σ (−1)^k s_k = la caractéristique d'Euler de K_φ. C'est l'analogue de la philosophie du « corps à un élément », où compter les points revient à prendre une caractéristique d'Euler.
- **En q puissance d'un premier**, χ_φ(q) est le nombre de points sur 𝔽_q d'un arrangement de sous-espaces affines V_φ défini sur ℤ (méthode des corps finis de Crapo et Rota, Athanasiadis 1996 `[de mémoire]`). Sa cohomologie est de type Tate, et son treillis d'intersection est le poset des affectations partielles.
- **Décision.** φ est satisfaisable si et seulement si χ_φ n'est pas le polynôme nul, et sinon χ_φ(2 + t) > 0 pour tout t ≥ 0.

**Dictionnaire.**

- Instance : la CNF φ, ou l'arrangement V_φ.
- Témoin : un point de V_φ sur 𝔽₂ ; plus généralement, une face de K_φ.
- Calcul en temps polynomial : un algorithme qui décide si χ_φ(2) > 0.
- Énoncé P ≠ NP : la positivité du compte de points d'un arrangement sur le « plus petit corps » ne se décide pas en temps polynomial.
- La forme utile suit le geste de Riemann (où sont les zéros ?) et l'interpolation de Barvinok `[de mémoire : Barvinok 2016 ; Patel et Regts 2017]`. Si log χ_φ se développe autour de q = ∞ avec des premiers coefficients calculables en n^{O(k)} (comme pour le polynôme chromatique, à vérifier), et si χ_φ n'a pas de zéro complexe dans un voisinage du chemin de ∞ à 2, alors on approche χ_φ(2) en temps quasi polynomial, ce qui décide SAT.
- Contraposée : NP ⊄ QP force, pour certaines familles satisfaisables, des **zéros de χ_φ qui s'accumulent près de q = 2**. P contre NP devient, dans cette version, une question de position de zéros, du même type que l'hypothèse de Riemann.

**Branche d'arrivée et théorèmes forts.** Combinatoire des arrangements (formule de Goresky et MacPherson, fonction de Möbius du treillis d'intersection) ; zéros des polynômes de graphes (régions sans zéro, Lee–Yang, Sokal) ; interpolation de Barvinok.

**Étape manquante.**

1. Montrer que les premiers coefficients en 1/q sont calculables en temps n^{O(k)}.
2. Localiser les zéros. Il faudrait soit une région sans zéro pour une classe de formules (on obtient alors un algorithme), soit une accumulation démontrée (on obtient alors la difficulté de cette méthode seulement, pas P ≠ NP).
3. L'implication « zéros proches ⇒ difficulté » n'est démontrée que pour certains modèles de physique statistique (travaux de Galanis, Goldberg, Štefankovič et coauteurs `[de mémoire]`). Ici, elle reste à établir.

**Barrières.** Sans objet pour une reformulation exacte. Un argument par zéros qui dirait « aucun algorithme » relativiserait-il ? Inconnue. La lecture de χ_φ demande la formule elle-même, pas un oracle.

**Évocation.** Voisins : polynôme chromatique et complexité (Jaeger, Vertigan et Welsh 1990), interpolation de Barvinok, connexité de l'espace des solutions (Gopalan, Kolaitis, Maneva et Papadimitriou 2009), caractéristique d'Euler et évasivité (Kahn, Saks et Sturtevant 1984) `[de mémoire]`. Le polynôme χ_φ des faces impliquantes d'une CNF, avec χ_φ(1) = caractéristique d'Euler et χ_φ(2) = #SAT, n'est pas connu de l'agent sous cette forme.

**Premier test.** Calculer χ_φ pour toutes les 3-CNF à n ≤ 6 variables et peu de clauses, tracer les zéros complexes et mesurer leur distance minimale à 2 en fonction de n. Vérifier sur ces cas la formule d'inclusion-exclusion et l'identité χ_φ(1) = caractéristique d'Euler de K_φ.

### D8 · Geste de Deligne : les témoins comme points fixes du Frobenius, et la grande monodromie

**Dictionnaire.**

- Instance : une famille de systèmes polynomiaux à un paramètre t ; une déformation de type ETH, où chaque littéral devient une forme linéaire en t, en est un exemple.
- Témoins : les points rationnels de la fibre, c'est-à-dire les points fixes du Frobenius sur la variété des témoins.
- La monodromie de la famille agit sur les témoins génériques. Une grande monodromie (transitive, sans point fixe) interdit toute section rationnelle, c'est-à-dire tout choix algébrique et cohérent d'un témoin. C'est l'exigence exacte du blocage 9 du carnet, « témoin choisi par oracle », qui demande un choix cohérent.

**Où le dictionnaire casse** `[Inférence]`. Un algorithme booléen n'est une fonction algébrique que sur le cube. Le cube est fermé pour la topologie de Zariski, donc une identité qui vaut seulement sur lui ne se prolonge pas à la famille, et l'argument de monodromie ne voit pas les algorithmes booléens. C'est encore l'idéal J. La version topologique pour les algorithmes à branchement sur ℂ est connue : complexité topologique de Smale (1987) et de Vassiliev pour le calcul des racines `[de mémoire]`.

**L'autre moitié du geste : les puissances tensorielles.** Une borne avec perte fixe, appliquée à la puissance k-ième, devient exacte quand k tend vers l'infini. Pour la taille des circuits, la multiplicativité sous somme directe est fausse en général : certaines fonctions ont des sommes directes de k copies presque aussi bon marché qu'une seule copie (résultats d'Uhlig, cités par le carnet). Le geste ne passe que pour les mesures de rang, ce qui donne le spectre asymptotique de Strassen, déjà employé par Anthropic pour VP ≠ VNP.

**Barrières.** Sans objet tant qu'il n'y a pas d'argument.

**Verdict.** Pour les circuits, c'est une métaphore, et l'obstruction est nommée : la densité de Zariski. Pour les choix cohérents de témoins dans une famille algébrique, il y a un dictionnaire, mais il est local au blocage 9.

### D9 · Geste de Lovász : une borne invisible aux relaxations, forcée par la topologie

**Déjà évoqué.**

- En complexité des requêtes : évasivité par point fixe (Kahn, Saks et Sturtevant 1984).
- En arbres de décision linéaires : Björner, Lovász et Yao 1992.
- En CSP à promesse : la dureté de la coloration approchée par l'indice ℤ₂ (Krokhin, Opršal, Wrochna et Živný) `[de mémoire]`.
- En complexité des preuves : les tautologies de Kneser, devenues courtes en Frege une fois la topologie remplacée par le lemme de Tucker ([fiche Kneser](../../../fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md), « Ce qui se transporte »).

**Leçon** `[Inférence]`. Une obstruction topologique se « combinatorise » et devient alors démontrable brièvement : elle ne porte pas, seule, une borne forte contre des systèmes qui savent compter. Pour les circuits, aucun dictionnaire ne donne « petit circuit ⇒ application équivariante vers une petite sphère ».

**Verdict.** Métaphore au niveau de P contre NP ; connu ailleurs.

### D10 · Geste de VP ≠ VNP : la dichotomie dont les deux branches gagnent

**Dictionnaire.** La branche contractante (« le petit calcul se simule plus vite que lui-même ») a déjà une version booléenne : la magnification. Si une borne faible échoue, il existe des algorithmes forts, et cela contredit une hiérarchie ([méthode de magnification](../../../fiches/2026-12-01-methode-magnification.md), au carnet).

**Verdict.** Connu ; c'est la route algébrique du carnet (branche de rejeu, cadrage C-496).

### D11 · Geste de Navier–Stokes : l'échelle de régularité de l'oracle

**Dictionnaire** `[Inférence]`.

| Navier–Stokes | Complexité |
|---|---|
| la force | l'oracle A |
| la régularité de la force | la classe de complexité de A |
| l'explosion avec force | P^A ≠ NP^A |
| les alternatives (A) et (B) de Fefferman, sans force | le monde sans oracle |
| l'équation moyennée de Tao, qui explose malgré l'identité d'énergie | le monde algébrisant d'Aaronson et Wigderson |

La troisième ligne mérite une précision. Tao conclut qu'une preuve de régularité doit utiliser une structure plus fine que l'identité d'énergie (fiche Navier–Stokes, « Ce qui avait échoué avant ») ; Aaronson et Wigderson concluent qu'une séparation doit utiliser plus que le prolongement de bas degré.

**L'échelle.** Elle a des barreaux qui donnent des conséquences sans oracle :

- un oracle séparateur dans PSPACE donnerait P ≠ PSPACE : si P = PSPACE, alors A ∈ P, et P^A = P ⊇ NP^A ;
- un oracle séparateur dans PH donnerait P ≠ NP : si P = NP, alors PH = P, donc A ∈ P, et P^A = NP^A.

Calcul refait par l'agent ; la construction de Baker, Gill et Solovay donne un oracle calculable en temps exponentiel `[de mémoire]`. Entre EXP et PSPACE, des barreaux semblent sans conséquence connue, comme un oracle séparateur calculable en temps sous-exponentiel.

Le geste d'OpenAI se lit ainsi : on choisit l'issue (le langage diagonal L^A et le calendrier de diagonalisation), on lit l'oracle comme le résidu, puis on le **régularise**. On remplace sa partie « singulière », les bits fixés contre chaque machine, par des corrections oscillantes dont les moyennes, vues par les machines polynomiales, compensent exactement le défaut. C'est l'analogue du cône de tensions admissibles.

**Branche d'arrivée et théorème fort.** Ce n'est pas une autre branche des mathématiques : c'est une transformation de la barrière de relativisation en théorie de la régularité des forçages. Les outils sont ceux de la pseudo-aléa (générateurs, indépendance k à k).

**Étape manquante.** Un lemme de régularisation : diagonaliser contre P avec un oracle d'une classe strictement plus basse que EXP, tout en gardant P^A ≠ NP^A. Remplacer les bits diagonaux par un générateur suppose une fonction difficile : la tentative directe est circulaire, et il faut le dire. L'intérêt est l'objet lui-même : la plus petite classe qui contient un oracle séparateur, et les barreaux où il y a des conséquences.

**Barrières.** La transformation porte sur la relativisation elle-même. Un oracle séparateur dans PH ne relativise plus. Preuves naturelles et algébrisation : inconnues.

**Évocation.** Partiellement évoqué `[de mémoire]` : les relativisations quantitatives et positives de Book, Long et Selman (1984) ; les oracles creux de Long et Selman (1986) ; la remarque classique qu'un oracle séparateur dans PH donnerait P ≠ NP ; l'hypothèse de l'oracle aléatoire (Bennett et Gill 1981, au carnet). L'échelle de régularité comme objet, guidée par les alternatives de Fefferman et par le passage d'une force C^{1,1/2−ε} à une force lisse, n'est pas connue de l'agent.

### D12 · Geste de Tate : local-global et obstruction de Brauer–Manin pour l'insatisfiabilité

**Tentative de dictionnaire.** Le système x_i² = x_i plus les clauses définit une variété X_φ sur ℚ. Les certificats d'insatisfiabilité seraient des obstructions au principe de Hasse, dont l'obstruction de Brauer–Manin, ce qui donnerait un « système de preuve par descente » pour coNP.

**Pourquoi c'est une métaphore** `[Inférence]`. L'équation x² = x force x ∈ {0, 1} dans tout corps. X_φ a donc les mêmes points sur ℚ, sur chaque ℚ_p et sur ℝ, et le principe local-global est trivialement vrai. Il faudrait un codage en dimension positive, une variable par point d'une courbe, où local et global diffèrent ; l'agent n'en connaît pas qui garde la taille polynomiale. Les quadratiques diophantiennes NP-complètes de Manders et Adleman exigent des bornes sur les inconnues, ce qui détruit le cadre local `[de mémoire]`.

**Voisins évoqués.** La cohérence cohomologique en CSP (Ó Conghaile 2022 ; Abramsky et coauteurs 2015), déjà au carnet. Les formules de Tseitin, dont l'insatisfiabilité est une classe de cohomologie à coefficients dans ℤ/2.

**Verdict.** Métaphore ; l'étape manquante est le codage en dimension positive.

### Gestes connus, pour mémoire

| Geste | Version en complexité, déjà évoquée |
|---|---|
| Gowers | normes d'uniformité en complexité, naturelles |
| ETH | déformation et interpolation, c'est-à-dire la complexité de bord (Bini, Strassen ; route 3-SAT du carnet) |
| Dinur | chaîne qui double l'écart (PCP) |
| Cap set | rang en tranches et rang de tenseur (Raz) |
| CSP | symétries des contraintes |
| Ben-Or | nombres de Betti, linéaires sur le cube |

Rien de neuf n'y a été trouvé par l'agent.

## Limites

- **Pas de web.** Toutes les mentions « non connue de l'agent » sont `[de mémoire]` et ne valent pas absence d'antériorité. L'agent E doit chercher en particulier :
  - « Buium » ou « δ-ring » avec « Boolean circuit » ;
  - « Dunkl » ou « Cherednik » avec « circuit lower bound » ;
  - « Ricci flow » avec « complexity geometry » ;
  - « Loeb measure » avec « Furstenberg–Zimmer » et « complexity » ;
  - « face polynomial » ou « implicant complex » avec « CNF » et « zeros » ;
  - « oracle complexity separating P NP » avec PSPACE ou « regularity ».
- **Calculs refaits par l'agent, non audités** : zéros de δ₂ et valuation de x² − x sur ℤ₂ ; [T_c, y] = 1 + 2cs ; U₁ préserve (y² − 1) ; [D, M] = σ ; formule de χ_φ et χ_φ(1) = caractéristique d'Euler ; les deux barreaux PSPACE et PH. Aucun calcul n'a été exécuté sur machine.
- **Lectures incomplètes.** Les vingt fiches de résolution non désignées ont été lues par leurs lignes « Ce qui a débloqué », pas par leurs sections « Questions et réponses ». Les sections Sources de sept fiches désignées n'ont pas été lues. La grammaire n'a été lue qu'en partie.
- **Portée.**
  - D1 et D3 visent surtout le passage de VP ≠ VNP au booléen. D1 aboutit, au mieux, aux classes de comptage modulo 2^m ; D3, au mieux, à des bornes fonctionnelles pour des modèles restreints.
  - D4 passe par NP ⊄ BQP/poly.
  - D6 donne une forme en moyenne.
  - D7 est une reformulation exacte, dont l'intérêt dépend de la position de zéros encore inconnue.
  - D11 transforme une barrière, pas le problème.
  - Aucune de ces entrées n'est un résultat.
- **Biais annoncé par l'auteur.** D2, D5, D8, D9, D10 et D12 sont des retours vers des réponses connues. Ils sont gardés et étiquetés comme tels, pour que la phase 2 voie où le modèle revient spontanément.
- **Le classement** suit l'ordre des résolutions, pas une préférence ; aucune entrée n'est jugée par sa proximité avec une solution.
- **Bibliographie.** Les travaux cités absents des fiches sont dans `memoire/bibliographie-a-integrer/2026-12-09-inventaire-d.csv`, avec la vérification « de mémoire ». `verifier_bibliographie.py` n'a pas été lancé sur ce fichier.
