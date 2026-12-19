---
aliases:
  - "Quels masques suffisent à apparier la boule à quatre entrées ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-couplage-par-masques-cubiques.md"
---

# Quels masques suffisent à apparier la boule à quatre entrées ?

Statut — Contrôle exhaustif fini avec certificats. La borne en proportion dans le calendrier de C-208 reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — biais cubique, couplage biparti, couverture de sommets, huit mintermes, corrections à deux portes, boule entière  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Combien de fonctions restent sans partenaire de signe opposé si seules les trois premières entrées peuvent intervenir dans la correction ?** Chaque correction admise relie deux fonctions de signes opposés qui respectent toutes deux le budget. À quatre entrées et quatre portes, les masques impairs calculables en deux portes au plus donnent au maximum 5 264 paires et laissent 3 096 fonctions seules. Une couverture de sommets de même taille que le couplage certifie ce maximum.

**Comment apparier des fonctions de bits cubiques opposés avec des masques sur trois entrées ?** Un masque dont la table à huit bits est de poids impair change le coefficient x₁x₂x₃. Chaque arête interne à la boule d’un couplage annule une fonction de chaque bit. Le reste majore le déséquilibre absolu.

**Quelle limite atteint le couplage quand on utilise les 64 masques impairs réalisables en deux portes ?** À n = m = 4, il atteint 5 264 paires parmi 13 624 fonctions et en laisse 3 096. Des couvertures d’arêtes de même cardinal certifient l’optimalité pour ces masques.

## En mots simples

On veut associer à chaque fonction une fonction de signe opposé sans dépasser le budget. Dans l’exemple étudié, chaque changement modifie de la même façon les deux moitiés de la table, si bien que leur différence reste fixe. Dans chaque groupe, on construit des paires sans réutiliser de fonction. Pour prouver qu’on a atteint le maximum, on marque autant de fonctions qu’il y a de paires et on vérifie que toute liaison possible touche une marque. Il reste à savoir quel poids ont les groupes mal appariés quand le nombre d’entrées augmente.

## Ce qui a débloqué

- **Familles** — décomposition, optimisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Séparer les fonctions en classes de même signature et mesurer la partie qu’un couplage laisse découverte dans chacune.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Calculer un couplage par chemins augmentants et le certifier par une couverture de sommets de même taille. — ancrage : « Dans chaque classe, le calcul énumère ses arêtes, construit un couplage par chemins augmentants et vérifie une couverture de toutes les arêtes de même cardinal. »
- **Hypothèse qui rend l’outil applicable** — Les corrections portent sur trois entrées, ont un poids impair et relient deux fonctions du budget. — ancrage : « Relier F à F⊕g lorsque g dépend des trois premières entrées, possède une table à huit bits de poids impair et que les deux extrémités appartiennent à la boule. »
- **Forme d’obstacle levé** — Borner l’écart d’effectifs entre les deux signes en comptant les fonctions qui n’ont pas été appariées. — ancrage : « Si M arêtes ont des extrémités deux à deux distinctes, le déséquilibre |A₀−A₁| est au plus A−2M. »
- **Ce que l’outil ne donne pas** — Le décompte certifié porte sur un budget fini hors calendrier. Chaque correction locale conserve la classe de la fonction.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Test pour la confrontation de CYC-0022.** Travailler dans Eₘ(n), l’ensemble des fonctions distinctes de n entrées réalisables avec au plus m portes binaires générales. Poser t(F)=[x₁x₂x₃]F, A=|Eₘ(n)|, k=⌊(n−2)/2⌋. Relier F à F⊕g lorsque g dépend des trois premières entrées, possède une table à huit bits de poids impair et que les deux extrémités appartiennent à la boule. La parité de la table de g vaut son coefficient cubique, donc chaque arête retourne t. Si M arêtes ont des extrémités deux à deux distinctes, le déséquilibre |A₀−A₁| est au plus A−2M. Pour établir C-208 par ce moyen, il suffirait de prouver A−2M≤A/(4√k) aux longueurs et budgets de la conjecture. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md) · [[2 - Constatations du laboratoire/2026-11-28-biais-cubique-et-paires|Appariement initial]]

