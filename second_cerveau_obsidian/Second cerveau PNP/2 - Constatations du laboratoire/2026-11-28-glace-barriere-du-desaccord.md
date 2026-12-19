---
aliases:
  - "Glace Ih en période quatre — combien faut-il remonter avant d’aligner les interfaces ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-barriere-du-desaccord.md"
---

# Glace Ih en période quatre — combien faut-il remonter avant d’aligner les interfaces ?

Statut — Contre-exemple certifié à deux règles de descente, CYC-0059. La descente avec détours arbitraires reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — glace Ih, désaccord, interfaces, poids huit, chemin de descente, cycle dirigé, orientation eulérienne  
Concepts — modele, borne, restriction, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Combien de changements faut-il pour réduire les différences entre quatre couches, et peut-on y parvenir sans d’abord les augmenter ?** Pour le profil étudié, toute première amélioration demande au moins quatre mouvements et impose d’abord une hausse de quatre à six. Sur un état complet de ce profil, quatre retournements réalisent les deux minima. Un autre état montre que minimiser la longueur du chemin et minimiser son pic peuvent demander des chemins différents.

**Peut-on toujours faire baisser le désaccord sans dépasser sa valeur initiale ?** À partir d’un état complet de poids huit, il faut monter de quatre à six avant de pouvoir atteindre zéro. Cette barrière persiste même après un nombre arbitraire de pas à quatre. Elle vaut pour toutes les orientations réalisables ayant le même profil de différences successives (0000, 0401, 0000, 0401) en hexadécimal. Les 903 supports cachés sont pris en compte.

**Trois retournements suffisent-ils si l’on autorise toutes les hausses ?** Le même profil exclut toute baisse en trois pas. Un état explicite réalise les deux minima par quatre octogones dirigés. Le désaccord évolue de 4 à 6, puis à 4, 4 et 0. À l’arrivée, les quatre masques coïncident et CYC-0056 donne le raccord à la référence P. [Preuve, état et cycles ordonnés](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0059.md) · [Vérificateur](../../../experiences/glace_barriere_desaccord.py)

## En mots simples

On cherche à faire coïncider quatre configurations en ne changeant à chaque pas que les flèches d’un circuit autorisé. On pourrait espérer faire décroître leur écart tout au long du chemin. Sur un exemple, il faut d’abord augmenter cet écart et effectuer au moins quatre mouvements avant de l’améliorer. Sur un autre, le chemin qui monte le moins prend plus de temps que le chemin le plus court. Les chemins vérifiés concernent des états précis.

## Ce qui a débloqué

- **Familles** — transformation, construction
- **Sphère de départ** — physique mathématique
- **Transformation** — Suivre le profil des différences entre interfaces pour exclure des chemins, puis réaliser les bornes par des cycles dirigés sur un état complet.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Exclure les descentes trop courtes par le profil des différences, indépendamment des flèches horizontales. — ancrage : « L’argument sur le profil fournit des bornes inférieures indépendantes des flèches horizontales. »
- **Hypothèse qui rend l’outil applicable** — Pour transporter la barrière à une autre orientation, celle-ci doit être réalisable et avoir le même profil. — ancrage : « Elle vaut pour toutes les orientations réalisables ayant le même profil de différences successives (0000, 0401, 0000, 0401) en hexadécimal. »
- **Forme d’obstacle levé** — Prouver que passer par une valeur plus haute est inévitable avant l’alignement dans l’exemple. — ancrage : « À partir d’un état complet de poids huit, il faut monter de quatre à six avant de pouvoir atteindre zéro. »
- **Ce que l’outil ne donne pas** — Les bornes d’impossibilité valent pour tout le profil. Le chemin dirigé qui atteint les deux minima est donné sur un état explicite.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Portée

Une preuve de descente pour tout état à interfaces distinctes doit permettre des hausses et des détours au-delà de trois pas. L’argument sur le profil fournit des bornes inférieures indépendantes des flèches horizontales. L’existence d’un chemin d’alignement requiert des inversions dirigées dans chaque orientation courante. Les témoins considérés rejoignent P. La couverture de toute la fibre demeure ouverte. [[2 - Constatations du laboratoire/2026-11-28-glace-connexite-globale-au-plafond-huit|Acquis sur les masques égaux]] · [Reproduction](../../../laboratoire/07_EXPERIMENTS/CYC-0059/experience.md)

## Suite

- **29 novembre 2026, CYC-0071** (renvoi ajouté le 2 décembre 2026 par la direction, sur remarque de GPT pendant la repasse complète, lot 11, et lecture de l'autre session). La question qualitative laissée ouverte ici, la couverture de toute la fibre, est tranchée dans le même modèle : tout état de la fibre de période quatre rejoint P par retournements de cycles cachés dirigés. La descente enchaîne des règles d'au plus cinq cycles, dont les états intermédiaires sont quelconques, et le rang décroît strictement d'une règle à la suivante ([normalisation, « Règles de descente »](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0071-normalisation.md) ; fiche [[2 - Constatations du laboratoire/2026-11-29-glace-decagones-et-connexite-de-la-fibre|Retourner exactement un décagone et relier toute la fibre]]). Les détours arbitraires suffisent donc à aligner les interfaces. La question quantitative de cette fiche reste ouverte : la normalisation laisse en attente la hauteur optimale des détours au poids huit, et les bornes du pic données ici restent les seules connues. Le statut d'origine reste écrit tel quel.

## Autres questions

**Le chemin le plus court réalise-t-il toujours le plus petit pic ?** Un autre état de poids huit demande quatre pas avec un pic de huit, ou sept pas si le pic est limité à six. Le contrôle sous plafond suit les flèches de chaque état complet. Dès le premier pas, chacun des 56 cycles dirigés de cet état augmente le désaccord. [Témoin et code indépendant](../../../laboratoire/07_EXPERIMENTS/CYC-0059/a.md)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-glace-connexite-globale-au-plafond-huit|Glace Ih de période quatre : quels états rejoignent la référence avec des cycles courts ?]] (précise la difficulté de rattacher les états mixtes étudiés dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-barriere-du-desaccord.md`](../../../fiches/2026-11-28-glace-barriere-du-desaccord.md)
