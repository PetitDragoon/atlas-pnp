**La borne de deux occurrences suffit à décider la glace signée en temps linéaire**, dès que les sites et leurs littéraux sont donnés explicitement. La démonstration candidate établit correctement que son flot peut donner un faux positif lorsque les deux occurrences d’une variable ont le même signe. Son contre-exemple réfute cette réduction. Il laisse intacte la possibilité d’un autre algorithme, qu’on peut ici construire et prouver.

## 1. Glace signée — témoin indépendant et critère exact

Prenons deux sites portant chacun le quota « exactement deux » sur le même quadruplet \((a,b,c,d)\), avec les quatre signes positifs aux deux sites. Cette instance est extérieure à la famille des flèches du carnet. Elle a six modèles, un pour chaque choix de deux variables vraies. Si le deuxième site porte plutôt \((a,\neg b,\neg c,\neg d)\), le nombre total d’incidences vraies aux deux sites vaut \(2a+3\). Il ne peut valoir quatre. **Le graphe d’incidence est identique dans les deux cas.**

Voici une généralisation qui explique les deux résultats. Supposons que chaque site ait un degré pair et exige exactement la moitié de ses incidences vraies. Chaque variable apparaît d’abord exactement deux fois, avec des signes arbitraires. Formons le multigraphe dont les sommets sont les sites et dont chaque arête relie les deux occurrences d’une variable. Les boucles et arêtes parallèles sont admises.

**Critère.** L’instance est satisfaisable si et seulement si, **dans chaque composante connexe**, le nombre d’arêtes dont les deux occurrences ont le même signe est pair.

- **Nécessité.** Dans une composante ayant \(m\) arêtes, les quotas exigent au total \(m\) incidences vraies. Une arête de signes opposés en apporte exactement une. Une arête de même signe en apporte zéro ou deux. Ainsi \(m\) et le nombre d’arêtes de signes opposés ont la même parité, ce qui donne le critère. Le quantificateur par composante est indispensable. Deux copies disjointes du témoin insatisfaisable ci-dessus passent le test de parité global.
- **Suffisance.** Dans chaque composante ayant des arêtes, prenons un circuit eulérien, qui existe puisque les degrés sont pairs. Choisissons le bit de vérité de la première incidence. En parcourant une arête, changeons ce bit si ses signes sont opposés. À chaque passage par un site, changeons le bit entre l’incidence d’arrivée et celle de départ. Après le tour, il y a eu \(m\) changements aux sites et un changement par arête de signes opposés. Le bit se referme donc exactement sous la condition annoncée. Chaque passage au site lui apporte une incidence vraie et une fausse. Chaque arête respecte ses deux signes, donc détermine une valeur cohérente de sa variable.

Le résultat s’étend à **au plus deux occurrences**. Dans chaque composante comportant des variables à une occurrence, raccordons leurs extrémités libres à un sommet auxiliaire. Leur nombre est pair, puisque la somme des degrés des sites est paire. Prenons un circuit eulérien partant du sommet auxiliaire et coupons-le à chacune de ses visites à ce sommet. Sur chaque trajet, on peut choisir le premier bit et le propager jusqu’au bout. Aucune condition de fermeture ne s’impose au sommet auxiliaire. Une telle composante est donc toujours satisfaisable. Les composantes sans extrémité libre gardent le critère précédent.

| Garantie | Portée établie |
|---|---|
| Décision et construction | Le parcours décide l’instance et fournit une affectation. Il utilise le quota égal au demi-degré au moment où il apparie arrivée et départ. |
| Coût et découverte | Avec des variables indexées et des occurrences explicites, la construction du graphe, la lecture des signes et les parcours prennent un temps linéaire dans la taille de l’entrée. Aucun ordre de parcours n’a besoin d’être fourni. |
| Comptage | Un circuit fixé dans une composante fermée compatible produit deux affectations complémentaires. Le premier témoin a six modèles. Compter les choix du premier bit sous-compte donc les solutions. |
| Langage libre | Les occurrences sans borne restent couvertes par le verdict NP-complet de Schaefer. Le résultat linéaire porte sur la restriction d’occurrences. |

Le flot de la candidate admet aussi sa propre généralisation. Avec deux extrémités de signes opposés par liaison, on peut prescrire des quotas entiers \(q_v\) quelconques aux sites. Il faut vérifier \(\sum_v q_v=|E|\), puis chercher un flot de valeur \(|E|\) avec capacité \(q_v\) de chaque site au puits. L’égalité des totaux force la saturation de chaque site. Les signes opposés servent à représenter chaque liaison par une unité, tandis que la glace à quatre incidences sert seulement à assurer automatiquement l’égalité des totaux dans la preuve initiale.

