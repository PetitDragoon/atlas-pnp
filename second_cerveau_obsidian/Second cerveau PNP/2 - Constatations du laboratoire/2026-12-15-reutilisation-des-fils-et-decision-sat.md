---
aliases:
  - "Combien de fois faut-il réutiliser un fil pour décider SAT ?"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-reutilisation-des-fils-et-decision-sat.md"
---

# Combien de fois faut-il réutiliser un fil pour décider SAT ?

Statut — Cadrage exploratoire interne, sans cycle ni niveau de validation. Arguments à contre-auditer, antériorité ouverte.  
Relevé — 2026-12-15  
Mots-clés — coût de décision, représentation, circuit booléen, B2, fan-out, rang cyclomatique, élimination de portes, portes à deux entrées, arbre de lecture unique, permissions, clauses privées, 2-SAT, 3-SAT  
Concepts — decision, transfert, coupure, borne  
Format — 2026-12-15, Codex

## Questions et réponses

**Comment comparer deux calculs quand l’un commence par assembler beaucoup plus de bits que l’autre ?** En portes binaires, relier les N entrées utiles demande déjà N−1 portes. La différence avec le coût optimal compte les utilisations supplémentaires des signaux. Elle reste identique si chaque entrée est remplacée par son propre arbre qui lit chaque nouveau bit une fois.

**Pourquoi garder des choix d’entrée quand on mesure la difficulté d’une contradiction ?** Si l’on oublie tout sauf la liste vide des solutions, toutes les contradictions coïncident. On laisse ici chacun choisir quelles clauses imposer et on demande une réponse exacte pour chaque choix.

**Un grand nombre de réutilisations signifie-t-il que la décision prend beaucoup de temps ?** Une quantité proportionnelle au nombre d’entrées est compatible avec un algorithme polynomial. Les clauses binaires en donnent un contrôle. La recherche d’un circuit optimal reste elle-même un problème.

## En mots simples

Un embranchement d’un fil en trois destinations ajoute deux réutilisations. On compte aussi les embranchements des bits d’entrée. Le minimum est pris sur toutes les manières de construire la même réponse. Une succession de copies privées peut allonger le fichier sans augmenter ce minimum.

- **Familles** — transformation, décomposition
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes

## Ce que le carnet savait déjà

Par le sens, « Comment comparer le coût d'une décision lorsque deux encodages ont exactement les mêmes solutions après élimination des variables privées ? » a rendu notamment les fiches 24, 41, 22 et 60. « Quelle information sur les contraintes doit-on conserver pour répondre à toutes les modifications possibles du contexte extérieur ? » a retrouvé la [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|fiche 63]]. « Peut-on mesurer le coût d'une fonction indépendamment de sa présentation quand elle est toujours fausse sur une instance isolée ? » a renvoyé notamment la veille Liu–Pass et le blocage sur la séparation algébrique. « Comment relier une invariance par changement de présentation à une borne inférieure sur le temps du meilleur algorithme uniforme ? » a retrouvé la fiche 08 et la question du passage à l’uniformité.

Par les mots, « même relation visible » a retrouvé notamment 65 et 46, « contexte extérieur » a retrouvé 62. « invariant présentation » a surtout renvoyé des familles de veille. On retient du [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|cycle 40]] l’égalité de la réponse pour chaque contexte. Les [[2 - Constatations du laboratoire/2026-12-15-deux-lectures-et-chaines-implication|chaînes gardées]] fournissent un test où changer la longueur d’un détour privé affecte le degré étudié.

## 1. L’excès sur le coût de connexion

Soit f non constante, d’arité essentielle N. On élimine les noms fictifs. Soit S(f) la taille minimale d’un DAG de sortie unique en base B₂ complète, partage gratuit, constantes et compléments de fils gratuits. On compte les portes à deux entrées. Posons

\[
\mu(f)=S(f)-(N-1).
\]

On réduit tout circuit en enlevant les fils inutiles, constantes et portes unaires. Les sommets sont les N sources et les s portes, avec 2s arcs. Le graphe non orienté sous-jacent est connexe. Son nombre cyclomatique égale

\[
2s-(N+s)+1=s-N+1=\sum_{v\ne\mathrm{sortie}}(\deg^+(v)-1).
\]

Le dernier terme compte les réutilisations, sources comprises. Cette égalité vaut aussi pour une seule entrée sans porte. Le minimum sur les circuits est \(\mu\). La valeur nulle caractérise une formule où chaque variable essentielle n’apparaît qu’une fois, à compléments de fils près.

**Restriction.** Si une restriction produit une fonction non constante h, alors \(\mu(h)\le\mu(f)\). Propager les valeurs fixées, supprimer les fils morts et contracter les portes devenues unaires. Si un nom est devenu fictif, le fixer aussi. Ces opérations donnent un mineur du multigraphe non orienté et ne peuvent augmenter son nombre cyclomatique. Les fils parallèles éventuels se simplifient eux aussi. Aucune identification de deux sources distinctes n’est requise.