**Expérience.** À n=m=4, la table de F comporte deux octets u et v, pour x₄=0 et x₄=1. Ajouter g transforme (u,v) en (u⊕g,v⊕g). La signature u⊕v est fixe. Les 13 624 fonctions occupent 232 classes de signatures distinctes. Dans chaque classe, le calcul énumère ses arêtes, construit un couplage par chemins augmentants et vérifie une couverture de toutes les arêtes de même cardinal. Une couverture doit contenir au moins un sommet de chaque arête d’un couplage, ce qui certifie le maximum. [Programme de production et de vérification](../../../laboratoire/07_EXPERIMENTS/couplage_masques_cubiques.py) · [Certificats par classe, listes de masques, paires et couvertures](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-couplages.json)

| Masques admis pour g | Nombre de masques | Paires maximum | Fonctions restantes |
|---|---:|---:|---:|
| x₁x₂x₃ | 1 | 3 022 | 7 580 |
| Indicatrices des huit affectations des trois entrées | 8 | 5 024 | 3 576 |
| Toutes les fonctions impaires de E₂(3), où « impaire » signifie de poids de table impair | 64 | 5 264 | 3 096 |

Les trois familles ont un surcoût maximal de trois portes pour calculer F⊕g à partir de F. On conserve chaque partenaire qui possède lui-même un circuit dans le budget initial m. Le seuil suffisant laisse ici 3 406 fonctions non appariées. Les huit mintermes manquent le seuil de 170. La troisième famille le respecte avec une marge de 310 et sature la fibre de bit un. Ce témoin réfute l’idée que les huit mintermes atteignent toujours le seuil d’appariement lorsque le premier biais le respecte. Il concerne un budget fini hors calendrier. Une réévaluation asymptotique requiert la masse relative des classes pour des longueurs du calendrier. [Effectifs initiaux des fibres](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-frontiere.txt)

**Critère de décision pour la suite.** Pour tout n≥4, écrire une entrée (x,z) avec x sur trois bits. Une classe de modifications de F par des fonctions de x est déterminée par R(x,z)=F(x,z)⊕F(x,0). Une fois R fixé, l’octet u=F(·,0) détermine F tout entière. La boule occupe un sous-ensemble de ces 256 octets, quel que soit n. Dans la classe R, compter a₀(R) et a₁(R), les octets occupés de parité paire et impaire. Toute correction locale reste dans la classe. Même en autorisant les 128 corrections impaires de trois entrées, au moins |a₀(R)−a₁(R)| fonctions y restent seules. Avec les 128 corrections le graphe de chaque classe est biparti complet, et ce minimum est atteint. La somme de ces minima vaut 3 096 au point vérifié.

Avec les 64 corrections à deux portes, le prochain calcul peut donc distinguer deux difficultés : le déséquilibre inévitable des classes et les paires supplémentaires perdues faute d’arêtes. Pour chaque forme d’occupation de 256 octets, on peut vérifier ou produire une obstruction par une couverture ou un ensemble ayant trop peu de voisins. Il reste à contrôler la **fréquence pondérée par le nombre de fonctions** des formes déficientes dans Eₘ(n) au calendrier. Si même l’appariement complet dans chaque classe laisse trop de fonctions, les déséquilibres signés de classes différentes pourraient encore se compenser. [Hall, article original sur les représentants distincts](https://doi.org/10.1112/jlms/s1-10.37.26)

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 11).** Dans la troisième question, « des couvertures d'arêtes de même cardinal » est inexact. Le certificat d'optimalité est une **couverture par sommets** : un ensemble de fonctions qui rencontre chaque arête, de même cardinal que le couplage, comme le disent « Outil » et l'« Expérience » (« une couverture de toutes les arêtes »). Par le théorème de König, en graphe biparti, son existence prouve que le couplage est maximum [de mémoire]. Les chiffres sont inchangés.

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-11-28-biais-cubique-et-paires|Que reste-t-il du biais cubique après appariement des fonctions ?]] (compare les couplages de même surcoût au masque unique de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-couplage-par-masques-cubiques.md`](../../../fiches/2026-11-28-couplage-par-masques-cubiques.md)
