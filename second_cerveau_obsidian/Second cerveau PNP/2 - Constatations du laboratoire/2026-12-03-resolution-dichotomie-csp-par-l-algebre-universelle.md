---
aliases:
  - "Résolution · Tout problème de contraintes à gabarit fini est-il soit polynomial, soit NP-complet ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-dichotomie-csp-par-l-algebre-universelle.md"
---

# Résolution · Tout problème de contraintes à gabarit fini est-il soit polynomial, soit NP-complet ?

Statut — Résultat publié (Bulatov, FOCS 2017 ; Zhuk, FOCS 2017 et *Journal of the ACM* 2020). Introduction et aperçu de l’algorithme de Zhuk (arXiv 1704.01914, version 11, p. 1-5) lus par un agent Claude le 3 décembre 2026 ; Bulatov connu par son résumé arXiv et par la comparaison qu’en fait Zhuk ; cadre algébrique lu dans Krokhin et Opršal 2022 et dans Wigderson 2019.  
Relevé — 2026-12-03  
Mots-clés — dichotomie des CSP, conjecture de Feder et Vardi, Bulatov, Zhuk, polymorphismes, opération faiblement presque unanime, WNU, opération de Taylor, algèbre universelle, cœur, sous-univers absorbant, central, polynomialement complet, linéaire, cohérence par cycles, élimination de Gauss, Maróti et McKenzie, théorème de Schaefer, Ladner, algébrisation, réduction, classer une infinité de problèmes d’un coup  
Concepts — transfert, decision, modele

## Questions et réponses

**Comment classer d’un seul coup une infinité de problèmes de contraintes, chacun facile ou difficile, sans en laisser un seul dans l’entre-deux ?** En attachant à chaque gabarit l’ensemble des opérations qui préservent toutes ses relations, ses polymorphismes. Les réductions par gadgets entre problèmes se lisent alors comme des inclusions entre ces ensembles, et la difficulté devient une propriété algébrique. S’il manque une certaine symétrie, le problème est NP-complet par une réduction déjà connue. Si elle existe, il faut un algorithme qui marche pour tous les gabarits qui l’ont, et c’est ce que Bulatov et Zhuk ont construit.

**Que démontrent Bulatov et Zhuk ?** La conjecture de Feder et Vardi : pour un ensemble fini Γ de relations sur un domaine fini, CSP(Γ) est polynomial s’il existe une opération faiblement presque unanime (WNU) qui préserve Γ, et NP-complet sinon (Zhuk, théorème 1.4, p. 3). Le côté difficile découle de Maróti et McKenzie (théorème 1.3, p. 3) ; l’apport est l’algorithme pour le côté facile.

**Quand cette méthode cesse-t-elle de s’appliquer ?** Dès qu’on passe aux problèmes à promesse : leurs polymorphismes ne se composent plus, si bien que la théorie structurelle de l’algèbre universelle ne semble pas applicable (Krokhin et Opršal, p. 3 et p. 12). Seule la correspondance entre réductions et applications entre ensembles de polymorphismes survit (théorème 2.20). L’algorithme de Zhuk exige aussi un langage fini (p. 3).

## En mots simples

Un problème de contraintes demande d’attribuer des valeurs à des variables en respectant des règles, toutes prises dans une liste fixée à l’avance. On voulait savoir, pour chaque liste possible, si le problème est facile ou difficile, sans cas intermédiaire. Examiner les listes une à une ne finit jamais. La solution regarde plutôt les façons de combiner plusieurs solutions en une nouvelle solution : plus une liste admet de combinaisons de ce genre, plus elle est facile. L’absence d’une combinaison précise suffit à rendre le problème difficile. Sa présence donne de la structure à chaque domaine de valeurs : on peut soit le rétrécir sans perdre de solution, soit le ramener à des équations linéaires, et un algorithme récursif exploite ces deux issues.

## Ce qui a débloqué

