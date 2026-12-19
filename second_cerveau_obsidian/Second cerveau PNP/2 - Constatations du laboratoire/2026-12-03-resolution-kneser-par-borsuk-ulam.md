---
aliases:
  - "Résolution · Pourquoi faut-il n − 2k + 2 couleurs pour séparer les parties disjointes, quand tous les comptages en promettent beaucoup moins ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md"
---

# Résolution · Pourquoi faut-il n − 2k + 2 couleurs pour séparer les parties disjointes, quand tous les comptages en promettent beaucoup moins ?

Statut — Résultat publié (Lovász, *Journal of Combinatorial Theory, Series A* 25, 1978, 319–324 ; archive ouverte d’Elsevier). Article original non lu : le site de l’éditeur refuse la lecture automatique. Énoncé et outil lus dans la recension zbMATH 0418.05028, le *Princeton Companion* (p. 569 et 572), Ziegler (arXiv math/0103146) et Matoušek et Ziegler (arXiv math/0208072), par un agent Claude le 3 décembre 2026.  
Relevé — 2026-12-03  
Mots-clés — conjecture de Kneser, graphe de Kneser, nombre chromatique, Lovász, théorème de Borsuk–Ulam, Lyusternik–Schnirelmann, complexe de voisinage, complexe des boîtes, indice ℤ₂, connexité, Bárány, Greene, Matoušek, lemme de Tucker, Erdős–Ko–Rado, nombre chromatique fractionnaire, méthode topologique en combinatoire, complexité des preuves, Frege étendu, géométrisation, invariants, borne inférieure globale invisible au comptage  
Concepts — transfert, borne, verification

## Questions et réponses

**Comment prouver qu’un graphe exige beaucoup de couleurs quand il n’a pas de grande clique et que le comptage des grandes familles sans arête n’en promet que deux ou trois ?** On construit, à partir du graphe, un espace topologique muni d’une symétrie centrale, et l’on montre qu’un coloriage avec peu de couleurs donnerait une application de cet espace vers une sphère de petite dimension qui respecte les antipodes. Le théorème de Borsuk–Ulam interdit une telle application quand l’espace est assez connexe. La borne vient donc d’un invariant global de forme, pas d’un comptage local.

**Que démontre Lovász avec le théorème de Borsuk–Ulam ?** Le nombre chromatique d’un graphe G est au moins la connexité de son complexe de voisinage plus trois (Matoušek et Ziegler, § 3). Pour le graphe de Kneser, dont les sommets sont les parties à k éléments de {1, …, n} et les arêtes relient les parties disjointes, cela donne χ = n − 2k + 2, comme Kneser l’avait conjecturé en 1955 (recension zbMATH 0418.05028 ; *Princeton Companion*, p. 569).

**Quand cette méthode ne donne-t-elle rien ?** Sur les graphes sans cycle de longueur quatre, toutes ces bornes topologiques sont triviales (Matoušek et Ziegler, § 4). L’écart entre la borne topologique et le nombre chromatique peut aussi être arbitrairement grand. La méthode ne s’applique donc qu’aux graphes riches en voisinages communs.

## En mots simples

On colorie toutes les parties de même taille d’un ensemble, en exigeant que deux parties de même couleur se rencontrent toujours. Il est facile d’y arriver avec un certain nombre de couleurs ; la question est de prouver qu’on ne peut pas faire moins. Les arguments de comptage échouent : les plus grandes familles de parties qui se rencontrent sont si grandes qu’un comptage ne réclame que deux ou trois couleurs. La solution place les éléments comme des points sur une sphère et lit chaque coloriage comme une manière de couvrir la sphère par des régions. Un théorème de topologie dit qu’une de ces régions contient deux points diamétralement opposés. Cette paire de points fournit deux parties disjointes de même couleur.

## Ce qui a débloqué

