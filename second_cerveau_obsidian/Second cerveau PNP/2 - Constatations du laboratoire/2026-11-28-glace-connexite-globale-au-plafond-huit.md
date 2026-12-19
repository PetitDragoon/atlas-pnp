---
aliases:
  - "Glace Ih de période quatre : quels états rejoignent la référence avec des cycles courts ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-connexite-globale-au-plafond-huit.md"
---

# Glace Ih de période quatre : quels états rejoignent la référence avec des cycles courts ?

Statut — Résultat partiel de CYC-0056. La connexité de toute la fibre sous plafond huit reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — glace Ih, cycle dirigé, connexité, orientation eulérienne, état compatible, quatre couches, mouvement local  
Concepts — modele, borne, restriction, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Peut-on relier deux orientations d’un réseau en ne retournant que des circuits courts et sans changer le sens d’une liaison imposée ?** En période quatre, trois familles entières rejoignent une référence commune par des cycles d’au plus huit liaisons. Un état extérieur à leur union la rejoint également. L’argument de cette fiche laisse en suspens le cas général où les positions varient d’une couche à l’autre.

**Toutes les orientations qui respectent la liaison 0 peuvent-elles rejoindre la même référence ?** Avec des cycles d’au plus huit liaisons, une même composante contient strictement plus de 293 189 511 188 489 orientations. La couverture de toutes les orientations de période quatre reste à établir.

**Un état sans mouvement pourrait-il donner un contre-exemple ?** Chacun des états admet un mouvement. Tout mouvement peut même être combiné avec un second cycle dirigé sans liaison commune. Une composante séparée, si elle existe, doit donc elle-même contenir des mouvements.

## En mots simples

On peut retourner les flèches d’un circuit si elles le parcourent toutes dans le même sens. On veut rejoindre une orientation de référence en utilisant seulement des circuits courts et en gardant une liaison fixe. Plusieurs groupes entiers y parviennent, parfois en passant par des états extérieurs au groupe de départ. La difficulté vient des couches voisines, car deux dispositions possibles séparément peuvent être incompatibles une fois juxtaposées. Le chemin construit quand une seule liaison verticale prend le sens choisi à chaque interface ne couvre donc pas tous les états.

## Ce qui a débloqué

- **Familles** — construction, local-global
- **Sphère de départ** — physique mathématique
- **Transformation** — Regrouper les orientations par positions aux interfaces et raccorder les familles à une référence en autorisant des états intermédiaires hors de la famille.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Relier les composantes obtenues sous une contrainte d’uniformité par des détours qui la quittent temporairement. — ancrage : « Le pont entre références et des détours explicites les rattachent toutes dès que l’on autorise les états intermédiaires de l’énoncé. »
- **Hypothèse qui rend l’outil applicable** — Conserver le sens imposé à la liaison observée. — ancrage : « La lecture impose A → B à la liaison 0. »
- **Forme d’obstacle levé** — Surmonter la fragmentation qui apparaît quand les colonnes doivent rester uniformes à chaque pas. — ancrage : « Si l’on exige que les colonnes restent uniformes à chaque pas, le calcul trouve 270 composantes. »
- **Ce que l’outil ne donne pas** — Aux poids intermédiaires, deux masques admissibles séparément peuvent être incompatibles sur des interfaces voisines.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les familles qui rejoignent P

La lecture impose A → B à la liaison 0. Dans la référence P, tous les types 0 et 1 vont de A vers B. Les autres vont de B vers A. À chaque interface, noter les positions des verticales orientées A → B. Le nombre de ces positions est le même aux quatre interfaces par le quota de chaque couche. Appelons-le m.

| Famille entièrement reliée à P | Orientations distinctes |
|---|---:|
| Les positions sont les mêmes aux quatre interfaces, pour tout m | 28 258 703 286 185 |
| m = 1, positions quelconques | 171 202 884 643 363 |
| m = 15, positions quelconques | 93 885 452 868 941 |

En retirant les deux recoupements, l’union compte exactement **293 189 511 188 489 états**. Des détours qui quittent temporairement une famille sont parfois nécessaires. Si l’on exige que les colonnes restent uniformes à chaque pas, le calcul trouve 270 composantes. Le pont entre références et des détours explicites les rattachent toutes dès que l’on autorise les états intermédiaires de l’énoncé. [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0056.md) · [Décomptes et vérificateurs](../../../laboratoire/07_EXPERIMENTS/CYC-0056/experience.md)

Un état supplémentaire de poids 2 est atteint en trois pas depuis P. Retourner d’abord les tours verticaux droits des colonnes 1 et 2, puis l’octogone (18, 16, 83, 81, 70, 71, 4, 5). Les quatre masques finaux valent 6, 20, 6, 6, en décimal. Cet état est hors des trois familles du tableau. [Certificat des trois retournements](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0056-fibre.json)

## Ce qui manque

Il faut encore couvrir tous les états où 2 ≤ m ≤ 14 et où les positions des verticales A → B varient selon l’interface, ou trouver deux états séparés malgré tous les mouvements autorisés. Sur les 250 cycles cachés de longueur six et les 653 de longueur huit, seuls les cycles dirigés dans l’état courant sont disponibles.

Au poids 1, on peut régler la position d’une verticale en modifiant deux couches et en fixant le reste. Au poids 8, certains couples de masques voisins sont irréalisables, même si chaque masque peut apparaître séparément. La preuve ne permet donc pas de prescrire arbitrairement les positions de l’interface centrale par la même procédure. [Obstacle de capacité](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0056.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-seuil-cycles-deux-orientations|Acquis de CYC-0053 pour deux références]]

## Suite

- **29 novembre 2026, CYC-0071** (renvoi ajouté le 2 décembre 2026 par la direction, sur remarque de GPT pendant la repasse complète, lot 11). La question laissée ouverte par le statut de cette fiche est tranchée : sous plafond huit, toute la fibre de période quatre est connexe, et huit est le plus petit plafond qui la connecte. Voir la fiche [[2 - Constatations du laboratoire/2026-11-29-glace-decagones-et-connexite-de-la-fibre|Retourner exactement un décagone et relier toute la fibre]], deuxième et troisième questions. Le statut d'origine reste écrit tel quel, comme trace de l'état au 28 novembre.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-glace-seuil-cycles-deux-orientations|Quelle longueur de cycle faut-il pour relier les deux orientations de la fiche 131 ?]] (étend à des familles entières la connexité de la paire étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-connexite-globale-au-plafond-huit.md`](../../../fiches/2026-11-28-glace-connexite-globale-au-plafond-huit.md)
