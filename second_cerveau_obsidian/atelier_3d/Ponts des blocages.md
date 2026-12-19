# Ponts des blocages

*Généré par `pipeline/ponts_blocages.py`. Pour chaque fiche de blocage, la seule section « En mots simples » est comparée à toutes les notes du coffre (plongements `bge-m3`). Sont écartées : les notes à deux liens d'auteur au plus, les 25 plus proches par la fiche entière, les notes de navigation et les autres blocages. Un candidat est une note à lire, pas un lien établi ; une phrase n'apparaît qu'après lecture des deux notes, et reste une hypothèse.*

« z » situe la proximité du candidat parmi toutes les notes du coffre pour ce blocage. « Rang par la fiche entière » dit où la note se trouvait avant de ne garder que les mots simples.

## Blocage · Le critère distributionnel survit-il au-delà de la longueur 49 ?

`2 - Constatations du laboratoire/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md` · 85 notes écartées comme série ou navigation

> On veut qu’une propriété soit vraie pour des tailles aussi grandes qu’on le souhaite. À la seule taille où l’on sait calculer exactement, elle est fausse, et de très loin. Cela ne la condamne pas, car elle n’est exigée qu’à certaines grandes tailles. Mais on ne sait pas si le défaut observé disparaît quand la taille grandit, ou s’il se reproduit partout. Tant que cette question n’est pas tranchée, tout le travail fait à la petite taille renseigne sur les outils, pas sur la propriété.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Résolution · Pourquoi une réfutation courte en résolution ne peut-elle pas contenir que des clauses longues, et comment en tirer des bornes de taille ? · `2026-12-03-resolution-taille-par-la-largeur-en-resolution.md` | 2 - Constatations du laboratoire | 0.600 | 3.11 | 129 | non lu |
| Un verdict juste peut cacher un certificat faux · `21-benchmark-certificats.md` | 1 - Fiches de fond | 0.593 | 2.92 | 157 | faible |
| Quelle transformation du problème choisir ? État de l’art de quatre pistes · `2026-11-29-quatre-pistes-de-transformation-etat-de-l-art.md` | 2 - Constatations du laboratoire | 0.571 | 2.33 | 105 | faible |
| La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ? · `veille-liu-pass-2020.md` | 4 - Dépôts extérieurs | 0.564 | 2.17 | 134 | non lu |
| Combien de clés faut-il écrire, même avec le meilleur arbre de clauses ? · `23-largeur-clique-privee.md` | 1 - Fiches de fond | 0.564 | 2.16 | 218 | non lu |
| Séparer des copies incohérentes · Combien de valeurs faut-il garder pour un certificat de faible degré ? · `2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees.md` | 2 - Constatations du laboratoire | 0.560 | 2.04 | 49 | non lu |
| Résolution · Le permanent exige-t-il un circuit arithmétique de taille superpolynomiale ? · `2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique.md` | 2 - Constatations du laboratoire | 0.558 | 2.01 | 158 | faible |
| Pourquoi la fusion compte juste et pourquoi la largeur reste un obstacle · `26-recurrence-tests-et-largeur.md` | 1 - Fiches de fond | 0.557 | 1.97 | 88 | non lu |

- **Un verdict juste peut cacher un certificat faux** (faible) : Rapprochement de vocabulaire (verdict juste, certificat faux). La fiche porte sur la notation d'épreuves finies, pas sur le passage d'une taille calculée aux grandes tailles.
- **Quelle transformation du problème choisir ? État de l’art de quatre pistes** (faible) : La fiche compare quatre transformations (contraintes, composition, tranches, holographie) ; elle n'a pas de ligne « Fournit » et son « Manque » est un argument qui distingue les modèles booléen et réel. Rien sur le sort d'un critère de distinction au-delà de la longueur 49.
- **Résolution · Le permanent exige-t-il un circuit arithmétique de taille superpolynomiale ?** (faible) : La note fournit une borne arithmétique à toute taille assez grande, par une dichotomie géométrique sur le rang. Le blocage demande une borne d'un quart sur des avantages de distinction de tables masquées à de grandes longueurs ; aucun mécanisme ne passe de l'une à l'autre.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **Pourquoi une propriété fréquente des tables de vérité peut échouer** (fort) : Le critère bloqué affirme que des tables faciles masquées ressemblent à des tables au hasard pour tout petit test : c'est un énoncé de pseudo-aléa, celui que la barrière des preuves naturelles relie aux générateurs difficiles à distinguer. Hypothèse : cette grille dirait sous quelle hypothèse le critère est plausible aux grandes longueurs, et si le défaut à 49 tient au régime dégénéré où le nombre de portes égale le nombre d'entrées.
- **Famille 140 · Combien de mesures faut-il quand on ne peut pas garder les équations ?** (faible) : La note est déjà rattachée par le laboratoire aux collisions de CYC-0017, dans la même série. Elle n'éclaire pas le sort du critère au-delà de 49.

## Blocage · La chaîne Gap-MCSP peut-elle atteindre le seuil de magnification ?

`2 - Constatations du laboratoire/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification.md` · 85 notes écartées comme série ou navigation

> On dispose d’un amplificateur. Il transforme une petite preuve de difficulté en une grande, à condition que la petite dépasse un certain seuil. Notre argument, même entièrement achevé, s’arrête juste en dessous de ce seuil. L’écart n’est pas une constante : il grandit avec la taille du problème, comme une petite puissance comparée à un logarithme. Améliorer les étapes du bas ne change rien tant que l’étape du haut plafonne. Il faut soit un argument plus fort en haut, soit un amplificateur moins exigeant.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| L'objet manquant · Garder « il existe », c'est additionner sans cumuler, et alors rien ne s'amplifie · `2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md` | 2 - Constatations du laboratoire | 0.639 | 3.07 | 53 | non lu |
| Séparer des copies incohérentes · Combien de valeurs faut-il garder pour un certificat de faible degré ? · `2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees.md` | 2 - Constatations du laboratoire | 0.614 | 2.43 | 86 | non lu |
| Quels recoupements entre deux calculs permettent d’éviter de séparer toutes les solutions ? · `2026-12-15-traces-decision-et-conflits-de-lecture.md` | 2 - Constatations du laboratoire | 0.614 | 2.42 | 57 | non lu |
| Deux lectures et des chaînes d’implications · Réserver des variables avant d’attribuer les clauses · `2026-12-15-deux-lectures-et-chaines-implication.md` | 2 - Constatations du laboratoire | 0.605 | 2.19 | 148 | non lu |
| Quelle transformation du problème choisir ? État de l’art de quatre pistes · `2026-11-29-quatre-pistes-de-transformation-etat-de-l-art.md` | 2 - Constatations du laboratoire | 0.604 | 2.18 | 181 | non lu |
| Résolution · Le permanent exige-t-il un circuit arithmétique de taille superpolynomiale ? · `2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique.md` | 2 - Constatations du laboratoire | 0.603 | 2.16 | 168 | faible |
| Le masque rend le prolongement idempotent muet · Consolidation de la proposition M et du théorème sur H et G_a · `2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md` | 2 - Constatations du laboratoire | 0.603 | 2.15 | 65 | non lu |
| Deux lampes à fixer, deux voisines à retenir · `2026-11-28-deux-voisins-apres-coupure.md` | 2 - Constatations du laboratoire | 0.602 | 2.13 | 169 | faible |