- **Familles** — géométrisation, invariants
- **Sphère de départ** — combinatoire et graphes (coloriage, familles de parties)
- **Transformation** — associer au graphe un complexe simplicial (complexe de voisinage, ou complexe des boîtes muni de l’involution ℤ₂) et lire un coloriage à m couleurs comme une application ℤ₂-équivariante vers la sphère S^{m−2}
- **Sphère d’accueil** — géométrie et topologie (topologie algébrique, théorème de Borsuk–Ulam, connexité des complexes)
- **Outil** — théorème de Borsuk–Ulam, sous la forme utilisée par Lovász : si la sphère de dimension d est couverte par d + 1 fermés, l’un d’eux contient deux points antipodaux (recension 0418.05028) ; borne χ(G) ≥ conn N(G) + 3, ou χ(G) ≥ ind B(G) + 2 (Matoušek et Ziegler, § 3)
- **Hypothèse qui rend l’outil applicable** — le complexe associé au graphe est très connexe ; pour le graphe de Kneser, n points en position générale sur une sphère de dimension n − 2k + 1 font que deux hémisphères opposés ne peuvent pas contenir tous deux moins de k points (forme de Greene) `[de mémoire]`
- **Forme d’obstacle levé** — il fallait une borne inférieure qui tienne compte d’une contrainte globale entre toutes les couleurs, alors que les comptages par familles sans arête et par cliques ne donnaient qu’une borne de l’ordre de n/k
- **Ce que l’outil ne donne pas** — aucune borne pour les graphes sans cycle de longueur quatre ; une preuve non constructive : elle ne désigne pas la paire de parties disjointes de même couleur ; aucun contrôle de l’écart avec le vrai nombre chromatique en général
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Comment la preuve marche

1. Borne supérieure (*Princeton Companion*, IV.19, p. 569) `[lu]`. Une classe contient toutes les parties de {1, …, 2k − 1}. Puis, pour chaque i entre 2k et n, une classe contient les parties de plus grand élément i. Cela fait n − 2k + 2 couleurs.
2. Échec du comptage `[Inférence]`, par un calcul à partir du théorème d’Erdős–Ko–Rado (*Companion*, p. 569) `[lu]`. Une famille de k-parties qui se rencontrent deux à deux a au plus C(n−1, k−1) éléments. Le comptage ne force donc que C(n, k)/C(n−1, k−1) = n/k couleurs. Pour n = 3k − 1, cela fait moins de trois couleurs, alors qu’il en faut k + 1. La plus grande clique a ⌊n/k⌋ sommets et ne fait pas mieux.
3. Preuve de Lovász (1978), d’après la recension zbMATH et Matoušek et Ziegler `[résumé seulement]`. Lovász associe au graphe son complexe de voisinage N(G), formé des ensembles de sommets qui ont un voisin commun. Il prouve χ(G) ≥ conn N(G) + 3 grâce au théorème de Borsuk. Il montre ensuite que N(KG(n, k)) est (n − 2k − 1)-connexe `[de mémoire]` pour cette valeur.
4. Forme moderne (Matoušek et Ziegler, §§ 2–3) `[lu]`. Un coloriage à m couleurs donne une application ℤ₂-équivariante du complexe des boîtes B(G) vers S^{m−2}, d’où χ(G) ≥ ind B(G) + 2. Les bornes de Lovász, Sarkaria, Bárány et Dol’nikov–Kříž forment une hiérarchie presque linéaire (théorème 1, § 4).
5. Preuve de Greene (2002) `[de mémoire]`, appuyée sur la forme de Lyusternik et Schnirelmann (notes de cours relevées par une recherche `[résumé seulement]`). On place n points en position générale sur S^d, avec d = n − 2k + 1, et l’on suppose un coloriage à d couleurs. Pour chaque couleur i, A_i est l’ensemble des x dont l’hémisphère ouvert centré en x contient une partie de couleur i ; c’est un ouvert. On ajoute le fermé complémentaire. Un des ensembles contient une paire x, −x. Si c’est un A_i, on obtient deux parties disjointes de même couleur. Si c’est le complémentaire, les deux hémisphères contiennent chacun moins de k points, si bien qu’au moins d + 1 points tombent sur un grand cercle de dimension d − 1. La position générale l’interdit.

## Travaux antérieurs employés

