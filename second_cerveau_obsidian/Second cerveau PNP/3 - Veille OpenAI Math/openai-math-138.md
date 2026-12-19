---
aliases:
  - "Famille 138 · Somme de sous-ensemble et coût d’une traduction de 3-SAT"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-138/README.md"
---

# Famille 138 · Somme de sous-ensemble et coût d’une traduction de 3-SAT

Statut — Lecture ciblée de deux prépublications, transfert de décision explicité  
Relevé — 2026-11-28  
Mots-clés — Subset Sum, 3-SAT, réduction, exposant, mémoire, algorithme probabiliste  
Concepts — decision, borne, modele, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 28)

## Questions et réponses

**Comment décider si certains entiers ont exactement la somme voulue sans garder toutes les sommes partielles ?** Avec une longueur binaire polynomiale, le deuxième manuscrit comprime les sommes répétées et régénère une partie des listes à la demande. Le premier obtient un meilleur exposant en temps par un autre calcul, qui corrige les sommes égales à la cible seulement modulo un nombre premier.

**Quel paramètre doit entrer dans l’exposant après une réduction de 3-SAT à Subset Sum ?** L’algorithme reçoit le nombre N d’entiers de l’instance traduite et leur longueur en bits. Le témoin à dix lampes et 21 clauses produit N=62 et une cible de 100 bits.

**La réduction du cercle à Subset Sum a-t-elle été éprouvée sur les solutions ou sur les temps du solveur ?** L’énumération des 1 024 affectations en trouve 101 qui atteignent la cible avec les appoints. Ce calcul vérifie la traduction et ses paramètres.

## En mots simples

Plusieurs choix d’entiers peuvent donner la même somme. Garder la liste de tous les choix occupe alors beaucoup de place. On peut conserver les sommes qui se répètent sous une forme plus courte et recalculer une liste par morceaux si elle déborde. Une autre façon de gagner du temps consiste à compter modulo un nombre premier puis à retirer les correspondances qui ne donnent pas la somme exacte.

## Ce qui a débloqué

- **Familles** — probabilités, décomposition
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Isoler et corriger les coïncidences modulaires pour gagner du temps (M1), ou régénérer les listes pour économiser la mémoire (M2).
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Comprimer les sommes répétées et régénérer les listes trop volumineuses dans M2. — ancrage : « L’algorithme comprime les sommes partielles répétées et peut régénérer par morceaux les listes qui dépassent sa capacité. »
- **Hypothèse qui rend l’outil applicable** — La longueur binaire maximale doit être polynomiale en nombre d’entiers pour les exposants annoncés. — ancrage : « Pour tout entier $c>0$ fixé, dès que $N$ est assez grand et que $b\le N^c$, chaque exécution utilise au plus $C_c 2^{0{,}49N}$ opérations sur mots, y compris si la décision est erronée (« on every outcome of the random choices »). »
- **Forme d’obstacle levé** — Réduire la mémoire en gardant un temps d’exposant un demi à un facteur polynomial près. — ancrage : « Sous la même condition de longueur, un autre programme uniforme utilise simultanément au plus $A_c N^{k_c}2^{N/2}$ opérations et $A_c(N+b+2)^{15}2^{0{,}199N}$ mots modifiables sur chaque exécution. »
- **Ce que l’outil ne donne pas** — Le gain de temps de M1 et le plafond de mémoire de M2 portent sur deux programmes distincts.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** Les deux résultats donnent des bornes pour décider si une formule est satisfaisable après traduction en somme de sous-ensemble. Sur le cercle du cycle 29, le nombre d’entiers créés explique pourquoi aucun gain sur le solveur local n’est établi. La question P contre NP reste ouverte.

## Ce que démontrent les manuscrits

Le problème *Subset Sum* demande si, parmi $N\ge 2$ entiers positifs, certains ont pour somme exacte une cible entière $T\ge 0$. On choisit des **indices**. Deux valeurs égales peuvent donc être choisies séparément, et le choix vide atteint zéro. Dans les deux textes, $b$ est la plus grande longueur en bits d’un entier de la liste ou de la cible. Le calcul se fait sur une RAM à mots de $O(N+b)$ bits, avec accès à l’entrée en lecture seule. [M1 et M2, p. 1–2, §1.1]

**M1 améliore le temps.** Un même programme probabiliste termine sur chaque exécution et donne la bonne décision avec probabilité au moins $2/3$ pour chaque entrée fixée. Pour tout entier $c>0$ fixé, dès que $N$ est assez grand et que $b\le N^c$, chaque exécution utilise au plus $C_c 2^{0{,}49N}$ opérations sur mots, y compris si la décision est erronée (« on every outcome of the random choices »). Le programme ne reçoit pas $c$. La borne intermédiaire en $2^{0{,}489995N}$ laisse la marge nécessaire pour absorber le facteur polynomial. La preuve isole une solution éventuelle, estime une somme de phases modulo un nombre premier, puis soustrait les contributions des sous-ensembles qui atteignent la cible uniquement modulo ce premier. Le théorème n’impose pas de plafond de mémoire distinct. [M1, p. 2, théorème 1.1, p. 3, identité (1.2), p. 26–27, §6.3] [Manuscrit M1, 4 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/subset-sum.pdf)

