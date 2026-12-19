# Registre des affirmations mathématiques

Cette vue présente la dernière qualification de chaque affirmation. SQLite conserve les versions, les auteurs et les empreintes des pièces. Les catégories et les niveaux de preuve du laboratoire répondent à deux questions distinctes.

ID | Affirmation | Statut | Cycle | Hypothèse
--- | --- | --- | --- | ---
[C-001](#c-001) | c(A) + c(B) = c(A ∪ B) + c(A ∩ B). | Résultat reproduit | CYC-0001 | —
[C-002](#c-002) | c(A) + c(B) = c(A ∪ B) pour tous A et B. | Réfuté | CYC-0001 | HYP-0001
[C-003](#c-003) | Le compte exact des solutions se calcule en temps déterministe 2^O(w) poly(taille de l’entrée). | Résultat reproduit | CYC-0002 | HYP-0002
[C-004](#c-004) | L’indépendance deux à deux des trois conditions permet de multiplier leurs probabilités de succès. | Réfuté | CYC-0002 | —
[C-005](#c-005) | Le comptage exact CNF-XOR admet un algorithme paramétré par la largeur de la décomposition d’incidence. | Fait établi | CYC-0002 | —
[C-006](#c-006) | Pour tout n ≥ 3, le minimum sur les arbres de la largeur d’interface de Fₙ vaut ⌈2n/3⌉ et toute clé des deux côtés de chaque coupure a un compte positif. | Résultat reproduit | CYC-0003 | HYP-0003
[C-007](#c-007) | Il existe un polynôme p tel que toute 3-CNF admet un arbre où chaque table des clés positives contient au plus p(L) enregistrements. | Réfuté | CYC-0003 | —
[C-008](#c-008) | Sur la famille promise Fₙ, le compte exact vaut Σₖ C(n,k)·2^(m−C(k,2)) et se calcule par un seul algorithme déterministe en temps polynomial en L. | Résultat reproduit | CYC-0003 | —
[C-009](#c-009) | La prémisse de magnification du théorème 1.4 pour Gap-MCSP entraîne NP ⊄ P/poly, donc SAT ∉ P. | Fait établi | CYC-0003 | —
[C-010](#c-010) | Dans la révision étudiée de p-np2, le théorème close produit la séparation du modèle sous l’hypothèse R. | Fait établi | CYC-0003 | —
[C-011](#c-011) | L’axiome de taille de DominicBreuker serait vrai pour tous les circuits de la longueur qu’il choisit. | Réfuté | CYC-0003 | —
[C-012](#c-012) | Sur les espaces binaires finis, la fibre satisfaisante d’une case parent est en bijection avec la réunion disjointe des produits des fibres enfants pour les indices joints qui se restreignent à cet indice parent. | Résultat reproduit | CYC-0002 | —
[C-013](#c-013) | Il existe une constante c telle que toute 2-CNF admette un arbre de clauses dont la largeur d’interface est au plus c·log₂(N+1). | Réfuté | CYC-0002 | —
[C-014](#c-014) | Sur F₃ et deux arbres de F₄, le prototype de CYC-0002 rend respectivement 45, 545 et 545 ; sa plus grande table a respectivement 4, 8 et 16 cases, toutes positives. | Résultat reproduit | CYC-0003 | —
[C-015](#c-015) | Pour toute promesse Gap-MCSP[a,b] du cycle et tout séparateur général correct D, chaque table OUI possède un certificat affine de codimension ≤ q(D)+1 ; q(D) ≥ max(0,N−1−⌊log₂ M(n,b)⌋). | Résultat reproduit | CYC-0005 | HYP-0005
[C-016](#c-016) | Pour une fonction booléenne totale, en tout point, la codimension d’un certificat de parité est au plus sa complexité multiplicative augmentée de un. | Fait établi | CYC-0005 | —
[C-017](#c-017) | Pour Gap-MCSP[0,1] à n=3 dans le modèle du cycle, il y a 5 tables OUI, 33 hors promesse et 218 NON. | Résultat reproduit | CYC-0005 | —
[C-040](#c-040) | Toutes les 2-CNF admettent des supports de bord d’au plus max(1,2b²) clauses et une fusion en O((s+1)³ log(s+2)) opérations de mots. | Résultat reproduit | CYC-0004 | HYP-0004
[C-041](#c-041) | Pour chaque constante c fixée, les quatre opérations sur les supports d’une 3-CNF sont polynomiales si un ensemble de taille ≤c log₂(N+2) rencontre chaque clause ternaire normalisée. | Résultat reproduit | CYC-0004 | —
[C-042](#c-042) | Pour toute 3-CNF et tout arbre fourni, une fusion de deux ROBDD polynomiaux peut toujours matérialiser en temps polynomial en N le ROBDD exact sur les variables du bord parent, dans un ordre de sortie choisi librement. | Réfuté | CYC-0004 | —
[C-043](#c-043) | Pour chacune des 3-CNF compteur-multiplexeur du générateur CYC-0004, un arbre en peigne sur les mêmes clauses a largeur au plus 3q+7 et permet des fusions par tables en temps polynomial. | Résultat reproduit | CYC-0004 | —
[C-044](#c-044) | Pour tous c≥1 et 0<β<1 fixés, aux seuils a=⌊2^(βn)/(cn)⌋ et b=⌊2^(βn)⌋, chaque séparateur correct possède au moins N−O(n·2^(βn))=N−o(N) portes non affines. | Résultat reproduit | CYC-0005 | —
[C-045](#c-045) | Pour tout séparateur correct, la somme sur les tables OUI des codimensions minimales de leurs certificats affines acceptants est au plus q(D)+1. | Réfuté | CYC-0005 | —
[C-046](#c-046) | Pour tout séparateur correct et tout point OUI, il existe un certificat affine acceptant de codimension au plus q(D). | Réfuté | CYC-0005 | —
[C-047](#c-047) | Pour chaque table OUI t₀, la promesse affaiblie qui exige seulement son acceptation et le rejet de tous les NON admet un séparateur de taille totale au plus 2N−1. | Résultat reproduit | CYC-0005 | —
[C-048](#c-048) | Pour tout séparateur correct D de Gap-MCSP et tout ensemble non vide de tables OUI Y, κᵦ(Y) ≤ 2^vᴅ(Y) et κᵦ(Y)·2^max(0,N−q(D)−1) ≤ \|Eᵦ\|. | Résultat reproduit | CYC-0007 | HYP-0007
[C-049](#c-049) | Avec Y=E₀, le minimum de blocs admissibles vaut deux pour (n,a,b)=(2,0,0) et (3,0,1). Sur le DAG à six portes non affines de CYC-0005, exactement une porte a ses deux fils variables sur les cinq tables OUI. | Résultat reproduit | CYC-0007 | —
[C-050](#c-050) | Aux seuils de magnification et pour S={0,e₁,…,eᴺ}, le gain B(κᵦ(S))−B(1) sur le minorant ponctuel au même M vaut (1−β)n+O(log n). La valeur de log₂ κᵦ(S) a la même asymptotique. | Résultat reproduit | CYC-0007 | —
[C-051](#c-051) | Dans la borne de volume de CYC-0007, on peut toujours remplacer q(D) par vᴅ(Y). | Réfuté | CYC-0007 | —
[C-052](#c-052) | Pour tout séparateur correct, κᵦ(Y) ≤ 2ʷ où w compte ses portes non affines dont la sortie varie sur Y. | Réfuté | CYC-0007 | —
[C-053](#c-053) | Sur la promesse intérieure n=3, a=b=2, M=152 et le simplexe de neuf tables admet exactement deux blocs au minimum. Les minorants de volume sont 0 et 1. | Résultat reproduit | CYC-0007 | —
[C-059](#c-059) | Sur le témoin de dix lampes à 21 clauses de CYC-0029 et sur sa variante à 28 clauses couvrant les huit signes du trio (1,4,7), le moteur non modifié de CYC-0006 répond respectivement OUI et NON. Dans les deux cas la largeur induite est 5 et la plus grande table compte 32 cases. | Résultat reproduit | CYC-0029 | —
[C-060](#c-060) | La règle CYC-0006 choisit son arbre et son format en temps polynomial sur toute entrée. Son calcul exact des supports est polynomial pour toute 2-CNF et pour les 3-CNF dont le graphe primal a largeur au plus k. | Résultat reproduit | CYC-0006 | HYP-0006
[C-061](#c-061) | Pour le compteur-multiplexeur de CYC-0004, la règle sans métadonnées construit un arbre et tous ses supports en temps polynomial, sous toute permutation des clauses, des littéraux et des noms de variables. | Résultat reproduit | CYC-0006 | —
[C-062](#c-062) | Sur toute 3-CNF, la règle CYC-0006 peut matérialiser ses supports exacts en temps polynomial en N. | Réfuté | CYC-0006 | —
[C-063](#c-063) | Pour la famille ternaire des parités privées par paire et pour tout arbre binaire de clauses, un bord possède au moins 2^⌈2n/3⌉ clés prolongeables distinctes. | Résultat reproduit | CYC-0006 | —
[C-064](#c-064) | Aux deux présentations testées de la famille des parités à 128 bits, le moteur à drapeau universel termine avec huit cellules au plus par table et 455 168 inspections. Sur les triplets positifs à 16 variables, il produit une table non constante de 65 536 cellules. | Résultat reproduit | CYC-0006 | —
[C-065](#c-065) | Pour tout choix autorisé d’un fil par porte, le nombre L de codes occupés sur Y est égal au nombre minimal κᵦ(Y) de blocs admissibles. | Réfuté | CYC-0007 | —
[C-066](#c-066) | Pour tout c≥1 et chaque 0<β≤1/4 fixés, à des longueurs admissibles arbitrairement grandes, tout test général de taille totale au plus nN distingue la loi des tables faciles masquées de l’uniforme avec avantage au plus 1/4. | Conjecture | CYC-0009 | HYP-0009
[C-067](#c-067) | Si le lemme distributionnel de CYC-0009 tient, tout séparateur de Gap-MCSP aux mêmes paramètres et longueurs retenues suffisamment grandes a plus de N log₂ N portes totales. | Résultat reproduit | CYC-0009 | —
[C-068](#c-068) | Un masque affine indépendant rend uniforme la parité sur I si \|I\| est impair ou si le XOR des adresses de I est non nul. Sinon la parité coïncide avec celle de la table de base. | Résultat reproduit | CYC-0009 | —
[C-069](#c-069) | À n=3 et m=2, la variation totale de la loi masquée par rapport à la loi uniforme vaut 13/76, et à m=1 elle vaut 3/4. | Résultat reproduit | CYC-0009 | —
[C-070](#c-070) | Sur le cas fini n=3 et m=1, toute parité de coordonnées distingue la loi masquée de l’uniforme avec avantage au plus 1/4. | Réfuté | CYC-0009 | —
[C-080](#c-080) | La tentative locale du cycle 8 calcule en temps polynomial une CNF exacte ou signale un dépassement de largeur. Lorsqu’elle atteste la non-constance, ses deux mots sont des certificats valides. | Résultat reproduit | CYC-0008 | HYP-0008
[C-081](#c-081) | Pour les triplets positifs, la projection conserve les seules clauses entièrement visibles sur tout arbre. Pour la famille complète et le plan de CYC-0006, chaque support non constant se code par un intervalle lexicographique de triplets sur son bord. | Résultat reproduit | CYC-0008 | —
[C-082](#c-082) | Pour toute 3-CNF, tout support prolongeable sur l’arbre sélectionné par CYC-0006 possède une CNF explicite de taille polynomiale en la longueur d’entrée sur les seules coordonnées du bord. | Réfuté | CYC-0008 | —
[C-083](#c-083) | Au nœud de référence à 16 bits, les 52 clauses de CYC-0008 décrivent exactement 34 052 affectations acceptées parmi 65 536 sur l’arbre de CYC-0006. | Résultat reproduit | CYC-0008 | —
[C-084](#c-084) | Le masquage produit une composante pivot uniforme indépendante du syndrome, dont la loi est pondérée par les fonctions distinctes de chaque classe. Pour tout budget s, Δ_T(s)≤Δ_Q(s) et Δ_Q(s)≤Δ_T(s+2N−n−2). | Résultat reproduit | CYC-0009 | —
[C-085](#c-085) | Tout test qui dépend seulement d’un ensemble fixé d’adresses affinement indépendantes a un avantage exactement nul après masquage. | Résultat reproduit | CYC-0009 | —
[C-086](#c-086) | Un même DAG de 16 portes atteint exactement le maximum d’avantage de 3/4 pour m=1 et 13/76 pour m=2, sur tous les tests extérieurs d’au plus 24 portes. | Résultat reproduit | CYC-0009 | —
[C-087](#c-087) | Pour chaque couple c,β fixé dans le régime de CYC-0009, la variation totale de la loi des tables masquées et de la loi uniforme tend vers 1, également après passage au quotient affine. | Résultat reproduit | CYC-0009 | —
[C-088](#c-088) | Pour tout c≥1, tout 0<β≤1/4 et à chaque longueur admissible de CYC-0009, tout DAG de taille au plus nN a un avantage au plus 1/4. | Réfuté | CYC-0009 | —
[C-089](#c-089) | À tout budget s, l’avantage maximal d’un test du quotient affine est au plus celui d’un test sur les tables avec le même budget. | Réfuté | CYC-0009 | —
[C-090](#c-090) | À c≥1 et 0<β≤1/4 fixés, des longueurs n arbitrairement grandes vérifient m≥n et Bₙ+Rₙ≤1/4 pour les deux maxima de distinction du quotient affine séparés par un masque quadratique uniforme. | Conjecture | CYC-0011 | HYP-0011
[C-091](#c-091) | Le lemme de CYC-0011 implique le contrôle du quotient au même budget et, aux grandes longueurs retenues, une borne stricte >N log₂ N sur la taille totale de tout séparateur correct de Gap-MCSP[a,b]. | Résultat reproduit | CYC-0011 | —
[C-092](#c-092) | Sur les syndromes à n=3, les maxima B,R au budget 24 valent 1/2,1/2 pour m=1 et 5/38,3/38 pour m=2. | Résultat reproduit | CYC-0011 | —
[C-093](#c-093) | Après le masque quadratique uniforme, toutes les coordonnées de syndrome de poids d’adresse deux sont conjointement uniformes. Tout DAG qui ne lit que ces coordonnées a un écart résiduel nul. | Résultat reproduit | CYC-0011 | —
[C-094](#c-094) | À chaque couple c,β fixé du cycle, la variation totale entre la loi η après lissage quadratique et la loi uniforme du quotient tend vers 1. | Résultat reproduit | CYC-0011 | —
[C-095](#c-095) | Pour tout ensemble J de k adresses hors pivots et m≥nk, chaque profil z du syndrome sur J a sous ν une probabilité au moins \|Eₘ₋ₙₖ\|/(2ᵏ\|Eₘ\|). | Résultat reproduit | CYC-0011 | —
[C-096](#c-096) | L’avantage direct sur le quotient est toujours égal à la somme des deux maxima B et R, y compris sur les calibrations du cycle. | Réfuté | CYC-0011 | —
[C-100](#c-100) | La règle gelée lit les clauses d’un nœud, rend une description exacte ou refuse en temps polynomial. Sur le bloc de parité gardée de CYC-0008 elle rend, pour tout n≥3, deux branches à une équation avant la projection des descendants. | Résultat reproduit | CYC-0010 | HYP-0010
[C-101](#c-101) | La règle de CYC-0010 reconnaît toute 3-CNF dont le support à un nœud du sélecteur est une parité gardée. | Réfuté | CYC-0010 | —
[C-102](#c-102) | La condensation de privées ayant les mêmes quatre occurrences restitue la chaîne du premier masque. Introduire une copie égale dans deux occurrences rend la condensation inopérante et le compilateur refuse. | Résultat reproduit | CYC-0010 | —
[C-103](#c-103) | Déterminer si le support est exactement x=y est coNP-difficile, sous promesse que le support vaut x=y ou le cube sur ces deux bits, même si la formule entière est satisfaisable. | Résultat reproduit | CYC-0010 | —
[C-120](#c-120) | Sur toute 3-CNF explicite, la tentative de CYC-0012 termine en temps polynomial et préserve exactement chaque affectation du bord sur succès. Elle fait au plus p+1 tours si p noms privés sont actifs au départ. | Résultat reproduit | CYC-0012 | HYP-0012
[C-121](#c-121) | Au bloc exact de la chaîne gardée, tout arbre privé de copies signées cohérentes d’un sélecteur conserve le succès. La variante à deux équations ternaires par liaison donne aussi les deux branches attendues. | Résultat reproduit | CYC-0012 | —
[C-122](#c-122) | La règle gelée de CYC-0012 détecte les copies privées de la chaîne gardée pour tout encodage 3-CNF des liaisons qui préserve la relation du bloc. | Réfuté | CYC-0012 | —
[C-123](#c-123) | Une chaîne OU/ET réalise la parité gardée à un nœud sélectionné où le bloc n’impose aucune constante ni égalité ou opposition entre deux noms distincts. La règle refuse pour tout n≥3. | Résultat reproduit | CYC-0012 | —
[C-124](#c-124) | À c=1, β=1/4, n=m=49, on a simultanément B₄₉≥1−170569/2⁴⁸ et R₄₉≥1−165816/2¹⁰³⁵. | Résultat reproduit | CYC-0011 | —
[C-125](#c-125) | Le test de rang sur des blocs 32×32 et les tests de cubes de C certifient à n=m=49 un minorant de R₄₉ de 1−49/2⁶⁴−552769350/2¹²⁸. | Résultat reproduit | CYC-0011 | —
[C-126](#c-126) | Aux seuils du cycle et à chaque longueur avec m≥n pour chaque couple permis, la somme des deux maxima Bₙ+Rₙ est au plus 1/4. | Réfuté | CYC-0011 | —
[C-127](#c-127) | Les deux distances de variation de la projection mixte en k paires et k cubiques minorent simultanément Bₙ et Rₙ, et son support est plein pour m≥n. | Résultat reproduit | CYC-0011 | —
[C-128](#c-128) | Dès m≥2p, Bₙ≤1−\|Eₘ₋₂ₚ\|/\|Eₘ\|, où p=binom(n,2). | Résultat reproduit | CYC-0011 | —
[C-129](#c-129) | Pour m≥d=2·binom(n,2)+3·binom(n,3), la projection de ν sur les coefficients quadratiques et cubiques domine θ fois l’uniforme, θ=\|Eₘ₋d\|/\|Eₘ\|. Les deux écarts sur cette projection sont au plus 1−θ à la même longueur. | Résultat reproduit | CYC-0011 | —
[C-130](#c-130) | Les règles de lignes quadratiques et cubiques de n=49, prolongées avec les mêmes conditions, acceptent avec certitude les fonctions faciles correspondantes à chaque longueur admissible avec m≥n. | Réfuté | CYC-0011 | —
[C-131](#c-131) | À n=44, m=1, les deux maxima exacts sont B=1−947/2⁹⁴⁶ et R=1−2^(946−r), avec r=2⁴⁴−45. | Résultat reproduit | CYC-0011 | —
[C-132](#c-132) | À n=m=49, le ET des deux témoins quadratique et cubique distingue directement ν de U avec avantage au moins 1−(170569/2⁴⁸)(165816/2¹⁰³⁵). | Résultat reproduit | CYC-0011 | —
[C-133](#c-133) | Pour chaque c,β fixé et à toute longueur suffisamment grande, les deux règles de lignes quadratiques et cubiques prolongées de n=49 rejettent ensemble une masse au moins θₙ(1−o(1))>0 sous ν. | Résultat reproduit | CYC-0011 | —
[C-134](#c-134) | Sur les 19 clauses du bloc à trois données, le port 4 est le seul port dont les deux tranches du support projeté sont affines. | Résultat nouveau candidat | CYC-0012 | —
[C-135](#c-135) | Dans la branche de garde fixée d’un bloc de 3-CNF, l’enveloppe affine du support suffit toujours à reconnaître exactement les mots prolongeables. | Réfuté | CYC-0012 | —
[C-136](#c-136) | Le second membre fixé et les recouvrements de toutes les paires et de tous les triplets de lignes déterminent toujours la satisfaisabilité d’un système de parités circulant. | Réfuté | CYC-0002 | —
[C-137](#c-137) | Pour un bord fourni d’au moins quatre bits, la projection symbolique, le filtrage par marges et la comparaison des supports décident exactement la présence d’une parité gardée sur toutes les autres coordonnées, intacte ou privée d’un seul mot. Les paramètres et l’éventuel mot sont uniques sur cette famille. | Résultat reproduit | CYC-0013 | HYP-0013
[C-138](#c-138) | La campagne sur les chaînes de 3 à 128 données retrouve les 42 diagnostics et les mots amputés des deux branches. À 128 données le maximum est de 383 nœuds accessibles au bord et 64 247 nœuds alloués au total. | Résultat reproduit | CYC-0013 | —
[C-139](#c-139) | Le seul nombre de mots acceptés au bord suffit à certifier une parité gardée intacte ou privée d’un seul mot. | Réfuté | CYC-0013 | —
[C-140](#c-140) | Si l’on observe seulement l’appartenance d’un mot au support, certifier un modèle de parité gardée intact connu, sous la promesse d’au plus une omission, exige dans le pire cas d’interroger chacun de ses mots admis. | Résultat reproduit | CYC-0013 | —
[C-141](#c-141) | Le sélecteur connaissant le motif retrouve un unique bloc exact et le rôle signé de la garde sur les 24 montages irréguliers. Aucun bloc sur les 24 décors seuls. | Résultat reproduit | CYC-0013 | —
[C-142](#c-142) | Le repérage par rupture des degrés binaires et complément de clique suffit à retrouver le bloc après tout remplacement du décor historique par les décors connexes étudiés. | Réfuté | CYC-0013 | —
[C-143](#c-143) | Le sélecteur par portes de la fiche 45 continue de retrouver le bloc lorsque le deuxième étage est recâblé de q = p XOR C vers C = p XOR q et que la garde reste attachée à q. | Réfuté | CYC-0013 | —
[C-144](#c-144) | Sur les 32 paires de compteurs d’origine et recâblés des graines 0 à 23 et 128 à 135, la recherche des petits groupes connexes à quatre ports suivie de la projection exacte restitue les indices plantés et le rôle signé comme unique résultat. | Résultat reproduit | CYC-0013 | —
[C-145](#c-145) | Pour tous c≥1 et 0<β≤1/4 fixés et tout entier n₀≥4, il existe n≥n₀ tel que m=⌊2^(βn)/(cn)⌋−n−1≥n et 2(D₁+D₂)≤K A sur le même histogramme de la projection mixte. | Conjecture | CYC-0015 | HYP-0014
[C-146](#c-146) | Sur la projection mixte, les deux maxima valent exactement D₁/(2KA) et D₂/(2KA). Leur somme est une condition nécessaire du critère de CYC-0011 aux mêmes longueurs. | Résultat reproduit | CYC-0015 | —
[C-147](#c-147) | Pour tout profil (z,y), sa fibre dans Eₘ a le même effectif que celle de (z⊕y,y). À yᵢ=1 dans toute fibre cubique occupée, chaque valeur de Zᵢ a masse conditionnelle 1/2. | Résultat reproduit | CYC-0015 | —
[C-148](#c-148) | À n=6, la somme des deux variations totales projetées vaut 115/82 à m=1 et 1565/1222 à m=2. | Résultat reproduit | CYC-0015 | —
[C-149](#c-149) | Le support plein, la marginale cubique uniforme, la symétrie par permutation des indices et l’involution (z,y)↦(z⊕y,y) suffisent à rendre Z conjointement uniforme sachant Y=1ᵏ. | Réfuté | CYC-0015 | —
[C-150](#c-150) | Sur le bloc de deux oxygènes voisins de la glace idéale, trois protons proches sur les six liaisons extérieures suffisent toujours pour prolonger le bord. | Réfuté | CYC-0013 | —
[C-151](#c-151) | Une collection de quartets phylogénétiques résolus est toujours affichable par un même arbre si chaque paire de quartets est affichable. | Réfuté | CYC-0002 | —
[C-154](#c-154) | Sur une 3-CNF explicite, la tentative de CYC-0014 conserve le support de chaque mot du bord et termine en temps polynomial avec trois ports et un plafond de privés fixe ou logarithmique. Elle peut rendre un refus. | Résultat reproduit | CYC-0014 | HYP-0015
[C-155](#c-155) | Pour toute longueur n≥3, le montage OU/ET gardé de CYC-0014 est reconnu à son nœud désigné en deux branches et sa racine accepte. Le fichier historique comporte 74 clauses, dont 19 au nœud, et 12 des 16 mots y sont admis. | Résultat reproduit | CYC-0014 | HYP-0015
[C-156](#c-156) | Toute 3-CNF de support local égal à une parité gardée peut être reconnue en augmentant suffisamment le plafond du détecteur à trois ports de CYC-0014 avant son secours de largeur trois. | Réfuté | CYC-0014 | —
[C-157](#c-157) | Sur les 24 décors recâblés de CYC-0013, les deux certificats à trois ports retrouvent les 19 indices et les rôles signés. Sur les 28 blocs renforcés de CYC-0014, le prétraitement séparé par autarcie de deux privés permet ensuite de retrouver les deux branches. | Résultat reproduit | CYC-0014 | HYP-0015
[C-158](#c-158) | Sur six câblages anonymisés à une dérivation, le détecteur retrouve les 19 clauses, le rôle signé et la liaison comme unique explication. Les deux leurres sont refusés. | Résultat reproduit | CYC-0014 | —
[C-159](#c-159) | Après raccordement d’un fil intérieur à une variable du décor, remplacer les 19 clauses par leur seule parité gardée sur quatre ports préserve toujours les réglages du montage. | Réfuté | CYC-0014 | —
[C-160](#c-160) | La correction d’un profil coûte au plus k+2 portes et son addition à une fonction coûte au plus k+3. Seules les classes additives partielles contribuent aux deux écarts signés, et leur somme de variations vaut (1−λ) fois celle du résidu. | Résultat reproduit | CYC-0015 | —
[C-161](#c-161) | À c=1, β=1/4, n=52, m=104, chaque profil contient au moins 106 ∑_{j=0}^{38} binom(1301,j) fonctions distinctes. Ce nombre minore aussi le nombre de classes complètes. | Résultat reproduit | CYC-0015 | —
[C-162](#c-162) | Pour chaque c≥1 et 0<β≤1/4 fixés, à tout n assez grand et uniformément en le profil étiqueté p, le logarithme binaire du nombre de fonctions de Eₘ de profil p est Θ(m log₂ m). | Résultat reproduit | CYC-0015 | —
[C-163](#c-163) | Pour toute boule Eₘ du modèle à n≥4, la somme des deux variations projetées ≤1/4 impose une fraction λ≥7/8 de fonctions en classes additives complètes. | Réfuté | CYC-0015 | —
[C-164](#c-164) | À n=m=4, le critère des collisions certifie le seuil 1/4 avec X₁=22445/355927 et X₂=149769/2900209. | Résultat reproduit | CYC-0015 | —
[C-165](#c-165) | Dans toute sous-famille symétrique de Eₘ, un logarithme d’effectif Θ(m log₂ m) uniformément pour chaque profil garantit la somme des deux variations ≤1/4 à des longueurs arbitrairement grandes. | Réfuté | CYC-0015 | —
[C-166](#c-166) | Sur les six montages à deux liaisons, la recherche par groupe et choix de quatre ports retrouve exactement le bloc attendu et ses deux liaisons parmi les réponses ; quatre montages ont une seule réponse. | Résultat reproduit | CYC-0014 | —
[C-167](#c-167) | Un réglage extérieur est toujours réalisable dès que chacune de ses lampes, prise séparément, peut prendre la valeur demandée pour les mêmes quatre ports. | Réfuté | CYC-0014 | —
[C-168](#c-168) | Sur le compteur planté de la formule à 40 lampes, le résumé extérieur consiste en deux termes de 20 littéraux ; il autorise exactement 2 097 151 des 2 puissance 40 réglages. | Résultat reproduit | CYC-0014 | —
[C-169](#c-169) | Pour tout c≥1, tout 0<β≤1/4 fixé et tout n₀≥4, il existe n≥n₀ avec m=⌊2^(βn)/(cn)⌋−n−1≥n tel que X=K Pr[Y(F)=Y(G)]−1≤1/16. | Conjecture | CYC-0017 | HYP-0017
[C-170](#c-170) | La loi du poids total J détermine exactement l’excès de collision du profil cubique, égal à ∑_{r=1}^k binom(k,r)bᵣ², où bᵣ est le biais d’une parité de r bits du profil. | Résultat reproduit | CYC-0017 | —
[C-171](#c-171) | Si k≥2 et X≤1/16 sur la boule entière, k(E[ℓ−2J]/ℓ)²+binom(k,2)((E[(ℓ−2J)²]−ℓ)/(ℓ(ℓ−1)))²≤1/16. | Résultat reproduit | CYC-0017 | —
[C-172](#c-172) | À n=m=4, le poids des deux coefficients cubiques a les effectifs (5080,6560,1984) et 97 599 296 paires ordonnées de fonctions ont le même profil sur le premier coefficient. | Résultat reproduit | CYC-0017 | —
[C-173](#c-173) | Des marges cubiques toutes équitables suffisent, pour une sous-famille échangeable de fonctions réalisables au budget du calendrier, à garantir X≤1/16 aux grandes longueurs. | Réfuté | CYC-0017 | —
[C-174](#c-174) | Sur toute sous-famille du budget exact stable par permutation des indices observés et translation de x₂, une somme de variations projetées tendant vers zéro entraîne un excès de collision cubique ≤1/16 à des longueurs arbitrairement grandes. | Réfuté | CYC-0017 | —
[C-175](#c-175) | Sur les cinq réseaux Ih de la campagne, le sens prédit avant la lecture est forcé dans les quinze paires construites et aux soixante premières extinctions aléatoires. Une lecture opposée détruit le seul état restant dans chacun des cinq tests sur un arbre caché. | Résultat reproduit | CYC-0016 | —
[C-176](#c-176) | Dans le modèle de glace testé, vérifier les quotas par oxygène et le bilan de chaque tranche des trois coordonnées suffit toujours à détecter la première observation qui interdit tout prolongement. | Réfuté | CYC-0016 | HYP-0016
[C-180](#c-180) | Sur le DIMACS OU/ET historique, les deux ajouts séparés (7 ∨ ¬8) et (7 ∨ ¬10) préservent les douze modèles du bloc et ses quatre ports. Le compilateur accepte la première présentation et refuse au bloc et à la racine dans la seconde. Le localiseur multibranche retrouve le bloc entier dans chacune. | Résultat reproduit | CYC-0014 | —
[C-181](#c-181) | Il existe un décideur polynomial de la possibilité d’allumer simultanément les deux lampes sur toutes les entrées promises si et seulement si P=NP. Le compilateur produit la table (s,N−s,N−s,s) avec s=#SAT(F) et N=2 puissance n. | Résultat reproduit | CYC-0018 | HYP-0018
[C-182](#c-182) | Les deux effectifs individuels et le nombre total de modèles suffisent toujours à décider s’il existe un double allumage. | Réfuté | CYC-0018 | —
[C-190](#c-190) | Aux nœuds du plan brut, les deux modes de réduction par autarcies privées de CYC-0019 préservent chaque fibre existentielle du bord. Leur temps, et le temps total avec la tentative CYC-0014, sont polynomiaux en la taille de la 3-CNF explicite. | Résultat reproduit | CYC-0019 | HYP-0019
[C-191](#c-191) | Sur chaque bloc annulaire construit, H est l’unique domaine non vide d’une autarcie privée, de taille r. Le mode élargi le retrouve sur la famille uniforme, la recherche par une ancre le retrouve sur les deux familles. Au bloc dispersé, les deux modes gelés refusent malgré les deux branches exactes. | Résultat reproduit | CYC-0019 | HYP-0019
[C-192](#c-192) | Lorsqu’une autarcie privée de taille arbitraire expose un bloc OU/ET à deux branches, une composante obtenue en regroupant les ternaires par un seul littéral suffit toujours à retrouver un tel domaine. | Réfuté | CYC-0019 | —
[C-193](#c-193) | Sur les fichiers canoniques, la réduction par petits domaines rétablit les deux branches du témoin de 117 clauses. Sur l’ajout croisé du fichier de 75 clauses, une suppression unique justifiée par les binaires restantes rétablit les deux branches et SAT à la racine. | Résultat reproduit | CYC-0019 | HYP-0019
[C-194](#c-194) | La loi de J est celle du nombre de voisins où change la différence seconde h de F, en une origine uniforme. La différence entre l’énergie moyenne des origines et X vaut K E_F∑ᵧ(q_F(y)−p_y)². | Résultat reproduit | CYC-0017 | —
[C-195](#c-195) | Si deg h≤2, la loi du profil sous translation de F est uniforme sur Y(F)+im Qₖ. Pour la boule entière, X≤(K−1)δ² où δ mesure deg h>2 ou le défaut de rang des k lignes quadratiques. | Résultat reproduit | CYC-0017 | —
[C-196](#c-196) | Pour tout n≥4,m≥n, chaque vecteur cubique complet a au moins H=4Mℓ \|Eₘ₋ₙ(n−1)\| réalisations dans Eₘ(n), où Mℓ est le nombre de couplages maximums des ℓ indices. Toute couche j compte au moins binom(ℓ,j)H fonctions. | Résultat reproduit | CYC-0017 | —
[C-197](#c-197) | Pour m≥n≥4, les fonctions constantes sur au moins une face zᵢ=0 sont L=2∑_{s=1}^ℓ(−1)^{s+1}binom(ℓ,s)\|Eₘ₋ₛ(n−s)\|. Elles apportent exactement L−2ℓB fonctions à J=0 et 2ℓB à J=1. | Résultat reproduit | CYC-0017 | —
[C-198](#c-198) | La fibre Y=0 a cardinal au moins \|Eₘ(n−1)\|+2\|Eₘ₋₁(n−1)\|−2\|Eₘ₋₁(n−2)\|. | Résultat reproduit | CYC-0017 | —
[C-199](#c-199) | Pour toute boule Eₘ(n), X≤1/16 impose que l’énergie moyenne du profil sous translation d’une fonction tirée de cette boule soit au plus 1/16. | Réfuté | CYC-0017 | —
[C-200](#c-200) | Si m=o(n), la loi entière vérifie Pr[J=0]→1 et X/(K−1)→1. | Résultat reproduit | CYC-0017 | —
[C-201](#c-201) | Pour la conjonction des binaires positives de toutes les paires sur p≥3 interrupteurs, l’optimum du score r+d sur les ensembles fixés vaut p−3 ; le même support se décrit par au plus une variable éteinte. | Résultat reproduit | CYC-0018 | —
[C-202](#c-202) | Il existe une constante C telle que toute image du compilateur de CYC-0018 de longueur N possède un découpage brut avec r+d≤C log₂(N+2). | Réfuté | CYC-0018 | —
[C-203](#c-203) | Sur les DIMACS entiers du tore de 899 clauses et de l’anneau dispersé de 360 clauses, la différence entre les noms actifs et ceux présents dans les binaires propose un seul domaine pour chaque entrée. Les 25 et 11 noms proposés permettent le retrait certifié de 250 et 110 clauses respectivement, y compris après renommage signé. | Résultat reproduit | CYC-0019 | —
[C-204](#c-204) | Sur les mêmes 60 trajectoires de CYC-0016, la propagation locale jusqu’au point fixe refuse au premier rang exact 60 fois. Elle détecte 10 des 15 extinctions construites, et les 15 avec les tranches. | Résultat reproduit | CYC-0020 | —
[C-205](#c-205) | Après propagation des quotas locaux jusqu’à stabilisation, vérifier les trois familles de tranches suffit à détecter toute première extinction du modèle de glace périodique. | Réfuté | CYC-0020 | HYP-0020
[C-206](#c-206) | Le solveur par quotas retrouve un réglage en un flot sur les 4 950 paires, sur leur montage de 29 702 clauses avec les deux sorties allumées et sur le réseau de glace de 27 648 clauses avec une flèche imposée. | Résultat reproduit | CYC-0018 | —
[C-207](#c-207) | Le plan construit par cette version du solveur par quotas respecte le budget C = 1 pour toute CNF. | Réfuté | CYC-0018 | —
[C-208](#c-208) | Pour tout c≥1, tout 0<β≤1/4 fixé et tout n₀≥4, il existe n≥n₀ avec m=⌊2^(βn)/(cn)⌋−n−1≥n et \|Pr[t=1]−1/2\|≤1/(8√k). | Conjecture | CYC-0022 | HYP-0022
[C-209](#c-209) | Pour T(F)=F⊕x₁x₂x₃, si P compte les paires complètes et Uᵢ les fonctions de bit i dont le partenaire sort de la boule, Aᵢ=P+Uᵢ. Le seuil marginal équivaut à 16k(U₀−U₁)²≤A². À m≥3, les fonctions non appariées ont une taille minimale ≥m−2. | Résultat reproduit | CYC-0022 | —
[C-210](#c-210) | À n=m=4, T apparie 3 022 paires non ordonnées, U₀=5 338, U₁=2 242 et A=13 624. | Résultat reproduit | CYC-0022 | —
[C-211](#c-211) | Pour tout n≥4, m≥n, le respect du seuil 16k(U₀−U₁)²≤A² implique U₀+U₁≤A/(4√k). | Réfuté | CYC-0022 | —
[C-212](#c-212) | Pour tout n≥4, m≥n, la famille de couplages de CYC-0017 est stable par T et apporte au moins 2^(ℓ−1)·4Mℓ\|Eₘ₋ₙ(n−1)\| paires complètes distinctes dans la boule, avec ℓ=n−2. À n=52,m=104, ce minorant dépasse 2^342. | Résultat reproduit | CYC-0022 | —
[C-213](#c-213) | Sur une 3-CNF, les classes de formes coordonnées non nulles et identiques du noyau d’incidence fournissent au plus autant de candidats que de noms actifs. Le test d’indicatrice, la résolution des restrictions signées par 2-SAT et la relecture brute donnent en temps polynomial des retraits préservant la projection hors du domaine certifié. | Résultat reproduit | CYC-0021 | HYP-0021
[C-214](#c-214) | Sur les deux masques du tore de CYC-0019, le seul domaine proposé sur le DIMACS entier est celui des 25 auxiliaires. Il certifie 250 retraits sur 1 592 clauses et 275 sur 924. Le bloc garde 12 mots et le fichier entier quatre mots sur les mêmes ports. | Résultat reproduit | CYC-0021 | HYP-0021
[C-215](#c-215) | Le repéreur direct retrouve encore les 25 auxiliaires après tout ajout d’une clause impliquée au masque ternaire qui conserve une autarcie de ce domaine. | Réfuté | CYC-0021 | —
[C-216](#c-216) | Sur le tore ternaire, l’omission d’un seul support distinct pour la proposition puis la relecture entière récupèrent les 25 auxiliaires avec une clause impliquée ou deux copies de cette clause. Avec les deux clauses impliquées de supports distincts testées, aucun domaine ne passe, alors que 252 occurrences sont certifiables sur le domaine fourni. | Résultat reproduit | CYC-0021 | HYP-0021
[C-217](#c-217) | Sur le réseau de période 2, cinq lectures sont le minimum pour une incompatibilité acceptée après propagation et six tranches. À cette taille, les 112 erreurs sont exactement les cinq traversées de même sens de la quatrième coupe coordonnée. Son bilan rend le filtre exact pour zéro à cinq lectures. | Résultat reproduit | CYC-0023 | HYP-0023
[C-218](#c-218) | À n=m=4, les couplages maximums pour le monôme seul, les huit mintermes et les 64 tables de poids impair de E₂(3) ont respectivement 3 022, 5 024 et 5 264 arêtes. | Résultat reproduit | CYC-0022 | —
[C-219](#c-219) | À tous n≥4 et m≥n où le biais respecte le seuil de C-208, les huit mintermes des trois premières entrées permettent un couplage laissant au plus A/(4√k) fonctions non appariées. | Réfuté | CYC-0022 | —
[C-220](#c-220) | Pour chaque classe R(x,z)=F(x,z)⊕F(x,0), où x désigne les trois premières entrées, les 128 masques de poids impair sur x permettent de laisser exactement \|a₀(R)−a₁(R)\| fonctions non appariées, minimum pour toute méthode de couplage utilisant des masques sur x. | Résultat reproduit | CYC-0022 | —
[C-221](#c-221) | Après retrait d'au plus deux variables laissant un graphe de largeur arborescente au plus deux, l'élimination décide exactement le système de quotas normalisés et reconstruit un modèle en temps polynomial. Le critère couvre les règles sur trois positions consécutives d'un cercle, après permutation et changement de signes. | Fait établi | CYC-0024 | HYP-0024
[C-222](#c-222) | Le mode borné par défaut, enrichi de l'élimination à deux voisins et des trois réglages directs, décide toute 3-CNF. | Réfuté | CYC-0024 | —
[C-223](#c-223) | La variante qui sature les unités et paires de littéraux et forme la vue par minimalité pour l’inclusion fonctionne en temps polynomial et chaque domaine accepté certifie une projection exacte hors de ce domaine. | Résultat reproduit | CYC-0025 | HYP-0025
[C-224](#c-224) | Avec la règle qui garde toutes les paires prouvées, poursuivre la réinjection des binaires jusqu’au point fixe conserve le domaine de 25 noms découvert dès le premier passage sur le tore. | Réfuté | CYC-0025 | —
[C-225](#c-225) | Sur chacune des 2^75 sous-familles S du catalogue, la variante minimale retrouve les mêmes 25 auxiliaires comme seul domaine certifié, avec exactement 250 + \|S\| occurrences touchées. | Résultat reproduit | CYC-0025 | HYP-0025
[C-226](#c-226) | Toute augmentation du DIMACS historique par des clauses impliquées de largeur au plus trois sur ses 71 noms conserve H parmi les candidats de la variante minimale. Celle-ci certifie H exactement si ce domaine admet encore une autarcie brute. | Résultat reproduit | CYC-0025 | HYP-0025
[C-227](#c-227) | Après extension conservatrice du tore par des variables fraîches, tout ajout impliqué conservant une autarcie sur H laisse H parmi les domaines proposés par la variante minimale. | Réfuté | CYC-0025 | —
[C-228](#c-228) | Pour toute période paire n ≥ 4, huit lectures incompatibles passent la propagation locale répétée, les trois familles de tranches historiques, la coupe de parité et les fibres de la quatrième coordonnée j. | Résultat reproduit | CYC-0026 | HYP-0026
[C-229](#c-229) | Pour toute période paire assez grande, la propagation suivie des tranches historiques, de la quatrième coupe de parité et de chacune des tranches de j détecte toutes les prescriptions incompatibles. | Réfuté | CYC-0026 | —
[C-230](#c-230) | Pour tout c≥1 et 0<β≤1/4 fixés et tout n assez grand, si M=⌊2^(βn)/(cn)⌋−n−1 et s=⌊M/512⌋, V_s/V_M<2^(−5M log₂ M/384). En particulier \|D_s\|/V_M est inférieur à cette borne. | Résultat reproduit | CYC-0022 | —
[C-231](#c-231) | Pour chaque couple fixé du calendrier et tout n assez grand, il existe s<r≤M tel que (Vᵣ−Vᵣ₋₃)/Vᵣ≥1−M^(−1/96), où s=⌊M/512⌋. | Résultat reproduit | CYC-0022 | —
[C-232](#c-232) | Au point (c,β,n)=(1,1/4,52), V₁₂/V₁₀₄<2⁻¹⁴³. La contribution signée des fonctions de taille au plus 12, divisée par V₁₀₄, satisfait la même majoration en valeur absolue. La couverture de la boule garantie par les paires de C-212 dépasse 2⁻¹⁶⁰⁰. | Résultat reproduit | CYC-0022 | —
[C-233](#c-233) | Pour tout n≥4 et m≥1, Dₘ/Vₘ=1−2μ/(n−2), où μ est, sous F uniforme dans Eₘ(n), l’influence totale moyenne de la parité des quatre restrictions de F aux deux premières entrées. Elle égale le premier moment moyen du spectre de Walsh de cette parité prise en signe. | Résultat reproduit | CYC-0022 | —
[C-234](#c-234) | Sur la loi uniforme de H=Q∪(e₃+Q), les deux cosets de quadratiques ont des signes opposés et le même effectif. La somme des valeurs absolues des déséquilibres par signature R de trois pivots vaut \|H\|, tandis que leur somme signée est nulle. | Résultat reproduit | CYC-0022 | —
[C-235](#c-235) | Au couple (c,β)=(1,1/4) on a V₁₂(52)/V₁₀₄(52)<2⁻¹⁸⁰ et V₂₅(80)/V₁₃₀₂₆(80)<2⁻⁷⁸²⁵. La couverture de E₁₀₄(52) garantie par les paires de C-212 est supérieure à 2⁻¹¹⁷⁹, donc le biais signé en valeur absolue y est inférieur à 1−2⁻¹¹⁷⁹. | Résultat reproduit | CYC-0022 | —
[C-236](#c-236) | À n=52,m=104 sur les sept premières variables, puis à n=80,m=13 026 sur toutes les variables, les classes de trois pivots rencontrant H=Q∪(e₃+Q) sont entièrement remplies dans la boule. Leur réunion contient exactement 2³¹ puis 2³²⁴³ fonctions, avec d_R=0 pour chaque classe. Dans H seul, la somme des valeurs absolues vaut 2³⁰ puis 2³²⁴², et le solde signé est nul. | Résultat reproduit | CYC-0022 | —
[C-237](#c-237) | Sur toute sous-famille uniforme de Eₘ(n) stable par permutations et translations des entrées, un biais marginal cubique nul entraîne X≤1/16 pour le profil de k coordonnées, à toute grande longueur du calendrier. | Réfuté | CYC-0022 | —
[C-238](#c-238) | Pour tout c≥1, tout 0<β≤1/4 fixé et tout entier n₀≥4, il existe n≥n₀ tel que M=⌊2^(βn)/(cn)⌋−n−1≥n et \|Δ₀₁\|/V_M≤1/(24√k), avec k=⌊(n−2)/2⌋. | Conjecture | CYC-0027 | HYP-0027
[C-239](#c-239) | Pour n≥4, M≥2, le solde adjacent est la somme, sur toutes les extrémités intérieures S du passage, des moyennes en z de (−1)^g_F(z), où g_F(z)=⊕_{a∈{0,1}³}F(a,z). Les orbites à g_F équilibrée ont un solde nul. | Résultat reproduit | CYC-0027 | —
[C-240](#c-240) | À n=4, il y a 2 896 fonctions de signe positif et 1 584 de signe négatif de taille minimale quatre dont le partenaire a taille minimale cinq. Les noyaux de coefficient quartique un comptent 1 140 de chaque signe. | Résultat reproduit | CYC-0027 | —
[C-241](#c-241) | Pour tout noyau f dépendant d’au moins deux entrées et toute partition π de h variables disjointes, la fonction f⊕qπ, où qπ est le XOR des produits sur les blocs, a taille minimale exactement s(f)+h. | Résultat reproduit | CYC-0027 | —
[C-242](#c-242) | À (c,β,n)=(1,1/4,49), la famille f⊕qπ avec noyau sur les quatre premières entrées a, pour les tailles minimales (49,50), 2 896 B₄₅ paires positives et 1 584 B₄₅ négatives, où B₄₅ est le nombre de partitions des 45 autres entrées. Son solde rapporté à V₄₉ est strictement compris entre zéro et 2⁻⁶⁰. | Résultat reproduit | CYC-0027 | —
[C-243](#c-243) | À toute longueur recevable du calendrier, sur la sous-famille f⊕qπ à noyau de quatre entrées, dès que le passage adjacent est non vide, son solde rapporté à son propre nombre de paires est au plus 1/(24√k) en valeur absolue. | Réfuté | CYC-0027 | —
[C-244](#c-244) | La sonde par propagation et décision exacte du résidu binaire apprend p ∨ q dès le premier tour. | Résultat reproduit | CYC-0028 | HYP-0028
[C-245](#c-245) | Pour toute la famille de deux 2-CNF gardées, H est parmi les candidats au point fixe et son certificat couvre exactement 251 occurrences brutes, en temps polynomial uniforme. | Résultat reproduit | CYC-0028 | HYP-0028
[C-246](#c-246) | Sur les DIMACS de 1 594, 1 596 et 1 597 occurrences, la nouvelle règle retrouve H et en certifie respectivement 252, 250 et 251 retraits. | Résultat reproduit | CYC-0028 | HYP-0028
[C-247](#c-247) | Toute extension ternaire fraîche conservant les modèles anciens par projection et l’autarcie de H permet à la sonde du résidu binaire de découvrir H. | Réfuté | CYC-0028 | —
[C-248](#c-248) | Pour M≥n≥4, si L=V_{M−2}(n−3)−V_{M−3}(n−3), neuf familles disjointes donnent exactement 9L membres de signe positif dans S et 9L/V_M(n)≤9/[n(n−1)]. En particulier Δ=9L+solde du complément. | Résultat reproduit | CYC-0027 | —
[C-249](#c-249) | Pour chaque c≥1 et 0<β≤1/4 fixés, une fonction sur n−3 entrées a taille exactement M(n)−2 à toute longueur assez grande. La couche est aussi non vide aux repères du couple (1,1/4), n=49 et n=52. | Résultat reproduit | CYC-0027 | —
[C-250](#c-250) | Pour n≥4 et M=n, les noyaux de B et de C prolongés par parité certifient respectivement 2(n−3) et 6(n−3) extrémités par signe. Les deux familles sont disjointes et leurs soldes sont nuls. | Résultat reproduit | CYC-0027 | —
[C-251](#c-251) | À (c,β,n,M)=(1,1/4,49,49), l’union des familles de A, B, C et de l’ouverture a pour solde 9L+1 312 B₄₅. Divisé par V₄₉, il est positif et strictement inférieur à 3/784+2⁻⁶⁰. | Résultat reproduit | CYC-0027 | —
[C-252](#c-252) | Pour tout n≥4 et M≥2, on a Δ=(1/8)∑_R ρ_R C_R. Pour τ≥0, la valeur absolue de la contribution des classes de \|ρ_R\|≤τ, divisée par V_M, est au plus τ. | Résultat reproduit | CYC-0027 | —
[C-253](#c-253) | Au contrôle hors calendrier n=M=4, les huit mintermes totalisent 35 840 arêtes. Les classes de ρ_R=0 en contiennent 18 240 et celles de ρ_R=1 en contiennent 17 600. Le solde total Δ/V₄ vaut 164/1703. | Résultat reproduit | CYC-0027 | —
[C-254](#c-254) | Pour tout n≥4 et M≥n, le solde du passage de M à M+1 dans la boule entière vérifie 576kΔ²≤V_M². | Réfuté | CYC-0027 | —
[C-255](#c-255) | Pour les q=binom(n,3) choix de trois pivots, après annulation interne maximale des arêtes de signes opposés dans chaque classe de \|ρ_R\|>τ, on a ∑_{F∈E_M} m(F)=qJ, où J=∑_{\|ρ_R\|>τ}\|C_R\| pour un triple fixé. | Résultat reproduit | CYC-0027 | —
[C-256](#c-256) | Sur un cercle couvrant caché de n ≥ 5 variables, avec les clauses positive et négative pour chaque trio consécutif et t clauses distinctes supplémentaires, la reconnaissance et la décision exacte prennent ensemble O(2^t poly(L)) en la taille encodée L. | Fait établi | CYC-0029 | HYP-0029
[C-257](#c-257) | Avec un nombre libre de clauses transversales, décider la satisfaisabilité de ces cercles est NP-complet même si leur ordre est fourni. | Fait établi | CYC-0029 | —
[C-258](#c-258) | Le masque intégral du prototype CYC-0029 construit toujours un nombre polynomial d'états sur les cercles satisfaisables. | Réfuté | CYC-0029 | —
[C-259](#c-259) | La règle inchangée de CYC-0028 découvre et certifie les p² noms du tore du générateur de CYC-0019 avec deux systèmes binaires gardés de tailles arbitraires. | Résultat reproduit | CYC-0030 | HYP-0030
[C-260](#c-260) | Pour l’attribution libre des pas, les classes de la vue minimale rencontrant H sont les translatés du sous-espace engendré par les pas des ancres non forcées. La garantie pour toute attribution équivaut à d−⌈n/2⌉≥p. | Résultat reproduit | CYC-0030 | HYP-0030
[C-261](#c-261) | CYC-0028 retrouve H pour toute attribution des pas autorisée dans le texte de CYC-0019, même sans fixer les ancres des directions de base. | Réfuté | CYC-0030 | —
[C-262](#c-262) | Conserver entière toute clause normalisée contenant une unité acquise permet de retrouver H pour toute attribution autorisée des pas, après la même saturation que CYC-0028. | Résultat reproduit | CYC-0030 | HYP-0030
[C-263](#c-263) | Le retrait couvre dp²+1 occurrences. La fraction du fichier entier a pour supremum 1/3 dans la présentation brute et 1/5 avec le masque, et pour infimum zéro dans les deux cas. | Résultat reproduit | CYC-0030 | HYP-0030
[C-264](#c-264) | Pour chaque c≥1 et 0<β≤1/4 fixés, à des longueurs arbitrairement grandes du calendrier il existe des appariements internes maximaux tels que toute source F vérifie m(F)≤q/(6√k). | Réfuté | CYC-0031 | —
[C-265](#c-265) | Si F=H ∏_{i∈B}x_i, s(H)=M−b≥2 et d entrées sont fictives, chaque triple de deux contrôles et un fictif certifie deux arêtes de coûts M→M+1 dans une classe haute sans source impaire au coût M. Ainsi m(F)≥b(b−1)d. | Résultat reproduit | CYC-0031 | —
[C-266](#c-266) | Pour tout n≥4, M≥n et 2≤p≤n−2, soit K_p la population de taille exacte M où p entrées distinctes peuvent chacune forcer une même sortie constante. Alors p! \|K_p\|≤V_M−V_{M−1}. | Résultat reproduit | CYC-0031 | HYP-0031
[C-267](#c-267) | La contribution de K_p à J/V_M est au plus 8/p! pour tous les appariements. Sa contribution signée pondérée haute, en valeur absolue après division par 8V_M à triple fixé, est au plus 1/p!. | Résultat reproduit | CYC-0031 | —
[C-268](#c-268) | Au rayon prescrit, toute source dont le dépassement est certifié par b(b−1)d>q/(6√k) appartient à K_{p_*}, où p_* est le premier entier j≥2 tel que 36 k n² j²(j−1)²>q². Leur contribution cumulée à J/V_M est au plus 8/p_*!. | Résultat reproduit | CYC-0031 | —
[C-269](#c-269) | Pour tout triple I et F∈K_p, le poids de face w_I(F)=(−1)^\|u\|ρ_R est au moins 1−2^{4−p}. Pour p≥4, 0≤Δ_I(K_p)/V_M≤1/p! pour le passage observé au minterme 111. | Résultat reproduit | CYC-0031 | —
[C-270](#c-270) | Pour un appariement fixé et a=q/(6√k), qV_M (J/V_M−1/(6√k)) est la somme des surplus m(F)−a sur m(F)>a, moins la somme des déficits a−m(F) sur m(F)≤a. Le surplus de K_p, divisé par qV_M, est au plus (8−1/(6√k))/p!. | Résultat reproduit | CYC-0031 | —
[C-271](#c-271) | Toute translation des valeurs des entrées préserve la taille minimale de toute fonction, y compris aux coûts zéro et un. | Réfuté | CYC-0031 | —
[C-272](#c-272) | Les données individuelles et deux à deux donnent un minorant constructif par arbre de Hunter et un majorant par projection quadratique de Gallot–Kounias, calculables en temps polynomial sur ce cercle. | Fait établi | CYC-0032 | HYP-0032
[C-273](#c-273) | Si le graphe des intersections doubles non vides est sans clique à quatre, les seuls triangles de ce graphe, ajoutés aux données deux à deux, donnent en temps polynomial le nombre exact de modèles. | Fait établi | CYC-0032 | HYP-0032
[C-274](#c-274) | Les tailles individuelles et toutes les intersections étiquetées par paires déterminent toujours le verdict SAT ou UNSAT sur le cercle pur. | Réfuté | CYC-0032 | HYP-0033
[C-275](#c-275) | Le comptage par minimum signé retrouve le domaine des vingt présentations archivées de CYC-0030 et le conserve après ajout de (4,11) au tore à pas parallèles de 9 884 occurrences. | Résultat reproduit | CYC-0033 | —
[C-276](#c-276) | Toute clause binaire impliquée préserve la découverte de H par la variante structurelle de CYC-0030 sur le tore à pas parallèles. | Réfuté | CYC-0033 | —
[C-277](#c-277) | Dans la famille de cycles XOR et de k couples privés, un mot se prolonge exactement lorsqu’il est de parité paire. Le comptage ne retire aucune occurrence avec le bord protégé, tandis que la structure retire exactement 3k occurrences. | Résultat reproduit | CYC-0033 | HYP-0034
[C-278](#c-278) | Sur chaque OUI et chaque NON de la famille, les deux parcours complets de Kosaraju visitent 8n arcs après retrait structurel, contre 8n+8k si x₁=1 et 8n+12k si x₁=0 en direct et par comptage. | Résultat reproduit | CYC-0033 | HYP-0034
[C-279](#c-279) | Pour k=2n²+1 et Q/n⁴ tendant vers l’infini, la voie structurelle a un coût total d’ordre strictement inférieur au direct et au comptage pour ces décisions répétées. Sur le fichier de 915 clauses, son gain net est mesuré pour les 4 096 mots distincts. | Résultat reproduit | CYC-0033 | HYP-0034
[C-280](#c-280) | Si g paires signées suffisent pour couvrir les clauses, on peut retrouver une couverture et compter les solutions en O(3^g poly(L)) au budget suffisant. Un seul groupe d’au moins deux clauses se traite avec au plus trois comptages de fixations, univers compris. | Fait établi | CYC-0035 | HYP-0036
[C-281](#c-281) | La liste complète et cohérente des clauses sur tous les triples de r lampes se reconnaît après dédoublonnage et se compte par un passage sur le cercle avec un compteur à trois valeurs. | Fait établi | CYC-0035 | HYP-0036
[C-282](#c-282) | Si chacun des quatre trios d’un quartet de règles peut être violé simultanément sur le cercle, les quatre règles peuvent être violées ensemble. | Réfuté | CYC-0035 | HYP-0037
[C-283](#c-283) | Δ_I(D)/V_M=(8V_M)⁻¹∑_{j=0}⁸ j∑_{F∈D_j} w_I(F), et la même formule vaut par degré et pour toute sous-population de D stable par translation. | Résultat reproduit | CYC-0034 | —
[C-284](#c-284) | À n=M=4, p=2, les soldes bruts observés par minterme des neuf degrés dans D sont (0,−72,−32,72,504,480,216,0,144). Le total des sources sans contrôle est 1296 et celui des sources à un contrôle est 16. | Résultat reproduit | CYC-0034 | —
[C-285](#c-285) | Pour tous n≥4 et M≥n, chaque degré du complément a un solde par minterme positif ou nul. | Réfuté | CYC-0034 | —
[C-286](#c-286) | Pour chaque couple c,β fixé, il existe des longueurs arbitrairement grandes et, à chacune, un système d’appariements internes maximaux tel que toute source sans contrôle direct vérifie m(F)≤binom(n,3)/(6√k). | Réfuté | CYC-0034 | —
[C-287](#c-287) | Si J dépend d’au moins deux variables, la greffe sur deux variables fraîches vérifie s(J⊕uv)=s(J)+2. Au calendrier, les témoins greffés peuvent être réalisés aux coûts M,M+1 avec au moins b(b−1)d incidences obligatoires. | Résultat reproduit | CYC-0034 | —
[C-288](#c-288) | Pour U={F=A(Y)⊕h(X)m_P∈S_M}, A non constante, h non nulle et m_P produit de p littéraux de supports disjoints, (p!/2)\|U\|≤binom(n,p)(V_M−V_{M−1}). | Résultat reproduit | CYC-0034 | HYP-0035
[C-289](#c-289) | Avec u=\|U\|/V_M, μ=∑_U j/(8V_M), q₀=binom(n−p,3)/binom(n,3) et ε=2^{1−max(0,p−3)}, max(−μ,(1−ε)μ−(2−ε)q₀u)≤Δ_I(U)/V_M≤μ. | Résultat reproduit | CYC-0034 | —
[C-290](#c-290) | Dans une classe O du reste R=D privé de U, écrire H_t pour le nombre de valeurs j≥t, après remplissage des autres octets par zéro. La valeur absolue du déséquilibre pondéré par le degré entre les deux parités est au plus K_O=∑_{t=1}⁸ min(H_t,256−H_t). Après relevé partiel les valeurs restantes rangées donnent les deux extrêmes compatibles avec les places de parité libres. | Résultat reproduit | CYC-0034 | —
[C-291](#c-291) | Poser η=1/(48√k), r=min(1,2 binom(n,p)/p!), N_O=\|R∩O\| et Z le solde normalisé de R sur les classes \|ρ_O\|K_O>8ηN_O. Pour p≥4, Δ_I(S_M)/V_M∈[Z−η−r,Z+η+r+1/p!]. | Résultat reproduit | CYC-0034 | —
[C-292](#c-292) | Sur le fichier historique de 915 clauses, les noms vus dans les binaires forment un seul groupe qui certifie les mêmes 867 retraits sans bord fourni. | Résultat reproduit | CYC-0036 | —
[C-293](#c-293) | Le DIMACS du cycle à deux attaches et ses seuls ports publics permettent de retrouver le bloc, ses trois ports influents et la substitution exacte x₁ ∨ (x₂=x₃). | Résultat reproduit | CYC-0036 | HYP-0038
[C-294](#c-294) | Les deux préparations compilent les mêmes deux clauses. Pour le même décideur sur Q mots, chacune coûte Θ(n+k+Qn) en opérations sur identifiants. | Résultat reproduit | CYC-0036 | HYP-0038
[C-295](#c-295) | Le critère des tranches équilibrées s’applique encore après suppression de n’importe quelle implication gardée de l’anneau. | Réfuté | CYC-0036 | —
[C-296](#c-296) | Toute entrée de la classe disjointe est satisfaisable, quels que soient ses signes et son câblage. On construit un mot par un couplage et les blocs libres donnent au moins 2^(floor(n/2)−t) mots distincts. | Fait établi | CYC-0037 | HYP-0039
[C-297](#c-297) | La trace d’un produit de matrices 4×4 compte les mots complets du témoin CYC-0035 et de la famille emboîtée reconnue. Géométrie locale répétée : une puissance suffit après lecture de l’entrée. | Fait établi | CYC-0037 | HYP-0039
[C-298](#c-298) | Le recâblage aligné en trois bandes se compte par colonnes de trois paires avec au plus 64 configurations possibles par colonne, alors que la lecture physique du témoin positif a 2^t profils distinguables. | Fait établi | CYC-0037 | HYP-0039
[C-299](#c-299) | Tous les réglages admissibles des ports impairs d’un cercle ont le même nombre de prolongements sur les autres lampes. | Réfuté | CYC-0037 | HYP-0040
[C-300](#c-300) | Sur le cycle XOR attaché, la nouvelle règle retrouve uniquement les 2k privés et les 3k+4 occurrences de l’anneau après toute suite de binaires extérieures. | Résultat reproduit | CYC-0038 | HYP-0041
[C-301](#c-301) | Le localiseur historique de CYC-0036 conserve les indices exacts de l’anneau lorsqu’une variable extérieure reçoit une copie fraîche. | Réfuté | CYC-0038 | —
[C-302](#c-302) | Une composante admissible ne détermine le bloc voulu que sous une hypothèse d’identifiabilité. Deux anneaux jumeaux sur les mêmes ports sont globalement indiscernables quant à leur provenance. | Résultat reproduit | CYC-0038 | HYP-0041
[C-303](#c-303) | Sur le bloc localisé, la résolution de la fiche 28 et la tomographie calculent la même relation de six lignes. Le balayage de la référence examine au moins (k−2)(k−1) clauses dans la seule tranche libre. | Résultat reproduit | CYC-0038 | HYP-0041
[C-304](#c-304) | Après marquage des quartets XOR, la frontière privée d’une composante résiduelle est exactement l’intersection de ses noms privés avec ceux des occurrences marquées. Sa projection sur les ports incidents et les états partagés préserve chaque verdict conditionnel. | Résultat reproduit | CYC-0040 | HYP-0043
[C-305](#c-305) | Deux liaisons qui conservent chacune les mots publics peuvent être oubliées lors du remplacement conditionnel et restent ensemble sans effet sur les mots publics. | Réfuté | CYC-0040 | —
[C-306](#c-306) | L’influence locale de chaque état dans les supports binaires ou binaires après garde peut être déterminée sans énumérer les valeurs des s états. | Résultat reproduit | CYC-0040 | HYP-0043
[C-307](#c-307) | Sur un chemin XOR simple à ports d’arêtes distincts, s états partagés demandent max(0,s−1) équations de segments. Sur un cycle simple, il en faut une pour s≤1 et s en comptant le retour sinon, dans cette construction. | Résultat reproduit | CYC-0040 | HYP-0043
[C-308](#c-308) | Les 114 classes fortes aux quatre entrées portent 5 896 sources. Les 102 positives en contiennent 5 608, les 12 nulles en contiennent 288. Le solde entre classes vaut 1 312/13 624 avec compensation interclasses nulle et compensation interne 888/13 624. | Résultat reproduit | CYC-0039 | —
[C-309](#c-309) | Toutes les classes fortes ont un score ρC positif ou nul à chaque longueur du calendrier où p=20. | Réfuté | CYC-0039 | —
[C-310](#c-310) | À (49,49), la famille amplifiée couvre 25 008θ de la boule dont 10 192θ dans T, avec θ=m′/V₄₉. Ses contributions positives et négatives en module valent 436θ et 12θ. Sa compensation interclasses vaut 24θ. Remplacer son ancienne capacité symétrique 784θ par 424θ réduit la demi-largeur de 784θ à budget identique pour le reste. | Résultat reproduit | CYC-0039 | HYP-0042
[C-311](#c-311) | Pour les classes H⊕b(I) avec H=x(y OU g) et s(g)=M−4, toutes les 30 sources exactes par classe sont paires et 144≤C=K≤240. Leur masse f et leur contribution q vérifient 3f/5≤q≤f et f≤6\|S_M\|/[n(n−1)V_M]. | Résultat reproduit | CYC-0039 | —
[C-312](#c-312) | À 49, le panel amplifié et les classes à fond H sont disjoints. Si κ est la somme des capacités fortes, le reste après les deux retraits a une erreur au plus κ−784θ−q. On obtient Z∈[−κ+1208θ+6f/5,κ−360θ]. À 52 et aux longueurs assez grandes des couples fixés, le retrait H donne [−κ+6f/5,κ]. | Résultat reproduit | CYC-0039 | —
[C-313](#c-313) | Pour t entier non négatif, D=∑_{j≤3}binom(n,j) avec j≥0, L=binom(n,3)2^(n−3), B_t=2^D(L+1)^t et δ=2(t+1)/L≤1, on a \|Z\|≤min(κ, r−δ(r−B_t/V_M)₊). | Résultat reproduit | CYC-0039 | —
[C-314](#c-314) | Pour toute fonction H dépendant d’au moins deux variables, sur un support disjoint de x,y,z, s(H⊕b★)=s(H)+4 avec b★=xy⊕1₀₀₀. La même égalité vaut sur toute son orbite par permutations, polarités des trois entrées et complément de sortie. | Résultat reproduit | CYC-0041 | HYP-0044
[C-315](#c-315) | Parmi les 96 incidences ouvertes des classes à fond H de CYC-0039, au moins une mène à un partenaire de taille M+1. | Réfuté | CYC-0041 | —
[C-316](#c-316) | Dans les classes admissibles à fond H de CYC-0039, les 24 sources non affines ont degré six et les six affines degré zéro. N=30, C=K=144. Une masse f sur la boule apporte exactement 3f/5 à Z. | Résultat reproduit | CYC-0041 | —
[C-317](#c-317) | Les 72 types forts du panel à 49 ont une composante XOR de quatre variables à chacune de leurs 18 432 positions, dont 10 192 sources. À triple fixé, dans toute population invariante P de la boule, la masse des triples dans un même bloc de quatre est ≤4⌊n/4⌋\|P\|/[binom(n,3)V], indépendamment du fond disjoint. | Résultat reproduit | CYC-0041 | —
[C-318](#c-318) | Si c_k compte les composantes XOR essentielles de taille k et a_k les tables connexes normalisées sur k variables étiquetées, alors E binom(c_k,r) ≤ (2/r!) [a_k/(2^k k!)]^r E c_{kr}. | Résultat reproduit | CYC-0041 | —
[C-319](#c-319) | Pour tout triple fixé, la masse de la boule où au moins un pivot touche une composante essentielle de taille au plus ⌊log₂ log₂ n⌋−3 est O((log log n)² n⁻⁵ᐟ⁸)=o(n⁻¹ᐟ²), uniformément pour M≥n. Le module de son solde dans Z est soumis au même plafond. | Résultat reproduit | CYC-0041 | —
[C-320](#c-320) | Les sources à pivots répartis entre blocs essentiels ou comportant une fictive ont poids de parité +1. Avec au moins deux fictives le degré vaut zéro. Avec exactement une, il est pair. Si les masses fortes restantes sont m_A en bloc commun et m_B réparties ou avec fictive, leur résidu signé appartient à [−m_A,m_A+m_B]. | Résultat reproduit | CYC-0041 | —
[C-321](#c-321) | Dans la boule prescrite, la fraction sans composante de taille ≥5 est <1/256 à 49 et <1/512 à 52. Si G regroupe les triples intérieurs à un bloc de taille ≥b dans R, \|G\|/V≥binom(b,3)(r₀−ε_b)₊/binom(n,3), où ε_b majore la fraction sans un tel bloc et r₀=\|R\|/V. | Résultat reproduit | CYC-0041 | —
[C-322](#c-322) | Pour le secteur G à même grand bloc, \|Z_G\|≤\|G\|/V−d(r₀−W/V)₊. Le déficit d est d’ordre M/(2ⁿ n⁴) pour le choix asymptotique du nombre d’erreurs. | Résultat reproduit | CYC-0041 | —
[C-323](#c-323) | Uniformément pour M≥n, Z=P_D+P_G⁺−P_G⁻+o(n⁻¹ᐟ²). Après retrait des triples rencontrant un bloc de taille ≤v ou comportant au moins deux fictives, D rassemble les sources fortes à triple réparti ou à une fictive, et G les sources fortes à triple interne à un bloc de taille >u. | Résultat reproduit | CYC-0041 | —
[C-324](#c-324) | Le permanent d’ordre m est une projection à coefficients 0, 1 et Xᵢⱼ d’une famille de glace Ih de période 2m+4, à trois états au plus à chaque site et avec un unique prolongement par permutation. La famille à ce support et à poids libres est VNP-complète sur Q. | Résultat reproduit | CYC-0042 | HYP-0045
[C-325](#c-325) | Un support d’au plus deux états par site peut représenter le permanent générique d’ordre trois par projection, en augmentant librement la période. | Réfuté | CYC-0042 | —
[C-326](#c-326) | Dans une projection monotone du permanent à au plus trois états par site, t sites ternaires satisfont t ≥ ceil(log₂(m!))−floor(m/2). | Résultat reproduit | CYC-0042 | —
[C-327](#c-327) | Pour m≥2, toute projection exacte du permanent nécessite au moins m(m−2) sites dont trois états sont réalisés dans des orientations de poids non nul, y compris avec des constantes signées et une période arbitraire. | Résultat reproduit | CYC-0042 | —
[C-328](#c-328) | Dans le montage C de CYC-0042, pour m≥2 exactement 2m(m−2) des 2m(m−1) sites déclarés ternaires réalisent trois états. Effacer les états morts conserve chaque coefficient du permanent. | Résultat reproduit | CYC-0042 | —
[C-329](#c-329) | Il existe dans le modèle CYC-0042 une famille qui réalise le permanent générique avec o(m²) sites ternaires. | Réfuté | CYC-0042 | —
[C-330](#c-330) | Si les intérieurs des blocs sont disjoints, que les clauses publiques sont satisfaites et que les relations locales exactes sont des 2-CNF après fixation du mot, une même affectation satisfaisant leur réunion équivaut à un prolongement global. Le 2-SAT décide la réunion en temps linéaire dans sa taille. | Résultat reproduit | CYC-0044 | HYP-0047
[C-331](#c-331) | Pour des égalités et oppositions entre deux états étiquetées par des parités publiques, une condition de compatibilité par cycle fondamental suffit. Sur le cercle à k=rd chemins avec d impair, il reste la seule parité paire des 2r bits publics. | Résultat reproduit | CYC-0044 | HYP-0047
[C-332](#c-332) | Sur le cercle à k=rd chemins à multiplicité impaire, le lot de Q mots explicites coûte Θ(k+Qk) au 2-SAT direct rejoué, et Θ(k+Qr) aux deux compilations, brute comme après projection. | Résultat reproduit | CYC-0044 | HYP-0047
[C-333](#c-333) | Remplacer une relation arbitraire sur trois états partagés par la conjonction de toutes ses projections sur deux états préserve le verdict du fichier. | Réfuté | CYC-0044 | —
[C-334](#c-334) | La transformation b↦b⊕h annule exactement C dans une classe F_b=H⊕b(I)⊕q(Y)h(I) dès que h est de poids impair, q est un arbre essentiel de lecture unique sur des variables disjointes et l’admission des sources est invariante par cette transformation. | Résultat reproduit | CYC-0043 | HYP-0046
[C-335](#c-335) | À n=M=49 et p=20, il existe des classes faibles du filtre de CYC-0034 de capacité a strictement positive. Pour h=1 du panel à deux entrées extérieures, N=80, K=4, \|ρ\|=1/2 et C=0, soit a=1/4. | Résultat reproduit | CYC-0043 | —
[C-336](#c-336) | Le classement comme faibles de classes de capacité strictement positive resserre nécessairement l’intervalle du passage entier, quand on conserve la même somme de capacités réintroduite dans le terme faible. | Réfuté | CYC-0043 | —
[C-337](#c-337) | À 49, le panel biaisé de 254 types, chacun de multiplicité L et ν=L/V, a 228 types forts (22 224 sources, ∑a=6678, ∑y=2116 par multiplicité), 8 faibles positives (640 sources, ∑a=2, ∑y=0) et 18 de capacité nulle (1296 sources). | Résultat reproduit | CYC-0043 | —
[C-338](#c-338) | À 49, par rapport à l’enveloppe par capacités de CYC-0041 pour tout Z, le panel biaisé seul remonte la borne inférieure de 8794ν et abaisse la borne supérieure de 4562ν. Pour le passage entier, à budget de capacités inchangé ailleurs, les gains sont 8796ν et 4564ν. | Résultat reproduit | CYC-0043 | —
[C-339](#c-339) | Dans un bloc essentiel commun de 18 variables à 49, deux familles disjointes de Λ classes chacune ont C=0, K≥12 et N≤256. La première est forte, avec ρ=3/4+2⁻¹⁴, la seconde est faible de capacité positive avec \|ρ\|=2⁻¹⁴. | Résultat reproduit | CYC-0043 | —
[C-340](#c-340) | Pour chaque c≥1 et 0<β≤1/4 fixés et tout n suffisamment grand au rayon prescrit, il existe au moins binom(n−3,⌊n/4⌋) classes de chacune des deux orientations de sélecteur, forte ou faible, avec K≥12 et C=0. Les trois pivots sont dans une composante de taille ⌊n/4⌋+3>n^{2/3}. | Résultat reproduit | CYC-0043 | —
[C-341](#c-341) | Huit lectures sont le minimum, en période quatre, pour qu’une prescription impossible passe la propagation stabilisée, les douze tranches historiques et la coupe de parité. Pour toutes les tailles de zéro à sept, la propagation seule détecte toute impossibilité. | Résultat reproduit | CYC-0046 | HYP-0048
[C-342](#c-342) | En période quatre, une prescription impossible d’au plus sept lectures peut passer la propagation jusqu’à stabilisation. | Réfuté | CYC-0046 | —
[C-343](#c-343) | Le cube signé scindé a minimum un. Pour tout k ≥ 3, le cycle de 68k clauses ternaires a minimum exactement 2k clauses quaternaires distinctes dans les ancêtres du vide. | Résultat reproduit | CYC-0045 | HYP-0049
[C-344](#c-344) | Sur la famille du cycle, les constructeurs aveugles à l’historique emploient respectivement 34k et 2k clauses de largeur quatre, en lisant 204k occurrences. Au cube ils en emploient 16 et une pour 96 occurrences. | Résultat reproduit | CYC-0045 | —
[C-345](#c-345) | Pour réfuter le cube signé scindé en largeur au plus quatre, les seize clauses quaternaires parentes sont toutes indispensables. | Réfuté | CYC-0045 | —
[C-346](#c-346) | Lorsque chaque privé a deux occurrences de signes opposés dans deux clauses distinctes, la projection sur les publics est la conjonction des disjonctions publiques des seules composantes arborescentes du multigraphe privé. | Résultat reproduit | CYC-0047 | HYP-0050
[C-347](#c-347) | Dans T(r,h), la projection par les feuilles et le comptage direct obtiennent la conjonction des r clauses x_j OU x_(j+1). Les deux coûts de bout en bout sont Θ(r2^h+Qr) sur Q mots explicites, préparation comprise. | Résultat reproduit | CYC-0047 | HYP-0050
[C-348](#c-348) | Le projecteur par transfert successif des ensembles publics déplace toujours un nombre linéaire de littéraux sur toute forêt privée valide. | Réfuté | CYC-0047 | —
[C-349](#c-349) | Pour tout masque de sources, le prix minimal libre W entre parités est la somme sur t=1,…,8 de \|p_t−q_t\|, où p_t et q_t comptent les degrés au moins t sur chaque côté. Le solde est C=∑(p_t−q_t). On a \|C\|≤W≤T≤K pour la meilleure translation impaire T et la capacité par les marges K. | Résultat reproduit | CYC-0048 | HYP-0051
[C-350](#c-350) | Dans toute population P invariante par permutation, la fraction de la boule où I appartient à un même bloc avec \|ρ\|=1 et deux monômes de degré ≥4 dont les ensembles omis dans le bloc sont disjoints et de tailles ≤d est au plus min(1,6d²/[n(n−1)])\|P\|/V. | Résultat reproduit | CYC-0048 | —
[C-351](#c-351) | Au repère n=M=49, le paramètre λ=L/V du panel à 14 variables extérieures interagissantes donne masse 8432λ, dont 7120λ de fortes. Ses contributions par capacité, meilleure translation, prix libre et solde sont respectivement 664λ,448λ,328λ et 304λ. | Résultat reproduit | CYC-0048 | —
[C-352](#c-352) | Sur chacune des classes fortes encore présentes après CYC-0043, à trois pivots dans un grand bloc, le prix libre W est strictement inférieur à K lorsque K>0. | Réfuté | CYC-0048 | —
[C-353](#c-353) | Après les retraits à 49, Z=c₁+304λ+P_D+Z_H+Z_U avec P_D≥0 et \|Z_H\|≤\|R\|/(392V)−8432λ pour d=1. Une condition suffisante pour la tolérance historique sur Z est \|P_D+Z_U\|≤0,000529395. | Résultat reproduit | CYC-0048 | —
[C-354](#c-354) | Même au rayon prescrit, une dérivée triple peut être non constante et avoir une fréquence minoritaire ≤(3/4)^{s/2−3} pour chaque triple interne à un bloc de s variables sur une source de R ayant un monôme plein et des monômes de degré s−1. | Résultat reproduit | CYC-0048 | —
[C-355](#c-355) | Pour un F uniforme sur la boule, la masse à triple I fixé des sources de R ayant \|ρ\|=1 est ≤r−[binom(b,3)/binom(n,3)](r−ε)₊, r=\|R\|/V, ε=min(1,2^{binom(n,3)+∑_{j≤3}binom(n,j)+2^b}/V). | Résultat reproduit | CYC-0048 | —
[C-356](#c-356) | Pour M≥n≥2, V_{M−1}≥2^{n+1}e_n et V_M≤Catalan_M·16^M·(n+M+2)^{M+1}. Le prix pondéré de toute la couche, pour tout masque, est ≤1−V_{M−1}/V_M. | Résultat reproduit | CYC-0048 | —
[C-357](#c-357) | À 49, réserver 1/392 au secteur H consomme 59,04 % du demi-seuil sur Z et 82,81 % de la marge après le centre. Les deux marges suffisantes, sur des sommes différentes, ont un rapport voisin de 5,819. | Résultat reproduit | CYC-0048 | —
[C-358](#c-358) | Pour c=1, aux rayons prescrits M≥n, la majoration explicite de ε de C-355 issue de V≥2^{2^q} passe sous un pour la première fois à 107 et 334 avec b=q−1, et à 103 et 324 avec b libre, respectivement pour β=1/4 et 1/10. | Résultat reproduit | CYC-0048 | —
[C-359](#c-359) | Le remplacement du sélecteur w par le produit de deux entrées fraîches augmente toujours la taille minimale d’une porte, même pour un noyau unaire essentiel. | Réfuté | CYC-0048 | —
[C-360](#c-360) | Pour toute partition des 2k obligations en g groupes, partager les quatre axes et les quinze cellules scindées à l’intérieur de chaque groupe donne un minimum exact de g clauses distinctes de largeur quatre. Chaque retrait d’axiome rend la formule satisfaisable. | Résultat reproduit | CYC-0049 | HYP-0052
[C-361](#c-361) | Dans la famille à cœurs privés où tous les blocs partagent le seul pivot neutre d’une cellule, le minimum demeure 2k. La formule reste minimale par retrait de n’importe quelle clause. | Résultat reproduit | CYC-0049 | —
[C-362](#c-362) | Sur la famille à g cœurs, le constructeur depuis le seul DIMACS effectue 40g + 16k − 1 résolutions, après indexation de 90g + 24k occurrences, reconnaissance de 15g cellules et 2k gardes. Pour le pivot neutre global, il effectue 96k − 1 résolutions et indexe 204k occurrences. | Résultat reproduit | CYC-0049 | —
[C-363](#c-363) | Il suffit qu’un même pivot de scission soit utilisé dans tous les blocs essentiels du cycle privé pour abaisser strictement le nombre nécessaire de clauses quaternaires. | Réfuté | CYC-0049 | —
[C-364](#c-364) | Sur tout masque équivariant du passage M→M+1, le poids négatif des sources à support k est au plus A_k binom(k,3)/binom(n,3) fois le maximum de la partie négative moyenne des dérivées triples sur les tables à t entrées de coût ≤M−k+t. | Résultat reproduit | CYC-0050 | —
[C-365](#c-365) | Sur cinq entrées, le maximum du prix négatif moyen par triple est exactement 12/20 au rayon 5 et 16/20 aux rayons 6 et 7. | Résultat reproduit | CYC-0050 | —
[C-366](#c-366) | À n=M=49, avec α=V₄₈/V₄₉, on a A₄₆≤81075α et A₄₈+A₄₉≤12465α. Plus généralement à ce repère α≥1/288121. | Résultat reproduit | CYC-0050 | —
[C-367](#c-367) | Au repère n=M=49, P_D−836797500/1015635527 ≤ X=P_D+Z_H+Z_U ≤ 1495800/1495921. Les retraits, les budgets antérieurs et la positivité de P_D sont conservés dans l’intersection des intervalles. | Résultat reproduit | CYC-0050 | HYP-0053
[C-368](#c-368) | Pour chaque c≥1, 0<β≤1/4 fixés, à toute longueur assez grande au rayon M=⌊2^{βn}/(cn)⌋−n−1, chaque fonction de taille exacte M est à distance de Hamming absolue au moins (M−o(M))/ℓ de tout cubique, où ℓ=⌊1/β⌋+1. Le module moyen des q_I est au plus 1−16(M−o(M))/(ℓ·2ⁿ·binom(n,3)). | Résultat reproduit | CYC-0050 | —
[C-369](#c-369) | En sommant toutes les arêtes éligibles F→G sur les triples, 16V binom(n,3) X = Σ_F d_sortie(F)Q(F) − Σ_G d_entrée(G)Q(G), où Q(F)=Σ_J q_J(F). | Résultat reproduit | CYC-0050 | —
[C-370](#c-370) | Trois pivots essentiels et réunis dans un bloc XOR sur la couche de taille 49 impliquent que les 49 entrées sont essentielles. | Réfuté | CYC-0050 | —
[C-371](#c-371) | Lean certifie pour toute surjection des 2k obligations dans g groupes le minimum exact g des cœurs partagés, minorant universel et témoin atteignant g. | Fait établi | CYC-0051 | HYP-0054
[C-372](#c-372) | Lean certifie le minimum exact 2k pour les 2k blocs à axes privés qui partagent le seul pivot de signature −+−+, minorant universel et témoin atteignant 2k. | Fait établi | CYC-0051 | HYP-0054
[C-373](#c-373) | Lean certifie que les 186 clauses de la table du résidu G contiennent ses 33 axiomes, sont fermées sous toute résolution admissible de largeur au plus trois et excluent la clause vide. | Fait établi | CYC-0051 | —
[C-374](#c-374) | Le minorant g pour les cœurs partagés reste valable si l’on autorise des groupes vides dans la fonction qui assigne les obligations aux cœurs. | Réfuté | CYC-0051 | —
[C-375](#c-375) | À cible fixée G, deux arrivées opposées exigent deux triples distincts. Toute sous-mesure certifiée des arrivées donne après réintégration C_opp≥Σ_G min(p_G,n_G) par monotonie sur chaque cible. | Résultat reproduit | CYC-0052 | —
[C-376](#c-376) | À n=M=49, il existe un certificat strictement positif de recouvrement interne aux cibles, de masse normalisée b₄₉=(9216B₄+29952B₅+5376B₆)/A. Tous les autres flux préservent cette quantité. | Résultat reproduit | CYC-0052 | HYP-0055
[C-377](#c-377) | À n=M=49, le solde de tout le résidu vérifie max(P_D+p_c−L, 2max(p,P_D+p_c)−U)≤X≤U−2m. Les p,m sont les masses positive et négative certifiées, p_c la part positive dont les pivots sont dans le même bloc. Le prix de toute la partie non certifiée est au plus U−p−m. Le module final est au plus D/A−2m puisque p≥m. | Résultat reproduit | CYC-0052 | —
[C-378](#c-378) | Au rayon M=⌊2^(βn)/(cn)⌋−n−1, pour tout c≥1 et 0<β≤1/4 fixés et tout n assez grand, le chevauchement filtré des flux entrants est strictement positif. Le certificat par la sphère de rayon M−6 sur n−6 variables est o(η). | Résultat reproduit | CYC-0052 | —
[C-379](#c-379) | À n=M=4 avec p=2 et k=1, sur les quatre triples et toutes les classes fortes, P=56192, N=14208, C_opp=9216, Σ_G\|P_G−N_G\|=51968 et \|Σ_G(P_G−N_G)\|=41984. Le second moment pondéré J=Σ(P_G−N_G)²/[A(P_G+N_G)] sur les cibles touchées vaut 5357/51090. | Résultat reproduit | CYC-0052 | —
[C-380](#c-380) | Le graphe filtré des corrections au rayon n=M=49 ne contient aucune cible recevant simultanément deux masses strictement positives de signes contraires. | Réfuté | CYC-0052 | —
[C-381](#c-381) | La boule B₂ de toutes les fonctions sur n entrées au rayon M est majorée par un comptage des parcours ordonnés de DAG minimaux, avec cinq portes normalisées par paire et 2^j parcours par DAG à j portes. À 49, le majorant a un logarithme binaire inférieur à 458. | Résultat reproduit | CYC-0052 | —
[C-382](#c-382) | Le plafond minimal de longueur des cycles permettant de relier P (types 0,1 vers B) à Q (types 0,2 vers B) vaut 2n, pour toute période paire n ≥ 2, y compris si tous les détours légaux sont permis. | Résultat reproduit | CYC-0053 | HYP-0056
[C-383](#c-383) | En période quatre, les inversions indépendantes des seuls seize cycles du désaccord entre P et Q engendrent tous les états compatibles avec la lecture 0. | Réfuté | CYC-0053 | —
[C-384](#c-384) | Pour toute 2-CNF minimalement insatisfaisable à m clauses, les minima de quaternaires des deux encodages valent g pour une partition en g parties non vides à cœur complet partagé et m pour des axes privés et le seul pivot commun −+−+. | Résultat reproduit | CYC-0054 | HYP-0057
[C-385](#c-385) | Supprimer un axiome quelconque de l’un des deux encodages d’une 2-CNF minimalement insatisfaisable le rend satisfaisable ; le banc hors des cercles vérifie 454 retraits dans six présentations. | Résultat reproduit | CYC-0054 | HYP-0057
[C-386](#c-386) | Pour les deux encodages de toute base 2-CNF insatisfaisable, sans hypothèse de minimalité, un cœur par obligation impose une quaternaire distincte par obligation. | Réfuté | CYC-0054 | —
[C-387](#c-387) | Au contrôle n=M=4, p=2, après les quatre triples, les cibles pures positives sont 4912 (masse brute 32384), les pures négatives 384 (2688) et les mixtes 5120. Leur masse pure vaut 137/1703 et J=5357/51090. | Résultat reproduit | CYC-0055 | —
[C-388](#c-388) | Si une cible est à distance relative au plus 1/16 d’une quadratique, toutes ses arrivées pondérées sont négatives ou nulles. À distance au plus 1/16 de e₃ plus une quadratique, elles sont positives ou nulles. | Résultat reproduit | CYC-0055 | —
[C-389](#c-389) | Pour n≥6, une fonction dont q_I≤0 sur tous les triples demande au moins n−1+⌈(n+6)/27⌉ portes. À 49, toute cible de taille 50 a au moins 47 triples avec q_I≥1/4. | Résultat reproduit | CYC-0055 | —
[C-390](#c-390) | Au rayon 49 et à toute longueur assez grande pour c≥1, 0<β≤1/4 fixés au rayon prescrit, 24 binom(n,6)·\|S_{M−12}(n−12)\|/A minore la masse des vraies cibles pures négatives, donc J. | Résultat reproduit | CYC-0055 | —
[C-391](#c-391) | Un dictionnaire de B_s fonctions normalisées, XOR-connexes, réalisables en s−1 portes sur s entrées, impose binom(n,s) B_s V_{M−s}(n−s)≤⌊n/s⌋V_M(n). Le dictionnaire construit donne B₁₂=31184364992787612. | Résultat reproduit | CYC-0055 | —
[C-392](#c-392) | À 49, toutes les arrivées de l’enveloppe obtenue par tous les marquages, toutes les polarités et tous les fonds de la boule de rayon 37 du cycle 55 apportent à J au plus 605552640/288744120303589 < 2,09720·10⁻⁶. | Résultat reproduit | CYC-0055 | —
[C-393](#c-393) | Une cible positive unilatérale pour le flux filtré doit vérifier q_I≤0 sur tous les triples avant filtrage. | Réfuté | CYC-0055 | —
[C-394](#c-394) | Sur toute la population à 49, J≤U−δ grâce au chevauchement harmonique mesuré, où 1,22378·10⁻⁴⁸ < δ < 8,88704·10⁻⁶. La comparaison du vrai J à τ²/U demeure indéterminée. | Résultat reproduit | CYC-0055 | HYP-0058
[C-395](#c-395) | Tous les états compatibles appartiennent à une seule composante sous plafond huit. | Inconnu | CYC-0056 | HYP-0059
[C-396](#c-396) | La composante de P contient les 293 189 511 188 489 orientations de l’union de trois familles (colonnes uniformes, poids vertical 1 ou 15) et au moins un état supplémentaire. | Résultat reproduit | CYC-0056 | —
[C-397](#c-397) | Aux poids intermédiaires, une bande dont les masques extérieurs sont fixés permet de régler à volonté le masque de l’interface centrale sur tout masque de même poids. | Réfuté | CYC-0056 | —
[C-398](#c-398) | Dans chaque branche non triviale du compteur rationnel des zéros communs, b couches de précision pour b variables libres restituent le compte exact. Le système identiquement nul se traite séparément. | Résultat reproduit | CYC-0057 | HYP-0060
[C-399](#c-399) | Les seuls résidus des comptes de mesures du vecteur de violations, avec un plafond de précision o(n) et des tailles communes, suffisent toujours à décider toute 3-CNF, même dès la première mesure. | Réfuté | CYC-0057 | —
[C-400](#c-400) | Après j choix exacts de la procédure publiée, le minimum U et B_j=floor(2^n(3/4)^j) permettent de décider une feuille si U=0 ou U>B_j. Sinon bit_length(U) bits suffisent à choisir exactement le tour suivant. Au plus floor(n/log₂(4/3))+1 tours sont nécessaires. | Résultat reproduit | CYC-0057 | HYP-0060
[C-401](#c-401) | Pour chaque état réalisable de profil cyclique (0000,0401,0000,0401) en hexadécimal, une baisse de D exige quatre pas au moins et un maximum de D au moins égal à six. Un état de poids huit atteint simultanément ces bornes. | Résultat reproduit | CYC-0059 | —
[C-402](#c-402) | De tout état de D positif on peut descendre soit sans jamais dépasser le désaccord initial, soit en au plus trois mouvements de hauteur libre. | Réfuté | CYC-0059 | —
[C-403](#c-403) | Pour le second état complet du rapport A, la distance à D=0 vaut quatre avec des hausses libres et sept sous plafond D ≤ 6. Le pic minimal vaut six. | Résultat reproduit | CYC-0059 | —
[C-404](#c-404) | Tout état complet de désaccord positif admet une suite légale vers un état de désaccord moindre, avec des détours arbitraires. | Inconnu | CYC-0059 | HYP-0061
[C-405](#c-405) | Le sélecteur déterministe de couverture puis de parité sur le suffixe nul conserve au plus (11/16)(U−C) faux survivants, et (U−C)/2 si P≥m, sur chaque préfixe qu’il produit. Il fournit le score U suivant sans recompte final. | Résultat reproduit | CYC-0058 | HYP-0062
[C-406](#c-406) | Dans les paramètres publiés du sélecteur rationnel, chaque tour utilise O(m²) requêtes de zéros communs, strictement moins que le balayage intégral des masques distincts. Le calcul complet conserve la borne poly(L+n+m)·2^{O(n(log log n)²/√log n)} opérations binaires et l’espace polynomial. | Résultat reproduit | CYC-0058 | HYP-0062
[C-407](#c-407) | La décomposition en un cercle couvrant et un résidu ternaire à paire signée commune se reconnaît exactement sans branchement. Depuis le DIMACS entier, trois transferts au plus suffisent à compter ses solutions en temps polynomial même lorsque le nombre de règles croît. | Résultat reproduit | CYC-0060 | HYP-0063
[C-408](#c-408) | Si une seule règle perd un littéral du centre en conservant l’autre et laisse les clauses de base intactes, le cercle est encore découvert et le compte est certifiable par au plus six transferts, même si aucune décomposition stricte ne subsiste. | Résultat reproduit | CYC-0060 | HYP-0063
[C-409](#c-409) | Dès que le résidu est couvert par un centre signé sauf une clause arbitraire, les supports uniformes opposés du DIMACS forment toujours exactement les fenêtres du cercle. | Réfuté | CYC-0060 | —
[C-410](#c-410) | C-090, prise à (c,β/2), exclut aux longueurs K=2^⌈n/2⌉ correspondantes tout séparateur B₂ des seuils c,β de taille ≤n2ⁿ, donc aussi tout O(K²) sur une suite non bornée. Au c universel, C-090 implique la prémisse du théorème 1.4. | Résultat reproduit | CYC-0061 | —
[C-411](#c-411) | Sur la face hors pivots, une hypothèse sur Rₙ seule suffit au transfert quadratique. Un séparateur court de taille ≤n2ⁿ impose Rₙ≥1−\|E_{b_k}^(k)\|/2^K. | Résultat reproduit | CYC-0061 | —
[C-412](#c-412) | La borne Bₙ+Rₙ≤1/4 de C-090 reste valable si le lecteur peut employer des portes-oracles arbitraires de fan-in O(2^(γn)+n²), avec les producteurs ordinaires. | Réfuté | CYC-0061 | —
[C-413](#c-413) | Sous C-090 complète, le langage total de MCSP exact au seuil ⌊K^(1/4)⌋ est dans NP et échappe à toute famille de circuits de taille polynomiale. | Résultat reproduit | CYC-0061 | —
[C-414](#c-414) | Pour tout petit β fixé, la marge ordinaire 1−Rₙ est strictement supérieure à δ_k à des longueurs admissibles arbitrairement grandes. | Conjecture | CYC-0063 | HYP-0065
[C-415](#c-415) | À grande longueur, 1−Rₙ>δ_k équivaut exactement à la densité strictement supérieure à δ_k de tout côté de DAG B₂ de taille ≤n2ⁿ contenant tout S. | Résultat reproduit | CYC-0063 | —
[C-416](#c-416) | Le support contient une boule de Hamming de rayon h=Θ_γ(m). Le recouvrement entre les deux lois vaut \|S\|/2^r=2^(−r+Θ_γ(2^(γn))) et minore 1−Rₙ, mais ce minorant est o(δ_k). | Résultat reproduit | CYC-0063 | —
[C-417](#c-417) | Une couverture de S décidée en profondeur affine d a densité ≥2^−max(0,d−h). Les lecteurs de profondeur d<T+h ou de degré algébrique e<T passent simultanément la marge stricte. | Résultat reproduit | CYC-0063 | —
[C-418](#c-418) | La marge stricte de C-411 subsiste en autorisant une requête extérieure à un oracle sur exactement K bits du quotient. | Réfuté | CYC-0063 | —
[C-419](#c-419) | Sous existence d’une famille de fonctions pseudo-aléatoires polynomialement évaluable et sûre contre tout distingueur-oracle polynomial non uniforme, 1−Rₙ≥1/\|E_m^(n)\|>δ_k à toute longueur assez grande. | Résultat reproduit | CYC-0063 | —
[C-420](#c-420) | Conjoindre K détecteurs unilatéraux sur des faces libres disjointes donne un DAG ordinaire du budget avec 1−Rₙ≤2^(−K)<δ_k. Sous MCSP exact dans P/poly, ces témoins existent à toute grande longueur pour tout petit β. | Résultat reproduit | CYC-0063 | —
[C-421](#c-421) | Chacune des 1 185 581 126 728 orientations initiales de ce profil rejoint P. Les 6 864 choix de masques donnent 39 028 classes produits de départ. | Résultat reproduit | CYC-0064 | HYP-0066
[C-422](#c-422) | Pour chaque orientation initiale, le minimum du désaccord maximal jusqu’au premier état aux quatre masques égaux vaut exactement six. | Résultat reproduit | CYC-0064 | HYP-0066
[C-423](#c-423) | La distinction des deux composantes obtenues avec les seuls cycles horizontaux et tours de colonnes communes sépare ces départs dans la fibre autorisant tous les mouvements. | Réfuté | CYC-0064 | —
[C-424](#c-424) | Sur toute 3-CNF normalisée, ôter les seules unités complémentaires du cœur dans le fils des pétales donne un recouvrement qui préserve chaque affectation de la racine. Les plafonds du manuscrit sur les insertions, les occurrences par variable et les nœuds subsistent. | Résultat reproduit | CYC-0065 | HYP-0067
[C-425](#c-425) | Sur t bicliques K_{M,M} indépendantes et un noyau ternaire NON sur trois autres noms, M≥3 et t≥1, le parcours explicite des deux règles visite exactement (M+1)^t feuilles à rejeter et 2(M+1)^t−1 nœuds. | Résultat reproduit | CYC-0065 | HYP-0067
[C-426](#c-426) | À seuil et départage identiques, retirer les gardes du cœur ne peut jamais augmenter le nombre de feuilles effectivement rejetées sur un fichier NON. | Réfuté | CYC-0065 | —
[C-427](#c-427) | Il existe un langage W ∈ E^NP et des entiers d, K ≥ 1 tels que, pour toute fonction T et tout solveur déterministe exact décidant en au plus T(v) pas toute 3-CNF de la promesse, C_W(dn) > ⌊U_T(n)/K⌋ pour une infinité de n, où U_T(n) = max {0} ∪ {1 ≤ v ≤ 2^n : T(v) ≤ 2^n}. | Résultat reproduit | CYC-0062 | —
[C-428](#c-428) | Au budget 2^n, U_T(n) est d’ordre n·√(log n)/A pour T(V) = V^b·2^(A·V/√log V), n·log n pour 2^(V/log V), n^(1/δ) pour 2^(V^δ) avec 0 < δ < 1, 2^(n^(1/k)) pour 2^((log V)^k) avec k ≥ 1, 2^(n/k) pour V^k avec k ≥ 1, et n pour 2^V. | Résultat reproduit | CYC-0062 | —
[C-429](#c-429) | La séparation de temps non déterministe utilisée ne garantit pas la borne à toute longueur : pour une source admissible vide aux longueurs impaires, le langage W de la construction vaut la parité de 2n bits à toute longueur dn avec n impair, et C_W(dn) = 2n−1 exactement. | Résultat reproduit | CYC-0062 | —
[C-430](#c-430) | Dans la démonstration initiale de CYC-0062, un tableau qui passe les trois contrôles du vérificateur (transition permise, effet sur les rubans, acceptation finale) décrit un calcul acceptant de la machine source. | Réfuté | CYC-0062 | —
[C-431](#c-431) | Si un langage de E est hors de N₆ (hypothèse D₆), il existe un langage W′ ∈ E vérifiant la borne de transfert B(n) de C-427. Pour la construction par sélecteur déterministe cohérent, D₆ est aussi nécessaire. D₆ entraîne NP ≠ EXP, et E = NE entraîne D₆. | Résultat reproduit | CYC-0066 | —
[C-432](#c-432) | Sous H_s (une machine de temps 2^O(n) de langage hors de N₆ telle qu’un paramètre de O(n) bits désigne, sur chaque entrée positive assez longue, entre 1 et 2^O(n) calculs acceptants), il existe un langage de NE vérifiant la borne B(n). Sous H_c (au plus 2^O(n) calculs acceptants par entrée et compte exact certifiable dans NE), il en existe un dans NE ∩ coNE. D₆ entraîne H_c, qui entraîne H_s. | Résultat reproduit | CYC-0066 | —
[C-433](#c-433) | Dans la construction par le compte, choisir pour chaque adresse le premier élément d’une liste de h tableaux acceptants donne les bits d’un même tableau, pour tout h entre 1 et le nombre r(x) de tableaux acceptants. | Réfuté | CYC-0066 | —
[C-434](#c-434) | Pour un lecteur unilatéral de g portes, t copies disjointes et un ET donnent une couverture de coût t(g+1)−1 et de masse (1−α)^t. Pour le feuilletage parallèle, le maximum de copies est min(2^(n−j)−(n−j)−1,⌊(n2ⁿ+1)/(g+1)⌋). Le rejet requis vaut 1−δ^(1/t). | Résultat reproduit | CYC-0068 | —
[C-435](#c-435) | La plus grande densité d’une boule de Hamming disjointe de E_u à j=k vaut 2^(−Θβ(m log m)) à β fixé. En toute dimension la densité est ≤2^(−Ω(m log m)) pour m assez grand. Un lecteur de boule coûte O(W) portes ordinaires. | Résultat reproduit | CYC-0068 | —
[C-436](#c-436) | Une conjonction de lecteurs dont chacun rejette une seule boule de Hamming disjointe de E_u atteint la marge adverse de C-411 aux longueurs non bornées pour un petit β fixé. | Réfuté | CYC-0068 | —
[C-437](#c-437) | Au choix j=k une seule face suffit pour un lecteur exact de E_u de taille ≤n2ⁿ, dès u≤b. Sa masse uniforme est \|E_u\|/2^K≤δ. | Résultat reproduit | CYC-0068 | —
[C-438](#c-438) | Une propriété de tables non uniforme, de coût C W^d et densité ≥c₀W^(−a), disjointe de E_floor(2^(σj)) à toute arité assez grande j, entraîne des témoins adverses pour tous les 0<β≤min(1/4,σ/(d+a)). Une queue adverse pour un seul β₀ donne une telle propriété et entraîne des queues adverses à chaque 0<β<β₀. | Résultat reproduit | CYC-0068 | —
[C-439](#c-439) | Si le rejet local est une union de q systèmes affines, sa densité est au plus q·2^(−h−1) ou nulle, où h=min(W,⌊(u+1)/j⌋), j≥2. À β fixé une union de 2^poly(n) systèmes par copie est trop rare à toute grande longueur. | Résultat reproduit | CYC-0068 | —
[C-440](#c-440) | Sur chaque face de coordonnées propre π, les boules disjointes de la vraie projection π(S) ont densité ≤2^(−Ω(m log m)); la densité maximale en dimension k vaut 2^(−Θβ(m log m)) à β fixé. | Résultat reproduit | CYC-0068 | —
[C-441](#c-441) | Dans le réseau tensoriel direct à racine active, avec les égalités de subdivision en lignes, toute formule sans clause vide a F(−1) non nul à la précision requise. Ceci vaut aussi pour des formules NON à v variables et m≤5v. | Résultat reproduit | CYC-0069 | HYP-0070
[C-442](#c-442) | Le support des coefficients des jets joint au support des contributions individuelles de Hermite suffit pour décider la nullité à l’origine de tout étage de la déformation des réseaux de clause et d’égalité. | Réfuté | CYC-0069 | —
[C-443](#c-443) | Après suppression des variables pures d’une 3-CNF, si b variables présentent une polarité répétée, la décision par fixation de ces b bits puis orientation du multigraphe des clauses coûte poly(L+v)·2^b opérations et un espace polynomial. | Résultat reproduit | CYC-0069 | —
[C-444](#c-444) | Toute orientation complète du domaine rejoint P. Les 720 profils comptent 879 114 997 664 000 orientations, dont 769 225 622 956 000 avec la colonne 0 commune. | Résultat reproduit | CYC-0070 | HYP-0069
[C-445](#c-445) | Toute classe initiale contient un chemin vers le poids 1 ou le poids 15 en utilisant exclusivement les cycles horizontaux cachés et les tours droits des colonnes communes cachées. | Réfuté | CYC-0070 | —
[C-446](#c-446) | Après réglage horizontal vers leur représentant, chacune des 2 934 classes initiales sans ancre de préparation dispose d’une sortie en au plus trois retournements vers des masques égaux ou une classe déjà ancrée. | Résultat reproduit | CYC-0070 | HYP-0069
[C-447](#c-447) | Il existe une variante W′ ∈ E^NP du langage de C-427, à codes de machines bourrables, et des entiers d, K fixés avant le solveur, tels que sous H(T), pour tout N assez grand, il existe n ∈ [N, N·2^N] avec C_W′(dn) > B(n). Pour tout entier k ≥ 2, une variante W_k à devinette bornée donne n ∈ [N, N^k·⌈log₂(N+2)⌉] avec C_W_k(dn) > min(B(n), n^k). | Résultat reproduit | CYC-0067 | —
[C-448](#c-448) | Sous H(T), pour chaque solveur A il existe un langage V_A ∈ E^NP dont la complexité en circuits est d’ordre au moins (u(n)/log₂(2+u(n)))^(1/3) à toute longueur ℓ assez grande, avec n = ⌊ℓ/D⌋. Sous l’hypothèse H_S d’une source de NE en désaccord, à toute longueur assez grande, avec toute machine non déterministe de temps O(2^(6n)), un langage fixé avant le solveur vérifie C(dn) > B(n) à tout n assez grand ; NE = coNE entraîne H_S. | Résultat reproduit | CYC-0067 | —
[C-449](#c-449) | Pour le langage de C-427 construit sur une source unaire par blocs, tout intervalle [N, 2^(9N)] contient une longueur difficile dès que N est assez grand. | Réfuté | CYC-0067 | —
[C-450](#c-450) | En période 4, avec la liaison 0 fixée de A vers B, toute orientation compatible rejoint \(P\) par retournements de cycles simples cachés, dirigés au moment du retournement et de longueur au plus huit. Dans tout état compatible on peut donc retourner exactement tout cycle simple caché dirigé, notamment chacun des 5 166 décagones dans chaque extérieur qui le dirige. | Résultat reproduit | CYC-0071 | HYP-0071
[C-451](#c-451) | Tout décagone à corde cachée est exactement inversible en deux retournements d’hexagones. Pour chaque extérieur du décagone de CYC-0056, le passage 144–149 est dirigeable par une préparation entièrement extérieure composée de mouvements courts. | Résultat reproduit | CYC-0071 | —
[C-452](#c-452) | Tout décagone caché se simule par une préparation, deux mouvements centraux de longueur au plus huit et l’annulation de cette préparation en sens inverse. | Réfuté | CYC-0071 | —
[C-453](#c-453) | Le plus petit plafond sur la longueur des cycles qui rende connexe toute la fibre marquée en période quatre est exactement huit. | Résultat reproduit | CYC-0071 | —
[C-454](#c-454) | Parmi les treize gabarits de contraintes relevés dans le carnet, neuf ne sont préservés par aucune des six opérations de Schaefer (parités avec clauses, binaires et ternaires signées, portes avec sorties fixées, quotas signés, pas-tous-égaux avec clauses dans deux cycles, glace, parités avec égalité gardée, clauses avec copies) et quatre le sont (clauses positives, 2-CNF, égalités et opposition, constantes et implications). | Résultat nouveau candidat | CYC-0072 | —
[C-455](#c-455) | Une instance de glace signée (chaque site impose que la moitié de ses littéraux soient vrais, degrés pairs) où chaque variable a au plus deux occurrences est satisfaisable exactement quand chaque composante sans extrémité libre contient un nombre pair d’arêtes dont les deux occurrences ont le même signe. | Résultat reproduit | CYC-0072 | —
[C-456](#c-456) | Pour la glace signée à deux occurrences au plus, un flot entier d’une unité par variable décide la satisfaisabilité quels que soient les signes des deux occurrences. | Réfuté | CYC-0072 | —
[C-457](#c-457) | Compter les mots du cercle qui satisfont les fenêtres et les t clauses à supports disjoints est #P-complet sous réductions de Turing polynomiales. Trouver un tel mot reste polynomial. | Résultat reproduit | CYC-0073 | —
[C-458](#c-458) | Le même comptage est polynomial quand la largeur arborescente du graphe d’incidence, fenêtres comprises, est bornée ; il coûte 2^O(d)·poly(n+t) quand retirer d clauses élimine les croisements. | Résultat reproduit | CYC-0073 | —
[C-459](#c-459) | Dans la réduction de CYC-0073, à tout écart ℓ ≥ 1, les copies d’une même variable portent la même valeur et les gardes forcent u = 0 et v = 1. | Réfuté | CYC-0073 | —
[C-460](#c-460) | Il existe une orientation de la fibre de période six sans cycle simple caché dirigé de longueur au plus douze. | Réfuté | CYC-0075 | HYP-0072
[C-461](#c-461) | Le plus petit plafond qui garantisse à chaque orientation de la fibre au moins un mouvement caché dirigé est exactement douze. | Résultat reproduit | CYC-0075 | —
[C-462](#c-462) | Compter les mots du cercle reste #P-complet sous réductions de Turing polynomiales quand le graphe d’incidence complet, fenêtres comprises, est planaire (n pair, chaque clause sur une seule parité, pas de croisement entre clauses de même parité), et donc aussi quand les clauses se dessinent sans croisement sur deux pages. | Résultat reproduit | CYC-0074 | —
[C-463](#c-463) | Sur le même cercle, le comptage coûte 2^h·poly(n+t) quand retirer h clauses laisse des clauses sans croisement sur une seule page, et h minimal se calcule en temps polynomial ; un petit h suffit à la facilité sans être nécessaire : pour n = 6r, une clause paire et une clause impaire par bloc de six donnent h = r et un comptage en O(r) transferts. | Résultat reproduit | CYC-0074 | —
[C-464](#c-464) | Dans la réduction à deux faces de CYC-0074, l’accord entre le compte extrapolé et le nombre de modèles de la source garantit que les cercles interrogés respectent la promesse planaire, quel que soit l’ordre des copies d’une variable. | Réfuté | CYC-0074 | —
[C-465](#c-465) | Parmi les treize gabarits de contraintes relevés dans le carnet, huit ne sont préservés par aucune des six opérations de Schaefer (parités avec clauses, binaires et ternaires signées, portes avec sorties fixées, quotas signés, pas-tous-égaux avec clauses dans deux cycles, glace, clauses avec copies) et quatre le sont (clauses positives, 2-CNF, égalités et opposition, constantes et implications) ; le verdict du treizième, parités avec égalité gardée de la fiche 61, dépend du relevé de ses signes. | Résultat reproduit | CYC-0072 | —
[C-466](#c-466) | Dans la fibre de glace étiquetée de période six, toute orientation à verticales uniformes ou à arêtes de type 0 uniformes rejoint P sous le plafond douze. | Résultat reproduit | CYC-0077 | —
[C-467](#c-467) | Les 342 074 orientations à moins de 24 liaisons différentes de P rejoignent P sans hausse de distance en cinq mouvements au plus. Une hélice à distance 24 impose une hausse et rejoint P en dix mouvements. | Résultat reproduit | CYC-0077 | —
[C-468](#c-468) | Dans cette fibre de période six au plafond douze, un invariant additif de liaison à valeurs dans un groupe abélien quelconque est constant. Tout invariant fonction des étoiles de deux sites fixés est également constant. | Résultat reproduit | CYC-0077 | —
[C-469](#c-469) | Toute orientation compatible en période six rejoint P par mouvements cachés dirigés de longueur au plus douze. | Inconnu | CYC-0077 | HYP-0074
[C-470](#c-470) | Depuis tout état compatible différent de P il existe un premier retournement caché dirigé de longueur au plus douze qui conserve ou diminue la distance de Hamming à P. | Réfuté | CYC-0077 | —
[C-471](#c-471) | Le seuil universel de connexité de la fibre étiquetée en période six est un entier pair compris entre 12 et 192. | Résultat reproduit | CYC-0077 | —
[C-472](#c-472) | Tout polymorphisme normalisé de (R, NAE₄), à toute arité, possède un ensemble d’une ou deux coordonnées dont la mise à 1 force la sortie à 1 ; toute paire transversale à deux supports vrais minimaux disjoints est un tel ensemble ; il n’existe jamais trois ensembles forçants deux à deux disjoints. | Résultat reproduit | CYC-0078 | —
[C-473](#c-473) | PCSP(R, NAE₄) est NP-dur : le lemme de forçage fournit un choix I(f) de une à quatre coordonnées tel que π(I(f)) rencontre I(f^π) pour tout mineur, sur le minion entier, et une réduction explicite de Label Cover à complétude parfaite et valeur NON inférieure à 1/16 qui envoie OUI sur OUI et NON sur NON. La dureté se transmet à tout couple (R′, NAE₄) avec R ⊆ R′ ⊆ NAE₄ et aux couples obtenus par permutation des positions ou complément de tous les bits. | Résultat reproduit | CYC-0078 | —
[C-474](#c-474) | Tout polymorphisme normalisé de (R, NAE₄) a une coordonnée dominante : une coordonnée dont la mise à 1 force la sortie à 1. | Réfuté | CYC-0078 | —
[C-475](#c-475) | Pour (R, NAE₄), la relaxation linéaire de base et la relaxation affine entière, même combinées, acceptent une instance NON à sept variables (un quadruplet par partie de taille quatre) ; aucun polymorphisme n’est symétrique dans deux blocs de tailles 3 et 4 ; un algorithme décide le problème en 2^τ·poly(N) quand les paires des deux dernières positions admettent une couverture par τ variables. | Résultat reproduit | CYC-0078 | —
[C-476](#c-476) | Pour tout entier n et toute fonction f : {0,1}ⁿ → {0,1} telle que (P) pour tout choix d’un mot de R = {1000, 0100, 0010, 0001, 0011} par coordonnée les valeurs de f sur les quatre colonnes ne sont pas toutes égales, et (N) f(0…0) = 0, il existe deux coordonnées i et j, éventuellement égales, telles que x_i = x_j = 1 entraîne f(x) = 1. Cet énoncé est accepté par le noyau de Lean 4.24.0 sous la forme de la proposition figée du cycle. | Résultat reproduit | CYC-0079 | —
[C-477](#c-477) | Sur un système de parités sans ordre, le premier niveau de Weisfeiler–Leman qui sépare la version sans solution de sa jumelle est la largeur arborescente du graphe (résultat publié, retrouvé et transféré au codage du carnet). | Résultat reproduit | CYC-0080 | —
[C-478](#c-478) | Dans le codage sans étiquettes, la charge n’est qu’une parité globale : deux systèmes de même parité sont la même structure ; dès qu’une couleur ou un signe nomme les valeurs, le premier niveau suffit. | Résultat reproduit | CYC-0080 | —
[C-479](#c-479) | Un ordre sur les inconnues ne suffit pas à lever l’indiscernabilité ; nommer les valeurs suffit, dès le niveau 2. | Résultat reproduit | CYC-0080 | —
[C-480](#c-480) | Le seuil « largeur du graphe » ne vaut pas pour les arêtes multiples : sur l’arête double il vaut 2, pas 1. | Réfuté | CYC-0080 | —
[C-481](#c-481) | Conjecture : avec des valeurs reliées par un cercle, une seule feuille suffit pour que le premier niveau sépare. | Conjecture | CYC-0080 | —
[C-482](#c-482) | Une borne uniforme de l'influence totale des symétries suffit à la NP-dureté du cas nº 16 sous Rich 2-to-1. | Résultat reproduit | CYC-0082 | —
[C-483](#c-483) | Famille F_{k,1} : symétries d'influence totale 3 + (k² − 4k − 3)/2^{k+1}, maximum 393/128 aux arités 9 et 10. | Résultat reproduit | CYC-0082 | —
[C-484](#c-484) | Toute symétrie pliée et idempotente de (A, OU₅) a une influence totale uniforme au plus 97/32 (forme forte de C2). | Réfuté | CYC-0082 | —
[C-485](#c-485) | Conjecture C2 : l'influence totale des symétries du cas nº 16 est bornée, avec K ≥ 393/128. | Conjecture | CYC-0082 | —
[C-486](#c-486) | Énoncés locaux du cycle 82 sur les symétries du cas nº 16 (lemmes 1 et 2, propositions 3 à 6, théorèmes 7 et 8). | Résultat reproduit | CYC-0082 | —
[C-487](#c-487) | Aucune symétrie cyclique, pliée et idempotente du cas nº 16 à une arité impaire ≥ 9 (démontré, Lean). | Résultat reproduit | CYC-0083 | —
[C-488](#c-488) | θₙ = \|Eₘ₋d\|/\|Eₘ\| tend vers zéro comme 2^(−Ω(n³)) pour β < 1 (isopérimétrie du cube ; seconde preuve par Plünnecke–Ruzsa). | Résultat reproduit | CYC-0084 | —
[C-489](#c-489) | La masse de rejet commune que garantit C-133, θₙ(1 − o(1)), peut témoigner d'un dépassement de seuil des deux règles prolongées de 49 sur une queue de longueurs. | Réfuté | CYC-0084 | —
[C-490](#c-490) | Δₙ ≤ 1 − η₂₃(Eₘ) et Bₙ ≤ 1 − η(Eₘ) ; Q et K ne témoignent que si Δ⁽²⁾ + Δ⁽³⁾ > 1/4 ; cardinal, isopérimétrie et symétries ne décident pas. | Résultat reproduit | CYC-0085 | —
[C-491](#c-491) | r n'est pas concentré à niveau fixé (Λ₂ = 96/475, Λₖ → Λ_RO > 0) ; le recâblage brasse avec probabilité c_k > 0 sans décider Δₙ → 0 ; η₂₃(E) ≤ ν(\|dens_{S₃} − ½\| < ε) + 2e^(−2ε²t). | Résultat reproduit | CYC-0086 | —
[C-492](#c-492) | r n'est pas concentré à niveau fixé : Λ₂ = 96/475 pour tout n ≥ 3. | Réfuté | CYC-0086 | —
[C-493](#c-493) | Conjecture H : une fonction typique de Eₘ est déséquilibrée sur S₃(0), d'où Δₙ → 1 et η₂₃(Eₘ) → 0 ; test à n ≤ 10 indécis (proxys non calibrés). | Conjecture | CYC-0086 | —
[C-494](#c-494) | Aucun seuil de degré : par l'homogénéisation de Strassen, le degré du circuit est sans effet ; l'obstacle booléen est l'idéal du cube. | Réfuté | CYC-0081 | —
[C-495](#c-495) | La branche de rejeu ne lit le circuit qu'une fois, en structure (cases du motif) ; juste ssi défaut de repliement nul (degré ≤ n) ; casse dès le degré n + 1 ; ne s'applique pas aux circuits fonctionnels. | Résultat reproduit | CYC-0088 | —
[C-496](#c-496) | En caractéristique fixe, Frobenius lève l'obstacle de Kronecker ; reste le degré : classe possible D ≲ n^(1+2τ/3), sous H1′ (inférence d'échelle). | Conjecture | CYC-0088 | —
[C-497](#c-497) | Q4 ouverte : f_n est-elle la partie set-multilinéaire d'un circuit de taille 2^(n^σ) ? Oui réfuterait le § 6 tel qu'écrit ou la lecture l. 743. | Inconnu | CYC-0088 | —
[C-498](#c-498) | La branche de rejeu ne s'applique pas aux circuits justes seulement sur le cube : elle lit les cases du motif, faussées dès le degré n + 1. | Réfuté | CYC-0088 | —
[C-499](#c-499) | 𝔽₂ : degré 3 pour tous k, r (corollaire de De Loera 2010 + Youngs 1996) ; majorant vérifié en Lean. | Fait établi | CYC-0087 | —
[C-500](#c-500) | ℚ : degré ≤ min(2k+4, r+5) ; tout corps : ≤ 4r+7 ; croissance au plus linéaire sur la diagonale. | Résultat nouveau candidat | CYC-0087 | —
[C-501](#c-501) | Monotonie par homomorphisme : d^ℚ ≥ 5 sur toute la famille (k ≥ 2) ; croissance ⟺ D_r → ∞ (niveau 3 depuis le cycle 91). | Résultat nouveau candidat | CYC-0087 | —
[C-502](#c-502) | Ouvert : designs de degré croissant sur ℚ (dénominateurs pairs forcés). | Inconnu | CYC-0087 | —
[C-503](#c-503) | Voisinages biparts à la Romero–Tunçel : réfuté sur 𝔽₂ (degré 3). | Réfuté | CYC-0087 | —
[C-504](#c-504) | Mesures partagées : c(r, Q, R) ≥ D·P[X − X′ ≥ R] pour toute matrice admissible, sur tout corps (bloc triangulaire par potentiel lipschitzien). | Résultat nouveau candidat | CYC-0089 | —
[C-505](#c-505) | Mesures partagées : ln(D/c) = Θ(R²/Q) dès que R ≥ √Q ; la constante 1/8 du manuscrit devient 1/2 ; valeurs exactes à R = 1 et sur quatre petits cas. | Résultat nouveau candidat | CYC-0089 | —
[C-506](#c-506) | Comptage par interpolation : dans le modèle à étiquettes toutes peuplées, l'exposant n·(log log n)²/√log n est optimal à une constante près, quelle que soit la matrice admissible. | Résultat nouveau candidat | CYC-0089 | —
[C-507](#c-507) | La famille V₀ f(W₀) du manuscrit n'est pas optimale : 10 contre 8 en (2, 3, 2), 13 contre 10 en (2, 4, 3). | Réfuté | CYC-0089 | —
[C-508](#c-508) | Étiquettes partielles K × K : transport de la borne par potentiel, valeur exacte pour des grappes, borne en 1/Q sous équilibre pour R sous √Q. | Résultat nouveau candidat | CYC-0089 | —
[C-509](#c-509) | La borne par potentiel ne se transporte pas telle quelle aux étiquettes K × K équilibrées : 1/36 contre 9/256 pour une tranche, 0 pour une boule (r = 2) ou un code de petit diamètre. | Réfuté | CYC-0089 | —
[C-510](#c-510) | Levée : pour K équilibré et r ≥ 3, c_{K×K}(R) ≥ \|K\|²·e^{−12R²/Q}/(10√⌈Q/6⌉) pour 1 ≤ R ≤ ⌈Q/6⌉/2, par moyenne sur des potentiels aléatoires. | Résultat nouveau candidat | CYC-0089 | —
[C-511](#c-511) | Les paramètres du manuscrit recopiés sans leurs constantes violent une contrainte du modèle : il faut Q = ⌊λ₀/(128ν)⌋, pas log n/log log n. | Réfuté | CYC-0089 | —
[C-512](#c-512) | CYC-0092 · Comparaison quantitative aux mêmes triplets que Kardeş, avec un budget supplémentaire de (5/4)log₂ v sur la demi-clique. | Résultat nouveau candidat | CYC-0092 | HYP-0075
[C-513](#c-513) | CYC-0092 · Perte additive explicite en log log v dans le budget de NON à tous les grands nombres de sommets. | Résultat nouveau candidat | CYC-0092 | HYP-0075
[C-514](#c-514) | CYC-0092 · Le résultat asymptotique par puissance des triplets natifs de 477 découle déjà de 394, après changement du paramètre et projection. | Résultat nouveau candidat | CYC-0092 | HYP-0075
[C-515](#c-515) | Deux clauses sans variable commune dont l'une a trois littéraux ou plus exigent exactement quatre termes élémentaires : aucun gain sur l'inclusion-exclusion par paires. | Résultat nouveau candidat | CYC-0090 | —
[C-516](#c-516) | Deux clauses binaires : exactement trois termes. Trois clauses binaires : quatre ou cinq. Trois clauses ternaires : entre cinq et huit. | Résultat nouveau candidat | CYC-0090 | —
[C-517](#c-517) | Fausse : deux clauses ternaires disjointes exigent quatre termes. | Réfuté | CYC-0090 | —
[C-518](#c-518) | Conjecture : chaque clause ternaire ajoutée doublerait le nombre de termes. | Conjecture | CYC-0090 | —
[C-519](#c-519) | Pont vers Tseitin : d(coloration) ≤ 2·d(Tseitin₂ du dual), NS et PC, caractéristique ≠ 2, toute quadrangulation (niveau 3). | Résultat nouveau candidat | CYC-0091 | —
[C-520](#c-520) | Tseitin sur le dual : coupe équilibrée ≥ min(k, r), d_PC ≥ ⌊min(k, r)/2⌋ + 1 (𝔽₃ compris), d_NS = 4 + W (niveau 3). | Résultat nouveau candidat | CYC-0091 | —
[C-521](#c-521) | Structure et bornes de G_{k,r} : quadrangulation de ℝP², d_NS ≥ 5 (k ≥ 2), majorants δ(t) et 6k + 3, d = 5 pour k ∈ {2, 3} (niveau 3). | Résultat nouveau candidat | CYC-0091 | —
[C-522](#c-522) | Témoins à maille impaire 9 : G_{4,3} = G_{5,3} = 7 sur 𝔽₅, 𝔽₇, 𝔽_{1000003} ; G_{4,3} ≤ 7 sur ℚ ; G_{4,4} ∈ {7, 8} (niveau 3). | Résultat nouveau candidat | CYC-0091 | —
[C-523](#c-523) | P(G_{k,r}) n'est pas uniforme au sens de Krajíček 2000 (k ≥ 2, niveau 3) ; deux cas de l'argument K₄ ouverts. | Résultat nouveau candidat | CYC-0091 | —
[C-524](#c-524) | Le mécanisme de degré 3 sur 𝔽₂ n'a pas d'analogue linéaire en caractéristique impaire (niveau 3, portée : coefficients constants). | Résultat nouveau candidat | CYC-0091 | —
[C-525](#c-525) | La question 1 se réduit exactement à L_𝒫(d) ; R_p(c) suffirait (niveau 3, conditionnel). | Résultat nouveau candidat | CYC-0091 | —
[C-526](#c-526) | Fausse : la famille entrerait dans le cadre d'Euler de Krajíček 2000. | Réfuté | CYC-0091 | —
[C-527](#c-527) | Conjecture : le degré ne dépend que de la maille impaire g et croît avec elle (p ≥ 5) ; G_{4,4} est le test décisif. | Conjecture | CYC-0091 | —
[C-528](#c-528) | Horaires libres : lemme élargi de l'ensemble sans cycle, et borne additive par les distances c_X(R) ≥ Σ_u P[Bin(2m_u, ½) ≥ m_u + R], sur tout corps. | Résultat nouveau candidat | CYC-0093 | —
[C-529](#c-529) | Horaires libres : sans aucun théorème extérieur, c_X(R) ≥ ½·N^{−8(R−1)/⌈sQ⌉}·#{étiquettes éloignées}, par partition aléatoire des horaires ; fraction constante jusqu'à R/Q ≍ s/ln N. | Résultat nouveau candidat | CYC-0093 | —
[C-530](#c-530) | Horaires libres : à partir d'un théorème publié (Arora 2008, th. 3.1), c_X(R) reste une fraction constante des étiquettes éloignées jusqu'à R/Q ≍ s/√log N ; constantes non chiffrées. | Résultat nouveau candidat | CYC-0093 | —
[C-531](#c-531) | Horaires libres, conditionnel à une prépublication (Chang 2024, th. 3) : décroissance quadratique N^{−(R/(βsQ))²}, et plancher d'ordre n·(log log n)^{3/2}/√log n sur les formules expansives. | Résultat nouveau candidat | CYC-0093 | —
[C-532](#c-532) | Comptage par interpolation à horaires libres : plancher n·(log log n)²/log n sur les formules expansives, constantes explicites, sans aucun théorème de séparation. | Résultat nouveau candidat | CYC-0093 | —
[C-533](#c-533) | Comptage par interpolation à horaires libres : à partir d'Arora 2008, plancher d'ordre n·log log n/√log n sur les formules expansives ; l'écart avec le cas peuplé est un facteur log log n. | Résultat nouveau candidat | CYC-0093 | —
[C-534](#c-534) | Comptage par interpolation à horaires libres : majoration 4·n·(log log n)²/√log n pour toute formule du modèle, par une construction d'horaires qui peuple toutes les étiquettes (sur ℚ). | Résultat nouveau candidat | CYC-0093 | —
[C-535](#c-535) | La moyenne « aveugle » sur des coupes indépendantes ne borne pas c_X par le nombre d'horaires : sur le cube binaire recopié elle tombe en e^{−t²Q/2} quand c_X ne dépend pas de Q. | Réfuté | CYC-0093 | —
[C-536](#c-536) | Aucun plancher ne vaut pour toute formule : si les clauses n'ont aucune variable commune, E*_libre = O(log n). | Réfuté | CYC-0093 | —
[C-537](#c-537) | Ouvert : l'écart restant entre plancher et majorant des horaires libres (log log n avec Arora 2008, √(log log n) sous condition) ; les bornes ne voient pas la taille de l'alphabet imposée par l'équilibre. | Inconnu | CYC-0093 | —
[C-538](#c-538) | Schémas à produit de clauses : inégalité de chute de rang par blocs, et absorption à d lignes de mesure en au plus ⌊kR/(k − d)⌋ points (borne atteinte) ; k = 2, d = 1 redonne les 2R points de Dias et Lima. | Résultat nouveau candidat | CYC-0095 | —
[C-539](#c-539) | Schémas à produit de clauses, coût de type produit : plancher 2^{θ·n^{2/3}/29,1 − 1} sur chaque formule expansive de 𝓕(λ₀), au-dessus de l'ordre √n connu sur cette famille. | Résultat nouveau candidat | CYC-0095 | —
[C-540](#c-540) | Lecture asymptotique du plancher en n^{2/3} (à partir de Brito 2022, cité) ; la conception « √n groupes, peu de lignes, ordre de Taylor √n » que la source disait possible au conditionnel est exclue sur 𝓕(λ₀). | Résultat nouveau candidat | CYC-0095 | —
[C-541](#c-541) | Schémas à produit de clauses : plancher en √n sans source, planchers par classe (groupes fixes : linéaire ; une ligne par groupe ; schémas statiques : n^{2/3}), et modèle affaibli qui montre où s'arrêtent les arguments à un point. | Résultat nouveau candidat | CYC-0095 | —
[C-542](#c-542) | Le schéma par horaires dans le modèle de Dias et Lima : schéma statique, nombre de lignes au plus min(n, r·h·c), souvent bien moins que le compte r·h·c du manuscrit ; la majoration passe au modèle. | Résultat nouveau candidat | CYC-0095 | —
[C-543](#c-543) | Petits cas exacts : le modèle général emploie strictement moins de lignes que le schéma par horaires dans dix instances sur douze, quelle que soit la matrice admissible ; le gain disparaît à grande échelle dans la famille résolue. | Résultat nouveau candidat | CYC-0095 | —
[C-544](#c-544) | Réfuté : la chute de rang, comptée par blocs de colonnes sur une famille aléatoire, donne un plancher en n^{2/3}, pas seulement en √n. | Réfuté | CYC-0095 | —
[C-545](#c-545) | Réfuté sur 𝓕(λ₀), type produit : aucun schéma à produit de clauses n'a un coût 2^{o(n^{2/3})} ; la conception en √n envisagée par la source et la conjecture d'un explorateur tombent. | Réfuté | CYC-0095 | —
[C-546](#c-546) | Réfuté : les planchers des cycles 89 et 93 portent sur le compte de lignes r·h·c du manuscrit, pas sur le coût du modèle publié, où le nombre de lignes est au plus min(n, r·h·c). | Réfuté | CYC-0095 | —
[C-547](#c-547) | Ouvert : la vraie valeur du coût des schémas à produit de clauses entre n^{2/3} et n·(log log n)²/√log n sur les formules expansives ; un schéma au profil n^{2/3} serait un gain réel sur le manuscrit. | Inconnu | CYC-0095 | —
[C-548](#c-548) | Borne d'étirement au-delà du degré n : pour tout ε < 2τ/3 (ρ pris après ε) et tout σ′ < σ, aucun circuit à constantes dans F_p, de degré formel ≤ n^(1+ε) et de taille ≤ 2^(n^σ′), n'est juste sur le cube pour f_n (n assez grand). | Résultat nouveau candidat | CYC-0094 | —
[C-549](#c-549) | État initial confirmé : la borne d'étirement vaut pour les circuits justes sur le cube, à constantes dans F_p, de degré formel ≤ n + c·n^σ/log₂(3n) (tout c < 1, σ′ < σ), par pliage tronqué par spécialisations à 0 et 1 et poids triangulaires ; forme renforcée : degré total libre si chaque monôme du motif a au plus k blocs en excès. | Résultat nouveau candidat | CYC-0094 | —
[C-550](#c-550) | Ouvert : la borne d'étirement s'étend-elle aux circuits justes sur le cube de degré formel n^(1+c) pour une constante c appréciable (au-delà de n^(1+τ)) ? Il faudrait un traitement par lots à coût par requête indépendant du degré formel, ou une réduction de degré bon marché sur le cube. | Inconnu | CYC-0094 | —
[C-551](#c-551) | Degré du Nullstellensatz à deux termes : D = 3d si car F ≠ 2, D = 2d si car F = 2, pour tout tenseur de rang > 2 (niveau 3). | Résultat nouveau candidat | CYC-0096 | —
[C-552](#c-552) | Minorant 3d hors de la caractéristique 2, par le témoin T/2 ou l'obstruction 2·TᵀCT = 0 (niveau 3). | Résultat reproduit | CYC-0096 | —
[C-553](#c-553) | Lemme de contraction vers W en toute caractéristique, sans la classification de caractéristique 0 de Landsberg et Manivel (niveau 3). | Résultat nouveau candidat | CYC-0096 | —
[C-554](#c-554) | Transport d'un certificat par restriction et regroupement des modes : D(T)/d ≤ D(T′)/m (niveau 3). | Résultat nouveau candidat | CYC-0096 | —
[C-555](#c-555) | Certificat de degré 2d par une quadrique nulle sur Segre dont la forme polaire a T dans son radical ; effectif en caractéristique 2 (niveau 3). | Résultat nouveau candidat | CYC-0096 | —
[C-556](#c-556) | Le degré ne voit pas le rang limite : W complété et S ont le même degré sur tout corps (niveau 3). | Résultat nouveau candidat | CYC-0096 | —
[C-557](#c-557) | Valeurs exactes des sept témoins : 3d hors caractéristique 2, 2d sur 𝔽₂ (fait fini, niveau 3). | Résultat nouveau candidat | CYC-0096 | —
[C-558](#c-558) | Réfuté : l'extension de « 3d » à 𝔽₂ ; sur 𝔽₂ le degré vaut 2d pour tout tenseur de rang > 2. | Réfuté | CYC-0096 | —
[C-559](#c-559) | Conjecture : à r ≥ 3 termes, le degré chute sous d(r + 1) si et seulement si 0 < car F ≤ r. | Conjecture | CYC-0096 | —
[C-560](#c-560) | Une évaluation du prolongement masqué distingue au plus ν(S) ≤ β(S) ≤ ⌊log₂\|S\|⌋ indices ; 1 dans une chaîne, K pour K applications additives séparantes. | Résultat nouveau candidat | CYC-0097 | —
[C-561](#c-561) | ν n'est pas toujours atteint : 𝒫(ℤ₄) a ν = 3 et au plus 2 indices distingués pour tout n ; Λ et 𝒫(ℤ₃) ont ν < β. | Résultat nouveau candidat | CYC-0097 | —
[C-562](#c-562) | Réfuté : « le maximum du nombre d'indices distingués vaut toujours ν(S) » ; 𝒫(ℤ₄) donne 2 pour ν = 3. | Réfuté | CYC-0097 | —
[C-563](#c-563) | f̂(z) ne dépend de f que sur D(z) et coûte exactement \|D(z)\| requêtes ; D(z) se trouve sans requête par les préfixes ; critère exact de détermination. | Résultat nouveau candidat | CYC-0097 | —
[C-564](#c-564) | Erreur optimale de décision à q évaluations : (1 − κ_q)/(2 − κ_q), soit (N − C_q)/(2N − C_q) sous la symétrie des rails. | Résultat nouveau candidat | CYC-0097 | —
[C-565](#c-565) | Restitution : minoration L_q pour tout 𝒵, valeur exacte L_q sous symétrie, (N − C_q)/(N + 1) si la réponse désigne le témoin ; l'adaptativité peut aider. | Résultat nouveau candidat | CYC-0097 | —
[C-566](#c-566) | Version interactive en boîte noire : les couples réalisables sont s ≥ c(1 − κ_q) ; le prouveur n'apporte rien. | Résultat nouveau candidat | CYC-0097 | —
[C-567](#c-567) | 3-SAT : G_F = f̂ pour l'indicatrice des solutions ; G_F = H si et seulement si F est insatisfaisable ; extraction en v tests ou r évaluations. | Résultat nouveau candidat | CYC-0097 | —
[C-568](#c-568) | Réfuté : « les circuits factorisés de P_F et Q_F et l'extraction en O(r) valent sans commutativité » ; faux dans les matrices booléennes 2 × 2. | Réfuté | CYC-0097 | —
[C-569](#c-569) | Réfuté : « sous la symétrie des rails, la restitution vaut (N − C_q)/(N + 1) » ; Π₃ donne 3/5 contre 2/5. | Réfuté | CYC-0097 | —
[C-570](#c-570) | Frontière haute : D = 2(n + 1) sur ℚ et sur 𝔽_p pour p > n ; D_p(n) ≥ 2p et monotonie (niveau 3). | Résultat reproduit | CYC-0098 | —
[C-571](#c-571) | Chute du degré pour p ≤ n hors des n + 1 = m·p^T : D_p(n) ≤ 2·(tête de n + 1 en base p) (niveau 3). | Résultat nouveau candidat | CYC-0098 | —
[C-572](#c-572) | Seconde preuve de chute pour p \| n par Cayley–Hamilton sur YX, jamais meilleure que C-571 (niveau 3). | Résultat nouveau candidat | CYC-0098 | —
[C-573](#c-573) | Réduction homogène D = 2e et minorant par blocs égal à la plus grande part de Jordan d'un produit tensoriel modulaire (niveau 3). | Résultat nouveau candidat | CYC-0098 | —
[C-574](#c-574) | Encadrement explicite de D_p(n) à p fixé et nouvelles valeurs exactes pour p = 3, assistées par ordinateur (niveau 3). | Résultat nouveau candidat | CYC-0098 | —
[C-575](#c-575) | Table exacte n ≤ 6 sur 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇ et ℚ, et D₂(7) = 10 (faits finis, niveau 3). | Résultat nouveau candidat | CYC-0098 | —
[C-576](#c-576) | Conjecture : la chute vaut aussi aux n + 1 = m·p^T ; vérifiée en (2, 3), (3, 5), (2, 7) ; plus petit cas ouvert (3, 8). | Conjecture | CYC-0098 | —
[C-577](#c-577) | Loi conjecturée en base p pour le degré à p fixé ; D_p(n) de l'ordre de n. | Conjecture | CYC-0098 | —
[C-578](#c-578) | Réfuté au bord : la conjecture C2 énoncée pour n ≥ 1 ; remplacée par C-579 (n ≥ 2). | Réfuté | CYC-0098 | —
[C-579](#c-579) | Conjecture : à partir de n = 2, le degré monte d'au plus 2 quand n croît de 1 ; elle entraîne C1. | Conjecture | CYC-0098 | —
[C-580](#c-580) | Pour toute fonction monotone non nulle et tout DAG signé exact de S portes, le minimum monotone M vérifie M+1 ≤ (S+1)χ, où χ est le nombre chromatique des conflits des traces choisies sur les minimaux. Pour F₂, F₃ et G sous la justification commune de CYC-0099, χ ≤ 2^t binom(n,t). | Fait établi | CYC-0099 | HYP-0076
[C-581](#c-581) | Sur les triplets distincts, G et F₃ demandent 2^{n^{Ω(1)}} portes monotones, tandis que G admet un DAG signé polynomial. | Fait établi | CYC-0099 | —
[C-582](#c-582) | La majoration M+1 ≤ (S+1) 2^t binom(n,t) s’étend aux trois modèles si I varie par occurrence, ou si seules les oppositions entre les deux fils à une coupe ET choisie par trace comptent. | Réfuté | CYC-0099 | —
[C-583](#c-583) | Pour F₂, M+1 ≤ (S+1) 2^t binom(n,t) sans condition de trace dès 1 ≤ t ≤ n. | Fait établi | CYC-0099 | —
[C-584](#c-584) | Pour G ou F₃, un DAG signé exact de taille polynomiale exigerait 2^{n^{Ω(1)}} groupes compatibles pour tout choix de traces minimales, et t log₂(2en/t) ≥ n^δ pour un δ>0 à n assez grand sous justification commune. | Fait établi | CYC-0099 | —
[C-585](#c-585) | Pour le rang des entrées des t NON, M=2^t, les coupes et feuilles coûtent au plus M(s+t) portes monotones. À coût monotone partagé B, on restitue les mots et la sortie avec t NON et au plus B+6M+t portes. Si p est le maximum d’intervalles d’inversion disjoints, p coupures sont nécessaires et suffisantes pour regrouper sans inversion interne. On recalcule alors la sortie avec ⌈log₂(p+1)⌉ NON et un surcoût polynomial. | Résultat nouveau candidat | CYC-0100 | HYP-0077
[C-586](#c-586) | Pour chaque D fixé et tout v assez grand, tout circuit de taille ≤b^D et t≤⌈log₂ b⌉ NON pour la demi-clique ou le contrôle entier en P impose p≥2^{T*}, T*=⌊2 log₂ v−16 log₂⌈log₂ v⌉⌋−6. Le contrôle impose même p≥2^d, d maximal tel que (2^{d+1}−1)u²≤b. | Résultat nouveau candidat | CYC-0100 | HYP-0077
[C-587](#c-587) | Un dialogue déterministe polynomial sur les rangs et valeurs de H se reproduit par une feuille monotone commune dépendant du dialogue si les coupes sont économiques. Pour les bandes de poids cela vaut aussi sur un nombre polynomial d’intervalles de rang constant quand 2^Δ=O(log b). Une montée par bloc disjoint exigeant plus de b^D portes monotones, D>0 fixé, donne au plus O_D(b/log b) montées, insuffisantes pour Δ=o(log log v). | Résultat nouveau candidat | CYC-0100 | HYP-0077
[C-588](#c-588) | Un nombre maximal p=M−1 de coupures forcées pour un classement donné implique que la fonction ne peut être calculée par une seule feuille monotone de taille polynomiale. | Réfuté | CYC-0100 | —

## C-001

Toute liste finie, deux prédicats décidables, comptage par position et union inclusive.

L’audit du cycle 1 rattache la preuve Lean Labo.inclusionExclusion à cette identité classique (niveau 4).

Version 1 · Inventaire documentaire du laboratoire · `depot:CYC-0001/audit` · `depot:CYC-0001/journal-lean`

## C-002

Toute liste finie, deux prédicats décidables sur ses valeurs, comptage des occurrences.

Le classement de HYP-0001 et le calcul par masques documentent la double contribution de la position commune.

Version 1 · Inventaire documentaire du laboratoire · `depot:CYC-0001/experience` · `depot:CYC-0001/critique` · [CYC-0001-addition.md](../../laboratoire/04_HYPOTHESES/REJECTED/CYC-0001-addition.md)

## C-003

3-CNF et équations Hx=b sur F₂, arbre binaire de clauses fourni. w est la dimension maximale d’intersection des espaces de formes aux coupures. Le coût inclut les opérations binaires.

Niveau 3 pour la preuve mathématique revue. La borne C·4^w·(N+1)^e vise les entrées explicites au nombre de variables de taille polynomiale en N et l’arbre fourni. Deux dérivations et l’audit indépendant concordent. La preuve générale de la machine dans Lean reste ouverte. L’antériorité du paramètre est documentée.

Version 2 · Direction CYC-0002 · `depot:CYC-0002/demonstration` · `depot:CYC-0002/critique` · `depot:CYC-0002/formalisation` · `depot:CYC-0002/experience` · `depot:CYC-0002/cible-lean` · `depot:CYC-0002/audit`

## C-004

Trois clauses sous la loi uniforme des solutions d’un système de parités. Ce cas témoin figure dans le carnet antérieur à l’exploration du cycle 2.

Le dénombrement sur les 64 choix de deux mots libres et l’argument des sept puis six choix concordent.

Version 1 · Inventaire documentaire du laboratoire · [17-clauses-mixtes.md](../../fiches/17-clauses-mixtes.md) · [clauses-mixtes.json](../../experiences/clauses-mixtes.json)

## C-005

Décomposition du graphe d’incidence fournie, selon le modèle et les conventions du corollaire 25.

Référence publiée utilisée pour la comparaison bibliographique. La largeur d’incidence est le paramètre de ce résultat.

Version 1 · Inventaire documentaire du laboratoire · `depot:CYC-0002/litterature` · [19-comptage-structure.md](../../fiches/19-comptage-structure.md)

de Colnet, Szeider et Zhang, IJCAI 2024, corollaire 25. <https://ijcai.org/proceedings/2024/367>

## C-006

3-CNF explicite avec une clause xᵢ ∨ xⱼ ∨ yᵢⱼ par paire et yᵢⱼ privée. Variables libres, arbres binaires pleins à feuilles bijectives.

Le transfert de la largeur classique, les deux inégalités et la positivité sont établis pour tout n. Revue de niveau 3 du cycle et contrôles finis.

Version 2 · Direction-PNE · `depot:CYC-0003/demonstration` · `depot:CYC-0003/critique` · `depot:CYC-0003/experience` · `depot:CYC-0003/audit` · [clique_privee.py](../../laboratoire/07_EXPERIMENTS/clique_privee.py)

## C-007

Arbres binaires pleins sur les clauses d’origine. Un enregistrement explicite par clé positive. L inclut l’arbre.

Sur la famille Fₙ, l’optimum sur les arbres contient déjà au moins 2^⌈2n/3⌉ clés à une coupure. Cette quantité dépasse tout polynôme en L.

Version 1 · Direction-PNE · `depot:CYC-0003/demonstration` · `depot:CYC-0003/critique` · `depot:CYC-0003/experience` · `depot:CYC-0003/audit` · [CYC-0003-clique.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0003-clique.json)

## C-008

n ≥ 3, m=C(n,2), variables principales et privées toutes comptées, encodage et arbre explicites. Sortie entière en binaire.

Les k zéros publics forcent exactement C(k,2) variables privées. La preuve borne aussi les opérations sur les entiers. L’énumération exhaustive retrouve les quatre comptes pour n=3 à 6.

Version 1 · Direction-PNE · `depot:CYC-0003/demonstration` · `depot:CYC-0003/critique` · `depot:CYC-0003/experience` · `depot:CYC-0003/audit` · [CYC-0003-clique.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0003-clique.json) · [clique_privee.py](../../laboratoire/07_EXPERIMENTS/clique_privee.py)

## C-009

N=2ⁿ. Pour une constante universelle c≥1, il suffit d’un ε>0 commun à tout β>0 assez petit tel que Gap-MCSP[2^(βn)/(cn),2^(βn)] échappe à Circuit[N^(1+ε)]. DAG généraux, famille non uniforme, correction sur la promesse.

Le théorème établit l’implication. Sa prémisse demeure ouverte. Convention de la définition 2.4, NON pour Size strictement supérieure à la borne haute.

Version 1 · Direction-PNE · `depot:CYC-0003/litterature` · [01-probleme.md](../../fiches/01-probleme.md)

Oliveira, Pich et Santhanam (2021), th. 1.4 et déf. 2.4. <https://theoryofcomputing.org/articles/v017a011/v017a011.pdf>

## C-010

Révision 88f8c84. Reconstruction de petites formules sur une table entière promise par des DAG non uniformes. La traduction vers les modèles usuels est une obligation distincte.

La signature prend R en argument. La pièce établit le caractère conditionnel, indépendamment de la vérité de R.

Version 1 · Direction-PNE · [README.md](../../fiches/khanukov-p-np2/README.md) · `depot:CYC-0003/litterature`

Khanukov, Conditional.lean, rév. 88f8c84. <https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/ConditionalSeparation/Conditional.lean>

## C-011

Révision 72bc8ad, BoolCircuit, taille mesurée par le nombre de nœuds, type sans condition de correction pour SAT.

Relecture du témoin autonome et nouvelle vérification des deux théorèmes avec Lean 4.24.0 le 27 novembre 2026 (propext, Quot.sound).

Version 1 · Direction-PNE · [Refutation.lean](../../fiches/DominicBreuker-p_versus_np/Refutation.lean) · [README.md](../../fiches/DominicBreuker-p_versus_np/README.md)

## C-012

Évaluations linéaires de deux sous-espaces et bord du parent défini en tenant compte des feuilles extérieures. Prédicats locaux arbitraires.

L’argument bijectif et ses inverses compilent avec Lean 4.24.0. La campagne compare les cases à une autre méthode. Portée limitée au recollement local.

Version 1 · Direction CYC-0002 · `depot:CYC-0002/formalisation` · `depot:CYC-0002/experience` · [Recollement.lean](../../laboratoire/06_LEAN/CYC-0002/Recollement.lean)

## C-013

Représentation directe de longueur N polynomiale en le nombre de variables dans la famille témoin, sans parités et avec une feuille par clause.

Les clauses x_i OU x_j de toutes les paires ont une largeur Ω(m) sur tout arbre, avec N polynomial en m.

Version 1 · Direction CYC-0002 · [limite-largeur.md](../../laboratoire/01_PROBLEM/cycle-0002/limite-largeur.md) · [largeur_clique.py](../../experiences/largeur_clique.py)

## C-014

Trois entrées explicites sans parité. À n=4 les deux arbres isolent, à la racine, un triangle ou deux paires disjointes. Test du prototype Python.

Exécution de compter puis parcours des tables réellement construites. Les comptes coïncident avec l’oracle de CYC-0003. L’essai et sa commande figurent dans le bilan.

Version 1 · Direction-PNE · [CYC-0003.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md) · [recollement.py](../../laboratoire/07_EXPERIMENTS/CYC-0002/recollement.py) · `depot:CYC-0003/audit`

## C-015

n≥1, N=2ⁿ, 0≤a≤b, base B₂ à constantes libres, fan-out libre. q compte les portes extérieures non affines. M compte les tables de taille intérieure ≤b.

Le rédacteur démontre par induction le certificat en chaque point OUI. L’auditeur valide au niveau 3 la preuve, le décompte et le contrôle explicite du rang après réponse à la critique.

Version 2 · Direction-PNE · `depot:CYC-0005/demonstration` · `depot:CYC-0005/experience` · `depot:CYC-0005/critique` · `depot:CYC-0005/audit` · [CYC-0005-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0005-reponse.md)

## C-016

Circuits XOR–ET–NON, nombre minimal de portes ET. Le certificat doit passer par le point spécifié.

Composer les lemmes 3 et 5. L’application aux séparateurs de la promesse avec base B₂ est enregistrée séparément.

Version 1 · Direction-PNE · `depot:CYC-0005/litterature` · [27-gap-mcsp-portes-non-affines.md](../../fiches/27-gap-mcsp-portes-non-affines.md)

Chistopolskaya et Podolskii, lemmes 3 et 5 (preuve du lemme 5 attribuée à Kulikov). <https://eccc.weizmann.ac.il/report/2018/174/revision/1/download/>

## C-017

Les 256 tables sur trois bits, toutes les portes binaires, sources constantes et projections, sortie sur source de taille zéro.

Énumération des 16 portes sur toutes les paires de sources, dédoublonnage des tables et contrôle combinatoire par le nombre de variables essentielles.

Version 1 · Direction-PNE · [27-gap-mcsp-portes-non-affines.md](../../fiches/27-gap-mcsp-portes-non-affines.md) · `depot:CYC-0005/spec`

## C-040

Arbre binaire d’occurrences fourni, variables ordinaires, b taille du bord parent, s taille de l’union des deux bords enfants après préparation des coordonnées.

La résolution d’un pivot préserve l’existence d’une extension et la largeur deux. Le noyau Lean vérifie ce pas local. Un oracle indépendant a reproduit 225 212 bits du support.

Version 1 · Direction-PNP · `depot:CYC-0004/demonstration` · `depot:CYC-0004/experience` · `depot:CYC-0004/critique` · `depot:CYC-0004/audit` · `depot:CYC-0004/journal-lean` · [resultats.json](../../laboratoire/07_EXPERIMENTS/CYC-0004/deux_cnf/resultats.json)

## C-041

Variables ordinaires, N longueur binaire de l’entrée explicite et de l’arbre. Les branches des enfants portent la même affectation du même transversal global.

La recherche en O(3ᵈ poly(N)) et les 2ᵈ branches binaires comprennent le coût de trouver le transversal. Le test énumère les clés des formules non conditionnées, y compris celles qui sont refusées.

Version 1 · Direction-PNP · `depot:CYC-0004/demonstration` · `depot:CYC-0004/experience` · `depot:CYC-0004/critique` · `depot:CYC-0004/audit` · [passage_ternaire.py](../../laboratoire/07_EXPERIMENTS/CYC-0004/passage_ternaire.py)

## C-042

ROBDD explicites sur les seules coordonnées originales de la frontière. Les deux entrées partagent un ordre et les deux terminaux sont exclus des mesures de taille.

La projection du poids indexé réalise HWB, dont tout OBDD exige 2^Ω(n) nœuds pour un encodage et un arbre de O(n log²(n+2)) bits. Cette réfutation s’applique même si les deux enfants sont fournis déjà compilés.

Version 1 · Direction-PNP · `depot:CYC-0004/demonstration` · `depot:CYC-0004/experience` · `depot:CYC-0004/critique` · `depot:CYC-0004/audit` · [resultats.json](../../laboratoire/07_EXPERIMENTS/CYC-0004/obdd/resultats.json) · [encodage_hwb.py](../../laboratoire/07_EXPERIMENTS/CYC-0004/encodage_hwb.py)

## C-043

Famille concrète encodage_hwb.py, n≥1, q=ceil(log₂(n+1)). Les nœuds sont les préfixes successifs et les feuilles. La taille des interfaces est calculée sur les occurrences originales.

Permutation constructive des clauses, borne sur les variables simultanément actives, calcul indépendant des frontières. À n=256, le maximum mesuré est 29 pour 17 681 clauses.

Version 1 · Direction-PNP · `depot:CYC-0004/demonstration` · `depot:CYC-0004/experience` · `depot:CYC-0004/critique` · `depot:CYC-0004/audit` · [arbre_hwb.md](../../laboratoire/07_EXPERIMENTS/CYC-0004/arbre_hwb.md) · [arbre_hwb.py](../../laboratoire/07_EXPERIMENTS/CYC-0004/arbre_hwb.py)

## C-044

DAG binaires généraux non uniformes en base B₂, constantes disponibles, partage et profondeur libres. N=2ⁿ.

Le codage topologique des circuits intérieurs majore log₂ M(n,b). Le certificat et le rejet de toutes les tables au-dessus du seuil haut donnent la borne pour tout circuit extérieur correct.

Version 1 · Direction-PNE · `depot:CYC-0005/demonstration` · `depot:CYC-0005/audit`

## C-045

DAG binaires généraux non uniformes en base B₂, constantes disponibles, partage et profondeur libres. N=2ⁿ.

Sur cinq ancres OUI, la somme des minima vaut 25 pour un circuit dont q(D)+1 vaut 7.

Version 1 · Direction-PNE · `depot:CYC-0005/experience` · [CYC-0005-certificats.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0005-certificats.json) · `depot:CYC-0005/audit`

## C-046

DAG binaires généraux non uniformes en base B₂, constantes disponibles, partage et profondeur libres. N=2ⁿ.

Le +1 est nécessaire même quand les deux côtés non vides de la promesse couvrent toutes les tables.

Version 1 · Direction-PNE · `depot:CYC-0005/critique` · [CYC-0005-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0005-contradiction.md) · `depot:CYC-0005/audit`

## C-047

DAG binaires généraux non uniformes en base B₂, constantes disponibles, partage et profondeur libres. N=2ⁿ.

Le test d’égalité à t₀ est la conjonction de N littéraux. Il emploie N−1 portes ET et au plus N portes de négation. Il isole l’obligation positive perdue dans un argument qui se limite à une ancre.

Version 1 · Direction-PNE · [CYC-0005-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0005-reponse.md) · `depot:CYC-0005/audit`

## C-048

n≥1, N=2ⁿ, entiers 0≤a≤b, DAG binaires B₂ à partage libre. κ minimise le nombre de blocs d’enveloppe affine incluse dans Eᵦ. v compte les portes non affines dont chacun des deux fils varie sur Y.

L’égalité des fibres acceptantes avec les solutions des équations affines établit les deux inégalités pour les mêmes D et Y. Revue contradictoire et audit de niveau 3.

Version 2 · Direction-PNE · `depot:CYC-0007/demonstration` · `depot:CYC-0007/critique` · `depot:CYC-0007/formalisation` · `depot:CYC-0007/audit` · [CYC-0007-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0007-reponse.md)

## C-049

Promesses finies dans la même base B₂. En trois variables, l’évaluation porte sur le DAG explicite separateur_polynome.

La partition explicite et un point interdit dans l’enveloppe complète prouvent le minimum. Le programme énumère indépendamment les partitions et évalue le DAG sur les 256 tables.

Version 1 · Direction-PNE · [33-partitions-affines-tables-oui.md](../../fiches/33-partitions-affines-tables-oui.md) · [partitions_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/partitions_gap_mcsp.py) · [certificats_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/certificats_gap_mcsp.py) · `depot:CYC-0005/experience`

## C-050

N=2ⁿ, c≥1 et 0<β<1 fixés, puis n assez grand. Dans la base B₂, a=⌊2^(βn)/(cn)⌋, b=⌊2^(βn)⌋, M=|Eᵦ|, B(k)=max(0,N−1−⌊log₂(M/k)⌋). Le minorant concerne tous les DAG corrects.

L’indépendance affine des N+1 sommets impose une taille maximale des blocs. Des groupes d’indicatrices d’adresse rendent cette estimation précise à O(log n) près pour le logarithme.

Version 1 · Direction-PNE · `depot:CYC-0007/demonstration` · `depot:CYC-0007/critique` · `depot:CYC-0007/audit`

## C-051

Promesses de Gap-MCSP et circuits généraux du cycle.

Un fil constant sur Y peut encore réduire le volume ambiant de la fibre.

Version 1 · Direction-PNE · [CYC-0007-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0007-contradiction.md) · `depot:CYC-0007/experience` · `depot:CYC-0007/audit`

## C-052

Promesses de Gap-MCSP et circuits généraux du cycle.

Le circuit du contradicteur réalise κ=2 avec w=0.

Version 1 · Direction-PNE · [CYC-0007-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0007-contradiction.md) · `depot:CYC-0007/experience` · `depot:CYC-0007/audit`

## C-053

Base B₂, sources constantes libres, sortie sur une source admise. Ancres S={0,e₁,…,e₈}.

Énumération exhaustive des tables à zéro, une ou deux portes, puis des 511 blocs possibles et calcul du minimum sur leurs partitions.

Version 1 · Direction-PNE · [simplexe_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/simplexe_gap_mcsp.py) · [CYC-0007-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0007-contradiction.md) · [partitions_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/partitions_gap_mcsp.py) · [certificats_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/certificats_gap_mcsp.py) · `depot:CYC-0007/audit`

## C-059

Rejeu rétrospectif de ces deux seules présentations avec les clauses seules en entrée. Le détecteur borné de CYC-0024 s'abstenait sur la première. L'ordre circulaire et les noms des lampes ne sont pas fournis au moteur. Le numéro de cette entrée du registre ne date pas le rejeu.

Après la clôture du cycle, exécution du sélecteur et de l'exécuteur du cycle 6. L'oracle local a contrôlé les 41 et 55 nœuds. L'énumération indépendante des 1 024 mots par formule donne 101 et zéro solutions. La fiche contient la commande et sa sortie.

Version 1 · codex-retrospective · [2026-11-28-transferts-entre-cycles.md](../../fiches/2026-11-28-transferts-entre-cycles.md) · [temoin-10.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0029/temoin-10.cnf) · [regle.py](../../laboratoire/07_EXPERIMENTS/CYC-0006/regle.py) · [executer.py](../../laboratoire/07_EXPERIMENTS/CYC-0006/executer.py) · `depot:CYC-0029/experience`

## C-060

Clauses explicites, m occurrences, N bits, k = 3⌈log₂(m+2)⌉+9, termes de bord syntaxiques. Krom en largeur brute deux, sinon tables denses. Les identifiants peuvent être renommés.

Le secours énumère au plus 3^{4(k+1)} configurations par sous-problème. L’ordre donne des sacs de taille au plus 5(k+1) sous la promesse, contenant les unions des bords enfants. Les prototypes et l’audit vérifient les mécanismes.

Version 1 · Direction-PNP · `depot:CYC-0006/demonstration` · `depot:CYC-0006/experience` · `depot:CYC-0006/audit` · [regle.md](../../laboratoire/01_PROBLEM/cycle-0006/regle.md) · [separateurs.md](../../laboratoire/07_EXPERIMENTS/CYC-0006/separateurs.md) · [choix.py](../../laboratoire/07_EXPERIMENTS/CYC-0006/choix.py) · [regle.py](../../laboratoire/07_EXPERIMENTS/CYC-0006/regle.py)

## C-061

Encodage à registre d’incréments et multiplexeur de CYC-0004, avec clauses extérieures, N longueur explicite. Le degré minimum seul est une heuristique, la garantie inclut le secours.

Le peigne d’existence donne des sacs de largeur au plus 3q+9, q bits d’indice. Ce majorant rentre dans le seuil de la règle. Trois présentations de six tailles ont exercé la construction, les calculs denses ont été exécutés jusqu’à n=16.

Version 1 · Direction-PNP · `depot:CYC-0006/demonstration` · `depot:CYC-0006/experience` · `depot:CYC-0006/audit` · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0006/mesures.json) · [arbre_hwb.md](../../laboratoire/07_EXPERIMENTS/CYC-0004/arbre_hwb.md)

## C-062

Règle gelée : représentation dense en présence d’une occurrence de largeur trois. Sortie d’un support à chacun des nœuds. Les petites exécutions limitées par budget ne changent pas cette spécification.

Les parités y_ij=x_i XOR x_j exprimées en quatre clauses donnent un bord de n−1 bits publics à la première élimination publique. Toutes les 2^(n−1) affectations y sont possibles. La taille de l’entrée est O(n² log(n+2)).

Version 1 · Direction-PNP · `depot:CYC-0006/demonstration` · `depot:CYC-0006/experience` · `depot:CYC-0006/audit` · `depot:CYC-0006/journal-lean` · [temoin.py](../../laboratoire/07_EXPERIMENTS/CYC-0006/temoin.py)

## C-063

n ≥ 4 bits publics, variables privées par paire, quatre occurrences de largeur trois par paire. Tous les arbres gardent chaque occurrence en feuille.

Les sous-arbres d’occurrences des variables publiques s’intersectent deux à deux et ont un nœud commun. Une de ses trois arêtes au plus appartient à au moins ⌈2n/3⌉ sous-arbres. Chacune des affectations à ces bits a une extension globale ; l’injection dans les clés du bord reste valable en présence de variables privées.

Version 1 · Direction-PNP · `depot:CYC-0006/demonstration` · `depot:CYC-0006/experience` · `depot:CYC-0006/audit` · `depot:CYC-0006/formalisation` · [Extension.lean](../../laboratoire/06_LEAN/CYC-0006/Extension.lean) · [temoin.py](../../laboratoire/07_EXPERIMENTS/CYC-0006/temoin.py)

## C-064

Contrôle supplémentaire après gel du sélecteur sur le même arbre de CYC-0006. Les frontières sont conservées explicitement par leurs noms. La taille de table exclut les listes de noms, l’arbre et les autres tables.

Deux présentations dont une renommée ; comparaison de toutes les tables intermédiaires avec le moteur initial sur les petites tailles. Au-delà des plafonds de la variante, le contrôle annonce qu’il s’arrête.

Version 1 · Direction-PNP · [support_universel.py](../../laboratoire/07_EXPERIMENTS/CYC-0006/support_universel.py) · [support_universel.md](../../laboratoire/07_EXPERIMENTS/CYC-0006/support_universel.md) · `depot:CYC-0006/experience`

## C-065

Promesses de Gap-MCSP et circuits généraux du cycle.

Le témoin contradictoire donne trois codes occupés alors que deux blocs suffisent.

Version 1 · Direction-PNE · [CYC-0007-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0007-contradiction.md) · `depot:CYC-0007/experience` · `depot:CYC-0007/audit`

## C-066

DAG de la base complète B₂, constantes disponibles, portes comptées une fois, profondeur et réutilisation libres. N=2ⁿ. a=⌊2^(βn)/(cn)⌋, b=⌊2^(βn)⌋, m=a−n−1≥0. Base uniforme sur les tables distinctes de Eₘ et masque affine indépendant uniforme.

Audit partiel au niveau 2. Les deux exemples jouets et le cas admissible n=44 ne décident pas l’existence de bonnes longueurs arbitrairement grandes au budget nN pour chaque couple fixé.

Version 2 · Direction-PNE · `depot:CYC-0009/spec` · `depot:CYC-0009/demonstration` · `depot:CYC-0009/critique` · `depot:CYC-0009/formalisation` · `depot:CYC-0009/audit` · [CYC-0009-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md)

## C-067

DAG de la base complète B₂, constantes disponibles, portes comptées une fois, profondeur et réutilisation libres. N=2ⁿ. Même promesse et mêmes lois que pour la conjecture, présence de tous les DAG du budget dans sa portée.

La marge n+1 finance le masque et la combinaison. Un séparateur accepte toutes ses sorties et au plus |Eᵦ| tables sous l’uniforme. Le codage des circuits intérieurs donne |Eᵦ|/2ᴺ=o(1). Transfert conditionnel vérifié sur papier.

Version 1 · Direction-PNE · [36-distinction-tables-masquees-gap-mcsp.md](../../fiches/36-distinction-tables-masquees-gap-mcsp.md) · `depot:CYC-0009/spec` · `depot:CYC-0009/litterature`

## C-068

DAG de la base complète B₂, constantes disponibles, portes comptées une fois, profondeur et réutilisation libres. N=2ⁿ. Ensemble d’adresses I non vide. La table de base peut avoir une loi quelconque indépendante du masque.

Développer le masque dans la somme des coordonnées donne un caractère linéaire du tirage uniforme. Les 255 cas non vides ont été contrôlés séparément pour chaque loi de base à trois variables.

Version 1 · Direction-PNE · [distinction_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/distinction_gap_mcsp.py) · [certificats_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/certificats_gap_mcsp.py) · [CYC-0009-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-ouverture.txt) · [36-distinction-tables-masquees-gap-mcsp.md](../../fiches/36-distinction-tables-masquees-gap-mcsp.md)

## C-069

DAG de la base complète B₂, constantes disponibles, portes comptées une fois, profondeur et réutilisation libres. N=2ⁿ. Calibrations finies, m choisi indépendamment des paramètres asymptotiques du cycle.

Après déduplication des tables de base, chaque paire fonction–masque a poids égal. Sommer les excès de masse point par point donne le maximum exact sur tous les tests, même de taille illimitée.

Version 1 · Direction-PNE · [distinction_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/distinction_gap_mcsp.py) · [certificats_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/certificats_gap_mcsp.py) · [CYC-0009-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-ouverture.txt) · [36-distinction-tables-masquees-gap-mcsp.md](../../fiches/36-distinction-tables-masquees-gap-mcsp.md)

## C-070

DAG de la base complète B₂, constantes disponibles, portes comptées une fois, profondeur et réutilisation libres. N=2ⁿ. Assertion locale uniquement, m=1, sans les seuils asymptotiques.

La parité entière à sept XOR a un avantage de 1/2.

Version 1 · Direction-PNE · [distinction_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/distinction_gap_mcsp.py) · [certificats_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/certificats_gap_mcsp.py) · [CYC-0009-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-ouverture.txt) · [36-distinction-tables-masquees-gap-mcsp.md](../../fiches/36-distinction-tables-masquees-gap-mcsp.md)

## C-080

Arbre binaire d’occurrences sur une 3-CNF explicite. CNF sur les coordonnées originales, clauses de largeur au plus trois, limite vérifiée après normalisation de chaque résolvante. Les refus et les non-constances indéterminées ont des sens distincts.

L’élimination exacte porte sur un pivot et O((s+1)^4) paires par pivot, pour s variables dans les bords enfants. Le tri, les mots de bord et les trois essais d’affectation restent polynomiaux. Un arrêt laisse le verdict indéterminé.

Version 1 · Direction-PNP · `depot:CYC-0008/demonstration` · `depot:CYC-0008/experience` · `depot:CYC-0008/audit` · [regle.md](../../laboratoire/01_PROBLEM/cycle-0008/regle.md) · [fusion.py](../../laboratoire/07_EXPERIMENTS/CYC-0008/fusion.py)

## C-081

Des triplets de variables distinctes ; chaque coordonnée de bord reste nommée. La deuxième assertion utilise le tri des occurrences et des pivots sur la clique par le sélecteur de CYC-0006.

Les privées peuvent toutes valoir un. La tranche des occurrences brutes d’un groupe est contiguë et la restriction de l’ordre aux triplets visibles préserve cette contiguïté. Toutes les plages produites aux tailles 5 à 48 sont décodées et comparées à la CNF locale.

Version 1 · Direction-PNP · `depot:CYC-0008/demonstration` · `depot:CYC-0008/experience` · `depot:CYC-0008/audit` · [formalisation.md](../../laboratoire/06_LEAN/CYC-0008/formalisation.md) · [intervalles.py](../../laboratoire/07_EXPERIMENTS/CYC-0008/intervalles.py) · [mesures_positifs.json](../../laboratoire/07_EXPERIMENTS/CYC-0008/mesures_positifs.json)

## C-082

CNF de sortie même à largeur libre, sans auxiliaires ni codage implicite des clauses. Arbre de CYC-0006 appliqué aux clauses initiales.

La famille à chaîne XOR et clique extérieure a un nœud de n+1 variables, où a=1 ou la parité des données est paire. Chaque mot interdit exige sa propre clause de largeur n+1. Il y a 2^(n−1) tels mots dans une famille d’entrées de O(n² log n) bits.

Version 1 · Direction-PNP · `depot:CYC-0008/demonstration` · `depot:CYC-0008/experience` · `depot:CYC-0008/audit` · `depot:CYC-0008/journal-lean` · [adversaire.py](../../laboratoire/07_EXPERIMENTS/CYC-0008/adversaire.py)

## C-083

Tous les triplets positifs de 16 variables, fils gauche du premier groupe de pivot, trois présentations, mêmes occurrences et bord concret. Nombre d’affectations vérifié par parcours exhaustif de ce bord.

Les 52 triplets sont tous visibles. L’oracle compare les 65 536 clés du nœud pour chacune des trois entrées. Le moteur par intervalles recode ces triplets avec deux extrémités.

Version 1 · Direction-PNP · `depot:CYC-0008/demonstration` · `depot:CYC-0008/experience` · `depot:CYC-0008/audit` · [positifs.py](../../laboratoire/07_EXPERIMENTS/CYC-0008/positifs.py) · [mesures_positifs.json](../../laboratoire/07_EXPERIMENTS/CYC-0008/mesures_positifs.json)

## C-084

n≥1, N=2ⁿ, m entier non négatif. Masque affine uniforme indépendant sur la table F uniforme parmi Eₘ. Δ désigne le maximum d’avantage absolu sur les DAG B₂ au budget total indiqué. Les coordonnées du quotient sont les résidus hors de 0,e₁,…,eₙ.

Le masque parcourt exactement les pivots d’une classe. La fixation de pivots favorables conserve l’avantage et s’absorbe dans la base binaire. Le relèvement calcule les pentes puis le résidu avec partage.

Version 1 · Direction-PNE · `depot:CYC-0009/demonstration` · `depot:CYC-0009/formalisation` · `depot:CYC-0009/critique` · `depot:CYC-0009/audit`

## C-085

Tout n≥1, tout m≥0, tout ensemble fixé d’adresses dans F₂ⁿ dont les vecteurs augmentés (1,x) sont indépendants. Valable pour tout test de ces bits, de taille arbitraire et pour toute loi de F indépendante du masque affine uniforme.

L’évaluation des coefficients aléatoires du masque sur ces adresses a plein rang. Conditionnellement à F, une translation préserve la mesure uniforme des bits observés.

Version 1 · Direction-PNE · `depot:CYC-0009/demonstration` · `depot:CYC-0009/formalisation` · `depot:CYC-0009/audit`

## C-086

n=3 et m fixé séparément du régime admissible. Modèle B₂, tables intérieures distinctes et tirages masqués comptés avec leur multiplicité. La taille minimale de réalisation de l’événement n’est pas déterminée.

Sur les 256 tables le circuit de 11 XOR et cinq autres portes accepte exactement les 64 tables de masse supérieure à 1/256 pour les deux lois. Le dépouillement exhaustif et le dénombrement algébrique concordent.

Version 1 · Direction-PNE · `depot:CYC-0009/demonstration` · [quotient_tables_masquees.py](../../laboratoire/07_EXPERIMENTS/quotient_tables_masquees.py) · [CYC-0009-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md) · `depot:CYC-0009/formalisation` · `depot:CYC-0009/audit`

## C-087

c≥1, 0<β≤1/4, n tend vers l’infini par les longueurs admissibles. La variation totale est le maximum sur tous les événements sans limite de taille.

L’indicatrice du support a masse 1 sous la loi masquée et au plus |E_b|/2ᴺ sous l’uniforme, quantité au plus 2^(−N+o(N)). La décomposition des lois en produit donne l’égalité des variations totales sur la table et sur le quotient.

Version 1 · Direction-PNE · `depot:CYC-0009/demonstration` · `depot:CYC-0009/formalisation` · `depot:CYC-0009/audit`

## C-088

Renforcement de C-066 à chaque longueur admissible, y compris les premières, pour les seuils a et b et la loi masquée du cycle.

Deux parités de faible coût distinguent la loi à une longueur admissible.

Version 1 · Direction-PNE · `depot:CYC-0009/critique` · [CYC-0009-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md) · [CYC-0009-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0009-reponse.md) · `depot:CYC-0009/audit`

## C-089

Coordonnées pivots–syndrome et base B₂ de CYC-0009, sources constantes et sortie sur une source gratuites, y compris s=0.

La présence d’un bit déjà calculé sur le quotient peut donner un avantage strict à budget zéro.

Version 1 · Direction-PNE · `depot:CYC-0009/critique` · [CYC-0009-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md) · [CYC-0009-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0009-reponse.md) · `depot:CYC-0009/audit`

## C-090

n entier ≥2, N=2ⁿ, a=⌊2^(βn)/(cn)⌋, m=a−n−1. ν est l’image de l’uniforme des fonctions distinctes de Eₘ, η sa translation par une quadratique homogène uniforme indépendante et U l’uniforme sur le quotient. B=d(ν,η), R=d(η,U) sont des maxima absolus pour des DAG B₂ de taille totale individuelle ≤nN à la même longueur.

L’audit atteste un dépassement massif au même n=49. La réfutation sur une queue de longueurs pour un couple fixé et la preuve aux bonnes longueurs communes restent ouvertes.

Version 2 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/critique` · `depot:CYC-0011/formalisation` · `depot:CYC-0011/audit`

Ce qui repose dessus · [C-490](#c-490) · [C-491](#c-491) · [C-492](#c-492) · [C-493](#c-493)

Affirmation d’origine · [C-066](#c-066), version 2.

## C-091

Modèle, quantificateurs et distributions de CYC-0011. Le transfert porte sur la loi facile d’origine, sans condition sur la complexité intérieure des tables après le masque quadratique.

Triangulaire et transport antérieur sur les tables au même budget, puis comptage des tables acceptables sous U. Le transfert est conditionnel.

Version 2 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/formalisation` · `depot:CYC-0011/audit` · `depot:CYC-0009/audit`

## C-092

Deux calibrations hors du régime m≥n de la conjecture. Le même test à huit portes atteint B et la parité à trois portes atteint R dans les deux calibrations.

Pondération exacte des 38 et 152 fonctions et des huit masques, puis comparaison de chaque avantage avec la variation totale sur seize syndromes.

Version 1 · Direction-PNE · [masque_quadratique_quotient.py](../../laboratoire/07_EXPERIMENTS/masque_quadratique_quotient.py) · [CYC-0011-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-ouverture.txt) · [40-masque-quadratique-du-quotient-affine.md](../../fiches/40-masque-quadratique-du-quotient-affine.md)

## C-093

Tout n≥2, tout m≥0. Valable pour toute loi de base indépendante du masque. Pour n=64, c=1 et β=1/4, ceci porte sur 2016 coordonnées avec m=959.

Dans les coordonnées de Möbius le masque remplace tous les coefficients quadratiques par des bits uniformes indépendants des cubiques et des degrés supérieurs.

Version 2 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/formalisation` · `depot:CYC-0011/audit`

## C-094

Limite lorsque n tend vers l’infini. Maximise sur tous les événements sans contrainte de taille. L’écart Rₙ impose quant à lui le budget nN.

Le logarithme de la taille du support de η est o(N) par codage des DAG intérieurs plus binom(n,2) coefficients de masque. La probabilité uniforme du support tend vers zéro.

Version 2 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/formalisation` · `depot:CYC-0011/audit`

## C-095

Tout n≥2, k≥0 réalisable. Base B₂ avec constantes gratuites. Pour chaque couple fixé du cycle, le domaine contient à terme chaque k fixé.

L’audit a contrôlé le comptage de l’ouverture par correction des seuls bits hors pivots et la borne de multiplicité 2ᵏ.

Version 2 · Direction-PNE · `depot:CYC-0011/audit` · [40-masque-quadratique-du-quotient-affine.md](../../fiches/40-masque-quadratique-du-quotient-affine.md)

## C-096

Prétendue identité finie pour les trois lois de CYC-0011 et le même budget g=nN. La proposition inclut les petites lois jouets.

Le calcul des maxima exacts donne une triangulaire stricte dans les deux calibrations.

Version 1 · Direction-PNE · [40-masque-quadratique-du-quotient-affine.md](../../fiches/40-masque-quadratique-du-quotient-affine.md) · [masque_quadratique_quotient.py](../../laboratoire/07_EXPERIMENTS/masque_quadratique_quotient.py) · [CYC-0011-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-ouverture.txt)

## C-100

Arbre de CYC-0006, CNF de largeur trois, compilation anticipée depuis les occurrences originales.

Extraction des paquets, projection par Gauss et branchement sur une seule clause mixte. Les descripteurs des 18 présentations et leurs racines ont été reproduits.

Version 1 · direction-pnp · `depot:CYC-0010/demonstration` · `depot:CYC-0010/experience` · `depot:CYC-0010/audit` · [moteur.py](../../laboratoire/07_EXPERIMENTS/CYC-0010/moteur.py) · [parite_gardee.py](../../laboratoire/07_EXPERIMENTS/CYC-0010/parite_gardee.py) · [parite_gardee.json](../../laboratoire/07_EXPERIMENTS/CYC-0010/parite_gardee.json)

## C-101

Reconnaissance complète par la règle figée et son secours de largeur trois sur les noms du bord.

Deux sélecteurs frais par clause cachent les paquets. Le support est inchangé et la borne de largeur force le refus du secours.

Version 1 · direction-pnp · `depot:CYC-0010/demonstration` · `depot:CYC-0010/experience` · `depot:CYC-0010/audit` · [masquage.py](../../laboratoire/07_EXPERIMENTS/CYC-0010/masquage.py) · [masquage.json](../../laboratoire/07_EXPERIMENTS/CYC-0010/masquage.json)

## C-102

Deux familles explicites du cycle, détection locale par listes d’occurrences égales.

Projection du gadget, séparation des listes par l’égalité ajoutée, tests sur les deux présentations.

Version 1 · direction-pnp · `depot:CYC-0010/demonstration` · `depot:CYC-0010/experience` · `depot:CYC-0010/audit` · [ports_copies.py](../../laboratoire/07_EXPERIMENTS/CYC-0010/ports_copies.py) · [masquage.py](../../laboratoire/07_EXPERIMENTS/CYC-0010/masquage.py)

## C-103

Bloc effectif du sélecteur sur une 3-CNF explicite. La décision porte sur la projection locale.

Réduction polynomiale de 3-UNSAT avec témoin global satisfaisant et nœud forcé par une clique. Les 256 essais indépendants couvrent les deux issues promises.

Version 1 · direction-pnp · `depot:CYC-0010/demonstration` · `depot:CYC-0010/experience` · `depot:CYC-0010/audit` · [egalite.py](../../laboratoire/07_EXPERIMENTS/CYC-0010/egalite.py)

## C-120

Nœud quelconque sur plan brut, substitution des seuls privés, condensation d’une paire de privés sur au plus trois autres noms.

Relèvement des témoins à bord fixé, nombre de noms privés strictement décroissant et coût polynomial du secours.

Version 1 · direction-pnp · `depot:CYC-0012/demonstration` · `depot:CYC-0012/experience` · `depot:CYC-0012/audit` · [substitution.py](../../laboratoire/07_EXPERIMENTS/CYC-0012/substitution.py) · [controles.py](../../laboratoire/07_EXPERIMENTS/CYC-0012/controles.py)

## C-121

n≥3, paramètres et clauses des familles du manuscrit, bord original constitué des données et de la garde, auxiliaires frais et privés.

La substitution révèle deux sélecteurs de même portée. La condensation restitue les quatre clauses de chaque porte et sa parité.

Version 1 · direction-pnp · `depot:CYC-0012/demonstration` · `depot:CYC-0012/experience` · `depot:CYC-0012/audit` · [campagne.py](../../laboratoire/07_EXPERIMENTS/CYC-0012/campagne.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0012/mesures.json)

## C-122

Règle de substitution et secours gelés, chaîne masquée à n≥3 sur l’arbre effectivement sélectionné.

Deux ternaires remplacent chaque implication. Le support reste identique, sans paquet détecté. Une absorption locale répare les deux présentations à cinq tailles.

Version 1 · direction-pnp · `depot:CYC-0012/demonstration` · `depot:CYC-0012/experience` · `depot:CYC-0012/audit` · [copies_cachees.py](../../laboratoire/07_EXPERIMENTS/CYC-0012/copies_cachees.py) · [copies_cachees.json](../../laboratoire/07_EXPERIMENTS/CYC-0012/copies_cachees.json)

## C-123

3-CNF de 9(n−1)+1 clauses dans le bloc, plus une clique extérieure de taille d+1 sur le bord et des noms frais.

Distinctes par leur dépendance essentielle ou leur table de vérité, les fonctions des fils n’offrent aucune copie à substituer. La CNF sur le bord nécessite des clauses de largeur n+1.

Version 1 · direction-pnp · `depot:CYC-0012/demonstration` · `depot:CYC-0012/experience` · `depot:CYC-0012/audit` · [campagne.py](../../laboratoire/07_EXPERIMENTS/CYC-0012/campagne.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0012/mesures.json) · [contre-exemple-3-donnees.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf)

## C-124

Deux DAG B₂ sur les mêmes fils du quotient, de 7 627 535 et 228 881 351 portes, chacun au budget individuel 49·2⁴⁹. Il s’agit de minorants des maxima.

La réutilisation limitée produit une condition sur les lignes quadratiques et une condition cubique invariante. Les quatre probabilités proviennent de la preuve structurelle et des probabilités d’union. Le contradicteur a exercé l’indice exceptionnel avec une source répétée.

Version 1 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/critique` · [CYC-0011-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0011-reponse.md) · [CYC-0011-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-contradiction.md) · `depot:CYC-0011/audit`

## C-125

c=1, β=1/4. Circuit B₂ total de taille inférieure à 2⁴⁹. Les colonnes et cubes sont choisis disjoints et hors pivots.

La coupe à deux fils donne un rang au plus quatre pour F, puis au plus s+6 après le masque. Le test accepte toute η. La probabilité exacte sous U se déduit du produit sur les blocs disjoints. Son événement J₁ a seul probabilité 2⁻⁶⁴.

Version 1 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/critique` · [CYC-0011-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0011-reponse.md) · [partage_des_avantages.py](../../laboratoire/07_EXPERIMENTS/partage_des_avantages.py) · `depot:CYC-0011/audit`

## C-126

Renforcement aux premières longueurs admissibles de C-090, même modèle extérieur B₂, partage libre.

Le couple et la longueur du double témoin satisfont toutes les conditions de cette variante.

Version 1 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/critique` · [CYC-0011-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-contradiction.md) · [CYC-0011-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0011-reponse.md) · `depot:CYC-0011/audit`

## C-127

n≥4, k=⌊(n−2)/2⌋, Zᵢ=q₁ᵢ et Yᵢ=t₁₂ᵢ pour i=3,…,k+2. Si ρ est leur loi sous ν et ρᵧ sa marginale, les minorants sont TV(ρ,Uₖ×ρᵧ) et TV(ρᵧ,Uₖ). DAG extérieurs de taille nN.

Lire Y coûte 3k XOR. Chaque événement sur 2k bits entre dans le budget par une disjonction de mintermes. x₁(Lz+x₂Ly) réalise chaque profil en au plus 2k+1 portes. À n=52,m=104 il y a 2⁵⁰ profils possibles.

Version 1 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/formalisation` · [partage_des_avantages.py](../../laboratoire/07_EXPERIMENTS/partage_des_avantages.py) · `depot:CYC-0011/audit`

## C-128

Au même n, fonctions distinctes de la base B₂. Le majorant s’applique aussi aux tests sans limite de taille. Aux c,β fixés du cycle la condition vaut à partir d’un rang.

Pour chaque masque quadratique sa translation de Eₘ₋₂ₚ est contenue dans Eₘ et dans le translaté de Eₘ. On compare les lois uniformes sur les fonctions avant le quotient, puis on moyenne les masques.

Version 1 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/formalisation` · `depot:CYC-0011/audit`

## C-129

Base intérieure B₂. Tous les événements sur ces coefficients. Ces bornes concernent B et R restreints à cette projection, même sans budget. Elles ne donnent pas de valeur numérique de θ.

Les translations par tous les sommes de monômes quadratiques et cubiques sont injectives de Eₘ₋d dans Eₘ et rendent les profils uniformes en moyenne. Le masque quadratique préserve la composante uniforme.

Version 1 · Direction-PNE · [CYC-0011-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-contradiction.md) · [CYC-0011-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0011-reponse.md) · `depot:CYC-0011/audit`

Ce qui repose dessus · [C-490](#c-490) · [C-491](#c-491) · [C-492](#c-492) · [C-493](#c-493)

## C-130

Extension universelle aux longueurs du régime m≥n pour le test quadratique sous ν et pour la règle cubique sous η. Les variables indicées par les vecteurs non nuls à sept bits appartiennent au domaine.

Les deux règles rejettent la fonction facile construite à n=127.

Version 1 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/critique` · [CYC-0011-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-contradiction.md) · [CYC-0011-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0011-reponse.md) · `depot:CYC-0011/audit`

## C-131

Calibration c=1, β=1/4, hors du domaine m≥n, budget individuel 44·2⁴⁴.

Le test du poids du profil quadratique et le test d’appartenance à W atteignent les variations totales. La transformation de Möbius et le test de nullité sont inclus dans le budget.

Version 1 · Direction-PNE · `depot:CYC-0011/demonstration` · `depot:CYC-0011/critique` · [partage_des_avantages.py](../../laboratoire/07_EXPERIMENTS/partage_des_avantages.py) · `depot:CYC-0011/audit`

## C-132

Même c=1, β=1/4. DAG à 236 508 887 portes sur le quotient ; son relèvement sur les tables conserve le budget 49·2⁴⁹. Des tables NON sont acceptées.

Sous ν, les deux tests acceptent sûrement. Sous U les deux ensembles de coefficients sont indépendants. L’avantage est local et ne décide pas Gap-MCSP sur toute sa promesse.

Version 1 · Direction-PNE · `depot:CYC-0011/demonstration` · [CYC-0011-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-contradiction.md) · [CYC-0011-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0011-reponse.md) · `depot:CYC-0011/audit`

## C-133

θₙ=|Eₘ₋d|/|Eₘ|, d=2·binom(n,2)+3·binom(n,3). La règle cubique est préservée sous tout masque quadratique. La borne autorise θₙ à tendre vers zéro.

Sous les profils uniformes, une borne d’union pour les lignes quadratiques et les lignes cubiques donne une masse de rejet commun 1−o(1). La domination par θₙ transporte cette masse aux fonctions distinctes de Eₘ. Le témoin construit à n=127 a aussi été vérifié.

Version 1 · Direction-PNE · [CYC-0011-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-contradiction.md) · [CYC-0011-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0011-reponse.md) · `depot:CYC-0011/audit`

Ce qui repose dessus · [C-488](#c-488) · [C-489](#c-489) · [C-490](#c-490) · [C-491](#c-491) · [C-492](#c-492) · [C-493](#c-493)

## C-134

Observation exploratoire postérieure au cycle. Découpage fourni, projection existentielle exacte sur quatre ports.

Projection des 1 024 affectations et contrôle de fermeture par XOR ternaire. Les tranches du port 4 ont 4 et 8 points, celles des trois autres ports 6 et 6.

Version 1 · Veille interdisciplinaire, 2026-11-28 · [contre-exemple-3-donnees.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [projections_sat.py](../../experiences/projections_sat.py) · [43-cristallographie-tomographie-et-sat.md](../../fiches/43-cristallographie-tomographie-et-sat.md)

## C-135

Proposition testée en veille après le cycle. Auxiliaires quantifiés existentiellement.

Une seule affectation du bord peut disparaître sans changer cette enveloppe.

Version 1 · Veille interdisciplinaire, 2026-11-28 · [contre-exemple-3-donnees.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [projections_sat.py](../../experiences/projections_sat.py) · [43-cristallographie-tomographie-et-sat.md](../../fiches/43-cristallographie-tomographie-et-sat.md)

## C-136

Veille postérieure au cycle de clauses et parités. Recouvrements entiers de supports de lignes, y compris pour les décalages répétés.

Deux motifs sur 14 positions ont le même profil triple et des verdicts opposés.

Version 1 · Veille interdisciplinaire, 2026-11-28 · [projections_sat.py](../../experiences/projections_sat.py) · [43-cristallographie-tomographie-et-sat.md](../../fiches/43-cristallographie-tomographie-et-sat.md)

## C-137

3-CNF finie, projection existentielle des variables privées, branche inactive libre, valeurs et coordonnées de bord spécifiées. Correction du calcul abstrait, sans borne polynomiale générale de compilation.

Induction sur les seaux et les cofacteurs, calcul des marges, comparaison canonique après réparation du singleton. Revue indépendante et contrôles exhaustifs aux petites arités.

Version 1 · Direction CYC-0013 · `depot:CYC-0013/demonstration` · `depot:CYC-0013/audit` · [44-tomographie-parite-et-mot-manquant.md](../../fiches/44-tomographie-parite-et-mot-manquant.md) · [projection_tomographique.py](../../experiences/projection_tomographique.py) · [tomographie_parite.py](../../experiences/tomographie_parite.py) · [CYC-0013-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0013-reponse.md)

## C-138

Sept tailles, deux présentations dont une signée et mélangée, trois états, bloc fourni. Maximum sur six cas à la dernière taille.

Rejeu des champs déterministes et 3 464 mots contrôlés par DPLL sur les petites tailles et les épreuves complémentaires.

Version 1 · Direction CYC-0013 · `depot:CYC-0013/experience` · [CYC-0013-mesures.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-mesures.json) · `depot:CYC-0013/audit` · [essai_tomographie.py](../../experiences/essai_tomographie.py)

## C-139

Entrée arbitraire, les intrus sont permis dans le support présenté au détecteur.

Les deux contrôles compensés passent le filtre de cardinal et échouent à la comparaison du support.

Version 1 · Direction CYC-0013 · `depot:CYC-0013/experience` · [CYC-0013-mesures.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-mesures.json) · `depot:CYC-0013/audit`

## C-140

Modèle déterministe par requêtes individuelles, garde et phase connues. La borne est de 3 fois 2 puissance k−2 pour k ports.

Sur l’instance intacte, retirer un mot admis encore inobservé préserve exactement la transcription des réponses et change le verdict.

Version 1 · Direction CYC-0013 · `depot:CYC-0013/demonstration` · `depot:CYC-0013/audit` · [44-tomographie-parite-et-mot-manquant.md](../../fiches/44-tomographie-parite-et-mot-manquant.md)

## C-141

Essai postérieur au cycle clos. Le bloc historique reste encodé par deux étages de parité à portes OU/ET. Graines 0 à 23, fourchette fixée avant le banc.

Rejeu indépendant de la campagne, contrôle des indices et des tables brutes, seconde permutation signée sur les 72 entrées. Les décors excluent une seconde chaîne complète.

Version 1 · Essai aveugle et relecture indépendante, 2026-11-28 · [decor_parite.py](../../experiences/decor_parite.py) · [reperage_portes.py](../../experiences/reperage_portes.py) · [essai_bloc_cache.py](../../experiences/essai_bloc_cache.py) · [bloc-cache-graine-0.cnf](../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-graine-0.cnf) · [bloc-cache-mesures.json](../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-mesures.json) · [45-reperer-le-bloc-cache.md](../../fiches/45-reperer-le-bloc-cache.md)

## C-142

Essai postérieur au cycle clos. Le bloc historique reste encodé par deux étages de parité à portes OU/ET. Graines 0 à 23, fourchette fixée avant le banc.

24 montages irréguliers sur 24 échappent à ce critère. La graine 0 fournit un témoin autonome.

Version 1 · Essai aveugle et relecture indépendante, 2026-11-28 · [decor_parite.py](../../experiences/decor_parite.py) · [reperage_portes.py](../../experiences/reperage_portes.py) · [essai_bloc_cache.py](../../experiences/essai_bloc_cache.py) · [bloc-cache-graine-0.cnf](../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-graine-0.cnf) · [bloc-cache-mesures.json](../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-mesures.json) · [45-reperer-le-bloc-cache.md](../../fiches/45-reperer-le-bloc-cache.md)

## C-143

Essai postérieur au cycle clos, sur les 24 décors irréguliers appariés des graines 0 à 23. Sélecteur par portes gelé, 19 clauses internes et 55 extérieures.

24/24 repérages exacts sur les originaux, zéro candidat sur les 24 recâblés. Énumération des 16 réglages sur chacun des 48 blocs et reconnaissance exacte sur les 48 blocs fournis.

Version 1 · Essai de recâblage et relecture indépendante, 2026-11-28 · [46-recabler-le-compteur-de-parite.md](../../fiches/46-recabler-le-compteur-de-parite.md) · [essai_compteur_recable.py](../../experiences/essai_compteur_recable.py) · [reperage_portes.py](../../experiences/reperage_portes.py) · [compteur-recable-mesures.json](../../laboratoire/07_EXPERIMENTS/RESULTS/compteur-recable-mesures.json) · [compteur-recable-graine-0.cnf](../../laboratoire/07_EXPERIMENTS/RESULTS/compteur-recable-graine-0.cnf) · [bloc-cache-graine-0.cnf](../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-graine-0.cnf)

## C-144

Étude finie de suivi de C-143. La sélection reçoit la formule seule, cible quatre ports et autorise de un à six privés connexes. Les clauses d’un candidat sont toutes celles incidentes à ces privés.

Vérification des 64 sorties contre les montages, calcul des ensembles de mots, comparaison indépendante des 24 premières paires. Sur le troisième câblage tous les 24 blocs sont trouvés ; sur les 24 leurres de même cardinal aucun bloc confirmé. Le témoin double livre deux réponses.

Version 1 · Repérage comportemental et relecture indépendante, 2026-11-28 · [47-localiser-le-compteur-par-ses-quatre-fils.md](../../fiches/47-localiser-le-compteur-par-ses-quatre-fils.md) · [localiser_parite.py](../../experiences/localiser_parite.py) · [essai_localisation_parite.py](../../experiences/essai_localisation_parite.py) · [controles_parite_locale.py](../../experiences/controles_parite_locale.py) · [compteur-recable-graine-0.cnf](../../laboratoire/07_EXPERIMENTS/RESULTS/compteur-recable-graine-0.cnf) · [localisation-parite-temoin.json](../../laboratoire/07_EXPERIMENTS/RESULTS/localisation-parite-temoin.json) · [localisation-parite-mesures.json](../../laboratoire/07_EXPERIMENTS/RESULTS/localisation-parite-mesures.json)

## C-145

DAG B₂ intérieur non uniforme avec partage, constantes gratuites, Eₘ uniforme sur les fonctions distinctes de n entrées. k=⌊(n−2)/2⌋, K=2ᵏ, A=|Eₘ|, Zᵢ=t_{1i}, Yᵢ=t_{12i} pour i=3,…,k+2. Les entiers D₁,D₂ du dépôt spec mesurent les écarts à la randomisation des quadratiques puis à l’uniforme des cubiques.

L’identité exacte sur les excédents des classes partielles ramène le seuil à une somme ≤A/4. La borne absolue valable pour toutes les fibres laisse ouvertes leurs masses relatives à des longueurs arbitrairement grandes. [C-169](#c-169) propose un certificat suffisant pour la composante cubique de C-145. Aux longueurs où le seuil de collision est atteint, cette composante est au plus 1/8. Il reste à borner la composante quadratique conditionnelle à ces mêmes longueurs pour que leur somme soit au plus 1/4. La conjecture sur la somme reste ouverte.

Version 3 · Maintenance documentaire du laboratoire · `depot:CYC-0015/demonstration` · `depot:CYC-0015/experience` · `depot:CYC-0015/critique` · [CYC-0015-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0015-reponse.md) · `depot:CYC-0015/formalisation` · `depot:CYC-0015/audit` · `depot:CYC-0017/spec` · `depot:CYC-0017/audit`

Affirmation d’origine · [C-090](#c-090), version 2.

## C-146

DAG B₂ intérieur non uniforme avec partage, constantes gratuites, Eₘ uniforme sur les fonctions distinctes de n entrées. k=⌊(n−2)/2⌋, K=2ᵏ, A=|Eₘ|, Zᵢ=t_{1i}, Yᵢ=t_{12i} pour i=3,…,k+2. Pour tout n≥4 et m≥0, tests sur la projection, réalisables au budget individuel n·2ⁿ. Les binom(k+3,3) classes sont celles de s=|Y|, u=|Z∩Y|, v=|Z∖Y|.

Les profils de même type sont équiprobables. Le regroupement préserve chaque variation totale, y compris les classes vides, et le budget individuel de test couvre tous leurs événements.

Version 2 · Direction-PNE · `depot:CYC-0015/demonstration` · `depot:CYC-0015/experience` · `depot:CYC-0015/formalisation` · `depot:CYC-0015/audit` · `depot:CYC-0011/audit`

## C-147

DAG B₂ intérieur non uniforme avec partage, constantes gratuites, Eₘ uniforme sur les fonctions distinctes de n entrées. k=⌊(n−2)/2⌋, K=2ᵏ, A=|Eₘ|, Zᵢ=t_{1i}, Yᵢ=t_{12i} pour i=3,…,k+2. n≥4, m≥1. L’égalité survit au conditionnement sur les bits de Z hors du support de y, si le conditionnement est de masse positive. À n=52, c=1, β=1/4, m=104, y=1²⁵ est occupé.

L’involution des fonctions distinctes fixe Y et envoie Z sur Z⊕Y. Une réalisation à 26 portes établit que la fibre cubique de la spécialisation est occupée. La lecture formelle et l’audit confirment la portée conditionnelle.

Version 2 · Direction-PNE · `depot:CYC-0015/demonstration` · `depot:CYC-0015/formalisation` · `depot:CYC-0015/audit` · [48-masses-des-profils-quadratiques-cubiques.md](../../fiches/48-masses-des-profils-quadratiques-cubiques.md)

## C-148

DAG B₂ intérieur non uniforme avec partage, constantes gratuites, Eₘ uniforme sur les fonctions distinctes de n entrées. k=⌊(n−2)/2⌋, K=2ᵏ, A=|Eₘ|, Zᵢ=t_{1i}, Yᵢ=t_{12i} pour i=3,…,k+2. Calibration hors m≥n avec k=2. Les effectifs dédupliqués sont 164 et 2 444.

Énumération exhaustive à six variables. Les dix classes et les seize profils étiquetés donnent indépendamment les mêmes deux numérateurs entiers, avec vérification fonction par fonction de la substitution.

Version 1 · Direction-PNE · [48-masses-des-profils-quadratiques-cubiques.md](../../fiches/48-masses-des-profils-quadratiques-cubiques.md) · [masses_profils_mixtes.py](../../laboratoire/07_EXPERIMENTS/masses_profils_mixtes.py) · [CYC-0015-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-ouverture.txt)

## C-149

Prétendue implication pour toutes les lois de profils binaires sur deux vecteurs, k≥2. Ce test logique porte sur la seule information de symétrie.

Une loi à deux indices possède ces symétries et attribue la probabilité conditionnelle 3/8 à Z=11 sachant Y=11.

Version 1 · Direction-PNE · [48-masses-des-profils-quadratiques-cubiques.md](../../fiches/48-masses-des-profils-quadratiques-cubiques.md) · [masses_profils_mixtes.py](../../laboratoire/07_EXPERIMENTS/masses_profils_mixtes.py) · [CYC-0015-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-ouverture.txt)

## C-150

Application illustrative postérieure au cycle à la projection des variables cachées. Il existe un proton par liaison, exactement deux protons proches par site.

Les bords 000|111 et 111|000 satisfont le compte global de trois. Chacun est impossible pour les deux choix de la liaison commune.

Version 1 · Veille phénomènes naturels, 2026-11-28 · [2026-11-28-regles-ternaires-dans-la-nature.md](../../fiches/2026-11-28-regles-ternaires-dans-la-nature.md)

## C-151

Veille postérieure au cycle, sur la compatibilité de contraintes partielles. Arbres binaires non enracinés à cinq espèces étiquetées, observations synthétiques.

Les quartets AX|YB, AY|ZB et AZ|XB. Chaque paire admet exactement un des 15 arbres et les trois ensemble n’en admettent aucun.

Version 1 · Veille phénomènes naturels, 2026-11-28 · [2026-11-28-regles-ternaires-dans-la-nature.md](../../fiches/2026-11-28-regles-ternaires-dans-la-nature.md)

## C-154

Nœud du plan sur occurrences brutes. Un seul balayage, tables exactes, groupes disjoints en clauses, puis compilateur de CYC-0012.

Les composantes après retrait des trois ports bornent le nombre de candidats. Une table demande au plus 8 fois 2^k affectations. Les témoins privés des groupes retenus se combinent à ports fixés.

Version 1 · direction-pnp · `depot:CYC-0014/demonstration` · `depot:CYC-0014/experience` · `depot:CYC-0014/audit` · `depot:CYC-0014/critique` · `depot:CYC-0014/journal-lean` · [espaces.py](../../laboratoire/07_EXPERIMENTS/CYC-0014/espaces.py) · [controles.py](../../laboratoire/07_EXPERIMENTS/CYC-0014/controles.py)

## C-155

Clique extérieure de taille strictement supérieure au nombre de noms du bloc, k≥2, avec renommage et permutation des rôles des trois ports dans les étages. Le coût polynomial annoncé utilise le plafond logarithmique ou fixe.

Les seules candidatures positives de taille au plus deux sont les paires internes de chaque étage. Leur projection restitue le système de parités préfixes. Le DIMACS original et les changements de taille sont reproduits.

Version 1 · direction-pnp · `depot:CYC-0014/demonstration` · `depot:CYC-0014/experience` · `depot:CYC-0014/audit` · [chaine.py](../../laboratoire/07_EXPERIMENTS/CYC-0014/chaine.py) · [chaine.json](../../laboratoire/07_EXPERIMENTS/CYC-0014/chaine.json) · [contre-exemple-3-donnees.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf)

## C-156

Affirmation de complétude sur un nœud réellement sélectionné avec le bord initial conservé, et non sur un arbre arbitraire choisi après coup.

Deux privés touchant chaque ancien nom préservent le support et donnent au moins quatre ports à tout intérieur. La largeur visible requise est n+1 sur chaque clause qui exclut un mot.

Version 1 · direction-pnp · `depot:CYC-0014/demonstration` · `depot:CYC-0014/experience` · `depot:CYC-0014/audit` · [adversaire-3-donnees.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0014/adversaire-3-donnees.cnf) · [adversaire.py](../../laboratoire/07_EXPERIMENTS/CYC-0014/adversaire.py) · [adversaire.json](../../laboratoire/07_EXPERIMENTS/CYC-0014/adversaire.json)

## C-157

Deux campagnes finies. Graines 0 à 23 pour le petit compteur. Pour la réparation, n de 3 à 16 en deux présentations, avec le bord brut fourni.

Comparaison des ensembles exacts d’indices et des polarités, oracle du support au bord, vérification de toutes les clauses touchées par la paire, puis nouvelle compilation du bloc.

Version 1 · direction-pnp · `depot:CYC-0014/demonstration` · `depot:CYC-0014/experience` · `depot:CYC-0014/audit` · [recablage.py](../../laboratoire/07_EXPERIMENTS/CYC-0014/recablage.py) · [recablage.json](../../laboratoire/07_EXPERIMENTS/CYC-0014/recablage.json) · [adversaire.md](../../laboratoire/07_EXPERIMENTS/CYC-0014/adversaire.md) · [adversaire.json](../../laboratoire/07_EXPERIMENTS/CYC-0014/adversaire.json)

## C-158

Complément expérimental autour du compteur de la fiche 47. Une clause binaire relie un privé du bloc à une variable existante du décor, sur des montages définis dans le banc.

Les sorties aux graines 0, 1, 2, 3, 128 et 129 sont comparées au corrigé. Les projections ont été recalculées indépendamment. Le test à deux liaisons sur deux fils intérieurs distincts ne donne aucune annonce.

Version 1 · Expérience sur le fil partagé, 2026-11-28 · [2026-11-28-un-fil-du-compteur-sert-au-decor.md](../../fiches/2026-11-28-un-fil-du-compteur-sert-au-decor.md) · [localiser_parite_avec_derivation.py](../../experiences/localiser_parite_avec_derivation.py) · [essai_parite_avec_derivation.py](../../experiences/essai_parite_avec_derivation.py) · [parite-avec-derivation.json](../../laboratoire/07_EXPERIMENTS/RESULTS/parite-avec-derivation.json)

## C-159

Même compteur avec les 55 clauses du décor historique et la liaison (5 ou 11). Observation des variables 1, 2, 3, 4, 11.

Sur la formule nommée de 75 clauses, quatre réglages globaux ont une extension. Le résumé sur quatre ports en accepte cinq.

Version 1 · Expérience sur le fil partagé, 2026-11-28 · [2026-11-28-un-fil-du-compteur-sert-au-decor.md](../../fiches/2026-11-28-un-fil-du-compteur-sert-au-decor.md) · [localiser_parite_avec_derivation.py](../../experiences/localiser_parite_avec_derivation.py) · [essai_parite_avec_derivation.py](../../experiences/essai_parite_avec_derivation.py) · [parite-avec-derivation.json](../../laboratoire/07_EXPERIMENTS/RESULTS/parite-avec-derivation.json)

## C-160

Pour Eₘ uniforme sur les fonctions distinctes de n variables calculables par DAG général non uniforme B₂ d’au plus m portes, constantes gratuites et partage libre. Projection mixte de la spécification CYC-0015. n≥4, k=⌊(n−2)/2⌋, L={x₁(L_z+x₂L_y)}, λ proportion dans Eₘ des fonctions de classes complètes modulo L. Si λ=1, les deux écarts sont nuls. Pour m≥k+3, λ≥|Eₘ₋ₖ₋₃|/|Eₘ|.

Les parités des trois groupes donnent le coût. Chaque classe complète visite une fois chaque profil. Sa contribution aux deux numérateurs s’annule avant la valeur absolue. λ≥7/8 suffit au seuil 1/4.

Version 1 · Direction-PNE · `depot:CYC-0015/demonstration` · `depot:CYC-0015/experience` · `depot:CYC-0015/critique` · [CYC-0015-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0015-reponse.md) · `depot:CYC-0015/formalisation` · `depot:CYC-0015/audit`

## C-161

Pour Eₘ uniforme sur les fonctions distinctes de n variables calculables par DAG général non uniforme B₂ d’au plus m portes, constantes gratuites et partage libre. Projection mixte de la spécification CYC-0015. k=25 et 2⁵⁰ profils étiquetés. Borne absolue simultanée, sans verdict sur les distances normalisées à cette longueur.

Les choix des monômes quadratiques hors profil, d’un des 53 termes linéaires et de la constante distinguent les classes. Le circuit au budget extrême de 104 portes a été construit et relu.

Version 1 · Direction-PNE · `depot:CYC-0015/demonstration` · `depot:CYC-0015/experience` · [classes_additives_profils.py](../../laboratoire/07_EXPERIMENTS/classes_additives_profils.py) · [CYC-0015-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-classes.txt) · `depot:CYC-0015/critique` · [CYC-0015-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0015-reponse.md) · `depot:CYC-0015/audit`

## C-162

Pour Eₘ uniforme sur les fonctions distinctes de n variables calculables par DAG général non uniforme B₂ d’au plus m portes, constantes gratuites et partage libre. Projection mixte de la spécification CYC-0015. m=⌊2^(βn)/(cn)⌋−n−1. Le rang peut dépendre de c,β. Ce sont des effectifs absolus, et les deux distances portent sur des fréquences.

Une banque d’indicatrices et un arbre de multiplexeurs réalisent les Mᴹ graphes de fonctions sur M adresses, M=Θ(m). Chaque graphe, de profil nul, représente une classe complète distincte. Le codage topologique des DAG donne la borne supérieure.

Version 1 · Direction-PNE · `depot:CYC-0015/demonstration` · `depot:CYC-0015/critique` · [CYC-0015-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0015-reponse.md) · `depot:CYC-0015/formalisation` · `depot:CYC-0015/experience` · [classes_additives_profils.py](../../laboratoire/07_EXPERIMENTS/classes_additives_profils.py) · `depot:CYC-0015/audit`

## C-163

Pour Eₘ uniforme sur les fonctions distinctes de n variables calculables par DAG général non uniforme B₂ d’au plus m portes, constantes gratuites et partage libre. Projection mixte de la spécification CYC-0015. Implication locale pour tous les budgets entiers m≥n, indépendamment du calendrier fixé en c,β.

À n=m=4 les quatre effectifs par profil donnent une somme 361/1703<1/4 et les 760 classes complètes de quatre tables ont une masse 380/1703<7/8.

Version 1 · Direction-PNE · `depot:CYC-0015/demonstration` · [classes_additives_profils.py](../../laboratoire/07_EXPERIMENTS/classes_additives_profils.py) · [CYC-0015-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-classes.txt) · `depot:CYC-0015/experience` · `depot:CYC-0015/critique` · [CYC-0015-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0015-reponse.md) · `depot:CYC-0015/audit`

## C-164

Pour Eₘ uniforme sur les fonctions distinctes de n variables calculables par DAG général non uniforme B₂ d’au plus m portes, constantes gratuites et partage libre. Projection mixte de la spécification CYC-0015. k=1, A=13 624. Calibration de la projection à un budget hors du calendrier c,β.

Les effectifs par profil donnent les deux divergences du χ². Les racines sont inférieures à 13/50 et 6/25. La somme des variations est majorée par la moitié de leur somme.

Version 1 · Direction-PNE · `depot:CYC-0015/experience` · [classes_additives_profils.py](../../laboratoire/07_EXPERIMENTS/classes_additives_profils.py) · [CYC-0015-collisions.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-collisions.md) · [CYC-0015-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0015-reponse.md) · `depot:CYC-0015/audit`

## C-165

Pour Eₘ uniforme sur les fonctions distinctes de n variables calculables par DAG général non uniforme B₂ d’au plus m portes, constantes gratuites et partage libre. Projection mixte de la spécification CYC-0015. Prétendue implication pour des sous-familles indexées par n, stables par permutation de I et par x₂↦1+x₂, avec le budget exact du calendrier et un tirage uniforme dans chaque sous-famille.

Le témoin du contradicteur garde T=⌊√H⌋ classes complètes sur les H=Mᴹ classes de graphes et garde le seul profil zéro dans les autres. Les logarithmes des effectifs ont le même ordre pour tous les profils, et la somme des deux écarts tend vers 2.

Version 1 · Direction-PNE · `depot:CYC-0015/critique` · [CYC-0015-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0015-reponse.md) · [CYC-0015-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-contradiction.md) · `depot:CYC-0015/audit`

## C-166

Suivi expérimental du bloc de la fiche 47, à quatre ports, avec jusqu’à six privés connexes. Recâblages anonymisés du banc, aux graines 0, 1, 2, 3, 128, 129.

Les occurrences, les ports et les rôles signés sont comparés au corrigé. Toutes les autres réponses sont contrôlées sur leurs clauses. Sur la graine 0, les deux liaisons sont les clauses 42 et 55 ; une affectation explicite satisfait les 76 clauses.

Version 1 · Expérience complémentaire des prises multiples, 2026-11-28 · [2026-11-28-plusieurs-fils-du-compteur.md](../../fiches/2026-11-28-plusieurs-fils-du-compteur.md) · [localiser_parite_multibranche.py](../../experiences/localiser_parite_multibranche.py) · [resumer_liaisons_parite.py](../../experiences/resumer_liaisons_parite.py) · [essai_parite_multibranche.py](../../experiences/essai_parite_multibranche.py) · [parite-multibranche.json](../../laboratoire/07_EXPERIMENTS/RESULTS/parite-multibranche.json)

## C-167

Deux voyants intérieurs opposés du montage deux_voyants_opposes, deux liaisons binaires et projection à quatre ports fixés.

Une lampe gauche éteinte et une lampe droite éteinte sont séparément possibles pour chacun des 12 mots des ports. L’état commun 00 est toujours exclu.

Version 1 · Expérience complémentaire des prises multiples, 2026-11-28 · [2026-11-28-plusieurs-fils-du-compteur.md](../../fiches/2026-11-28-plusieurs-fils-du-compteur.md) · [localiser_parite_multibranche.py](../../experiences/localiser_parite_multibranche.py) · [resumer_liaisons_parite.py](../../experiences/resumer_liaisons_parite.py) · [essai_parite_multibranche.py](../../experiences/essai_parite_multibranche.py) · [parite-multibranche.json](../../laboratoire/07_EXPERIMENTS/RESULTS/parite-multibranche.json)

## C-168

Formule de deux rangées de taille 20, quatre ports réglés sur 1010, connexions binaires positives, décor ayant une extension libre.

Le bloc est présent parmi 44 découpages locaux signalés. Les deux états des prises 01 et 10 produisent les deux rangées requises. Leur intersection est l’unique réglage tout allumé. Les petites instances ont aussi été énumérées exhaustivement.

Version 1 · Expérience complémentaire des prises multiples, 2026-11-28 · [2026-11-28-plusieurs-fils-du-compteur.md](../../fiches/2026-11-28-plusieurs-fils-du-compteur.md) · [localiser_parite_multibranche.py](../../experiences/localiser_parite_multibranche.py) · [resumer_liaisons_parite.py](../../experiences/resumer_liaisons_parite.py) · [essai_deux_rangees_parite.py](../../experiences/essai_deux_rangees_parite.py) · [parite-deux-rangees.json](../../laboratoire/07_EXPERIMENTS/RESULTS/parite-deux-rangees.json)

## C-169

DAG B₂ non uniformes, partage libre, constantes gratuites. F et G indépendantes uniformes sur les fonctions distinctes de Eₘ(n), avec remise. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ. Yᵢ=t₁₂ᵢ pour 3≤i≤k+2, J est le poids sur les ℓ coefficients disponibles. Un succès réserve 1/8 de variation totale à la marginale cubique. La condition quadratique pour C-145 doit être vérifiée aux mêmes longueurs.

Le poids dans toute la boule admet une représentation exacte par les variations locales sur le cube. Deux familles disjointes sont comptées par couche. La masse relative du reste aux longueurs arbitrairement grandes reste ouverte. Le seuil de collision X ≤ 1/16 de C-169 suffit à borner la composante cubique de [C-145](#c-145) à 1/8 en variation totale, par Cauchy–Schwarz. Aux mêmes longueurs et pour les mêmes paramètres, il reste à contrôler la composante quadratique conditionnelle pour que la somme des deux écarts soit au plus 1/4. Une borne quadratique de 1/8 à ces longueurs suffit. La conjecture de collision reste ouverte.

Version 3 · Maintenance documentaire du laboratoire · `depot:CYC-0017/demonstration` · `depot:CYC-0017/critique` · [CYC-0017-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0017-reponse.md) · `depot:CYC-0017/formalisation` · `depot:CYC-0017/audit` · `depot:CYC-0017/spec`

Affirmation d’origine · [C-145](#c-145), version 2.

## C-170

DAG B₂ non uniformes, partage libre, constantes gratuites. F et G indépendantes uniformes sur les fonctions distinctes de Eₘ(n), avec remise. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ. Yᵢ=t₁₂ᵢ pour 3≤i≤k+2, J est le poids sur les ℓ coefficients disponibles. Tout n≥4 et m≥0. Conditionnellement à J=j, un profil de poids s a probabilité binom(ℓ−k,j−s)/binom(ℓ,j) par étiquette.

Échangeabilité des directions, prélèvement hypergéométrique pour une couche de masse positive et orthogonalité avec deux fonctions indépendantes. L’audit confirme la loi sur toute la boule, avec les cas de couches vides.

Version 2 · Direction-PNE · `depot:CYC-0017/demonstration` · `depot:CYC-0017/formalisation` · `depot:CYC-0017/experience` · `depot:CYC-0017/audit`

## C-171

DAG B₂ non uniformes, partage libre, constantes gratuites. F et G indépendantes uniformes sur les fonctions distinctes de Eₘ(n), avec remise. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ. Yᵢ=t₁₂ᵢ pour 3≤i≤k+2, J est le poids sur les ℓ coefficients disponibles. Nécessité à une longueur fixée. Au point n=52,m=104, le seuil imposerait |E[J]−25|≤5/4 et |E[(J−25)²]−25/2|≤2450/(16√300).

Les deux premiers niveaux de biais sont les moments normalisés de J et tous les niveaux contribuent par des carrés. Le point 52 impose ces contraintes seulement si le seuil y est atteint.

Version 2 · Direction-PNE · `depot:CYC-0017/demonstration` · `depot:CYC-0017/critique` · `depot:CYC-0017/formalisation` · `depot:CYC-0017/audit`

## C-172

DAG B₂ non uniformes, partage libre, constantes gratuites. F et G indépendantes uniformes sur les fonctions distinctes de Eₘ(n), avec remise. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ. Yᵢ=t₁₂ᵢ pour 3≤i≤k+2, J est le poids sur les ℓ coefficients disponibles. A=13 624 et X=149769/2900209<1/16. Calibration hors calendrier, k=1. À n=6, k=2, m=1,2, les deux contrôles donnent X=3 et 969691/373321.

Le programme énumère les tables distinctes par le générateur déjà audité. Le regroupement hypergéométrique et la somme pondérée des biais concordent avec la somme des carrés des effectifs par profil.

Version 1 · Direction-PNE · [collisions_cubiques.py](../../laboratoire/07_EXPERIMENTS/collisions_cubiques.py) · [CYC-0017-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-ouverture.txt) · [52-collisions-du-profil-cubique.md](../../fiches/52-collisions-du-profil-cubique.md) · `depot:CYC-0015/audit`

## C-173

DAG B₂ non uniformes, partage libre, constantes gratuites. F et G indépendantes uniformes sur les fonctions distinctes de Eₘ(n), avec remise. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ. Yᵢ=t₁₂ᵢ pour 3≤i≤k+2, J est le poids sur les ℓ coefficients disponibles. Prétendue implication pour le tirage uniforme dans une sous-famille, à c,β fixés. Échangeabilité des ℓ coefficients à pivots 1 et 2.

Choisir les fonctions cubiques dont la ligne complète a poids central. Le terme du deuxième niveau tend vers 1/8 et dépasse seul 1/16 à toute longueur assez grande.

Version 1 · Direction-PNE · [52-collisions-du-profil-cubique.md](../../fiches/52-collisions-du-profil-cubique.md) · [collisions_cubiques.py](../../laboratoire/07_EXPERIMENTS/collisions_cubiques.py) · [CYC-0017-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-ouverture.txt)

## C-174

DAG B₂ non uniformes, partage libre, constantes gratuites. F et G indépendantes uniformes sur les fonctions distinctes de Eₘ(n), avec remise. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ. Yᵢ=t₁₂ᵢ pour 3≤i≤k+2, J est le poids sur les ℓ coefficients disponibles. Sous-familles uniformes de Eₘ, support mixte plein, calendrier fixé du cycle. Les deux variations sont celles de C-145.

Une classe uniforme complète de K² corrections et S=K²/2^⌊k/4⌋ fonctions supplémentaires de profil nul donnent α=1/(1+2^⌊k/4⌋). La somme vaut 2α(1−1/K)→0 et X=(K−1)α²→∞.

Version 1 · Direction-PNE · [52-collisions-du-profil-cubique.md](../../fiches/52-collisions-du-profil-cubique.md) · [collisions_cubiques.py](../../laboratoire/07_EXPERIMENTS/collisions_cubiques.py) · [CYC-0017-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-ouverture.txt)

## C-175

Réseaux périodiques de 16 à 3 456 sites, quatre voisins, deux entrées, liaisons visibles exactes, masque et liaison cible fournis.

Projection exhaustive des 256 mots du bord sur 16 sites, contrôle des témoins et des frontières, sens libres vérifiés au milieu des préfixes et rejeu indépendant.

Version 1 · direction-glace · `depot:CYC-0016/experience` · `depot:CYC-0016/audit` · [2026-11-28-glace-fleche-forcee.md](../../fiches/2026-11-28-glace-fleche-forcee.md) · [essai_glace.py](../../experiences/essai_glace.py) · [reseau_glace.py](../../experiences/reseau_glace.py) · [flot_glace.py](../../experiences/flot_glace.py) · [controle_glace.py](../../experiences/controle_glace.py) · [CYC-0016-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0016-glace.json) · [reponse.md](../../laboratoire/01_PROBLEM/cycle-0016/reponse.md) · [CYC-0016-audit.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

## C-176

Tranches entières de cellules x, y ou k sur les graphes périodiques de CYC-0016, sans propagation itérée.

Une coupure de trois sites interdit une lecture que les 36 tranches et tous les sites acceptent.

Version 1 · direction-glace · `depot:CYC-0016/experience` · `depot:CYC-0016/audit` · [2026-11-28-glace-fleche-forcee.md](../../fiches/2026-11-28-glace-fleche-forcee.md) · [essai_glace.py](../../experiences/essai_glace.py) · [reseau_glace.py](../../experiences/reseau_glace.py) · [flot_glace.py](../../experiences/flot_glace.py) · [controle_glace.py](../../experiences/controle_glace.py) · [CYC-0016-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0016-glace.json) · [reponse.md](../../laboratoire/01_PROBLEM/cycle-0016/reponse.md) · [CYC-0016-audit.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

## C-180

Contrôle fini après clôture. Chacune des deux variantes ajoute la clause à la position 75 du DIMACS d’origine. La règle, le plafond automatique et le sélecteur du cycle sont ceux archivés.

Les implications proviennent de deux chaînes de clauses binaires. Énumération des 1 024 valuations locales, vérification des indices du nœud et de ses ports, compilation au bloc et à la racine, puis comparaison de la sortie du multibranche pour les 16 mots.

Version 1 · direction-pnp · [2026-11-28-parite-deux-clauses-impliquees.md](../../fiches/2026-11-28-parite-deux-clauses-impliquees.md) · [robustesse_clauses.py](../../laboratoire/07_EXPERIMENTS/CYC-0014/robustesse_clauses.py) · [robustesse_clauses.json](../../laboratoire/07_EXPERIMENTS/CYC-0014/robustesse_clauses.json) · [localiser_parite_multibranche.py](../../experiences/localiser_parite_multibranche.py) · [contre-exemple-3-donnees.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf)

## C-181

Deux sorties désignées distinctes d’une 3-CNF explicite. Promesse de satisfaisabilité et d’un décompte individuel exactement équilibré parmi les modèles complets. Calcul déterministe uniforme polynomial en la longueur binaire.

Les portes imposent une unique extension de chaque paire (x,U). Les modèles en 11 sont en bijection avec les solutions de F. L’autre sens ajoute deux unités. Vérifications de l’expérience et des lemmes locaux Lean.

Version 1 · Direction lampes · `depot:CYC-0018/demonstration` · `depot:CYC-0018/experience` · `depot:CYC-0018/journal-lean` · `depot:CYC-0018/audit` · [2026-11-28-deux-lampes-equilibrees.md](../../fiches/2026-11-28-deux-lampes-equilibrees.md)

## C-182

Deux sorties désignées distinctes d’une 3-CNF explicite. Promesse de satisfaisabilité et d’un décompte individuel exactement équilibré parmi les modèles complets. Calcul déterministe uniforme polynomial en la longueur binaire.

Sur deux entrées promises à 16 modèles, chaque lampe s’allume huit fois et le nombre de coïncidences vaut respectivement un et zéro.

Version 1 · Direction lampes · `depot:CYC-0018/demonstration` · `depot:CYC-0018/experience` · `depot:CYC-0018/journal-lean` · `depot:CYC-0018/audit` · [2026-11-28-deux-lampes-equilibrees.md](../../fiches/2026-11-28-deux-lampes-equilibrees.md)

## C-190

Bord conservé à chaque réduction. Domaines de taille un ou deux, ou composantes des paires signées répétées avec restrictions de largeur au plus deux.

Une affectation du domaine satisfait toutes ses clauses incidentes et ne change aucune autre clause. Chaque réduction non vide retire un privé actif. Les coûts mathématiques et les tris du prototype sont distingués.

Version 1 · direction-pnp · `depot:CYC-0019/demonstration` · `depot:CYC-0019/audit` · `depot:CYC-0019/journal-lean` · `depot:CYC-0019/experience` · [reduction.py](../../laboratoire/07_EXPERIMENTS/CYC-0019/reduction.py) · [pipeline19.py](../../laboratoire/07_EXPERIMENTS/CYC-0019/pipeline19.py) · [CYC-0019-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0019-reponse.md)

## C-191

n≥3. Uniforme r≥3. Dispersé r premier >4n−2 avec pas 1 à 4n−2. Le contrôle par ancre est une méthode additionnelle. Le refus général se rapporte au bloc.

Les anciens privés sont fonctionnellement déterminés et variables entre fibres du bord. Une valeur privée sur le cycle propage à tous les auxiliaires. Les arcs répétés signalent H sur l’uniforme, une couche choisie par son littéral le signale sur les deux familles.

Version 1 · direction-pnp · `depot:CYC-0019/demonstration` · `depot:CYC-0019/audit` · `depot:CYC-0019/experience` · [anneaux.py](../../laboratoire/07_EXPERIMENTS/CYC-0019/anneaux.py) · [anneaux.json](../../laboratoire/07_EXPERIMENTS/CYC-0019/anneaux.json) · [anneau-disperse.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0019/anneau-disperse.cnf) · [par_litteral.md](../../laboratoire/07_EXPERIMENTS/CYC-0019/par_litteral.md) · [liens_litteral.py](../../laboratoire/07_EXPERIMENTS/CYC-0019/liens_litteral.py) · [liens_litteral.json](../../laboratoire/07_EXPERIMENTS/CYC-0019/liens_litteral.json)

## C-192

Mode additionnel à une ancre, suivi d’une validation de toutes les incidences sur le bord brut du bloc.

Dans le plan modulo p, une ancre ancienne ne révèle que des cycles de p auxiliaires, et une ancre auxiliaire ne figure pas elle-même dans son graphe. Le seul domaine autarcique non vide a p² noms.

Version 1 · direction-pnp · `depot:CYC-0019/demonstration` · `depot:CYC-0019/audit` · `depot:CYC-0019/critique` · [tore.py](../../laboratoire/07_EXPERIMENTS/CYC-0019/tore.py) · [tore.json](../../laboratoire/07_EXPERIMENTS/CYC-0019/tore.json) · [tore-5x5.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0019/tore-5x5.cnf) · [par_litteral.md](../../laboratoire/07_EXPERIMENTS/CYC-0019/par_litteral.md)

## C-193

Essais distincts sur les DIMACS historiques. La recherche de binaires redondantes est un contrôle complémentaire.

La paire 11 à zéro, 12 à un élimine 20 clauses au bloc de 117. Au bloc de 75, les clauses 13 et 7 fournissent 10 → 5 → 7 sans la clause testée. La règle d’autarcies seule y refuse.

Version 1 · direction-pnp · `depot:CYC-0019/demonstration` · `depot:CYC-0019/audit` · `depot:CYC-0019/experience` · [temoins.py](../../laboratoire/07_EXPERIMENTS/CYC-0019/temoins.py) · [temoins.json](../../laboratoire/07_EXPERIMENTS/CYC-0019/temoins.json)

## C-194

Eₘ(n) uniforme sur les fonctions distinctes à n entrées réalisables en au plus m portes binaires générales, constantes gratuites et partage libre. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ, A=|Eₘ(n)|. J est le poids des ℓ coefficients de x₁x₂zᵢ et Y leur préfixe de longueur k. n≥4, m≥1. On moyenne sur F uniforme puis sur l’origine uniforme. q_F est la loi du profil par origine, p sa moyenne. Avec h à valeurs indépendantes équitables, le modèle de comparaison a énergie moyenne (K−1+k+binom(k,2))/2^ℓ.

Les translations préservent le budget. Le développement des carrés donne le terme de variance. Dans le modèle indépendant, les deux étoiles du cube ne se recoupent qu’en différence nulle, simple ou double sur les positions observées.

Version 1 · Direction-PNE · `depot:CYC-0017/demonstration` · `depot:CYC-0017/experience` · [poids_cubique_boule.py](../../laboratoire/07_EXPERIMENTS/poids_cubique_boule.py) · `depot:CYC-0017/critique` · [CYC-0017-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0017-reponse.md) · `depot:CYC-0017/audit`

## C-195

Eₘ(n) uniforme sur les fonctions distinctes à n entrées réalisables en au plus m portes binaires générales, constantes gratuites et partage libre. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ, A=|Eₘ(n)|. J est le poids des ℓ coefficients de x₁x₂zᵢ et Y leur préfixe de longueur k. n≥4 et m≥1. La matrice Q symétrique à diagonale nulle est celle des coefficients quadratiques de h. La condition de fréquence sur δ est suffisante.

Sur une orbite quadratique le gradient est affine en l’origine. Un caractère hors du noyau gauche moyen vaut zéro. Les autres moyennes se bornent en module par un.

Version 1 · Direction-PNE · `depot:CYC-0017/demonstration` · `depot:CYC-0017/critique` · `depot:CYC-0017/formalisation` · `depot:CYC-0017/audit`

## C-196

Eₘ(n) uniforme sur les fonctions distinctes à n entrées réalisables en au plus m portes binaires générales, constantes gratuites et partage libre. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ, A=|Eₘ(n)|. J est le poids des ℓ coefficients de x₁x₂zᵢ et Y leur préfixe de longueur k. Mℓ=(ℓ−1)!! si ℓ est pair et ℓ!! sinon. La sous-famille construite donne exactement H par mot, aussi lorsque la coordonnée libre est projetée. À n=52,m=104, H>2²⁹³.

La restriction à x₁=0 restitue le fond g. Les termes de degrés quatre, trois, deux et un restituent les autres paramètres. La correction coûte au plus n portes. Un comptage de monômes sur 51 entrées donne le minorant numérique.

Version 1 · Direction-PNE · `depot:CYC-0017/demonstration` · `depot:CYC-0017/formalisation` · `depot:CYC-0017/experience` · [poids_cubique_boule.py](../../laboratoire/07_EXPERIMENTS/poids_cubique_boule.py) · [CYC-0017-poids.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-poids.txt) · `depot:CYC-0017/audit`

## C-197

Eₘ(n) uniforme sur les fonctions distinctes à n entrées réalisables en au plus m portes binaires générales, constantes gratuites et partage libre. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ, A=|Eₘ(n)|. J est le poids des ℓ coefficients de x₁x₂zᵢ et Y leur préfixe de longueur k. B compte les g de Eₘ₋₁(n−1) de coefficient x₁x₂ égal à 1. La contribution à la fibre Y=0 est L−2kB. Dès ℓ≥4, cette famille est disjointe de celle des couplages et leurs effectifs par couche s’additionnent.

Restriction et reconstruction sur s faces à valeur commune, inclusion-exclusion et unicité de la face en poids un. Le cas du littéral négatif est couvert par la marge de budget. La disjonction résulte de la survie d’un monôme quartique.

Version 1 · Direction-PNE · `depot:CYC-0017/demonstration` · `depot:CYC-0017/critique` · [CYC-0017-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0017-reponse.md) · `depot:CYC-0017/experience` · `depot:CYC-0017/formalisation` · `depot:CYC-0017/audit`

## C-198

Eₘ(n) uniforme sur les fonctions distinctes à n entrées réalisables en au plus m portes binaires générales, constantes gratuites et partage libre. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ, A=|Eₘ(n)|. J est le poids des ℓ coefficients de x₁x₂zᵢ et Y leur préfixe de longueur k. n≥4,m≥n. Une direction zᵢ hors du préfixe est choisie. Réunion des fonctions ignorant x₁ et des fonctions constantes sur zᵢ=0. Pour n=m=4 leur intersection a 32 fonctions et leur union 688.

Après suppression du fil muet, l’intersection est la famille des fonctions constantes sur la face dans une dimension de moins, comptable pour ses deux valeurs. Le bloc indépendant mesure directement les quatre effectifs.

Version 1 · Direction-PNE · `depot:CYC-0017/critique` · [CYC-0017-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0017-reponse.md) · [CYC-0017-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-contradiction.md) · `depot:CYC-0017/audit`

## C-199

Eₘ(n) uniforme sur les fonctions distinctes à n entrées réalisables en au plus m portes binaires générales, constantes gratuites et partage libre. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ, A=|Eₘ(n)|. J est le poids des ℓ coefficients de x₁x₂zᵢ et Y leur préfixe de longueur k. Prétendue nécessité de la majoration du rapport A pour toute n≥4,m≥n, sans imposer le calendrier.

L’énumération à n=m=4 donne E[énergie]=1023/1703>1/16 et X=149769/2900209<1/16 sur la même boule.

Version 1 · Direction-PNE · `depot:CYC-0017/demonstration` · [poids_cubique_boule.py](../../laboratoire/07_EXPERIMENTS/poids_cubique_boule.py) · [CYC-0017-poids.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-poids.txt) · `depot:CYC-0017/critique` · [CYC-0017-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0017-reponse.md) · `depot:CYC-0017/audit`

## C-200

Eₘ(n) uniforme sur les fonctions distinctes à n entrées réalisables en au plus m portes binaires générales, constantes gratuites et partage libre. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ, A=|Eₘ(n)|. J est le poids des ℓ coefficients de x₁x₂zᵢ et Y leur préfixe de longueur k. Tout budget entier m=m(n)≥0 sous-linéaire. Ce régime est distinct du calendrier de C-169, où m/n→∞.

Le cône de sortie a au plus m+1 variables essentielles. L’événement J>0 exige les deux pivots essentiels, de probabilité au plus m(m+1)/(n(n−1)). Les effectifs de la boule entière à n=52,m=3 sont reconstruits par supports essentiels.

Version 1 · Direction-PNE · [CYC-0017-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-contradiction.md) · [CYC-0017-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0017-reponse.md) · `depot:CYC-0017/audit`

## C-201

Montages promis de CYC-0018, lampes U et V imposées à 1. Fixation d’un ensemble de r variables, propagation des unités, séparation des composantes ; d est le maximum en pire branche du nombre de clauses non couvertes par un couplage maximum dans une composante.

La branche tout vrai donne la clique résiduelle, dont un cycle fournit le couplage de taille q. Le choix de p−3 variables atteint le minimum. Contrôle indépendant du raisonnement et vérification des 29 511 restrictions pour p de 3 à 9.

Version 1 · Complément sur le quota et la déficience · [2026-11-28-garantie-decoupage-et-quota.md](../../fiches/2026-11-28-garantie-decoupage-et-quota.md) · [garantie_quota.py](../../laboratoire/07_EXPERIMENTS/CYC-0018/garantie_quota.py) · [lampes.py](../../laboratoire/07_EXPERIMENTS/CYC-0018/lampes.py)

## C-202

Montages promis de CYC-0018, lampes U et V imposées à 1. Fixation d’un ensemble de r variables, propagation des unités, séparation des composantes ; d est le maximum en pire branche du nombre de clauses non couvertes par un couplage maximum dans une composante.

Pour la famille de toutes les paires, la longueur encodée est polynomiale en p et l’optimum du score est p−3.

Version 1 · Complément sur le quota et la déficience · [2026-11-28-garantie-decoupage-et-quota.md](../../fiches/2026-11-28-garantie-decoupage-et-quota.md) · [garantie_quota.py](../../laboratoire/07_EXPERIMENTS/CYC-0018/garantie_quota.py) · [lampes.py](../../laboratoire/07_EXPERIMENTS/CYC-0018/lampes.py)

## C-203

Contrôle postérieur à la clôture de CYC-0019. Les deux entrées canoniques et leurs présentations de graines 19 et 899 sont relues depuis le DIMACS, sans bloc, bord ni noms auxiliaires fournis au sélecteur.

Un passage sur les occurrences DIMACS marque les noms actifs et ceux des binaires. Le vérificateur 2-SAT reçoit leur différence et la formule entière. Le banc vérifie le littéral satisfait dans chaque occurrence touchée, les noms et les indices avant et après deux permutations signées par fichier. La comparaison par littéral rejoue séparément bloc et fichier entier.

Version 1 · direction-pnp · [2026-11-28-autarcies-par-occurrences-binaires.md](../../fiches/2026-11-28-autarcies-par-occurrences-binaires.md) · [occurrences_binaires.py](../../laboratoire/07_EXPERIMENTS/CYC-0019/occurrences_binaires.py) · [occurrences_binaires.json](../../laboratoire/07_EXPERIMENTS/CYC-0019/occurrences_binaires.json) · [tore-5x5.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0019/tore-5x5.cnf) · [anneau-disperse.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0019/anneau-disperse.cnf) · [reduction.py](../../laboratoire/07_EXPERIMENTS/CYC-0019/reduction.py) · [liens_litteral.py](../../laboratoire/07_EXPERIMENTS/CYC-0019/liens_litteral.py)

## C-204

Cinq périodes 2,4,6,8,12, douze graines de CYC-0016 par période, cinq paires de couche, cinq d’anneau et cinq d’arbre.

Rejeu par recherche de seuils sans rang exact en entrée. Contrôle par balayages indépendants, vérification des témoins positifs et des rangs adjacents.

Version 1 · direction-glace-v2 · `depot:CYC-0020/experience` · `depot:CYC-0020/demonstration` · `depot:CYC-0020/audit` · [2026-11-28-glace-apres-propagation.md](../../fiches/2026-11-28-glace-apres-propagation.md) · [essai_propagation_glace.py](../../experiences/essai_propagation_glace.py) · [propagation_glace.py](../../experiences/propagation_glace.py) · [temoin_glace_periode_deux.py](../../experiences/temoin_glace_periode_deux.py) · [CYC-0020-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0020-glace.json)

## C-205

Graphe Ih idéal connu, bits indexés à partir de zéro, deux entrées et deux sorties par site, tranches de cellules à x, y ou k constant.

Dénombrement exact des deux branches et contrôle direct de la frontière fournie.

Version 1 · direction-glace-v2 · `depot:CYC-0020/experience` · `depot:CYC-0020/demonstration` · `depot:CYC-0020/audit` · [2026-11-28-glace-apres-propagation.md](../../fiches/2026-11-28-glace-apres-propagation.md) · [essai_propagation_glace.py](../../experiences/essai_propagation_glace.py) · [propagation_glace.py](../../experiences/propagation_glace.py) · [temoin_glace_periode_deux.py](../../experiences/temoin_glace_periode_deux.py) · [CYC-0020-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0020-glace.json)

Affirmation d’origine · [C-176](#c-176), version 1.

## C-206

Implémentation Python et entrées décrites dans la fiche du solveur. Prolongement logiciel du cycle sur le montage à deux lampes.

Le banc vérifie le témoin contre chaque clause brute, une feuille, un appel de flot et zéro variable de branchement sur les trois entrées. Les petites formules sont contrôlées indépendamment par énumération.

Version 1 · Codex, banc de vérification du solveur par quotas · [solveur_quotas.py](../../experiences/solveur_quotas.py) · [contraintes_quotas.py](../../experiences/contraintes_quotas.py) · [orientation_quotas.py](../../experiences/orientation_quotas.py) · [essai_solveur_quotas.py](../../experiences/essai_solveur_quotas.py) · [solveur-quotas.json](../../laboratoire/07_EXPERIMENTS/RESULTS/solveur-quotas.json) · [2026-11-28-solveur-quotas-et-branchements.md](../../fiches/2026-11-28-solveur-quotas-et-branchements.md)

## C-207

Implémentation Python et entrées décrites dans la fiche du solveur. Prolongement logiciel du cycle sur le montage à deux lampes.

Le plan construit sur dix triplets positifs consécutifs retient dix variables pour une limite de sept. Le banc reproduit le refus et la décision SAT en mode exact.

Version 1 · Codex, banc de vérification du solveur par quotas · [solveur_quotas.py](../../experiences/solveur_quotas.py) · [contraintes_quotas.py](../../experiences/contraintes_quotas.py) · [orientation_quotas.py](../../experiences/orientation_quotas.py) · [essai_solveur_quotas.py](../../experiences/essai_solveur_quotas.py) · [solveur-quotas.json](../../laboratoire/07_EXPERIMENTS/RESULTS/solveur-quotas.json) · [2026-11-28-solveur-quotas-et-branchements.md](../../fiches/2026-11-28-solveur-quotas-et-branchements.md)

## C-208

Boule Eₘ(n) des fonctions distinctes sur n≥4 entrées, un circuit DAG à au plus m portes binaires générales, partage libre, constantes et sortie sur un fil gratuites. k=⌊(n−2)/2⌋. F uniforme et t=[x₁x₂x₃]F. Condition de rang un nécessaire au certificat C-169.

Le dénominateur au rayon exact rend négligeables les petites tailles. Le premier moment d’influence et le déséquilibre des tailles restantes ne sont pas contrôlés au seuil demandé.

Version 2 · Direction-PNE · `depot:CYC-0022/demonstration` · `depot:CYC-0022/critique` · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/formalisation` · `depot:CYC-0022/audit`

Affirmation d’origine · [C-169](#c-169), version 2.

## C-209

Boule Eₘ(n) des fonctions distinctes sur n≥4 entrées, un circuit DAG à au plus m portes binaires générales, partage libre, constantes et sortie sur un fil gratuites. k=⌊(n−2)/2⌋. F uniforme et t=[x₁x₂x₃]F. m≥0 pour les identités. Aᵢ compte la fibre i et A=A₀+A₁.

L’involution échange les signes et change le coût minimal de trois au plus dans les deux sens. Le contrôle fini et la contradiction confirment le sens des implications.

Version 2 · Direction-PNE · `depot:CYC-0022/demonstration` · `depot:CYC-0022/critique` · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/formalisation` · `depot:CYC-0022/audit` · [CYC-0022-frontiere.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-frontiere.txt)

## C-210

Boule Eₘ(n) des fonctions distinctes sur n≥4 entrées, un circuit DAG à au plus m portes binaires générales, partage libre, constantes et sortie sur un fil gratuites. k=⌊(n−2)/2⌋. F uniforme et t=[x₁x₂x₃]F. Contrôle exact de la boule entière à quatre entrées, hors calendrier.

Énumération des ensembles de fils avec déduplication, test direct de l’appartenance des partenaires, puis vérification des deux effectifs contre le cycle audité.

Version 1 · Direction-PNE · [biais_cubique_frontiere.py](../../laboratoire/07_EXPERIMENTS/biais_cubique_frontiere.py) · [CYC-0022-frontiere.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-frontiere.txt) · [2026-11-28-biais-cubique-et-paires.md](../../fiches/2026-11-28-biais-cubique-et-paires.md) · `depot:CYC-0017/audit`

## C-211

Boule Eₘ(n) des fonctions distinctes sur n≥4 entrées, un circuit DAG à au plus m portes binaires générales, partage libre, constantes et sortie sur un fil gratuites. k=⌊(n−2)/2⌋. F uniforme et t=[x₁x₂x₃]F. Prétendue nécessité du critère par le nombre total des fonctions non appariées, y compris les budgets finis hors calendrier.

Les deux signes compensent une partie de la masse non appariée dans la vraie boule.

Version 1 · Direction-PNE · [2026-11-28-biais-cubique-et-paires.md](../../fiches/2026-11-28-biais-cubique-et-paires.md) · [biais_cubique_frontiere.py](../../laboratoire/07_EXPERIMENTS/biais_cubique_frontiere.py) · [CYC-0022-frontiere.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-frontiere.txt)

## C-212

Boule Eₘ(n) des fonctions distinctes sur n≥4 entrées, un circuit DAG à au plus m portes binaires générales, partage libre, constantes et sortie sur un fil gratuites. k=⌊(n−2)/2⌋. F uniforme et t=[x₁x₂x₃]F. Mℓ compte les couplages maximums. La proportion de la boule représentée par ces paires reste inconnue.

La forme à termes quadratiques fixés autorise le basculement du seul coefficient de z₁ en conservant la constante et le fond. Le facteur deux entre paires et sommets est vérifié à 52.

Version 2 · Direction-PNE · `depot:CYC-0022/demonstration` · `depot:CYC-0022/critique` · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/formalisation` · `depot:CYC-0022/experience` · `depot:CYC-0022/audit` · [2026-11-28-biais-cubique-et-paires.md](../../fiches/2026-11-28-biais-cubique-et-paires.md) · `depot:CYC-0017/audit`

## C-213

3-CNF brute finie, noms recodés sur les colonnes actives. Seuls les domaines acceptés sont concernés.

La preuve de prolongement par le témoin signé est indépendante de la taille du noyau. Les calculs sont confrontés à une énumération exhaustive de 1 609 petites matrices.

Version 1 · direction-pnp · `depot:CYC-0021/demonstration` · `depot:CYC-0021/audit` · [incidence.py](../../laboratoire/07_EXPERIMENTS/CYC-0021/incidence.py) · [controles_incidence.py](../../laboratoire/07_EXPERIMENTS/CYC-0021/controles_incidence.py)

## C-214

Deux constructions spécifiées. Le premier masque préserve tous les modèles anciens par projection. Le second préserve la projection sur tous les noms hors du domaine.

Le noyau est de dimension un dans les deux cas. Les deux certificats constants et les ensembles exacts d’occurrences sont vérifiés sous permutations signées. Le noyau Lean a vérifié la projection du gadget partagé.

Version 1 · direction-pnp · `depot:CYC-0021/demonstration` · `depot:CYC-0021/experience` · `depot:CYC-0021/audit` · `depot:CYC-0021/formalisation` · [campagne.json](../../laboratoire/07_EXPERIMENTS/CYC-0021/campagne.json)

## C-215

Renforcement de la découverte par le noyau d’incidence appliqué au masque de 1 592 clauses.

Une clause impliquée à un seul nom du domaine exclut son indicatrice. Le nouveau noyau est nul. Un témoin signé sur les 25 noms satisfait les 251 occurrences.

Version 1 · direction-pnp · `depot:CYC-0021/demonstration` · `depot:CYC-0021/audit` · [omission.json](../../laboratoire/07_EXPERIMENTS/CYC-0021/omission.json)

## C-216

Variante polynomiale testant au plus le rang initial d’omissions. Les vérifications finales portent sur les occurrences brutes et refusent les restrictions non tautologiques de largeur supérieure à deux.

Dans chaque test la variante considère les 71 supports d’une base. Seules les deux occurrences égales en support peuvent être omises ensemble. Les unités de signes opposés sont détectées lors de la relecture signée.

Version 1 · direction-pnp · `depot:CYC-0021/audit` · [omission.py](../../laboratoire/07_EXPERIMENTS/CYC-0021/omission.py) · [omission.json](../../laboratoire/07_EXPERIMENTS/CYC-0021/omission.json) · [CYC-0021-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0021-reponse.md)

## C-217

Graphe de période deux à 16 sites et 32 liaisons, masques signés de liaisons distinctes sans ordre, seuil de zéro à cinq. Chaque site reçoit et émet deux flèches.

Preuve par les petites coupes de Q4. Les 7 061 121 masques sont comparés aux 2 970 orientations complètes et les deux familles de 56 sont comparées aux erreurs par égalité ensembliste.

Version 1 · dir-cube · `depot:CYC-0023/demonstration` · `depot:CYC-0023/experience` · `depot:CYC-0023/audit` · [2026-11-28-glace-quatrieme-coupe.md](../../fiches/2026-11-28-glace-quatrieme-coupe.md) · [seuil_glace_periode_deux.py](../../experiences/seuil_glace_periode_deux.py) · [CYC-0023-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0023-glace.json) · [CYC-0023-audit.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0023-audit.md)

## C-218

Eₘ(n) des fonctions distinctes en base B₂, constantes gratuites, taille totale en portes et partage libre. t est le coefficient x₁x₂x₃, k=⌊(n−2)/2⌋ et A=|Eₘ(n)|. Les masques modifient seulement la fonction des trois premières entrées ajoutée par XOR.

Les couples et des couvertures de même cardinal sont conservés. Un second énumérateur par complément a régénéré la population et les masques puis vérifié les certificats.

Version 1 · Direction-PNE · [2026-11-28-couplage-par-masques-cubiques.md](../../fiches/2026-11-28-couplage-par-masques-cubiques.md) · [couplage_masques_cubiques.py](../../laboratoire/07_EXPERIMENTS/couplage_masques_cubiques.py) · [CYC-0022-couplages.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-couplages.json) · `depot:CYC-0022/spec`

## C-219

Eₘ(n) des fonctions distinctes en base B₂, constantes gratuites, taille totale en portes et partage libre. t est le coefficient x₁x₂x₃, k=⌊(n−2)/2⌋ et A=|Eₘ(n)|. Les masques modifient seulement la fonction des trois premières entrées ajoutée par XOR.

À n=m=4, le couplage maximal des huit mintermes laisse 3 576 fonctions, avec un seuil de 3 406 et un déséquilibre réel de 3 096.

Version 1 · Direction-PNE · [2026-11-28-couplage-par-masques-cubiques.md](../../fiches/2026-11-28-couplage-par-masques-cubiques.md) · [couplage_masques_cubiques.py](../../laboratoire/07_EXPERIMENTS/couplage_masques_cubiques.py) · [CYC-0022-couplages.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-couplages.json) · `depot:CYC-0022/spec`

## C-220

Eₘ(n) des fonctions distinctes en base B₂, constantes gratuites, taille totale en portes et partage libre. t est le coefficient x₁x₂x₃, k=⌊(n−2)/2⌋ et A=|Eₘ(n)|. Les masques modifient seulement la fonction des trois premières entrées ajoutée par XOR.

Dans une signature fixe toute paire de parités opposées diffère d’un des 128 masques. La somme des déficits absolus est le minimum de sommets laissés dans les classes lorsque chaque paire inverse t. La somme signée détermine le biais global.

Version 2 · Direction-PNE · `depot:CYC-0022/demonstration` · `depot:CYC-0022/critique` · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/formalisation` · `depot:CYC-0022/audit`

## C-221

Une composante explicite, supports sans variables répétées, signes et bornes entières. La recherche de la coupure est incluse. La même garantie de décision vaut pour les cercles du solveur intégré à budget fixé.

La trace est complète exactement en largeur deux. La projection existentielle laisse des tables de quatre cases. La restriction aux coupures pouvant fournir un premier sommet est exhaustive. Le coût polynomial de la préparation et celui des feuilles par flot sont distingués dans la fiche.

Version 1 · Direction CYC-0024 · `depot:CYC-0024/demonstration` · `depot:CYC-0024/audit` · [elimination_deux_voisins.py](../../experiences/elimination_deux_voisins.py) · [solveur_quotas.py](../../experiences/solveur_quotas.py) · [essai_deux_voisins.py](../../experiences/essai_deux_voisins.py) · [2026-11-28-deux-voisins-apres-coupure.md](../../fiches/2026-11-28-deux-voisins-apres-coupure.md) · [deux-voisins-v2.json](../../laboratoire/07_EXPERIMENTS/RESULTS/deux-voisins-v2.json)

Preuve autonome, CYC-0024, avec audit du code et critique. R. Dechter, Bucket elimination: A unifying framework for reasoning, Artificial Intelligence 113 (1999), 41–85, <https://doi.org/10.1016/S0004-3702(99)00059-4.>

## C-222

Version v2 du solveur de quotas et d'élimination, exposant un. Le mode exact est étudié séparément.

Le banc donne INCONNU sur la variante signée avec corde et compte 101 modèles sur les 1 024 affectations.

Version 1 · Direction CYC-0024 · [elimination_deux_voisins.py](../../experiences/elimination_deux_voisins.py) · [solveur_quotas.py](../../experiences/solveur_quotas.py) · [essai_deux_voisins.py](../../experiences/essai_deux_voisins.py) · [2026-11-28-deux-voisins-apres-coupure.md](../../fiches/2026-11-28-deux-voisins-apres-coupure.md) · [deux-voisins-v2.json](../../laboratoire/07_EXPERIMENTS/RESULTS/deux-voisins-v2.json)

## C-223

3-CNF explicite de largeur au plus trois, colonnes recodées. Le solveur signé refuse une restriction brute non tautologique à trois noms.

Implication globale de chaque sous-clause et couverture de chaque ancienne clause. Les témoins sont contrôlés sur le fichier brut.

Version 1 · direction-pnp · `depot:CYC-0025/demonstration` · `depot:CYC-0025/audit` · `depot:CYC-0025/formalisation` · [minimales.py](../../laboratoire/07_EXPERIMENTS/CYC-0025/minimales.py)

## C-224

Règle initialement gelée de CYC-0025, sur le DIMACS ternaire historique.

Premier passage de rang 69, noyau de dimension deux. Au point fixe le rang est 71 et aucun domaine n’est proposé.

Version 1 · direction-pnp · `depot:CYC-0025/demonstration` · `depot:CYC-0025/audit` · [campagne.json](../../laboratoire/07_EXPERIMENTS/CYC-0025/campagne.json)

## C-225

Catalogue fixe de trois disjonctions externes augmentées par chacun des 25 auxiliaires positifs du tore entièrement ternaire.

Les unités et les sous-clauses minimales des clauses anciennes et possibles sont les mêmes aux deux extrémités. La seule nouvelle paire est absorbée par une unité.

Version 1 · direction-pnp · `depot:CYC-0025/experience` · `depot:CYC-0025/audit` · [famille.py](../../laboratoire/07_EXPERIMENTS/CYC-0025/famille.py) · [famille.json](../../laboratoire/07_EXPERIMENTS/CYC-0025/famille.json)

## C-226

Tore de 1 592 clauses et ses présentations par bijections signées. La conclusion porte sur H, éventuellement parmi plusieurs candidats.

Les 4 232 sondes extérieures ont chacune un conflit ou un contre-modèle. Deux anciennes couches stables gardent les 25 coordonnées égales, et leur indicatrice les sépare des noms extérieurs.

Version 1 · direction-pnp · `depot:CYC-0025/audit` · [alphabet.md](../../laboratoire/07_EXPERIMENTS/CYC-0025/alphabet.md) · [alphabet.py](../../laboratoire/07_EXPERIMENTS/CYC-0025/alphabet.py) · [alphabet.json](../../laboratoire/07_EXPERIMENTS/CYC-0025/alphabet.json) · [CYC-0025-alphabet-critique.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0025-alphabet-critique.md)

## C-227

Extension conservant la projection sur tous les anciens noms, suivie d’un ajout impliqué par cette extension.

Le domaine était repéré sur les 1 596 clauses avant l’ajout. La ligne non raccourcie de la nouvelle clause rencontre le domaine en un seul nom. Le domaine a encore un certificat sur 251 occurrences et sa découverte échoue.

Version 1 · direction-pnp · `depot:CYC-0025/demonstration` · `depot:CYC-0025/audit` · `depot:CYC-0025/experience` · [tore-1597.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0025/tore-1597.cnf)

## C-228

Réseau périodique de glace Ih idéale défini dans le dépôt, périodes paires n ≥ 4, propagation au point fixe, compensation séparée de chaque bord testé.

Trois chemins de longueur trois forment une région à quatorze liaisons de bord. Huit sorties à seize extrémités distinctes dépassent sa capacité de sept. La géométrie est préservée modulo n et les tailles des tranches sont calculées pour tout n pair ≥ 4. Rejeu sur cinq périodes et vérification de huit retraits en période quatre.

Version 1 · dir-echelle · `depot:CYC-0026/demonstration` · `depot:CYC-0026/experience` · `depot:CYC-0026/audit` · [glace_motif_transportable.py](../../experiences/glace_motif_transportable.py) · [CYC-0026-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0026-glace.json)

## C-229

Réseau périodique de glace Ih idéale défini dans le dépôt, périodes paires n ≥ 4, propagation au point fixe, compensation séparée de chaque bord testé.

Le motif uniforme traverse les filtres à chaque période paire n ≥ 4, tout en forçant huit sorties sur les quatorze liaisons du bord de sa région.

Version 1 · dir-echelle · `depot:CYC-0026/demonstration` · `depot:CYC-0026/experience` · `depot:CYC-0026/audit` · [glace_motif_transportable.py](../../experiences/glace_motif_transportable.py) · [CYC-0026-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0026-glace.json)

## C-230

Fonctions distinctes calculables en base B₂, DAG non uniformes avec partage, sorties et constantes gratuites. Vᵣ=|Eᵣ(n)|, t=[x₁x₂x₃]F, Dᵣ est la somme de (−1)^t dans la boule. Le dénominateur est la boule entière au rayon exact du calendrier.

Le dictionnaire de fonctions sur deux blocs injecte strictement plus de 2^(M log₂ M/48) fonctions au budget M. Au rayon s, un codage rembourré donne log₂ V_s≤M log₂ M/128 pour tout n assez grand.

Version 1 · Direction-PNE · `depot:CYC-0022/demonstration` · `depot:CYC-0022/critique` · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/formalisation` · `depot:CYC-0022/experience` · `depot:CYC-0022/audit`

## C-231

Fonctions distinctes calculables en base B₂, DAG non uniformes avec partage, sorties et constantes gratuites. Vᵣ=|Eᵣ(n)|, t=[x₁x₂x₃]F, Dᵣ est la somme de (−1)^t dans la boule. Le rayon est existentiel à chaque longueur. La fraction porte sur la taille de la couche intérieure.

La somme télescopique des accroissements logarithmiques entre s et M dépasse M log₂ M/96. Le témoin de rayon n’impose ni un biais ni une grosse frontière de paires.

Version 1 · Direction-PNE · `depot:CYC-0022/demonstration` · `depot:CYC-0022/critique` · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/formalisation` · `depot:CYC-0022/audit`

## C-232

Fonctions distinctes calculables en base B₂, DAG non uniformes avec partage, sorties et constantes gratuites. Vᵣ=|Eᵣ(n)|, t=[x₁x₂x₃]F, Dᵣ est la somme de (−1)^t dans la boule. Aucun biais cible au rayon 104 ne découle de ces deux inégalités.

Le décompte précédent donne au moins 2P*>2³⁴³ sommets appariés. Les majorants rembourrés aux rayons 12 et 104 sont strictement inférieurs à 2²⁰⁰ et 2¹⁹⁴³. Les produits entiers sont reproduits.

Version 1 · Direction-PNE · `depot:CYC-0022/demonstration` · `depot:CYC-0022/experience` · [volumes_biais_cubique.py](../../laboratoire/07_EXPERIMENTS/volumes_biais_cubique.py) · [CYC-0022-volumes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-volumes.txt) · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/audit`

## C-233

Fonctions distinctes calculables en base B₂, DAG non uniformes avec partage, sorties et constantes gratuites. Vᵣ=|Eᵣ(n)|, t=[x₁x₂x₃]F, Dᵣ est la somme de (−1)^t dans la boule. À (n,m)=(52,104), le test de C-208 équivaut à 95/4≤μ≤105/4.

Translations et permutations conservent la loi de F. L’orthogonalité des caractères sur les arêtes du cube donne le poids spectral par direction, avec la multiplicité des fibres de la dérivée.

Version 1 · Direction-PNE · `depot:CYC-0022/demonstration` · `depot:CYC-0022/critique` · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/formalisation` · `depot:CYC-0022/audit`

## C-234

Fonctions distinctes calculables en base B₂, DAG non uniformes avec partage, sorties et constantes gratuites. Vᵣ=|Eᵣ(n)|, t=[x₁x₂x₃]F, Dᵣ est la somme de (−1)^t dans la boule. n≥4 et m≥2 binom(n,2)+6n+2 pour inclure toute la famille dans Eₘ(n). Cette inclusion vaut finalement pour chaque couple fixé du calendrier. Les deux sommes sont calculées sur H.

Les classes issues de Q ont une signature de degré au plus deux. Celles de e₃+Q contiennent le monôme x₁x₂x₄ dans leur signature R, ce qui assure la séparation. Les deux familles ont chacune 2^(1+n+binom(n,2)) éléments.

Version 1 · Direction-PNE · `depot:CYC-0022/demonstration` · `depot:CYC-0022/critique` · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/formalisation` · `depot:CYC-0022/experience` · `depot:CYC-0022/audit`

## C-235

Fonctions distinctes calculables en base B₂, DAG non uniformes avec partage, sorties et constantes gratuites. Vᵣ=|Eᵣ(n)|, t=[x₁x₂x₃]F, Dᵣ est la somme de (−1)^t dans la boule. Budgets exacts du calendrier. Le biais signé est normalisé par le cardinal de la boule entière.

Les cinq tables binaires essentielles à signe de sortie près et le choix de deux fils distincts majorent le nombre de fonctions de petite taille. Les dénominateurs sont minorés à 52 par les couplages et à 80 par un dictionnaire de 16 tables et 2 048 adresses.

Version 1 · Direction-PNE · `depot:CYC-0022/experience` · [volumes_biais_cubique.py](../../laboratoire/07_EXPERIMENTS/volumes_biais_cubique.py) · [CYC-0022-volumes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-volumes.txt) · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/audit`

## C-236

Fonctions distinctes calculables en base B₂, DAG non uniformes avec partage, sorties et constantes gratuites. Vᵣ=|Eᵣ(n)|, t=[x₁x₂x₃]F, Dᵣ est la somme de (−1)^t dans la boule. Q et e₃ portent sur les variables indiquées, le tirage de référence est uniforme sur les fonctions distinctes. Les signatures sont calculées dans la dimension ambiante.

Les sept coefficients de degré ≤2 sur les trois pivots donnent tous les 128 octets d’une parité. Le cubique sur les trois pivots coûte au plus trois portes pour obtenir l’autre parité, dans les budgets 89 et 6 805. Le terme x₁x₂x₄ distingue les deux familles dans H.

Version 1 · Direction-PNE · `depot:CYC-0022/experience` · [volumes_biais_cubique.py](../../laboratoire/07_EXPERIMENTS/volumes_biais_cubique.py) · [CYC-0022-volumes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-volumes.txt) · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/audit`

## C-237

Fonctions distinctes calculables en base B₂, DAG non uniformes avec partage, sorties et constantes gratuites. Vᵣ=|Eᵣ(n)|, t=[x₁x₂x₃]F, Dᵣ est la somme de (−1)^t dans la boule. k=⌊(n−2)/2⌋. Proposition pour des lois restreintes. X=2ᵏ Pr[Y(F)=Y(G)]−1 pour deux tirages indépendants avec remise.

Dans H=Q∪(e₃+Q), tous les bits cubiques projetés coïncident. La loi du profil donne 1/2 au mot nul et 1/2 au mot tout-un. Chaque marginale est équilibrée et X=2^(k−1)−1.

Version 1 · Direction-PNE · `depot:CYC-0022/critique` · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/demonstration` · `depot:CYC-0022/audit`

## C-238

Fonctions distinctes calculées par des DAG non uniformes, portes B₂, constantes gratuites, profondeur et partage libres. s est la taille minimale, T ajoute x₁x₂x₃, t est son coefficient. P_b compte les extrémités intérieures de bit b aux tailles (M,M+1), Δ₀₁=P₀−P₁, V_M=|E_M(n)|. Le seuil réserve un sixième de la cible globale au passage adjacent. Les cinq autres passages à la même longueur restent indépendamment à traiter en tenant compte des signes.

Les neuf familles de A atteignent le vrai rayon et sont de masse relative O(1/n²). La somme signée résiduelle sur les graphes des deux couches exactes reste sans contrôle au seuil requis.

Version 2 · Direction-PNE · `depot:CYC-0027/demonstration` · `depot:CYC-0027/experience` · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/formalisation` · `depot:CYC-0027/audit`

Affirmation d’origine · [C-208](#c-208), version 2.

## C-239

Fonctions distinctes calculées par des DAG non uniformes, portes B₂, constantes gratuites, profondeur et partage libres. s est la taille minimale, T ajoute x₁x₂x₃, t est son coefficient. P_b compte les extrémités intérieures de bit b aux tailles (M,M+1), Δ₀₁=P₀−P₁, V_M=|E_M(n)|. z parcourt uniformément les n−3 entrées que le monôme ne lit pas.

Translations des entrées cachées sur deux couches exactes stables. La moyenne sur les huit mintermes précise l’identité sans remplacer les signes par leurs valeurs absolues.

Version 2 · Direction-PNE · `depot:CYC-0027/demonstration` · `depot:CYC-0027/experience` · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/formalisation` · `depot:CYC-0027/audit`

## C-240

Fonctions distinctes calculées par des DAG non uniformes, portes B₂, constantes gratuites, profondeur et partage libres. s est la taille minimale, T ajoute x₁x₂x₃, t est son coefficient. P_b compte les extrémités intérieures de bit b aux tailles (M,M+1), Δ₀₁=P₀−P₁, V_M=|E_M(n)|. Boule entière au petit contrôle des tailles. Le nombre de fonctions de coût au plus cinq vaut 37 808.

Énumération exacte des fils disponibles dans un même DAG par tables normalisées et contrôle des deux totaux par une seconde exploration des états. Le bit est la parité de l’octet bas.

Version 1 · Direction-PNE · [orientations_tailles_adjacentes.py](../../laboratoire/07_EXPERIMENTS/orientations_tailles_adjacentes.py) · [CYC-0027-orientations.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-orientations.txt) · [2026-11-28-orientations-49-50.md](../../fiches/2026-11-28-orientations-49-50.md)

## C-241

Fonctions distinctes calculées par des DAG non uniformes, portes B₂, constantes gratuites, profondeur et partage libres. s est la taille minimale, T ajoute x₁x₂x₃, t est son coefficient. P_b compte les extrémités intérieures de bit b aux tailles (M,M+1), Δ₀₁=P₀−P₁, V_M=|E_M(n)|. Blocs non vides, h≥0, partition vide autorisée pour h=0.

Le circuit de prolongement ajoute h portes. Les restrictions successives à 1 ou à 0 selon le bloc économisent chacune une porte et conservent le noyau non littéral.

Version 2 · Direction-PNE · [2026-11-28-orientations-49-50.md](../../fiches/2026-11-28-orientations-49-50.md) · `depot:CYC-0027/demonstration` · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/formalisation` · `depot:CYC-0027/audit`

## C-242

Fonctions distinctes calculées par des DAG non uniformes, portes B₂, constantes gratuites, profondeur et partage libres. s est la taille minimale, T ajoute x₁x₂x₃, t est son coefficient. P_b compte les extrémités intérieures de bit b aux tailles (M,M+1), Δ₀₁=P₀−P₁, V_M=|E_M(n)|. Toutes les fonctions de la forme indiquée sont admises, tout noyau booléen de quatre entrées. Le dénominateur est la boule entière.

Les noyaux sont comptés sous l’orientation intérieure, le prolongement est injectif. Le décompte de Bell et le minorant 49!/2 pour V₄₉ bornent son solde positif. L’audit distingue cet ensemble des autres familles.

Version 2 · Direction-PNE · [2026-11-28-orientations-49-50.md](../../fiches/2026-11-28-orientations-49-50.md) · `depot:CYC-0027/demonstration` · `depot:CYC-0027/experience` · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/formalisation` · `depot:CYC-0027/audit`

## C-243

Fonctions distinctes calculées par des DAG non uniformes, portes B₂, constantes gratuites, profondeur et partage libres. s est la taille minimale, T ajoute x₁x₂x₃, t est son coefficient. P_b compte les extrémités intérieures de bit b aux tailles (M,M+1), Δ₀₁=P₀−P₁, V_M=|E_M(n)|. Assertion sur la loi renormalisée parmi les paires adjacentes de cette sous-famille. La conjecture du cycle utilise un autre dénominateur et des longueurs arbitrairement grandes.

Le solde conditionnel vaut 1 312/4 480=41/140, supérieur au seuil 1/(24√23) au point exact du calendrier n=49.

Version 1 · Direction-PNE · [2026-11-28-orientations-49-50.md](../../fiches/2026-11-28-orientations-49-50.md) · [orientations_tailles_adjacentes.py](../../laboratoire/07_EXPERIMENTS/orientations_tailles_adjacentes.py) · [CYC-0027-orientations.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-orientations.txt)

## C-244

A et B sont des 2-CNF incompatibles ensemble, gardées par deux noms frais distincts. Le pont ternaire rend la paire éligible.

Les restrictions de A et B subsistent dans le résidu de largeur au plus deux après toute propagation sans conflit. Les essais distinguent la contradiction unitaire et celle des composantes fortement connexes.

Version 1 · direction-pnp · `depot:CYC-0028/demonstration` · `depot:CYC-0028/audit` · [sonde.py](../../laboratoire/07_EXPERIMENTS/CYC-0028/sonde.py) · [structure.json](../../laboratoire/07_EXPERIMENTS/CYC-0028/structure.json) · `depot:CYC-0028/formalisation`

## C-245

Base historique à 1 592 clauses. Alphabet frais commun arbitraire, satisfaisabilité séparée et incompatibilité conjointe, plus une seule jonction p ∨ q ∨ h avec h dans H. Ordre arbitraire et bijections signées.

Le produit des modèles exclut les autres réductions du pont. Toutes les lignes touchent H en zéro ou deux noms. Les deux couches de cycles impairs et l’indicatrice séparent les 25 coordonnées de toute variable extérieure. Le certificat satisfait chaque ancienne occurrence touchée et le pont.

Version 1 · direction-pnp · `depot:CYC-0028/demonstration` · `depot:CYC-0028/audit` · [structure.json](../../laboratoire/07_EXPERIMENTS/CYC-0028/structure.json) · [campagne.json](../../laboratoire/07_EXPERIMENTS/CYC-0028/campagne.json)

## C-246

Trois fichiers historiques en présentation canonique et deux permutations signées complètes. Les occurrences brutes et les tables sur les quatre ports sont vérifiées après le calcul.

Le prédécesseur de 1 596 occurrences est reconstruit par retrait de l’occurrence 301. Sous les renommages, indices et témoins transportés restent valides. Le bloc admet 12 mots et l’entier 4 avant et après retrait.

Version 1 · direction-pnp · `depot:CYC-0028/demonstration` · `depot:CYC-0028/audit` · [campagne.py](../../laboratoire/07_EXPERIMENTS/CYC-0028/campagne.py) · [campagne.json](../../laboratoire/07_EXPERIMENTS/CYC-0028/campagne.json)

## C-247

Tore historique, extension fraîche avec une jonction impliquée à un auxiliaire, sonde de CYC-0028 au point fixe.

Deux contraintes de parité imposent des valeurs de sortie contradictoires, alors que le résidu binaire sous les deux gardes fausses est satisfaisable. L’occurrence de jonction subsiste avec un seul nom de H.

Version 1 · direction-pnp · `depot:CYC-0028/demonstration` · `depot:CYC-0028/audit` · [tore-1605.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0028/tore-1605.cnf) · [adverse.json](../../laboratoire/07_EXPERIMENTS/CYC-0028/adverse.json) · `depot:CYC-0028/critique`

## C-248

Fonctions distinctes sur n≥4 entrées, DAG en base B₂, partage et constantes gratuits. T ajoute le monôme x₁x₂x₃. S est la population de tailles minimales (M,M+1). Δ=P₀−P₁ y compte le signe donné par le coefficient cubique de l’extrémité intérieure. V_M est le cardinal de la boule entière. s(H)=M−2 sur les n−3 entrées libres. Le complément est pris dans S.

Trois paires de pivots et trois schémas, coûts certifiés par restrictions. Un code injectif à deux marqueurs ordonnés récupérables dans la forme normale place n(n−1)L fonctions dans la boule.

Version 1 · Direction-PNE · `depot:CYC-0027/demonstration` · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/formalisation` · `depot:CYC-0027/audit`

## C-249

Fonctions distinctes sur n≥4 entrées, DAG en base B₂, partage et constantes gratuits. T ajoute le monôme x₁x₂x₃. S est la population de tailles minimales (M,M+1). Δ=P₀−P₁ y compte le signe donné par le coefficient cubique de l’extrémité intérieure. V_M est le cardinal de la boule entière. Calendrier M=⌊2^(βn)/(cn)⌋−n−1. Aucun effectif exact de cette couche aux repères n’est donné.

Une table hors budget sur m=⌊(n−3)/2⌋ bits existe par comptage. Retourner ses valeurs une par une donne un coût proche du seuil, puis adjoindre des XOR frais remplit exactement le déficit. Les comparaisons de descriptions aux deux repères sont vérifiées par entiers.

Version 1 · Direction-PNE · `depot:CYC-0027/demonstration` · `depot:CYC-0027/experience` · [classes_passage_adjacent.py](../../laboratoire/07_EXPERIMENTS/classes_passage_adjacent.py) · [CYC-0027-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt) · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/formalisation` · `depot:CYC-0027/audit`

## C-250

Fonctions distinctes sur n≥4 entrées, DAG en base B₂, partage et constantes gratuits. T ajoute le monôme x₁x₂x₃. S est la population de tailles minimales (M,M+1). Δ=P₀−P₁ y compte le signe donné par le coefficient cubique de l’extrémité intérieure. V_M est le cardinal de la boule entière. À n=49, M=49, les effectifs par signe sont 92 et 276. Ces formules ne visent plus M(n) aux grandes longueurs des couples fixés.

Calcul des deux noyaux et de leurs restrictions, absorption des polarités, prolongement XOR et distinction par le coefficient quartique et la dérivée sur la variable cachée.

Version 1 · Direction-PNE · `depot:CYC-0027/demonstration` · `depot:CYC-0027/experience` · [classes_passage_adjacent.py](../../laboratoire/07_EXPERIMENTS/classes_passage_adjacent.py) · [CYC-0027-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt) · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/audit`

## C-251

Fonctions distinctes sur n≥4 entrées, DAG en base B₂, partage et constantes gratuits. T ajoute le monôme x₁x₂x₃. S est la population de tailles minimales (M,M+1). Δ=P₀−P₁ y compte le signe donné par le coefficient cubique de l’extrémité intérieure. V_M est le cardinal de la boule entière. B₄₅ est le nombre de partitions des 45 dernières entrées, L est l’effectif de la couche 47 sur 46 entrées.

A omet un pivot et sa restriction aux quatre premières entrées coûte au plus deux. B et C ont seize noyaux à j=4 déjà inclus dans l’ouverture, huit par signe. Les 720 membres supplémentaires se compensent.

Version 1 · Direction-PNE · [2026-11-28-orientations-49-50.md](../../fiches/2026-11-28-orientations-49-50.md) · `depot:CYC-0027/demonstration` · `depot:CYC-0027/experience` · [classes_passage_adjacent.py](../../laboratoire/07_EXPERIMENTS/classes_passage_adjacent.py) · [CYC-0027-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt) · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/audit`

## C-252

Fonctions distinctes sur n≥4 entrées, DAG en base B₂, partage et constantes gratuits. T ajoute le monôme x₁x₂x₃. S est la population de tailles minimales (M,M+1). Δ=P₀−P₁ y compte le signe donné par le coefficient cubique de l’extrémité intérieure. V_M est le cardinal de la boule entière. R(x,z)=F(x,z)⊕F(x,0) avec trois pivots x. A_R et B_R sont les octets de coûts M et M+1. C_R additionne selon leur signe les degrés des octets de A_R vers B_R dans le cube des huit bits. ρ_R est la moyenne des signes des parités des octets R(·,z).

Une moyenne sur les translations des pivots parcourt les huit mintermes. La translation des autres entrées moyenne la face. Dans une classe le facteur de cette seconde moyenne est commun aux arêtes à la parité de leur sommet intérieur près. Le nombre total d’arêtes est au plus 8V_M.

Version 1 · Direction-PNE · `depot:CYC-0027/demonstration` · `depot:CYC-0027/experience` · [classes_passage_adjacent.py](../../laboratoire/07_EXPERIMENTS/classes_passage_adjacent.py) · [CYC-0027-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt) · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/formalisation` · `depot:CYC-0027/audit`

## C-253

Fonctions distinctes sur n≥4 entrées, DAG en base B₂, partage et constantes gratuits. T ajoute le monôme x₁x₂x₃. S est la population de tailles minimales (M,M+1). Δ=P₀−P₁ y compte le signe donné par le coefficient cubique de l’extrémité intérieure. V_M est le cardinal de la boule entière. La boule entière contient 13 624 fonctions. Au contrôle τ=1/48, la part de faible corrélation est nulle et le résidu donne tout le solde.

Comptage en distinguant les deux minima des fonctions, contrôle direct par minterme et par face, puis vérification par classe. Il en résulte 8Δ=10 496. L’auditeur retrouve aussi Δ=82 et 340 aux rayons 2 et 3 et C_R=168 au rayon quatre pour la classe (00,03).

Version 1 · Direction-PNE · `depot:CYC-0027/demonstration` · `depot:CYC-0027/experience` · [classes_passage_adjacent.py](../../laboratoire/07_EXPERIMENTS/classes_passage_adjacent.py) · [CYC-0027-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt) · `depot:CYC-0027/audit`

## C-254

Fonctions distinctes sur n≥4 entrées, DAG en base B₂, partage et constantes gratuits. T ajoute le monôme x₁x₂x₃. S est la population de tailles minimales (M,M+1). Δ=P₀−P₁ y compte le signe donné par le coefficient cubique de l’extrémité intérieure. V_M est le cardinal de la boule entière. Extension universelle à des rayons et longueurs pouvant être hors calendrier.

À n=M=4 on a k=1 et Δ/V₄=164/1703>1/24. Le calcul direct et la somme par classes donnent exactement le même excès.

Version 1 · Direction-PNE · `depot:CYC-0027/demonstration` · `depot:CYC-0027/experience` · [classes_passage_adjacent.py](../../laboratoire/07_EXPERIMENTS/classes_passage_adjacent.py) · [CYC-0027-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt) · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/audit`

## C-255

Fonctions distinctes sur n≥4 entrées, DAG en base B₂, partage et constantes gratuits. T ajoute le monôme x₁x₂x₃. S est la population de tailles minimales (M,M+1). Δ=P₀−P₁ y compte le signe donné par le coefficient cubique de l’extrémité intérieure. V_M est le cardinal de la boule entière. n≥4, M≥2. Le minterme fait partie de l’étiquette de chaque arête. m(F) compte tous les couples (triple,minterme) survivants issus de F. Les appariements peuvent être choisis séparément.

Les permutations des entrées transportent les deux tailles exactes et les classes. Le nombre d’arêtes laissées par une annulation maximale vaut J à chaque triple. Le décompte par source donne l’égalité. Une borne par source q/(6√k) suffirait pour J/(8V_M)≤1/(48√k) et reste à établir.

Version 1 · Direction-PNE · [CYC-0027.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0027.md) · `depot:CYC-0027/audit`

## C-256

CNF explicite de largeur au plus trois après normalisation. Les noms et clauses sont permutables, les deux clauses de chaque fenêtre ont leurs signes uniformes. Un échec de reconnaissance porte seulement sur la famille.

La suppression d'un candidat parmi quatre suffit à borner la reconnaissance à 4^q poly(L) où 2q ≤ t. Sur le premier cercle vérifié, les deux premiers et derniers bits et le masque des clauses déjà satisfaites donnent des transitions exhaustives. Les coûts s'additionnent.

Version 1 · Direction CYC-0029 · `depot:CYC-0029/demonstration` · `depot:CYC-0029/audit` · [cercle.py](../../laboratoire/07_EXPERIMENTS/CYC-0029/cercle.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0029/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0029/mesures.json) · [2026-11-28-cercle-cache-et-regles-transversales.md](../../fiches/2026-11-28-cercle-cache-et-regles-transversales.md)

Preuve autonome CYC-0029, critique et audit locaux. Comparaison aux classes à petite porte dérobée de Gaspers et Szeider, <https://arxiv.org/abs/1204.6233>

## C-257

Réduction depuis 3-SAT sur trois variables distinctes par clause. La construction prend deux positions par variable source et place chaque clause sur les premières positions.

Tous les trios du cercle contiennent une paire entière. Des compagnons opposés étendent donc librement toute affectation des ports. Tout modèle produit un modèle des clauses sources par restriction. La grandeur préservée est la décision.

Version 1 · Direction CYC-0029 · `depot:CYC-0029/demonstration` · `depot:CYC-0029/audit` · [cercle.py](../../laboratoire/07_EXPERIMENTS/CYC-0029/cercle.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0029/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0029/mesures.json) · [2026-11-28-cercle-cache-et-regles-transversales.md](../../fiches/2026-11-28-cercle-cache-et-regles-transversales.md)

Réduction autonome CYC-0029 et problème source dans C. Tovey (1984), A simplified NP-complete satisfiability problem, <https://doi.org/10.1016/0166-218X(84)90081-7>

## C-258

Version qui conserve jusqu'à la fermeture un bit par clause supplémentaire. Le sens porte sur ce prototype.

Les t clauses à trois ports disjoints autorisent indépendamment chaque choix satisfait ou en attente jusqu'au contrôle final. La dernière couche contient au moins 2^t masques alors que toutes les formules de la famille ont un modèle explicite.

Version 1 · Direction CYC-0029 · `depot:CYC-0029/demonstration` · `depot:CYC-0029/audit` · [cercle.py](../../laboratoire/07_EXPERIMENTS/CYC-0029/cercle.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0029/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0029/mesures.json) · [2026-11-28-cercle-cache-et-regles-transversales.md](../../fiches/2026-11-28-cercle-cache-et-regles-transversales.md)

## C-259

n≥3, p premier impair, d=4n−2≤p²−1. Les deux données initiales portent les deux pas de base. Fichier entier brut ou masqué par zone, A,B séparément satisfaisables et conjointement incompatibles, un pont à H.

La clique et la propagation des portes remplacent l’inventaire fini des ancres. Les pas des deux premières entrées survivent et engendrent le plan. Le témoin relit exactement dp²+1 occurrences.

Version 1 · direction-pnp · `depot:CYC-0030/demonstration` · `depot:CYC-0030/audit` · [croissance.py](../../laboratoire/07_EXPERIMENTS/CYC-0030/croissance.py) · [ancres.json](../../laboratoire/07_EXPERIMENTS/CYC-0030/ancres.json)

## C-260

Même famille, pas distincts non nuls incluant les deux directions de base sans ancre imposée.

Les équations sur chaque orbite impaire imposent une égalité de coordonnées, et l’indicatrice de chaque classe la distingue des autres. Une droite contient exactement p−1 pas non nuls.

Version 1 · direction-pnp · `depot:CYC-0030/demonstration` · `depot:CYC-0030/audit` · [seuil-directions.md](../../laboratoire/01_PROBLEM/cycle-0030/seuil-directions.md) · [directions.json](../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.json)

## C-261

Fichier entier, projection et autarcie préservées, pas distincts incluant les deux vecteurs de base, sonde et matrice minimales de CYC-0028.

Aux côtés 11 et 13, seules les couches horizontales restent dans la vue. Les droites candidates échouent au contrôle signé des occurrences brutes.

Version 1 · direction-pnp · `depot:CYC-0030/demonstration` · `depot:CYC-0030/audit` · [directions.py](../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.py) · [directions.json](../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.json) · [tore-11x11-pas-paralleles.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0030/tore-11x11-pas-paralleles.cnf)

## C-262

Les couches, leur signe, le masque par zone et le pont obéissent à la construction. Les autres clauses gardées portent seulement sur les noms frais.

Les couches forcées et non forcées restent toutes entières. Le pont se réduit à la paire des gardes. Les deux pas de base suffisent pour reconstituer une seule classe H et le certificat brut la valide.

Version 1 · direction-pnp · `depot:CYC-0030/demonstration` · `depot:CYC-0030/audit` · [directions.py](../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.py) · [directions.json](../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.json) · `depot:CYC-0030/critique`

## C-263

Ensemble de la famille des tores augmentés, g=|A|+|B| en occurrences et K=d+p²+1. Les valeurs limites sont réalisables le long de suites où n, p et chacun des systèmes gardés croissent.

Les deux dénominateurs valent dp²+9n−8+K(K−1)/2+g+1 et dp²+21n−17+K²+g+1. Avec 2p clauses gardées par système, n=(p²−1)/4 approche les suprema, et n=p donne une limite nulle.

Version 1 · direction-pnp · `depot:CYC-0030/demonstration` · `depot:CYC-0030/audit` · `depot:CYC-0030/experience` · [CYC-0030-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0030-reponse.md)

## C-264

Fonctions distinctes à n entrées en DAG B₂, constantes gratuites, partage et profondeur libres. V_M est le cardinal de la boule entière. Au rayon M(n) de C-238, q=binom(n,3), k=⌊(n−2)/2⌋, τ=1/(48√k). Pour chaque triple et classe haute, un appariement interne maximal laisse |C_R| arêtes et J en est la somme pour un triple. m(F) compte les étiquettes (triple,minterme) restantes de source F. Plafond ponctuel proposé comme condition suffisante après C-255.

Les mêmes sources produits forcent un nombre asymptotique d’incidences au moins (6/125+o(1))q à toute longueur assez grande, pour tout appariement.

Version 1 · Direction-PNE · [CYC-0031-plafond.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0031-plafond.md) · `depot:CYC-0031/demonstration` · `depot:CYC-0031/experience` · `depot:CYC-0031/critique` · `depot:CYC-0031/audit` · `depot:CYC-0027/audit`

## C-265

Fonctions distinctes à n entrées en DAG B₂, constantes gratuites, partage et profondeur libres. V_M est le cardinal de la boule entière. Au rayon M(n) de C-238, q=binom(n,3), k=⌊(n−2)/2⌋, τ=1/(48√k). Pour chaque triple et classe haute, un appariement interne maximal laisse |C_R| arêtes et J en est la somme pour un triple. m(F) compte les étiquettes (triple,minterme) restantes de source F. Le fond, les b≥2 contrôles et les d≥1 entrées fictives sont disjoints. Repères à 49 et 52 et tous couples à toute longueur assez grande.

Après restriction du fictif et des deux contrôles, un octet impair laisse K ou son complément de taille M−2. Les deux réalisations atteignent M+1. Le peuplement exact du fond vient du comptage et du remplissage par parité.

Version 1 · Direction-PNE · [CYC-0031-plafond.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0031-plafond.md) · `depot:CYC-0031/demonstration` · `depot:CYC-0031/experience` · `depot:CYC-0031/formalisation` · `depot:CYC-0031/audit`

## C-266

Fonctions distinctes à n entrées en DAG B₂, constantes gratuites, partage et profondeur libres. V_M est le cardinal de la boule entière. Au rayon M(n) de C-238, q=binom(n,3), k=⌊(n−2)/2⌋, τ=1/(48√k). Pour chaque triple et classe haute, un appariement interne maximal laisse |C_R| arêtes et J en est la somme pour un triple. m(F) compte les étiquettes (triple,minterme) restantes de source F. Indices, valeurs absorbantes et sortie forcée libres. Tous les choix de circuits partageant la même fonction comptent une seule fois.

Les restrictions économisent une porte par contrôle ; les portes réutilisées encodent un ordre récupérable sur les contrôles au budget exact. Les polarités et les contrôles supplémentaires dans le fond sont couverts.

Version 1 · Direction-PNE · `depot:CYC-0031/demonstration` · `depot:CYC-0031/critique` · [CYC-0031-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0031-reponse.md) · `depot:CYC-0031/formalisation` · `depot:CYC-0031/experience` · `depot:CYC-0031/audit`

## C-267

Fonctions distinctes à n entrées en DAG B₂, constantes gratuites, partage et profondeur libres. V_M est le cardinal de la boule entière. Au rayon M(n) de C-238, q=binom(n,3), k=⌊(n−2)/2⌋, τ=1/(48√k). Pour chaque triple et classe haute, un appariement interne maximal laisse |C_R| arêtes et J en est la somme pour un triple. m(F) compte les étiquettes (triple,minterme) restantes de source F. Même domaine que le codage. Pour J en moyenne sur les triples, le dénominateur est qV_M. Les bornes couvrent aussi tout sous-ensemble de K_p, notamment ses sources exceptionnelles.

Degré au plus huit par source et par triple, |ρ_R|≤1, puis borne de population. Distinction des contributions avant et après annulation des arêtes.

Version 1 · Direction-PNE · `depot:CYC-0031/demonstration` · `depot:CYC-0031/formalisation` · `depot:CYC-0031/audit`

## C-268

Fonctions distinctes à n entrées en DAG B₂, constantes gratuites, partage et profondeur libres. V_M est le cardinal de la boule entière. Au rayon M(n) de C-238, q=binom(n,3), k=⌊(n−2)/2⌋, τ=1/(48√k). Pour chaque triple et classe haute, un appariement interne maximal laisse |C_R| arêtes et J en est la somme pour un triple. m(F) compte les étiquettes (triple,minterme) restantes de source F. Pour tous paramètres fixes aux longueurs assez grandes. p_* est équivalent à 2^(1/4)n^(3/4)/6. Aux deux repères p_*=5 et les populations à vingt contrôles ont la borne plus forte 8/20!.

Comme d≤n, le nombre de contrôles est au moins p_*. La borne factorielle porte sur la population entière, indépendamment du choix des rôles des variables. Les autres manières de dépasser le plafond demeurent à étudier.

Version 1 · Direction-PNE · `depot:CYC-0031/demonstration` · `depot:CYC-0031/audit`

## C-269

Fonctions distinctes à n entrées en DAG B₂, constantes gratuites, partage et profondeur libres. V_M est le cardinal de la boule entière. Au rayon M(n) de C-238, q=binom(n,3), k=⌊(n−2)/2⌋, τ=1/(48√k). Pour chaque triple et classe haute, un appariement interne maximal laisse |C_R| arêtes et J en est la somme pour un triple. m(F) compte les étiquettes (triple,minterme) restantes de source F. n≥4, M≥n et 2≤p≤n−2. La positivité du solde observé utilise la stabilité de tout K_p par les translations.

Un contrôle extérieur activé rend la face constante. La moyenne sur les adresses et les translations extérieures peut être restreinte à K_p. Les huit degrés et l’injection factorielle donnent la borne supérieure.

Version 1 · Direction-PNE · `depot:CYC-0031/demonstration` · `depot:CYC-0031/critique` · `depot:CYC-0031/formalisation` · `depot:CYC-0031/audit`

## C-270

Fonctions distinctes à n entrées en DAG B₂, constantes gratuites, partage et profondeur libres. V_M est le cardinal de la boule entière. Au rayon M(n) de C-238, q=binom(n,3), k=⌊(n−2)/2⌋, τ=1/(48√k). Pour chaque triple et classe haute, un appariement interne maximal laisse |C_R| arêtes et J en est la somme pour un triple. m(F) compte les étiquettes (triple,minterme) restantes de source F. Tous les F∈E_M, avec m=0 sous la couche M. Le surplus hors K_p et le déficit disponible restent à comparer.

Séparation des deux signes dans le double comptage C-255. Le nombre de sources à p contrôles et le plafond absolu de huit adresses par triple bornent leur surplus.

Version 1 · Direction-PNE · `depot:CYC-0031/demonstration` · `depot:CYC-0031/formalisation` · `depot:CYC-0031/audit` · `depot:CYC-0027/audit`

## C-271

Fonctions distinctes à n entrées en DAG B₂, constantes gratuites, partage et profondeur libres. V_M est le cardinal de la boule entière. Au rayon M(n) de C-238, q=binom(n,3), k=⌊(n−2)/2⌋, τ=1/(48√k). Pour chaque triple et classe haute, un appariement interne maximal laisse |C_R| arêtes et J en est la somme pour un triple. m(F) compte les étiquettes (triple,minterme) restantes de source F. Même modèle avec sortie sur un fil primaire gratuitement et complément de fil primaire non gratuit.

Traduire x₁ en ¬x₁ transforme une projection gratuite en une négation de coût un. Les couches utilisées dans ce cycle restent stables.

Version 1 · Direction-PNE · `depot:CYC-0031/demonstration` · `depot:CYC-0031/critique` · [CYC-0031-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0031-reponse.md) · `depot:CYC-0031/formalisation` · `depot:CYC-0031/audit`

## C-272

États des lampes dans un ordre circulaire donné, n≥5, sans trio monochrome consécutif, et clauses signées sur trois lampes distinctes.

Une forêt sur les événements actifs borne inférieurement le nombre de modèles, tandis que chaque modèle contribue un au résidu quadratique. Les charges nécessaires se calculent par transfert sur le cercle et un score positif permet de reconstruire un modèle par conditionnements successifs.

Version 1 · Direction CYC-0032 · `depot:CYC-0032/demonstration` · `depot:CYC-0032/audit` · [recouvrements.py](../../laboratoire/07_EXPERIMENTS/CYC-0032/recouvrements.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0032/mesures.json) · [2026-11-28-cercle-et-trio-de-regles.md](../../fiches/2026-11-28-cercle-et-trio-de-regles.md)

D. Hunter (1976), DOI 10.2307/3212481 ; E. G. Kounias (1968), DOI 10.1214/aoms/1177698049 ; preuve autonome CYC-0032.

## C-273

États des lampes dans un ordre circulaire donné, n≥5, sans trio monochrome consécutif, et clauses signées sur trois lampes distinctes.

Les règles violées par un même réglage forment une clique. Leur nombre vaut au plus trois sous l’hypothèse, et la contribution alternée jusqu’aux trios vaut exactement l’indicatrice d’un modèle. Sur les jumeaux à huit règles, une seule requête triple départage zéro et un.

Version 1 · Direction CYC-0032 · `depot:CYC-0032/demonstration` · `depot:CYC-0032/audit` · [recouvrements.py](../../laboratoire/07_EXPERIMENTS/CYC-0032/recouvrements.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0032/mesures.json) · [2026-11-28-cercle-et-trio-de-regles.md](../../fiches/2026-11-28-cercle-et-trio-de-regles.md)

Inclusion-exclusion finie ; preuve ponctuelle, contrôle du périmètre et programme CYC-0032.

## C-274

États des lampes dans un ordre circulaire donné, n≥5, sans trio monochrome consécutif, et clauses signées sur trois lampes distinctes.

Les deux témoins à huit clauses ont la même matrice entière et le même univers de 20 états, mais un seul a un modèle.

Version 1 · Direction CYC-0032 · `depot:CYC-0032/demonstration` · `depot:CYC-0032/audit` · [recouvrements.py](../../laboratoire/07_EXPERIMENTS/CYC-0032/recouvrements.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0032/mesures.json) · [2026-11-28-cercle-et-trio-de-regles.md](../../fiches/2026-11-28-cercle-et-trio-de-regles.md)

## C-275

Rejeu fini sur les archives du générateur et des directions adverses, plus l’ajout à l’original et sous permutation signée. Une seule passe, vérification sur le fichier brut.

Le nom 11 passe de (11,10) à (12,10). Le certificat de H passe de 1 211 à 1 212 indices. L’union des retraits avec quatre ports protégés passe de 1 219 à 1 220.

Version 1 · direction-pnp · `depot:CYC-0033/audit` · [reference_tore.md](../../laboratoire/07_EXPERIMENTS/CYC-0033/reference_tore.md) · [reference_tore.py](../../laboratoire/07_EXPERIMENTS/CYC-0033/reference_tore.py) · [reference_tore.json](../../laboratoire/07_EXPERIMENTS/CYC-0033/reference_tore.json)

## C-276

Tore à 121 noms cachés et 9 884 occurrences, suivies d’une binaire impliquée. La conclusion testée concerne la découverte, au-delà de la famille gardée d’origine.

Le support ajouté {4,11} est la seule différence entre les vues. La coordonnée 4 est déjà nulle et les 121 coordonnées de H, égales, s’annulent toutes. H fourni certifie toujours les 1 212 occurrences touchées.

Version 1 · direction-pnp · `depot:CYC-0033/audit` · [tore-9885.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0033/tore-9885.cnf) · [reference_tore.json](../../laboratoire/07_EXPERIMENTS/CYC-0033/reference_tore.json) · [CYC-0033-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0033-reponse.md)

## C-277

n≥3, k≥3 impair. Chaque couple est relié par deux binaires d’égalité et le cycle des k gardes est attaché à x₁. Le retrait est effectué avant les mots, sous renommage signé arbitraire.

Les scores séparent les paires d’égaux. Le noyau impose au contraire une coordonnée commune et propre aux 2k noms. Leur indicatrice isole la classe et une affectation constante certifie les 3k indices bruts.

Version 1 · direction-pnp · `depot:CYC-0033/audit` · `depot:CYC-0033/demonstration` · `depot:CYC-0033/formalisation` · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0033/oracle.json)

## C-278

Même DIMACS, mot et politique de bord. Substitution brute et graphe d’implications résiduel sans déduplication ni cache d’une requête à la suivante. Le résultat demandé est un bit.

Les quatre clauses XOR donnent deux binaires par bit après substitution. Chaque égalité en ajoute deux et chaque garde en ajoute une si son port est faux. Deux implications par binaire sont lues dans chacun des deux parcours.

Version 1 · direction-pnp · `depot:CYC-0033/audit` · `depot:CYC-0033/demonstration` · [decision.py](../../laboratoire/07_EXPERIMENTS/CYC-0033/decision.py) · [comparaison.json](../../laboratoire/07_EXPERIMENTS/CYC-0033/comparaison.json)

## C-279

RAM indexée pour la borne combinatoire, préparation partagée entre mots, même solveur final. La mesure CPU est spécifique à la machine et inclut lecture et préparation.

O((n+k)³+Qn) pour la voie structurelle contre au moins Ω(Q(n+k)) pour les autres. Les 4 096 mots totalisent 393 216 visites contre 12 230 656 et 2 048 OUI sur chaque voie. Le temps CPU médian du lot a été de 1,708 s contre 5,074 s et 5,168 s.

Version 1 · direction-pnp · `depot:CYC-0033/audit` · `depot:CYC-0033/demonstration` · [amortissement.py](../../laboratoire/07_EXPERIMENTS/CYC-0033/amortissement.py) · [amortissement.json](../../laboratoire/07_EXPERIMENTS/CYC-0033/amortissement.json) · [cycle-12.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0033/cycle-12.cnf)

## C-280

Cercle d’ordre explicite, n≥5, avec clauses signées de taille trois sur trois lampes distinctes.

L’intersection d’une paire commune H et la fixation W qui évite toutes les violations du groupe donnent le facteur 1−1_H+1_W. Le produit et la fusion par fixations restent exacts. Le pire cas sur les triplets disjoints impose 2^t clés à la procédure de repli.

Version 1 · Direction CYC-0035 · `depot:CYC-0035/demonstration` · `depot:CYC-0035/audit` · [groupes.py](../../laboratoire/07_EXPERIMENTS/CYC-0035/groupes.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0035/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0035/mesures.json) · [2026-11-28-quatre-regles-et-deux-lampes-communes.md](../../fiches/2026-11-28-quatre-regles-et-deux-lampes-communes.md)

Preuve mathématique point par point et recherche bornée complète de CYC-0035, §§ 1–4.

## C-281

Cercle d’ordre explicite, n≥5, avec clauses signées de taille trois sur trois lampes distinctes.

Nombre de supports distincts et cohérence des signes certifient la présence de chaque triple. Toute violation est équivalente à au moins trois lampes cibles. Sur huit ports, le bloc complet donne 205 modèles ; retirer une clause porte le total à 209, même lorsqu’une copie d’une autre remplace la ligne manquante.

Version 1 · Direction CYC-0035 · `depot:CYC-0035/demonstration` · `depot:CYC-0035/audit` · [groupes.py](../../laboratoire/07_EXPERIMENTS/CYC-0035/groupes.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0035/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0035/mesures.json) · [2026-11-28-quatre-regles-et-deux-lampes-communes.md](../../fiches/2026-11-28-quatre-regles-et-deux-lampes-communes.md)

Carsten Sinz, Towards an Optimal CNF Encoding of Boolean Cardinality Constraints (CP 2005) pour la contrainte de cardinalité ; correspondance avec le transfert circulaire et vérification CYC-0035.

## C-282

Cercle d’ordre explicite, n≥5, avec clauses signées de taille trois sur trois lampes distinctes.

Les quatre triples ont un témoin dans Ω, tandis que les quatre fixations imposent ensemble des valeurs opposées à la lampe 3.

Version 1 · Direction CYC-0035 · `depot:CYC-0035/demonstration` · `depot:CYC-0035/audit` · [groupes.py](../../laboratoire/07_EXPERIMENTS/CYC-0035/groupes.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0035/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0035/mesures.json) · [2026-11-28-quatre-regles-et-deux-lampes-communes.md](../../fiches/2026-11-28-quatre-regles-et-deux-lampes-communes.md)

## C-283

DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. n≥4, M≥n, 2≤p≤n−2. Par minterme 111, avant appariement.

Le degré et les deux couches sont stables par translation ; moyens indépendants sur les huit adresses et les origines extérieures.

Version 1 · Direction-PNE · `depot:CYC-0034/demonstration` · `depot:CYC-0034/formalisation` · `depot:CYC-0034/audit` · `depot:CYC-0027/audit`

## C-284

DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. Boule V₄=13624, couche S₄ de 10624 sources avec K₂ vide. Hors calendrier. Diviser chaque numérateur par V₄.

Recomptage des DAG avec partage, rayons 4 et 5. Compatibilité avec les quatre triples et chacune des huit adresses. Les deux contributions demandées survivent au filtre zéro contrôle.

Version 1 · Direction-PNE · [CYC-0034-reperes.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-reperes.md) · `depot:CYC-0034/experience` · [solde_complement_degres.py](../../laboratoire/07_EXPERIMENTS/solde_complement_degres.py) · [CYC-0034-degres.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-degres.txt) · `depot:CYC-0034/audit`

## C-285

DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. Toute longueur et tout rayon, y compris hors calendrier.

Au degré 1 le solde normalisé est −72/13624 pour n=M=4. Le degré 5 à la même longueur donne +480/13624.

Version 1 · Direction-PNE · [CYC-0034-reperes.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-reperes.md) · `depot:CYC-0034/experience` · [CYC-0034-degres.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-degres.txt) · `depot:CYC-0034/demonstration` · `depot:CYC-0034/audit`

## C-286

DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. Le plafond est ici imposé à toutes les sources dépourvues de contrôle.

Une même source F=P⊕uv viole la borne indépendamment du choix des appariements. Sur un ancien triple, les corrections impaires sont encore de coût au moins M+1 et deux adresses atteignent exactement M+1.

Version 1 · Direction-PNE · [CYC-0034-greffe.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0034-greffe.md) · `depot:CYC-0034/demonstration` · `depot:CYC-0034/experience` · [solde_complement_degres.py](../../laboratoire/07_EXPERIMENTS/solde_complement_degres.py) · [CYC-0034-degres.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-degres.txt) · `depot:CYC-0034/critique` · `depot:CYC-0034/audit`

## C-287

DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. Les bornes sur les corrections concernent l’ancien triple. Les paramètres donnent aussi deux repères numériques explicites.

Deux restrictions successives économisent deux portes ; ET puis XOR réalisent la greffe. Les bornes normalisées sur les descriptions à 9 puis 10 variables ont 270 et 1001 bits, assurant le peuplement des fonds de coûts 27 et 82.

Version 1 · Direction-PNE · [CYC-0034-greffe.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0034-greffe.md) · `depot:CYC-0034/demonstration` · `depot:CYC-0034/formalisation` · `depot:CYC-0034/experience` · [CYC-0034-degres.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-degres.txt) · `depot:CYC-0034/audit`

## C-288

DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. n≥4, M≥n, 2≤p≤n−2. U est une union de fonctions distinctes, sans contrôle direct, et A peut représenter des composantes XOR arbitraires.

Fixer p−1 contrôles, puis substituer une chaîne ET/OU au pivot partagé. L’image a taille exacte M. Les sections sur P récupèrent F et l’ordre à la dernière paire près ; payer au plus binom(n,p) pour P par image.

Version 1 · Direction-PNE · `depot:CYC-0034/confrontation` · `depot:CYC-0034/demonstration` · `depot:CYC-0034/formalisation` · `depot:CYC-0034/critique` · [CYC-0034-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0034-reponse.md) · `depot:CYC-0034/experience` · `depot:CYC-0034/audit`

## C-289

DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. Même domaine que le codage au rayon M. Contrôle également par degré en conservant la masse défavorable et le facteur j/8.

Un triple rencontrant les p contrôles laisse w≥1−ε. Le choix uniforme du support admissible par source respecte les permutations de coordonnées ; le poids des présentations évitant I se majore en tenant compte de j≤8.

Version 1 · Direction-PNE · `depot:CYC-0034/demonstration` · `depot:CYC-0034/formalisation` · `depot:CYC-0034/critique` · `depot:CYC-0034/audit`

## C-290

DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. Triple fixé, classe de 256 octets, 128 places par parité. Remettre dans l’ordre après multiplication par ρ_O et normaliser par 8V_M.

L’inégalité de réarrangement assigne aux places paires les plus grandes valeurs ou les plus petites. La somme des couches de seuil donne K_O. Au petit contrôle, avec 192 octets signés par classe, le numérateur est dans [3312,12544] pour une valeur exacte de 10496.

Version 1 · Direction-PNE · `depot:CYC-0034/demonstration` · `depot:CYC-0034/formalisation` · `depot:CYC-0034/experience` · [CYC-0034-degres.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-degres.txt) · `depot:CYC-0034/critique` · `depot:CYC-0034/audit`

## C-291

DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. Au rayon prescrit pour chaque couple c≥1, 0<β≤1/4 fixé, M≥n. Les classes satisfaisant le test faible coûtent globalement au plus η|R|/V_M. p=20 aux repères, p=⌊n/5⌋ finalement.

Sommer les marges de chaque classe faible, puis ajouter les bornes de U et la contribution positive ou nulle de K_p. Z demeure inconnue aux repères et sur les suites visées. Le critère ne chiffre pas une mesure qui n’a pas été prise.

Version 1 · Direction-PNE · `depot:CYC-0034/demonstration` · `depot:CYC-0034/formalisation` · `depot:CYC-0034/experience` · [CYC-0034-degres.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-degres.txt) · `depot:CYC-0034/critique` · [CYC-0034-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0034-reponse.md) · `depot:CYC-0034/audit` · `depot:CYC-0031/audit`

## C-292

Fichier canonique de CYC-0033 et présentation signée mélangée, avec preuve du repérage pour le générateur non attaché.

Les binaires recouvrent exactement les 578 privés. L’oracle a comparé les indices et relu chaque occurrence sous le témoin.

Version 1 · direction-pnp · `depot:CYC-0036/audit` · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0036/oracle.json) · `depot:CYC-0036/demonstration`

## C-293

n≥3 et k≥3 impair, sous permutations signées et réordonnancement du bord. Substitution dans tout contexte sans privé éliminé.

Le bord est déduit des occurrences incidentes aux privés binaires. Chaque tranche équilibrée se projette par classes complémentaires. Lean vérifie la substitution pour l’anneau décodé.

Version 1 · direction-pnp · `depot:CYC-0036/audit` · `depot:CYC-0036/demonstration` · `depot:CYC-0036/formalisation` · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0036/oracle.json)

## C-294

Famille de CYC-0036, indexation à coût constant amorti, mots explicites. Les médianes CPU concernent le fichier de 919 clauses.

Deux tranches et huit résolutions donnent la même table. Le gain de préparation est mesuré sur les mots isolés et le lot exhaustif. Chaque voie compilée obtient 1 536 OUI et 2 560 NON avec les mêmes 294 912 visites pendant les décisions.

Version 1 · direction-pnp · `depot:CYC-0036/audit` · `depot:CYC-0036/demonstration` · `depot:CYC-0036/experience` · [chronos.json](../../laboratoire/07_EXPERIMENTS/CYC-0036/chronos.json) · [phases.json](../../laboratoire/07_EXPERIMENTS/CYC-0036/phases.json)

## C-295

Extension proposée hors de la famille des cycles complets.

Supprimer le maillon a₁→a₂ brise l’équilibre et ajoute un septième triplet au support local.

Version 1 · direction-pnp · `depot:CYC-0036/audit` · [oracle.py](../../laboratoire/07_EXPERIMENTS/CYC-0036/oracle.py) · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0036/oracle.json)

## C-296

Cercle explicite de n≥5 lampes étiquetées, sans trois voisines de même valeur, avec t clauses signées à trois variables distinctes de supports mutuellement disjoints.

Des blocs alternés de deux ou trois lampes suffisent au cercle. Les 3k positions de k clauses touchent au moins k blocs et assurent le couplage. Une orientation par bloc apparié satisfait un littéral de sa clause. Chaque bloc libre possède deux orientations.

Version 1 · Direction CYC-0037 · `depot:CYC-0037/demonstration` · `depot:CYC-0037/audit` · [cercle.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/cercle.py) · [emboites.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/emboites.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0037/mesures.json) · [2026-11-28-blocs-disjoints-trouver-et-compter.md](../../fiches/2026-11-28-blocs-disjoints-trouver-et-compter.md)

P. Hall, On Representatives of Subsets, DOI 10.1112/jlms/s1-10.37.26 ; application, preuve et construction CYC-0037.

## C-297

Cercle explicite de n≥5 lampes étiquetées, sans trois voisines de même valeur, avec t clauses signées à trois variables distinctes de supports mutuellement disjoints.

Le couple des deux derniers bits contrôle les fenêtres et la trace ferme le cercle une seule fois par mot. La soustraction du motif interdit d’un intervalle déjà résolu respecte la frontière. Pour huit clauses, les comptes local et emboîté sont respectivement 5 123 696 419 et 4 224 873 501.

Version 1 · Direction CYC-0037 · `depot:CYC-0037/demonstration` · `depot:CYC-0037/audit` · [cercle.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/cercle.py) · [emboites.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/emboites.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0037/mesures.json) · [2026-11-28-blocs-disjoints-trouver-et-compter.md](../../fiches/2026-11-28-blocs-disjoints-trouver-et-compter.md)

Invariant des transferts d’automate, induction par intervalles et preuves CYC-0037. Méthodologie de largeur chez Dechter, 1999.

## C-298

Cercle explicite de n≥5 lampes étiquetées, sans trois voisines de même valeur, avec t clauses signées à trois variables distinctes de supports mutuellement disjoints.

Lire trois paires simultanément permet de clore la clause correspondante dans chaque colonne. Le raccord de la dernière colonne permute les trois lignes dans l’ordre physique. À t=8 le résultat est 3 438 121 159. Dans l’ordre non plié les profils partiels positifs sont tous réalisables et discernables. Le cas en grille échappe aux gabarits publiés.

Version 1 · Direction CYC-0037 · `depot:CYC-0037/demonstration` · `depot:CYC-0037/audit` · [cercle.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/cercle.py) · [emboites.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/emboites.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0037/mesures.json) · [2026-11-28-blocs-disjoints-trouver-et-compter.md](../../fiches/2026-11-28-blocs-disjoints-trouver-et-compter.md)

Preuve par recollement des trois bandes et continuations de séparation, CYC-0037.

## C-299

Cercle explicite de n≥5 lampes étiquetées, sans trois voisines de même valeur, avec t clauses signées à trois variables distinctes de supports mutuellement disjoints.

Au cercle de six lampes avec une clause positive, les sept motifs admissibles des ports ne donnent pas une distribution uniforme de dix-neuf mots.

Version 1 · Direction CYC-0037 · `depot:CYC-0037/demonstration` · `depot:CYC-0037/audit` · [cercle.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/cercle.py) · [emboites.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/emboites.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0037/mesures.json) · [2026-11-28-blocs-disjoints-trouver-et-compter.md](../../fiches/2026-11-28-blocs-disjoints-trouver-et-compter.md)

## C-300

n≥3, k≥3 impair. Les binaires peuvent utiliser ports, états XOR et frais, sous renommage signé. Aucune ne cite un privé de l’anneau.

La composante de l’anneau est intacte. La composante XOR conserve des ternaires sans port commun. Les autres composantes extérieures sont purement binaires. Sur 921 clauses le groupe contient 578 noms et 871 occurrences.

Version 1 · direction-pnp · `depot:CYC-0038/audit` · `depot:CYC-0038/demonstration` · `depot:CYC-0038/formalisation` · [couts.json](../../laboratoire/07_EXPERIMENTS/CYC-0038/couts.json)

## C-301

Extension au-delà de la promesse du cycle précédent, copie présentée par deux binaires.

La copie d’un état provoque un refus et la copie du port x₂ donne 873 occurrences pour un bloc de 871.

Version 1 · direction-pnp · `depot:CYC-0038/audit` · `depot:CYC-0038/demonstration` · [cycle-12-copie-etat.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0038/cycle-12-copie-etat.cnf) · [couts.json](../../laboratoire/07_EXPERIMENTS/CYC-0038/couts.json)

## C-302

Contexte général autorisant deux copies de même structure sur des privés disjoints. Le pont privé y₁=a₁ teste séparément la perte de fermeture.

Le même fichier et les mêmes ports admettent les deux étiquetages du générateur. Le témoin avec pont garde tous les mots mais ne rend aucun candidat.

Version 1 · direction-pnp · `depot:CYC-0038/audit` · `depot:CYC-0038/demonstration` · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0038/oracle.json) · [instances.py](../../laboratoire/07_EXPERIMENTS/CYC-0038/instances.py)

## C-303

Anneau attaché complet, k≥3 impair. Borne sur la boucle de l’implémentation monolithique, tout ordre des noms.

À la première élimination dans chacun des k−2 couples non attachés, les deux clauses des couples encore intacts sont examinées. Au canonique, 421 656 examens au total. Un maillon retiré donne sept lignes calculées par la référence générale.

Version 1 · direction-pnp · `depot:CYC-0038/audit` · `depot:CYC-0038/demonstration` · [balayages.py](../../laboratoire/07_EXPERIMENTS/CYC-0038/balayages.py) · [chronos.json](../../laboratoire/07_EXPERIMENTS/CYC-0038/chronos.json) · [couts.json](../../laboratoire/07_EXPERIMENTS/CYC-0038/couts.json)

## C-304

3-CNF explicite, publics fournis, quartets à un public et deux privés. La projection par résolution requiert une tranche binaire ou une garde publique commune.

Les occurrences résiduelles qui partagent un privé appartiennent à la même composante. Les témoins local et extérieur se recollent sur la frontière fixée.

Version 1 · direction-pnp · `depot:CYC-0040/audit` · `depot:CYC-0040/demonstration` · `depot:CYC-0040/formalisation` · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0040/oracle.json)

## C-305

Conjecture de suffisance des deux tests de neutralité publique individuels.

Sur le chemin de trois transitions les mots OUI sont 12 sous chaque liaison seule et 6 sous leur réunion. Les affectations conditionnelles admises passent déjà de 24 à 12 avec chaque liaison seule.

Version 1 · direction-pnp · `depot:CYC-0040/audit` · `depot:CYC-0040/demonstration` · [chemin-deux-liaisons.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf) · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0040/oracle.json)

## C-306

r ports incidents, s états de frontière, b=r+s. Au plus deux tranches de 2-CNF, après élimination des privés strictement intérieurs.

Un basculement change le verdict exactement lorsqu’un littéral d’une clause est seul vrai dans un modèle. O((b+1)²) clauses et O((b+1)⁴) opérations pour les tests d’influence après projection.

Version 1 · direction-pnp · `depot:CYC-0040/audit` · `depot:CYC-0040/demonstration` · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0040/oracle.json) · [couts.json](../../laboratoire/07_EXPERIMENTS/CYC-0040/couts.json)

## C-307

Représentation affine symbolique ; signes transportés. Les états sont localement essentiels exactement lorsque s≥2.

La propagation reconstruit les états intermédiaires à extrémités fixées. Les segments ont une longueur totale au plus celle du cœur. Les 4 096 mots du grand anneau ont aussi été vérifiés par l’audit.

Version 1 · direction-pnp · `depot:CYC-0040/audit` · `depot:CYC-0040/demonstration` · `depot:CYC-0040/formalisation` · [affine40.py](../../laboratoire/07_EXPERIMENTS/CYC-0040/affine40.py) · [controle_affine.py](../../laboratoire/07_EXPERIMENTS/CYC-0040/controle_affine.py)

## C-308

Circuits généraux B₂ non uniformes en DAG, partage libre, constantes gratuites et sortie sur un fil. V_M est le volume de fonctions distinctes de la boule, S_M la couche exacte. À triple fixé, R et la sélection forte T sont définis par CYC-0034. Z est la somme normalisée des contributions ρC/(8V_M) sur T. n=M=4, p=2, erreur nulle sur tout Z à cette longueur hors calendrier.

L’énumération des fonctions et des huit adresses distingue les signes des scores des signes des incidences.

Version 1 · Direction-PNE · `depot:CYC-0039/demonstration` · `depot:CYC-0039/experience` · [CYC-0039-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt) · [rarete_compensation_classes.py](../../laboratoire/07_EXPERIMENTS/rarete_compensation_classes.py) · [couts_quatre_variables.cpp](../../laboratoire/07_EXPERIMENTS/couts_quatre_variables.cpp) · `depot:CYC-0039/audit`

## C-309

Circuits généraux B₂ non uniformes en DAG, partage libre, constantes gratuites et sortie sur un fil. V_M est le volume de fonctions distinctes de la boule, S_M la couche exacte. À triple fixé, R et la sélection forte T sont définis par CYC-0034. Z est la somme normalisée des contributions ρC/(8V_M) sur T. c=1, β=1/4, triple fixé. La quantification universelle inclut n=M=49.

Des classes à n=49 ont ρ=1, C=−8, K=72, N=124. Le déséquilibre réel vaut 1/124 en module après division par 8N et dépasse le seuil local.

Version 1 · Direction-PNE · `depot:CYC-0039/demonstration` · `depot:CYC-0039/experience` · [CYC-0039-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt) · `depot:CYC-0039/critique` · `depot:CYC-0039/audit`

## C-310

Circuits généraux B₂ non uniformes en DAG, partage libre, constantes gratuites et sortie sur un fil. V_M est le volume de fonctions distinctes de la boule, S_M la couche exacte. À triple fixé, R et la sélection forte T sont définis par CYC-0034. Z est la somme normalisée des contributions ρC/(8V_M) sur T. p=20. A_j compte les partitions ordonnées, dernière couche d’au moins deux indices. m′=46 binom(45,2)·2^43∑_{s=1}^{19}binom(43,s)A_{43−s}. V₄₉≥2^50 A₄₉. Les classes faibles correspondantes ont capacité nulle, les deux estimations sur les familles emboîtées ne s’additionnent pas.

L’élimination hausse chaque coût de 43. Les dérivées distinguent le bit extérieur et la partie du noyau. Les 254 types sont complètement recensés. La diminution de demi-largeur est strictement positive et au plus 0,000003073.

Version 1 · Direction-PNE · `depot:CYC-0039/demonstration` · `depot:CYC-0039/formalisation` · `depot:CYC-0039/experience` · [CYC-0039-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt) · `depot:CYC-0039/critique` · `depot:CYC-0039/audit`

## C-311

Circuits généraux B₂ non uniformes en DAG, partage libre, constantes gratuites et sortie sur un fil. V_M est le volume de fonctions distinctes de la boule, S_M la couche exacte. À triple fixé, R et la sélection forte T sont définis par CYC-0034. Z est la somme normalisée des contributions ρC/(8V_M) sur T. p≥3, supports disjoints, g multivariée. Aux deux repères et finalement aux couples c≥1, 0<β≤1/4 fixés, la famille existe. Les plafonds affinés sont 19/9212 et 2/1105 respectivement.

Une seule grande composante connexe et deux variables essentielles hors de celle-ci déterminent la paire du triple. Le troisième indice est fictif. La marche sur les mintermes suivie de remplissage donne le coût prescrit.

Version 1 · Direction-PNE · `depot:CYC-0039/demonstration` · `depot:CYC-0039/experience` · [CYC-0039-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt) · `depot:CYC-0039/formalisation` · `depot:CYC-0039/audit`

## C-312

Circuits généraux B₂ non uniformes en DAG, partage libre, constantes gratuites et sortie sur un fil. V_M est le volume de fonctions distinctes de la boule, S_M la couche exacte. À triple fixé, R et la sélection forte T sont définis par CYC-0034. Z est la somme normalisée des contributions ρC/(8V_M) sur T. Au premier repère, la contribution retirée vaut 424θ+q. Si r=|R|/V_M et τ=∑_T N/V_M, le budget du reste est aussi au plus min(τ−10192θ−f,r−25008θ−f). Ailleurs la borne de masse est τ−f.

Les interactions extérieures avec le triple caractérisent les classes levées et sont absentes du second ensemble. Le gain est une diminution de l’enveloppe par capacités et ne tranche pas C-238.

Version 1 · Direction-PNE · `depot:CYC-0039/demonstration` · `depot:CYC-0039/formalisation` · `depot:CYC-0039/experience` · `depot:CYC-0039/critique` · [CYC-0039-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0039-reponse.md) · `depot:CYC-0039/audit`

## C-313

Circuits généraux B₂ non uniformes en DAG, partage libre, constantes gratuites et sortie sur un fil. V_M est le volume de fonctions distinctes de la boule, S_M la couche exacte. À triple fixé, R et la sélection forte T sont définis par CYC-0034. Z est la somme normalisée des contributions ρC/(8V_M) sur T. r=|R|/V_M. Pour c et β fixés aux longueurs assez grandes, on peut couvrir une fraction tendant vers un de la boule avec une perte moyenne certifiée δ exponentiellement petite. Le gain additionnel après comparaison à κ peut être nul.

Les marques et les majorités des triples codent toutes les dérivées triples, à un polynôme de degré au plus deux près. L’argument par permutation porte sur R avant la sélection par I.

Version 1 · Direction-PNE · `depot:CYC-0039/exploration-c` · `depot:CYC-0039/demonstration` · `depot:CYC-0039/formalisation` · `depot:CYC-0039/critique` · `depot:CYC-0039/audit`

## C-314

Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. Tout nombre de variables et tout coût du fond multivarié. Le fan-out et les interactions dans le circuit optimal sont libres.

Trois cas selon les portes qui lisent z. Si une seule porte est affine, la substitution point par point sur son autre fil laisse les sections x=1 et y=1 intactes. Quatre éliminations et une réalisation concordent.

Version 1 · Direction-PNE · `depot:CYC-0041/demonstration` · `depot:CYC-0041/critique` · [CYC-0041-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0041-reponse.md) · `depot:CYC-0041/formalisation` · `depot:CYC-0041/audit` · `depot:CYC-0041/experience`

## C-315

Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. Famille de CYC-0039 avec s(H)=M−2, 30 sources de deux variables sur le triple. Les partenaires sont comptés avec multiplicité.

Les 48 incidences des sources affines et les 48 incidences restantes des sources non affines aboutissent à l’orbite de b★. Le surcoût exact place les 96 partenaires à M+2.

Version 1 · Direction-PNE · `depot:CYC-0041/demonstration` · `depot:CYC-0039/demonstration` · `depot:CYC-0041/experience` · [composantes_xor_pivots.py](../../laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py) · [CYC-0041-composantes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt) · `depot:CYC-0041/critique` · `depot:CYC-0041/audit`

## C-316

Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. Triple I fixé, s(H)=M−2, admission dans R et parité des sources vérifiées en CYC-0039. Aux repères 49 et 52 et aux longueurs pertinentes de cette famille.

Les 144 partenaires de lecture unique coûtent exactement M+1, les 96 autres M+2. Les degrés déterminent C et K et le solde signé. En conservant les réserves de CYC-0039 pour les autres centres, une capacité restante ≤0,003081626 à 49 ou ≤0,002977118 à 52 est suffisante, sans estimation de sa valeur réelle.

Version 1 · Direction-PNE · `depot:CYC-0041/demonstration` · `depot:CYC-0039/demonstration` · `depot:CYC-0041/experience` · [CYC-0041-composantes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt) · `depot:CYC-0041/formalisation` · `depot:CYC-0041/audit`

## C-317

Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. Le panel comprend 6 544 sources de degré zéro. Le décompte s’applique pour n≥4. À 49 et 52 les coefficients sont 6/2303 et 1/425. Pour un bloc commun de taille entre trois et u, le coefficient est au plus (u−1)(u−2)/[(n−1)(n−2)].

Sur les 72 différences examinées, les trois dérivées premières sont non nulles. Dans la forme b⊕wd chaque pivot est donc relié à w. Les triples des composantes sont disjoints, et les permutations de variables préservent P avant sélection.

Version 1 · Direction-PNE · `depot:CYC-0041/demonstration` · `depot:CYC-0041/experience` · [composantes_xor_pivots.py](../../laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py) · [CYC-0041-composantes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt) · `depot:CYC-0041/critique` · `depot:CYC-0041/audit`

## C-318

Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. F uniforme sur la boule entière à n entrées. M≥n, k,r entiers positifs, 2≤kr≤n. Les fictives ne sont pas des blocs.

La coupe des fils purs garantit le remplacement de r composantes par une chaîne connectée de kr variables sans sortir de la boule. Le décodeur marque un bloc existant dans l’image et paie les partitions internes de son support.

Version 1 · Direction-PNE · `depot:CYC-0041/demonstration` · `depot:CYC-0041/critique` · [CYC-0041-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0041-reponse.md) · `depot:CYC-0041/formalisation` · `depot:CYC-0041/experience` · [CYC-0041-composantes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt) · `depot:CYC-0041/audit`

## C-319

Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. n suffisamment grand. Les deux autres pivots et le fond sont arbitraires. À n=49,52, la masse pour k=1 ou 2 est respectivement ≤0,427265 et ≤0,406793. Pour les trois singletons essentiels, elle est ≤1/27636 et ≤1/31200.

Le quatrième moment borne E c_k, puis les trois contacts se majorent par leur somme. En éliminant aussi les triples internes à un bloc de taille ≤⌊n^{2/3}⌋, l’erreur totale reste o(n⁻¹ᐟ²). Pour les repères, sommer les accroissements de la probabilité de contact.

Version 1 · Direction-PNE · `depot:CYC-0041/demonstration` · `depot:CYC-0041/formalisation` · `depot:CYC-0041/experience` · [composantes_xor_pivots.py](../../laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py) · [CYC-0041-composantes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt) · `depot:CYC-0041/audit`

## C-320

Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. Triple fixé, sources multivariées de la couche exacte s=M, une incidence vaut j w_I/(8V). Les centres retirés sont disjoints. Contrôle n=M=4, p=2 hors calendrier.

Aucun monôme ne couvre le triple réparti. La coupe des fils des entrées fictives dans chaque partenaire impose un surcoût d’au moins deux. Le changement de polarité d’une fictive apparie les adresses. Les trois numérateurs finis totalisent 10496 sur 8V=108992.

Version 1 · Direction-PNE · `depot:CYC-0041/demonstration` · `depot:CYC-0041/formalisation` · `depot:CYC-0041/experience` · [composantes_xor_pivots.py](../../laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py) · [CYC-0041-composantes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt) · `depot:CYC-0041/audit`

## C-321

Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. M≥n, 4≤b≤n. À c≥1, 0<β≤1/4 fixés, b=⌊βn−3log₂ n⌋ est admissible à toutes longueurs assez grandes du calendrier. Sur V la masse du secteur réparti ou fictif est alors ≤1−β³+o(1).

Récurrences entières des partitions en composantes et des arbres ET/OU réduits à polarités libres. Sur la boule, compter les triples après avoir attesté la présence d’un grand bloc. Au calendrier asymptotique le nombre de tables à blocs bornés est négligeable devant V.

Version 1 · Direction-PNE · `depot:CYC-0041/demonstration` · `depot:CYC-0041/formalisation` · `depot:CYC-0041/experience` · [composantes_xor_pivots.py](../../laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py) · [CYC-0041-composantes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt) · `depot:CYC-0041/audit`

## C-322

Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. Pour 0≤t<2ⁿ entier, d=16(t+1)/(2ⁿ binom(n,3)). W=D_n(b−1)·2^{∑_{i=0}³binom(n,i)}·∑_{i=0}^t binom(2ⁿ,i) avec D_n comptant toutes les tables dont les blocs ont taille ≤b−1. Le déficit est soustrait de la masse du secteur entier avant sélection par I.

L’interpolation au degré trois borne la distance par un huitième de la somme des minorités des dérivées triples. Choisir t=⌊2^q/[4(n+1)]⌋ avec q=min(n,⌊log₂(M+3)⌋). L’exception W/V tend vers zéro mais le gain peut être déjà absorbé par les capacités de classes.

Version 1 · Direction-PNE · `depot:CYC-0041/demonstration` · `depot:CYC-0041/formalisation` · `depot:CYC-0041/critique` · `depot:CYC-0041/experience` · `depot:CYC-0041/audit`

## C-323

Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. v=⌊log₂ log₂ n⌋−3, u=⌊n^{2/3}⌋, pour n assez grand, à I fixé. P_D=∑_D j/(8V) et P_G⁺, P_G⁻=∑_G j·max(±w_I,0)/(8V) pour chaque signe. Le comptage est sur les sources de R de classes fortes.

L’erreur due aux contacts avec un petit bloc est O((log log n)²n⁻⁵ᐟ⁸). Celle des triples internes à un bloc commun de taille ≤u est O(n⁻²ᐟ³). Le reste à deux fictives vaut zéro et le solde de D est positif ou nul. Les deux orientations sur G restent à contrôler à la même longueur.

Version 1 · Direction-PNE · `depot:CYC-0041/demonstration` · [CYC-0041-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0041-reponse.md) · `depot:CYC-0041/formalisation` · `depot:CYC-0041/audit`

## C-324

Glace Ih idéale périodique bipartie, poids d’état indépendants par site, m≥1, projections polynomiales.

Le transfert entre deux couches sélectionne une case par ligne et colonne. Les retours disjoints fixent le fond. Dictionnaires de monômes contrôlés pour m=1 à 5. La description VNP somme sur un bit par liaison.

Version 1 · direction-42 · `depot:CYC-0042/demonstration` · `depot:CYC-0042/experience` · `depot:CYC-0042/audit` · [glace_trois_etats.py](../../experiences/glace_trois_etats.py) · [CYC-0042-trois-etats.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0042-trois-etats.json) · [2026-11-28-glace-ponderee-seuil-trois-etats.md](../../fiches/2026-11-28-glace-ponderee-seuil-trois-etats.md)

## C-325

Glace à poids de site substitués par constantes rationnelles ou indéterminées, même répétées.

Le résultat binaire est un produit de monômes et de binômes. Le permanent générique d’ordre trois est irréductible et comporte six monômes.

Version 1 · direction-42 · `depot:CYC-0042/demonstration` · `depot:CYC-0042/audit` · [glace_deux_etats.py](../../experiences/glace_deux_etats.py)

## C-326

Poids locaux formels dans {constantes rationnelles non négatives, indéterminées Xᵢⱼ}, projection exacte du permanent générique.

La partition du support en au plus 2ᵗ branches de sites binaires laisse au plus 2^floor(m/2) appariements par branche. Deux choix distincts dans un facteur utilisent au moins deux lignes, disjointes de celles des autres facteurs.

Version 1 · direction-42 · [sites-ternaires.md](../../laboratoire/07_EXPERIMENTS/CYC-0042/sites-ternaires.md) · `depot:CYC-0042/audit` · [2026-11-28-glace-ponderee-seuil-trois-etats.md](../../fiches/2026-11-28-glace-ponderee-seuil-trois-etats.md)

## C-327

Complément à la question ouverte du cycle clos CYC-0042. Permanent générique sur Q, projection d’un poids de site vers une constante rationnelle ou une variable, au plus trois états par site.

Le support du facteur irréductible portant le permanent a dimension (m−1)². Dans une composante connectée, les contraintes d’un arbre couvrant donnent une dimension au plus t+1. La collecte signée conserve l’inclusion du support.

Version 1 · direction-glace-quantitative · [glace-borne-sites-ternaires.md](../../laboratoire/05_PROOFS/DRAFTS/glace-borne-sites-ternaires.md) · [glace-borne-sites-ternaires-audit.md](../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md)

Relecture de C-327@1 · interne (déclarée) · audit-glace-ternaires · Preuve quantitative et recomptage contre-examinés, y compris pour les constantes rationnelles signées.

Preuve relue `9f5edbd1d7a9f3eb0a359ba85b1e84fd6a608213426bd4689e6f98245c8f4923` · Compte rendu [glace-borne-sites-ternaires-audit.md](../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md) (`5886d210302db8c5c8cc7fea542236a80b2da336a0045259981c4725fcbbae06`)

Relecture de C-327@1 · interne (déclarée) · audit-glace-ternaires · Avis final du même auditeur, référençant la version définitive du contre-examen et la levée confirmée de sa réserve documentaire.

Preuve relue `9f5edbd1d7a9f3eb0a359ba85b1e84fd6a608213426bd4689e6f98245c8f4923` · Compte rendu [glace-borne-sites-ternaires-audit.md](../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md) (`28ac2479c09367def3b184b211bbcef45dbe785145809c2ef6bd41eace1860ae`)

## C-328

Complément à la question ouverte du cycle clos CYC-0042. Permanent générique sur Q, projection d’un poids de site vers une constante rationnelle ou une variable, au plus trois états par site.

Les cases de bord ont déjà un signal imposé. Tous les états intérieurs ont des témoins donnés par les positions relatives de la permutation. Comparaison des dictionnaires complets pour m=1 à 6.

Version 1 · direction-glace-quantitative · [glace-borne-sites-ternaires.md](../../laboratoire/05_PROOFS/DRAFTS/glace-borne-sites-ternaires.md) · [glace-borne-sites-ternaires.json](../../laboratoire/07_EXPERIMENTS/RESULTS/glace-borne-sites-ternaires.json) · [glace_borne_sites_ternaires.py](../../experiences/glace_borne_sites_ternaires.py) · [glace-borne-sites-ternaires-audit.md](../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md)

Relecture de C-328@1 · interne (déclarée) · audit-glace-ternaires · Preuve quantitative et recomptage contre-examinés, y compris pour les constantes rationnelles signées.

Preuve relue `9f5edbd1d7a9f3eb0a359ba85b1e84fd6a608213426bd4689e6f98245c8f4923` · Compte rendu [glace-borne-sites-ternaires-audit.md](../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md) (`5886d210302db8c5c8cc7fea542236a80b2da336a0045259981c4725fcbbae06`)

Relecture de C-328@1 · interne (déclarée) · audit-glace-ternaires · Avis final du même auditeur, référençant la version définitive du contre-examen et la levée confirmée de sa réserve documentaire.

Preuve relue `9f5edbd1d7a9f3eb0a359ba85b1e84fd6a608213426bd4689e6f98245c8f4923` · Compte rendu [glace-borne-sites-ternaires-audit.md](../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md) (`28ac2479c09367def3b184b211bbcef45dbe785145809c2ef6bd41eace1860ae`)

## C-329

Complément à la question ouverte du cycle clos CYC-0042. Permanent générique sur Q, projection d’un poids de site vers une constante rationnelle ou une variable, au plus trois états par site.

La borne signée m(m−2) exclut cette asymptotique.

Version 1 · direction-glace-quantitative · [glace-borne-sites-ternaires.md](../../laboratoire/05_PROOFS/DRAFTS/glace-borne-sites-ternaires.md) · [glace-borne-sites-ternaires-audit.md](../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md) · [a.md](../../laboratoire/07_EXPERIMENTS/glace-ternaires-suite/a.md)

Relecture de C-329@1 · interne (déclarée) · audit-glace-ternaires · Preuve quantitative et recomptage contre-examinés, y compris pour les constantes rationnelles signées.

Preuve relue `9f5edbd1d7a9f3eb0a359ba85b1e84fd6a608213426bd4689e6f98245c8f4923` · Compte rendu [glace-borne-sites-ternaires-audit.md](../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md) (`5886d210302db8c5c8cc7fea542236a80b2da336a0045259981c4725fcbbae06`)

Relecture de C-329@1 · interne (déclarée) · audit-glace-ternaires · Avis final du même auditeur, référençant la version définitive du contre-examen et la levée confirmée de sa réserve documentaire.

Preuve relue `9f5edbd1d7a9f3eb0a359ba85b1e84fd6a608213426bd4689e6f98245c8f4923` · Compte rendu [glace-borne-sites-ternaires-audit.md](../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md) (`28ac2479c09367def3b184b211bbcef45dbe785145809c2ef6bd41eace1860ae`)

## C-330

Relations de blocs déjà produites, conservation des états communs, graphe d’incidence quelconque. Les coûts de production des relations sont distincts.

Réunir les témoins intérieurs indépendants. Concaténer les clauses puis tester les composantes fortement connexes.

Version 1 · direction-pnp · `depot:CYC-0044/audit` · `depot:CYC-0044/demonstration` · [assemblage.py](../../laboratoire/07_EXPERIMENTS/CYC-0044/assemblage.py) · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0044/oracle.json)

Relecture de C-330@1 · interne (déclarée) · audit44 · L’audit vérifie la couverture des occurrences et l’exactitude de la conjonction des projections.

Preuve relue `4cf024cc9bf4a9c1c6a2f4caa95df39ae02ae9c81225caf29b1c820755f1102e` · Compte rendu `depot:CYC-0044/audit` (`9eeaec780ef643c5f810eb3491f48b0b4d211ce4a7b5e26b1953131f0b428606`)

## C-331

Graphe signé, valeur de référence pour unités et clauses entièrement publiques conservées. Sur le cercle, un seul circuit et blocs de taille bornée.

La propagation sur une forêt reconstruit tous les états lorsque les cordes ferment. La répétition impaire conserve une copie de chaque port.

Version 1 · direction-pnp · `depot:CYC-0044/audit` · `depot:CYC-0044/demonstration` · `depot:CYC-0044/formalisation` · `depot:CYC-0044/journal-lean` · [instances44.py](../../laboratoire/07_EXPERIMENTS/CYC-0044/instances44.py)

Relecture de C-331@1 · interne (déclarée) · audit44 · La propagation sur la forêt et la fermeture par corde ont été revues, ainsi que le cercle formalisé.

Preuve relue `4cf024cc9bf4a9c1c6a2f4caa95df39ae02ae9c81225caf29b1c820755f1102e` · Compte rendu `depot:CYC-0044/audit` (`9eeaec780ef643c5f810eb3491f48b0b4d211ce4a7b5e26b1953131f0b428606`)

## C-332

Préparation depuis le fichier comprise. RAM sur indices décodés, hachage de coût amorti en moyenne. Q mots distincts disponibles jusqu’à 2^(2r).

La compilation brute détecte un circuit de 3k arêtes, la voie par projection un circuit de 2k arêtes. Toutes deux émettent la même condition sur 2r bits. Le gain d’ordre exige d et Q croissants.

Version 1 · direction-pnp · `depot:CYC-0044/audit` · `depot:CYC-0044/demonstration` · `depot:CYC-0044/experience` · [direct_affine.py](../../laboratoire/07_EXPERIMENTS/CYC-0044/direct_affine.py) · [chronos.json](../../laboratoire/07_EXPERIMENTS/CYC-0044/chronos.json) · [affine-brut.json](../../laboratoire/07_EXPERIMENTS/CYC-0044/affine-brut.json) · [CYC-0044-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0044-reponse.md)

Relecture de C-332@1 · interne (déclarée) · audit44 · Les deux préparations, les coûts par mot et le domaine de validité ont été contrôlés par lecture des appels et rejeu des deux campagnes.

Preuve relue `4cf024cc9bf4a9c1c6a2f4caa95df39ae02ae9c81225caf29b1c820755f1102e` · Compte rendu `depot:CYC-0044/audit` (`9eeaec780ef643c5f810eb3491f48b0b4d211ce4a7b5e26b1953131f0b428606`)

## C-333

Extension proposée du recollement par relations binaires à des blocs ternaires arbitraires.

Le OU sur trois états projette sur chaque paire les quatre couples. Le contexte du témoin fixe les états à zéro sous le mot nul.

Version 1 · direction-pnp · `depot:CYC-0044/audit` · `depot:CYC-0044/demonstration` · [oracle44.py](../../laboratoire/07_EXPERIMENTS/CYC-0044/oracle44.py) · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0044/oracle.json)

Relecture de C-333@1 · interne (déclarée) · audit44 · Le témoin 000 et les trois projections binaires pleines ont été vérifiés.

Preuve relue `4cf024cc9bf4a9c1c6a2f4caa95df39ae02ae9c81225caf29b1c820755f1102e` · Compte rendu `depot:CYC-0044/audit` (`9eeaec780ef643c5f810eb3491f48b0b4d211ce4a7b5e26b1953131f0b428606`)

## C-334

DAG B₂ à fan-out et profondeur libres, fonctions distinctes, taille s minimale, constantes gratuites et sortie sur fil. V=|{s≤M}|. À triple I fixé, a=|ρ|K/8 et y=ρC/8 sont la capacité et le solde d’une classe avant division par V. Z est la somme forte normalisée. H est disjoint du noyau. La substitution de q à w ajoute |Y|−1 au coût de chaque fonction réduite multivariée, lorsque w est essentiel. Le rayon de la boule peut varier.

La contraction de l’arbre conserve les tailles relatives de toutes les positions et de tous leurs voisins. Inverser w dans le circuit réduit conserve les huit degrés et l’involution renverse le signe des positions.

Version 1 · Direction-PNE · `depot:CYC-0043/demonstration` · `depot:CYC-0043/formalisation` · `depot:CYC-0043/critique` · [CYC-0043-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0043-reponse.md) · `depot:CYC-0043/audit`

Relecture de C-334@1 · interne (déclarée) · Interne-CYC43-audit · L’involution conserve les tailles et les degrés et change la parité dans son domaine.

Preuve relue `bba31d97a87a85e0bcc2310d921f7de99f2883cb03f760624e58f3c79114da7b` · Compte rendu `depot:CYC-0043/audit` (`d94cda30fa0341fa0e3914e271bb65920e374ca9198109dd728e481c788b62de`)

## C-335

DAG B₂ à fan-out et profondeur libres, fonctions distinctes, taille s minimale, constantes gratuites et sortie sur fil. V=|{s≤M}|. À triple I fixé, a=|ρ|K/8 et y=ρC/8 sont la capacité et le solde d’une classe avant division par V. Z est la somme forte normalisée. Orbite complète de 256 octets, noyau au rayon 5, sélecteur conjonction de deux littéraux et fond en arbre réduit sur 43 autres entrées. Quatre sources ont j=1 et 76 ont j=0.

Les octets 104,105,150,151 ont tous le seul voisin d’adresse 7 au rayon suivant dans la convention du générateur. L’énumération de toutes les tables sur quatre variables et le transfert exact prouvent le profil.

Version 1 · Direction-PNE · `depot:CYC-0043/demonstration` · `depot:CYC-0043/experience` · [CYC-0043-selecteurs.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0043-selecteurs.txt) · [solde_selecteur_biaise.py](../../laboratoire/07_EXPERIMENTS/solde_selecteur_biaise.py) · `depot:CYC-0043/formalisation` · `depot:CYC-0043/audit`

Relecture de C-335@1 · interne (déclarée) · Interne-CYC43-audit · Le rejeu donne N=80, K=4 et C=0 sur l’exemple h=1 au rayon annoncé.

Preuve relue `bba31d97a87a85e0bcc2310d921f7de99f2883cb03f760624e58f3c79114da7b` · Compte rendu `depot:CYC-0043/audit` (`d94cda30fa0341fa0e3914e271bb65920e374ca9198109dd728e481c788b62de`)

## C-336

DAG B₂ à fan-out et profondeur libres, fonctions distinctes, taille s minimale, constantes gratuites et sortie sur fil. V=|{s≤M}|. À triple I fixé, a=|ρ|K/8 et y=ρC/8 sont la capacité et le solde d’une classe avant division par V. Z est la somme forte normalisée. Comparaison avec le simple retrait des classes de capacité nulle, à budget inchangé ailleurs. Le passage entier comprend les faibles. Une somme exacte calculée ensuite constitue une opération supplémentaire.

L’addition des intervalles déplace la même demi-largeur des fortes vers les faibles. Les huit types faibles du panel retirent 2ν au rayon des candidats et remettent exactement 2ν pour le passage entier. Le gain propre du tri est zéro.

Version 1 · Direction-PNE · `depot:CYC-0043/demonstration` · `depot:CYC-0043/formalisation` · `depot:CYC-0043/experience` · `depot:CYC-0043/critique` · [CYC-0043-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0043-reponse.md) · `depot:CYC-0043/audit`

Relecture de C-336@1 · interne (déclarée) · Interne-CYC43-audit · Le tri conserve les deux bornes du passage entier si la même capacité est réintégrée.

Preuve relue `bba31d97a87a85e0bcc2310d921f7de99f2883cb03f760624e58f3c79114da7b` · Compte rendu `depot:CYC-0043/audit` (`d94cda30fa0341fa0e3914e271bb65920e374ca9198109dd728e481c788b62de`)

## C-337

DAG B₂ à fan-out et profondeur libres, fonctions distinctes, taille s minimale, constantes gratuites et sortie sur fil. V=|{s≤M}|. À triple I fixé, a=|ρ|K/8 et y=ρC/8 sont la capacité et le solde d’une classe avant division par V. Z est la somme forte normalisée. Les 108 types de solde de classe positif et les 120 types forts de solde nul épuisent les fortes. La contribution positive par source est 4397ν et la négative vaut −2281ν. Le dénominateur est la boule entière.

Une restriction neutre du sélecteur et 43 restrictions du fond transportent le passage 5→6 à 49→50. Les données exactes des 254 orbites et la récurrence des arbres fournissent L. Le support des interactions distingue les anciens retraits.

Version 1 · Direction-PNE · `depot:CYC-0043/demonstration` · `depot:CYC-0043/experience` · [CYC-0043-selecteurs.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0043-selecteurs.txt) · [solde_selecteur_biaise.py](../../laboratoire/07_EXPERIMENTS/solde_selecteur_biaise.py) · `depot:CYC-0043/formalisation` · `depot:CYC-0043/audit`

Relecture de C-337@1 · interne (déclarée) · Interne-CYC43-audit · Le recensement des 254 types donne 22224, 640 et 1296 sources par unité.

Preuve relue `bba31d97a87a85e0bcc2310d921f7de99f2883cb03f760624e58f3c79114da7b` · Compte rendu `depot:CYC-0043/audit` (`d94cda30fa0341fa0e3914e271bb65920e374ca9198109dd728e481c788b62de`)

## C-338

DAG B₂ à fan-out et profondeur libres, fonctions distinctes, taille s minimale, constantes gratuites et sortie sur fil. V=|{s≤M}|. À triple I fixé, a=|ρ|K/8 et y=ρC/8 sont la capacité et le solde d’une classe avant division par V. Z est la somme forte normalisée. 0<ν=L/V≤5,71921·10⁻¹⁰. Le gain supplémentaire de 2ν de chaque côté provient de la compensation exacte des faibles. Ces comparaisons se font avant toute intersection avec une enveloppe indépendante.

La capacité des fortes 6678ν est remplacée par le centre 2116ν. Le calcul signé retire aussi la capacité 2ν des faibles au passage entier. Les autres populations et les anciennes familles sont comptées une fois.

Version 1 · Direction-PNE · `depot:CYC-0043/demonstration` · `depot:CYC-0043/formalisation` · `depot:CYC-0043/critique` · [CYC-0043-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0043-reponse.md) · `depot:CYC-0043/experience` · [CYC-0043-selecteurs.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0043-selecteurs.txt) · `depot:CYC-0043/audit`

Relecture de C-338@1 · interne (déclarée) · Interne-CYC43-audit · Les décalages sur Z et sur le passage entier sont vérifiés à budget identique ailleurs.

Preuve relue `bba31d97a87a85e0bcc2310d921f7de99f2883cb03f760624e58f3c79114da7b` · Compte rendu `depot:CYC-0043/audit` (`d94cda30fa0341fa0e3914e271bb65920e374ca9198109dd728e481c788b62de`)

## C-339

DAG B₂ à fan-out et profondeur libres, fonctions distinctes, taille s minimale, constantes gratuites et sortie sur fil. V=|{s≤M}|. À triple I fixé, a=|ρ|K/8 et y=ρC/8 sont la capacité et le solde d’une classe avant division par V. Z est la somme forte normalisée. Λ=binom(46,15) 2²⁶ e₂₆, où e_t compte les arbres monotones réduits de racine ET sur t feuilles étiquetées. Chaque famille retire au moins 3|ρ|Λ/(2V) de la demi-largeur du budget par capacités qui la contenait.

Douze sources distinctes et douze partenaires hors couche sont certifiés par le surcoût de b★ en section. Les sélecteurs font varier la mesure des faces, tout en conservant l’involution sur les octets. Les monômes mixtes identifient les quinze entrées extérieures du noyau.

Version 1 · Direction-PNE · `depot:CYC-0043/demonstration` · `depot:CYC-0043/experience` · [CYC-0043-selecteurs.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0043-selecteurs.txt) · `depot:CYC-0043/critique` · [CYC-0043-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0043-reponse.md) · `depot:CYC-0043/audit`

Relecture de C-339@1 · interne (déclarée) · Interne-CYC43-audit · Le bloc de 18 est admis avec la correction de connexité de la réponse, et les douze paires donnent K≥12.

Preuve relue `bba31d97a87a85e0bcc2310d921f7de99f2883cb03f760624e58f3c79114da7b` · Compte rendu `depot:CYC-0043/audit` (`d94cda30fa0341fa0e3914e271bb65920e374ca9198109dd728e481c788b62de`)

## C-340

DAG B₂ à fan-out et profondeur libres, fonctions distinctes, taille s minimale, constantes gratuites et sortie sur fil. V=|{s≤M}|. À triple I fixé, a=|ρ|K/8 et y=ρC/8 sont la capacité et le solde d’une classe avant division par V. Z est la somme forte normalisée. Le sélecteur fort a |ρ|=3/4+2^{1−⌊n/4⌋} et le faible |ρ|=2^{1−⌊n/4⌋}. L’échantillon d’une classe de chaque type par support pèse au plus 512 binom(n−3,⌊n/4⌋)/V=o(n⁻¹ᐟ²).

Le remplissage par mintermes et XOR fournit un fond à la taille exacte M−⌊n/4⌋−5. Ses contrôles et ceux du cœur restent sous p. La somme signée des autres grands blocs et des pivots répartis demeure ouverte au seuil requis.

Version 1 · Direction-PNE · `depot:CYC-0043/demonstration` · `depot:CYC-0043/formalisation` · `depot:CYC-0043/critique` · [CYC-0043-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0043-reponse.md) · `depot:CYC-0043/audit`

Relecture de C-340@1 · interne (déclarée) · Interne-CYC43-audit · Les classes au rayon prescrit existent pour chaque couple fixé et toutes les longueurs assez grandes.

Preuve relue `bba31d97a87a85e0bcc2310d921f7de99f2883cb03f760624e58f3c79114da7b` · Compte rendu `depot:CYC-0043/audit` (`d94cda30fa0341fa0e3914e271bb65920e374ca9198109dd728e481c788b62de`)

## C-341

Graphe étiqueté reseau(4), liaison ordonnée (A,B), prescriptions de bits cohérentes sur des liaisons distinctes. Deux entrées et deux sorties par site. Les tailles concernent les lectures initiales.

Hall impose une coupe initiale de bord au plus douze pour ≤7 lectures. Ses petites rives ont au plus six sites et le point fixe exclut un déficit sur chacune. Le témoin à huit laisse quinze liaisons candidates pour seize places de la région, avec couplage maximal 255/256. Les filtres acceptent tous.

Version 1 · direction-46 · `depot:CYC-0046/demonstration` · `depot:CYC-0046/experience` · `depot:CYC-0046/critique` · `depot:CYC-0046/formalisation` · `depot:CYC-0046/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0046/reponse.md) · [minimum_lectures_glace_quatre.py](../../experiences/minimum_lectures_glace_quatre.py) · [petites_coupes.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0046/petites_coupes.cpp) · [CYC-0046-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0046-glace.json) · `depot:CYC-0026/demonstration`

Relecture de C-341@1 · interne (déclarée) · recherche-audit-46 · La borne de zéro à sept, le témoin de huit lectures, les coupes et le couplage concordent avec le contrôle indépendant.

Preuve relue `e8ff4555df2936314a6b7aac6907d1a01c4bc73e096d940e4d129bd90f2fb912` · Compte rendu `depot:CYC-0046/audit` (`20abfe4856d93019d8a38c8765ffaaa01dd50cd4d6bf88a78ac1e3e65ec2cfea`)

## C-342

Graphe étiqueté reseau(4), liaison ordonnée (A,B), prescriptions de bits cohérentes sur des liaisons distinctes. Deux entrées et deux sorties par site. Les tailles concernent les lectures initiales.

Toute petite rive qui pourrait porter le déficit est détectée par le comptage au point fixe.

Version 1 · direction-46 · `depot:CYC-0046/demonstration` · `depot:CYC-0046/experience` · `depot:CYC-0046/critique` · `depot:CYC-0046/formalisation` · `depot:CYC-0046/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0046/reponse.md) · [minimum_lectures_glace_quatre.py](../../experiences/minimum_lectures_glace_quatre.py) · [petites_coupes.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0046/petites_coupes.cpp) · [CYC-0046-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0046-glace.json)

Relecture de C-342@1 · interne (déclarée) · recherche-audit-46 · La preuve de petite rive couvre toutes les prescriptions sans égard aux cascades, et l’inventaire exhaustif confirme la réduction.

Preuve relue `e8ff4555df2936314a6b7aac6907d1a01c4bc73e096d940e4d129bd90f2fb912` · Compte rendu `depot:CYC-0046/audit` (`20abfe4856d93019d8a38c8765ffaaa01dd50cd4d6bf88a78ac1e3e65ec2cfea`)

## C-343

DAG de résolution binaire, largeur globale ≤ 4, tautologies et affaiblissement exclus ; scissions 2+2 et variables privées fraîches selon CYC-0045.

La restriction laisse un résidu sans réfutation de largeur trois pour chacune des 2k obligations sur des variables disjointes. Le constructeur sélectif atteint le plancher et les deux certificats du cube sont vérifiés.

Version 1 · Direction45 · `depot:CYC-0045/demonstration` · `depot:CYC-0045/critique` · `depot:CYC-0045/formalisation` · `depot:CYC-0045/audit` · [verifier.py](../../laboratoire/07_EXPERIMENTS/CYC-0045/verifier.py) · [residu.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0045/temoins/residu.cnf)

Relecture de C-343@1 · interne (déclarée) · Audit45 · La restriction laisse un résidu sans réfutation de largeur trois pour chacune des 2k obligations sur des variables disjointes. Le constructeur sélectif atteint le plancher et les deux certificats du cube sont vérifiés.

Preuve relue `80dcecaf2c0d1d2a29ce0d9e8656938827cf3baa422110eccc05e42c7e55f7a4` · Compte rendu `depot:CYC-0045/audit` (`81338a35f231999f224d2f5bb34987020d001efe24aedfe6071bb8959f17ba06`)

## C-344

Promesse du cycle CYC-0045, renommage bijectif, complémentations et permutations. Les clauses utilisées sont comptées dans le cône du vide. L’index utilise des tables de hachage sur entiers.

Les structures d’occurrences identifient les 17 parents de chaque bloc. Les deux stratégies sont uniformes et le vérificateur retrouve les comptes sur cinq tailles principales et trois graines par taille, ainsi que sur des présentations indépendantes.

Version 1 · Direction45 · `depot:CYC-0045/experience` · `depot:CYC-0045/audit` · [solveur.py](../../laboratoire/07_EXPERIMENTS/CYC-0045/solveur.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0045/mesures.json) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0045/essai.py)

Relecture de C-344@1 · interne (déclarée) · Audit45 · Les structures d’occurrences identifient les 17 parents de chaque bloc. Les deux stratégies sont uniformes et le vérificateur retrouve les comptes sur cinq tailles principales et trois graines par taille, ainsi que sur des présentations indépendantes.

Preuve relue `a5500a80a9b7fc460f4d1f27e12891d743827d16bef8dd4123e9cca48eecd49f` · Compte rendu `depot:CYC-0045/audit` (`81338a35f231999f224d2f5bb34987020d001efe24aedfe6071bb8959f17ba06`)

## C-345

Même scission 2+2 et même résolution binaire. La nécessité prétendue porte sur toute réfutation du cube.

La réfutation sélective n’emploie qu’une clause quaternaire, qui contient un pivot de scission. Les quarante-deux étapes et les trente-deux axiomes sont dans le cône du vide.

Version 1 · Direction45 · `depot:CYC-0045/demonstration` · `depot:CYC-0045/audit` · [non.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0045/temoins/non.cnf) · [non.selective.json](../../laboratoire/07_EXPERIMENTS/CYC-0045/temoins/non.selective.json)

Relecture de C-345@1 · interne (déclarée) · Audit45 · La réfutation sélective n’emploie qu’une clause quaternaire, qui contient un pivot de scission. Les quarante-deux étapes et les trente-deux axiomes sont dans le cône du vide.

Preuve relue `80dcecaf2c0d1d2a29ce0d9e8656938827cf3baa422110eccc05e42c7e55f7a4` · Compte rendu `depot:CYC-0045/audit` (`81338a35f231999f224d2f5bb34987020d001efe24aedfe6071bb8959f17ba06`)

## C-346

DIMACS par occurrences, noms publics fournis, arêtes parallèles permises, clause et conjonction vides admises.

L’orientation d’une arête satisfait une extrémité. Un arbre requiert et accepte une clause marquée, un cycle avec ses branches peut satisfaire tous ses sommets.

Version 1 · direction-pnp · `depot:CYC-0047/audit` · `depot:CYC-0047/demonstration` · [direct.py](../../laboratoire/07_EXPERIMENTS/CYC-0047/direct.py) · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0047/oracle.json) · `depot:CYC-0047/formalisation`

Relecture de C-346@1 · interne (déclarée) · audit47 · L’audit a vérifié cette portée de la démonstration ainsi que la correspondance des programmes avec ses hypothèses.

Preuve relue `4916704f5d560f490fc371406f4718515972b5ebcda1bc29ad241c054ef1ca92` · Compte rendu `depot:CYC-0047/audit` (`225462217b639a2cac6e62c4225f1a6a38b16fb77b9d712ebee36f630c576246`)

## C-347

r,h≥1, mêmes octets et ports, même possibilité de réutiliser un plan. RAM sur identifiants décodés avec hachage amorti en moyenne, coût des caractères du DIMACS à ajouter.

Chaque résolvant transfère au plus deux littéraux publics. La voie directe visite les incidences en temps linéaire et produit le même multiensemble de clauses. Les verdicts concordent sur les fichiers et sur tous les mots de T(9,5).

Version 1 · direction-pnp · `depot:CYC-0047/audit` · `depot:CYC-0047/demonstration` · [projection.py](../../laboratoire/07_EXPERIMENTS/CYC-0047/projection.py) · [direct.py](../../laboratoire/07_EXPERIMENTS/CYC-0047/direct.py) · [mesures.py](../../laboratoire/07_EXPERIMENTS/CYC-0047/mesures.py) · [couts.json](../../laboratoire/07_EXPERIMENTS/CYC-0047/couts.json) · [chronos.json](../../laboratoire/07_EXPERIMENTS/CYC-0047/chronos.json) · [arbres-r9-h5.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0047/arbres-r9-h5.cnf) · `depot:CYC-0047/experience` · `depot:CYC-0047/journal-lean`

Relecture de C-347@1 · interne (déclarée) · audit47 · L’audit a vérifié cette portée de la démonstration ainsi que la correspondance des programmes avec ses hypothèses.

Preuve relue `4916704f5d560f490fc371406f4718515972b5ebcda1bc29ad241c054ef1ca92` · Compte rendu `depot:CYC-0047/audit` (`225462217b639a2cac6e62c4225f1a6a38b16fb77b9d712ebee36f630c576246`)

## C-348

Hors de T(r,h), pour l’algorithme concret de CYC-0047, sans borne sur le nombre de ports distincts par arbre.

Un chemin enraciné à une extrémité porte un port distinct par sommet. Les transferts successifs déplacent t(t−1)/2 littéraux, tandis que la sortie ne contient que t littéraux.

Version 1 · direction-pnp · `depot:CYC-0047/audit` · `depot:CYC-0047/demonstration` · [projection.py](../../laboratoire/07_EXPERIMENTS/CYC-0047/projection.py) · [CYC-0047-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0047-reponse.md)

Relecture de C-348@1 · interne (déclarée) · audit47 · L’audit a vérifié cette portée de la démonstration ainsi que la correspondance des programmes avec ses hypothèses.

Preuve relue `4916704f5d560f490fc371406f4718515972b5ebcda1bc29ad241c054ef1ca92` · Compte rendu `depot:CYC-0047/audit` (`225462217b639a2cac6e62c4225f1a6a38b16fb77b9d712ebee36f630c576246`)

## C-349

Fonctions distinctes en DAG B₂ non uniformes, portes à deux entrées arbitraires, profondeur et partage libres, constantes gratuites, sortie sur fil. V est le cardinal de la boule de taille minimale ≤M. Le triple de coordonnées I est fixé. Les degrés sont nuls hors masque, les cibles s=M+1 restent accessibles. La différence K−W est 2∑min(p_t,q_t,128−p_t,128−q_t). Les prix pondérés du reste entier se somment avec |ρ|/(8V), les sommes signées avec ρ/(8V).

Un unique tri croissant des deux côtés réalise simultanément les huit optima de seuil. Tout appariement respecte le majorant du réarrangement. Les tests distinguent les trois opérations.

Version 1 · Direction-PNE · `depot:CYC-0048/demonstration` · `depot:CYC-0048/formalisation` · `depot:CYC-0048/critique` · [CYC-0048-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0048-reponse.md) · `depot:CYC-0048/experience` · [CYC-0048-ecarts.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt) · `depot:CYC-0048/audit`

Relecture de C-349@1 · interne (déclarée) · Interne-CYC48-audit · Les huit seuils donnent le coût minimal entre parités et conservent les signes dans le solde.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu `depot:CYC-0048/audit` (`a08add93bd2c9a98c7f40adc46096c2b6fd0c1d09aa3c9c42e85f461f4348af3`)

Relecture de C-349@1 · non renseignée (déclarée) · Contre-audit communiqué par l’utilisateur · Identités de seuil vérifiées à la main et appariements testés sur 3 000 cas.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) (`a3da96f5eb32d254f41002e4874f3dd12d7f0afd76f284997bd4339eb55f4f55`)

## C-350

Fonctions distinctes en DAG B₂ non uniformes, portes à deux entrées arbitraires, profondeur et partage libres, constantes gratuites, sortie sur fil. V est le cardinal de la boule de taille minimale ≤M. Le triple de coordonnées I est fixé. d entier positif. Toute sélection par I de ce secteur et son prix pondéré masqué vérifient le même plafond. Pour d=1, 1/392 à 49 et 1/442 à 52. Pour d=o(n^{3/4}), erreur o(n⁻¹ᐟ²), aux rayons prescrits et pour tout fond disjoint.

Aucun monôme de degré ≥4 ne peut couvrir I à dérivée constante. Compter d²(m−2) triples par bloc de m variables, sommer sur les blocs disjoints et utiliser la symétrie de P avant filtrage.

Version 1 · Direction-PNE · `depot:CYC-0048/demonstration` · `depot:CYC-0048/formalisation` · `depot:CYC-0048/critique` · [CYC-0048-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0048-reponse.md) · `depot:CYC-0048/experience` · `depot:CYC-0048/audit`

Relecture de C-350@1 · interne (déclarée) · Interne-CYC48-audit · Le double comptage porte sur des triples qui touchent deux compléments disjoints, avant sélection par I.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu `depot:CYC-0048/audit` (`a08add93bd2c9a98c7f40adc46096c2b6fd0c1d09aa3c9c42e85f461f4348af3`)

Relecture de C-350@1 · non renseignée (déclarée) · Contre-audit communiqué par l’utilisateur · Double comptage (1) vérifié et contrôle du critère de dérivée sur des formes à huit variables.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) (`a3da96f5eb32d254f41002e4874f3dd12d7f0afd76f284997bd4339eb55f4f55`)

## C-351

Fonctions distinctes en DAG B₂ non uniformes, portes à deux entrées arbitraires, profondeur et partage libres, constantes gratuites, sortie sur fil. V est le cardinal de la boule de taille minimale ≤M. Le triple de coordonnées I est fixé. 64 types, cœur effectif de 17 variables, rayon local 6→7, 30 feuilles du fond, deux fictives. L=binom(46,14)binom(32,2)·2³⁰e*₃₀. Au total le prix libre de toutes les fortes résiduelles de CYC-0043 est ≤E₄₃−336λ. À traitement identique des autres termes, le score réel relève la borne basse de 968λ et abaisse la borne haute de 360λ.

Recalcul des 65536 tailles minimales quaternaires, puis des huit voisins et des classes. Le transport coûte 43 portes et les familles sont séparées par leurs coordonnées extérieures mixtes.

Version 1 · Direction-PNE · `depot:CYC-0048/demonstration` · `depot:CYC-0048/experience` · [CYC-0048-ecarts.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt) · [ecarts_degres_residu.py](../../laboratoire/07_EXPERIMENTS/ecarts_degres_residu.py) · `depot:CYC-0048/formalisation` · `depot:CYC-0048/audit`

Relecture de C-351@1 · interne (déclarée) · Interne-CYC48-audit · Les effectifs et les trois prix du panel sont reproduits au rayon 49.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu `depot:CYC-0048/audit` (`a08add93bd2c9a98c7f40adc46096c2b6fd0c1d09aa3c9c42e85f461f4348af3`)

Relecture de C-351@1 · non renseignée (déclarée) · Contre-audit communiqué par l’utilisateur · Coûts quaternaires, six lignes, effectifs et sommes recalculés. Greffe testée sur cinq entrées pour les cas vérifiables.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) (`a3da96f5eb32d254f41002e4874f3dd12d7f0afd76f284997bd4339eb55f4f55`)

## C-352

Fonctions distinctes en DAG B₂ non uniformes, portes à deux entrées arbitraires, profondeur et partage libres, constantes gratuites, sortie sur fil. V est le cardinal de la boule de taille minimale ≤M. Le triple de coordonnées I est fixé. Au repère n=M=49, classe entière sur 256 positions, avec le même masque initial R et le même seuil fort que CYC-0043.

Dans la classe réelle de différence h=23, après la greffe de 43 portes, N=188, C=W=T=K=208. Les huit types de ce profil sont inclus dans la borne de population par deux monômes.

Version 1 · Direction-PNE · `depot:CYC-0048/demonstration` · `depot:CYC-0048/experience` · [CYC-0048-ecarts.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt) · [ecarts_degres_residu.py](../../laboratoire/07_EXPERIMENTS/ecarts_degres_residu.py) · `depot:CYC-0048/critique` · `depot:CYC-0048/audit`

Relecture de C-352@1 · interne (déclarée) · Interne-CYC48-audit · La classe réelle h=23 sature K avec un degré non nul et un bloc de 17 variables.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu `depot:CYC-0048/audit` (`a08add93bd2c9a98c7f40adc46096c2b6fd0c1d09aa3c9c42e85f461f4348af3`)

Relecture de C-352@1 · non renseignée (déclarée) · Contre-audit communiqué par l’utilisateur · Profils des classes h=23, 27 et 111 reproduits. La classe réelle h=23 conserve toute la capacité.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) (`a3da96f5eb32d254f41002e4874f3dd12d7f0afd76f284997bd4339eb55f4f55`)

## C-353

Fonctions distinctes en DAG B₂ non uniformes, portes à deux entrées arbitraires, profondeur et partage libres, constantes gratuites, sortie sur fil. V est le cardinal de la boule de taille minimale ≤M. Le triple de coordonnées I est fixé. H = secteur des deux monômes après retrait, U = autres sources fortes à triple dans un même bloc. P_D compte les sources fortes réparties ou avec une fictive. Les degrés nuls des sources à au moins deux fictives sont compris à zéro. Les termes issus des faibles et des exclus retrouvent chacun leur budget pour le passage entier.

Appliquer le plafond au R non filtré avant de retirer les 8432λ sources du panel qui sont toutes dans le secteur. Les constantes de CYC-0043 et le plafond dirigé sur λ laissent une marge strictement supérieure au seuil affiché. La valeur effective de P_D+Z_U reste inconnue.

Version 1 · Direction-PNE · `depot:CYC-0048/demonstration` · `depot:CYC-0048/formalisation` · `depot:CYC-0048/critique` · [CYC-0048-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0048-reponse.md) · `depot:CYC-0048/audit`

Relecture de C-353@1 · interne (déclarée) · Interne-CYC48-audit · Le budget résiduel et la marge suffisante sont distingués de la valeur inconnue du reste.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu `depot:CYC-0048/audit` (`a08add93bd2c9a98c7f40adc46096c2b6fd0c1d09aa3c9c42e85f461f4348af3`)

Relecture de C-353@1 · non renseignée (déclarée) · Contre-audit communiqué par l’utilisateur · Centre, marges et formules (2) à (6) vérifiés. Les deux plafonds historiques indiqués viennent de contre-audits antérieurs.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) (`a3da96f5eb32d254f41002e4874f3dd12d7f0afd76f284997bd4339eb55f4f55`)

## C-354

Fonctions distinctes en DAG B₂ non uniformes, portes à deux entrées arbitraires, profondeur et partage libres, constantes gratuites, sortie sur fil. V est le cardinal de la boule de taille minimale ≤M. Le triple de coordonnées I est fixé. s pair suffisamment grand. À 49 prendre s=46. Pour chaque c≥1, 0<β≤1/4 fixés, à toute longueur assez grande prendre s pair voisin de n/4. Aucune borne inférieure sur le degré de basculement ni sur le poids de cette famille dans V n’est revendiquée.

Prendre le produit de clauses OU sur des paires disjointes. Les facteurs évités par les trois pivots doivent tous valoir un pour que la dérivée soit un. Le monôme plein impose la non-constance pour s>3. Un fond disjoint de coût exact donne la couche prescrite.

Version 1 · Direction-PNE · `depot:CYC-0048/demonstration` · `depot:CYC-0048/formalisation` · `depot:CYC-0048/critique` · `depot:CYC-0048/experience` · [CYC-0048-ecarts.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt) · `depot:CYC-0048/audit`

Relecture de C-354@1 · interne (déclarée) · Interne-CYC48-audit · Le témoin à clauses disjointes a le coût prescrit et atteste la limite du critère de constance.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu `depot:CYC-0048/audit` (`a08add93bd2c9a98c7f40adc46096c2b6fd0c1d09aa3c9c42e85f461f4348af3`)

Relecture de C-354@1 · non renseignée (déclarée) · Contre-audit communiqué par l’utilisateur · Produit de clauses OU vérifié à dix variables et témoin relu. La masse de ces sources reste inconnue.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) (`a3da96f5eb32d254f41002e4874f3dd12d7f0afd76f284997bd4339eb55f4f55`)

## C-355

Fonctions distinctes en DAG B₂ non uniformes, portes à deux entrées arbitraires, profondeur et partage libres, constantes gratuites, sortie sur fil. V est le cardinal de la boule de taille minimale ≤M. Le triple de coordonnées I est fixé. b entier entre 3 et n, somme de j=0 à 3. Cette enveloppe vaut aussi pour P_D. Au calendrier, pour chaque c et β admissibles fixés, b=min(n,⌊log₂(M+3)⌋)−1 est admissible à toutes grandes longueurs et la borne est ≤1−β³+o(1).

Les triples de dérivée non constante forment la 3-ombre des monômes de degré ≥4. L’itération du théorème de Kruskal–Katona borne le nombre de supports cliques. Encoder la famille des triples et les coefficients libres ; puis compter sur R avant choix de I. L’estimation de volume ne fournit aucun progrès numérique à 49 et 52 pour cette borne particulière.

Version 1 · Direction-PNE · `depot:CYC-0048/demonstration` · `depot:CYC-0048/formalisation` · `depot:CYC-0048/critique` · [CYC-0048-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0048-reponse.md) · `depot:CYC-0048/audit`

Relecture de C-355@1 · interne (déclarée) · Interne-CYC48-audit · Le décompte par ombre des supports et l’asymptotique ont été examinés au même rayon.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu `depot:CYC-0048/audit` (`a08add93bd2c9a98c7f40adc46096c2b6fd0c1d09aa3c9c42e85f461f4348af3`)

Relecture de C-355@1 · non renseignée (déclarée) · Contre-audit communiqué par l’utilisateur · Codage par cliques vérifié et contrôlé sur les hypergraphes à six points. Le théorème invoqué a été repris de mémoire.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) (`a3da96f5eb32d254f41002e4874f3dd12d7f0afd76f284997bd4339eb55f4f55`)

## C-356

Fonctions distinctes en DAG B₂ non uniformes, portes à deux entrées arbitraires, profondeur et partage libres, constantes gratuites, sortie sur fil. V est le cardinal de la boule de taille minimale ≤M. Le triple de coordonnées I est fixé. e_n compte les arbres ET/OU monotones réduits de racine ET. À 49 le déficit inconditionnel garanti par ces deux volumes est >2⁻³⁰³. Ne pas le soustraire deux fois à une enveloppe qui réserve déjà la boule intérieure.

Déplier uniquement la première visite d’une porte du DAG complété à M portes utiles. Encoder les autres visites par des références et les feuilles initiales par des fils. Les arbres unates en lecture unique sont dans la boule intérieure.

Version 1 · Direction-PNE · `depot:CYC-0048/exploration-c` · `depot:CYC-0048/demonstration` · `depot:CYC-0048/formalisation` · `depot:CYC-0048/critique` · `depot:CYC-0048/experience` · `depot:CYC-0048/audit`

Relecture de C-356@1 · interne (déclarée) · Interne-CYC48-audit · Le codage des DAG et la réserve intérieure fournissent bien les deux bornes de volume.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu `depot:CYC-0048/audit` (`a08add93bd2c9a98c7f40adc46096c2b6fd0c1d09aa3c9c42e85f461f4348af3`)

Relecture de C-356@1 · non renseignée (déclarée) · Contre-audit communiqué par l’utilisateur · Codage du volume relu et comparaisons entières du §5 reproduites.

Preuve relue `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232` · Compte rendu [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) (`a3da96f5eb32d254f41002e4874f3dd12d7f0afd76f284997bd4339eb55f4f55`)

## C-357

B₂, n=M=49. Les arrondis portent sur les plafonds historiques de C-353. Le solde et la masse effective de H restent inconnus.

Soustraire du demi-seuil 0,00432080436 le majorant du centre, puis 1/392. Les valeurs obtenues sont 0,003080416226055011… et 0,000529395817891746….

Version 1 · Direction-PNE · [2026-11-28-contre-audit-du-budget-de-c238.md](../../fiches/2026-11-28-contre-audit-du-budget-de-c238.md) · [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) · `depot:CYC-0048/demonstration`

## C-358

B₂, n entier au moins 4. q=min(n,⌊log₂(M+3)⌋), b entier entre 3 et n. Le résultat porte sur le plafond de masse des dérivées constantes ramené à V.

Balayage en entiers des n admissibles avec A=binom(n,3)+Σ_{j=0}³binom(n,j). Tester A+2^b<2^q. Le premier b libre existe si A+8<2^q. Les deux premiers n libres admettent aussi b=q−2.

Version 1 · Direction-PNE · [2026-11-28-contre-audit-du-budget-de-c238.md](../../fiches/2026-11-28-contre-audit-du-budget-de-c238.md) · [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) · `depot:CYC-0048/demonstration`

## C-359

Extension aux noyaux unaires de la substitution utilisée en C-351. Circuits DAG B₂, constantes gratuites et sortie sur fil.

La négation unaire et NAND ont chacune taille minimale un. Le noyau du panel de C-351 reste multivarié.

Version 1 · Direction-PNE · [2026-11-28-contre-audit-du-budget-de-c238.md](../../fiches/2026-11-28-contre-audit-du-budget-de-c238.md) · [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) · `depot:CYC-0048/demonstration`

## C-360

Cycle signé simple contradictoire, k ≥ 3, gardes privées de la spécification, clauses comptées ensemblistement. DAG de résolution binaire exacte non tautologique sans affaiblissement, largeur globale au plus quatre, cône du vide.

Le calcul des quatre unités ne demande qu’une quaternaire par groupe. Une restriction par groupe laisse le résidu ternaire indérivable en largeur trois sur des supports disjoints. Les affectations témoins de chaque retrait sont constructives.

Version 1 · Direction49 · `depot:CYC-0049/demonstration` · `depot:CYC-0049/formalisation` · `depot:CYC-0049/audit` · [retraits.json](../../laboratoire/07_EXPERIMENTS/CYC-0049/retraits.json)

Relecture de C-360@1 · interne (déclarée) · Audit49 · Le calcul des quatre unités ne demande qu’une quaternaire par groupe. Une restriction par groupe laisse le résidu ternaire indérivable en largeur trois sur des supports disjoints. Les affectations témoins de chaque retrait sont constructives.

Preuve relue `d91c72b1f9526d5fdc74f9392c08ab04aee8aaebba76fa43d7e02c7ec1efc9cc` · Compte rendu `depot:CYC-0049/audit` (`dec44303306b4ab259130d6df0c255eaf2d39b22e2aa76207f837dd877cbeccc`)

## C-361

Deux moitiés vraies indépendamment du pivot lorsque les axes du bloc sont au repos. Famille de signature −+−+, k ≥ 3. Même mesure des quaternaires dans le cône.

Les restrictions d’obligations distinctes ont exactement un nom libre en commun. Aucune clause admissible de quatre littéraux ne peut servir de témoin à deux restrictions. La construction bloc par bloc atteint 2k.

Version 1 · Direction49 · `depot:CYC-0049/demonstration` · `depot:CYC-0049/critique` · `depot:CYC-0049/audit` · [cycle3-pivot.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0049/temoins/cycle3-pivot.cnf) · [cycle3-pivot.preuve.json](../../laboratoire/07_EXPERIMENTS/CYC-0049/temoins/cycle3-pivot.preuve.json)

Relecture de C-361@1 · interne (déclarée) · Audit49 · Les restrictions d’obligations distinctes ont exactement un nom libre en commun. Aucune clause admissible de quatre littéraux ne peut servir de témoin à deux restrictions. La construction bloc par bloc atteint 2k.

Preuve relue `d91c72b1f9526d5fdc74f9392c08ab04aee8aaebba76fa43d7e02c7ec1efc9cc` · Compte rendu `depot:CYC-0049/audit` (`dec44303306b4ab259130d6df0c255eaf2d39b22e2aa76207f837dd877cbeccc`)

## C-362

Présentation mélangée, renommée et complémentée de façon cohérente. Temps de découverte moyen linéaire sur mots machine avec tables de hachage. Le nombre de résolutions compte le constructeur du cycle.

40 étapes par cœur, 7 par garde et 2k − 1 pour le verdict. Le vérificateur recalcule chaque étape et retrouve ces nombres dans les ancêtres du vide. Le banc inclut toutes les partitions de six obligations.

Version 1 · Direction49 · `depot:CYC-0049/experience` · `depot:CYC-0049/audit` · [partage.py](../../laboratoire/07_EXPERIMENTS/CYC-0049/partage.py) · [essai49.py](../../laboratoire/07_EXPERIMENTS/CYC-0049/essai49.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0049/mesures.json)

Relecture de C-362@1 · interne (déclarée) · Audit49 · 40 étapes par cœur, 7 par garde et 2k − 1 pour le verdict. Le vérificateur recalcule chaque étape et retrouve ces nombres dans les ancêtres du vide. Le banc inclut toutes les partitions de six obligations.

Preuve relue `3b680f5b49a87ed4ad381093d25d39edac4ac33ad8adc6e407f8910fda58ba0e` · Compte rendu `depot:CYC-0049/audit` (`dec44303306b4ab259130d6df0c255eaf2d39b22e2aa76207f837dd877cbeccc`)

## C-363

Identification d’un pivot interne dans les 2k blocs, même système de résolution et toutes clauses de la formule indispensables.

Le pivot neutre global est partagé dans les deux moitiés d’une cellule par chacun des 2k blocs. La borne inférieure reste 2k.

Version 1 · Direction49 · `depot:CYC-0049/demonstration` · `depot:CYC-0049/audit` · [cycle3-pivot.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0049/temoins/cycle3-pivot.cnf) · [cycle3-pivot.preuve.json](../../laboratoire/07_EXPERIMENTS/CYC-0049/temoins/cycle3-pivot.preuve.json)

Relecture de C-363@1 · interne (déclarée) · Audit49 · Le pivot neutre global est partagé dans les deux moitiés d’une cellule par chacun des 2k blocs. La borne inférieure reste 2k.

Preuve relue `d91c72b1f9526d5fdc74f9392c08ab04aee8aaebba76fa43d7e02c7ec1efc9cc` · Compte rendu `depot:CYC-0049/audit` (`dec44303306b4ab259130d6df0c255eaf2d39b22e2aa76207f837dd877cbeccc`)

## C-364

DAG booléens non uniformes B₂ à portes binaires arbitraires, sorties sur fil, constantes gratuites, profondeur et partage libres. V=V_M compte les fonctions distinctes de taille minimale au plus M, A_k la masse au dénominateur V des fonctions de taille exacte M à k coordonnées essentielles. 3≤t≤k, M−k+t≥1. Les moyennes se prennent sur tous les triples de t entrées, pour le signe de la parité de la face moyenné sur les coordonnées restantes. Le poids de la source sélectionnée est j_I/8 entre zéro et un.

Compter les fils supprimés par restriction, appliquer la convexité de la partie négative et utiliser la symétrie avant la sélection des triples.

Version 1 · Direction-PNE · `depot:CYC-0050/exploration-b` · `depot:CYC-0050/demonstration` · `depot:CYC-0050/formalisation` · `depot:CYC-0050/critique` · [CYC-0050-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0050-reponse.md) · `depot:CYC-0050/audit`

Relecture de C-364@1 · interne (déclarée) · Interne-CYC50-audit · Compter les fils supprimés par restriction, appliquer la convexité de la partie négative et utiliser la symétrie avant la sélection des triples.

Preuve relue `89653f44ffb134f10d65e2d9ceae106a1ea59f991a81374d64f265b66f21ca2a` · Compte rendu `depot:CYC-0050/audit` (`68d68021b2838a1666af6084e3a199af5ca7824e47f9e54c46d8483844c0597b`)

## C-365

DAG booléens non uniformes B₂ à portes binaires arbitraires, sorties sur fil, constantes gratuites, profondeur et partage libres. V=V_M compte les fonctions distinctes de taille minimale au plus M, A_k la masse au dénominateur V des fonctions de taille exacte M à k coordonnées essentielles. Toutes les fonctions de la boule à cinq entrées. Son prix est la moyenne sur les dix triples des (−q_I)₊. Le transport par restriction à n=M=49 donne les coefficients 3/5, 184/245 et 69/98 pour les supports k=49,48,47.

Deux parcours de DAG normalisés, l’expérience qui vérifie les témoins et le calcul indépendant sur les quatre entrées confirment les maxima.

Version 1 · Direction-PNE · `depot:CYC-0050/demonstration` · `depot:CYC-0050/experience` · [coupes_solde_collectif.cpp](../../laboratoire/07_EXPERIMENTS/coupes_solde_collectif.cpp) · [coupes_solde_collectif.py](../../laboratoire/07_EXPERIMENTS/coupes_solde_collectif.py) · [CYC-0050-coupes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0050-coupes.txt) · `depot:CYC-0050/formalisation` · `depot:CYC-0050/audit`

Relecture de C-365@1 · interne (déclarée) · Interne-CYC50-audit · Deux parcours de DAG normalisés, l’expérience qui vérifie les témoins et le calcul indépendant sur les quatre entrées confirment les maxima.

Preuve relue `89653f44ffb134f10d65e2d9ceae106a1ea59f991a81374d64f265b66f21ca2a` · Compte rendu `depot:CYC-0050/audit` (`68d68021b2838a1666af6084e3a199af5ca7824e47f9e54c46d8483844c0597b`)

## C-366

DAG booléens non uniformes B₂ à portes binaires arbitraires, sorties sur fil, constantes gratuites, profondeur et partage libres. V=V_M compte les fonctions distinctes de taille minimale au plus M, A_k la masse au dénominateur V des fonctions de taille exacte M à k coordonnées essentielles. Les sources sont groupées par support avant les filtres par triple. Un code réintroduit une table binaire normalisée par substitution dans une fonction de la boule intérieure.

Distinguer les codes alignés et les codes utilisant une fictive. Compter les trois marques possibles pour k=46 et choisir une paire sœur fixe dans l’arbre du code à support plein.

Version 1 · Direction-PNE · `depot:CYC-0050/demonstration` · `depot:CYC-0050/formalisation` · `depot:CYC-0050/critique` · [CYC-0050-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0050-reponse.md) · `depot:CYC-0050/experience` · [CYC-0050-coupes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0050-coupes.txt) · `depot:CYC-0050/audit`

Relecture de C-366@1 · interne (déclarée) · Interne-CYC50-audit · Distinguer les codes alignés et les codes utilisant une fictive. Compter les trois marques possibles pour k=46 et choisir une paire sœur fixe dans l’arbre du code à support plein.

Preuve relue `89653f44ffb134f10d65e2d9ceae106a1ea59f991a81374d64f265b66f21ca2a` · Compte rendu `depot:CYC-0050/audit` (`68d68021b2838a1666af6084e3a199af5ca7824e47f9e54c46d8483844c0597b`)

## C-367

DAG booléens non uniformes B₂ à portes binaires arbitraires, sorties sur fil, constantes gratuites, profondeur et partage libres. V=V_M compte les fonctions distinctes de taille minimale au plus M, A_k la masse au dénominateur V des fonctions de taille exacte M à k coordonnées essentielles. Toutes les fortes résiduelles après les retraits de CYC-0048. Le gain numérique se compare à [−1,1]. Une amélioration stricte sur chaque ancien rayon symbolique n’est pas garantie.

Réintégrer les supports, réserver les images de coût exact 48 et les deux contractions distinctes de chaque arbre plein à 48 portes, puis optimiser sous α+ΣA_k=1.

Version 1 · Direction-PNE · `depot:CYC-0050/demonstration` · `depot:CYC-0050/formalisation` · `depot:CYC-0050/critique` · [CYC-0050-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0050-reponse.md) · `depot:CYC-0050/experience` · [CYC-0050-coupes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0050-coupes.txt) · `depot:CYC-0050/audit`

Relecture de C-367@1 · interne (déclarée) · Interne-CYC50-audit · Réintégrer les supports, réserver les images de coût exact 48 et les deux contractions distinctes de chaque arbre plein à 48 portes, puis optimiser sous α+ΣA_k=1.

Preuve relue `d9bd4c81d2b4ee35bf9b73a78ee850748c84d3672337a0c30c3250b29e63ad32` · Compte rendu `depot:CYC-0050/audit` (`68d68021b2838a1666af6084e3a199af5ca7824e47f9e54c46d8483844c0597b`)

## C-368

DAG booléens non uniformes B₂ à portes binaires arbitraires, sorties sur fil, constantes gratuites, profondeur et partage libres. V=V_M compte les fonctions distinctes de taille minimale au plus M, A_k la masse au dénominateur V des fonctions de taille exacte M à k coordonnées essentielles. Les masques équivariants et les coefficients j/8∈[0,1] respectent cette enveloppe après moyenne. Le gain garanti ne suffit pas au seuil de C-238.

Le pré-calcul des mintermes de ℓ blocs et le calcul d’un cubique coûtent o(M). Chaque modification supplémentaire coûte ℓ portes. La majoration de la distance relative par les dérivées triples donne le déficit pour chaque fonction.

Version 1 · Direction-PNE · `depot:CYC-0050/demonstration` · `depot:CYC-0050/formalisation` · `depot:CYC-0050/critique` · `depot:CYC-0050/experience` · [CYC-0050-coupes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0050-coupes.txt) · `depot:CYC-0050/audit`

Relecture de C-368@1 · interne (déclarée) · Interne-CYC50-audit · Le pré-calcul des mintermes de ℓ blocs et le calcul d’un cubique coûtent o(M). Chaque modification supplémentaire coûte ℓ portes. La majoration de la distance relative par les dérivées triples donne le déficit pour chaque fonction.

Preuve relue `89653f44ffb134f10d65e2d9ceae106a1ea59f991a81374d64f265b66f21ca2a` · Compte rendu `depot:CYC-0050/audit` (`68d68021b2838a1666af6084e3a199af5ca7824e47f9e54c46d8483844c0597b`)

## C-369

DAG booléens non uniformes B₂ à portes binaires arbitraires, sorties sur fil, constantes gratuites, profondeur et partage libres. V=V_M compte les fonctions distinctes de taille minimale au plus M, A_k la masse au dénominateur V des fonctions de taille exacte M à k coordonnées essentielles. Tous les rayons où le masque du reste est équivariant. Les degrés comptent toutes les adresses et tous les triples avec multiplicité. Si un ordre de rôles est transporté, utiliser les degrés pondérés par le masque moyen conditionnel au triple image. X est le solde au triple fixé.

La correction sur I inverse la seule dérivée triple correspondante dans Q. Le changement de variable par permutation identifie la moyenne sur les triples au triple fixé.

Version 1 · Direction-PNE · `depot:CYC-0050/exploration-a` · `depot:CYC-0050/demonstration` · `depot:CYC-0050/formalisation` · `depot:CYC-0050/critique` · `depot:CYC-0050/audit`

Relecture de C-369@1 · interne (déclarée) · Interne-CYC50-audit · La correction sur I inverse la seule dérivée triple correspondante dans Q. Le changement de variable par permutation identifie la moyenne sur les triples au triple fixé.

Preuve relue `89653f44ffb134f10d65e2d9ceae106a1ea59f991a81374d64f265b66f21ca2a` · Compte rendu `depot:CYC-0050/audit` (`68d68021b2838a1666af6084e3a199af5ca7824e47f9e54c46d8483844c0597b`)

## C-370

DAG booléens non uniformes B₂ à portes binaires arbitraires, sorties sur fil, constantes gratuites, profondeur et partage libres. V=V_M compte les fonctions distinctes de taille minimale au plus M, A_k la masse au dénominateur V des fonctions de taille exacte M à k coordonnées essentielles. Assertion structurelle avant retraits. Son emploi pour limiter toutes les sources aux supports pleins écarterait sans preuve les fonctions ayant une fictive extérieure au triple.

Le panel audité C-351 comporte deux coordonnées fictives extérieures et un bloc commun de 17 variables. La classe réelle h=23 a même des sources fortes de degré strictement positif.

Version 1 · Direction-PNE · `depot:CYC-0050/confrontation` · `depot:CYC-0048/demonstration` · `depot:CYC-0050/demonstration` · `depot:CYC-0050/critique` · `depot:CYC-0050/audit`

Relecture de C-370@1 · interne (déclarée) · Interne-CYC50-audit · Le panel audité C-351 comporte deux coordonnées fictives extérieures et un bloc commun de 17 variables. La classe réelle h=23 a même des sources fortes de degré strictement positif.

Preuve relue `89653f44ffb134f10d65e2d9ceae106a1ea59f991a81374d64f265b66f21ca2a` · Compte rendu `depot:CYC-0050/audit` (`68d68021b2838a1666af6084e3a199af5ca7824e47f9e54c46d8483844c0597b`)

## C-371

Cycle CYC-0049 de k ≥ 3 liaisons. Résolution binaire exacte en DAG de largeur globale ≤4 sans tautologie ni affaiblissement. Coût mesuré par étiquettes quaternaires distinctes dans le cône de la racine vide désignée.

Circle51.coeurs_partages utilise shared_lower et Construction.shared_upper sur le même DAG. Le terme conjoint vérifie directement la cible autonome gelée.

Version 1 · Direction51 · `depot:CYC-0051/source-lean` · `depot:CYC-0051/cible-lean` · `depot:CYC-0051/journal-lean` · `depot:CYC-0051/audit`

Relecture de C-371@1 · interne (déclarée) · Audit51 · Circle51.coeurs_partages utilise shared_lower et Construction.shared_upper sur le même DAG. Le terme conjoint vérifie directement la cible autonome gelée.

Preuve relue `a7a9b0e768c17f002d57036fa9b13597c6cbbcd54d69bd6c93a8712a017e897c` · Compte rendu `depot:CYC-0051/audit` (`fbf50c269e912b7a4c7153c4440eb88c808cfa93b48d6ad76955568186dd283e`)

CYC-0051, source vérifiée par Lean 4.24.0, audit du 28 novembre 2026. CYC-0049 fournit la construction de référence.

## C-372

Cycle CYC-0049 de k ≥ 3 liaisons. Résolution binaire exacte en DAG de largeur globale ≤4 sans tautologie ni affaiblissement. Coût mesuré par étiquettes quaternaires distinctes dans le cône de la racine vide désignée.

Circle51.pivot_neutre combine la séparation par support à intersection singleton et les deux tours constructifs du cercle.

Version 1 · Direction51 · `depot:CYC-0051/source-lean` · `depot:CYC-0051/cible-lean` · `depot:CYC-0051/journal-lean` · `depot:CYC-0051/audit`

Relecture de C-372@1 · interne (déclarée) · Audit51 · Circle51.pivot_neutre combine la séparation par support à intersection singleton et les deux tours constructifs du cercle.

Preuve relue `a7a9b0e768c17f002d57036fa9b13597c6cbbcd54d69bd6c93a8712a017e897c` · Compte rendu `depot:CYC-0051/audit` (`fbf50c269e912b7a4c7153c4440eb88c808cfa93b48d6ad76955568186dd283e`)

CYC-0051, source vérifiée par Lean 4.24.0, audit du 28 novembre 2026. CYC-0049 fournit la construction de référence.

## C-373

Cycle CYC-0049 de k ≥ 3 liaisons. Résolution binaire exacte en DAG de largeur globale ≤4 sans tautologie ni affaiblissement. Coût mesuré par étiquettes quaternaires distinctes dans le cône de la racine vide désignée.

Le noyau vérifie les calculs sur table et les théorèmes LocalG.axiom_mem, LocalG.closed, LocalG.empty_not_mem ainsi que leur conséquence sur les ancêtres d’un DAG admissible.

Version 1 · Direction51 · `depot:CYC-0051/source-lean` · `depot:CYC-0051/journal-lean` · `depot:CYC-0051/audit` · [Obstruction.lean](../../laboratoire/06_LEAN/CYC-0051/Obstruction.lean)

Relecture de C-373@1 · interne (déclarée) · Audit51 · Le noyau vérifie les calculs sur table et les théorèmes LocalG.axiom_mem, LocalG.closed, LocalG.empty_not_mem ainsi que leur conséquence sur les ancêtres d’un DAG admissible.

Preuve relue `a7a9b0e768c17f002d57036fa9b13597c6cbbcd54d69bd6c93a8712a017e897c` · Compte rendu `depot:CYC-0051/audit` (`fbf50c269e912b7a4c7153c4440eb88c808cfa93b48d6ad76955568186dd283e`)

CYC-0051, source vérifiée par Lean 4.24.0, audit du 28 novembre 2026. CYC-0049 fournit la construction de référence.

## C-374

Cycle CYC-0049 de k ≥ 3 liaisons. Résolution binaire exacte en DAG de largeur globale ≤4 sans tautologie ni affaiblissement. Coût mesuré par étiquettes quaternaires distinctes dans le cône de la racine vide désignée.

Pour k=3 et g=2, placer les six obligations dans le seul groupe zéro permet de reprendre un DAG de coût au plus un malgré la présence des axiomes du cœur inutilisé.

Version 1 · Direction51 · `depot:CYC-0051/critique` · `depot:CYC-0051/source-lean` · `depot:CYC-0051/audit`

Relecture de C-374@1 · interne (déclarée) · Audit51 · Pour k=3 et g=2, placer les six obligations dans le seul groupe zéro permet de reprendre un DAG de coût au plus un malgré la présence des axiomes du cœur inutilisé.

Preuve relue `25f12ded47f934a8787701e125f787be746803f2c741b14cfebcc05a4227df40` · Compte rendu `depot:CYC-0051/audit` (`fbf50c269e912b7a4c7153c4440eb88c808cfa93b48d6ad76955568186dd283e`)

## C-375

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Tous les graphes de basculements M→M+1 du cycle, avec coefficients masqués. Le gain sur la variation est deux fois le poids apparié.

Sur une arête du triple I, q_I(F)=−q_I(G) indépendamment de son adresse. L’identité de variation est atomique et les masses ajoutées sont positives.

Version 1 · Direction-PNE · `depot:CYC-0052/demonstration` · `depot:CYC-0052/exploration-c` · `depot:CYC-0052/critique` · `depot:CYC-0052/formalisation` · `depot:CYC-0052/audit`

Relecture de C-375@1 · interne (déclarée) · Interne-CYC52-audit · Sur une arête du triple I, q_I(F)=−q_I(G) indépendamment de son adresse. L’identité de variation est atomique et les masses ajoutées sont positives.

Preuve relue `53669b34037c54e91e9c08d632141ce46a90f6f78ddd6928298fd441107b2c8e` · Compte rendu `depot:CYC-0052/audit` (`9cf907d57c1b1ad5ab635d302306f7d76bcd31f4a8dc89be1aa0bfc90ed1bf9a`)

## C-376

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Les B_r sont les multiplicités de fonds certifiés en §2 du manuscrit, avec exclusion des fonds historiques en couches pour r=6. Les 4 triples internes sont réunis par cible. La totalité des flux supplémentaires, y compris sur ces mêmes cibles, est réintégrée.

Les tailles exactes sur le DAG donnent la même coupure sur les 256 corrections. La table complète par cible, les deux blocs et la vérification du masque assurent la minoration.

Version 1 · Direction-PNE · `depot:CYC-0052/demonstration` · `depot:CYC-0052/experience` · [annulation_cibles.py](../../laboratoire/07_EXPERIMENTS/annulation_cibles.py) · [CYC-0052-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0052-cibles.txt) · `depot:CYC-0052/critique` · `depot:CYC-0052/formalisation` · [CYC-0052-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0052-reponse.md) · `depot:CYC-0052/audit`

Relecture de C-376@1 · interne (déclarée) · Interne-CYC52-audit · Les tailles exactes sur le DAG donnent la même coupure sur les 256 corrections. La table complète par cible, les deux blocs et la vérification du masque assurent la minoration.

Preuve relue `53669b34037c54e91e9c08d632141ce46a90f6f78ddd6928298fd441107b2c8e` · Compte rendu `depot:CYC-0052/audit` (`9cf907d57c1b1ad5ab635d302306f7d76bcd31f4a8dc89be1aa0bfc90ed1bf9a`)

## C-377

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Fortes résiduelles de CYC-0050, A au dénominateur. U=1495800/1495921 majore toute la variation, L=836797500/1015635527 la seule orientation négative. Les extrémités s’intersectent avec les enveloppes antérieures.

Les nouvelles positives connexes sont disjointes de P_D. Comptabiliser les deux orientations mesurées avant d’allouer le budget de toute la partie non couverte.

Version 1 · Direction-PNE · `depot:CYC-0052/demonstration` · `depot:CYC-0052/experience` · [CYC-0052-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0052-cibles.txt) · `depot:CYC-0052/critique` · [CYC-0052-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0052-reponse.md) · `depot:CYC-0052/formalisation` · `depot:CYC-0052/audit`

Relecture de C-377@1 · interne (déclarée) · Interne-CYC52-audit · Les nouvelles positives connexes sont disjointes de P_D. Comptabiliser les deux orientations mesurées avant d’allouer le budget de toute la partie non couverte.

Preuve relue `53669b34037c54e91e9c08d632141ce46a90f6f78ddd6928298fd441107b2c8e` · Compte rendu `depot:CYC-0052/audit` (`9cf907d57c1b1ad5ab635d302306f7d76bcd31f4a8dc89be1aa0bfc90ed1bf9a`)

## C-378

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Noyaux quaternaires de taille quatre munis d’une tranche b★ et de deux voisins arbres de signes opposés, sur fonds à contrôleur unique. Le plafond de petitesse vise exclusivement le certificat construit.

La section b★ donne la borne inférieure de taille contre tout partage. L’injection à six marqueurs borne la fraction de la boule représentée par ce calcul. Le solde des autres cibles demeure ouvert.

Version 1 · Direction-PNE · `depot:CYC-0052/demonstration` · `depot:CYC-0052/experience` · [annulation_cibles.py](../../laboratoire/07_EXPERIMENTS/annulation_cibles.py) · [CYC-0052-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0052-cibles.txt) · `depot:CYC-0052/critique` · [CYC-0052-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0052-reponse.md) · `depot:CYC-0052/formalisation` · `depot:CYC-0052/audit`

Relecture de C-378@1 · interne (déclarée) · Interne-CYC52-audit · La section b★ donne la borne inférieure de taille contre tout partage. L’injection à six marqueurs borne la fraction de la boule représentée par ce calcul. Le solde des autres cibles demeure ouvert.

Preuve relue `53669b34037c54e91e9c08d632141ce46a90f6f78ddd6928298fd441107b2c8e` · Compte rendu `depot:CYC-0052/audit` (`9cf907d57c1b1ad5ab635d302306f7d76bcd31f4a8dc89be1aa0bfc90ed1bf9a`)

## C-379

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Toute la couche de 10624 fonctions, après filtre fort calculé sur R=S₄. Le dénominateur est 435968 et le contrôle ne fait pas partie du calendrier.

L’énumération exacte des 65536 fonctions reconstruit les classes avant de regrouper les arêtes par cible.

Version 1 · Direction-PNE · `depot:CYC-0052/demonstration` · `depot:CYC-0052/experience` · [annulation_cibles.py](../../laboratoire/07_EXPERIMENTS/annulation_cibles.py) · [CYC-0052-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0052-cibles.txt) · `depot:CYC-0052/formalisation` · `depot:CYC-0052/audit`

Relecture de C-379@1 · interne (déclarée) · Interne-CYC52-audit · L’énumération exacte des 65536 fonctions reconstruit les classes avant de regrouper les arêtes par cible.

Preuve relue `53669b34037c54e91e9c08d632141ce46a90f6f78ddd6928298fd441107b2c8e` · Compte rendu `depot:CYC-0052/audit` (`9cf907d57c1b1ad5ab635d302306f7d76bcd31f4a8dc89be1aa0bfc90ed1bf9a`)

## C-380

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Hypothèse d’obstruction par séparation complète des deux supports au repère, avec tous les filtres historiques du cycle 50.

Les multiplicités positives et le minimum par cible de la première ligne du calcul produisent déjà une réfutation.

Version 1 · Direction-PNE · `depot:CYC-0052/demonstration` · `depot:CYC-0052/experience` · [annulation_cibles.py](../../laboratoire/07_EXPERIMENTS/annulation_cibles.py) · [CYC-0052-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0052-cibles.txt) · `depot:CYC-0052/critique` · [CYC-0052-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0052-reponse.md) · `depot:CYC-0052/formalisation` · `depot:CYC-0052/audit`

Relecture de C-380@1 · interne (déclarée) · Interne-CYC52-audit · Les multiplicités positives et le minimum par cible de la première ligne du calcul produisent déjà une réfutation.

Preuve relue `53669b34037c54e91e9c08d632141ce46a90f6f78ddd6928298fd441107b2c8e` · Compte rendu `depot:CYC-0052/audit` (`9cf907d57c1b1ad5ab635d302306f7d76bcd31f4a8dc89be1aa0bfc90ed1bf9a`)

## C-381

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Les entrées et portes déjà terminées sont les seules feuilles du parcours. Fonctions constantes et littérales sont majorées séparément.

L’ordre de découverte et les références postordonnées décodent la description. La normalisation à zéro supprime les compléments et l’absence de doublons sémantiques exclut les automorphismes du DAG minimal.

Version 1 · Direction-PNE · `depot:CYC-0052/demonstration` · `depot:CYC-0052/experience` · [annulation_cibles.py](../../laboratoire/07_EXPERIMENTS/annulation_cibles.py) · [CYC-0052-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0052-cibles.txt) · `depot:CYC-0052/critique` · [CYC-0052-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0052-reponse.md) · `depot:CYC-0052/formalisation` · `depot:CYC-0052/audit`

Relecture de C-381@1 · interne (déclarée) · Interne-CYC52-audit · L’ordre de découverte et les références postordonnées décodent la description. La normalisation à zéro supprime les compléments et l’absence de doublons sémantiques exclut les automorphismes du DAG minimal.

Preuve relue `53669b34037c54e91e9c08d632141ce46a90f6f78ddd6928298fd441107b2c8e` · Compte rendu `depot:CYC-0052/audit` (`9cf907d57c1b1ad5ab635d302306f7d76bcd31f4a8dc89be1aa0bfc90ed1bf9a`)

## C-382

Réseau périodique de glace Ih donné par reseau(n), n pair ≥ 2, deux entrées et deux sorties par site. Seule la liaison 0 est observée A vers B. Chaque pas retourne un cycle simple dirigé caché.

Le désaccord fournit n² cycles disjoints de 2n liaisons. Du premier état, chaque cycle doit faire un tour en couche ou, sans mouvement vertical, un tour en ordonnée. Le premier mouvement de tout chemin coûte donc déjà au moins 2n.

Version 1 · direction-53 · `depot:CYC-0053/demonstration` · `depot:CYC-0053/experience` · `depot:CYC-0053/critique` · `depot:CYC-0053/formalisation` · `depot:CYC-0053/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0053/reponse.md) · [glace_cycles_reference.py](../../experiences/glace_cycles_reference.py) · [CYC-0053-cycles.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0053-cycles.json)

Relecture de C-382@1 · interne (déclarée) · recherche-audit-53 · La preuve en coordonnées et la borne sur tous les premiers mouvements donnent le seuil 2n. Les chemins et les contrôles indépendants concordent.

Preuve relue `10000cfc054ee4e948c453dae99295cf82c47593fa8ace73519b0502c1eeaddc` · Compte rendu `depot:CYC-0053/audit` (`3c364f780cf84e925c222309917d0a9f0c1de5f7068de35116b8ac3c08638806`)

## C-383

Réseau périodique de glace Ih donné par reseau(n), n pair ≥ 2, deux entrées et deux sorties par site. Seule la liaison 0 est observée A vers B. Chaque pas retourne un cycle simple dirigé caché.

Les 65 536 orientations gardent le sens de la liaison 4. Le cycle vertical de la colonne (1,0) donne immédiatement un état différent respectant les quotas et la lecture.

Version 1 · direction-53 · `depot:CYC-0053/demonstration` · `depot:CYC-0053/experience` · `depot:CYC-0053/critique` · `depot:CYC-0053/formalisation` · `depot:CYC-0053/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0053/reponse.md) · [glace_cycles_reference.py](../../experiences/glace_cycles_reference.py) · [CYC-0053-cycles.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0053-cycles.json)

Relecture de C-383@1 · interne (déclarée) · recherche-audit-53 · Le témoin vertical compatible modifie une liaison fixe dans les 65 536 mots. Le contrôle indépendant confirme son absence de la famille.

Preuve relue `10000cfc054ee4e948c453dae99295cf82c47593fa8ace73519b0502c1eeaddc` · Compte rendu `depot:CYC-0053/audit` (`3c364f780cf84e925c222309917d0a9f0c1de5f7068de35116b8ac3c08638806`)

## C-384

Résolution binaire exacte de largeur globale au plus quatre, sans affaiblissement ni tautologie. Étiquettes ensemblistes distinctes dans le cône du vide. Auxiliaires frais, unités et obligation vide encodées.

Un modèle critique isole le même résidu G pour toute obligation. Les supports séparés imposent une étiquette par cœur. Un seul intermédiaire quaternaire par cœur donne ses quatre unités, puis les obligations et leur réfutation en largeur deux.

Version 1 · Direction54 · `depot:CYC-0054/demonstration` · `depot:CYC-0054/audit` · `depot:CYC-0054/formalisation`

## C-385

Résolution binaire exacte de largeur globale au plus quatre, sans affaiblissement ni tautologie. Étiquettes ensemblistes distinctes dans le cône du vide. Auxiliaires frais, unités et obligation vide encodées.

La preuve distingue les quatre positions d’une garde et les deux moitiés de chaque cellule. Six DAG et les affectations totales de tous les retraits sont archivés et rejoués, y compris pour le singleton vide.

Version 1 · Direction54 · `depot:CYC-0054/demonstration` · `depot:CYC-0054/experience` · [certificats.json](../../laboratoire/07_EXPERIMENTS/CYC-0054/certificats.json) · `depot:CYC-0054/audit`

## C-386

Résolution binaire exacte de largeur globale au plus quatre, sans affaiblissement ni tautologie. Étiquettes ensemblistes distinctes dans le cône du vide. Auxiliaires frais, unités et obligation vide encodées.

Les deux obligations x et ¬x se réfutent sans la garde ni le cœur de l’obligation y ; le minimum annoncé de trois est impossible.

Version 1 · Direction54 · `depot:CYC-0054/critique` · `depot:CYC-0054/audit`

## C-387

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Toutes les classes fortes sur R=S₄. A=435968. X=164/1703 ; la compensation entre soldes de cibles vaut 39/1703.

Deux parcours du catalogue reconstruisent les arrivées de tous les triples.

Version 1 · Direction-PNE · `depot:CYC-0055/demonstration` · `depot:CYC-0055/experience` · [desequilibre_cibles.py](../../laboratoire/07_EXPERIMENTS/desequilibre_cibles.py) · [CYC-0055-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0055-cibles.txt) · `depot:CYC-0055/formalisation` · `depot:CYC-0055/critique` · `depot:CYC-0055/audit`

Relecture de C-387@1 · interne (déclarée) · Interne-CYC55-audit · Deux parcours du catalogue reconstruisent les arrivées de tous les triples.

Preuve relue `958951462d7cf5795ed256ff0d23984227211c251db2a924607dfaf517f86d5c` · Compte rendu `depot:CYC-0055/audit` (`00ee568dd84e00c12c5af12bda876cdc8e977228eb5a06679b75fdabbc380767`)

## C-388

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). n≥4 ; il faut au moins une arrivée pour compter une cible pure. e₃ est la somme des monômes cubiques carrés libres.

Sur les cubes de chaque triple, chaque erreur altère au plus une parité ; appliquer q_I(F)=−q_I(G).

Version 1 · Direction-PNE · `depot:CYC-0055/demonstration` · `depot:CYC-0055/exploration-b` · `depot:CYC-0055/formalisation` · `depot:CYC-0055/critique` · `depot:CYC-0055/audit`

Relecture de C-388@1 · interne (déclarée) · Interne-CYC55-audit · Sur les cubes de chaque triple, chaque erreur altère au plus une parité ; appliquer q_I(F)=−q_I(G).

Preuve relue `958951462d7cf5795ed256ff0d23984227211c251db2a924607dfaf517f86d5c` · Compte rendu `depot:CYC-0055/audit` (`00ee568dd84e00c12c5af12bda876cdc8e977228eb5a06679b75fdabbc380767`)

## C-389

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Les variables fictives fournissent des triples de biais un. La première conclusion impose un support plein. Les triples de signe contraire peuvent manquer de toute arrivée admissible.

Déplier le DAG sans dupliquer les portes, marquer les références et borner à six les feuilles privées latérales par segment ; les modules privés de 3 ou 4 entrées donnent une direction positive.

Version 1 · Direction-PNE · `depot:CYC-0055/demonstration` · `depot:CYC-0055/critique` · `depot:CYC-0055/formalisation` · [CYC-0055-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0055-reponse.md) · `depot:CYC-0055/experience` · [desequilibre_cibles.py](../../laboratoire/07_EXPERIMENTS/desequilibre_cibles.py) · [CYC-0055-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0055-cibles.txt) · `depot:CYC-0055/audit`

Relecture de C-389@1 · interne (déclarée) · Interne-CYC55-audit · Déplier le DAG sans dupliquer les portes, marquer les références et borner à six les feuilles privées latérales par segment ; les modules privés de 3 ou 4 entrées donnent une direction positive.

Preuve relue `958951462d7cf5795ed256ff0d23984227211c251db2a924607dfaf517f86d5c` · Compte rendu `depot:CYC-0055/audit` (`00ee568dd84e00c12c5af12bda876cdc8e977228eb5a06679b75fdabbc380767`)

## C-390

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Toutes les arrivées sont signées par la distance à une quadratique. Une arête par cible suffit pour la minoration, avec marques extérieures canoniques.

Le fond contrôlé et le remplacement du sélecteur conservent les deux tailles exactes. La différence de tranches 0x11 préserve le biais, force la classe et distingue les retraits.

Version 1 · Direction-PNE · `depot:CYC-0055/demonstration` · `depot:CYC-0055/experience` · [desequilibre_cibles.py](../../laboratoire/07_EXPERIMENTS/desequilibre_cibles.py) · [CYC-0055-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0055-cibles.txt) · `depot:CYC-0055/critique` · `depot:CYC-0055/formalisation` · [CYC-0055-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0055-reponse.md) · `depot:CYC-0055/audit`

Relecture de C-390@1 · interne (déclarée) · Interne-CYC55-audit · Le fond contrôlé et le remplacement du sélecteur conservent les deux tailles exactes. La différence de tranches 0x11 préserve le biais, force la classe et distingue les retraits.

Preuve relue `958951462d7cf5795ed256ff0d23984227211c251db2a924607dfaf517f86d5c` · Compte rendu `depot:CYC-0055/audit` (`00ee568dd84e00c12c5af12bda876cdc8e977228eb5a06679b75fdabbc380767`)

## C-391

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). 2≤s≤n et M≥s. Une fonction de la boule peut avoir plusieurs composantes de taille s.

Factorisation unique des produits multilinéaires sur variables disjointes, décomposition ANF des XOR et décodage par composante marquée.

Version 1 · Direction-PNE · `depot:CYC-0055/demonstration` · `depot:CYC-0055/experience` · [desequilibre_cibles.py](../../laboratoire/07_EXPERIMENTS/desequilibre_cibles.py) · [CYC-0055-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0055-cibles.txt) · `depot:CYC-0055/formalisation` · `depot:CYC-0055/critique` · `depot:CYC-0055/audit`

Relecture de C-391@1 · interne (déclarée) · Interne-CYC55-audit · Factorisation unique des produits multilinéaires sur variables disjointes, décomposition ANF des XOR et décodage par composante marquée.

Preuve relue `958951462d7cf5795ed256ff0d23984227211c251db2a924607dfaf517f86d5c` · Compte rendu `depot:CYC-0055/audit` (`00ee568dd84e00c12c5af12bda876cdc8e977228eb5a06679b75fdabbc380767`)

## C-392

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Enveloppe des 24 cibles reconnues, 288 noyaux après symétrie. Cette borne sur une population complète ne majore pas le reste du graphe. Au calendrier le plafond O(n⁻⁵) porte sur les marquages canoniques.

Un plafond de 8T par cible, le dictionnaire à douze feuilles et le dénombrement de toutes les présentations bornent la contribution, y compris des arêtes jamais testées.

Version 1 · Direction-PNE · `depot:CYC-0055/demonstration` · `depot:CYC-0055/experience` · [desequilibre_cibles.py](../../laboratoire/07_EXPERIMENTS/desequilibre_cibles.py) · [CYC-0055-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0055-cibles.txt) · `depot:CYC-0055/formalisation` · `depot:CYC-0055/critique` · [CYC-0055-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0055-reponse.md) · `depot:CYC-0055/audit`

Relecture de C-392@1 · interne (déclarée) · Interne-CYC55-audit · Un plafond de 8T par cible, le dictionnaire à douze feuilles et le dénombrement de toutes les présentations bornent la contribution, y compris des arêtes jamais testées.

Preuve relue `958951462d7cf5795ed256ff0d23984227211c251db2a924607dfaf517f86d5c` · Compte rendu `depot:CYC-0055/audit` (`00ee568dd84e00c12c5af12bda876cdc8e977228eb5a06679b75fdabbc380767`)

## C-393

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Assertion de nécessité pour tous les vrais graphes de correction. La condition de signature est suffisante si la cible reçoit une arrivée.

Au contrôle complet à quatre, 4800 cibles pures positives admettent des signes contraires dans leur signature. Aucun poids de cette orientation ne passe les filtres vers elles.

Version 1 · Direction-PNE · `depot:CYC-0055/demonstration` · `depot:CYC-0055/experience` · [desequilibre_cibles.py](../../laboratoire/07_EXPERIMENTS/desequilibre_cibles.py) · [CYC-0055-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0055-cibles.txt) · `depot:CYC-0055/critique` · `depot:CYC-0055/formalisation` · `depot:CYC-0055/audit`

Relecture de C-393@1 · interne (déclarée) · Interne-CYC55-audit · Au contrôle complet à quatre, 4800 cibles pures positives admettent des signes contraires dans leur signature. Aucun poids de cette orientation ne passe les filtres vers elles.

Preuve relue `958951462d7cf5795ed256ff0d23984227211c251db2a924607dfaf517f86d5c` · Compte rendu `depot:CYC-0055/audit` (`00ee568dd84e00c12c5af12bda876cdc8e977228eb5a06679b75fdabbc380767`)

## C-394

DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Toutes les arêtes du reste après CYC-0050. Le chiffre δ concerne le chevauchement mesuré dans trois sous-mesures auditées, pas la totalité du chevauchement.

La fonction PN/(P+N) croît séparément dans les deux arguments, ce qui maintient la soustraction après réintégration des cibles et des arêtes.

Version 1 · Direction-PNE · `depot:CYC-0055/demonstration` · `depot:CYC-0055/experience` · [desequilibre_cibles.py](../../laboratoire/07_EXPERIMENTS/desequilibre_cibles.py) · [CYC-0055-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0055-cibles.txt) · `depot:CYC-0055/critique` · `depot:CYC-0055/formalisation` · [CYC-0055-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0055-reponse.md) · `depot:CYC-0055/audit`

Relecture de C-394@1 · interne (déclarée) · Interne-CYC55-audit · La fonction PN/(P+N) croît séparément dans les deux arguments, ce qui maintient la soustraction après réintégration des cibles et des arêtes.

Preuve relue `958951462d7cf5795ed256ff0d23984227211c251db2a924607dfaf517f86d5c` · Compte rendu `depot:CYC-0055/audit` (`00ee568dd84e00c12c5af12bda876cdc8e977228eb5a06679b75fdabbc380767`)

## C-395

Graphe étiqueté reseau(4), bit 1 sur la seule liaison observée 0, deux entrées et deux sorties à chaque site. À chaque pas, inversion d’un cycle simple dirigé caché d’au plus huit liaisons.

La composante de P contient toute l’union certifiée et au moins un état mixte supplémentaire ; la question porte aussi sur toutes les positions mixtes restantes aux poids 2 à 14.

Version 1 · direction-56 · `depot:CYC-0056/demonstration` · `depot:CYC-0056/experience` · `depot:CYC-0056/critique` · `depot:CYC-0056/formalisation` · `depot:CYC-0056/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0056/reponse.md) · [colonnes.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0056/colonnes.cpp) · [defaut.py](../../laboratoire/07_EXPERIMENTS/CYC-0056/defaut.py) · [glace_connexite_huit.py](../../experiences/glace_connexite_huit.py) · [CYC-0056-fibre.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0056-fibre.json)

Relecture de C-395@1 · interne (déclarée) · recherche-audit-56 · Le calcul exhaustif couvre des sous-familles. Le verdict de connexité ou séparation de la fibre complète reste ouvert.

Preuve relue `4580b5d244e37a372471f835fc4f5069dcfc17eb6b97f81d65e518ba599c0419` · Compte rendu `depot:CYC-0056/audit` (`8850e2909f7f6e317c170976b36e7b8d65f9ee6351615777497f8aa86e76d46c`)

## C-396

Graphe étiqueté reseau(4), bit 1 sur la seule liaison observée 0, deux entrées et deux sorties à chaque site. À chaque pas, inversion d’un cycle simple dirigé caché d’au plus huit liaisons.

Classes produits, détours, 2 048 bandes connexes et comptage des recoupements. Un chemin de trois octogones donne quatre masques 6,20,6,6 de poids 2.

Version 1 · direction-56 · `depot:CYC-0056/demonstration` · `depot:CYC-0056/experience` · `depot:CYC-0056/critique` · `depot:CYC-0056/formalisation` · `depot:CYC-0056/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0056/reponse.md) · [colonnes.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0056/colonnes.cpp) · [defaut.py](../../laboratoire/07_EXPERIMENTS/CYC-0056/defaut.py) · [glace_connexite_huit.py](../../experiences/glace_connexite_huit.py) · [CYC-0056-fibre.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0056-fibre.json)

Relecture de C-396@1 · interne (déclarée) · recherche-audit-56 · Les classes produits, les projections modifiant correctement la lecture intermédiaire, les cinq décomptes et le témoin hors union ont été contrôlés indépendamment.

Preuve relue `4580b5d244e37a372471f835fc4f5069dcfc17eb6b97f81d65e518ba599c0419` · Compte rendu `depot:CYC-0056/audit` (`8850e2909f7f6e317c170976b36e7b8d65f9ee6351615777497f8aa86e76d46c`)

## C-397

Graphe étiqueté reseau(4), bit 1 sur la seule liaison observée 0, deux entrées et deux sorties à chaque site. À chaque pas, inversion d’un cycle simple dirigé caché d’au plus huit liaisons.

Une des couches requises aurait seize incidences pour une capacité totale de douze. Cet obstacle aux valeurs prescrites laisse ouverts les détours modifiant les masques extérieurs.

Version 1 · direction-56 · `depot:CYC-0056/demonstration` · `depot:CYC-0056/experience` · `depot:CYC-0056/critique` · `depot:CYC-0056/formalisation` · `depot:CYC-0056/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0056/reponse.md) · [colonnes.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0056/colonnes.cpp) · [defaut.py](../../laboratoire/07_EXPERIMENTS/CYC-0056/defaut.py) · [glace_connexite_huit.py](../../experiences/glace_connexite_huit.py) · [CYC-0056-fibre.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0056-fibre.json)

Relecture de C-397@1 · interne (déclarée) · recherche-audit-56 · La coupure de la couche et les quatre liaisons horizontales sortantes interdisent la paire de masques exigée. Les masques pris séparément sont réalisables.

Preuve relue `4580b5d244e37a372471f835fc4f5069dcfc17eb6b97f81d65e518ba599c0419` · Compte rendu `depot:CYC-0056/audit` (`8850e2909f7f6e317c170976b36e7b8d65f9ee6351615777497f8aa86e76d46c`)

## C-398

Équations polynomiales multilinéaires sur F₂, réduites après substitution. Les opérations d’interpolation restent rationnelles exactes.

Une équation non nulle exclut au moins une évaluation du cube. Le compte est donc inférieur à 2^b. Les sommes et comparaisons aval utilisent exactement les entiers de référence.

Version 1 · direction-pnp · `depot:CYC-0057/audit` · `depot:CYC-0057/demonstration` · [precision_exacte.py](../../laboratoire/07_EXPERIMENTS/CYC-0057/precision_exacte.py) · [precision-exacte.json](../../laboratoire/07_EXPERIMENTS/CYC-0057/precision-exacte.json)

Relecture de C-398@1 · interne (déclarée) · audit57 · La pièce identifiée a été contrôlée dans la portée et le modèle de CYC-0057.

Preuve relue `2bb44617687e6aaf1c113593f46a22eb86fd703e2d37288ca76c189c46f413a0` · Compte rendu `depot:CYC-0057/audit` (`8ce35dcaa3a8fa6b87d6e031396c1d9a41a9be6f17cf8c29886a67d4e99ee902`)

## C-399

Contrôles adaptatifs dépendant du seul vecteur de violations, moduli dyadiques. Les fichiers témoins stricts ont n=6t+9 variables effectivement présentes.

Toutes les mesures ont un compte divisible par 2^t sur les deux entrées, mais les comptes au vecteur nul sont 0 et 2^{4t+6}.

Version 1 · direction-pnp · `depot:CYC-0057/audit` · `depot:CYC-0057/demonstration` · `depot:CYC-0057/formalisation` · `depot:CYC-0057/journal-lean` · [triplets-zero-meme-longueur.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0057/triplets-zero-meme-longueur.cnf) · [triplets-multiple.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0057/triplets-multiple.cnf) · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0057/oracle.json) · [controles.json](../../laboratoire/07_EXPERIMENTS/CYC-0057/controles.json)

Relecture de C-399@1 · interne (déclarée) · audit57 · La pièce identifiée a été contrôlée dans la portée et le modèle de CYC-0057.

Preuve relue `2bb44617687e6aaf1c113593f46a22eb86fd703e2d37288ca76c189c46f413a0` · Compte rendu `depot:CYC-0057/audit` (`8ce35dcaa3a8fa6b87d6e031396c1d9a41a9be6f17cf8c29886a67d4e99ee902`)

## C-400

Une décision déterministe, première minimisation exacte puis contrôles de la même procédure de sélection. Sur toute 3-CNF l’analyse conserve le même ordre d’exposant que la version rationnelle.

Les vrais modèles survivent à tout contrôle. U−N_h est compris entre 0 et min(U,B_j), d’où reconstruction exacte sur cet intervalle. Les coûts de sparsification, de séparation et du premier tour restent comptés.

Version 1 · direction-pnp · `depot:CYC-0057/audit` · [CYC-0057-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0057-reponse.md) · `depot:CYC-0057/demonstration` · `depot:CYC-0057/critique` · [hybrides.py](../../laboratoire/07_EXPERIMENTS/CYC-0057/hybrides.py) · [hybrides.json](../../laboratoire/07_EXPERIMENTS/CYC-0057/hybrides.json)

Relecture de C-400@1 · interne (déclarée) · audit57 · La pièce identifiée a été contrôlée dans la portée et le modèle de CYC-0057.

Preuve relue `fccc8b181ef2cbd33561fafc5c01a213fe4b23fdcaa9d138ad8defbd9d7c2716` · Compte rendu `depot:CYC-0057/audit` (`8ce35dcaa3a8fa6b87d6e031396c1d9a41a9be6f17cf8c29886a67d4e99ee902`)

## C-401

Glace Ih étiquetée, période quatre, lecture 0 de A vers B, inversions de cycles simples cachés dirigés de longueur au plus huit.

La projection de tous les supports prouve les deux minorations, les quatre octogones dirigés les atteignent. Vérification indépendante sur les cinq états.

Version 1 · direction-59 · `depot:CYC-0059/demonstration` · `depot:CYC-0059/audit` · `depot:CYC-0059/experience` · `depot:CYC-0059/critique` · `depot:CYC-0059/formalisation` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0059/reponse.md) · [glace_barriere_desaccord.py](../../experiences/glace_barriere_desaccord.py) · [CYC-0059-barriere.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0059-barriere.json)

Relecture de C-401@1 · interne (déclarée) · recherche-audit-59 · La projection de tous les supports prouve les deux minorations, les quatre octogones dirigés les atteignent. Vérification indépendante sur les cinq états.

Preuve relue `c1857d43dd93f7b8b113146f2c50d3ee414a659b424a4e3e258b766061caf4d9` · Compte rendu `depot:CYC-0059/audit` (`e8f0cfe19d08c7f1c24351bab54d0ace295a88e1e245b134f551d8fc39b8680e`)

## C-402

Glace Ih étiquetée, période quatre, lecture 0 de A vers B, inversions de cycles simples cachés dirigés de longueur au plus huit.

Le même état de poids huit écarte les deux possibilités. Son chemin le plus court passe de 4 à 6 puis à 4, 4 et 0.

Version 1 · direction-59 · `depot:CYC-0059/demonstration` · `depot:CYC-0059/audit` · `depot:CYC-0059/experience` · `depot:CYC-0059/critique` · `depot:CYC-0059/formalisation` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0059/reponse.md) · [glace_barriere_desaccord.py](../../experiences/glace_barriere_desaccord.py) · [CYC-0059-barriere.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0059-barriere.json)

Relecture de C-402@1 · interne (déclarée) · recherche-audit-59 · Le même état de poids huit écarte les deux possibilités. Son chemin le plus court passe de 4 à 6 puis à 4, 4 et 0.

Preuve relue `c1857d43dd93f7b8b113146f2c50d3ee414a659b424a4e3e258b766061caf4d9` · Compte rendu `depot:CYC-0059/audit` (`e8f0cfe19d08c7f1c24351bab54d0ace295a88e1e245b134f551d8fc39b8680e`)

## C-403

Glace Ih étiquetée, période quatre, lecture 0 de A vers B, inversions de cycles simples cachés dirigés de longueur au plus huit.

Contrôle des 56 premiers mouvements et des deux chemins, exclusion de trois pas à hauteur libre et exploration exhaustive des six premières distances sous plafond six.

Version 1 · direction-59 · `depot:CYC-0059/demonstration` · `depot:CYC-0059/audit` · `depot:CYC-0059/experience` · `depot:CYC-0059/critique` · `depot:CYC-0059/formalisation` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0059/reponse.md) · [glace_barriere_desaccord.py](../../experiences/glace_barriere_desaccord.py) · [CYC-0059-barriere.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0059-barriere.json) · `depot:CYC-0059/exploration-a`

Relecture de C-403@1 · interne (déclarée) · recherche-audit-59 · Contrôle des 56 premiers mouvements et des deux chemins, exclusion de trois pas à hauteur libre et exploration exhaustive des six premières distances sous plafond six.

Preuve relue `c35491252c696384050b8de6dd767188238c8e8fb4d5b508bd41e61b7babd46a` · Compte rendu `depot:CYC-0059/audit` (`e8f0cfe19d08c7f1c24351bab54d0ace295a88e1e245b134f551d8fc39b8680e`)

## C-404

Glace Ih étiquetée, période quatre, lecture 0 de A vers B, inversions de cycles simples cachés dirigés de longueur au plus huit.

Les états certifiés rejoignent P. Il manque une construction couvrant tout état de désaccord positif ou un séparateur valable face aux 903 supports.

Version 1 · direction-59 · `depot:CYC-0059/demonstration` · `depot:CYC-0059/audit` · `depot:CYC-0059/experience` · `depot:CYC-0059/critique` · `depot:CYC-0059/formalisation` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0059/reponse.md) · [glace_barriere_desaccord.py](../../experiences/glace_barriere_desaccord.py) · [CYC-0059-barriere.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0059-barriere.json)

## C-405

Feuilles non triviales du compteur rationnel de largeur trois, préfixe contenant la matrice initiale du manuscrit, paramètres m,P positifs. C inconnu du sélecteur.

Les incidences couvrent les faux survivants avec un résidu au plus exp(−1)D. Le terme commun aux deux espérances annule le besoin de connaître C. Le premier coefficient se fixe par inclusion.

Version 1 · direction-pnp · [CYC-0058-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0058-reponse.md) · `depot:CYC-0058/demonstration` · `depot:CYC-0058/critique` · `depot:CYC-0058/audit`

Relecture de C-405@1 · interne (déclarée) · audit58 · La règle corrigée garantit 11/16 ou 1/2 sur ses propres préfixes. Le reçu Lean vérifie la contraction du modèle fini.

Preuve relue `a82ad8462bc62fb510e9237c9c4d089257beba8280f797a84d268d6659b1956c` · Compte rendu `depot:CYC-0058/audit` (`033c13d38bef5fe284c7f486e47f23ffbff740a5f66595281f4a7af3f15c94d9`)

## C-406

Décision déterministe de toute 3-CNF, même normalisation, mêmes replis et même sparsification que CYC-0057. Comparateur défini par balayage complet par tour puis arrêt de feuille.

Comptage exact des extensions d’indices et des options des coefficients. Les requêtes satisfont les hypothèses de taille et de degré du théorème de comptage. Le nombre de tours est linéaire. Une stratégie observable d’arrêt intra-tour peut gagner sur une entrée particulière.

Version 1 · direction-pnp · [CYC-0058-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0058-reponse.md) · `depot:CYC-0058/experience` · `depot:CYC-0058/audit`

Relecture de C-406@1 · interne (déclarée) · audit58 · Les requêtes satisfont le théorème de comptage et leur nombre par tour bat le balayage complet des masques. L’ordre de la borne totale de décision demeure inchangé.

Preuve relue `a82ad8462bc62fb510e9237c9c4d089257beba8280f797a84d268d6659b1956c` · Compte rendu `depot:CYC-0058/audit` (`033c13d38bef5fe284c7f486e47f23ffbff740a5f66595281f4a7af3f15c94d9`)

## C-407

DIMACS entier sur n≥5 variables toutes couvertes. Clauses ensemblistes ; les fenêtres sont les deux clauses uniformes opposées sur trois variables successives. Renumérotation conservant les polarités.

Les supports portant les deux clauses uniformes sont exactement les fenêtres de toute décomposition. Les codegrés puis l’égalité des fenêtres imposent l’ordre, et l’intersection signée porte sur tout le résidu. La largeur trois permet ensuite le compte par fixations avec arithmétique exacte.

Version 1 · Direction60 · `depot:CYC-0060/demonstration` · `depot:CYC-0060/experience` · `depot:CYC-0060/audit`

Relecture de C-407@1 · interne (déclarée) · Auditeur60 · Audit de la version figée : découverte déterministe, trois transferts et coût en bits confirmés.

Preuve relue `6a6683ba2fc5b0e3ef1f05eaa2349cd6e8326c2ebb74d469c603d755aa88cf9e` · Compte rendu `depot:CYC-0060/audit` (`ff3879953d84d960c45842708f6cc2cbfb9c5c44f15c154c016fd6dbf5d26b78`)

## C-408

DIMACS entier sur n≥5 variables toutes couvertes. Clauses ensemblistes ; les fenêtres sont les deux clauses uniformes opposées sur trois variables successives. Renumérotation conservant les polarités.

Les règles résiduelles ont encore un littéral commun. Après reconnaissance, six paires candidates suffisent à trouver une exception. Soustraire le compte des affectations qui la falsifient inclut cette clause dans le total.

Version 1 · Direction60 · `depot:CYC-0060/demonstration` · `depot:CYC-0060/critique` · `depot:CYC-0060/experience` · `depot:CYC-0060/audit`

## C-409

DIMACS entier sur n≥5 variables toutes couvertes. Clauses ensemblistes ; les fenêtres sont les deux clauses uniformes opposées sur trois variables successives. Renumérotation conservant les polarités.

Un support extérieur peut porter ses deux signes opposés si l’exception perd le dernier littéral signé commun. Le certificat d’une exception sur un cercle fourni ne garantit alors plus sa découverte par ce filtre.

Version 1 · Direction60 · `depot:CYC-0060/critique` · `depot:CYC-0060/audit`

## C-410

Pour chaque c≥1 et 0<β≤1/4 fixés, aux bonnes longueurs n assez grandes de la conjecture. La conclusion sur NP est conditionnelle.

Le séparateur court lit une face de la table longue par simple câblage. Le OUI se restreint à coût borné et la table courte uniforme est NON avec probabilité 1−o(1).

Version 1 · Direction-PNE · `depot:CYC-0061/demonstration` · `depot:CYC-0061/formalisation` · `depot:CYC-0061/critique` · `depot:CYC-0061/audit`

Relecture de C-410@1 · interne (déclarée) · audit61 · Verdict et portée documentés dans l’audit de CYC-0061.

Preuve relue `20ea25ff9e34e41857efca71f5e731ce8f2699687195cd2cbbe7aef4fb1834c5` · Compte rendu `depot:CYC-0061/audit` (`906c39246c2ce8d4d57fd517266e1a34e67d288b7e6f2a4bdd6b8fc4f112d6bf`)

CYC-0061. Oliveira–Pich–Santhanam, théorème 1.4. Chen et al., définition 62 et proposition 63.

## C-411

k=⌈n/2⌉, K=2^k, paramètres sources (c,β/2), pour n assez grand à c et β fixés. La borne supérieure suffisante sur Rₙ demeure ouverte.

Les bits sont libres sous U. Sous η, restreindre le producteur et ajouter la quadratique coûte au plus m+k²+1 portes, couvertes par le seuil OUI court.

Version 1 · Direction-PNE · `depot:CYC-0061/demonstration` · `depot:CYC-0061/formalisation` · `depot:CYC-0061/critique` · `depot:CYC-0061/audit`

Relecture de C-411@1 · interne (déclarée) · audit61 · Verdict et portée documentés dans l’audit de CYC-0061.

Preuve relue `20ea25ff9e34e41857efca71f5e731ce8f2699687195cd2cbbe7aef4fb1834c5` · Compte rendu `depot:CYC-0061/audit` (`906c39246c2ce8d4d57fd517266e1a34e67d288b7e6f2a4bdd6b8fc4f112d6bf`)

CYC-0061. Oliveira–Pich–Santhanam, théorème 1.4. Chen et al., définition 62 et proposition 63.

## C-412

Variante à oracles de la conjecture. Toute longueur assez grande pour c≥1 et 0<γ≤1/4 fixés. La réfutation concerne strictement le lecteur enrichi.

Le support projeté est reconnaissable par un seul appel et donne un écart ≥3/4. La proposition 63 de Chen et al. fournit en plus un séparateur de pire cas aux seuils constructibles.

Version 1 · Direction-PNE · `depot:CYC-0061/demonstration` · `depot:CYC-0061/formalisation` · `depot:CYC-0061/critique` · `depot:CYC-0061/audit`

Relecture de C-412@1 · interne (déclarée) · audit61 · Verdict et portée documentés dans l’audit de CYC-0061.

Preuve relue `20ea25ff9e34e41857efca71f5e731ce8f2699687195cd2cbbe7aef4fb1834c5` · Compte rendu `depot:CYC-0061/audit` (`906c39246c2ce8d4d57fd517266e1a34e67d288b7e6f2a4bdd6b8fc4f112d6bf`)

CYC-0061. Oliveira–Pich–Santhanam, théorème 1.4. Chen et al., définition 62 et proposition 63.

## C-413

Pour chaque entier t≥2 fixé, prendre le paramètre source γ=1/(4t) et k=⌈n/t⌉, c=1. Les mauvaises longueurs pour le séparateur peuvent dépendre de t. Le langage des tables, défini une seule fois, reste fixe.

Le budget n2ⁿ≥2^(1−t)nK^t paie toute famille de degré fixé en choisissant t avant les bonnes longueurs. On reconnaît le langage dans NP en devinant le producteur et en le vérifiant sur chaque adresse.

Version 1 · Direction-PNE · `depot:CYC-0061/demonstration` · `depot:CYC-0061/formalisation` · `depot:CYC-0061/critique` · `depot:CYC-0061/audit`

Relecture de C-413@1 · interne (déclarée) · audit61 · Verdict et portée documentés dans l’audit de CYC-0061.

Preuve relue `20ea25ff9e34e41857efca71f5e731ce8f2699687195cd2cbbe7aef4fb1834c5` · Compte rendu `depot:CYC-0061/audit` (`906c39246c2ce8d4d57fd517266e1a34e67d288b7e6f2a4bdd6b8fc4f112d6bf`)

CYC-0061. Oliveira–Pich–Santhanam, théorème 1.4. Chen et al., définition 62 et proposition 63.

## C-414

c=10. Fixer 0<β≤1/4 et γ=β/2 avant n. N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, m=⌊2^(γn)/(10n)⌋−n−1. Aux longueurs assez grandes, S=supp η, M=|E_m|, A=2^binom(n,2) M, V=|E_b^(k)|, δ=V/2^K et T=K−log₂ V.

La conjecture est distincte de l’implication établie C-411. Aucune bonne suite ordinaire n’est démontrée sans hypothèse.

Version 1 · Direction-PNE · `depot:CYC-0063/demonstration` · `depot:CYC-0063/formalisation` · `depot:CYC-0063/critique` · `depot:CYC-0063/audit`

CYC-0063, démonstration §§1–6. CYC-0061, C-411 et C-412.

## C-415

c=10. Fixer 0<β≤1/4 et γ=β/2 avant n. N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, m=⌊2^(γn)/(10n)⌋−n−1. Aux longueurs assez grandes, S=supp η, M=|E_m|, A=2^binom(n,2) M, V=|E_b^(k)|, δ=V/2^K et T=K−log₂ V.

Si ρ est la plus petite densité de couverture, alors min(1/A,ρ)≤1−Rₙ≤ρ, avec Aδ<1 par le comptage et les masses entières.

Version 1 · Direction-PNE · `depot:CYC-0063/demonstration` · `depot:CYC-0063/formalisation` · `depot:CYC-0063/critique` · `depot:CYC-0063/audit`

Relecture de C-415@1 · interne (déclarée) · audit63 · Portée et dépendances vérifiées dans l’audit de CYC-0063.

Preuve relue `f472d2b8a3cb1ddff28b65f72b3b5eba806d66ee0362cbcfae930d8931291be1` · Compte rendu `depot:CYC-0063/audit` (`618d75b125119a5e731e40e28000248356c70a06a96aa6beb9c39ab7d4d29fe6`)

CYC-0063, démonstration §§1–6. CYC-0061, C-411 et C-412.

## C-416

c=10. Fixer 0<β≤1/4 et γ=β/2 avant n. N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, m=⌊2^(γn)/(10n)⌋−n−1. Aux longueurs assez grandes, S=supp η, M=|E_m|, A=2^binom(n,2) M, V=|E_b^(k)|, δ=V/2^K et T=K−log₂ V.

La bibliothèque partagée d’indicatrices par blocs donne la borne inférieure sur |S|. La maille et le comptage donnent la formule exacte pour la variation totale.

Version 1 · Direction-PNE · `depot:CYC-0063/demonstration` · `depot:CYC-0063/formalisation` · `depot:CYC-0063/critique` · `depot:CYC-0063/audit`

Relecture de C-416@1 · interne (déclarée) · audit63 · Portée et dépendances vérifiées dans l’audit de CYC-0063.

Preuve relue `f472d2b8a3cb1ddff28b65f72b3b5eba806d66ee0362cbcfae930d8931291be1` · Compte rendu `depot:CYC-0063/audit` (`618d75b125119a5e731e40e28000248356c70a06a96aa6beb9c39ab7d4d29fe6`)

CYC-0063, démonstration §§1–6. CYC-0061, C-411 et C-412.

## C-417

c=10. Fixer 0<β≤1/4 et γ=β/2 avant n. N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, m=⌊2^(γn)/(10n)⌋−n−1. Aux longueurs assez grandes, S=supp η, M=|E_m|, A=2^binom(n,2) M, V=|E_b^(k)|, δ=V/2^K et T=K−log₂ V.

Les mots de poids ≤h rencontrent toute cellule de rang ≤h. Fixer un opérande par porte B₂ non affine construit un arbre de parités, et la substitution inverse majore le degré, même avec partage.

Version 1 · Direction-PNE · `depot:CYC-0063/demonstration` · `depot:CYC-0063/formalisation` · `depot:CYC-0063/critique` · `depot:CYC-0063/audit`

Relecture de C-417@1 · interne (déclarée) · audit63 · Portée et dépendances vérifiées dans l’audit de CYC-0063.

Preuve relue `f472d2b8a3cb1ddff28b65f72b3b5eba806d66ee0362cbcfae930d8931291be1` · Compte rendu `depot:CYC-0063/audit` (`618d75b125119a5e731e40e28000248356c70a06a96aa6beb9c39ab7d4d29fe6`)

CYC-0063, démonstration §§1–6. CYC-0061, C-411 et C-412.

## C-418

c=10. Fixer 0<β≤1/4 et γ=β/2 avant n. N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, m=⌊2^(γn)/(10n)⌋−n−1. Aux longueurs assez grandes, S=supp η, M=|E_m|, A=2^binom(n,2) M, V=|E_b^(k)|, δ=V/2^K et T=K−log₂ V.

Le masque fournit A tirages, log₂ A≤(1/40+o(1))b, tandis que log₂ V>b/6. Un prédicat projeté commun aux deux n de même k bat strictement la marge.

Version 1 · Direction-PNE · `depot:CYC-0063/demonstration` · `depot:CYC-0063/formalisation` · `depot:CYC-0063/critique` · `depot:CYC-0063/audit`

Relecture de C-418@1 · interne (déclarée) · audit63 · Portée et dépendances vérifiées dans l’audit de CYC-0063.

Preuve relue `f472d2b8a3cb1ddff28b65f72b3b5eba806d66ee0362cbcfae930d8931291be1` · Compte rendu `depot:CYC-0063/audit` (`618d75b125119a5e731e40e28000248356c70a06a96aa6beb9c39ab7d4d29fe6`)

CYC-0063, démonstration §§1–6. CYC-0061, C-411 et C-412.

## C-419

c=10. Fixer 0<β≤1/4 et γ=β/2 avant n. N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, m=⌊2^(γn)/(10n)⌋−n−1. Aux longueurs assez grandes, S=supp η, M=|E_m|, A=2^binom(n,2) M, V=|E_b^(k)|, δ=V/2^K et T=K−log₂ V.

Sur n=⌊L log₂ λ⌋, choisir Lγ>d où O(λ^d) est le coût d’évaluation. Le conseil peut fixer un lecteur, son côté et un masque. À tout masque au moins une fonction distincte manque tout côté de densité au plus 1/2.

Version 1 · Direction-PNE · `depot:CYC-0063/demonstration` · `depot:CYC-0063/formalisation` · `depot:CYC-0063/critique` · `depot:CYC-0063/audit`

Relecture de C-419@1 · interne (déclarée) · audit63 · Portée et dépendances vérifiées dans l’audit de CYC-0063.

Preuve relue `f472d2b8a3cb1ddff28b65f72b3b5eba806d66ee0362cbcfae930d8931291be1` · Compte rendu `depot:CYC-0063/audit` (`618d75b125119a5e731e40e28000248356c70a06a96aa6beb9c39ab7d4d29fe6`)

CYC-0063, démonstration §§1–6. CYC-0061, C-411 et C-412. Goldreich, Goldwasser et Micali, How to Construct Random Functions, DOI 10.1145/6490.6503 ; hypothèse non uniforme explicitée séparément.

## C-420

c=10. Fixer 0<β≤1/4 et γ=β/2 avant n. N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, m=⌊2^(γn)/(10n)⌋−n−1. Aux longueurs assez grandes, S=supp η, M=|E_m|, A=2^binom(n,2) M, V=|E_b^(k)|, δ=V/2^K et T=K−log₂ V.

Pour d≥2 fixe, j=⌊n/(2d)⌋, W=2^j. Le détecteur requis de taille O(W^d) accepte E_{m+j²+1}^(j) et au plus une table uniforme sur deux. Pour β<1/d, le comptage donne cette masse au lecteur exact. Indépendance des faces sous U et couverture intégrale sous η.

Version 1 · Direction-PNE · `depot:CYC-0063/demonstration` · `depot:CYC-0063/formalisation` · `depot:CYC-0063/critique` · `depot:CYC-0063/audit`

Relecture de C-420@1 · interne (déclarée) · audit63 · Portée et dépendances vérifiées dans l’audit de CYC-0063.

Preuve relue `f472d2b8a3cb1ddff28b65f72b3b5eba806d66ee0362cbcfae930d8931291be1` · Compte rendu `depot:CYC-0063/audit` (`618d75b125119a5e731e40e28000248356c70a06a96aa6beb9c39ab7d4d29fe6`)

CYC-0063, démonstration §§1–6. CYC-0061, C-411 et C-412.

## C-421

Réseau étiqueté reseau(4), lecture 0 de A vers B et quotas deux-deux. Poids initial huit et J=(0000,0401,0000,0401). Tous les cycles simples cachés dirigés d’au plus huit liaisons sont permis.

Chaque arête du quotient utilisant les quatorze colonnes communes se relève depuis tout représentant. Chacune des deux composantes touchées a des ancres de poids 1 et 15 déjà reliées à P. Les quatre facteurs par masque concordent avec les matrices de lignes.

Version 1 · direction64 · `depot:CYC-0064/demonstration` · `depot:CYC-0064/audit` · `depot:CYC-0064/critique` · `depot:CYC-0064/formalisation` · `depot:CYC-0064/experience` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0064/reponse.md) · [profil.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0064/profil.cpp) · [reproduire.py](../../laboratoire/07_EXPERIMENTS/CYC-0064/reproduire.py) · [b_comptage.py](../../laboratoire/07_EXPERIMENTS/CYC-0064/b_comptage.py) · [CYC-0064-profil.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0064-profil.txt) · [a.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0064/a.cpp)

Relecture de C-421@1 · interne (déclarée) · audit64 · Chaque arête du quotient utilisant les quatorze colonnes communes se relève depuis tout représentant. Chacune des deux composantes touchées a des ancres de poids 1 et 15 déjà reliées à P. Les quatre facteurs par masque concordent avec les matrices de lignes.

Preuve relue `bd1adcc8d3e3061c673cbf1a277a8120e546a7b0fe53c77ab880b8bd4500ee54` · Compte rendu `depot:CYC-0064/audit` (`fb8a8e4d80692c337f8715a94cacdffe6b06a1d602f445a578bd3a2296fa27b1`)

## C-422

Réseau étiqueté reseau(4), lecture 0 de A vers B et quotas deux-deux. Poids initial huit et J=(0000,0401,0000,0401). Tous les cycles simples cachés dirigés d’au plus huit liaisons sont permis.

Le catalogue de CYC-0059 impose au moins six pour quitter le profil et descendre. La préparation dans l’une ou l’autre des deux composantes reste à quatre. Les deux suffixes vérifiés ont les valeurs 4,6,4,4,0.

Version 1 · direction64 · `depot:CYC-0064/demonstration` · `depot:CYC-0064/audit` · `depot:CYC-0064/critique` · `depot:CYC-0064/formalisation` · `depot:CYC-0064/experience` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0064/reponse.md) · [profil.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0064/profil.cpp) · [reproduire.py](../../laboratoire/07_EXPERIMENTS/CYC-0064/reproduire.py) · [b_comptage.py](../../laboratoire/07_EXPERIMENTS/CYC-0064/b_comptage.py) · [CYC-0064-profil.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0064-profil.txt) · [a.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0064/a.cpp)

Relecture de C-422@1 · interne (déclarée) · audit64 · Le catalogue de CYC-0059 impose au moins six pour quitter le profil et descendre. La préparation dans l’une ou l’autre des deux composantes reste à quatre. Les deux suffixes vérifiés ont les valeurs 4,6,4,4,0.

Preuve relue `bd1adcc8d3e3061c673cbf1a277a8120e546a7b0fe53c77ab880b8bd4500ee54` · Compte rendu `depot:CYC-0064/audit` (`fb8a8e4d80692c337f8715a94cacdffe6b06a1d602f445a578bd3a2296fa27b1`)

## C-423

Réseau étiqueté reseau(4), lecture 0 de A vers B et quotas deux-deux. Poids initial huit et J=(0000,0401,0000,0401). Tous les cycles simples cachés dirigés d’au plus huit liaisons sont permis.

Les deux composantes ont chacune une sortie dirigée explicite vers la famille déjà reliée à P.

Version 1 · direction64 · `depot:CYC-0064/demonstration` · `depot:CYC-0064/audit` · `depot:CYC-0064/critique` · `depot:CYC-0064/formalisation` · `depot:CYC-0064/experience` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0064/reponse.md) · [profil.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0064/profil.cpp) · [reproduire.py](../../laboratoire/07_EXPERIMENTS/CYC-0064/reproduire.py) · [b_comptage.py](../../laboratoire/07_EXPERIMENTS/CYC-0064/b_comptage.py) · [CYC-0064-profil.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0064-profil.txt) · [a.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0064/a.cpp)

Relecture de C-423@1 · interne (déclarée) · audit64 · Les deux composantes ont chacune une sortie dirigée explicite vers la famille déjà reliée à P.

Preuve relue `bd1adcc8d3e3061c673cbf1a277a8120e546a7b0fe53c77ab880b8bd4500ee54` · Compte rendu `depot:CYC-0064/audit` (`fb8a8e4d80692c337f8715a94cacdffe6b06a1d602f445a578bd3a2296fa27b1`)

## C-424

Règle du manuscrit figé : c minimal puis cœur maximal, seuils M^j, antichaîne, aucune propagation dans l’arbre. Les compteurs rationnel et tensoriel gardent leurs bornes sur la même entrée.

La disjonction est utile pour additionner les comptes. La contraction des budgets d’insertions vient des pétales forcés. Le prix exact des unités et les cas où elles subsument des clauses ont été relus.

Version 1 · direction-pnp · [CYC-0065-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0065-reponse.md) · `depot:CYC-0065/demonstration` · `depot:CYC-0065/experience` · `depot:CYC-0065/audit`

Relecture de C-424@1 · interne (déclarée) · audit65 · Identité de recouvrement, hypothèses du traitement aval et bornes communes vérifiées sur la version corrigée.

Preuve relue `061656b71ce2879b6737bfc93b26f92617b9d63eec8edaf4e7d5e8592b6fe7af` · Compte rendu `depot:CYC-0065/audit` (`077d12d13e3987cb6cdd5d4c99371634e3d3809a87a93deb263c9095448f650f`)

## C-425

Décision aux feuilles de la partition ou du recouvrement indiqué, sans décision sémantique préalable à la racine. n=2Mt+3, avec bourrage possible. En particulier l’exposant externe est atteint dans son ordre pour M=o(n) aux réglages étudiés.

Le potentiel produit(q+1) est additif aux bifurcations et vaut un aux feuilles. Le lemme a été vérifié par Lean et la correspondance avec les bicliques examinée dans l’audit.

Version 1 · direction-pnp · [CYC-0065-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0065-reponse.md) · `depot:CYC-0065/demonstration` · `depot:CYC-0065/experience` · `depot:CYC-0065/audit`

Relecture de C-425@1 · interne (déclarée) · audit65 · Le témoin donne exactement (M+1)^t rejets par mode pour M≥3 et t≥1. L’exposant du témoin doit être rapporté au domaine autorisé de M et de n.

Preuve relue `061656b71ce2879b6737bfc93b26f92617b9d63eec8edaf4e7d5e8592b6fe7af` · Compte rendu `depot:CYC-0065/audit` (`077d12d13e3987cb6cdd5d4c99371634e3d3809a87a93deb263c9095448f650f`)

## C-426

Arbres explicitement construits par les deux règles, avec jugement de satisfaisabilité aux feuilles.

Les étoiles opposées satisfont toutes les hypothèses et exigent 4 rejets au lieu de 3. Le même protocole donne aussi un exemple dans le sens inverse.

Version 1 · direction-pnp · [CYC-0065-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0065-reponse.md) · `depot:CYC-0065/demonstration` · `depot:CYC-0065/experience` · `depot:CYC-0065/audit` · [dominance.md](../../laboratoire/07_EXPERIMENTS/CYC-0065/dominance.md)

Relecture de C-426@1 · interne (déclarée) · audit65 · Le banc reproduit les deux sens de variation, y compris au seuil M=512.

Preuve relue `061656b71ce2879b6737bfc93b26f92617b9d63eec8edaf4e7d5e8592b6fe7af` · Compte rendu `depot:CYC-0065/audit` (`077d12d13e3987cb6cdd5d4c99371634e3d3809a87a93deb263c9095448f650f`)

## C-427

Circuits à portes binaires arbitraires, sorties réutilisables, taille comptée hors entrées. 3-CNF à v variables déclarées et au plus 5v clauses. Machines de Turing multirubans. E^NP : temps déterministe 2^O(t) avec oracle NP. Implication conditionnelle à l’existence du solveur. Sans monotonie de T ni prémisse bibliographique de hiérarchie. Le champ de parité de W impose déjà 2n−1 portes : l’énoncé est sans contenu tant que ⌊U_T(n)/K⌋ < 2n−1.

Démonstration par tableau de calcul, critiquée puis corrigée (contrôle de l’état cible). Audit par un contexte Claude distinct des rédacteurs Astra : étapes de taille, de codage, de budget, de solidité, de séparation et d’appartenance à E^NP revérifiées sans erreur. Antériorité non contrôlée dans les originaux.

Version 1 · Claude-direction-transfert · `depot:CYC-0062/formalisation` · `depot:CYC-0062/critique` · `depot:CYC-0062/audit`

## C-428

Circuits à portes binaires arbitraires, sorties réutilisables, taille comptée hors entrées. 3-CNF à v variables déclarées et au plus 5v clauses. Machines de Turing multirubans. E^NP : temps déterministe 2^O(t) avec oracle NP. Logarithmes binaires, paramètres fixes. Ordres à constante multiplicative près pour les deux premières lignes.

Inversion symbolique de la démonstration, retrouvée par l’expérience exécutée (rapports bornés aux longueurs 2^8 à 2^24) et recalculée par l’audit en arithmétique entière exacte sur trois lignes.

Version 1 · Claude-direction-transfert · `depot:CYC-0062/experience` · `depot:CYC-0062/demonstration` · `depot:CYC-0062/audit`

## C-429

Circuits à portes binaires arbitraires, sorties réutilisables, taille comptée hors entrées. 3-CNF à v variables déclarées et au plus 5v clauses. Machines de Turing multirubans. E^NP : temps déterministe 2^O(t) avec oracle NP. Limite de l’hypothèse de séparation seule ; ni la méthode ni le W de la version 2 ne sont exclus avec une source plus forte.

Témoin construit par la critique (codage x ↦ x1 complété à longueur paire), repris par l’auteur. L’audit confirme le témoin et en restreint la portée à l’hypothèse de séparation.

Version 1 · Claude-direction-transfert · `depot:CYC-0062/critique` · `depot:CYC-0062/formalisation` · `depot:CYC-0062/audit`

## C-430

Circuits à portes binaires arbitraires, sorties réutilisables, taille comptée hors entrées. 3-CNF à v variables déclarées et au plus 5v clauses. Machines de Turing multirubans. E^NP : temps déterministe 2^O(t) avec oracle NP. Vérificateur tel que décrit dans le dépôt demonstration, avant correction.

Contre-exemple de la critique, accepté par l’auteur.

Version 1 · Claude-direction-transfert · `depot:CYC-0062/critique` · `depot:CYC-0062/demonstration`

## C-431

Modèle de C-427 : circuits à portes binaires arbitraires, 3-CNF à v variables et au plus 5v clauses, machines multirubans, solveur déterministe exact de temps T. N₆ = NTIME(2^(6n)). Borne B(n) = ⌊U_T(n)/K⌋ pour une infinité de n, langage et constantes fixés avant T. Nécessité relative à la méthode du sélecteur et à l’exposant 6 du vérificateur ; l’équivalence entre D₆ et NP ≠ EXP n’est pas connue.

Suffisance par source déterministe à tableau unique ; nécessité par lecture et vérification du tableau entier en temps 2^O(n). Les deux sens et les deux implications redémontrés par l’audit Claude.

Version 1 · Claude-direction-transfert · `depot:CYC-0066/formalisation` · `depot:CYC-0066/critique` · `depot:CYC-0066/audit`

## C-432

Modèle de C-427 : circuits à portes binaires arbitraires, 3-CNF à v variables et au plus 5v clauses, machines multirubans, solveur déterministe exact de temps T. N₆ = NTIME(2^(6n)). Borne B(n) = ⌊U_T(n)/K⌋ pour une infinité de n, langage et constantes fixés avant T. Les lignes « E^NP à une requête » et « non adaptatif » sont des corollaires de la ligne NE. Statut de H_s et H_c inconnu.

Construction par le compte exact des tableaux acceptants : la liste est exhaustive, son premier élément est commun à toutes les adresses. Appartenance à NE, cohérence et suffisance de H_s et H_c redémontrées par l’audit.

Version 1 · Claude-direction-transfert · `depot:CYC-0066/formalisation` · `depot:CYC-0066/critique` · `depot:CYC-0066/audit`

## C-433

Modèle de C-427 : circuits à portes binaires arbitraires, 3-CNF à v variables et au plus 5v clauses, machines multirubans, solveur déterministe exact de temps T. N₆ = NTIME(2^(6n)). Borne B(n) = ⌊U_T(n)/K⌋ pour une infinité de n, langage et constantes fixés avant T. Version sans exigence h = r(x).

Contre-exemple de la critique, accepté par l’auteur et recalculé par l’audit.

Version 1 · Claude-direction-transfert · `depot:CYC-0066/critique` · `depot:CYC-0066/audit`

## C-434

c=10; 0<β≤1/4 et γ=β/2 fixés avant n. m=⌊2^(γn)/(10n)⌋−n−1≥n, N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, δ=|E_b^(k)|/2^K. Sur une face propre de dimension j, W=2ʲ et u=m+j²+1. Lecteurs et producteurs B₂ non uniformes, partage libre.

Le comptage des faces exclut les préfixes de poids 0 ou 1. Le ET coûte t−1 et U est produit sur les coordonnées disjointes. Le maximum sur toutes orientations se formule par un empilement de faces.

Version 1 · Direction-PNE · `depot:CYC-0068/demonstration` · `depot:CYC-0068/experience` · `depot:CYC-0068/critique` · `depot:CYC-0068/formalisation` · `depot:CYC-0068/audit`

Relecture de C-434@1 · interne (déclarée) · audit68 · Contrôle indépendant du résultat et de ses quantificateurs dans CYC-0068.

Preuve relue `abe63395f9081aab2bbce5a30d990ff1c58814aa0a52195957ebd80d6d3e2102` · Compte rendu `depot:CYC-0068/audit` (`e67dc6c940a032b1e65438f58e2912c511b1d4eaa4eba05e0d6764aac28c6254`)

CYC-0068, démonstration et contrôle de confrontation. CYC-0063 §§1,6. Chow, Almost-natural proofs, 2011, théorème 5. Razborov et Rudich, Natural proofs, 1997, §§2 et 4.

## C-435

c=10; 0<β≤1/4 et γ=β/2 fixés avant n. m=⌊2^(γn)/(10n)⌋−n−1≥n, N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, δ=|E_b^(k)|/2^K. Sur une face propre de dimension j, W=2ʲ et u=m+j²+1. Lecteurs et producteurs B₂ non uniformes, partage libre.

Une correction par blocs d’un quadratique à quatre évaluations indépendantes donne un approximant de tout centre et majore le rayon. Un comptage de volume fournit le minorant au même exposant à j=k.

Version 1 · Direction-PNE · `depot:CYC-0068/demonstration` · `depot:CYC-0068/experience` · `depot:CYC-0068/critique` · `depot:CYC-0068/formalisation` · `depot:CYC-0068/audit`

Relecture de C-435@1 · interne (déclarée) · audit68 · Contrôle indépendant du résultat et de ses quantificateurs dans CYC-0068.

Preuve relue `abe63395f9081aab2bbce5a30d990ff1c58814aa0a52195957ebd80d6d3e2102` · Compte rendu `depot:CYC-0068/audit` (`e67dc6c940a032b1e65438f58e2912c511b1d4eaa4eba05e0d6764aac28c6254`)

CYC-0068, démonstration et contrôle de confrontation. CYC-0063 §§1,6. Chow, Almost-natural proofs, 2011, théorème 5. Razborov et Rudich, Natural proofs, 1997, §§2 et 4.

## C-436

c=10; 0<β≤1/4 et γ=β/2 fixés avant n. m=⌊2^(γn)/(10n)⌋−n−1≥n, N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, δ=|E_b^(k)|/2^K. Sur une face propre de dimension j, W=2ʲ et u=m+j²+1. Lecteurs et producteurs B₂ non uniformes, partage libre.

Même 2ⁿ boules sûres rejettent en tout une masse qui tend vers zéro, tandis que la masse requise tend vers un. Le centre non uniforme, la taille et même le recouvrement des faces sont permis dans cette obstruction.

Version 1 · Direction-PNE · `depot:CYC-0068/demonstration` · `depot:CYC-0068/experience` · `depot:CYC-0068/critique` · `depot:CYC-0068/formalisation` · `depot:CYC-0068/audit`

Relecture de C-436@1 · interne (déclarée) · audit68 · Contrôle indépendant du résultat et de ses quantificateurs dans CYC-0068.

Preuve relue `abe63395f9081aab2bbce5a30d990ff1c58814aa0a52195957ebd80d6d3e2102` · Compte rendu `depot:CYC-0068/audit` (`e67dc6c940a032b1e65438f58e2912c511b1d4eaa4eba05e0d6764aac28c6254`)

CYC-0068, démonstration et contrôle de confrontation. CYC-0063 §§1,6. Chow, Almost-natural proofs, 2011, théorème 5. Razborov et Rudich, Natural proofs, 1997, §§2 et 4.

## C-437

c=10; 0<β≤1/4 et γ=β/2 fixés avant n. m=⌊2^(γn)/(10n)⌋−n−1≥n, N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, δ=|E_b^(k)|/2^K. Sur une face propre de dimension j, W=2ʲ et u=m+j²+1. Lecteurs et producteurs B₂ non uniformes, partage libre.

Le masque spécialisé ajoute au plus k²+1 portes. L’inclusion des boules de coût fournit la densité. La réalisation ordinaire dans ce budget est une condition ouverte.

Version 1 · Direction-PNE · `depot:CYC-0068/demonstration` · `depot:CYC-0068/experience` · `depot:CYC-0068/critique` · `depot:CYC-0068/formalisation` · `depot:CYC-0068/audit`

Relecture de C-437@1 · interne (déclarée) · audit68 · Contrôle indépendant du résultat et de ses quantificateurs dans CYC-0068.

Preuve relue `abe63395f9081aab2bbce5a30d990ff1c58814aa0a52195957ebd80d6d3e2102` · Compte rendu `depot:CYC-0068/audit` (`e67dc6c940a032b1e65438f58e2912c511b1d4eaa4eba05e0d6764aac28c6254`)

CYC-0068, démonstration et contrôle de confrontation. CYC-0063 §§1,6. Chow, Almost-natural proofs, 2011, théorème 5. Razborov et Rudich, Natural proofs, 1997, §§2 et 4.

## C-438

c=10; 0<β≤1/4 et γ=β/2 fixés avant n. m=⌊2^(γn)/(10n)⌋−n−1≥n, N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, δ=|E_b^(k)|/2^K. Sur une face propre de dimension j, W=2ʲ et u=m+j²+1. Lecteurs et producteurs B₂ non uniformes, partage libre.

Les copies utilisent j=⌊θn⌋ avec γ/σ<θ<1/[2(d+a)]. À l’égalité, retrancher (log₂ n)/(2σ) à la dimension θn. Pour la réciproque, relever la couverture dense en rejet par le quotient des tables complètes. Pour tout β<β₀ choisir β/β₀<θ<1 et utiliser le véritable exposant de sa masse acceptante.

Version 1 · Direction-PNE · `depot:CYC-0068/demonstration` · `depot:CYC-0068/experience` · `depot:CYC-0068/critique` · `depot:CYC-0068/formalisation` · `depot:CYC-0068/audit`

Relecture de C-438@1 · interne (déclarée) · audit68 · Contrôle indépendant du résultat et de ses quantificateurs dans CYC-0068.

Preuve relue `abe63395f9081aab2bbce5a30d990ff1c58814aa0a52195957ebd80d6d3e2102` · Compte rendu `depot:CYC-0068/audit` (`e67dc6c940a032b1e65438f58e2912c511b1d4eaa4eba05e0d6764aac28c6254`)

CYC-0068, démonstration et contrôle de confrontation. CYC-0063 §§1,6. Chow, Almost-natural proofs, 2011, théorème 5. Razborov et Rudich, Natural proofs, 1997, §§2 et 4.

## C-439

c=10; 0<β≤1/4 et γ=β/2 fixés avant n. m=⌊2^(γn)/(10n)⌋−n−1≥n, N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, δ=|E_b^(k)|/2^K. Sur une face propre de dimension j, W=2ʲ et u=m+j²+1. Lecteurs et producteurs B₂ non uniformes, partage libre.

Toute fibre cohérente de rang au plus h contient une table de poids au plus h, réalisable avec ≤u portes par union de points. Si h=W, toutes les tables sont faciles. Le nombre de feuilles n’est pas borné ainsi pour tout DAG.

Version 1 · Direction-PNE · `depot:CYC-0068/demonstration` · `depot:CYC-0068/experience` · `depot:CYC-0068/critique` · `depot:CYC-0068/formalisation` · `depot:CYC-0068/audit`

Relecture de C-439@1 · interne (déclarée) · audit68 · Contrôle indépendant du résultat et de ses quantificateurs dans CYC-0068.

Preuve relue `abe63395f9081aab2bbce5a30d990ff1c58814aa0a52195957ebd80d6d3e2102` · Compte rendu `depot:CYC-0068/audit` (`e67dc6c940a032b1e65438f58e2912c511b1d4eaa4eba05e0d6764aac28c6254`)

CYC-0068, démonstration et contrôle de confrontation. CYC-0063 §§1,6. Chow, Almost-natural proofs, 2011, théorème 5. Razborov et Rudich, Natural proofs, 1997, §§2 et 4.

## C-440

c=10; 0<β≤1/4 et γ=β/2 fixés avant n. m=⌊2^(γn)/(10n)⌋−n−1≥n, N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, δ=|E_b^(k)|/2^K. Sur une face propre de dimension j, W=2ʲ et u=m+j²+1. Lecteurs et producteurs B₂ non uniformes, partage libre.

Pour toute correction g de coût ≤m−2 et toute quadratique q, g⊕q appartient à π(S) par les deux gardes fixées à un et le masque homogène. La synthèse de la preuve laisse deux portes libres. L’inclusion π(S)⊆E_u transporte le minorant à j=k. Corollaire du contrôle papier et de l’audit.

Version 1 · Direction-PNE · `depot:CYC-0068/demonstration` · `depot:CYC-0068/experience` · `depot:CYC-0068/critique` · `depot:CYC-0068/formalisation` · `depot:CYC-0068/audit`

Relecture de C-440@1 · interne (déclarée) · audit68 · Contrôle indépendant du résultat et de ses quantificateurs dans CYC-0068.

Preuve relue `3192c9bbb32d7341dde6bd0c71b2cda2285b08cb19f017cf4e9292bd7c2783a9` · Compte rendu `depot:CYC-0068/audit` (`e67dc6c940a032b1e65438f58e2912c511b1d4eaa4eba05e0d6764aac28c6254`)

CYC-0068, démonstration et contrôle de confrontation. CYC-0063 §§1,6. Chow, Almost-natural proofs, 2011, théorème 5. Razborov et Rudich, Natural proofs, 1997, §§2 et 4.

## C-441

Orientation indiquée, décisions sur la promesse de C-427, racine active et tout emballage licite. T=−1 est un centre de Hermite retenu.

Les formes valent 0 ou −1 et chaque égalité sommée a poids 1, 2 ou 5. Le compte est positif et inférieur au module 2^{p_t}. La famille stricte atteint réellement un étage actif.

Version 1 · direction-pnp · [CYC-0069-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0069-reponse.md) · `depot:CYC-0069/audit`

Relecture de C-441@1 · interne (déclarée) · audit69 · Centre −1 réellement retenu et non nul à la précision fixée, pour toute racine active de cette orientation sans clause vide.

Preuve relue `28b7cde8c2717ef6525d955cad547b37dd4eefe6d195fb3fe061c16bbb07e562` · Compte rendu `depot:CYC-0069/audit` (`ddc7af41742a0e39ecbdde42c577b8f24f1aa1737bdf88d6c7950a394f879b52`)

## C-442

Résumé de présence uniquement dans le noyau de récupération, coefficients repérés par centre et rang. Le banc à quatre fils vérifie une identité locale ; les tailles inférieures aux seuils du solveur complet utilisent le repli direct.

Les 46 positions non nulles sur 48 et les quatre contributions présentes coïncident, mais les sommes signées donnent 1 et 0. La lecture des seuls supports ne distingue donc pas les deux entrées.

Version 1 · direction-pnp · [CYC-0069-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0069-reponse.md) · `depot:CYC-0069/audit` · `depot:CYC-0069/experience`

Relecture de C-442@1 · interne (déclarée) · audit69 · Les quatre contributions ont été reconstruites indépendamment ; la collision des supports est exacte et la nature locale du petit banc est explicite.

Preuve relue `28b7cde8c2717ef6525d955cad547b37dd4eefe6d195fb3fe061c16bbb07e562` · Compte rendu `depot:CYC-0069/audit` (`ddc7af41742a0e39ecbdde42c577b8f24f1aa1737bdf88d6c7950a394f879b52`)

## C-443

3-CNF brute, même réseau initial direct, suppression des tautologies et répétitions, possibilité de multiarêtes, traitement des clauses vides. b peut être v sous m≤5v.

Choisir la valeur d’une variable résiduelle oriente une seule arête. Une composante connexe est orientable avec un entrant par sommet exactement lorsque e≥n ; une arête de cycle et la forêt attachée donnent la construction.

Version 1 · direction-pnp · [CYC-0069-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0069-reponse.md) · `depot:CYC-0069/audit` · [orientations.md](../../laboratoire/07_EXPERIMENTS/CYC-0069/orientations.md)

Relecture de C-443@1 · interne (déclarée) · audit69 · L’orientation d’un cycle et d’une forêt issue de ce cycle suffit sous la condition e≥n ; le calcul et la borne en b ont été vérifiés.

Preuve relue `28b7cde8c2717ef6525d955cad547b37dd4eefe6d195fb3fe061c16bbb07e562` · Compte rendu `depot:CYC-0069/audit` (`ddc7af41742a0e39ecbdde42c577b8f24f1aa1737bdf88d6c7950a394f879b52`)

## C-444

Glace Ih étiquetée de période quatre, lecture 0 de A vers B, quotas deux-deux, poids initial huit et désaccord cyclique initial quatre. Les cycles simples cachés dirigés au moment du retournement ont longueur au plus huit.

Couverture exhaustive des produits de couches sur 2 700 secteurs. Dénombrement distinct par rangées puis chemins vérifiés pour toutes les classes qui manquent les ancres.

Version 1 · direction70 · `depot:CYC-0070/demonstration` · `depot:CYC-0070/experience` · `depot:CYC-0070/critique` · `depot:CYC-0070/formalisation` · `depot:CYC-0070/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0070/reponse.md) · [profils.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0070/profils.cpp) · [detours.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0070/detours.cpp) · [verifier_detours.py](../../laboratoire/07_EXPERIMENTS/CYC-0070/verifier_detours.py) · [b_profils.tsv](../../laboratoire/07_EXPERIMENTS/CYC-0070/b_profils.tsv) · [CYC-0070-profils.jsonl](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-profils.jsonl) · [CYC-0070-detours.jsonl](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-detours.jsonl)

Relecture de C-444@1 · interne (déclarée) · audit70 · Couverture exhaustive des produits de couches sur 2 700 secteurs. Dénombrement distinct par rangées puis chemins vérifiés pour toutes les classes qui manquent les ancres.

Preuve relue `8c25f38e2fe47ec9c8f71514329b735e8cded67f741a5ca903ca932b04b99771` · Compte rendu `depot:CYC-0070/audit` (`f15aca37638246a84622c7a7e3dfb61dc2ed9f129a2d3648a02cd897fe118122`)

## C-445

Glace Ih étiquetée de période quatre, lecture 0 de A vers B, quotas deux-deux, poids initial huit et désaccord cyclique initial quatre. Les cycles simples cachés dirigés au moment du retournement ont longueur au plus huit.

Les 2 934 classes sans ancre dans le graphe de préparation contiennent ensemble 31 828 584 orientations. Leur obstruction est limitée à ces mouvements.

Version 1 · direction70 · `depot:CYC-0070/demonstration` · `depot:CYC-0070/experience` · `depot:CYC-0070/critique` · `depot:CYC-0070/formalisation` · `depot:CYC-0070/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0070/reponse.md) · [profils.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0070/profils.cpp) · [detours.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0070/detours.cpp) · [verifier_detours.py](../../laboratoire/07_EXPERIMENTS/CYC-0070/verifier_detours.py) · [b_profils.tsv](../../laboratoire/07_EXPERIMENTS/CYC-0070/b_profils.tsv) · [CYC-0070-profils.jsonl](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-profils.jsonl) · [CYC-0070-detours.jsonl](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-detours.jsonl)

Relecture de C-445@1 · interne (déclarée) · audit70 · Les 2 934 classes sans ancre dans le graphe de préparation contiennent ensemble 31 828 584 orientations. Leur obstruction est limitée à ces mouvements.

Preuve relue `8c25f38e2fe47ec9c8f71514329b735e8cded67f741a5ca903ca932b04b99771` · Compte rendu `depot:CYC-0070/audit` (`f15aca37638246a84622c7a7e3dfb61dc2ed9f129a2d3648a02cd897fe118122`)

## C-446

Glace Ih étiquetée de période quatre, lecture 0 de A vers B, quotas deux-deux, poids initial huit et désaccord cyclique initial quatre. Les cycles simples cachés dirigés au moment du retournement ont longueur au plus huit.

1 083 sorties d’un cycle, 1 559 de deux et 292 de trois ont été rejouées sous la lecture d’origine. Les 1 963 classes d’arrivée mixtes appartiennent au complément établi avant tout détour.

Version 1 · direction70 · `depot:CYC-0070/demonstration` · `depot:CYC-0070/experience` · `depot:CYC-0070/critique` · `depot:CYC-0070/formalisation` · `depot:CYC-0070/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0070/reponse.md) · [profils.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0070/profils.cpp) · [detours.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0070/detours.cpp) · [verifier_detours.py](../../laboratoire/07_EXPERIMENTS/CYC-0070/verifier_detours.py) · [b_profils.tsv](../../laboratoire/07_EXPERIMENTS/CYC-0070/b_profils.tsv) · [CYC-0070-profils.jsonl](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-profils.jsonl) · [CYC-0070-detours.jsonl](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-detours.jsonl)

Relecture de C-446@1 · interne (déclarée) · audit70 · 1 083 sorties d’un cycle, 1 559 de deux et 292 de trois ont été rejouées sous la lecture d’origine. Les 1 963 classes d’arrivée mixtes appartiennent au complément établi avant tout détour.

Preuve relue `8c25f38e2fe47ec9c8f71514329b735e8cded67f741a5ca903ca932b04b99771` · Compte rendu `depot:CYC-0070/audit` (`f15aca37638246a84622c7a7e3dfb61dc2ed9f129a2d3648a02cd897fe118122`)

## C-447

Modèle de C-427 : circuits à portes binaires arbitraires, 3-CNF à v variables et au plus 5v clauses, machines multirubans, solveur déterministe exact de temps T. B(n) = ⌊U_T(n)/K⌋, u(n) = U_T(n). « Longueur difficile » : n tel que le langage exige plus que la borne à la longueur dn. Le seuil N₀ dépend du solveur. Le résultat ne vaut pas pour le W d’origine sur une source unaire par blocs. Le maillon local de C-427 est repris sans nouvel audit.

Diagonalisation retardée auto-référente sur les codes bourrés, inversion finale tronquée aux choix du vérificateur. Arguments redémontrés par l’audit Claude, qui exige k ≥ 2.

Version 1 · Claude-direction-transfert · `depot:CYC-0067/formalisation` · `depot:CYC-0067/critique` · `depot:CYC-0067/audit`

## C-448

Modèle de C-427 : circuits à portes binaires arbitraires, 3-CNF à v variables et au plus 5v clauses, machines multirubans, solveur déterministe exact de temps T. B(n) = ⌊U_T(n)/K⌋, u(n) = U_T(n). « Longueur difficile » : n tel que le langage exige plus que la borne à la longueur dn. V_A dépend du solveur. La borne en racine cubique ne dépasse la garantie triviale 2n−1 que si u(n)/log u(n) croît plus vite que n³. Statut de H_S dans la littérature non contrôlé.

Dénombrement direct avec 3-CNF de O(s³ log s) variables et sélection de la première table certifiée par requêtes NP ; suffisance de H_S par le maillon local. Redémontré par l’audit, qui note que le champ v n’est pas indispensable.

Version 1 · Claude-direction-transfert · `depot:CYC-0067/formalisation` · `depot:CYC-0067/critique` · `depot:CYC-0067/audit` · `depot:CYC-0067/experience`

## C-449

Modèle de C-427 : circuits à portes binaires arbitraires, 3-CNF à v variables et au plus 5v clauses, machines multirubans, solveur déterministe exact de temps T. B(n) = ⌊U_T(n)/K⌋, u(n) = U_T(n). « Longueur difficile » : n tel que le langage exige plus que la borne à la longueur dn. Version de la démonstration initiale, avant restriction aux codes bourrables.

Objection de la critique, acceptée par l’auteur.

Version 1 · Claude-direction-transfert · `depot:CYC-0067/critique` · `depot:CYC-0067/formalisation`

## C-450

En période 4, avec la liaison 0 fixée de A vers B, toute orientation compatible rejoint \(P\) par retournements de cycles simples cachés, dirigés au moment du retournement et de longueur au plus huit. Dans tout état compatible on peut donc retourner exactement tout cycle simple caché dirigé, notamment chacun des 5 166 décagones dans chaque extérieur qui le dirige.

Réseau étiqueté de glace Ih reseau(4), 128 sites, 256 liaisons, lecture 0 de A vers B. Toutes les orientations réalisables ont deux entrées et deux sorties par site. Chaque mouvement retourne un cycle simple caché de longueur six ou huit, dirigé au moment du retournement.

Les 53 987 règles ont des chemins vérifiés de longueur un à cinq. Deux contrôles RUP établissent la couverture de toutes les orientations différentes de P : 3 340 329 ajouts monolithiques et réfutation indépendante des 256 branches. La double normalisation restaure tous les bits extérieurs.

Version 2 · direction-documentaire-76 · [CYC-0071-normalisation.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0071-normalisation.md) · [normalisation.py](../../laboratoire/07_EXPERIMENTS/CYC-0071/normalisation.py) · [verifier_rup.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0071/verifier_rup.cpp) · `depot:CYC-0071/critique` · `depot:CYC-0071/formalisation` · `depot:CYC-0071/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0071/reponse.md) · [CYC-0071-decagones.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0071-decagones.json) · `depot:CYC-0076/demonstration` · `depot:CYC-0076/audit`

Relecture de C-450@1 · interne (déclarée) · audit71 · Les 53 987 règles ont des chemins vérifiés de longueur un à cinq. Deux contrôles RUP établissent la couverture de toutes les orientations différentes de P : 3 340 329 ajouts monolithiques et réfutation indépendante des 256 branches. La double normalisation restaure tous les bits extérieurs.

Preuve relue `859339b3cd30c1d955d3c89c2a2e1f72a4d0eb8218e15a579ec5797a3d3c7acb` · Compte rendu `depot:CYC-0071/audit` (`65498ae85743c3b8457beb8d930c703cd0ced2cb82c3acea5df0abcab6f13bc0`)

## C-451

Réseau étiqueté de glace Ih reseau(4), 128 sites, 256 liaisons, lecture 0 de A vers B. Toutes les orientations réalisables ont deux entrées et deux sorties par site. Chaque mouvement retourne un cycle simple caché de longueur six ou huit, dirigé au moment du retournement.

Les quotas, la lecture et le test sur chaque minimum extérieur sont vérifiés par 506 876 ajouts RUP. Le dépilage après les deux mouvements centraux restitue chaque bit extérieur. Avec les transports marqués et les cordes, cet argument particulier couvre 2 393 supports.

Version 1 · direction71 · `depot:CYC-0071/demonstration` · [historique.py](../../laboratoire/07_EXPERIMENTS/CYC-0071/historique.py) · [portee.py](../../laboratoire/07_EXPERIMENTS/CYC-0071/portee.py) · `depot:CYC-0071/critique` · `depot:CYC-0071/formalisation` · `depot:CYC-0071/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0071/reponse.md) · [CYC-0071-decagones.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0071-decagones.json)

Relecture de C-451@1 · interne (déclarée) · audit71 · Les quotas, la lecture et le test sur chaque minimum extérieur sont vérifiés par 506 876 ajouts RUP. Le dépilage après les deux mouvements centraux restitue chaque bit extérieur. Avec les transports marqués et les cordes, cet argument particulier couvre 2 393 supports.

Preuve relue `8b098334177572d252597bdd5daf4c90ac61a59707081d7ef846bd7dcddf3207` · Compte rendu `depot:CYC-0071/audit` (`65498ae85743c3b8457beb8d930c703cd0ced2cb82c3acea5df0abcab6f13bc0`)

## C-452

Réseau étiqueté de glace Ih reseau(4), 128 sites, 256 liaisons, lecture 0 de A vers B. Toutes les orientations réalisables ont deux entrées et deux sorties par site. Chaque mouvement retourne un cycle simple caché de longueur six ou huit, dirigé au moment du retournement.

Un test sur tous les masques natifs exclut toute paire de la différence voulue pour 375 décagones. Un des 375 possède un état dont la distance exacte au retournement vaut sept.

Version 1 · direction71 · `depot:CYC-0071/demonstration` · [b_verifier.py](../../laboratoire/07_EXPERIMENTS/CYC-0071/b_verifier.py) · [b_supports.py](../../laboratoire/07_EXPERIMENTS/CYC-0071/b_supports.py) · `depot:CYC-0071/critique` · `depot:CYC-0071/formalisation` · `depot:CYC-0071/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0071/reponse.md) · [CYC-0071-decagones.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0071-decagones.json)

Relecture de C-452@1 · interne (déclarée) · audit71 · Un test sur tous les masques natifs exclut toute paire de la différence voulue pour 375 décagones. Un des 375 possède un état dont la distance exacte au retournement vaut sept.

Preuve relue `8b098334177572d252597bdd5daf4c90ac61a59707081d7ef846bd7dcddf3207` · Compte rendu `depot:CYC-0071/audit` (`65498ae85743c3b8457beb8d930c703cd0ced2cb82c3acea5df0abcab6f13bc0`)

## C-453

Fibre étiquetée de glace Ih de période quatre, lecture 0 orientée de A vers B et seul plafond sur la longueur des cycles simples cachés dirigés dans chaque état.

En période 4, avec pour seule lecture la liaison 0 de A vers B, C-382@1 donne la borne inférieure de huit pour la paire \(P,Q\), détours compris. C-450@2 donne la borne supérieure de huit pour toute la fibre sous la même lecture, puisque chaque orientation rejoint \(P\) par des cycles simples cachés, dirigés au moment du retournement et de longueur au plus huit. Ces mouvements étant réversibles, deux orientations quelconques se relient par \(P\). Le seuil de connexité est donc exactement huit.

Version 2 · direction-documentaire-76 · `depot:CYC-0053/demonstration` · `depot:CYC-0053/audit` · [CYC-0071-normalisation.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0071-normalisation.md) · `depot:CYC-0071/audit` · `depot:CYC-0076/demonstration` · `depot:CYC-0076/audit`

Relecture de C-453@2 · interne (déclarée) · relecteur-raccord-76 · Avis favorable au résultat reproduit. Avec la seule liaison 0 de A vers B, C-382 donne huit comme borne inférieure pour P,Q et C-450 donne huit comme borne supérieure pour toute la fibre par réversibilité.

Preuve relue `d2c2c7ca927c1cb56a3301de74797865fb02c82d67f8735a67a49d5ce8728d5b` · Compte rendu [C-453-revision-2.md](../../laboratoire/05_PROOFS/CRITICISM/C-453-revision-2.md) (`f9e8f28b7351f6943e26d2f84fed45a97839312728e9f690bf1ba111bf5a09b1`)

## C-454

Relations booléennes énumérées en entier ; littéraux signés et observations inclus quand le cycle les autorise ; décision sur instances libres, sans restriction de structure. Les gabarits sont une lecture de l’inventaire ; les huit relations de F61 ne sont pas reconstructibles depuis les pièces.

Huit verdicts sont fermes et repris dans C-465. Le neuvième, le gabarit parités avec égalité gardée de la fiche 61, dépend du relevé de ses signes : deux lectures signées donnent un masque vide ; parités paires avec garde positive conservent la constante 0 ; parité impaire ternaire avec garde positive conserve la constante 1. Recalculé par l’audit de CYC-0074. Réexamen : relever les huit relations de la fiche 61.

Version 2 · Claude-direction-symetries · `depot:CYC-0072/experience` · `depot:CYC-0072/audit` · `depot:CYC-0074/audit`

## C-455

Instances explicites à variables libres. Le temps linéaire et la construction du modèle annoncés ne sont pas testés. Nouveauté non établie.

Critère proposé par le contradicteur de CYC-0072, éprouvé par son audit sur 714 018 instances énumérées et 200 000 aléatoires sans écart. Antécédent publié pour les composantes fermées : un graphe eulérien signé connexe admet un flot partout égal à ±1 exactement quand son nombre d’arêtes négatives est pair (théorème principal (b), cas attribué à Xu et Zhang). Sites = sommets, variables = arêtes, deux occurrences de même signe = arête négative ; traduction redémontrée et recalculée par l’audit de CYC-0074. Aucune nouveauté pour ce cas. L’énoncé publié est seulement lu ; convention de signe et boucles de l’article à confirmer ; raccord du cas à extrémités libres non vérifié.

Version 2 · Claude-direction-symetries · `depot:CYC-0072/critique` · `depot:CYC-0072/audit` · `depot:CYC-0074/audit`

Máčajová et Škoviera, Nowhere-zero flows on signed eulerian graphs, <https://arxiv.org/abs/1408.1703>

## C-456

Réduction de la démonstration initiale de CYC-0072.

Contre-exemple de la démonstration elle-même, élargi par la critique et accepté par l’auteur.

Version 1 · Claude-direction-symetries · `depot:CYC-0072/critique` · `depot:CYC-0072/formalisation`

## C-457

Cercle de n ≥ 5 positions portant un bit ; chaque fenêtre de trois positions consécutives contient les deux valeurs ; t clauses de trois littéraux signés sur trois positions distinctes, à supports deux à deux disjoints ; n en unaire. Réduction depuis #3-SAT par écart ℓ entre copies et interpolation de l’évaluation formelle en ℓ = 0 ; non parcimonieuse. Résultats de Valiant, Dyer–Greenhill et Hall cités sans relecture des originaux. Priorité bibliographique indéterminée.

Démonstration critiquée et corrigée ; point central redémontré par l’audit ; extrapolation recalculée par la direction sur cinq formules en entiers exacts et par l’audit avec un code indépendant.

Version 1 · Claude-direction-symetries · `depot:CYC-0073/formalisation` · `depot:CYC-0073/critique` · `depot:CYC-0073/experience` · `depot:CYC-0073/audit`

## C-458

Cercle de n ≥ 5 positions portant un bit ; chaque fenêtre de trois positions consécutives contient les deux valeurs ; t clauses de trois littéraux signés sur trois positions distinctes, à supports deux à deux disjoints ; n en unaire. La seconde affirmation est un corollaire de la première. Le cas des incidences planaires est ouvert.

Programmation dynamique sur décomposition arborescente ; relu par l’audit, qui note le statut de corollaire.

Version 1 · Claude-direction-symetries · `depot:CYC-0073/formalisation` · `depot:CYC-0073/audit`

## C-459

Cercle de n ≥ 5 positions portant un bit ; chaque fenêtre de trois positions consécutives contient les deux valeurs ; t clauses de trois littéraux signés sur trois positions distinctes, à supports deux à deux disjoints ; n en unaire. Lecture de la démonstration initiale.

Contre-exemples de la critique, acceptés par l’auteur.

Version 1 · Claude-direction-symetries · `depot:CYC-0073/critique` · `depot:CYC-0073/formalisation`

## C-460

Graphe étiqueté reseau(6), 432 sites et 864 liaisons, lecture 0 orientée de A vers B et exactement deux entrées et deux sorties sur le graphe entier. Mouvements cachés simples dirigés dans l’état courant, sans restriction sur les états initiaux.

Les contrôleurs de la réfutation propositionnelle couvrent toutes les orientations. La vérification directe des clauses exclut les hypothèses parasites.

Version 1 · direction75 · `depot:CYC-0075/demonstration` · `depot:CYC-0075/experience` · `depot:CYC-0075/critique` · `depot:CYC-0075/formalisation` · `depot:CYC-0075/audit` · [mobilite.py](../../laboratoire/07_EXPERIMENTS/CYC-0075/mobilite.py) · [verifier_dimacs.py](../../laboratoire/07_EXPERIMENTS/CYC-0075/verifier_dimacs.py) · [CYC-0075-mobilite.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0075-mobilite.json) · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0075/reponse.md)

Relecture de C-460@1 · interne (déclarée) · audit75 · Les contrôleurs de la réfutation propositionnelle couvrent toutes les orientations. La vérification directe des clauses exclut les hypothèses parasites.

Preuve relue `cef66502e48c419f0366cdd69c26fdfdcf5cbfec73df176d1687a1dee6fb366b` · Compte rendu `depot:CYC-0075/audit` (`a491c2f4a2f02b614288925fae2bd0fe542c0588a25fd6623127cc435a308071`)

## C-461

Graphe étiqueté reseau(6), 432 sites et 864 liaisons, lecture 0 orientée de A vers B et exactement deux entrées et deux sorties sur le graphe entier. Mouvements cachés simples dirigés dans l’état courant, sans restriction sur les états initiaux.

La borne supérieure résulte de la réfutation universelle. Le graphe dirigé caché de P a maille douze, vérifiée par distances et par l’inventaire indépendant des 781 supports dirigés à cette longueur.

Version 1 · direction75 · `depot:CYC-0075/demonstration` · `depot:CYC-0075/experience` · `depot:CYC-0075/critique` · `depot:CYC-0075/formalisation` · `depot:CYC-0075/audit` · [mobilite.py](../../laboratoire/07_EXPERIMENTS/CYC-0075/mobilite.py) · [verifier_dimacs.py](../../laboratoire/07_EXPERIMENTS/CYC-0075/verifier_dimacs.py) · [CYC-0075-mobilite.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0075-mobilite.json) · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0075/reponse.md)

Relecture de C-461@1 · interne (déclarée) · audit75 · La borne supérieure résulte de la réfutation universelle. Le graphe dirigé caché de P a maille douze, vérifiée par distances et par l’inventaire indépendant des 781 supports dirigés à cette longueur.

Preuve relue `cef66502e48c419f0366cdd69c26fdfdcf5cbfec73df176d1687a1dee6fb366b` · Compte rendu `depot:CYC-0075/audit` (`a491c2f4a2f02b614288925fae2bd0fe542c0588a25fd6623127cc435a308071`)

## C-462

Cercle de n ≥ 5 positions portant un bit ; chaque fenêtre de trois positions consécutives contient les deux valeurs ; t clauses de trois littéraux signés sur trois positions distinctes, à supports deux à deux disjoints ; n en unaire. Sous les deux acquis de CYC-0073 : dureté du comptage sans promesse et critère de parité équivalent à la planarité. Chaîne : planarisation parcimonieuse par croisement à trois XOR en NAND, contour d’un arbre rangeant les variables sur une courbe fermée, groupes 0, a, ¬a, 1, écart 6k, extraction entière en 2s + 1 appels ; réduction non parcimonieuse. Contour automatique et routage global non exécutés. Références non relues ; priorité bibliographique indéterminée.

Démonstration critiquée sans erreur trouvée ; maillons redémontrés par l’audit ; extraction recalculée par la direction sur onze sources et par l’audit sur cinq sources avec un code indépendant, en entiers exacts.

Version 1 · Claude-direction-symetries · `depot:CYC-0074/formalisation` · `depot:CYC-0074/critique` · `depot:CYC-0074/experience` · `depot:CYC-0074/audit`

Relecture de C-462@1 · interne (déclarée) · Codex-contre-audit-geometrique · Chaîne complète reproduite depuis K3,3. Les 1671 requêtes ont une incidence complète planaire et donnent exactement cinq modèles. Un témoin altéré conserve six modèles sur des incidences non planaires.

Preuve relue `2b490af3224cb56b4bd51945dcda43770d0fc5487e3bfb4dd48ad142ac9831ff` · Compte rendu [CYC-0074-contre-audit-verdict-1.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0074-contre-audit-verdict-1.md) (`a9f0efe602b1e27ca95dc61e75e656c0d844b5ef2e798bfb98e5b6c4d63edc1e`)

## C-463

Cercle de n ≥ 5 positions portant un bit ; chaque fenêtre de trois positions consécutives contient les deux valeurs ; t clauses de trois littéraux signés sur trois positions distinctes, à supports deux à deux disjoints ; n en unaire. Inclusion-exclusion sur les clauses retirées, chaque violation fixant trois bits ; le reste est un compte à une page de largeur arborescente bornée. La dureté pour h libre est un résultat de pire cas.

Démontré par l’auteur et étendu par le contradicteur ; redémontré et recalculé par l’audit (120 instances sur 120, h jusqu’à 3 ; blocs de six pour r de 1 à 5).

Version 1 · Claude-direction-symetries · `depot:CYC-0074/formalisation` · `depot:CYC-0074/critique` · `depot:CYC-0074/audit`

## C-464

Cercle de n ≥ 5 positions portant un bit ; chaque fenêtre de trois positions consécutives contient les deux valeurs ; t clauses de trois littéraux signés sur trois positions distinctes, à supports deux à deux disjoints ; n en unaire. Lecture naïve de l’expérience, avant la règle d’ordre des copies.

Défaut observé par la direction pendant l’expérience, témoin donné par le contradicteur, confirmé par l’audit.

Version 1 · Claude-direction-symetries · `depot:CYC-0074/experience` · `depot:CYC-0074/critique` · `depot:CYC-0074/audit`

## C-465

Relations booléennes énumérées en entier ; littéraux signés et observations inclus quand le cycle les autorise ; décision sur instances libres, sans restriction de structure. Les gabarits sont une lecture de l’inventaire. Variante de C-454 limitée aux verdicts fermes.

Énumération exhaustive par le calculateur de la direction, recalculée par l’audit de CYC-0072 avec un code indépendant ; sa section 2 réserve le gabarit de la fiche 61.

Version 1 · Claude-direction-symetries · `depot:CYC-0072/experience` · `depot:CYC-0072/audit`

## C-466

Réseau étiqueté reseau(6), bit de la liaison 0 fixé à 1 (A vers B), deux entrées et deux sorties par site. Les cycles simples cachés sont dirigés dans l’état où on les retourne.

Les doubles tours relient les onze classes dans les trois modes de couche. Les excursions relient les 21 classes de feuillet depuis tout sextuplet. Les préparations restaurent les auxiliaires.

Version 1 · Direction77 · `depot:CYC-0077/demonstration` · [verticales.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/verticales.py) · [verticales.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0077/verticales.cpp) · [couplages.hpp](../../laboratoire/07_EXPERIMENTS/CYC-0077/couplages.hpp) · [a_excursions.md](../../laboratoire/07_EXPERIMENTS/CYC-0077/a_excursions.md) · [a_excursions.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0077/a_excursions.cpp) · [a_excursions.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/a_excursions.py) · `depot:CYC-0077/critique`

Relecture de C-466@1 · interne (déclarée) · Fib77-Audit · Raccord des deux familles validé depuis chaque représentant.

Preuve relue `a3849927796a500c5c93b9da8e1858668ca38b93ee6a6ebecf3a611a29e39128` · Compte rendu `depot:CYC-0077/audit` (`4d9f0c19f2b86870ce179317f37979c4bce38c5a9b5d2b0e052dda9290b046b9`)

## C-467

Réseau étiqueté reseau(6), bit de la liaison 0 fixé à 1 (A vers B), deux entrées et deux sorties par site. Les cycles simples cachés sont dirigés dans l’état où on les retourne.

La décomposition du désaccord et deux calculs indépendants couvrent exhaustivement la boule. Le second programme rejoue les dix mouvements de l’hélice.

Version 1 · Direction77 · `depot:CYC-0077/formalisation` · [verifier_rayon.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/verifier_rayon.py) · [verifier_detour.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/verifier_detour.py) · [boule.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/boule.py) · `depot:CYC-0077/critique`

Relecture de C-467@1 · interne (déclarée) · Fib77-Audit · Couverture exhaustive du rayon et détour complet de l’hélice validés.

Preuve relue `a7d857e2c23b04858916037c0840e786860dd8284d98cb095dc100bb0cb1b7a5` · Compte rendu `depot:CYC-0077/audit` (`4d9f0c19f2b86870ce179317f37979c4bce38c5a9b5d2b0e052dda9290b046b9`)

## C-468

Réseau étiqueté reseau(6), bit de la liaison 0 fixé à 1 (A vers B), deux entrées et deux sorties par site. Les cycles simples cachés sont dirigés dans l’état où on les retourne.

Les directions réalisées depuis P ou un voisin engendrent tout le réseau entier des circulations par pivots unités. La composante de P réalise chaque motif prolongeable sur chaque paire.

Version 1 · Direction77 · `depot:CYC-0077/exploration-b` · [b_invariants.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/b_invariants.py) · `depot:CYC-0077/critique`

Relecture de C-468@1 · interne (déclarée) · Fib77-Audit · Génération entière et couverture des motifs à deux sites validées.

Preuve relue `3224a435dd91d8f06c05fbfd8bb610ddf13118cc67f42f46beff47ec25d4b705` · Compte rendu `depot:CYC-0077/audit` (`4d9f0c19f2b86870ce179317f37979c4bce38c5a9b5d2b0e052dda9290b046b9`)

## C-469

Réseau étiqueté reseau(6), bit de la liaison 0 fixé à 1 (A vers B), deux entrées et deux sorties par site. Les cycles simples cachés sont dirigés dans l’état où on les retourne.

Certains états aux deux types mixtes sont raccordés. La couverture de toutes les transitions entre classes à poids vertical intermédiaire et un certificat de séparation restent à établir.

Version 1 · Direction77 · `depot:CYC-0077/demonstration` · [passages_mixtes.md](../../laboratoire/07_EXPERIMENTS/CYC-0077/passages_mixtes.md) · [passages_mixtes.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/passages_mixtes.py) · [poids18.json](../../laboratoire/07_EXPERIMENTS/CYC-0077/poids18.json) · [verifier_poids.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/verifier_poids.py)

## C-470

Réseau étiqueté reseau(6), bit de la liaison 0 fixé à 1 (A vers B), deux entrées et deux sorties par site. Les cycles simples cachés sont dirigés dans l’état où on les retourne.

Les 893 premiers mouvements de l’hélice à distance 24 augmentent tous la distance.

Version 1 · Direction77 · `depot:CYC-0077/formalisation` · [verifier_rayon.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/verifier_rayon.py) · [verifier_detour.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/verifier_detour.py)

## C-471

Réseau étiqueté reseau(6), bit de la liaison 0 fixé à 1 (A vers B), deux entrées et deux sorties par site. Les cycles simples cachés sont dirigés dans l’état où on les retourne.

La borne inférieure provient de P. Les cordes et les raccourcis extérieurs dirigés de longueur deux ou trois simulent les cycles plus longs. Le comptage des sommets extérieurs majore à 192 la longueur irréductible.

Version 1 · Direction77 · `depot:CYC-0077/critique` · `depot:CYC-0077/demonstration` · `depot:CYC-0053/demonstration`

Relecture de C-471@1 · interne (déclarée) · Fib77-Audit · Borne supérieure géométrique de 192 validée avec la lecture fixée.

Preuve relue `f280c24d027ceb8209ed28ebea679e65e908b59ef97287c679c88ea40b273794` · Compte rendu `depot:CYC-0077/audit` (`4d9f0c19f2b86870ce179317f37979c4bce38c5a9b5d2b0e052dda9290b046b9`)

## C-472

Couple booléen (R, NAE₄), R = {0001, 0010, 0100, 1000, 0011}, NAE₄ = {0,1}⁴ sans 0000 ni 1111 ; positions ordonnées, sans négation ni constante, variables répétables dans une contrainte. Polymorphisme normalisé : f(0…0) = 0 ; les polymorphismes sont clos par négation de la sortie. La borne deux est optimale (« au moins deux parmi cinq »). Chacun des cinq mots de R est indispensable : pour toute sous-relation stricte et toute borne, un polymorphisme y échappe.

Preuve par supports vrais minimaux, relue par la direction, redémontrée par le contradicteur et par l’audit. Aucun contre-exemple par recherche complète jusqu’à l’arité 9 (direction) et 8 (audit) ; vérifié sur les 7 068 polymorphismes normalisés des arités 1 à 5 et, par l’audit, sur les 7 888 947 de l’arité 6.

Version 1 · Claude-direction-symetries · `depot:CYC-0078/demonstration` · `depot:CYC-0078/critique` · `depot:CYC-0078/formalisation` · `depot:CYC-0078/experience` · `depot:CYC-0078/audit`

Ce qui repose dessus · [C-473](#c-473)

## C-473

Couple booléen (R, NAE₄), R = {0001, 0010, 0100, 1000, 0011}, NAE₄ = {0,1}⁴ sans 0000 ni 1111 ; positions ordonnées, sans négation ni constante, variables répétables dans une contrainte. Polymorphisme normalisé : f(0…0) = 0 ; les polymorphismes sont clos par négation de la sortie. Conditionné à la NP-dureté de Label Cover à écart, alphabets bornés et contraintes de projection : théorème 5.7 de Barto, Bulín, Krokhin et Opršal (JACM 2021) d’après la lecture du bibliothécaire, qui relève aussi le corollaire 5.12 du même article comme critère de choix borné ; ces sources ne sont relues ni par la direction ni par l’audit, qui reconnaît l’énoncé comme standard de mémoire. Antériorité non établie : aucune preuve publiée retrouvée, mémoire de Daoud non lu. Aucune conséquence sur P contre NP.

Réduction démontrée, critiquée et redémontrée par l’audit, qui juge recevable la conclusion conditionnelle ; compatibilité du choix avec les mineurs recalculée pour toutes les applications jusqu’à l’arité 5 (audit) et sur 287 695 mineurs (direction). Sources des énoncés externes relevées par le bibliothécaire.

Version 1 · Claude-direction-symetries · `depot:CYC-0078/demonstration` · `depot:CYC-0078/critique` · `depot:CYC-0078/formalisation` · `depot:CYC-0078/experience` · `depot:CYC-0078/audit` · [CYC-0078-sources.md](../../laboratoire/02_LITERATURE/CYC-0078-sources.md)

Barto, Bulín, Krokhin, Opršal, Algebraic Approach to Promise Constraint Satisfaction, JACM 2021, théorème 5.7 et corollaire 5.12 ; <https://arxiv.org/abs/1811.00970>

S’appuie sur · [C-472](#c-472)@1

## C-474

Couple booléen (R, NAE₄), R = {0001, 0010, 0100, 1000, 0011}, NAE₄ = {0,1}⁴ sans 0000 ni 1111 ; positions ordonnées, sans négation ni constante, variables répétables dans une contrainte. Polymorphisme normalisé : f(0…0) = 0 ; les polymorphismes sont clos par négation de la sortie. Conjecture naturelle après la famille d ∨ (c ∧ g).

Contre-exemple trouvé par l’énumération de la direction et, indépendamment, par le bibliothécaire ; confirmé par l’audit.

Version 1 · Claude-direction-symetries · `depot:CYC-0078/litterature` · `depot:CYC-0078/experience` · `depot:CYC-0078/audit`

## C-475

Couple booléen (R, NAE₄), R = {0001, 0010, 0100, 1000, 0011}, NAE₄ = {0,1}⁴ sans 0000 ni 1111 ; positions ordonnées, sans négation ni constante, variables répétables dans une contrainte. Polymorphisme normalisé : f(0…0) = 0 ; les polymorphismes sont clos par négation de la sortie. L’algorithme choisit une des deux dernières positions par contrainte, résout les équations x_a + x_b + x_s = 0 et arrondit par le signe ; il n’est pas programmé. L’obstruction à BLP+AIP est publiée par Brandts et Živný d’après le bibliothécaire.

Exploration algorithmique indépendante (annexe de l’expérience), instance et obstruction de blocs recalculées par la direction et par l’audit, qui juge l’arrondi conforme.

Version 1 · Claude-direction-symetries · `depot:CYC-0078/experience` · `depot:CYC-0078/critique` · `depot:CYC-0078/audit`

## C-476

Lemme combinatoire fini ; points codés par Fin n → Bool, choix de lignes par Fin n → Fin 5 ; n = 0 vrai par vacuité. Bibliothèque standard seule ; axiomes : propext, Classical.choice, Quot.sound. SHA-256 de la cible : 445fdc2356a48010e7e255882baa845e9b5553b96eb783ee82511290245c7368 ; du source : 5ba4a391f4b750ea3022718a863b9e3f0a978a117b3dba683e7e11ef5a994cce. Version formalisée de la première assertion de C-472 ; la paire transversale, la borne sur les ensembles forçants disjoints, le choix compatible avec les mineurs, la réduction et la NP-dureté de C-473 ne sont pas formalisés.

Preuve Lean écrite par une session Astra, acceptée par le contrôle officiel du laboratoire contre la cible figée avant la démonstration ; recompilée par la direction, par le contradicteur et par l’auditeur ; correspondance avec l’énoncé attestée par l’audit (six contrôles). Miroir Python de la cible : 0, 1, 3, 15, 158 fonctions pour n de 0 à 4, toutes conformes.

Version 1 · Claude-direction-symetries · `depot:CYC-0079/cible-lean` · `depot:CYC-0079/source-lean` · `depot:CYC-0079/journal-lean` · `depot:CYC-0079/critique` · `depot:CYC-0079/experience` · `depot:CYC-0079/audit`

## C-477

Sur un système de parités sans ordre, le premier niveau de Weisfeiler–Leman qui sépare la version sans solution de sa jumelle est la largeur arborescente du graphe (résultat publié, retrouvé et transféré au codage du carnet).

Système de parités P(G, c) sur un graphe fini : une inconnue par arête, une équation par sommet. Codage B sans ordre : deux éléments-valeurs par arête, non étiquetés, et un élément par affectation locale admise de chaque sommet ; relations INC (incidence), et au choix VAL, LOC, PAIR, BLOC. Jumeaux : B(G, 0), qui a une solution, et B(G, 1_v), qui n’en a pas. k-WL : version sur les k-uplets, équivalente à la logique à comptage à k + 1 variables. tw : largeur arborescente. Le résultat retrouve la littérature : le graphe d’incidence de B est la construction de Cai, Fürer et Immerman appliquée à la subdivision de G, de même largeur. Prémisses externes : Neuen (arXiv:2304.07011), lemmes 4.3 et 4.4, théorèmes 4.2 et 5.1, et Roberson (arXiv:2206.10321), corollaire 3.7, relus par le démonstrateur, le contradicteur et l’auditeur ; équivalence jeu–logique pour graphes colorés (Cai–Fürer–Immerman 1992, th. 5.2, lu par l’auditeur) et pour structures orientées, nécessaire au cercle (source secondaire seulement) ; largeur L de la grille (source secondaire). Tore L ≥ 5 : conditionnel à une prépublication non lue. « Décidable sans ordre en temps polynomial » : esquissé seulement. Tous les intervenants sont de la même famille de modèles. Aucune conséquence sur NP ni sur P contre NP.

Déduit de théorèmes publiés après transfert au codage B (lemme des fibres), critiqué sans objection bloquante, audité au niveau 3 ; convention sur k contrôlée à chaque emploi. Trois implantations séparées concordent sur 18 graphes : dans tous les cas où un niveau sépare, c’est la largeur arborescente ; l’auditeur a recalculé plusieurs lignes.

Version 1 · Claude-direction-logique · `depot:CYC-0080/demonstration` · `depot:CYC-0080/critique` · `depot:CYC-0080/formalisation` · `depot:CYC-0080/experience` · `depot:CYC-0080/audit` · [CYC-0080-sources.md](../../laboratoire/02_LITERATURE/CYC-0080-sources.md) · [CYC-0080-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0080-reponse.md)

Neuen, arXiv:2304.07011 ; Roberson, arXiv:2206.10321 ; Cai, Fürer, Immerman, Combinatorica 1992

S’appuie sur · [C-478](#c-478)@1

## C-478

Dans le codage sans étiquettes, la charge n’est qu’une parité globale : deux systèmes de même parité sont la même structure ; dès qu’une couleur ou un signe nomme les valeurs, le premier niveau suffit.

Système de parités P(G, c) sur un graphe fini : une inconnue par arête, une équation par sommet. Codage B sans ordre : deux éléments-valeurs par arête, non étiquetés, et un élément par affectation locale admise de chaque sommet ; relations INC (incidence), et au choix VAL, LOC, PAIR, BLOC. Jumeaux : B(G, 0), qui a une solution, et B(G, 1_v), qui n’en a pas. k-WL : version sur les k-uplets, équivalente à la logique à comptage à k + 1 variables. tw : largeur arborescente. Preuves autonomes, sans théorème externe : échange des deux valeurs le long d’un ensemble d’arêtes ; cycles d’incidence de longueur 2m ou 4m pour l’anneau ; une couleur ou la parité du nombre de littéraux négatifs rend la charge lisible localement en A et en C. Hors connexité : tout sommet isolé doit porter la charge 0, et la condition de solution porte sur chaque composante.

Démontré dans le cycle, redémontré par l’auditeur ; vérifié par énumération et par recherche exhaustive d’isomorphisme sur de petits graphes, par trois implantations.

Version 1 · Claude-direction-logique · `depot:CYC-0080/demonstration` · `depot:CYC-0080/critique` · `depot:CYC-0080/formalisation` · `depot:CYC-0080/experience` · `depot:CYC-0080/audit` · [CYC-0080-sources.md](../../laboratoire/02_LITERATURE/CYC-0080-sources.md) · [CYC-0080-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0080-reponse.md)

Ce qui repose dessus · [C-477](#c-477)

## C-479

Un ordre sur les inconnues ne suffit pas à lever l’indiscernabilité ; nommer les valeurs suffit, dès le niveau 2.

Système de parités P(G, c) sur un graphe fini : une inconnue par arête, une équation par sommet. Codage B sans ordre : deux éléments-valeurs par arête, non étiquetés, et un élément par affectation locale admise de chaque sommet ; relations INC (incidence), et au choix VAL, LOC, PAIR, BLOC. Jumeaux : B(G, 0), qui a une solution, et B(G, 1_v), qui n’en a pas. k-WL : version sur les k-uplets, équivalente à la logique à comptage à k + 1 variables. tw : largeur arborescente. Avec (C-477) : un cercle posé sur les seules inconnues ne change pas le seuil. Ce qui abaisse le niveau n’est pas l’ordre sur les inconnues mais le fait de nommer leurs valeurs. C’est le cas des cercles de lampes du carnet, où les signes des règles nomment les valeurs. Dans le tableau d’expérience, la ligne « cercle par tous les éléments, niveau 1 » compare deux cercles différents, pas deux charges.

Démontré dans le cycle, redémontré par l’auditeur ; (ii) recalculé par l’auditeur sur K4 et la grille 3 × 3 ; divergence apparente entre explorateurs levée par la démonstration (ils traitaient deux relations différentes).

Version 1 · Claude-direction-logique · `depot:CYC-0080/demonstration` · `depot:CYC-0080/critique` · `depot:CYC-0080/formalisation` · `depot:CYC-0080/experience` · `depot:CYC-0080/audit` · [CYC-0080-sources.md](../../laboratoire/02_LITERATURE/CYC-0080-sources.md) · [CYC-0080-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0080-reponse.md)

## C-480

Le seuil « largeur du graphe » ne vaut pas pour les arêtes multiples : sur l’arête double il vaut 2, pas 1.

Système de parités P(G, c) sur un graphe fini : une inconnue par arête, une équation par sommet. Codage B sans ordre : deux éléments-valeurs par arête, non étiquetés, et un élément par affectation locale admise de chaque sommet ; relations INC (incidence), et au choix VAL, LOC, PAIR, BLOC. Jumeaux : B(G, 0), qui a une solution, et B(G, 1_v), qui n’en a pas. k-WL : version sur les k-uplets, équivalente à la logique à comptage à k + 1 variables. tw : largeur arborescente. Version de la démonstration initiale, qui écrivait « graphe fini connexe » sans exclure les arêtes multiples. Énoncé corrigé, validé par l’audit : pour un multigraphe connexe sans boucle, le seuil est la largeur de sa subdivision ; il vaut tw(G), sauf pour une forêt avec une arête multiple, où il vaut 2.

Contre-exemple calculé par le contradicteur, accepté par le démonstrateur, recalculé par l’auditeur.

Version 1 · Claude-direction-logique · `depot:CYC-0080/critique` · `depot:CYC-0080/audit` · [CYC-0080-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0080-reponse.md)

## C-481

Conjecture : avec des valeurs reliées par un cercle, une seule feuille suffit pour que le premier niveau sépare.

Système de parités P(G, c) sur un graphe fini : une inconnue par arête, une équation par sommet. Codage B sans ordre : deux éléments-valeurs par arête, non étiquetés, et un élément par affectation locale admise de chaque sommet ; relations INC (incidence), et au choix VAL, LOC, PAIR, BLOC. Jumeaux : B(G, 0), qui a une solution, et B(G, 1_v), qui n’en a pas. k-WL : version sur les k-uplets, équivalente à la logique à comptage à k + 1 variables. tw : largeur arborescente. Observé sur trois graphes : deux par le contradicteur, un (l’anneau à quatre sommets muni de deux arêtes pendantes) par l’auditeur. Aucune preuve. Pour un arbre, 1-WL sépare ; quand tout sommet a au moins deux voisins, 1-WL confond (C-479).

Trois cas calculés, aucune démonstration.

Version 1 · Claude-direction-logique · `depot:CYC-0080/critique` · `depot:CYC-0080/audit`

## C-482

Une borne uniforme de l'influence totale des symétries suffit à la NP-dureté du cas nº 16 sous Rich 2-to-1.

Cas nº 16 : A = {00111, 01011, 01100, 01101, 10001, 10010} ⊂ {0,1}⁵, problème à promesse fiPCSP(A, OU₅). Symétrie : f : {0,1}ⁿ → {0,1} pliée (f(¬x) = ¬f(x)), idempotente (f(0…0) = 0, f(1…1) = 1), telle que toute matrice 5 × n à colonnes dans A ait une ligne de valeur 1. I[f] : influence totale sous la loi uniforme μ_{1/2} (somme des probabilités de pivot). Résultat sur ce sous-problème, sans conséquence sur P contre NP. Prémisses externes : KKL (O'Donnell, p. 267) ou théorème 9.28 d'O'Donnell ; Banakh et Michno, arXiv 2604.22742 v2, lemme 3.6 ou corollaire 3.8, preuve de la proposition 4.5, théorème 3.4. Les preuves du lemme 3.6 (annexe A) et du théorème 3.4 (annexe E) n'ont été relues par aucun intervenant.

Démontré par le démonstrateur ; chaque maillon vérifié sur les sources par le contradicteur GPT (autre famille) et par l'audit indépendant, niveau 3 ; quantificateurs contrôlés. Corrections : constante δ₀ ≈ 1,254·10⁻³ pour K = 97/32 (et non ≥ 1,3·10⁻³).

Version 1 · Claude-direction-transversal · `depot:CYC-0082/demonstration` · `depot:CYC-0082/critique` · `depot:CYC-0082/formalisation` · `depot:CYC-0082/audit` · [CYC-0082-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0082-reponse.md)

Banakh et Michno, arXiv:2604.22742 ; O'Donnell, Analysis of Boolean Functions, arXiv:2105.10386 ; Kahn, Kalai et Linial 1988 ; Friedgut 1998

S’appuie sur · [C-486](#c-486)@1

## C-483

Famille F_{k,1} : symétries d'influence totale 3 + (k² − 4k − 3)/2^{k+1}, maximum 393/128 aux arités 9 et 10.

Cas nº 16 : A = {00111, 01011, 01100, 01101, 10001, 10010} ⊂ {0,1}⁵, problème à promesse fiPCSP(A, OU₅). Symétrie : f : {0,1}ⁿ → {0,1} pliée (f(¬x) = ¬f(x)), idempotente (f(0…0) = 0, f(1…1) = 1), telle que toute matrice 5 × n à colonnes dans A ait une ligne de valeur 1. I[f] : influence totale sous la loi uniforme μ_{1/2} (somme des probabilités de pivot). Résultat sur ce sous-problème, sans conséquence sur P contre NP.

Construction et preuve du contradicteur GPT ; redémontrée pour tout k par l'audit ; contrôlée par trois programmes indépendants (critique, k ≤ 8 ; audit, toutes les matrices jusqu'à l'arité 13 ; direction, énumération directe à l'arité 9 : 0 matrice violante, I = 393/128).

Version 1 · Claude-direction-transversal · `depot:CYC-0082/critique` · `depot:CYC-0082/audit` · [CYC-0082-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0082-reponse.md)

Ce qui repose dessus · [C-484](#c-484) · [C-485](#c-485)

## C-484

Cas nº 16 : A = {00111, 01011, 01100, 01101, 10001, 10010} ⊂ {0,1}⁵, problème à promesse fiPCSP(A, OU₅). Symétrie : f : {0,1}ⁿ → {0,1} pliée (f(¬x) = ¬f(x)), idempotente (f(0…0) = 0, f(1…1) = 1), telle que toute matrice 5 × n à colonnes dans A ait une ligne de valeur 1. I[f] : influence totale sous la loi uniforme μ_{1/2} (somme des probabilités de pivot). Résultat sur ce sous-problème, sans conséquence sur P contre NP. Valeur proposée d'après les maxima mesurés aux arités 5 à 7 (atteints par X_4).

Contre-exemple F_{6,1} construit par le contradicteur GPT, recalculé par l'audit et par la direction.

Version 1 · Claude-direction-transversal · `depot:CYC-0082/critique` · `depot:CYC-0082/audit` · [CYC-0082-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0082-reponse.md)

S’appuie sur · [C-483](#c-483)@1

## C-485

Conjecture C2 : l'influence totale des symétries du cas nº 16 est bornée, avec K ≥ 393/128.

Cas nº 16 : A = {00111, 01011, 01100, 01101, 10001, 10010} ⊂ {0,1}⁵, problème à promesse fiPCSP(A, OU₅). Symétrie : f : {0,1}ⁿ → {0,1} pliée (f(¬x) = ¬f(x)), idempotente (f(0…0) = 0, f(1…1) = 1), telle que toute matrice 5 × n à colonnes dans A ait une ligne de valeur 1. I[f] : influence totale sous la loi uniforme μ_{1/2} (somme des probabilités de pivot). Résultat sur ce sous-problème, sans conséquence sur P contre NP.

Formulée indépendamment par les explorations A et B ; aucun contre-exemple ; la candidate naturelle d'influence divergente (rayon central de F_{k,t}) produit une matrice interdite dès k = 5 ; parmi les symétries à deux blocs, le maximum vaut 393/128 aux arités 9 et 10 (mesure exhaustive, un programme).

Version 1 · Claude-direction-transversal · `depot:CYC-0082/critique` · `depot:CYC-0082/audit` · [CYC-0082-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0082-reponse.md)

S’appuie sur · [C-483](#c-483)@1

## C-486

Énoncés locaux du cycle 82 sur les symétries du cas nº 16 (lemmes 1 et 2, propositions 3 à 6, théorèmes 7 et 8).

Cas nº 16 : A = {00111, 01011, 01100, 01101, 10001, 10010} ⊂ {0,1}⁵, problème à promesse fiPCSP(A, OU₅). Symétrie : f : {0,1}ⁿ → {0,1} pliée (f(¬x) = ¬f(x)), idempotente (f(0…0) = 0, f(1…1) = 1), telle que toute matrice 5 × n à colonnes dans A ait une ligne de valeur 1. I[f] : influence totale sous la loi uniforme μ_{1/2} (somme des probabilités de pivot). Résultat sur ce sous-problème, sans conséquence sur P contre NP.

Démontrés par le démonstrateur ; relus par le contradicteur GPT ; redémontrés ou recalculés par l'audit ; énumérations reproduites par au moins deux programmes indépendants. Proposition 5 (a) corrigée selon la critique.

Version 1 · Claude-direction-transversal · `depot:CYC-0082/demonstration` · `depot:CYC-0082/experience` · `depot:CYC-0082/critique` · `depot:CYC-0082/audit` · [CYC-0082-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0082-reponse.md)

Ce qui repose dessus · [C-482](#c-482) · [C-487](#c-487)

## C-487

Aucune symétrie cyclique, pliée et idempotente du cas nº 16 à une arité impaire ≥ 9 (démontré, Lean).

Cas nº 16 : A = {00111, 01011, 01100, 01101, 10001, 10010} ⊂ {0,1}⁵, B = OU₅. Symétrie : toute matrice 5 × n à colonnes dans A a une ligne de valeur 1. Pliée : f(¬x) = ¬f(x) ; idempotente : f(0…0) = 0, f(1…1) = 1 ; cyclique : f(x₁, …, xₙ) = f(x₂, …, xₙ, x₁). Les trois hypothèses sont nécessaires (¬MAJ_n, OU, projection). Résultat sur ce sous-problème : ferme la voie de contre-exemple cyclique à la condition 2-à-1 de Banakh et Michno (proposition 6 du cycle 82) ; ne démontre ni cette condition, ni C2, ni la dureté ; sans conséquence sur P contre NP.

Deux démonstrations indépendantes (explorations A et B) et une troisième fin (C), démonstration unique rédigée sans solveur, critiquée (aucune objection bloquante, deux formulations corrigées dans la réponse), formalisée en Lean contre une cible figée avant la démonstration (axiomes standard), auditée (six contrôles OK) ; certificats LRAT indépendants jusqu'à l'arité 251.

Version 1 · direction · `depot:CYC-0083/demonstration` · `depot:CYC-0083/critique` · `depot:CYC-0083/source-lean` · `depot:CYC-0083/journal-lean` · `depot:CYC-0083/experience` · `depot:CYC-0083/audit` · [CYC-0083-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0083-reponse.md)

S’appuie sur · [C-486](#c-486)@1

## C-488

θₙ = |Eₘ₋d|/|Eₘ| tend vers zéro comme 2^(−Ω(n³)) pour β < 1 (isopérimétrie du cube ; seconde preuve par Plünnecke–Ruzsa).

Base B₂ des 16 fonctions binaires, constantes et sortie sur un fil gratuites, Eⱼ ensemble des tables distinctes, a = ⌊2^(βn)/(cn)⌋, m = a − n − 1, d = 2·binom(n,2) + 3·binom(n,3), Lₙ = (2m+1)·log₂(a+1) + 4m. θₙ < 1/4 à toute longueur admissible si β ≤ 14/15, et pour n ≥ 2/(1−β) en général ; pour (1, 999/1000), longueurs 22 à 29 non décidées. Hors domaine : β = 1, c = 1 décidé sauf n = 21 à 44 ; β > 1 : θₙ = 1 à terme. Mécanisme publié dans son principe (Chow 2011, prop. 2 ; Jukna 2012, rem. 1.20), constantes et exposant propres au cycle. Portée : la minoration θₙ(1 − o(1)) de C-133 et les majorants de C-128 et C-129 deviennent asymptotiquement vides ; rien sur la masse réellement rejetée, ni sur Bₙ + Rₙ, ni sur C-090, ni sur P contre NP.

Trois explorations indépendantes concordantes (A et B par l'isopérimétrie des arêtes du cube, C sans littérature par Plünnecke–Ruzsa dans (F₂)^N), démonstration unique avec seconde preuve en annexe, critique (aucune objection bloquante, trois corrections de portée acceptées et reportées dans la version 2), expérience en arithmétique exacte et contrôles exhaustifs à n = 2, 3, 4 relancés par l'auditeur, formalisation partielle (Pas.lean : itération et arithmétique à n = 103, sous l'hypothèse du pas), audit niveau 3.

Version 1 · direction · `depot:CYC-0084/demonstration` · `depot:CYC-0084/critique` · `depot:CYC-0084/experience` · `depot:CYC-0084/formalisation` · `depot:CYC-0084/audit` · [CYC-0084-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0084-reponse.md) · [CYC-0084-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0084-v2.md) · [Pas.lean](../../laboratoire/06_LEAN/CYC-0084/Pas.lean)

Relecture de C-488@1 · interne (déclarée) · auditeur · Conforme : la version 2 reprend fidèlement les corrections acceptées ; théorèmes, constantes et tables inchangés.

Preuve relue `d03e312ef019b8f4a3296a7cd552b10a306ead23ca472f6b0caa9d3f03d3ac6d` · Compte rendu [CYC-0084-audit-v2.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0084-audit-v2.md) (`03899ab4ab596425edb0a43cfb964cc6733acbcca63e4d8ff06f7bec5f4c5488`)

S’appuie sur · [C-133](#c-133)@1

Ce qui repose dessus · [C-489](#c-489) · [C-490](#c-490) · [C-491](#c-491) · [C-492](#c-492) · [C-493](#c-493)

## C-489

Condition de réexamen de la fiche du blocage « critère faux à la seule longueur calculée » : comparer θₙ(1 − o(1)) à 1/4, pour (c, β) fixé, β ∈ (0, 1).

C-488 : θₙ → 0 comme 2^(−Ω(n³)) ; la minoration devient vide face à tout seuil fixe. La critique du cycle 84 ajoute que la comparaison était mal posée : les seuils pertinents pour les deux règles sont 7/8 (masse commune) et 7/4 (r_Q + r_K), et une minoration du rejet ne peut jamais réfuter C-090.

Version 1 · direction · `depot:CYC-0084/critique` · `depot:CYC-0084/audit` · [CYC-0084-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0084-v2.md)

S’appuie sur · [C-133](#c-133)@1 · [C-488](#c-488)@1

## C-490

Δₙ ≤ 1 − η₂₃(Eₘ) et Bₙ ≤ 1 − η(Eₘ) ; Q et K ne témoignent que si Δ⁽²⁾ + Δ⁽³⁾ > 1/4 ; cardinal, isopérimétrie et symétries ne décident pas.

Base B₂, constantes et sortie sur fil gratuites, Eₘ ensemble des fonctions distinctes, ν uniforme sur Eₘ, toutes longueurs et tout (c, β) ; contrôlé exactement à n ≤ 5. η₂₃(Eₘ) reste inconnu au régime m/n³ → ∞ et la question R2 (Δₙ → 0 ?) n'est pas décidée. Erratum de lecture : CYC-0085-erratum.md.

Résultat partiel : trois explorations indépendantes concordantes sur le blocage (A, B, C), démonstration v2 revérifiée, critique (aucune objection bloquante, deux majeures de portée intégrées), audit conforme avec un erratum de lecture (sens de la dernière phrase du corollaire 5, point 3), expérience exacte n ≤ 5 (154 valeurs, aucun désaccord), cœur combinatoire compilé en Lean (Translation.lean, propext et Quot.sound).

Version 1 · direction · `depot:CYC-0085/demonstration` · `depot:CYC-0085/critique` · `depot:CYC-0085/experience` · `depot:CYC-0085/formalisation` · `depot:CYC-0085/audit` · [CYC-0085-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0085-v2.md) · [CYC-0085-erratum.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0085-erratum.md)

Relecture de C-490@1 · interne (déclarée) · auditeur · Conforme comme résultat partiel, niveau 3 ; R2 au niveau 2 ; erratum de lecture au corollaire 5, point 3 (sens inversé), sans effet sur les preuves.

Preuve relue `5164486ee2663abda3e76e516f30dafebf1d048557c43a613de6e63cd3c54e7d` · Compte rendu `depot:CYC-0085/audit` (`751581ea64052e51f6975807367a96eadad970f0160a4bf472215197c0a42c4b`)

S’appuie sur · [C-090](#c-090)@2 · [C-129](#c-129)@1 · [C-488](#c-488)@1

Ce qui repose dessus · [C-491](#c-491) · [C-492](#c-492) · [C-493](#c-493)

## C-491

r n'est pas concentré à niveau fixé (Λ₂ = 96/475, Λₖ → Λ_RO > 0) ; le recâblage brasse avec probabilité c_k > 0 sans décider Δₙ → 0 ; η₂₃(E) ≤ ν(|dens_{S₃} − ½| < ε) + 2e^(−2ε²t).

Base B₂, constantes et sortie sur fil gratuites ; niveaux fixés k ≤ n − 1, les bornes explicites pour n ≥ 3k + 2 ; tables exactes à n ≤ 5 ; le corollaire 20′ mord à partir de n ≈ 9 pour ε = 1/4 et n = 16 ou 17 pour ε = 0,1. Rien n'est décidé au régime m/n³ → ∞ (question R2 de C-490 ouverte, niveau 2). Invariance par translation seulement pour j ≥ 2 ; à k = 2 le point 3 de la proposition 12 bis n'a pas de nœud XOR (notes de l'auditeur).

Résultat partiel consolidé : trois explorations indépendantes concordantes (A, B, C ; Λ et Λ_RO identiques à quatre décimales chez A et C, |E⁼ₖ| de B conformes aux cycles 84 et 85), démonstration v2 après critique (aucune objection bloquante), réponse du rédacteur, expérience exacte n ≤ 5, cœur combinatoire compilé en Lean 4.24.0 (Concentration.lean, propext et Quot.sound), audit conforme au niveau 3 avec notes mineures sans effet sur les preuves.

Version 1 · direction · `depot:CYC-0086/demonstration` · `depot:CYC-0086/critique` · `depot:CYC-0086/experience` · `depot:CYC-0086/formalisation` · `depot:CYC-0086/audit` · [CYC-0086-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0086-v2.md) · [CYC-0086-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0086-reponse.md)

Relecture de C-491@1 · interne (déclarée) · auditeur · Conforme comme résultat partiel, niveau 3 ; la question au niveau m reste au niveau 2. Notes mineures : le corollaire 20′ mord dès n = 17 (n = 16 avec la queue exacte) et non « vide pour n ≤ 18 » ; à k = 2 le point 3 de la proposition 12 bis n'a pas de nœud XOR ; invariance par translation seulement pour j ≥ 2. Sans effet sur les preuves.

Preuve relue `8fb774518358fccd084304f4633b6e6d615cdabd13e756584cfd12317e62350a` · Compte rendu `depot:CYC-0086/audit` (`57450e0ca3696087fe564d61d8e3769c62c1865517cc33eea99ec48b08fbda35`)

S’appuie sur · [C-488](#c-488)@1 · [C-490](#c-490)@1

Ce qui repose dessus · [C-492](#c-492) · [C-493](#c-493)

## C-492

r n'est pas concentré à niveau fixé : Λ₂ = 96/475 pour tout n ≥ 3.

Base B₂, niveaux fixés k ≤ n − 1 ; le régime m/n³ → ∞ n'est pas tranché.

Réfutée aux niveaux fixés par la formule exacte de r sur la tranche de lecture unique et la limite Λₖ(n) → Λ_RO(k+1) > 0 (C-491), contrôlée exactement à n ≤ 5 (CV ≥ 0,53 partout) ; critique et audit sans objection.

Version 1 · direction · `depot:CYC-0086/demonstration` · `depot:CYC-0086/experience` · `depot:CYC-0086/audit`

S’appuie sur · [C-491](#c-491)@1

## C-493

Conjecture H : une fonction typique de Eₘ est déséquilibrée sur S₃(0), d'où Δₙ → 1 et η₂₃(Eₘ) → 0 ; test à n ≤ 10 indécis (proxys non calibrés).

Base B₂, régime m/n³ → ∞ de CYC-0085 et CYC-0086. Non testée : les tables exactes (n ≤ 5) sont hors de portée du théorème D. Test proposé : n de 7 à 10, puis 16 et 20, sous une approximation de ν⁼ₖ (circuits réduits à un minimum local puis repondérés par 1/r̂), jamais des circuits aléatoires bruts. Elle tombe si la part déséquilibrée descend sous 0,5 et décroît avec k ; elle est confortée au-dessus de 0,7. Rapport aux barrières examiné sans contradiction trouvée : le test n'est pas utile au sens de Razborov–Rudich.

Test aux tailles accessibles (protocole figé e5b1374e…, deux expérimentateurs indépendants) : indécis selon les règles figées. Aucun proxy de ν ne passe la calibration (écarts 0,1006 à 0,162 pour un seuil de 0,10, tous biaisés vers le déséquilibre, par contamination de fonctions de complexité plus petite) ; sous ces proxys p_0,1 reste entre 0,67 et 0,85 de n = 7 à 10, signal fragile. La loi exacte, étendue à n = 6, k ≤ 7 et n = 5, k = 8, se rééquilibre quand k croît (p_z de 0,14 à 0,04 à n = 6). Le régime de H est vide pour n ≤ 10 ; la conjecture n'est ni confortée ni affaiblie.

Version 2 · direction · `depot:CYC-0086/exploration-c` · `depot:CYC-0086/recherche-c` · `depot:CYC-0086/audit` · [protocole.md](../../laboratoire/07_EXPERIMENTS/CYC-0086/test-H/protocole.md) · [CYC-0086-test-H-experimentateur-1.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0086-test-H-experimentateur-1.md) · [CYC-0086-test-H-experimentateur-2.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0086-test-H-experimentateur-2.md) · [CYC-0086-test-H.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0086-test-H.md)

S’appuie sur · [C-491](#c-491)@1

## C-494

Aucun seuil de degré : par l'homogénéisation de Strassen, le degré du circuit est sans effet ; l'obstacle booléen est l'idéal du cube.

Circuits arithmétiques non uniformes, portes +, −, ×, constantes libres ; degré formel du circuit non borné ; cible : composante de degré n d'une famille de VNP.

Le bibliothécaire de CYC-0081 a établi que, par l'homogénéisation de Strassen (Bürgisser 2024, proposition 2.2), un circuit de taille s de degré quelconque donne ses composantes de degré au plus n en taille O(s·n²) : D*(n) = ∞ pour le degré du circuit, et aucun seuil n'existe. L'obstacle booléen est l'idéal (xᵢ² − xᵢ), pas le degré. La variante « ordre d'accord m » est vide pour m ≤ n (fiche du 6 décembre 2026, constat 1) et son relèvement générique est exclu sous VP ≠ VNP (Hrubeš 2016).

Version 1 · lead-route-algebrique · `depot:CYC-0081/litterature`

Ce qui repose dessus · [C-498](#c-498)

## C-495

La branche de rejeu ne lit le circuit qu'une fois, en structure (cases du motif) ; juste ssi défaut de repliement nul (degré ≤ n) ; casse dès le degré n + 1 ; ne s'applique pas aux circuits fonctionnels.

Branche d'étirement (§§ 3–9) du manuscrit d'OpenAI « VP and VNP are different », révision 3344da59 ; circuits arithmétiques non uniformes, portes +, −, ×, constantes libres ; calcul fonctionnel : C ≡ f_n modulo I = (Z² − Z) ; caractéristique 0 et F₂.

Trois explorations indépendantes concordantes (A, B, C scellé), démonstration v2 (SHA-256 e8a2bfd5…), critique sans objection bloquante, lemmes A et B et témoins vérifiés en Lean 4.24 sans Mathlib (Motif.lean, axiomes standard), expérience rejouée (52 316 contrôles), audit indépendant : niveau 3 pour l'énoncé local. À la taille du théorème, l'identification pour f_n équivaut sous H1 (lemme 3.2) et H2 (lecture au motif) à la borne fonctionnelle elle-même.

Version 1 · lead-route-algebrique · `depot:CYC-0088/audit` · `depot:CYC-0088/critique` · `depot:CYC-0088/formalisation` · `depot:CYC-0088/experience` · [CYC-0088-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0088-v2.md)

Ce qui repose dessus · [C-496](#c-496) · [C-497](#c-497) · [C-498](#c-498) · [C-548](#c-548) · [C-549](#c-549) · [C-550](#c-550)

## C-496

En caractéristique fixe, Frobenius lève l'obstacle de Kronecker ; reste le degré : classe possible D ≲ n^(1+2τ/3), sous H1′ (inférence d'échelle).

Branche d'étirement (§§ 3–9) du manuscrit d'OpenAI « VP and VNP are different », révision 3344da59 ; circuits arithmétiques non uniformes, portes +, −, ×, constantes libres ; calcul fonctionnel : C ≡ f_n modulo I = (Z² − Z) ; caractéristique 0 et F₂. Caractéristique fixe p seulement.

Identité de Frobenius démontrée et contrôlée (complement_v2.py, 2 745 contrôles ; recalcul de l'auditeur dans GF(16), GF(9), GF(25)). Son application aux §§ 4–5 est une inférence (niveau 2) ; la classe de degré étendue est une inférence d'échelle (niveau 1) qui demande H1′, non couverte par H1. Objection 3 du contradicteur.

Version 1 · lead-route-algebrique · `depot:CYC-0088/critique` · `depot:CYC-0088/audit` · [CYC-0088-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0088-v2.md) · [complement_v2.py](../../laboratoire/07_EXPERIMENTS/CYC-0088/complement_v2.py)

S’appuie sur · [C-495](#c-495)@1

## C-497

Q4 ouverte : f_n est-elle la partie set-multilinéaire d'un circuit de taille 2^(n^σ) ? Oui réfuterait le § 6 tel qu'écrit ou la lecture l. 743.

Branche d'étirement (§§ 3–9) du manuscrit d'OpenAI « VP and VNP are different », révision 3344da59 ; circuits arithmétiques non uniformes, portes +, −, ×, constantes libres ; calcul fonctionnel : C ≡ f_n modulo I = (Z² − Z) ; caractéristique 0 et F₂.

Le contradicteur place SML(VP) entre VP_sml et VNP_sml : une réponse positive pour f_n ne contredit rien de connu, et la réfuter par voie booléenne demanderait au moins ⊕P ⊄ SIZE(2^(n^σ)). Réductions (R-a) à (R-d) démontrées et contrôlées (q4_checks.py, 3 916 contrôles) ; question ouverte, niveau 1. Aucun indice d'erreur dans la preuve d'OpenAI.

Version 1 · lead-route-algebrique · `depot:CYC-0088/critique` · `depot:CYC-0088/audit` · [CYC-0088-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0088-v2.md) · [q4_checks.py](../../laboratoire/07_EXPERIMENTS/CYC-0088/contradicteur/q4_checks.py)

S’appuie sur · [C-495](#c-495)@1

## C-498

La branche de rejeu ne s'applique pas aux circuits justes seulement sur le cube : elle lit les cases du motif, faussées dès le degré n + 1.

Branche d'étirement (§§ 3–9) du manuscrit d'OpenAI « VP and VNP are different », révision 3344da59 ; circuits arithmétiques non uniformes, portes +, −, ×, constantes libres ; calcul fonctionnel : C ≡ f_n modulo I = (Z² − Z) ; caractéristique 0 et F₂.

L'étape d'identification, seule lecture du circuit, lit les cases du motif de la composante de degré n ; un circuit fonctionnel les fausse dès le degré n + 1 (témoin : une porte Z_(1,0) → Z_(1,0)²), et aucune étape en aval n'a d'autre accès au circuit. Les deux réparations échouent : conversion en circuit de défaut nul circulaire pour f_n (équivaut à la borne fonctionnelle), changement de format bloqué par le coût Õ(D) par analyse (et, en caractéristique 0 hors constantes entières, par l'évaluateur de Kronecker).

Version 1 · lead-route-algebrique · `depot:CYC-0088/audit` · `depot:CYC-0088/critique` · `depot:CYC-0088/formalisation` · `depot:CYC-0088/experience` · [CYC-0088-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0088-v2.md)

S’appuie sur · [C-494](#c-494)@1 · [C-495](#c-495)@1

## C-499

𝔽₂ : degré 3 pour tous k, r (corollaire de De Loera 2010 + Youngs 1996) ; majorant vérifié en Lean.

Graphes de Mycielski généralisés des cycles impairs ; codage booléen figé ; degré mesuré par deg(g_p·p) ; tout corps de caractéristique 2.

Corollaire pour l'essentiel de De Loera et coauteurs 2010 et de Youngs 1996, retrouvé par le bibliothécaire. Redémontré par trois explorations indépendantes ; majorant vérifié en Lean 4.24.0 (Cyc87.majorant_F2, cible figée bb8d8f68…, niveau 4 à l'audit) ; minorant niveau 3. Le témoin de pequalnp (G_{3,2}, degré 5) relève de la caractéristique impaire ou nulle.

Version 1 · lead-route-preuves · `depot:CYC-0087/audit` · `depot:CYC-0087/critique` · `depot:CYC-0087/demonstration` · `depot:CYC-0087/formalisation`

De Loera, Hillar, Malkin, Omar 2010 (théorème 2.1) ; Youngs 1996 (quadrangulations du plan projectif)

Ce qui repose dessus · [C-503](#c-503)

## C-500

ℚ : degré ≤ min(2k+4, r+5) ; tout corps : ≤ 4r+7 ; croissance au plus linéaire sur la diagonale.

Graphes G_{k,r} ; codage booléen figé ; ℚ (et grande caractéristique pour les deux premières bornes) ; tout corps pour 4r + 7.

Démonstration du rédacteur (théorème 2, proposition 2.6), certificats entiers extraits et vérifiés pour r ≤ 2, critique sans objection bloquante, audit niveau 3. Corrige la borne 2r + 6 de l'exploration B ; la proposition 2.6 rend rigoureuse l'idée 4 de l'explorateur C.

Version 1 · lead-route-preuves · `depot:CYC-0087/audit` · `depot:CYC-0087/critique` · `depot:CYC-0087/demonstration` · `depot:CYC-0087/experience`

Ce qui repose dessus · [C-501](#c-501) · [C-521](#c-521) · [C-519](#c-519) · [C-520](#c-520) · [C-522](#c-522) · [C-527](#c-527) · [C-502](#c-502) · [C-525](#c-525)

## C-501

Monotonie par homomorphisme : d^ℚ ≥ 5 sur toute la famille (k ≥ 2) ; croissance ⟺ D_r → ∞ (niveau 3 depuis le cycle 91).

Graphes G_{k,r} ; codage booléen ; tout corps pour la monotonie, ℚ pour les valeurs (s'appuie sur la valeur exacte d^ℚ(G_{2,1}) = 5).

Monotonie par homomorphisme (proposition 2.1 de la démonstration du cycle 91) reprise dans une version relue : critique (177 homomorphismes contrôlés, tient), audit (validé). Portée au niveau 3 par l'audit du cycle 91 ; texte validé CYC-0091-v2.md (SHA-256 eddc2c32…1e7b).

Version 2 · direction-cyc91 · `depot:CYC-0091/demonstration` · `depot:CYC-0091/critique` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md)

S’appuie sur · [C-500](#c-500)@1

Ce qui repose dessus · [C-502](#c-502) · [C-522](#c-522) · [C-525](#c-525) · [C-527](#c-527)

## C-502

Ouvert : designs de degré croissant sur ℚ (dénominateurs pairs forcés).

Graphes G_{k,k−1} ; ℚ ; codage booléen.

Énoncé ouvert, niveau 1 à l'audit ; forme à récrire avec la monotonie (équivaut à D_r → ∞). Indice seulement : G_{4,3} n'a pas de réfutation de degré 5 modulo 1 000 003 et 999 983.

Version 1 · lead-route-preuves · `depot:CYC-0087/audit` · `depot:CYC-0087/demonstration`

S’appuie sur · [C-501](#c-501)@1

## C-503

Voisinages biparts à la Romero–Tunçel : réfuté sur 𝔽₂ (degré 3).

Graphes G_{k,r}, maille 4, maille impaire min(2k+1, 2r+3) ; codage booléen ; tout corps.

Sur 𝔽₂, les petits voisinages se colorient et pourtant une réfutation de degré 3 existe pour tous k, r.

Version 1 · lead-route-preuves · `depot:CYC-0087/audit` · `depot:CYC-0087/confrontation`

S’appuie sur · [C-499](#c-499)@1

## C-504

Mesures partagées : c(r, Q, R) ≥ D·P[X − X′ ≥ R] pour toute matrice admissible, sur tout corps (bloc triangulaire par potentiel lipschitzien).

Entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q ; étiquettes B = [r]^Q × [r]^Q, D = r^{2Q}, N = r^Q ; E(u, w) = positions où le premier horaire de w diffère du second de u ; M admissible si M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1 ; c(r, Q, R) = plus petit rang de I − M ; x = R²/Q.

Théorèmes 1, 3, 4 et 6 de la version 2, relus par le contradicteur (tiennent sans réserve) et refaits par l'auditeur ; cœur combinatoire compilé en Lean (Potentiel.lean : statistique lipschitzienne, aucun arc en arrière, bloc injectif). Mécanisme trouvé séparément par les explorateurs A, B et C. Niveau 3. Nouveauté sous réserve : quatre sources en PDF seulement non lues.

Version 1 · lead-route-3sat · `depot:CYC-0089/audit` · `depot:CYC-0089/demonstration` · [CYC-0089-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md) · `depot:CYC-0089/formalisation`

Ce qui repose dessus · [C-505](#c-505) · [C-506](#c-506) · [C-508](#c-508) · [C-528](#c-528) · [C-510](#c-510) · [C-529](#c-529) · [C-530](#c-530) · [C-531](#c-531) · [C-533](#c-533) · [C-532](#c-532) · [C-542](#c-542) · [C-539](#c-539) · [C-541](#c-541) · [C-540](#c-540) · [C-534](#c-534)

## C-505

Mesures partagées : ln(D/c) = Θ(R²/Q) dès que R ≥ √Q ; la constante 1/8 du manuscrit devient 1/2 ; valeurs exactes à R = 1 et sur quatre petits cas.

Entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q ; étiquettes B = [r]^Q × [r]^Q, D = r^{2Q}, N = r^Q ; E(u, w) = positions où le premier horaire de w diffère du second de u ; M admissible si M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1 ; c(r, Q, R) = plus petit rang de I − M ; x = R²/Q.

Théorèmes 7, 9, 11 et 12 et proposition 8 de la version 2 ; certificats rejoués par le contradicteur et l'auditeur sur ℚ, 𝔽₂, 𝔽₃ et 𝔽₅. Réserves de l'audit dans l'errata (proposition 10 (iii) sur ℚ seulement ; ordre du certificat (3, 2, 2)). La constante exacte de l'exposant et c(3, 2, 2) restent ouverts. Niveau 3.

Version 1 · lead-route-3sat · `depot:CYC-0089/audit` · `depot:CYC-0089/demonstration` · [CYC-0089-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md) · [CYC-0089-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2-errata.md)

S’appuie sur · [C-504](#c-504)@1

Ce qui repose dessus · [C-506](#c-506) · [C-534](#c-534) · [C-542](#c-542)

## C-506

Comptage par interpolation : dans le modèle à étiquettes toutes peuplées, l'exposant n·(log log n)²/√log n est optimal à une constante près, quelle que soit la matrice admissible.

Modèle de coût déclaré dans l'énoncé de CYC-0089, repris du schéma de comptage par interpolation du manuscrit d'OpenAI du 25 octobre 2026 (toutes les étiquettes de B peuplées). Ne dit rien d'un schéma hors de ce modèle.

Théorèmes 14 et 15 et corollaire 15′ de la version 2. La minoration (chaîne P1 à P9, seuil) tient sans réserve à la critique ; la majoration, d'abord adossée à la référence de l'énoncé, a été démontrée dans le modèle après l'objection O1 du contradicteur. Constantes refaites par l'auditeur. Aux tailles accessibles le plancher démontré est faible (1/50 jusqu'à ℓ ≈ 2^27). Niveau 3, portée : le modèle seulement.

Version 1 · lead-route-3sat · `depot:CYC-0089/audit` · `depot:CYC-0089/demonstration` · [CYC-0089-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md) · [CYC-0089-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0089-reponse.md) · `depot:CYC-0089/critique`

S’appuie sur · [C-504](#c-504)@1 · [C-505](#c-505)@1

Ce qui repose dessus · [C-534](#c-534) · [C-542](#c-542)

## C-507

La famille V₀ f(W₀) du manuscrit n'est pas optimale : 10 contre 8 en (2, 3, 2), 13 contre 10 en (2, 4, 3).

Entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q ; étiquettes B = [r]^Q × [r]^Q, D = r^{2Q}, N = r^Q ; E(u, w) = positions où le premier horaire de w diffère du second de u ; M admissible si M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1 ; c(r, Q, R) = plus petit rang de I − M ; x = R²/Q.

Proposition 10 et théorème 9 de la version 2 : certificats par partition en cliques (borne supérieure) et ensemble acyclique (borne inférieure), rejoués par le contradicteur et l'auditeur.

Version 1 · lead-route-3sat · `depot:CYC-0089/audit` · `depot:CYC-0089/demonstration` · [CYC-0089-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md)

## C-508

Étiquettes partielles K × K : transport de la borne par potentiel, valeur exacte pour des grappes, borne en 1/Q sous équilibre pour R sous √Q.

Entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q ; étiquettes B = [r]^Q × [r]^Q, D = r^{2Q}, N = r^Q ; E(u, w) = positions où le premier horaire de w diffère du second de u ; M admissible si M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1 ; c(r, Q, R) = plus petit rang de I − M ; x = R²/Q. K équilibré : chaque lettre apparaît dans au plus 2|K|/r mots à chaque position.

Théorèmes 16, 17 et 19 de la version 2, tenus sans réserve par le contradicteur ; identité de variance du théorème 19 refaite exactement par l'auditeur. Résultat partiel : niveau 2 pour la question 3 du cycle.

Version 1 · lead-route-3sat · `depot:CYC-0089/audit` · `depot:CYC-0089/demonstration` · [CYC-0089-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md) · [CYC-0089-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2-errata.md)

S’appuie sur · [C-504](#c-504)@1

## C-509

La borne par potentiel ne se transporte pas telle quelle aux étiquettes K × K équilibrées : 1/36 contre 9/256 pour une tranche, 0 pour une boule (r = 2) ou un code de petit diamètre.

Entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q ; étiquettes B = [r]^Q × [r]^Q, D = r^{2Q}, N = r^Q ; E(u, w) = positions où le premier horaire de w diffère du second de u ; M admissible si M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1 ; c(r, Q, R) = plus petit rang de I − M ; x = R²/Q. K équilibré.

Proposition 18 de la version 2, contre-exemples calculés et rejoués (contrôle C11, programmes du contradicteur et de l'auditeur). L'audit précise que seuls des points isolés sont réfutés (réserve N4 de l'errata).

Version 1 · lead-route-3sat · `depot:CYC-0089/audit` · `depot:CYC-0089/demonstration` · [CYC-0089-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md) · [CYC-0089-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2-errata.md)

## C-510

Levée : pour K équilibré et r ≥ 3, c_{K×K}(R) ≥ |K|²·e^{−12R²/Q}/(10√⌈Q/6⌉) pour 1 ≤ R ≤ ⌈Q/6⌉/2, par moyenne sur des potentiels aléatoires.

Entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q ; étiquettes B = [r]^Q × [r]^Q, D = r^{2Q}, N = r^Q ; E(u, w) = positions où le premier horaire de w diffère du second de u ; M admissible si M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1 ; c(r, Q, R) = plus petit rang de I − M ; x = R²/Q. K équilibré ; question ouverte O1 de CYC-0089.

Corollaire 9 de la version 2 de CYC-0093 (lemmes 5, 6, 8 ; borne additive de C-528) : κ = 12, δ = 1/12, facteur polynomial 10√⌈Q/6⌉, sur tout corps. Relu par le contradicteur et l'auditeur, contrôlé sur des K exactement équilibrés (C14). Le cadrage du 8 décembre et CYC-0093 montrent que cette forme en R²/Q ne décide pas, à elle seule, si des étiquettes partielles lèvent le plafond : la réponse à cette question est dans C-529 à C-534.

Version 2 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

S’appuie sur · [C-528](#c-528)@1

## C-511

Les paramètres du manuscrit recopiés sans leurs constantes violent une contrainte du modèle : il faut Q = ⌊λ₀/(128ν)⌋, pas log n/log log n.

Modèle de coût de l'énoncé de CYC-0089, D = r^{2Q}, M ≤ 3n.

Objection O1 du contradicteur, acceptée par le rédacteur et confirmée par l'auditeur. L'énoncé figé par la direction donnait les ordres de grandeur sans les constantes du manuscrit.

Version 1 · lead-route-3sat · `depot:CYC-0089/critique` · [CYC-0089-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0089-reponse.md) · `depot:CYC-0089/audit`

## C-512

CYC-0092 · Comparaison quantitative aux mêmes triplets que Kardeş, avec un budget supplémentaire de (5/4)log₂ v sur la demi-clique.

CLIQUE, bits des arêtes d'un graphe simple, ET/OU binaires et NON unaires comptés, partage libre. Déduction mathématique de l'unité publique L-clb-470 par restriction du circuit cible.

Déduction en langage mathématique des énoncés primaires, contre-examinée et auditée à paramètres communs. La qualification ne revendique aucune priorité mondiale.

Version 1 · Direction-Codex · `depot:CYC-0092/demonstration` · `depot:CYC-0092/audit` · [CYC-0092-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0092-reponse.md)

## C-513

CYC-0092 · Perte additive explicite en log log v dans le budget de NON à tous les grands nombres de sommets.

Circuits standards ET/OU/NON à partage libre, taille en portes internes. Instanciation de L-clb-470 à q=L⁸, ℓ=L, r=4L³. L'originalité mondiale et une borne à déficit constant sont hors de l'énoncé.

Déduction en langage mathématique des énoncés primaires, contre-examinée et auditée à paramètres communs. La qualification ne revendique aucune priorité mondiale.

Version 1 · Direction-Codex · `depot:CYC-0092/demonstration` · `depot:CYC-0092/audit` · [CYC-0092-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0092-reponse.md)

Ce qui repose dessus · [C-586](#c-586)

## C-514

CYC-0092 · Le résultat asymptotique par puissance des triplets natifs de 477 découle déjà de 394, après changement du paramètre et projection.

Comparaison des énoncés publics de 394 (A-363) et 477 (A-380) en circuits ET/OU/NON à deux entrées au plus. Choisir D>3d/2 et h>2g dans 394. Comparaison asymptotique sans rang fini commun annoncé.

Déduction en langage mathématique des énoncés primaires, contre-examinée et auditée à paramètres communs. La qualification ne revendique aucune priorité mondiale.

Version 1 · Direction-Codex · `depot:CYC-0092/demonstration` · `depot:CYC-0092/audit` · [CYC-0092-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0092-reponse.md)

## C-515

Deux clauses sans variable commune dont l'une a trois littéraux ou plus exigent exactement quatre termes élémentaires : aucun gain sur l'inclusion-exclusion par paires.

Termes élémentaires 1_A·i^ℓ·(−1)^q sur 𝔽₂ⁿ (A sous-espace affine, ℓ forme linéaire, q de degré au plus deux), coefficients complexes ; R est le plus petit nombre de termes d'une écriture exacte, R_ℝ sa version à termes et coefficients réels ; C_k est l'indicatrice d'une clause de k littéraux. Rang exact, pas approché. Clauses sans variable commune.

Deux preuves qui ne partagent que l'énumération des termes. Preuve principale : R(2, 2) ≥ 3 par les supports, à la main ; classification des écritures à trois termes de C₂ ⊗ C₂ (exactement deux), certifiée par quatre programmes écrits séparément ; argument des rôles, dont le cœur est contrôlé par Lean. Seconde preuve : lemme de contraction démontré, puis certificat exhaustif sur les 1 080 termes à trois bits, cinq programmes. Texte validé par l'audit : la version déposée complétée par la phrase O1 de la version corrigée (SHA-256 95bc0fdf…6b68). Niveau 3. Aucune priorité revendiquée : la littérature lue ne contient pas l'énoncé, mais une même famille de modèles a produit toutes les pièces.

Version 1 · direction-cyc90 · `depot:CYC-0090/demonstration` · `depot:CYC-0090/experience` · `depot:CYC-0090/critique` · `depot:CYC-0090/formalisation` · `depot:CYC-0090/audit` · [CYC-0090-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0090-v2.md) · [CYC-0090-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0090-reponse.md)

Ce qui repose dessus · [C-517](#c-517) · [C-518](#c-518)

## C-516

Deux clauses binaires : exactement trois termes. Trois clauses binaires : quatre ou cinq. Trois clauses ternaires : entre cinq et huit.

Termes élémentaires 1_A·i^ℓ·(−1)^q sur 𝔽₂ⁿ (A sous-espace affine, ℓ forme linéaire, q de degré au plus deux), coefficients complexes ; R est le plus petit nombre de termes d'une écriture exacte, R_ℝ sa version à termes et coefficients réels ; C_k est l'indicatrice d'une clause de k littéraux. Rang exact, pas approché. Produits de m clauses de largeur k sans variable commune, R(k, m).

R(2, 2) ≥ 3 démontré à la main par les supports ; R(2, 2) ≤ 3 et R(2, 3) ≤ 5 par des identités explicites contrôlées par Lean (les majorations sont publiées, Laakkonen 2022b) ; R(2, 3) ≥ 4 démontré à partir de la classification et certifié par contraction ; R(3, 3) ≥ 5 certifié par calcul seulement, trois programmes, sans preuve à la main. Valeurs exactes de R(2, 3) et de R(3, 3) ouvertes. Niveau 3.

Version 1 · direction-cyc90 · `depot:CYC-0090/demonstration` · `depot:CYC-0090/experience` · `depot:CYC-0090/critique` · `depot:CYC-0090/formalisation` · `depot:CYC-0090/audit` · [CYC-0090-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0090-v2.md) · [CYC-0090-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0090-reponse.md)

## C-517

Fausse : deux clauses ternaires disjointes exigent quatre termes.

Termes élémentaires 1_A·i^ℓ·(−1)^q sur 𝔽₂ⁿ (A sous-espace affine, ℓ forme linéaire, q de degré au plus deux), coefficients complexes ; R est le plus petit nombre de termes d'une écriture exacte, R_ℝ sa version à termes et coefficients réels ; C_k est l'indicatrice d'une clause de k littéraux. Rang exact, pas approché. Affirmation portée par la fiche de cadrage du 6 décembre 2026 comme porte à éprouver.

Réfutée par C-515 : R(3, 2) = 4, par deux preuves indépendantes, expérience indépendante, critique et audit.

Version 1 · direction-cyc90 · `depot:CYC-0090/demonstration` · `depot:CYC-0090/experience` · `depot:CYC-0090/critique` · `depot:CYC-0090/formalisation` · `depot:CYC-0090/audit` · [CYC-0090-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0090-v2.md) · [CYC-0090-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0090-reponse.md)

S’appuie sur · [C-515](#c-515)@1

## C-518

Conjecture : chaque clause ternaire ajoutée doublerait le nombre de termes.

Termes élémentaires 1_A·i^ℓ·(−1)^q sur 𝔽₂ⁿ (A sous-espace affine, ℓ forme linéaire, q de degré au plus deux), coefficients complexes ; R est le plus petit nombre de termes d'une écriture exacte, R_ℝ sa version à termes et coefficients réels ; C_k est l'indicatrice d'une clause de k littéraux. Rang exact, pas approché. ψ fonction quelconque sur des variables disjointes de celles de C_k.

Proposée par l'explorateur C. Établie pour ψ = C₂ et ψ = C₃ (C-515) ; vérifiée par calcul pour trois ψ à un bit ; fausse pour k = 2. Non testée sur un ψ intriqué ; la seconde recherche juge un contre-exemple plausible par analogie avec le rang tensoriel. Compatible avec R(3, 3) ≥ 5 (C-516). Premier test : R(C₂ ⊗ C₂ ⊗ C₃) vaut-il 6 ?

Version 1 · direction-cyc90 · `depot:CYC-0090/exploration-c` · `depot:CYC-0090/recherche-c` · `depot:CYC-0090/confrontation`

S’appuie sur · [C-515](#c-515)@1

## C-519

Pont vers Tseitin : d(coloration) ≤ 2·d(Tseitin₂ du dual), NS et PC, caractéristique ≠ 2, toute quadrangulation (niveau 3).

Graphes de Mycielski généralisés G_{k,r} = M_r(C_{2k+1}), k, r ≥ 1, de maille impaire g = min(2k+1, 2r+3) ; système P(G) de la 3-coloration au codage booléen ; Nullstellensatz (NS) et calcul polynomial (PC) ; d^F degré de réfutation sur le corps F. Énoncé général : toute quadrangulation d'une surface fermée.

Théorème 6.2 de la démonstration. Critique : tient (contrôles indépendants). Lean : identité de face et cœur local de la substitution vérifiés. Audit : relu à la main, juste. Texte validé par l'audit : la version corrigée CYC-0091-v2.md (SHA-256 eddc2c32…1e7b) avec l'errata de la section 6 de l'audit. Niveau 3. Le pont ne donne qu'un majorant de la coloration : il est vrai avec une grande marge sur les cas calculés (Tseitin 10 à 20 contre coloration 4 à 7).

Version 1 · direction-cyc91 · `depot:CYC-0091/demonstration` · `depot:CYC-0091/experience` · `depot:CYC-0091/critique` · `depot:CYC-0091/formalisation` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [CYC-0091-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md)

Relecture de C-519@1 · interne (déclarée) · auditeur-cyc91 · validé au niveau 3 : texte v2 avec l'errata de la section 6 de l'audit

Preuve relue `eddc2c32e1f40ef98de30edd94d0284822382abc5a1d7260a538517788331e7b` · Compte rendu `depot:CYC-0091/audit` (`a0e237564b27adeb722e5bff75792b434865dfc906ade080c9d6088c7c35f02f`)

S’appuie sur · [C-521](#c-521)@1

## C-520

Tseitin sur le dual : coupe équilibrée ≥ min(k, r), d_PC ≥ ⌊min(k, r)/2⌋ + 1 (𝔽₃ compris), d_NS = 4 + W (niveau 3).

Graphes de Mycielski généralisés G_{k,r} = M_r(C_{2k+1}), k, r ≥ 1, de maille impaire g = min(2k+1, 2r+3) ; système P(G) de la 3-coloration au codage booléen ; Nullstellensatz (NS) et calcul polynomial (PC) ; d^F degré de réfutation sur le corps F. Système de Tseitin modulo 2 sur le dual G*, charges de somme impaire.

Lemme 6.3 (contrôle exhaustif, Lean en général sous six hypothèses vérifiées par decide sur dix couples), théorème 6.4 (adaptation de Buss, Grigoriev, Impagliazzo et Pitassi 2001 à une coupe équilibrée, relue sur la source par le contradicteur, le rédacteur et l'auditeur ; cœur combinatoire prouvé en Lean), caractérisation 4 + W par deux preuves indépendantes (rédacteur, lemme E4-L de l'expérimentateur), valeurs par deux à quatre programmes concordants. Texte validé par l'audit : la version corrigée CYC-0091-v2.md (SHA-256 eddc2c32…1e7b) avec l'errata de la section 6 de l'audit. Niveau 3. C'est une condition nécessaire de la conjecture de croissance, satisfaite, et non un minorant de la coloration.

Version 1 · direction-cyc91 · `depot:CYC-0091/demonstration` · `depot:CYC-0091/experience` · `depot:CYC-0091/critique` · `depot:CYC-0091/formalisation` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [CYC-0091-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md)

Relecture de C-520@1 · interne (déclarée) · auditeur-cyc91 · validé au niveau 3 : texte v2 avec l'errata de la section 6 de l'audit

Preuve relue `eddc2c32e1f40ef98de30edd94d0284822382abc5a1d7260a538517788331e7b` · Compte rendu `depot:CYC-0091/audit` (`a0e237564b27adeb722e5bff75792b434865dfc906ade080c9d6088c7c35f02f`)

S’appuie sur · [C-521](#c-521)@1

Ce qui repose dessus · [C-527](#c-527)

## C-521

Structure et bornes de G_{k,r} : quadrangulation de ℝP², d_NS ≥ 5 (k ≥ 2), majorants δ(t) et 6k + 3, d = 5 pour k ∈ {2, 3} (niveau 3).

Graphes de Mycielski généralisés G_{k,r} = M_r(C_{2k+1}), k, r ≥ 1, de maille impaire g = min(2k+1, 2r+3) ; système P(G) de la 3-coloration au codage booléen ; Nullstellensatz (NS) et calcul polynomial (PC) ; d^F degré de réfutation sur le corps F.

Théorèmes 1.2, 4.4, 5.1, A′, corollaire 4.5 et minorant B1 de la démonstration. Critique : tient (B1 refait sur ℚ, 𝔽₃, 𝔽₅, 𝔽₇, 𝔽_{1000003} ; quadrangulation contrôlée sur 100 couples) ; phrase « ≥ 5 » corrigée par k ≥ 2 (objection O1). Lean : comptes et structure sur dix couples. Audit : justes. La borne 6k + 3 repose sur le fait (F5) admis du cycle 87, la branche en r sur (F4). Texte validé par l'audit : la version corrigée CYC-0091-v2.md (SHA-256 eddc2c32…1e7b) avec l'errata de la section 6 de l'audit. Niveau 3.

Version 1 · direction-cyc91 · `depot:CYC-0091/demonstration` · `depot:CYC-0091/experience` · `depot:CYC-0091/critique` · `depot:CYC-0091/formalisation` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [CYC-0091-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md)

Relecture de C-521@1 · interne (déclarée) · auditeur-cyc91 · validé au niveau 3 : texte v2 avec l'errata de la section 6 de l'audit

Preuve relue `eddc2c32e1f40ef98de30edd94d0284822382abc5a1d7260a538517788331e7b` · Compte rendu `depot:CYC-0091/audit` (`a0e237564b27adeb722e5bff75792b434865dfc906ade080c9d6088c7c35f02f`)

S’appuie sur · [C-500](#c-500)@1

Ce qui repose dessus · [C-519](#c-519) · [C-520](#c-520) · [C-522](#c-522) · [C-527](#c-527)

## C-522

Témoins à maille impaire 9 : G_{4,3} = G_{5,3} = 7 sur 𝔽₅, 𝔽₇, 𝔽_{1000003} ; G_{4,3} ≤ 7 sur ℚ ; G_{4,4} ∈ {7, 8} (niveau 3).

Graphes de Mycielski généralisés G_{k,r} = M_r(C_{2k+1}), k, r ≥ 1, de maille impaire g = min(2k+1, 2r+3) ; système P(G) de la 3-coloration au codage booléen ; Nullstellensatz (NS) et calcul polynomial (PC) ; d^F degré de réfutation sur le corps F. Faits finis sur trois graphes de maille impaire 9.

G_{4,3} : minorant par trois ou quatre éliminations exhaustives concordantes (explorateurs A et B, expérimentateur), majorant par une réfutation extraite et vérifiée terme à terme par deux vérificateurs, relevée sur ℤ, revérifiée par l'auditeur avec son propre code. G_{5,3} : réfutation rationnelle de degré 7 vérifiée par l'expérimentateur et l'auditeur, minorant par monotonie et par calcul direct. G_{4,4} : minorant calculé par trois programmes, majorant 8 par le théorème A′ ; deux passes plafonnées au degré 7 sans réfutation. Texte validé par l'audit : la version corrigée CYC-0091-v2.md (SHA-256 eddc2c32…1e7b) avec l'errata de la section 6 de l'audit. Niveau 3. d^ℚ(G_{4,3}) = 7, d^{𝔽₃}(G_{4,3}) et la valeur exacte de G_{4,4} restent ouverts.

Version 1 · direction-cyc91 · `depot:CYC-0091/demonstration` · `depot:CYC-0091/experience` · `depot:CYC-0091/critique` · `depot:CYC-0091/formalisation` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [CYC-0091-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md)

Relecture de C-522@1 · interne (déclarée) · auditeur-cyc91 · validé au niveau 3 : texte v2 avec l'errata de la section 6 de l'audit

Preuve relue `eddc2c32e1f40ef98de30edd94d0284822382abc5a1d7260a538517788331e7b` · Compte rendu `depot:CYC-0091/audit` (`a0e237564b27adeb722e5bff75792b434865dfc906ade080c9d6088c7c35f02f`)

S’appuie sur · [C-501](#c-501)@2 · [C-521](#c-521)@1

Ce qui repose dessus · [C-527](#c-527)

## C-523

P(G_{k,r}) n'est pas uniforme au sens de Krajíček 2000 (k ≥ 2, niveau 3) ; deux cas de l'argument K₄ ouverts.

Graphes de Mycielski généralisés G_{k,r} = M_r(C_{2k+1}), k, r ≥ 1, de maille impaire g = min(2k+1, 2r+3) ; système P(G) de la 3-coloration au codage booléen ; Nullstellensatz (NS) et calcul polynomial (PC) ; d^F degré de réfutation sur le corps F. Uniformité au sens des définitions 1.3 à 1.6 de Krajíček 2000.

Lemme 7.1 et proposition 7.2, réparée en version 2 après l'objection O2 du contradicteur (le noyau peut permuter les couleurs ; passage par un groupe résoluble). Audit : juste après réparation. L'argument K₄ pour une famille plus riche n'est complet que dans un cas sur trois ; deux cas restent ouverts. Texte validé par l'audit : la version corrigée CYC-0091-v2.md (SHA-256 eddc2c32…1e7b) avec l'errata de la section 6 de l'audit. Niveau 3. Le cas k = 1 est ouvert.

Version 1 · direction-cyc91 · `depot:CYC-0091/demonstration` · `depot:CYC-0091/experience` · `depot:CYC-0091/critique` · `depot:CYC-0091/formalisation` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [CYC-0091-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md)

Relecture de C-523@1 · interne (déclarée) · auditeur-cyc91 · validé au niveau 3 : texte v2 avec l'errata de la section 6 de l'audit

Preuve relue `eddc2c32e1f40ef98de30edd94d0284822382abc5a1d7260a538517788331e7b` · Compte rendu `depot:CYC-0091/audit` (`a0e237564b27adeb722e5bff75792b434865dfc906ade080c9d6088c7c35f02f`)

Ce qui repose dessus · [C-526](#c-526)

## C-524

Le mécanisme de degré 3 sur 𝔽₂ n'a pas d'analogue linéaire en caractéristique impaire (niveau 3, portée : coefficients constants).

Graphes de Mycielski généralisés G_{k,r} = M_r(C_{2k+1}), k, r ≥ 1, de maille impaire g = min(2k+1, 2r+3) ; système P(G) de la 3-coloration au codage booléen ; Nullstellensatz (NS) et calcul polynomial (PC) ; d^F degré de réfutation sur le corps F. Q1-d ne porte que sur les combinaisons à coefficients constants, pas sur les certificats de degré borné en général.

Propositions 5.2 et 5.3 (énoncé de 5.3 corrigé en version 2, objection O4). Expérience E3 : dimension 1 sur 𝔽₂, 0 sur 𝔽₃ et 𝔽₅ pour les 16 couples k, r ≤ 4. Lean : Q1-d prouvé en toute caractéristique ≠ 2 de façon abstraite, Q1-c sur dix couples. Texte validé par l'audit : la version corrigée CYC-0091-v2.md (SHA-256 eddc2c32…1e7b) avec l'errata de la section 6 de l'audit. Niveau 3.

Version 1 · direction-cyc91 · `depot:CYC-0091/demonstration` · `depot:CYC-0091/experience` · `depot:CYC-0091/critique` · `depot:CYC-0091/formalisation` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [CYC-0091-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md)

Relecture de C-524@1 · interne (déclarée) · auditeur-cyc91 · validé au niveau 3 : texte v2 avec l'errata de la section 6 de l'audit

Preuve relue `eddc2c32e1f40ef98de30edd94d0284822382abc5a1d7260a538517788331e7b` · Compte rendu `depot:CYC-0091/audit` (`a0e237564b27adeb722e5bff75792b434865dfc906ade080c9d6088c7c35f02f`)

## C-525

La question 1 se réduit exactement à L_𝒫(d) ; R_p(c) suffirait (niveau 3, conditionnel).

Graphes de Mycielski généralisés G_{k,r} = M_r(C_{2k+1}), k, r ≥ 1, de maille impaire g = min(2k+1, 2r+3) ; système P(G) de la 3-coloration au codage booléen ; Nullstellensatz (NS) et calcul polynomial (PC) ; d^F degré de réfutation sur le corps F. Implications conditionnelles : ni L_𝒫(d) ni R_p(c) ne sont démontrées.

Proposition 8.1, avec le lemme 0.3 bis ajouté en version 2 (objection O6), et § 8.3. Audit : validé comme implications conditionnelles ; l'adverbe « strictement » du § 8.2 est retiré (non démontré). Texte validé par l'audit : la version corrigée CYC-0091-v2.md (SHA-256 eddc2c32…1e7b) avec l'errata de la section 6 de l'audit. Niveau 3 pour l'équivalence ; la question 1 reste ouverte.

Version 1 · direction-cyc91 · `depot:CYC-0091/demonstration` · `depot:CYC-0091/experience` · `depot:CYC-0091/critique` · `depot:CYC-0091/formalisation` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [CYC-0091-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md)

Relecture de C-525@1 · interne (déclarée) · auditeur-cyc91 · validé au niveau 3 : texte v2 avec l'errata de la section 6 de l'audit

Preuve relue `eddc2c32e1f40ef98de30edd94d0284822382abc5a1d7260a538517788331e7b` · Compte rendu `depot:CYC-0091/audit` (`a0e237564b27adeb722e5bff75792b434865dfc906ade080c9d6088c7c35f02f`)

S’appuie sur · [C-501](#c-501)@2

Ce qui repose dessus · [C-527](#c-527)

## C-526

Fausse : la famille entrerait dans le cadre d'Euler de Krajíček 2000.

Graphes de Mycielski généralisés G_{k,r} = M_r(C_{2k+1}), k, r ≥ 1, de maille impaire g = min(2k+1, 2r+3) ; système P(G) de la 3-coloration au codage booléen ; Nullstellensatz (NS) et calcul polynomial (PC) ; d^F degré de réfutation sur le corps F. Affirmation L3 de la carte des obligations du cycle, éprouvée par lecture de la source.

Réfutée par la lecture du théorème 6.1 et des définitions 1.3 à 1.6 de Krajíček 2000 (notes de la direction, 8 décembre 2026) et par la proposition 7.2 (C-523), validée par l'audit.

Version 1 · direction-cyc91 · `depot:CYC-0091/demonstration` · `depot:CYC-0091/experience` · `depot:CYC-0091/critique` · `depot:CYC-0091/formalisation` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [CYC-0091-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md) · [notes-direction.md](../../laboratoire/01_PROBLEM/cycle-0091/notes-direction.md)

S’appuie sur · [C-523](#c-523)@1

## C-527

Conjecture : le degré ne dépend que de la maille impaire g et croît avec elle (p ≥ 5) ; G_{4,4} est le test décisif.

Graphes de Mycielski généralisés G_{k,r} = M_r(C_{2k+1}), k, r ≥ 1, de maille impaire g = min(2k+1, 2r+3) ; système P(G) de la 3-coloration au codage booléen ; Nullstellensatz (NS) et calcul polynomial (PC) ; d^F degré de réfutation sur le corps F. Forme faible : d ≥ c_p·min(k, r).

Idée de l'explorateur C, retenue à la confrontation. Témoins : G_{4,3} = G_{5,3} = 7 à g = 9 (C-522). Le calcul décisif est G_{4,4} au degré 7 : le degré 8 réfuterait la forme « ne dépend que de g », sans toucher la forme faible. Le pont vers Tseitin suit la coupe équilibrée et non g (C-520). Aucun argument de croissance n'est démontré ; le manque est L_𝒫(d) ou R_p(c) (C-525).

Version 1 · direction-cyc91 · `depot:CYC-0091/demonstration` · `depot:CYC-0091/experience` · `depot:CYC-0091/critique` · `depot:CYC-0091/formalisation` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [CYC-0091-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md)

S’appuie sur · [C-520](#c-520)@1 · [C-522](#c-522)@1 · [C-525](#c-525)@1

## C-528

Horaires libres : lemme élargi de l'ensemble sans cycle, et borne additive par les distances c_X(R) ≥ Σ_u P[Bin(2m_u, ½) ≥ m_u + R], sur tout corps.

Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

Lemme 1, théorème 4, lemme 6 et proposition 7 de la version 2 ; relus ligne à ligne par le contradicteur (tiennent), refaits par l'auditeur, contrôlés par énumération exacte de tous les tirages (C1 à C4) et par le rang minimal exact sur 𝔽₂ et 𝔽₃ (661 cas de l'auditeur). Cœur combinatoire compilé en Lean (SansCycle.lean, sans sorry). Mécanisme trouvé séparément par la direction au cadrage et par les explorateurs B et C. Antériorité : principe de Caro–Wei orienté publié (Asgarli 2025) ; cette forme non retrouvée. Niveau 3.

Version 1 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md) · `depot:CYC-0093/formalisation`

S’appuie sur · [C-504](#c-504)@1

Ce qui repose dessus · [C-510](#c-510) · [C-529](#c-529) · [C-530](#c-530) · [C-531](#c-531) · [C-533](#c-533) · [C-532](#c-532) · [C-542](#c-542) · [C-539](#c-539) · [C-541](#c-541) · [C-540](#c-540)

## C-529

Horaires libres : sans aucun théorème extérieur, c_X(R) ≥ ½·N^{−8(R−1)/⌈sQ⌉}·#{étiquettes éloignées}, par partition aléatoire des horaires ; fraction constante jusqu'à R/Q ≍ s/ln N.

Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

Lemme 13 (protection dans une partition aléatoire, démontré ici), théorème 14 et corollaire 14′ de la version 2. Trouvé séparément par les explorateurs B (partition par permutation et rayon uniforme) et C (décalages exponentiels, parti de l'énoncé seul). Probabilités exactes rejouées par trois méthodes (C5, C15, T1 du contradicteur, auditeur), y compris sur des distances non entières ; borne comparée à un majorant exhaustif sur 569 cas, constante ½ atteinte. Cœur déterministe du lemme de protection compilé en Lean. L'outil (partitions à remplissage : Mendel 2007, Miller 2013) est publié ; son emploi pour un minrang n'a pas été retrouvé (seconde recherche). Niveau 3.

Version 1 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md) · `depot:CYC-0093/formalisation`

S’appuie sur · [C-528](#c-528)@1

Ce qui repose dessus · [C-532](#c-532) · [C-542](#c-542) · [C-539](#c-539) · [C-541](#c-541) · [C-540](#c-540)

## C-530

Horaires libres : à partir d'un théorème publié (Arora 2008, th. 3.1), c_X(R) reste une fraction constante des étiquettes éloignées jusqu'à R/Q ≍ s/√log N ; constantes non chiffrées.

Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

Théorème 16 de la version 2 : déduction démontrée à partir du théorème cité (ensembles nuls aléatoires pour les métriques de type négatif), avec vérification des hypothèses (dist est le carré d'une distance euclidienne, points distincts, sens de la paire, échelle unique). Énoncé de la source relu sur ar5iv par le bibliothécaire, l'explorateur A, le contradicteur et l'auditeur : conforme. Réserves de l'audit : la preuve de la source n'est qu'esquissée dans l'article (renvoi à Lee 2005, PDF non ouvert) ; parution en revue non vérifiée sur la notice ; aucune constante chiffrée. Le cube binaire recopié montre, sur ℚ et pour s ≤ ½, que l'échelle 1/√log N ne peut pas être dépassée d'un ordre (proposition 18). Niveau 3 comme énoncé démontré à partir d'un théorème publié cité.

Version 1 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

S’appuie sur · [C-528](#c-528)@1

Ce qui repose dessus · [C-533](#c-533)

## C-531

Horaires libres, conditionnel à une prépublication (Chang 2024, th. 3) : décroissance quadratique N^{−(R/(βsQ))²}, et plancher d'ordre n·(log log n)^{3/2}/√log n sur les formules expansives.

Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

Théorèmes 17 et 28 de la version 2. L'implication est démontrée (hypothèse quasi-symétrique (¼, ½) vérifiée, mesure de comptage, rapport de boules ≤ N) ; l'énoncé de la source a été relu en HTML par le bibliothécaire, l'explorateur A, le contradicteur et l'auditeur. La source est une prépublication dont personne n'a lu la preuve ; l'énoncé du cycle n'autorise que la citation de théorèmes publiés (objection O1, acceptée) : ces deux théorèmes sont conditionnels et ne comptent pas pour le niveau.

Version 1 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

S’appuie sur · [C-528](#c-528)@1

## C-532

Comptage par interpolation à horaires libres : plancher n·(log log n)²/log n sur les formules expansives, constantes explicites, sans aucun théorème de séparation.

Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

Lemmes 22 à 25 (mélange et coupe, occurrences éloignées, simplification de la multiplicité h) et théorème 26 de la version 2 ; constantes refaites par le contradicteur et par l'auditeur ; lemme de coupe contrôlé exhaustivement sur le graphe de Heawood. L'existence d'une suite infinie de formules dans 𝓕(λ₀) pour λ₀ > 2√2 vient de Brito 2022, théorème 4 (énoncé relu trois fois, preuve non lue) : réserve N4 de l'audit. Plancher d'un modèle de coût déclaré, pas d'un algorithme réel. Niveau 3.

Version 1 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

S’appuie sur · [C-529](#c-529)@1

Ce qui repose dessus · [C-539](#c-539) · [C-541](#c-541) · [C-540](#c-540)

## C-533

Comptage par interpolation à horaires libres : à partir d'Arora 2008, plancher d'ordre n·log log n/√log n sur les formules expansives ; l'écart avec le cas peuplé est un facteur log log n.

Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

Théorème 27 de la version 2, déduit du théorème 16 (C-530) et de la chaîne du plancher ; relu par le contradicteur et l'auditeur. Seuil n_A et constante non chiffrés, parce que la source ne chiffre pas ses constantes (réserve N3). Niveau 3 comme énoncé démontré à partir d'un théorème publié cité.

Version 1 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

S’appuie sur · [C-530](#c-530)@1

## C-534

Comptage par interpolation à horaires libres : majoration 4·n·(log log n)²/√log n pour toute formule du modèle, par une construction d'horaires qui peuple toutes les étiquettes (sur ℚ).

Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

Théorème 29 de la version 2. Correction apportée par l'explorateur B : dans le modèle libre, la multiplicité n'est pas donnée, il faut construire les horaires. Construction rejouée par le contradicteur sur des formules adverses et par l'auditeur ; elle reprend la matrice V₀ f(W₀) et les étapes du théorème 15 du cycle 89 (C-505, C-506), d'où la restriction aux rationnels. Niveau 3.

Version 1 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

S’appuie sur · [C-505](#c-505)@1 · [C-506](#c-506)@1

Ce qui repose dessus · [C-542](#c-542)

## C-535

La moyenne « aveugle » sur des coupes indépendantes ne borne pas c_X par le nombre d'horaires : sur le cube binaire recopié elle tombe en e^{−t²Q/2} quand c_X ne dépend pas de Q.

Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

Propositions 18 et 19 de la version 2, contrôle exact C8.

Version 1 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

## C-536

Aucun plancher ne vaut pour toute formule : si les clauses n'ont aucune variable commune, E*_libre = O(log n).

Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

Proposition 30 de la version 2, contrôle C11, construction rejouée par l'auditeur pour n = 1 à 80.

Version 1 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

## C-537

Ouvert : l'écart restant entre plancher et majorant des horaires libres (log log n avec Arora 2008, √(log log n) sous condition) ; les bornes ne voient pas la taille de l'alphabet imposée par l'équilibre.

Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

Section 5 et « Ce qui reste ouvert » de la version 2 ; points Ouv-1 et Ouv-2 de l'audit. Ni preuve ni construction. Sa réponse dit si l'ordre du cas peuplé (C-506) est exact pour les horaires libres aussi.

Version 1 · lead-route-3sat · `depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

## C-538

Schémas à produit de clauses : inégalité de chute de rang par blocs, et absorption à d lignes de mesure en au plus ⌊kR/(k − d)⌋ points (borne atteinte) ; k = 2, d = 1 redonne les 2R points de Dias et Lima.

Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

Lemmes 1 à 5, théorème 7, corollaire 8 et proposition 10 de la version 2. Obtenus séparément par les trois explorateurs ; relus par le contradicteur ; refaits par l'auditeur sur 15 schémas d'un autre générateur (52 224 familles, 999 déterminants exacts). Identité du rang par blocs et cas 2 × 2 compilés en Lean. Les auteurs du modèle disaient ouvert de passer d'une ligne à plusieurs ; aucune antériorité trouvée. Niveau 3.

Version 1 · lead-route-3sat · `depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md) · `depot:CYC-0095/formalisation`

Ce qui repose dessus · [C-539](#c-539) · [C-541](#c-541) · [C-543](#c-543) · [C-540](#c-540)

## C-539

Schémas à produit de clauses, coût de type produit : plancher 2^{θ·n^{2/3}/29,1 − 1} sur chaque formule expansive de 𝓕(λ₀), au-dessus de l'ordre √n connu sur cette famille.

Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

Théorème 13 de la version 2 : famille aléatoire d'occurrences, rang par blocs, somme sur les points contre le nombre de conditions de Hermite, écart moyen absolu d'une somme de variables indépendantes, lemme de coupe. Trouvé par l'explorateur B ; A et C ne l'avaient pas. Redémontré étape par étape par le rédacteur, par le contradicteur (16 schémas polynomiaux, 68 592 familles, aucun contre-exemple) et par l'auditeur, qui l'a aussi refait par une optimisation directe. Arithmétique, comptages et constantes compilés en Lean (Plancher.lean, 60 théorèmes, sans sorry) ; la partie probabiliste et le déterminant général ne sont pas formalisés. Le plancher ne dépasse celui en √n que pour n ≳ 1,15·10¹² (λ₀ = 2√2 + 0,01). Ne vaut ni pour le coût de type « programmation dynamique » de la source, ni pour la famille de son théorème 8.3. Niveau 3.

Version 1 · lead-route-3sat · `depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md) · `depot:CYC-0095/formalisation`

S’appuie sur · [C-532](#c-532)@1 · [C-538](#c-538)@1

Ce qui repose dessus · [C-540](#c-540)

## C-540

Lecture asymptotique du plancher en n^{2/3} (à partir de Brito 2022, cité) ; la conception « √n groupes, peu de lignes, ordre de Taylor √n » que la source disait possible au conditionnel est exclue sur 𝓕(λ₀).

Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

Corollaire 14 de la version 2 et réserve N3 de l'audit. Le corollaire porte sur les paramètres et vaut pour les deux types de coût de la source. L'existence d'une famille infinie repose sur un théorème publié cité, énoncé relu au cycle 93, preuve non lue ; pour λ₀ < 2√2 la famille est finie (Nilli 1991, cité, non relu). Le résultat tranche une question que la source laisse ouverte ; il ne contredit aucune de ses affirmations.

Version 1 · lead-route-3sat · `depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

S’appuie sur · [C-539](#c-539)@1

## C-541

Schémas à produit de clauses : plancher en √n sans source, planchers par classe (groupes fixes : linéaire ; une ligne par groupe ; schémas statiques : n^{2/3}), et modèle affaibli qui montre où s'arrêtent les arguments à un point.

Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

Théorèmes 11 et 20, propositions 15, 17 et 18 de la version 2. Le plancher des schémas statiques vient de l'explorateur C (parti de l'énoncé seul), par un lemme de rang des matrices creuses ; le modèle affaibli de l'explorateur A. Relus par le contradicteur et l'auditeur. Niveau 3.

Version 1 · lead-route-3sat · `depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

S’appuie sur · [C-532](#c-532)@1 · [C-538](#c-538)@1

## C-542

Le schéma par horaires dans le modèle de Dias et Lima : schéma statique, nombre de lignes au plus min(n, r·h·c), souvent bien moins que le compte r·h·c du manuscrit ; la majoration passe au modèle.

Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

Propositions 21 à 26 de la version 2 ; formes en coordonnées de variables et condition (3) vérifiées en fractions sur 55 schémas (rédacteur) et 120 schémas (auditeur). Le minorant de ρ^C reprend le théorème 14 du cycle 93 (C-529) ; la majoration reprend son théorème 29 (C-534). Aucun minorant de ce type n'est connu pour ρ^min (ouvert). Niveau 3.

Version 1 · lead-route-3sat · `depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

S’appuie sur · [C-529](#c-529)@1 · [C-534](#c-534)@1

## C-543

Petits cas exacts : le modèle général emploie strictement moins de lignes que le schéma par horaires dans dix instances sur douze, quelle que soit la matrice admissible ; le gain disparaît à grande échelle dans la famille résolue.

Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

Lemmes 27 et 28, proposition 30, tableau des petits cas de la version 2 ; contrôles C11 et C18 rejoués par l'auditeur, non réimplémentés par lui ; instances analytiques de l'explorateur A. Cause de l'écart : le modèle choisit, occurrence par occurrence, les points où elle perd sa variable et ceux où sa variable est mesurée. Fait fini, sans portée asymptotique : dans la famille à un groupe, le gain est un facteur (Q − R)/Q.

Version 1 · lead-route-3sat · `depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

S’appuie sur · [C-538](#c-538)@1

## C-544

Réfuté : la chute de rang, comptée par blocs de colonnes sur une famille aléatoire, donne un plancher en n^{2/3}, pas seulement en √n.

Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

Théorème 13 de la version 2 (C-539) ; réserve N4 de l'audit.

Version 1 · lead-route-3sat · `depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

## C-545

Réfuté sur 𝓕(λ₀), type produit : aucun schéma à produit de clauses n'a un coût 2^{o(n^{2/3})} ; la conception en √n envisagée par la source et la conjecture d'un explorateur tombent.

Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

Théorème 13 et corollaire 14 de la version 2 (C-539, C-540).

Version 1 · lead-route-3sat · `depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

## C-546

Réfuté : les planchers des cycles 89 et 93 portent sur le compte de lignes r·h·c du manuscrit, pas sur le coût du modèle publié, où le nombre de lignes est au plus min(n, r·h·c).

Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

Propositions 24 et 26 (i) de la version 2 ; calcul exact C9.

Version 1 · lead-route-3sat · `depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

## C-547

Ouvert : la vraie valeur du coût des schémas à produit de clauses entre n^{2/3} et n·(log log n)²/√log n sur les formules expansives ; un schéma au profil n^{2/3} serait un gain réel sur le manuscrit.

Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

Section « Ce qui reste ouvert au même critère » de la version 2 et affirmations 25 et 26 de l'audit. Ni construction ni plancher. L'argument par familles produit à probabilité uniforme ne peut pas dépasser n^{2/3}·√log n (proposition 16, lue sur les paramètres).

Version 1 · lead-route-3sat · `depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

## C-548

Branche d'étirement du manuscrit d'OpenAI « VP and VNP are different » (révision 3344da59) ; p premier fixé, p = 2 compris ; raccourcissement strict en caractéristique p ; en supposant juste la preuve des §§ 6–9 pour le format du texte (H1p), avec la liste fermée L des lignes où entre le coût d'une requête et les mises à l'échelle (E), quasi linéaires en t (réserve A1 de l'audit). Format par sommes de support, poids scalaires, rejeu à analyses de ≤ D feuilles validées par leur support ; seule la longueur chargée (l. 1074–1078) limite. Gain qualitatif : ε ≤ 6,7·10^-8 ; rien sur P/poly.

Trois explorations concordantes (idée de C retenue), démonstration v2 après 12 objections acceptées, aucune bloquante ; audit conforme avec réserves non bloquantes A1–A7 ; expérience exacte (10 097 contrôles) et recalcul de l'auditeur (16 278 contrôles). Le budget et le rejeu ne sont pas en Lean.

Version 1 · lead-route-algebrique · `depot:CYC-0094/critique` · `depot:CYC-0094/audit` · [CYC-0094-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0094-v2.md) · [experience.py](../../laboratoire/07_EXPERIMENTS/CYC-0094/experience.py)

S’appuie sur · [C-495](#c-495)@1 · [C-549](#c-549)@1

Ce qui repose dessus · [C-550](#c-550)

Affirmation d’origine · [C-496](#c-496), version 1.

## C-549

Tout anneau commutatif pour la partie algébrique ; caractéristique p fixée, p = 2 compris ; sous le raccourcissement strict, H1 (lemme de rejeu tel qu'énoncé) et H2 (lecture au motif), via la proposition C′ du cycle 88. Coût s·(3n)^k·poly(n). Ne dépasse pas une fenêtre additive.

Démontré dans la v2 (construction de C) ; partie algébrique (P1, P2, système triangulaire, forme renforcée) prouvée en Lean sur tout anneau commutatif, poids explicites et témoins sur petits cas ; contrôlé par l'expérience et l'audit.

Version 1 · lead-route-algebrique · `depot:CYC-0094/critique` · `depot:CYC-0094/audit` · [CYC-0094-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0094-v2.md) · [Repliement.lean](../../laboratoire/06_LEAN/CYC-0094/Repliement.lean)

S’appuie sur · [C-495](#c-495)@1

Ce qui repose dessus · [C-548](#c-548) · [C-550](#c-550)

## C-550

Même cadre que C-548 ; au-delà de ε = τ − ξ la preuve telle qu'écrite ne s'applique plus (longueur chargée, l. 1074–1078), ce qui n'est pas un témoin que le théorème est faux.

Limite O6 établie par les trois explorations, la critique et l'audit ; aucun ingrédient connu (passe du 8 décembre sur le traitement par lots).

Version 1 · lead-route-algebrique · `depot:CYC-0094/critique` · `depot:CYC-0094/audit` · [CYC-0094-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0094-v2.md)

S’appuie sur · [C-548](#c-548)@1

## C-551

Degré du Nullstellensatz à deux termes : D = 3d si car F ≠ 2, D = 2d si car F = 2, pour tout tenseur de rang > 2 (niveau 3).

Équations de décomposition en deux termes f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, variables libres sans axiome booléen ; certificat du Nullstellensatz Σ g_J f_J = 1, degré max deg(g_J f_J) ; T tenseur d'ordre d ≥ 2 sur un corps F, de format quelconque, de rang > 2 sur F̄.

Preuve v2 (§§ 1 à 8) relue par le contradicteur et l'auditeur sans objection bloquante ; certificats vérifiés par plusieurs programmes et par Lean ; 396 tenseurs aléatoires et 42 valeurs de témoins conformes. Sur ℂ, et donc sur ℚ, c'est le théorème 5.1 de Xie 2026, reproduit par une preuve indépendante sans import de caractéristique 0 ; la caractéristique p, 2 comprise, est le résultat nouveau candidat. Texte validé : v2 (SHA-256 f6a28fd1…) avec l'errata de l'audit. Niveau 3.

Version 1 · direction-cyc96 · `depot:CYC-0096/demonstration` · [CYC-0096-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · `depot:CYC-0096/critique` · `depot:CYC-0096/experience` · `depot:CYC-0096/formalisation` · `depot:CYC-0096/audit`

Relecture de C-551@1 · interne (déclarée) · auditeur-cyc96 · Validé au niveau 3 : la preuve de la v2 (§§ 1 à 8) a été relue étape par étape sans erreur, les certificats entiers et le témoin T/2 ont été rejoués par le code de l'auditeur, et le niveau 4 est exclu faute de cible Lean figée.

Preuve relue `f6a28fd1d80e823e8de1dba935713a426b526514b02cb4a2541a90a2c15220a0` · Compte rendu `depot:CYC-0096/audit` (`21d6cea620611ab36ddd84ab913dac2f71b9573e8e63805ba36e9e1efb806e27`)

S’appuie sur · [C-552](#c-552)@1 · [C-553](#c-553)@1 · [C-554](#c-554)@1 · [C-555](#c-555)@1

Ce qui repose dessus · [C-556](#c-556) · [C-557](#c-557) · [C-558](#c-558)

## C-552

Minorant 3d hors de la caractéristique 2, par le témoin T/2 ou l'obstruction 2·TᵀCT = 0 (niveau 3).

Équations de décomposition en deux termes f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, variables libres sans axiome booléen ; certificat du Nullstellensatz Σ g_J f_J = 1, degré max deg(g_J f_J) ; T tenseur d'ordre d ≥ 2 sur un corps F, de format quelconque, de rang > 2 sur F̄.

Forme A.1 de Xie pour R = 2, étendue à toute caractéristique ≠ 2 ; seconde preuve par l'obstruction de niveau 1 (explorateur C), cœur algébrique prouvé en Lean (obstruction_niveau1) ; témoin vérifié sans violation sur 4 095 couples (I₃) et 49 504 (W) par l'audit.

Version 1 · direction-cyc96 · `depot:CYC-0096/demonstration` · [CYC-0096-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · `depot:CYC-0096/critique` · `depot:CYC-0096/experience` · `depot:CYC-0096/formalisation` · `depot:CYC-0096/audit`

Relecture de C-552@1 · interne (déclarée) · auditeur-cyc96 · Validé : les deux preuves du minorant (obstruction de niveau 1 et témoin T/2 sans graduation) sont justes, et le témoin a été rejoué exhaustivement sur ℚ et 𝔽₃ pour I₃ (4 095 couples) et W (49 504 couples) sans violation.

Preuve relue `f6a28fd1d80e823e8de1dba935713a426b526514b02cb4a2541a90a2c15220a0` · Compte rendu `depot:CYC-0096/audit` (`21d6cea620611ab36ddd84ab913dac2f71b9573e8e63805ba36e9e1efb806e27`)

Xie 2026 (arXiv:2611.02186v1), lemme A.1, pour deux termes

Ce qui repose dessus · [C-551](#c-551) · [C-556](#c-556) · [C-557](#c-557) · [C-558](#c-558)

## C-553

Lemme de contraction vers W en toute caractéristique, sans la classification de caractéristique 0 de Landsberg et Manivel (niveau 3).

Équations de décomposition en deux termes f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, variables libres sans axiome booléen ; certificat du Nullstellensatz Σ g_J f_J = 1, degré max deg(g_J f_J) ; T tenseur d'ordre d ≥ 2 sur un corps F, de format quelconque, de rang > 2 sur F̄.

Preuve élémentaire (concision, regroupement des modes 3..d, faisceaux 2 × 2, formes 0–1) de l'explorateur A, rédigée au § 7 de la v2, relue sans erreur par le contradicteur et l'auditeur. Contrôle exhaustif au format 2⁴ sur 𝔽₂, 𝔽₃, 𝔽₄, 𝔽₅ et 2⁵ sur 𝔽₂ sans exception ; 923 contractions rejouées par l'audit. Nouveauté en caractéristique p non établie : aucun antécédent trouvé, sources de Xie en caractéristique 0 ; à contrôler sur les textes avant toute annonce.

Version 1 · direction-cyc96 · `depot:CYC-0096/demonstration` · [CYC-0096-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · `depot:CYC-0096/critique` · `depot:CYC-0096/experience` · `depot:CYC-0096/formalisation` · `depot:CYC-0096/audit`

Relecture de C-553@1 · interne (déclarée) · auditeur-cyc96 · Validé : les étapes 0 à 3 et le lemme 6.2 sont justes en toute caractéristique, la construction a été rejouée sur 923 tenseurs et sur les 2¹⁶ tenseurs 2⁴ de 𝔽₂ avec une dichotomie certifiée des deux côtés ; la nouveauté en caractéristique p reste à contrôler sur les textes.

Preuve relue `f6a28fd1d80e823e8de1dba935713a426b526514b02cb4a2541a90a2c15220a0` · Compte rendu `depot:CYC-0096/audit` (`21d6cea620611ab36ddd84ab913dac2f71b9573e8e63805ba36e9e1efb806e27`)

Ce qui repose dessus · [C-551](#c-551) · [C-556](#c-556) · [C-557](#c-557) · [C-558](#c-558)

## C-554

Transport d'un certificat par restriction et regroupement des modes : D(T)/d ≤ D(T′)/m (niveau 3).

Équations de décomposition en deux termes f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, variables libres sans axiome booléen ; certificat du Nullstellensatz Σ g_J f_J = 1, degré max deg(g_J f_J) ; T tenseur d'ordre d ≥ 2 sur un corps F, de format quelconque, de rang > 2 sur F̄.

Généralise le lemme A.5 de Xie ; v2 § 3 ; le contradicteur montre qu'un certificat déséquilibré transporté monte au degré 14 > 12, d'où l'hypothèse d'équilibre par la graduation.

Version 1 · direction-cyc96 · `depot:CYC-0096/demonstration` · [CYC-0096-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · `depot:CYC-0096/critique` · `depot:CYC-0096/experience` · `depot:CYC-0096/formalisation` · `depot:CYC-0096/audit`

Relecture de C-554@1 · interne (déclarée) · auditeur-cyc96 · Validé : le compte des degrés par l'équilibre ((k₁ + k₂)d) et le passage au minimum par le corollaire 1.4 sont justes sur tout corps.

Preuve relue `f6a28fd1d80e823e8de1dba935713a426b526514b02cb4a2541a90a2c15220a0` · Compte rendu `depot:CYC-0096/audit` (`21d6cea620611ab36ddd84ab913dac2f71b9573e8e63805ba36e9e1efb806e27`)

Ce qui repose dessus · [C-551](#c-551) · [C-556](#c-556) · [C-557](#c-557) · [C-558](#c-558)

## C-555

Certificat de degré 2d par une quadrique nulle sur Segre dont la forme polaire a T dans son radical ; effectif en caractéristique 2 (niveau 3).

Équations de décomposition en deux termes f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, variables libres sans axiome booléen ; certificat du Nullstellensatz Σ g_J f_J = 1, degré max deg(g_J f_J) ; T tenseur d'ordre d ≥ 2 sur un corps F, de format quelconque, de rang > 2 sur F̄.

Idée de l'explorateur C, non retrouvée après la seconde recherche (source la plus proche : Havlicek, Odehnal et Saniga 2012, quadrique régulière, sans certificat) ; v2 § 4.3 et § 4.4 ; certificats de W (degré 6) et I₃ (degré 4) sur 𝔽₂ prouvés en Lean.

Version 1 · direction-cyc96 · `depot:CYC-0096/demonstration` · [CYC-0096-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · `depot:CYC-0096/critique` · `depot:CYC-0096/experience` · `depot:CYC-0096/formalisation` · `depot:CYC-0096/audit` · `depot:CYC-0096/recherche-c`

Relecture de C-555@1 · interne (déclarée) · auditeur-cyc96 · Validé : l'identité (∗) a été refaite en toute caractéristique, et les quadriques de I₃ et W satisfont q(U) = 0, B(T, ·) = 2·(…) et q(T) = 3 ; les certificats de 𝔽₂ correspondants ont été rejoués par l'auditeur.

Preuve relue `f6a28fd1d80e823e8de1dba935713a426b526514b02cb4a2541a90a2c15220a0` · Compte rendu `depot:CYC-0096/audit` (`21d6cea620611ab36ddd84ab913dac2f71b9573e8e63805ba36e9e1efb806e27`)

Ce qui repose dessus · [C-551](#c-551) · [C-558](#c-558) · [C-556](#c-556) · [C-557](#c-557)

## C-556

Le degré ne voit pas le rang limite : W complété et S ont le même degré sur tout corps (niveau 3).

Équations de décomposition en deux termes f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, variables libres sans axiome booléen ; certificat du Nullstellensatz Σ g_J f_J = 1, degré max deg(g_J f_J) ; T tenseur d'ordre d ≥ 2 sur un corps F, de format quelconque, de rang > 2 sur F̄.

Corollaire de C-551 (v2 § 9) ; valeurs calculées exactement par trois explorateurs et l'expérimentateur, certificats en Lean.

Version 1 · direction-cyc96 · `depot:CYC-0096/demonstration` · [CYC-0096-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · `depot:CYC-0096/critique` · `depot:CYC-0096/experience` · `depot:CYC-0096/formalisation` · `depot:CYC-0096/audit`

Relecture de C-556@1 · interne (déclarée) · auditeur-cyc96 · Validé : conséquence directe du théorème C-551, avec le rang limite 2 de W complété et 3 de S établis au § 9.1 en toute caractéristique.

Preuve relue `f6a28fd1d80e823e8de1dba935713a426b526514b02cb4a2541a90a2c15220a0` · Compte rendu `depot:CYC-0096/audit` (`21d6cea620611ab36ddd84ab913dac2f71b9573e8e63805ba36e9e1efb806e27`)

S’appuie sur · [C-551](#c-551)@1

## C-557

Valeurs exactes des sept témoins : 3d hors caractéristique 2, 2d sur 𝔽₂ (fait fini, niveau 3).

Équations de décomposition en deux termes f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, variables libres sans axiome booléen ; certificat du Nullstellensatz Σ g_J f_J = 1, degré max deg(g_J f_J) ; T tenseur d'ordre d ≥ 2 sur un corps F, de format quelconque, de rang > 2 sur F̄.

42 valeurs, chacune avec un certificat développé en arithmétique exacte et un témoin dual vérifié sur tous les monômes (expérience) ; concordance avec A, B et C ; certificats de base en Lean.

Version 1 · direction-cyc96 · `depot:CYC-0096/demonstration` · [CYC-0096-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · `depot:CYC-0096/critique` · `depot:CYC-0096/experience` · `depot:CYC-0096/formalisation` · `depot:CYC-0096/audit`

Relecture de C-557@1 · interne (déclarée) · auditeur-cyc96 · Validé comme conséquence du théorème C-551 et des rangs du § 9.1 ; l'auditeur a rejoué les certificats de I₃ et W et le témoin T/2, les autres cases reposant sur l'expérience, le rédacteur et Lean.

Preuve relue `f6a28fd1d80e823e8de1dba935713a426b526514b02cb4a2541a90a2c15220a0` · Compte rendu `depot:CYC-0096/audit` (`21d6cea620611ab36ddd84ab913dac2f71b9573e8e63805ba36e9e1efb806e27`)

S’appuie sur · [C-551](#c-551)@1

## C-558

Réfuté : l'extension de « 3d » à 𝔽₂ ; sur 𝔽₂ le degré vaut 2d pour tout tenseur de rang > 2.

Équations de décomposition en deux termes f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, variables libres sans axiome booléen ; certificat du Nullstellensatz Σ g_J f_J = 1, degré max deg(g_J f_J) ; T tenseur d'ordre d ≥ 2 sur un corps F, de format quelconque, de rang > 2 sur F̄.

Contre-exemple W sur 𝔽₂ : certificat de degré 6 (13 termes), vérifié par la direction, l'expérimentateur, l'audit et Lean ; minorant 6 par la graduation. Aussi I₃ : 4 ≠ 6. Faux pour tout T de rang > 2 (C-551).

Version 1 · direction-cyc96 · `depot:CYC-0096/demonstration` · [CYC-0096-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · `depot:CYC-0096/critique` · `depot:CYC-0096/experience` · `depot:CYC-0096/formalisation` · `depot:CYC-0096/audit`

Relecture de C-558@1 · interne (déclarée) · auditeur-cyc96 · Réfutation confirmée : le certificat de W de degré 6 sur 𝔽₂ a été développé exactement par l'auditeur et vérifié par Lean, avec le minorant 2d du corollaire 1.4, et l'énoncé réfuté est l'extension posée par l'énoncé figé, non le théorème de Xie.

Preuve relue `f6a28fd1d80e823e8de1dba935713a426b526514b02cb4a2541a90a2c15220a0` · Compte rendu `depot:CYC-0096/audit` (`21d6cea620611ab36ddd84ab913dac2f71b9573e8e63805ba36e9e1efb806e27`)

S’appuie sur · [C-551](#c-551)@1 · [C-555](#c-555)@1

## C-559

Conjecture : à r ≥ 3 termes, le degré chute sous d(r + 1) si et seulement si 0 < car F ≤ r.

Équations de décomposition en deux termes f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, variables libres sans axiome booléen ; certificat du Nullstellensatz Σ g_J f_J = 1, degré max deg(g_J f_J) ; T tenseur d'ordre d ≥ 2 sur un corps F, de format quelconque, de rang > 2 sur F̄.

Données conformes : I₄ (r = 3) vaut 6 sur 𝔽₂ et 𝔽₃, 8 sur ℚ, 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ ; un tenseur 2 × 2 × 4 (r = 3) vaut 9 sur 𝔽₂ et 𝔽₃, 12 ailleurs ; I₅ (r = 4) vaut 8 sur 𝔽₂, 6 sur 𝔽₃, 10 sur 𝔽₅ et 𝔽₇. Non rejouées par l'audit. La frontière coïncide avec l'inversibilité de r! dans la forme A.1 de Xie.

Version 1 · direction-cyc96 · `depot:CYC-0096/experience` · [CYC-0096-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · `depot:CYC-0096/audit`

## C-560

Une évaluation du prolongement masqué distingue au plus ν(S) ≤ β(S) ≤ ⌊log₂|S|⌋ indices ; 1 dans une chaîne, K pour K applications additives séparantes.

S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

v2 §§ 0, 1.1 à 1.6 ; audit §§ 2.2, 4 (i) ; Lean irredondance, admissible_irredondante, borne_cardinal (noyau abstrait) ; depot:CYC-0097/source-lean. La largeur et 2^β ≤ |S| sont dans Ditor 1984 (non lu) ; l'étape propre (irrédondance des indices distingués) n'est pas retrouvée. Texte validé par l'audit : version 2 (SHA-256 a940d057…1cfa) avec les errata E1 et E2. Antériorité non établie (aucun PDF ouvert) : statut candidat.

Version 1 · direction-cyc97 · `depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

Relecture de C-560@1 · interne (déclarée) · auditeur-cyc97 · Preuves v2 §§ 0 et 1.1 à 1.6 refaites (erratum E2 : famille vide, sans effet sur l'énoncé) ; ν, β et max|D| rejoués exhaustivement sur les six témoins pour n ≤ 2. Limite : antériorité non établie ; le résumé « 1 dans une chaîne, K pour K… » se lit comme des majorants (au plus).

Preuve relue `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` · Compte rendu `depot:CYC-0097/audit` (`783143f59a06c9377242f0b2732a80b834396cb8e1e9df0127221a83657f74db`)

Ce qui repose dessus · [C-561](#c-561) · [C-562](#c-562)

## C-561

ν n'est pas toujours atteint : 𝒫(ℤ₄) a ν = 3 et au plus 2 indices distingués pour tout n ; Λ et 𝒫(ℤ₃) ont ν < β.

S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

v2 § 1.7, 1.6 ; preuve pour tout n, appuyée sur un fait fini exhaustif (2 triplets admissibles sur 560, aucun quadruplet sur 1 820) retrouvé par C, l'expérience, le contradicteur et l'audit ; n = 3 exhaustif (16 777 216 points) par l'expérience, le contradicteur et l'audit (sortie_pz4.txt). Dépend de C-560. Texte validé par l'audit : version 2 (SHA-256 a940d057…1cfa) avec les errata E1 et E2. Antériorité non établie (aucun PDF ouvert) : statut candidat.

Version 1 · direction-cyc97 · `depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

Relecture de C-561@1 · interne (déclarée) · auditeur-cyc97 · Preuve 1.7 refaite pas à pas ; fait fini rejoué par mon code (2 triplets admissibles sur 560, aucun quadruplet) et n = 3 exhaustif en C (16 777 216 points, max 2) ; ν et β de Λ et 𝒫(ℤ₃) rejoués. Limite : la preuve pour tout n repose sur cette énumération finie ; antériorité non établie.

Preuve relue `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` · Compte rendu `depot:CYC-0097/audit` (`783143f59a06c9377242f0b2732a80b834396cb8e1e9df0127221a83657f74db`)

S’appuie sur · [C-560](#c-560)@1

Ce qui repose dessus · [C-562](#c-562)

## C-562

Réfuté : « le maximum du nombre d'indices distingués vaut toujours ν(S) » ; 𝒫(ℤ₄) donne 2 pour ν = 3.

S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

Témoin : 𝒫(ℤ₄), ν = 3 et sup = 2 (C-561). Ce qui reste : égalité si ν ≤ 2 et dans les treillis distributifs ; égalité observée dans 𝒫(ℤ₆) (n ≤ 3). Réexamen : une caractérisation des S où ν est atteint. Dépend de C-561.

Version 1 · direction-cyc97 · `depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

Relecture de C-562@1 · interne (déclarée) · auditeur-cyc97 · Énoncé réfuté conforme à l'audit : témoin 𝒫(ℤ₄) (ν = 3, sup = 2) vérifié par preuve et par calcul ; la fiche d'échec (cause contre-exemple, reste, réexamen) est exacte. Limite : l'égalité dans 𝒫(ℤ₆) n'est observée que pour n ≤ 3.

Preuve relue `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` · Compte rendu `depot:CYC-0097/audit` (`783143f59a06c9377242f0b2732a80b834396cb8e1e9df0127221a83657f74db`)

S’appuie sur · [C-561](#c-561)@1

## C-563

f̂(z) ne dépend de f que sur D(z) et coûte exactement |D(z)| requêtes ; D(z) se trouve sans requête par les préfixes ; critère exact de détermination.

S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

v2 § 2 ; audit § 2.3 ; Lean localisation, localisation_objets, prefixe_vivant_iff (formes abstraites) ; expérience E3. Texte validé par l'audit : version 2 (SHA-256 a940d057…1cfa) avec les errata E1 et E2. Antériorité non établie (aucun PDF ouvert) : statut candidat.

Version 1 · direction-cyc97 · `depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

Relecture de C-563@1 · interne (déclarée) · auditeur-cyc97 · Preuves v2 § 2.1, 2.2, 2.4 et 2.5 refaites, y compris le contre-exemple Π₃ et les applications additives φ_j ; formes abstraites contrôlées par la recompilation Lean. Limite : coût optimal des tests ouvert ; antériorité non établie.

Preuve relue `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` · Compte rendu `depot:CYC-0097/audit` (`783143f59a06c9377242f0b2732a80b834396cb8e1e9df0127221a83657f74db`)

Ce qui repose dessus · [C-567](#c-567)

## C-564

Erreur optimale de décision à q évaluations : (1 − κ_q)/(2 − κ_q), soit (N − C_q)/(2N − C_q) sous la symétrie des rails.

S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

v2 § 3 ; audit § 4 (iii), (iv) ; expérience E5, E6 ; critique (400 familles). Vaut pour tout prolongement avec son propre D(z) (v2 § 7.0). Antériorité : la réduction κ_q = C_q/N sous transitivité est un corollaire de Scheinerman et Ullman 1997, prop. 1.3.4 (connue par citation, non lue). Texte validé par l'audit : version 2 (SHA-256 a940d057…1cfa) avec les errata E1 et E2. Antériorité non établie (aucun PDF ouvert) : statut candidat.

Version 1 · direction-cyc97 · `depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

Relecture de C-564@1 · interne (déclarée) · auditeur-cyc97 · Preuves v2 § 3 refaites ; 36 valeurs de décision et Fano contre triples (7/17, 4/13, 2/7, κ par programme linéaire exact) rejoués par mon jeu exact sur tous les arbres adaptatifs. Limite : calculs pour n ≤ 3 ; antériorité non établie (cas transitif connu par citation).

Preuve relue `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` · Compte rendu `depot:CYC-0097/audit` (`783143f59a06c9377242f0b2732a80b834396cb8e1e9df0127221a83657f74db`)

Ce qui repose dessus · [C-565](#c-565) · [C-566](#c-566) · [C-569](#c-569)

## C-565

Restitution : minoration L_q pour tout 𝒵, valeur exacte L_q sous symétrie, (N − C_q)/(N + 1) si la réponse désigne le témoin ; l'adaptativité peut aider.

S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

v2 § 4 ; audit §§ 2.5, 4 (iii), (vi), exemple 4.7 ; expérience E7. Dépend de C-564. Texte validé par l'audit : version 2 (SHA-256 a940d057…1cfa) avec les errata E1 et E2. Antériorité non établie (aucun PDF ouvert) : statut candidat.

Version 1 · direction-cyc97 · `depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

Relecture de C-565@1 · interne (déclarée) · auditeur-cyc97 · Preuves v2 § 4 refaites ; 36 valeurs de restitution, témoins O3 (1/2, 3/4) et exemple Π₃ (1/5 contre 2/5) rejoués par jeu exact. Limite : énoncé à lire avec le cadre de C-564 (« même cadre ») ; valeur sans symétrie ouverte ; antériorité non établie.

Preuve relue `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` · Compte rendu `depot:CYC-0097/audit` (`783143f59a06c9377242f0b2732a80b834396cb8e1e9df0127221a83657f74db`)

S’appuie sur · [C-564](#c-564)@1

Ce qui repose dessus · [C-569](#c-569)

## C-566

Version interactive en boîte noire : les couples réalisables sont s ≥ c(1 − κ_q) ; le prouveur n'apporte rien.

S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

v2 § 5 ; audit § 2.6. Dépend de C-564 (définition de κ_q). Ne vaut pas pour un vérificateur qui lit le circuit. Antériorité : la nécessité reprend l'argument de Fortnow et Sipser 1988. Texte validé par l'audit : version 2 (SHA-256 a940d057…1cfa) avec les errata E1 et E2. Antériorité non établie (aucun PDF ouvert) : statut candidat.

Version 1 · direction-cyc97 · `depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

Relecture de C-566@1 · interne (déclarée) · auditeur-cyc97 · Preuves v2 § 5.2 et 5.3 refaites (couplage à aléa fixé, suffisance sans prouveur). Limite : boîte noire seulement ; non rejoué par calcul ; antériorité non établie (argument de Fortnow et Sipser).

Preuve relue `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` · Compte rendu `depot:CYC-0097/audit` (`783143f59a06c9377242f0b2732a80b834396cb8e1e9df0127221a83657f74db`)

S’appuie sur · [C-564](#c-564)@1

## C-567

3-SAT : G_F = f̂ pour l'indicatrice des solutions ; G_F = H si et seulement si F est insatisfaisable ; extraction en v tests ou r évaluations.

S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

v2 § 6 avec l'erratum E1 ; audit §§ 2.7, 3, 4 (v) ; expérience E8. Dépend de C-563 (localisation pour le certificat). Antériorité : la difficulté coNP de l'équivalence avec codage à deux rails est publiée (Bloniarz, Hunt et Rosenkrantz 1984), pas le masque ni l'extraction. Texte validé par l'audit : version 2 (SHA-256 a940d057…1cfa) avec les errata E1 et E2. Antériorité non établie (aucun PDF ouvert) : statut candidat.

Version 1 · direction-cyc97 · `depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

Relecture de C-567@1 · interne (déclarée) · auditeur-cyc97 · Preuves v2 § 6 refaites avec l'erratum E1 (identité sans absorption, vérifiée dans 38 tables non absorbantes) ; comptes de portes recomptés ; cinq cas dégénérés et extractions (v tests, r évaluations) rejoués. Limite : extraction contrôlée sur petites formules ; antériorité non établie (BHR 1984 pour l'équivalence).

Preuve relue `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` · Compte rendu `depot:CYC-0097/audit` (`783143f59a06c9377242f0b2732a80b834396cb8e1e9df0127221a83657f74db`)

S’appuie sur · [C-563](#c-563)@1

## C-568

Réfuté : « les circuits factorisés de P_F et Q_F et l'extraction en O(r) valent sans commutativité » ; faux dans les matrices booléennes 2 × 2.

S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

Témoin : matrices booléennes 2 × 2, F = (x₁ ∨ x₂)(¬x₁) : le circuit factorisé de P_F diffère de sa somme en 1 350 points sur 3 000 (audit § 4 vi ; aussi l'exploration B et le contradicteur). Ce qui reste : identité, certificat et extraction en boîte noire en r évaluations, sans commutativité. Réexamen : un circuit polynomial non commutatif de P_F et Q_F.

Version 1 · direction-cyc97 · `depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

Relecture de C-568@1 · interne (déclarée) · auditeur-cyc97 · Énoncé réfuté conforme : témoin rejoué par mon code (matrices booléennes 2 × 2, 1 350 écarts sur 3 000) ; fiche d'échec exacte. Limite : seule la conjonction est réfutée ; l'existence d'une extraction en O(r) sans commutativité par d'autres circuits reste ouverte.

Preuve relue `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` · Compte rendu `depot:CYC-0097/audit` (`783143f59a06c9377242f0b2732a80b834396cb8e1e9df0127221a83657f74db`)

## C-569

Réfuté : « sous la symétrie des rails, la restitution vaut (N − C_q)/(N + 1) » ; Π₃ donne 3/5 contre 2/5.

S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

Témoin : Π₃, 𝒵 = S²ⁿ, n = 2, q = 1 : valeur exacte 3/5, contre 2/5 ; n = 1, q = 1 : 1/3 contre 0 (audit § 4 iii ; expérience E7). Ce qui reste : minoration pour tout 𝒵 ; égalité sous injectivité. Réexamen : aucun, la valeur exacte est C-565. Dépend de C-565.

Version 1 · direction-cyc97 · `depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

Relecture de C-569@1 · interne (déclarée) · auditeur-cyc97 · Énoncé réfuté conforme : témoin Π₃ rejoué par jeu exact (3/5 contre 2/5 ; 1/3 contre 0) ; fiche d'échec exacte (la valeur (N − C_q)/(N + 1) vaut sous symétrie et injectivité). Limite : aucune.

Preuve relue `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` · Compte rendu `depot:CYC-0097/audit` (`783143f59a06c9377242f0b2732a80b834396cb8e1e9df0127221a83657f74db`)

S’appuie sur · [C-565](#c-565)@1

## C-570

Frontière haute : D = 2(n + 1) sur ℚ et sur 𝔽_p pour p > n ; D_p(n) ≥ 2p et monotonie (niveau 3).

Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

Th. 1.1, 1.2, lemme 0.3 et cor. 1.4 de la v2, relus par le contradicteur et l'audit sans objection ; trois minorants indépendants (A, B, C). Le sens « seulement si » du témoin est prouvé pour les témoins diagonaux symétriques. Lean : D_ℚ(2) ≥ 6 sous forme entière, passage de ℚ à ℤ admis. Texte validé : v2 (SHA-256 9e7c9d61…e1e3) avec la réponse (78ed45f0…afd3) et les errata E1, E2 de l'audit. Niveau 3.

Version 1 · direction-cyc98 · `depot:CYC-0098/demonstration` · [CYC-0098-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) · [CYC-0098-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-reponse.md) · `depot:CYC-0098/critique` · `depot:CYC-0098/experience` · `depot:CYC-0098/formalisation` · `depot:CYC-0098/audit`

Relecture de C-570@1 · interne (déclarée) · auditeur-cyc98 · Établi : th. 1.1, 1.2, lemme 0.3 et cor. 1.4 de la v2 relus sans erreur, témoins et certificats rejoués ; réserves : aux trous n + 1 = m·p^T, l'absence de témoin au degré 2n n'est prouvée que pour les témoins diagonaux symétriques, et le minorant sur ℚ passe par un témoin entier (n!·L).

Preuve relue `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3` · Compte rendu `depot:CYC-0098/audit` (`2a5ebb6f33453bd4f4ce7c6f750a294249c1a9bce3dfbee349bbfc078405433f`)

Kunisky 2026, proposition 4.1, et Xie 2026, lemme A.1 (déduction complète, d'après le dossier de littérature du cycle)

Ce qui repose dessus · [C-574](#c-574) · [C-575](#c-575) · [C-576](#c-576) · [C-577](#c-577) · [C-578](#c-578) · [C-579](#c-579)

## C-571

Chute du degré pour p ≤ n hors des n + 1 = m·p^T : D_p(n) ≤ 2·(tête de n + 1 en base p) (niveau 3).

Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

Th. 2.2 et cor. 2.5 de la v2 (polarisation de e_K(XY), lemme des discriminants mixtes, Lucas sur C(N − s, c)) ; relu en entier par l'audit ; cas limites (2,6), (3,7), (3,16), (2,14) refaits par le contradicteur ; certificats régénérés par l'expérimentateur et l'audit, identiques à ceux de A ; cœur arithmétique en Lean pour p ≤ 7 et N ≤ 127. Non retrouvé dans la littérature (voisin : Beame et Riis 1998, vu en extrait). Découverte non indépendante : le dossier de littérature lu par A reprenait la piste « Lucas, valuation de n!, ou n + 1 modulo p ». Texte validé : v2 (SHA-256 9e7c9d61…e1e3) avec la réponse (78ed45f0…afd3) et les errata E1, E2 de l'audit. Niveau 3.

Version 1 · direction-cyc98 · `depot:CYC-0098/demonstration` · [CYC-0098-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) · [CYC-0098-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-reponse.md) · `depot:CYC-0098/critique` · `depot:CYC-0098/experience` · `depot:CYC-0098/formalisation` · `depot:CYC-0098/audit`

Relecture de C-571@1 · interne (déclarée) · auditeur-cyc98 · Établi : th. 2.2 et cor. 2.5 relus en entier, certificats de A régénérés identiques et vérifiés par trois vérificateurs ; réserves : pour un autre N ≥ n + 1, la borne est 2·tête_p(N) ; découverte non indépendante des notes de la direction ; une seule famille de modèles, relecture humaine ou d'une autre famille recommandée.

Preuve relue `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3` · Compte rendu `depot:CYC-0098/audit` (`2a5ebb6f33453bd4f4ce7c6f750a294249c1a9bce3dfbee349bbfc078405433f`)

Ce qui repose dessus · [C-574](#c-574) · [C-575](#c-575) · [C-576](#c-576) · [C-577](#c-577) · [C-578](#c-578) · [C-579](#c-579)

## C-572

Seconde preuve de chute pour p | n par Cayley–Hamilton sur YX, jamais meilleure que C-571 (niveau 3).

Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

Th. 2.3 de la v2, trouvé indépendamment par B et C ; identité prouvée en Lean pour n = 2 et 3 sur ℤ ; certificats de B vérifiés en Lean sur 𝔽₂ (n = 2) et 𝔽₃ (n = 3). Ingrédients classiques, identité non retrouvée. Texte validé : v2 (SHA-256 9e7c9d61…e1e3) avec la réponse (78ed45f0…afd3) et les errata E1, E2 de l'audit. Niveau 3.

Version 1 · direction-cyc98 · `depot:CYC-0098/demonstration` · [CYC-0098-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) · [CYC-0098-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-reponse.md) · `depot:CYC-0098/critique` · `depot:CYC-0098/experience` · `depot:CYC-0098/formalisation` · `depot:CYC-0098/audit`

Relecture de C-572@1 · interne (déclarée) · auditeur-cyc98 · Établi : th. 2.3 relu (somme alternée refaite) ; l'élément est dans l'idéal au degré 2n pour tout n sur ℤ, et p | n en tire 1, donc D_p(n) ≤ 2n ; jamais meilleur que C-571 (rem. 2.4) ; Lean : n = 2 et 3 seulement.

Preuve relue `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3` · Compte rendu `depot:CYC-0098/audit` (`2a5ebb6f33453bd4f4ce7c6f750a294249c1a9bce3dfbee349bbfc078405433f`)

Ce qui repose dessus · [C-575](#c-575) · [C-576](#c-576) · [C-577](#c-577) · [C-578](#c-578) · [C-579](#c-579)

## C-573

Réduction homogène D = 2e et minorant par blocs égal à la plus grande part de Jordan d'un produit tensoriel modulaire (niveau 3).

Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

Prop. 0.2, lemme 3.1 et th. 3.2 de la v2, idée de l'explorateur C non retrouvée après la seconde recherche (principe homogène : Sombra 1996, § 4 ; formule : Glasby 2016, lemme 9 (c), sans le morphisme). Coïncidence avec la part de Jordan contrôlée sur 1 600 cas. Le minorant exige le même nombre N de lignes dans les trois anneaux. Texte validé : v2 (SHA-256 9e7c9d61…e1e3) avec la réponse (78ed45f0…afd3) et les errata E1, E2 de l'audit. Niveau 3.

Version 1 · direction-cyc98 · `depot:CYC-0098/demonstration` · [CYC-0098-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) · [CYC-0098-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-reponse.md) · `depot:CYC-0098/critique` · `depot:CYC-0098/experience` · `depot:CYC-0098/formalisation` · `depot:CYC-0098/audit` · `depot:CYC-0098/recherche-c`

Relecture de C-573@1 · interne (déclarée) · auditeur-cyc98 · Établi : prop. 0.2, lemme 3.1 et th. 3.2 relus sans erreur ; réserves : le minorant exige le même N dans les trois anneaux, et l'identification de N_p à la plus grande part de Jordan est citée (Glasby 2016), contrôlée par calcul et non démontrée dans la v2.

Preuve relue `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3` · Compte rendu `depot:CYC-0098/audit` (`2a5ebb6f33453bd4f4ce7c6f750a294249c1a9bce3dfbee349bbfc078405433f`)

Ce qui repose dessus · [C-574](#c-574) · [C-577](#c-577)

## C-574

Encadrement explicite de D_p(n) à p fixé et nouvelles valeurs exactes pour p = 3, assistées par ordinateur (niveau 3).

Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

Th. 3.3 et cor. 3.4 de la v2 ; le terme 2⌈(n + 2)/4⌉ vient de Galesi 2023, th. 3.5 (cité, non relu par l'audit) ; les bases b₃ reposent sur 36 formes calculées (6 ≤ N ≤ 41), vérifiées par trois programmes dont celui de l'audit, et non sur la conjecture C3. Texte validé : v2 (SHA-256 9e7c9d61…e1e3) avec la réponse (78ed45f0…afd3) et les errata E1, E2 de l'audit. Niveau 3.

Version 1 · direction-cyc98 · `depot:CYC-0098/demonstration` · [CYC-0098-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) · [CYC-0098-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-reponse.md) · `depot:CYC-0098/critique` · `depot:CYC-0098/experience` · `depot:CYC-0098/formalisation` · `depot:CYC-0098/audit`

Relecture de C-574@1 · interne (déclarée) · auditeur-cyc98 · Établi : th. 3.3 et cor. 3.4 relus, encadrements du § 3.6 recalculés à l'identique ; réserves : le terme 2⌈(n + 2)/4⌉ est cité (Galesi 2023, non relu), les valeurs p = 3 sont assistées par ordinateur (36 formes, N ≤ 41, revérifiées par l'audit), et D₂(n) ≥ 10 repose sur le témoin calculé de D₂(7).

Preuve relue `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3` · Compte rendu `depot:CYC-0098/audit` (`2a5ebb6f33453bd4f4ce7c6f750a294249c1a9bce3dfbee349bbfc078405433f`)

S’appuie sur · [C-570](#c-570)@1 · [C-571](#c-571)@1 · [C-573](#c-573)@1

Ce qui repose dessus · [C-577](#c-577)

## C-575

Table exacte n ≤ 6 sur 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇ et ℚ, et D₂(7) = 10 (faits finis, niveau 3).

Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

Chaque case : certificat développé en arithmétique exacte et témoin dual contrôlé (support ou brut) ; 116 contrôles conformes par le vérificateur indépendant de l'expérimentateur, rejoués par l'audit. D₃(6) = 10 : certificat de 5 053 482 termes vérifié sans le groupe. D₂(7) = 10 : certificat de 5 588 143 termes (réduction par un groupe d'ordre 441, vérifié sans lui), revérifié par le contradicteur. Erratum E1 : les minorants de D₂(3..6), D₃(5) et D₃(6) sont calculés, pas déduits d'un théorème. Texte validé : v2 (SHA-256 9e7c9d61…e1e3) avec la réponse (78ed45f0…afd3) et les errata E1, E2 de l'audit. Niveau 3.

Version 1 · direction-cyc98 · `depot:CYC-0098/demonstration` · [CYC-0098-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) · [CYC-0098-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-reponse.md) · `depot:CYC-0098/critique` · `depot:CYC-0098/experience` · `depot:CYC-0098/formalisation` · `depot:CYC-0098/audit`

Relecture de C-575@1 · interne (déclarée) · auditeur-cyc98 · Établi (faits finis, contrôle exhaustif) : rejeu court 116/116 conforme, D₃(5), D₅(5) et D₂(7) = 10 rejoués (deux vérificateurs, empreinte b73f7b0a…) ; erratum E1 : les minorants de D₂(3..6), D₃(5) et D₃(6) sont calculés, pas déduits d'un théorème.

Preuve relue `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3` · Compte rendu `depot:CYC-0098/audit` (`2a5ebb6f33453bd4f4ce7c6f750a294249c1a9bce3dfbee349bbfc078405433f`)

S’appuie sur · [C-570](#c-570)@1 · [C-571](#c-571)@1 · [C-572](#c-572)@1

Ce qui repose dessus · [C-576](#c-576) · [C-577](#c-577) · [C-578](#c-578) · [C-579](#c-579)

## C-576

Conjecture : la chute vaut aussi aux n + 1 = m·p^T ; vérifiée en (2, 3), (3, 5), (2, 7) ; plus petit cas ouvert (3, 8).

Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

Seul trou de la frontière ; props. 5.1 à 5.3 de la v2 et cinq pistes qui cassent à des endroits nommés ; trois énoncés suffisants. Avec C-570 et C-571, C1 donne : D_p(n) < 2(n + 1) si et seulement si 0 < p ≤ n, soit C-559 pour d = 2. Texte validé : v2 (SHA-256 9e7c9d61…e1e3) avec la réponse (78ed45f0…afd3) et les errata E1, E2 de l'audit. Niveau 3.

Version 1 · direction-cyc98 · `depot:CYC-0098/demonstration` · [CYC-0098-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) · [CYC-0098-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-reponse.md) · `depot:CYC-0098/critique` · `depot:CYC-0098/experience` · `depot:CYC-0098/formalisation` · `depot:CYC-0098/audit`

Relecture de C-576@1 · interne (déclarée) · auditeur-cyc98 · Conjecture : aucune preuve, chute calculée aux seuls trous (2, 3), (3, 5) et (2, 7) ; les trois énoncés suffisants du § 5.3 entraînent bien C1, et le plus petit trou ouvert est (3, 8) avec D₃(8) ∈ [12, 18].

Preuve relue `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3` · Compte rendu `depot:CYC-0098/audit` (`2a5ebb6f33453bd4f4ce7c6f750a294249c1a9bce3dfbee349bbfc078405433f`)

S’appuie sur · [C-575](#c-575)@1

## C-577

Loi conjecturée en base p pour le degré à p fixé ; D_p(n) de l'ordre de n.

Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

Proposée par l'explorateur C ; reproduit les 20 cases 𝔽_p de la table et D₂(7) = 10, qu'elle prédisait ; compatible avec toutes les bornes démontrées jusqu'à n = 100 (expérimentateur) ; non retrouvée dans la littérature.

Version 1 · direction-cyc98 · `depot:CYC-0098/exploration-c` · `depot:CYC-0098/experience` · [CYC-0098-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) · `depot:CYC-0098/audit`

Relecture de C-577@1 · interne (déclarée) · auditeur-cyc98 · Conjecture : reproduit toutes les valeurs exactes connues (table, D₂(7), D₃(7), D₃(12..16)) et reste dans les bornes démontrées recalculées par l'audit pour p = 3 et 5, n ≤ 20 ; aucune preuve, et pour p = 5 aucune base ne dépasse 2p.

Preuve relue `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3` · Compte rendu `depot:CYC-0098/audit` (`2a5ebb6f33453bd4f4ce7c6f750a294249c1a9bce3dfbee349bbfc078405433f`)

S’appuie sur · [C-574](#c-574)@1 · [C-575](#c-575)@1

## C-578

Réfuté au bord : la conjecture C2 énoncée pour n ≥ 1 ; remplacée par C-579 (n ≥ 2).

Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

Relevé par l'auditeur du cycle 98 avant sa relecture : avec D(0) = 0, D(1) = 4 > D(0) + 2. Le contenu de la conjecture pour n ≥ 2 est conservé dans C-579.

Version 2 · direction-cyc98 · `depot:CYC-0098/audit`

S’appuie sur · [C-575](#c-575)@1

## C-579

Conjecture : à partir de n = 2, le degré monte d'au plus 2 quand n croît de 1 ; elle entraîne C1.

Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

Remplace C-578, dont le bord n = 1 était faux. Proposée par l'explorateur A ; vraie sur toutes les valeurs connues ; la loi F la vérifie jusqu'à n = 199 ; la v2 (§ 5.3) montre qu'elle entraîne C-576.

Version 1 · direction-cyc98 · `depot:CYC-0098/exploration-a` · [CYC-0098-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) · `depot:CYC-0098/audit`

Relecture de C-579@1 · interne (déclarée) · auditeur-cyc98 · Conjecture : vraie sur toutes les valeurs exactes connues (table n ≤ 6, D₂(7) = 10, D₃(7) = 12, D₃(12) = 18 avec D₃(11) ≥ 16) ; l'implication C2 ⇒ C1 du § 5.3 de la v2 est relue et juste (N − 1 n'est jamais de la forme m·p^T quand N l'est et N ≥ p + 1) ; aucune preuve, le morphisme de Schur ne donne que γ^e·s^e = 0.

Preuve relue `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3` · Compte rendu `depot:CYC-0098/audit` (`2a5ebb6f33453bd4f4ce7c6f750a294249c1a9bce3dfbee349bbfc078405433f`)

S’appuie sur · [C-575](#c-575)@1

## C-580

ET et OU binaires, partage libre, un choix par minimal. Marquage intégral ou par chemins opposés dans l’union syntaxique. Un même ensemble d’au plus t coordonnées pour toutes les occurrences marquées d’une trace.

Une couleur admet une prescription commune. Un conflit restauré bifurquerait à un ET et serait marqué. Un exemplaire du DAG suffit par couleur.

Version 1 · Astra3 · `depot:CYC-0099/demonstration` · `depot:CYC-0099/critique` · [CYC-0099-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0099-reponse.md) · `depot:CYC-0099/experience` · `depot:CYC-0099/formalisation` · `depot:CYC-0099/audit`

Relecture de C-580@1 · interne (déclarée) · Audit99 · Simulation validée par la bifurcation ET, χ mesure la compatibilité des prescriptions.

Preuve relue `497aed1447f5718128686d729708a5ae0a335cb7737c33697dcbf39a3add35c8` · Compte rendu `depot:CYC-0099/audit` (`86b741fcad06c5968601b0198950c4c16ca041537e0f13e795a2d8d8e147ba7c`)

CYC-0099, preuve, critique et réponse de l’auteur, contrôlées par l’audit interne.

Ce qui repose dessus · [C-584](#c-584)

## C-581

n variables binaires, toutes les permissions indépendantes, parité ternaire pour G et motifs ternaires pour F₃. Bornes asymptotiques de taille, sans transfert des traces.

Dualité de Göös 2019, théorème 1, avec fusion des permutations et quatre auxiliaires pour les unaires. Identification par parité puis élimination binaire payante pour G.

Version 1 · Astra3 · `depot:CYC-0099/demonstration` · `depot:CYC-0099/critique` · [CYC-0099-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0099-reponse.md) · `depot:CYC-0099/experience` · `depot:CYC-0099/formalisation` · `depot:CYC-0099/audit`

Relecture de C-581@1 · interne (déclarée) · Audit99 · Théorème 1 vérifié, passage aux supports distincts et sens du transfert confirmés.

Preuve relue `497aed1447f5718128686d729708a5ae0a335cb7737c33697dcbf39a3add35c8` · Compte rendu `depot:CYC-0099/audit` (`86b741fcad06c5968601b0198950c4c16ca041537e0f13e795a2d8d8e147ba7c`)

Göös 2019, ITCS, théorème 1, et réduction de CYC-0099 §2.

Ce qui repose dessus · [C-582](#c-582) · [C-584](#c-584)

## C-582

Chacune des deux extensions est testée séparément sur G. Les choix portent sur les OUI minimaux. Le contexte extérieur est exclu des échanges entre fils.

Sur G, t=3 par lecture et t=0 à la coupe choisie permettraient chacun une taille monotone polynomiale.

Version 1 · Astra3 · `depot:CYC-0099/demonstration` · `depot:CYC-0099/critique` · [CYC-0099-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0099-reponse.md) · `depot:CYC-0099/experience` · `depot:CYC-0099/formalisation` · `depot:CYC-0099/audit`

Relecture de C-582@1 · interne (déclarée) · Audit99 · Deux réfutations en taille sur G, contexte extérieur exclu du test entre fils.

Preuve relue `497aed1447f5718128686d729708a5ae0a335cb7737c33697dcbf39a3add35c8` · Compte rendu `depot:CYC-0099/audit` (`86b741fcad06c5968601b0198950c4c16ca041537e0f13e795a2d8d8e147ba7c`)

CYC-0099, preuve, critique et réponse de l’auteur, contrôlées par l’audit interne.

S’appuie sur · [C-581](#c-581)@1

## C-583

n ≥ 4, clauses binaires sur paires distinctes, DAG signé exact et coût binaire de CYC-0099.

Élimination des variables et comptage des paires résolues dans la critique, comparés au coût de connexion des entrées utiles.

Version 1 · Astra3 · `depot:CYC-0099/demonstration` · `depot:CYC-0099/critique` · [CYC-0099-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0099-reponse.md) · `depot:CYC-0099/experience` · `depot:CYC-0099/formalisation` · `depot:CYC-0099/audit`

Relecture de C-583@1 · interne (déclarée) · Audit99 · Correction binaire confirmée pour tout t au moins égal à un.

Preuve relue `5f1d134e4694ddea55af68c15ffbceb954ae2de84d78d93ff239c189b99dd339` · Compte rendu `depot:CYC-0099/audit` (`86b741fcad06c5968601b0198950c4c16ca041537e0f13e795a2d8d8e147ba7c`)

CYC-0099, preuve, critique et réponse de l’auteur, contrôlées par l’audit interne.

## C-584

Marquage intégral ou syntaxique. Énoncé conditionnel sur les longueurs où existent de tels circuits. Pour t=0, le membre gauche est pris nul.

Combiner la simulation avec le minorant transféré et binom(n,t) ≤ (en/t)^t. Absorber le polynôme en diminuant l’exposant positif.

Version 1 · Astra3 · `depot:CYC-0099/demonstration` · `depot:CYC-0099/critique` · [CYC-0099-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0099-reponse.md) · `depot:CYC-0099/experience` · `depot:CYC-0099/formalisation` · `depot:CYC-0099/audit`

Relecture de C-584@1 · interne (déclarée) · Audit99 · Corollaire asymptotique confirmé pour χ et t, y compris pour un reconnaisseur des minimaux.

Preuve relue `5f1d134e4694ddea55af68c15ffbceb954ae2de84d78d93ff239c189b99dd339` · Compte rendu `depot:CYC-0099/audit` (`86b741fcad06c5968601b0198950c4c16ca041537e0f13e795a2d8d8e147ba7c`)

CYC-0099, preuve, critique et réponse de l’auteur, contrôlées par l’audit interne.

S’appuie sur · [C-580](#c-580)@1 · [C-581](#c-581)@1

## C-585

DAG binaires, sortie monotone, ordre topologique fixé, t≤⌈log₂ b⌉. Regroupement contigu et non uniforme. Les indices ne sont pas fournis par un algorithme polynomial.

Gel par mot, seuils et sélection à un NON par étage, puis argument d’intervalles. Audit interne de niveau 3.

Version 1 · Astra2 · `depot:CYC-0100/demonstration` · [CYC-0100-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0100-reponse.md) · `depot:CYC-0100/critique` · `depot:CYC-0100/audit` · `depot:CYC-0100/experience` · [verifier.py](../../laboratoire/07_EXPERIMENTS/CYC-0100/verifier.py) · [contre_epreuve.py](../../laboratoire/07_EXPERIMENTS/CYC-0100/contre_epreuve.py) · `depot:CYC-0100/litterature`

Relecture de C-585@1 · interne (déclarée) · Audit100 · Avis favorable au niveau 3 pour la preuve complétée par la réponse 4b02f3e6cd26a5cb52bbecfab6682ab022f00c6c859f28858ab562a8b7b4c848. Variante entière pour P.

Preuve relue `00179ab3f9e69b3c9c8771ca1795c080cc4e03a1f6ccf033c80222df829970e9` · Compte rendu `depot:CYC-0100/audit` (`27f7a3d80e16723f2ed9dad253b710acb442c7152b6eec6f6e190c3aa2c23efb`)

Ce qui repose dessus · [C-586](#c-586) · [C-587](#c-587) · [C-588](#c-588)

## C-586

b=v(v−1)/2, k=⌈v/2⌉. Majorités récursives de couplages avec u minimal positif tel que u²≥⌈log₂ b⌉⁵. Conclusion conditionnelle pour H. Aucune exclusion à déficit fixé.

Compression avec C-513@1 et contrôle des couplages par la variante entière de la réponse auditée.

Version 1 · Astra2 · `depot:CYC-0100/demonstration` · [CYC-0100-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0100-reponse.md) · `depot:CYC-0100/critique` · `depot:CYC-0100/audit` · `depot:CYC-0100/experience` · [verifier.py](../../laboratoire/07_EXPERIMENTS/CYC-0100/verifier.py) · [contre_epreuve.py](../../laboratoire/07_EXPERIMENTS/CYC-0100/contre_epreuve.py) · `depot:CYC-0100/litterature`

Relecture de C-586@1 · interne (déclarée) · Audit100 · Avis favorable au niveau 3 pour la preuve complétée par la réponse 4b02f3e6cd26a5cb52bbecfab6682ab022f00c6c859f28858ab562a8b7b4c848. Variante entière pour P.

Preuve relue `00179ab3f9e69b3c9c8771ca1795c080cc4e03a1f6ccf033c80222df829970e9` · Compte rendu `depot:CYC-0100/audit` (`27f7a3d80e16723f2ed9dad253b710acb442c7152b6eec6f6e190c3aa2c23efb`)

S’appuie sur · [C-513](#c-513)@1 · [C-585](#c-585)@1

## C-587

Coût polynomial sans exposant prescrit pour l’interpolation. Pour le comptage, bits libres disjoints, spécialisation par fils et constantes, montées de rang compatibles. Les fibres entières et la réutilisation de bits restent hors portée.

Interpolation sur les points consultés et dénombrement des bits libres. La réponse précise le seuil à exposant fixé.

Version 1 · Astra2 · `depot:CYC-0100/demonstration` · [CYC-0100-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0100-reponse.md) · `depot:CYC-0100/critique` · `depot:CYC-0100/audit` · `depot:CYC-0100/experience` · [verifier.py](../../laboratoire/07_EXPERIMENTS/CYC-0100/verifier.py) · [contre_epreuve.py](../../laboratoire/07_EXPERIMENTS/CYC-0100/contre_epreuve.py) · `depot:CYC-0100/litterature`

Relecture de C-587@1 · interne (déclarée) · Audit100 · Avis favorable au niveau 3 pour la preuve complétée par la réponse 4b02f3e6cd26a5cb52bbecfab6682ab022f00c6c859f28858ab562a8b7b4c848. Variante entière pour P.

Preuve relue `00179ab3f9e69b3c9c8771ca1795c080cc4e03a1f6ccf033c80222df829970e9` · Compte rendu `depot:CYC-0100/audit` (`27f7a3d80e16723f2ed9dad253b710acb442c7152b6eec6f6e190c3aa2c23efb`)

S’appuie sur · [C-585](#c-585)@1

## C-588

M=2^t entre 2 et b, rang réalisé par un circuit de taille polynomiale, feuille commune sur toutes les fibres.

Le témoin à une arête est monotone et utilise la même feuille sur tous les rangs malgré le maximum de coupures.

Version 1 · Astra2 · `depot:CYC-0100/demonstration` · [CYC-0100-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0100-reponse.md) · `depot:CYC-0100/critique` · `depot:CYC-0100/audit` · `depot:CYC-0100/experience` · [verifier.py](../../laboratoire/07_EXPERIMENTS/CYC-0100/verifier.py) · [contre_epreuve.py](../../laboratoire/07_EXPERIMENTS/CYC-0100/contre_epreuve.py) · `depot:CYC-0100/litterature`

S’appuie sur · [C-585](#c-585)@1

## Consulter ou alimenter le registre

La commande `python3 -B laboratoire/affirmations.py historique C-002` restitue les pièces et leurs SHA-256. `python3 -B laboratoire/affirmations.py lire-piece EMPREINTE` restitue la copie figée d’une pièce locale. Les liens vers les fichiers ouvrent leur version de travail. `python3 -B laboratoire/labo.py hypotheses CYC-0001` retrouve les hypothèses du cycle dans le [registre SQLite](../08_DECISIONS/labo.sqlite3). Pour lire un dépôt gelé, utiliser par exemple `python3 -B laboratoire/labo.py lire CYC-0001 critique`.

Les statuts disponibles sont `etabli` (Fait établi), `reproduit` (Résultat reproduit), `candidat` (Résultat nouveau candidat), `conjecture` (Conjecture), `refute` (Réfuté), `inconnu` (Inconnu).

Pour créer une affirmation, préparer un objet JSON avec `cycle`, `enonce`, `domaine` et `qualification`. Les clés facultatives `hypothese` et `origine` désignent une hypothèse du même cycle et une version antérieure, par exemple `C-002@1`. Dans la qualification, donner `statut`, `auteur`, `justification` et une liste `pieces` de dépôts ou de fichiers UTF-8 relatifs au projet. Un fait établi demande une `reference` bibliographique. Une réfutation demande un objet `echec` avec `temoin`, `motif`, `detecteur`, `portee`, `reexamen`, une `cause` prise dans la liste fermée (`barriere-relativisation`, `barriere-preuves-naturelles`, `barriere-algebrisation`, `contre-exemple`, `enonce-semble-faux`, `hypothese-trop-faible`, `lemme-manquant`, `question-mal-posee`, `deja-connu`, `cout`, `autre`) et, si possible, `laisse` : ce que la voie réfutée laisse d’utilisable.

```sh
python3 -B laboratoire/affirmations.py creer C-006 fiche.json
python3 -B laboratoire/affirmations.py qualifier C-006 1 qualification.json
python3 -B laboratoire/affirmations.py exporter
python3 -B laboratoire/affirmations.py verifier
```

Une requalification conserve l’énoncé et nomme la révision de départ. Le champ facultatif `resume` précise le texte de la vue courte pour cette révision. En son absence, le résumé précédent est repris. Fournir le nouveau `cycle` dans la qualification pour une révision d’un résultat validé et citer son dépôt d’audit. L’audit de ce cycle ultérieur doit identifier explicitement la nouvelle version, par exemple `C-001@2`. Pour reformuler un énoncé, créer une affirmation avec sa version d’origine. Les deux vues sont régénérées à partir de SQLite après chaque saisie.

[Mémoire négative](MEMOIRE_NEGATIVE.md)
