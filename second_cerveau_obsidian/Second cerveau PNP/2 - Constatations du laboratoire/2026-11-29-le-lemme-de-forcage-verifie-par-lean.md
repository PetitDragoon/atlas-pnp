---
aliases:
  - "Le lemme qui rend (R, NAE₄) difficile est-il vérifié par machine ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-le-lemme-de-forcage-verifie-par-lean.md"
---

# Le lemme qui rend (R, NAE₄) difficile est-il vérifié par machine ?

Statut — CYC-0079 clos au niveau 4 pour le lemme seul. Preuve acceptée par le noyau de Lean 4 contre une cible figée d’avance ; correspondance attestée par l’audit.  
Relevé — 2026-11-29  
Mots-clés — Lean 4, formalisation, cible figée, lemme de forçage, polymorphismes, CSP à promesse, minimalité, axiomes, correspondance, niveau 4  
Concepts — verification, transfert, recherche, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Comment garantir qu’une ou deux entrées mises à un suffisent à fixer la sortie, quel que soit le nombre d’entrées ?** Pour les fonctions qui préservent les contraintes du couple étudié et valent zéro sur l’entrée nulle, la preuve établit ce forçage en toute arité. Sa vérification par machine porte sur un énoncé fixé avant la rédaction de la preuve. Retirer le mot 0011 permet un contre-exemple.

**Qu’est-ce qui est vérifié par machine ?** Le lemme de forçage : toute symétrie normalisée du couple (R, NAE₄) a une ou deux entrées dont la mise à 1 force la sortie à 1. [C-476](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-476)

**Comment sait-on que Lean a prouvé le bon énoncé ?** La proposition a été figée avant toute démonstration, puis comparée à l’énoncé en français par un auditeur distinct, élément par élément.

## En mots simples

On étudie des fonctions qui respectent une contrainte et qui valent zéro quand toutes leurs entrées valent zéro. Pour chacune, on cherche une ou deux entrées qu’il suffit de mettre à un pour imposer la sortie. Un énoncé écrit à l’avance précise cette garantie pour tout nombre d’entrées. Une machine en a vérifié la preuve et un lecteur a comparé cet énoncé à la formulation en français. La vérification formelle s’arrête à cette étape de l’argument de difficulté.

## Ce qui a débloqué

- **Familles** — logique
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Figer la proposition sur les symétries normalisées, puis vérifier une preuve formelle contre cette cible.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Recompiler séparément la cible et la preuve qui en dépend. — ancrage : « Le contrôle du laboratoire a recompilé la cible à part, puis la preuve contre elle. »
- **Hypothèse qui rend l’outil applicable** — La fonction doit préserver le couple de relations et valoir zéro sur le point nul. — ancrage : « On lui demande deux choses : appliquée à quatre points construits en choisissant un mot de R par coordonnée, elle ne donne jamais quatre fois la même valeur ; et elle vaut 0 sur le point nul. »
- **Forme d’obstacle levé** — Il fallait s’assurer que la proposition prouvée formellement disait bien ce que demande l’énoncé en français. — ancrage : « La proposition a été figée avant toute démonstration, puis comparée à l’énoncé en français par un auditeur distinct, élément par élément. »
- **Ce que l’outil ne donne pas** — La vérification ne couvre pas les étapes qui relient le forçage à la difficulté du problème.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que dit le lemme

Le [[2 - Constatations du laboratoire/2026-11-29-un-couple-a-promesse-classe-difficile|cycle précédent]] tire la difficulté du couple d’un fait sur ses symétries. Une symétrie est une fonction de n bits. On lui demande deux choses : appliquée à quatre points construits en choisissant un mot de R par coordonnée, elle ne donne jamais quatre fois la même valeur ; et elle vaut 0 sur le point nul. Le lemme dit qu’alors deux coordonnées, ou une seule, suffisent à forcer la valeur 1.

## Ce que Lean a vérifié

Un fichier de 211 lignes, écrit avec la bibliothèque standard seule, démontre exactement la proposition figée. Il n’utilise que les trois axiomes ordinaires de Lean. Le contrôle du laboratoire a recompilé la cible à part, puis la preuve contre elle. Deux garde-fous sont prouvés dans le même fichier : l’énoncé n’est pas vide, puisque la projection satisfait ses hypothèses ; et il devient faux si l’on retire le mot 0011, la parité de trois bits servant de témoin. [Source Lean](../../../laboratoire/06_LEAN/CYC-0079/Forcage.lean) · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0079.md)

## Ce que le calcul confirme

Un programme qui relit la cible telle qu’elle est écrite trouve 0, 1, 3, 15 et 158 fonctions satisfaisant les hypothèses pour n de 0 à 4. Ce sont les effectifs du cycle précédent, et la conclusion vaut pour toutes. L’auditeur les a retrouvés avec son propre code. [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0079-audit.md)

## Limites

- Le niveau 4 porte sur ce lemme seul. La NP-dureté du couple reste au niveau 3.
- La preuve Lean suit une route voisine de la preuve écrite, pas la même : c’est l’énoncé qui est formalisé.
- Démonstration, critique et audit viennent de la même famille de modèles ; le garant indépendant est le noyau de Lean.
- L’antériorité reste inconnue. Le résultat ne dit rien de P contre NP.

## Provenance

Carte, explorations et preuve Lean : sessions GPT-6.2 Astra. Confrontation, démonstration, critique et audit : quatre contextes Claude Opus 5.5 distincts, après l’épuisement de la limite d’Astra. Énoncé, cible, expérience et direction : Claude.

## Autres questions

**Qu’est-ce qui ne l’est pas ?** Le reste de la preuve de NP-dureté : le fait qu’il n’y a jamais trois points d’appui séparés, le choix cohérent d’entrées, la réduction, et les deux théorèmes publiés qu’elle invoque.

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-29-un-couple-a-promesse-classe-difficile|Le couple à promesse (R, NAE₄) est-il facile ou difficile ?]] (vérifie par une preuve Lean le lemme de forçage qui porte la dureté établie dans)
- s'appuie sur : [[1 - Fiches de fond/18-audit-formel|Ce que la vérification de la preuve de Riemann apprend à un projet sur SAT]] (reprend la méthode de la cible figée et de l’audit d’adéquation décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-le-lemme-de-forcage-verifie-par-lean.md`](../../../fiches/2026-11-29-le-lemme-de-forcage-verifie-par-lean.md)
