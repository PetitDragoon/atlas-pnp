# CYC-0027 · Audit indépendant du 28 novembre 2026

**Décision proposée.** Clore le cycle au niveau 2 pour C-238. La confrontation prouve une identité sur tout le passage, contrôle une partie de sa somme et isole l’obligation manquante. Les deux repères du calendrier restent indécidés. Les résultats locaux ci-dessous atteignent le niveau 3. La formalisation fournie est une preuve sur papier.

| Affirmation | Verdict et portée |
|---|---|
| C-238 | Conjecture ouverte, niveau 2. L’estimation des classes hautes aux longueurs quantifiées demeure ouverte. |
| C-239 | Démontrée, niveau 3, pour tout entier n≥4 et M≥2. Les translations hors des pivots préservent les deux couches et commutent avec T. Une orbite dont la parité de face est équilibrée a donc un solde nul. |
| C-240 | Fait fini reproduit, niveau 3. À quatre entrées et aux coûts exacts 4 et 5, les effectifs sont 2 896 et 1 584, dont 1 140 de chaque signe pour le coefficient quartique un. |
| C-241 | Démontrée, niveau 3. Pour tout noyau dépendant d’au moins deux entrées et toute partition de h entrées fraîches, le coût du prolongement est s(f)+h, y compris pour la partition vide. |
| C-242 | Démontrée, niveau 3. À 49, la famille des partitions apporte 1 312 B₄₅ en solde, strictement entre 0 et 2⁻⁶⁰ après division par V₄₉. |
| C-243 | Réfutation démontrée, niveau 3. Au repère recevable n=49, le solde divisé par le nombre de paires du prolongement vaut 41/140 et dépasse 1/(24√23). |
| Confrontation | Niveau 3 pour les tailles, signes et masses des populations A, B, C dans leurs domaines, les intersections à 49, l’identité du passage entier, la borne sur les classes basses et le contre-exemple au renforcement à tous les rayons. La petitesse du résidu haut reste une hypothèse. |

## Objections confrontées aux calculs

J’ai exécuté les deux programmes depuis la racine du projet avec `python3 -B`. La comparaison de chacune des sorties standard avec le relevé correspondant par `cmp` a réussi, sans différence d’octet.

| Programme | Relevé dans laboratoire/07_EXPERIMENTS/RESULTS | Contrôle |
|---|---|---|
| orientations_tailles_adjacentes.py | CYC-0027-orientations.txt | Volumes 3 000, 13 624, 37 808 jusqu’aux rayons 3, 4, 5. Deux témoins de signes opposés. Prolongement par XOR vérifié sur 218 noyaux ternaires de coût au moins deux. |
| classes_passage_adjacent.py | CYC-0027-classes.txt | Huit mintermes et deux faces extérieures vérifiés. 35 840 arêtes, dont 18 240 à ρ=0 et 17 600 à ρ=1. Contrôles symboliques des intersections à 49 et arithmétique entière aux deux repères. |

Les deux programmes partagent la table des coûts. Son exhaustivité jusqu’à cinq repose sur le parcours de fils coexistants dans un même DAG, avec partage libre. Deux polarités d’un fil calculé se ramènent aux tables consommatrices et à la table finale. Les compléments des entrées primaires en sortie entrent au coût un. Sur une paire de fils, les cinq opérations essentielles normalisées couvrent toutes les tables à complément près. Un état utile minimal ajoute un nouveau fil à chaque porte. La dernière porte d’un circuit minimal de taille cinq doit consommer la quatrième. Les autres cas se simplifient et sont déjà présents aux rayons inférieurs. La critique a également produit un dénombrement indépendant. J’ai contrôlé les sommes directes et par classes jusque sur la frontière du domaine annoncé. À n=4 et M=2, 3, 4, les deux méthodes donnent respectivement 82, 340 et 1 312. La classe de masque extérieur hexadécimal 03 donne bien ρ=1 et C_R=168 à M=4.

**Coûts et intersections.** Dans toute restriction utilisée pour A ou pour le transfert C-241, le résidu dépend encore d’au moins deux entrées. Il suffit de supprimer une porte devenue constante ou unaire et de propager sa polarité dans les consommateurs. Cela préserve le gain dans un DAG avec partage et couvre la négation finale. Dans C-241, fixer à un les facteurs d’un bloc jusqu’au singleton, puis ce singleton à zéro, conserve le noyau et élimine exactement h entrées essentielles. Un circuit ajoutant h portes atteint la borne. Les noyaux à moins de deux entrées essentielles peuvent être réalisés en au plus une porte et leur prolongement en au plus h+1. À h=45, ils n’introduisent donc aucune autre paire de tailles 49 et 50.

