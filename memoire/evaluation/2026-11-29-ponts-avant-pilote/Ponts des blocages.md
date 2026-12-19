# Ponts des blocages

*Généré par `pipeline/ponts_blocages.py`. Pour chaque fiche de blocage, la seule section « En mots simples » est comparée à toutes les notes du coffre (plongements `bge-m3`). Sont écartées : les notes à deux liens d'auteur au plus, les 25 plus proches par la fiche entière, les notes de navigation et les autres blocages. Un candidat est une note à lire, pas un lien établi ; une phrase n'apparaît qu'après lecture des deux notes, et reste une hypothèse.*

« z » situe la proximité du candidat parmi toutes les notes du coffre pour ce blocage. « Rang par la fiche entière » dit où la note se trouvait avant de ne garder que les mots simples.

## Blocage · Le critère distributionnel survit-il au-delà de la longueur 49 ?

`2 - Constatations du laboratoire/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md` · 61 notes écartées comme série ou navigation

> On veut qu’une propriété soit vraie pour des tailles aussi grandes qu’on le souhaite. À la seule taille où l’on sait calculer exactement, elle est fausse, et de très loin. Cela ne la condamne pas, car elle n’est exigée qu’à certaines grandes tailles. Mais on ne sait pas si le défaut observé disparaît quand la taille grandit, ou s’il se reproduit partout. Tant que cette question n’est pas tranchée, tout le travail fait à la petite taille renseigne sur les outils, pas sur la propriété.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ? · `veille-liu-pass-2020.md` | 4 - Dépôts extérieurs | 0.557 | 2.46 | 161 | non lu |
| Un verdict juste peut cacher un certificat faux · `21-benchmark-certificats.md` | 1 - Fiches de fond | 0.549 | 2.26 | 170 | faible |
| Famille 140 · Combien de mesures faut-il quand on ne peut pas garder les équations ? · `openai-math-140.md` | 3 - Veille OpenAI Math | 0.549 | 2.26 | 45 | faible |
| Famille 368 · Lisser une déformation en trois dimensions en gardant exactement son image · `openai-math-368.md` | 3 - Veille OpenAI Math | 0.543 | 2.12 | 324 | non lu |
| Famille 035 · Quand un diviseur sur une variété de dimension trois définit une application vers une courbe · `openai-math-035.md` | 3 - Veille OpenAI Math | 0.539 | 2.00 | 148 | non lu |
| Famille 240 · À partir de quelle taille un modèle est-il unique ? · `openai-math-240.md` | 3 - Veille OpenAI Math | 0.538 | 1.98 | 50 | non lu |
| Famille 158 · Pourquoi cinq couleurs ne suffisent pas pour le plan · `openai-math-158.md` | 3 - Veille OpenAI Math | 0.534 | 1.88 | 162 | non lu |
| Famille 237 · Pourquoi le diamètre d’une marche de longueur n croît comme n puissance trois quarts · `openai-math-237.md` | 3 - Veille OpenAI Math | 0.533 | 1.85 | 40 | non lu |

- **Un verdict juste peut cacher un certificat faux** (faible) : Rapprochement de vocabulaire (verdict juste, certificat faux). La fiche porte sur la notation d'épreuves finies, pas sur le passage d'une taille calculée aux grandes tailles.
- **Famille 140 · Combien de mesures faut-il quand on ne peut pas garder les équations ?** (faible) : La note est déjà rattachée par le laboratoire aux collisions de CYC-0017, dans la même série. Elle n'éclaire pas le sort du critère au-delà de 49.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **Pourquoi une propriété fréquente des tables de vérité peut échouer** (fort) : Le critère bloqué affirme que des tables faciles masquées ressemblent à des tables au hasard pour tout petit test : c'est un énoncé de pseudo-aléa, celui que la barrière des preuves naturelles relie aux générateurs difficiles à distinguer. Hypothèse : cette grille dirait sous quelle hypothèse le critère est plausible aux grandes longueurs, et si le défaut à 49 tient au régime dégénéré où le nombre de portes égale le nombre d'entrées.

