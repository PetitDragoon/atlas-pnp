---
aliases:
  - "Résolution · Un algorithme à peine plus rapide que la recherche exhaustive peut-il prouver qu’une fonction exige de grands circuits ?"
origine: "laboratoire"
releve: "2026-12-01"
source: "fiches/2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md"
---

# Résolution · Un algorithme à peine plus rapide que la recherche exhaustive peut-il prouver qu’une fonction exige de grands circuits ?

Statut — Résultat publié (Williams, *Journal of the ACM* 61, 2014). Méthode reprise de la [[1 - Fiches de fond/06-williams|fiche 06]] du carnet ; statut face aux barrières tiré de la section 1 de l’article, lue par le bibliothécaire de la carte du 1er décembre 2026, non relue pour cette fiche.  
Relevé — 2026-12-01  
Mots-clés — Williams, ACC⁰, NEXP, algorithme SAT pour les circuits, hiérarchie en temps non déterministe, témoins succincts, NQP, Murray et Williams, non relativisant, non algébrisant, construction, contradiction, un gain algorithmique devient une borne inférieure  
Concepts — transfert, borne, barriere
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Comment un algorithme à peine plus rapide que la recherche exhaustive peut-il prouver qu’une fonction exige de grands circuits ?** En raisonnant par l’absurde. Si une classe de problèmes à temps exponentiel avait de petits circuits d’un type donné, ses longs témoins auraient des descriptions courtes par de tels circuits. Un algorithme qui décide un peu plus vite que l’exhaustif si un tel circuit a une entrée acceptée permettrait de vérifier ces témoins trop vite, ce qui contredit le théorème de hiérarchie en temps non déterministe.

**Que démontre Williams, et que dit-il des barrières ?** Qu’un langage de NEXP n’a pas de circuits ACC⁰ de taille polynomiale. Il écrit que la méthode évite « definitely » la relativisation et l’algébrisation, puisqu’il existe des oracles A avec NEXP^A ⊆ ACC^A. Pour les preuves naturelles, il reste prudent : on ne connaît pas de bon candidat de fonctions pseudo-aléatoires dans ACC⁰.

**Qu’est-ce qui manque pour aller jusqu’à P contre NP ?** Un langage difficile dans NP, et non dans NEXP ou NQP, et une borne contre les circuits booléens généraux, et non ACC⁰. Il faudrait pour cela un algorithme de satisfaisabilité plus rapide que l’exhaustif pour des circuits généraux.

## En mots simples

On veut prouver qu’une tâche difficile ne se résout pas avec de petits circuits d’une certaine forme. Au lieu de chercher une mesure de difficulté, on part d’un algorithme : une méthode un peu plus rapide que l’essai de toutes les entrées pour savoir si un tel circuit accepte quelque chose. Si la tâche avait de petits circuits, cet algorithme permettrait de résoudre trop vite des problèmes dont on sait, par un argument classique, qu’ils demandent beaucoup de temps. Ce serait absurde. Un petit progrès algorithmique se change ainsi en impossibilité.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — complexité et algorithmes (bornes inférieures de circuits)
- **Transformation** — remplacer la recherche d’une mesure de difficulté par la construction d’un algorithme de satisfaisabilité pour la classe de circuits visée, puis conclure par une hiérarchie en temps
- **Sphère d’accueil** — complexité et algorithmes (algorithmes de satisfaisabilité pour ACC⁰), logique et preuve (hiérarchie en temps non déterministe, diagonalisation)
- **Outil** — algorithme de satisfaisabilité pour ACC⁰ plus rapide que l’exhaustif d’un facteur superpolynomial, et théorème de hiérarchie en temps non déterministe — ancrage : « Un algorithme qui décide un peu plus vite que l’exhaustif si un tel circuit a une entrée acceptée permettrait de vérifier ces témoins trop vite, ce qui contredit le théorème de hiérarchie en temps non déterministe. »
- **Hypothèse qui rend l’outil applicable** — un gain algorithmique garanti dans le pire cas, pour toute la classe de circuits visée ; la classe difficile (NEXP) est assez grande pour que ses témoins aient des descriptions succinctes sous l’hypothèse de petits circuits — ancrage : « Si une classe de problèmes à temps exponentiel avait de petits circuits d’un type donné, ses longs témoins auraient des descriptions courtes par de tels circuits. »
- **Forme d’obstacle levé** — il fallait une borne contre une classe de circuits où aucune mesure combinatoire connue ne marchait, alors qu’on savait seulement accélérer un peu la recherche exhaustive — ancrage : « Comment un algorithme à peine plus rapide que la recherche exhaustive peut-il prouver qu’une fonction exige de grands circuits ? »
- **Ce que l’outil ne donne pas** — une borne pour un langage de NP contre des circuits généraux ; un statut clair face aux preuves naturelles
- **Rapport aux barrières** — relativisation : échappe (Williams, JACM 2014, section 1 « How do we avoid the barriers? » ; affirmé par les auteurs) ; preuves naturelles : échappe (même passage, « intuitivement », par la diagonalisation ; Williams, SICOMP 2016 ; discuté) ; algébrisation : échappe (même passage, oracle A avec NEXP^A ⊆ ACC^A attribué à une communication d’Aaronson ; affirmé par les auteurs)

