# Mémoire négative

Chaque entrée nomme la proposition invalidée et les conditions qui justifieraient une nouvelle variante. L’identifiant et le numéro de révision renvoient au registre.

[Registre des affirmations](CLAIM_LEDGER.md)

## C-002 · c(A) + c(B) = c(A ∪ B) pour tous A et B.

CYC-0001 · [C-002@1](CLAIM_LEDGER.md#c-002) · HYP-0001

**Hypothèses.** Toute liste finie, deux prédicats décidables sur ses valeurs, comptage des occurrences.

**Témoin.** Liste [a], A(a) et B(a) vrais. La somme vaut 2, l’union vaut 1.

**Erreur constatée.** Le calcul additionne deux fois chaque occurrence commune.

**Détecté par.** Direction du laboratoire (témoin consigné dans HYP-0001), confirmé par le contradicteur du cycle.

**Portée de la réfutation.** L’égalité universelle échoue dès qu’une occurrence satisfait les deux prédicats.

**Condition de réexamen.** Démontrer que l’intersection est vide sur les positions considérées, ou corriger la formule par le compte de l’intersection.

`depot:CYC-0001/experience` · `depot:CYC-0001/critique` · [CYC-0001-addition.md](../../laboratoire/04_HYPOTHESES/REJECTED/CYC-0001-addition.md)

## C-004 · L’indépendance deux à deux des trois conditions permet de multiplier leurs probabilités de succès.

CYC-0002 · [C-004@1](CLAIM_LEDGER.md#c-004)

**Hypothèses.** Trois clauses sous la loi uniforme des solutions d’un système de parités. Ce cas témoin figure dans le carnet antérieur à l’exploration du cycle 2.

**Témoin.** U et V sont deux mots libres de trois bits, W = U ⊕ V. Chaque condition impose un mot non nul. Chaque paire accepte 49/64. Le produit prédit 343/8 solutions, l’énumération en compte 42.

**Erreur constatée.** La troisième condition exclut U = V. Les trois marges ne décrivent pas cette dépendance.

**Détecté par.** Expérience locale sur les clauses mixtes, consignée dans la fiche 17. La source ne nomme pas d’intervenant individuel.

**Portée de la réfutation.** Multiplication des marges sur la seule justification d’indépendance deux à deux.

**Condition de réexamen.** Établir l’indépendance mutuelle ou prouver une factorisation conditionnelle qui garde la dépendance commune.

[17-clauses-mixtes.md](../../fiches/17-clauses-mixtes.md) · [clauses-mixtes.json](../../experiences/clauses-mixtes.json)

## C-007 · Il existe un polynôme p tel que toute 3-CNF admet un arbre où chaque table des clés positives contient au plus p(L) enregistrements.

CYC-0003 · [C-007@1](CLAIM_LEDGER.md#c-007)

**Hypothèses.** Arbres binaires pleins sur les clauses d’origine. Un enregistrement explicite par clé positive. L inclut l’arbre.

**Témoin.** Famille Fₙ pour tout n ≥ 3, toutes les paires ont leur variable privée. Triangle de contrôle : 4 clés toutes positives, compte 45.

**Erreur constatée.** L’optimisation de l’arbre conserve une frontière linéaire et chaque clé possède un prolongement.

**Détecté par.** Explorations A, B et C de CYC-0003, calcul et revue contradictoire.

**Portée de la réfutation.** Énumération des clés positives sur un arbre des clauses d’origine. La borne paramétrée C-003 reste compatible.

**Condition de réexamen.** Changer de représentation (clés regroupées, factorisation, prétraitement) et borner son coût total. La conjecture universelle sur les tables explicites est réfutée.

`depot:CYC-0003/demonstration` · `depot:CYC-0003/critique` · `depot:CYC-0003/experience` · `depot:CYC-0003/audit` · [CYC-0003-clique.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0003-clique.json)

## C-011 · L’axiome de taille de DominicBreuker serait vrai pour tous les circuits de la longueur qu’il choisit.

CYC-0003 · [C-011@1](CLAIM_LEDGER.md#c-011)

**Hypothèses.** Révision 72bc8ad, BoolCircuit, taille mesurée par le nombre de nœuds, type sans condition de correction pour SAT.

**Témoin.** À toute longueur, le circuit constant faux a une sortie valide et un nœud. Choisir p(n)=1.

**Erreur constatée.** La conclusion impose 1 > 1.

**Détecté par.** Audit local de la fiche DominicBreuker, rejoué par la direction de CYC-0003.

**Portée de la réfutation.** Type exact de l’axiome à la révision indiquée.

**Condition de réexamen.** Quantifier sur les circuits qui décident un langage spécifié ou exhiber une entrée d’erreur pour tout petit circuit.

[Refutation.lean](../../fiches/DominicBreuker-p_versus_np/Refutation.lean) · [README.md](../../fiches/DominicBreuker-p_versus_np/README.md)

## C-013 · Il existe une constante c telle que toute 2-CNF admette un arbre de clauses dont la largeur d’interface est au plus c·log₂(N+1).

CYC-0002 · [C-013@1](CLAIM_LEDGER.md#c-013)

**Hypothèses.** Représentation directe de longueur N polynomiale en le nombre de variables dans la famille témoin, sans parités et avec une feuille par clause.

**Témoin.** Une clause x_i OU x_j pour chacune des paires de m variables. Il y a m+1 solutions.

**Erreur constatée.** Tout arbre admet une coupure avec au moins un tiers des clauses de chaque côté. Un côté touche tous les sommets. L’autre en touche Ω(m).

**Détecté par.** Direction CYC-0002, calculs et argument relus par audit_scientifique_cyc2.

**Portée de la réfutation.** Recherche d’un arbre étroit sur cette représentation et énumération dense de ses interfaces.

**Condition de réexamen.** Changer la représentation, appliquer un prétraitement ou prouver une borne sur une description comprimée des tables.

[limite-largeur.md](../../laboratoire/01_PROBLEM/cycle-0002/limite-largeur.md) · [largeur_clique.py](../../experiences/largeur_clique.py)

## C-042 · Pour toute 3-CNF et tout arbre fourni, une fusion de deux ROBDD polynomiaux peut toujours matérialiser en temps polynomial en N le ROBDD exact sur les variables du bord parent, dans un ordre de sortie choisi librement.

CYC-0004 · [C-042@1](CLAIM_LEDGER.md#c-042)

**Hypothèses.** ROBDD explicites sur les seules coordonnées originales de la frontière. Les deux entrées partagent un ordre et les deux terminaux sont exclus des mesures de taille.

**Témoin.** Fusion réelle des relations k = poids(x) et 1 ≤ k ≤ n avec xₖ = 1, suivie de l’oubli des q bits de k. À n=40, 987 nœuds distincts en entrée et 824 377 en sortie.

**Erreur constatée.** Une conjonction polynomiale et l’oubli polynomial d’un seul bit ne donnent aucune borne polynomiale uniforme pour l’oubli de q bits d’indice.

**Détecté par.** Explorations A et B, campagne ROBDD, théorème 2 de Bryant (1991) et audit de CYC-0004.

**Portée de la réfutation.** Matérialisation du support à un nœud désigné de l’arbre. La décision SAT et les autres représentations restent hors de cette minoration.

**Condition de réexamen.** Autoriser une autre représentation, des témoins résiduels avec lecture garantie, ou un choix d’arbre efficace. Pour ce même encodage le peigne est déjà un témoin positif.

`depot:CYC-0004/demonstration` · `depot:CYC-0004/experience` · `depot:CYC-0004/critique` · `depot:CYC-0004/audit` · [resultats.json](../../laboratoire/07_EXPERIMENTS/CYC-0004/obdd/resultats.json) · [encodage_hwb.py](../../laboratoire/07_EXPERIMENTS/CYC-0004/encodage_hwb.py)

## C-045 · Pour tout séparateur correct, la somme sur les tables OUI des codimensions minimales de leurs certificats affines acceptants est au plus q(D)+1.

CYC-0005 · [C-045@1](CLAIM_LEDGER.md#c-045)

**Hypothèses.** DAG binaires généraux non uniformes en base B₂, constantes disponibles, partage et profondeur libres. N=2ⁿ.

**Témoin.** n=3, a=0, b=1. Le séparateur affine à au plus deux variables essentielles accepte 14 tables, q=6. À chacune des cinq ancres, le plus grand espace accepté a huit points.

**Erreur constatée.** Un même DAG utilise les mêmes portes pour servir plusieurs ancres.

**Détecté par.** Rejouer certificats_gap_mcsp.py et comparer les cinq minima 5 au compte de six portes non affines.

**Portée de la réfutation.** Addition brute sur tous les OUI d’un circuit général.

**Condition de réexamen.** Un argument de somme doit justifier une limite au partage, ou changer la quantité additionnée.

`depot:CYC-0005/experience` · [CYC-0005-certificats.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0005-certificats.json) · `depot:CYC-0005/audit`

## C-046 · Pour tout séparateur correct et tout point OUI, il existe un certificat affine acceptant de codimension au plus q(D).

CYC-0005 · [C-046@1](CLAIM_LEDGER.md#c-046)

**Hypothèses.** DAG binaires généraux non uniformes en base B₂, constantes disponibles, partage et profondeur libres. N=2ⁿ.

**Témoin.** n=2 et a=b=0. Quatre tables sont acceptées parmi seize. Aucun plan affine n’y est contenu. Un séparateur explicite a q=2 et la codimension minimale est 3 à chaque OUI.

**Erreur constatée.** Une équation indépendante peut être nécessaire pour fixer la valeur du fil de sortie.

**Détecté par.** Rejouer la formule sur les seize tables et tester si les quatre points acceptés ont somme vectorielle nulle.

**Portée de la réfutation.** La variante universelle qui supprime le +1 est réfutée, y compris sur une promesse totale.

**Condition de réexamen.** Une sous-famille où la sortie est déjà fixée par les équations internes demanderait un énoncé et une preuve spécifiques.

`depot:CYC-0005/critique` · [CYC-0005-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0005-contradiction.md) · `depot:CYC-0005/audit`

## C-051 · Dans la borne de volume de CYC-0007, on peut toujours remplacer q(D) par vᴅ(Y).

CYC-0007 · [C-051@1](CLAIM_LEDGER.md#c-051)

**Hypothèses.** Promesses de Gap-MCSP et circuits généraux du cycle.

**Témoin.** n=2, a=b=0, Y=E₀. Le séparateur exact à deux produits a v=1, κ=2, M=4. La version proposée exige 8≤4.

**Erreur constatée.** Le nombre de positions variables sur les ancres ne majore pas le rang des conditions dans l’espace entier.

**Détecté par.** Exécuter fibres_gap_mcsp.py et examiner n2_exact.

**Portée de la réfutation.** Substitution universelle de v à q dans le facteur de volume.

**Condition de réexamen.** Une telle substitution demanderait aussi un contrôle du rang des équations sur les tables hors des ancres.

[CYC-0007-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0007-contradiction.md) · `depot:CYC-0007/experience` · `depot:CYC-0007/audit`

## C-052 · Pour tout séparateur correct, κᵦ(Y) ≤ 2ʷ où w compte ses portes non affines dont la sortie varie sur Y.

CYC-0007 · [C-052@1](CLAIM_LEDGER.md#c-052)

**Hypothèses.** Promesses de Gap-MCSP et circuits généraux du cycle.

**Témoin.** n=2, a=b=0, Y=E₀. Les trois produits p=uw, r=(c+p)(u+w), D=(1+d)(1+p+r) donnent sur chaque ancre les sorties 0,0,1.

**Erreur constatée.** Les deux fils d’entrée peuvent prendre les deux valeurs alors que le produit garde la même sortie sur Y.

**Détecté par.** Rejouer les huit codes sur les seize tables, comparer les quatre profils de sorties aux profils de fils entrants.

**Portée de la réfutation.** Remplacement de la variation des deux entrées par celle des sorties.

**Condition de réexamen.** Une condition supplémentaire doit relier les valeurs conjointes des entrées et la variation de la sortie.

[CYC-0007-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0007-contradiction.md) · `depot:CYC-0007/experience` · `depot:CYC-0007/audit`

## C-062 · Sur toute 3-CNF, la règle CYC-0006 peut matérialiser ses supports exacts en temps polynomial en N.

CYC-0006 · [C-062@1](CLAIM_LEDGER.md#c-062)

**Hypothèses.** Règle gelée : représentation dense en présence d’une occurrence de largeur trois. Sortie d’un support à chacun des nœuds. Les petites exécutions limitées par budget ne changent pas cette spécification.

**Témoin.** Famille signée à quatre clauses pour chaque paire. À n=64 : 8 064 clauses, nœud vérifié sur 63 bits publics exclusivement et 2^63 clés positives certifiées.

**Erreur constatée.** Choisir vite un plan complet ne borne pas le nombre de cellules à produire. Le format dense prescrit une cellule par clé, même si toutes sont vraies.

**Détecté par.** Règle soumise à l’épreuve ternaire de la direction, contrôles de prolongement Lean et audit indépendant.

**Portée de la réfutation.** Règle et matérialisation clé par clé à un nœud ; toute affectation publique de ce témoin se prolonge. Aucune conséquence sur la difficulté générale de décider SAT.

**Condition de réexamen.** Autoriser des descriptions symboliques de supports (constante vraie, contraintes affines) et facturer leur reconnaissance, la projection, la fusion et la lecture.

`depot:CYC-0006/demonstration` · `depot:CYC-0006/experience` · `depot:CYC-0006/audit` · `depot:CYC-0006/journal-lean` · [temoin.py](../../laboratoire/07_EXPERIMENTS/CYC-0006/temoin.py)

## C-065 · Pour tout choix autorisé d’un fil par porte, le nombre L de codes occupés sur Y est égal au nombre minimal κᵦ(Y) de blocs admissibles.

CYC-0007 · [C-065@1](CLAIM_LEDGER.md#c-065)

**Hypothèses.** Promesses de Gap-MCSP et circuits généraux du cycle.

**Témoin.** n=2, a=b=0, Y=E₀, circuit à trois produits p,r,D et pivots u,c+p,1+d. Fibres occupées de tailles 2,1,1. κ=2.

**Erreur constatée.** Les pivots d’un circuit peuvent séparer plus de blocs que le minimum intrinsèque de la promesse.

**Détecté par.** Rejouer les huit codes du contrôle contradictoire ou le DAG par support à n=3 qui a L=4 pour κ=2.

**Portée de la réfutation.** Égalité universelle pour tout DAG et tout choix admissible de pivots.

**Condition de réexamen.** Un énoncé sur l’existence d’un choix optimal ou sur une autre classe de circuits demanderait une preuve distincte.

[CYC-0007-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0007-contradiction.md) · `depot:CYC-0007/experience` · `depot:CYC-0007/audit`

## C-070 · Sur le cas fini n=3 et m=1, toute parité de coordonnées distingue la loi masquée de l’uniforme avec avantage au plus 1/4.

CYC-0009 · [C-070@1](CLAIM_LEDGER.md#c-070)

**Hypothèses.** DAG de la base complète B₂, constantes disponibles, portes comptées une fois, profondeur et réutilisation libres. N=2ⁿ. Assertion locale uniquement, m=1, sans les seuils asymptotiques.

**Témoin.** La parité des huit bits accepte 0 tirage sur 608, contre 128 tables sur les 256 uniformes.

**Erreur constatée.** Une table calculable avec une seule porte dépend d’au plus deux variables. Sa parité entière est nulle. Le masque affine a aussi une parité entière nulle.

**Détecté par.** Exécuter distinction_gap_mcsp.py sur le cas n=3,m=1.

**Portée de la réfutation.** La propriété locale à m=1 seulement. Les longueurs visées par le lemme sont arbitrairement grandes.

**Condition de réexamen.** Tester à la suite d’autres m et, pour une réfutation du lemme, établir un avantage strictement supérieur à 1/4 pour toutes les grandes longueurs d’un couple c,β fixé.

[distinction_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/distinction_gap_mcsp.py) · [certificats_gap_mcsp.py](../../laboratoire/07_EXPERIMENTS/certificats_gap_mcsp.py) · [CYC-0009-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-ouverture.txt) · [36-distinction-tables-masquees-gap-mcsp.md](../../fiches/36-distinction-tables-masquees-gap-mcsp.md)

## C-082 · Pour toute 3-CNF, tout support prolongeable sur l’arbre sélectionné par CYC-0006 possède une CNF explicite de taille polynomiale en la longueur d’entrée sur les seules coordonnées du bord.

CYC-0008 · [C-082@1](CLAIM_LEDGER.md#c-082)

**Hypothèses.** CNF de sortie même à largeur libre, sans auxiliaires ni codage implicite des clauses. Arbre de CYC-0006 appliqué aux clauses initiales.

**Témoin.** Bloc de parité gardée. À n=8, 182 clauses d’entrée, un bord de neuf bits, 384 clés admises sur 512 et 128 clauses de largeur neuf effectivement construites.

**Erreur constatée.** Une clé refusée a toutes ses voisines admises. Aucune clause ne peut exclure deux clés interdites. Augmenter uniquement la largeur ne sauve donc pas une borne polynomiale sur les clauses explicites.

**Détecté par.** Construction adverse de la direction, oracle exhaustif sur le bloc, preuve revue et contrôle local Lean du basculement de coordonnées.

**Portée de la réfutation.** Nœud forcé pour le sélecteur de CYC-0006, y compris après renommage. Les autres arbres et langages ne sont pas soumis à cette borne.

**Condition de réexamen.** Changer l’ordre pour éliminer la garde en premier, ou retenir un format pouvant coder succinctement une parité conditionnelle et en facturer la reconnaissance et les fusions.

`depot:CYC-0008/demonstration` · `depot:CYC-0008/experience` · `depot:CYC-0008/audit` · `depot:CYC-0008/journal-lean` · [adversaire.py](../../laboratoire/07_EXPERIMENTS/CYC-0008/adversaire.py)

## C-088 · Pour tout c≥1, tout 0<β≤1/4 et à chaque longueur admissible de CYC-0009, tout DAG de taille au plus nN a un avantage au plus 1/4.

CYC-0009 · [C-088@1](CLAIM_LEDGER.md#c-088)

**Hypothèses.** Renforcement de C-066 à chaque longueur admissible, y compris les premières, pour les seuils a et b et la loi masquée du cycle.

**Témoin.** c=1, β=1/4, n=44, a=46, b=2048, m=1. Trois XOR sur un plan donnent 4767/9550, sept XOR sur un cube donnent 1/2.

**Erreur constatée.** Le masque affine se supprime, les fonctions à une porte ont degré au plus deux et huit seulement portent le monôme de la paire fixée.

**Détecté par.** Exécuter le second bloc de CYC-0009-contradiction.md pour énumérer les 9550 polynômes distincts.

**Portée de la réfutation.** La variante à chaque longueur est réfutée. La conjecture C-066 aux bonnes longueurs arbitrairement grandes reste ouverte.

**Condition de réexamen.** Une réfutation de C-066 demanderait des témoins à chaque longueur admissible au-delà d’un même rang pour le même couple.

`depot:CYC-0009/critique` · [CYC-0009-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md) · [CYC-0009-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0009-reponse.md) · `depot:CYC-0009/audit`

## C-089 · À tout budget s, l’avantage maximal d’un test du quotient affine est au plus celui d’un test sur les tables avec le même budget.

CYC-0009 · [C-089@1](CLAIM_LEDGER.md#c-089)

**Hypothèses.** Coordonnées pivots–syndrome et base B₂ de CYC-0009, sources constantes et sortie sur une source gratuites, y compris s=0.

**Témoin.** n=44, c=1, β=1/4, m=1. Le bit de syndrome en e₁+e₂ a un avantage de 4767/9550. Tout test de table sans porte a un avantage nul.

**Erreur constatée.** Le bit de syndrome représente une parité de quatre bits de la table, chacun uniforme séparément.

**Détecté par.** Les deux blocs de CYC-0009-contradiction.md contrôlent la parité du plan aux longueurs trois et quarante-quatre.

**Portée de la réfutation.** La réciproque universelle sans surcoût est réfutée. Le relèvement avec au plus 2N−n−2 portes supplémentaires reste valide.

**Condition de réexamen.** Étudier le surcoût pour des budgets ou des tests particuliers exigerait de montrer comment calculer les bits de syndrome dont ils dépendent.

`depot:CYC-0009/critique` · [CYC-0009-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md) · [CYC-0009-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0009-reponse.md) · `depot:CYC-0009/audit`

## C-096 · L’avantage direct sur le quotient est toujours égal à la somme des deux maxima B et R, y compris sur les calibrations du cycle.

CYC-0011 · [C-096@1](CLAIM_LEDGER.md#c-096)

**Hypothèses.** Prétendue identité finie pour les trois lois de CYC-0011 et le même budget g=nN. La proposition inclut les petites lois jouets.

**Témoin.** n=3, m=2, budget 24. B+R=4/19=16/76 et l’avantage direct est 13/76. À m=1, les valeurs sont 1 et 3/4.

**Erreur constatée.** Deux écarts absolus sont maximisés séparément. Même les trois variations totales ne satisfont pas en général une égalité triangulaire.

**Détecté par.** Rejouer masque_quadratique_quotient.py, qui identifie des DAG atteignant chaque variation totale sur les 16 syndromes.

**Portée de la réfutation.** L’identité universelle est réfutée. Le critère suffisant aux longueurs arbitrairement grandes demeure ouvert.

**Condition de réexamen.** Une égalité à une longueur donnée exigerait notamment un même témoin efficace et l’alignement des deux écarts signés.

[40-masque-quadratique-du-quotient-affine.md](../../fiches/40-masque-quadratique-du-quotient-affine.md) · [masque_quadratique_quotient.py](../../laboratoire/07_EXPERIMENTS/masque_quadratique_quotient.py) · [CYC-0011-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-ouverture.txt)

## C-101 · La règle de CYC-0010 reconnaît toute 3-CNF dont le support à un nœud du sélecteur est une parité gardée.

CYC-0010 · [C-101@1](CLAIM_LEDGER.md#c-101)

**Hypothèses.** Reconnaissance complète par la règle figée et son secours de largeur trois sur les noms du bord.

**Témoin.** Chaîne masquée, au nœud forcé de bord a,x1,…,xn.

**Erreur constatée.** Aucun paquet complet de portée ternaire malgré un support exact à deux branches.

**Détecté par.** Preuve par construction, oracle DPLL indépendant et résolvante de largeur quatre.

**Portée de la réfutation.** Règle gelée et secours, tout n≥3 sur cette famille.

**Condition de réexamen.** Prétraitement reconnaissant sémantiquement un bloc privé masqué.

`depot:CYC-0010/demonstration` · `depot:CYC-0010/experience` · `depot:CYC-0010/audit` · [masquage.py](../../laboratoire/07_EXPERIMENTS/CYC-0010/masquage.py) · [masquage.json](../../laboratoire/07_EXPERIMENTS/CYC-0010/masquage.json)

## C-122 · La règle gelée de CYC-0012 détecte les copies privées de la chaîne gardée pour tout encodage 3-CNF des liaisons qui préserve la relation du bloc.

CYC-0012 · [C-122@1](CLAIM_LEDGER.md#c-122)

**Hypothèses.** Règle de substitution et secours gelés, chaîne masquée à n≥3 sur l’arbre effectivement sélectionné.

**Témoin.** Pour chaque implication C d’un port copié, la remplacer par (C∨h) et (C∨¬h), h frais pour cette implication.

**Erreur constatée.** Le système de paquets affines n’implique plus l’égalité pourtant imposée par les clauses. Aucun couple n’est condensable et la largeur trois est insuffisante.

**Détecté par.** Preuve du nœud distingué, oracle DPLL et témoins de résolution.

**Portée de la réfutation.** Réfute la garantie de détection sur toutes les présentations par la règle gelée.

**Condition de réexamen.** Une nouvelle passe d’absorption avant relance répare cette famille.

`depot:CYC-0012/demonstration` · `depot:CYC-0012/experience` · `depot:CYC-0012/audit` · [copies_cachees.py](../../laboratoire/07_EXPERIMENTS/CYC-0012/copies_cachees.py) · [copies_cachees.json](../../laboratoire/07_EXPERIMENTS/CYC-0012/copies_cachees.json)

## C-126 · Aux seuils du cycle et à chaque longueur avec m≥n pour chaque couple permis, la somme des deux maxima Bₙ+Rₙ est au plus 1/4.

CYC-0011 · [C-126@1](CLAIM_LEDGER.md#c-126)

**Hypothèses.** Renforcement aux premières longueurs admissibles de C-090, même modèle extérieur B₂, partage libre.

**Témoin.** c=1, β=1/4, n=49, a=99, b=4870, m=49. Les tests quadratique et cubique ont ensemble un avantage >2−10⁻⁹.

**Erreur constatée.** Quand m=n, la structure du cône limite les réutilisations. Cette propriété ne vaut plus uniformément en croissance.

**Détecté par.** Rejouer partage_des_avantages.py et les deux blocs de CYC-0011-contradiction.md.

**Portée de la réfutation.** Borne universelle en n, même en exigeant m≥n. C-090 reste ouverte.

**Condition de réexamen.** Pour la négation véritable, couvrir toutes les longueurs admissibles à partir d’un rang pour un même c,β.

`depot:CYC-0011/demonstration` · `depot:CYC-0011/critique` · [CYC-0011-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-contradiction.md) · [CYC-0011-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0011-reponse.md) · `depot:CYC-0011/audit`

## C-130 · Les règles de lignes quadratiques et cubiques de n=49, prolongées avec les mêmes conditions, acceptent avec certitude les fonctions faciles correspondantes à chaque longueur admissible avec m≥n.

CYC-0011 · [C-130@1](CLAIM_LEDGER.md#c-130)

**Hypothèses.** Extension universelle aux longueurs du régime m≥n pour le test quadratique sous ν et pour la règle cubique sous η. Les variables indicées par les vecteurs non nuls à sept bits appartiennent au domaine.

**Témoin.** c=1, β=1/4, n=127, m=28 437 845. Avec arêtes i·j et triples i⊕j⊕k=0, le polynôme coûte au plus 16 064 portes.

**Erreur constatée.** Les lignes du graphe ont degré au moins 63 et distance hors paire au moins 62. Les liens cubiques sont des appariements disjoints dont au moins 61 arêtes subsistent après deux exclusions.

**Détecté par.** Exécuter le premier bloc de CYC-0011-contradiction.md.

**Portée de la réfutation.** Acceptation certaine en dehors de la situation de faible réutilisation par ces règles particulières. Les fréquences en croissance restent inconnues.

**Condition de réexamen.** Il faudrait une borne sur la masse des exceptions, ou un autre test, pour déduire un avantage asymptotique.

`depot:CYC-0011/demonstration` · `depot:CYC-0011/critique` · [CYC-0011-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-contradiction.md) · [CYC-0011-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0011-reponse.md) · `depot:CYC-0011/audit`

## C-135 · Dans la branche de garde fixée d’un bloc de 3-CNF, l’enveloppe affine du support suffit toujours à reconnaître exactement les mots prolongeables.

CYC-0012 · [C-135@1](CLAIM_LEDGER.md#c-135)

**Hypothèses.** Proposition testée en veille après le cycle. Auxiliaires quantifiés existentiellement.

**Témoin.** Au bloc de 19 clauses, ajouter (1 ∨ 2 ∨ u) et (¬u ∨ 3 ∨ 4) avec u frais. Seul 0000 disparaît.

**Erreur constatée.** À garde nulle, 011, 101 et 110 engendrent toujours 000, qui est interdit.

**Détecté par.** Projection exhaustive des 2 048 affectations et contrôle du XOR des trois points.

**Portée de la réfutation.** Emploi de la seule enveloppe comme représentation exacte d’une branche arbitraire.

**Condition de réexamen.** Ajouter une preuve de relèvement de tous les mots ou une description exacte des points manquants.

[contre-exemple-3-donnees.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [projections_sat.py](../../experiences/projections_sat.py) · [43-cristallographie-tomographie-et-sat.md](../../fiches/43-cristallographie-tomographie-et-sat.md)

## C-136 · Le second membre fixé et les recouvrements de toutes les paires et de tous les triplets de lignes déterminent toujours la satisfaisabilité d’un système de parités circulant.

CYC-0002 · [C-136@1](CLAIM_LEDGER.md#c-136)

**Hypothèses.** Veille postérieure au cycle de clauses et parités. Recouvrements entiers de supports de lignes, y compris pour les décalages répétés.

**Témoin.** A={0,1,3,4,5,6,9}, B={0,3,4,5,6,8,9}, b indicatrice de B. Les 196 valeurs de la corrélation triple concordent.

**Erreur constatée.** Le résumé perd la disposition des lignes relativement au second membre. La réflexion entre A et B laisse b à ses positions initiales.

**Détecté par.** Énumérer les 16 384 affectations pour chaque motif. Avec A les équations 0, 1, 3 et 6 imposent 0=1. Avec B le seul bit x(0) à 1 est solution.

**Portée de la réfutation.** Résumé défini dans l’énoncé. Gauss décide ces deux systèmes à partir de leurs équations.

**Condition de réexamen.** Fixer un résumé qui couple le câblage au second membre, puis vérifier s’il distingue ces deux motifs.

[projections_sat.py](../../experiences/projections_sat.py) · [43-cristallographie-tomographie-et-sat.md](../../fiches/43-cristallographie-tomographie-et-sat.md)

## C-139 · Le seul nombre de mots acceptés au bord suffit à certifier une parité gardée intacte ou privée d’un seul mot.

CYC-0013 · [C-139@1](CLAIM_LEDGER.md#c-139)

**Hypothèses.** Entrée arbitraire, les intrus sont permis dans le support présenté au détecteur.

**Témoin.** Sur le bord de quatre bits, enlever un mot de la branche libre en ajoutant un mot de mauvaise parité sur la branche active. Variante avec deux omissions et un intrus pour le déficit de un.

**Erreur constatée.** Une addition au support compense une omission dans le cardinal. Le support observé diffère encore aux mots concernés.

**Détecté par.** Les contrôles echange et deux_trous_et_intrus du banc vérifient le refus par DPLL sur chacun des seize mots.

**Portée de la réfutation.** Prétention à certifier sur des entrées arbitraires au moyen du seul cardinal.

**Condition de réexamen.** Certifier l'inclusion du support ou comparer les diagrammes entiers après réparation du mot.

`depot:CYC-0013/experience` · [CYC-0013-mesures.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-mesures.json) · `depot:CYC-0013/audit`

## C-142 · Le repérage par rupture des degrés binaires et complément de clique suffit à retrouver le bloc après tout remplacement du décor historique par les décors connexes étudiés.

CYC-0013 · [C-142@1](CLAIM_LEDGER.md#c-142)

**Hypothèses.** Essai postérieur au cycle clos. Le bloc historique reste encodé par deux étages de parité à portes OU/ET. Graines 0 à 23, fourchette fixée avant le banc.

**Témoin.** DIMACS anonymisé de la graine 0, 74 clauses dont les 19 du bloc historique. La garde est le bit 21.

**Erreur constatée.** Le remplacement des 55 clauses de la clique par un réseau irrégulier conserve le bloc mais supprime le repère de clique. Sur la graine 0, aucun candidat brut.

**Détecté par.** Comparaison du sélecteur par degrés avec les indices plantés et les 16 configurations du bord.

**Portée de la réfutation.** Heuristique précise de rupture de degrés et complément de clique sur ces montages.

**Condition de réexamen.** Tester un autre critère de coupure ou une signature interne sur des décors nouveaux, avec correction des indices et du rôle.

[decor_parite.py](../../experiences/decor_parite.py) · [reperage_portes.py](../../experiences/reperage_portes.py) · [essai_bloc_cache.py](../../experiences/essai_bloc_cache.py) · [bloc-cache-graine-0.cnf](../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-graine-0.cnf) · [bloc-cache-mesures.json](../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-mesures.json) · [45-reperer-le-bloc-cache.md](../../fiches/45-reperer-le-bloc-cache.md)

## C-143 · Le sélecteur par portes de la fiche 45 continue de retrouver le bloc lorsque le deuxième étage est recâblé de q = p XOR C vers C = p XOR q et que la garde reste attachée à q.

CYC-0013 · [C-143@1](CLAIM_LEDGER.md#c-143)

**Hypothèses.** Essai postérieur au cycle clos, sur les 24 décors irréguliers appariés des graines 0 à 23. Sélecteur par portes gelé, 19 clauses internes et 55 extérieures.

**Témoin.** Paire de formules de la graine 0, 74 clauses par formule, sept clauses internes modifiées, mêmes 12 réglages visibles admis.

**Erreur constatée.** La garde reste attachée à q, une entrée du dernier étage recâblé. Le sélecteur cherche la garde à sa sortie et attend les données en entrée.

**Détecté par.** Rejeu du sélecteur gelé puis contrôle par énumération et vérification symbolique du bloc fourni. Relecture indépendante des 24 paires.

**Portée de la réfutation.** Insensibilité du sélecteur syntaxique de la fiche 45 à ce recâblage. La projection de parité est intacte.

**Condition de réexamen.** Éprouver un autre sélecteur qui traite les orientations de la relation XOR de façon symétrique sur les deux témoins et sur des leurres.

[46-recabler-le-compteur-de-parite.md](../../fiches/46-recabler-le-compteur-de-parite.md) · [essai_compteur_recable.py](../../experiences/essai_compteur_recable.py) · [reperage_portes.py](../../experiences/reperage_portes.py) · [compteur-recable-mesures.json](../../laboratoire/07_EXPERIMENTS/RESULTS/compteur-recable-mesures.json) · [compteur-recable-graine-0.cnf](../../laboratoire/07_EXPERIMENTS/RESULTS/compteur-recable-graine-0.cnf) · [bloc-cache-graine-0.cnf](../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-graine-0.cnf)

## C-149 · Le support plein, la marginale cubique uniforme, la symétrie par permutation des indices et l’involution (z,y)↦(z⊕y,y) suffisent à rendre Z conjointement uniforme sachant Y=1ᵏ.

CYC-0015 · [C-149@1](CLAIM_LEDGER.md#c-149)

**Hypothèses.** Prétendue implication pour toutes les lois de profils binaires sur deux vecteurs, k≥2. Ce test logique porte sur la seule information de symétrie.

**Témoin.** Y uniforme sur quatre valeurs. Z conditionnel uniforme si Y≠11, de poids (3,1,1,3)/8 si Y=11.

**Erreur constatée.** Le retournement des bits de Z dans le support de Y est simultané. Il laisse libres les poids relatifs de plusieurs paires de profils.

**Détecté par.** Rejouer masses_profils_mixtes.py et contrôler P(Z=11|Y=11)=3/8, avec deux marges conditionnelles équitables.

**Portée de la réfutation.** Contre-exemple abstrait à la déduction par symétrie, sans assertion que cette loi provient des fonctions de Eₘ.

**Condition de réexamen.** Établir des bijections supplémentaires ou estimer directement les masses entre paires de profils dans Eₘ.

[48-masses-des-profils-quadratiques-cubiques.md](../../fiches/48-masses-des-profils-quadratiques-cubiques.md) · [masses_profils_mixtes.py](../../laboratoire/07_EXPERIMENTS/masses_profils_mixtes.py) · [CYC-0015-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-ouverture.txt)

## C-150 · Sur le bloc de deux oxygènes voisins de la glace idéale, trois protons proches sur les six liaisons extérieures suffisent toujours pour prolonger le bord.

CYC-0013 · [C-150@1](CLAIM_LEDGER.md#c-150)

**Hypothèses.** Application illustrative postérieure au cycle à la projection des variables cachées. Il existe un proton par liaison, exactement deux protons proches par site.

**Témoin.** Les bords 000|111 et 111|000 satisfont le compte global de trois. Chacun est impossible pour les deux choix de la liaison commune.

**Erreur constatée.** La somme globale ne contrôle pas la répartition entre sites. Un site a déjà trois protons proches au bord.

**Détecté par.** Essayer les 64 bords et les deux valeurs de la liaison interne ; 18 des 20 bords de poids trois ont une extension.

**Portée de la réfutation.** Résumé par le seul poids total de ce bloc idéal de deux sites.

**Condition de réexamen.** Contrôler aussi le nombre de proches sur chacun des triplets associés aux sites.

[2026-11-28-regles-ternaires-dans-la-nature.md](../../fiches/2026-11-28-regles-ternaires-dans-la-nature.md)

## C-151 · Une collection de quartets phylogénétiques résolus est toujours affichable par un même arbre si chaque paire de quartets est affichable.

CYC-0002 · [C-151@1](CLAIM_LEDGER.md#c-151)

**Hypothèses.** Veille postérieure au cycle, sur la compatibilité de contraintes partielles. Arbres binaires non enracinés à cinq espèces étiquetées, observations synthétiques.

**Témoin.** Les quartets AX|YB, AY|ZB et AZ|XB. Chaque paire admet exactement un des 15 arbres et les trois ensemble n’en admettent aucun.

**Erreur constatée.** L’ordre imposé aux trois positions de branchement sur le chemin de A à B comporte un cycle.

**Détecté par.** Énumérer les quinze couples de paires sœurs disjointes sur cinq feuilles et tester les trois quartets.

**Portée de la réfutation.** Suffisance de la seule compatibilité deux à deux pour ces contraintes de quartet.

**Condition de réexamen.** Propager les ordres sur les chemins communs ou contrôler un arbre témoin pour l’ensemble des quartets.

[2026-11-28-regles-ternaires-dans-la-nature.md](../../fiches/2026-11-28-regles-ternaires-dans-la-nature.md)

## C-156 · Toute 3-CNF de support local égal à une parité gardée peut être reconnue en augmentant suffisamment le plafond du détecteur à trois ports de CYC-0014 avant son secours de largeur trois.

CYC-0014 · [C-156@1](CLAIM_LEDGER.md#c-156)

**Hypothèses.** Affirmation de complétude sur un nœud réellement sélectionné avec le bord initial conservé, et non sur un arbre arbitraire choisi après coup.

**Témoin.** 21 variables, 117 clauses, nœud 195 de 39 clauses et 12 mots admis sur 16. La construction vaut pour toute longueur n≥3.

**Erreur constatée.** Aucun intérieur n’a trois ports, quel que soit k. Le secours doit refuser puisque chaque voisin immédiat de tout mot rejeté est admis.

**Détecté par.** Compter les voisins de tout intérieur ou utiliser les deux chemins vers des visibles distincts. Rejouer adversaire.py et contrôler la résolvante de largeur quatre.

**Portée de la réfutation.** Refus au bloc de la règle figée et de son secours. La satisfaisabilité globale et le support court à deux branches subsistent.

**Condition de réexamen.** Ajouter un prétraitement justifié par une affectation privée satisfaisant toutes les clauses qu’elle touche, puis reconstruire les groupes.

`depot:CYC-0014/demonstration` · `depot:CYC-0014/experience` · `depot:CYC-0014/audit` · [adversaire-3-donnees.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0014/adversaire-3-donnees.cnf) · [adversaire.py](../../laboratoire/07_EXPERIMENTS/CYC-0014/adversaire.py) · [adversaire.json](../../laboratoire/07_EXPERIMENTS/CYC-0014/adversaire.json)

## C-159 · Après raccordement d’un fil intérieur à une variable du décor, remplacer les 19 clauses par leur seule parité gardée sur quatre ports préserve toujours les réglages du montage.

CYC-0014 · [C-159@1](CLAIM_LEDGER.md#c-159)

**Hypothèses.** Même compteur avec les 55 clauses du décor historique et la liaison (5 ou 11). Observation des variables 1, 2, 3, 4, 11.

**Témoin.** A=B=C=G=1, Z=0, T=A XOR B et liaison T ou Z. Dans ce cas T=0 et la liaison échoue.

**Erreur constatée.** Après la projection à quatre ports, T peut être choisi une deuxième fois comme s’il était libre.

**Détecté par.** Énumération des affectations du montage entier et comparaison au résumé avec et sans T dans le banc. Unique faux mot global 11110.

**Portée de la réfutation.** Un compteur recâblé et une dérivation suffisent. Le succès du localisateur à quatre ports sous ses hypothèses d’isolement reste acquis.

**Condition de réexamen.** Conserver T jusqu’à la conjonction avec sa dernière contrainte extérieure, ou certifier que la projection sur quatre fils conserve l’effet de cette liaison.

[2026-11-28-un-fil-du-compteur-sert-au-decor.md](../../fiches/2026-11-28-un-fil-du-compteur-sert-au-decor.md) · [localiser_parite_avec_derivation.py](../../experiences/localiser_parite_avec_derivation.py) · [essai_parite_avec_derivation.py](../../experiences/essai_parite_avec_derivation.py) · [parite-avec-derivation.json](../../laboratoire/07_EXPERIMENTS/RESULTS/parite-avec-derivation.json)

## C-163 · Pour toute boule Eₘ du modèle à n≥4, la somme des deux variations projetées ≤1/4 impose une fraction λ≥7/8 de fonctions en classes additives complètes.

CYC-0015 · [C-163@1](CLAIM_LEDGER.md#c-163)

**Hypothèses.** Pour Eₘ uniforme sur les fonctions distinctes de n variables calculables par DAG général non uniforme B₂ d’au plus m portes, constantes gratuites et partage libre. Projection mixte de la spécification CYC-0015. Implication locale pour tous les budgets entiers m≥n, indépendamment du calendrier fixé en c,β.

**Témoin.** n=m=4, k=1. |E₄|=13 624, 760 classes complètes. Effectifs 5520,2840,2632,2632. d₁=335/3406, d₂=387/3406.

**Erreur constatée.** Les déséquilibres de différentes classes partielles peuvent se compenser une fois regroupés par profil.

**Détecté par.** Énumérer tous les ensembles de fils accessibles par ≤4 portes avec classes_additives_profils.py, puis regrouper par la clé F⊕q(πF).

**Portée de la réfutation.** Réfute la nécessité de 7/8 pour la géométrie générale des boules. Cette longueur avec ce budget est hors du calendrier admissible de C-145.

**Condition de réexamen.** Une implication propre au calendrier de C-145 demanderait une propriété supplémentaire des fonctions à ces budgets.

`depot:CYC-0015/demonstration` · [classes_additives_profils.py](../../laboratoire/07_EXPERIMENTS/classes_additives_profils.py) · [CYC-0015-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-classes.txt) · `depot:CYC-0015/experience` · `depot:CYC-0015/critique` · [CYC-0015-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0015-reponse.md) · `depot:CYC-0015/audit`

## C-165 · Dans toute sous-famille symétrique de Eₘ, un logarithme d’effectif Θ(m log₂ m) uniformément pour chaque profil garantit la somme des deux variations ≤1/4 à des longueurs arbitrairement grandes.

CYC-0015 · [C-165@1](CLAIM_LEDGER.md#c-165)

**Hypothèses.** Pour Eₘ uniforme sur les fonctions distinctes de n variables calculables par DAG général non uniforme B₂ d’au plus m portes, constantes gratuites et partage libre. Projection mixte de la spécification CYC-0015. Prétendue implication pour des sous-familles indexées par n, stables par permutation de I et par x₂↦1+x₂, avec le budget exact du calendrier et un tirage uniforme dans chaque sous-famille.

**Témoin.** À c=1, β=1/4, n=64, m=959, k=31 et coût ≤668, H=2⁸⁹⁶ et T=2⁴⁴⁸. La part des classes complètes est <2⁻³⁸⁶ dans la sous-famille.

**Erreur constatée.** Une fibre peut compter H fonctions et chacune des autres seulement √H, tout en gardant des logarithmes du même ordre.

**Détecté par.** Rejouer le calcul rationnel de CYC-0015-contradiction.md et vérifier la limite à partir de log₂ H=Θ(m log m) et 2k=O(n).

**Portée de la réfutation.** Sous-familles de fonctions effectivement réalisables au budget exact. La loi uniforme sur la boule entière reste celle de C-145 et peut différer.

**Condition de réexamen.** Pour obtenir une conclusion sur Eₘ, borner la contribution des fonctions restantes dans toutes les fibres aux mêmes longueurs.

`depot:CYC-0015/critique` · [CYC-0015-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0015-reponse.md) · [CYC-0015-contradiction.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-contradiction.md) · `depot:CYC-0015/audit`

## C-167 · Un réglage extérieur est toujours réalisable dès que chacune de ses lampes, prise séparément, peut prendre la valeur demandée pour les mêmes quatre ports.

CYC-0014 · [C-167@1](CLAIM_LEDGER.md#c-167)

**Hypothèses.** Deux voyants intérieurs opposés du montage deux_voyants_opposes, deux liaisons binaires et projection à quatre ports fixés.

**Témoin.** Bloc de 15 clauses du cas deux_voyants_opposes. U et V opposés alimentent deux liaisons (U ou Z) et (V ou W).

**Erreur constatée.** Les deux possibilités peuvent avoir des témoins privés différents. Aucune affectation commune ne rend U et V vrais.

**Détecté par.** L’énumération complète donne 36 réglages ; le produit des permissions individuelles en donne 48. Le calcul des conjonctions extérieures retrouve les 36.

**Portée de la réfutation.** Réfutation de la composition systématique des marges individuelles pour une décision d’existence.

**Condition de réexamen.** Prouver une indépendance conditionnelle des prises ou conserver leur support conjoint.

[2026-11-28-plusieurs-fils-du-compteur.md](../../fiches/2026-11-28-plusieurs-fils-du-compteur.md) · [localiser_parite_multibranche.py](../../experiences/localiser_parite_multibranche.py) · [resumer_liaisons_parite.py](../../experiences/resumer_liaisons_parite.py) · [essai_parite_multibranche.py](../../experiences/essai_parite_multibranche.py) · [parite-multibranche.json](../../laboratoire/07_EXPERIMENTS/RESULTS/parite-multibranche.json)

## C-173 · Des marges cubiques toutes équitables suffisent, pour une sous-famille échangeable de fonctions réalisables au budget du calendrier, à garantir X≤1/16 aux grandes longueurs.

CYC-0017 · [C-173@1](CLAIM_LEDGER.md#c-173)

**Hypothèses.** DAG B₂ non uniformes, partage libre, constantes gratuites. F et G indépendantes uniformes sur les fonctions distinctes de Eₘ(n), avec remise. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ. Yᵢ=t₁₂ᵢ pour 3≤i≤k+2, J est le poids sur les ℓ coefficients disponibles. Prétendue implication pour le tirage uniforme dans une sous-famille, à c,β fixés. Échangeabilité des ℓ coefficients à pivots 1 et 2.

**Témoin.** c=1, β=1/4, n=52, m=104, J=25 et k=25. Le terme du deuxième niveau vaut 300/2401.

**Erreur constatée.** Fixer le poids total à son centre conserve des marges équitables et crée des corrélations par paires. Le nombre de paires est quadratique en k.

**Détecté par.** Calculer binom(k,2)b₂² dans collisions_cubiques.py pour les poids centraux, aux deux parités de n.

**Portée de la réfutation.** Implication par les marges sur des sous-familles réellement calculables. Le poids de ces fonctions au sein de Eₘ est inconnu.

**Condition de réexamen.** Obtenir une borne sur les corrélations de toute la boule, puis sur les ordres supérieurs.

[52-collisions-du-profil-cubique.md](../../fiches/52-collisions-du-profil-cubique.md) · [collisions_cubiques.py](../../laboratoire/07_EXPERIMENTS/collisions_cubiques.py) · [CYC-0017-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-ouverture.txt)

## C-174 · Sur toute sous-famille du budget exact stable par permutation des indices observés et translation de x₂, une somme de variations projetées tendant vers zéro entraîne un excès de collision cubique ≤1/16 à des longueurs arbitrairement grandes.

CYC-0017 · [C-174@1](CLAIM_LEDGER.md#c-174)

**Hypothèses.** DAG B₂ non uniformes, partage libre, constantes gratuites. F et G indépendantes uniformes sur les fonctions distinctes de Eₘ(n), avec remise. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ. Yᵢ=t₁₂ᵢ pour 3≤i≤k+2, J est le poids sur les ℓ coefficients disponibles. Sous-familles uniformes de Eₘ, support mixte plein, calendrier fixé du cycle. Les deux variations sont celles de C-145.

**Témoin.** c=1, β=1/4, n=52, m=104. α=1/65. Chaque variation vaut (1−2⁻²⁵)/65 tandis que X=(2²⁵−1)/4225.

**Erreur constatée.** Une petite masse excédentaire concentrée sur un profil peut dominer la somme des carrés pondérée par K.

**Détecté par.** Former les polynômes L_a(W)+x₁L_b(W) sur les k coordonnées cachées, distincts par leurs coefficients, et rejouer verification_pic dans collisions_cubiques.py.

**Portée de la réfutation.** Sépare le certificat de collision et la borne de variation sur une sélection de fonctions, sans fixer la loi de la boule entière.

**Condition de réexamen.** Pour une réciproque sur Eₘ, contrôler ses profils lourds ou sa masse restante à ces mêmes budgets.

[52-collisions-du-profil-cubique.md](../../fiches/52-collisions-du-profil-cubique.md) · [collisions_cubiques.py](../../laboratoire/07_EXPERIMENTS/collisions_cubiques.py) · [CYC-0017-ouverture.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-ouverture.txt)

## C-176 · Dans le modèle de glace testé, vérifier les quotas par oxygène et le bilan de chaque tranche des trois coordonnées suffit toujours à détecter la première observation qui interdit tout prolongement.

CYC-0016 · [C-176@1](CLAIM_LEDGER.md#c-176) · HYP-0016

**Hypothèses.** Tranches entières de cellules x, y ou k sur les graphes périodiques de CYC-0016, sans propagation itérée.

**Témoin.** Période 12, graine 20262337, lecture 263 : liaison 6429 au sens 1. Les sites 2927, 3214 et 3215 ont cinq sorties visibles, zéro entrée visible et trois liaisons frontalières cachées.

**Erreur constatée.** Aucune orientation des trois liaisons libres ne peut équilibrer les cinq sorties. Les sites et les tranches ne signalent une impossibilité qu'à la lecture 398.

**Détecté par.** Projection d'un témoin par parcours dirigé avant lecture, vérification directe de la coupure, puis décision indépendante par flot.

**Portée de la réfutation.** Bilans isolés par site et pour les 3n tranches spécifiées. La projection exacte de la CNF sur le petit bord et le flot restent exacts.

**Condition de réexamen.** Chercher des régions adaptées aux observations. Un chemin de retour décide si une liaison cachée est réversible une fois un prolongement construit.

`depot:CYC-0016/experience` · `depot:CYC-0016/audit` · [2026-11-28-glace-fleche-forcee.md](../../fiches/2026-11-28-glace-fleche-forcee.md) · [essai_glace.py](../../experiences/essai_glace.py) · [reseau_glace.py](../../experiences/reseau_glace.py) · [flot_glace.py](../../experiences/flot_glace.py) · [controle_glace.py](../../experiences/controle_glace.py) · [CYC-0016-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0016-glace.json) · [reponse.md](../../laboratoire/01_PROBLEM/cycle-0016/reponse.md) · [CYC-0016-audit.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

## C-182 · Les deux effectifs individuels et le nombre total de modèles suffisent toujours à décider s’il existe un double allumage.

CYC-0018 · [C-182@1](CLAIM_LEDGER.md#c-182)

**Hypothèses.** Deux sorties désignées distinctes d’une 3-CNF explicite. Promesse de satisfaisabilité et d’un décompte individuel exactement équilibré parmi les modèles complets. Calcul déterministe uniforme polynomial en la longueur binaire.

**Témoin.** Compiler (a) ∧ (b) ∧ (c) ∧ (a), puis remplacer la dernière occurrence par (¬a). Tables 1,7,7,1 et 0,8,8,0.

**Erreur constatée.** Les sommes des lignes et des colonnes ne déterminent pas la case 11.

**Détecté par.** Comparer les quatre histogrammes de sortie du programme lampes.py et la répartition certifiée dans Lean.

**Portée de la réfutation.** Décideurs qui n’observent que ces trois effectifs. Le résultat ne borne pas un algorithme qui lit la CNF.

**Condition de réexamen.** Ajouter une information sur la dépendance des deux sorties ou identifier une classe structurée où l’indépendance conditionnelle se démontre.

`depot:CYC-0018/demonstration` · `depot:CYC-0018/experience` · `depot:CYC-0018/journal-lean` · `depot:CYC-0018/audit` · [2026-11-28-deux-lampes-equilibrees.md](../../fiches/2026-11-28-deux-lampes-equilibrees.md)

## C-192 · Lorsqu’une autarcie privée de taille arbitraire expose un bloc OU/ET à deux branches, une composante obtenue en regroupant les ternaires par un seul littéral suffit toujours à retrouver un tel domaine.

CYC-0019 · [C-192@1](CLAIM_LEDGER.md#c-192)

**Hypothèses.** Mode additionnel à une ancre, suivi d’une validation de toutes les incidences sur le bord brut du bloc.

**Témoin.** 3-CNF de 899 clauses et 67 noms, bloc de 269 clauses au nœud 1643. Le vérificateur accepte les 25 noms fournis et efface 250 clauses.

**Erreur constatée.** Deux directions indépendantes propagent une valeur sur le plan entier, chaque couche prise isolément se réduit à des droites propres.

**Détecté par.** Rejouer tore.py et comparer les 188 domaines annoncés avec le domaine H certifié sur les clauses incidentes, puis contrôler les seize mots par DPLL.

**Portée de la réfutation.** Réfutation du choix de domaine à une seule ancre. Les formules sont satisfaisables et leurs supports à deux branches.

**Condition de réexamen.** Analyser les domaines exposés en combinant plusieurs couches, ainsi que leur coût de découverte quand leur nombre varie.

`depot:CYC-0019/demonstration` · `depot:CYC-0019/audit` · `depot:CYC-0019/critique` · [tore.py](../../laboratoire/07_EXPERIMENTS/CYC-0019/tore.py) · [tore.json](../../laboratoire/07_EXPERIMENTS/CYC-0019/tore.json) · [tore-5x5.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0019/tore-5x5.cnf) · [par_litteral.md](../../laboratoire/07_EXPERIMENTS/CYC-0019/par_litteral.md)

## C-199 · Pour toute boule Eₘ(n), X≤1/16 impose que l’énergie moyenne du profil sous translation d’une fonction tirée de cette boule soit au plus 1/16.

CYC-0017 · [C-199@1](CLAIM_LEDGER.md#c-199)

**Hypothèses.** Eₘ(n) uniforme sur les fonctions distinctes à n entrées réalisables en au plus m portes binaires générales, constantes gratuites et partage libre. ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ, A=|Eₘ(n)|. J est le poids des ℓ coefficients de x₁x₂zᵢ et Y leur préfixe de longueur k. Prétendue nécessité de la majoration du rapport A pour toute n≥4,m≥n, sans imposer le calendrier.

**Témoin.** E₄(4), 13 624 fonctions, quatre origines par fonction et un bit observé. Écart de variance 1592400/2900209.

**Erreur constatée.** Les biais d’orbites distinctes se compensent dans le mélange.

**Détecté par.** Rejouer poids_cubique_boule.py pour comparer les deux énergies rationnelles.

**Portée de la réfutation.** Réciproque pour les boules générales, avec un témoin hors calendrier. À n=52, une sous-famille au budget exact fournit aussi X=0 et des énergies maximales.

**Condition de réexamen.** Il faudrait borner la variance entre orbites dans la boule du calendrier pour transférer une réciproque à ce régime.

`depot:CYC-0017/demonstration` · [poids_cubique_boule.py](../../laboratoire/07_EXPERIMENTS/poids_cubique_boule.py) · [CYC-0017-poids.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-poids.txt) · `depot:CYC-0017/critique` · [CYC-0017-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0017-reponse.md) · `depot:CYC-0017/audit`

## C-202 · Il existe une constante C telle que toute image du compilateur de CYC-0018 de longueur N possède un découpage brut avec r+d≤C log₂(N+2).

CYC-0018 · [C-202@1](CLAIM_LEDGER.md#c-202)

**Hypothèses.** Montages promis de CYC-0018, lampes U et V imposées à 1. Fixation d’un ensemble de r variables, propagation des unités, séparation des composantes ; d est le maximum en pire branche du nombre de clauses non couvertes par un couplage maximum dans une composante.

**Témoin.** F_p contient la clause (x_i ou x_j) pour chaque paire i<j. Fixer les deux lampes à 1 et propager les unités restitue F_p.

**Erreur constatée.** La branche tout vrai de toute sélection conserve toutes les paires des interrupteurs libres dans une composante connexe.

**Détecté par.** Calcul du couplage sur la clique et contrôle effectif par garantie_quota.py.

**Portée de la réfutation.** Score brut avec propagation unitaire et séparation des composantes. La famille se décide facilement ; cette borne ne s’applique pas aux temps de tous les solveurs.

**Condition de réexamen.** Autoriser des réécritures certifiées, par exemple la contrainte de cardinalité reconnaissant toutes les paires, puis borner le coût de leur détection et de leur traitement simultané.

[2026-11-28-garantie-decoupage-et-quota.md](../../fiches/2026-11-28-garantie-decoupage-et-quota.md) · [garantie_quota.py](../../laboratoire/07_EXPERIMENTS/CYC-0018/garantie_quota.py) · [lampes.py](../../laboratoire/07_EXPERIMENTS/CYC-0018/lampes.py)

## C-205 · Après propagation des quotas locaux jusqu’à stabilisation, vérifier les trois familles de tranches suffit à détecter toute première extinction du modèle de glace périodique.

CYC-0020 · [C-205@1](CLAIM_LEDGER.md#c-205) · HYP-0020

**Hypothèses.** Graphe Ih idéal connu, bits indexés à partir de zéro, deux entrées et deux sorties par site, tranches de cellules à x, y ou k constant.

**Témoin.** Période 2. Les lectures 0=0, 4=1, 8=1, 12=0 laissent 16 orientations complètes. La lecture 16=0 les conserve toutes, 16=1 les élimine toutes.

**Erreur constatée.** Dix extrémités distinctes, zéro orientation déduite, six tranches acceptantes. La région {1,2,4,7,8,11,13,14} a cinq sorties fixées et trois liaisons libres.

**Détecté par.** Flot, dénombrement exhaustif et frontière sortante 0,4,8,12,16, sans entrée fixée, avec 20,24,28 libres.

**Portée de la réfutation.** Premier écart après les 75 cas archivés dans ce bilan. Aucune minimalité parmi les masques ou les régions arbitraires n’est établie.

**Condition de réexamen.** Ajouter au test les coupures générales en tenant compte des liaisons encore libres.

`depot:CYC-0020/experience` · `depot:CYC-0020/demonstration` · `depot:CYC-0020/audit` · [2026-11-28-glace-apres-propagation.md](../../fiches/2026-11-28-glace-apres-propagation.md) · [essai_propagation_glace.py](../../experiences/essai_propagation_glace.py) · [propagation_glace.py](../../experiences/propagation_glace.py) · [temoin_glace_periode_deux.py](../../experiences/temoin_glace_periode_deux.py) · [CYC-0020-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0020-glace.json)

## C-207 · Le plan construit par cette version du solveur par quotas respecte le budget C = 1 pour toute CNF.

CYC-0018 · [C-207@1](CLAIM_LEDGER.md#c-207)

**Hypothèses.** Implémentation Python et entrées décrites dans la fiche du solveur. Prolongement logiciel du cycle sur le montage à deux lampes.

**Témoin.** Dix lampes sur un cercle. Pour chaque lampe, une clause positive porte sur elle et les deux suivantes, indices pris modulo dix.

**Erreur constatée.** Chaque lampe figure dans trois quotas ordinaires et la préparation la classe parmi les variables à fixer.

**Détecté par.** La campagne_budget du banc vérifie N = 129, k = 10, limite = 7 et INCONNU sans feuille visitée.

**Portée de la réfutation.** Le choix de regroupement et de branchement de cette version, à exposant un.

**Condition de réexamen.** Réessayer le cercle si la propagation ou le choix des variables est modifié. Une affirmation uniforme demanderait aussi une preuve sur toutes les formules.

[solveur_quotas.py](../../experiences/solveur_quotas.py) · [contraintes_quotas.py](../../experiences/contraintes_quotas.py) · [orientation_quotas.py](../../experiences/orientation_quotas.py) · [essai_solveur_quotas.py](../../experiences/essai_solveur_quotas.py) · [solveur-quotas.json](../../laboratoire/07_EXPERIMENTS/RESULTS/solveur-quotas.json) · [2026-11-28-solveur-quotas-et-branchements.md](../../fiches/2026-11-28-solveur-quotas-et-branchements.md)

## C-211 · Pour tout n≥4, m≥n, le respect du seuil 16k(U₀−U₁)²≤A² implique U₀+U₁≤A/(4√k).

CYC-0022 · [C-211@1](CLAIM_LEDGER.md#c-211)

**Hypothèses.** Boule Eₘ(n) des fonctions distinctes sur n≥4 entrées, un circuit DAG à au plus m portes binaires générales, partage libre, constantes et sortie sur un fil gratuites. k=⌊(n−2)/2⌋. F uniforme et t=[x₁x₂x₃]F. Prétendue nécessité du critère par le nombre total des fonctions non appariées, y compris les budgets finis hors calendrier.

**Témoin.** n=m=4, k=1, A/4=3 406, |U₀−U₁|=3 096, U₀+U₁=7 580.

**Erreur constatée.** La valeur absolue de la somme signée peut être inférieure au seuil avec une grande masse des deux signes.

**Détecté par.** Énumérer les 13 624 tables distinctes, appliquer le masque 0x8080 et compter chaque signe parmi les partenaires absents.

**Portée de la réfutation.** Réciproque pour tous les budgets m≥n. Le point n=m=4 est hors du calendrier asymptotique.

**Condition de réexamen.** Limiter la majoration proposée à des longueurs du calendrier et borner les deux masses ou leurs compensations.

[2026-11-28-biais-cubique-et-paires.md](../../fiches/2026-11-28-biais-cubique-et-paires.md) · [biais_cubique_frontiere.py](../../laboratoire/07_EXPERIMENTS/biais_cubique_frontiere.py) · [CYC-0022-frontiere.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-frontiere.txt)

## C-215 · Le repéreur direct retrouve encore les 25 auxiliaires après tout ajout d’une clause impliquée au masque ternaire qui conserve une autarcie de ce domaine.

CYC-0021 · [C-215@1](CLAIM_LEDGER.md#c-215)

**Hypothèses.** Renforcement de la découverte par le noyau d’incidence appliqué au masque de 1 592 clauses.

**Témoin.** M4 et la ternaire (−1, 7, 11), soit 1 593 clauses.

**Erreur constatée.** Ce support rencontre le domaine en un seul nom et rend le noyau nul.

**Détecté par.** Contre-épreuve de la direction et reproduction indépendante par crit21 et audit21.

**Portée de la réfutation.** Limite de la règle directe après un ajout impliqué. La conservation des modèles et une autarcie signée subsistent.

**Condition de réexamen.** Une proposition de domaine tolérant une ligne impaire peut être certifiée sur la formule complète. La variante à une omission est éprouvée en C-216.

`depot:CYC-0021/demonstration` · `depot:CYC-0021/audit` · [omission.json](../../laboratoire/07_EXPERIMENTS/CYC-0021/omission.json)

## C-219 · À tous n≥4 et m≥n où le biais respecte le seuil de C-208, les huit mintermes des trois premières entrées permettent un couplage laissant au plus A/(4√k) fonctions non appariées.

CYC-0022 · [C-219@1](CLAIM_LEDGER.md#c-219)

**Hypothèses.** Eₘ(n) des fonctions distinctes en base B₂, constantes gratuites, taille totale en portes et partage libre. t est le coefficient x₁x₂x₃, k=⌊(n−2)/2⌋ et A=|Eₘ(n)|. Les masques modifient seulement la fonction des trois premières entrées ajoutée par XOR.

**Témoin.** Boule complète E₄(4), 13 624 fonctions. Couverture de 5 024 sommets pour les huit mintermes.

**Erreur constatée.** La contrainte de déplacer un seul bit de la table à trois entrées limite le nombre de paires disjointes.

**Détecté par.** Rejouer les couplages et vérifier la couverture sur toutes les arêtes.

**Portée de la réfutation.** Énoncé pour tout budget m≥n. Ce point est hors calendrier de C-208.

**Condition de réexamen.** Établir une borne en proportion propre au calendrier, ou élargir les corrections et contrôler les classes où elles échouent.

[2026-11-28-couplage-par-masques-cubiques.md](../../fiches/2026-11-28-couplage-par-masques-cubiques.md) · [couplage_masques_cubiques.py](../../laboratoire/07_EXPERIMENTS/couplage_masques_cubiques.py) · [CYC-0022-couplages.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-couplages.json) · `depot:CYC-0022/spec`

## C-222 · Le mode borné par défaut, enrichi de l'élimination à deux voisins et des trois réglages directs, décide toute 3-CNF.

CYC-0024 · [C-222@1](CLAIM_LEDGER.md#c-222)

**Hypothèses.** Version v2 du solveur de quotas et d'élimination, exposant un. Le mode exact est étudié séparément.

**Témoin.** Dix lampes sur un cercle. Chaque trio doit contenir les deux valeurs. Exiger de plus qu'une des lampes 1, 4 et 7 soit vraie. Les lampes impaires allumées forment un témoin.

**Erreur constatée.** Les deux signes apparaissent pour chaque lampe. Le plan de flot dépasse le plafond et chaque coupure candidate laisse une obstruction à l'élimination à deux voisins.

**Détecté par.** Rejouer campagne_limites dans experiences/essai_deux_voisins.py. Confronter INCONNU en mode borné, SAT en mode exact et 101 modèles par énumération.

**Portée de la réfutation.** Budget et mécanismes de la version v2, sur une entrée avec une règle transversale en plus des règles locales.

**Condition de réexamen.** Réessayer après ajout d'une nouvelle famille de certificats ou d'un traitement des règles transversales. Une garantie universelle requiert une preuve de correction et de coût pour toutes les entrées.

[elimination_deux_voisins.py](../../experiences/elimination_deux_voisins.py) · [solveur_quotas.py](../../experiences/solveur_quotas.py) · [essai_deux_voisins.py](../../experiences/essai_deux_voisins.py) · [2026-11-28-deux-voisins-apres-coupure.md](../../fiches/2026-11-28-deux-voisins-apres-coupure.md) · [deux-voisins-v2.json](../../laboratoire/07_EXPERIMENTS/RESULTS/deux-voisins-v2.json)

## C-224 · Avec la règle qui garde toutes les paires prouvées, poursuivre la réinjection des binaires jusqu’au point fixe conserve le domaine de 25 noms découvert dès le premier passage sur le tore.

CYC-0025 · [C-224@1](CLAIM_LEDGER.md#c-224)

**Hypothèses.** Règle initialement gelée de CYC-0025, sur le DIMACS ternaire historique.

**Témoin.** DIMACS entièrement ternaire, 1 592 clauses et 71 noms. Au premier passage H est certifié.

**Erreur constatée.** Le second passage ajoute 111 paires vraies. Les paires contenant un seul auxiliaire avec un littéral forcé rendent la matrice de rang maximal.

**Détecté par.** Campagne de la direction, critique et réponse avec ablation des unités 4 et 7.

**Portée de la réfutation.** Échec de la saturation des paires dans la vue initiale. La validité logique des paires demeure établie.

**Condition de réexamen.** Sonder les unités et ne conserver que les sous-clauses minimales pour l’inclusion.

`depot:CYC-0025/demonstration` · `depot:CYC-0025/audit` · [campagne.json](../../laboratoire/07_EXPERIMENTS/CYC-0025/campagne.json)

## C-227 · Après extension conservatrice du tore par des variables fraîches, tout ajout impliqué conservant une autarcie sur H laisse H parmi les domaines proposés par la variante minimale.

CYC-0025 · [C-227@1](CLAIM_LEDGER.md#c-227)

**Hypothèses.** Extension conservant la projection sur tous les anciens noms, suivie d’un ajout impliqué par cette extension.

**Témoin.** Tore et gadget de quatre clauses sur quatre noms frais, puis ternaire (72,73,11), soit 1 597 clauses.

**Erreur constatée.** La réfutation de 72∨73 nécessite de voir une 2-CNF sans unités contradictoire. La sonde unitaire échoue même au point fixe et la vue garde une ligne impaire.

**Détecté par.** Campagne, démonstration et audit indépendant. La nouvelle clause est impliquée après ajout du gadget.

**Portée de la réfutation.** Réfute la stabilité sur les extensions conservatrices avec un décor frais contraint. La garantie sur l’alphabet initial et les ajouts déjà impliqués par la base subsiste.

**Condition de réexamen.** Tester les contradictions de la partie binaire après une sonde, puis contrôler la vue et le certificat sur les clauses initiales.

`depot:CYC-0025/demonstration` · `depot:CYC-0025/audit` · `depot:CYC-0025/experience` · [tore-1597.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0025/tore-1597.cnf)

## C-229 · Pour toute période paire assez grande, la propagation suivie des tranches historiques, de la quatrième coupe de parité et de chacune des tranches de j détecte toutes les prescriptions incompatibles.

CYC-0026 · [C-229@1](CLAIM_LEDGER.md#c-229)

**Hypothèses.** Réseau périodique de glace Ih idéale défini dans le dépôt, périodes paires n ≥ 4, propagation au point fixe, compensation séparée de chaque bord testé.

**Témoin.** En période quatre, 4=0, 16=0, 23=1, 25=0, 68=1, 80=1, 85=1, 151=0. Région R = {3,9,10,11,34,40,42,43}. Les coordonnées du motif le transportent à toute période paire n ≥ 4.

**Erreur constatée.** Les bilans des coupes testées tolèrent séparément ces observations. La frontière de R ne dispose que de six liaisons libres pour huit sorties imposées.

**Détecté par.** Comptage des entrées et sorties imposées au bord de R, puis contrôle par flot exact.

**Portée de la réfutation.** Filtres par tranches à indice fixé x, y, k et j, et parité de j, après fermeture locale. Le résultat de CYC-0023 en période deux est conservé.

**Condition de réexamen.** Pour une famille enrichie de coupes, préciser les régions effectivement testées et vérifier si le bord de R ou un certificat équivalent y est détecté.

`depot:CYC-0026/demonstration` · `depot:CYC-0026/experience` · `depot:CYC-0026/audit` · [glace_motif_transportable.py](../../experiences/glace_motif_transportable.py) · [CYC-0026-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0026-glace.json)

## C-237 · Sur toute sous-famille uniforme de Eₘ(n) stable par permutations et translations des entrées, un biais marginal cubique nul entraîne X≤1/16 pour le profil de k coordonnées, à toute grande longueur du calendrier.

CYC-0022 · [C-237@1](CLAIM_LEDGER.md#c-237)

**Hypothèses.** Fonctions distinctes calculables en base B₂, DAG non uniformes avec partage, sorties et constantes gratuites. Vᵣ=|Eᵣ(n)|, t=[x₁x₂x₃]F, Dᵣ est la somme de (−1)^t dans la boule. k=⌊(n−2)/2⌋. Proposition pour des lois restreintes. X=2ᵏ Pr[Y(F)=Y(G)]−1 pour deux tirages indépendants avec remise.

**Témoin.** n≥6, les deux cosets des quadratiques et de la fonction symétrique élémentaire e₃ sont équiprobables dans H. Le budget polynomial d’inclusion est disponible finalement pour chaque (c,β) fixé.

**Erreur constatée.** Le rang un ne détecte pas les corrélations entre les coordonnées. Les deux profils sont équiprobables quel que soit k≥2.

**Détecté par.** Calculer les deux images de Y et la probabilité de collision 1/2 des tirages indépendants dans H.

**Portée de la réfutation.** Contre-exemple sur une loi uniforme restreinte et symétrique. Pour la loi de toute la boule, aucune réciproque n’est tranchée ainsi. Pour k=1 on a X=B².

**Condition de réexamen.** Pour une réciproque sur Eₘ(n), obtenir un contrôle quantitatif des parités de rang supérieur aux mêmes longueurs.

`depot:CYC-0022/critique` · [CYC-0022-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0022-reponse.md) · `depot:CYC-0022/demonstration` · `depot:CYC-0022/audit`

## C-243 · À toute longueur recevable du calendrier, sur la sous-famille f⊕qπ à noyau de quatre entrées, dès que le passage adjacent est non vide, son solde rapporté à son propre nombre de paires est au plus 1/(24√k) en valeur absolue.

CYC-0027 · [C-243@1](CLAIM_LEDGER.md#c-243)

**Hypothèses.** Fonctions distinctes calculées par des DAG non uniformes, portes B₂, constantes gratuites, profondeur et partage libres. s est la taille minimale, T ajoute x₁x₂x₃, t est son coefficient. P_b compte les extrémités intérieures de bit b aux tailles (M,M+1), Δ₀₁=P₀−P₁, V_M=|E_M(n)|. Assertion sur la loi renormalisée parmi les paires adjacentes de cette sous-famille. La conjecture du cycle utilise un autre dénominateur et des longueurs arbitrairement grandes.

**Témoin.** c=1, β=1/4, n=M=49. Les deux orientations ont 2 896 et 1 584 noyaux admissibles, prolongés chacun par B₄₅ partitions.

**Erreur constatée.** Renormaliser par la sous-famille supprime sa masse réelle dans la boule. Le déséquilibre des noyaux de coefficient quartique zéro survit aux prolongements.

**Détecté par.** Vérifier les tailles minimales 4 et 5, la parité des tables et la loi additive sous les restrictions de variables.

**Portée de la réfutation.** Seuil conditionnel prétendu à chaque longueur ; le témoin ne réfute pas le lemme asymptotique de CYC-0027.

**Condition de réexamen.** Borner les orientations du complément avec le dénominateur V_M et traiter les grandes longueurs au bon rayon.

[2026-11-28-orientations-49-50.md](../../fiches/2026-11-28-orientations-49-50.md) · [orientations_tailles_adjacentes.py](../../laboratoire/07_EXPERIMENTS/orientations_tailles_adjacentes.py) · [CYC-0027-orientations.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-orientations.txt)

## C-247 · Toute extension ternaire fraîche conservant les modèles anciens par projection et l’autarcie de H permet à la sonde du résidu binaire de découvrir H.

CYC-0028 · [C-247@1](CLAIM_LEDGER.md#c-247)

**Hypothèses.** Tore historique, extension fraîche avec une jonction impliquée à un auxiliaire, sonde de CYC-0028 au point fixe.

**Témoin.** DIMACS à 1 605 clauses. Les 251 occurrences sont certifiées sur H fourni dans trois présentations.

**Erreur constatée.** La contradiction sémantique de deux XOR partageant une sortie échappe à la conjonction binaire résiduelle. L’indicatrice de H sort du noyau.

**Détecté par.** Équipe C en exploration indépendante, confirmée par la critique, le rejeu du détecteur et l’audit.

**Portée de la réfutation.** Échec de cette sonde sur une extension fraîche ternaire hors famille binaire. La projection visible et le témoin brut persistent.

**Condition de réexamen.** Exhiber un critère polynomial qui expose la contradiction des deux parités, puis prouver la survie de H dans la vue enrichie.

`depot:CYC-0028/demonstration` · `depot:CYC-0028/audit` · [tore-1605.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0028/tore-1605.cnf) · [adverse.json](../../laboratoire/07_EXPERIMENTS/CYC-0028/adverse.json) · `depot:CYC-0028/critique`

## C-254 · Pour tout n≥4 et M≥n, le solde du passage de M à M+1 dans la boule entière vérifie 576kΔ²≤V_M².

CYC-0027 · [C-254@1](CLAIM_LEDGER.md#c-254)

**Hypothèses.** Fonctions distinctes sur n≥4 entrées, DAG en base B₂, partage et constantes gratuits. T ajoute le monôme x₁x₂x₃. S est la population de tailles minimales (M,M+1). Δ=P₀−P₁ y compte le signe donné par le coefficient cubique de l’extrémité intérieure. V_M est le cardinal de la boule entière. Extension universelle à des rayons et longueurs pouvant être hors calendrier.

**Témoin.** n=M=4. La boule a 13 624 fonctions et le passage 2 896 extrémités positives et 1 584 négatives.

**Erreur constatée.** Les 128 classes de forte corrélation ont 102 soldes strictement positifs et 26 nuls. Leur contribution normalisée excède le seuil.

**Détecté par.** Recalcul indépendant des minima 4 et 5, puis dénombrement des huit mintermes dans le cube des octets.

**Portée de la réfutation.** Contre-exemple à une borne uniforme à tous n≥4 et rayons M≥n. Le couple de paramètres et la suite de longueurs exigés pour réfuter C-238 manquent.

**Condition de réexamen.** Revenir aux rayons prescrits M(n) et estimer la somme signée des classes de forte corrélation à des longueurs arbitrairement grandes de chaque couple fixé.

`depot:CYC-0027/demonstration` · `depot:CYC-0027/experience` · [classes_passage_adjacent.py](../../laboratoire/07_EXPERIMENTS/classes_passage_adjacent.py) · [CYC-0027-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt) · `depot:CYC-0027/critique` · [CYC-0027-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0027-reponse.md) · `depot:CYC-0027/audit`

## C-258 · Le masque intégral du prototype CYC-0029 construit toujours un nombre polynomial d'états sur les cercles satisfaisables.

CYC-0029 · [C-258@1](CLAIM_LEDGER.md#c-258)

**Hypothèses.** Version qui conserve jusqu'à la fermeture un bit par clause supplémentaire. Le sens porte sur ce prototype.

**Témoin.** 6t lampes par paires et t clauses positives sur des triplets disjoints de premiers membres.

**Erreur constatée.** Le masque conserve les obligations déjà décidées et ne rejette les clauses non satisfaites qu'à la fermeture.

**Détecté par.** Compter les masques de la dernière couche ou reconstruire chaque vecteur en affectant chaque triplet à son bit et les compagnons aux valeurs opposées.

**Portée de la réfutation.** Mémoire du masque intégral sur ce témoin, aucune borne inférieure sur tous les algorithmes.

**Condition de réexamen.** Tester une mise à jour qui oublie chaque clause après sa dernière occurrence et réévaluer sur des ordres mélangés.

`depot:CYC-0029/demonstration` · `depot:CYC-0029/audit` · [cercle.py](../../laboratoire/07_EXPERIMENTS/CYC-0029/cercle.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0029/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0029/mesures.json) · [2026-11-28-cercle-cache-et-regles-transversales.md](../../fiches/2026-11-28-cercle-cache-et-regles-transversales.md)

## C-261 · CYC-0028 retrouve H pour toute attribution des pas autorisée dans le texte de CYC-0019, même sans fixer les ancres des directions de base.

CYC-0030 · [C-261@1](CLAIM_LEDGER.md#c-261)

**Hypothèses.** Fichier entier, projection et autarcie préservées, pas distincts incluant les deux vecteurs de base, sonde et matrice minimales de CYC-0028.

**Témoin.** À n=3,p=11, les huit ancres non forcées portent (j,0), les deux forcées (0,1) et (0,2). H fourni vérifie 1 211 occurrences.

**Erreur constatée.** La réduction aux unités fait disparaître les couches de la seconde direction. H se scinde en onze classes.

**Détecté par.** Direction du cycle, équipes de confrontation, contre-calcul de la critique et comparaison sur DIMACS complet.

**Portée de la réfutation.** Échec de la découverte minimale pour certains pas autorisés dans le texte. Le générateur attribue les deux pas de base aux premières données et échappe à cet échec.

**Condition de réexamen.** Préserver deux directions indépendantes dans la matrice. La variante de CYC-0030 le réalise en conservant entière une clause qui contient une unité acquise.

`depot:CYC-0030/demonstration` · `depot:CYC-0030/audit` · [directions.py](../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.py) · [directions.json](../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.json) · [tore-11x11-pas-paralleles.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0030/tore-11x11-pas-paralleles.cnf)

## C-264 · Pour chaque c≥1 et 0<β≤1/4 fixés, à des longueurs arbitrairement grandes du calendrier il existe des appariements internes maximaux tels que toute source F vérifie m(F)≤q/(6√k).

CYC-0031 · [C-264@1](CLAIM_LEDGER.md#c-264)

**Hypothèses.** Fonctions distinctes à n entrées en DAG B₂, constantes gratuites, partage et profondeur libres. V_M est le cardinal de la boule entière. Au rayon M(n) de C-238, q=binom(n,3), k=⌊(n−2)/2⌋, τ=1/(48√k). Pour chaque triple et classe haute, un appariement interne maximal laisse |C_R| arêtes et J en est la somme pour un triple. m(F) compte les étiquettes (triple,minterme) restantes de source F. Plafond ponctuel proposé comme condition suffisante après C-255.

**Témoin.** Pour (c,β)=(1,1/4), vingt contrôles et respectivement neuf et dix entrées fictives certifient 3 420 et 3 800 incidences. Pour tous c,β fixés et tout n assez grand, prendre b=d=⌊n/5⌋ et un fond sur n−2b entrées de coût M−b.

**Erreur constatée.** Les classes de deux contrôles et un fictif ont ρ=1. Une correction impaire rend le fictif essentiel et impose au moins M+1 portes. Les deux arêtes certifiées sont impossibles à annuler.

**Détecté par.** Vérifier trois restrictions au-dessus de la fonction résiduelle et les deux réalisations xy(K⊕ℓ). Comparer 36k[b(b−1)d]² à q².

**Portée de la réfutation.** Contre-exemple à la borne uniforme par source à des longueurs arbitrairement grandes de chaque couple, indépendamment de tout choix d’appariement. Ni la moyenne totale ni C-238 ne sont réfutées.

**Condition de réexamen.** Estimer le surplus des exceptions hors des populations déjà bornées, ou leur somme signée pondérée au rayon prescrit.

[CYC-0031-plafond.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0031-plafond.md) · `depot:CYC-0031/demonstration` · `depot:CYC-0031/experience` · `depot:CYC-0031/critique` · `depot:CYC-0031/audit` · `depot:CYC-0027/audit`

## C-271 · Toute translation des valeurs des entrées préserve la taille minimale de toute fonction, y compris aux coûts zéro et un.

CYC-0031 · [C-271@1](CLAIM_LEDGER.md#c-271)

**Hypothèses.** Fonctions distinctes à n entrées en DAG B₂, constantes gratuites, partage et profondeur libres. V_M est le cardinal de la boule entière. Au rayon M(n) de C-238, q=binom(n,3), k=⌊(n−2)/2⌋, τ=1/(48√k). Pour chaque triple et classe haute, un appariement interne maximal laisse |C_R| arêtes et J en est la somme pour un triple. m(F) compte les étiquettes (triple,minterme) restantes de source F. Même modèle avec sortie sur un fil primaire gratuitement et complément de fil primaire non gratuit.

**Témoin.** Les tables x₁ et ¬x₁ sont translatées l’une de l’autre. Le premier coût est zéro et le second un.

**Erreur constatée.** Le complément du fil primaire en sortie n’est pas gratuit.

**Détecté par.** Lister les sorties de circuits sans porte et réaliser ¬x₁ en une table binaire.

**Portée de la réfutation.** Réfutation de la conservation de tous les coûts sous toute translation, jusque dans la couche zéro. Le transport de K_p et des couches M,M+1 du cycle reste démontré.

**Condition de réexamen.** Restreindre la conservation exacte aux fonctions dépendant d’au moins deux entrées, ou transporter les boules de rayon au moins un et en déduire la stabilité des couches de coût au moins deux.

`depot:CYC-0031/demonstration` · `depot:CYC-0031/critique` · [CYC-0031-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0031-reponse.md) · `depot:CYC-0031/formalisation` · `depot:CYC-0031/audit`

## C-274 · Les tailles individuelles et toutes les intersections étiquetées par paires déterminent toujours le verdict SAT ou UNSAT sur le cercle pur.

CYC-0032 · [C-274@1](CLAIM_LEDGER.md#c-274) · HYP-0033

**Hypothèses.** États des lampes dans un ordre circulaire donné, n≥5, sans trio monochrome consécutif, et clauses signées sur trois lampes distinctes.

**Témoin.** Six lampes, sept clauses communes, événement 8 égal à 125/000 pour U ou 346/011 pour S. U ne laisse aucun mot ; S laisse 001001.

**Erreur constatée.** Les comptes d’ordres un et deux oublient si les événements 6,7,8 se rencontrent au même point. L’intersection triple contient 001101 dans U et est vide dans S.

**Détecté par.** A, B, C ont proposé des témoins ; banc de B, contradiction de D, audit indépendant de E.

**Portée de la réfutation.** Réfute les décideurs recevant uniquement (n,N,b,G), même avec arithmétique et temps illimités. Aucune borne sur une procédure qui lit les clauses.

**Condition de réexamen.** Ajouter un test ciblé d’ordre trois ou d’autres observations conditionnelles sur les lampes.

`depot:CYC-0032/demonstration` · `depot:CYC-0032/audit` · [recouvrements.py](../../laboratoire/07_EXPERIMENTS/CYC-0032/recouvrements.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0032/mesures.json) · [2026-11-28-cercle-et-trio-de-regles.md](../../fiches/2026-11-28-cercle-et-trio-de-regles.md)

## C-276 · Toute clause binaire impliquée préserve la découverte de H par la variante structurelle de CYC-0030 sur le tore à pas parallèles.

CYC-0033 · [C-276@1](CLAIM_LEDGER.md#c-276)

**Hypothèses.** Tore à 121 noms cachés et 9 884 occurrences, suivies d’une binaire impliquée. La conclusion testée concerne la découverte, au-delà de la famille gardée d’origine.

**Témoin.** Tore fixe de 9 885 occurrences, dernière clause (4,11), impliquée puisque l’original force 4.

**Erreur constatée.** Une ligne de matrice redondante pour la logique booléenne change le noyau d’incidence : le rang passe de 262 à 263.

**Détecté par.** Référence de CYC-0033 et contrôle indépendant des deux saturations et des profils dans l’audit.

**Portée de la réfutation.** Ajout impliqué hors de la promesse de construction de CYC-0030. La perte touche la découverte structurelle et préserve le témoin d’autarcie ainsi que la relation visible.

**Condition de réexamen.** Contrôler comment chaque nouvelle ligne agit sur l’indicatrice et les coordonnées avant d’élargir la promesse. La série en taille est close.

`depot:CYC-0033/audit` · [tore-9885.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0033/tore-9885.cnf) · [reference_tore.json](../../laboratoire/07_EXPERIMENTS/CYC-0033/reference_tore.json) · [CYC-0033-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0033-reponse.md)

## C-282 · Si chacun des quatre trios d’un quartet de règles peut être violé simultanément sur le cercle, les quatre règles peuvent être violées ensemble.

CYC-0035 · [C-282@1](CLAIM_LEDGER.md#c-282) · HYP-0037

**Hypothèses.** Cercle d’ordre explicite, n≥5, avec clauses signées de taille trois sur trois lampes distinctes.

**Témoin.** n=10 : (1,8,-10), (2,8,-10), (-4,8,-10), (-5,8,-10). Tailles triples dans l’ordre lexicographique 5,3,2,1, quadruple vide.

**Erreur constatée.** Les témoins des différents triples n’ont pas obligatoirement le même prolongement. Les lampes 1 et 2 à zéro forcent 3 à un ; les lampes 4 et 5 à un forcent 3 à zéro.

**Détecté par.** Témoin d’Astra35E, recoupé par D, repris dans la preuve et testé par le banc de B.

**Portée de la réfutation.** Réfute l’implication entre positivités. Elle ne réfute pas une méthode lisant les signes, les fixations ou d’autres statistiques numériques.

**Condition de réexamen.** Établir une propriété supplémentaire du groupe qui garantit un prolongement commun ou compter les fixations concernées.

`depot:CYC-0035/demonstration` · `depot:CYC-0035/audit` · [groupes.py](../../laboratoire/07_EXPERIMENTS/CYC-0035/groupes.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0035/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0035/mesures.json) · [2026-11-28-quatre-regles-et-deux-lampes-communes.md](../../fiches/2026-11-28-quatre-regles-et-deux-lampes-communes.md)

## C-285 · Pour tous n≥4 et M≥n, chaque degré du complément a un solde par minterme positif ou nul.

CYC-0034 · [C-285@1](CLAIM_LEDGER.md#c-285)

**Hypothèses.** DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. Toute longueur et tout rayon, y compris hors calendrier.

**Témoin.** Au degré 1, 96 poids +1, 96 poids 0 et 672 poids −1 : −576/8=−72.

**Erreur constatée.** La stabilité d’une strate identifie les huit adresses. Elle n’oblige pas l’équilibre ou la positivité des parités.

**Détecté par.** Comparer l’observation directe au minterme et j fois la somme des poids divisée par huit.

**Portée de la réfutation.** Réfutation finie de la positivité universelle de tous les degrés. Elle ne décide aucun seuil du calendrier.

**Condition de réexamen.** Conserver les deux signes et majorer le résidu au vrai rayon M(n).

[CYC-0034-reperes.md](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-reperes.md) · `depot:CYC-0034/experience` · [CYC-0034-degres.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-degres.txt) · `depot:CYC-0034/demonstration` · `depot:CYC-0034/audit`

## C-286 · Pour chaque couple c,β fixé, il existe des longueurs arbitrairement grandes et, à chacune, un système d’appariements internes maximaux tel que toute source sans contrôle direct vérifie m(F)≤binom(n,3)/(6√k).

CYC-0034 · [C-286@1](CLAIM_LEDGER.md#c-286)

**Hypothèses.** DAG non uniformes B₂, fan-out et profondeur libres, V_M volume de fonctions distinctes de taille au plus M. S_M est la couche exacte ; D=S_M privé des sources K_p ayant au moins p contrôles directs. Triple de pivots fixé. Le degré brut j compte les huit adresses menant exactement de M à M+1 ; w est la parité signée moyenne de la face. Le plafond est ici imposé à toutes les sources dépourvues de contrôle.

**Témoin.** Deux blocs non constants disjoints, dont la greffe uv. Avec b=20 contrôles masqués, 3420 et 3800 incidences garanties à 49 et 52. Finalement b=d=⌊n/5⌋ à chaque couple fixé.

**Erreur constatée.** Les contrôles dans P assurent la pureté des sources en une classe de trois pivots. L’autre bloc fait disparaître toutes les coordonnées canalisantes de F.

**Détecté par.** Fixer u=1, v=0 puis réduire les trois pivots. Calculer les 128 corrections impaires et les deux circuits atteignant la couche cible.

**Portée de la réfutation.** Échec du plafond individuel à toute grande longueur du couple, pour toute famille d’appariements. C-238 concerne une autre quantité populationnelle.

**Condition de réexamen.** Mesurer le solde signé des sources restantes et conserver les classes de degrés élevés et des deux parités.

[CYC-0034-greffe.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0034-greffe.md) · `depot:CYC-0034/demonstration` · `depot:CYC-0034/experience` · [solde_complement_degres.py](../../laboratoire/07_EXPERIMENTS/solde_complement_degres.py) · [CYC-0034-degres.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-degres.txt) · `depot:CYC-0034/critique` · `depot:CYC-0034/audit`

## C-295 · Le critère des tranches équilibrées s’applique encore après suppression de n’importe quelle implication gardée de l’anneau.

CYC-0036 · [C-295@1](CLAIM_LEDGER.md#c-295)

**Hypothèses.** Extension proposée hors de la famille des cycles complets.

**Témoin.** Cycle à quatre ports et trois couples après suppression de (1,-9,11).

**Erreur constatée.** La composante faible ne garantit plus l’existence d’un chemin retour le long du cycle.

**Détecté par.** Tomographie refusée sur le défaut de degré. Huit réglages et énumération exhaustive trouvent 010 admis.

**Portée de la réfutation.** Une généralisation à la suppression d’un maillon échoue pour le raccourci testé.

**Condition de réexamen.** Utiliser les implications orientées entre composantes pour projeter des tranches non équilibrées.

`depot:CYC-0036/audit` · [oracle.py](../../laboratoire/07_EXPERIMENTS/CYC-0036/oracle.py) · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0036/oracle.json)

## C-299 · Tous les réglages admissibles des ports impairs d’un cercle ont le même nombre de prolongements sur les autres lampes.

CYC-0037 · [C-299@1](CLAIM_LEDGER.md#c-299) · HYP-0040

**Hypothèses.** Cercle explicite de n≥5 lampes étiquetées, sans trois voisines de même valeur, avec t clauses signées à trois variables distinctes de supports mutuellement disjoints.

**Témoin.** Clause (1,3,5). Les ports 111 ont un seul prolongement et les ports 100 en ont trois. Les six motifs mixtes ont chacun trois prolongements.

**Erreur constatée.** Les fenêtres qui traversent les positions intermédiaires dépendent des valeurs voisines des ports. Une construction d’un prolongement par complément ne prouve pas son unicité.

**Détecté par.** Explorations A/B/C, contrôles indépendants D/E et énumération directe.

**Portée de la réfutation.** Réfute l’uniformité des fibres de projection pour ces clauses et ce cercle, pas l’existence d’un prolongement pour chaque réglage de ports.

**Condition de réexamen.** Prouver une égalité des poids sur une sous-famille ou conserver les multiplicités exactes par transfert.

`depot:CYC-0037/demonstration` · `depot:CYC-0037/audit` · [cercle.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/cercle.py) · [emboites.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/emboites.py) · [essai.py](../../laboratoire/07_EXPERIMENTS/CYC-0037/essai.py) · [mesures.json](../../laboratoire/07_EXPERIMENTS/CYC-0037/mesures.json) · [2026-11-28-blocs-disjoints-trouver-et-compter.md](../../fiches/2026-11-28-blocs-disjoints-trouver-et-compter.md)

## C-301 · Le localiseur historique de CYC-0036 conserve les indices exacts de l’anneau lorsqu’une variable extérieure reçoit une copie fraîche.

CYC-0038 · [C-301@1](CLAIM_LEDGER.md#c-301)

**Hypothèses.** Extension au-delà de la promesse du cycle précédent, copie présentée par deux binaires.

**Témoin.** Fichier à 921 clauses avec y₁=z ou, séparément, x₂=z.

**Erreur constatée.** La présence privée dans une binaire ne désigne plus exclusivement les privés de l’anneau.

**Détecté par.** Appel inchangé de CYC-0036 sur toute la formule, avec les seuls ports publics.

**Portée de la réfutation.** Refus sur la copie d’état, acceptation d’un surensemble sur la copie de port attaché.

**Condition de réexamen.** Distinguer les composantes privées avant de désigner le candidat.

`depot:CYC-0038/audit` · `depot:CYC-0038/demonstration` · [cycle-12-copie-etat.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0038/cycle-12-copie-etat.cnf) · [couts.json](../../laboratoire/07_EXPERIMENTS/CYC-0038/couts.json)

## C-305 · Deux liaisons qui conservent chacune les mots publics peuvent être oubliées lors du remplacement conditionnel et restent ensemble sans effet sur les mots publics.

CYC-0040 · [C-305@1](CLAIM_LEDGER.md#c-305)

**Hypothèses.** Conjecture de suffisance des deux tests de neutralité publique individuels.

**Témoin.** Deux égalités t=y₁ et t=y₂ avec t=u et une première transition y₂=y₁ XOR x₁.

**Erreur constatée.** Une égalité seule choisit la phase libre. Deux égalités fixent une différence d’états et imposent x₁=0.

**Détecté par.** Énumération séparée des 16 mots et des 64 affectations des quatre ports et deux sites.

**Portée de la réfutation.** La neutralité publique individuelle ne garantit ni la neutralité conditionnelle ni la neutralité conjointe.

**Condition de réexamen.** Conserver les sites partagés identifiés sur les occurrences et comparer avant et après pour chaque valeur fixée.

`depot:CYC-0040/audit` · `depot:CYC-0040/demonstration` · [chemin-deux-liaisons.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf) · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0040/oracle.json)

## C-309 · Toutes les classes fortes ont un score ρC positif ou nul à chaque longueur du calendrier où p=20.

CYC-0039 · [C-309@1](CLAIM_LEDGER.md#c-309)

**Hypothèses.** Circuits généraux B₂ non uniformes en DAG, partage libre, constantes gratuites et sortie sur un fil. V_M est le volume de fonctions distinctes de la boule, S_M la couche exacte. À triple fixé, R et la sélection forte T sont définis par CYC-0034. Z est la somme normalisée des contributions ρC/(8V_M) sur T. c=1, β=1/4, triple fixé. La quantification universelle inclut n=M=49.

**Témoin.** Prendre l’octet extérieur h=111 décimal, au passage 6→7 du noyau sur quatre entrées. Ajouter par XOR une chaîne normalisée sur 43 entrées fraîches. Les 256 corrections forment une classe entière au passage 49→50.

**Erreur constatée.** Les signes des classes au petit rayon ne se transportent pas à une autre paire de couches. Un changement de base transporte ensemble ρ et C.

**Détecté par.** Recalculer les 256 degrés et le produit ρC sur la classe complète, avant et après translation exacte de 43 portes.

**Portée de la réfutation.** Échec de la positivité universelle au rayon prescrit 49. Les autres longueurs et le signe du total restent ouverts.

**Condition de réexamen.** Dénombrer les sources des classes restantes et leurs scores signés dans la même boule.

`depot:CYC-0039/demonstration` · `depot:CYC-0039/experience` · [CYC-0039-classes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt) · `depot:CYC-0039/critique` · `depot:CYC-0039/audit`

## C-315 · Parmi les 96 incidences ouvertes des classes à fond H de CYC-0039, au moins une mène à un partenaire de taille M+1.

CYC-0041 · [C-315@1](CLAIM_LEDGER.md#c-315)

**Hypothèses.** Circuits généraux B₂ non uniformes en DAG avec partage libre, constantes gratuites, sortie sur fil. s est le minimum de portes et V=V_M le nombre de fonctions distinctes de taille ≤M. Famille de CYC-0039 avec s(H)=M−2, 30 sources de deux variables sur le triple. Les partenaires sont comptés avec multiplicité.

**Témoin.** Pour xy, basculer l’adresse 000 donne b★. Toutes les 96 incidences se ramènent à ce témoin par permutation, polarités ou complément.

**Erreur constatée.** Un partenaire de cette forme exige quatre portes supplémentaires avec un fond multivarié disjoint. La restriction sur H importe : pour un littéral négatif, de coût un, la cible coûte quatre et non cinq.

**Détecté par.** Lister les huit adresses pour les 30 sources, vérifier l’orbite NPN, puis appliquer le surcoût universel.

**Portée de la réfutation.** Les 96 incidences orientées des classes visées. Pour les 144 autres, la taille exacte vaut M+1.

**Condition de réexamen.** Toute extension à un fond qui partage des variables avec les pivots doit donner un nouvel argument de coût.

`depot:CYC-0041/demonstration` · `depot:CYC-0039/demonstration` · `depot:CYC-0041/experience` · [composantes_xor_pivots.py](../../laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py) · [CYC-0041-composantes.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt) · `depot:CYC-0041/critique` · `depot:CYC-0041/audit`

## C-325 · Un support d’au plus deux états par site peut représenter le permanent générique d’ordre trois par projection, en augmentant librement la période.

CYC-0042 · [C-325@1](CLAIM_LEDGER.md#c-325)

**Hypothèses.** Glace à poids de site substitués par constantes rationnelles ou indéterminées, même répétées.

**Témoin.** Le permanent de la matrice générique 3×3.

**Erreur constatée.** Une composante de sites binaires possède au plus deux affectations. Tous ses poids se réduisent à un ou deux produits. L’irréductibilité exclut leur produit pour le permanent à six monômes.

**Détecté par.** Équations de parité ou bits fixés, puis factorisation et test du support algébrique.

**Portée de la réfutation.** Toutes tailles du réseau. Même obstruction pour tout m≥3, y compris en autorisant des constantes rationnelles signées.

**Condition de réexamen.** Permettre un troisième état, autoriser des polynômes locaux plus généraux, ou changer de notion de réduction.

`depot:CYC-0042/demonstration` · `depot:CYC-0042/audit` · [glace_deux_etats.py](../../experiences/glace_deux_etats.py)

## C-329 · Il existe dans le modèle CYC-0042 une famille qui réalise le permanent générique avec o(m²) sites ternaires.

CYC-0042 · [C-329@1](CLAIM_LEDGER.md#c-329)

**Hypothèses.** Complément à la question ouverte du cycle clos CYC-0042. Permanent générique sur Q, projection d’un poids de site vers une constante rationnelle ou une variable, au plus trois états par site.

**Témoin.** Pour m=6 le support exige 25 directions affines sur une même composante. Avec moins de 24 sites ternaires elle en porte au plus 24. Pour tout m la même obstruction vaut avec (m−1)² directions.

**Erreur constatée.** Le nombre de routages possibles ne garantit ni les bonnes variables ni leurs coefficients. Le routage à quatre fils essayé donne 16 coefficients 2 et 8 coefficients 4. La preuve affine exclut toute projection de l’ordre sous-quadratique.

**Détecté par.** Dimension affine du support de la composante irréductible après factorisation sur les liaisons variables.

**Portée de la réfutation.** Toute période, toute taille du reste du réseau, variables répétées, constantes rationnelles signées et projections exactes vers le permanent générique.

**Condition de réexamen.** Distinguer une réduction autorisant plusieurs polynômes cibles dans un poids local, plusieurs appels et des opérations externes, ou une cible où les variables ont été identifiées.

[glace-borne-sites-ternaires.md](../../laboratoire/05_PROOFS/DRAFTS/glace-borne-sites-ternaires.md) · [glace-borne-sites-ternaires-audit.md](../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md) · [a.md](../../laboratoire/07_EXPERIMENTS/glace-ternaires-suite/a.md)

## C-333 · Remplacer une relation arbitraire sur trois états partagés par la conjonction de toutes ses projections sur deux états préserve le verdict du fichier.

CYC-0044 · [C-333@1](CLAIM_LEDGER.md#c-333)

**Hypothèses.** Extension proposée du recollement par relations binaires à des blocs ternaires arbitraires.

**Témoin.** Clause a OU b OU c, trois transitions avec ancres unitaires, mot 000.

**Erreur constatée.** La contrainte collective exclut 000, invisible dans chaque projection sur deux états.

**Détecté par.** Énumération de la formule brute et des trois projections. Les deux décideurs spécialisés signalent leur sortie de domaine.

**Portée de la réfutation.** Le recollement de projections binaires perd un NON, même si les trois paires proviennent de la relation exacte.

**Condition de réexamen.** Exiger une relation définissable en 2-CNF ou conserver une représentation plus expressive et en démontrer le coût global.

`depot:CYC-0044/audit` · `depot:CYC-0044/demonstration` · [oracle44.py](../../laboratoire/07_EXPERIMENTS/CYC-0044/oracle44.py) · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0044/oracle.json)

## C-336 · Le classement comme faibles de classes de capacité strictement positive resserre nécessairement l’intervalle du passage entier, quand on conserve la même somme de capacités réintroduite dans le terme faible.

CYC-0043 · [C-336@1](CLAIM_LEDGER.md#c-336)

**Hypothèses.** DAG B₂ à fan-out et profondeur libres, fonctions distinctes, taille s minimale, constantes gratuites et sortie sur fil. V=|{s≤M}|. À triple I fixé, a=|ρ|K/8 et y=ρC/8 sont la capacité et le solde d’une classe avant division par V. Z est la somme forte normalisée. Comparaison avec le simple retrait des classes de capacité nulle, à budget inchangé ailleurs. Le passage entier comprend les faibles. Une somme exacte calculée ensuite constitue une opération supplémentaire.

**Témoin.** Au repère 49, h=1 donne a=1/4, y=0 et 80 sources. L’étiqueter faible laisse l’intervalle [−1/(4V),1/(4V)] dès que sa capacité est réintégrée au passage entier.

**Erreur constatée.** Partitionner la même somme de rayons ne modifie aucune extrémité de sa somme de Minkowski.

**Détecté par.** Reconstituer le coût des faibles et des fortes avant et après la partition avec le même V et le même traitement des autres classes.

**Portée de la réfutation.** Le tri seul sur le passage entier. L’appariement des positions et le calcul exact des soldes peuvent réellement diminuer ce rayon.

**Condition de réexamen.** Obtenir un budget collectif signé ou asymétrique de toutes les faibles résiduelles strictement inférieur au budget réintégré aux longueurs pertinentes.

`depot:CYC-0043/demonstration` · `depot:CYC-0043/formalisation` · `depot:CYC-0043/experience` · `depot:CYC-0043/critique` · [CYC-0043-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0043-reponse.md) · `depot:CYC-0043/audit`

## C-342 · En période quatre, une prescription impossible d’au plus sept lectures peut passer la propagation jusqu’à stabilisation.

CYC-0046 · [C-342@1](CLAIM_LEDGER.md#c-342)

**Hypothèses.** Graphe étiqueté reseau(4), liaison ordonnée (A,B), prescriptions de bits cohérentes sur des liaisons distinctes. Deux entrées et deux sorties par site. Les tailles concernent les lectures initiales.

**Témoin.** Inventaire exhaustif des 483 776 coupes non triviales de bord au plus douze et démonstration géométrique de la borne de six sites sur la petite rive. Le premier masque qui franchit les filtres impose 4=0,16=0,23=1,25=0,68=1,80=1,85=1,151=0.

**Erreur constatée.** Un excès initial d’un même sens sur une petite coupe persiste à la fermeture, mais le point fixe cohérent impose une unité de capacité disponible sur chaque extrémité de liaison interne libre. Sur au plus six sites, il y a au plus autant de telles liaisons que d’extrémités distinctes.

**Détecté par.** Certificat de Hall appliqué avant fermeture, puis comptage des capacités à stabilisation. L’inventaire étiqueté contrôle la borne géométrique.

**Portée de la réfutation.** Prescription initiale de zéro à sept lectures, sur tout le graphe de période 4. La conclusion couvre les cascades.

**Condition de réexamen.** Pour une autre période ou un autre graphe, réétablir la structure des rives de bord au plus douze et le contrôle de leur densité interne.

`depot:CYC-0046/demonstration` · `depot:CYC-0046/experience` · `depot:CYC-0046/critique` · `depot:CYC-0046/formalisation` · `depot:CYC-0046/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0046/reponse.md) · [minimum_lectures_glace_quatre.py](../../experiences/minimum_lectures_glace_quatre.py) · [petites_coupes.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0046/petites_coupes.cpp) · [CYC-0046-glace.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0046-glace.json)

## C-345 · Pour réfuter le cube signé scindé en largeur au plus quatre, les seize clauses quaternaires parentes sont toutes indispensables.

CYC-0045 · [C-345@1](CLAIM_LEDGER.md#c-345)

**Hypothèses.** Même scission 2+2 et même résolution binaire. La nécessité prétendue porte sur toute réfutation du cube.

**Témoin.** Cube de 32 triples, réfutation par 42 résolutions avec une seule quaternaire.

**Erreur constatée.** Un résolvant mêlant un pivot et trois axes permet de propager les autres informations en largeur trois.

**Détecté par.** Vérificateur indépendant, traçage du cône du vide et Audit45.

**Portée de la réfutation.** Réfute la nécessité de reconstituer tous les parents du cube pour toute preuve de largeur au plus quatre.

**Condition de réexamen.** Changer le système de preuve, par exemple en imposant que chaque pivot soit éliminé uniquement entre ses deux moitiés d’origine.

`depot:CYC-0045/demonstration` · `depot:CYC-0045/audit` · [non.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0045/temoins/non.cnf) · [non.selective.json](../../laboratoire/07_EXPERIMENTS/CYC-0045/temoins/non.selective.json)

## C-348 · Le projecteur par transfert successif des ensembles publics déplace toujours un nombre linéaire de littéraux sur toute forêt privée valide.

CYC-0047 · [C-348@1](CLAIM_LEDGER.md#c-348)

**Hypothèses.** Hors de T(r,h), pour l’algorithme concret de CYC-0047, sans borne sur le nombre de ports distincts par arbre.

**Témoin.** Chemin privé de t clauses, chacun des t ports distincts appartient à un seul sommet.

**Erreur constatée.** Les ensembles intermédiaires, de taille croissante, sont retransmis de fils en parent.

**Détecté par.** Ordre de découverte depuis le premier sommet et somme des tailles transmises. À t=256 on obtient 32 640 transferts.

**Portée de la réfutation.** Limite de ce projecteur sur des forêts de grand alphabet. La borne démontrée sur T(r,h) reste valable.

**Condition de réexamen.** Exiger une borne sur le support local ou employer une autre représentation des unions. La piste comparative T(r,h) est arrêtée.

`depot:CYC-0047/audit` · `depot:CYC-0047/demonstration` · [projection.py](../../laboratoire/07_EXPERIMENTS/CYC-0047/projection.py) · [CYC-0047-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0047-reponse.md)

## C-352 · Sur chacune des classes fortes encore présentes après CYC-0043, à trois pivots dans un grand bloc, le prix libre W est strictement inférieur à K lorsque K>0.

CYC-0048 · [C-352@1](CLAIM_LEDGER.md#c-352)

**Hypothèses.** Fonctions distinctes en DAG B₂ non uniformes, portes à deux entrées arbitraires, profondeur et partage libres, constantes gratuites, sortie sur fil. V est le cardinal de la boule de taille minimale ≤M. Le triple de coordonnées I est fixé. Au repère n=M=49, classe entière sur 256 positions, avec le même masque initial R et le même seuil fort que CYC-0043.

**Témoin.** h=23 décimal, quatorze entrées Y et trente feuilles de fond. Les corrections des positions du cube sont transportées du passage local 6→7 au passage réel 49→50. Les 14 coordonnées mixtes excluent tous les retraits de CYC-0043.

**Erreur constatée.** Des sources de parité identique portent tous les degrés positifs. Même le meilleur appariement conserve la totalité de la capacité.

**Détecté par.** Calculer les deux listes de degrés après masque et leurs huit déséquilibres de seuil. Contrôler le domaine par les supports des monômes et le coût exact par restrictions.

**Portée de la réfutation.** Réfute tout facteur universel strictement inférieur à un classe par classe sur le reste de CYC-0043. Le damier à prix 1024 est seulement abstrait. Une borne moyenne reste possible.

**Condition de réexamen.** Majorer la masse des profils dont le prix avoisine la capacité ou majorer directement leur solde total avec les signes.

`depot:CYC-0048/demonstration` · `depot:CYC-0048/experience` · [CYC-0048-ecarts.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt) · [ecarts_degres_residu.py](../../laboratoire/07_EXPERIMENTS/ecarts_degres_residu.py) · `depot:CYC-0048/critique` · `depot:CYC-0048/audit`

## C-359 · Le remplacement du sélecteur w par le produit de deux entrées fraîches augmente toujours la taille minimale d’une porte, même pour un noyau unaire essentiel.

CYC-0048 · [C-359@1](CLAIM_LEDGER.md#c-359)

**Hypothèses.** Extension aux noyaux unaires de la substitution utilisée en C-351. Circuits DAG B₂, constantes gratuites et sortie sur fil.

**Témoin.** J(w)=NON w. Après substitution on obtient NAND(y₁,y₂).

**Erreur constatée.** Une porte NAND absorbe les deux opérations demandées.

**Détecté par.** Comparer la taille 1 de chacune des deux fonctions à la taille prédite 2 pour la seconde.

**Portée de la réfutation.** Écarte la garantie de surcoût pour tous les noyaux unaires. Le panel de C-351 remplit l’hypothèse multivariée.

**Condition de réexamen.** Conserver une section multivariée à chaque restriction, comme dans la preuve gelée.

[2026-11-28-contre-audit-du-budget-de-c238.md](../../fiches/2026-11-28-contre-audit-du-budget-de-c238.md) · [CYC-0048-contre-audit.md](../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) · `depot:CYC-0048/demonstration`

## C-363 · Il suffit qu’un même pivot de scission soit utilisé dans tous les blocs essentiels du cycle privé pour abaisser strictement le nombre nécessaire de clauses quaternaires.

CYC-0049 · [C-363@1](CLAIM_LEDGER.md#c-363)

**Hypothèses.** Identification d’un pivot interne dans les 2k blocs, même système de résolution et toutes clauses de la formule indispensables.

**Témoin.** Famille du pivot de la signature −+−+, dès k=3 six quaternaires restent nécessaires.

**Erreur constatée.** Chaque bloc sain accepte indifféremment les deux valeurs du pivot. Les restrictions locales ont un seul nom libre en commun.

**Détecté par.** Minorant de localisation et vérification du DAG sur le DIMACS au pivot partagé.

**Portée de la réfutation.** Écarte la suffisance du seul partage d’un nom interne pour réduire le minimum.

**Condition de réexamen.** Spécifier des restrictions avec au moins quatre noms libres en commun et une déduction quaternaire effectivement réutilisable.

`depot:CYC-0049/demonstration` · `depot:CYC-0049/audit` · [cycle3-pivot.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0049/temoins/cycle3-pivot.cnf) · [cycle3-pivot.preuve.json](../../laboratoire/07_EXPERIMENTS/CYC-0049/temoins/cycle3-pivot.preuve.json)

## C-370 · Trois pivots essentiels et réunis dans un bloc XOR sur la couche de taille 49 impliquent que les 49 entrées sont essentielles.

CYC-0050 · [C-370@1](CLAIM_LEDGER.md#c-370)

**Hypothèses.** DAG booléens non uniformes B₂ à portes binaires arbitraires, sorties sur fil, constantes gratuites, profondeur et partage libres. V=V_M compte les fonctions distinctes de taille minimale au plus M, A_k la masse au dénominateur V des fonctions de taille exacte M à k coordonnées essentielles. Assertion structurelle avant retraits. Son emploi pour limiter toutes les sources aux supports pleins écarterait sans preuve les fonctions ayant une fictive extérieure au triple.

**Témoin.** À n=M=49, prendre une source du profil h=23 de C-351. Son bloc de 17 contient les trois pivots, deux entrées situées hors de I sont fictives.

**Erreur constatée.** Être essentiel pour chaque pivot ne renseigne pas sur les variables extérieures au triple.

**Détecté par.** Compter les variables essentielles de la source entière et distinguer leur ensemble du triple.

**Portée de la réfutation.** La réfutation vise l’implication structurelle. Ce témoin a été retiré à la fin de CYC-0048. Aucune masse positive sur une nouvelle famille du résidu n’est déduite de lui.

**Condition de réexamen.** Pour éliminer un support du reste, démontrer que son poids de basculement s’annule ou majorer sa contribution après tous les retraits.

`depot:CYC-0050/confrontation` · `depot:CYC-0048/demonstration` · `depot:CYC-0050/demonstration` · `depot:CYC-0050/critique` · `depot:CYC-0050/audit`

## C-374 · Le minorant g pour les cœurs partagés reste valable si l’on autorise des groupes vides dans la fonction qui assigne les obligations aux cœurs.

CYC-0051 · [C-374@1](CLAIM_LEDGER.md#c-374)

**Hypothèses.** Cycle CYC-0049 de k ≥ 3 liaisons. Résolution binaire exacte en DAG de largeur globale ≤4 sans tautologie ni affaiblissement. Coût mesuré par étiquettes quaternaires distinctes dans le cône de la racine vide désignée.

**Témoin.** k=3, g=2, fonction constante égale à zéro.

**Erreur constatée.** Le second cœur sans obligation ne contribue pas à la réfutation et son existence ne justifie aucune quaternaire supplémentaire.

**Détecté par.** Contre-exemple Lean du contradicteur, annexe du dépôt critique.

**Portée de la réfutation.** Écarte l’extension du minorant au nombre nominal de groupes éventuellement vides.

**Condition de réexamen.** Compter uniquement les groupes effectivement occupés ou exiger la surjectivité.

`depot:CYC-0051/critique` · `depot:CYC-0051/source-lean` · `depot:CYC-0051/audit`

## C-380 · Le graphe filtré des corrections au rayon n=M=49 ne contient aucune cible recevant simultanément deux masses strictement positives de signes contraires.

CYC-0052 · [C-380@1](CLAIM_LEDGER.md#c-380)

**Hypothèses.** DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Hypothèse d’obstruction par séparation complète des deux supports au repère, avec tous les filtres historiques du cycle 50.

**Témoin.** À 49, la première ligne du tableau r=4 donne 5120 noyaux mixtes par choix de fond et une somme de minima égale à 9216.

**Erreur constatée.** Les triples différents ont un signe propre à la table cible. Le filtre fort et les deux tailles exactes ne les séparent pas toujours.

**Détecté par.** Calculer les deux masses à chaque fonction cible réelle après le masque. Une paire non nulle de signes contraires réfute la disjonction.

**Portée de la réfutation.** Réfutation de l’absence totale de cibles mixtes. La densité nécessaire pour contrôler C-238 reste inconnue.

**Condition de réexamen.** Réexaminer une obstruction de rareté seulement avec un plafond sur la population entière des cibles mixtes ou une mesure globale de leur variation.

`depot:CYC-0052/demonstration` · `depot:CYC-0052/experience` · [annulation_cibles.py](../../laboratoire/07_EXPERIMENTS/annulation_cibles.py) · [CYC-0052-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0052-cibles.txt) · `depot:CYC-0052/critique` · [CYC-0052-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0052-reponse.md) · `depot:CYC-0052/formalisation` · `depot:CYC-0052/audit`

## C-383 · En période quatre, les inversions indépendantes des seuls seize cycles du désaccord entre P et Q engendrent tous les états compatibles avec la lecture 0.

CYC-0053 · [C-383@1](CLAIM_LEDGER.md#c-383)

**Hypothèses.** Réseau périodique de glace Ih donné par reseau(n), n pair ≥ 2, deux entrées et deux sorties par site. Seule la liaison 0 est observée A vers B. Chaque pas retourne un cycle simple dirigé caché.

**Témoin.** Depuis P, retourner 4, 71, 68, 135, 132, 199, 196, 7. La liaison 4 change et la liaison 0 reste à 1.

**Erreur constatée.** Le désaccord fixe les types 0 et 3 dans toute sa famille d’inversions. Il existe également des cycles dirigés cachés utilisant ces types.

**Détecté par.** Vérifier le sens du cycle, les quotas après inversion et l’absence du mot dans les 65 536 mots distincts.

**Portée de la réfutation.** Complétude de la famille des seize supports pour le masque 0=1 en période quatre.

**Condition de réexamen.** Si le masque ou les supports autorisés changent, reconstruire la famille et comparer à tous les mouvements légaux ou à un dénombrement complet.

`depot:CYC-0053/demonstration` · `depot:CYC-0053/experience` · `depot:CYC-0053/critique` · `depot:CYC-0053/formalisation` · `depot:CYC-0053/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0053/reponse.md) · [glace_cycles_reference.py](../../experiences/glace_cycles_reference.py) · [CYC-0053-cycles.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0053-cycles.json)

## C-386 · Pour les deux encodages de toute base 2-CNF insatisfaisable, sans hypothèse de minimalité, un cœur par obligation impose une quaternaire distincte par obligation.

CYC-0054 · [C-386@1](CLAIM_LEDGER.md#c-386)

**Hypothèses.** Résolution binaire exacte de largeur globale au plus quatre, sans affaiblissement ni tautologie. Étiquettes ensemblistes distinctes dans le cône du vide. Auxiliaires frais, unités et obligation vide encodées.

**Témoin.** Les trois obligations x, ¬x, y, trois cœurs individuels. Une réfutation des deux premières se transporte dans la formule entière avec deux quaternaires.

**Erreur constatée.** La clause y ne peut être rendue seule fausse pendant que x et ¬x sont simultanément vraies. Le cône de la réfutation peut ignorer son bloc.

**Détecté par.** Critique54, contre-épreuve indépendante CYC-0054.

**Portée de la réfutation.** La prédiction universelle m ou g=m échoue déjà sur cette base pour les deux partages.

**Condition de réexamen.** Exiger un modèle critique pour toute obligation, ou reformuler le coût sur les sous-bases contradictoires effectivement utilisées.

`depot:CYC-0054/critique` · `depot:CYC-0054/audit`

## C-393 · Une cible positive unilatérale pour le flux filtré doit vérifier q_I≤0 sur tous les triples avant filtrage.

CYC-0055 · [C-393@1](CLAIM_LEDGER.md#c-393)

**Hypothèses.** DAG booléens non uniformes à base binaire complète B₂, constantes gratuites, partage et profondeur libres. V dénombre toutes les fonctions distinctes de taille minimale au plus M. A=8V·binom(n,3). Assertion de nécessité pour tous les vrais graphes de correction. La condition de signature est suffisante si la cible reçoit une arrivée.

**Témoin.** À n=M=4, 4800 cibles pures positives n’ont que 2 ou 3 directions positives sur les 4, pour une masse brute de 31872.

**Erreur constatée.** Les arrivées admissibles peuvent manquer précisément dans les directions de signe contraire.

**Détecté par.** Compter séparément les signes de la table et les signes effectivement alimentés sur l’ensemble des triples.

**Portée de la réfutation.** Contre-exemple sur le flux filtré de la vraie couche à quatre. À 49 l’uniformité positive est même exclue avant filtrage ; la masse des pures positives y reste inconnue.

**Condition de réexamen.** Mesurer sur la frontière réelle le défaut d’arrivées dans les triples de signe contraire, puis comparer les deux masses pures signées.

`depot:CYC-0055/demonstration` · `depot:CYC-0055/experience` · [desequilibre_cibles.py](../../laboratoire/07_EXPERIMENTS/desequilibre_cibles.py) · [CYC-0055-cibles.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0055-cibles.txt) · `depot:CYC-0055/critique` · `depot:CYC-0055/formalisation` · `depot:CYC-0055/audit`

## C-397 · Aux poids intermédiaires, une bande dont les masques extérieurs sont fixés permet de régler à volonté le masque de l’interface centrale sur tout masque de même poids.

CYC-0056 · [C-397@1](CLAIM_LEDGER.md#c-397)

**Hypothèses.** Graphe étiqueté reseau(4), bit 1 sur la seule liaison observée 0, deux entrées et deux sorties à chaque site. À chaque pas, inversion d’un cycle simple dirigé caché d’au plus huit liaisons.

**Témoin.** À poids 8, le masque 0x3333 des colonnes x=0,1 au bord A de la couche 0 et le masque 0xcccc des colonnes x=2,3 au bord B ne peuvent être adjacents. Les empilements uniformes à chacun de ces masques pris séparément sont réalisables avec la lecture.

**Erreur constatée.** Les huit sites A en x=2,3 requièrent seize bits 1 horizontaux. Les B de ces colonnes en acceptent huit, et seulement quatre liaisons issues de ces A peuvent en sortir.

**Détecté par.** Compter les capacités sur les couples d’extrémités de la couche 0 en conservant les masques de ses deux bords.

**Portée de la réfutation.** Prescription arbitraire de la position centrale dans une bande avec masques extérieurs figés ; cet exemple ne sépare pas deux composantes globales.

**Condition de réexamen.** N’exiger que des masques intermédiaires réalisables et prouver la connexité des transitions nécessaires, ou déplacer également des interfaces extérieures.

`depot:CYC-0056/demonstration` · `depot:CYC-0056/experience` · `depot:CYC-0056/critique` · `depot:CYC-0056/formalisation` · `depot:CYC-0056/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0056/reponse.md) · [colonnes.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0056/colonnes.cpp) · [defaut.py](../../laboratoire/07_EXPERIMENTS/CYC-0056/defaut.py) · [glace_connexite_huit.py](../../experiences/glace_connexite_huit.py) · [CYC-0056-fibre.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0056-fibre.json)

## C-399 · Les seuls résidus des comptes de mesures du vecteur de violations, avec un plafond de précision o(n) et des tailles communes, suffisent toujours à décider toute 3-CNF, même dès la première mesure.

CYC-0057 · [C-399@1](CLAIM_LEDGER.md#c-399)

**Hypothèses.** Contrôles adaptatifs dépendant du seul vecteur de violations, moduli dyadiques. Les fichiers témoins stricts ont n=6t+9 variables effectivement présentes.

**Témoin.** Deux DIMACS ternaires stricts connexes par t sélecteurs. À t=1 et à longueur commune de 199 octets, 0 contre 1 024 solutions.

**Erreur constatée.** Une coordonnée de chaque paire est inobservable après fixation des sélecteurs, même pour de nouveaux prédicats portant sur toutes les violations.

**Détecté par.** Preuve de divisibilité de toutes les fibres, contrôle brut des 29 212 noyaux sur le petit couple, vérification des bascules et preuve Lean de la collision adaptative.

**Portée de la réfutation.** Réfute la suffisance des résidus seuls sous plafond sous-linéaire. Ne porte pas sur les procédures ayant déjà un minimum exact, observant des branches internes ou regardant autrement les clauses.

**Condition de réexamen.** Conserver une information additionnelle établissant dans quel intervalle de longueur inférieure au module se trouve le compte.

`depot:CYC-0057/audit` · `depot:CYC-0057/demonstration` · `depot:CYC-0057/formalisation` · `depot:CYC-0057/journal-lean` · [triplets-zero-meme-longueur.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0057/triplets-zero-meme-longueur.cnf) · [triplets-multiple.cnf](../../laboratoire/07_EXPERIMENTS/CYC-0057/triplets-multiple.cnf) · [oracle.json](../../laboratoire/07_EXPERIMENTS/CYC-0057/oracle.json) · [controles.json](../../laboratoire/07_EXPERIMENTS/CYC-0057/controles.json)

## C-402 · De tout état de D positif on peut descendre soit sans jamais dépasser le désaccord initial, soit en au plus trois mouvements de hauteur libre.

CYC-0059 · [C-402@1](CLAIM_LEDGER.md#c-402)

**Hypothèses.** Glace Ih étiquetée, période quatre, lecture 0 de A vers B, inversions de cycles simples cachés dirigés de longueur au plus huit.

**Témoin.** Mot hexadécimal 5c5a5ca555c5ccc55a3c3ac535c3cca35c5c55c563c5ccc95a3c63c365a3cc99, bit e de poids 2^e.

**Erreur constatée.** Un premier changement de profil force D ≥ 6. La signature initiale ne peut être la somme XOR de trois incréments, même en permettant tous les supports.

**Détecté par.** Catalogue exhaustif des 903 supports, vérifié par parcours et par jonction de chemins.

**Portée de la réfutation.** Une baisse sans hausse ou une baisse en au plus trois pas sont toutes deux impossibles depuis ce témoin. Son raccord à P existe.

**Condition de réexamen.** Une règle avec détours plus longs et hausses permises demande une preuve de couverture et des orientations légales à chaque pas.

`depot:CYC-0059/demonstration` · `depot:CYC-0059/audit` · `depot:CYC-0059/experience` · `depot:CYC-0059/critique` · `depot:CYC-0059/formalisation` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0059/reponse.md) · [glace_barriere_desaccord.py](../../experiences/glace_barriere_desaccord.py) · [CYC-0059-barriere.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0059-barriere.json)

## C-409 · Dès que le résidu est couvert par un centre signé sauf une clause arbitraire, les supports uniformes opposés du DIMACS forment toujours exactement les fenêtres du cercle.

CYC-0060 · [C-409@1](CLAIM_LEDGER.md#c-409)

**Hypothèses.** DIMACS entier sur n≥5 variables toutes couvertes. Clauses ensemblistes ; les fenêtres sont les deux clauses uniformes opposées sur trois variables successives. Renumérotation conservant les polarités.

**Témoin.** Cercle naturel de huit lampes avec (1,3,5) et (−1,−3,−5). Un groupe d’une règle et une exception sont possibles. Le filtre trouve neuf supports au lieu de huit. Le fichier a 38 modèles.

**Erreur constatée.** Les deux règles opposées ont des variables communes, mais aucun littéral signé commun.

**Détecté par.** Critique60 et audit CYC-0060.

**Portée de la réfutation.** La découverte par tous les supports uniformes opposés échoue pour une exception sans condition de signe. Le mode strict et la garantie pour une perte conservant l’autre littéral subsistent.

**Condition de réexamen.** Garantir un littéral signé commun ou prouver un nouveau test de supports parasites avant le transfert.

`depot:CYC-0060/critique` · `depot:CYC-0060/audit`

## C-412 · La borne Bₙ+Rₙ≤1/4 de C-090 reste valable si le lecteur peut employer des portes-oracles arbitraires de fan-in O(2^(γn)+n²), avec les producteurs ordinaires.

CYC-0061 · [C-412@1](CLAIM_LEDGER.md#c-412)

**Hypothèses.** Variante à oracles de la conjecture. Toute longueur assez grande pour c≥1 et 0<γ≤1/4 fixés. La réfutation concerne strictement le lecteur enrichi.

**Témoin.** Sur L=⌈log₂|E_m|⌉+2 coordonnées, une porte de reconnaissance du support projeté de ν a un avantage ≥3/4. Pour η inclure binom(n,2) bits supplémentaires.

**Erreur constatée.** Le maximum ordinaire ne couvre pas le lecteur disposant du prédicat oracle.

**Détecté par.** Exploration A, démonstration, contradiction et audit de CYC-0061.

**Portée de la réfutation.** Modèle extérieur enrichi, fan-in O(2^(γn)+n²) à γ fixé. Les producteurs demeurent binaires ordinaires.

**Condition de réexamen.** Limiter explicitement les fonctions oracle ou prouver une simulation dans le budget ordinaire. La borne ordinaire de C-090 reste ouverte.

`depot:CYC-0061/demonstration` · `depot:CYC-0061/formalisation` · `depot:CYC-0061/critique` · `depot:CYC-0061/audit`

## C-418 · La marge stricte de C-411 subsiste en autorisant une requête extérieure à un oracle sur exactement K bits du quotient.

CYC-0063 · [C-418@1](CLAIM_LEDGER.md#c-418)

**Hypothèses.** c=10. Fixer 0<β≤1/4 et γ=β/2 avant n. N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, m=⌊2^(γn)/(10n)⌋−n−1. Aux longueurs assez grandes, S=supp η, M=|E_m|, A=2^binom(n,2) M, V=|E_b^(k)|, δ=V/2^K et T=K−log₂ V.

**Témoin.** Une seule porte sur les K premiers fils teste l’union des projections de S aux deux longueurs correspondant à k. Elle couvre S et sa probabilité uniforme est strictement inférieure à δ.

**Erreur constatée.** La masse uniforme sous cette projection est bornée par la somme des deux nombres de tirages, divisée par 2^K, avec un numérateur strictement inférieur à V.

**Détecté par.** Trois explorations de CYC-0063, vérification des certificats, du degré et des deux parités.

**Portée de la réfutation.** Réfutation asymptotique dans le modèle enrichi par un oracle commun à toutes les longueurs à β fixé.

**Condition de réexamen.** Le cas des DAG B₂ ordinaires demande une réalisation de coût ≤n2ⁿ ou un autre côté ordinaire ayant une densité au plus δ.

`depot:CYC-0063/demonstration` · `depot:CYC-0063/formalisation` · `depot:CYC-0063/critique` · `depot:CYC-0063/audit`

## C-423 · La distinction des deux composantes obtenues avec les seuls cycles horizontaux et tours de colonnes communes sépare ces départs dans la fibre autorisant tous les mouvements.

CYC-0064 · [C-423@1](CLAIM_LEDGER.md#c-423)

**Hypothèses.** Réseau étiqueté reseau(4), lecture 0 de A vers B et quotas deux-deux. Poids initial huit et J=(0000,0401,0000,0401). Tous les cycles simples cachés dirigés d’au plus huit liaisons sont permis.

**Témoin.** Le mot de CYC-0059 et sa translation horizontale de (2,2) vérifiée pour la lecture 0 appartiennent aux deux composantes auxiliaires. Leurs suffixes dirigés de quatre pas conduisent chacun à quatre masques égaux.

**Erreur constatée.** La colonne exceptionnelle est préservée par les seuls mouvements de préparation. Les sorties en octogones changent le profil et rejoignent les états alignés qui mènent à P.

**Détecté par.** Recensement exhaustif des produits et contrôle sur le graphe étiqueté des deux suites concrètes de retournements.

**Portée de la réfutation.** Pour le profil et le poids étudiés, les deux composantes de préparation sont contenues dans une même composante de la fibre complète.

**Condition de réexamen.** Une séparation pour un autre ensemble de départ exige un certificat conservé par tous les mouvements de la fibre complète.

`depot:CYC-0064/demonstration` · `depot:CYC-0064/audit` · `depot:CYC-0064/critique` · `depot:CYC-0064/formalisation` · `depot:CYC-0064/experience` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0064/reponse.md) · [profil.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0064/profil.cpp) · [reproduire.py](../../laboratoire/07_EXPERIMENTS/CYC-0064/reproduire.py) · [b_comptage.py](../../laboratoire/07_EXPERIMENTS/CYC-0064/b_comptage.py) · [CYC-0064-profil.txt](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0064-profil.txt) · [a.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0064/a.cpp)

## C-426 · À seuil et départage identiques, retirer les gardes du cœur ne peut jamais augmenter le nombre de feuilles effectivement rejetées sur un fichier NON.

CYC-0065 · [C-426@1](CLAIM_LEDGER.md#c-426)

**Hypothèses.** Arbres explicitement construits par les deux règles, avec jugement de satisfaisabilité aux feuilles.

**Témoin.** Deux familles d’étoiles de signes opposés, noyau NON disjoint et seuil testé jusqu’à M=512. Quatre feuilles de recouvrement, trois de partition.

**Erreur constatée.** L’unité complémentaire du cœur subsume les clauses qui auraient déclenché un autre branchement.

**Détecté par.** Exploration B, banc de dominance et audit indépendant.

**Portée de la réfutation.** Réfutation d’une dominance point par point pour cette suppression des gardes.

**Condition de réexamen.** Une autre règle de regroupement ou une analyse nouvelle de la somme des coûts des feuilles serait nécessaire.

[CYC-0065-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0065-reponse.md) · `depot:CYC-0065/demonstration` · `depot:CYC-0065/experience` · `depot:CYC-0065/audit` · [dominance.md](../../laboratoire/07_EXPERIMENTS/CYC-0065/dominance.md)

## C-430 · Dans la démonstration initiale de CYC-0062, un tableau qui passe les trois contrôles du vérificateur (transition permise, effet sur les rubans, acceptation finale) décrit un calcul acceptant de la machine source.

CYC-0062 · [C-430@1](CLAIM_LEDGER.md#c-430)

**Hypothèses.** Circuits à portes binaires arbitraires, sorties réutilisables, taille comptée hors entrées. 3-CNF à v variables déclarées et au plus 5v clauses. Machines de Turing multirubans. E^NP : temps déterministe 2^O(t) avec oracle NP. Vérificateur tel que décrit dans le dépôt demonstration, avant correction.

**Témoin.** Machine dont l’unique transition initiale mène à un état de rejet, avec un état acceptant absorbant inaccessible : une deuxième ligne portant l’état acceptant passe les trois contrôles.

**Erreur constatée.** Le contrôle « transition permise » ne vérifiait pas que l’état de la ligne suivante est l’état cible de la transition.

**Détecté par.** Contradicteur Astra (Codex-CYC-0062-critique)

**Portée de la réfutation.** Invalide l’implication « formule de faute insatisfiable ⇒ entrée positive » de la version initiale. L’ordre de la borne est conservé après ajout du contrôle.

**Condition de réexamen.** Aucun : la version 2 ajoute le contrôle de l’état cible pour chaque paire de lignes successives.

`depot:CYC-0062/critique` · `depot:CYC-0062/demonstration`

## C-433 · Dans la construction par le compte, choisir pour chaque adresse le premier élément d’une liste de h tableaux acceptants donne les bits d’un même tableau, pour tout h entre 1 et le nombre r(x) de tableaux acceptants.

CYC-0066 · [C-433@1](CLAIM_LEDGER.md#c-433)

**Hypothèses.** Modèle de C-427 : circuits à portes binaires arbitraires, 3-CNF à v variables et au plus 5v clauses, machines multirubans, solveur déterministe exact de temps T. N₆ = NTIME(2^(6n)). Borne B(n) = ⌊U_T(n)/K⌋ pour une infinité de n, langage et constantes fixés avant T. Version sans exigence h = r(x).

**Témoin.** Trois tableaux acceptants de projections 001, 010, 100 : les réponses adresse par adresse donnent 111 pour h = 1, 011 pour h = 2 et 001 pour h = 3.

**Erreur constatée.** Une liste non exhaustive peut changer d’une adresse à l’autre ; le premier élément n’est commun que si la liste contient tous les tableaux.

**Détecté par.** Contradicteur Astra (Codex-CYC-0066-critique)

**Portée de la réfutation.** Réfute la sélection existentielle indépendante à chaque adresse. La construction reste valide avec le compte exact h = r(x), ou avec une sous-famille désignée par un paramètre commun.

**Condition de réexamen.** Un autre sélecteur cohérent sans compte exact rouvrirait la question.

`depot:CYC-0066/critique` · `depot:CYC-0066/audit`

## C-436 · Une conjonction de lecteurs dont chacun rejette une seule boule de Hamming disjointe de E_u atteint la marge adverse de C-411 aux longueurs non bornées pour un petit β fixé.

CYC-0068 · [C-436@1](CLAIM_LEDGER.md#c-436)

**Hypothèses.** c=10; 0<β≤1/4 et γ=β/2 fixés avant n. m=⌊2^(γn)/(10n)⌋−n−1≥n, N=2ⁿ, k=⌈n/2⌉, K=2ᵏ, b=⌊2^(βk)⌋, δ=|E_b^(k)|/2^K. Sur une face propre de dimension j, W=2ʲ et u=m+j²+1. Lecteurs et producteurs B₂ non uniformes, partage libre.

**Témoin.** Pour tout centre et toute dimension, une quadratique corrigée par une fonction de bloc est proche du centre. Au repère β=1/4,n=320,j=40 la construction par parités donne déjà α≤2^(−3025550), pour un rejet requis >2^(−122).

**Erreur constatée.** Le voisin facile majore le rayon vide. La queue binomiale et la borne d’union persistent même avec des lectures gratuites et des centres distincts.

**Détecté par.** Trois explorations, contrôle exhaustif des petits centres et audit de CYC-0068.

**Portée de la réfutation.** Boules de Hamming disjointes de E_u. Le rejet d’une union est aussi borné par la somme de ses masses. Le critère de C-411 pour les DAG généraux reste ouvert.

**Condition de réexamen.** Un ensemble rejetant de géométrie différente, ou une union encodée de cardinal suffisant, avec preuve de couverture, densité et coût au même n.

`depot:CYC-0068/demonstration` · `depot:CYC-0068/experience` · `depot:CYC-0068/critique` · `depot:CYC-0068/formalisation` · `depot:CYC-0068/audit`

## C-442 · Le support des coefficients des jets joint au support des contributions individuelles de Hermite suffit pour décider la nullité à l’origine de tout étage de la déformation des réseaux de clause et d’égalité.

CYC-0069 · [C-442@1](CLAIM_LEDGER.md#c-442)

**Hypothèses.** Résumé de présence uniquement dans le noyau de récupération, coefficients repérés par centre et rang. Le banc à quatre fils vérifie une identité locale ; les tailles inférieures aux seuils du solveur complet utilisent le repli direct.

**Témoin.** (x)∧(¬y) et (x)∧(¬x), quatre fils subdivisés, un paquet, jets de longueur douze en quatre centres.

**Erreur constatée.** Le support ignore les compensations des quatre valeurs pondérées à l’origine.

**Détecté par.** Banc exact sur Q, contrôle avec représentants canoniques modulo 2^483 et audit indépendant.

**Portée de la réfutation.** Le test de support est réfuté pour cette identité locale ; l’OR des échantillons non nuls est aussi réfuté à un centre réellement actif sur une famille croissante.

**Condition de réexamen.** Un résumé devrait préserver la nullité de la combinaison de Hermite appliquée aux jets, à un coût complet inférieur à celui de l’énumération des modes et des feuilles.

[CYC-0069-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0069-reponse.md) · `depot:CYC-0069/audit` · `depot:CYC-0069/experience`

## C-445 · Toute classe initiale contient un chemin vers le poids 1 ou le poids 15 en utilisant exclusivement les cycles horizontaux cachés et les tours droits des colonnes communes cachées.

CYC-0070 · [C-445@1](CLAIM_LEDGER.md#c-445)

**Hypothèses.** Glace Ih étiquetée de période quatre, lecture 0 de A vers B, quotas deux-deux, poids initial huit et désaccord cyclique initial quatre. Les cycles simples cachés dirigés au moment du retournement ont longueur au plus huit.

**Témoin.** Colonnes {1,2}, jonctions {0,3}, bits fixes 2, I0=0x639a et racine locale 8428. Son produit initial représente 26 224 orientations. Le cycle caché [4,9,11,197,196,7] aligne les masques après préparation horizontale.

**Erreur constatée.** Les 13 ou 14 tours droits cachés des colonnes communes et les changements horizontaux ne relient pas toutes les composantes à un poids extrême.

**Détecté par.** Quotients non réduits par symétrie et marquage des racines contenant un poids extrême; rejeu sur les 256 flèches du représentant canonique.

**Portée de la réfutation.** 2 934 classes de départ, dans 448 profils, sont hors ancrage par la préparation seule. Elles rejoignent toutes P sous les mouvements de la question.

**Condition de réexamen.** Une préparation enrichie doit inclure des mouvements justifiés pour ces classes. Les deux inventaires JSONL et le vérificateur permettent de les tester.

`depot:CYC-0070/demonstration` · `depot:CYC-0070/experience` · `depot:CYC-0070/critique` · `depot:CYC-0070/formalisation` · `depot:CYC-0070/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0070/reponse.md) · [profils.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0070/profils.cpp) · [detours.cpp](../../laboratoire/07_EXPERIMENTS/CYC-0070/detours.cpp) · [verifier_detours.py](../../laboratoire/07_EXPERIMENTS/CYC-0070/verifier_detours.py) · [b_profils.tsv](../../laboratoire/07_EXPERIMENTS/CYC-0070/b_profils.tsv) · [CYC-0070-profils.jsonl](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-profils.jsonl) · [CYC-0070-detours.jsonl](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-detours.jsonl)

## C-449 · Pour le langage de C-427 construit sur une source unaire par blocs, tout intervalle [N, 2^(9N)] contient une longueur difficile dès que N est assez grand.

CYC-0067 · [C-449@1](CLAIM_LEDGER.md#c-449)

**Hypothèses.** Modèle de C-427 : circuits à portes binaires arbitraires, 3-CNF à v variables et au plus 5v clauses, machines multirubans, solveur déterministe exact de temps T. B(n) = ⌊U_T(n)/K⌋, u(n) = U_T(n). « Longueur difficile » : n tel que le langage exige plus que la borne à la longueur dn. Version de la démonstration initiale, avant restriction aux codes bourrables.

**Témoin.** Dans le témoin unaire par blocs, des intervalles entiers [N, 2^(9N)] ne contiennent aucune longueur de la source : le langage y vaut la parité de 2n bits et coûte exactement 2n−1 portes.

**Erreur constatée.** La hiérarchie garantit une erreur de chaque machine rapide dans un bloc, sans contrôler la position des blocs.

**Détecté par.** Contradicteur Astra (Codex-CYC-0067-critique)

**Portée de la réfutation.** Réfute l’écart pour ce témoin. L’écart tient pour la variante dont les codes de machines se bourrent à toute longueur.

**Condition de réexamen.** Vérifier si le codage du W d’origine admet le même bourrage décodable.

`depot:CYC-0067/critique` · `depot:CYC-0067/formalisation`

## C-452 · Tout décagone caché se simule par une préparation, deux mouvements centraux de longueur au plus huit et l’annulation de cette préparation en sens inverse.

CYC-0071 · [C-452@1](CLAIM_LEDGER.md#c-452)

**Hypothèses.** Réseau étiqueté de glace Ih reseau(4), 128 sites, 256 liaisons, lecture 0 de A vers B. Toutes les orientations réalisables ont deux entrées et deux sorties par site. Chaque mouvement retourne un cycle simple caché de longueur six ou huit, dirigé au moment du retournement.

**Témoin.** Le décagone (1,12,13,8,9,4,7,193,192,3) dans le mot 3333333333333339333333333333333a333333333333333a36653666555366c3 est simulé en sept pas et sa cible n’est la différence symétrique d’aucune paire de supports courts.

**Erreur constatée.** Les masques de la préparation et de son inverse s’annulent. Deux mouvements centraux ne peuvent représenter un support absent des différences symétriques des 903 masques natifs.

**Détecté par.** Énumérer chaque support caché étiqueté puis tester pour chaque cycle court si son masque combiné par XOR avec la cible est un masque natif.

**Portée de la réfutation.** 375 décagones sur 5 166 réfutent cette forme de simulation pour tous leurs extérieurs. Tous sont néanmoins exactement simulables par la normalisation globale.

**Condition de réexamen.** Une construction locale sur ces 375 doit dépasser deux mouvements centraux ou employer un retour de préparation différent. Le témoin, ses sept mouvements et le catalogue arête par arête permettent le contrôle.

`depot:CYC-0071/demonstration` · [b_verifier.py](../../laboratoire/07_EXPERIMENTS/CYC-0071/b_verifier.py) · [b_supports.py](../../laboratoire/07_EXPERIMENTS/CYC-0071/b_supports.py) · `depot:CYC-0071/critique` · `depot:CYC-0071/formalisation` · `depot:CYC-0071/audit` · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0071/reponse.md) · [CYC-0071-decagones.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0071-decagones.json)

## C-456 · Pour la glace signée à deux occurrences au plus, un flot entier d’une unité par variable décide la satisfaisabilité quels que soient les signes des deux occurrences.

CYC-0072 · [C-456@1](CLAIM_LEDGER.md#c-456)

**Hypothèses.** Réduction de la démonstration initiale de CYC-0072.

**Témoin.** Une variable dont les deux occurrences ont le même signe : le flot à une unité par variable accepte une instance sans modèle.

**Erreur constatée.** Le flot représente une liaison par une unité seulement quand ses deux extrémités sont de signes opposés.

**Détecté par.** Auteur et contradicteur Astra (Codex-CYC-0072-critique)

**Portée de la réfutation.** Le flot reste valide pour les liaisons de signes opposés avec quotas de somme égale au nombre de liaisons. Le cas général relève du critère de parité.

**Condition de réexamen.** Aucun : le critère de parité remplace la réduction.

`depot:CYC-0072/critique` · `depot:CYC-0072/formalisation`

## C-459 · Dans la réduction de CYC-0073, à tout écart ℓ ≥ 1, les copies d’une même variable portent la même valeur et les gardes forcent u = 0 et v = 1.

CYC-0073 · [C-459@1](CLAIM_LEDGER.md#c-459)

**Hypothèses.** Cercle de n ≥ 5 positions portant un bit ; chaque fenêtre de trois positions consécutives contient les deux valeurs ; t clauses de trois littéraux signés sur trois positions distinctes, à supports deux à deux disjoints ; n en unaire. Lecture de la démonstration initiale.

**Témoin.** Pour x ∨ y ∨ y à l’écart un, le mot (001)^5 donne les valeurs 0 et 1 aux deux occurrences de y. À l’écart un, (x)∧(x) et (x)∧(¬x) admettent exactement les mêmes mots.

**Erreur constatée.** L’égalité des copies et le forçage des gardes ne valent qu’après contraction ; l’écart zéro est une évaluation formelle de la somme de puissances.

**Détecté par.** Contradicteur Astra (Codex-CYC-0073-critique)

**Portée de la réfutation.** Aucune réduction parcimonieuse vers des instances admissibles par cette construction. Le théorème tient par interpolation.

**Condition de réexamen.** Aucun.

`depot:CYC-0073/critique` · `depot:CYC-0073/formalisation`

## C-460 · Il existe une orientation de la fibre de période six sans cycle simple caché dirigé de longueur au plus douze.

CYC-0075 · [C-460@1](CLAIM_LEDGER.md#c-460) · HYP-0072

**Hypothèses.** Graphe étiqueté reseau(6), 432 sites et 864 liaisons, lecture 0 orientée de A vers B et exactement deux entrées et deux sorties sur le graphe entier. Mouvements cachés simples dirigés dans l’état courant, sans restriction sur les états initiaux.

**Témoin.** P atteint la maille cachée 12. Le certificat LRAT matérialise la réfutation entière de l’existence d’un état bloqué ; la version compressée contient 146 626 ajouts RUP.

**Erreur constatée.** Un état bloqué satisferait les quotas, la lecture et les clauses excluant les deux sens de 55 857 cycles simples cachés. La conjonction implique la clause vide.

**Détecté par.** Contrôle des clauses par reconstruction de leur orientation interdite sur le vrai graphe, inventaire indépendant par paires de demi-chemins, puis vérification RUP.

**Portée de la réfutation.** Toute la fibre de période six est mobile au plafond douze. L’obstruction par une composante réduite à un seul état est écartée dans ce modèle.

**Condition de réexamen.** Une séparation au plafond douze devrait porter sur des composantes ayant chacune plusieurs états. Changer le plafond, les lectures ou la période demande de redéfinir le graphe de mouvements.

`depot:CYC-0075/demonstration` · `depot:CYC-0075/experience` · `depot:CYC-0075/critique` · `depot:CYC-0075/formalisation` · `depot:CYC-0075/audit` · [mobilite.py](../../laboratoire/07_EXPERIMENTS/CYC-0075/mobilite.py) · [verifier_dimacs.py](../../laboratoire/07_EXPERIMENTS/CYC-0075/verifier_dimacs.py) · [CYC-0075-mobilite.json](../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0075-mobilite.json) · [reponse.md](../../laboratoire/07_EXPERIMENTS/CYC-0075/reponse.md)

## C-464 · Dans la réduction à deux faces de CYC-0074, l’accord entre le compte extrapolé et le nombre de modèles de la source garantit que les cercles interrogés respectent la promesse planaire, quel que soit l’ordre des copies d’une variable.

CYC-0074 · [C-464@1](CLAIM_LEDGER.md#c-464)

**Hypothèses.** Cercle de n ≥ 5 positions portant un bit ; chaque fenêtre de trois positions consécutives contient les deux valeurs ; t clauses de trois littéraux signés sur trois positions distinctes, à supports deux à deux disjoints ; n en unaire. Lecture naïve de l’expérience, avant la règle d’ordre des copies.

**Témoin.** Sur une même face, C = (x, u, u) et D = (x, w, w) avec les variables dans l’ordre x, u, w : placer la copie de C avant celle de D au port de x donne la suite C, D, C, C, D, D, qui contient l’alternance C, D, C, D, donc un croisement. Avec deux implications parallèles d’une égalité, le cercle viole la promesse à tout écart et l’extrapolation reste exacte.

**Erreur constatée.** La valeur à l’écart formel zéro ne dépend que des groupes ; la promesse dépend de l’ordre des copies dans chaque groupe. Deux fils parallèles doivent être rangés en ordres opposés à leurs deux extrémités.

**Détecté par.** Test de la promesse de l’expérience (direction), puis contradicteur Astra et audit

**Portée de la réfutation.** Toute expérience de cette réduction doit contrôler la promesse à chaque appel, indépendamment des comptes.

**Condition de réexamen.** Aucun.

`depot:CYC-0074/experience` · `depot:CYC-0074/critique` · `depot:CYC-0074/audit`

## C-470 · Depuis tout état compatible différent de P il existe un premier retournement caché dirigé de longueur au plus douze qui conserve ou diminue la distance de Hamming à P.

CYC-0077 · [C-470@1](CLAIM_LEDGER.md#c-470)

**Hypothèses.** Réseau étiqueté reseau(6), bit de la liaison 0 fixé à 1 (A vers B), deux entrées et deux sorties par site. Les cycles simples cachés sont dirigés dans l’état où on les retourne.

**Témoin.** Hélice de 24 bits listée dans la formalisation. Ses 893 voisins ont pour distances 28, 32 et 36.

**Erreur constatée.** Tester seulement les pas à distance non croissante peut interdire tous les premiers mouvements.

**Détecté par.** Énumération des 55 857 supports cachés et contrôle indépendant du circuit.

**Portée de la réfutation.** La monotonie en distance de Hamming échoue dès le rayon 24. L’hélice rejoint P en dix mouvements.

**Condition de réexamen.** Autoriser des détours dont seule la dernière étape doit atteindre un rang inférieur.

`depot:CYC-0077/formalisation` · [verifier_rayon.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/verifier_rayon.py) · [verifier_detour.py](../../laboratoire/07_EXPERIMENTS/CYC-0077/verifier_detour.py)

## C-474 · Tout polymorphisme normalisé de (R, NAE₄) a une coordonnée dominante : une coordonnée dont la mise à 1 force la sortie à 1.

CYC-0078 · [C-474@1](CLAIM_LEDGER.md#c-474)

**Hypothèses.** Couple booléen (R, NAE₄), R = {0001, 0010, 0100, 1000, 0011}, NAE₄ = {0,1}⁴ sans 0000 ni 1111 ; positions ordonnées, sans négation ni constante, variables répétables dans une contrainte. Polymorphisme normalisé : f(0…0) = 0 ; les polymorphismes sont clos par négation de la sortie. Conjecture naturelle après la famille d ∨ (c ∧ g).

**Témoin.** h(a, b, c, t) = [a + b + c > t], d’arité 4, est un polymorphisme normalisé ; ses singletons a, b, c sont vrais mais aucun ne force 1 : avec t = 1 et un seul des trois autres à 1, h vaut 0. Identifier a et t donne b ∨ c.

**Erreur constatée.** Un singleton vrai n’est pas un ensemble forçant, et la vérité d’un singleton ne passe pas aux mineurs. La propriété juste porte sur une ou deux coordonnées forçantes.

**Détecté par.** Énumération exhaustive de la direction à l’arité 4 ; bibliothécaire Astra

**Portée de la réfutation.** Toute preuve de dureté par choix de coordonnées doit s’appuyer sur le forçage, pas sur la valeur des singletons.

**Condition de réexamen.** Aucun.

`depot:CYC-0078/litterature` · `depot:CYC-0078/experience` · `depot:CYC-0078/audit`

## C-480 · Pour tout graphe connexe, arêtes multiples permises, le premier niveau de Weisfeiler–Leman qui sépare les jumeaux du codage B est tw(G).

CYC-0080 · [C-480@1](CLAIM_LEDGER.md#c-480)

**Hypothèses.** Système de parités P(G, c) sur un graphe fini : une inconnue par arête, une équation par sommet. Codage B sans ordre : deux éléments-valeurs par arête, non étiquetés, et un élément par affectation locale admise de chaque sommet ; relations INC (incidence), et au choix VAL, LOC, PAIR, BLOC. Jumeaux : B(G, 0), qui a une solution, et B(G, 1_v), qui n’en a pas. k-WL : version sur les k-uplets, équivalente à la logique à comptage à k + 1 variables. tw : largeur arborescente. Version de la démonstration initiale, qui écrivait « graphe fini connexe » sans exclure les arêtes multiples. Énoncé corrigé, validé par l’audit : pour un multigraphe connexe sans boucle, le seuil est la largeur de sa subdivision ; il vaut tw(G), sauf pour une forêt avec une arête multiple, où il vaut 2.

**Témoin.** L’arête double : deux sommets reliés par deux arêtes. tw(G) = 1, mais 1-WL confond les jumeaux et 2-WL les sépare. Même constat sur le chemin à trois sommets dont une arête est doublée.

**Erreur constatée.** L’égalité entre la largeur de G et celle de sa subdivision suppose que G n’est pas une forêt à arête multiple : la subdivision d’une arête double contient un cycle.

**Détecté par.** Contradicteur Claude Opus 5.5 du cycle (Opus-contradicteur-logique), confirmé par l’auditeur

**Portée de la réfutation.** Réfute l’énoncé pour les multigraphes seulement. Le seuil tw(G) tient pour les graphes simples (C-477).

**Condition de réexamen.** Sans objet tant que le seuil est énoncé avec la subdivision ; à rouvrir si un codage des arêtes multiples sans subdivision est proposé.

`depot:CYC-0080/critique` · `depot:CYC-0080/audit` · [CYC-0080-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0080-reponse.md)

## C-484 · Toute symétrie pliée et idempotente de (A, OU₅) a une influence totale uniforme au plus 97/32 (forme forte de C2).

CYC-0082 · [C-484@1](CLAIM_LEDGER.md#c-484)

**Hypothèses.** Cas nº 16 : A = {00111, 01011, 01100, 01101, 10001, 10010} ⊂ {0,1}⁵, problème à promesse fiPCSP(A, OU₅). Symétrie : f : {0,1}ⁿ → {0,1} pliée (f(¬x) = ¬f(x)), idempotente (f(0…0) = 0, f(1…1) = 1), telle que toute matrice 5 × n à colonnes dans A ait une ligne de valeur 1. I[f] : influence totale sous la loi uniforme μ_{1/2} (somme des probabilités de pivot). Résultat sur ce sous-problème, sans conséquence sur P contre NP. Valeur proposée d'après les maxima mesurés aux arités 5 à 7 (atteints par X_4).

**Témoin.** F_{6,1}, arité 9 : trois premiers bits d'influence 121/128, six derniers d'influence 5/128 ; I = 393/128 > 97/32. Aucune matrice 5 × 9 à colonnes dans A ne viole la contrainte.

**Erreur constatée.** La constante était extrapolée des maxima mesurés jusqu'à l'arité 7 ; la famille X_k cesse d'être maximale à l'arité 9, où l'épaississement de la correction (rayon 1) rapporte davantage.

**Détecté par.** Contradicteur GPT (gpt-6.2-astra, autre famille de modèles), confirmé par l'auditeur Opus et par la direction

**Portée de la réfutation.** Réfute seulement la valeur 97/32. L'existence d'une borne finie (C2) reste ouverte, avec K ≥ 393/128.

**Condition de réexamen.** Sans objet pour la valeur ; la question de la borne se poursuit sous C-485.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** Le théorème 9 (C-482), qui ne fixe pas K, et la famille F_{k,1} (C-483), meilleure borne inférieure connue.

`depot:CYC-0082/critique` · `depot:CYC-0082/audit` · [CYC-0082-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0082-reponse.md)

## C-489 · La masse de rejet commune que garantit C-133, θₙ(1 − o(1)), peut témoigner d'un dépassement de seuil des deux règles prolongées de 49 sur une queue de longueurs.

CYC-0084 · [C-489@1](CLAIM_LEDGER.md#c-489)

**Hypothèses.** Condition de réexamen de la fiche du blocage « critère faux à la seule longueur calculée » : comparer θₙ(1 − o(1)) à 1/4, pour (c, β) fixé, β ∈ (0, 1).

**Témoin.** (c, β) = (1, 1/4) : à n = 103, θ₁₀₃ ≤ 2^(−412 571), et θₙ ≤ 2^(−411 047) pour tout n ≥ 103.

**Erreur constatée.** La garantie θₙ(1 − o(1)) tend vers zéro ; de plus, une minoration de la masse rejetée ne peut pas décider C-090, qui demande de majorer r_Q + r_K.

**Détecté par.** Corbeau de la longueur 49 (test des corbeaux), cycle 84 (explorations A, B, C), contradicteur du cycle 84 pour le seuil.

**Portée de la réfutation.** Toute voie qui passe par la seule domination θ de C-129 et C-133, pour β ∈ (0, 1) et c ≥ 1. Ne dit rien de la masse réellement rejetée ni de Bₙ + Rₙ.

**Condition de réexamen.** Un majorant de r_Q + r_K (masse réellement rejetée sous ν) sur une queue de longueurs, ou une constante de domination κ minorée indépendamment de n.

**Cause.** hypothèse trop faible

**Ce qu’elle a laissé.** Le mécanisme isopérimétrique et la route de Plünnecke–Ruzsa bornent toute comparaison entre classes de circuits de tailles voisines ; le témoin κ = 0,815 quand θ = 0 (n = 4, j = 6) montre que la vraie domination peut rester grande.

`depot:CYC-0084/critique` · `depot:CYC-0084/audit` · [CYC-0084-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0084-v2.md)

## C-492 · Le nombre r(F) de circuits minimaux est concentré sous ν⁼ⱼ, de sorte que la loi ρⱼ pondérée par r est proche de ν⁼ⱼ (Λⱼ → 0), ce qui ferait du recâblage une voie autonome vers Δₙ → 0 (issue (a) de CYC-0086).

CYC-0086 · [C-492@1](CLAIM_LEDGER.md#c-492)

**Hypothèses.** Base B₂, niveaux fixés k ≤ n − 1 ; le régime m/n³ → ∞ n'est pas tranché.

**Témoin.** k = 2 : Λ₂ = TV(ν⁼₂, ρ₂) = 96/475 pour tout n ≥ 3 ; à n = 5, Λ croît de 0,202 (k = 2) à 0,549 (k = 7).

**Erreur constatée.** Le facteur ∏(2bᵢ−3)!! dépend de la taille des blocs associatifs : les fonctions à grand bloc ET ou OU ont beaucoup plus de circuits minimaux que les autres, et cet écart ne se moyenne pas.

**Détecté par.** Explorateurs A (théorème 4), B (tables exactes) et C (corollaire RO), indépendamment ; confirmé par la critique et l'audit de CYC-0086.

**Portée de la réfutation.** Tout niveau fixé k ≥ 2 quand n → ∞ ; au régime m/n³ → ∞ la question reste ouverte et l'inférence commune va vers Λ → 1, donc dans le même sens.

**Condition de réexamen.** Un mécanisme de moyenne sur des circuits minimaux différents (M2 de B) démontré au niveau m, ou une repondération 1/r qui rende la chaîne de recâblage stationnaire pour ν⁼ⱼ sans changer le profil.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** Le lemme des polarités (action libre, facteur 2^(k−1)), la formule exacte de r sur la tranche, la chaîne de recâblage réversible avec rejet, le lemme d'atténuation et le test de densité sur S₃ (théorème D).

`depot:CYC-0086/demonstration` · `depot:CYC-0086/experience` · `depot:CYC-0086/audit`

## C-494 · La borne d'OpenAI de VP ≠ VNP (manuscrit du 23 novembre 2026) admet un seuil de croissance du degré D*(n) au-delà duquel elle casse, et ce seuil sépare le cas arithmétique du cas d'un circuit booléen arithmétisé (question figée de CYC-0081).

CYC-0081 · [C-494@1](CLAIM_LEDGER.md#c-494)

**Hypothèses.** Circuits arithmétiques non uniformes, portes +, −, ×, constantes libres ; degré formel du circuit non borné ; cible : composante de degré n d'une famille de VNP.

**Témoin.** Homogénéisation de Strassen : taille O(s·n²) pour la composante de degré n, sans hypothèse sur le degré du circuit (Bürgisser 2024, prop. 2.2) ; pour un circuit booléen, P = f_n + Σ(Zᵢ² − Zᵢ)Qᵢ a une composante de degré n différente de f_n quel que soit son degré.

**Erreur constatée.** Le degré du circuit n'intervient jamais dans la borne : seule la composante de degré n est lue, et l'homogénéisation l'extrait à faible coût. Ce qui sépare le cas booléen est la réduction modulo l'idéal du cube.

**Détecté par.** Bibliothécaire de CYC-0081 (Opus, 29 novembre 2026) ; suspension par la direction le même jour ; repris par la fiche de cadrage de la route algébrique (6 décembre 2026).

**Portée de la réfutation.** Toute variante du rejeu paramétrée par le degré formel du circuit ; aussi toute variante paramétrée par l'ordre d'accord m ≤ n modulo Iᵐ, pour un argument qui ne lit que la composante de degré n.

**Condition de réexamen.** Un argument qui lit autre chose que la composante de degré n, ou un relèvement d'ordre dépendant de la cible et de coût polynomial pour une famille de VNP.

**Cause.** question mal posée

**Ce qu’elle a laissé.** Le dossier de sources du cycle (rôle exact du degré dans les budgets d'OpenAI, lignes du texte), le lien Strassen–Bürgisser, les bornes fonctionnelles de Forbes–Kumar–Saptharishi, et la reformulation du blocage par l'idéal du cube (fiches 2026-11-29-blocage-partie-multilineaire et 2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits).

`depot:CYC-0081/litterature`

## C-498 · La branche d'étirement d'OpenAI, telle qu'écrite, s'applique aussi aux circuits qui ne calculent f_n que sur le cube {0,1}^(2n) (passage au booléen par la branche de rejeu).

CYC-0088 · [C-498@1](CLAIM_LEDGER.md#c-498)

**Hypothèses.** Branche d'étirement (§§ 3–9) du manuscrit d'OpenAI « VP and VNP are different », révision 3344da59 ; circuits arithmétiques non uniformes, portes +, −, ×, constantes libres ; calcul fonctionnel : C ≡ f_n modulo I = (Z² − Z) ; caractéristique 0 et F₂.

**Témoin.** C₁ = C avec l'entrée Z_(1,0) remplacée par Z_(1,0)·Z_(1,0) : juste sur tout le cube, 2^(n−1) cases du motif fausses ; C₀ (carrés sur le groupe 1) : composante de degré n nulle ; vérifiés en Lean pour n = 2, 3 sur ℤ et F₂.

**Erreur constatée.** La branche lit une donnée de structure (cases du motif), que la seule justesse sur le cube ne fixe pas : elle fixe la somme des coefficients de chaque support (lisible par Möbius), dont la case diffère du défaut de repliement δ, porté par les degrés ≥ n + 1.

**Détecté par.** Explorateurs A, B et C du CYC-0088 (indépendants), rédacteur, contradicteur, formaliseur et auditeur (Opus, 7 décembre 2026).

**Portée de la réfutation.** Toute lecture de la branche de rejeu pour des circuits booléens arithmétisés de degré formel non borné ; ne dit rien de la vérité du théorème pour les circuits fonctionnels (la branche ne s'applique pas, elle n'est pas réfutée).

**Condition de réexamen.** Une conversion « fonctionnel → défaut nul » de coût ≤ 2^(n^σ) propre à f_n ; un traitement par lots de r évaluations booléennes en Õ(rn) ; ou une réponse à Q4 (C-497).

**Cause.** lemme manquant

**Ce qu’elle a laissé.** Les lemmes A et B (sur tout anneau commutatif, Lean), le seuil exact « défaut nul ⇔ lecture juste », la table complète V/E/S des §§ 3–9, la proposition C′ (H1 ∧ H2 ⇒ borne au motif), l'ouverture Frobenius en caractéristique fixe (C-496), la question Q4 (C-497), les programmes de 07_EXPERIMENTS/CYC-0088.

`depot:CYC-0088/audit` · `depot:CYC-0088/critique` · `depot:CYC-0088/formalisation` · `depot:CYC-0088/experience` · [CYC-0088-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0088-v2.md)

## C-503 · Une minoration du degré du Nullstellensatz par « voisinages biparts » (transposition de Romero et Tunçel 2022, maille impaire au lieu de la maille) vaut pour la 3-coloration des G_{k,r}.

CYC-0087 · [C-503@1](CLAIM_LEDGER.md#c-503)

**Hypothèses.** Graphes G_{k,r}, maille 4, maille impaire min(2k+1, 2r+3) ; codage booléen ; tout corps.

**Témoin.** G_{2,1} (graphe de Grötzsch) et tous les G_{k,r} sur 𝔽₂ : degré 3, certificat entier vérifié en Lean.

**Erreur constatée.** Le lemme ne voit pas la parité globale de l'enroulement, que l'idéal dérive en degré constant à travers les 4-cycles.

**Détecté par.** Bibliothécaire et trois explorateurs de CYC-0087, confrontation de la direction.

**Portée de la réfutation.** Réfute la transposition en toute caractéristique où elle ne distingue pas 2 ; ne dit rien d'un argument propre à la caractéristique 0.

**Condition de réexamen.** Seulement avec un ingrédient propre à la caractéristique 0 (designs à dénominateurs pairs) ou sur des graphes sans 4-cycles.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** Le critère dual et l'obstruction 2-adique : tout design sur ℚ doit avoir un dénominateur pair.

`depot:CYC-0087/audit` · `depot:CYC-0087/confrontation`

## C-507 · La famille V₀ f(W₀) du manuscrit, avec f de degré au plus R − 1, atteint le plus petit rang c(r, Q, R).

CYC-0089 · [C-507@1](CLAIM_LEDGER.md#c-507)

**Hypothèses.** Entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q ; étiquettes B = [r]^Q × [r]^Q, D = r^{2Q}, N = r^Q ; E(u, w) = positions où le premier horaire de w diffère du second de u ; M admissible si M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1 ; c(r, Q, R) = plus petit rang de I − M ; x = R²/Q.

**Témoin.** (r, Q, R) = (2, 3, 2) : la meilleure f donne le rang 10, une partition de B′ en 8 cliques bidirigées donne 8, et un ensemble acyclique de 8 étiquettes prouve c = 8. De même (2, 4, 3) : 13 contre 10.

**Erreur constatée.** Une matrice admissible n'a pas à être un polynôme en W₀ : les translatés d'un code linéaire donnent des blocs de rang 1 que la famille n'atteint pas.

**Détecté par.** Explorateur B (partitions en cliques), confirmé par le rédacteur, le contradicteur et l'auditeur.

**Portée de la réfutation.** Réfute l'optimalité sur deux petits cas, r = 2. Ne dit rien de l'asymptotique : la constante de l'exposant de ln(D/c) reste entre r²/(2(r² − 1)) et 1.

**Condition de réexamen.** Une preuve que la constante de l'exposant vaut r²/(2(r² − 1)), ou une famille de matrices qui l'améliore pour Q grand.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** La famille donne le bon ordre : ln(D/c) = Θ(R²/Q), et l'ordre du plancher du schéma ne dépend pas de la constante.

`depot:CYC-0089/audit` · `depot:CYC-0089/demonstration` · [CYC-0089-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md)

## C-509 · Pour tout K équilibré, la borne de C-504 se transporte après normalisation : c_{K×K}(R)/|K|² ≥ P[X − X′ ≥ R].

CYC-0089 · [C-509@1](CLAIM_LEDGER.md#c-509)

**Hypothèses.** Entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q ; étiquettes B = [r]^Q × [r]^Q, D = r^{2Q}, N = r^Q ; E(u, w) = positions où le premier horaire de w diffère du second de u ; M admissible si M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1 ; c(r, Q, R) = plus petit rang de I − M ; x = R²/Q. K équilibré.

**Témoin.** r = 4, Q = 4, R = 3, K = tranche de poids 2 de {0,1}⁴ : c_X/|K|² = 1/36 < 9/256. r = 2 : boule de rayon ⌊(R − 1)/2⌋, c_X = 0. r = 3, tranche à Q/3 lettres 2, R > 2Q/3 : c_X = 0.

**Erreur constatée.** L'équilibre ne contrôle que les fréquences position par position ; il n'empêche pas K d'être de petit diamètre ou d'avoir des statistiques additives concentrées.

**Détecté par.** Explorateurs A, B et C, chacun avec son contre-exemple ; rejoué par le contradicteur et l'auditeur.

**Portée de la réfutation.** Réfute le transport uniforme en des points isolés. Pour r ≥ 3, K équilibré et R entre √Q et le diamètre minimal d'un K équilibré, la question reste ouverte (C-510).

**Condition de réexamen.** Une anticoncentration pour la loi uniforme sur un K équilibré : une fonction lipschitzienne sur K dont les écarts φ(d) − φ(a) dépassent R avec probabilité au moins e^{−κR²/Q}.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** Le transport par une φ lipschitzienne sur K reste vrai (C-508) ; pour les produits, la borne pleine se transporte.

`depot:CYC-0089/audit` · `depot:CYC-0089/demonstration` · [CYC-0089-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md) · [CYC-0089-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2-errata.md)

## C-511 · Les paramètres de la référence de l'énoncé de CYC-0089, r ≈ √log n/(log log n)² et Q ≈ log n/log log n pris avec la constante 1, respectent la contrainte 12D² ≤ M du modèle.

CYC-0089 · [C-511@1](CLAIM_LEDGER.md#c-511)

**Hypothèses.** Modèle de coût de l'énoncé de CYC-0089, D = r^{2Q}, M ≤ 3n.

**Témoin.** Avec les constantes 1, 4Q·log₂ r/(ℓ − 2) vaut 1,03 à ℓ = 2^40 et tend vers 2 : D² dépasse n/4.

**Erreur constatée.** La direction a résumé « Q = ⌊λ₀/(128ν)⌋ » en « Q ≈ log n/log log n » dans la ligne « Référence » de l'énoncé.

**Détecté par.** Contradicteur du cycle.

**Portée de la réfutation.** Ne touche pas le manuscrit, dont les paramètres exacts respectent la contrainte ; touche seulement la phrase de l'énoncé et le Θ de la version 1.

**Condition de réexamen.** Aucun : la version 2 démontre la majoration avec un choix explicite.

**Cause.** question mal posée

**Ce qu’elle a laissé.** Un énoncé figé doit recopier les paramètres d'une source avec leurs constantes.

`depot:CYC-0089/critique` · [CYC-0089-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0089-reponse.md) · `depot:CYC-0089/audit`

## C-517 · Deux clauses à trois littéraux sans variable commune s'écrivent en trois termes élémentaires, comme deux clauses à deux littéraux.

CYC-0090 · [C-517@1](CLAIM_LEDGER.md#c-517)

**Hypothèses.** Termes élémentaires 1_A·i^ℓ·(−1)^q sur 𝔽₂ⁿ (A sous-espace affine, ℓ forme linéaire, q de degré au plus deux), coefficients complexes ; R est le plus petit nombre de termes d'une écriture exacte, R_ℝ sa version à termes et coefficients réels ; C_k est l'indicatrice d'une clause de k littéraux. Rang exact, pas approché. Affirmation portée par la fiche de cadrage du 6 décembre 2026 comme porte à éprouver.

**Témoin.** C₃ ⊗ C₃ n'a aucune écriture à trois termes. En posant x₃ = 0 et en sommant sur y₂ et y₃ on obtient C₂ ⊗ (3, 4) sur trois bits, qui n'est combinaison d'aucun ensemble de un, deux ou trois des 1 080 termes (cinq programmes écrits séparément).

**Erreur constatée.** En largeur trois, (−1)^{δ₀} est une phase de degré trois : le troisième terme de l'identité de paire n'est plus élémentaire. La classification montre que toute écriture à trois termes de C₂ ⊗ C₂ contient ce terme, et le recollement le force en largeur trois.

**Détecté par.** Explorateurs A, B et C de CYC-0090 par trois mécanismes distincts ; expérience indépendante, contradicteur et auditeur.

**Portée de la réfutation.** Paires de clauses sans variable commune dont l'une a trois littéraux ou plus, et paires ternaires qui partagent une seule variable de même signe. Ne dit rien des groupes de trois clauses ou plus, du rang approché, ni des paires qui partagent deux variables ou une variable de signes opposés, où trois termes suffisent pour une raison élémentaire.

**Condition de réexamen.** Une écriture de trois clauses ternaires en sept termes ou moins ; ou une écriture de C₂ ⊗ C₂ ⊗ C₃ en cinq termes, qui réfuterait l'hypothèse de doublement (C-518) ; ou un mécanisme nommé pour des groupes de trois clauses ou plus.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** Le théorème du rang quatre (C-515) ; la liste complète des deux écritures à trois termes de C₂ ⊗ C₂ ; le lemme de contraction ; cinq énumérations concordantes des termes élémentaires ; les identités à trois termes des paires de clauses qui se recouvrent.

`depot:CYC-0090/demonstration` · `depot:CYC-0090/experience` · `depot:CYC-0090/critique` · `depot:CYC-0090/formalisation` · `depot:CYC-0090/audit` · [CYC-0090-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0090-v2.md) · [CYC-0090-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0090-reponse.md)

## C-526 · P(G_{k,r}) entre dans le cadre du théorème 6.1 de Krajíček 2000, de sorte que le critère de la caractéristique d'Euler décide la croissance du degré sur 𝔽_p.

CYC-0091 · [C-526@1](CLAIM_LEDGER.md#c-526)

**Hypothèses.** Graphes de Mycielski généralisés G_{k,r} = M_r(C_{2k+1}), k, r ≥ 1, de maille impaire g = min(2k+1, 2r+3) ; système P(G) de la 3-coloration au codage booléen ; Nullstellensatz (NS) et calcul polynomial (PC) ; d^F degré de réfutation sur le corps F. Affirmation L3 de la carte des obligations du cycle, éprouvée par lecture de la source.

**Témoin.** Pour k ≥ 2, P(G_{k,r}) n'est symétrique par aucun langage pur au sens des définitions 1.3 à 1.6 ; son groupe d'automorphismes est d'ordre 2n (proposition 7.2, lemme 7.1).

**Erreur constatée.** Le théorème 6.1 ne vaut que pour des familles uniformes, symétriques par toutes les permutations ; l'exemple 1.8 exclut l'ordre, et la famille porte un ordre sur ses niveaux. Coder la structure dans les variables ne la rend pas uniforme.

**Détecté par.** Direction (lecture du théorème 6.1), rédacteur (proposition 7.2), contradicteur (objection O2), auditeur.

**Portée de la réfutation.** La famille telle quelle, au sens strict. Pour une famille plus riche qui la contiendrait, l'argument K₄ n'est complet que dans un cas sur trois.

**Condition de réexamen.** Une version du théorème 4.1 de Krajíček 2000 pour un groupe diédral ou cyclique, ou pour une structure ordonnée ; ou un cas K₄ tranché.

**Cause.** lemme manquant

**Ce qu’elle a laissé.** La non-uniformité démontrée (C-523), le groupe d'automorphismes d'ordre 2n, et la fermeture argumentée de la piste 2 au profit de la piste 1 (maille impaire).

`depot:CYC-0091/demonstration` · `depot:CYC-0091/experience` · `depot:CYC-0091/critique` · `depot:CYC-0091/formalisation` · `depot:CYC-0091/audit` · [CYC-0091-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [CYC-0091-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md) · [notes-direction.md](../../laboratoire/01_PROBLEM/cycle-0091/notes-direction.md)

## C-535 · Une borne obtenue en moyennant sur des potentiels tirés indépendamment d'une position à l'autre, à loi symétrique, suffit à minorer c_X(R) par une quantité qui ne dépend que de R/Q, de N(X) et du nombre d'étiquettes éloignées.

CYC-0093 · [C-535@1](CLAIM_LEDGER.md#c-535)

**Hypothèses.** Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

**Témoin.** Cube binaire de dimension k = 4 recopié sur Q positions, t = R/Q = ½ : la borne additive vaut 15,3 (Q = 4), 0,107 (Q = 16), 8,0·10⁻³⁰ (Q = 256), en fractions exactes, alors que 37 ≤ c_X ≤ 48 pour tout Q.

**Erreur constatée.** Pour une étiquette à distance m, un tel tirage donne P[φ(d) − φ(a) ≥ R] ≤ e^{−R²/(2m)} (pas symétriques bornés) : la borne décroît avec le nombre de positions, alors que c_X ne dépend que des égalités entre lettres.

**Détecté par.** Direction au cadrage du 8 décembre (limite signalée), bibliothécaire H (exemple du cube recopié), explorateurs B et C, rédacteur (proposition 19).

**Portée de la réfutation.** Réfute l'usage de la borne additive pour la question « par le nombre d'horaires ». Ne réfute pas la borne additive elle-même (C-528), qui répond à l'obligation O1 du cycle 89 (C-510). Un potentiel non symétrique adapté à X (les mêmes lettres « hautes » à chaque copie) atteint l'ordre exact sur ce témoin.

**Condition de réexamen.** Un tirage de potentiels qui suit les corrélations de X et donne une décroissance en N^{−κt²} sans théorème cité.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** La borne additive reste la bonne réponse quand toutes les distances sont connues ; elle retrouve l'ordre du cas où toutes les étiquettes sont peuplées.

`depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

## C-536 · Dans le modèle de coût à horaires libres, un plancher de la forme n^{1−o(1)} vaut pour toute formule du modèle.

CYC-0093 · [C-536@1](CLAIM_LEDGER.md#c-536)

**Hypothèses.** Horaires : mots de [r]^Q, distance de Hamming dist ; étiquette u = (a_u, d_u) ; X ensemble fini d'étiquettes ; N(X) = nombre d'horaires distincts de X ; M admissible pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1 (diagonale comprise) ; c_X(R) = plus petit rang de I_X − M ; Far_s(X) = étiquettes avec dist(a, d) ≥ sQ ; t = R/Q. Modèle de coût à horaires libres de l'énoncé de CYC-0093 : formule à au plus trois littéraux par clause et trois occurrences par variable, horaires de variables équilibrés (au plus 2n/r variables par lettre et par position), coût 2Qr·C_q·(2|X|+1)^{r·h·c}·2^{2n/r}, q = ⌊3nR/Q⌋. Famille 𝓕(λ₀) : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3.

**Témoin.** Formule à clauses deux à deux sans variable commune, r = max(2, ⌊n/3⌋), R = 1, Q = 3n + 1, même horaire constant pour une clause et ses variables : toutes les étiquettes sont (σ, σ), c = 0, et E ≤ log₂(2(3n + 1)·r) + 8.

**Erreur constatée.** Le coût ne voit que les étiquettes : quand les variables d'une clause peuvent partager l'horaire de leur clause sans rompre l'équilibre, aucune étiquette n'est éloignée.

**Détecté par.** Les trois explorateurs et le bibliothécaire, séparément ; le contradicteur a corrigé le cas n ≤ 5 (r = 1 sortait du modèle).

**Portée de la réfutation.** Montre qu'un plancher demande une hypothèse sur la formule ; le trou spectral du graphe d'incidence suffit (C-532).

**Condition de réexamen.** Une caractérisation des formules pour lesquelles le plancher vaut (expansion plus faible, largeur arborescente).

**Cause.** contre-exemple

**Ce qu’elle a laissé.** Le plancher vaut sur les formules expansives à trois occurrences ; un seul horaire de clause coûte au contraire E ≥ n − log₂(n + 1).

`depot:CYC-0093/audit` · `depot:CYC-0093/demonstration` · [CYC-0093-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md) · [CYC-0093-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md)

## C-544 · L'inégalité de chute de rang d'une matrice de polynômes ne donne, dans le modèle de Dias et Lima, qu'un plancher de l'ordre de 2^{√n}.

CYC-0095 · [C-544@1](CLAIM_LEDGER.md#c-544)

**Hypothèses.** Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

**Témoin.** Le cadrage du 9 décembre et le dossier D écrivaient que l'inégalité « ne dépasse pas √n ». Le théorème 13 donne E_DL(F) ≥ θ·n^{2/3}/29,1 − 1 sur 𝓕(λ₀) par la même inégalité, sous sa forme fine.

**Erreur constatée.** Le cadrage employait la forme grossière (k − mauvais − ρ_t) sur une petite famille ; la forme par blocs de colonnes garde, groupe par groupe, la partie positive de (variables − lignes − clauses), dont l'espérance sur une famille aléatoire est de l'ordre de l'écart-type.

**Détecté par.** Explorateur B ; confirmé par le rédacteur, le contradicteur et l'auditeur.

**Portée de la réfutation.** Réfute une phrase du cadrage, pas un résultat de cycle. L'argument par familles produit à probabilité uniforme plafonne lui-même vers n^{2/3}·√log n (proposition 16).

**Condition de réexamen.** Sans objet pour la phrase réfutée. Pour aller au-delà de n^{2/3} : familles non uniformes ou adaptées à la conception, ou inégalité de rang conjointe.

**Cause.** hypothèse trop faible

**Ce qu’elle a laissé.** L'inégalité de chute de rang reste l'outil central : elle porte l'absorption à plusieurs lignes et le plancher en n^{2/3}.

`depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

## C-545 · Il existe, sur les formules expansives à trois occurrences par variable, un schéma à produit de clauses dont la taille des groupes, le nombre de lignes de mesure et l'ordre de Taylor sont tous d'ordre √n à des logarithmes près (coût 2^{Õ(√n)}), ou plus généralement un schéma de coût de type produit 2^{o(n^{2/3})}.

CYC-0095 · [C-545@1](CLAIM_LEDGER.md#c-545)

**Hypothèses.** Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

**Témoin.** Pour F ∈ 𝓕(λ₀), tout schéma avec max s_t ≤ θn/4 et (max s_t)·(max ρ_t)² ≤ θ³n²/24576 a max q_t + 1 > min(3θn/128, θ³n²/(8192·max s_t·max ρ_t)) : avec s_t et ρ_t d'ordre √n, l'ordre de Taylor serait d'ordre n.

**Erreur constatée.** Dans chaque groupe, le nombre de variables d'une famille aléatoire moins le nombre de ses clauses fluctue comme un écart-type ; les lignes de mesure doivent couvrir ces fluctuations en presque tous les points, faute de quoi le déterminant de la famille aurait trop de racines.

**Détecté par.** Explorateur B (théorème), contre la conjecture E8 de l'explorateur C et la conception de la section 9 de Dias et Lima 2026, écrite au conditionnel.

**Portée de la réfutation.** Sur 𝓕(λ₀) ; pour le coût de type produit en ce qui concerne le coût, pour les deux types en ce qui concerne les paramètres. Ne dit rien de la 3-CNF aléatoire du théorème 8.3 de la source, ni d'un coût entre n^{2/3} et n/√log n.

**Condition de réexamen.** Une formule ou une famille hors de 𝓕(λ₀) où une telle conception existe ; un plancher pour le type « programmation dynamique ».

**Cause.** contre-exemple

**Ce qu’elle a laissé.** La question reste ouverte entre n^{2/3} et n·(log log n)²/√log n : un schéma qui suivrait le profil de la proposition 16 serait un gain réel sur le manuscrit.

`depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

## C-546 · Les planchers des cycles 89 et 93 pour le schéma par horaires (C-506, C-532, C-533) sont des planchers de son coût dans le modèle de Dias et Lima.

CYC-0095 · [C-546@1](CLAIM_LEDGER.md#c-546)

**Hypothèses.** Modèle des schémas à produit de clauses de Dias et Lima 2026 (arXiv:2611.00517v1, définition 5.1) : pour chaque occurrence o = (e, v), une forme P_o(T) ∈ ℚ[T]^n de degré ≤ R avec P_o(0) = e_v ; points X ⊂ ℚ ∖ {0}, ordres q_t, récupération exacte jusqu'au degré M·R ; en chaque point, groupes S_{t,h}, groupe α_t(e) de chaque clause, espaces de mesure 𝓡_{t,h}, avec P_{e,v}(t) restreint à S_{t,h} dans 𝓡_{t,h} pour h ≠ α_t(e). s_t = taille du plus grand groupe, ρ_t = Σ_h dim 𝓡_{t,h}. Coût de type produit : max_t max(2^{s_t}, 2^{ρ_t}, C(n, min(q_t, ⌊n/2⌋))) ; E_DL(F) = plus petit log₂ du coût ; nombre de points non facturé. Famille 𝓕(λ₀) du cycle 93 : n variables, n clauses, graphe d'incidence biparti (3, 3)-régulier de deuxième valeur singulière ≤ λ₀ < 3, θ = 1 − λ₀/3. Schéma par horaires : manuscrit d'OpenAI, section 2.7.

**Témoin.** Plan de Fano, instance I5, M₀ = 0 : r·h·c = 96, alors que ρ^C_t = 7 = n et ρ^min_t vaut 3, 6, 6. En général ρ_t ≤ n, alors que sur 𝓕(λ₀) r·h·c ≥ (3θ/(8e))·r·n : le rapport tend vers 0 quand r grandit.

**Erreur constatée.** Le manuscrit compte r·h·c lignes écrites et facture (2D + 1) valeurs par ligne ; le modèle de Dias et Lima facture la dimension des espaces de mesure par groupe, qui ne dépasse pas la taille du groupe.

**Détecté par.** Bibliothécaire du cycle 95, puis les trois explorateurs séparément.

**Portée de la réfutation.** Ne réfute pas C-506, C-532 ni C-533, qui sont énoncées dans le modèle de coût de leurs cycles (le compte du manuscrit). Réfute seulement leur lecture comme planchers du modèle publié. Dans ce modèle valent, pour le schéma par horaires, le plancher général (C-539) et celui des schémas statiques (C-541).

**Condition de réexamen.** Un minorant de ρ^min_t du schéma par horaires de l'ordre de c_X(R), en un seul point.

**Cause.** hypothèse trop faible

**Ce qu’elle a laissé.** Le minorant de rang des cycles 89 et 93 revient sans le facteur r sur ρ^C_t : ρ^C_t ≥ (θn/8)·N^{−8(R_s−1)/m_s} (C-542).

`depot:CYC-0095/audit` · `depot:CYC-0095/demonstration` · [CYC-0095-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md) · [CYC-0095-v2-errata.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md)

## C-558 · Faux : « D_F(T) = 3d pour tout tenseur de rang > 2 sur F̄ » étendu à F = 𝔽₂ (question 1 de l'énoncé figé du cycle ; ce n'est pas un énoncé de Xie 2026, qui porte sur ℂ).

CYC-0096 · [C-558@1](CLAIM_LEDGER.md#c-558)

**Hypothèses.** Équations de décomposition en deux termes f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, variables libres sans axiome booléen ; certificat du Nullstellensatz Σ g_J f_J = 1, degré max deg(g_J f_J) ; T tenseur d'ordre d ≥ 2 sur un corps F, de format quelconque, de rang > 2 sur F̄.

**Témoin.** W = e₁e₁e₂ + e₁e₂e₁ + e₂e₁e₁ sur 𝔽₂ : certificat de degré 6 au lieu de 9.

**Erreur constatée.** Le minorant 3d repose sur un témoin dual qui divise par 2 ; en caractéristique 2 une quadrique nulle sur Segre fournit un certificat dès le degré 2d.

**Détecté par.** Explorateurs A, B et C du cycle 96, indépendamment ; confirmé par la direction, l'expérimentateur, l'audit et Lean.

**Portée de la réfutation.** Toute caractéristique 2, tout tenseur de rang > 2, deux termes, variables libres.

**Condition de réexamen.** Si la convention change (axiomes booléens, degré des seuls multiplicateurs) ou pour r ≥ 3 termes, où la chute en caractéristique ≤ r est conjecturée (C-559).

**Cause.** contre-exemple

**Ce qu’elle a laissé.** D = 3d reste vrai pour toute caractéristique ≠ 2 (C-551) ; seule la division par 2 du témoin manque en caractéristique 2.

`depot:CYC-0096/demonstration` · [CYC-0096-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · `depot:CYC-0096/critique` · `depot:CYC-0096/experience` · `depot:CYC-0096/formalisation` · `depot:CYC-0096/audit`

## C-562 · Pour tout semi-anneau S de la convention, sup_{n,z} |D(z)| = ν(S) (conjecture de l'exploration A du cycle CYC-0097).

CYC-0097 · [C-562@1](CLAIM_LEDGER.md#c-562)

**Hypothèses.** S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

**Témoin.** 𝒫(ℤ₄) (réunion, somme de Minkowski) : ν = 3, et max |D(z)| = 2 pour tout n ≥ 1 (preuve pour tout n ; n = 3 exhaustif sur 16 777 216 points).

**Erreur constatée.** La forme produit u_a = ⊗ᵢ Z_{i,aᵢ} impose des contraintes que ν ignore : un rail qui est une classe de {0, 2} force H = ℤ₄.

**Détecté par.** Explorateur C du cycle 97 ; confirmé par le rédacteur, l'expérimentateur, le contradicteur et l'auditeur.

**Portée de la réfutation.** Tous les semi-anneaux commutatifs idempotents de la convention ; la conjecture venait de l'exploration A du cycle 97.

**Condition de réexamen.** Une caractérisation des S où ν est atteint, ou une description intrinsèque de sup |D(z)|.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** Égalité si ν(S) ≤ 2 et dans les treillis distributifs ; égalité observée dans 𝒫(ℤ₆) pour n ≤ 3 ; la borne |D(z)| ≤ ν(S) reste vraie.

`depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

## C-568 · Les circuits factorisés de P_F (produit sur les variables) et de Q_F (produit sur les clauses) égalent leurs sommes, et l'extraction en O(r) opérations et v tests vaut sans commutativité de ⊗ (énoncé de la fiche du masque, section « Portée », et du rapport O, théorème 1, point 8).

CYC-0097 · [C-568@1](CLAIM_LEDGER.md#c-568)

**Hypothèses.** S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

**Témoin.** Matrices booléennes 2 × 2, F = (x₁ ∨ x₂)(¬x₁) : le circuit factorisé de P_F diffère de sa somme en 1 350 points sur 3 000.

**Erreur constatée.** La factorisation regroupe les facteurs par variable puis par clause, ce qui réordonne les produits ; la scission seule n'utilise pas la commutativité, les circuits si.

**Détecté par.** Explorateur B du cycle 97 ; confirmé par le contradicteur et l'auditeur.

**Portée de la réfutation.** Fiche du masque (section « Portée ») et rapport O (théorème 1, point 8), qui annonçaient l'extraction sans commutativité.

**Condition de réexamen.** Un circuit polynomial non commutatif pour P_F et Q_F.

**Cause.** hypothèse trop faible

**Ce qu’elle a laissé.** L'identité G_F = f̂, le certificat et l'extraction en boîte noire en r évaluations tiennent sans commutativité.

`depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

## C-569 · Si 𝒵 est stable par l'échange des rails, l'erreur optimale de restitution vaut (N − C_q)/(N + 1) (lecture de la fiche de l'erreur optimale, qui donnait cette quantité comme la valeur de la restitution).

CYC-0097 · [C-569@1](CLAIM_LEDGER.md#c-569)

**Hypothèses.** S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; H = ⊕_{a≠b} u_a ⊗ u_b ; f̂ = H ⊕ ⊕_{f(a)=1} u_a ⊗ u_a ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} (énoncé figé de CYC-0097). ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ. Résultat local en boîte noire ; il ne porte ni sur un vérificateur qui lit le circuit, ni sur le coût en bits, ni sur P contre NP.

**Témoin.** Π₃ (plats affines de 𝔽₃), 𝒵 = S²ⁿ : n = 2, q = 1, valeur exacte 3/5 contre 2/5 ; n = 1, q = 1, 1/3 contre 0.

**Erreur constatée.** Deux témoins visibles au même point peuvent rendre la même valeur : la réponse dit qu'un témoin existe sans dire lequel.

**Détecté par.** Explorateurs A, B et C du cycle 97, indépendamment ; confirmé par l'expérimentateur, le contradicteur et l'auditeur.

**Portée de la réfutation.** Fiche de l'erreur optimale, qui donnait (N − C_q)/(N + 1) comme « valeur de la restitution ».

**Condition de réexamen.** Aucun : la valeur exacte sous symétrie est donnée par l'affirmation sur la restitution du même cycle.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** (N − C_q)/(N + 1) reste une minoration pour tout 𝒵, et la valeur exacte quand la réponse désigne le témoin.

`depot:CYC-0097/demonstration` · [CYC-0097-v2.md](../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) · `depot:CYC-0097/critique` · [CYC-0097-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md) · `depot:CYC-0097/experience` · `depot:CYC-0097/formalisation` · `depot:CYC-0097/audit`

## C-578 · Conjecture C2 : D_p(n) ≤ D_p(n − 1) + 2 pour tout n ≥ 1 et tout p.

CYC-0098 · [C-578@2](CLAIM_LEDGER.md#c-578)

**Hypothèses.** Principe du rang matriciel à variables libres : équations f_{ij} = Σ_k x_{ik}y_{kj} − δ_{ij}, X de taille (n+1)×n, Y de taille n×(n+1), sans axiome booléen ; certificat du Nullstellensatz Σ g_{ij} f_{ij} = 1 sur un corps F, degré D_F(n) = max deg(g_{ij} f_{ij}) ; D_p(n) pour F = 𝔽_p. Cas d = 2, r = n de C-559.

**Témoin.** n = 1 : D(0) = 0 (l'équation de XY = I₁ avec X de taille 1 × 0 se réduit à −1 = 0) et D(1) = 4.

**Erreur constatée.** Bord mal posé dans l'énoncé de la conjecture : « n ≥ 1 » fait intervenir D(0).

**Détecté par.** Auditeur du cycle 98, à la relecture des affirmations.

**Portée de la réfutation.** Le seul cas n = 1.

**Condition de réexamen.** Sans objet : la conjecture pour n ≥ 2 est C-579.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** C-579, identique pour n ≥ 2.

`depot:CYC-0098/audit`

## C-582 · La majoration M+1 ≤ (S+1) 2^t binom(n,t) s’étend aux trois modèles si I varie par occurrence, ou si seules les oppositions entre les deux fils à une coupe ET choisie par trace comptent.

CYC-0099 · [C-582@1](CLAIM_LEDGER.md#c-582)

**Hypothèses.** Chacune des deux extensions est testée séparément sur G. Les choix portent sur les OUI minimaux. Le contexte extérieur est exclu des échanges entre fils.

**Témoin.** G sur toutes les parités ternaires. Élimination signée et contrôle local des préfixes à partir de cinq noms.

**Erreur constatée.** Les fixations locales ne sont pas simultanées. Les échanges entre frères ignorent le contexte partagé.

**Détecté par.** Explorations A, B et C puis démonstration et contradiction indépendantes.

**Portée de la réfutation.** Échec en taille sur G pour chacune des variantes. Sur F₃ le piège du OU partagé attaque uniquement la construction.

**Condition de réexamen.** Démontrer une extraction de groupes compatibles à coût maîtrisé spécifique aux tables libres de F₃.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** Coloration sur toutes les lectures marquées dans l’union des parcours. Le contrôle des deux fils ne vaut pas contrôle du contexte.

`depot:CYC-0099/demonstration` · `depot:CYC-0099/critique` · [CYC-0099-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0099-reponse.md) · `depot:CYC-0099/experience` · `depot:CYC-0099/formalisation` · `depot:CYC-0099/audit`

## C-588 · Un nombre maximal p=M−1 de coupures forcées pour un classement donné implique que la fonction ne peut être calculée par une seule feuille monotone de taille polynomiale.

CYC-0100 · [C-588@1](CLAIM_LEDGER.md#c-588)

**Hypothèses.** M=2^t entre 2 et b, rang réalisé par un circuit de taille polynomiale, feuille commune sur toutes les fibres.

**Témoin.** Sortie x₁ et rang min(M−1, somme des autres bits). Les deux sorties existent à chaque rang. Inversement, avec zéro NON la même sortie a p=0.

**Erreur constatée.** Le regroupement sans inversion est plus contraignant que la justesse d’un prolongement monotone.

**Détecté par.** Astra2 et Redaction100, contre-éprouvé au cycle 100

**Portée de la réfutation.** Critère fondé sur p seul pour une réalisation donnée, sans minimisation sur les réalisations.

**Condition de réexamen.** Exhiber une contrainte sur les valeurs de toute une fibre, valable pour toute réalisation économique et violée par le contrôle en P.

**Cause.** contre-exemple

**Ce qu’elle a laissé.** Compression suffisante à ⌈log₂(p+1)⌉ NON. Les supports disjoints seuls ne garantissent pas des coupures distinctes.

`depot:CYC-0100/demonstration` · [CYC-0100-reponse.md](../../laboratoire/05_PROOFS/CRITICISM/CYC-0100-reponse.md) · `depot:CYC-0100/critique` · `depot:CYC-0100/audit` · `depot:CYC-0100/experience` · [verifier.py](../../laboratoire/07_EXPERIMENTS/CYC-0100/verifier.py) · [contre_epreuve.py](../../laboratoire/07_EXPERIMENTS/CYC-0100/contre_epreuve.py) · `depot:CYC-0100/litterature`