- **Résolution · Le permanent exige-t-il un circuit arithmétique de taille superpolynomiale ?** (faible) : Rapprochement de vocabulaire (plafond, mesure). Dans la note, ce sont les mesures de rang qui saturent sur des objets simples, et la géométrie métrique les remplace ; dans le blocage, c'est le budget nN des tests qui plafonne le transfert sous N^(1+ε). La note ne fournit ni lemme contre des tests plus grands ni amplificateur moins exigeant.
- **Deux lampes à fixer, deux voisines à retenir** (faible) : Rapprochement de vocabulaire (budget dépassé, seuil). La fiche décrit un algorithme SAT sur une classe reconnue, sans rapport avec un amplificateur de bornes.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **Famille 146 · Entropie positive de la carte standard aux grandes amplitudes** (faible) : Le mot commun est « amplifier ». Le manuscrit borne la probabilité qu'une composition annule presque toute une croissance ; il ne dit rien d'un écart entre une borne obtenue et un seuil exigé.
- **L’algébrisation étend le test de l’oracle** (faible) : Les deux fiches parlent de limites de méthode, mais la barrière qui s'applique au plafond est celle de localité (fiche 7), pas l'algébrisation.

## Blocage · Comment annuler la somme signée du passage adjacent ?

`2 - Constatations du laboratoire/2026-11-28-blocage-somme-signee-sans-annulation.md` · 73 notes écartées comme série ou navigation

> Il faut montrer qu’une somme de termes positifs et négatifs est presque nulle. On sait compter les termes, donc borner la somme de leurs valeurs absolues, mais cette borne est des centaines de fois trop large. Ce qui manque est un mécanisme d’annulation : une façon d’associer à presque chaque terme positif un terme négatif de même poids. Les familles où l’on sait le faire ne couvrent qu’une part infime de l’ensemble. Sur le reste, les deux signes sont présents, mais on ne sait pas les comparer.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.643 | 2.86 | 262 | faible |
| Sous quelles formes peut-on poser P contre NP, et que demande chacune de construire ? · `2026-11-29-formes-de-p-contre-np.md` | 2 - Constatations du laboratoire | 0.624 | 2.40 | 70 | non lu |
| Famille 116 · Comparer deux ensembles de mots par une évaluation matricielle · `openai-math-116.md` | 3 - Veille OpenAI Math | 0.624 | 2.39 | 61 | faible |
| Deux clauses à trois littéraux se comptent-elles en moins de quatre termes sommables ? · `2026-12-08-deux-clauses-ternaires-exigent-quatre-termes.md` | 2 - Constatations du laboratoire | 0.616 | 2.21 | 362 | non lu |
| Quels recoupements entre deux calculs permettent d’éviter de séparer toutes les solutions ? · `2026-12-15-traces-decision-et-conflits-de-lecture.md` | 2 - Constatations du laboratoire | 0.613 | 2.14 | 36 | non lu |
| Quand les classes qui pèsent encore dans le solde cubique se compensent-elles ? · `2026-11-28-masse-et-compensation-des-classes-fortes.md` | 2 - Constatations du laboratoire | 0.611 | 2.08 | 67 | non lu |
| Famille 122 · Retrouver un mot à partir de copies incomplètes · `openai-math-122.md` | 3 - Veille OpenAI Math | 0.610 | 2.05 | 107 | faible |
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.610 | 2.05 | 276 | non lu |

- **Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ?** (faible) : La note obtient une valeur exacte en combinant des comptes mesurés à plusieurs écarts, puis en extrapolant à l'écart zéro. Le blocage demande de borner une somme signée imposée ; l'interpolation ne fournit ni appariement ni symétrie qui force la compensation.
- **Famille 116 · Comparer deux ensembles de mots par une évaluation matricielle** (faible) : La note certifie qu'une différence est exactement nulle par une évaluation. Le blocage demande de borner une différence de comptes qui n'est pas nulle ; le test d'identité ne s'y transporte pas tel quel.
- **Famille 122 · Retrouver un mot à partir de copies incomplètes** (faible) : Reconstruction d'un mot à partir de copies incomplètes : aucun mécanisme d'annulation de signes.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **Famille 284 · Combien de lectures faut-il pour trouver un mot manquant ?** (faible) : Complexité en requêtes classique et quantique : aucun mécanisme d'annulation de signes.
- **Famille 097 · Réordonner des vecteurs sans laisser dériver leurs sommes** (evident) : Pont déjà instruit par le laboratoire pour CYC-0039, avec un verdict négatif : les théorèmes de réarrangement choisissent les signes ou l'ordre, alors que les signes des scores de circuits sont imposés. La voie de la discrépance par choix de signes est donc fermée pour ce blocage.

## Blocage · Comment garantir la difficulté à toute longueur, et non de loin en loin ?

`2 - Constatations du laboratoire/2026-11-29-blocage-borne-a-toute-longueur.md` · 75 notes écartées comme série ou navigation

> On sait prouver qu’une tâche est difficile « une infinité de fois », parce que la preuve procède par l’absurde : si elle était facile partout, on obtiendrait une contradiction. Cela laisse la possibilité qu’elle soit facile presque toujours et difficile seulement de loin en loin. On voudrait la difficulté à chaque taille assez grande. L’outil qui force l’erreur de l’adversaire agit avec retard : il attend très longtemps avant de pouvoir contredire une réponse donnée au début. Ce retard fixe la distance entre deux tailles difficiles. Il manque un moyen de contredire l’adversaire tout de suite, à chaque taille.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Résolution · Tout problème de contraintes à gabarit fini est-il soit polynomial, soit NP-complet ? · `2026-12-03-resolution-dichotomie-csp-par-l-algebre-universelle.md` | 2 - Constatations du laboratoire | 0.607 | 2.86 | 29 | non lu |
| Résolution · Un algorithme à peine plus rapide que la recherche exhaustive peut-il prouver qu’une fonction exige de grands circuits ? · `2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md` | 2 - Constatations du laboratoire | 0.595 | 2.54 | 35 | non lu |
| Résolution · Peut-on démontrer le théorème PCP sans polynômes de bas degré, en amplifiant pas à pas l’écart d’un problème de contraintes ? · `2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md` | 2 - Constatations du laboratoire | 0.586 | 2.33 | 48 | non lu |
| Famille 166 · Combien de distances différentes impose un ensemble de points ? · `openai-math-166.md` | 3 - Veille OpenAI Math | 0.583 | 2.26 | 28 | non lu |
| Famille 277 · Dépasser le taux de victoire d’un jeu répété · `openai-math-277.md` | 3 - Veille OpenAI Math | 0.575 | 2.05 | 132 | non lu |
| Résolution · Pourquoi un système de preuve peu profond ne sait-il pas montrer qu'un mot échappe à un générateur de Nisan et Wigderson bâti sur une fonction symétrique ? · `2026-12-11-resolution-generateurs-de-nisan-wigderson-contre-ac0-frege.md` | 2 - Constatations du laboratoire | 0.575 | 2.04 | 52 | non lu |
| Résolution · Comment prouver qu’un ensemble dense d’entiers contient de longues progressions en le changeant en système dynamique ? · `2026-12-03-resolution-szemeredi-par-la-recurrence-multiple.md` | 2 - Constatations du laboratoire | 0.574 | 2.02 | 291 | non lu |
| Combien de clauses de largeur quatre faut-il pour exposer une contradiction binaire ? · `2026-11-28-deux-minima-sur-base-2cnf-minimale.md` | 2 - Constatations du laboratoire | 0.572 | 1.97 | 247 | faible |