## 2. R1 — contrôle des fermetures

Avec les notations de la candidate, \(H,V,M,X\) désignent ET, OU, majorité et XOR ternaire. Les masques suivants se déduisent des prédicats fournis.

| Relation | Opérations parmi les six |
|---|---|
| Égalité, copie, relation nullaire vraie ou fausse | Toutes |
| Observation \(x=b\) | \(c_b,H,V,M,X\) |
| Opposition \(x\ne y\) | \(M,X\) |
| Implication \(x\Rightarrow y\) | \(c_0,c_1,H,V,M\) |
| Clause de largeur \(r\ge2\) sur coordonnées distinctes, \(p\) positives et \(n\) négatives | \(c_0\) si \(n>0\), \(c_1\) si \(p>0\), \(H\) si \(p\le1\), \(V\) si \(n\le1\), \(M\) si \(r=2\). \(X\) échoue. |
| Parité de second membre \(b\), \(r\ge3\) | \(X\) et les \(c_a\) tels que \(ra\equiv b\pmod 2\) |
| Graphe de ET ou de OU | \(c_0,c_1\) et, respectivement, \(H\) ou \(V\) |
| Exactement-un ternaire, NAE ternaire, glace non signée | Aucune. NAE admet en outre la négation. |
| \(g\lor(x=y)\), trois coordonnées indépendantes | \(c_0,c_1,V\) |
| Quota signé \(\lvert x\oplus s\rvert=q\), \(r\ge3\), \(0<q<r\) | Les seuls \(c_a\) tels que \(\lvert a^r\oplus s\rvert=q\) |
| Quota extrême \(q=0\) ou \(q=r\) | \(H,V,M,X\) et les constantes dont le mot est l’unique tuple admis |

**Contrôle indépendant des clauses.** Pour la clause qui interdit \(u\), on peut déduire le nombre exact d’échecs sur les entrées ordonnées admises, répétitions comprises. Pour \(H,V,M,X\), les expressions sont respectivement
\[
3^p-2\,2^p+1,\qquad
3^n-2\,2^n+1,\qquad
4^r-3\,3^r+3\,2^r-1,\qquad
4^r-3\,2^r+2.
\]
Pour ET, chaque zéro de \(u\) autorise trois paires de bits en entrée et chaque un en impose une. On exclut ensuite les paires dont une entrée entière est \(u\), par inclusion-exclusion. Pour OU, on échange zéros et uns. Pour la majorité, à chaque coordonnée, au plus une des trois entrées peut différer de \(u\), donnant quatre choix. Si l’on fixe successivement une, deux ou trois entrées entières à \(u\), il reste respectivement \(3^r,2^r,1\) choix. Pour XOR, les écarts à \(u\) doivent être de parité paire à chaque coordonnée. Les nombres correspondants sont \(4^r,2^r,1,1\). Ces formules donnent des prédictions pour l’auditeur, indépendamment d’une exécution.

Pour les autres lignes, les témoins de la candidate justifient les exclusions. En particulier, pour la glace, un triplet d’arêtes distinctes de \(K_4\) échoue sous \(M\) et \(X\) exactement lorsqu’il forme une étoile ou un triangle. L’argument combinatoire donne bien \( (4+4)3!=48\) échecs ordonnés pour chacune. Pour l’égalité, deux coordonnées égales reçoivent la même liste d’arguments pour toute opération, ce qui prouve simultanément les six fermetures.

**Trois hypothèses de bord comptent pour l’emploi de la table.**

- Les constantes sont ici des opérations *unaires*. Une relation vide est préservée par vacuité. Une instance qui contient la relation nullaire fausse est pourtant insatisfaisable. Il faut traiter cette occurrence avant d’utiliser le tout-zéro ou le tout-un comme modèle.
- La borne \(r\ge3\) du quota signé intervient lorsqu’on choisit deux positions de même signe pour réfuter ET et OU, puis trois positions pour réfuter \(M,X\). En arité deux, « exactement un parmi \(x,\neg y\) » est l’égalité et retrouve les six opérations.
- La garde doit être une coordonnée indépendante pour que la preuve puisse choisir librement les données lorsque \(g=1\). En identifiant \(g=x\), on obtient \(x\lor(x=y)\equiv y\Rightarrow x\), qui retrouve \(H\) et \(M\). Le masque de la relation à trois coordonnées reste exact. Une famille qui impose ce câblage à chaque emploi peut avoir un verdict différent.