- **Familles** — algébrisation, réduction
- **Sphère de départ** — complexité et algorithmes (problèmes de satisfaction de contraintes à gabarit fixé)
- **Transformation** — remplacer chaque langage de contraintes par l’algèbre de ses polymorphismes, de sorte que les réductions par gadgets deviennent des relations entre algèbres et que la frontière de complexité devienne l’existence d’une identité (faiblement presque unanime)
- **Sphère d’accueil** — algèbre (algèbre universelle : polymorphismes, clones, identités de mineurs, sous-univers ; algèbre linéaire sur les corps premiers)
- **Outil** — chez Zhuk : tout domaine muni d’une WNU possède un sous-ensemble fort propre de l’un de trois types (absorbant, central, polynomialement complet) ou une équivalence modulo laquelle il est un produit de corps premiers (théorème 5.1) ; une cohérence suffisante garantit qu’on ne perd pas toutes les solutions en réduisant le domaine (théorèmes 5.5 et 5.6) ; dans le cas linéaire, l’élimination de Gauss et des appels récursifs sur des domaines plus petits (théorème 5.7) — ancrage : « Sa présence donne de la structure à chaque domaine de valeurs : on peut soit le rétrécir sans perdre de solution, soit le ramener à des équations linéaires, et un algorithme récursif exploite ces deux issues. »
- **Hypothèse qui rend l’outil applicable** — domaine fini, langage fini, réduit à un cœur auquel on ajoute les relations unaires singletons, ce qui ne change pas la complexité (théorèmes 1.1 et 1.2, p. 2) ; la WNU peut alors être supposée idempotente — ancrage : « pour un ensemble fini Γ de relations sur un domaine fini »
- **Forme d’obstacle levé** — il fallait trancher pour une infinité de problèmes à la fois, alors qu’on savait seulement classer des familles particulières (deux valeurs, trois valeurs, graphes non orientés) et qu’en général des problèmes intermédiaires existent si P ≠ NP — ancrage : « Examiner les listes une à une ne finit jamais. »
- **Ce que l’outil ne donne pas** — une séparation de P et de NP : le théorème classe des problèmes relativement à NP ; un algorithme pour les langages infinis chez Zhuk (celui de Bulatov les traite, p. 3) ; une classification des problèmes à promesse, ni la structure algébrique qui l’aurait permise (Krokhin et Opršal, p. 3, p. 12, p. 21) ; des algorithmes d’un type « infini » (relaxations) : ceux de Bulatov et de Zhuk sont « very finite » (Krokhin et Opršal, p. 15)
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (classification de problèmes, ni borne inférieure ni séparation de classes)

## Comment la preuve marche

1. Réductions (Zhuk, p. 2) : un endomorphisme ramène CSP(Γ) à CSP(f(Γ)) (théorème 1.1) ; on se ramène à un cœur et l’on ajoute les constantes (théorème 1.2).
2. Forme algébrique de la conjecture (p. 2) : grâce à Maróti et McKenzie, l’existence d’une WNU, opération telle que f(y,x,…,x) = f(x,y,x,…,x) = ⋯ = f(x,…,x,y), sépare les deux cas.
3. Côté difficile (théorème 1.3, p. 3) : sans WNU, CSP(Γ) est NP-complet. Krokhin et Opršal (p. 21) notent que cette partie est « easy and has long been known » ; elle équivaut à une application des polymorphismes vers les projections, c’est-à-dire à une réduction par gadgets depuis 3-SAT.
4. Côté facile, aperçu de l’algorithme (§ 2, p. 3-5) : imposer une cohérence par cycles et l’irréductibilité ; tant qu’un domaine a un sous-ensemble fort propre, le restreindre (les solutions survivent) ; sinon, quotienter chaque domaine par une équivalence qui le rend produit de corps premiers. Les relations deviennent alors des sous-espaces affines.
5. Cas linéaire (p. 4) : on calcule par Gauss l’espace B des solutions du problème quotient, qui contient l’espace A cherché ; on teste un point de B par un appel récursif sur des domaines plus petits ; s’il échoue, on affaiblit l’instance jusqu’à une hyperplan de B, dont on apprend l’équation par p·h + 1 requêtes récursives ; on itère jusqu’à B = A.
6. Exemple traité dans l’article : un système d’équations dans ℤ/4ℤ, préservé par la WNU x₁ + ⋯ + x₅ mod 4 (p. 4-5).
7. Bulatov (p. 3 de Zhuk) : un algorithme « significantly different », qui combine l’algorithme des peu de sous-puissances et une astuce de Maróti.

`[Inférence]` La traduction en algèbre ne donne pas l’algorithme ; elle dit où le chercher. Elle a rendu le problème accessible aux algébristes, ce que Krokhin et Opršal décrivent comme une traduction complète en algèbre universelle (p. 3).

## Travaux antérieurs employés

