---
aliases:
  - "Quand une déduction à quatre lampes peut servir plusieurs règles"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-partage-interne-et-deductions-quaternaires.md"
---

# Quand une déduction à quatre lampes peut servir plusieurs règles

Statut — Deux minima exacts pour des familles connexes de 3-SAT minimales par retrait  
Relevé — 2026-11-28  
Mots-clés — 3-SAT, largeur quatre, partage interne, résolution, cube scindé, minimalité par retrait, coût de découverte  
Concepts — decision, verification, borne, recherche
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Quand plusieurs contraintes partagent des variables, comment savoir si une seule clause à quatre littéraux peut servir dans plusieurs parties de la preuve ?** Si plusieurs obligations utilisent les mêmes clauses pour fixer quatre variables, une seule déduction de largeur quatre suffit par groupe et ce nombre est minimal. Lorsque seul un pivot neutre est commun, chaque obligation exige sa propre clause de largeur quatre.

**Comment les restrictions distinguent-elles le partage d’un cœur de celui d’un seul pivot ?** Dans la première famille, on isole une contradiction par groupe sur des ensembles de variables disjoints. Dans la seconde, deux restrictions n’ont que le pivot libre en commun, ce qui empêche une même clause à quatre littéraux de couvrir les deux.

**Le minimum démontré donne-t-il aussi le plus petit nombre total de déductions ?** L’optimalité porte sur les seules clauses quaternaires. Les nombres de déductions et d’occurrences indexées mesurent le travail du constructeur décrit.

## En mots simples

Plusieurs contraintes peuvent avoir besoin du même calcul pour fixer quatre valeurs. Si elles partagent les clauses de ce calcul, une seule déduction à quatre littéraux sert à tout le groupe. Si elles partagent une seule variable qui reste libre, chacune peut encore exiger sa propre déduction. On le vérifie en isolant les contraintes une à une et en regardant quelles variables une déduction indispensable doit contenir. Quand quatre variables ou davantage sont communes, leurs seuls noms ne disent pas si la même déduction peut servir deux fois.

## Ce qui a débloqué

- **Familles** — logique, décomposition
- **Sphère de départ** — logique et preuve
- **Sphère d’accueil** — logique et preuve
- **Outil** — Isoler un groupe en fixant les variables extérieures et en laissant subsister une contradiction locale. — ancrage : « Pour le prouver, on fixe les variables hors d’un groupe pour que les autres obligations soient satisfaites et qu’un petit résidu contradictoire subsiste. »
- **Hypothèse qui rend l’outil applicable** — Dans chaque groupe, les obligations partagent une même copie des clauses internes, axes et pivots compris. — ancrage : « Dans chaque groupe d’obligations, ces clauses apparaissent une seule fois, avec les mêmes noms internes et les mêmes pivots. »
- **Forme d’obstacle levé** — Établir pourquoi un seul pivot libre partagé ne peut porter la même clause de largeur quatre dans deux restrictions. — ancrage : « Deux de ces restrictions ont exactement un nom libre en commun, alors qu’une clause de largeur quatre porte sur quatre variables distinctes. »
- **Ce que l’outil ne donne pas** — Compter les variables communes ne décide plus à lui seul si une déduction peut être partagée lorsque quatre noms ou davantage se recouvrent.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Dans le cercle de lampes du cycle précédent, les liaisons imposent des égalités sauf une qui impose une inégalité. La contradiction exigeait une clause de quatre littéraux pour chacune des 2k obligations binaires cachées. Deux façons de mettre en commun des variables internes donnent des résultats opposés. Dans les deux cas, **enlever n’importe quelle clause d’entrée rend toutes les autres simultanément satisfaisables**. Cette propriété garantit que l’augmentation de la taille de la formule apporte des contraintes indispensables. [[2 - Constatations du laboratoire/2026-11-28-quigley-minimum-largeur-quatre|Point de départ]] · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0049.md)

## Partager le calcul qui fixe quatre lampes

