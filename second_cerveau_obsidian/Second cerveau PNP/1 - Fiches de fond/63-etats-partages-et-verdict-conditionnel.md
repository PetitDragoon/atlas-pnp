---
aliases:
  - "Quels états partagés faut-il conserver dans une relation de remplacement ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/63-etats-partages-et-verdict-conditionnel.md"
---

# Quels états partagés faut-il conserver dans une relation de remplacement ?

Statut — CYC-0040 clos au niveau 3 le 28 novembre 2026, démonstration sur une coupure reconnue et contrôles exhaustifs.  
Relevé — 2026-11-28  
Mots-clés — états partagés, interface, verdict conditionnel, frontière d’incidence, état essentiel, projection existentielle, deux liaisons, chemin XOR, somme de parités  
Concepts — compression, coupure, affine, decision, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Quelles valeurs internes faut-il conserver pour que deux parties d’une formule s’accordent sur une même solution ?** On conserve d’abord les variables visibles et les variables internes présentes des deux côtés. On peut ensuite oublier une valeur interne si la changer, toutes les autres valeurs de frontière fixées, ne change jamais le verdict du bloc. Deux extensions qui conviennent séparément peuvent être incompatibles sur une valeur partagée.

**Quels fils faut-il garder quand on remplace un bloc SAT par sa projection ?** On garde les ports et les états partagés, c’est-à-dire les noms privés qui figurent aussi dans le reste du circuit. Un état est essentiel si, à frontière fixée ailleurs, changer sa valeur change le verdict du bloc.

**Pourquoi deux branchements compatibles séparément peuvent-ils donner un faux OUI après projection ?** Sur le chemin XOR, le mot public 0101 admet une extension pour chacune des deux liaisons isolées. Ensemble, elles imposent y₁ = y₂, donc x₁ = 0, alors que le deuxième chiffre du mot vaut un. Il faut un même témoin pour les états partagés.

## En mots simples

Deux parties d’une formule peuvent chacune admettre une solution en exigeant des valeurs différentes pour une variable commune. Si on efface cette variable trop tôt, on risque d’accepter ensemble deux solutions incompatibles. On conserve donc les valeurs communes dans la description de ce que chaque partie permet. Une valeur peut être omise si la changer seule ne modifie jamais la réponse du bloc. Sur un chemin, les contraintes entre états successivement partagés suffisent à exprimer ce qui doit rester compatible.

## Ce qui a débloqué

- **Familles** — décomposition, logique
- **Sphère de départ** — logique et preuve
- **Transformation** — Remplacer le bloc par une relation sur ses ports et ses états partagés, puis tester lesquels influent effectivement sur cette relation.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Projeter les variables propres au bloc en gardant la frontière commune. — ancrage : « La projection existentielle conserve d’abord ces noms et les ports incidents. »
- **Hypothèse qui rend l’outil applicable** — Une fois le bloc et le contexte reconnus, la frontière doit comprendre les noms internes figurant des deux côtés. — ancrage : « Pour un bloc B ainsi trouvé et le contexte E, ses états partagés sont exactement les noms non publics qui figurent dans B et dans E. »
- **Forme d’obstacle levé** — Il fallait imposer un seul témoin interne aux liaisons que le mot public satisfait séparément. — ancrage : « Il faut un même témoin pour les états partagés. »
- **Ce que l’outil ne donne pas** — La coupure peut produire plusieurs candidats également valides pour la désignation du bloc historique.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

CYC-0040 reçoit toutes les occurrences du DIMACS et les seuls ports publics. Il repère les quartets de ternaires qui codent une transition XOR sur un port et deux noms privés. Dans le reste des occurrences, il forme les composantes reliées par des noms privés. Pour un bloc B ainsi trouvé et le contexte E, ses états partagés sont exactement les noms non publics qui figurent dans B et dans E. La projection existentielle conserve d’abord ces noms et les ports incidents. Elle préserve ainsi le verdict pour chaque affectation de tous les ports et de tous les états partagés. Dans un bloc binaire, ou binaire après fixation d’une garde publique, un test par 2-SAT reconnaît ensuite les états dont la valeur peut modifier la relation locale. Tout autre état peut être omis de la relation, même si le contexte continue de le contraindre. [Règle et implémentation](../../../laboratoire/07_EXPERIMENTS/CYC-0040/partage.py) · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0040.md)

