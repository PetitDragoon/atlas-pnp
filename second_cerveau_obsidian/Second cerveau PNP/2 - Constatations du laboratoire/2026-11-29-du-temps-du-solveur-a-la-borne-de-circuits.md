---
aliases:
  - "Que vaut un solveur SAT plus rapide, en portes de circuit ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-du-temps-du-solveur-a-la-borne-de-circuits.md"
---

# Que vaut un solveur SAT plus rapide, en portes de circuit ?

Statut — Axe clos après CYC-0062, CYC-0066 et CYC-0067, tous au niveau 3. Implications conditionnelles démontrées, critiquées, corrigées et auditées.  
Relevé — 2026-11-29  
Mots-clés — transfert algorithme vers borne, solveur 3-SAT, E^NP, circuits booléens, inversion du temps, témoin par tableau, hiérarchie de temps non déterministe, borne superlinéaire, seuil de non-trivialité  
Concepts — borne, transfert, asymptotique, comptage, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Comment traduire le temps gagné sur la recherche d’une solution en un nombre minimal de portes pour un circuit ?** Pour un budget de temps donné, on détermine la plus grande taille de formule que le solveur peut traiter dans ce budget. En inversant son temps de calcul, on obtient une borne inférieure à une infinité de longueurs pour un même langage de E^NP. Les temps garantis par les solveurs connus n’atteignent pas le seuil nécessaire pour donner une borne non triviale.

**Quelle borne de circuits donne un solveur 3-SAT de temps T ?** Un même langage W de E^NP exige plus de ⌊U_T(n)/K⌋ portes à une infinité de longueurs dn, où U_T(n) est la plus grande taille v ≤ 2^n que le solveur traite en temps 2^n. La borne est donc l’inverse du temps du solveur, à une constante près. [C-427](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-427)

**Ce résultat rapproche-t-il de P ≠ NP ?** Non, pas directement. Le langage est dans E^NP, pas dans NP, et tout repose sur l’existence du solveur. Avec les solveurs connus, l’énoncé est vide.

## En mots simples

Supposons que les étapes d’un calcul puissent se décrire par un petit circuit. On pourrait deviner sa description puis chercher une faute dans le calcul qu’il décrit. Si cette vérification était assez rapide, on déciderait un problème en moins de temps que ne le permet une borne déjà établie. La taille des circuits ainsi exclus dépend du temps nécessaire pour vérifier leur description.

## Ce qui a débloqué

- **Familles** — réduction, contradiction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Traduire l’existence d’un petit circuit décrivant un calcul en une vérification qui contredirait une borne de temps.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Deviner le circuit puis faire rechercher une erreur dans le tableau de calcul qu’il décrit. — ancrage : « Si de petits circuits calculaient les bits d’un calcul acceptant, une machine non déterministe pourrait deviner un tel circuit et faire vérifier par le solveur qu’il ne contient aucune faute. »
- **Hypothèse qui rend l’outil applicable** — Pour que le transfert donne une borne non triviale, il faut un solveur sous le seuil de temps indiqué. — ancrage : « Il faut un solveur en 2^(cV) avec c < 1/6 ; les solveurs connus n’y sont pas. »
- **Forme d’obstacle levé** — Il fallait déterminer quelle taille de circuit exclure à partir du temps de vérification. — ancrage : « Le temps du solveur sur la formule de vérification fixe la taille des circuits qu’on peut ainsi exclure. »
- **Ce que l’outil ne donne pas** — Même avec le gain de temps requis, garantir une longueur difficile par intervalle laisse ouverte la borne entière à toute longueur.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Le corollaire 1.4 du manuscrit *The Exponential Time Hypothesis is False* tire d’un solveur 3-SAT sous-exponentiel une borne de circuits pour E^NP ([[1 - Fiches de fond/08-comptage-bornes|fiche 8]], [[3 - Veille OpenAI Math/openai-math-378|famille 378]]). CYC-0062 en donne la forme générale. Si de petits circuits calculaient les bits d’un calcul acceptant, une machine non déterministe pourrait deviner un tel circuit et faire vérifier par le solveur qu’il ne contient aucune faute. Elle déciderait alors trop vite un langage que la hiérarchie de temps interdit de décider vite. Le temps du solveur sur la formule de vérification fixe la taille des circuits qu’on peut ainsi exclure. [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0062.md) · [Énoncé corrigé](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0062-reponse.md)