Un cœur est un ensemble de trente clauses ternaires qui imposent à quatre variables un état déterminé. Dans chaque groupe d’obligations, ces clauses apparaissent une seule fois, avec les mêmes noms internes et les mêmes pivots. Chaque obligation conserve quatre clauses qui lui sont propres. Les obligations d’un même groupe peuvent être distantes sur le cercle. On note g le nombre de groupes non vides.

Une déduction quaternaire et d’autres déductions plus étroites établissent ensemble les quatre états imposés par un cœur. On peut ensuite les réutiliser pour chacune de ses obligations. Le minimum est **exactement g** pour chaque partition et chaque k ≥ 3. Pour le prouver, on fixe les variables hors d’un groupe pour que les autres obligations soient satisfaites et qu’un petit résidu contradictoire subsiste. Sa clôture complète de largeur trois ne donne jamais la clause vide. Une clause à quatre littéraux de la preuve initiale devait donc porter entièrement sur les variables laissées libres dans ce groupe. On choisit un tel résidu par groupe sur des ensembles de variables disjoints. [Preuve du minimum](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0049.md)

## Partager un pivot qui laisse les autres lampes libres

Dans la seconde famille, chaque obligation conserve son propre cœur. Tous les cœurs partagent seulement la même variable de scission d’une cellule particulière. Cette cellule est choisie de façon que, dans l’état imposé aux quatre axes, ses deux moitiés soient déjà vraies quelle que soit la valeur du pivot. Ce dernier appartient réellement aux clauses de chaque bloc. On peut néanmoins isoler chaque contradiction locale en le laissant libre. Deux de ces restrictions ont exactement un nom libre en commun, alors qu’une clause de largeur quatre porte sur quatre variables distinctes. On retrouve le minimum **2k**. [Preuve et conditions sur les signes](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0049.md)

## Trois coûts à distinguer

| Construction, pour un cercle à 3 liaisons | Minimum de quaternaires | Déductions du constructeur | Occurrences indexées |
|---|---:|---:|---:|
| Un seul cœur | 1 | 87 | 162 |
| Deux cœurs | 2 | 127 | 252 |
| Un pivot partagé entre six cœurs | 6 | 287 | 612 |

En général, pour g cœurs partagés, le constructeur produit **40g + 16k − 1** déductions. Quarante pas par cœur établissent les quatre états, sept par obligation extraient la clause binaire, puis deux tours du cercle conduisent au verdict. Il indexe les **90g + 24k** occurrences de littéraux, reconnaît 15g cellules et retrouve 2k chaînes de gardes. Le nombre total d’opérations de découverte est linéaire en taille de l’entrée sous hachage à coût moyen constant sur mots machine. Le fichier texte se lit aussi en fonction de son nombre d’octets. Le classement des variables s’appuie uniquement sur les clauses renommées, mélangées et éventuellement complémentées. Le nombre total de déductions est celui du constructeur décrit. L’optimalité démontrée porte sur les seules clauses quaternaires. [Expérience et commandes de reproduction](../../../laboratoire/07_EXPERIMENTS/CYC-0049/experience.md) · [Mesures](../../../laboratoire/07_EXPERIMENTS/CYC-0049/mesures.json)

Le partage de noms peut économiser une déduction si ses conséquences peuvent être reprises par plusieurs gardes. Pour conserver la minimalité par retrait, il faut aussi que chaque clause matérielle reste indispensable. En gardant deux copies du même cœur sur les mêmes quatre axes mais avec des pivots de scission distincts, une copie intacte suffit à fixer les axes après un retrait dans l’autre. Pour des chevauchements arbitraires de quatre noms ou davantage, compter les noms en commun ne détermine pas s’ils portent une déduction dérivable et utilisable par les deux blocs. [Limites et arrêt de la piste](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0049.md)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-quigley-minimum-largeur-quatre|Une déduction à quatre lampes par règle cachée]] (précise le rôle des variables privées dans le minorant de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-partage-interne-et-deductions-quaternaires.md`](../../../fiches/2026-11-28-partage-interne-et-deductions-quaternaires.md)
