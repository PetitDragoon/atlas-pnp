---
aliases:
  - "Compter les solutions de SAT en temps sous-exponentiel"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/11-sat-sous-exponentiel.md"
---

# Compter les solutions de SAT en temps sous-exponentiel
Statut — Prépublications avec développements Lean publics et compte rendu de reproduction indépendant
Relevé — 2026-11-27
Mots-clés — SAT, 3-SAT, #SAT, ETH, SETH, interpolation, contraction de tenseurs, temps sous-exponentiel
Concepts — decision, comptage, compression, verification, uniforme, transfert, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Comment décider si des contraintes ont une solution sans examiner un à un tous les choix de valeurs ?** Quand la largeur des clauses est fixée, le manuscrit donne un comptage exact en temps sous-exponentiel en nombre de variables, à un facteur polynomial en la longueur de l’entrée près. Le compte est positif exactement quand la formule admet une solution. La borne formalisée et celle du texte diffèrent par un facteur dans l’exposant.

**Comment le comptage exact à largeur fixée fournit-il une décision SAT sous-exponentielle ?** Pour k fixé, la borne établie dans la formalisation est un facteur polynomial en la longueur de l’entrée multiplié par 2^Oₖ(n(log log n)²/√log n). Tester si le compte est positif décide SAT.

**Quel gain du manuscrit de comptage reste distinct de la borne formalisée ?** La contraction de tenseurs du texte écrit économise un facteur log log n dans l’exposant. Même ce gain laisse ouverte une garantie polynomiale en la longueur de toute 3-CNF.

## En mots simples

On cherche à savoir si des choix de valeurs satisfont toutes les clauses. Quand le nombre de variables par clause est borné à l’avance, on peut compter exactement les choix qui conviennent. Un compte positif suffit pour répondre à la question de départ. Après prise en compte d’un facteur polynomial en la longueur de la formule, l’exposant du temps de calcul croît moins vite que le nombre de variables. Garantir un temps polynomial pour toutes les formules dont les clauses ont au plus trois variables reste ouvert.

## Ce qui a débloqué

- **Familles** — transformation, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — On exprime le comptage de façon algébrique. Le texte resserre la borne de temps en contractant des tenseurs, puis le signe du compte suffit à décider la satisfaisabilité.
- **Sphère d’accueil** — algèbre
- **Outil** — La contraction de tenseurs améliore l’exposant du comptage dans le texte écrit. — ancrage : « La contraction de tenseurs du texte écrit économise un facteur log log n dans l’exposant. »
- **Hypothèse qui rend l’outil applicable** — La largeur des clauses est fixée avant de faire croître l’entrée. — ancrage : « Le manuscrit d’OpenAI, daté du 17 octobre 2026 et révisé le 25, annonce un algorithme déterministe qui compte exactement les affectations satisfaisantes de toute formule de largeur fixée k ≥ 2. »
- **Forme d’obstacle levé** — Il fallait décider s’il existe une affectation en exploitant le gain de temps obtenu pour le comptage. — ancrage : « À largeur fixée, l’exposant est o(n). Décider si le compte est positif suffit pour SAT. »
- **Ce que l’outil ne donne pas** — Le gain supplémentaire du manuscrit laisse ouverte une borne polynomiale pour toute 3-CNF.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le manuscrit d’OpenAI, daté du 17 octobre 2026 et révisé le 25, annonce un algorithme déterministe qui compte exactement les affectations satisfaisantes de toute formule de largeur fixée k ≥ 2. Pour n variables, m clauses et une longueur d’encodage L, la formalisation couvre un temps polynomial en L multiplié par 2 élevé à Oₖ(n (log log n)² / √log n), en espace polynomial. La version écrite obtient un seul facteur log log n dans l’exposant par contraction de tenseurs. Cette différence figure dans la notice des auteurs. [Manuscrit](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex) · [Portée précise de Lean](https://raw.githubusercontent.com/openai/math/main/lean/docs/378.md) · [Énoncé figé](https://raw.githubusercontent.com/openai/math/7ef5c0cc5ca4b0e072b7a050fca09ab24bc6fa3a/lean/ComparatorChallenges/SubexponentialSAT.lean).

À largeur fixée, l’exposant est o(n). Décider si le compte est positif suffit pour SAT. Cette borne réfute donc ETH, qui exige un exposant linéaire pour 3-SAT, ainsi que SETH. Pour établir P = NP par cette voie, il faudrait garantir un temps polynomial en L pour toute 3-CNF. Anthropic a déposé son propre algorithme et sa formalisation. Un auteur indépendant a publié son journal de reproduction de la version OpenAI. [Dépôt Anthropic figé](https://raw.githubusercontent.com/anthropics/formal-math/16a5ce41304fcdaea4e0be7c132e1c361dc26da5/eth/README.md) · [Journal de reproduction](https://github.com/unaltuzun/exponential-time-hypothesis-verify).

Dias et Lima identifient une limite précise de l’interpolation par produit de clauses. Dans le modèle d’évaluation point par point qu’ils étudient, un coût polynomial impose des composantes de O(log³ n) variables. Une représentation différente doit aussi payer son coût de construction. C’est une question à reprendre pour les invariants de la fiche 12. [Prépublication du 31 octobre](https://arxiv.org/abs/2611.00517v1).

## Liaisons

- éclaire : [[1 - Fiches de fond/01-probleme|Ce qui déciderait P contre NP]] (éclaire par un algorithme sous-exponentiel le problème complet de)
- éclaire : [[1 - Fiches de fond/08-comptage-bornes|Du comptage de solutions à une borne pour un langage de temps exponentiel]] (motive, comme point de départ algorithmique, l’étude de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/11-sat-sous-exponentiel.md`](../../../fiches/11-sat-sous-exponentiel.md)