Liste établie d’après l’introduction de Zhuk (p. 1-3), qui ne cite que les travaux dont l’énoncé sert à la preuve, complétée par Krokhin et Opršal (§ 1 et § 2.2.4). Les attributions par numéro de référence de Zhuk n’ont pas été recoupées avec sa bibliographie.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| T. Feder et M. Y. Vardi, *The computational structure of monotone monadic SNP and constraint satisfaction* | 1998 | Énoncé de la conjecture (Zhuk, réf. [29]) | à verser |
| T. J. Schaefer, *The complexity of satisfiability problems* | 1978 | Cas à deux valeurs (réf. [54]) | [[2 - Constatations du laboratoire/2026-11-29-symetries-des-contraintes-du-carnet\|symétries des contraintes du carnet]] |
| P. Jeavons, D. Cohen et M. Gyssens, *Closure properties of constraints* | 1997 | Introduisent les polymorphismes pour les CSP (Krokhin et Opršal, § 2.2.4) | à verser |
| A. Bulatov, P. Jeavons et A. Krokhin, *Classifying the complexity of constraints using finite algebras* | 2005 | Approche algébrique, ajout des constantes à un cœur (théorème 1.2, réf. [17] présumée) | à verser |
| M. Maróti et R. McKenzie, *Existence theorems for weakly symmetric operations* | 2008 | Forme WNU de la conjecture et côté difficile (théorème 1.3, réf. [47]) | à verser |
| A. Bulatov, dichotomie sur un domaine à trois éléments | 2006 | Cas particulier antérieur (réf. [19]) | à verser |
| P. Hell et J. Nešetřil, *On the complexity of H-coloring* | 1990 | Cas des graphes non orientés (réf. [34] présumée) | à verser |
| L. Barto, M. Kozik et T. Niven, graphes orientés sans source ni puits | 2009 | Cas particulier antérieur (réf. [4] présumée) | non versé : cas particulier |
| P. Idziak, P. Marković, R. McKenzie, M. Valeriote et R. Willard, *Tractability and learnability arising from algebras with few subpowers* | 2010 | Ingrédient de l’algorithme de Bulatov (réf. [35]) | à verser |
| L. Barto, A. Krokhin et R. Willard, *Polymorphisms, and how to use them* | 2017 | Exposé de l’approche algébrique cité par Wigderson | à verser |

## Ce qui avait échoué avant

- **Résultats partiels, pas des échecs.** Schaefer (deux valeurs), Hell et Nešetřil (graphes), Bulatov (trois valeurs), Barto, Kozik et Niven (graphes orientés sans source ni puits), les algorithmes de largeur bornée et des peu de sous-puissances : chacun couvrait une sous-classe (Zhuk, p. 2-3 ; Krokhin et Opršal, p. 17).
- **Le théorème de Ladner** interdit de croire la dichotomie automatique : si P ≠ NP, NP contient des problèmes intermédiaires (Wigderson, p. 41). La conjecture affirmait que les CSP à gabarit fini les évitent.
- **Rafiey, Kinne et Feder** ont aussi annoncé une preuve en 2017 (Wigderson, p. 41) `[résumé seulement]` ; statut non vérifié ici.

## Ce qui se transporte et ce qui ne se transporte pas

- **Se transporte** : la correspondance entre réductions par gadgets et applications entre ensembles de polymorphismes, devenue le théorème 2.20 de Krokhin et Opršal pour les problèmes à promesse (p. 12). C’est l’outil du carnet dans les cycles 78 à 83.
- **Ne se transporte pas** : la théorie structurelle (sous-univers absorbants, centraux, linéaires), parce que les polymorphismes d’un gabarit à promesse ne se composent pas (p. 12). Krokhin et Opršal ajoutent qu’on ne peut pas encore conjecturer une dichotomie pour les problèmes à promesse (p. 3) et que la difficulté y est au moins aussi dure à comprendre que la facilité (p. 21).
- `[Inférence]` Pour le carnet, la leçon est double. La traduction en algèbre a réussi parce que les objets associés aux problèmes formaient une structure close par composition ; quand cette clôture manque, il faut d’autres invariants (choix borné, topologie, influence), ce que le carnet fait pour le cas nº 16.

## Sources