## Blocage · La chaîne Gap-MCSP peut-elle atteindre le seuil de magnification ?

`2 - Constatations du laboratoire/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification.md` · 70 notes écartées comme série ou navigation

> On dispose d’un amplificateur. Il transforme une petite preuve de difficulté en une grande, à condition que la petite dépasse un certain seuil. Notre argument, même entièrement achevé, s’arrête juste en dessous de ce seuil. L’écart n’est pas une constante : il grandit avec la taille du problème, comme une petite puissance comparée à un logarithme. Améliorer les étapes du bas ne change rien tant que l’étape du haut plafonne. Il faut soit un argument plus fort en haut, soit un amplificateur moins exigeant.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Quelle transformation du problème choisir ? État de l’art de quatre pistes · `2026-11-29-quatre-pistes-de-transformation-etat-de-l-art.md` | 2 - Constatations du laboratoire | 0.589 | 2.45 | 222 | non lu |
| Deux lampes à fixer, deux voisines à retenir · `2026-11-28-deux-voisins-apres-coupure.md` | 2 - Constatations du laboratoire | 0.586 | 2.36 | 221 | faible |
| Famille 146 · Entropie positive de la carte standard aux grandes amplitudes · `openai-math-146.md` | 3 - Veille OpenAI Math | 0.584 | 2.31 | 55 | faible |
| L’algébrisation étend le test de l’oracle · `04-algebrisation.md` | 1 - Fiches de fond | 0.582 | 2.26 | 418 | faible |
| Résolution · Un ensemble sans progression arithmétique de trois termes est-il exponentiellement plus petit que l’espace 𝔽₃ⁿ ? · `2026-11-29-resolution-cap-set-par-le-rang.md` | 2 - Constatations du laboratoire | 0.580 | 2.21 | 503 | non lu |
| Famille 116 · Comparer deux ensembles de mots par une évaluation matricielle · `openai-math-116.md` | 3 - Veille OpenAI Math | 0.580 | 2.21 | 349 | non lu |
| Famille 103 · Décider sans hasard en espace logarithmique · `openai-math-103.md` | 3 - Veille OpenAI Math | 0.576 | 2.10 | 53 | non lu |
| Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ? · `2026-11-29-methode-polynomiale.md` | 2 - Constatations du laboratoire | 0.571 | 1.97 | 302 | non lu |

- **Deux lampes à fixer, deux voisines à retenir** (faible) : Rapprochement de vocabulaire (budget dépassé, seuil). La fiche décrit un algorithme SAT sur une classe reconnue, sans rapport avec un amplificateur de bornes.
- **Famille 146 · Entropie positive de la carte standard aux grandes amplitudes** (faible) : Le mot commun est « amplifier ». Le manuscrit borne la probabilité qu'une composition annule presque toute une croissance ; il ne dit rien d'un écart entre une borne obtenue et un seuil exigé.
- **L’algébrisation étend le test de l’oracle** (faible) : Les deux fiches parlent de limites de méthode, mais la barrière qui s'applique au plafond est celle de localité (fiche 7), pas l'algébrisation.

## Blocage · Comment annuler la somme signée du passage adjacent ?

`2 - Constatations du laboratoire/2026-11-28-blocage-somme-signee-sans-annulation.md` · 65 notes écartées comme série ou navigation

