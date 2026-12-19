# Route 3-SAT · Dossier P · Lecture des quatre sources en PDF seulement

Statut — Contrôle d’antériorité complémentaire du cycle CYC-0089, fait par le lead de la route le 7 décembre 2026 au soir, après l’accord de l’auteur du carnet (« Oui, télécharge »). Recherche de termes sur le texte entier des quatre documents, puis lecture des passages trouvés. Les formules sont abîmées par l’extraction : les énoncés sont rendus en mots, pas recopiés. Aucun relecteur distinct ; rien ici n’a le statut d’un résultat de cycle.  
Relevé — 2026-12-07

## Questions et réponses

**L’un des quatre documents contient-il déjà la borne inférieure du cycle 89, ou le plancher du schéma ?** Non. Les deux exposés (O’Donnell 2026, Kintali 2026) réécrivent la preuve du manuscrit. Ils majorent le nombre de mesures ; la seule minoration est celle d’O’Donnell, pour le degré quand il n’y a aucune correction. Majdoddin 2026 traite l’algorithme d’Anthropic, pas les mesures de la voie par interpolation. Bar-Yossef 2011 donne le principe général employé par le cycle, pas son application.

**Qu’est-ce qui était déjà publié, parmi ce que le cycle emploie ?** Trois choses. La borne par le plus grand sous-graphe induit acyclique, valable même pour des codes non linéaires, mais énoncée pour des entrées binaires (Bar-Yossef 2011, théorème 3). Une somme directe quand aucun arc ne va d’un bloc vers un bloc postérieur (même article, théorème 8), qui porte sur le coût en information et non sur la longueur ni sur un rang : le « bloc triangulaire par blocs » de l’explorateur B en est l’analogue linéaire, pas le même énoncé. Et la formule « rang de la correction = nombre de motifs de signes où le polynôme n’égale pas la parité » (O’Donnell 2026, équation 5.4) : c’est la formule spectrale de la proposition 10 du cycle.

**La réserve de nouveauté est-elle levée ?** Pour ces quatre sources, oui. Elle reste celle de tout contrôle par recherche : aucun travail trouvé n’encadre ce rang, ce qui ne prouve pas qu’aucun n’existe.

## Ce qui a été téléchargé

Dossier `bibliotheque/12-comptage-sat-et-codage-d-index/` (hors git), un sous-dossier par fichier. Texte extrait par `gs -dSAFER -sDEVICE=txtwrite` dans `bibliotheque/.extraits/route-3sat/`.

| Travail | Source | Taille | Pages | Début du SHA-256 |
|---|---|---|---|---|
| O’Donnell 2026, « Some exposition of “The Exponential Time Hypothesis Is False” », 30 octobre 2026 | cs.cmu.edu/~odonnell/some_eth_false_exposition.pdf | 322 482 octets | 20 | e11758401b2b1407 |
| Kintali 2026, « A simplified proof of ETH is false », 26 octobre 2026 | shivakintali.github.io/papers/ETH.pdf | 469 429 octets | 22 | 481325aa6e96e274 |
| Majdoddin 2026, « Lowered crossover points of Anthropic’s subexponential 3-SAT algorithm », arXiv:2610.41622v1 | arxiv.org/pdf/2610.41622v1 | 869 421 octets | 56 | 48b490c8412fe8b8 |
| Bar-Yossef 2011, « Index Coding With Side Information », IEEE Transactions on Information Theory 57 (3), p. 1479 et suivantes | page de Y. Birk au Technion, birk.net.technion.ac.il | 395 809 octets | 16 | 15333f56d20e452a |

## Méthode

Sur le texte entier de chaque document, recherche sans tenir compte de la casse des termes : minrank, index coding, lower bound, acyclic, triangular, optimal, open problem, cannot, tight, barrier, limit, Smolensky, standard deviation, binomial, necessary, improve, best possible, rank, measurement, interpolation, schedule, Hamming. Lecture ensuite de chaque passage rendu, avec son contexte. L’extraction colle certains mots et perd les symboles : un terme coupé par une formule peut avoir échappé à la recherche.

## Ce que chaque document contient

**O’Donnell 2026.** L’exposé reformule le comptage comme le permanent d’une matrice creuse, et la déformation comme une famille A(t) = « blocs diagonaux » + « correction de petit rang ».

- Il construit un polynôme de degré d’ordre √(ℓ log ℓ) qui coïncide avec la parité sur presque tous les motifs de signes, par interpolation sur des entiers consécutifs autour de ℓ/2, avec la même queue binomiale que le manuscrit (section 5.3, théorème 5.1).
- Il écrit que le rang de la différence, après changement de base, est le nombre de motifs où les deux fonctions diffèrent (équation 5.4).
- Il remarque que sans correction de rang, le degré doit être au moins ℓ : un coefficient vaut 1 en zéro et 0 en chacun des ℓ points (section 5, avant le théorème 5.1).
- Il ne donne aucune minoration du rang de la correction pour un degré donné, ne parle ni de minrang ni de codage d’index, et ne dit rien de l’optimalité de l’exposant.

**Kintali 2026.** Preuve complète, à paramètres constants, d’un théorème de décision : pour tout ε fixé, un algorithme déterministe décide 3-SAT en 2^{εn} à un facteur polynomial près, avec un algorithme par valeur de ε. Le comptage exact n’y est démontré que pour les formules à occurrences bornées. La construction reprend les notations du manuscrit : étiquettes ([r]×[r])^Q, échanges Π_t, V et W, matrice V f(W), mesures (sections 3.1 à 3.3). L’exposé donne un exemple entièrement calculé à quatre variables. Aucune borne inférieure, aucune limite, aucune question ouverte sur le nombre de mesures.