- **Combien de clauses de largeur quatre faut-il pour exposer une contradiction binaire ?** (faible) : La note compte les clauses de largeur quatre nécessaires dans les réfutations de 2-CNF minimales ; son « Manque » porte sur la longueur de ces réfutations. Rien sur une diagonalisation ni sur la difficulté à chaque longueur.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ?** (evident) : Même distinction que celle qui bloque : la fiche rappelle que des échecs observés à une infinité de longueurs ne suffisent pas à établir une difficulté à toute longueur. Elle la pose pour la difficulté en moyenne et ne fournit pas d'outil pour passer de l'une à l'autre.
- **Quand une heuristique sur les tables uniformes permet-elle d’approcher la taille minimale d’un circuit ?** (evident) : Même écart de quantificateurs, posé ailleurs : le théorème 50 de Hirahara exige une heuristique contrôlée à chaque longueur, alors que la conjecture locale du laboratoire ne vaut qu'à certaines longueurs arbitrairement grandes. La note le constate pour la chaîne Gap-MCSP, comme la fiche Liu–Pass (lot 3), sans outil pour forcer l'erreur de l'adversaire à chaque longueur.

## Blocage · Un certificat qui ne regarde que quelques règles à la fois peut-il prouver qu’il n’y a aucune solution ?

`2 - Constatations du laboratoire/2026-11-29-blocage-certificat-qui-paie-les-recouvrements.md` · 112 notes écartées comme série ou navigation

> On veut prouver qu’aucun objet ne respecte toutes les règles d’une liste, en comptant seulement combien d’objets enfreignent chaque petit groupe de règles. Tant que les groupes restent petits, le calcul est rapide. Mais quand beaucoup de règles peuvent être enfreintes ensemble par les mêmes objets, les comptes des petits groupes ne suffisent plus. Il faut regarder des groupes de plus en plus grands, et leur taille croît avec celle du problème. L’obstacle est le recouvrement : chaque façon d’enfreindre plusieurs règles à la fois doit être corrigée une par une. Il manque une manière de ranger les objets en paquets qui ne se recouvrent pas, ou une quantité qui se calcule sans corriger les recouvrements.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Quels recoupements entre deux calculs permettent d’éviter de séparer toutes les solutions ? · `2026-12-15-traces-decision-et-conflits-de-lecture.md` | 2 - Constatations du laboratoire | 0.640 | 2.54 | 41 | non lu |
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.639 | 2.49 | 113 | evident |
| Famille 329 · Combien de copies d’un cube faut-il pour recouvrir un corps convexe ? · `openai-math-329.md` | 3 - Veille OpenAI Math | 0.637 | 2.46 | 124 | faible |
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.637 | 2.45 | 133 | evident |
| Famille 202 · Compter les représentations d’un groupe à partir de ses sous-groupes · `openai-math-202.md` | 3 - Veille OpenAI Math | 0.613 | 1.86 | 58 | non lu |
| Résolution · Pourquoi une réfutation courte en résolution ne peut-elle pas contenir que des clauses longues, et comment en tirer des bornes de taille ? · `2026-12-03-resolution-taille-par-la-largeur-en-resolution.md` | 2 - Constatations du laboratoire | 0.612 | 1.83 | 414 | non lu |
| Famille 092 · Combien de copies d’un corps convexe faut-il pour couvrir l’espace ? · `openai-math-092.md` | 3 - Veille OpenAI Math | 0.612 | 1.83 | 320 | non lu |
| Résolution · Peut-on démontrer le théorème PCP sans polynômes de bas degré, en amplifiant pas à pas l’écart d’un problème de contraintes ? · `2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md` | 2 - Constatations du laboratoire | 0.611 | 1.80 | 261 | non lu |

- **Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ?** (evident) : Même série que la note précédente : la difficulté du comptage survit quand les clauses ne se croisent pas. Aucun outil contre les recouvrements.
- **Famille 329 · Combien de copies d’un cube faut-il pour recouvrir un corps convexe ?** (faible) : Rapprochement de vocabulaire (recouvrir, erreur sous un seuil). La note porte sur l'entropie de recouvrement d'un corps convexe ; elle ne dit rien d'un découpage sans recouvrement.
- **Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ?** (evident) : Même objet : le certificat se nourrit de comptes de réglages, et la note montre que compter exactement sur le cercle est déjà difficile. Elle explique pourquoi un degré borné ne peut pas suffire, sans fournir de découpage.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **Famille 118 · Combien de boîtes manque-t-il au rangement fractionnaire ?** (faible) : Analogie de forme : un écart entre la réponse entière et sa relaxation qui dépasse toute constante, comme le degré dépasse toute borne. La note ne fournit pas d'outil pour le certificat.
- **Famille 156 · Le contre-exemple de Borsuk en dimension neuf et ses triangles** (evident) : Même mécanisme que la borne supérieure connue : quand aucun groupe de quatre règles ne peut échouer ensemble, le comptage se tronque. La note l'emploie au cycle 35 ; elle ne traite pas le cas où ces groupes existent.

## Blocage · La paire indiscernable peut-elle viser autre chose que les procédés qui ignorent les noms ?

`2 - Constatations du laboratoire/2026-11-29-blocage-indiscernables-seulement-sans-noms.md` · 69 notes écartées comme série ou navigation

> Pour prouver qu’une famille de procédés ne peut pas répondre à une question, on fabrique deux objets que ces procédés confondent alors que les réponses diffèrent. Cela marche quand les objets sont donnés sans étiquettes : deux moitiés interchangeables cachent une torsion d’ensemble qu’aucun regard local ne voit. Dès qu’une marque nomme les moitiés, que ce soit un signe, une couleur ou un rang dans une liste, la torsion devient visible en regardant deux éléments à la fois. Or un calcul ordinaire reçoit son entrée dans un ordre : il dispose toujours de ces marques. La technique borne donc les procédés symétriques et ne dit rien des autres. Il manque une notion d’indiscernabilité qui résiste à la présence d’un ordre.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| L'objet manquant · Garder « il existe », c'est additionner sans cumuler, et alors rien ne s'amplifie · `2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md` | 2 - Constatations du laboratoire | 0.648 | 2.35 | 56 | non lu |
| Résolution · Pourquoi aucun petit circuit sans négation ne détecte-t-il une grande clique, et comment cette borne devient-elle une borne sur la longueur des preuves ? · `2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation.md` | 2 - Constatations du laboratoire | 0.639 | 2.11 | 51 | non lu |
| Famille 156 · Le contre-exemple de Borsuk en dimension neuf et ses triangles · `openai-math-156.md` | 3 - Veille OpenAI Math | 0.635 | 2.01 | 113 | faible |
| Résolution · Pourquoi faut-il n − 2k + 2 couleurs pour séparer les parties disjointes, quand tous les comptages en promettent beaucoup moins ? · `2026-12-03-resolution-kneser-par-borsuk-ulam.md` | 2 - Constatations du laboratoire | 0.630 | 1.87 | 201 | non lu |
| Quels recoupements entre deux calculs permettent d’éviter de séparer toutes les solutions ? · `2026-12-15-traces-decision-et-conflits-de-lecture.md` | 2 - Constatations du laboratoire | 0.630 | 1.87 | 35 | non lu |
| Famille 343 · Quand plusieurs boules tiennent-elles dans une seule ? · `openai-math-343.md` | 3 - Veille OpenAI Math | 0.624 | 1.72 | 80 | non lu |
| Famille 196 · Des diviseurs de zéro dans l’algèbre d’un groupe sans torsion · `openai-math-196.md` | 3 - Veille OpenAI Math | 0.618 | 1.56 | 244 | non lu |
| Famille 086 · Une borne pour la transformée de Hilbert trilinéaire · `openai-math-086.md` | 3 - Veille OpenAI Math | 0.617 | 1.53 | 134 | non lu |