Les neuf familles de A sont disjointes et positives pour M≥n≥4. Le pivot omis donne une parité paire sur toutes les faces. Les restrictions ramènent les deux extrémités au fond H de coût M−2 et certifient les minima M et M+1. Pour le codage dans V_M, la précision du rédacteur est nécessaire et correcte. Parmi les deux variables linéaires de G, seule la seconde est présente aussi à degré supérieur. On récupère la paire ordonnée, H(0) et H, même avec des entrées fictives. Ainsi 0≤9L/V_M≤9/[n(n−1)], où L compte les fonds de coût exact M−2. Pour chaque couple fixé et tout n assez grand, le dénombrement de descriptions sur m=⌊(n−3)/2⌋ entrées fournit une table de coût supérieur à M−2. Les retournements d’une valeur coûtent au plus m portes par saut. Au dernier coût sous le seuil, au plus m−1 variables fraîches suffisent pour le remplissage exact par XOR. Les bornes inférieures 25 et 79 sur ce coût et les majorants de descriptions de 780 et 1 850 bits établissent également L>0 aux deux repères.

B et C réalisent toutes deux les tailles exactes n et n+1. La restriction au multiplexeur et à la majorité certifie les noyaux 4 et 5 de B. La réduction par un facteur fixé à un ramène C à son noyau ternaire de coût 3 et au partenaire « exactement un » de coût 4. L’énumération sur quatre entrées confirme tous les coûts des seize noyaux après substitution. L’extension par parité certifie 2(n−3) extrémités par signe dans B et 6(n−3) dans C. Les deux méthodes réutilisent le même mécanisme de prolongement. Le codage des fonds arbitraires de A atteint aussi les rayons surlinéaires.

**Repère 49.** Pour (c,β)=(1,1/4), les parties entières q=⌊2^(n/4)/n⌋ valent 99 à 49 et 157 à 52, vérifiés par (qn)⁴≤2ⁿ<((q+1)n)⁴. À 49, M=49 et k=23. La restriction aux quatre premières entrées sépare A de la famille des partitions, grâce au coût au plus deux de la section de A et au coût quatre du noyau. Le monôme quartique de B et C exclut A. La dérivée dans l’entrée extérieure distinguée aux pivots nuls sépare B et C. Seul j=4 fait intersection avec la famille des partitions, avec deux extrémités par signe pour B et six pour C. Celle-ci contient 2 896 B₄₅ et 1 584 B₄₅ extrémités, le noyau et la partition étant récupérables. Les chaînes alternées de 49 variables se décodent à l’échange des deux dernières près, d’où V₄₉≥49!/2>2⁶⁰·1 312 B₄₅. Dans l’union U, les deux effectifs valent donc 9L+2 896 B₄₅+360 et 1 584 B₄₅+360. Avec δ_U=9L+1 312 B₄₅, on a 0<δ_U/V₄₉<3/784+2⁻⁶⁰. La réponse du rédacteur donne le critère exact pour le solde brut r_U du complément.

    −V₄₉/(24√23)−δ_U ≤ r_U ≤ V₄₉/(24√23)−δ_U.

**Repère 52.** M=104 et k=25. Le seuil adjacent vaut 1/120 et celui de C-208 vaut 1/20. A fournit des paires de coûts 104 et 105, dont la contribution relative est au plus 3/884. B et C fournissent des paires de coûts 52 et 53. Le contrôle d’arithmétique entière certifie le peuplement de la couche de fonds de coût 102. L’expérience ne compte le complément ni à 52 ni à 49.

## Identité et conditions de poursuite

Pour tout n≥4 et tout entier M≥2, une translation des entrées stabilise E_q pour q≥1. Elle reprogramme les tables recevant une entrée traduite et un éventuel complément d’une sortie primaire coûte au plus un. Par involution, elle permute donc séparément les couches M et M+1. Le changement de variables par translation des trois pivots transporte le basculement du sommet 111 sur chacun des huit sommets. La translation extérieure change la face de lecture v. Pour une source F=R⊕u avec u=F(·,0), ces deux moyennes indépendantes donnent d⁺(u)/8 et (−1)^|u|ρ_R. On obtient pour tout le passage

    Δ=(1/8)Σ_R ρ_R C_R,
    Σ_R |C_R| ≤ Σ_R Σ_{u∈A_R} d⁺(u) ≤ 8(V_M−V_{M−1}).

