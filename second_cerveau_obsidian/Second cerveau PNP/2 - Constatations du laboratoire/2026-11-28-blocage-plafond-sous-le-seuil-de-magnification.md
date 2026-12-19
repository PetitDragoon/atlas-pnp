---
aliases:
  - "Blocage · La chaîne Gap-MCSP peut-elle atteindre le seuil de magnification ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification.md"
---

# Blocage · La chaîne Gap-MCSP peut-elle atteindre le seuil de magnification ?

Statut — Blocage ouvert. Lecture du registre au 28 novembre 2026 par le contre-auditeur, sans résultat nouveau.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, magnification, seuil N^(1+ε), borne N log N, transfert conditionnel, amplificateur, écart polynomial, plafond d’une méthode  
Concepts — barriere, meta, borne, transfert
Repasse — 2026-11-29, Claude (direction) : question de blocage ajoutée en tête, troisième question déplacée en fin de fiche ; complément 2026-12-02, GPT (Fournit, Manque)  

## Questions et réponses

**Que faire quand un amplificateur de preuves de difficulté exige un seuil que notre argument, même achevé, n’atteint pas ?** Améliorer les étapes du bas ne suffit pas, car elles ne déplacent pas le plafond. Il faut soit un argument plus fort à l’étape du haut, soit un amplificateur moins exigeant ; l’écart grandit avec la taille, comme une petite puissance comparée à un logarithme.

**Que donnerait la chaîne Gap-MCSP si toutes ses conjectures étaient démontrées ?** Une borne de plus de N log₂ N portes pour tout séparateur correct, d’après [C-067](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-067) et [C-091](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-091). La magnification demande d’exclure les circuits de taille N^(1+ε).

**Cet écart est-il connu du laboratoire ?** Oui. La justification de C-091 note que le seuil de magnification N^(1+ε) reste plus grand. Cette fiche le pose comme blocage de la chaîne entière.

## En mots simples

On dispose d’un amplificateur. Il transforme une petite preuve de difficulté en une grande, à condition que la petite dépasse un certain seuil. Notre argument, même entièrement achevé, s’arrête juste en dessous de ce seuil. L’écart n’est pas une constante : il grandit avec la taille du problème, comme une petite puissance comparée à un logarithme. Améliorer les étapes du bas ne change rien tant que l’étape du haut plafonne. Il faut soit un argument plus fort en haut, soit un amplificateur moins exigeant.

## Ce qui manquait

- **Seuil requis.** Pour N = 2ⁿ bits de table, exclure les circuits généraux de taille N^(1+ε), avec un même ε > 0 pour tout β assez petit, aux seuils du théorème 1.4 d’Oliveira, Pich et Santhanam. Voir la [[1 - Fiches de fond/07-magnification|fiche 7]], la [[1 - Fiches de fond/25-promesse-magnification|fiche 25]] et [C-009](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-009), établie.
- **Ce que la chaîne vise.** Le lemme distributionnel ([C-066](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-066), [C-090](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-090), conjectures) borne l’avantage des tests de taille totale au plus nN. Le transfert conditionnel en tire plus de N log₂ N portes.

## Témoin

| Maillon | Énoncé résumé | Statut au registre |
|---|---|---|
| C-009 | Une borne N^(1+ε) sur Gap-MCSP entraîne NP ⊄ P/poly | établi, prémisse ouverte |
| C-067, C-091 | Le lemme distributionnel donne plus de N log₂ N portes | reproduits, conditionnels |
| C-066, C-090 | Aucun test de taille nN ne distingue les tables faciles masquées | conjectures |
| C-145, C-169, C-208, C-238 | Conditions sur les profils, les collisions, le biais cubique et le passage adjacent | conjectures |

**Sens des implications.** Lecture du contre-auditeur d’après les énoncés du registre et les fiches [[1 - Fiches de fond/42-deux-avantages-au-meme-n|42]] et [[1 - Fiches de fond/48-masses-des-profils-quadratiques-cubiques|48]], à confirmer par un audit.

- C-238 et cinq autres passages donneraient C-208.
- C-208 est une condition nécessaire de C-169 ([C-171](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-171)). La réciproque proposée, [C-237](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-237), est réfutée.
- C-169 suffit pour la seule composante cubique de C-145.
- C-145 est une condition nécessaire de C-090 : elle ne couvre que les tests qui lisent la projection sur les coefficients quadratiques et cubiques.

Démontrer les maillons du bas ne peut donc pas démontrer C-090. Ils peuvent seulement le réfuter, ou ne pas le réfuter. Deux passages ne sont couverts par aucune affirmation : de C-208 vers C-169, et de C-145 vers tous les tests de taille nN.

