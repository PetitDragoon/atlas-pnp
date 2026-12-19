---
aliases:
  - "Une flèche cachée peut faire disparaître le dernier état de la glace"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-fleche-forcee.md"
---

# Une flèche cachée peut faire disparaître le dernier état de la glace

Statut — Expérience sur cinq réseaux périodiques de glace Ih idéale, complétée par le rejeu à stabilisation de CYC-0020.  
Relevé — 2026-11-28  
Mots-clés — glace Ih, règle des glaces, orientation eulérienne, flèche forcée, tomographie discrète, coupure, extinction, flot entier, invariants, optimisation, cycle orienté  
Concepts — modele, decision, coupure, verification
Repasse — 2026-11-29, Claude (agent de repasse 1) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Comment décider, sans énumérer tous les états, si le sens d’une arête non observée est imposé par les sens déjà observés, quand chaque sommet doit avoir exactement deux arêtes entrantes et deux sortantes ?** On construit d’abord une orientation compatible par un flot entier. Si l’arête va de A vers B, on cherche un chemin de B vers A par les autres arêtes cachées : s’il existe, inverser le cycle donne un second état compatible ; sinon le sens est forcé, puisque deux états compatibles diffèrent par des cycles orientés. Les sites atteints pendant la recherche délimitent une région dont le bilan d’entrées et de sorties explique le refus.

**Comment savoir si le sens d’une flèche cachée est forcé par les observations de la glace ?** Le flot construit d’abord une orientation compatible. Si la flèche va de A vers B, on cherche un chemin de retour de B vers A par les autres flèches cachées. Ce chemin permet d’inverser le cycle. Son absence certifie que la flèche est forcée.

**Une seule observation peut-elle faire disparaître le dernier état compatible ?** Oui. Dans cinq exemples où les liaisons cachées forment un arbre, enlever successivement les feuilles force l’unique orientation par les quotas de deux entrées et deux sorties. Observer une de ces flèches dans l’autre sens élimine cet état.

## En mots simples

Chaque sommet d’un réseau doit recevoir exactement deux flèches et en émettre deux, et l’on observe peu à peu le sens de certaines flèches. Il faut savoir, avant chaque nouvelle observation, si son sens est déjà imposé par les précédentes, sans énumérer tous les états possibles. Deux états compatibles diffèrent toujours par des boucles orientées, donc une flèche est libre exactement quand une boucle de flèches cachées la contient. Quand il n’y a pas de boucle, une région du réseau reçoit plus de sorties imposées que ses liaisons libres ne peuvent compenser, ce qui donne une explication vérifiable. Les déductions purement locales peuvent manquer ce déséquilibre quand les flèches observées ne se touchent pas.

## Ce qui a débloqué

- **Familles** — invariants, optimisation
- **Sphère de départ** — physique mathématique (glace Ih idéale, règle des glaces)
- **Transformation** — ramener la compatibilité des observations à l’existence d’une orientation où chaque site reçoit deux flèches et en émet deux, construite par flot entier, et le sens forcé à l’absence d’un chemin de retour.
- **Sphère d’accueil** — optimisation (flot entier), combinatoire et graphes (orientation eulérienne, cycles orientés)
- **Outil** — flot entier pour le premier état ; parcours du graphe à la recherche d’un chemin de B vers A ; bilan de flux net sur la région atteinte. — ancrage : « On construit d’abord une orientation compatible par un flot entier. Si l’arête va de A vers B, on cherche un chemin de B vers A par les autres arêtes cachées : s’il existe, inverser le cycle donne un second état compatible ; sinon le sens est forcé, puisque deux états compatibles diffèrent par des cycles orientés. Les sites atteints pendant la recherche délimitent une région dont le bilan d’entrées et de sorties explique le refus. »
- **Hypothèse qui rend l’outil applicable** — la géométrie, le masque de lecture et le modèle sans défaut sont fournis ; chaque site conserve son quota d’entrées, de sorte que deux états compatibles diffèrent par des cycles orientés. — ancrage : « Réciproquement, deux états compatibles diffèrent par des cycles orientés, puisque chaque site conserve son quota d'entrées. »
- **Forme d’obstacle levé** — il fallait savoir si une observation élimine le dernier état compatible, alors que les contrôles locaux ne voient pas un déséquilibre réparti sur une région. — ancrage : « Quand il n’y a pas de boucle, une région du réseau reçoit plus de sorties imposées que ses liaisons libres ne peuvent compenser, ce qui donne une explication vérifiable. Les déductions purement locales peuvent manquer ce déséquilibre quand les flèches observées ne se touchent pas. »
- **Ce que l’outil ne donne pas** — les mesures portent sur des observations synthétiques dans le modèle sans défaut, géométrie et masque fournis ; les contrôles locaux ne remplacent pas ce calcul global : sur le réseau de période 2, la branche `16=1` n’est éliminée que par le flot, la file et les six tranches acceptant les deux branches.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Une observation donne l'orientation d'une liaison entre deux oxygènes. Chaque site de la glace idéale doit recevoir deux flèches et en émettre deux. Nous cachons des liaisons, reconstruisons un état compatible par flot entier et testons, avant de lire une liaison désignée, si ses deux sens restent possibles. La géométrie, le masque de lecture et le modèle sans défaut sont fournis. [Modèle physique de la glace Ih](https://doi.org/10.1103/PhysRevB.91.245152) · [[2 - Constatations du laboratoire/2026-11-28-regles-ternaires-dans-la-nature|Expérience initiale de deux oxygènes]]

**Bilan après stabilisation.** Les déductions locales répétées retrouvent les 60 premières extinctions aléatoires au même rang que le flot. Avec les tranches, elles détectent aussi les 15 extinctions construites. Le premier cas du bilan où le flot détecte une impossibilité malgré ces deux contrôles se produit à la cinquième lecture du témoin de période 2 décrit ci-dessous. [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Comparaison des méthodes et dénombrement]]

