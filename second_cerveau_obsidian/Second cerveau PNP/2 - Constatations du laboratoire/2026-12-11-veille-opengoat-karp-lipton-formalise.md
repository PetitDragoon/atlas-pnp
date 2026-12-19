---
aliases:
  - "Veille OpenGoat · Karp–Lipton et le conditionnel « petits circuits pour l'exponentiel » formalisés en Lean"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-veille-opengoat-karp-lipton-formalise.md"
---

# Veille OpenGoat · Karp–Lipton et le conditionnel « petits circuits pour l'exponentiel » formalisés en Lean

Statut — Veille du 11 décembre 2026. Énoncés formels et sources Lean lus sur opengoat.com, index des preuves de la version 2. Ils sont vérifiés par le vérificateur Lean du projet, mais le carnet ne les a pas recompilés. Selon la note de contrôle du projet, les définitions `SigmaLevel`, `PH` et `PPoly` ont été relues « à froid » par le programme Truth, mais aucun siège n'a lu les octets de la preuve. Une recherche textuelle ne trouve ni `sorry`, ni `axiom`, ni `admit` dans les deux sources gardées. Les conséquences notées `[Inférence]` sont de l'agent de veille et n'ont pas été auditées.  
Relevé — 2026-12-11  
Mots-clés — Karp–Lipton, hiérarchie polynomiale, effondrement, Σ₂, Π₂, P/poly, circuits de taille polynomiale, avis, NP = coNP, Meyer, EXP, NEXP, hiérarchie en temps, machines de Turing, FinTM2, Mathlib, Merlin–Arthur, Lautemann, témoin facile, OpenGoat, pequalnp  
Concepts — uniforme, transfert, verification, barriere

## Questions et réponses

**Si tout problème vérifiable rapidement pouvait se résoudre par de petits circuits, un pour chaque taille d'entrée, que deviendrait l'échelle des problèmes à alternances de quantificateurs ?** Elle s'effondrerait à son deuxième étage : c'est le théorème de Karp et Lipton (1980). Depuis le 11 décembre 2026 à 14 h 35, il est prouvé en Lean dans OpenGoat (`og-7f991f99df9a`), sur des définitions explicites de machines de Turing qui reprennent `FinTM2` de Mathlib.

**Qu'est-ce qui l'accompagne ?** Trois résultats proches, vérifiés le même jour :
- l'effondrement propagé : si Π₂ ⊆ Σ₂, alors tous les étages tombent dans Σ₂ (Meyer et Stockmeyer 1972 ; Stockmeyer 1976) ;
- si NP = coNP, alors PH = NP ;
- le conditionnel « NEXP ⊆ P/poly entraîne P ≠ NP » (`og-a01610abfe6e`, 08 h 04).

Ce dernier est présenté comme venant d'Impagliazzo, Kabanets et Wigderson (2002). Sa preuve passe en fait par EXP ⊆ NEXP et un effondrement à la Meyer : si EXP ⊆ P/poly et P = NP, alors EXP ⊆ P, ce que contredit la hiérarchie en temps.

**Qu'est-ce que cela change pour le carnet ?** Le levier de Karp et Lipton, qu'emploie notre résolution « MA_EXP hors de P/poly », dispose maintenant d'une cible Lean publique et datée. Le maillon qui manque encore pour le résultat de Buhrman, Fortnow et Thierauf (1998) est l'effondrement de EXP vers MA, qui demande des preuves interactives sur machines (Babai, Fortnow et Lund 1991).

## En mots simples

Les problèmes « à étages » posent des questions du type « existe-t-il x tel que, pour tout y, … ». Plus il y a d'alternances, plus on monte d'étage. Karp et Lipton montrent que si les problèmes du premier étage avaient de petits circuits, on pourrait deviner le circuit au deuxième étage, vérifier qu'il dit vrai, puis s'en servir pour aplatir tous les étages supérieurs. OpenGoat a écrit cet argument jusqu'au bout sur des machines de Turing réelles : codage du circuit deviné, vérification par auto-réduction, simulation en temps polynomial. Il ne reste plus d'étape admise. Le résultat ne sépare rien. C'est un outil conditionnel, que l'on combine avec d'autres pour obtenir des bornes inférieures de circuits.

## Ce qui a débloqué