**M2 réduit la mémoire.** Sous la même condition de longueur, un autre programme uniforme utilise simultanément au plus $A_c N^{k_c}2^{N/2}$ opérations et $A_c(N+b+2)^{15}2^{0{,}199N}$ mots modifiables sur chaque exécution. Pour tout $\rho>0{,}199$ fixé, cette dernière borne implique $O_{c,\rho}(2^{\rho N})$ mots, en particulier $O_c(2^{N/5})$. À $\rho=0{,}199$, le facteur polynomial demeure. Le programme rejette toute instance négative (« never answers YES incorrectly ») et accepte chaque instance positive avec probabilité au moins $2/3$. L’algorithme comprime les sommes partielles répétées et peut régénérer par morceaux les listes qui dépassent sa capacité. La garantie d’espace accompagne ici le temps d’exposant $1/2$. [M2, p. 2, théorème 1.1 et corollaire 1.2, p. 3–4, §1.3] [Manuscrit M2, 26 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/paper.pdf)

## Ce qu’établit le laboratoire

Le cycle 29 étudie un cercle de $v\ge 5$ lampes. Ses $2v$ clauses de base imposent à chaque trio consécutif de contenir les deux valeurs. Avec $t$ clauses supplémentaires, la reconnaissance et la décision coûtent ensemble au plus $2^t$ fois un polynôme en la longueur encodée de la formule. Lorsque $t$ est libre, une réduction depuis 3-SAT établit la NP-complétude de la décision, même si l’ordre du cercle est fourni. [Rapport CYC-0029](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0029.md) · [Démonstration locale](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0029.md)

## Traduire la décision et recalculer l’exposant

**Inférence.** Prenons une formule à $v$ variables et $m$ clauses d’au plus trois littéraux. Écrivons des entiers en base dix, avec une colonne par variable et une par clause. Pour chaque variable, deux entiers représentent ses deux valeurs possibles. Chacun porte un 1 dans la colonne de cette variable et compte, dans chaque colonne de clause, les occurrences rendues vraies par ce choix. La cible porte un 1 dans chaque colonne de variable, ce qui impose un seul choix. Dans chaque colonne de clause, la cible vaut 4. Deux entiers d’appoint propres à cette colonne permettent d’ajouter 1, 2 ou 3, ou de ne rien ajouter. Une clause comptant un, deux ou trois littéraux vrais se complète donc d’une unique façon. Une clause comptant zéro demanderait un appoint de 4. Même en prenant tous les entiers, aucune colonne n’atteint 10.

L’existence d’une affectation satisfaisante équivaut ainsi à l’existence d’un sous-ensemble de somme $T$. Cet encodage produit **$N=2v+2m$ entiers**. Tous ces entiers et la cible tiennent chacun sur $O(v+m)$ bits. M1 donne donc un temps probabiliste $O(2^{0{,}98(v+m)})$ après traduction, auquel s’ajoute la préparation polynomiale. Pour le cercle, $m=2v+t$ et l’exposant devient $2{,}94v+0{,}98t$. À $t$ fixé, le solveur local a déjà une borne polynomiale. La bijection des témoins préserve aussi leur nombre, mais les deux programmes publiés renvoient une décision.

**Contrôle fini.** Le témoin du laboratoire compte 10 lampes, 21 clauses et une seule clause supplémentaire. Le codage ci-dessus produit 62 entiers et une cible de 100 bits. Sur les 1 024 affectations énumérées, 101 atteignent exactement la cible une fois les appoints choisis et 923 ne peuvent l’atteindre. Le coefficient de l’exposant de M1 donne ici $0{,}49\times 62=30{,}38$. Cette substitution sert à vérifier le paramètre, elle ne mesure aucun temps d’exécution. [Témoin à dix lampes](../../../laboratoire/07_EXPERIMENTS/CYC-0029/temoin-10.cnf)