- **Famille 156 · Le contre-exemple de Borsuk en dimension neuf et ses triangles** (faible) : La note traite la troncature d'un comptage par des quadruplets interdits. Elle ne concerne pas l'indiscernabilité en présence d'un ordre.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ?** (fort) : La note porte l'autre forme d'indiscernabilité, celle qui manque au blocage : deux lois que tout circuit de taille bornée confond, sur des entrées ordonnées. Hypothèse : les deux familles de blocages sont les deux faces d'un même obstacle, l'une démontrable mais limitée aux procédés symétriques, l'autre de la bonne force mais arrêtée par ses propres blocages (critère faux à la longueur calculée, plafond sous le seuil). À lire ensemble : un masque par torsion globale cachée donnerait-il des lois candidates pour la conjecture de distinction ?
- **Famille 291 · Quand partager une trace en deux permet-il de compter une coïncidence ?** (evident) : Même mécanisme que la torsion cachée : des marges qui ne fixent pas la moyenne conjointe. La note l'emploie pour deux lampes du cycle 18 ; aucun outil pour résister à un ordre.
- **Famille 154 · Ce que les paires laissent invisible dans une moyenne multiple** (evident) : Même mécanisme : trois signes dont toutes les paires sont uniformes et dont le produit est fixé. C'est la parité globale invisible aux regards locaux, déjà rattachée au cycle 32.
- **Méthode · Comment prouver qu’un polynôme n’est pas une projection d’un autre en cherchant des obstructions algébriques ?** (faible) : La note emploie aussi la symétrie, mais celle de l'ensemble des polynômes atteignables (adhérences d'orbites sous le groupe linéaire), pas une restriction aux procédés qui ignorent les noms. Elle ne fournit aucune paire confondue après ajout d'un ordre. [Inférence] La seule prise serait de faire porter la symétrie par la classe plutôt que par le procédé ; la méthode suppose une formulation par orbites que le blocage ne donne pas.
- **Famille 285 · Ce qu’un masque affine peut cacher à une mesure de variance** (evident) : Même mécanisme que la torsion cachée : sous un masque affine, chaque signe est centré et deux adresses distinctes sont décorrélées, si bien que la variance ne voit rien, alors que la parité de huit adresses fixées, lue par sept portes XOR, sépare les tables masquées. La note le rattache au cycle 9 ; elle illustre la fragilité d'une indiscernabilité locale face à un test qui nomme ses adresses, sans fournir de notion qui y résiste.

## Blocage · Une borne pour les circuits arithmétiques survit-elle quand le circuit n’a qu’à être juste sur les entrées 0 et 1 ?

`2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire.md` · 87 notes écartées comme série ou navigation

> On sait montrer qu’une formule ne peut pas être écrite avec peu d’opérations quand on exige l’égalité exacte des expressions. Mais un ordinateur n’exige pas l’égalité des expressions : il lui suffit que les deux donnent le même résultat sur toutes les entrées qu’on lui soumet. Entre ces deux exigences, il y a une infinité d’expressions qui se ressemblent sur les entrées autorisées et diffèrent ailleurs. Les preuves connues lisent des parts de l’expression que ces variantes peuvent changer à volonté. Il manque une mesure qui ne dépende que des valeurs prises sur les entrées autorisées, et qui soit pourtant assez fine pour voir la difficulté.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ? · `veille-liu-pass-2020.md` | 4 - Dépôts extérieurs | 0.623 | 2.67 | 152 | faible |
| Quels recoupements entre deux calculs permettent d’éviter de séparer toutes les solutions ? · `2026-12-15-traces-decision-et-conflits-de-lecture.md` | 2 - Constatations du laboratoire | 0.621 | 2.60 | 60 | non lu |
| Combien de choix faut-il faire pour ajouter des parités à une 2-CNF ? · `2026-12-16-clique-ponderee-implications-et-parites.md` | 2 - Constatations du laboratoire | 0.611 | 2.36 | 216 | non lu |
| Quand une heuristique sur les tables uniformes permet-elle d’approcher la taille minimale d’un circuit ? · `veille-hirahara-2018.md` | 4 - Dépôts extérieurs | 0.611 | 2.35 | 150 | non lu |
| Séparer des copies incohérentes · Combien de valeurs faut-il garder pour un certificat de faible degré ? · `2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees.md` | 2 - Constatations du laboratoire | 0.608 | 2.27 | 45 | non lu |
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.607 | 2.25 | 303 | non lu |
| Un verdict juste peut cacher un certificat faux · `21-benchmark-certificats.md` | 1 - Fiches de fond | 0.607 | 2.24 | 444 | faible |
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.599 | 2.05 | 431 | non lu |

- **La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ?** (faible) : La note convertit programmes et circuits et constate que ces simulations ne donnent que des majorations de taille ; son « Manque » est une réduction d'un séparateur de tailles vers un estimateur de description courte. Rien sur une mesure invariante modulo x² − x ni sur les circuits arithmétiques.
- **Un verdict juste peut cacher un certificat faux** (faible) : Analogie de forme : deux réponses de même total, comme deux expressions de mêmes valeurs. La fiche exige un certificat plus fin sur des épreuves finies énumérables ; elle ne fournit aucune mesure de complexité qui ne dépende que des valeurs sur {0,1}ⁿ.

**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :

- **Deux formules qui changent de taille quand on change de représentation** (evident) : La note calcule le rang de la table à une coupure, mesure qui ne dépend que des valeurs sur {0,1} : c'est le type de mesure que demande le blocage. Elle en montre deux limites : le rang change avec l'ordre de lecture (2 contre 2ᵖ), et il est nul pour une table insatisfiable difficile à construire, d'où son « Manque », une mesure du coût de construction. Le lien est déjà connu : le jet 07 du schéma transportable pose la matrice d'évaluation comme analogue fonctionnel du rang sur coupures et situe la rupture à l'extraction de la composante de degré n, que la note n'aborde pas.

## Blocage · Peut-on borner la taille du point d’appui des symétries du cas nº 16 ?

`2 - Constatations du laboratoire/2026-11-29-blocage-point-d-appui-qui-grandit.md` · 58 notes écartées comme série ou navigation

