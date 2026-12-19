---
aliases:
  - "Famille 133 · Ce que Weisfeiler–Leman peut distinguer sur deux formules de six lampes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-133/README.md"
---

# Famille 133 · Ce que Weisfeiler–Leman peut distinguer sur deux formules de six lampes

Statut — Quatre prépublications d’OpenAI du 25 septembre 2026. Application finie recalculée sur le témoin du cycle 32.  
Relevé — 2026-11-28  
Mots-clés — Weisfeiler–Leman, graphes, signatures, compatibilité, parité, EXPTIME, cercle de lampes  
Concepts — decision, modele, borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 28)

## Questions et réponses

**Comment savoir si des choix pris dans plusieurs ensembles s’accordent tous à la fois ?** On associe à chaque choix ses étiquettes sur les recouvrements. Le premier manuscrit construit deux graphes dont les couleurs ont les mêmes effectifs exactement quand aucun choix simultané ne respecte tous les accords.

**Quelle information distingue le raffinement de Weisfeiler–Leman conjoint de sa variante séparée ?** La version conjointe garde ensemble les observations faites avec un même sommet de remplacement pour les différentes positions du tuple. Les comptages séparés perdent cette correspondance.

**Un test d’équivalence sur domaines déjà étiquetés localise-t-il un bloc SAT depuis les clauses brutes ?** Il reste à extraire les domaines et à établir ce qui distingue le bloc recherché. Une égalité ajoutée peut fusionner deux composantes privées tout en conservant les mots publics.

## En mots simples

Chaque groupe propose plusieurs choix. Deux groupes peuvent comparer leurs choix sur ce qu’ils ont en commun. Compter les accords de chaque paire ne dit pas si les mêmes choix conviennent partout. On construit deux graphes dont les effectifs de couleurs divergent en quelques tours dès qu’un tel accord existe.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Passer de domaines munis d’étiquettes à une paire de graphes simples dont on compare les couleurs (M1).
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Comparer les nombres d’homomorphismes issus de graphes à petits sacs pour prouver la préservation des couleurs. — ancrage : « La preuve compare des nombres d’homomorphismes depuis des graphes munis d’une décomposition en sacs d’au plus $t$ sommets. »
- **Hypothèse qui rend l’outil applicable** — Les applications des deux domaines d’une paire doivent aboutir au même ensemble d’étiquettes, dans le régime de dimension fixé par M1. — ancrage : « Chaque paire de domaines porte deux applications vers un même ensemble d’étiquettes. »
- **Forme d’obstacle levé** — Faire apparaître un choix compatible dès les premiers tours de comparaison. — ancrage : « Un choix compatible fait diverger les histogrammes en au plus deux tours conjoints ou un tour séparé. »
- **Ce que l’outil ne donne pas** — La construction suppose les domaines déjà extraits.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

**Verdict.** Le premier manuscrit donne une traduction exacte des deux formules du cycle 32 en un test sur des graphes. La traduction conserve les affectations possibles et leur accord sur les lampes communes. La signature par paires du laboratoire oublie cet accord et donne la même réponse sur les deux formules. Les trois autres manuscrits établissent le coût de questions précises sur des graphes. Étendre leurs bornes à SAT ou au détecteur d’anneaux du laboratoire demanderait une réduction supplémentaire. [Cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md) · [Cycle 38](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md)

## Les quatre résultats et leurs hypothèses

Le raffinement de Weisfeiler–Leman (WL) attribue une couleur à chaque liste ordonnée de $k$ sommets. Au départ, la couleur enregistre les égalités et les arêtes entre les positions. À chaque tour, la version **conjointe** conserve ensemble les $k$ observations obtenues en essayant le même sommet de remplacement à chaque position. La version **séparée** compte les observations position par position. Deux graphes sont équivalents, ce qu’on écrit $G\equiv_k H$, si chaque couleur a le même effectif dans les deux graphes à chaque tour, avec des noms de couleurs communs. Un graphe à $n$ sommets a $n^k$ listes à considérer. [M1, p. 1][m1] · [M3, p. 1–2][m3]

