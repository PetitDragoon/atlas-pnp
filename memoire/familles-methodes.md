# Vocabulaire des transferts : familles de méthodes et sphères mathématiques

Ce vocabulaire est commun aux fiches de blocage (« Ce qui manquait », « Ce qui débloquerait ») et aux fiches de résolution ou de méthode (« Ce qui a débloqué »). Écrire un manque et un déblocage avec les mêmes mots permet à la recherche par le sens et à l’atelier des ponts de les rapprocher. Voir le [modèle de fiche de résolution](modele-fiche-resolution.md) et le [modèle de fiche de blocage](modele-fiche-blocage.md).

Règle : nommer une ou deux familles, la sphère de départ et la sphère d’accueil avec les libellés ci-dessous, puis décrire la forme de l’obstacle en mots simples. Un terme absent de ces tables s’ajoute ici d’abord, avec sa définition, avant d’être employé dans une fiche.

## Familles de méthodes

Les quinze premières viennent de la table proposée le 29 novembre 2026. Les trois dernières sont ajoutées parce qu’elles décrivent des déblocages fréquents que les quinze premières ne nomment pas.

| Famille | Ce que fait la méthode | Forme d’obstacle qu’elle lève, en mots simples |
|---|---|---|
| décomposition | Couper le problème en sous-problèmes plus petits ou indépendants | Le tout est trop gros pour être traité d’un bloc, mais ses morceaux interagissent peu |
| transformation | Changer de représentation : transformée, changement de variables, dualité | Dans la représentation actuelle, l’objet utile est caché ; dans une autre, il devient une quantité qu’on sait lire |
| réduction | Ramener le problème à un autre, déjà compris | On ne sait pas attaquer ce problème, mais on sait en traduire les instances dans un problème connu |
| construction | Exhiber l’objet : construction explicite, algorithme, preuve constructive | On sait qu’il faudrait un objet précis, mais aucun n’est donné |
| contradiction | Absurde, descente infinie, diagonalisation | On ne peut pas décrire tous les cas, mais on peut montrer qu’un contre-exemple minimal ne peut pas exister |
| invariants | Trouver une quantité conservée : algébrique, topologique, énergétique | Il faut montrer qu’un état est inaccessible, alors qu’on ne peut pas suivre tous les chemins |
| optimisation | Gradient, programmation linéaire, relaxation | Le problème discret est dur, mais une version continue ou relâchée est traitable et proche |
| probabilités | Méthode probabiliste, concentration, randomisation | Il faut un objet qui existe en grand nombre, mais on ne sait en construire aucun |
| approximation | Perturbation, développement asymptotique, approximation | La quantité exacte est inaccessible, mais une quantité voisine contrôlée suffit |
| géométrisation | Représenter l’objet comme forme, espace ou graphe | La structure combinatoire est opaque, mais sa forme a des propriétés connues |
| algébrisation | Traduire en équations, polynômes ou structures algébriques | Les cas sont trop nombreux, mais ils obéissent tous à des identités qu’on peut manipuler |
| variations | Calcul des variations, principe d’action, extremum d’une fonctionnelle | La solution est inconnue, mais elle est l’optimum d’une quantité qu’on sait écrire |
| spectral | Valeurs propres, spectre d’opérateurs, analyse harmonique | Il faut mesurer une dispersion ou un mélange, et une matrice ou un opérateur la résume |
| combinatoire | Comptage, inclusion-exclusion, récurrences, arguments extrémaux | Il faut un nombre ou une borne, et les objets se comptent ou se comparent un à un |
| logique | Formalisation, théorie des modèles, preuve automatique, définissabilité | La difficulté tient à ce qu’un langage ou un système de preuve peut exprimer |
| local-global | Établir une propriété localement puis recoller | Chaque morceau est maîtrisé, mais on ne sait pas les assembler sans perte |
| flot et potentiel | Faire évoluer l’objet par une déformation où une quantité varie toujours dans le même sens | On ne voit pas la forme finale, mais une quantité qui ne fait que décroître force l’évolution vers elle |
| compacité et limite | Passer à une limite, extraire une sous-suite, utiliser un objet idéal | Chaque cas fini se traite, mais aucune borne n’est uniforme |

## Sphères mathématiques

Libellés des branches de départ et d’accueil. Une fiche peut nommer une sous-branche entre parenthèses, par exemple « géométrie et topologie (flot de Ricci) ».

| Sphère | Contenu indicatif |
|---|---|
| logique et preuve | Logique, théorie des modèles, théorie de la preuve, calculabilité |
| algèbre | Algèbre linéaire, groupes, anneaux, corps, Galois, algèbre commutative et homologique |
| analyse | Analyse réelle et complexe, mesure, analyse fonctionnelle, Fourier |
| combinatoire et graphes | Énumération, extrémal, Ramsey, graphes, hypergraphes, matroïdes |
| probabilités | Concentration, martingales, chaînes de Markov, graphes aléatoires |
| optimisation | Programmation linéaire et entière, convexité, polyèdres, dualité |
| complexité et algorithmes | Classes, réductions, circuits, preuves, aléa, métacomplexité |
| géométrie et topologie | Géométrie différentielle, riemannienne et algébrique, topologie, homologie |
| équations et dynamique | EDO, EDP, systèmes dynamiques, stabilité |
| calcul numérique | Analyse numérique, schémas, erreurs |
| information | Entropie, codes, complexité de Kolmogorov |
| physique mathématique | Mécanique, physique statistique, théorie des champs, renormalisation |
| théorie des nombres | Arithmétique, formes modulaires, courbes sur les corps finis |