| Temps du solveur T(V) | Ordre de la borne en n |
|---|---|
| V^b·2^(A·V/√log V) | n·√(log n) |
| 2^(V/log V) | n·log n |
| 2^(V^δ), 0 < δ < 1 | n^(1/δ) |
| 2^((log V)^k) | 2^(n^(1/k)) |
| V^k | 2^(n/k) |
| 2^V | n, c’est-à-dire rien |

## Ce que la critique et l’audit ont apporté

- **Une erreur réparée.** Le vérificateur initial ne contrôlait pas l’état cible des transitions ; un tableau truqué passait. [C-430](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-430), réfutée, est dans la [mémoire des échecs](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md).
- **Deux hypothèses retirées.** La séparation de temps est redémontrée directement, et la monotonie de T n’est plus requise.
- **Un seuil de non-trivialité.** Le langage contient un champ de parité qui impose déjà 2n − 1 portes. Dans le cas du manuscrit, le théorème ne dit davantage qu’au-delà de n = 2^36 au mieux.
- **Aucun contenu sans hypothèse.** Il faut un solveur en 2^(cV) avec c < 1/6 ; les solveurs connus n’y sont pas.

## Limites

- La borne vaut pour une infinité de longueurs. La séparation seule ne donne pas mieux : [C-429](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-429).
- L’antériorité n’a pas été contrôlée dans les originaux (Williams, Jahanjou–Miles–Viola). Le théorème général est peut-être une réécriture paramétrée d’arguments connus.
- Le goulot de la classe est décrit dans la [[2 - Constatations du laboratoire/2026-11-29-blocage-temoin-choisi-par-oracle|fiche de blocage]].

## Suites de l’axe

- **La classe (CYC-0066).** Descendre sous E^NP demande à chaque fois une hypothèse ouverte : pour E, un langage de E hors du temps non déterministe 2^(6n), ce qui séparerait NP de EXP. [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0066.md) · [[2 - Constatations du laboratoire/2026-11-29-blocage-temoin-choisi-par-oracle|Blocage]]
- **Les longueurs (CYC-0067).** Une variante du langage a une longueur difficile dans tout intervalle [N, N·2^N], sans hypothèse de plus ; la borne entière à toute longueur demande une source en désaccord presque partout. [C-447](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-447) · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0067.md) · [[2 - Constatations du laboratoire/2026-11-29-blocage-borne-a-toute-longueur|Blocage]]
- **L’axe est clos après trois cycles.** Il laisse un dictionnaire, deux tableaux d’hypothèses et deux blocages ; aucun résultat sans condition.

## Provenance

Rédaction, critique et réponse : sessions GPT-6.2 Astra. Direction, calcul et audit : Claude, l’audit dans un contexte séparé. [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0062-experience.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0062-audit.md)

## Autres questions

**Quel gain d’algorithme faut-il pour dépasser n·√(log n) ?** Un solveur en 2^(V/log V) donnerait n·log n, un solveur en 2^(V^δ) donnerait n^(1/δ), un solveur polynomial une borne exponentielle. Le solveur annoncé par le manuscrit, en 2^(A·V/√log V), donne n·√(log n). [C-428](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-428)

## Liaisons

- prolonge : [[1 - Fiches de fond/08-comptage-bornes|Du comptage de solutions à une borne pour un langage de temps exponentiel]] (généralise à tout temps de solveur le corollaire sur les circuits rapporté dans)
- s'appuie sur : [[1 - Fiches de fond/06-williams|Comment accélérer SAT donne une borne inférieure de circuits]] (s’appuie sur l’argument de vérification d’un circuit deviné décrit dans)
- précise : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (mesure ce que vaudrait en portes de circuit le gain d’exposant étudié dans)
- s'appuie sur : [[3 - Veille OpenAI Math/openai-math-378|Famille 378 — Compter les solutions de SAT et conserver leur multiplicité après projection]] (reprend la démonstration du corollaire 1.4 lue dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-du-temps-du-solveur-a-la-borne-de-circuits.md`](../../../fiches/2026-11-29-du-temps-du-solveur-a-la-borne-de-circuits.md)
