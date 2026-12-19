---
aliases:
  - "Résolution · Peut-on compter les solutions d’une formule à clauses courtes en temps sous-exponentiel ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-resolution-eth-par-deformation-et-interpolation.md"
---

# Résolution · Peut-on compter les solutions d’une formule à clauses courtes en temps sous-exponentiel ?

Statut — Résultat annoncé (prépublication d’OpenAI, révisée le 25 octobre 2026), non vérifié par un mathématicien. Énoncé Lean lu, compilation présumée par l’éditeur, non rejouée. Introduction et section 2 du manuscrit lues par un agent Claude le 29 novembre 2026 ; annexes non lues pour cette fiche, sauf ce qu’en rapporte la [[3 - Veille OpenAI Math/openai-math-378|fiche 378]].  
Relevé — 2026-11-29  
Mots-clés — ETH, SETH, hypothèse du temps exponentiel, #SAT, comptage exact, k-CNF, espace polynomial, déformation polynomiale, interpolation, coefficients de Taylor, partition équilibrée, mesures entières partagées, sparsification, tests de parité, équations creuses sur F₂, algébrisation, décomposition, découper malgré des liens partout  
Concepts — transfert, comptage, asymptotique, decision
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Comment compter exactement les solutions d’une formule dont les contraintes courtes relient toutes les variables, sans payer un facteur exponentiel en le nombre de variables ?** En déformant le comptage. On le remplace par un polynôme en un paramètre, qui vaut le compte cherché en zéro. En quelques valeurs choisies du paramètre, chaque contrainte ne dépend des autres groupes de variables que par quelques mesures entières partagées. On compte alors groupe par groupe en ces points, puis on retrouve la valeur en zéro par interpolation.

**Comment le manuscrit d’OpenAI réfute-t-il l’hypothèse du temps exponentiel ?** Son théorème 1.1 compte exactement les affectations satisfaisantes d’une k-CNF, pour k fixé, en (n+m)^{O_k(1)}·2^{O_k(n log log n/√log n)} opérations et en espace polynomial ; à densité bornée, l’exposant est O(n/√log n). Pour k = 3, tester si le compte est positif décide 3-SAT en temps 2^{o(n)}, alors qu’ETH affirme 2^{Ω(n)}. L’introduction dit réfuter aussi SETH, Gap-ETH, NSETH et ETH pour le comptage.

**Pourquoi n’en tire-t-on pas un algorithme sous-exponentiel pour tout problème de NP ?** Un temps 2^{o(n)} ne se transporte pas par les réductions polynomiales générales : il faudrait 2^{n^{o(1)}}. Le résultat exige aussi une largeur de clause fixée ; l’hypothèse sur CNF-SAT de largeur quelconque n’est pas réfutée.

## En mots simples

On veut compter toutes les solutions d’une formule dont les contraintes relient de proche en proche toutes les variables. Découper les variables en groupes échoue, car trop de contraintes traversent les frontières. La solution déforme le problème : on le fait dépendre d’un paramètre, de sorte qu’en quelques valeurs bien choisies chaque contrainte ne voie les autres groupes qu’à travers quelques mesures entières. Pour ces valeurs, on compte chaque groupe séparément et on combine les résultats. La réponse cherchée, qui correspond à la valeur nulle du paramètre, s’obtient enfin par interpolation à partir de ces valeurs.

## Ce qui a débloqué

