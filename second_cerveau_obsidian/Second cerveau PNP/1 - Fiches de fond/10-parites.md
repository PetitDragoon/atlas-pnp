---
aliases:
  - "Une borne assistée par IA sur les preuves qui manipulent des parités"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/10-parites.md"
---

# Une borne assistée par IA sur les preuves qui manipulent des parités
Statut — Deux prépublications de 2026, formalisation Lean déclarée pour la première
Relevé — 2026-11-27
Mots-clés — Braun, résolution sur les parités, principe des tiroirs, Lean, multiplicateur commun, profondeur, Frege
Concepts — borne, verification, transfert, restriction, affine
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Comment montrer qu’une preuve doit être longue même si elle peut réutiliser toutes ses étapes précédentes ?** Pour le placement de plus d’objets que de cases, les cases sont codées en binaire et le système de preuve peut manipuler des équations de parité. Un même multiplicateur élimine les variables auxiliaires. La borne annoncée vaut même si l’on réutilise les lignes et si la profondeur est libre.

**Quelle borne Braun donne-t-il pour les tiroirs binaires en résolution sur les parités ?** Pour n = 2^ℓ et ℓ ≥ 32, toute réfutation exige plus de exp(n/(32768 ℓ²)) lignes, avec profondeur libre et réutilisation autorisée des lignes.

**Que peut changer un niveau de profondeur supplémentaire en Frege sémantique AC⁰[2] ?** Pour chaque d ≥ 2 fixé, une famille dépendant de d exige une taille superpolynomiale à profondeur d et admet des réfutations polynomiales à profondeur d + 1.

## En mots simples

On veut prouver qu’il est impossible de loger des objets dans des cases distinctes quand il y a plus d’objets que de cases. Une preuve peut raccourcir son texte en réutilisant plusieurs fois une conclusion déjà obtenue. Il faut donc compter les lignes même lorsque ces raccourcis sont permis. Avec les règles étudiées, on peut éliminer ensemble les variables ajoutées au calcul et montrer que toute preuve du placement impossible reste longue.

## Ce qui a débloqué

- **Familles** — algébrisation
- **Sphère de départ** — logique et preuve
- **Transformation** — On traduit une réfutation sur les parités en calcul polynomial, puis on élimine les variables auxiliaires introduites par cette traduction.
- **Sphère d’accueil** — algèbre
- **Outil** — Un multiplicateur polynomial commun élimine les variables auxiliaires en une fois. — ancrage : « Un même multiplicateur polynomial permet d’éliminer simultanément des variables auxiliaires. »
- **Hypothèse qui rend l’outil applicable** — La réfutation représente les cases en binaire dans le système de résolution sur les parités, avec n = 2^ℓ et ℓ ≥ 32. — ancrage : « Braun étudie un codage où chaque case est désignée en binaire. Toute réfutation dans le système de résolution sur les parités exige plus de exp(n/(32768 ℓ²)) lignes lorsque n = 2^ℓ et ℓ ≥ 32. »
- **Forme d’obstacle levé** — Il fallait minorer la longueur même quand les étapes antérieures sont réutilisables et que la profondeur est libre. — ancrage : « Pour n = 2^ℓ et ℓ ≥ 32, toute réfutation exige plus de exp(n/(32768 ℓ²)) lignes, avec profondeur libre et réutilisation autorisée des lignes. »
- **Ce que l’outil ne donne pas** — La borne dépend des règles de preuve. Dans l’extension décrite plus bas, la famille difficile dépend de la profondeur choisie.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Un résultat et sa vérification

Le principe des tiroirs interdit de placer n + 1 objets dans n cases distinctes. Braun étudie un codage où chaque case est désignée en binaire. Toute réfutation dans le système de résolution sur les parités exige plus de exp(n/(32768 ℓ²)) lignes lorsque n = 2^ℓ et ℓ ≥ 32. Les lignes peuvent réutiliser des résultats antérieurs et la profondeur est libre. Un même multiplicateur polynomial permet d’éliminer simultanément des variables auxiliaires. Braun décrit une assistance substantielle des modèles et fournit des preuves Lean 4 des résultats principaux avec leurs dépendances. Le protocole et les axiomes admis figurent en annexe C. La vérification par Lean est rapportée par l’auteur. [Braun, 19 septembre, version révisée le 3 novembre 2026](https://arxiv.org/abs/2609.23015v2) · [Code figé de la formalisation](https://github.com/kbr-/math-research/tree/8904bf09a5376f48a00d1c25d079bf0c6441502a)

## Une extension et sa limite

Alekseev et ses coauteurs extraient un argument de rang et l’étendent à des systèmes plus puissants. Pour chaque profondeur fixée d ≥ 2, ils construisent une famille dont les réfutations dans le système de Frege sémantique AC⁰[2] sont de taille superpolynomiale à profondeur d et polynomiale à profondeur d + 1. La famille dépend de d. Cette dépendance montre concrètement ce qu’un seul niveau de raisonnement supplémentaire peut changer et pourquoi la borne n’atteint pas tous les systèmes de preuve. [Rapport ECCC TR26-316, 10 novembre 2026](https://eccc.weizmann.ac.il/report/2026/316/)

## Liaisons

- compare : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (compare un autre usage de la structure linéaire avec le comptage traité dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Fiche d'origine, qui fait foi : [`fiches/10-parites.md`](../../../fiches/10-parites.md)
