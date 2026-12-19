---
aliases:
  - "Les 112 erreurs minimales de la glace de période 2"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-quatrieme-coupe.md"
---

# Les 112 erreurs minimales de la glace de période 2

Statut — Classification finie de CYC-0023 sur le réseau numéroté de période 2.  
Relevé — 2026-11-28  
Mots-clés — glace Ih, hypercube, propagation locale, point fixe, quatrième coupe, minimalité, dénombrement, géométrisation, invariants  
Concepts — modele, decision, coupure, verification
Repasse — 2026-11-29, Claude (agent de repasse 1) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Pourquoi un filtre qui propage les déductions locales et compare entrées et sorties à travers trois coupes laisse-t-il passer des orientations observées contradictoires, quand chaque sommet doit recevoir deux arêtes et en émettre deux ?** Sur le réseau de seize sommets, il faut au moins cinq arêtes observées pour tromper ce filtre, et il en manque alors 112. Toutes imposent cinq traversées d’une même quatrième coupe dans le même sens. Renuméroté, le réseau est un hypercube de dimension quatre et cette coupe est la moitié définie par la quatrième coordonnée ; ajouter son bilan élimine les 112 erreurs.

**Sur le réseau de glace de période deux, combien de flèches faut-il pour tromper la propagation et les six tranches ?** Cinq lectures distinctes suffisent et quatre ne suffisent jamais. L’inventaire couvre tous les masques signés de ces tailles sur les 16 sites de l’hypercube Q₄.

**Quelle coupe détecte les 112 contradictions minimales manquées à cinq flèches ?** La moitié définie par la quatrième coordonnée h = x ⊕ y ⊕ k ⊕ s a huit liaisons de bord, dont quatre doivent entrer. Prescrire cinq de ces huit liaisons dans le même sens donne 56 choix dans chacun des deux sens, soit 112 masques.

## En mots simples

On observe peu à peu le sens de flèches dans un petit réseau où chaque sommet doit recevoir deux flèches et en émettre deux. Un filtre rapide refuse les observations contradictoires en propageant les déductions locales et en comparant, pour trois coupes du réseau, les flèches qui entrent et qui sortent. Il laisse pourtant passer des contradictions qui portent sur une coupe qu’il n’examine pas. En renumérotant les sommets, le réseau devient un cube à quatre dimensions, et la coupe oubliée apparaît comme la quatrième direction. Un argument sur les petites coupes de ce cube montre qu’il n’y en a pas d’autre à examiner pour cinq observations.

## Ce qui a débloqué

- **Familles** — géométrisation, invariants
- **Sphère de départ** — physique mathématique (glace Ih, réseau numéroté de période 2)
- **Transformation** — poser h = x ⊕ y ⊕ k ⊕ s, ce qui identifie les 16 sites et les 32 liaisons au graphe de l’hypercube Q₄.
- **Sphère d’accueil** — combinatoire et graphes (hypercube Q₄, petites coupes)
- **Outil** — bilan des entrées et sorties sur la moitié h = 1, dont les huit liaisons de bord ne se touchent pas ; classification des coupes de Q₄ de frontière au plus huit ; énumération des 2 970 orientations complètes. — ancrage : « La moitié définie par la quatrième coordonnée h = x ⊕ y ⊕ k ⊕ s a huit liaisons de bord, dont quatre doivent entrer. Prescrire cinq de ces huit liaisons dans le même sens donne 56 choix dans chacun des deux sens, soit 112 masques. »
- **Hypothèse qui rend l’outil applicable** — toute orientation complète fait entrer quatre flèches dans la moitié h = 1 et en fait sortir quatre ; pour mettre une coupe en défaut avec cinq lectures, sa frontière doit compter au plus huit liaisons. — ancrage : « Pour mettre en défaut une coupe avec cinq lectures, sa frontière doit compter au plus huit liaisons. »
- **Forme d’obstacle levé** — il fallait détecter un déséquilibre réparti sur une coupe que le filtre n’examinait pas, alors qu’on savait seulement contrôler les quotas locaux et trois coupes. — ancrage : « Un filtre rapide refuse les observations contradictoires en propageant les déductions locales et en comparant, pour trois coupes du réseau, les flèches qui entrent et qui sortent. Il laisse pourtant passer des contradictions qui portent sur une coupe qu’il n’examine pas. »
- **Ce que l’outil ne donne pas** — le domaine vérifié couvre les masques signés de zéro à cinq lectures en période 2 seulement.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Il faut **au moins cinq liaisons distinctes observées** pour que la propagation à stabilisation et les six tranches acceptent des observations incompatibles. Avec exactement cinq lectures, le filtre historique manque **112 cas**. Tous imposent cinq traversées d'une même coupe dans un même sens. Ajouter le bilan des entrées et sorties de cette coupe élimine les 112 erreurs. Le domaine vérifié couvre tous les masques signés de zéro à cinq lectures en période 2. [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Témoin initial et comparaison des 75 cas]]

