---
aliases:
  - "Famille 028 · Jusqu’où peut-on marcher sur les nombres premiers de Gauss ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-028/README.md"
---

# Famille 028 · Jusqu’où peut-on marcher sur les nombres premiers de Gauss ?

Statut — Aucun appui établi pour une conclusion P/NP du laboratoire  
Relevé — 2026-11-28  
Mots-clés — entiers de Gauss, marche à pas bornés, crible périodique, composantes connexes, tore, approximation, combinatoire, contournement d’un trou  
Concepts — borne, uniforme, transfert
Repasse — 2026-11-29, Claude (agent de repasse 2) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Si l’on relie deux irréductibles des entiers complexes dès que leur distance ne dépasse pas une longueur fixée, comment borner la taille de toutes les composantes, alors qu’un grand disque vide peut toujours être contourné ?** Le manuscrit retire d’abord, pour un ensemble fini de premiers choisi selon la longueur du pas, les multiples de leurs facteurs, ce qui laisse un quadrillage périodique. Une comparaison d’information par pas y interdit toute marche infinie sans répétition, et deux points d’une même composante finie ne peuvent coïncider modulo la période ; chaque composante du crible a donc au plus le carré de la période en sommets. On réintègre enfin les facteurs retirés et leurs associés pour revenir aux premiers, sans chiffrer la borne en fonction de la longueur.

**Une marche à pas bornés sur les premiers de Gauss peut-elle visiter arbitrairement beaucoup de sommets ?** Pour chaque longueur maximale D finie, le manuscrit borne par un même entier B_D la taille de toutes les composantes. Cette borne vaut pour tout sommet de départ.

**Pourquoi l’argument par translation sur le quadrillage change-t-il sur un tore premier ?** Une translation non nulle du quadrillage infini produit des points distincts à chaque itération. Sur le tore modulo p, le même pas revient à l’origine après p itérations.

## En mots simples

On relie deux points d’un ensemble infini et irrégulier du plan quadrillé lorsqu’ils sont assez proches, et l’on veut montrer qu’aucun chemin ne va loin. Trouver un grand trou dans l’ensemble ne suffit pas, car un chemin peut le contourner. L’idée est de remplacer l’ensemble par un ensemble plus simple qui se répète périodiquement, obtenu en retirant les multiples d’un nombre fini de premiers choisis selon la longueur du pas. Dans cet ensemble périodique, comparer l’information que chaque pas devrait transporter à celle que permet un nombre fini de pas interdit les chemins infinis, et la périodicité borne la taille de chaque morceau. Il reste à remettre les quelques points retirés, dont chacun peut relier plusieurs morceaux. La borne obtenue vaut pour tout point de départ, mais sa valeur n’est pas chiffrée.

## Ce qui a débloqué