Les critères de la garde générale sont justifiés pour une garde fraîche. Pour une union de systèmes affines, le choix d’un système satisfait par chaque entrée et d’une équation violée par la sortie **dans chacun des systèmes** caractérise bien un échec. Sans les systèmes précis, ce critère ne donne aucun masque particulier.

## 3. F17 — ce que garantissent les \(2^t\) éliminations

La preuve de comptage est correcte. Son hypothèse essentielle est plus générale que la forme en clauses. Il suffit que, pour chaque contrainte exceptionnelle, **son ensemble de violations soit fourni par des équations affines**, ou que ces équations soient constructibles en temps polynomial. Pour chaque sous-ensemble \(J\) des \(t\) contraintes, on empile les équations de violation correspondantes avec le système initial. Une affectation qui viole exactement les contraintes de \(D\) reçoit le coefficient \(\sum_{J\subseteq D}(-1)^{|J|}\). Ce coefficient vaut un pour \(D=\varnothing\) et zéro autrement. Gauss donne ensuite zéro pour un système incompatible et \(2^{v-\mathrm{rang}}\) pour un système compatible sur \(v\) variables.

Un cas extérieur aux clauses est \((x\ne y)\lor(z\ne w)\). Sa violation est le système \(x=y,\ z=w\). La même preuve compte exactement les modèles, même si ces variables apparaissent dans plusieurs contraintes. À la limite \(t=0\), il reste une seule élimination et les variables libres gardent leur facteur deux.

La **conclusion** transférée est le comptage exact. Le **coût** est \(2^t\operatorname{poly}(N)\) pour des systèmes explicitement constructibles de taille polynomiale. La condition \(t=O(\log N)\) suffit à rendre cette borne polynomiale. La **découverte** des ensembles de violations affines à partir d’une représentation opaque reste une question distincte. Rien dans cette preuve n’établit la borne en \(4^w\) sur arbre fourni.

## 4. R2 et R3 — verdicts libres et garanties du carnet

La bonne opération de classement est l’intersection des masques du **langage complet**, variantes de signe et observations autorisées comprises. La seule description « mélange de parités et de clauses » ne fixe pas le verdict. Par exemple, égalité et clauses binaires toutes signées conservent \(M\). En revanche, la parité ternaire paire a pour masque \(\{c_0,X\}\), et la clause \(x\lor y\) exclut ces deux opérations. Ce second mélange est NP-complet par le critère fourni.

| Fiche | Verdict et limite de la justification |
|---|---|
| F17 | NP-complétude du langage précis rapportée. Comptage paramétré démontré ci-dessus. La définition de la largeur \(w\), la preuve de sa borne et une source pour cette largeur restent à contrôler. |
| F23–24 | Le tout-un décide positivement si toutes les relations l’admettent. Le comptage par nombre de zéros et le rôle des variables privées sont rapportés. |
| F28 | NP-complétude libre rapportée. Un *strong backdoor* de taille \(k\) vers 2-SAT suffit si **chacune** des \(2^k\) fixations produit effectivement un résidu 2-SAT équivalent pour la décision. Trouver l’ensemble a son propre coût. Énumérer les ensembles de \(k\) variables ne donne pas à lui seul une borne polynomiale pour \(k=O(\log N)\). |
| CYC-0018 | NP-complétude libre démontrable pour la 3-CNF toutes signée. La dureté sous équilibre individuel exige que la réduction produise toujours cet équilibre. Elle est rapportée. |
| Solveur quotas | Verdict libre rapporté, dépendant du langage précis des quotas. Le branchement par composante exige des composantes indépendantes et un résidu effectivement réductible au flot. `INCONNU` ne décide pas l’entrée concernée. |
| CYC-0024 | NP-complétude libre rapportée. La suppression vers une largeur arborescente bornée est un rapprochement conditionnel. Il manque le graphe mesuré, l’obtention des retraits et celle de la décomposition. |
| CYC-0029 | Les bornes sur cercle caché et la dureté pour \(t\) libre sont rapportées. Il faut définir \(t\) et inclure la découverte du cercle dans le coût si l’ordre est caché. |
| CYC-0037 | NP-complétude libre et comptages sur trois dispositions rapportés. Un couplage fournissant un modèle établit une garantie de construction. Le dénombrement exige aussi de maîtriser la multiplicité des représentations et le coût de leur comptage. |
| CYC-0035/0060 | Verdict libre et bornes de comptage rapportés. Une borne avec ordre fourni demande un argument supplémentaire pour un cercle caché. Le rôle de la paire commune reste à contrôler. |
| CYC-0016/0042 | NP-complétude libre démontrée par le masque vide de la glace. Décision linéaire sur les occurrences explicites de multiplicité au plus deux, démontrée ci-dessus. La variante pondérée et son lien au permanent restent à contrôler. |
| F61 | Pour les deux relations affichées, l’intersection vaut \(\{c_0\}\). La seule adjonction de \(x=1\) la vide et suffit à la NP-complétude libre. Le résultat particulier sur trois ports utilise un câblage supplémentaire. |
| F64 | Le résidu 2-SAT est polynomial une fois les bits publics fixés. Si leurs valeurs sont à choisir, il faut justifier le coût de ce choix. Verdict initial indéterminé. |
| F65 | L’élimination de \(x\) est exacte pour la décision si ses seules occurrences sont \(x\lor P,\ \neg x\lor Q\), avec \(P,Q\) indépendants de \(x\). Lorsque \(P,Q\) sont vrais ensemble, le résolvant représente deux extensions. Verdict libre indéterminé. |
| CYC-0045 | La 3-CNF toutes signée est NP-complète. Le verdict de la présentation sémantique et le minimum de \(2k\) quaternaires sous résolution restreinte sont rapportés. Une classification de décision ne prouve aucune borne de longueur de preuve. |
| F69 | Verdict libre et échec du test de présence sous \(m\le5v\) rapportés. Il manque le prédicat du test et son instance témoin pour vérifier la réfutation. |
| A-169 | \(M\) suffit à la décision pour les relations annoncées. La bijection avec les couvertures minimums biparties de degré borné est rapportée et requiert ses deux sens. |

