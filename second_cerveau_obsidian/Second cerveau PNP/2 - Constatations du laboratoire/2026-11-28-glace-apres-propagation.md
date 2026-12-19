---
aliases:
  - "Glace Ih après propagation locale jusqu’à stabilisation"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-apres-propagation.md"
---

# Glace Ih après propagation locale jusqu’à stabilisation

Statut — Bilan expérimental de CYC-0020, complément de CYC-0016.  
Relevé — 2026-11-28  
Mots-clés — glace Ih, propagation locale, point fixe, orientation forcée, extinction, comptage, flot entier  
Concepts — modele, decision, coupure, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Comment savoir si des orientations imposées sont incompatibles quand aucun sommet ne dépasse encore son nombre autorisé d’entrées ou de sorties ?** Il faut d’abord transmettre chaque orientation forcée aux sommets voisins jusqu’à ce qu’aucune nouvelle orientation ne se déduise. Même alors, une région peut avoir trop de liaisons sortantes sur son bord. Dans le témoin de période deux, une cinquième sortie dépasse le quota du bord alors que les six tranches passent tous leurs contrôles.

**Pourquoi propager les orientations forcées des flèches de glace jusqu’au point fixe ?** Une flèche déduite peut saturer le quota des deux entrées ou des deux sorties au site voisin. Sur 60 suites de lectures aléatoires, un passage détecte 41 premières contradictions au bon rang et la propagation à stabilisation les détecte toutes.

**Quelle obstruction collective peut échapper aux contrôles locaux et aux bilans de tranche ?** En période 2, cinq flèches sans extrémité commune sortent d’une région qui doit en avoir exactement quatre sortantes. La cinquième observation élimine les seize orientations restantes, alors que les sites et les six tranches passent leurs contrôles.

## En mots simples

Chaque sommet doit recevoir autant de flèches qu’il en envoie. Lorsque deux entrées sont connues, toutes les autres flèches du sommet doivent sortir, et cette information peut forcer une flèche plus loin. On répète ces déductions jusqu’à ce qu’elles ne donnent plus rien. Dans un exemple, cinq flèches partent d’une même région sans se rencontrer à un sommet. En additionnant les bilans de toute la région, on voit que seulement quatre peuvent en sortir.

## Ce qui a débloqué

- **Familles** — local-global, invariants
- **Sphère de départ** — physique mathématique
- **Transformation** — Propager les quotas saturés aux sommets voisins, puis sommer les bilans sur un bord pour expliquer un refus qui échappe aux tests locaux.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Transmettre chaque orientation forcée aux deux extrémités, puis itérer jusqu’à stabilisation ou contradiction. — ancrage : « Chaque décision est transmise aux deux extrémités de la liaison. La file se vide au point fixe, ou signale une contradiction. »
- **Hypothèse qui rend l’outil applicable** — Chaque site a exactement deux entrées et deux sorties. — ancrage : « Un site doit recevoir deux flèches et en émettre deux. »
- **Forme d’obstacle levé** — Détecter la première lecture incompatible au bon rang sur toutes les suites aléatoires rejouées. — ancrage : « La propagation locale retrouve au rang exact les 60 premières extinctions aléatoires. »
- **Ce que l’outil ne donne pas** — Même après stabilisation et contrôle des six tranches, imposer cinq sorties sur ce bord peut passer les tests locaux.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

La propagation locale retrouve au rang exact les 60 premières extinctions aléatoires. Associée aux bilans de tranche, elle détecte aussi les 15 extinctions construites. Le **premier refus que seul le contrôle global détecte dans ce bilan** apparaît sur le témoin supplémentaire de période 2, à la cinquième observation, quand on impose `16=1`. Le dénombrement exhaustif confirme le refus. [[2 - Constatations du laboratoire/2026-11-28-glace-fleche-forcee|Bilan initial]] · [Mesures détaillées](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0020-glace.json)

## Rejeu des 75 extinctions initiales

Un site doit recevoir deux flèches et en émettre deux. Dès que ses deux entrées sont connues, toutes ses liaisons libres doivent sortir. Dès que ses deux sorties sont connues, toutes ses liaisons libres doivent entrer. Chaque décision est transmise aux deux extrémités de la liaison. La file se vide au point fixe, ou signale une contradiction. Les bilans de tranche après propagation utilisent les observations et toutes les orientations qui s’en déduisent. Les tranches sont les mêmes tranches entières de cellules à x, y ou k fixé que dans CYC-0016.

