---
aliases:
  - "Famille 145 · Le mélange multiple de Rokhlin et la parité de trois fils"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-145/README.md"
---

# Famille 145 · Le mélange multiple de Rokhlin et la parité de trois fils

Statut — Appui local au contrôle de parité de CYC-0014, sur une table de trois fils déjà construite.  
Relevé — 2026-11-28  
Mots-clés — mélange multiple, indépendance par paires, relation multiplicative, parité ternaire  
Concepts — transfert, affine, verification, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 29)

## Questions et réponses

**Si toute paire d’événements devient indépendante à la limite quand on éloigne les observations dans le temps, une dépendance peut-elle persister entre trois événements ou davantage ?** Quand les paires d’événements se mélangent sous une même transformation inversible qui préserve la probabilité, la probabilité d’intersection d’une famille fixée tend vers le produit des probabilités si tous les écarts consécutifs divergent. Le nombre d’événements peut être arbitraire, mais il reste fixé pendant le passage à la limite.

**Des événements indépendants deux à deux excluent-ils une contrainte de parité sur trois fils ?** Sur la table XOR équilibrée, chaque paire est indépendante alors que le troisième bit est déterminé par les deux premiers. Le résultat de mélange du manuscrit porte sur des itérations à écarts temporels croissants.

**Quel terme d’inclusion-exclusion distingue les deux cercles signés malgré des fréquences simples et doubles identiques ?** L’intersection des règles 6, 7 et 8 a cardinal un pour le premier cercle et zéro pour le second. Sa soustraction laisse respectivement zéro et un modèle.

## En mots simples

On observe plusieurs événements à des instants de plus en plus éloignés. Les probabilités mesurées deux par deux ne révèlent plus de dépendance. Pour chercher une dépendance cachée, on suppose qu’elle persiste et on garde le premier nombre d’observations pour lequel cela arriverait. On en tire une quantité qui resterait positive à chaque instant alors que sa moyenne devrait tendre vers zéro.

## Ce qui a débloqué

- **Familles** — contradiction, probabilités
- **Sphère de départ** — équations et dynamique
- **Transformation** — Traduire un premier défaut de mélange en une corrélation sur un processus à alphabet fini, puis comparer une contribution persistante à sa moyenne temporelle.
- **Sphère d’accueil** — probabilités
- **Outil** — Les tableaux de copies isolent une contribution positive persistante. — ancrage : « Des tableaux de copies du processus permettent d’isoler un bloc fini de fonctions qui conserve une contribution positive à chaque instant [M1, p. 32, proposition 5.5]. »
- **Hypothèse qui rend l’outil applicable** — Le mélange pour les paires est supposé pour tous les événements mesurables. — ancrage : « Supposons que pour tous événements mesurables $A,B$, la probabilité $\mu(A\cap T^{-n}B)$ tende vers $\mu(A)\mu(B)$ quand $|n|$ tend vers l’infini. »
- **Forme d’obstacle levé** — Une corrélation persistante donnerait une contribution dont la moyenne devrait pourtant disparaître. — ancrage : « La proposition 6.1 impose pourtant que la moyenne temporelle de cette contribution tende vers zéro [M1, p. 33 et 37–38]. »
- **Ce que l’outil ne donne pas** — La convergence ne fixe aucun seuil d’indépendance exacte à temps fini.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Si deux observations d’un système deviennent indépendantes à mesure qu’on les éloigne dans le temps, qu’en est-il de trois observations, ou davantage ? Pour les itérations d’une **même transformation**, le manuscrit donne une réponse affirmative. Soit $T$ une transformation mesurable inversible, d’inverse mesurable, qui préserve une probabilité $\mu$. Supposons que pour tous événements mesurables $A,B$, la probabilité $\mu(A\cap T^{-n}B)$ tende vers $\mu(A)\mu(B)$ quand $|n|$ tend vers l’infini. Alors, pour chaque entier fixé $k\geq 3$, tous événements fixés $A_1,\ldots,A_k$ et toute suite de temps entiers $t_1<\cdots<t_k$ dont **le plus petit écart consécutif** tend vers l’infini,

$$
\mu\!\left(\bigcap_{i=1}^k T^{-t_i}A_i\right)\longrightarrow\prod_{i=1}^k\mu(A_i).
$$

L’espace de probabilité initial est arbitraire. L’énoncé donne une limite pour chaque famille d’événements fixée. Il ne fournit ni taille d’entrée informatique, ni seuil auquel remplacer une intersection finie par un produit exact. [M1, p. 2, théorème 1.1]