| Manuscrit et question | Résultat du manuscrit |
| --- | --- |
| **M1. Comment coder un choix simultané ?** | Pour chaque $k\ge4$ fixé, on fournit $t=k+1$ domaines finis en version conjointe, ou $t=k$ en version séparée. Chaque paire de domaines porte deux applications vers un même ensemble d’étiquettes. Il faut choisir un élément dans chaque domaine de façon que ses étiquettes concordent avec celles de tous les autres choix. M1 construit deux graphes simples non colorés de même ordre $X_0,X_\star$. Ils sont équivalents **exactement en l’absence** de choix compatible. Un choix compatible fait diverger les histogrammes en au plus deux tours conjoints ou un tour séparé. La preuve compare des nombres d’homomorphismes depuis des graphes munis d’une décomposition en sacs d’au plus $t$ sommets. Sous l’hypothèse d’un taux exponentiel positif pour 3-SAT (ETH), M1 exclut aussi un temps $O(n^{ck})$ pour un certain $c>0$ et tout $k$ fixé assez grand, sur machine de Turing déterministe multibande avec matrices d’adjacence explicites, jusque pour ces histogrammes précoces. [M1, p. 2, théorème 1.2 et p. 4, théorème 1.3 et discussion][m1] |
| **M2. Une dimension suffit-elle à identifier un graphe ?** | L’entrée contient un seul graphe simple, non orienté, non coloré et non vide $G$, sous forme de matrice d’adjacence, et un entier positif $k$ écrit en binaire. Décider si **tout** graphe $H$ tel que $G\equiv_k H$ est isomorphe à $G$ est EXPTIME-complet par réductions polynomiales déterministes à une instance. La dimension 1 utilise le raffinement ordinaire par voisins, les dimensions supérieures la version conjointe. La preuve reconstruit tous les graphes qui pourraient être équivalents. Le corollaire 7.3 conserve la complétude pour $k$ écrit en unaire. [M2, p. 2, théorème 1.1, et p. 24, corollaire 7.3][m2] |
| **M3. Combien de temps faut-il pour comparer une paire, à dimension fixée ?** | Il existe des constantes absolues $c>0$ et $k_0$ telles que, pour chaque $k\ge k_0$ fixé et chaque décideur déterministe correct $A$, le pire temps sur deux graphes à $n$ sommets chacun satisfait $T_A(n)\ge n^{ck}$ pour **tout** $n\ge n_0(A,k)$. Cette borne inconditionnelle vaut pour les deux conventions, même sur des graphes simples, connexes, non colorés, de diamètre au plus deux. Les entrées sont des matrices explicites. Le modèle est une machine de Turing multibande ou une RAM séquentielle à mots et adresses logarithmiques, avec un nombre borné d’accès par instruction et des instructions fixes calculables en temps polynomial dans la longueur du mot. À chaque dimension fixée, le calcul direct reste polynomial en $n$. [M3, p. 1–2, théorème 1.1][m3] |
| **M4. Que change une dimension fournie en entrée ?** | Étant donnés **deux** graphes simples, non orientés, non colorés par matrices explicites et $k\ge2$ en binaire, décider $G\equiv_k H$ en version conjointe est EXPTIME-complet. La même classification vaut pour deux graphes connexes de même ordre positif et de degré maximal au plus trois. Les réductions sont polynomiales, déterministes et à une instance. Leur construction tient compte de la croissance de $k$. Le résultat subsiste en unaire. [M4, p. 2, théorème 1.1 et p. 38, corollaire 8.3][m4] |

## Ce que les graphes du cycle 32 conservent

**Fait du laboratoire.** Dans les deux formules U et S, six lampes forment un cercle. Chaque fenêtre de trois lampes consécutives doit contenir les deux valeurs. Parmi les 64 mots possibles, 20 satisfont cette condition. Huit clauses supplémentaires éliminent certains de ces mots. Pour chaque clause $i$, appelons $E_i$ l’ensemble des mots qu’elle élimine. Les huit tailles et les 28 intersections par paires sont identiques dans U et S. Pourtant $|E_6\cap E_7\cap E_8|$ vaut respectivement 1 et 0, et le nombre de solutions vaut 0 et 1. Le mot qui satisfait S est `001001`, lu de la lampe 1 à la lampe 6. [Expérience du cycle 32](../../../laboratoire/07_EXPERIMENTS/CYC-0032/mesures.json) · [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Explication du triangle]]

