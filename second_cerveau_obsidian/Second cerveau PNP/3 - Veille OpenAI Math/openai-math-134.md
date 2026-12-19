---
aliases:
  - "Famille 134 · Trois niveaux de répétition suffisent pour décrire tout langage régulier"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-134/README.md"
---

# Famille 134 · Trois niveaux de répétition suffisent pour décrire tout langage régulier

Statut — Lecture ciblée de trois prépublications, appui algébrique à une étape déjà établie de CYC-0040  
Relevé — 2026-11-28  
Mots-clés — langages réguliers, étoile de Kleene, monoïdes finis, composition affine, chemins XOR  
Concepts — borne, uniforme, affine, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 28)

## Questions et réponses

**Combien de répétitions faut-il emboîter pour décrire les mots acceptés par un automate fini ?** Quand le complément est autorisé, trois niveaux suffisent sur l’alphabet d’origine. La même borne vaut quel que soit le nombre d’états, alors que la longueur de l’expression peut varier avec l’automate.

**Quelle convention sur les opérations définit la hauteur d’étoile étudiée pour les langages réguliers ?** Les expressions autorisent union, concaténation, complément et étoile de Kleene. La hauteur mesure l’imbrication des étoiles et ne borne pas à elle seule la longueur de l’expression.

**Comment composer les transitions affines d’un segment XOR déjà reconnu ?** Entre les états exposés, on additionne modulo deux les bits publics et les constantes de signe des transitions. Les états intérieurs s’éliminent de l’équation des extrémités.

## En mots simples

Un automate lit les lettres les unes après les autres. Pour décrire les mots qu’il accepte, on peut répéter un morceau et recommencer à l’intérieur de ce morceau. Il faut limiter le nombre de répétitions emboîtées même quand l’automate a beaucoup d’états. Deux découpages suffisent pour écrire la description avec trois niveaux de répétition.

## Ce qui a débloqué

- **Familles** — décomposition, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Représenter les effets des morceaux de mots par des transformations linéaires et les raccorder en deux découpages dans M3.
- **Sphère d’accueil** — algèbre
- **Outil** — Étendre la correction de produit à une table arbitraire de transformations linéaires. — ancrage : « Le lemme 2.4 étend la correction à toute table de transformations linéaires. »
- **Hypothèse qui rend l’outil applicable** — L’ensemble des valeurs possibles est fini et non vide, et l’espace vectoriel est fini. — ancrage : « Pour un ensemble fini non vide de valeurs possibles et un espace vectoriel fini, on fixe d’abord la longueur de la suite à partir de leurs seuls cardinaux. »
- **Forme d’obstacle levé** — Il fallait borner la profondeur indépendamment de la taille de l’automate et de l’alphabet. — ancrage : « La borne est indépendante du nombre d’états et du nombre de lettres. »
- **Ce que l’outil ne donne pas** — Le seuil de trois ne tranche pas la question de la hauteur un.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Que mesure la hauteur ?

Un automate fini lit un mot lettre par lettre. Pour décrire l’ensemble des mots qu’il accepte, on peut réunir des langages, les concaténer, prendre leur complément dans l’ensemble des mots sur le même alphabet, ou former toutes les concaténations de zéro, un ou plusieurs mots tirés d’un même langage. Cette dernière opération est l’étoile de Kleene. La hauteur compte le nombre maximal d’étoiles **imbriquées**. Pour chaque alphabet fini et chaque langage reconnu par un automate fini sur cet alphabet, M3 construit une expression de hauteur au plus trois. La borne est indépendante du nombre d’états et du nombre de lettres. La longueur de l’expression et le temps de construction peuvent dépendre de l’automate. La question de savoir si une seule étoile en profondeur suffit toujours reste ouverte dans ces travaux. [M3, p. 2–3, théorème 1.1 et § 1.1]

## Trois constructions sur l’alphabet d’origine

