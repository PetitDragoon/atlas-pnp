# CYC-0031 · Audit indépendant du 28 novembre 2026

**Avis.** J’attribue le niveau 3 au lemme local et à ses corollaires ci-dessous. Pour tous n≥4, M≥n et 2≤p≤n−2, les fonctions de coût M à au moins p contrôles de sortie commune vérifient p! |K_p|≤L_M, où L_M=V_M−V_{M−1}. La réfutation séparée du plafond individuel vaut pour chaque couple fixé du calendrier à toute longueur assez grande. La correction sur les translations, consignée dans la réponse de l’auteur, résout la seule objection de portée. La preuve est mathématique, sur papier. C-238 conserve son niveau 2 et reste ouverte.

## Contre-épreuve et minima exacts

Pour F=xyK, avec x,y contrôles et w fictive, la classe est formée des 256 tables xyK⊕v(x,y,w). Chaque face du représentant normalisé est indépendante de w, donc de parité paire, et ρ_R=1. Parmi les 256 corrections, 128 sont impaires. Elles dépendent toutes de w. Ajouter la face initiale de F conserve cette parité. Pour G corrigée, fixer w=0 retire une entrée essentielle. À y=1 la différence suivant x vaut K à un bit constant près. Après x=1 la différence suivant y possède la même propriété. Enfin, y=1 restitue K ou son complément. Chacun des trois résidus contient les deux variables essentielles au moins du fond final. La restriction d’un fil d’entrée essentiel élimine donc une porte à chaque étape. Le complément de K a même coût, par inversion de sa dernière table. Ainsi toute correction impaire coûte au moins s(K)+3. Pour les deux adresses (1,1,0) et (1,1,1), la formule xy(K⊕[w=ε]) atteint cette borne. La source a coût s(K)+2 par les deux restrictions et les deux portes de construction. Le minimum exact est établi pour ces deux voisins, la minoration pour les 128 corrections.

Aucune arête de signe opposé n’a de source dans la couche M de cette classe. Les deux mintermes de chaque triple survivent donc à tout appariement. Avec b contrôles et d entrées fictives disjoints, m(F)≥b(b−1)d. Les autres contrôles du fond et ses variables éventuellement fictives laissent ce minorant intact.

Pour b=d=⌊n/5⌋, h=n−b−d et t=⌊h/2⌋, le logarithme binaire du majorant de descriptions de taille r=M−b sur t entrées est O(2^(βn)). Le logarithme binaire du nombre de tables est 2^t, avec t=3n/10+O(1). Comme β≤1/4, le premier est strictement inférieur au second pour chaque couple fixé dès que n est assez grand. Le premier franchissement de r par bascules d’un bit laisse un prédécesseur de coût u∈[r−t+1,r], car chaque bascule coûte au plus t portes. On a finalement u≥2. Chaque XOR avec une variable fraîche ajoute exactement une porte, par construction et restriction. Les h−t places couvrent les r−u≤t−1 ajouts. On obtient le coût r exact, puis M en ajoutant b contrôles. Le minorant de m(F)/q tend vers 6/125 et le plafond 1/(6√k) vers zéro. L’existence porte sur tous les n suffisamment grands, au rayon effectif, simultanément pour tous les appariements de chaque témoin.

| n | M | b,d | t,r | bits du majorant ; 2^t | s(K), s(F), s(voisin) | triples ; incidences | 36k m_min²−q² |
|---:|---:|---|---|---|---|---|---:|
| 49 | 49 | 20, 9 | 10, 29 | 438 et 1 024 | 47, 49, 50 | 1 710 et 3 420 | 9 345 175 424 |
| 52 | 104 | 20, 10 | 11, 84 | 1 458 et 2 048 | 102, 104, 105 | 1 900 et 3 800 | 12 507 590 000 |

J’ai recalculé les deux rayons en encadrant 2^n entre les puissances quatrièmes de deux multiples consécutifs de n. Les deux marges entières positives établissent un dépassement strict.

## Injection dans la couche M

Le verdict et la valeur absorbante de chaque contrôle sont uniques. Deux indices distincts qui imposeraient des verdicts opposés peuvent être déclenchés ensemble. Deux valeurs absorbantes au même indice donneraient une fonction au plus unaire. Après continuation sur les p premiers contrôles dans l’ordre des indices, le fond H a au moins deux entrées essentielles. Sinon F serait constante ou une conjonction d’au plus p+1 littéraux à signe de sortie près, de coût au plus p<M.

Chaque restriction en continuation d’un contrôle essentiel enlève une porte. Après fixation, une première porte qui lit l’entrée se réduit à une constante ou à un fil éventuellement complémenté. Les signes se reportent dans chaque table consommatrice, y compris en cas de partage, et la table de la dernière porte peut absorber le signe final, car le résidu dépend d’au moins deux entrées. Les p restrictions et les p portes de reconstruction donnent s(H)=M−p. Les mêmes deux comparaisons appliquées au code à verdicts alternés donnent s(code)=M.

À chaque étage avant le dernier, la branche absorbante et le verdict opposé présent dans la continuation excluent tout autre indice absorbant. On peut ainsi lire p−1 couples indice-valeur ordonnés. L’alternance fournit le verdict d’origine. Rétablir ce verdict sur les p−1 branches lues autour du dernier résidu entier restitue F. Après recalcul de son ensemble canonique, la différence fournit le dernier indice. L’inverse traite aussi les polarités mixtes, les entrées fictives et un dernier résidu ayant plusieurs contrôles. L’injection porte sur des fonctions étiquetées et prend ses valeurs dans la couche exacte. Si cette couche est vide, le lemme s’applique également.

