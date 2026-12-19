---
aliases:
  - "Famille 323 · Le quotient séparable et le témoin qui distingue deux chemins"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-323/README.md"
---

# Famille 323 · Le quotient séparable et le témoin qui distingue deux chemins

Statut — Appui de méthode au certificat de distinction de CYC-0037  
Relevé — 2026-11-28  
Mots-clés — espaces de Banach, quotient séparable, hypothèse du continu, chemins binaires, continuations distinguantes  
Concepts — modele, borne, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 46)

## Questions et réponses

**Tout espace normé complet de dimension infinie possède-t-il un quotient encore de dimension infinie où une suite suffit à approcher tous les points ?** La réponse universelle dépend des hypothèses ensemblistes. Une mesure sur toutes les parties du continu, avec l’additivité précisée dans le manuscrit, donne le quotient pour tout espace. L’hypothèse du continu permet de construire un espace qui n’en possède aucun.

**Que donne l’hypothèse du continu pour le problème du quotient séparable de dimension infinie ?** Le manuscrit construit sous cette hypothèse un espace de Banach de densité ℵ₁ sans tel quotient, aussi bien sur les réels que sur les complexes.

**Comment distinguer deux préfixes dont une clause ouverte a un état différent ?** On choisit un suffixe qui met à zéro les futurs ports de cette clause et satisfait les autres. Le verdict final révèle alors si le préfixe avait déjà satisfait la clause testée.

## En mots simples

On voudrait identifier certains vecteurs pour obtenir un espace que l’on puisse décrire à partir d’une suite, tout en gardant une infinité de directions indépendantes. Avec une hypothèse sur les ensembles de nombres réels, cela marche pour chaque espace considéré. Avec une autre hypothèse, on peut construire un espace qui échappe à tous ces quotients. Dans cet exemple, les branches d’un arbre donnent des façons de mesurer les vecteurs que l’on peut distinguer deux à deux après leur première divergence.

## Ce qui a débloqué

- **Familles** — logique, construction
- **Sphère de départ** — analyse
- **Transformation** — Faire varier les hypothèses ensemblistes et établir dans chaque cas l’implication correspondante pour le quotient.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Sur chaque sous-espace fermé de dimension infinie, les formes associées aux branches restent séparées en norme. — ancrage : « Leurs restrictions sont séparées en norme par une constante positive qui peut dépendre du sous-espace. »
- **Hypothèse qui rend l’outil applicable** — L’hypothèse du continu permet de construire le contre-exemple de densité ℵ₁. — ancrage : « Sous l’hypothèse du continu, il existe un contre-exemple, de densité en norme exactement ℵ₁. »
- **Forme d’obstacle levé** — Faire apparaître les deux réponses possibles à la question du quotient en changeant les hypothèses ensemblistes. — ancrage : « Si le cardinal du continu admet sur **toutes** ses parties une mesure de probabilité nulle sur les singletons et additive sur les familles disjointes de cardinal **strictement inférieur** au continu, tout espace de Banach de dimension infinie admet le quotient demandé. Sous l’hypothèse du continu, il existe un contre-exemple, de densité en norme exactement ℵ₁. »
- **Ce que l’outil ne donne pas** — Dans la traduction aux préfixes, les témoins distinguent les états à une coupure et pour un ordre de lecture fixé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Peut-on, dans tout espace de Banach de dimension infinie, identifier certains vecteurs de façon à obtenir un espace encore de dimension infinie, mais où un ensemble dénombrable suffit à approcher tous les points en norme ? Précisément, on cherche un sous-espace fermé dont le quotient possède ces deux propriétés. C’est équivalent à trouver une application linéaire continue surjective vers un tel espace. La question porte sur tous les espaces du corps considéré, sans notion de longueur d’entrée finie. [M1, p. 2, introduction]

Pour chacun des deux corps, réel et complexe, le théorème 1.1 démontre dans ZFC deux implications. Si le cardinal du continu admet sur **toutes** ses parties une mesure de probabilité nulle sur les singletons et additive sur les familles disjointes de cardinal **strictement inférieur** au continu, tout espace de Banach de dimension infinie admet le quotient demandé. Sous l’hypothèse du continu, il existe un contre-exemple, de densité en norme exactement ℵ₁. Si ZFC avec un cardinal mesurable est cohérente, ZFC ne tranche donc pas l’énoncé universel. Pour l’énoncé restreint aux espaces de densité exactement ℵ₁, la cohérence de ZFC seule suffit aux deux directions d’indépendance. [M1, p. 2, théorème 1.1 et corollaire 1.2, p. 35, corollaire 9.5, p. 36–37, arguments de cohérence]. [Manuscrit M1, version du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/paper.pdf)

## L’étape utilisable au laboratoire