- **M1 donne une première borne de 13.** Le mot est lu par morceaux dont la fin est reconnaissable sans ambiguïté. Chaque morceau agit sur un état. Le lemme de découpage demande que toute paire de tests réussis sur un préfixe et un suffixe consomme exactement le premier morceau et transmette le bon état. Réciproquement, tout morceau hors de la classe réservée doit admettre une coupure pour **chaque** état d’entrée. Les prédictions de produits, les fenêtres périodiques et cinq types d’échecs résiduels conduisent à douze applications du lemme. Partant d’une hauteur nulle, la première donne au plus deux, puis chacune ajoute au plus un, d’où treize. [M1, p. 1, théorème 1.1, p. 5, lemme 2.2, et p. 42, § 8.4] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026.pdf)
- **M2 ramène la borne à 4 en trois découpages.** Pour une action linéaire d’un monoïde fini sur un espace vectoriel fini sur le corps à deux éléments, les auteurs construisent une correction du produit d’une suite de longueur fixée. Pour tout état et toute suite de cette longueur, on peut alors faire varier une coordonnée sans changer la sortie corrigée. La correction est fixée avant le choix de l’état, tandis que la coordonnée peut dépendre de l’état et de la suite. Cette propriété permet aux deux côtés d’une coupure de composer avec un produit d’intervalle qu’aucun ne voit en entier. Le déplacement des coupures dans les zones périodiques intervient à plusieurs échelles. [M2, p. 1, théorème 1.1, p. 5, lemme 2.3, et p. 29, proposition 6.5] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-Star-Height-at-Most-Four-September-25-2026/Generalized-Star-Height-at-Most-Four-September-25-2026.pdf)
- **M3 atteint 3 en deux découpages.** Le lemme 2.4 étend la correction à toute table de transformations linéaires. Pour un ensemble fini non vide de valeurs possibles et un espace vectoriel fini, on fixe d’abord la longueur de la suite à partir de leurs seuls cardinaux. Pour **toute** table de cette arité, il existe ensuite une correction commune à tous les états. Le choix de la coordonnée intervient en dernier. L’horloge et le décodage des positions candidates permettent de traiter les morceaux exceptionnels au second découpage. En remontant depuis la classe vide, les hauteurs passent de 0 à 2 puis à 3. Le reste final a hauteur au plus 1 et sa concaténation conserve la borne. Les trois manuscrits présentent chacun leur propre démonstration. [M3, p. 2, théorème 1.1, p. 3–5, § 1.1–1.4, p. 8, lemme 2.4, et p. 36, § 10.4] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-Star-Height-at-Most-Three-September-25-2026/article.pdf)

## Un lemme qui retrouve la relation entre deux états du cycle 40