| Test | Trajectoires au premier rang impossible | Couches | Anneaux | Arbres | Total construit |
|---|---:|---:|---:|---:|---:|
| Sites, un passage | 41/60 | 0/5 | 0/5 | 0/5 | 0/15 |
| Sites et tranches, un passage | 43/60 | 5/5 | 0/5 | 0/5 | 5/15 |
| Propagation jusqu’au point fixe | 60/60 | 0/5 | 5/5 | 5/5 | 10/15 |
| Propagation puis bilans de tranche | 60/60 | 5/5 | 5/5 | 5/5 | 15/15 |
| Flot exact | 60/60 | 5/5 | 5/5 | 5/5 | 15/15 |

Le programme régénère les lectures à partir des 60 graines de l’archive et calcule les premiers rangs des filtres sans leur fournir ceux du flot. On vérifie ensuite les indices et les sens des lectures terminales, le témoin du préfixe précédent et celui de la branche où la dernière lecture est inversée. Les 75 préfixes précédents et les 75 branches compatibles passent les deux contrôles. Pour la graine 20262337, au rang 262 la fermeture a déjà fixé **40 autres liaisons**, dont `6429=0`. Lire `6429=1` au rang 263 provoque donc aussi un refus local. Le rang 398 mesurait le retard des tests à un passage.

## Premier écart après stabilisation et contrôle des tranches

Le témoin proposé utilise le plus petit réseau du banc, 16 sites et 32 liaisons. Les indices commencent à zéro. Les quatre observations initiales sont `0=0, 4=1, 8=1, 12=0`.

| Lecture ajoutée | Orientations complètes | Nouvelles déductions locales | Bilans des six tranches | Verdict du flot |
|---|---:|---:|---|---|
| Aucune | 16 | 0 | Passent | Compatible |
| `16=0` | 16, les mêmes | 0 | Passent | Compatible |
| **`16=1`** | **0** | **0** | **Passent** | **Incompatible** |

Les cinq liaisons touchent dix sites distincts. Aucun site ne reçoit donc deux observations, et la règle locale est déjà à son point fixe. Pour compter les orientations **complètes**, le programme choisit les deux sorties de chacun des huit sites A, puis vérifie les quotas des huit sites B. Chaque telle suite de choix détermine les 32 flèches. Les ensembles d’orientations de la racine et de la branche `16=0` ont aussi été comparés élément par élément. [Dénombrement et contrôle des témoins du flot](../../../experiences/temoin_glace_periode_deux.py)

**Pourquoi la liaison 16 est déjà forcée.** Prenons la région `{1, 2, 4, 7, 8, 11, 13, 14}`. Les huit liaisons de son bord sont `0, 4, 8, 12, 16, 20, 24, 28`. En sommant les bilans des sites, les flèches internes s’annulent. Il faut donc quatre entrées et quatre sorties sur ce bord. Les quatre observations initiales sont déjà quatre sorties. Chacune des quatre autres liaisons doit donc entrer. Pour la liaison 16, cela impose le bit zéro. Avec `16=1`, il y a **cinq sorties imposées, aucune entrée imposée et seulement trois liaisons libres** (`20, 24, 28`). Les orienter toutes vers la région laisserait encore deux sorties nettes.

## Minimum de cinq lectures en période 2

Le contrôle exhaustif de CYC-0023 établit que **cinq est le minimum** sur tout le réseau de période 2. Aucun masque incompatible de zéro à quatre lectures n'échappe à la propagation suivie des six tranches. À cinq lectures, les 112 erreurs portent toutes sur le bord de la région ci-dessus, qui est une moitié coordonnée de Q₄. On choisit cinq de ses huit liaisons et on les oriente toutes vers la région ou toutes vers son complément. Le bilan de cette seule coupe détecte les 56 cas de chaque sens. [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Preuve, inventaire des 7 061 121 masques et reproduction]]

## Reproduction

Depuis la racine du dépôt, la commande suivante imprime le JSON du bilan. L’empreinte SHA-256 de l’archive d’entrée accompagne les résultats. Les compteurs de solutions et les verdicts sont déterministes.

```sh
python3 -B experiences/essai_propagation_glace.py
```

[Rejeu et contrôles](../../../experiences/essai_propagation_glace.py) · [Propagation par file](../../../experiences/propagation_glace.py) · [Archive de référence](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0016-glace.json)

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-glace-fleche-forcee|Une flèche cachée peut faire disparaître le dernier état de la glace]] (rejoue à stabilisation les extinctions et isole le premier écart avec le flot du bilan)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-apres-propagation.md`](../../../fiches/2026-11-28-glace-apres-propagation.md)