> Il faut montrer qu’une somme de termes positifs et négatifs est presque nulle. On sait compter les termes, donc borner la somme de leurs valeurs absolues, mais cette borne est des centaines de fois trop large. Ce qui manque est un mécanisme d’annulation : une façon d’associer à presque chaque terme positif un terme négatif de même poids. Les familles où l’on sait le faire ne couvrent qu’une part infime de l’ensemble. Sur le reste, les deux signes sont présents, mais on ne sait pas les comparer.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.624 | 2.74 | 344 | non lu |
| Famille 116 · Comparer deux ensembles de mots par une évaluation matricielle · `openai-math-116.md` | 3 - Veille OpenAI Math | 0.618 | 2.58 | 95 | faible |
| Famille 122 · Retrouver un mot à partir de copies incomplètes · `openai-math-122.md` | 3 - Veille OpenAI Math | 0.613 | 2.45 | 160 | faible |
| Famille 284 · Combien de lectures faut-il pour trouver un mot manquant ? · `openai-math-284.md` | 3 - Veille OpenAI Math | 0.601 | 2.18 | 182 | faible |
| Famille 092 · Combien de copies d’un corps convexe faut-il pour couvrir l’espace ? · `openai-math-092.md` | 3 - Veille OpenAI Math | 0.601 | 2.16 | 39 | non lu |
| Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ? · `2026-11-29-methode-polynomiale.md` | 2 - Constatations du laboratoire | 0.598 | 2.08 | 266 | non lu |
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.594 | 2.00 | 144 | non lu |
| Quand les classes qui pèsent encore dans le solde cubique se compensent-elles ? · `2026-11-28-masse-et-compensation-des-classes-fortes.md` | 2 - Constatations du laboratoire | 0.589 | 1.87 | 34 | non lu |

- **Famille 116 · Comparer deux ensembles de mots par une évaluation matricielle** (faible) : La note certifie qu'une différence est exactement nulle par une évaluation. Le blocage demande de borner une différence de comptes qui n'est pas nulle ; le test d'identité ne s'y transporte pas tel quel.
- **Famille 122 · Retrouver un mot à partir de copies incomplètes** (faible) : Reconstruction d'un mot à partir de copies incomplètes : aucun mécanisme d'annulation de signes.
- **Famille 284 · Combien de lectures faut-il pour trouver un mot manquant ?** (faible) : Complexité en requêtes classique et quantique : aucun mécanisme d'annulation de signes.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **Famille 097 · Réordonner des vecteurs sans laisser dériver leurs sommes** (evident) : Pont déjà instruit par le laboratoire pour CYC-0039, avec un verdict négatif : les théorèmes de réarrangement choisissent les signes ou l'ordre, alors que les signes des scores de circuits sont imposés. La voie de la discrépance par choix de signes est donc fermée pour ce blocage.

## Blocage · Comment garantir la difficulté à toute longueur, et non de loin en loin ?

`2 - Constatations du laboratoire/2026-11-29-blocage-borne-a-toute-longueur.md` · 52 notes écartées comme série ou navigation

> On sait prouver qu’une tâche est difficile « une infinité de fois », parce que la preuve procède par l’absurde : si elle était facile partout, on obtiendrait une contradiction. Cela laisse la possibilité qu’elle soit facile presque toujours et difficile seulement de loin en loin. On voudrait la difficulté à chaque taille assez grande. L’outil qui force l’erreur de l’adversaire agit avec retard : il attend très longtemps avant de pouvoir contredire une réponse donnée au début. Ce retard fixe la distance entre deux tailles difficiles. Il manque un moyen de contredire l’adversaire tout de suite, à chaque taille.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ? · `veille-liu-pass-2020.md` | 4 - Dépôts extérieurs | 0.578 | 2.85 | 126 | evident |
| Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ? · `36-distinction-tables-masquees-gap-mcsp.md` | 1 - Fiches de fond | 0.574 | 2.75 | 42 | non lu |
| Quand une heuristique sur les tables uniformes permet-elle d’approcher la taille minimale d’un circuit ? · `veille-hirahara-2018.md` | 4 - Dépôts extérieurs | 0.565 | 2.53 | 26 | non lu |
| Famille 166 · Combien de distances différentes impose un ensemble de points ? · `openai-math-166.md` | 3 - Veille OpenAI Math | 0.556 | 2.29 | 35 | non lu |
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.556 | 2.29 | 46 | non lu |
| Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ? · `2026-11-29-methode-polynomiale.md` | 2 - Constatations du laboratoire | 0.553 | 2.23 | 103 | non lu |
| Le couple à promesse (R, NAE₄) est-il facile ou difficile ? · `2026-11-29-un-couple-a-promesse-classe-difficile.md` | 2 - Constatations du laboratoire | 0.549 | 2.10 | 55 | non lu |
| Famille 344 · Reconnaître une géométrie par la distance que minimisent ses géodésiques · `openai-math-344.md` | 3 - Veille OpenAI Math | 0.537 | 1.80 | 72 | non lu |