> On étudie toutes les fonctions qui respectent un jeu de règles. Pour conclure que le problème est difficile, il faudrait que chacune de ces fonctions soit déjà déterminée par un petit nombre de ses entrées, et que ce nombre ne dépende pas de la taille de la fonction. On mesure ce nombre sur les petites tailles : il vaut la moitié des entrées, et grandit avec elles. Les fonctions responsables se comportent comme un vote : aucune petite coalition ne décide du résultat. Il manque donc soit une autre façon de montrer que quelques entrées comptent plus que les autres, soit un algorithme qui tire parti de ces votes.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Quelle part du biais cubique les petites tailles peuvent-elles expliquer ? · `2026-11-28-masse-relative-et-somme-signee.md` | 2 - Constatations du laboratoire | 0.638 | 3.39 | 38 | non lu |
| Combien de fonctions réalisent chaque profil quand le budget croît ? · `50-effectifs-et-frequences-des-profils.md` | 1 - Fiches de fond | 0.622 | 3.02 | 218 | faible |
| Le test de la conjecture H aux tailles accessibles est indécis : aucun proxy de la loi uniforme des fonctions n'est assez fidèle · `2026-12-07-test-de-la-conjecture-h-aux-tailles-accessibles.md` | 2 - Constatations du laboratoire | 0.614 | 2.82 | 134 | non lu |
| La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ? · `veille-liu-pass-2020.md` | 4 - Dépôts extérieurs | 0.610 | 2.74 | 192 | faible |
| Famille 277 · Dépasser le taux de victoire d’un jeu répété · `openai-math-277.md` | 3 - Veille OpenAI Math | 0.606 | 2.65 | 300 | faible |
| Famille 304 · Quand le nombre de parts égales exclut une action fidèle · `openai-math-304.md` | 3 - Veille OpenAI Math | 0.604 | 2.60 | 228 | faible |
| Famille 361 · Quand une géométrie admet plus de fonctions harmoniques que l’espace euclidien · `openai-math-361.md` | 3 - Veille OpenAI Math | 0.602 | 2.53 | 139 | non lu |
| Combien de portes faut-il à une fonction explicite ? · `05-circuits.md` | 1 - Fiches de fond | 0.600 | 2.48 | 240 | non lu |

- **Combien de fonctions réalisent chaque profil quand le budget croît ?** (faible) : La note compte des fonctions par profil dans la chaîne des tables masquées. Elle ne porte pas sur des fonctions qui votent ni sur un critère de dureté.
- **La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ?** (faible) : Rapprochement de vocabulaire sur la taille et la mesure. La note relie une difficulté moyenne aux fonctions à sens unique ; elle ne dit rien d'un petit ensemble d'entrées décisives.
- **Famille 277 · Dépasser le taux de victoire d’un jeu répété** (faible) : La répétition de jeux est l'outil d'amplification derrière les preuves de dureté par étiquetage, mais la note ne fournit pas de critère remplaçant la fixation bornée.
- **Famille 304 · Quand le nombre de parts égales exclut une action fidèle** (faible) : Rapprochement de vocabulaire (parts égales). La note porte sur des actions de groupes et un argument de divisibilité ; aucun lien avec les coalitions décisives.

## Blocage · Peut-on choisir un témoin cohérent sans oracle ?

`2 - Constatations du laboratoire/2026-11-29-blocage-temoin-choisi-par-oracle.md` · 91 notes écartées comme série ou navigation

> On veut répondre à des questions posées une par une sur un même objet, alors que plusieurs objets conviendraient. Chaque réponse doit parler du même objet que les autres, sinon l’ensemble est incohérent. La solution connue consiste à désigner « le premier » objet valable dans un ordre fixé, mais trouver ce premier demande un moyen de recherche très puissant. Il manque une façon moins coûteuse de se mettre d’accord sur un objet unique : une règle de choix que chacun peut appliquer localement, sans explorer tous les candidats.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Combien de choix faut-il faire pour ajouter des parités à une 2-CNF ? · `2026-12-16-clique-ponderee-implications-et-parites.md` | 2 - Constatations du laboratoire | 0.585 | 2.62 | 43 | non lu |
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.581 | 2.52 | 49 | faible |
| Famille 244 · Le principe de partition et le choix d’un représentant · `openai-math-244.md` | 3 - Veille OpenAI Math | 0.578 | 2.45 | 46 | evident |
| Deux lampes à fixer, deux voisines à retenir · `2026-11-28-deux-voisins-apres-coupure.md` | 2 - Constatations du laboratoire | 0.573 | 2.34 | 44 | non lu |
| La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ? · `veille-liu-pass-2020.md` | 4 - Dépôts extérieurs | 0.568 | 2.21 | 162 | faible |
| Une logique peut-elle confondre, sur un cercle de lampes, une formule sans solution et une formule qui en a ? · `2026-11-29-la-forme-logique-sur-les-cercles.md` | 2 - Constatations du laboratoire | 0.568 | 2.20 | 119 | non lu |
| Un verdict juste peut cacher un certificat faux · `21-benchmark-certificats.md` | 1 - Fiches de fond | 0.565 | 2.13 | 215 | faible |
| Compter les solutions en réunissant deux sous-arbres de clauses · `22-fusion-clauses-parites.md` | 1 - Fiches de fond | 0.556 | 1.90 | 253 | non lu |

- **Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ?** (faible) : Dans la note, trouver un mot est polynomial par couplage, et c'est le compte qui est difficile ; le blocage porte sur le choix d'un même calcul acceptant d'une machine non déterministe, dont la recherche coûte cher. L'interpolation à l'écart zéro ne donne aucune règle de choix canonique.
- **Famille 244 · Le principe de partition et le choix d’un représentant** (evident) : Même mécanisme que celui qui bloque : désigner un représentant par « le premier dans un ordre fixé ». La note l'emploie pour partitionner des mots rejetés ; elle ne dit pas comment éviter le coût de la recherche du premier.
- **La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ?** (faible) : La note relie la difficulté moyenne de mesurer une description courte aux fonctions à sens unique. Elle ne donne aucune règle pour choisir un témoin cohérent sans recherche.
- **Un verdict juste peut cacher un certificat faux** (faible) : La fiche ventile un certificat pour départager deux réponses de même total sur une épreuve finie énumérable. Elle ne propose aucune règle déterministe qui désigne le même témoin à chaque appel.

## Blocage · Que doit lire une séparation algébrique pour dire quelque chose d'un calcul sur des bits ?

`2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md` · 98 notes écartées comme série ou navigation

> On sait prouver qu'une formule algébrique ne peut pas s'écrire avec peu d'opérations, à condition d'exiger que l'expression écrite soit exactement la bonne. Un ordinateur n'exige pas cela : il lui suffit que la réponse soit juste pour chaque entrée faite de zéros et de uns. Entre ces deux exigences, il existe une infinité d'expressions qui donnent les mêmes réponses et diffèrent partout ailleurs. Les preuves connues regardent une partie de l'expression que ces variantes déforment librement. On peut bien demander aux variantes de coller à la cible « plus fort », à un ordre plus élevé, mais tant que cet ordre reste sous le nombre d'entrées, la partie regardée reste libre ; et forcer l'ordre complet coûte, d'après la séparation elle-même, plus que tout polynôme. Ce qu'il faut, c'est une mesure qui ne voit que les réponses et qui reste pourtant assez fine ; ou bien un argument qui lit la structure du calcul sans passer par une expression canonique.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Combien de choix faut-il faire pour ajouter des parités à une 2-CNF ? · `2026-12-16-clique-ponderee-implications-et-parites.md` | 2 - Constatations du laboratoire | 0.638 | 2.42 | 96 | non lu |
| Deux lectures et des chaînes d’implications · Réserver des variables avant d’attribuer les clauses · `2026-12-15-deux-lectures-et-chaines-implication.md` | 2 - Constatations du laboratoire | 0.636 | 2.37 | 67 | non lu |
| Deux clauses à trois littéraux se comptent-elles en moins de quatre termes sommables ? · `2026-12-08-deux-clauses-ternaires-exigent-quatre-termes.md` | 2 - Constatations du laboratoire | 0.635 | 2.35 | 118 | non lu |
| Résolution · Peut-on montrer sans hypothèse qu'une formule n'est pas facile à prouver, sans savoir si elle est vraie ? · `2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante.md` | 2 - Constatations du laboratoire | 0.633 | 2.29 | 92 | non lu |
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.631 | 2.25 | 276 | non lu |
| Résolution · Pourquoi un circuit peu profond s’effondre-t-il quand on fixe au hasard la plupart de ses entrées, et comment le prouver par un simple comptage ? · `2026-12-03-resolution-lemme-de-commutation-par-codage.md` | 2 - Constatations du laboratoire | 0.628 | 2.17 | 76 | non lu |
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.621 | 2.02 | 368 | non lu |
| 45ck/p-np-research — Ce que la structure d’une formule permet de résoudre · `45ck-p-np-research.md` | 4 - Dépôts extérieurs | 0.620 | 1.98 | 133 | non lu |