**Inférence sur la signature.** Le graphe pondéré des huit clauses, où chaque arête porte le nombre de mots qu’elles éliminent ensemble et chaque sommet la taille de son ensemble, est identique pour U et S, numéro par numéro. Tout encodage déterministe de ce seul tableau fournit donc deux entrées identiques à WL, à toute dimension. Si l’on construit plutôt un graphe biparti avec les 20 mots et les huit clauses, et une arête pour chaque clause enfreinte par un mot, la situation change. L’énumération donne zéro sommet isolé pour U et un pour S. Le premier tour du raffinement ordinaire par voisins les distingue déjà. Cette représentation demande de disposer de la liste des mots légaux. [Données des deux formules](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

**Application de M1.** On peut aussi partir des contraintes elles-mêmes. Prenons, dans cet ordre, les cinq groupes de lampes $1235,1246,1346,1456,2345$, où $1235$ désigne les lampes 1, 2, 3 et 5. Affectons chacune des six fenêtres et chacune des huit clauses au **premier** groupe contenant ses trois lampes. Le domaine d’un groupe contient les mots de quatre bits qui satisfont ses contraintes. Entre deux groupes, l’étiquette est la restriction aux lampes communes, dans l’ordre des indices. Des choix qui s’accordent partout se recollent en un seul mot de six bits, et chaque solution globale se restreint à un tel choix. [M1, p. 2, définition 1.1][m1] · [Clauses originales](../../../laboratoire/07_EXPERIMENTS/CYC-0032/mesures.json)

| Calcul pour $t=5$, soit $k=4$ conjoint | U | S |
| --- | ---: | ---: |
| Tailles des cinq domaines énumérés | 6, 10, 14, 9, 8 | 7, 10, 12, 9, 8 |
| Combinaisons essayées | 60 480 | 60 480 |
| Choix compatibles trouvés | 0 | 1 (`001001`) |
| Conclusion **déduite de M1** pour la paire propre à chaque formule | Équivalence à tous les tours | Différence au plus tard au tour 2 |

La taille de la construction éclaire sa portée pratique. Pour ces cinq groupes, chaque affectation locale engendre $2^{21}$ sommets dans chacun des deux graphes. En prenant comme étiquettes tous les mots sur chaque intersection, les dix ensembles d’étiquettes totalisent 56 éléments. Chacun intervient pour trois groupes tiers et donne quatre sommets à chaque fois. Chaque graphe de la paire U aurait donc $47\times2^{21}+672=98\,566\,816$ sommets, et chaque graphe de la paire S en aurait $46\times2^{21}+672=96\,469\,664$. La comparaison porte **à l’intérieur** de chaque paire. Ces ordres ont été calculés par la formule du manuscrit. Les matrices et leurs histogrammes n’ont pas été matérialisés. [M1, p. 5, équation (2.1), p. 7–8, définition 3.1][m1]

## Limite du transfert et vérifications

**Détection de structure.** Le cycle 38 reçoit des clauses brutes et des ports publics. Il cherche les composantes connexes des variables privées, puis vérifie quels ports touchent leurs binaires et ternaires. Une égalité reliant l’intérieur de l’anneau à un état extérieur peut fusionner deux composantes tout en conservant les mots publics. M1 part de domaines et d’étiquettes déjà connus. Pour l’utiliser en découverte, il resterait à extraire ces domaines depuis les clauses et à montrer que le test d’équivalence désigne le bloc recherché. Aucun des quatre manuscrits ne fournit cette étape. De même, une borne pour décider l’équivalence sur les graphes de M3 ou M4 ne donne pas de borne pour décider SAT dans les formules qui ont servi à illustrer M1. [Rapport du cycle 38](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md) · [M1, p. 2][m1] · [M3, p. 1–2][m3] · [M4, p. 2][m4]

**Contrôles effectués.** Les quatre PDF comptent respectivement 16, 25, 27 et 39 pages. Les énoncés, conventions et conditions ont été relus dans le texte paginé. Les pages PDF 2, 4 et 8 de M1, 2 de M2, 1–2 de M3 et 2 de M4 ont aussi été contrôlées sur rendu à 200 ppp. Un calcul Python a comparé l’énumération directe des 64 mots aux deux jointures de cinq domaines, recompté les intersections, les sommets isolés et les ordres des graphes de M1. La contre-lecture des quantificateurs et du sens de la réduction a été faite par le même lecteur. L’index de formalisation de la révision citée ne répertorie aucun des quatre titres. Aucune compilation Lean ni aucun audit indépendant des démonstrations n’a été réalisé pour cette fiche. [Index de formalisation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

[m1]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Parity-lifts-and-bounded-treewidth-witnesses-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf
[m2]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/paper.pdf
[m3]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf
[m4]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/paper.pdf

## Travaux antérieurs employés

Liste établie d’après les bibliographies des quatre manuscrits et les passages où les auteurs emploient ces travaux. [M1, p. 15–16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Parity-lifts-and-bounded-treewidth-witnesses-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf#page=15) · [M2, p. 24–25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/paper.pdf#page=24) · [M3, p. 26–27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf#page=26) · [M4, p. 38–39](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/paper.pdf#page=38).

La [liste complète des 20 travaux](../../../laboratoire/02_LITERATURE/openai-math-133-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| David E. Roberson, *Oddomorphisms and homomorphism indistinguishability over graphs of bounded degree* | 2026 | M1, p. 3 et 8. Le comptage des relèvements reprend les graphes de parité et le certificat dual, adaptés à des types de sommets. | [[2 - Constatations du laboratoire/2026-11-29-les-grilles-de-parites-et-la-forme-logique\|Grilles de parités]] |
| Holger Dell, Martin Grohe et Gaurav Rattan, *Lovász Meets Weisfeiler and Leman* | 2018 | M1, p. 3 et 5. Les comptes d’homomorphismes enracinés relient les petits sacs à l’équivalence des couleurs. | à verser |
| Daniel Neuen et Tim Seppelt, *Distinguishing graphs by counting homomorphisms from sparse graphs* | 2026 | M1, p. 3 et 9. L’orientation vers le côté impair d’un séparateur sert à trouver un sac contenant les représentants. | à verser |
| Russell Impagliazzo, Ramamohan Paturi et Francis Zane, *Which problems have strongly exponential complexity?* | 2001 | M1, p. 12–14. Le lemme de raréfaction permet de grouper les clauses en domaines de taille contrôlée. | [[1 - Fiches de fond/68-sparsification-partition-et-recouvrement\|Sparsification des clauses]] |
| OpenAI, *Variable-dimension Weisfeiler–Leman equivalence on general and subcubic graphs* | 2026 | M2, p. 19–20. La proposition 3.2 de M4 compile le calcul en circuit à adresses produits. M2 l’applique avec davantage de remplissage. | [Famille 133, manuscrits](#les-quatre-résultats-et-leurs-hypothèses) |
| F. C. Hennie et R. E. Stearns, *Two-tape simulation of multitape Turing machines* | 1966 | M3, p. 19. La diagonalisation utilise des descriptions complétées pour obtenir un langage difficile à chaque longueur assez grande. | à verser |
| OpenAI, *Unconditional time lower bounds for Weisfeiler–Leman equivalence* | 2026 | M4, p. 3, 8 et 14. Adresses produits, comparaisons scalaires et potentiels sur les coins sont repris et prouvés pour une dimension croissante. | [Famille 133, manuscrits](#les-quatre-résultats-et-leurs-hypothèses) |

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Le trio qui distingue deux cercles de six lampes]] (applique le test de compatibilité aux deux formules dont les signatures par paires coïncident dans)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-133/README.md`](../../../fiches/openai-math-133/README.md)