Le plafond lui-même est hors de portée connue. Les bornes annoncées pour des langages explicites sont 4n − O(log n) portes pour une fonction de P ([[1 - Fiches de fond/05-circuits|fiche 5]]) et c·n·√(log n) pour un langage de E^NP ([[1 - Fiches de fond/08-comptage-bornes|fiche 8]]). Une borne N log₂ N pour Gap-MCSP, qui est dans NP, les dépasserait toutes deux : le lemme distributionnel est donc au moins aussi difficile qu’un record de bornes de circuits.

Comme n = log₂ N, le budget nN du lemme vaut N log₂ N. Lecture du contre-auditeur, à confirmer : le transfert ne peut pas dépasser le budget des tests que le lemme contrôle, donc le plafond vient de l’énoncé du lemme et non de sa démonstration.

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Un lemme d’indiscernabilité contre des tests de taille N^(1+ε). Il est beaucoup plus fort que C-090, lui-même ouvert et menacé (voir le [[2 - Constatations du laboratoire/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee|blocage du critère à 49]]).
- Un théorème de magnification dont le seuil serait de l’ordre de N log N pour un problème voisin. À chercher par le bibliothécaire dans la littérature de magnification ; aucune source n’est retenue ici.
- Un contrôle par la barrière de localité, citée en [[1 - Fiches de fond/07-magnification|fiche 7]] : si la technique de comptage vaut encore avec des portes-oracles lisant peu de bits, elle ne peut pas atteindre le seuil.
- Familles : probabilités, réduction · sphère de départ : complexité et algorithmes · sphère visée : information (pseudo-aléa, méta-complexité).

## Conditions de réexamen

- Une source établit une magnification à partir d’une borne au plus N log N.
- Le lemme distributionnel est énoncé et défendu pour un budget N^(1+ε).
- Le test de localité est fait sur la technique de la chaîne, dans un sens ou dans l’autre.

## Corrections

- **2 décembre 2026, direction, sur remarque de GPT pendant la repasse complète (lot 53).** Style de la réponse 1 : le fragment « Ni améliorer les étapes du bas, qui ne déplacent pas le plafond. » devient « Améliorer les étapes du bas ne suffit pas, car elles ne déplacent pas le plafond. » Le sens est inchangé.

## Pièces

- Registre : [C-009](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-009), [C-066](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-066), [C-067](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-067), [C-090](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-090), [C-091](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-091).
- Bilans : [CYC-0009](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md), [CYC-0011](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md).
- Fiches : [[1 - Fiches de fond/36-distinction-tables-masquees-gap-mcsp|tables faciles masquées]], [[2 - Constatations du laboratoire/2026-11-28-blocage-somme-signee-sans-annulation|somme signée sans annulation]].

## Suite du 28 novembre 2026

Le plafond ci-dessus demeure celui de C-091 à longueur fixée. Une restriction entre deux longueurs donne désormais sous C-090 le même exposant quadratique pour chaque petit β. Son application aux portes-oracles isole le recours au maximum sur les lecteurs ordinaires. [[2 - Constatations du laboratoire/2026-11-28-gap-mcsp-restriction-entre-longueurs|Transfert et condition encore ouverte]]

## Autres questions

**Faut-il continuer à démontrer les maillons inférieurs ?** Pas pour atteindre P ≠ NP par cette chaîne telle qu’elle est écrite : le plafond se situe au-dessus d’eux. Leurs théorèmes locaux restent acquis.

## Liaisons

- précise : [[1 - Fiches de fond/07-magnification|Une petite borne ciblée suffirait-elle à séparer P et NP ?]] (isole l’écart entre la borne N log N que vise la chaîne et le seuil N^(1+ε) exigé par)
- précise : [[1 - Fiches de fond/36-distinction-tables-masquees-gap-mcsp|Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ?]] (précise que le budget nN des tests plafonne le transfert conditionnel de)
- compare : [[1 - Fiches de fond/25-promesse-magnification|À quel seuil une table devient-elle un cas NON de Gap-MCSP ?]] (relie le seuil de taille des circuits à la convention de promesse de)
- compare : [[1 - Fiches de fond/05-circuits|Combien de portes faut-il à une fonction explicite ?]] (compare la borne N log N visée aux bornes linéaires annoncées dans)
- compare : [[1 - Fiches de fond/08-comptage-bornes|Du comptage de solutions à une borne pour un langage de temps exponentiel]] (compare la borne N log N visée à la borne superlinéaire pour E^NP annoncée dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification.md`](../../../fiches/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification.md)