## Prédire le bit et expliquer le refus

Dans une configuration compatible, choisissons une flèche cachée allant de A vers B. Cherchons un chemin de B vers A en suivant les autres flèches cachées dans leur sens. S'il existe, inverser le cycle ainsi formé donne un second état compatible. Réciproquement, deux états compatibles diffèrent par des cycles orientés, puisque chaque site conserve son quota d'entrées. Sans chemin de retour, la flèche A vers B est forcée. Un parcours du graphe suffit une fois le premier état trouvé. Le témoin initial est calculé à partir des seules observations déjà reçues.

Les sites atteints au cours de la recherche sans chemin donnent une explication vérifiable. Si l'on impose le sens opposé, il y a deux sorties observées de plus que ce que toutes les entrées observées et toutes les liaisons encore libres du bord peuvent compenser. Cette région est extraite du réseau, sans indication de l'endroit où chercher. [Preuve du bit forcé](../../../laboratoire/01_PROBLEM/cycle-0016/reponse.md)

Sur le réseau de 3 456 sites, graine 20262337, les 262 premières lectures admettent un prolongement. La liaison suivante, numéro 6429 en numérotation depuis zéro, est forcée à 0. Imposer 1 donne cinq sorties observées et aucune entrée observée autour des sites 2927, 3214 et 3215. Seules trois liaisons de leur bord restent libres. Les contrôles à un passage acceptent encore au rang 397. Dès le rang 262, la propagation à stabilisation déduit 40 orientations supplémentaires, dont `6429=0`. Elle détecte donc l'extinction dès la lecture 263, comme le flot.

## Refus au rang exact sur cinq tailles

Chaque période paire n donne 2n³ oxygènes, 4n³ liaisons et 16n³ clauses ternaires avant observation. Les mesures aléatoires utilisent douze graines par période. Chaque trajectoire permute les liaisons et tire leurs directions par bits indépendants et équiprobables. Une dichotomie repère le premier préfixe refusé. Le témoin du préfixe précédent est revérifié, flèche par flèche. Les effectifs ci-dessous comptent les refus détectés **dès la première observation impossible**.

| Période | Oxygènes | Liaisons | Sites, un passage | Sites et tranches, un passage | Propagation à stabilisation | Sens forcé par le calcul global |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 16 | 32 | 7/12 | 9/12 | 12/12 | 12/12 |
| 4 | 128 | 256 | 7/12 | 7/12 | 12/12 | 12/12 |
| 6 | 432 | 864 | 6/12 | 6/12 | 12/12 | 12/12 |
| 8 | 1 024 | 2 048 | 10/12 | 10/12 | 12/12 | 12/12 |
| 12 | 3 456 | 6 912 | 11/12 | 11/12 | 12/12 | 12/12 |

Les contrôles de tranche comparent le flux net déjà observé au nombre de liaisons encore libres à travers la tranche. Ils portent sur chacune des 3n tranches x, y et k séparément, sans propagation itérée. Sur les 60 trajectoires, les sites détectent 41 extinctions immédiatement, les sites avec les tranches 43. Au milieu des préfixes valides, le parcours annonce deux sens possibles dans 58 cas et un seul dans deux cas. Les deux sens ont été testés séparément par flot pour ces 60 contrôles.