- **Familles** — logique, réduction
- **Sphère de départ** — complexité et algorithmes (petits circuits pour NP, hiérarchie polynomiale)
- **Transformation** — Traduire l'hypothèse « petits circuits » en un quantificateur existentiel sur le circuit, vérifié par un quantificateur universel, pour réécrire tout énoncé Π₂ en énoncé Σ₂.
- **Sphère d’accueil** — logique et preuve (alternance de quantificateurs ; formalisation en Lean sur machines de Turing)
- **Outil** — L'effondrement de la hiérarchie sous l'hypothèse de petits circuits, prouvé jusqu'aux machines — ancrage : « Il ne reste plus d'étape admise. »
- **Hypothèse qui rend l’outil applicable** — Une inclusion NP ⊆ P/poly sur leurs définitions ; le résultat est un conditionnel, pas une séparation — ancrage : « Le résultat ne sépare rien. »
- **Forme d’obstacle levé** — Un maillon cité de mémoire dans le carnet devient une pièce vérifiable, avec ses définitions — ancrage : « Le levier de Karp et Lipton, qu'emploie notre résolution « MA_EXP hors de P/poly », dispose maintenant d'une cible Lean publique et datée. »
- **Ce que l’outil ne donne pas** — Une borne inférieure de circuits inconditionnelle ; il faut lui adjoindre une diagonalisation (Kannan) ou des preuves interactives, et ces deux voies relativisent ou algébrisent.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : sans objet ; algébrisation : non analysé

## Ce qu'ils ont obtenu

| Unité | Énoncé | Contrôle | Pièce |
|---|---|---|---|
| `og-7f991f99df9a` | NP ⊆ P/poly entraîne PH = Σ₂ (Karp et Lipton 1980) | 11 déc., 14 h 35 | Source de 5 109 lignes. Théorème final `OG.S358358e1dc076cd804536b3d003fd76d`, qui applique `KL.collapse` à cinq composantes d'un programme (pré-traitement, machine à circuit, feuille, pas, racine). Primitives de machines adaptées de `TheLarkInn/pequalnp-proofs` sous licence Apache 2.0. |
| `og-b7fc8be9d8bf` | Π₂ ⊆ Σ₂ entraîne Σ_k ⊆ Σ₂ pour tout k (Meyer et Stockmeyer 1972) | 11 déc., 14 h 20 | index |
| `og-350d2bf3f8ab` | Π₂ ⊆ Σ₂ entraîne PH = Σ₂ (Stockmeyer 1976) | 11 déc., 14 h 44 | index |
| `og-3a68a3432087` | NP = coNP entraîne PH = NP | 11 déc., 15 h 14 | index |
| `og-0b96761a89db` | P = NP entraîne que tout langage à système de Merlin–Arthur est dans P (Babai 1985 ; Lautemann 1983) | 11 déc., 01 h 18 | index |
| `og-a01610abfe6e` | NEXP ⊆ P/poly entraîne P ≠ NP | 11 déc., 08 h 04 | Source de 8 778 lignes. Preuve finale : `exp_circuits_separate` (EXP ⊆ P/poly entraîne P ≠ NP, par `MeyerProof.expCollapse` et la hiérarchie en temps) appliqué à EXP ⊆ NEXP. |

La note de contrôle de `og-7f991f99df9a` relève que le juge est passé deux fois sur l'export du noyau. Elle relève aussi que les définitions ont été jugées fidèles, mais que les octets de la preuve n'ont été lus par aucun siège. Environ 59 unités KL et 42 unités PH entourent ces résultats. Côté P ≠ NP, la même journée a vu vérifier d'autres leviers de la « route des circuits » :
- la moitié facile de l'oracle de Baker, Gill et Solovay (1975), `og-495f36d2118d` ;
- la restriction qui tue les monômes de haut degré en calcul polynomial (Impagliazzo, Pudlák et Sgall 1999), `og-7f42433cb3b1` ;
- la réfutation des tiroirs en résolution étendue en 28n⁴ + 10 lignes (Cook 1976), `og-a338ccfa4203`.

## Ce que le carnet avait