## Comment la preuve marche

D’après la fiche 06 et la notice 4 de la carte :

1. Supposons que tout langage de NEXP ait des circuits ACC⁰ de taille polynomiale.
2. Alors certains très longs témoins d’un langage de NEXP se décrivent par de petits circuits ACC⁰.
3. L’algorithme de satisfaisabilité accéléré vérifie la cohérence de ces témoins plus vite que ne le permet la hiérarchie en temps non déterministe.
4. Contradiction : NEXP ⊄ ACC⁰.

Murray et Williams (2018) ont ensuite obtenu la séparation pour NQP, même avec une couche inférieure de portes à seuil. Selon Williams 2016, toute borne contre NEXP équivaut à une propriété constructible et utile, au sens des preuves naturelles, où seule la largeur de la propriété peut tomber.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de l’article de Williams et les emprunts explicités aux § 2–5 et dans les annexes A–C. Le lemme 4.2 nomme aussi Yates, dont la notice figure dans la référence de Björklund, Husfeldt et Koivisto. [Texte de Williams](https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf) · [Notice de Yates dans la bibliographie citée](https://www.cs.helsinki.fi/u/mkhkoivi/publications/sicomp-2009.pdf#page=18).

La [liste complète des 27 travaux](../../../laboratoire/02_LITERATURE/williams-bornes-acc-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Ryan Williams, *Improving Exhaustive Search Implies Superpolynomial Lower Bounds* | 2013 | § 3 et 5. Le schéma reliant satisfaisabilité et bornes, puis les témoins succincts, sont repris et renforcés. | à verser |
| Russell Impagliazzo, Valentine Kabanets et Avi Wigderson, *In Search of an Easy Witness: Exponential Time vs. Probabilistic Polynomial Time* | 2002 | Th. 5.2–5.3. Sous l’hypothèse des petits circuits, les longs témoins ont une description succincte. | à verser |
| Lance Fortnow, Richard J. Lipton, Dieter van Melkebeek et Anastasios Viglas, *Time-Space Lower Bounds for Satisfiability* | 2005 | Th. 3.3. Autre source de la réduction à des clauses calculables localement avec le contrôle de longueur nécessaire. | à verser |
| Joel Seiferas, Michael Fischer et Albert Meyer, *Separating Nondeterministic Time Complexity Classes* | 1978 | § 3. La hiérarchie en temps non déterministe interdit la simulation trop rapide. | à verser |
| Richard Beigel et Jun Tarui, *On ACC* | 1994 | Lemme 4.1 et annexe A. Les polynômes amplifiant le module permettent d’absorber les étages de portes modulaires. | à verser |
| Eric Allender et Vivek Gore, *On Strong Separations from AC⁰* | 1991 | Lemme 4.1 et annexe A. La construction uniforme réordonne les portes pour obtenir la représentation symétrique dans le temps annoncé. | à verser |
| Andreas Björklund, Thore Husfeldt et Mikko Koivisto, *Set Partitioning via Inclusion–Exclusion* | 2009 | Lemme 4.2, première preuve. Le § 2.2 expose l’algorithme de Yates pour sommer simultanément sur tous les sous-ensembles. | à verser |
| Don Coppersmith, *Rapid Multiplication of Rectangular Matrices* | 1982 | Lemme 4.3 et annexe C. Le produit rectangulaire évalue en bloc le circuit symétrique dans la deuxième preuve. | à verser |

## Ce qui avait échoué avant

- Les méthodes combinatoires de bornes inférieures, efficaces contre AC⁰ et AC⁰[p], ne traitaient pas les portes modulo un entier composé : voir la [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]], où l’approximation de Razborov et Smolensky s’arrête de mémoire à ce point. C’est un échec de méthode, pas une impossibilité démontrée.
- Le statut de la barrière des preuves naturelles dans ACC⁰ est lui-même incertain : faute de fonctions pseudo-aléatoires connues dans ACC⁰, la barrière n’y est peut-être pas réelle (Williams, section 1 ; billet d’Aaronson, 2010).

## Sources

- R. Williams, « Nonuniform ACC Circuit Lower Bounds », *Journal of the ACM* 61(1), 2014, section 1 `[lu]` par le bibliothécaire de la carte, non relu ici ; [texte](https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf).
- R. Williams, SICOMP 2016 (arXiv 1212.1891) ; C. Murray et R. Williams 2018 ; billet d’Aaronson 2010 `[résumé seulement]`.
- Carte de la revue : [transformations et barrières](../../../laboratoire/02_LITERATURE/transformations-et-barrieres/2026-12-01-carte.md), argument 4 ; [[1 - Fiches de fond/06-williams|fiche 06 du carnet]].

## Liaisons

- prolonge : [[1 - Fiches de fond/06-williams|Comment accélérer SAT donne une borne inférieure de circuits]] (complète par le rapport aux barrières la séparation décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md`](../../../fiches/2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md)