Le critère nécessaire et suffisant est −2τ−D_bas≤D_haut≤2τ−D_bas pour τ=1/(48√k), les deux sommes étant déjà divisées par 8V_M. La somme des classes |ρ_R|≤τ a valeur absolue au plus τ(V_M−V_{M−1})/V_M. Une borne |D_haut|≤τ suffirait. D_haut couvre toutes les classes hautes, dont des classes de A. r_U relève d’un autre découpage, au minterme fixé, sur les fonctions complémentaires de U. Les deux objets ont des poids et des domaines différents.

Une borne suffisante est J=Σ_{|ρ_R|>τ}|C_R|≤V_M/(6√k). Après appariement des deux signes dans une classe, chaque arête survivante garde son étiquette (u,a). Injecter ⌈6√k⌉ copies de chacune de ces arêtes dans E_M serait suffisant. Le codage des fonds de A dispose d’un autre domaine.

Une autre voie suffisante conserve le même rayon. Pour chacun des binom(n,3) triples de pivots I, refaire les classes et apparier autant d’arêtes de signes opposés que possible. Une permutation de coordonnées transporte toute la décomposition, y compris le seuil |ρ_R|>τ. Chaque classe laisse |C_R| arêtes, quel que soit l’appariement choisi. Le total J_I vaut donc J pour tout I. Si m(F) compte les incidences survivantes (I,a) de source F, compter les mêmes incidences d’abord par source puis par triple donne Σ_{F∈E_M}m(F)=binom(n,3)J. Une moyenne de m(F) sur E_M au plus binom(n,3)/(6√k) implique la borne suffisante sur J. Une borne uniforme de cette taille, ou des exceptions de contribution totale contrôlée, constituerait un moyen d’y parvenir. Le double comptage est démontré. L’estimation des incidences reste à établir aux longueurs demandées et peut dépendre, pour la forme uniforme, du choix des appariements.

## Réfutations et portée vers la magnification

À n=M=4 et k=1, le solde du passage entier donne 1 312/13 624=164/1 703>1/24. En entiers, 576·1 312²=991 494 144>185 613 376=13 624². Pour les paramètres de C-238, 2^(4β)/(4c)≤1/2, d’où M=−5 à n=4. Le témoin réfute l’extension à chaque rayon M≥n. C-243 a son propre témoin au calendrier, à n=M=49, et son propre dénominateur. Réfuter C-238 requiert un couple fixe (c,β) et une violation stricte du test sur V_M à chaque longueur recevable au-delà d’un même n₀. Prouver C-238 exige des longueurs arbitrairement grandes pour chaque couple fixé. Les deux repères finis ne décident pas ces quantificateurs.

Les paires entièrement dans E_M s’annulent. Comme T change les coûts d’au plus trois, les six passages (0,1), (0,2), (0,3), (1,1), (1,2), (2,1) donnent ensemble le solde de C-208. Les six estimations au sixième du seuil suffiraient à des longueurs communes. Leurs signes permettent aussi des compensations. C-208 ne contrôle que le rang un du certificat de collision C-169, qui exige également les corrélations supérieures. C-238, C-208 et C-169 restent ouvertes.

Le théorème 1.4 d’Oliveira, Pich et Santhanam exige, pour sa constante universelle c≥1, un même ε>0 tel que, pour tout β>0 suffisamment petit, Gap-MCSP[2^(βn)/(cn),2^(βn)] échappe aux circuits généraux de taille N^(1+ε), N=2ⁿ. Cet énoncé sur la taille totale des séparateurs de la promesse entraînerait NP ⊄ P/poly et donc P ≠ NP. Le cycle établit des résultats sur une distribution de fonctions et ses coûts adjacents. La prémisse du théorème demeure ouverte. [Article original, théorème 1.4, p. 6](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf#page=6)

La réponse du rédacteur traite les objections sur les marqueurs, les domaines de translation et les deux résidus. L’audit ne relève aucune correction scientifique bloquante dans les énoncés ainsi précisés.