- **Familles** — approximation, combinatoire
- **Sphère de départ** — théorie des nombres (premiers de Gauss placés dans le quadrillage)
- **Transformation** — remplacer l’ensemble des premiers par un crible périodique qui retire les multiples des deux facteurs conjugués de chaque premier d’un ensemble fini $P_D$, congrus à 1 modulo 4 et choisis selon $D$ [M1, p. 2, théorème 1.2].
- **Sphère d’accueil** — combinatoire et graphes (composantes d’un quadrillage périodique), information (comparaison d’information par pas)
- **Outil** — comparaison entre l’information qu’obligerait à transporter chaque pas pour éviter tous les résidus interdits et celle qu’autorise l’ensemble fini des pas [M1, p. 28, équation (8.2)], puis argument de translation qui borne chaque composante du crible par $Q^2$ [M1, p. 3, proposition 2.1]. — ancrage : « Une comparaison d’information par pas y interdit toute marche infinie sans répétition, et deux points d’une même composante finie ne peuvent coïncider modulo la période ; chaque composante du crible a donc au plus le carré de la période en sommets. »
- **Hypothèse qui rend l’outil applicable** — la longueur maximale $D$ est finie ; $P_D$ est choisi avant la marche ; l’ensemble des pas possibles est donc fini et le crible périodique de période $Q=\prod_{p\in P_D}p$. — ancrage : « L’idée est de remplacer l’ensemble par un ensemble plus simple qui se répète périodiquement, obtenu en retirant les multiples d’un nombre fini de premiers choisis selon la longueur du pas. »
- **Forme d’obstacle levé** — il fallait borner toutes les composantes d’un ensemble irrégulier, alors qu’on savait seulement exhiber de grands trous, qu’un chemin peut contourner. — ancrage : « Si l’on fixe la longueur maximale d’un pas, combien de premiers différents peut-on atteindre à partir de l’un d’eux ? Un grand disque vide ne tranche pas la question, car un chemin peut le contourner. »
- **Ce que l’outil ne donne pas** — une valeur de $B_D$ en fonction de $D$ ; l’argument de translation repose sur le quadrillage infini, alors que sur un tore un même pas revient à l’origine après $p$ itérations.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages du crible périodique, des estimations de concentration et d’entropie, et de la borne finale sur les composantes qui citent ces travaux. Les renvois indiquent aussi les précédents dont M1 redémontre l’argument. [Manuscrit et bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/paper.pdf#page=28)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M1 [1] · S. Boucheron, G. Lugosi et P. Massart, *Concentration Inequalities: A Nonasymptotic Theory of Independence* | 2013 | P. 15. Référence complémentaire pour la borne de queue inférieure de la variable binomiale employée après conditionnement. | à verser |
| M1 [2] · K. Conrad, *The Gaussian Integers* | s. d. | P. 4. La décomposition d’un premier congru à un modulo quatre donne deux facteurs non associés dont les corps résiduels ont la taille prescrite. | à verser |
| M1 [3] · T. M. Cover et J. A. Thomas, *Elements of Information Theory* | 2006 | P. 4–6 et 22. Les identités d’entropie et l’inégalité de Pinsker convertissent un écart en variation totale en déficit d’entropie. | à verser |
| M1 [5] · E. Gethner et H. M. Stark, *Periodic Gaussian moats* | 1997 | P. 1–2. Les obstructions périodiques et le criblage par de petits premiers sont les précédents de la construction du crible à pas fixé. | à verser |
| M1 [7] · L. H. Harper, *Optimal assignments of numbers to vertices* | 1964 | P. 9. L’inégalité isopérimétrique sur les arêtes du cube borne sa frontière extérieure. M1 redémontre l’estimation utilisée. | à verser |
| M1 [8] · A. Hatcher, *Algebraic Topology* | 2002 | P. 7. Le degré topologique et l’homologie du tore privé d’un point justifient le passage d’un degré non nul à la surjectivité. | à verser |
| M1 [9] · W. Hoeffding, *Probability inequalities for sums of bounded random variables* | 1963 | P. 8. La concentration d’une somme de variables indépendantes bornées contrôle la probabilité qu’un témoin se trouve sur une droite fixée. | à verser |
| M1 [10] · G. Lugosi, *Concentration-of-measure inequalities* | 2009 | P. 15. L’exercice 8 donne la borne de queue inférieure après domination par une loi binomiale. M1 redonne le calcul. | à verser |
| M1 [11] · A. Selberg, *An elementary proof of the prime-number theorem for arithmetic progressions* | 1950 | P. 4. Le théorème des nombres premiers dans la progression de raison quatre estime l’effectif des lots de premiers. | à verser |
| M1 [12] · T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations* | 2016 | P. 28. Le télescopage des pertes d’information reprend le principe du décrément d’entropie. M1 démontre son estimation pour sa loi terminale. | à verser |
| M1 [14] · I. Vardi, *Prime percolation* | 1998 | P. 2–3. La périodicité transforme l’exclusion d’une marche infinie en borne uniforme sur les composantes. La proposition 2.1 reprend cet argument. | à verser |

## Ce que démontre le manuscrit

Un premier de Gauss est un élément irréductible de l’anneau des entiers complexes $a+bi$, que l’on place au point $(a,b)$ du quadrillage. Si l’on fixe la longueur maximale d’un pas, combien de premiers différents peut-on atteindre à partir de l’un d’eux ? Un grand disque vide ne tranche pas la question, car un chemin peut le contourner.

**M1, seul manuscrit de la famille.** Pour tout réel fini $D$, relions deux premiers distincts lorsque leur distance euclidienne est **au plus** $D$. Il existe un nombre fini $B_D$ tel que chaque composante de ce graphe contient au plus $B_D$ sommets. La même borne vaut pour tout point de départ, y compris sur les axes. Une marche qui ne répète aucun sommet compte donc au plus $B_D$ termes. Pour $D<1$, la distance entre deux points distincts du quadrillage vaut au moins 1, d’où $B_D=1$ comme borne. Dans le cas général, le manuscrit ne chiffre pas $B_D$ en fonction de $D$. Le paramètre porte sur un graphe infini, sans taille d’entrée algorithmique spécifiée. [M1, p. 1, théorème 1.1] [Manuscrit original](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/paper.pdf)

Pour chaque $D\geq1$, il existe un ensemble fini $P_D$ de premiers rationnels congrus à 1 modulo 4. Pour chacun, on retire les multiples de chacun de ses deux facteurs premiers gaussiens conjugués. Dans le quadrillage restant, aucune marche infinie à pas de longueur au plus $D$ ne visite exclusivement des points distincts. Le choix de $P_D$ précède celui de la marche. L’argument compare l’information qu’obligerait à transporter chaque pas pour éviter tous les résidus interdits à celle qu’autorise l’ensemble fini des pas possibles. [M1, p. 2, théorème 1.2 et p. 28, équation (8.2)]

Le quadrillage restant est périodique de période $Q=\prod_{p\in P_D}p$ dans chaque direction. Ses composantes sont finies, puisque le nombre de voisins est fini et qu’une composante infinie contiendrait un chemin infini sans répétition. Deux points d’une même composante ne peuvent coïncider modulo $Q$ dans les deux coordonnées. Leur différence ferait alors de cette composante finie sa propre translatée par un vecteur non nul. On obtient ainsi au plus $Q^2$ sommets par composante du crible. Pour revenir aux premiers de Gauss, le manuscrit réintègre les facteurs premiers retirés et leurs associés, dont chacun peut relier plusieurs composantes. [M1, p. 3, proposition 2.1]

## Le rapprochement avec le tore du cycle 30

**Fait du laboratoire.** Le détecteur de CYC-0030 traite une famille construite de formules à trois littéraux par clause. Ses variables auxiliaires portent les coordonnées d’un tore de côté premier impair $p$. Les pas dont les couches survivent engendrent un sous-espace $U$ du plan modulo $p$. Les classes que retrouve le détecteur sont les translatés de $U$. Il retrouve les $p^2$ auxiliaires en un seul groupe exactement quand ces pas engendrent les deux dimensions. [Rapport CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Test du rapprochement.** Sur les 121 points du tore de côté 11, un parcours avec les huit pas horizontaux $(1,0),\ldots,(8,0)$ donne onze composantes de onze points. La seconde coordonnée reste fixe. Avec les seuls pas $(1,0)$ et $(0,1)$, le même parcours donne une composante de 121 points. Le calcul retrouve les classes géométriques attendues. Il ne teste ni la découverte des pas à partir des clauses ni un crible gaussien. [Construction adverse du laboratoire](../../../laboratoire/01_PROBLEM/cycle-0030/seuil-directions.md)

**Verdict de transfert.** Les deux preuves utilisent des translations, mais leur ordre change le raisonnement. Dans le quadrillage infini de M1, itérer une translation non nulle produit une infinité de points distincts. Sur le tore du laboratoire, $p$ itérations du même pas reviennent au point de départ. Appliquer M1 au détecteur demanderait une traduction de ses clauses en restrictions de divisibilité qui préserve les classes d’auxiliaires et le coût en taille du fichier. Les pièces examinées n’établissent aucune telle traduction. La borne de M1 n’apporte donc aucun appui établi à la correction ni au coût polynomial de CYC-0030.

## Contrôles et portée

Le texte paginé et les rendus à 200 dpi des pages PDF 1, 2, 3 et 28 ont servi à contrôler les énoncés, les inégalités et l’ordre des quantificateurs. La contre-lecture a vérifié en particulier que $Q^2$ borne les composantes du crible avant la réintégration des premiers exceptionnels. Le test du tore a été recalculé par parcours exhaustif. L’index officiel signale la déclaration Lean `OAI.GaussianMoat.fullMain`. Aucun journal de compilation tiers n’a été examiné et aucune compilation locale n’a été exécutée. Cette lecture ciblée par un seul intervenant ne constitue pas un audit indépendant des estimations d’entropie. [Index officiel des formalisations](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-028/README.md`](../../../fiches/openai-math-028/README.md)
