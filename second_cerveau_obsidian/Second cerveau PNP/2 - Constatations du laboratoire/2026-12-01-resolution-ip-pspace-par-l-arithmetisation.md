---
aliases:
  - "Résolution · Un vérificateur rapide peut-il se laisser convaincre de tout ce que calcule l’espace polynomial ?"
origine: "laboratoire"
releve: "2026-12-01"
source: "fiches/2026-12-01-resolution-ip-pspace-par-l-arithmetisation.md"
---

# Résolution · Un vérificateur rapide peut-il se laisser convaincre de tout ce que calcule l’espace polynomial ?

Statut — Résultat publié (Lund, Fortnow, Karloff, Nisan ; Shamir, 1990-1992). Preuve lue dans le brouillon d’Arora et Barak (section 8.5), statut face aux barrières lu dans Aaronson et Wigderson et dans Fortnow 1994, par extraction de texte, le 1er décembre 2026.  
Relevé — 2026-12-01  
Mots-clés — IP = PSPACE, MIP = NEXP, preuves interactives, arithmétisation, protocole de somme, sum-check, formules booléennes quantifiées, polynômes de bas degré, corps fini, Schwartz–Zippel, non relativisant, algébrisation, algébrisation au sens de la barrière, probabilités, vérifier une somme exponentielle  
Concepts — transfert, verification, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 2)

## Questions et réponses
**Comment un vérificateur limité en temps peut-il se convaincre qu’une somme d’un nombre exponentiel de termes vaut une valeur donnée, ou qu’une formule à quantificateurs alternés est vraie ?** En prolongeant la formule en un polynôme de bas degré sur un grand corps fini. La somme se vérifie alors variable par variable : le prouveur envoie à chaque étape un polynôme d’une variable, le vérificateur contrôle une égalité simple puis tire un point au hasard. Un prouveur qui ment doit envoyer un faux polynôme, que le tirage démasque presque sûrement.

**Que démontrent Lund, Fortnow, Karloff, Nisan et Shamir avec l’arithmétisation ?** Que IP = PSPACE : tout langage décidable en espace polynomial a une preuve interactive à vérificateur probabiliste polynomial (théorème 8.17 d’Arora et Barak). Babai, Fortnow et Lund obtiennent par la même technique MIP = NEXP avec plusieurs prouveurs.

**Quelle barrière ces résultats ne franchissent-ils pas ?** L’algébrisation. Aaronson et Wigderson montrent que IP = PSPACE et MIP = NEXP algébrisent : pour tout oracle A et toute extension de bas degré Ã de A, PSPACE^A ⊆ IP^Ã et NEXP^A ⊆ MIP^Ã, le vérificateur n’interrogeant Ã que sur des points de longueur polynomiale (théorèmes 3.7 et 3.8). Toute technique de ce type est donc impuissante sur P contre NP, qui exige des techniques non algébrisantes (théorèmes 5.1 et 5.3).

## En mots simples

On veut qu’un vérificateur pressé accepte une affirmation dont la vérification directe demanderait un temps énorme, sans se laisser tromper. Traiter la formule comme une boîte noire ne laisse aucune prise. La solution remplace chaque opération logique par une opération arithmétique, ce qui transforme la formule en un polynôme que l’on peut évaluer en dehors des valeurs vrai et faux. Un mensonge sur une somme oblige alors à mentir sur un polynôme, et deux polynômes distincts de petit degré diffèrent presque partout : un seul tirage au hasard suffit à le voir. La vérification descend ainsi une variable à la fois jusqu’à une évaluation directe.

## Ce qui a débloqué

