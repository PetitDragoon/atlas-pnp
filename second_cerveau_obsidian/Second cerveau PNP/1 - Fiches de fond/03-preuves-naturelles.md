---
aliases:
  - "Pourquoi une propriété fréquente des tables de vérité peut échouer"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/03-preuves-naturelles.md"
---

# Pourquoi une propriété fréquente des tables de vérité peut échouer
Statut — Théorème conditionnel publié en 1997
Relevé — 2026-11-27
Mots-clés — preuves naturelles, Razborov, Rudich, pseudo-aléatoire, circuits, densité, P/poly, logique, combinatoire
Concepts — borne, barriere, comptage, uniforme
Repasse — 2026-11-29, Claude (agent de repasse 1) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Pourquoi une propriété des fonctions booléennes, facile à tester sur la table de vérité et vraie pour une bonne part des fonctions, ne peut-elle pas servir à montrer qu’une fonction exige de grands circuits ?** Une telle propriété contient une partie reconnaissable en temps polynomial en la longueur de la table et satisfaite par une fraction au moins inverse-polynomiale des tables. Sous une hypothèse forte sur l’existence de générateurs pseudo-aléatoires difficiles à distinguer, elle ne peut pas, en plus, exclure toutes les familles de circuits de taille polynomiale. La conclusion porte sur cette stratégie de bornes de circuits généraux et dépend de l’hypothèse cryptographique.

**Quelle densité et quel temps de reconnaissance entrent dans la barrière des preuves naturelles ?** Pour une table de longueur N = 2ⁿ, une sous-propriété doit être reconnaissable en temps polynomial en N et couvrir au moins 1/Nᶜ des tables pour une constante c.

**Sous quelle hypothèse une telle propriété échoue-t-elle contre P/poly ?** Sous l’hypothèse de générateurs pseudo-aléatoires suffisamment difficiles à distinguer, elle ne peut en plus exclure toutes les familles de circuits polynomiaux à toutes les longueurs sauf un nombre fini.

## En mots simples

On voudrait montrer qu’une fonction précise demande de très grands circuits en exhibant une propriété que n’a aucune fonction calculable par de petits circuits. Les propriétés qu’on sait manier sont souvent faciles à tester sur la table complète de la fonction et vraies pour une large part des fonctions. Le théorème dit qu’une propriété qui réunit ces deux qualités ne peut pas, en plus, écarter toutes les fonctions calculables par de petits circuits, si certains générateurs de bits d’apparence aléatoire existent. L’obstacle porte sur la forme de l’argument et non sur une fonction particulière. Sous cette hypothèse, une preuve de ce genre doit renoncer à l’une des trois qualités : test rapide, propriété fréquente ou exclusion de tous les petits circuits.

## Ce qui manquait

Il fallait une propriété des tables de vérité de longueur N = 2ⁿ qui exclue toutes les familles de circuits de taille polynomiale en n, à toutes les longueurs sauf un nombre fini. Sous l’hypothèse de générateurs pseudo-aléatoires suffisamment difficiles à distinguer, aucune propriété ne le peut si elle contient une sous-propriété reconnaissable en temps polynomial en N et satisfaite par au moins 1/Nᶜ des tables. Les deux seuils sont donc le temps polynomial en N et la densité 1/Nᶜ, pour une constante c indépendante de n. [Article original](https://doi.org/10.1006/jcss.1997.1494)

- Familles : logique, combinatoire · sphère de départ : complexité et algorithmes (bornes inférieures de circuits généraux) · sphère visée : complexité et algorithmes (propriétés des tables de vérité qui échappent à l’un des trois critères)

## Résultat

Pour une fonction booléenne à n entrées, la table de vérité contient N = 2ⁿ bits. Razborov et Rudich demandent qu’une propriété contienne une sous-propriété reconnaissable en temps polynomial en N. Cette sous-propriété doit aussi être fréquente. Au moins une fraction 1/Nᶜ des tables doit la satisfaire, pour une constante c indépendante de n. Une propriété est utile contre P/poly si aucune famille calculable par des circuits de taille polynomiale en n ne la satisfait pour une infinité de longueurs. Sous une hypothèse forte sur l’existence de générateurs pseudo-aléatoires suffisamment difficiles à distinguer, ces caractéristiques sont incompatibles. [Article original, Journal of Computer and System Sciences, août 1997](https://doi.org/10.1006/jcss.1997.1494)

## Incidence sur une tentative de preuve

Supposons qu’une IA propose une mesure calculable de la difficulté des fonctions. Avant de tenter de montrer que SAT dépasse un seuil donné, il faut préciser la longueur sur laquelle se mesure le coût du test, la proportion de tables qui dépassent le seuil et les familles de circuits qu’il exclut. Une telle mesure s’inscrit dans la barrière si ces trois critères sont réunis. Le théorème porte sur cette stratégie de bornes de circuits généraux et sa conclusion dépend de l’hypothèse cryptographique.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/03-preuves-naturelles.md`](../../../fiches/03-preuves-naturelles.md)