## Blocage · Recoller des blocs par leurs frontières peut-il coûter moins que lire le fichier d’un seul tenant ?

`2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md` · 125 notes écartées comme série ou navigation

> On coupe un grand problème en morceaux qui partagent quelques réglages. Chaque morceau dit quels réglages communs il accepte, puis on cherche un réglage qui convient à tous. Sur les cas essayés, lire le problème d’un seul tenant coûtait autant : le découpage n’apportait rien. Pour qu’il apporte quelque chose, il faudrait une façon courte de noter ce qu’un morceau accepte, qui reste courte quand on réunit des morceaux, sur des problèmes que la lecture directe ne sait pas traiter vite. Or les deux notations courtes connues ne se marient pas : dès qu’on autorise les deux ensemble, on peut tout écrire, et plus rien n’est court. Il reste une autre voie : ne plus résumer les morceaux, mais écrire chaque règle comme une somme de quelques objets faciles à additionner, et chercher les groupes de règles où cette somme a moins de termes que le produit des sommes.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Quatre règles toutes reliées : quels groupes faut-il vraiment tester ? · `2026-11-28-quatre-regles-et-deux-lampes-communes.md` | 2 - Constatations du laboratoire | 0.635 | 2.56 | 376 | non lu |
| Le trio qui distingue deux cercles de six lampes · `2026-11-28-cercle-et-trio-de-regles.md` | 2 - Constatations du laboratoire | 0.634 | 2.54 | 426 | non lu |
| Une même règle peut donner un grand déficit ou un seul quota · `2026-11-28-garantie-decoupage-et-quota.md` | 2 - Constatations du laboratoire | 0.626 | 2.36 | 46 | non lu |
| Retrouver le compteur quand plusieurs fils servent au décor · `2026-11-28-plusieurs-fils-du-compteur.md` | 2 - Constatations du laboratoire | 0.617 | 2.15 | 68 | non lu |
| Séparer des copies incohérentes · Combien de valeurs faut-il garder pour un certificat de faible degré ? · `2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees.md` | 2 - Constatations du laboratoire | 0.613 | 2.07 | 33 | non lu |
| Famille 244 · Le principe de partition et le choix d’un représentant · `openai-math-244.md` | 3 - Veille OpenAI Math | 0.610 | 1.99 | 74 | non lu |
| Famille 183 · Les droites qui partagent un nuage de points en deux · `openai-math-183.md` | 3 - Veille OpenAI Math | 0.605 | 1.89 | 81 | non lu |
| Un cercle caché se reconnaît aux deux signes de ses fenêtres · `2026-11-28-cercle-cache-paire-signee.md` | 2 - Constatations du laboratoire | 0.602 | 1.81 | 205 | non lu |

## Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?

`2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md` · 143 notes écartées comme série ou navigation

> On veut montrer qu’une contradiction ne peut pas être démontrée en peu de lignes, quelle que soit la méthode de preuve. On sait le faire pour des méthodes faibles. Mais chaque fois qu’on autorise un cran de raisonnement en plus, la borne s’affaiblit, ou bien il faut changer d’exemple. Pire : les exemples qu’on sait traiter ont tous une preuve courte dès qu’on enlève la limite de crans. On cherche donc un exemple qui reste difficile à tous les crans à la fois, ou une mesure de difficulté qui ne s’use pas en montant les crans.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Comment les deux preuves annoncées de VP ≠ VNP s’y prennent-elles ? · `2026-11-29-deux-preuves-de-vp-vnp-par-la-methode.md` | 2 - Constatations du laboratoire | 0.595 | 2.08 | 30 | non lu |
| Quels recoupements entre deux calculs permettent d’éviter de séparer toutes les solutions ? · `2026-12-15-traces-decision-et-conflits-de-lecture.md` | 2 - Constatations du laboratoire | 0.591 | 2.00 | 38 | non lu |
| Deux clauses à trois littéraux se comptent-elles en moins de quatre termes sommables ? · `2026-12-08-deux-clauses-ternaires-exigent-quatre-termes.md` | 2 - Constatations du laboratoire | 0.584 | 1.84 | 205 | non lu |
| Deux lectures et des chaînes d’implications · Réserver des variables avant d’attribuer les clauses · `2026-12-15-deux-lectures-et-chaines-implication.md` | 2 - Constatations du laboratoire | 0.579 | 1.72 | 75 | non lu |
| Une sous-table permet-elle de franchir le plafond de C-091 ? · `2026-11-28-gap-mcsp-restriction-entre-longueurs.md` | 2 - Constatations du laboratoire | 0.572 | 1.55 | 64 | non lu |
| Deux branches possibles séparément peuvent-elles réussir avec le même réglage ? · `veille-pequalnp-a167.md` | 4 - Dépôts extérieurs | 0.571 | 1.53 | 191 | non lu |
| Combien de choix faut-il faire pour ajouter des parités à une 2-CNF ? · `2026-12-16-clique-ponderee-implications-et-parites.md` | 2 - Constatations du laboratoire | 0.571 | 1.53 | 131 | non lu |
| Famille 329 · Combien de copies d’un cube faut-il pour recouvrir un corps convexe ? · `openai-math-329.md` | 3 - Veille OpenAI Math | 0.570 | 1.52 | 136 | non lu |

## Blocage · Pourquoi le comptage de 3-SAT s’arrête-t-il à un exposant en n/√log n, et que faudrait-il pour une garantie polynomiale en la longueur ?

`2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md` · 143 notes écartées comme série ou navigation