- **La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ?** (evident) : Même distinction que celle qui bloque : la fiche rappelle que des échecs observés à une infinité de longueurs ne suffisent pas à établir une difficulté à toute longueur. Elle la pose pour la difficulté en moyenne et ne fournit pas d'outil pour passer de l'une à l'autre.

## Blocage · Un certificat qui ne regarde que quelques règles à la fois peut-il prouver qu’il n’y a aucune solution ?

`2 - Constatations du laboratoire/2026-11-29-blocage-certificat-qui-paie-les-recouvrements.md` · 64 notes écartées comme série ou navigation

> On veut prouver qu’aucun objet ne respecte toutes les règles d’une liste, en comptant seulement combien d’objets enfreignent chaque petit groupe de règles. Tant que les groupes restent petits, le calcul est rapide. Mais quand beaucoup de règles peuvent être enfreintes ensemble par les mêmes objets, les comptes des petits groupes ne suffisent plus. Il faut regarder des groupes de plus en plus grands, et leur taille croît avec celle du problème. L’obstacle est le recouvrement : chaque façon d’enfreindre plusieurs règles à la fois doit être corrigée une par une. Il manque une manière de ranger les objets en paquets qui ne se recouvrent pas, ou une quantité qui se calcule sans corriger les recouvrements.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.637 | 2.94 | 122 | evident |
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.617 | 2.47 | 103 | evident |
| Famille 329 · Combien de copies d’un cube faut-il pour recouvrir un corps convexe ? · `openai-math-329.md` | 3 - Veille OpenAI Math | 0.612 | 2.35 | 84 | faible |
| Famille 125 · Combien de centres ouvrir, et quelles moyennes conserver ? · `openai-math-125.md` | 3 - Veille OpenAI Math | 0.598 | 2.04 | 315 | non lu |
| Famille 277 · Dépasser le taux de victoire d’un jeu répété · `openai-math-277.md` | 3 - Veille OpenAI Math | 0.595 | 1.97 | 58 | non lu |
| Famille 092 · Combien de copies d’un corps convexe faut-il pour couvrir l’espace ? · `openai-math-092.md` | 3 - Veille OpenAI Math | 0.594 | 1.93 | 324 | non lu |
| Famille 118 · Combien de boîtes manque-t-il au rangement fractionnaire ? · `openai-math-118.md` | 3 - Veille OpenAI Math | 0.591 | 1.87 | 49 | faible |
| Famille 022 · Approcher presque tout réel avec un décalage fixé · `openai-math-022.md` | 3 - Veille OpenAI Math | 0.590 | 1.83 | 130 | non lu |

- **Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ?** (evident) : Même objet : le certificat se nourrit de comptes de réglages, et la note montre que compter exactement sur le cercle est déjà difficile. Elle explique pourquoi un degré borné ne peut pas suffire, sans fournir de découpage.
- **Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ?** (evident) : Même série que la note précédente : la difficulté du comptage survit quand les clauses ne se croisent pas. Aucun outil contre les recouvrements.
- **Famille 329 · Combien de copies d’un cube faut-il pour recouvrir un corps convexe ?** (faible) : Rapprochement de vocabulaire (recouvrir, erreur sous un seuil). La note porte sur l'entropie de recouvrement d'un corps convexe ; elle ne dit rien d'un découpage sans recouvrement.
- **Famille 118 · Combien de boîtes manque-t-il au rangement fractionnaire ?** (faible) : Analogie de forme : un écart entre la réponse entière et sa relaxation qui dépasse toute constante, comme le degré dépasse toute borne. La note ne fournit pas d'outil pour le certificat.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **Famille 156 · Le contre-exemple de Borsuk en dimension neuf et ses triangles** (evident) : Même mécanisme que la borne supérieure connue : quand aucun groupe de quatre règles ne peut échouer ensemble, le comptage se tronque. La note l'emploie au cycle 35 ; elle ne traite pas le cas où ces groupes existent.

