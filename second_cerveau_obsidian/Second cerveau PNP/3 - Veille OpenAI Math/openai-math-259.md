---
aliases:
  - "Famille 259 · Un même groupe peut avoir deux coûts d’action différents"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-259/README.md"
---

# Famille 259 · Un même groupe peut avoir deux coûts d’action différents

Statut — Appui local au certificat de connexité de CYC-0030, sur le tore dont les pas sont connus.  
Relevé — 2026-11-28  
Mots-clés — prix fixe, relations d’orbite, comptage des classes, tore, certificat de connexité  
Concepts — comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 40)

## Questions et réponses

**Le coût minimal des déplacements qui relient chaque orbite peut-il changer quand on fait agir le même groupe sur un autre espace de probabilité ?** Oui. Pour un groupe fixé, le manuscrit minore le coût d’une première action strictement au-dessus de un. Une hauteur à un nombre suffisamment grand de niveaux donne une seconde action dont le coût reste sous cette première borne.

**Les deux actions de coûts distincts changent-elles le groupe sous-jacent ?** Non. Le manuscrit garde le même groupe de type fini et varie ses actions essentiellement libres préservant la probabilité.

**Combien de liaisons supplémentaires faut-il pour réunir les onze classes horizontales du tore du cycle 30 ?** Dix suffisent et sont nécessaires. Chaque liaison entre classes distinctes en réduit le nombre d’une unité, et un arbre reliant les onze classes atteint la borne.

## En mots simples

On cherche les déplacements les moins coûteux qui permettent de parcourir chaque orbite. Une première action exige un supplément de coût qui reste positif. Dans une seconde action du même groupe, on ajoute une hauteur qui prend un nombre fini de valeurs. Il suffit alors de payer certains déplacements à quelques hauteurs pour en reconstruire d’autres. En augmentant le nombre de hauteurs, on fait passer le coût sous la borne de la première action.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — algèbre
- **Sphère d’accueil** — probabilités
- **Outil** — Ajouter une hauteur cyclique à l’action de départ pour obtenir une action comparable du même groupe. — ancrage : « La seconde ajoute une hauteur uniforme modulo un entier $M$ sur $Y_M=X\times\mathbb Z/M\mathbb Z$. »
- **Hypothèse qui rend l’outil applicable** — Prendre assez de hauteurs pour séparer strictement les deux encadrements. — ancrage : « Dès que $M>\max\{100,99/\eta\}$, la majoration de la seconde est strictement inférieure à la minoration de la première. »
- **Forme d’obstacle levé** — Payer les pas à quelques hauteurs et en déduire les pas aux hauteurs suivantes. — ancrage : « Une fois disponibles les pas du facteur $J\times\langle t\rangle$, les pas $a$ sur 99 hauteurs consécutives permettent de reconstituer le pas sur la suivante. »
- **Ce que l’outil ne donne pas** — Le certificat fini obtenu par transfert suppose connus les pas qui relient les points.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce que démontre le manuscrit

Si un groupe agit sur un espace de probabilité, les déplacements autorisés partagent les points en orbites. Pour relier les points d’une même orbite, on peut choisir des déplacements définis seulement sur certaines parties de l’espace. Le coût de cette famille est la somme des mesures de leurs domaines. Le coût de l’action est l’infimum sur les familles qui engendrent la relation d’orbite à un ensemble de mesure nulle près. Un groupe a un *prix fixe* si toutes ses actions essentiellement libres qui préservent une probabilité ont le même coût. Le seul manuscrit de cette famille, signé OpenAI et daté du 5 octobre 2026, construit un groupe de type fini qui admet deux coûts distincts. [M1, p. 2, définition et théorème 1.1]. [Manuscrit original à la révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-group-without-fixed-price-October-5-2026/unequal-costs-rank-100-amalgam.pdf)

Soient $A$ le groupe libre sur $a,b_1,\ldots,b_{99}$, $w=ab_1ab_2\cdots ab_{99}a$ et $J$ le sous-groupe engendré par les $b_i$ et $w$. Le groupe étudié est $\Gamma=A*_J(J\times\langle t\rangle)$, où $t$ est d’ordre infini. Sa première action décale les coordonnées de l’espace produit $[0,1]^\Gamma$. On la restreint à l’ensemble $X$ de mesure pleine où seul l’élément neutre fixe un point. La seconde ajoute une hauteur uniforme modulo un entier $M$ sur $Y_M=X\times\mathbb Z/M\mathbb Z$. Le déplacement $a$ augmente la hauteur de un, les $b_i$ et $t$ la conservent. [M1, p. 4–5, lemmes 2.1–2.2].

Posons $K=e^{96}96^{99}/95^{95}$. Pour tout $0<\alpha<1/200$ tel que $K\alpha^3<1/2$, posons $\eta=\alpha/100$. Le coût de la première action est **au moins** $1+\eta$. Pour tout entier $M>100$, celui de la seconde appartient à $[1,1+99/M]$. Il tend donc vers un. Dès que $M>\max\{100,99/\eta\}$, la majoration de la seconde est strictement inférieure à la minoration de la première. L’énoncé porte sur un groupe fixé et des actions sur des espaces de probabilité infinis. Le paramètre $M$ compte les hauteurs. [M1, p. 2, théorème 1.1 et p. 26, conclusion].

