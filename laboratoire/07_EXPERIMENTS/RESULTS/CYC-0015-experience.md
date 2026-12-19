# CYC-0015 · Compter les classes complètes et contrôler les circuits

**Expérience de la direction, 28 novembre 2026.** Depuis la racine du projet, les deux commandes suivantes produisent les sorties archivées.
 
```sh
python3 -B laboratoire/07_EXPERIMENTS/masses_profils_mixtes.py
python3 -B laboratoire/07_EXPERIMENTS/classes_additives_profils.py
```

**Un cas où la réciproque échoue sur de vrais circuits.** À n=4, k=1 et m=4, la somme des distances vaut (335+387)/3406=361/1703<1/4 et les classes complètes portent seulement 380/1703 de la masse. Elles contiennent 760·4 fonctions sur 13 624. Le seuil suffisant de 7/8 de B et C n’est donc pas nécessaire pour les boules de circuits en général. Le budget m=4 est hors de la formule m=⌊2^(βn)/(cn)⌋−n−1 à cette longueur. Cette expérience porte sur la réciproque du critère local. Elle ne donne aucune bonne longueur du calendrier asymptotique.

| n | m | Fonctions distinctes | Classes complètes | Masse complète | TV₁ | TV₂ |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 70 | 0 | 0 | 27/70 | 1/2 |
| 4 | 2 | 526 | 16 | 32/263 | 143/526 | 199/526 |
| 4 | 3 | 3 000 | 106 | 53/375 | 131/750 | 31/150 |
| 4 | 4 | 13 624 | 760 | 380/1703 | 335/3406 | 387/3406 |
| 6 | 1 | 164 | 0 | 0 | 107/164 | 3/4 |
| 6 | 2 | 2 444 | 0 | 0 | 1425/2444 | 1705/2444 |

Chaque état de l’énumération sur quatre variables mémorise les tables disponibles sur tous les fils. À l’étape suivante on forme les seize opérations binaires de chaque paire, y compris deux lectures du même fil. Les seize polynômes binaires incluent les opérations dans les deux ordres. Les DAG permettant un ordre topologique, l’induction atteint chaque circuit de la taille indiquée. Une porte qui redonne une table déjà disponible peut être remplacée par ce fil. Deux états avec le même ensemble de tables ont les mêmes continuations grâce au partage libre. Les sorties sont aussi ajoutées aux budgets précédents par accumulation. À six variables, la construction spécialisée à deux portes reprend l’énumération déjà vérifiée à l’ouverture.

Pour chaque table F, on calcule le profil p par transformation de Möbius, puis on forme la clé F⊕q(p). Deux tables de même clé appartiennent à la même classe additive et une classe complète contient 4ᵏ tables. Le calcul compare séparément les deux distances sur la population entière avec celles du résidu multipliées par 1−λ. Le regroupement des classes par leur occupation figure dans la sortie brute. [Programme](../classes_additives_profils.py) · [Résultats bruts](CYC-0015-classes.txt) · [Contrôles d’ouverture](CYC-0015-ouverture.txt)

**Construction en croissance.** Sur deux champs de d bits, le programme synthétise le graphe b=f(a) de chaque application essayée. Il évalue le circuit sur les M² couples pour M=2ᵈ, compare les graphes à leurs tables et vérifie le profil après ajout d’une correction. Le contrôle couvre les quatre applications à M=2, les 256 à M=4 et trois témoins à M=16, dont une application constante avec la même feuille réutilisée partout. Le graphe coûte 5M−6 portes et l’ajout d’une correction coûte au plus k+3. L’injectivité pour tout M et l’ordre asymptotique des effectifs demandent la démonstration sur papier.

**Longueur admissible n=52.** Pour les 38 paires de la construction de B, le programme choisit effectivement les trois types de coordonnées de la correction, 38 paires non lues, un terme linéaire et une constante. Le circuit construit utilise 104 portes, et l’extraction retrouve le profil demandé. Le nombre garanti de fonctions distinctes dans chaque fibre vaut au moins 106 ∑_{j=0}^{38} binom(1301,j), compris entre 2²⁵⁰ et 2²⁵¹. Ce nombre résulte de l’injectivité des coefficients du polynôme, vérifiable sur papier. Le programme ne dénombre pas E₁₀₄. [Circuit et calcul entier](../classes_additives_profils.py) · [Sortie brute](CYC-0015-classes.txt)