## La coordonnée qui manquait

Chaque site s'écrit (x, y, k, s), où x, y et k sont les coordonnées de sa cellule et où s vaut 0 pour son site A et 1 pour son site B. Posons h = x ⊕ y ⊕ k ⊕ s. L'application vers **(x, y, k, h)** donne les seize mots de quatre bits, car on retrouve s par le même calcul à partir de h. Dans une liaison A–B d'une même cellule, seul h change. Dans les trois autres types de liaisons, s et l'une des coordonnées x, y, k changent, ce qui conserve h. Les 32 liaisons sont distinctes et relient exactement les paires de mots à distance un. C'est le graphe de l'hypercube Q₄.

Les six tranches du programme sont les deux moitiés de chacune des trois premières coordonnées, soit trois coupes distinctes. La région **{1, 2, 4, 7, 8, 11, 13, 14}** est la moitié h = 1. Les huit liaisons de son bord sont **0, 4, 8, 12, 16, 20, 24, 28**. Elles ne se touchent pas. Prescrire cinq d'entre elles ne déclenche donc aucune déduction locale. Ces liaisons ne traversent aucune des trois autres coupes.

Toute orientation complète doit faire entrer quatre flèches dans cette moitié et en faire sortir quatre. On peut choisir cinq liaisons parmi huit de 56 façons. Les orienter toutes vers la région ou toutes vers son complément donne **2 × 56 = 112** prescriptions incompatibles que les six tranches laissent passer. On compte un ensemble de liaisons avec leurs sens, indépendamment de l'ordre des lectures. L'exhaustivité de la comparaison ci-dessous établit que ce sont les seules erreurs de cette taille.

La démonstration donne aussi une raison géométrique à cette classification. Pour mettre en défaut une coupe avec cinq lectures, sa frontière doit compter au plus huit liaisons. Dans Q₄, le plus petit côté d'une telle coupe a soit au plus quatre sommets, soit huit sommets formant une moitié coordonnée. Dans le premier cas, toute violation du bilan finit par contredire un quota local pendant la propagation. Il ne reste donc que les quatre coupes de coordonnées à examiner. [Démonstration par les petites coupes](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0023.md)

## Inventaire face aux 2 970 orientations complètes

| Liaisons observées | Masques signés | Masques sans prolongement | Manqués par les six tranches après propagation | Manqués avec la quatrième coupe |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 |
| 1 | 64 | 0 | 0 | 0 |
| 2 | 1 984 | 0 | 0 | 0 |
| 3 | 39 680 | 128 | 0 | 0 |
| 4 | 575 360 | 7 904 | 0 | 0 |
| 5 | 6 444 032 | 237 312 | 112 | 0 |

Les **7 061 121** masques sont parcourus par indices de liaison strictement croissants, avec deux sens par liaison. À chaque cardinal r, le total est contrôlé contre C(32,r) × 2ʳ. Pour décider l'existence indépendamment des filtres, on énumère les orientations complètes en choisissant deux sorties pour chaque site A, puis en vérifiant deux entrées pour chaque site B. Parmi les 6⁸ choix, 2 970 conviennent. Chaque lecture conserve une partie de ces orientations. L'intersection des parties indique exactement s'il reste un état compatible.

Le programme applique le filtre historique à chaque masque dont l'intersection est vide. Un état complet compatible satisfait nécessairement chaque quota et chaque bilan de coupe, donc aucun masque écarté de cette comparaison ne peut constituer une erreur. Les prescriptions manquées sont recueillies avec leurs indices et leurs bits, puis comparées **en tant qu'ensembles** aux deux familles de 56. Après fermeture, la nouvelle règle exige que l'écart absolu entre entrées et sorties connues sur le quatrième bord soit au plus égal au nombre de liaisons de ce bord encore libres. [Inventaire détaillé](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0023-glace.json)

## Reproduire

Depuis la racine du dépôt, la commande suivante imprime les compteurs et les quatre frontières. Dans le programme, `FiltrePeriodeDeux().verdicts(observations)` donne les verdicts du filtre historique et du filtre augmenté, sans consulter les orientations complètes.

```sh
python3 -B experiences/seuil_glace_periode_deux.py
```

[Programme de classification](../../../experiences/seuil_glace_periode_deux.py)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Glace Ih après propagation locale jusqu’à stabilisation]] (démontre la minimalité en période deux et classifie les erreurs du filtre de)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-quatrieme-coupe.md`](../../../fiches/2026-11-28-glace-quatrieme-coupe.md)
