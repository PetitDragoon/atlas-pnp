---
aliases:
  - "Famille 189 · Quand un cycle ou une clique devient inévitable"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-189/README.md"
---

# Famille 189 · Quand un cycle ou une clique devient inévitable

Statut — Appui local au critère d’arrêt de CYC-0032, testé sur des clauses de CYC-0035.  
Relevé — 2026-11-28  
Mots-clés — nombres de Ramsey, cycle de longueur exacte, graphe des recouvrements, clique de quatre, arrêt du comptage par trios  
Concepts — borne, decision, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 33)

## Questions et réponses

**À partir de combien de sommets toute coloration des paires impose-t-elle un tour rouge de longueur prescrite ou un groupe de taille donnée dont toutes les liaisons sont bleues ?** Lorsque la longueur du tour est au moins la taille du groupe et que toutes deux valent au moins trois, le seuil se calcule en général en retranchant un à chaque taille, en multipliant les résultats et en ajoutant un. Le seul cas exceptionnel est celui de deux tailles égales à trois, où il faut six sommets. Juste sous le seuil général, des groupes entièrement rouges reliés en bleu évitent les deux figures.

**Quel seuil force un cycle rouge de longueur exacte $m$ ou une clique bleue de taille $n$ ?** Pour $m\ge n\ge3$, il vaut $(m-1)(n-1)+1$, sauf pour $(3,3)$ où il vaut 6. Le cycle peut avoir des cordes. Pour une longueur et une taille toutes deux égales à quatre, le seuil est 10.

**Que révèle une clique de quatre dans le graphe des recouvrements de violations ?** Chaque paire des quatre clauses possède un mot qui les viole ensemble. On peut avoir zéro ou un mot commun aux quatre dans les deux témoins du cycle 32. Le quadruplet signale que les intersections d’ordre trois ne justifient plus à elles seules l’arrêt du comptage.

## En mots simples

On colorie en rouge ou en bleu chaque liaison entre deux sommets. Pour éviter les deux figures, on peut commencer par des groupes rouges et colorier en bleu toutes les liaisons entre groupes. La difficulté est de montrer qu’avec un sommet de plus aucune disposition ne convient. Dans le plus petit contre-exemple supposé, retirer des sommets sans liaison rouge entre eux entraîne la perte de beaucoup de voisins. Cette contrainte laisse seulement un nombre fini de formes de chemins à éliminer.

## Ce qui a débloqué