**M1**, unique manuscrit de la famille, raisonne par l’absurde au premier ordre de mélange qui échouerait. Il en tire un processus à alphabet fini et d’entropie nulle où une corrélation persiste malgré l’éloignement des observations [M1, p. 4–5, proposition 2.1]. Des tableaux de copies du processus permettent d’isoler un bloc fini de fonctions qui conserve une contribution positive à chaque instant [M1, p. 32, proposition 5.5]. La proposition 6.1 impose pourtant que la moyenne temporelle de cette contribution tende vers zéro [M1, p. 33 et 37–38]. Le corollaire 8.1 traite aussi les applications préservant la mesure et mélangeantes en temps positif, puis les flots mélangeants dont les opérateurs de Koopman sont fortement continus sur $L^1$ [M1, p. 38]. [Manuscrit d’OpenAI, version du 23 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Rokhlins-multiple-mixing-problem-for-one-transformation-September-23-2026/paper.pdf)

## Un lemme utilisable sur les trois fils de CYC-0014

**Dans M1.** Pour une loi de $m$ coordonnées, une relation exacte est un choix de fonctions $\chi_i$ de module un, une par coordonnée, dont le produit est constant presque sûrement. On identifie les fonctions proportionnelles par une constante de module un. Si $m\geq3$ et si **tout choix de $m-1$ coordonnées** est indépendant, une fonction non constante participant à une telle relation a une moyenne nulle. Le choix de sa droite détermine de façon unique les droites partenaires sur les autres coordonnées. Le lemme décrit les relations qui existent, sans en garantir l’existence. [M1, p. 14, définition 4.1 et équation (21)] [M1, p. 15, lemme 4.2]

**Dans le laboratoire.** Le détecteur de CYC-0014 examine les huit mots de trois fils extérieurs à un groupe de portes. Un mot est admis dès qu’il possède un prolongement aux fils privés. Pour l’étage à neuf clauses, les portes calculent $r=u\lor v$, $s=u\land v$ et $w=r\land\neg s$. Le détecteur remplace le groupe si son support projeté est exactement une des deux parités ternaires. [Règle du détecteur](../../../laboratoire/01_PROBLEM/cycle-0014/regle.md) · [Démonstration, § 3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0014.md)

**Transfert et calcul.** Prenons la loi uniforme sur les mots visibles admis, chaque mot compté une fois quel que soit son nombre de prolongements. L’énumération des huit mots et des quatre réglages privés $(r,s)$ redonne $000,011,101,110$. Chaque paire de fils présente les quatre réglages une fois chacun. Le lemme s’applique donc avec $m=3$. Sur un bit équilibré, une fonction de moyenne nulle vérifie $\chi(1)=-\chi(0)$. À un facteur constant près, la seule candidate non constante sur chaque fil est ainsi $b\mapsto(-1)^b$. Le produit des trois signes $(-1)^{u+v+w}$ vaut $+1$ sur chacun des quatre mots. Cela explique à la fois le choix du test de parité et le signe obtenu.

**Contre-épreuve.** J’ai énuméré les $2^8-1=255$ supports ternaires non vides. Pour la loi uniforme sur le support, trois seulement donnent la loi uniforme sur chacune des trois paires. Il s’agit de la parité paire, de la parité impaire et du cube complet. La moyenne du produit des trois signes vaut respectivement $+1,-1,0$. Les mêmes marges par paires permettent donc trois réponses au test. Le calcul suppose le support accessible. Il laisse entier le coût de sa construction, jusqu’à $8\cdot2^h$ essais pour $h$ fils privés, ainsi que la difficulté de trouver le groupe dans le témoin à 117 clauses. [Rapport CYC-0014](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0014.md)

## Pourquoi le théorème de mélange ne décide pas CYC-0032