**Fait du laboratoire.** Sur un chemin simple de portes XOR reconnu dans les clauses, chaque arête a son propre port public. Sa valeur physique $p_i$ et la constante de signe $k_i$ du quartet fixent la transition $y_{i+1}=y_i\oplus p_i\oplus k_i$, où $\oplus$ est l’addition modulo deux. Le cycle conserve les états privés partagés avec le contexte. Entre deux états partagés consécutifs, il élimine les états intérieurs et rend une seule équation de parité. [Démonstration de CYC-0040, § 6](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0040.md) · [Résultats et domaine de validité](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**Fait du manuscrit.** Le lemme 2.3 de M3 transforme toute application affine $v\mapsto vL+b$ en une application linéaire sur une coordonnée de plus. Les produits de ces applications suivent l’ordre de lecture. En fixant la coordonnée supplémentaire à 1, on retrouve l’intégralité de l’application affine composée, translation comprise. [M3, p. 7, lemme 2.3, équation (4)]

**Transfert.** Une fois les arêtes ordonnées et les ports fixés, prendre $d_i=p_i\oplus k_i$. Le lemme donne sur chaque arête $(y,c)\mapsto(y\oplus c d_i,c)$. Leur composition avec $c=1$ envoie l’état initial $u$ sur $u\oplus\bigoplus_i d_i$. Une valeur finale prescrite $v$ admet donc un prolongement exactement lorsque $u\oplus v=\bigoplus_i d_i$. Suivre les transitions fournit alors les états intérieurs. Cette spécialisation redérive la projection du segment. Elle explique aussi pourquoi garder seulement la partie linéaire sur le bit initial perdrait l’information utile. Cette partie vaut toujours l’identité, alors que toute la parité du segment se trouve dans la translation.

**Contrôle calculé.** Sur trois arêtes, j’ai comparé le critère précédent à la recherche d’un prolongement parmi les quatre affectations des deux états intérieurs. Les huit mots de ports, les huit triplets de signes $k_i$ et les quatre paires d’extrémités donnent **256 accords sur 256**. Par exemple, les ports 101 et les constantes 110 donnent les translations 011. En partant de 1, on traverse les états 1, 1, 0, 1. Seule la valeur finale 1 convient.

**Verdict.** Le lemme de composition affine appuie la projection des chemins XOR déjà reconnus dans CYC-0040. La reconnaissance des quartets dans le DIMACS et le coût de la projection relèvent du travail du laboratoire. Pour une formule à nombre fixé de ports, on pourrait même énumérer tous ses mots acceptés dans une expression de hauteur zéro. La longueur de cette énumération peut être exponentielle. La borne de hauteur trois ne fournit donc aucun gain de temps établi pour SAT.

## Portée de la vérification

Lecture ciblée des énoncés, des lemmes cités et des décomptes finaux dans les textes paginés. J’ai aussi regardé les pages PDF rendues à 200 ppp de M1 p. 1, M2 p. 1 et M3 p. 2, 7 et 8. La contre-lecture a porté sur le sens des bornes, l’ordre des choix dans la table corrigée et la conservation de la translation dans le transfert. Le test exhaustif concerne les segments à trois arêtes. Je n’ai ni reconstruit les horloges des manuscrits ni audité indépendamment leurs démonstrations complètes. Aucune entrée correspondant aux trois titres n’a été repérée dans l’index Lean fourni avec la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. Aucune compilation Lean n’a été effectuée pour cette lecture.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des trois manuscrits et les passages où les auteurs emploient ces travaux. [M1, p. 43–44](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026.pdf#page=43) · [M2, p. 33–34](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-Star-Height-at-Most-Four-September-25-2026/Generalized-Star-Height-at-Most-Four-September-25-2026.pdf#page=33) · [M3, p. 37–38](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-Star-Height-at-Most-Three-September-25-2026/article.pdf#page=37).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Wolfgang Krieger, *On the subsystems of topological Markov chains* | 1982 | M1, p. 13, M2, p. 10, M3, p. 13. Des marqueurs espacés isolent les zones où l’absence de marqueur force la périodicité. | à verser |
| Tom Meyerovitch, *An embedding theorem for multidimensional subshifts* | 2025 | M1, p. 13, M2, p. 10, M3, p. 13. Précédent pour la fusion finie de marqueurs. Chaque texte établit sa règle à fenêtre finie. | à verser |
| Paul Erdős et László Lovász, *Problems and results on 3-chromatic hypergraphs and some related questions* | 1975 | M2, p. 6, et M3, p. 8. Le graphe de dépendance borne les mauvais événements simultanés et donne une table de correction commune aux états. | à verser |
| Irving S. Reed et Gustave Solomon, *Polynomial codes over certain finite fields* | 1960 | M2, p. 13. Les évaluations de polynômes indexent les positions. La preuve utilise la borne élémentaire sur le nombre de racines. | à verser |
| Jorge Almeida, Stuart Margolis, Benjamin Steinberg et Mikhail Volkov, *Representation theory of finite semigroups, semigroup radicals and formal language theory* | 2009 | M3, p. 5. L’action régulière à droite linéarisée représente fidèlement les produits du monoïde. | à verser |
| OpenAI, *Finite Monoid Computations and a Uniform Generalized Star-Height Bound* | 2026 | M2, p. 2, et M3, p. 3, 5, 9 et 33. Le découpage, la récupération affine, l’argument de forêt et les patrons périodiques sont adaptés avec des preuves locales. | [Famille 134, manuscrits](#trois-constructions-sur-lalphabet-dorigine) |
| OpenAI, *Generalized Star Height at Most Four* | 2026 | M3, p. 3, 8 et 33. La correction pour les produits motive le lemme sur les tables arbitraires. Le décodage sur patrons est adapté au second découpage. | [Famille 134, manuscrits](#trois-constructions-sur-lalphabet-dorigine) |
| Jean-Éric Pin, Howard Straubing et Denis Thérien, *Some results on the generalized star-height problem* | 1992 | M1, p. 1–2, et M2, p. 2. Fixe les conventions booléennes et précise quelles substitutions préservent la hauteur, ce qui motive le maintien de l’alphabet. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-134/README.md`](../../../fiches/openai-math-134/README.md)