**Manuscrit.** Dans la construction du contre-exemple, le théorème 8.2 produit, sur chaque sous-espace fermé de dimension infinie de l’espace construit, des formes linéaires indexées par les branches d’un arbre binaire. Leurs restrictions sont séparées en norme par une constante positive qui peut dépendre du sous-espace. Pour distinguer deux branches, la preuve choisit un nœud de la première après leur divergence. Sur le vecteur associé à ce nœud, la première forme vaut au moins 1/2 et la seconde vaut zéro, grâce aux supports disjoints. Après transport du vecteur dans le sous-espace, l’écart reste au moins 3/8 avant normalisation. [M1, p. 29, théorème 8.2, p. 30–31, preuve et équations (41)–(42)]

**Laboratoire.** Dans la grille transposée de CYC-0037, une fois la moitié des colonnes lues dans l’ordre replié, un profil indique quelles clauses partiellement lues sont déjà satisfaites. Chaque profil est réalisable. Deux profils peuvent être distingués s’il existe une même continuation des lampes qui est acceptée depuis l’un et refusée depuis l’autre. [Preuve de CYC-0037, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Transfert et calcul.** Le vecteur du nœud suggère de tester une seule différence à la fois. Pour tester la clause ouverte numéro j, on met à zéro ses occurrences restantes, à un les futurs ports des autres clauses, puis on place après chaque port son complément. Toutes les fenêtres de trois lampes contiennent alors deux bits opposés. Le verdict sur le mot complet redonne exactement le bit j du profil. Une même liste de tests distingue donc simultanément tous les profils. Sur la grille d’ordre quatre, j’ai appliqué les huit continuations aux 256 profils et évalué directement les seize clauses et les fenêtres circulaires des 96 lampes. Les 2 048 évaluations ont rendu 256 signatures distinctes. [Grille et contrôles du laboratoire](../../../laboratoire/07_EXPERIMENTS/CYC-0037/experience.md)

**Verdict.** Le témoin attaché à un point de divergence explique et permet de rejouer le certificat de CYC-0037 pour cet ordre de lecture. La construction finie du cycle fournit déjà ce témoin. La borne vise le nombre de fonctions résiduelles à cette coupure et laisse ouverte la complexité d’un algorithme libre de changer l’ordre.

**Contrôles.** Lecture ciblée du texte paginé et contrôle visuel des pages PDF 2 et 31. La contre-lecture a distingué la cohérence requise au cas général de celle du cas de densité ℵ₁, et l’écart sur le vecteur transporté de l’écart après normalisation. Le calcul fini porte sur la grille indiquée. La consultation de l’index Lean fourni n’a livré aucune entrée au titre de M1. Cette lecture individuelle ne comprend ni compilation Lean ni audit indépendant de la preuve d’analyse fonctionnelle.

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages de démonstration de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/paper.pdf). Les repères entre crochets reprennent les entrées de la bibliographie. Les 17 travaux figurent dans [le relevé complet](../../../laboratoire/02_LITERATURE/independance-quotient-separable-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Spiros A. Argyros, Pandelis Dodos, Vassilis Kanellopoulos, *Unconditional families in Banach spaces* | 2008 | [2] · La proposition 16 transforme une suite basique inconditionnelle dans le dual en quotient séparable de dimension infinie. | à verser |
| Spiros A. Argyros, Jordi Lopez-Abad, Stevo Todorčević, *A class of Banach spaces with few non-strictly singular operators* | 2005 | [3] · Les §§2.3–2.4 inspirent le codage des supports par positions dans des clôtures ordinales finies cohérentes. | à verser |
| Aryeh Dvoretzky, *Some results on convex bodies and Banach spaces* | 1961 | [7] · Le lemme 3.2 utilise des sections euclidiennes de dimension finie. | à verser |
| Robert C. James, *A separable somewhat reflexive Banach space with nonseparable dual* | 1974 | [14] · L’arbre de paires du §8 reprend la séparation des formes du dual par les branches. | à verser |
| Edward Odell et Haskell P. Rosenthal, *A double-dual characterization of separable Banach spaces containing ℓ₁* | 1975 | [18] · Le passage à des limites de suites dans la topologie faible étoile permet de coder les formes avant l’échantillonnage. | à verser |
| S. A. Saxon et L. M. Sánchez Ruiz, *Barrelled countable enlargements and the bounding cardinal* | 1996 | [21] · Le critère de densité inférieure au cardinal de bornage permet de traiter la cohérence du cas de densité exactement ℵ₁. | à verser |
| Robert M. Solovay, *Real-valued measurable cardinals* | 1971 | [22] · Le théorème 7 préserve la mesurabilité à valeurs réelles dans l’extension par une algèbre de mesure. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-323/README.md`](../../../fiches/openai-math-323/README.md)
