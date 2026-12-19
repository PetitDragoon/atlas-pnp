---
aliases:
  - "Combien de portes faut-il à une fonction explicite ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/05-circuits.md"
---

# Combien de portes faut-il à une fonction explicite ?

Statut — Prépublications du 3 novembre (révision) et du 23 novembre 2026.
Relevé — 2026-11-27
Mots-clés — circuits booléens, B₂, 3-SAT, élimination de portes, disperseur affine, potentiel
Concepts — borne, modele, restriction, recherche
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Comment compter les portes indispensables à une fonction si elle risque de devenir constante dès qu’on fixe des entrées ?** La fonction étudiée prend encore les deux valeurs sur chaque sous-espace affine de la dimension requise. Les auteurs suivent alors combien de portes disparaissent lorsque des paramètres indépendants sont appariés et que le circuit se simplifie.

**Comment un disperseur affine intervient-il dans la borne de 4n − O(log n) portes ?** Il prend les deux valeurs sur chaque sous-espace affine de dimension d. Les restrictions ne peuvent donc rendre la fonction constante trop tôt. L’appariement donne 4n − O(d), puis on choisit d = O(log n).

**Que faudrait-il vérifier pour améliorer le coefficient 4 par un nouvel appariement ?** Il faudrait garantir le gain cumulé pour toutes les configurations obtenues au fil des restrictions, tout en conservant la dimension nécessaire au disperseur.

## En mots simples

On veut montrer qu’un certain calcul exige beaucoup de portes. On simplifie le circuit par étapes en comptant les portes qui disparaissent. Si la sortie devenait fixe trop tôt, on perdrait la possibilité de poursuivre ce décompte. La fonction choisie peut encore donner les deux réponses tant qu’il reste assez de choix indépendants. On peut ainsi cumuler les suppressions sur plusieurs étapes.

## Ce qui a débloqué

- **Familles** — combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Les restrictions portent sur des paramètres indépendants qui décrivent les entrées du circuit. La dimension affine restante contrôle le moment où la fonction peut devenir constante.
- **Sphère d’accueil** — algèbre
- **Outil** — Apparier les paramètres indépendants et cumuler les gains de portes pendant les restrictions. — ancrage : « Les auteurs apparient des paramètres indépendants décrivant les entrées et suivent le gain cumulé au fil des restrictions. »
- **Hypothèse qui rend l’outil applicable** — La fonction doit prendre les deux valeurs sur chaque sous-espace affine de la dimension prescrite. — ancrage : « Un disperseur affine prend les deux valeurs 0 et 1 sur chaque sous-espace affine de dimension d. »
- **Forme d’obstacle levé** — Il fallait empêcher une simplification de rendre la sortie constante avant d’avoir éliminé assez de portes. — ancrage : « Cette propriété empêche la fonction de devenir constante trop tôt quand on simplifie son circuit. »
- **Ce que l’outil ne donne pas** — L’argument annoncé ne garantit pas de coefficient supérieur à quatre.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce que mesure la borne

Un circuit B₂ autorise toutes les portes booléennes binaires, toute profondeur et la réutilisation des sorties. Mishra et Santhanam annoncent qu’une fonction explicite dans P exige au moins 4n − O(log n) portes sur n bits. La version du 19 octobre donnait 3,5n − o(n). [Versions du rapport ECCC](https://eccc.weizmann.ac.il/report/2026/260/)

## Ce qui fait fonctionner la preuve

Un disperseur affine prend les deux valeurs 0 et 1 sur chaque sous-espace affine de dimension d. Cette propriété empêche la fonction de devenir constante trop tôt quand on simplifie son circuit. Les auteurs apparient des paramètres indépendants décrivant les entrées et suivent le gain cumulé au fil des restrictions. Ils obtiennent 4n − O(d) et utilisent une construction avec d = O(log n). [Théorème 1.1](https://eccc.weizmann.ac.il/report/2026/260/revision/1/download/)

## Une borne sur 3-SAT

Yianni et Allahyar annoncent (17/7)n − O(n log log n / log n) portes pour décider 3-SAT avec un codage précis. Ici n = 3(2ʷ − 1)(w + 1) compte les bits de la formule lorsque w grandit. Les auteurs attribuent les idées de preuve à leur équipe et signalent l’assistance de Claude Code et Codex pour la formalisation et la rédaction. [Prépublication du 23 novembre, théorème 1.1 et déclaration des auteurs](https://arxiv.org/html/2611.30887v1)

## Question expérimentale

Une IA peut chercher des appariements quand le gain est minimal. Un contre-exemple réfute une règle universelle. Améliorer le coefficient 4 exigerait une preuve de progression couvrant toutes les configurations et préservant la dimension requise.

## Liaisons

- précise : [[1 - Fiches de fond/12-vp-vnp|Séparer VP et VNP, puis comprendre le passage au booléen]] (mesure dans le modèle booléen un coût différent de celui étudié dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Fiche d'origine, qui fait foi : [`fiches/05-circuits.md`](../../../fiches/05-circuits.md)