## Incidences et solde au minterme 111

Écrivons λ=L_M/V_M. Pour tout appariement et tout T⊆K_p, chaque F∈T fournit au plus huit arêtes par triple. La masse Σ_{F∈T}m(F)/(qV_M) est donc au plus 8|T|/V_M≤8λ/p!. Cette estimation inclut les sources de K_p au-dessus du plafond. À triple fixé, chaque poids de face est de module au plus un. La contribution pondérée normalisée par 8V_M, avant ou après annulation, a donc un module au plus λ/p!, également après moyenne sur les triples. Une paire annulée entre T et son complément peut modifier l’attribution que reçoit T.

Pour e contrôles choisis hors du triple I, une fraction au moins 1−2^(−e) des faces est constante, de parité paire. Le poids w_I(F) est donc au moins 1−2^(1−e), et e≥max(0,p−3). Il est positif ou nul dès p≥4, et vaut au moins 1/2 pour p≥5. Cette propriété vaut pour chaque arête pondérée de T, y compris après appariement.

L’objection concernant x₁ de coût zéro et ¬x₁ de coût un est exacte. Pour une fonction ayant au moins deux entrées essentielles, la sortie d’un circuit minimal est une porte. Une translation des entrées se réalise sur le même graphe en modifiant chaque argument directement concerné dans les tables qui le lisent. L’involution donne l’égalité des minima. Les fonctions au plus unaires restent de coût au plus un. Les couches M et M+1 sont donc stables dans les deux sens et K_p est invariant, les translations transportant ses valeurs absorbantes.

À I fixé, le changement de variable sur K_p par translation des pivots transforme l’étiquette 111 en toute étiquette a et conserve la parité de la face. La translation des autres coordonnées laisse a inchangé et déplace la face d’origine vers toute face z. Ces bijections transportent aussi l’indicatrice d_{I,a}(F) du coût cible M+1. La moyenne des égalités donne exactement

    Δ_I(K_p)/V_M = (8V_M)⁻¹ Σ_{F∈K_p} Σ_a d_{I,a}(F) w_I(F).

En particulier 0≤Δ_I(K_p)/V_M≤λ/p! pour p≥4 au seul minterme 111 et au triple fixé. L’identité porte sur la population entière avec les arêtes brutes. Pour une population choisie en fonction d’un appariement arbitraire, le module du solde observé reste au plus |T|/V_M, tandis que l’invariance nécessaire à cet argument de signe demande une preuve supplémentaire.

## Seuil et reste

La condition b(b−1)d>q/(6√k) et la borne d≤n imposent b≥p_*, où p_* est le premier j≥2 pour lequel 36kn²j²(j−1)²>q². La stricte inégalité échoue à j=4 et réussit à j=5 aux deux repères. Comme q/(6n√k) est équivalent à √2 n^(3/2)/36, on trouve p_*∼2^(1/4)n^(3/4)/6. Ce seuil est admissible à toute longueur assez grande. Son inverse factoriel décroît plus vite que n^(−1/2). Il couvre les témoins dont le dépassement est certifié par ces deux mintermes. À 49 et 52, p=6 donne 8/p!=1/90 et 1/p!=1/720. Leurs témoins à vingt contrôles appartiennent aussi à K₂₀.

Pour a=q/(6√k), la somme de m−a sur toute la boule, divisée par qV_M, vaut J/V_M−1/(6√k). Sa décomposition en excès moins déficits est exacte. L’excès positif dû à K_p est au plus (8−1/(6√k))λ/p! après normalisation. La couche inférieure E_{M−1} apporte un déficit a par fonction. Il reste à contrôler l’excès des fonctions de S_M hors K_p ou leur solde signé. À I fixé, les classes basses contribuent au plus τ en module. La contribution des arêtes hautes restantes issues de S_M hors K_p reste sans estimation suffisante. La borne globale 2τ de C-238 demeure ouverte, ainsi que les cinq autres passages de C-208. Le cycle ne résout ni la prémisse de magnification ni P contre NP.

## Contrôles numériques indépendants

Depuis la racine du dépôt, la commande suivante a renvoyé le code 0 avec les assertions Python activées. Le relevé est reproduit octet pour octet.

    set -o pipefail
    python3 -B laboratoire/07_EXPERIMENTS/masse_sources_canalisantes.py | cmp - laboratoire/07_EXPERIMENTS/RESULTS/CYC-0031-masse.txt

Le calcul retrouve 232 tables sur 256 à coût ≤3 pour trois entrées et place la majorité au minimum 4 par sa réalisation explicite. Sur le jeu du rédacteur, les 80 et 576 images de permutation se décodent toutes, avec respectivement 32 et 192 derniers résidus ambigus. La classe explicite de xy(z₀⊕z₁) donne 240 corrections dépendantes de w, dont les 128 impaires, et des minima 3 et 4 pour la source et ses deux voisins.

J’ai également énuméré séparément les sources sur cinq entrées, les deux verdicts, toutes les polarités et tous les fonds sur les coordonnées libres dépendant d’au moins deux indices. Après déduplication et choix canonique, les 16 544 sources pour p=2 donnent 33 088 images distinctes, et les 1 024 sources pour p=3 en donnent 6 144. L’inversion restitue chaque couple (source, ordre). Les nombres de messages à contrôles surnuméraires sont 2 368 et 384, ceux à polarités mixtes 16 544 et 4 608. Cette contre-vérification porte sur le décodage. La preuve par restriction et reconstruction justifie l’égalité des coûts à toute taille.
