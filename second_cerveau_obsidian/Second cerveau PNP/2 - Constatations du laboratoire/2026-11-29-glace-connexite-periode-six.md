---
aliases:
  - "Glace de période six · quels états rejoignent P au plafond douze ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-glace-connexite-periode-six.md"
---

# Glace de période six · quels états rejoignent P au plafond douze ?

Statut — Raccords démontrés et contre-examinés. La connexité de la fibre entière reste ouverte.  
Relevé — 2026-11-29  
Mots-clés — glace Ih, connexité, cycle dirigé, orientation eulérienne, poids vertical, détour, couplage parfait  
Concepts — modele, borne, restriction, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Comment rejoindre une orientation de référence si chaque premier mouvement augmente le nombre de flèches à corriger ?** À distance vingt-quatre, une orientation n’a que des voisins plus éloignés et rejoint pourtant la référence en dix mouvements. Pour deux familles entières, on peut organiser les modifications couche par couche ou feuillet par feuillet. Pour les autres classes de poids intermédiaire, on ne sait pas toujours préparer la traversée voulue.

**Jusqu’où la distance à P peut-elle guider la descente ?** Tous les états à distance strictement inférieure à 24 rejoignent P en au plus cinq pas sans hausse de distance. À distance 24, le trajet vérifié pour l’hélice doit d’abord s’en éloigner.

**Que doit encore démontrer un argument de connexité ?** Il faudrait préparer des traversées depuis chaque classe restante de poids intermédiaire. Un trajet de 138 pas y parvient depuis un état de poids 18.

## En mots simples

On veut changer le sens de certaines flèches par petits groupes jusqu’à retrouver une orientation donnée. Parfois tous les premiers gestes augmentent le nombre de flèches à corriger. Pour deux familles de départ, on sait modifier une couche en remettant les autres en place, puis recommencer. Pour les états restants, on ne sait pas toujours préparer le passage qui permettrait de changer de poids.

## Ce qui a débloqué

- **Familles** — décomposition, construction
- **Sphère de départ** — physique mathématique (orientations du réseau de glace)
- **Transformation** — Décomposer les orientations uniformes en couplages par couche ou par feuillet, puis raccorder les modifications sur le réseau entier.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Décomposer en couplages parfaits les couches ou les feuillets libres. — ancrage : « Les deux décompositions en couplages parfaits donnent respectivement 263 640 et 281 268 possibilités dans une couche ou un feuillet libre. »
- **Hypothèse qui rend l’outil applicable** — Le changement choisi dans une classe doit pouvoir s’effectuer en restaurant les autres couches ou feuillets. — ancrage : « Les calculs de préparation vérifient qu’un changement dans une classe restaure les autres couches ou feuillets. »
- **Forme d’obstacle levé** — Il fallait passer d’une modification dans une seule classe à un chemin sur l’orientation complète. — ancrage : « Les calculs de préparation vérifient qu’un changement dans une classe restaure les autres couches ou feuillets. Cela donne des chemins depuis chaque orientation complète. »
- **Ce que l’outil ne donne pas** — Les classes restantes de poids intermédiaire ne sont pas toutes raccordées par la preuve.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Deux familles entièrement reliées

Dans le réseau à 432 sites et 864 liaisons, la liaison 0 reste orientée de A vers B. Toutes les orientations compatibles dont les verticales ont le même sens rejoignent P par retournements cachés dirigés d’au plus douze liaisons. Toutes celles dont les 216 liaisons de type 0 vont de A vers B le rejoignent aussi. Les deux décompositions en couplages parfaits donnent respectivement 263 640 et 281 268 possibilités dans une couche ou un feuillet libre. Les calculs de préparation vérifient qu’un changement dans une classe restaure les autres couches ou feuillets. Cela donne des chemins depuis chaque orientation complète. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0077.md) · [Excursions entre feuillets](../../../laboratoire/07_EXPERIMENTS/CYC-0077/a_excursions.md)

## Jusqu’où la distance à P peut-elle guider la descente ?

Les 342 074 états à distance de Hamming strictement inférieure à 24 rejoignent P en au plus cinq pas, sans hausse de distance. Dès la distance 24, une hélice a 893 voisins, tous plus loin de P. Elle rejoint pourtant P en dix mouvements. Les distances successives sont 24, 28, 32, 36, 24, 36, 32, 28, 16, 12 et 0. [Formalisation et vérificateurs](../../../laboratoire/07_EXPERIMENTS/CYC-0077/formalisation.md)

## Que doit encore démontrer un argument de connexité ?

Une composante distincte de celle de P devrait rester entièrement dans les poids verticaux 1 à 35 et conserver au moins une liaison de type 0 orientée de B vers A dans chacun de ses états. Le poids commun des six interfaces ne peut changer que sur 3 317 supports transversaux de longueur douze, chacun devant être dirigé au moment du retournement. À poids fixé, 52 540 autres supports peuvent préparer ces traversées. Un état de poids 18 a 1 112 premiers mouvements, tous à poids constant, et rejoint le poids 0 en 138 pas. La préparation d’une traversée appropriée depuis chaque classe restante est ouverte. La borne générale sur le seuil est 12 à 192 inclus, parmi les entiers pairs. [Transitions restantes](../../../laboratoire/07_EXPERIMENTS/CYC-0077/passages_mixtes.md) · [Contre-examen et borne supérieure](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0077-critique.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0077-audit.md)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-29-glace-mobilite-au-plafond-douze|Glace Ih de période six · chaque orientation dispose d’un mouvement au plafond douze]] (prolonge la mobilité en période six par des trajets complets depuis deux familles uniformes dans)
- éprouve : [[2 - Constatations du laboratoire/2026-11-29-glace-decagones-et-connexite-de-la-fibre|Glace Ih de période quatre · retourner exactement un décagone et relier toute la fibre]] (éprouve en période six la descente en distance employée pour la fibre de période quatre dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-glace-seuil-cycles-deux-orientations|Quelle longueur de cycle faut-il pour relier les deux orientations de la fiche 131 ?]] (utilise la borne inférieure de douze pour la paire de références étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-glace-connexite-periode-six.md`](../../../fiches/2026-11-29-glace-connexite-periode-six.md)