## Blocage · La paire indiscernable peut-elle viser autre chose que les procédés qui ignorent les noms ?

`2 - Constatations du laboratoire/2026-11-29-blocage-indiscernables-seulement-sans-noms.md` · 48 notes écartées comme série ou navigation

> Pour prouver qu’une famille de procédés ne peut pas répondre à une question, on fabrique deux objets que ces procédés confondent alors que les réponses diffèrent. Cela marche quand les objets sont donnés sans étiquettes : deux moitiés interchangeables cachent une torsion d’ensemble qu’aucun regard local ne voit. Dès qu’une marque nomme les moitiés, que ce soit un signe, une couleur ou un rang dans une liste, la torsion devient visible en regardant deux éléments à la fois. Or un calcul ordinaire reçoit son entrée dans un ordre : il dispose toujours de ces marques. La technique borne donc les procédés symétriques et ne dit rien des autres. Il manque une notion d’indiscernabilité qui résiste à la présence d’un ordre.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Famille 156 · Le contre-exemple de Borsuk en dimension neuf et ses triangles · `openai-math-156.md` | 3 - Veille OpenAI Math | 0.611 | 1.85 | 82 | faible |
| Famille 291 · Quand partager une trace en deux permet-il de compter une coïncidence ? · `openai-math-291.md` | 3 - Veille OpenAI Math | 0.609 | 1.79 | 63 | evident |
| Famille 154 · Ce que les paires laissent invisible dans une moyenne multiple · `openai-math-154.md` | 3 - Veille OpenAI Math | 0.607 | 1.74 | 67 | evident |
| Quelle transformation du problème choisir ? État de l’art de quatre pistes · `2026-11-29-quatre-pistes-de-transformation-etat-de-l-art.md` | 2 - Constatations du laboratoire | 0.606 | 1.72 | 116 | non lu |
| Famille 150 · Ce que les réflexions d’un billard et les translations d’un tore laissent invariant · `openai-math-150.md` | 3 - Veille OpenAI Math | 0.604 | 1.67 | 103 | non lu |
| Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ? · `2026-11-29-methode-polynomiale.md` | 2 - Constatations du laboratoire | 0.604 | 1.66 | 306 | non lu |
| Famille 196 · Des diviseurs de zéro dans l’algèbre d’un groupe sans torsion · `openai-math-196.md` | 3 - Veille OpenAI Math | 0.602 | 1.62 | 144 | non lu |
| Famille 295 · La conjecture de cohomologie de Kadison–Ringrose · `openai-math-295.md` | 3 - Veille OpenAI Math | 0.602 | 1.62 | 34 | non lu |

- **Famille 156 · Le contre-exemple de Borsuk en dimension neuf et ses triangles** (faible) : La note traite la troncature d'un comptage par des quadruplets interdits. Elle ne concerne pas l'indiscernabilité en présence d'un ordre.
- **Famille 291 · Quand partager une trace en deux permet-il de compter une coïncidence ?** (evident) : Même mécanisme que la torsion cachée : des marges qui ne fixent pas la moyenne conjointe. La note l'emploie pour deux lampes du cycle 18 ; aucun outil pour résister à un ordre.
- **Famille 154 · Ce que les paires laissent invisible dans une moyenne multiple** (evident) : Même mécanisme : trois signes dont toutes les paires sont uniformes et dont le produit est fixé. C'est la parité globale invisible aux regards locaux, déjà rattachée au cycle 32.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ?** (fort) : La note porte l'autre forme d'indiscernabilité, celle qui manque au blocage : deux lois que tout circuit de taille bornée confond, sur des entrées ordonnées. Hypothèse : les deux familles de blocages sont les deux faces d'un même obstacle, l'une démontrable mais limitée aux procédés symétriques, l'autre de la bonne force mais arrêtée par ses propres blocages (critère faux à la longueur calculée, plafond sous le seuil). À lire ensemble : un masque par torsion globale cachée donnerait-il des lois candidates pour la conjecture de distinction ?

