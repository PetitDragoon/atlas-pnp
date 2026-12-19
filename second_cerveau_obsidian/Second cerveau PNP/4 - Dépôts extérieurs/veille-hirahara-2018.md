---
aliases:
  - "Quand une heuristique sur les tables uniformes permet-elle d’approcher la taille minimale d’un circuit ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/veille-hirahara-2018/README.md"
---

# Quand une heuristique sur les tables uniformes permet-elle d’approcher la taille minimale d’un circuit ?

Statut — Veille documentaire sur le rapport original de Shuichi Hirahara du 10 août 2018. Le rapprochement avec les lois de tables du laboratoire figure dans la dernière section.  
Relevé — 2026-11-28  
Mots-clés — Hirahara, MCSP, Gap-MCSP, complexité de circuit, réduction du pire cas au cas moyen, table de vérité, loi uniforme, heuristique, abstention, propriété naturelle, reconstruction, MINKT  
Concepts — meta, promesse, asymptotique, modele, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 9)

## Questions et réponses

**Comment borner la taille d’un circuit correct sur toutes les lignes d’une table si le seul test disponible peut s’abstenir ?** Le test doit borner son risque d’erreur sur chaque table et ne peut s’abstenir souvent que sur une fraction limitée des tables uniformes. Sous ces hypothèses, on peut chercher un circuit puis corriger ses erreurs en consultant la table complète. La garantie finale compare sa taille au nombre minimal de portes.

**Quel algorithme moyen suffirait à approcher la taille minimale d’un circuit sur toute table ?** Pour un exposant fixe $0<\alpha<1$, il suffit de traiter le seuil exact $2^{\alpha n}$ sur les tables complètes uniformes, en temps polynomial en leur longueur. Il faut contrôler les erreurs sur chaque table, petites fonctions comprises, et les abstentions fréquentes sur la population uniforme. Le théorème 50 accepte déjà une fraction constante de tables difficiles strictement inférieure à un.

**Un test qui distingue des tables faciles de tables aléatoires fournit-il cette heuristique ?** Il faut vérifier ce qu’il répond sur chaque table de petite taille. Un test peut reconnaître une caractéristique commune à tout un échantillon de tables faciles et déclarer grande une autre fonction à deux portes. Le témoin sur un cube à huit adresses ci-dessous réalise exactement ce défaut.

## En mots simples

Une table donne la réponse attendue pour chaque entrée. On cherche un circuit qui donne toutes ces réponses avec peu de portes. Le test disponible peut garder le silence, mais son risque de donner une réponse fausse doit rester faible sur chaque table. Les tables sur lesquelles il se tait souvent doivent aussi représenter une fraction limitée de l’ensemble. Sous ces hypothèses, on peut construire un circuit et corriger ses réponses en les comparant à la table. À la fin, seule la taille du circuit est approchée.

## Ce qui a débloqué

- **Familles** — réduction, approximation
- **Sphère de départ** — complexité et algorithmes (taille minimale d’un circuit au pire cas)
- **Sphère d’accueil** — complexité et algorithmes (décision en moyenne sur les tables uniformes)
- **Outil** — donner à la reconstruction la description du circuit qui teste la propriété dense, après avoir fixé les bits aléatoires — ancrage : « La preuve compile l’algorithme de cette propriété, avec des bits aléatoires fixés, en un circuit test dont elle fournit la description à une procédure de reconstruction. »
- **Hypothèse qui rend l’outil applicable** — au seuil fixé, l’heuristique polynomiale sur les tables complètes doit contrôler l’erreur table par table et les abstentions fréquentes sous le tirage uniforme — ancrage : « Pour un exposant fixe $0<\alpha<1$, il suffit de traiter le seuil exact $2^{\alpha n}$ sur les tables complètes uniformes, en temps polynomial en leur longueur. Il faut contrôler les erreurs sur chaque table, petites fonctions comprises, et les abstentions fréquentes sur la population uniforme. »
- **Forme d’obstacle levé** — il fallait passer d’un circuit correct sur une partie des entrées à un circuit correct sur toutes, tout en maîtrisant sa taille — ancrage : « Celle-ci produit un circuit approchant les **valeurs** de la fonction. On corrige les désaccords en lisant la table entière. Le facteur annoncé porte ensuite uniquement sur la **taille**. »
- **Ce que l’outil ne donne pas** — distinguer les deux distributions du carnet ne suffit pas à construire l’heuristique exigée sur les tables complètes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les deux problèmes reliés

