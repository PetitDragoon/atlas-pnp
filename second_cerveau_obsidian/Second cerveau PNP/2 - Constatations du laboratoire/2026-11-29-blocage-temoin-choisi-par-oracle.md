---
aliases:
  - "Blocage · Peut-on choisir un témoin cohérent sans oracle ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-blocage-temoin-choisi-par-oracle.md"
---

# Blocage · Peut-on choisir un témoin cohérent sans oracle ?

Statut — Blocage ouvert, précisé par CYC-0066 : chaque descente trouvée demande une hypothèse ouverte. Goulot laissé par CYC-0062.  
Relevé — 2026-11-29  
Mots-clés — E^NP, oracle NP, premier témoin lexicographique, sélection uniforme, cohérence des bits, témoins faciles, classe du langage difficile, choix canonique  
Concepts — barriere, borne, transfert, oracles
Repasse — 2026-11-29, Claude (direction) : question de blocage ajoutée en tête, troisième question déplacée en fin de fiche ; complément 2026-12-02, GPT (Fournit, Manque)  

## Questions et réponses

**Comment désigner toujours le même témoin parmi plusieurs, sans une recherche coûteuse ?** C’est l’obstacle. Aujourd’hui on prend le premier dans un ordre fixé, ce qui demande un oracle ; il faudrait une règle rapide et déterministe qui rende le même témoin à chaque appel.

**Pourquoi le langage difficile de CYC-0062 est-il dans E^NP et non dans une classe plus petite ?** L’oracle sert à une seule chose : choisir, parmi tous les calculs acceptants, le premier dans l’ordre lexicographique, pour que deux bits demandés séparément appartiennent au même calcul.

**Que faudrait-il pour descendre à E ?** Une procédure déterministe en temps 2^O(n) qui donne les bits d’un même calcul acceptant pour chaque entrée positive. Un calcul quelconque suffit, pourvu qu’il soit le même à chaque appel.

## En mots simples

On veut répondre à des questions posées une par une sur un même objet, alors que plusieurs objets conviendraient. Chaque réponse doit parler du même objet que les autres, sinon l’ensemble est incohérent. La solution connue consiste à désigner « le premier » objet valable dans un ordre fixé, mais trouver ce premier demande un moyen de recherche très puissant. Il manque une façon moins coûteuse de se mettre d’accord sur un objet unique : une règle de choix que chacun peut appliquer localement, sans explorer tous les candidats.

## Ce qui manquait

Un langage témoin dans une classe plus petite que E^NP, avec la même borne ⌊U_T(n)/K⌋ de [C-427](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-427). La classe visée serait E, ou une classe intermédiaire comme le temps exponentiel non déterministe.

## Témoin

- La [réponse de l’auteur](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0062-reponse.md) classe ce goulot « ouvert » : l’appartenance de W à E sous l’hypothèse générale n’est pas obtenue.
- La [critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0062-critique.md) précise qu’un tableau acceptant quelconque mais cohérent suffirait à construire un autre témoin dans E.
- Le manuscrit d’origine place lui aussi son langage dans E^NP, par recherche de préfixe ([[3 - Veille OpenAI Math/openai-math-378|famille 378]]).

## Ce que CYC-0066 a établi

Le cycle a cherché une classe plus petite que E^NP. Chaque descente trouvée demande une hypothèse en plus de celle du solveur. [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0066.md)

| Classe | Hypothèse supplémentaire | Statut |
|---|---|---|
| E | D₆ : un langage de E échappe au temps non déterministe 2^(6n) | ouvert ; entraîne NP ≠ EXP |
| NE ∩ coNE | H_c : source dure à peu de calculs acceptants, dont le compte se certifie | inconnu |
| NE | H_s : source dure dont un paramètre court désigne peu de calculs acceptants | inconnu |

D₆ entraîne H_c, qui entraîne H_s : la moins exigeante est H_s. Le cycle ne démontre aucune impossibilité ; ses nécessités valent pour la méthode du sélecteur. [C-431](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-431) · [C-432](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-432)

Une tentative est écartée : choisir un calcul adresse par adresse sans connaître leur nombre exact donne des bits incohérents ([C-433](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-433), réfutée). Et la voie des témoins faciles détruit la borne du manuscrit dès qu’elle coûte une perte polynomiale.

Lecture des ponts de ce blocage, le 29 novembre 2026 : deux candidats lus, aucun utile. L’un emploie le même mécanisme que celui qui bloque, désigner « le premier dans un ordre fixé ».

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Un lemme de « témoins faciles » : si les circuits sont petits, les témoins eux-mêmes ont une description courte, ce qui permet de se passer du choix canonique. À instruire par le bibliothécaire ; la direction ne l’a pas vérifié dans les sources.
- Une source dont chaque entrée positive a un seul calcul acceptant : le choix devient inutile.
- Une règle de choix calculable localement, par exemple un témoin défini par une propriété que le vérificateur sait contrôler.
- Familles : construction, combinatoire · sphère de départ : complexité et algorithmes · sphère visée : information (descriptions courtes) ou logique et preuve.

## Conditions de réexamen

- Une source hors du temps non déterministe 2^(6n) à peu de témoins désignables est exhibée : c’est la question laissée par CYC-0066.
- Une source établit la même borne pour une classe strictement plus petite, dans le régime superlinéaire.
- Une hiérarchie de temps est disponible pour des calculs à témoin unique.

## Pièces

- Registre : [C-427](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-427), [C-429](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-429).
- Bilan : [CYC-0062](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0062.md).
- Fiche : [[2 - Constatations du laboratoire/2026-11-29-du-temps-du-solveur-a-la-borne-de-circuits|du temps du solveur à la borne de circuits]].

## Autres questions

**Un solveur plus rapide suffit-il ?** Pas tel quel. Chercher le témoin par le solveur porte sur une formule de taille exponentielle, et le temps explose. Seul un solveur polynomial règle la question, car il entraîne P = NP.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-29-du-temps-du-solveur-a-la-borne-de-circuits|Que vaut un solveur SAT plus rapide, en portes de circuit ?]] (isole l’usage de l’oracle dans le choix du témoin laissé ouvert par)
- compare : [[1 - Fiches de fond/06-williams|Comment accélérer SAT donne une borne inférieure de circuits]] (relie la classe du langage difficile à l’écart entre NEXP et NP noté dans)
- précise : [[2 - Constatations du laboratoire/2026-11-29-du-temps-du-solveur-a-la-borne-de-circuits|Que vaut un solveur SAT plus rapide, en portes de circuit ?]] (précise par classe l’hypothèse que demande la descente sous E^NP laissée ouverte dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-blocage-temoin-choisi-par-oracle.md`](../../../fiches/2026-11-29-blocage-temoin-choisi-par-oracle.md)