## Blocage · Une borne pour les circuits arithmétiques survit-elle quand le circuit n’a qu’à être juste sur les entrées 0 et 1 ?

`2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire.md` · 53 notes écartées comme série ou navigation

> On sait montrer qu’une formule ne peut pas être écrite avec peu d’opérations quand on exige l’égalité exacte des expressions. Mais un ordinateur n’exige pas l’égalité des expressions : il lui suffit que les deux donnent le même résultat sur toutes les entrées qu’on lui soumet. Entre ces deux exigences, il y a une infinité d’expressions qui se ressemblent sur les entrées autorisées et diffèrent ailleurs. Les preuves connues lisent des parts de l’expression que ces variantes peuvent changer à volonté. Il manque une mesure qui ne dépende que des valeurs prises sur les entrées autorisées, et qui soit pourtant assez fine pour voir la difficulté.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ? · `36-distinction-tables-masquees-gap-mcsp.md` | 1 - Fiches de fond | 0.601 | 2.64 | 217 | non lu |
| Quand une heuristique sur les tables uniformes permet-elle d’approcher la taille minimale d’un circuit ? · `veille-hirahara-2018.md` | 4 - Dépôts extérieurs | 0.594 | 2.46 | 51 | non lu |
| La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ? · `veille-liu-pass-2020.md` | 4 - Dépôts extérieurs | 0.593 | 2.43 | 84 | non lu |
| Famille 243 · Ce que le comptage peut distinguer sans choisir un ordre · `openai-math-243.md` | 3 - Veille OpenAI Math | 0.589 | 2.33 | 83 | non lu |
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.578 | 2.04 | 270 | non lu |
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.577 | 2.02 | 174 | non lu |
| Famille 116 · Comparer deux ensembles de mots par une évaluation matricielle · `openai-math-116.md` | 3 - Veille OpenAI Math | 0.577 | 2.02 | 153 | non lu |
| Famille 122 · Retrouver un mot à partir de copies incomplètes · `openai-math-122.md` | 3 - Veille OpenAI Math | 0.577 | 2.02 | 180 | non lu |

## Blocage · Peut-on borner la taille du point d’appui des symétries du cas nº 16 ?

`2 - Constatations du laboratoire/2026-11-29-blocage-point-d-appui-qui-grandit.md` · 49 notes écartées comme série ou navigation

> On étudie toutes les fonctions qui respectent un jeu de règles. Pour conclure que le problème est difficile, il faudrait que chacune de ces fonctions soit déjà déterminée par un petit nombre de ses entrées, et que ce nombre ne dépende pas de la taille de la fonction. On mesure ce nombre sur les petites tailles : il vaut la moitié des entrées, et grandit avec elles. Les fonctions responsables se comportent comme un vote : aucune petite coalition ne décide du résultat. Il manque donc soit une autre façon de montrer que quelques entrées comptent plus que les autres, soit un algorithme qui tire parti de ces votes.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ? · `veille-liu-pass-2020.md` | 4 - Dépôts extérieurs | 0.610 | 3.15 | 214 | faible |
| Combien de fonctions réalisent chaque profil quand le budget croît ? · `50-effectifs-et-frequences-des-profils.md` | 1 - Fiches de fond | 0.603 | 2.99 | 283 | faible |
| Famille 304 · Quand le nombre de parts égales exclut une action fidèle · `openai-math-304.md` | 3 - Veille OpenAI Math | 0.585 | 2.56 | 203 | faible |
| Famille 361 · Quand une géométrie admet plus de fonctions harmoniques que l’espace euclidien · `openai-math-361.md` | 3 - Veille OpenAI Math | 0.585 | 2.55 | 122 | non lu |
| Famille 277 · Dépasser le taux de victoire d’un jeu répété · `openai-math-277.md` | 3 - Veille OpenAI Math | 0.584 | 2.52 | 125 | faible |
| Dans quel sens traverse-t-on la frontière de 49 à 50 portes ? · `2026-11-28-orientations-49-50.md` | 2 - Constatations du laboratoire | 0.581 | 2.46 | 30 | non lu |
| Quelle part du biais cubique les petites tailles peuvent-elles expliquer ? · `2026-11-28-masse-relative-et-somme-signee.md` | 2 - Constatations du laboratoire | 0.579 | 2.40 | 82 | non lu |
| Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ? · `36-distinction-tables-masquees-gap-mcsp.md` | 1 - Fiches de fond | 0.568 | 2.14 | 28 | non lu |