- **[[2 - Constatations du laboratoire/2026-12-01-resolution-maexp-hors-de-ppoly|Résolution MA_EXP hors de P/poly]]** : l'argument de Buhrman, Fortnow et Thierauf (1998). Il combine un effondrement à la Karp–Lipton, sous petits circuits, avec les preuves interactives. Karp–Lipton n'y figure qu'en mot-clé, cité de mémoire.
- **[[2 - Constatations du laboratoire/2026-12-01-resolution-williams-un-algorithme-donne-une-borne|Résolution de Williams]]** : un algorithme donne une borne, par la même famille de conditionnels « petits circuits entraînent effondrement ».
- **[[2 - Constatations du laboratoire/2026-11-28-pequalnp-circuits-coupures-et-parites|Veille pequalnp du 28 novembre]]** : l'idée d'une cible Lean commune pour les conditionnels de circuits.
- Bibliographie : Karp et Lipton (1980), Stockmeyer (1976), Babai, Fortnow et Lund (1991), Impagliazzo, Kabanets et Wigderson (2002) et Baker, Gill et Solovay (1975) y figurent déjà.

## Ce qui est nouveau pour nous

1. **Une formalisation complète, sur un modèle de machines explicite.** Le carnet n'avait aucune pièce Lean pour la hiérarchie polynomiale. `[Inférence]` Les définitions `PEqualNP.Library.NP`, `SigmaLevel` et `PPoly` peuvent servir d'étalon à nos propres énoncés figés, à condition de les relire.
2. **Un écart entre l'étiquette et la preuve.** Le conditionnel NEXP est présenté sous le nom d'Impagliazzo, Kabanets et Wigderson, mais il ne s'en sert pas. La preuve vérifiée affaiblit l'hypothèse en EXP ⊆ P/poly et utilise Meyer. `[Inférence]` Le résultat est vrai et vérifié, mais il n'atteste pas une formalisation du « témoin facile ». Ce point est à garder en tête avant de citer ces unités comme formalisation d'IKW.
3. **Le maillon qui manque pour MA_EXP.** Il faut l'effondrement de EXP vers MA sous petits circuits. Il demande l'arithmétisation, c'est-à-dire les preuves interactives sur machines, et n'est pas vérifié au 11 décembre.

## Statut

- **Démontré en Lean** : Karp–Lipton ; l'effondrement propagé ; NP = coNP entraîne PH = NP ; MA sous P = NP ; NEXP ⊆ P/poly entraîne P ≠ NP, par la voie de Meyer. Tout cela sur leurs définitions, sans recompilation locale.
- **Annoncé** : la moitié « témoin facile » d'IKW comme brique (`og-19f700f5b349`, un morceau). Elle n'est pas utilisée dans la preuve finale lue.
- **Conjectural** : rien. Ces résultats sont classiques, et le projet ne revendique aucune nouveauté.

## Ce que le carnet savait déjà

Requête par le sens du 11 décembre 2026 : « Karp Lipton effondrement hiérarchie polynomiale petits circuits formalisation Lean » (`mots_sens.py`, k = 10). Elle rend la résolution MA_EXP, la résolution de Williams et la veille du 28 novembre, toutes lues en entier. Aucune fiche ne contient de pièce Lean sur la hiérarchie polynomiale.

## Pièces

- Analyse de la veille : [analyse-2026-12-11.md](../../../laboratoire/02_LITERATURE/veille-pequalnp/analyse-2026-12-11.md).
- Sources Lean gardées : `laboratoire/02_LITERATURE/veille-pequalnp/brut/2026-12-11/preuves/og-7f991f99df9a.lean` et `og-a01610abfe6e.lean`.
- Source publique : `https://opengoat.com/blob/39ef54b557250362f6d5207ec709f66cb669338c8200113d841ac7adedddfae2`.

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-12-01-resolution-maexp-hors-de-ppoly|Résolution · Peut-on prouver qu’une classe à temps exponentiel n’a pas de petits circuits par un argument qui échoue dans certains mondes à oracle ?]] (éprouve en Lean l'effondrement à la Karp–Lipton qu'emploie la résolution de MA_EXP)
- prolonge : [[2 - Constatations du laboratoire/2026-11-28-pequalnp-circuits-coupures-et-parites|Ce que pequalnp.com apporte à nos travaux sur les circuits, les coupures et les parités]] (complète la cible Lean commune envisagée par la veille du 28 novembre)
- prolonge : [[2 - Constatations du laboratoire/2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np|Ce que pequalnp.com apporte le 6 décembre 2026 : tranche de clique, démenti d'une annonce de P = NP, production en série]] (prolonge la veille pequalnp du 6 décembre au passage du projet à la version 2)

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-veille-opengoat-karp-lipton-formalise.md`](../../../fiches/2026-12-11-veille-opengoat-karp-lipton-formalise.md)