Liste établie d’après la recension zbMATH de Lovász 1978 et la mémoire du rédacteur, à vérifier sur la bibliographie de l’article.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M. Kneser, *Aufgabe 360*, Jahresbericht der DMV 58 | 1955 | Pose la conjecture et la borne supérieure n − 2k + 2 `[de mémoire]` pour la référence. | à verser |
| K. Borsuk, *Drei Sätze über die n-dimensionale euklidische Sphäre* | 1933 | Théorème d’antipodes sur les recouvrements fermés de la sphère, cité par la recension. | à verser |
| L. Lyusternik et L. Schnirelmann, recouvrements de la sphère | 1930 | Forme du théorème employée par Greene `[de mémoire]`. | à verser |
| P. Erdős, C. Ko et R. Rado, *Intersection theorems for systems of finite sets* | 1961 | Taille maximale des familles qui se rencontrent ; montre l’échec du comptage. | à verser |
| D. Gale, polytopes cycliques et position des points sur la sphère | 1956 | Configuration de points employée par Bárány dans sa preuve courte de 1978 `[de mémoire]`. | à verser |

## Ce qui avait échoué avant

- Kneser (1955) donnait le coloriage à n − 2k + 2 couleurs et conjecturait l’optimalité (*Companion*, p. 569). La borne inférieure est restée ouverte vingt-trois ans. C’était un manque d’outil, pas une impossibilité.
- Les arguments de comptage, d’indépendance et de cliques sont démontrés insuffisants : ils ne dépassent pas n/k (point 2). Le nombre chromatique fractionnaire vaut n/k `[de mémoire]`. Toute méthode qui ne voit que cette relaxation ne peut donc pas conclure.
- Sur les tentatives combinatoires directes avant 1978, aucune source n’a été lue.

## Ce qui se transporte et ce qui ne se transporte pas

- **Se transporte.** L’outil a fondé la combinatoire topologique. Le *Companion* (p. 572) cite le partage de colliers d’Alon : des perles de plusieurs couleurs se partagent équitablement entre q voleurs avec au plus (q − 1)·t coupures, pour t couleurs, par une généralisation de Borsuk–Ulam. Les bornes s’étendent aux hypergraphes (Alon, Frankl et Lovász ; Dol’nikov ; Kříž) et au graphe de Schrijver (Ziegler, § 1).
- **Se transporte, en devenant combinatoire.** Matoušek (2000, publié en 2004) remplace Borsuk–Ulam par un cas combinatoire du lemme de Tucker. Ziegler (2002) en tire des preuves combinatoires pour toutes les généralisations, « guidées » par l’intuition topologique (§ 1).
- **Se transporte jusqu’à la complexité des preuves** `[résumé seulement]`, d’après les résumés arXiv. Les tautologies de Kneser–Lovász, pour k fixé, exigent des réfutations exponentielles en résolution et en Frege de profondeur bornée (Istrate et Crãciun, 2014). Elles ont des preuves de taille polynomiale en Frege étendu et quasi polynomiale en Frege, par une nouvelle preuve fondée sur le comptage, qui évite la topologie sauf pour un nombre fini de cas par k (Aisenberg et coauteurs, 2015). Elles ont même des preuves de taille polynomiale en Frege pour chaque k fixé (Istrate, Bonchiş et Crãciun, 2021). La version tronquée du lemme de Tucker reste ouverte en Frege.
- **Ne se transporte pas.** Aux graphes sans cycle de longueur quatre, ni aux graphes dont le nombre chromatique vient d’une cause locale (Matoušek et Ziegler, § 4).
- `[Inférence]` La transformation lève un obstacle précis : la borne cherchée est invisible pour toute relaxation fractionnaire ou de comptage, et seule une contrainte de cohérence globale entre les classes l’impose. L’invariant topologique code cette cohérence. Le transport en complexité des preuves montre qu’une preuve topologique peut se rendre courte dans un système propositionnel une fois remplacée par un argument combinatoire de type Tucker.

## Sources