- D. Zhuk, « A Proof of the CSP Dichotomy Conjecture », [arXiv 1704.01914](https://arxiv.org/abs/1704.01914), version 11 du 2 octobre 2020 (« the final version »), résumé, § 1 et § 2, théorèmes 1.1 à 1.4, p. 1-5 `[lu]` (texte extrait de la copie en cache de l’outil de consultation web) ; parution dans le *Journal of the ACM* 67 (5), 2020 `[de mémoire]`, référence de revue à vérifier.
- A. A. Bulatov, « A dichotomy theorem for nonuniform CSPs », [arXiv 1703.03021](https://arxiv.org/abs/1703.03021), FOCS 2017 `[résumé seulement]`.
- A. Krokhin et J. Opršal, « An invitation to the promise constraint satisfaction problem », [arXiv 2208.13538](https://arxiv.org/abs/2208.13538), *ACM SIGLOG News* 9 (3), 2022, p. 1-3, 11-12, 15, 17, 21, théorème 2.20 `[lu]` (PDF de la bibliothèque du carnet, extraction de texte).
- A. Wigderson, *Mathematics and Computation*, version en ligne du 6 août 2019, § 4.3.1, conjecture 4.2 et théorème 4.3, p. 40-41 `[lu]` (PDF de la bibliothèque du carnet, extraction de texte).
- Feder et Vardi 1998 ; Jeavons, Cohen et Gyssens 1997 ; Bulatov, Jeavons et Krokhin 2005 ; Maróti et McKenzie 2008 ; Hell et Nešetřil 1990 ; Barto, Kozik et Niven 2009 ; Idziak et al. 2010 ; Barto, Krokhin et Willard 2017 ; Ladner 1975 ; Rafiey, Kinne et Feder 2017 `[résumé seulement]`, par les sources ci-dessus.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "dichotomie CSP"` : l’[[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|état de l’art des quatre pistes]] et les [[2 - Constatations du laboratoire/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art|problèmes à promesse booléens]]. `"Bulatov Zhuk"` : les quatre pistes. `"polymorphisme Taylor"` : le blocage du point d’appui, les fiches du cas nº 16 (3 décembre), la fiche d’influence bornée. `"faiblement presque unanime"` : les quatre pistes.
- `mots_sens.py` sur « comment savoir si un problème de contraintes sur un domaine fini est facile ou NP-complet » et « algèbre universelle, polymorphismes et complexité » : la piste 1 des quatre pistes, les [[2 - Constatations du laboratoire/2026-11-29-symetries-des-contraintes-du-carnet|symétries des contraintes du carnet]], le [[2 - Constatations du laboratoire/2026-11-29-un-couple-a-promesse-classe-difficile|couple à promesse (R, NAE₄)]], la bibliothèque transversale.
- Lues : les symétries des contraintes (en entier), la piste 1 des quatre pistes, les questions et la section des résultats 2024-2026 des problèmes à promesse, le début du couple (R, NAE₄) ; liste des cycles 78 à 83 par `labo.py cycles`.
- Bilan : le carnet connaissait l’énoncé de la dichotomie (théorème 1.4 de Zhuk, cité par la piste 1) et l’employait comme toile de fond des cycles sur les promesses. Il ne disait pas comment la preuve marche, ni pourquoi sa partie algébrique ne passe pas aux promesses. Aucune fiche de résolution n’existait.

## Autres questions

**Pourquoi l’absence d’une seule symétrie suffit-elle à rendre un problème de contraintes difficile ?** Parce que les polymorphismes d’un tel gabarit se comportent alors comme des projections, qui ne combinent rien. Cela équivaut à une réduction par gadgets depuis 3-SAT. Cette moitié de la dichotomie était connue bien avant 2017.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-29-symetries-des-contraintes-du-carnet|Le carnet a-t-il réussi grâce au type de contrainte ou à la forme de l’instance ?]] (généralise en dichotomie sur tout domaine fini le théorème de Schaefer présenté dans)
- précise : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|Quelle transformation du problème choisir ? État de l’art de quatre pistes]] (précise pourquoi seul le théorème des gadgets et des homomorphismes de minions passe aux promesses, faute de composition des polymorphismes, dans)
- éclaire : [[2 - Constatations du laboratoire/2026-11-29-un-couple-a-promesse-classe-difficile|Le couple à promesse (R, NAE₄) est-il facile ou difficile ?]] (éclaire le cadre sans promesse dont le couple (R, NAE₄) hérite ses outils dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-dichotomie-csp-par-l-algebre-universelle.md`](../../../fiches/2026-12-03-resolution-dichotomie-csp-par-l-algebre-universelle.md)