- **Familles** — algébrisation, probabilités
- **Sphère de départ** — complexité et algorithmes (formules quantifiées, preuves interactives)
- **Transformation** — remplacer les portes ET, OU, NON par des opérations d’un corps fini, de sorte que la formule devienne un polynôme de bas degré évaluable hors de {0, 1}
- **Sphère d’accueil** — algèbre (polynômes de bas degré sur un corps fini), probabilités (tirages aléatoires et nombre de racines d’un polynôme)
- **Outil** — protocole de somme (« sumcheck ») et réduction de degré pour les quantificateurs ; un polynôme non nul de degré d d’une variable a au plus d racines — ancrage : « La somme se vérifie alors variable par variable : le prouveur envoie à chaque étape un polynôme d’une variable, le vérificateur contrôle une égalité simple puis tire un point au hasard. »
- **Hypothèse qui rend l’outil applicable** — la formule est donnée explicitement, ce qui permet de la prolonger en polynôme ; le corps est assez grand devant le degré pour que le tirage démasque un faux polynôme — ancrage : « À chaque tour, il tire un point dans un corps assez grand pour que deux polynômes distincts de degré borné y coïncident rarement. »
- **Forme d’obstacle levé** — il fallait vérifier une somme exponentielle en temps polynomial, alors qu’on savait seulement consulter la formule comme une boîte noire — ancrage : « Comment un vérificateur limité en temps peut-il se convaincre qu’une somme d’un nombre exponentiel de termes vaut une valeur donnée, ou qu’une formule à quantificateurs alternés est vraie ? »
- **Ce que l’outil ne donne pas** — une borne inférieure : l’arithmétisation algébrise et ne suffit donc pas pour P contre NP
- **Rapport aux barrières** — relativisation : échappe (Fortnow et Sipser 1988, oracle relativement auquel coNP n’a pas de preuve interactive, rapporté par Fortnow 1994, introduction, et par Aaronson et Wigderson, section 1 ; démontré) ; preuves naturelles : sans objet (égalité de classes, pas une borne inférieure) ; algébrisation : soumis (Aaronson et Wigderson, théorème 3.7 pour IP = PSPACE et 3.8 pour MIP = NEXP ; démontré)

## Comment la preuve marche

D’après Arora et Barak, section 8.5 :

