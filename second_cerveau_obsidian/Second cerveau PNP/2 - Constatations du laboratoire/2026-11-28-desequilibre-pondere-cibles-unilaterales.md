---
aliases:
  - "Quelle masse portent les cibles à un seul signe dans le reste de C-238 ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-desequilibre-pondere-cibles-unilaterales.md"
---

# Quelle masse portent les cibles à un seul signe dans le reste de C-238 ?

Statut — Résultats finis reproduits et bornes de population démontrées. Le seuil du second moment et le solde total restent ouverts.
Relevé — 2026-11-28
Mots-clés — Gap-MCSP, discrimination triangulaire, second moment, cibles unilatérales, signature de dérivées, DAG booléens, formule en lecture unique, discrimination des signes, boule entière, C-238
Concepts — borne, modele, transfert, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Comment estimer le poids des arrivées d’un seul signe quand une direction possible peut ne recevoir aucune arrivée ?** À quatre entrées, 4 800 cibles ne reçoivent que du poids positif alors que leurs triples présentent les deux signes. À 49 entrées, on certifie un poids strictement positif pour une famille ne recevant que des arrivées négatives. Même en comptant toutes ses arrivées possibles, la contribution de cette famille demeure sous le seuil étudié.

**Que donne le contrôle des triples pour une cible de taille minimale 50 sur 49 entrées ?** Au moins 47 triples ont un biais d’au moins un quart. Une arrivée admissible sur l’un d’eux serait négative. Une cible qui ne reçoit que du poids positif doit donc recevoir un poids nul sur chacun de ces triples.

**Quelle mesure justifierait de reprendre la piste mise en pause ?** Il faudrait contraindre le poids effectif des arrivées ou leur compensation entre cibles. La borne devrait couvrir le reste et employer comme dénominateur toute la boule de fonctions.

## En mots simples

Pour chaque destination, on distingue les arrivées qui augmentent le total de celles qui le diminuent. Une direction peut autoriser des arrivées négatives sans en recevoir aucune. Connaître les directions possibles ne suffit donc pas à déterminer le signe du poids reçu. On a trouvé un groupe qui reçoit effectivement du poids négatif et on a borné ce qu’il peut apporter. Même en lui accordant toutes ses arrivées, il reste à mesurer la contribution des autres destinations.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Regrouper les arrivées par cible et comparer la masse d’une famille certifiée à un seuil mesuré sur la boule entière.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Greffer un fond de coût exact pour certifier des arrivées d’un seul signe. — ancrage : « Une fibre greffée avec un fond de coût exact certifie à 49 une masse négative unilatérale supérieure à 1,00694·10⁻⁷². »
- **Hypothèse qui rend l’outil applicable** — Une distance relative à une quadratique d’au plus un seizième garantit un biais non négatif sur tous les triples. — ancrage : « Une cible à distance relative au plus 1/16 d’une quadratique vérifie en revanche q_I≥0 sur tout triple. »
- **Forme d’obstacle levé** — Distinguer un signe d’arrivée imposé d’une garantie qu’un poids arrive effectivement dans cette direction. — ancrage : « Il fixe le signe de toute arrivée admissible sur ces triples à 49 et laisse ouverte la possibilité que leur poids soit nul. »
- **Ce que l’outil ne donne pas** — Le plafond de la famille élargie est inférieur au seuil suffisant du second moment. La fiche laisse ouverts le respect de ce seuil et la valeur du solde de toute la population.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Au contrôle complet sur quatre entrées, après les quatre triples, 4 912 cibles pures positives portent 32 384 unités de masse, 384 pures négatives en portent 2 688 et les 5 120 mixtes portent 35 328 unités. Le dénominateur est 435 968. Les pures apportent 137/1703 à J=5357/51090. Le module du solde vaut 164/1703 et la compensation entre soldes de cibles 39/1703. Parmi les pures positives, 4 800 ont une signature de triples des deux signes. [Calcul reproductible](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0055-cibles.txt)

À 49, toute cible de taille minimale 50 en circuits B₂ possède au moins 47 triples de biais q_I≥1/4, donc de signe entrant potentiellement négatif. Une cible pure positive exige l’absence de poids admissible dans toutes ces directions. La signature entièrement non positive impose au moins n−1+⌈(n+6)/27⌉ portes pour n≥6. Une cible à distance relative au plus 1/16 d’une quadratique vérifie en revanche q_I≥0 sur tout triple. Une fibre greffée avec un fond de coût exact certifie à 49 une masse négative unilatérale supérieure à 1,00694·10⁻⁷². Même en donnant à l’enveloppe élargie de cette construction toutes ses arrivées, sa contribution est au plus 2,09720·10⁻⁶. Le seuil suffisant utilisant le plafond de variation est τ²/U≈9,48973168·10⁻⁶. La masse du complément reste libre à cette échelle. [Démonstration des deux lemmes et du dictionnaire à douze variables](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0055.md) · [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0055-audit.md)

Aux vrais rayons exponentiels pour chaque c≥1 et 0<β≤1/4 fixés, la masse des pures négatives est strictement positive à toute longueur assez grande. Le sous-ensemble aux rôles fixes coûte O(n⁻⁵) sur la boule entière même en comptant toutes ses arrivées. Le plafond de 49 pour les rôles libres ne se transporte pas avec cet ordre. L’obstacle pour la voie signée porte sur u₊−u₋ et le solde des cibles mixtes à la même longueur. [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0055.md) · [[2 - Constatations du laboratoire/2026-11-28-annulation-commune-aux-cibles|Définition du flux d’arrivée]]

## Mise en pause et critère de reprise

Le 28 novembre 2026, la direction valide la clôture de CYC-0055 et met cette piste en pause. Le lemme des 47 triples est conservé. Il fixe le signe de toute arrivée admissible sur ces triples à 49 et laisse ouverte la possibilité que leur poids soit nul. [C-389, version 1](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-389)

Une reprise peut être proposée dès qu’un mécanisme précis contraint le poids effectif des arrivées ou leur compensation signée entre cibles et donne une borne sur la contribution de tout le reste, rapportée à la boule entière. Le mécanisme et sa borne peuvent être soumis à titre de conjecture.

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-annulation-commune-aux-cibles|Quelle annulation de signes contraires survit à la réintégration de toutes les cibles ?]] (éprouve le second moment proposé dans)
- précise : [[2 - Constatations du laboratoire/2026-11-28-intervalle-collectif-par-restrictions|Que peut-on borner sur le solde de toutes les sources restantes à 49 entrées ?]] (précise les limites de l’encadrement du solde de)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-surcout-et-composantes-xor-des-pivots|Quelle part de la boule porte les pivots dans une même composante XOR ou dans plusieurs ?]] (utilise le surcoût contrôlé dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-desequilibre-pondere-cibles-unilaterales.md`](../../../fiches/2026-11-28-desequilibre-pondere-cibles-unilaterales.md)