Trois paires construites par taille contrôlent des situations distinctes. Dans les cinq paires de couche, le mauvais sens ferme un bord déséquilibré et les bilans de tranche le détectent. Dans les cinq paires d'anneau, un choix de dernière liaison est cherché pour que les sites et les tranches entières acceptent encore. Dans ces dix cas, un parcours des composantes formées par les liaisons cachées retrouve une région de flux net 2 sans recevoir sa position. Dans les cinq paires restantes, seules les liaisons d'un arbre couvrant sont cachées. Enlever ses feuilles une à une impose leurs directions. Le préfixe, tiré d'un état valide, admet exactement une configuration. La lecture suivante dans le mauvais sens fait passer de **un à zéro**. Pour chaque paire, le flot vérifie aussi que la lecture opposée conserve une solution avec le même masque. Les 15 paires et les 60 premières extinctions aléatoires donnent toutes le sens forcé attendu.

Sur les 15 paires construites, la propagation répétée détecte à elle seule les cinq anneaux et les cinq arbres (10/15). Appliquer le bilan des tranches aux flèches observées et déduites détecte aussi les cinq couches (15/15). Les préfixes précédents et les lectures de sens correct restent compatibles.

## Premier refus global après épuisement des déductions locales

Sur le réseau de période 2, les lectures `0=0, 4=1, 8=1, 12=0` admettent **16 orientations complètes**. Ajouter `16=0` conserve exactement les mêmes 16. Ajouter **`16=1` les élimine toutes**. Les cinq liaisons touchent dix sites distincts, de sorte que la file ne produit aucune déduction. Les six tranches acceptent les deux branches.

Le certificat du flot se lit sur la région `{1, 2, 4, 7, 8, 11, 13, 14}`. Les quatre lectures initiales imposent quatre sorties sur les huit liaisons de son bord. Les quatre autres doivent donc entrer. Dans la branche `16=1`, cinq sorties sont imposées et seules `20, 24, 28` restent libres. Même trois entrées laisseraient deux sorties nettes. [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Décompte exhaustif, vérification du flot et reproduction]]

## Contrôle par projection de la 3-CNF

Sur le réseau de 16 sites, le projecteur historique élimine 24 variables cachées de la 3-CNF à 128 clauses, pour un bord de huit liaisons d'anneau. Sur ses 256 mots, 66 admettent une extension. Le diagramme de décision et le flot s'accordent sur les 256 verdicts. Les 66 orientations complètes renvoyées ont été vérifiées. Le diagramme final possède 31 nœuds accessibles pour 2 343 alloués lors du calcul. Deux contrôles supplémentaires sur six flèches cachées énumèrent 64 orientations chacun et trouvent respectivement une et zéro solution. Aux grandes tailles on utilise directement la structure du réseau et ses quotas. Les mesures portent sur des observations synthétiques dans le modèle sans défaut. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Projecteur historique]] · [Mesures détaillées](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0016-glace.json)

## Géométrie et reproduction

La cellule (x,y,k) a deux sites A et B. Dans une couche paire, les trois voisins B de A dans la couche sont dans les cellules (x,y), (x−1,y), (x,y−1). Les signes s'inversent dans une couche impaire. Le quatrième B se trouve dans (x,y,k−1). Les trois indices sont périodiques. Pour retrouver l'empilement tétraédrique idéal, prendre deux vecteurs basaux unitaires à 60°, un décalage t égal au tiers de leur somme et c = √(8/3). Aux couches paires, les décalages horizontaux de A et B sont 0 et t et s'échangent aux couches impaires. Les cotes de A et B sont kc/2 et kc/2+c/8. Les quatre voisins indiqués sont équidistants. Les indices de tranches sont ceux des cellules.

Depuis la racine du dépôt, la première commande reproduit la campagne initiale et la seconde la comparaison à stabilisation et le dénombrement du témoin supplémentaire. Chaque commande imprime son JSON. Les graines, numéros de liaison, codes des lectures et petites coupures sont enregistrés. Les durées de la campagne initiale couvrent chaque taille hors contrôle symbolique. Cette campagne a été exécutée avec Python 3.14.8.

```sh
python3 -B experiences/essai_glace.py
python3 -B experiences/essai_propagation_glace.py
```

[Campagne](../../../experiences/essai_glace.py) · [Géométrie et détection du sens forcé](../../../experiences/reseau_glace.py) · [Solveur exact par flot](../../../experiences/flot_glace.py) · [Contrôle symbolique](../../../experiences/controle_glace.py)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-regles-ternaires-dans-la-nature|Des clauses de trois dans la glace, le vivant et les étoiles]] (étend au réseau périodique les deux oxygènes étudiés dans)
- éprouve : [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Retrouver la garde d’une parité et le mot qui manque]] (vérifie les 256 mots d'un bord avec le projecteur de)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-fleche-forcee.md`](../../../fiches/2026-11-28-glace-fleche-forcee.md)