Sur le chemin de trois transitions y_(i+1)=y_i⊕x_i, la phase initiale est libre. Un bloc impose t=u. Le relier à y₁ ou à y₂ par égalité préserve séparément les mêmes 12 mots publics. Pour le même ensemble de 64 affectations des quatre ports et de y₁,y₂, il en reste 24 sans liaison, 12 avec la première seule, 12 avec la seconde seule, puis 6 avec les deux. La liaison double impose y₁=y₂=u et donc x₁=0. Dans l’ordre u,x₁,x₂,x₃, le mot 0101 passe chacun des contrôles individuels et échoue à leur conjonction. [DIMACS des deux liaisons](../../../laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf) · [Oracle et faux OUI après oubli](../../../laboratoire/07_EXPERIMENTS/CYC-0040/oracle.json)

En prenant le chemin pour bloc, avec zéro ou un état partagé, il n’impose aucune relation à sa frontière. Avec s≥2 états partagés, les s−1 équations de parité des segments successifs suffisent et tous ces états sont essentiels. Sur un cycle simple, la fermeture impose une équation publique pour zéro ou un état partagé. Avec plusieurs états ce sont les s équations des arcs entre sites successifs, dernier retour compris. Le coût est linéaire en longueur du cœur et en nombre d’états pour une représentation en équations XOR. Le côté binaire admet, lui, au plus deux tranches de O((r+s+1)²) clauses pour r ports incidents. Une table exhaustive pour un seul mot afficherait 2ˢ valeurs. [Projection affine](../../../laboratoire/07_EXPERIMENTS/CYC-0040/affine40.py) · [Vérification sur les deux côtés](../../../laboratoire/07_EXPERIMENTS/CYC-0040/controle_affine.py)

La désignation historique requiert que le bloc coïncide avec une composante de la coupure reconnue. Deux copies indiscernables sur les mêmes ports peuvent donner deux candidats valides. Les mesures séparent la découverte depuis le DIMACS, la construction symbolique des clauses et le coût d’une éventuelle énumération. [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md) · [[1 - Fiches de fond/62-composantes-privees-et-projection-par-resolution|Cycle précédent sur les blocs séparés]]

## Liaisons

- prolonge : [[1 - Fiches de fond/62-composantes-privees-et-projection-par-resolution|Retrouver le bloc gardé quand le contexte contient des binaires]] (prolonge la découverte de composantes séparées de)
- s'appuie sur : [[1 - Fiches de fond/28-supports-sat-par-resolution|Comprimer les états prolongeables de SAT par résolution binaire]] (applique aux états partagés la projection existentielle de)
- s'appuie sur : [[1 - Fiches de fond/61-binaires-et-tomographie-du-cycle-attache|Retrouver trois ports par les binaires et projeter la relation du cycle attaché]] (reprend la vérification des mots du bord de)
- éclaire : [[2 - Constatations du laboratoire/2026-11-28-parite-deux-clauses-impliquees|Deux clauses impliquées éprouvent la reconnaissance de la parité]] (éclaire, par un test de parité porté sur la projection existentielle du bloc sur ses ports, qui ne dépend que des solutions et résiste donc à l'ajout d'une clause impliquée, le manque constaté dans (pont jugé fort à l'aveugle le 3 décembre 2026, non démontré))

## Liens Obsidian

- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/63-etats-partages-et-verdict-conditionnel.md`](../../../fiches/63-etats-partages-et-verdict-conditionnel.md)
