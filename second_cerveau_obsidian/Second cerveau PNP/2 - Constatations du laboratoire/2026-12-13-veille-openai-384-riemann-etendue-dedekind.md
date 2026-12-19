---
aliases:
  - "Veille OpenAI 384 · Hypothèse de Riemann étendue, zêtas de Dedekind et pôles des fonctions d’Artin"
origine: "laboratoire"
releve: "2026-12-13"
source: "fiches/2026-12-13-veille-openai-384-riemann-etendue-dedekind.md"
---

# Veille OpenAI 384 · Hypothèse de Riemann étendue, zêtas de Dedekind et pôles des fonctions d’Artin

Statut — Prépublication du 11 décembre 2026 publiée le 12. Deux fichiers de cibles avec contrôles externes réussis. Comparaison des propositions, sans audit complet du manuscrit ni compilation locale.  
Relevé — 2026-12-13  
Mots-clés — OpenAI Math, famille 384, Riemann, hypothèse de Riemann étendue, Dedekind, corps de nombres, Artin, Hecke, Dirichlet, bande critique, zéros, pôles, prolongement analytique, Stepanov, Bombieri, multiplicité, géométrie arithmétique des tenseurs, Alpöge, ERH  
Concepts — transfert, verification, borne  
Format — 2026-12-13, Codex, portée des cibles et comparaison.

## Questions et réponses

**Comment compter beaucoup d’objets en donnant à chacun plusieurs fois le même poids sans augmenter autant la borne totale ?** Construire un même objet auxiliaire non nul qui porte une forte contrainte en chaque endroit. Si sa taille globale est contrôlée, chaque contrainte locale consomme une part de ce budget. La non-nullité et le coût de la multiplicité demandent des preuves séparées.

**Que contrôle la cible Lean sur les zêtas de Dedekind ?** Pour tout corps de nombres et tout prolongement holomorphe hors de 1 qui coïncide avec la série dans son domaine de convergence, les zéros dans la bande ouverte ont partie réelle un demi.

**Quelles singularités la preuve permet-elle encore pour les fonctions L d’Artin ?** Pour une représentation complexe de dimension finie d’un groupe de Galois fini sur un corps de nombres, les pôles dans la bande ouverte sont confinés à la droite critique. Leur absence sur cette droite demanderait un argument supplémentaire. La cible d’holomorphie d’Alpöge concerne les représentations irréductibles non triviales.

## En mots simples

Un entier non nul divisible par plusieurs premiers doit être assez grand pour contenir leur produit. Imposer plusieurs fois chaque premier augmente cette taille minimale. Pour obtenir une estimation utile, il faut maîtriser la taille de l’objet choisi malgré toutes ces exigences. Le manuscrit passe d’un déterminant à un tableau à plusieurs indices.

## L’idée du manuscrit

[The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/README.md) prend comme modèle la méthode de Stepanov sous la forme de Bombieri pour les courbes. Si $p^r$ divise un même entier $a\ne0$ pour chaque premier $p\le M$, on a $r\sum_{p\le M}\log p\le\log|a|$. Un déterminant de Vandermonde évalué sur $0,\ldots,M$ est non nul. Pour chaque tel $p$, les colonnes d’exposants $1$ et $p$ coïncident modulo $p$. Cette construction explique la divisibilité pour tous les premiers à la fois, mais son coût est trop élevé. [Présentation du cas modèle](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L143-L313).

Le texte emploie ensuite la [[2 - Constatations du laboratoire/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs|géométrie arithmétique des tenseurs]] pour attribuer une valeur aux indices selon leur placement dans le plan. L’esquisse sur les rationnels explique comment une augmentation de cette valeur, forcée par l’ajout de chiffres, serait incompatible avec l’excès dans la somme pondérée des premiers si l’hypothèse échouait. [Usage explicite de la géométrie tensorielle](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L504-L517). Le simple argument de divisibilité ne donne pas cette contradiction.

