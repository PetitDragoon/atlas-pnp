---
aliases:
  - "Famille 160 · Jusqu’où peut-on colorier les entiers sans progression monochrome ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-160/README.md"
---

# Famille 160 · Jusqu’où peut-on colorier les entiers sans progression monochrome ?

Statut — Appui local pour certifier l’existence d’un réglage sur le cercle signé, sous une condition de dépendance.  
Relevé — 2026-11-28  
Mots-clés — nombres de van der Waerden, progression arithmétique, lemme local de Lovász, cercle signé  
Concepts — borne, asymptotique, decision, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 30)

## Questions et réponses

**Quelle longueur d’intervalle peut-on colorier en évitant partout une suite de même couleur à écarts égaux et de longueur fixée ?** Le manuscrit construit d’abord une bicoloration sur un groupe cyclique, puis colorie séparément les chiffres d’une écriture en base entière. La longueur accessible croît plus vite que toute exponentielle de base fixe en la longueur des progressions, déjà pour deux couleurs.

**Quand le lemme local de Lovász certifie-t-il un cercle SAT même si des clauses partagent une lampe ?** Dans le découpage alternant étudié, chaque clause doit toucher trois blocs distincts et être voisine d’au plus deux autres clauses par partage de bloc. Sa probabilité d’échec est 1/8, sous le seuil 4/27 donné par le critère.

**Quelle distribution justifie l’indépendance dans le graphe de dépendance des clauses ?** On tire uniformément et indépendamment l’orientation de chaque bloc alternant. Les mauvais événements sur des ensembles disjoints de blocs dépendent alors de variables indépendantes.

## En mots simples

On veut colorier une longue suite d’entiers en évitant des points de même couleur à intervalles réguliers. Une première coloration fait apparaître assez souvent les deux couleurs sur de nombreuses progressions. Sur celles qui posent encore problème, la même correction ne peut toucher que quelques positions à la fois. On montre que certains choix de corrections éliminent toutes les progressions monochromes, puis on combine les couleurs chiffre par chiffre pour allonger l’intervalle.

## Ce qui a débloqué

- **Familles** — probabilités, construction
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — On construit une coloration sur un groupe cyclique, puis on combine des copies de cette coloration en lisant séparément les chiffres des entiers.
- **Sphère d’accueil** — probabilités
- **Outil** — Corriger la première coloration avec un bit aléatoire commun à chaque boîte et tranche de norme. — ancrage : « Une correction aléatoire utilise le même bit pour tous les points d’une même boîte et d’une même tranche de norme au carré. »
- **Hypothèse qui rend l’outil applicable** — Chaque paire formée d’une boîte et d’une tranche de norme a une multiplicité bornée le long d’une progression. — ancrage : « Une correction aléatoire utilise le même bit pour tous les points d’une même boîte et d’une même tranche de norme au carré. Cette paire de données apparaît au plus quatre fois sur une progression. »
- **Forme d’obstacle levé** — Faire disparaître simultanément les progressions monochromes en choisissant les bits de correction. — ancrage : « La preuve en déduit qu’un choix des bits supprime toutes les progressions monochromes. »
- **Ce que l’outil ne donne pas** — La borne porte sur la longueur de l’intervalle où une coloration existe.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le résultat de la famille

On colorie les entiers de 1 à $N$ avec au plus $r$ couleurs. Le nombre $W_r(k)$ est le premier $N$ pour lequel **toute** coloration contient $k$ entiers de même couleur, également espacés d’un pas entier positif. Pour minorer ce seuil, il suffit donc d’établir l’existence d’**une** coloration qui évite toutes ces progressions sur un long intervalle. L’unique manuscrit de la famille, signé OpenAI et daté du 23 septembre 2026, établit qu’il existe un entier absolu $K_0$ tel que, pour tous les entiers $k\ge K_0$ et $r\ge2$,

$$W_r(k)> k^{10^{-5}k\lfloor\log_2 r\rfloor}.$$