- **Familles** — algébrisation, décomposition
- **Sphère de départ** — complexité et algorithmes (satisfaisabilité et comptage exact)
- **Transformation** — remplacer le compte par un polynôme H(T) tel que H(0) = #F, où chaque occurrence de variable est remplacée par une forme linéaire déformée ; aux points choisis t = 1, …, Q, la dépendance entre groupes passe par au plus 2τn mesures entières
- **Sphère d’accueil** — algèbre (polynômes, interpolation, équations creuses sur F₂), combinatoire et graphes (partition équilibrée des variables, codes de Tanner pour les tests de parité)
- **Outil** — conception « (r, τ, D) » qui partage les variables en r groupes d’au plus 2n/r éléments ; évaluation de H(t) en énumérant les uplets de mesures puis, pour chacun, les affectations de chaque groupe ; calcul des coefficients de Taylor locaux aux points t = 1, …, Q par inclusion-exclusion, puis interpolation d’Hermite pour retrouver H(0) ; pour la densité quelconque, sparsification en feuilles disjointes, tests de parité et polynômes de type Beigel–Tarui — ancrage : « L’inclusion-exclusion calcule les coefficients de Taylor locaux aux points 1, …, Q ; l’interpolation d’Hermite en tire H(0) (sous-section « interpolation »). »
- **Hypothèse qui rend l’outil applicable** — largeur de clause k fixée et occurrences bornées après réduction, si bien que le degré de H est O(nR) ; le coût est le produit des trois termes : données de Taylor, (2D+1)^{2τn} mesures et 2^{2n/r} pour un groupe, que le choix r ≈ √log n/(log log n)², Q ≈ log n/log log n, R ≈ √log n rend tous sous-exponentiels — ancrage : « Le coût est le produit des données de Taylor, des (2D+1)^{2τn} uplets de mesures et des 2^{2n/r} affectations d’un groupe, et le choix conjoint r ≈ √log n/(log log n)², Q ≈ log n/log log n, R ≈ √log n rend les trois facteurs sous-exponentiels. »
- **Forme d’obstacle levé** — il fallait découper une formule dont les contraintes traversent toutes les frontières, alors qu’on savait seulement découper quand peu de contraintes les traversent — ancrage : « Découper les variables en groupes échoue, car trop de contraintes traversent les frontières. La solution déforme le problème : on le fait dépendre d’un paramètre, de sorte qu’en quelques valeurs bien choisies chaque contrainte ne voie les autres groupes qu’à travers quelques mesures entières. »
- **Ce que l’outil ne donne pas** — un temps polynomial ; une accélération pour les problèmes de NP en général ; la largeur de clause quelconque
- **Rapport aux barrières** — relativisation : sans objet (algorithme ; le corollaire 1.4 sur les circuits n’est pas analysé ici) ; preuves naturelles : sans objet ; algébrisation : sans objet

## Comment la preuve marche

D’après la section 2 du manuscrit, aperçu du cas à densité bornée (chaque clause a au plus trois littéraux, chaque variable au plus trois occurrences) :

1. Le compte est la somme, sur les affectations, du produit des polynômes de clauses Φ_e, de degré total au plus 3n (sous-section « encoding »).
2. Chaque occurrence X_v dans la clause e devient une forme linéaire ⟨P_{e,v}(T), X⟩ avec P(0) = e_v et deg P ≤ R : on obtient H(T), avec H(0) = #F et deg H ≤ 3nR (sous-section « deformation »).
3. Une conception (r, τ, D) répartit les variables en r groupes, chaque clause étant rattachée à un groupe. Les autres groupes n’interviennent que par au plus 2τn mesures entières y = Cx, de coefficients bornés par D (sous-section « separation »).
4. Pour t fixé, H(t) s’obtient en énumérant les uplets y, en sommant dans chaque groupe sur ses affectations compatibles, puis en multipliant sur les groupes. Seules l’affectation courante et des sommes partielles sont gardées : l’espace est polynomial.
5. L’inclusion-exclusion calcule les coefficients de Taylor locaux aux points 1, …, Q ; l’interpolation d’Hermite en tire H(0) (sous-section « interpolation »). Le terme dominant du coût est 2^{2n/r}, d’où n(log log n)²/√log n dans cet aperçu. Le coût est le produit des données de Taylor, des (2D+1)^{2τn} uplets de mesures et des 2^{2n/r} affectations d’un groupe, et le choix conjoint r ≈ √log n/(log log n)², Q ≈ log n/log log n, R ≈ √log n rend les trois facteurs sous-exponentiels.

L’exposant plus fin O(n/√log n) à densité bornée vient d’une contraction des tables de clauses avec des contraintes d’égalité, prouvée en annexe D (rapportée par la fiche 378). La densité quelconque passe par la sparsification puis par le comptage des zéros communs de O(n) équations creuses sur F₂ (théorème d’aperçu sur les polynômes creux, section 2.9).

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit révisé le 25 octobre, les passages sur les antécédents de la construction, les preuves du comptage et de ses corollaires, et leurs annexes. [Texte et bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex) · [Annexe de contraction](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex).