Soit $T$ la table complète d’une fonction booléenne de $n$ variables, $N=2^n$ sa longueur et $C(T)$ le nombre minimal de portes d’un circuit calculant la fonction. Le temps polynomial se mesure à la longueur de l’entrée explicite. Pour le problème de décision, l’entrée contient également le seuil $s$. [Conventions, p. 9–10](https://eccc.weizmann.ac.il/report/2018/138/download/#page=10) · [Définitions 44–48, p. 25](https://eccc.weizmann.ac.il/report/2018/138/download/#page=25)

| Problème | Entrée | Garantie |
|---|---|---|
| Décision au pire cas, $\mathrm{Gap}_\varepsilon\mathrm{MCSP}$ | $(T,s)$ quelconque, $0<\varepsilon\le1$ fixé | OUI si $C(T)\le s$, NON si $C(T)>N^{1-\varepsilon}s$. Toute sortie convient pour $s<C(T)\le N^{1-\varepsilon}s$. Sur chaque entrée promise, un décideur Promise-BPP réussit avec probabilité au moins $2/3$ sur ses bits aléatoires. |
| Recherche au pire cas | $T$ quelconque | Trouver avec probabilité bornée inférieurement par une constante un circuit correct sur les $N$ lignes et de taille au plus $N^{1-\varepsilon}C(T)$. La vérification de sa table et de sa taille contre $N^{1-\varepsilon}s$ donne un décideur Promise-RP, qui rejette toujours les NON promis. |
| Décision en moyenne, $\mathrm{MCSP}[2^{\alpha n}]$ | $T\sim U_N$, les $N$ bits indépendants et équitables | Répondre à la question exacte $C(T)\le 2^{\alpha n}$, avec possibilité de s’abstenir. Le seuil dépend de $n$ et ne fait l’objet d’aucun tirage. |

Écrivons $L(T)=\mathbf1[C(T)\le N^\alpha]$ et $\bot$ pour l’abstention. La définition 48 impose simultanément

$$
\forall T,\quad \Pr_r[A(T;r)\notin\{L(T),\bot\}]\le\tfrac18,\qquad
\forall N=2^n,\quad \Pr_{T\sim U_N}\!\left[\Pr_r[A(T;r)=\bot]>\tfrac18\right]\le\delta(N).
$$

Hors de cet ensemble de tables difficiles, la probabilité de réponse correcte vaut au moins $3/4$. Dans $\mathrm{AvgBPP}$, pour chaque entier $d\ge1$, il existe un algorithme polynomial satisfaisant ces garanties avec $\delta(N)=N^{-d}$. Le théorème 50 rend aussi équivalente l’existence d’une heuristique avec $\alpha$ et $\delta$ constants dans $(0,1)$. La réponse « toujours NON » aurait un excellent score global pour ce seuil, car la fraction de tables calculables par $N^\alpha$ portes est $2^{-N+o(N)}$. Sa probabilité d’erreur sur la table nulle vaut un aux grandes longueurs. [Définition 48, p. 25, lemme 49 et théorème 50, p. 26](https://eccc.weizmann.ac.il/report/2018/138/download/#page=25)

**Sens de la réduction.** Les trois existences du tableau sont équivalentes. Dans le sens du moyen vers le pire cas, l’heuristique permet de reconnaître avec erreur bornée une propriété dense parmi les tables uniformes et dont le côté positif exclut toutes les petites fonctions. La preuve compile l’algorithme de cette propriété, avec des bits aléatoires fixés, en un circuit test dont elle fournit la description à une procédure de reconstruction. Celle-ci produit un circuit approchant les **valeurs** de la fonction. On corrige les désaccords en lisant la table entière. Le facteur annoncé porte ensuite uniquement sur la **taille**. En sens inverse, le décideur au pire cas au paramètre $\varepsilon$ est appliqué au seuil $s=2^{\varepsilon n/2}$, à l’arrondi près. Les petites fonctions sont du côté OUI et presque toute table uniforme est au-dessus du seuil NON $2^{(1-\varepsilon/2)n}$. Cela explique à la fois l’origine du test moyen et le changement d’exposant. [Théorème 3, p. 5](https://eccc.weizmann.ac.il/report/2018/138/download/#page=5) · [Lemme 49 et preuve des théorèmes 50–51, p. 26–28](https://eccc.weizmann.ac.il/report/2018/138/download/#page=26)

**Quel résultat concerne les programmes ?** Le théorème 1 traite $k=K^t(x)$, longueur minimale d’un programme qui imprime la chaîne $x$ en $t$ étapes. Sa prémisse porte sur une autre heuristique et une distribution de couples $(x,1^t)$. Sa conclusion est une recherche aléatoire sans erreur, avec longueur au plus $k+O(\log |x|\sqrt{k}+(\log |x|)^2)$ et temps d’impression relâché à un polynôme en $(|x|,t)$. Le corollaire 2 donne une décision en Promise-ZPP et conditionne sa réciproque vers l’heuristique à une dérandomisation. Pour les circuits, les théorèmes 3 et 50 donnent directement l’équivalence à erreur bornée. Établir une réduction de toute NP vers la bonne promesse au pire cas est une hypothèse supplémentaire du programme proposé en § 1.7. [Théorème 1 et corollaire 2, p. 5](https://eccc.weizmann.ac.il/report/2018/138/download/#page=5) · [Programme de recherche, p. 7](https://eccc.weizmann.ac.il/report/2018/138/download/#page=7)

## Que fournissent les distributions de tables du laboratoire ?

**Les deux lois partagent une référence uniforme.** Dans CYC-0009, $E_j$ contient une fois chaque table calculable en au plus $j$ portes binaires. Pour $c\ge1$ et $0<\beta\le1/4$ fixés, on pose $a=\lfloor N^\beta/(cn)\rfloor$, $b=\lfloor N^\beta\rfloor$ et $m=a-n-1$. On tire $F$ uniformément sur $E_m$, puis un masque affine uniforme $H$ indépendant. La loi $\mu$ de $F\oplus H$ est entièrement supportée sur $E_a$, car construire puis appliquer le masque coûte au plus $n+1$ portes. Le comptage des descriptions donne $U_N(E_b)\le 2^{-N+O(nN^\beta)}$. Ainsi, tout séparateur correct pour les deux seuils locaux accepte $\mu$ avec probabilité un et $U_N$ avec probabilité au plus $U_N(E_b)$. La loi uniforme sur les **fonctions distinctes** de $E_m$ est spécifiée sans hypothèse de tirage efficace. Hirahara tire directement les bits de la table uniforme. [Énoncé et conventions du cycle](../../../laboratoire/01_PROBLEM/cycle-0009/spec.md) · [Preuve du transfert et du comptage](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0009.md)

**Pourquoi l’avantage mesuré ne certifie aucune grande taille.** À $c=1$, $\beta=1/4$, $n=44$, on a $a=46$, $b=2048$, $m=1$. Les fonctions tirées puis masquées ont degré au plus deux. Leur parité sur le cube des trois premières coordonnées, les autres fixées à zéro, vaut donc toujours zéro. Sept XOR calculent cette parité, qui vaut un avec probabilité $1/2$ sous $U_N$. Si on lit « parité impaire » comme certificat de grande taille, la fonction $x_1x_2x_3$ fait échouer le test. Sa restriction au cube contient un seul bit à un, alors que deux portes ET suffisent pour la calculer. Renvoyer NON pour cette table et s’abstenir sur les parités paires viole la borne d’erreur par table dès que le seuil vaut au moins deux. C’est une objection à cette interprétation du témoin fini. [Contrôle à 44 variables](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md) · [Exigence par table, définition 48, p. 25](https://eccc.weizmann.ac.il/report/2018/138/download/#page=25)

**Deux différences subsistent même en faisant varier la longueur.** Le rapport local $b/a$ est asymptotique à $cn$. Pour $0<\varepsilon<1$ fixé, le facteur publié $N^{1-\varepsilon}$ finit par dépasser $cn$. Un décideur avec ce facteur, interrogé à $s=a$, est libre de sa réponse sur la portion du côté NON local où $b<C(T)\le aN^{1-\varepsilon}$. D’autre part, la conjecture locale majore l’avantage de **tous** les circuits non uniformes de taille $nN$ à certaines longueurs arbitrairement grandes. Un algorithme BPP uniforme en temps polynomial en $N$ peut dépasser ce budget. Dans CYC-0011, $\nu$ et $\eta$ portent même sur $N-n-1$ bits de quotient, et la loi uniforme de comparaison est celle de ces syndromes. Pour que ces résultats donnent l’hypothèse du théorème 50, il manquerait une procédure polynomiale uniforme sur les tables complètes, vérifiant la borne d’erreur sur chacune et la borne d’abstention sous $U_N$ à chaque longueur. Le témoin local et le seul comptage du support laissent ces conditions ouvertes. [Énoncé de CYC-0009](../../../laboratoire/01_PROBLEM/cycle-0009/spec.md) · [Lois du quotient dans CYC-0011](../../../laboratoire/01_PROBLEM/cycle-0011/spec.md) · [Théorème 50, p. 26](https://eccc.weizmann.ac.il/report/2018/138/download/#page=26)

Shuichi Hirahara, *Non-black-box Worst-case to Average-case Reductions within NP*, ECCC TR18-138, dépôt original du 10 août 2018. [Historique des versions](https://eccc.weizmann.ac.il/report/2018/138/) · [Notice publiable](../../../fiches/veille-hirahara-2018/PUBLICABLE.md)

## Autres questions

**Quelle approximation obtient-on au pire cas ?** Pour une constante $\varepsilon>0$, la recherche fournit avec probabilité de succès constante un circuit qui reproduit chaque bit de la table et dont la taille est au plus $2^{(1-\varepsilon)n}$ fois l’optimum. Le seuil moyen $\alpha$ et la précision finale $\varepsilon$ peuvent différer.

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-11-29-blocage-borne-a-toute-longueur|Blocage · Comment garantir la difficulté à toute longueur, et non de loin en loin ?]] (rapproche l’exigence d’une heuristique contrôlée à chaque longueur, au théorème 50, de l’écart entre longueurs difficiles décrit dans)

## Liens Obsidian

- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/veille-hirahara-2018/README.md`](../../../fiches/veille-hirahara-2018/README.md)