**Substitution privée.** Pour \(G=f(g_1,\ldots,g_N)\), chaque \(g_i\) non constante sur ses propres bits, disjoints de tous les autres, on obtient

\[
\max\{\mu(f),\max_i\mu(g_i)\}\le\mu(G)\le\mu(f)+\sum_i\mu(g_i).
\]

Pour la première borne, fixer chaque bloc sauf une entrée essentielle de manière que cette entrée, éventuellement inversée, fournisse la sortie du bloc. On récupère f. Pour extraire un bloc, régler les autres à un point où f dépend du bloc choisi. Les deux opérations sont des restrictions. Elles prouvent aussi que toutes les entrées utiles des blocs restent utiles. Pour la seconde borne, assembler les circuits optimaux, calculer chaque bloc une seule fois et soustraire la taille de l’arbre de connexion. En particulier, **l’égalité \(\mu(G)=\mu(f)\) est exacte si tous les blocs sont des arbres sans lecture répétée**, même pour des arbres de formes différentes et des portes non monotones.

**Limite de l’invariance.** Autoriser tout recodage bijectif gratuit détruirait le test. Même une transformation linéaire inversible peut donner de la majorité de trois bits l’expression \(x\oplus((x\oplus y)\land(x\oplus z))\). Dans les nouvelles coordonnées \(x,x\oplus y,x\oplus z\), c’est un arbre. La majorité originale n’est pas un arbre à deux portes. La première porte devrait résumer deux bits par un seul, alors que leurs sommes 0, 1 et 2 induisent trois fonctions distinctes du dernier bit. Il faut donc facturer le recodage. Pour deux encodages de même arité essentielle N, traduisibles dans les deux sens par des circuits de coûts a et b, on obtient les inégalités additives correspondantes en composant les circuits. L’ordre polynomial se transporte quand les traductions et les changements de longueur sont polynomiaux.

**Variante si la base linéaire est inconnue.** Pour un mot d’entrée de longueur fixée N, minimiser S sur les changements affines inversibles sur les bits donne une valeur A exactement invariante sous ce groupe, par composition. On garde le nombre N de ports pour chiffrer le décodage, même si certaines directions deviennent fictives. On a \(A\le S\le A+N(N-1)\) en réalisant séparément les N parités d’entrée, avec compléments gratuits. Une borne superquadratique sur S se transporterait donc à A à ce coût additif près. La borne linéaire de la section 3 ne donne rien de cette force pour A. Une version uniforme exige aussi de produire le changement de base. Cette variante et l’invariance par arbres privés sont deux garanties séparées.

## 2. Décision à toutes les entrées et clauses privées

Sur n variables, pour \(k=2,3\) et \(n>k\), utiliser \(N=2^k\binom nk\) interrupteurs \(z_{T,a}\), un pour chaque ensemble T de k variables et motif a. Un bit à 0 interdit le motif par la clause correspondante, un bit à 1 le permet. La réponse est

\[
F_{n,k}(z)=\bigvee_{x\in\{0,1\}^n}\ \bigwedge_{|T|=k}z_{T,x|_T}.
\]

Le mot \(D_x\) qui permet exactement un motif par T, celui de x, est un OUI minimal. Tout interrupteur est donc utile. Les permutations et inversions de coordonnées d’entrée ne coûtent rien dans le modèle choisi.

Chaque clause peut être remplacée par une conjonction de clauses sur ses k noms et ses propres auxiliaires, dont la projection totale égale la clause. En donnant maintenant à chaque petite clause sa permission indépendante, toute sous-famille projette sur une relation qui contient déjà tous les motifs sauf éventuellement a. Elle impose donc encore la clause ou laisse tout libre. Le bit \(g_{T,a}\) dit si a est permis. Les auxiliaires privés permettent de coller tous les témoins, ce qui donne exactement la substitution de la section 1. Si enlever n’importe quelle petite clause libère a, g est un OU. Des exemplaires répétés de la clause donnent un ET. Les chaînes d’implications minimales satisfont le premier cas. Un bloc arbitraire peut avoir un coût propre important. Des auxiliaires partagés entre blocs font perdre l’argument. Si seuls les interrupteurs initiaux restent publics, toute réécriture préservant la relation pour chacun de leurs mots conserve directement F.

Une 3-CNF devient ce vecteur en temps polynomial après renommage dense, élimination des tautologies et traitement des clauses courtes. Pour une clause courte, interdire toutes les extensions du motif interdit à un même triple complété, en ajoutant des noms au besoin. La transformation inverse est une lecture du vecteur. Ainsi, pour k=3, un excès polynomial équivaut à des circuits de taille polynomiale pour 3-SAT, donc à \(\mathrm{NP}\subseteq\mathrm{P/poly}\). Pour conclure à P = NP, il suffit d’une construction uniforme en temps polynomial de circuits de taille polynomiale, sans devoir trouver les optima. Inversement, dérouler un algorithme polynomial donne une telle construction. Le changement de notation ne rend pas le minimum facile à calculer.

