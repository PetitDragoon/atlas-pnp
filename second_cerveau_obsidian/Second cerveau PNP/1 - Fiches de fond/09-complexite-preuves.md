---
aliases:
  - "Quelle borne sur les preuves suffirait à séparer P et NP ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/09-complexite-preuves.md"
---

# Quelle borne sur les preuves suffirait à séparer P et NP ?
Statut — Équivalence publiée en 1979
Relevé — 2026-11-27
Mots-clés — Cook, Reckhow, NP, coNP, tautologie, certificat, complexité des preuves
Concepts — verification, borne, modele, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Quand peut-on garantir une preuve courte pour chaque formule vraie dans tous les cas ?** Il faut une même règle de vérification et un même polynôme qui borne la longueur d’au moins une preuve de chaque tautologie. L’existence d’un tel système équivaut à NP = coNP. Une borne sur les preuves permises par une seule règle ne tranche pas cette égalité.

**Quels quantificateurs relient les preuves courtes de tautologies à NP = coNP ?** Un même système de Cook–Reckhow et un même polynôme doivent borner la longueur d’au moins une preuve pour chaque tautologie. L’existence de ce couple équivaut à NP = coNP.

**Pourquoi une réfutation exponentielle en résolution ne suffit-elle pas à séparer NP et coNP ?** Cette borne porte sur un système précis. Il faudrait, pour chaque système de preuve et chaque polynôme, une tautologie dont toutes les preuves dépassent cette borne.

## En mots simples

Une formule peut être vraie pour tous les choix de ses variables. On cherche une règle unique qui permette de vérifier rapidement une preuve courte pour chacune de ces formules. La limite de longueur doit dépendre de la taille de la formule de la même façon dans tous les cas. Pour exclure une telle garantie, il faudrait mettre en défaut chaque règle candidate et chaque limite polynomiale proposée.

## Ce qui a débloqué

- **Familles** — logique
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — On reformule l’égalité de deux classes en une condition de longueur sur les preuves de toutes les tautologies.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Caractériser NP = coNP par l’existence d’un système de preuve polynomialement borné pour les tautologies. — ancrage : « Il existe un tel système et un polynôme p pour lesquels toute tautologie φ possède une preuve de longueur au plus p(|φ|) si et seulement si NP = coNP. »
- **Hypothèse qui rend l’outil applicable** — Une seule règle de vérification et une seule borne polynomiale doivent convenir à toutes les tautologies. — ancrage : « Autrement dit, la même règle de vérification et le même polynôme doivent convenir à toutes les tautologies. »
- **Forme d’obstacle levé** — Il fallait préciser quels choix pouvaient dépendre de la formule et lesquels devaient être faits une fois pour toutes. — ancrage : « Un même système de Cook–Reckhow et un même polynôme doivent borner la longueur d’au moins une preuve pour chaque tautologie. »
- **Ce que l’outil ne donne pas** — Une borne dans un système donné laisse possible une preuve courte dans un autre.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Une tautologie est une formule vraie pour toute affectation des variables. Un système de preuve au sens de Cook et Reckhow permet de vérifier efficacement qu’un texte prouve une tautologie, et chaque tautologie y possède au moins une preuve. Voici le seuil décisif. Il existe un tel système et un polynôme p pour lesquels toute tautologie φ possède une preuve de longueur au plus p(|φ|) si et seulement si NP = coNP. Autrement dit, la même règle de vérification et le même polynôme doivent convenir à toutes les tautologies. [Cook et Reckhow, Journal of Symbolic Logic, mars 1979](https://www.cs.utoronto.ca/~sacook/homepage/cook_reckhow.pdf)

## Incidence sur P contre NP

Pour obtenir NP ≠ coNP par cette voie, il faudrait montrer que, pour chaque système et chaque polynôme candidat, une tautologie exige une preuve plus longue. Cela impliquerait P ≠ NP puisque P est fermée par complément. Une borne exponentielle en résolution établit déjà une limite sur toutes les preuves possibles dans ce système précis. Un système autorisant d’autres règles peut cependant produire une preuve courte de la même tautologie. De plus, l’existence de courtes preuves et le temps nécessaire pour les découvrir sont deux questions distinctes.

## Liaisons

- précise : [[1 - Fiches de fond/10-parites|Une borne assistée par IA sur les preuves qui manipulent des parités]] (situe la portée du système de preuve particulier étudié dans)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/09-complexite-preuves.md`](../../../fiches/09-complexite-preuves.md)
