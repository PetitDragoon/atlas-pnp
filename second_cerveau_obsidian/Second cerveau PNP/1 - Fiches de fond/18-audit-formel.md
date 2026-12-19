---
aliases:
  - "Ce que la vérification de la preuve de Riemann apprend à un projet sur SAT"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/18-audit-formel.md"
---

# Ce que la vérification de la preuve de Riemann apprend à un projet sur SAT

Statut — Compte rendu des vérificateurs et application méthodologique proposée  
Relevé — 2026-11-27  
Mots-clés — Riemann, Alpöge, Claude, Lean, Mathlib, audit, énoncé, certificat  
Concepts — verification, recherche, modele, uniforme
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment vérifier qu’une preuve porte bien sur le problème annoncé et sur le temps de calcul promis ?** Il faut pouvoir comparer l’énoncé prouvé à une cible écrite avant la preuve. Pour un algorithme, cette cible doit fixer les entrées, la réponse attendue et la façon de mesurer le coût au pire cas. On vérifie ensuite la preuve exportée de cet énoncé.

**Quel contrôle distingue la validation de l’énoncé et celle de la preuve formelle ?** Le précédent décrit compare le type exact du théorème à une définition antérieure dans Mathlib, puis soumet l’export de la preuve à des vérificateurs dont les versions et journaux sont publiés.

**Que doit figer un énoncé Lean avant de certifier un algorithme polynomial pour 3-SAT ?** Il faut spécifier le codage des formules, le verdict sur les entrées insatisfiables, le modèle de calcul, la longueur de l’entrée et la borne au pire cas.

## En mots simples

On peut vérifier chaque étape d’une preuve et se tromper sur la question à laquelle elle répond. Un énoncé écrit à l’avance donne aux lecteurs un point de comparaison. Ils peuvent ensuite refaire le contrôle de la preuve à partir de la même copie. Pour un programme, il faut aussi préciser ce que représente une entrée et combien d’étapes sont permises dans le pire cas.

## Ce qui a débloqué

- **Familles** — logique
- **Sphère de départ** — théorie des nombres
- **Transformation** — Comparer le théorème formel à une définition antérieure de l’hypothèse, puis faire vérifier la preuve exportée.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Comparer les énoncés, puis vérifier l’export. — ancrage : « Elle a comparé à cette cible le type exact du théorème obtenu et fait vérifier l’export de la preuve. »
- **Hypothèse qui rend l’outil applicable** — Une définition de référence existait avant la démonstration. — ancrage : « La communauté disposait d’une définition de l’hypothèse dans Mathlib antérieure à la démonstration. »
- **Forme d’obstacle levé** — Il fallait pouvoir reproduire à l’identique la vérification d’une même preuve exportée. — ancrage : « Andrew Sutherland publie les versions, les empreintes et les journaux de plusieurs vérificateurs, ainsi que la reproduction à l’identique de l’export. »
- **Ce que l’outil ne donne pas** — La certification concerne l’énoncé vérifié. Pour un algorithme, une égalité sur table finie laisse ouverte la question du temps au pire cas.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le 20 novembre 2026, Levent Alpöge a diffusé une preuve formelle de l’hypothèse de Riemann élaborée avec Claude. Le 21 novembre, la Lean FRO et la Mathlib Initiative ont certifié l’énoncé et la preuve. La communauté disposait d’une définition de l’hypothèse dans Mathlib antérieure à la démonstration. Elle a comparé à cette cible le type exact du théorème obtenu et fait vérifier l’export de la preuve. Andrew Sutherland publie les versions, les empreintes et les journaux de plusieurs vérificateurs, ainsi que la reproduction à l’identique de l’export. [Communication de la Lean FRO et de la Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Contrôles indépendants, mise à jour du 27 novembre](https://math.mit.edu/~drew/grh/) · [Annonce de l’auteur](https://alpo.ge/remark.pdf)

Pour une proposition sur 3-SAT, l’équivalent serait de fixer à l’avance un énoncé court que chacun peut lire. Il doit préciser l’encodage des formules, la réponse sur les instances insatisfiables, le modèle de calcul, la longueur de l’entrée et le coût au pire cas. Une preuve d’égalité sur une table finie, une preuve de correction d’algorithme et une preuve de borne sur son temps répondent à trois questions différentes. Le dossier de comptage d’octobre montre concrètement comment un article et sa formalisation peuvent établir des bornes de force différente. [Portée de la formalisation de SAT](https://raw.githubusercontent.com/openai/math/main/lean/docs/378.md)

## Liaisons

- éprouve : [[1 - Fiches de fond/12-vp-vnp|Séparer VP et VNP, puis comprendre le passage au booléen]] (éprouve, par une méthode de lecture des formalisations, les annonces de)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/18-audit-formel.md`](../../../fiches/18-audit-formel.md)