Ainsi, même à deux couleurs, $W_2(k)^{1/k}$ tend vers l’infini. Le même seuil $K_0$ vaut pour tout nombre de couleurs. Les paramètres sont $k$ et $r$ et la quantité bornée est la longueur de l’intervalle. La preuve ne fournit ici aucune mesure du temps de recherche d’une coloration. [M1, p. 1, théorème 1.1] [Manuscrit original, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf)

La preuve commence sur un groupe cyclique de taille $N=q^D\ge k^{10^{-5}k}$. Une première coloration donne à chaque progression de pas non nul au moins $k/100$ termes de chaque couleur, ou bien ses représentants géométriques suivent une droite avec un pas constant. Les cas peuvent se recouvrir. Une correction aléatoire utilise le même bit pour tous les points d’une même boîte et d’une même tranche de norme au carré. Cette paire de données apparaît au plus quatre fois sur une progression. La preuve en déduit qu’un choix des bits supprime toutes les progressions monochromes. Elle colorie ensuite séparément les chiffres en base $N$ avec cette bicoloration. Avec $m$ chiffres, on obtient $W_{2^m}(k)>N^m$ pour tout entier $m\ge1$. Une autre construction, valable dès $k\ge3$ et $r\ge256$, donne $W_r(k)>\exp((\log r)^2/(64\log 2))$, où $\log$ est naturel. [M1, p. 14, théorème 5.5, p. 16, lemme 6.1, p. 18–19, théorème 6.3, p. 20, proposition 7.1 et théorème 7.2]

## Quelle étape du laboratoire peut en bénéficier ?