Les correspondances structurelles identifiables sont le conditionnement sur un *strong backdoor*, la suppression vers une largeur bornée, le flot d’incidence, le parcours eulérien et l’inclusion-exclusion avec élimination de Gauss. Les pièces ne donnent pas de source bibliographique précise pour ces rapprochements. La largeur affine de F17 et la classe qui engloberait les trois dispositions de CYC-0037 restent non identifiées.

## 5. Comptage, promesses et résidu

**Comptage.** Pour un langage affine explicite, Gauss prouve directement le comptage polynomial. Pour chacune des classes 0-valide, 1-valide, Horn, dual-Horn et bijonctive, il faut encore distinguer le sous-cas où toutes les relations sont affines. Dès qu’une relation est non affine, la dichotomie de comptage citée dans la candidate annonce la \(\#\mathrm P\)-complétude du problème libre. Les références identifiables sont T. J. Schaefer, *The Complexity of Satisfiability Problems* (1978), et Creignou et Hermann, *Complexity of Generalized Satisfiability Counting Problems* (1996). La formulation moderne du premier énoncé et le type exact de réduction du second restent à contrôler. La vérification datée mentionnée dans le `spec` est une attribution interne.

**R4.** L’inclusion \(\mathrm{ExactementUn}_3\subsetneq\mathrm{NAE}_3\) est prouvée. Pour établir un usage par le carnet, il faut identifier une procédure et établir, sur toute instance, son acceptation des instances satisfaisables dans \(A\) et son rejet des instances insatisfaisables dans \(B\). Les pièces n’identifient aucune procédure du carnet avec ces deux garanties pour ce couple. L’équilibre individuel de CYC-0018 est une restriction des entrées. Il ne détermine pas à lui seul un couple de relations.

**R5.** Deux questions précises subsistent. Pour CYC-0037, existe-t-il un comptage polynomial pour **tout** câblage disjoint admissible, avec une preuve qui rende compte des multiplicités au-delà des trois dispositions traitées ? Pour CYC-0045, la borne de \(2k\) est-elle déjà impliquée par un résultat portant sur les mêmes clauses initiales, les mêmes règles et la même mesure des déductions ? Leur nouveauté bibliographique est ouverte.

**R6 et état de l’audit.** La fermeture universelle est nécessaire et suffisante pour inscrire une opération au masque. Un témoin suffit à l’exclure. Le masque commun suffit au verdict de décision libre dans le cadre du théorème fourni. Pour transférer un coût à une famille structurée, il faut en plus une construction effective et comptabiliser la découverte de la structure lorsqu’elle est cachée. Une inclusion de relations est seulement nécessaire pour attribuer un usage à promesse. Enfin, la borne de deux occurrences est ici **suffisante pour la décision de la glace signée**. Les extrémités opposées sont l’hypothèse consommée par le flot particulier de la candidate.

Les témoins, le critère eulérien et l’extension de F17 sont des déductions sur les documents. Aucun test ni recalcul exhaustif n’a été exécuté. Le niveau 3 reste ouvert pour l’inventaire complet, les contrôles expérimentaux et les références signalées.