La [liste complète des 29 travaux](../../../laboratoire/02_LITERATURE/eth-deformation-interpolation-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Holger Dell, Thore Husfeldt, Dániel Marx, Nina Taslaman et Martin Wahlén, *Exponential Time Complexity of the Permanent and the Tutte Polynomial* | 2014 | Réduction à densité bornée et annexe de sparsification. Le branchement disjoint conserve le compte exact. | à verser |
| Vishwas Bhargava, Sumanta Ghosh, Mrinal Kumar et Chandra Kanta Mohapatra, *Fast, Algebraic Multivariate Multipoint Evaluation in Small Characteristic and Applications* | 2023 | § 1. Le principe de récupération par dérivées de Hasse et interpolation d’Hermite restitue la valeur visée à partir des coefficients locaux. | à verser |
| Michael Sipser et Daniel A. Spielman, *Expander Codes* | 1996 | Construction des tests de parité. L’expansion du graphe et la distance du code local forcent un grand support des violations résiduelles. | à verser |
| Prabhakar Raghavan, *Probabilistic Construction of Deterministic Algorithms: Approximating Packing Integer Programs* | 1988 | Choix des tests complémentaires et annexe D. Des espérances conditionnelles déterminisent des choix dont la moyenne est contrôlée. | à verser |
| Richard Beigel et Jun Tarui, *On ACC* | 1994 | Lemme sur l’indicatrice de parité. Le complément du polynôme d’amplification du module détecte les valeurs paires. | à verser |
| Joachim von zur Gathen et Jürgen Gerhard, *Modern Computer Algebra* | 2013 | Annexe D. Le calcul dans les séries tronquées et l’interpolation multipoint permettent la contraction aux précisions requises. | à verser |
| Ryan Williams, *Improving Exhaustive Search Implies Superpolynomial Lower Bounds* | 2013 | Corollaires sur les circuits. L’implication du théorème 6.1 et l’argument des circuits témoins convertissent l’accélération en borne. | à verser |

## Ce qui avait échoué avant

- Comptage exact pour k ≥ 3 fixé : 2^{n − Ω(n/k)} fois un polynôme. Décision : Schöning (2 − 2/k)^n, PPSZ et ses variantes, environ 1,307^n pour 3-SAT. Toutes ces bornes sont exponentielles : tentatives arrêtées, pas impossibilités.
- Résolution régulière : les auteurs notent qu’il n’y a pas de conflit avec ses bornes inférieures exponentielles inconditionnelles. Ces bornes portent sur un système de preuve, pas sur les algorithmes.
- Lignée algébrique citée : Williams (découper et lister), Koivisto, Scott et Sorkin, Björklund, Björklund–Kaski–Williams, Kopparty–Saraf–Yekhanin.

## Corrections

- 3 décembre 2026 : le champ « Hypothèse » n’avait aucune phrase du corps pour l’ancrer (repasse GPT, lot 56). L’auteur de la fiche ajoute à l’étape 5 la phrase sur le choix conjoint des paramètres, tirée de la section 2 du manuscrit, comme le champ le disait déjà, et ancre le champ sur elle.

- 2 décembre 2026 : deux imprécisions signalées par la repasse GPT et corrigées par l’auteur de la fiche après la mesure de l’évaluation. La séparation par mesures entières vaut aux points choisis t = 1, …, Q, et non pour toute valeur non nulle du paramètre. L’inclusion-exclusion calcule des coefficients de Taylor locaux ; c’est l’interpolation d’Hermite qui restitue H(0).

## Sources

- OpenAI, *The Exponential Time Hypothesis is False*, révision du 25 octobre 2026, dépôt `openai/math`, révision 3344da59 ; [TeX principal](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex), résumé, section 1 et section 2 jusqu’à 2.9 `[lu]` par un agent ; sections 3 et suivantes et annexes `[résumé seulement]`.
- Fiche de famille : [[3 - Veille OpenAI Math/openai-math-378|famille 378]], qui a lu le théorème 1.1, la proposition 6.4 et les annexes C.1 et D, et l’énoncé Lean.
- Fiches du carnet : [[1 - Fiches de fond/11-sat-sous-exponentiel|fiche 11, comptage de SAT en temps sous-exponentiel]], [[1 - Fiches de fond/08-comptage-bornes|fiche 08, du comptage à une borne]].

## Liaisons

- s'appuie sur : [[3 - Veille OpenAI Math/openai-math-378|Famille 378 — Compter les solutions de SAT et conserver leur multiplicité après projection]] (s’appuie sur l’énoncé, les annexes et le contrôle Lean de)
- prolonge : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (complète par le mécanisme de déformation et d’interpolation)
- précise : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (borne, pour les formules à clauses de largeur fixée, le coût du comptage par groupes reliés par quelques mesures partagées que demande)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-resolution-eth-par-deformation-et-interpolation.md`](../../../fiches/2026-11-29-resolution-eth-par-deformation-et-interpolation.md)