- **Familles** — contradiction, combinatoire
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Examiner un contre-exemple minimal, puis ramener les chemins extérieurs à une clique maximale à une liste finie de motifs.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Un choix de chemins qui maximise le total des sommets intérieurs sous un seuil, puis minimise leur nombre à total égal. — ancrage : « Ils maximisent leur nombre total de sommets intérieurs sous le seuil strict $k+1-t$, puis minimisent le nombre de chemins à égalité. »
- **Hypothèse qui rend l’outil applicable** — La minimalité du paramètre en échec force l’expansion du voisinage de tout ensemble indépendant non vide. — ancrage : « La minimalité oblige donc le voisinage fermé retiré à contenir au moins $k|I|+1$ sommets. »
- **Forme d’obstacle levé** — Il fallait éliminer jusqu’au dernier motif de chemins dans les cas de taille encore indécis. — ancrage : « Au tableau 2, 3 049 motifs sont éliminés dès le premier test et 50 après renforcement des contraintes, soit 3 099 instances et zéro indécise. »
- **Ce que l’outil ne donne pas** — Dans le transfert aux clauses, le seuil garantit un quadruplet à recouvrements deux à deux. La taille de son intersection commune reste à déterminer.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 (p. 41) et les renvois de preuve des §§2, 3 et 5. Les valeurs déjà connues pour certaines tailles sont recensées séparément dans l’introduction du manuscrit. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cycle-clique-Ramsey-numbers-September-25-2026/Cycle-clique-Ramsey-numbers-September-25-2026.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| V. Chvátal et P. Erdős, *A note on Hamiltonian circuits* | 1972 | [7], §5, lemme 5.1. Le cas d’un graphe biconnexe d’indépendance au plus deux donne un cycle passant par tous les sommets. Le manuscrit le redémontre. | à verser |
| P. Erdős, R. J. Faudree, C. C. Rousseau et R. H. Schelp, [On cycle–complete graph Ramsey numbers](https://doi.org/10.1002/jgt.3190020107) | 1978 | [8], §§2–3. Le retrait d’ensembles indépendants et les couches de distance d’un arbre enraciné guident la preuve d’expansion puis la recherche d’un long chemin. | à verser |
| L. Pósa, [On the circuits of finite graphs](https://real.mtak.hu/201453/1/cut_MATKUTINT_8_3_1963_pp355_-_361.pdf) | 1963 | [12], §3. La rotation d’un chemin à extrémité fixe produit de nouvelles extrémités et contraint leurs liaisons. | à verser |
| Stanisław P. Radziszowski et Xia Jin, [Paths, cycles and wheels in graphs without antitriangles](https://ajc.maths.uq.edu.au/pdf/9/ocr-ajc-v9-p221.pdf) | 1994 | [13], §5, lemme 5.2. Le raccourcissement d’un cycle d’un sommet se répète jusqu’à la longueur prescrite. | à verser |

## Ce que démontre le manuscrit

Entre chaque paire de sommets, on trace une liaison rouge ou bleue. Combien de sommets suffisent pour garantir un tour rouge passant par exactement quatre sommets distincts, ou un groupe de quatre sommets ayant leurs six liaisons bleues ? **Dix suffisent.** Sur neuf sommets, trois triangles rouges disjoints, avec toutes les liaisons entre triangles en bleu, évitent les deux figures. Le théorème traite deux tailles qui peuvent être différentes. [M1, p. 2, théorème 1.1]

Pour tous entiers $m\ge n\ge3$, sauf $(3,3)$, le plus petit nombre de sommets qui force **dans toute** coloration un cycle rouge de longueur exactement $m$ ou une clique bleue de taille $n$ vaut $R(C_m,K_n)=(m-1)(n-1)+1$. Les cordes éventuelles du cycle sont permises. Pour $(3,3)$, le seuil est 6. La construction générale sous le seuil emploie $n-1$ cliques rouges de taille $m-1$. Le manuscrit unique de la famille complète la plage conjecturée par Erdős, Faudree, Rousseau et Schelp. Son introduction attribue déjà le cas $n=4$ à des travaux antérieurs. L’entrée combinatoire est une coloration des $N(N-1)/2$ paires de sommets. [M1, p. 2, §1 et §1.1] [Manuscrit d’OpenAI, version du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cycle-clique-Ramsey-numbers-September-25-2026/Cycle-clique-Ramsey-numbers-September-25-2026.pdf)

**Comment la preuve atteint toutes les tailles.** On fixe $k=m-1$. Dans un hypothétique contre-exemple rouge, on choisit le plus petit paramètre $a=n-1$ en échec. En retirant un ensemble indépendant non vide $I$ et tous ses voisins, on laisse un graphe d’indépendance au plus $a-|I|$. La minimalité oblige donc le voisinage fermé retiré à contenir au moins $k|I|+1$ sommets. Cette expansion force une clique rouge de taille maximale $t\ge\max(3,\lfloor k/2\rfloor)$. Sur cette clique, les auteurs choisissent des chemins qui passent à l’extérieur. Ils maximisent leur nombre total de sommets intérieurs sous le seuil strict $k+1-t$, puis minimisent le nombre de chemins à égalité. Un remplacement qui fermerait un cycle de longueur $k+1$ est interdit. Ces interdictions séparent des régions dont on peut réunir les ensembles indépendants. Elles éliminent notamment $t\ge9$. [M1, p. 4, lemme 2.2 · p. 5, théorème 3.1 · p. 16–17, §6.1 · p. 24, proposition 8.4]

Les cas $k=3,4$ sont traités directement. Le calcul restant porte sur des **motifs de chemins**, à renversement de chaque chaîne et permutation des composantes près. Il couvre 42 couples $(k,t)$ avec $5\le k\le17$ et $\max(3,\lfloor k/2\rfloor)\le t\le\min(8,k)$. Au tableau 2, 3 049 motifs sont éliminés dès le premier test et 50 après renforcement des contraintes, soit 3 099 instances et zéro indécise. Les auteurs rapportent le même tableau pour deux implémentations exactes et décrivent leurs traces de déduction. [M1, p. 11, proposition 4.1 · p. 26–28, proposition 9.1 et lemme 9.2 · p. 35, tableau 2 · p. 37, annexe A.2–A.3]

## Où l’appliquer dans le laboratoire

**Fait du laboratoire.** Sur un cercle ordonné de lampes, soit $E_i$ l’ensemble des mots légaux du cercle qui rendent fausse la clause supplémentaire $i$. CYC-0032 calcule $g_{ij}=|E_i\cap E_j|$. Si aucune clique de quatre n’existe dans le graphe des recouvrements positifs, aucune intersection de quatre événements ne contribue, et l’inclusion-exclusion s’arrête exactement aux trios. Dès qu’il trouve une clique de quatre, le programme restitue ses indices et suspend ce calcul. [Rapport CYC-0032](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md) · [Fonction de recherche et de comptage](../../../laboratoire/07_EXPERIMENTS/CYC-0032/recouvrements.py)

**Transfert du seuil.** Prendre pour sommets les indices des clauses. Colorier en rouge les paires de compte nul, en bleu celles de compte positif. Dès que dix clauses ou plus ont un graphe rouge sans cycle de longueur quatre, $R(C_4,K_4)=10$ garantit une clique bleue de quatre. Un contrôle simple de la condition rouge consiste à vérifier que deux sommets distincts ont au plus un voisin rouge commun. Deux voisins communs distincts fermeraient précisément un cycle de quatre. Ce certificat suffit à prévoir l’arrêt du calcul par trios. Il ne donne pas les indices du quadruplet.

**Transfert d’une étape de preuve.** Pour obtenir ces indices, on peut reprendre la recherche de clique pondérée de M1 avec poids 1 par clause et seuil strict 3. Si l’on retient une clause, on continue dans ses voisins bleus et l’on diminue le seuil de 1. Si on l’écarte, le seuil reste identique. La branche qui la retient peut s’arrêter dès que tous ses voisins restants réunis ne suffisent plus à dépasser le seuil résiduel. Mémoriser les clauses retenues rend le témoin de quatre indices. Cette partie du raisonnement s’applique au graphe construit par CYC-0032, sans les hypothèses sur les chemins et les boules qui justifient les poids dans le problème de Ramsey. [M1, p. 33–34, lemme 9.8 et recherche d’un empilement · p. 39, fonction `find`]

**Calcul sur une entrée du projet.** J’ai repris le cas `polarites_incoherentes` de CYC-0035. Sur 16 lampes, il contient les 56 triplets des huit positions impaires, avec le premier littéral de la première clause inversé. En énumérant les $2^{16}$ mots, j’ai trouvé 2 206 mots légaux du cercle et construit les 56 ensembles $E_i$. Sur les 1 540 paires, 1 520 ont un compte positif. Les 20 paires rouges touchent toutes la première clause. Cette étoile ne contient aucun cycle. La recherche à seuil 3, dans l’ordre des clauses du banc et avec indices comptés à partir de 1, renvoie **(1, 22, 23, 24)**. Le seuil de Ramsey et la construction du témoin donnent ici le même arrêt. [Construction du cas à 16 lampes](../../../laboratoire/07_EXPERIMENTS/CYC-0035/essai.py)

**Limite vérifiée.** J’ai aussi énuméré les mots des deux cas `k4_intersection_vide` et `k4_intersection_non_vide` de CYC-0032. Dans les deux, les quatre clauses présentent six paires bleues. Leur intersection à quatre contient respectivement zéro et un mot. La clique signale donc quand le protocole des trios s’abstient. Décider de la satisfaisabilité demande d’autres informations. Le contrôle du graphe rouge suppose déjà connus les comptes par paires. Aucun gain de temps sur la recherche du laboratoire n’a été mesuré. [Cas et oracle d’énumération](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

**Verdict.** La famille fournit une condition suffisante pour prévoir l’arrêt du comptage par trios et une méthode pour produire le quadruplet demandé par CYC-0032. La question P contre NP reste ouverte.

**Portée de la lecture.** J’ai vérifié les 41 repères du texte paginé, relu les passages cités et contrôlé en images à 200 ppp les énoncés ou calculs des pages 2, 4, 5, 26, 34 et 35. Un dénombrement local des multisets de chaînes par nombre de sommets et budget a retrouvé les 42 couples, les 3 099 motifs et le total de chaque ligne du tableau 2. Cette vérification porte sur la couverture du dénombrement. Les deux programmes complets de réfutation du manuscrit n’ont pas été réexécutés. L’index de formalisation fourni ne comporte aucune entrée identifiée pour M1. Aucune compilation Lean locale ni revue par un second lecteur dans cette mission.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-189/README.md`](../../../fiches/openai-math-189/README.md)
