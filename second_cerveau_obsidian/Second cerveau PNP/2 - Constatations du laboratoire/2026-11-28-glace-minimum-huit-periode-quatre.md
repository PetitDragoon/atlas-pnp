---
aliases:
  - "En période quatre, huit lectures sont le minimum pour tromper les contrôles de la glace"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-minimum-huit-periode-quatre.md"
---

# En période quatre, huit lectures sont le minimum pour tromper les contrôles de la glace

Statut — Démonstration géométrique sur le réseau complet de période 4, recoupée par un inventaire exhaustif.  
Relevé — 2026-11-28  
Mots-clés — glace Ih, minimum de lectures, propagation stabilisée, tranches, quatrième coupe, couplage, flot, Hall  
Concepts — modele, decision, coupure, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Combien de flèches faut-il fixer pour empêcher tout équilibre sans qu’aucun site ne révèle de contradiction ?** En période quatre, sept flèches ou moins laissent toujours une orientation complète si les déductions locales se stabilisent sans contradiction. Huit flèches suffisent à imposer une sortie de trop sur le bord d’une région.

**Le flot peut-il refuser un masque de sept lectures que la propagation accepte ?** En période quatre, toute prescription d’au plus sept liaisons qui atteint le point fixe sans contradiction admet une orientation complète.

**Pourquoi le minimum huit est-il nouveau si l’on connaissait déjà ce témoin ?** Retirer une lecture du témoin vérifie seulement ses huit sous-masques de taille sept. La borne inférieure couvre tous les choix de liaisons, dans les deux sens, sur le réseau entier.

## En mots simples

Fixer trop de flèches vers l’extérieur d’une région empêche d’équilibrer ses entrées et ses sorties. Avec au plus sept flèches fixées, une région qui pourrait poser ce problème aurait un bord très court. L’un des deux côtés de ce bord contient alors au plus six sites. Une fois les déductions locales terminées, ces sites gardent assez de places pour les liaisons libres. Avec huit flèches, une région plus grande peut déjà avoir une sortie de trop.

## Ce qui a débloqué

- **Familles** — réduction, combinatoire
- **Sphère de départ** — physique mathématique
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Appliquer le critère de Hall aux deux entrées à pourvoir en chaque site. — ancrage : « Le théorème de Hall appliqué aux deux places entrantes de chaque site montre que toute prescription impossible force trop de sorties sur la frontière d’une région. »
- **Hypothèse qui rend l’outil applicable** — Une impossibilité imposée par au plus sept flèches aurait un bord d’au plus douze liaisons. — ancrage : « S’il y a au plus sept lectures initiales, cette frontière compte au plus douze liaisons. »
- **Forme d’obstacle levé** — Ramener tout excès éventuel à une rive assez petite pour y contrôler les places restantes. — ancrage : « Dans le réseau de période quatre, une telle frontière a toujours une rive d’au plus six sites. »
- **Ce que l’outil ne donne pas** — La preuve du minimum repose sur la géométrie de la période quatre.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Pourquoi sept lectures sont-elles toujours détectées en cas d’impossibilité ?

Une orientation autorisée doit donner deux entrées et deux sorties à chacun des 128 sites. Le théorème de Hall appliqué aux deux places entrantes de chaque site montre que toute prescription impossible force trop de sorties sur la frontière d’une région. S’il y a au plus sept lectures initiales, cette frontière compte au plus douze liaisons. Ce raisonnement porte sur la prescription avant les déductions.

Dans le réseau de période quatre, une telle frontière a toujours une rive d’au plus six sites. Pour le voir, on partage les 256 liaisons en deux familles de seize cycles. Au plus six cycles peuvent traverser la frontière. Tous les autres sont reliés entre eux par des intersections et se trouvent sur la même rive. L’autre rive a au plus neuf sites, borne que l’absence de carrés ramène à six en comptant les paires de voisins. Sur six sites, toute sous-région a au plus autant de liaisons internes que de sites. Au point fixe, chaque site encore incident à une liaison libre garde au moins une sortie disponible. Ces capacités suffisent à exclure tout excès de sorties sur ce petit bord, quelle que soit la cascade antérieure. Le raisonnement vaut aussi pour les entrées en renversant toutes les flèches. [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0046.md)

L’inventaire indépendant retrouve 483 776 coupes non triviales de bord au plus douze. La plus grande petite rive a six sites. Seules les deux façons de désigner une même coupe ont été identifiées. [Inventaire détaillé](../../../laboratoire/07_EXPERIMENTS/CYC-0046/experience.md)

## Où le flot détecte-t-il la première impossibilité invisible aux contrôles ?

Avec la numérotation du programme à partir de zéro, le masque est

```text
4=0, 16=0, 23=1, 25=0, 68=1, 80=1, 85=1, 151=0.
```

Les huit lectures touchent seize sites distincts. La propagation atteint donc immédiatement son point fixe. Les douze tranches historiques et la quatrième coupe passent. Sur les quatorze liaisons du bord de la région {3, 9, 10, 11, 34, 40, 42, 43}, il faudrait sept entrées et sept sorties. Huit lectures sortent déjà de cette région. Ses seize places entrantes ont au total quinze liaisons candidates, neuf internes et six libres sur le bord. Le couplage atteint exactement 255 places sur 256. [Certificat complet et recalculable](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0046-glace.json)

Le résultat fixe le minimum à huit en période quatre. Le même témoin se transporte à toutes les périodes paires dès quatre. La borne inférieure aux périodes supérieures reste ouverte. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Construction transportable de CYC-0026]]

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Huit lectures de glace incompatibles à toutes les périodes paires dès quatre]] (résout la question de minimalité en période quatre laissée ouverte dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-minimum-huit-periode-quatre.md`](../../../fiches/2026-11-28-glace-minimum-huit-periode-quatre.md)