Sur le cercle signé à six lampes, les deux instances du laboratoire ont 20 états licites. À partir des masques des événements interdits, j’ai recompté les huit tailles et les 28 intersections doubles. Elles coïncident entre instances, avec des sommes de 29 et de 10. L’intersection des règles 6, 7 et 8 contient un état dans la première, zéro dans la seconde. L’inclusion-exclusion donne ainsi $20-29+10-1=0$ modèle et $20-29+10-0=1$ modèle. On compare ici des événements fixes sous une loi finie. Ce calcul ne réalise ni les itérations d’une transformation mélangeante ni une limite où tous les écarts temporels divergent. [Démonstration de CYC-0032, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Verdict.** Le lemme 4.2 caractérise la seule forme possible d’une relation multiplicative non constante sur les trois fils équilibrés et indépendants par paires de l’étage de CYC-0014. Cette explication du contrôle déjà effectué ne procure ni gain de complexité mesuré ni conclusion supplémentaire sur P contre NP.

**Contrôles et portée.** Lecture ciblée du texte paginé de M1, notamment des pages PDF 1–5, 14–15, 32–33 et 37–39. Les pages 2, 14 et 15 ont également été rendues et lues à 200 dpi pour vérifier les quantificateurs et les formules. Les deux énumérations ternaires et le calcul du cercle ont été exécutés pour cette fiche. Aucune entrée au titre de Rokhlin n’a été repérée dans l’index de formalisation fourni. La démonstration ergodique complète n’a pas été reproduite localement. Cette contre-lecture par le rédacteur ne constitue pas un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 39–40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Rokhlins-multiple-mixing-problem-for-one-transformation-September-23-2026/paper.pdf#page=39).

Le manuscrit précise quelles réductions et estimations il reprend, et à quelles étapes il en redémontre une version adaptée aux tableaux de copies.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Tim Austin, *Pleasant extensions retaining algebraic structure, I* | 2015 | M1 [1], p. 3 et §3. La méthode des extensions saturées stabilise une espérance conditionnelle en conservant les indépendances imposées au tableau. | à verser |
| Vitaly Bergelson, *Weakly mixing PET* | 1987 | M1 [3], p. 36, lemme 6.5. Le passage aux différences abaisse le degré des phases polynomiales dans l’argument d’annulation. | à verser |
| Vitaly Bergelson et Inger J. Håland Knutson, *Weak mixing implies weak mixing of higher orders along tempered functions* | 2008 | M1 [4], p. 37. Le théorème 4.1 donne une formulation hilbertienne de l’inégalité de moyennes utilisée, que M1 redémontre. | à verser |
| Pantelis A. Damianou, *Monic polynomials in Z[x] with roots in the unit disc* | 2015 | M1 [5], p. 36. Le théorème 1 expose l’argument des coefficients bornés pour reconnaître les racines de l’unité. | à verser |
| Thierry de la Rue, *2-fold and 3-fold mixing: why 3-dot-type counterexamples are impossible in one dimension* | 2006 | M1 [6], p. 3 et 6. Antécédent à trois observations de la loi limite et de la réduction à entropie nulle. M1 construit le témoin au premier ordre défaillant. | à verser |
| H. Furstenberg, *Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation* | 1967 | M1 [7], p. 2–3. Le langage des couplages invariants représente la défaillance par une loi limite non produit à marges propres indépendantes. | à verser |
| B. J. Green, *Structure theory of set addition* | 2002 | M1 [8], p. 34, lemme 6.3. L’estimation de moment exponentiel pour des caractères dissociés est adaptée aux caractères projectifs. | à verser |
| Leopold Kronecker, *Zwei Sätze über Gleichungen mit ganzzahligen Coefficienten* | 1857 | M1 [13], p. 36. Le critère des racines de l’unité s’applique aux valeurs propres via les polynômes caractéristiques des puissances. | à verser |
| V. A. Rokhlin, *On endomorphisms of compact commutative groups* | 1949 | M1 [15], p. 35. L’analyse d’une orbite de caractères reprend les étapes de génération finie et de réduction spectrale en autorisant la torsion. | à verser |
| V. A. Rokhlin, *New progress in the theory of transformations with invariant measure* | 1960 | M1 [16], p. 38. L’extension naturelle inversible donne le corollaire pour les endomorphismes. Le texte justifie aussi l’hypothèse de continuité pour les flots mesurables standard. | à verser |
| V. V. Ryzhikov, *Joinings, intertwining operators, factors, and mixing properties of dynamical systems* | 1994 | M1 [18], p. 3 et 14. Antécédent de la représentation des couplages par des opérateurs. M1 établit ses identités de rectangle sur les noyaux conditionnels. | à verser |
| V. V. Ryzhikov, *Intertwinings of tensor products, and the stochastic centralizer of dynamical systems* | 1997 | M1 [19], p. 3, 6 et 14. Référence pour la réduction à un facteur d’entropie nulle à ordre arbitraire et pour les opérateurs d’entrelacement. | à verser |
| J.-P. Thouvenot, *Une classe de systèmes pour lesquels la conjecture de Pinsker est vraie* | 1975 | M1 [21], p. 3 et 6. Lemme auquel Ryzhikov attribue la réduction à entropie nulle. La proposition 2.1 établit séparément la version finie requise. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-145/README.md`](../../../fiches/openai-math-145/README.md)