- C. Thomassen, recension zbMATH [0418.05028](https://zbmath.org/?q=an:0418.05028) de L. Lovász, « Kneser’s conjecture, chromatic number, and homotopy », *J. Combin. Theory Ser. A* 25 (1978), 319–324, [article en archive ouverte](https://www.sciencedirect.com/science/article/pii/0097316578900225), DOI dans la bibliographie, `[lu]` (recension) ; article `[résumé seulement]`, en archive ouverte chez Elsevier.
- N. Alon et M. Krivelevich, « Extremal and probabilistic combinatorics », IV.19 dans *The Princeton Companion to Mathematics*, 2008, p. 569 (Erdős–Ko–Rado, conjecture de Kneser) et p. 572 (méthodes topologiques) `[lu]` (fichier de la bibliothèque, texte extrait).
- J. Matoušek et G. M. Ziegler, « Topological lower bounds for the chromatic number: A hierarchy », [arXiv math/0208072](https://arxiv.org/abs/math/0208072), version 3, §§ 1–4 et 7 `[lu]` (rendu HTML ar5iv, lu par extraction d’un agent).
- G. M. Ziegler, « Generalized Kneser coloring theorems with combinatorial proofs », *Invent. Math.* 147 (2002), 671–691, [arXiv math/0103146](https://arxiv.org/abs/math/0103146), résumé et § 1 `[lu]` (rendu HTML ar5iv).
- I. Bárány, « A short proof of Kneser’s conjecture », *J. Combin. Theory Ser. A* 25 (1978), 325–326 ; J. E. Greene, « A new short proof of Kneser’s conjecture », *Amer. Math. Monthly* 109 (2002), 918–920 ; J. Matoušek, « A combinatorial proof of Kneser’s conjecture », *Combinatorica* 24 (2004), 163–170 `[de mémoire]` pour le contenu (notices Crossref vérifiées).
- G. Istrate et A. Crãciun, « Proof complexity and the Kneser–Lovász theorem », [arXiv 1402.4338](https://arxiv.org/abs/1402.4338) ; J. Aisenberg, M. L. Bonet, S. Buss, A. Crãciun et G. Istrate, « Short proofs of the Kneser–Lovász coloring principle », ICALP 2015 et *Inform. and Comput.* 261 (2018), 296–310, [arXiv 1505.05531](https://arxiv.org/abs/1505.05531) ; G. Istrate, C. Bonchiş et A. Crãciun, « Kernelization, proof complexity and social choice », [arXiv 2104.13681](https://arxiv.org/abs/2104.13681) `[résumé seulement]`.
- N. Alon, « Splitting necklaces », *Adv. Math.* 63 (1987), 247–253 `[résumé seulement]` (par le *Companion*).

## Ce que le carnet savait déjà

- `memoire.py mots "Kneser"` : aucune correspondance. `mots "Borsuk"` : la [[3 - Veille OpenAI Math/openai-math-156|Famille 156]], qui porte sur un autre problème de Borsuk (couvrir un ensemble par des morceaux plus petits), et [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Prouver une absence]], qui range l’obstruction topologique parmi les techniques, avec Brouwer comme exemple. `mots "Lovász"` : quinze fiches, surtout pour le lemme local et les limites de graphes ; aucune sur la méthode topologique.
- `mots_sens.py "Comment minorer le nombre chromatique d'un graphe par un argument topologique sur les sphères ?"` : les familles 184, 314, 157, 318, 165 et 320 et la méthode polynomiale. Les en-têtes des familles 157 et 314 ont été lus : ni l’une ni l’autre n’emploie Borsuk–Ulam.
- `rg "Tucker|PPA|Lyusternik"` : quelques mentions dans des familles de veille, sans rapport avec le coloriage.
- `memoire/bibliographie.csv` contenait Carbery et Valdimarsson 2013 (Kakeya multilinéaire par Borsuk–Ulam) et Golovnev et Haviv 2022 (dimension orthogonale des graphes de Kneser), cités sans fiche.
- Bilan : le carnet ne connaissait ni la conjecture de Kneser ni la méthode topologique de minoration du nombre chromatique. Il ne connaissait pas non plus le transport de cette preuve en complexité des preuves. La fiche de fond [[1 - Fiches de fond/09-complexite-preuves|09]] donne le cadre où ce dernier résultat se lit.

## Liaisons

- éclaire : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]] (illustre par l'obstruction de Borsuk–Ulam, qui exclut un coloriage à peu de couleurs, la démarche de)
- compare : [[1 - Fiches de fond/09-complexite-preuves|Quelle borne sur les preuves suffirait à séparer P et NP ?]] (relie une preuve topologique, rendue combinatoire par le lemme de Tucker, aux tautologies courtes en Frege étendu et longues en résolution du cadre de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md`](../../../fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md)