> On remplace un grand calcul par plusieurs calculs plus faciles, faits à côté du point qui nous intéresse, puis on revient au résultat voulu. Chaque calcul d’à côté coupe le problème en groupes ; ce qui passe d’un groupe à l’autre est résumé par quelques nombres partagés. Trois dépenses se disputent le budget : la taille d’un groupe, le nombre de nombres partagés, et la quantité de relevés qu’il faut en chaque point pour revenir. Baisser l’une fait monter les autres. La cause est une largeur : pour revenir, il faut imiter une alternance plus, moins, plus, moins sur toute la plage où tombe presque sûrement le nombre de « pile » d’une pièce lancée plusieurs fois, et cette plage a la largeur d’un écart-type. Il manque soit une façon de resserrer cette plage, soit un tout autre chemin de retour.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Famille 026 · La fréquence des grands écarts entre nombres premiers · `openai-math-026.md` | 3 - Veille OpenAI Math | 0.617 | 2.29 | 556 | non lu |
| Quelle part de la boule porte les pivots dans une même composante XOR ou dans plusieurs ? · `2026-11-28-surcout-et-composantes-xor-des-pivots.md` | 2 - Constatations du laboratoire | 0.617 | 2.28 | 199 | non lu |
| Famille 373 · Pourquoi le transport optimal de trois particules doit parfois partager la masse · `openai-math-373.md` | 3 - Veille OpenAI Math | 0.615 | 2.23 | 192 | non lu |
| Deux lectures et des chaînes d’implications · Réserver des variables avant d’attribuer les clauses · `2026-12-15-deux-lectures-et-chaines-implication.md` | 2 - Constatations du laboratoire | 0.614 | 2.22 | 66 | non lu |
| Famille 183 · Les droites qui partagent un nuage de points en deux · `openai-math-183.md` | 3 - Veille OpenAI Math | 0.606 | 2.00 | 142 | non lu |
| Famille 259 · Un même groupe peut avoir deux coûts d’action différents · `openai-math-259.md` | 3 - Veille OpenAI Math | 0.606 | 2.00 | 405 | non lu |
| À quel moment une piste aurait-elle aidé une autre ? · `2026-11-28-transferts-entre-cycles.md` | 2 - Constatations du laboratoire | 0.601 | 1.87 | 29 | non lu |
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.600 | 1.86 | 294 | non lu |

## Blocage · Peut-on grouper les requêtes booléennes du rejeu de VP ≠ VNP pour presque rien ?

`2 - Constatations du laboratoire/2026-12-08-blocage-grouper-les-requetes-du-rejeu.md` · 64 notes écartées comme série ou navigation

> Le navire d'OpenAI paie chaque question au tirant d'eau, c'est-à-dire au degré n. Pour accoster sur l'île des bits, il faudrait payer chaque question booléenne aussi peu. Le bibliothécaire a fait le tour des ports qui groupent les passages. Tous font payer le tirant d'eau, ou le nombre de marchandises, ou exigent un navire de forme spéciale. Un seul port groupe vraiment gratuitement (Uhlig), mais seulement pour les navires les plus gros qui existent.  Le récif qu'on croyait sur la route, Hrubeš, n'en est pas un : il ne bloque que les navires parfaitement multilinéaires, et il est trop loin pour gêner à cette échelle.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Famille 115 · Tirer et compter des tableaux à marges imposées · `openai-math-115.md` | 3 - Veille OpenAI Math | 0.567 | 3.02 | 93 | non lu |
| Famille 191 · De l’aire des triangles aux directions d’un tore · `openai-math-191.md` | 3 - Veille OpenAI Math | 0.549 | 2.51 | 379 | non lu |
| Famille 110 · Déplacer des serveurs en ligne et vérifier la fermeture d’un cycle de parité · `openai-math-110.md` | 3 - Veille OpenAI Math | 0.546 | 2.44 | 143 | non lu |
| Combien de portes faut-il pour compiler des permissions sur un hypergraphe ? · `2026-12-16-cout-exact-compilation-permissions.md` | 2 - Constatations du laboratoire | 0.544 | 2.38 | 96 | non lu |
| Famille 284 · Combien de lectures faut-il pour trouver un mot manquant ? · `openai-math-284.md` | 3 - Veille OpenAI Math | 0.541 | 2.30 | 279 | non lu |
| Famille 141 · Compter les mots du bord qui n’ont aucun prolongement · `openai-math-141.md` | 3 - Veille OpenAI Math | 0.541 | 2.28 | 75 | non lu |
| Famille 120 · Trouver un couplage maximum ou satisfaire des degrés imposés · `openai-math-120.md` | 3 - Veille OpenAI Math | 0.533 | 2.06 | 49 | non lu |
| Famille 259 · Un même groupe peut avoir deux coûts d’action différents · `openai-math-259.md` | 3 - Veille OpenAI Math | 0.532 | 2.03 | 301 | non lu |

## Blocage · Des horaires qui ne peuplent pas toutes les étiquettes peuvent-ils faire baisser l’exposant du comptage par interpolation ?

`2 - Constatations du laboratoire/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md` · 63 notes écartées comme série ou navigation

> On a un petit nombre d’objets, et on mesure entre eux un grand nombre de différences, une par critère. On voudrait que presque toutes les paires d’objets soient « proches », c’est-à-dire différentes sur peu de critères, parce que chaque paire éloignée coûte une mesure. Mais une règle d’équilibre impose que, sur chaque critère, les objets se répartissent en beaucoup de classes : deux objets pris au hasard diffèrent donc sur la plupart des critères. On pensait qu’en multipliant les critères on pouvait rendre négligeable la part des paires coûteuses. Un théorème de géométrie dit que non : dès que les distances viennent d’un comptage de différences, on trouve toujours deux grands groupes d’objets très éloignés l’un de l’autre, et l’écart entre eux ne dépend que du nombre d’objets, pas du nombre de critères. Il manque la version fine de ce théorème, qui dirait combien d’objets restent éloignés quand on demande un écart plus grand.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Famille 166 · Combien de distances différentes impose un ensemble de points ? · `openai-math-166.md` | 3 - Veille OpenAI Math | 0.635 | 3.29 | 149 | non lu |
| Famille 167 · Distances distinctes depuis un point et paires à distance un · `openai-math-167.md` | 3 - Veille OpenAI Math | 0.632 | 3.20 | 379 | non lu |
| Famille 344 · Reconnaître une géométrie par la distance que minimisent ses géodésiques · `openai-math-344.md` | 3 - Veille OpenAI Math | 0.604 | 2.50 | 326 | non lu |
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.602 | 2.44 | 167 | non lu |
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.598 | 2.36 | 240 | non lu |
| Séparer des copies incohérentes · Combien de valeurs faut-il garder pour un certificat de faible degré ? · `2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees.md` | 2 - Constatations du laboratoire | 0.596 | 2.31 | 60 | non lu |
| Quand une heuristique sur les tables uniformes permet-elle d’approcher la taille minimale d’un circuit ? · `veille-hirahara-2018.md` | 4 - Dépôts extérieurs | 0.594 | 2.24 | 81 | non lu |
| L'objet manquant · Garder « il existe », c'est additionner sans cumuler, et alors rien ne s'amplifie · `2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md` | 2 - Constatations du laboratoire | 0.589 | 2.13 | 36 | non lu |

## Blocage · Pourquoi ne sait-on pas montrer que le degré de la 3-coloration des Mycielski généralisés croît sur 𝔽_p, et quel ingrédient manque ?

`2 - Constatations du laboratoire/2026-12-08-blocage-relever-les-pas-vers-les-couleurs.md` · 55 notes écartées comme série ou navigation