- **La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ?** (faible) : Rapprochement de vocabulaire sur la taille et la mesure. La note relie une difficulté moyenne aux fonctions à sens unique ; elle ne dit rien d'un petit ensemble d'entrées décisives.
- **Combien de fonctions réalisent chaque profil quand le budget croît ?** (faible) : La note compte des fonctions par profil dans la chaîne des tables masquées. Elle ne porte pas sur des fonctions qui votent ni sur un critère de dureté.
- **Famille 304 · Quand le nombre de parts égales exclut une action fidèle** (faible) : Rapprochement de vocabulaire (parts égales). La note porte sur des actions de groupes et un argument de divisibilité ; aucun lien avec les coalitions décisives.
- **Famille 277 · Dépasser le taux de victoire d’un jeu répété** (faible) : La répétition de jeux est l'outil d'amplification derrière les preuves de dureté par étiquetage, mais la note ne fournit pas de critère remplaçant la fixation bornée.

## Blocage · Peut-on choisir un témoin cohérent sans oracle ?

`2 - Constatations du laboratoire/2026-11-29-blocage-temoin-choisi-par-oracle.md` · 69 notes écartées comme série ou navigation

> On veut répondre à des questions posées une par une sur un même objet, alors que plusieurs objets conviendraient. Chaque réponse doit parler du même objet que les autres, sinon l’ensemble est incohérent. La solution connue consiste à désigner « le premier » objet valable dans un ordre fixé, mais trouver ce premier demande un moyen de recherche très puissant. Il manque une façon moins coûteuse de se mettre d’accord sur un objet unique : une règle de choix que chacun peut appliquer localement, sans explorer tous les candidats.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.570 | 2.72 | 49 | non lu |
| Quand une heuristique sur les tables uniformes permet-elle d’approcher la taille minimale d’un circuit ? · `veille-hirahara-2018.md` | 4 - Dépôts extérieurs | 0.561 | 2.51 | 33 | non lu |
| Sans ordre, jusqu’où une logique confond-elle un système de parités sans solution et son jumeau ? · `2026-11-29-les-grilles-de-parites-et-la-forme-logique.md` | 2 - Constatations du laboratoire | 0.560 | 2.48 | 124 | non lu |
| La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ? · `veille-liu-pass-2020.md` | 4 - Dépôts extérieurs | 0.560 | 2.48 | 140 | faible |
| Quels livres et quels articles lire pour trouver une sphère mathématique où un problème bloqué devient résoluble ? · `2026-11-29-bibliotheque-transversale-des-methodes.md` | 2 - Constatations du laboratoire | 0.540 | 2.02 | 41 | non lu |
| Une logique peut-elle confondre, sur un cercle de lampes, une formule sans solution et une formule qui en a ? · `2026-11-29-la-forme-logique-sur-les-cercles.md` | 2 - Constatations du laboratoire | 0.540 | 2.01 | 97 | non lu |
| Ce qui déciderait P contre NP · `01-probleme.md` | 1 - Fiches de fond | 0.538 | 1.97 | 53 | non lu |
| Famille 244 · Le principe de partition et le choix d’un représentant · `openai-math-244.md` | 3 - Veille OpenAI Math | 0.531 | 1.80 | 47 | evident |

- **La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ?** (faible) : La note relie la difficulté moyenne de mesurer une description courte aux fonctions à sens unique. Elle ne donne aucune règle pour choisir un témoin cohérent sans recherche.
- **Famille 244 · Le principe de partition et le choix d’un représentant** (evident) : Même mécanisme que celui qui bloque : désigner un représentant par « le premier dans un ordre fixé ». La note l'emploie pour partitionner des mots rejetés ; elle ne dit pas comment éviter le coût de la recherche du premier.