**Portée du contrôle.** Les extractions paginées couvrent les 33 pages de M1 et les 36 pages de M2. J’ai relu les théorèmes centraux à la page 2 de chaque PDF sur des rendus à 205 ppp, et vérifié leurs quantificateurs et leurs exposants dans les conclusions des preuves [M1, p. 26–27, §6.3] [M2, p. 34–35, §7.4]. Le calcul sur le cercle vérifie la traduction seule. Les algorithmes des manuscrits n’ont pas été exécutés ici et le certificat numérique de l’annexe A de M1 n’a pas été reproduit. L’index de formalisation fourni ne présente aucune entrée pour ces deux titres. Cette contre-lecture par un seul lecteur laisse les preuves sans audit indépendant dans cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où les auteurs emploient ces travaux. [M1, p. 32–33](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/subset-sum.pdf#page=32) · [M2, p. 35–36](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/paper.pdf#page=35).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Ellis Horowitz et Sartaj Sahni, *Computing Partitions with Applications to the Knapsack Problem* | 1974 | M1, p. 6. La recherche de sommes complémentaires sur deux moitiés sert de premier essai plafonné. | à verser |
| Ketan Mulmuley, Umesh V. Vazirani et Vijay V. Vazirani, *Matching is as easy as matrix inversion* | 1987 | M1, p. 3–4. Des poids aléatoires isolent une solution pour l’une des nouvelles cibles. | à verser |
| Tobias Christiani, *A framework for similarity search with space-time tradeoffs using locality-sensitive filtering* | 2017 | M1, p. 3 et 11. Le filtrage asymétrique organise les probabilités d’acceptation séparées et conjointes des deux côtés. | à verser |
| Richard M. Karp, Michael Luby et Neal Madras, *Monte-Carlo approximation algorithms for enumeration problems* | 1989 | M1, p. 4 et 15. Pondérer par l’inverse du nombre de représentations corrige la couverture multiple dans l’estimation de la somme complexe. | à verser |
| J. Barkley Rosser et Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers* | 1962 | M1, p. 7. Le nombre de premiers disponibles borne la probabilité qu’un premier tiré divise une différence non nulle. | à verser |
| Lloyd N. Trefethen et J. A. C. Weideman, *The exponentially convergent trapezoidal rule* | 2014 | M1, p. 30. L’erreur de quadrature pour une fonction périodique analytique certifie les estimations numériques de l’annexe. | à verser |
| Nick Howgrave-Graham et Antoine Joux, *New Generic Algorithms for Hard Knapsacks* | 2010 | M1, p. 17, et M2, p. 2 et 12. Donner plusieurs représentations à un témoin permet de filtrer par congruences sans perdre toutes les copies. | à verser |
| Per Austrin, Petteri Kaski, Mikko Koivisto et Jesper Nederlof, *Dense Subset Sum May Be the Hardest* | 2016 | M1, p. 6 et 17, et M2, p. 27. Le nombre de sommes distinctes guide les cas à traiter et donne une borne de couverture des résidus. | à verser |
| Jesper Nederlof et Karol Węgrzycki, *Improving Schroeppel and Shamir’s Algorithm for Subset Sum via Orthogonal Vectors* | 2021 | M1, p. 6 et 17, et M2, p. 7, 12, 20 et 27. Les représentations à plusieurs niveaux, les ensembles séparateurs et le passage aux modules produits soutiennent le filtrage. | à verser |
| Richard Schroeppel et Adi Shamir, *A T = O(2ⁿ⁄²), S = O(2ⁿ⁄⁴) Algorithm for Certain NP-Complete Problems* | 1981 | M2, p. 7 et 9. À partir de quatre listes, l’algorithme engendre les sommes par paires dans l’ordre sans conserver tout le flux. | à verser |
| Itai Dinur, Orr Dunkelman, Nathan Keller et Adi Shamir, *Efficient Dissection of Composite Problems, with Applications to Cryptanalysis, Knapsacks, and Combinatorial Search Problems* | 2012 | M2, p. 9. La dissection fournit le principe de régénération par résidu et d’arrêt lorsqu’une liste dépasse le plafond. | à verser |
| Per Austrin, Petteri Kaski, Mikko Koivisto et Jussi Määttä, *Space–Time Tradeoffs for Subset Sum: An Improved Worst Case Algorithm* | 2013 | M2, p. 2 et 9. La dissection par réductions modulaires aléatoires est adaptée au pire cas. | à verser |
| Fedor V. Fomin, Daniel Lokshtanov, Fahad Panolan et Saket Saurabh, *Efficient Computation of Representative Families with Applications in Parameterized and Exact Algorithms* | 2016 | M2, p. 20. Les familles séparatrices permettent d’inclure un choix partiel tout en excluant l’autre. | à verser |
| Tatiana Belova, Nikolai Chukhin, Alexander S. Kulikov et Ivan Mihajlin, *Improved Space Bounds for Subset Sum* | 2024 | M2, p. 2, 15 et 20. Un premier additionnel filtre les listes, avec une estimation du coût des séparateurs. | à verser |

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-cercle-cache-et-regles-transversales|Retrouver un cercle caché et décider ce que ses règles supplémentaires permettent]] (mesure la taille de la traduction vers la somme de sous-ensemble du cercle de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-138/README.md`](../../../fiches/openai-math-138/README.md)