1. Il suffit de montrer PSPACE ⊆ IP, en donnant une preuve interactive pour TQBF, complet pour PSPACE.
2. Arithmétisation (8.5.1) : x ∧ y devient X·Y, ¬x devient 1 − X, x ∨ y devient 1 − (1 − X)(1 − Y). Une 3-CNF à m clauses devient un polynôme de degré 3m, gardé sous forme de produit.
3. Protocole de somme (8.5.2, théorème 8.18 pour #SAT) : pour vérifier K = Σ g(b₁, …, bₙ) sur {0, 1}ⁿ, le prouveur envoie s(X₁), censé valoir h(X₁) = Σ g(X₁, b₂, …, bₙ). Le vérificateur contrôle s(0) + s(1) = K, tire a au hasard et vérifie récursivement s(a) = Σ g(a, b₂, …, bₙ). Si l’affirmation est fausse, il rejette avec probabilité au moins 1 − dn/p.
4. Pour TQBF (8.5.3), les quantificateurs ∀ et ∃ deviennent des produits et des sommes, et un opérateur de réduction de degré garde les polynômes échangés de degré au plus 2.
5. Non-relativisation : Fortnow et Sipser avaient construit en 1988 un oracle où coNP n’a pas de preuve interactive ; IP = PSPACE est donc un théorème qui ne relativise pas (Fortnow 1994, introduction).

## Travaux antérieurs employés

Liste établie d’après la bibliographie de Shamir et les passages où il l’invoque (introduction, § 4, théorème 6), la bibliographie et les sections sur le protocole du permanent et ses extensions de Lund et ses coauteurs, ainsi que le § 8.5 et les notes des chapitres 4 et 8 du brouillon d’Arora et Barak. Pour le volet à deux prouveurs, le § 3.3 d’Aaronson et Wigderson reprend la preuve en trois étapes. Le rôle indiqué précise si le travail intervient dans la preuve sur les formules quantifiées, dans le protocole antérieur sur le permanent ou dans le choix du modèle. [Shamir](https://doi.org/10.1145/146585.146609) · [Lund et ses coauteurs](https://doi.org/10.1145/146585.146605) · [Brouillon d’Arora et Barak](https://theory.cs.princeton.edu/complexity/book.pdf) · [Aaronson et Wigderson, § 3.3](https://www.scottaaronson.com/papers/alg.pdf#page=14)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Stockmeyer et Meyer, *Word problems requiring exponential time* | 1973 | La complétude des formules booléennes quantifiées permet de ramener tout calcul en espace polynomial à une formule. Arora et Barak attribuent ce résultat aux auteurs dans les notes du chapitre 4. | à verser |
| Garey et Johnson, *Computers and Intractability* | 1979 | Référence [5] de Shamir pour la complétude du problème des formules quantifiées. Son théorème 1 effectue le passage à la forme syntaxique simple. | à verser |
| Goldwasser, Micali et Rackoff, *The knowledge complexity of interactive proof-systems* | 1985 | Définissent le vérificateur probabiliste et l’interaction avec un prouveur de puissance illimitée. Shamir fixe ce modèle dès l’introduction. | à verser |
| Babai, *Trading group theory for randomness* | 1985 | Donne le modèle où les tirages sont publics. Dans le protocole de Shamir, les valeurs tirées par le vérificateur sont communiquées au prouveur. | à verser |
| Goldwasser et Sipser, *Private coins versus public coins in interactive proof systems* | 1986 | Établissent l’équivalence des deux modèles cités dans l’introduction de Shamir. Son protocole utilise directement des tirages publics. | à verser |
| Feldman, *The optimum prover lives in PSPACE* | 1986 | Lund et ses coauteurs renvoient à ce manuscrit pour l’inclusion de IP dans PSPACE. Shamir décrit dans son introduction le parcours de l’arbre des échanges. | à verser |
| Valiant, *The complexity of computing the permanent* | 1979 | Dans le protocole antérieur de Lund et ses coauteurs, la complétude du permanent pour le comptage permet de ramener le calcul demandé à des permanents de matrices. | à verser |
| Toda, *On the computational power of PP and ⊕P* | 1989 | Dans ce même article, l’accès au comptage permet de couvrir toute la hiérarchie polynomiale. Shamir cite ce travail pour situer le résultat qu’il étend. | à verser |
| Beaver et Feigenbaum, *Hiding instances in multioracle queries* | 1990 | Leurs idées sur les requêtes interviennent dans les tests du permanent de Lipton, filiation explicitée par Lund et ses coauteurs dans la section sur les extensions. | à verser |
| Lipton, *New directions in testing* | 1989, 1991 | Les tests du permanent sur des instances liées entre elles inspirent le protocole de vérification. Shamir cite le manuscrit de 1989, Arora et Barak la publication de 1991. | à verser |
| Blum, Luby et Rubinfeld, *Self-testing/correcting with applications to numerical problems* | 1990 | Le travail sur l’autocorrection est l’une des deux inspirations que Lund et ses coauteurs nomment dans leur introduction. | à verser |
| Lund, Fortnow, Karloff et Nisan, *Algebraic methods for interactive proof systems* | 1990, 1992 | Le test en un point aléatoire oblige un prouveur qui annonce une fausse valeur à poursuivre avec une fausse assertion plus petite. Shamir reprend l’argument au théorème 6. | [Fiche sur le protocole de somme](#comment-la-preuve-marche) |
| Babai et Fortnow, *Arithmetization: A new method in structural complexity theory* | 1991 | Lund et ses coauteurs leur attribuent, ainsi qu’à Shamir, la vérification directe du nombre d’affectations d’une formule. C’est le cas de départ du § 8.5.2 du brouillon. | à verser |
| Shen, *IP = PSPACE: Simplified proof* | 1992 | La section sur les extensions de Lund et ses coauteurs attribue à Shen l’opérateur de réduction du degré. Arora et Barak explicitent sa forme multilinéaire à la remarque 8.19. | à verser |
| Babai, Fortnow et Lund, *Non-deterministic exponential time has two-prover interactive protocols* | 1991 | Pour le volet à deux prouveurs, le test de faible degré et l’autocorrection permettent au vérificateur de consulter un tableau de calcul prolongé en polynôme. C’est l’ingrédient repris au lemme 3.12 d’Aaronson et Wigderson. | à verser |

## Ce qui avait échoué avant

- Les techniques héritées de la calculabilité, comme la diagonalisation, relativisent (Baker, Gill et Solovay). Elles ne pouvaient pas donner IP = PSPACE, faux dans certains mondes à oracle.
- Interaction seule ou aléa seul ne dépassent pas NP ou la hiérarchie polynomiale pour un nombre constant de tours (Arora et Barak, 8.5).
- Fortnow 1994 voit dans les propriétés algébriques, et non dans la vérification locale, la raison de la non-relativisation ; il montre que IP = PSPACE tient relativement aux extensions algébriques de langages arbitraires (section 5.3), idée que l’algébrisation formalise ensuite. Voir la [[2 - Constatations du laboratoire/2026-12-01-methode-verification-locale|fiche de méthode sur la vérification locale]].


## Corrections

- 2 décembre 2026 : signalé par la repasse GPT (lot 2), vérifié sur la source et corrigé par l’auteur de la fiche. Question 3 : l’ancien texte disait que IP = PSPACE et MIP = NEXP « restent vrais quand le vérificateur dispose de l’extension de bas degré de l’oracle ». Les théorèmes 3.7 et 3.8 d’Aaronson et Wigderson énoncent des inclusions, PSPACE^A ⊆ IP^Ã et NEXP^A ⊆ MIP^Ã, avec des requêtes de longueur polynomiale, et non des égalités relativisées ([article, p. 13](https://www.scottaaronson.com/papers/alg.pdf#page=13)).

## Sources

- S. Arora et B. Barak, *Computational Complexity: A Modern Approach*, brouillon du 8 janvier 2007, section 8.5, théorèmes 8.17 et 8.18 `[lu]` (extraction de texte).
- S. Aaronson et A. Wigderson, « Algebrization: A New Barrier in Complexity Theory », ECCC TR08-005, section 1, définition 2.3, théorèmes 3.7, 3.8, 5.1, 5.3 `[lu]` (extraction de texte).
- L. Fortnow, « The Role of Relativization in Complexity Theory », *Bulletin de l’EATCS*, 1994, introduction et section 5.3 `[lu]` (extraction de texte).
- L. Fortnow et M. Sipser 1988 ; Lund, Fortnow, Karloff, Nisan 1990 ; Shamir 1992 ; Babai, Fortnow, Lund 1991 `[résumé seulement]`, par les sources ci-dessus.
- Carte de la revue : [transformations et barrières](../../../laboratoire/02_LITERATURE/transformations-et-barrieres/2026-12-01-carte.md), arguments 1 et 2.

## Autres questions

**Comment vérifier une somme quand le nombre de termes double à chaque variable et qu’on n’a pas le temps de les parcourir ?** Le prouveur résume les termes restants par un polynôme d’une variable. Comme la formule est explicite, le vérificateur peut calculer lui-même la dernière valeur. À chaque tour, il tire un point dans un corps assez grand pour que deux polynômes distincts de degré borné y coïncident rarement.

## Liaisons

- précise : [[1 - Fiches de fond/04-algebrisation|L’algébrisation étend le test de l’oracle]] (précise par les théorèmes 3.7 et 3.8 la barrière décrite dans)
- éclaire : [[1 - Fiches de fond/02-relativisation|Deux oracles donnent deux réponses à P contre NP]] (illustre un théorème non relativisant face à la barrière de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-01-resolution-ip-pspace-par-l-arithmetisation.md`](../../../fiches/2026-12-01-resolution-ip-pspace-par-l-arithmetisation.md)