**Fait du laboratoire.** Le cycle 37 cherche un mot binaire sur un cercle de $n\ge5$ lampes. Toute fenêtre de trois voisines doit contenir les deux bits. Des clauses signées portent chacune sur trois positions. Les agents découpent le cercle en blocs consécutifs de deux lampes, avec un bloc de trois si $n$ est impair. Chaque bloc alterne ses bits, dans l’une ou l’autre orientation. Toute fenêtre contient alors deux voisines opposées, même à la couture. Lorsque les clauses ont des supports disjoints, un couplage choisit les orientations et construit un témoin en temps polynomial. [Démonstration du cycle 37, § 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Rapport du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Lemme du manuscrit.** Pour sa première coloration, M1 applique le lemme local asymétrique de Lovász. Il relie deux mauvais événements lorsqu’ils consultent un même bit aléatoire. Chaque événement est alors indépendant de l’ensemble de ses non-voisins pris conjointement. Si des poids $0<z_E<1$ vérifient $\Pr(E)\le z_E\prod_{F\sim E}(1-z_F)$ pour chaque événement $E$, la probabilité de les éviter tous est positive. [M1, p. 10, lemme 4.1, p. 11, construction du graphe]

**Inférence de transfert.** Tirons une orientation indépendante et équiprobable par bloc du cycle 37. Le mauvais événement d’une clause est sa falsification. Une clause qui touche trois blocs distincts est fausse avec probabilité $1/8$, quels que soient ses signes. Relions deux clauses dès qu’elles touchent un même bloc. Si chacune a au plus deux voisines et touche trois blocs distincts, le choix $z_E=1/3$ suffit, puisque $1/8< (1/3)(2/3)^2=4/27$. Les orientations de blocs différents sont indépendantes par construction. Vérifier les blocs et ces degrés sur la liste des clauses certifie donc l’existence d’un mot, y compris lorsque deux clauses partagent une lampe. Cette condition est seulement suffisante. Le couplage du cycle couvre aussi des entrées disjointes qui échappent à ce critère et construit leur témoin.

**Calcul contrôlé.** Sur 32 lampes, prenons 16 paires et appelons $a_0,\ldots,a_7,b_0,\ldots,b_7$ leurs premiers bits. Pour $0\le i<8$, imposons la clause $a_i\lor\neg a_{i+1}\lor b_i$, avec $i+1$ lu modulo 8. Chaque clause a deux voisines. La somme brute des huit probabilités de faute vaut 1, là où le lemme local donne une probabilité de succès strictement positive. J’ai énuméré les $2^{16}=65\,536$ orientations, fixé le deuxième bit de chaque paire au complément du premier et vérifié les fenêtres circulaires des mots retenus. **18 464** orientations satisfont toutes les clauses. Ce nombre porte seulement sur les mots alternés dans chaque paire. Le cycle a déjà montré que des mots de ports peuvent avoir des nombres différents de prolongements. [Limite documentée en C-299](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md#c-299--tous-les-r%C3%A9glages-admissibles-des-ports-impairs-dun-cercle-ont-le-m%C3%AAme-nombre-de-prolongements-sur-les-autres-lampes)

**Verdict.** Le lemme local donne un certificat suffisant de satisfaisabilité pour ces clauses à faible dépendance sur le cercle. La borne superexponentielle concerne un seuil de coloration. La construction d’un témoin à partir du nouveau critère et le comptage de tous les mots du cercle restent hors du calcul effectué.

**Portée du contrôle.** Lecture ciblée du texte paginé de M1 (25 pages PDF), contrôle visuel des pages 1, 10 et 20, relecture du sens des inégalités, des seuils et de l’indépendance conjointe, puis énumération du cas à 32 lampes. L’index officiel associe le résultat à la déclaration Lean `OAI.QuantitativeVanDerWaerden.uniform_lower_bound`. J’ai vérifié l’entrée du catalogue, sans examiner de journal de compilation ni reproduire la preuve Lean. Cette contre-lecture par le rédacteur ne constitue pas un audit indépendant. [Index officiel de formalisation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf) et les passages du manuscrit qui reprennent ces travaux. Les numéros de référence sont ceux de chaque texte.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| F. A. Behrend, *On sets of integers which contain no three terms in arithmetical progression* | 1946 | M1, réf. 1. Le lemme 6.1 adapte la géométrie des normes égales à une bande mince. Le théorème 7.2 réemploie les chiffres et les sphères. | à verser |
| Paul Erdős et László Lovász, *Problems and results on 3-chromatic hypergraphs and some related questions* | 1975 | M1, réf. 5. Le lemme 4.1 redémontre la forme asymétrique finie du lemme local pour la première coloration. | à verser |
| Paul Erdős et Paul Turán, *On some sequences of integers* | 1936 | M1, réf. 7. La construction par chiffres de la page 263 est le précédent du produit en base arbitraire de la proposition 7.1. | à verser |
| Jacob Fox et Zach Hunter, *Three-color van der Waerden numbers grow super-exponentially* | 2026 | M1, réf. 8. La dilatation par un multiple commun et l’argument du premier chiffre non nul sont adaptés au lemme 2.1 et à la proposition 7.1. | à verser |
| OpenAI, *Quasipolynomial Bounds for Arithmetic Progressions* | 2026 | M1, réf. 17. L’équation (1.3) de ce compagnon donne la borne supérieure combinée avec le théorème 7.2 à longueur fixée. | [[3 - Veille OpenAI Math/openai-math-159\|Famille 159]] |
| Richard P. Stanley, *An introduction to hyperplane arrangements* | 2007 | M1, réf. 22. Le lemme 2.1 et la proposition 2.4 fournissent le comptage des régions que le lemme 3.1 adapte aux signes d’égalité. | à verser |
| B. L. van der Waerden, *Wie der Beweis der Vermutung von Baudet gefunden wurde* | 1998 | M1, réf. 25. Les pages 142–145 donnent l’induction par blocs et foyers que l’annexe A reprend pour établir une borne supérieure finie. | à verser |

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Les 256 combinaisons du cercle : trouver un réglage et les compter tous]] (complète par un certificat fondé sur les dépendances entre clauses le critère d’existence de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-160/README.md`](../../../fiches/openai-math-160/README.md)