## Deux formulations à raccorder

**OpenAI.** La [cible ERH](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean#L89-L114) quantifie sur les prolongements $Z$ de la série hors de 1. Elle impose $\Re s=1/2$ si $Z(s)=0$ et $0<\Re s<1$. Le fichier fournit également des déclarations pour la fonction zêta classique et les caractères de Dirichlet primitifs.

**Alpöge.** Dans l’[[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|archive des 41 déclarations]], la cible de même nom demande l’existence d’une fonction entière $F$ coïncidant avec $(s-1)\zeta_K(s)$ pour $\Re s>1$. Elle localise tous ses zéros pour $\Re s>0$.

**[Déduction de lecture]** Sur la bande ouverte, $s-1$ est inversible. Une telle $F$ donne $F(s)/(s-1)=Z(s)$ hors de 1 par unicité du prolongement. En sens inverse, la seule implication universelle d’OpenAI sur les zéros de $Z$ ne fournit ni l’existence du prolongement avec pôle simple en 1, ni la non-annulation sur $\Re s=1$ après régularisation, ni celle pour $\Re s>1$. Il faut citer ou établir ces propriétés pour conclure à l’énoncé complet d’Alpöge à partir de cette cible.

**Hecke et Artin.** La [seconde cible](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/HeckeArtin.lean) et la [notice de portée 384](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/384.md) autorisent l’omission d’un ensemble fini de facteurs eulériens. Pour un caractère de Hecke d’ordre fini, le théorème impose explicitement l’analyticité en chaque point de la bande critique. Pour une représentation de Galois, le théorème sur la fonction L d’Artin impose la régularité et la non-annulation en dehors de la droite critique dans cette bande. Le manuscrit précise cette limite dès le [corollaire de l’introduction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L102-L116).

## Ce qui reste à vérifier

- **Familles** — transformation, géométrisation
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — algèbre, géométrie et topologie

Le [rapport de Sutherland](https://math.mit.edu/~drew/erh/) du 12 décembre à 21 h UTC indique que tous ses contrôles passent pour ExtendedRiemannHypothesis et HeckeArtin. Sa portée concerne les déclarations formelles du dépôt. Le rapport laisse séparée la fidélité aux énoncés imprimés.

## Ce que le carnet savait déjà

« Dedekind Riemann » ramenait d’abord les 41 déclarations. Pour « Quels zéros d’une fonction zêta sur un corps de nombres une preuve formelle exclut-elle ? », le moteur retrouvait la fiche sur les nombres premiers et l’absence de zéros, puis l’inventaire d’Alpöge. La nouveauté du rapprochement tient aux quantificateurs sur le prolongement et à la réutilisation explicite de la méthode de la famille 382.

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs|Veille OpenAI 382 · Indépendance algébrique, périodes et géométrie arithmétique des tenseurs]] (utilise le placement des indices dans le plan pour mesurer le gain de multiplicité par la méthode de)
- compare : [[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|Alpöge, 8 décembre 2026 · Que contient l’annonce sur abc, Roth, Mordell, Vojta et les fonctions L ?]] (compare l’existence du prolongement régularisé à une propriété universelle de ses zéros dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-03-resolution-stepanov-bombieri|Résolution · Comment compter les points d'une courbe sur un corps fini à la racine carrée près, sans la géométrie de la surface produit ?]] (reprend le comptage global par multiplicité locale sur un objet auxiliaire non nul étudié dans)
- compare : [[2 - Constatations du laboratoire/2026-12-01-resolution-riemann-par-releves-theta-iteres|Résolution · Comment imiter sur les entiers l’annulation d’ordre élevé qui prouve l’hypothèse de Riemann sur les corps finis ?]] (compare la transposition de la multiplicité aux entiers par des tenseurs aux relèvements employés dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-13-veille-openai-384-riemann-etendue-dedekind.md`](../../../fiches/2026-12-13-veille-openai-384-riemann-etendue-dedekind.md)
