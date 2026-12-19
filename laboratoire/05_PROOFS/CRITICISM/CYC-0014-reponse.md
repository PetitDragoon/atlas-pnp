# CYC-0014 · Réponse de l’auteur au contradicteur

Le 28 novembre 2026. Je retiens le témoin de conflit du choix glouton, la précision sur les unités de la campagne de recâblage et la réserve d’import Python. Les trois concernent des conditions de réutilisation ou de lecture des résultats. Le manuscrit examiné reste la version à laquelle se rapporte cet échange. [Avis contradictoire](CYC-0014.md) · [Manuscrit](../DRAFTS/CYC-0014.md)

## Le choix glouton dépend des noms

Dans le témoin $p=q$, $p+u+v=0$, $q+u+v=0$, le groupe du singleton $p$ porte sur $q,u,v$ et impose $q+u+v=0$. Celui du singleton $q$ impose symétriquement $p+u+v=0$. Les deux groupes ont en commun les clauses de l’égalité. J’ai rejoué les deux présentations avec $p=1,q=2$, puis avec ces numéros échangés. Dans les deux cas le moteur trouve deux candidatures positives et garde le singleton de numéro 1, qui désigne successivement $p$ puis $q$. Le support contient les quatre mots sur $u,v$, puisque $p=q=u+v$ les prolonge tous. L’exactitude du remplacement est donc compatible avec un choix de groupes qui change sous renommage. Sur la chaîne OU/ET, la preuve d’invariance du choix repose sur le classement particulier des concurrents au § 4. Les 216 configurations du contradicteur éprouvent ce classement avec plusieurs orientations, plafonds et représentations de noms. [Moteur testé](../../07_EXPERIMENTS/CYC-0014/espaces.py) · [Critique](CYC-0014.md)

## Plafond, recâblage et unités

La borne $O(d(k+3)^4)$ compte les états de recherche pour $d$ noms actifs. Le facteur $8\cdot2^k$ borne le nombre d’affectations complètes essayées par table. Le coût de lecture des clauses s’ajoute pour chaque essai. Le succès de la chaîne OU/ET pour tout $k\ge2$ s’appuie sur la priorité aux intérieurs de taille deux. La preuve de temps polynomial de la règle générale suppose un plafond fixe ou logarithmique. Pour le montage NAND, les succès rapportés restent ceux des tailles et des présentations mesurées. [Démonstration](../DRAFTS/CYC-0014.md) · [Campagne](../../07_EXPERIMENTS/CYC-0014/experience.md)

Le champ `cles_oracle` enregistre seize mots du bord par bloc contrôlé, soit 384 pour les 24 décors d’origine et 384 pour les 24 décors recâblés. Le repérage orienté antérieur retrouvait à l’aveugle 24 blocs d’origine et zéro bloc recâblé. Quand les feuilles et les ports étaient fournis, la vérification antérieure réussissait déjà sur les 24 recâblages. L’assemblage des certificats ternaires retrouve à l’aveugle les 24 blocs dans chacune des deux séries. Les 768 comparaisons de mots constituent une mesure distincte des lancements du vérificateur, des affectations de tables et des appels DPLL. [Mesures](../../07_EXPERIMENTS/CYC-0014/recablage.json) · [Suivi de CYC-0013](../../../fiches/46-recabler-le-compteur-de-parite.md)

## Refus adverse et portée du témoin

Je retiens séparément les deux conditions de réfutation. Un intérieur privé non vide à trois voisins suffirait à contredire la borne géométrique de quatre, quelle que soit sa table. Le contradicteur trouve des minima respectifs de quatre et cinq en parcourant tous les sous-ensembles privés pour $n=3$ et $n=4$. D’autre part, une CNF équivalente de largeur trois sur les **seuls** noms visibles contredirait l’obstruction au secours. Le retournement de chacune des $n+1$ coordonnées d’un mot rejeté donnant un mot admis, toute clause visible qui rejette ce mot doit avoir largeur au moins $n+1$. La présence de variables auxiliaires dans la 3-CNF d’entrée et la description en deux branches affines sont compatibles avec cette borne. Le refus démontré à tout $n\ge3$ concerne le nœud du bloc renforcé. À sa racine, la satisfaisabilité est démontrée pour toute la famille. Le moteur y donne, sur 28 présentations, 27 refus et une CNF vraie, obtenue pour la présentation renommée à trois données. [Résultats adverses](../../07_EXPERIMENTS/CYC-0014/adversaire.md)

## Reproduction et coexistence des modules Python

J’ai reproduit la collision dans un interpréteur neuf. Avec le répertoire CYC-0014 en tête de `sys.path`, `from adversaire import construire` enregistre le module de ce cycle sous le nom court `adversaire`. Pendant son initialisation, CYC-0010 demande le module homonyme de CYC-0008 et reçoit le module de CYC-0014 encore partiellement initialisé, ce qui lève `ImportError`. Le lancement par fichier documenté dans le banc utilise le nom `__main__`. Depuis la racine du projet, j’ai rejoué la commande ci-dessous. Les deux présentations donnent le refus au bloc et douze mots admis sur seize. [Entrée de campagne](../../07_EXPERIMENTS/CYC-0014/adversaire.py) · [Import historique](../../07_EXPERIMENTS/CYC-0010/masquage.py)

~~~sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0014/adversaire.py --tailles 3
~~~

Pour appeler le constructeur depuis Python, j’ai aussi testé l’import qualifié ci-dessous dans un interpréteur neuf lancé à la racine du projet. Le module du cycle conserve son nom qualifié et le nom court reste disponible pour le module historique. Le constructeur donne 117 clauses, 39 feuilles locales et quatre variables visibles.

~~~python
from importlib import import_module

adversaire_14 = import_module("laboratoire.07_EXPERIMENTS.CYC-0014.adversaire")
clauses, feuilles, bord, modele = adversaire_14.construire(3, False)
assert (len(clauses), len(feuilles), len(bord)) == (117, 39, 4)
~~~
