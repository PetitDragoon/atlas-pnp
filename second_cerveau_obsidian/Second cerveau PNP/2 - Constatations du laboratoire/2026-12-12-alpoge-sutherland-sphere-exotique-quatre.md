---
aliases:
  - "Sphère exotique en dimension quatre · Comment comparer les deux preuves Lean vérifiées le 8 décembre ?"
origine: "laboratoire"
releve: "2026-12-12"
source: "fiches/2026-12-12-alpoge-sutherland-sphere-exotique-quatre.md"
---

# Sphère exotique en dimension quatre · Comment comparer les deux preuves Lean vérifiées le 8 décembre ?

Statut — Résultat formel contrôlé extérieurement. Lecture du dépôt d’Alpöge et du rapport de vérification d’Andrew Sutherland. Aucune recompilation locale.  
Relevé — 2026-12-12  
Mots-clés — Alpöge, Alpoge, Andrew Sutherland, Ciprian Manolescu, sphère exotique, sphère de dimension quatre, Poincaré lisse, équivalence d’homotopie, homéomorphisme, difféomorphisme, compacité, monopôles, Lean, famille OpenAI 381  
Concepts — verification, transfert  
Format — 2026-12-12, Codex, lecture et comparaison des déclarations publiées.

## Questions et réponses

**Comment savoir si deux preuves indépendantes établissent la même existence quand leurs hypothèses semblent différentes ?** Traduire les deux conclusions en propositions distinctes, puis établir les implications dans les deux sens. Dans cet exemple, l’hypothèse explicite de compacité pouvait se déduire des autres données.

**Qui a vérifié la preuve Lean d’Alpöge sur la sphère exotique et son raccord avec celle d’OpenAI ?** Andrew Sutherland a publié au MIT les versions, les cibles et les vérifications, mises à jour le 8 décembre. Les deux développements donnent l’existence d’une sphère d’homotopie lisse de dimension quatre qui n’est pas difféomorphe à la sphère standard.

**Quand peut-on dire que l’exemple est homéomorphe à la sphère standard ?** Le passage de l’équivalence d’homotopie à l’homéomorphisme utilise ici la formalisation du cas lisse du théorème de Freedman. Les raccords comparent des théorèmes d’existence. Ils n’identifient pas les variétés construites par les deux équipes.

## En mots simples

Deux descriptions peuvent définir le même problème même si l’une exige en apparence davantage. Il faut alors retrouver la condition supplémentaire à partir des hypothèses de l’autre description. Une autre différence peut subsister et exiger un théorème à part entière. On peut ainsi vérifier séparément chaque passage et nommer exactement le résultat commun.

## Les trois cibles comparées

| Cible | Affirmation formelle dans le compte rendu du MIT |
|---|---|
| O, OpenAI | L’assertion universelle « toute variété lisse séparée de dimension quatre homotopiquement équivalente à la sphère standard lui est difféomorphe » est fausse. |
| A, Alpöge | Il existe une telle variété lisse, compacte, séparée et à base dénombrable, homotopiquement équivalente à la sphère et qui ne lui est pas difféomorphe. |
| H, cible topologique | Il existe une variété lisse homéomorphe à la sphère de dimension quatre, qui ne lui est pas difféomorphe. |

Le rapport établit **H ⇒ A ⇒ O** et **O ⇒ A** avec Mathlib seule. Pour la dernière implication, le lemme de compacité s’applique à une variété topologique séparée homotopiquement équivalente à une sphère de même dimension. **A ⇒ H** emploie la formalisation du cas lisse de Freedman dans le développement OpenAI. Ainsi, chaque passage a une dépendance identifiable. [Rapport de vérification et déclarations Lean, sections « The statements » et « How the statements relate »](https://math.mit.edu/~drew/exotic4sphere/)

## Ce qui a débloqué la comparaison

- **Familles** — logique
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — logique et preuve
- **Outil** — Démontrer les implications reliant les types des deux théorèmes. — ancrage : « Le rapport établit **H ⇒ A ⇒ O** et **O ⇒ A** avec Mathlib seule. »
- **Hypothèse qui rend l’outil applicable** — La compacité se récupère à partir de la structure de variété et de l’équivalence d’homotopie. — ancrage : « Pour la dernière implication, le lemme de compacité s’applique à une variété topologique séparée homotopiquement équivalente à une sphère de même dimension. »
- **Forme d’obstacle levé** — La comparaison porte sur deux formulations du même résultat d’existence. — ancrage : « Les raccords comparent des théorèmes d’existence. »

## Qu’a-t-on effectivement contrôlé ?

Le 7 décembre, Ciprian Manolescu a diffusé le projet d’Alpöge produit chez Anthropic avec Claude, version `5845c7a2`. Le README décrit une construction par monopôles avec groupe de jauge $SU(2)^2\times U(1)^2$, différent de celui de l’argument OpenAI auquel il se compare. [README figé d’ExoticFourSphere](https://github.com/manolesc/ExoticFourSphere/blob/5845c7a2c1838138f1b73a862cb7225736977f77/README.md)

Le rapport de Sutherland, mis à jour le **8 décembre à 02 h 12 UTC**, identifie aussi la version OpenAI `231fff3d`. Il documente la compilation des deux projets, le rejeu par le noyau Lean, la comparaison aux cibles et le contrôle des axiomes usuels (`propext`, `Classical.choice`, `Quot.sound`). Il consigne le traitement des déclarations dupliquées rencontrées par lean4lean sur 47 modules OpenAI. Le carnet a consulté ces pièces publiques. [Journaux et vérificateurs](https://math.mit.edu/~drew/exotic4sphere/)

## Ce que le carnet savait déjà

La recherche par mots « sphère exotique » et la question « Quelles preuves Lean concernent les structures lisses sur la sphère de dimension quatre ? » retrouvaient la [[3 - Veille OpenAI Math/openai-math-381|famille OpenAI 381]]. La [[1 - Fiches de fond/18-audit-formel|fiche 18 sur l’audit formel]] expliquait la comparaison à une cible gelée. Le cas présent ajoute les implications prouvées entre deux cibles réellement différentes, leurs dépendances et la provenance des vérifications externes.

## Liaisons

- prolonge : [[3 - Veille OpenAI Math/openai-math-381|Famille 381 · Sphères exotiques de dimension quatre : la structure lisse vue par des surfaces et par des monopôles]] (complète la lecture de la famille OpenAI par la vérification des deux développements et le raccord formel entre leurs conclusions)
- éclaire : [[1 - Fiches de fond/18-audit-formel|Ce que la vérification de la preuve de Riemann apprend à un projet sur SAT]] (illustre la comparaison des cibles par des implications qui séparent compacité, homotopie et homéomorphisme)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-12-alpoge-sutherland-sphere-exotique-quatre.md`](../../../fiches/2026-12-12-alpoge-sutherland-sphere-exotique-quatre.md)