**Majdoddin 2026, sections 4.3 à 5.** Les limites prouvées portent sur une classe de contractions (« rewrite-and-merge ») qui contient la récursion d’Anthropic. L’algorithme d’OpenAI apparaît en plusieurs endroits (introduction, tableau des courbes, sections 3.8 et 3.9, remarque 4.3), toujours pour ses seuils ou pour dire que son annexe de contraction est hors de la classe : la route principale reste une recherche exhaustive sous 2^{1,09·10^{10}} variables, et la route de l’annexe a son propre seuil. La section 4.8 et les sept problèmes ouverts de la section 5 ne mentionnent ni les mesures, ni le rang de I − M, ni l’interpolation. La « porte ouverte » est une identité dont les configurations touchent trois groupes ou plus d’une fusion ; l’auteur écrit qu’aucune construction ne donne d’indice d’une décroissance polynomiale et qu’aucune barrière n’est connue pour le modèle entier. Le dossier T avait rendu ces deux points d’après la moitié du texte ; la fin les confirme.

**Bar-Yossef 2011.**

- Théorème 1 : pour tout graphe d’information latérale orienté, il existe un code d’index linéaire de longueur égale au minrang sur le corps à deux éléments, et cette longueur est optimale parmi les codes linéaires.
- Théorème 3 : la longueur de tout code d’index, même aléatoire à erreur δ, est au moins MAIS(G)·(1 − H₂(δ)), où MAIS(G) est la taille du plus grand sous-graphe induit acyclique et H₂ l’entropie binaire.
- Théorème 8 : somme directe pour le coût en information, quand les sommets se partagent en blocs sans arc d’un bloc vers un bloc postérieur. Les auteurs disent que la somme directe pour la longueur leur échappe.
- L’article travaille sur le corps à deux éléments et sur des graphes sans boucle. Le cycle emploie la version « bloc triangulaire » sur un corps quelconque, redémontrée en deux lignes dans sa démonstration.

## Conséquences pour le cycle 89

- **C-504, C-505, C-506** : aucune antériorité trouvée dans ces quatre sources. La réserve « quatre sources en PDF non lues » est levée.
- **Lemme 2 et bloc triangulaire par blocs** : le principe du sous-graphe acyclique est publié (Bar-Yossef 2011, théorème 3, entrées binaires). La version linéaire sur un corps quelconque, celle que le cycle emploie, n’est pas énoncée par l’article ; le cycle la redémontre. Le théorème 8 est un principe analogue en version informationnelle, pas le bloc triangulaire par blocs lui-même.
- **Proposition 10 (i), formule spectrale** : déjà écrite par O’Donnell 2026 pour r = 2 en substance. Ce n’est pas un apport du cycle.
- **Remarque, à l’état d’inférence du lead** : le théorème 3 de Bar-Yossef 2011 vaut pour des codes non linéaires. Si l’exigence du schéma se lit comme un problème de codage d’index, la borne par ensemble acyclique vaudrait donc aussi pour des mesures non linéaires. Non vérifié ; à poser à un bibliothécaire avant tout cycle qui chercherait à sortir du modèle par des mesures non linéaires.

## Corrections

- **7 décembre 2026 au soir, après lecture complète par quatre lecteurs distincts** (agents Claude Opus, pages lues sur l’image), qui ont écrit les fiches [codage d’index par le minrang](../../../fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md), [ETH vue comme un permanent creux](../../../fiches/2026-12-07-resolution-eth-vue-comme-un-permanent-creux.md), [preuve simplifiée par remplacement spectral](../../../fiches/2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral.md) et [seuils et limites de la contraction](../../../fiches/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat.md). Six phrases de ce dossier ont été corrigées dans le texte ci-dessus : la portée du théorème 8 de Bar-Yossef 2011 (coût en information, pas longueur ni rang) ; la forme exacte de son théorème 3 ; le fait qu’O’Donnell 2026 donne une minoration du degré sans correction (section 5.1) et que sa formule générale est (5.4), appliquée à la correction en (5.8) ; la nature de l’exposé de Kintali 2026 (preuve complète d’un théorème de décision) ; les endroits où Majdoddin 2026 parle d’OpenAI. Le verdict d’antériorité est inchangé : aucun des quatre documents ne contient la borne inférieure ni le plancher du cycle 89.
- **Corrections au dossier T**, rendu d’après un résumé des sections 1 à 3 de Majdoddin 2026 (dossier non modifié) : le N^{23/6} à quatre nœuds suppose ω = 2 ; sur la courbe relue par des pairs, aucune construction ne passe sous N⁴. La borne (log₂ K)⁻³ ne vaut que pour deux fusions équilibrées homogènes ; le chiffre « environ 2^6000 » vient du théorème des grilles, en 1/log₂ K. L’article cite le 9/4 d’OpenAI seulement comme majorant de ω : la déduction « ω/3 = 3/4 » du dossier T n’y figure pas.
- **Remarque sur des mesures non linéaires** : elle reste non vérifiée. Le théorème 3 de Bar-Yossef 2011 porte sur des entrées binaires, un bit par récepteur ; son transport aux mesures entières du cycle demanderait une version sur grand alphabet, absente de l’article.

## Non vérifié

- Ce dossier repose sur une recherche de termes ; les quatre fiches citées en « Corrections » reposent sur une lecture complète sur l’image et font foi en cas d’écart.
- Dans Majdoddin 2026, dix pages n’ont été lues qu’en texte extrait (2, 6, 10, 12, 22, 51, 52, 54 à 56).
- Marton 1996, Harper 1966, Smolensky 1987, Plotkin 1960 et Haemers 1978 restent cités sans être relus.