> Pour prouver qu'un raisonnement doit être long, on construit un « faux monde » qui trompe tout raisonnement court. Ici, le faux monde doit dire comment colorier chaque petit morceau du graphe, de façon que les morceaux voisins s'accordent. Les flèches « monte » et « descend » s'accordent facilement. Les couleurs, non : en les déduisant des flèches, deux morceaux éloignés se mettent à dépendre l'un de l'autre. Il manque une recette qui garde les morceaux lointains vraiment indépendants. Les probabilistes savent qu'une telle recette n'existe pas avec de vraies probabilités. Mais notre faux monde a le droit d'utiliser des « probabilités » négatives, et c'est peut-être là que la porte s'ouvre.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Deux lectures et des chaînes d’implications · Réserver des variables avant d’attribuer les clauses · `2026-12-15-deux-lectures-et-chaines-implication.md` | 2 - Constatations du laboratoire | 0.591 | 2.53 | 157 | non lu |
| Famille 170 · Quand un graphe doit contenir une clique ou un grand ensemble indépendant · `openai-math-170.md` | 3 - Veille OpenAI Math | 0.588 | 2.44 | 80 | non lu |
| Résolution · Peut-on démontrer efficacement qu'une formule tirée au hasard n'a pas de preuve courte ? · `2026-12-11-resolution-barriere-de-pich-et-santhanam.md` | 2 - Constatations du laboratoire | 0.581 | 2.27 | 48 | non lu |
| Sous quelles formes peut-on poser P contre NP, et que demande chacune de construire ? · `2026-11-29-formes-de-p-contre-np.md` | 2 - Constatations du laboratoire | 0.578 | 2.17 | 250 | non lu |
| Résolution · Peut-on démontrer le théorème PCP sans polynômes de bas degré, en amplifiant pas à pas l’écart d’un problème de contraintes ? · `2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md` | 2 - Constatations du laboratoire | 0.576 | 2.14 | 155 | non lu |
| Demi-clique · combien de coupures les graphes incomparables imposent-ils ? · `2026-12-19-demi-clique-partitions-ordonnees.md` | 2 - Constatations du laboratoire | 0.574 | 2.08 | 630 | non lu |
| Deux lampes à fixer, deux voisines à retenir · `2026-11-28-deux-voisins-apres-coupure.md` | 2 - Constatations du laboratoire | 0.574 | 2.07 | 262 | non lu |
| La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ? · `veille-liu-pass-2020.md` | 4 - Dépôts extérieurs | 0.572 | 2.04 | 375 | non lu |

## Blocage · Hors du schéma par horaires, jusqu’où peut descendre un comptage de 3-SAT par évaluation point par point ?

`2 - Constatations du laboratoire/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n.md` · 101 notes écartées comme série ou navigation

> On a une grille de nombres qui change au fil d’étapes numérotées, chaque case suivant une courbe simple. Au départ la grille est la plus simple possible : des uns sur la diagonale, des zéros ailleurs. À chaque étape, on voudrait que la grille soit presque vide : quelques cases autorisées, différentes d’une étape à l’autre, plus un résidu qu’on peut résumer en peu de nombres. On sait prouver que ce résidu ne peut pas être minuscule à toutes les étapes, mais la preuve fait comme si l’on pouvait écrire n’importe quoi dans les cases autorisées. Or ces cases suivent elles aussi des courbes simples. Il manque un argument qui se serve de cette contrainte, ou au contraire une grille qui en profite pour avoir un résidu bien plus petit que prévu.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.628 | 2.86 | 105 | non lu |
| Une logique peut-elle confondre, sur un cercle de lampes, une formule sans solution et une formule qui en a ? · `2026-11-29-la-forme-logique-sur-les-cercles.md` | 2 - Constatations du laboratoire | 0.620 | 2.64 | 488 | non lu |
| Le routage et le contour du cycle 74 passent-ils le contrôle depuis une formule brute ? · `2026-11-29-contre-audit-du-contour-et-des-croisements.md` | 2 - Constatations du laboratoire | 0.616 | 2.53 | 114 | non lu |
| Sans ordre, jusqu’où une logique confond-elle un système de parités sans solution et son jumeau ? · `2026-11-29-les-grilles-de-parites-et-la-forme-logique.md` | 2 - Constatations du laboratoire | 0.604 | 2.19 | 421 | non lu |
| Sous quelles formes peut-on poser P contre NP, et que demande chacune de construire ? · `2026-11-29-formes-de-p-contre-np.md` | 2 - Constatations du laboratoire | 0.603 | 2.17 | 324 | non lu |
| Famille 170 · Quand un graphe doit contenir une clique ou un grand ensemble indépendant · `openai-math-170.md` | 3 - Veille OpenAI Math | 0.602 | 2.13 | 89 | non lu |
| Un cercle caché se reconnaît aux deux signes de ses fenêtres · `2026-11-28-cercle-cache-paire-signee.md` | 2 - Constatations du laboratoire | 0.599 | 2.05 | 312 | non lu |
| Famille 189 · Quand un cycle ou une clique devient inévitable · `openai-math-189.md` | 3 - Veille OpenAI Math | 0.596 | 1.95 | 144 | non lu |

## Blocage · Entre n^{2/3} et n/√log n, quel argument peut encore trancher ?

`2 - Constatations du laboratoire/2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee.md` · 94 notes écartées comme série ou navigation

> On a une grille de nombres qui change au fil d’étapes numérotées, chaque case suivant une courbe simple. Au départ la grille est la plus rigide possible. À chaque étape on voudrait qu’elle soit presque vide, à quelques cases permises près, qui changent d’une étape à l’autre. Le cycle 95 a montré que cela coûte cher, en comptant combien de fois une certaine quantité, calculée sur un choix de lignes, est forcée de s’annuler : une courbe simple ne peut pas s’annuler trop souvent. Ce cadrage montre que ce compte est à bout. Si l’on range les variables en plans parallèles et qu’on tourne la direction des plans d’une étape à l’autre, tous les choix de lignes passent le compte en même temps. Il faut donc soit une quantité plus fine à compter, soit construire pour de bon la grille que le compte laisse passer.

| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |
|---|---|---|---|---|---|
| Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ? · `2026-11-29-compter-sur-le-cercle-sans-croisement.md` | 2 - Constatations du laboratoire | 0.688 | 3.83 | 213 | non lu |
| Le routage et le contour du cycle 74 passent-ils le contrôle depuis une formule brute ? · `2026-11-29-contre-audit-du-contour-et-des-croisements.md` | 2 - Constatations du laboratoire | 0.652 | 2.93 | 330 | non lu |
| Les 256 combinaisons du cercle : trouver un réglage et les compter tous · `2026-11-28-blocs-disjoints-trouver-et-compter.md` | 2 - Constatations du laboratoire | 0.641 | 2.65 | 198 | non lu |
| Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ? · `2026-11-29-compter-sur-le-cercle-est-difficile.md` | 2 - Constatations du laboratoire | 0.637 | 2.56 | 366 | non lu |
| Un cercle caché se reconnaît aux deux signes de ses fenêtres · `2026-11-28-cercle-cache-paire-signee.md` | 2 - Constatations du laboratoire | 0.637 | 2.56 | 515 | non lu |
| Une logique peut-elle confondre, sur un cercle de lampes, une formule sans solution et une formule qui en a ? · `2026-11-29-la-forme-logique-sur-les-cercles.md` | 2 - Constatations du laboratoire | 0.636 | 2.53 | 414 | non lu |
| Quatre règles toutes reliées : quels groupes faut-il vraiment tester ? · `2026-11-28-quatre-regles-et-deux-lampes-communes.md` | 2 - Constatations du laboratoire | 0.620 | 2.14 | 466 | non lu |
| Le trio qui distingue deux cercles de six lampes · `2026-11-28-cercle-et-trio-de-regles.md` | 2 - Constatations du laboratoire | 0.619 | 2.11 | 342 | non lu |