## 3. Une borne sur les circuits ordinaires

Pour \(a=2^k\lceil n/k\rceil\), on obtient

\[
\boxed{\mu(F_{n,k})\ \ge\ \max(0,N/2-a).}
\]

Réserver tous les interrupteurs de \(\lceil n/k\rceil\) supports couvrant les n variables. Sur ces supports, permettre seulement les projections d’un mot x impose x à toute solution. Appeler données les autres interrupteurs. Pour deux données distinctes u,v, on peut réaliser exactement la projection u sur la paire en fixant les autres entrées. Choisir x correspondant au motif de u et évitant celui de v, puis mettre toutes les autres données à 1. Un tel x existe puisque les deux cylindres distincts ont même cardinal. L’argument reste vrai après avoir fixé à 1 une partie quelconque des données. Chaque donnée restante est essentielle, de même que les bits de réserve, comme on le voit en imposant un seul motif par support réservé et en laissant les données libres de toute interdiction.

Partir d’un circuit optimal réduit. Tant qu’une donnée alimente au moins deux portes, la fixer à 1. Cela supprime au moins deux portes distinctes, puisque les utilisations doubles dans une même porte se simplifient. Réduire à chaque étape. Après q fixations, \(d=N-a-q\) données n’ont plus qu’un emploi chacune. Noter e l’excès du circuit restant. Les q étapes coûtent au moins q unités d’excès, d’où \(\mu(F_{n,k})\ge q+e\).

Couper chaque signal de fan-out au moins deux juste à sa sortie, en donnant une feuille à chacun de ses emplois. Le calcul devient une forêt de formules. Colorer en vert les d feuilles de données et en rouge toutes les autres. Si b portes internes ont été coupées, le nombre de feuilles rouges est \(a+e+b\le a+2e\). En effet, les a entrées réservées fournissent chacune une première utilisation, les b portes coupées aussi, et e compte toutes les utilisations au-delà de la première.

Dans un arbre, la branche sœur d’une feuille verte v ne peut contenir de feuille verte u. Sinon toutes les voies de u et de v vers la sortie passent par la porte parent de v. Régler le contexte qui réalise exactement u. L’autre opérande de la porte ne dépend que de u une fois ce contexte fixé, et doit prendre les deux valeurs. Toute la suite ne voit que la sortie de cette porte concernant u et v. Pour restituer u indépendamment de v, la porte devrait donc ignorer v sur ses deux lignes, impossible pour une porte réellement binaire. Les sous-arbres parents des feuilles vertes sont ainsi disjoints et contiennent chacun au moins une feuille rouge. Donc \(d\le a+2e\), ce qui donne la borne annoncée.

À n=9 et k=3, N vaut 672, a vaut 24. Il faut au moins 312 réutilisations, soit 983 portes. La même méthode donne une borne linéaire pour k=2, où la décision est polynomiale (Aspvall 1979). Cette estimation mesure un coût réel, mais ne sépare pas les deux régimes. L’élimination de portes est classique (Golovnev 2018). Une recherche d’antériorité de cette application reste nécessaire.

## 4. Contrôles et question restante

Le [programme](../../../experiences/invariant_reutilisation_et_traces.py) énumère les DAG à trois entrées et ceux à quatre entrées jusqu’à quatre portes, en identifiant un signal et son complément. Les 7 200 substitutions d’une entrée essentielle d’une table à trois entrées par une porte réellement binaire respectent l’égalité. Pour 720 cas, l’absence à quatre portes et la construction à cinq donnent le minimum. Les deux arités de clauses ont aussi été testées sur toutes les paires ordonnées de données de n=4 à 9, dont 419 256 paires pour k=3 à n=9. Ces calculs contrôlent la substitution et la prémisse de séparation. Ils n’énumèrent pas les circuits à 672 entrées.

Le verrou est d’expliquer ce qui force de nouvelles réutilisations après la première couche de raccords, sans refacturer un même fil ni obtenir artificiellement le même effet sur 2-SAT. Le [[2 - Constatations du laboratoire/2026-12-15-traces-decision-et-conflits-de-lecture|test sur les traces]] étudie précisément le rôle des recoupements entre deux calculs.

## Liaisons

- s'appuie sur : [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|Quels états partagés faut-il conserver dans une relation de remplacement ?]] (utilise la conservation du verdict pour chaque affectation de)
- compare : [[2 - Constatations du laboratoire/2026-12-15-deux-lectures-et-chaines-implication|Deux lectures et des chaînes d’implications · Réserver des variables avant d’attribuer les clauses]] (compare le coût de connexion au degré pour les clauses privées de)
- précise : [[1 - Fiches de fond/65-projection-des-arbres-de-clauses|Quand un arbre de clauses se résume-t-il à une clause de frontière ?]] (précise comment facturer les arbres privés dont la projection est une clause dans)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-reutilisation-des-fils-et-decision-sat.md`](../../../fiches/2026-12-15-reutilisation-des-fils-et-decision-sat.md)