- **Majoration.** Le mot $w$ comporte cent occurrences de $a$. Une fois disponibles les pas du facteur $J\times\langle t\rangle$, les pas $a$ sur 99 hauteurs consécutives permettent de reconstituer le pas sur la suivante. Les 99 hauteurs de départ coûtent $99/M$. Pour tout $0<p<1$, le manuscrit réalise les pas du facteur à coût $1+100p$, puis fait tendre $p$ vers zéro. [M1, p. 5–6, lemme 2.3 et proposition 2.4].
- **Minoration.** Après compression, le coût de l’action est au moins un plus le coût nécessaire pour engendrer la relation de $A$ lorsque les pas de $J$ sont déjà fournis. Sur une suite de modèles finis exacts de $A$, ce coût supplémentaire majore la limite supérieure du nombre minimal de générateurs d’un groupe présenté, divisé par la taille $n$ du modèle. La proportion de points fixes doit tendre vers zéro pour chaque élément non neutre fixé. Le manuscrit construit des modèles à $n$ relations de longueur 100. L’expansion de leurs petits ensembles de lignes et la rareté des recouvrements imposent plus de $\alpha n/100$ générateurs pour $n$ assez grand. Le lemme planaire permet de raccourcir un graphe supposé minimal tout en préservant les valeurs de ses lacets, ce qui donne la contradiction. [M1, p. 10, proposition 4.1, p. 14–17, propositions 5.1–5.2, p. 18, lemme 6.1, p. 21–25, théorème 7.1 et figure 1].

## Du comptage des classes au tore de CYC-0030

**Fait du manuscrit.** Le lemme 3.1 mesure un ensemble qui contient exactement un représentant de chaque classe finie d’une relation préservant la mesure. Sur $N$ points équipés de la probabilité uniforme, cela donne $\kappa(S)=c(S)/N$, où $c(S)$ désigne le nombre de classes. Chaque point d’une classe de taille $k$ contribue $1/(Nk)$ à la somme, donc la classe entière contribue $1/N$. Quand une relation plus grande $T$ devient disponible, le lemme de compression fait intervenir la différence $\kappa(S)-\kappa(T)$ dans l’économie de coût. [M1, p. 7, lemme 3.1 et p. 8–10, lemme 3.3, équation (4)].

**Fait du laboratoire.** Sur le tore à $11\times11$ points, la règle historique conserve huit pas horizontaux et perd les deux pas verticaux. Elle propose onze droites de onze points. La variante qui conserve les couches des ancres forcées retrouve les 121 auxiliaires en une classe. Le cycle prouve que les classes sur le tore sont les translatés du sous-espace engendré par les pas conservés. [Rapport CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md) · [Directions et classes enregistrées](../../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.json)

**Inférence de transfert et test.** On prend pour $S$ la relation « relié par les pas horizontaux » et pour $T$ la connexité après restauration du pas vertical $(0,1)$. Sur les points équipés de poids $1/121$, $\kappa(S)-\kappa(T)=11/121-1/121=10/121$. Cette différence donne ici la taille minimale d’un certificat supplémentaire de connexité, en comptant chaque liaison entre deux points pour $1/121$. Une liaison fusionne au plus deux classes, donc dix sont nécessaires. Les dix paires $((0,j),(0,j+1))$ pour $0\le j<10$ suffisent. Un parcours recalculé à partir des huit pas du relevé donne successivement 11, 10, …, 1 composante après l’ajout des paires une à une. Il suffit ainsi de montrer dix liaisons précises pour expliquer la fusion, dès que la connexité de chaque droite est acquise.

**Verdict.** Le comptage de M1 fournit à CYC-0030 un certificat minimal de réunion des classes sur ce témoin. Son unité est la paire de points reliés. La découverte des pas dans une CNF masquée et la vérification des clauses retirées dépendent toujours des arguments du cycle. Ce calcul ne donne ni temps de résolution de SAT ni borne de circuits.

## Contrôles de lecture

Lecture du texte paginé des 27 pages de M1. Relecture sur des extraits du PDF rendus à 200 ppp aux pages 2, 6–8, 14, 22, 25 et 26. La contre-lecture a porté sur les inégalités, l’ordre des quantificateurs, la différence entre modèle fini et groupe présenté, et la distinction entre une paire de points et une couche entière du tore. Le calcul sur les 121 points a été effectué ici à partir du relevé des directions. La campagne sur les DIMACS n’a pas été rejouée. Aucune entrée au titre ou au nom de fichier de M1 n’a été trouvée dans l’index de formalisation fourni. Aucune compilation Lean effectuée pour cette fiche. Ces contrôles sont ceux du lecteur unique. Un audit indépendant du manuscrit ou du transfert reste à faire.

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages d’emploi du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-group-without-fixed-price-October-5-2026/unequal-costs-rank-100-amalgam.pdf). Les numéros entre crochets renvoient aux références de chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| G. N. Arzhantseva et A. Yu. Ol’shanskii, *The class of groups all of whose subgroups with lesser number of generators are free is generic* | 1996 | Le raccourcissement d’un graphe marqué contredit la minimalité du nombre de générateurs. (M1 [1] · M1, p. 21) | à verser |
| Damien Gaboriau, *Coût des relations d’équivalence et des groupes* | 2000 | Le déploiement d’un graphage sur les feuillets de l’amalgame permet de comparer les coûts relatifs. (M1 [3] · M1, p. 10) | à verser |
| Martin Greendlinger, *Dehn’s algorithm for the word problem* | 1960 | Le principe du long arc de bord guide le lemme planaire avec coefficients, redémontré dans M1. (M1 [4] · M1, p. 18) | à verser |
| Ilya Kapovich et Paul Schupp, *Genericity, the Arzhantseva–Ol’shanskii method and the isomorphism problem for one-relator groups* | 2002 | Les opérations sur les graphes marqués précisent le mouvement de raccourcissement adapté aux coefficients. (M1 [5] · M1, p. 21) | à verser |
| Gilbert Levitt, *On the cost of generating an equivalence relation* | 1995 | La définition du coût par les domaines des générateurs partiels fixe la quantité comparée dans les deux actions. (M1 [7] · M1, p. 2) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-259/README.md`](../../../fiches/openai-math-259/README.md)
