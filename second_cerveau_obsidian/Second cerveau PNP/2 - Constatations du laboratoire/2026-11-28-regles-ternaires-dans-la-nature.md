---
aliases:
  - "Des clauses de trois dans la glace, le vivant et les étoiles"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-regles-ternaires-dans-la-nature.md"
---

# Des clauses de trois dans la glace, le vivant et les étoiles

Statut — Veille scientifique, deux témoins mathématiques finis contrôlés sur les modèles décrits.  
Relevé — 2026-11-28  
Mots-clés — 3-SAT, glace Ih, pollen, ségrégation mendélienne, empilement, quartets phylogénétiques, météorite de Murchison, parité stellaire, damans  
Concepts — modele, decision, coupure, verification, compression
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment savoir si des choix qui respectent le total imposé sur le bord peuvent se prolonger aux deux sites qui le partagent ?** On examine les deux valeurs de la liaison intérieure en imposant le quota propre à chaque site. Parmi les vingt configurations de bord dont le total est correct, dix-huit se prolongent. Les deux autres concentrent trois protons proches du même côté.

**Quelle clause ternaire décrit les transmissions de pigmentation possibles chez le pois dans le modèle étudié ?** Si seul le locus A ségrège, que le pigment est dominant et que les autres facteurs fonctionnent, deux parents blancs ne peuvent avoir un descendant pigmenté. Pour les phénotypes P, Q et E, la clause P ∨ Q ∨ ¬E admet exactement les sept autres combinaisons.

**Pourquoi une parité compatible ne suffit-elle pas à établir un couplage de trois modes stellaires ?** Le modèle exige un nombre pair de modes impairs par réflexion équatoriale. La parité écarte des triplets, mais une résonance et les autres règles de sélection doivent encore être vérifiées.

## En mots simples

Deux sites voisins partagent une liaison dont la valeur est cachée. Le total observé autour des deux sites peut être correct alors que trop de protons sont déjà proches du même site. Il suffit d’essayer les deux orientations de la liaison commune pour savoir si les deux sites peuvent respecter leur quota. Deux répartitions pourtant équilibrées sur l’ensemble sont ainsi écartées. Pour prolonger une répartition à tout le cristal, il faudrait aussi tenir compte des sites voisins.

## Ce qui a débloqué

- **Familles** — combinatoire, local-global
- **Sphère de départ** — physique mathématique
- **Transformation** — Pour le témoin du cristal, coder la proximité du proton sur chaque liaison par un bit et chercher un prolongement commun aux deux sites.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Fixer le bord et tester les valeurs de la liaison cachée entre les deux oxygènes. — ancrage : « Pour deux oxygènes voisins, fixer les six liaisons extérieures et cacher la liaison commune. »
- **Hypothèse qui rend l’outil applicable** — Chaque oxygène du modèle sans défaut impose un quota de deux protons proches. — ancrage : « Autour de chaque oxygène, deux des quatre protons sont proches. »
- **Forme d’obstacle levé** — Un total correct peut masquer un excès sur un seul des deux sites. — ancrage : « Les choix 000|111 et 111|000 sur les deux groupes de trois imposeraient à un seul côté trois protons déjà proches. »
- **Ce que l’outil ne donne pas** — Le calcul porte sur deux oxygènes voisins.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Une clause de trois littéraux élimine une combinaison parmi huit sur trois bits distincts. Pour rechercher ce mécanisme dans la nature, il faut préciser ce qu’un bit observe, ce qui rend la combinaison inadmissible et comment le même bit intervient dans plusieurs contraintes. La coloration du pois donne une clause unique. La glace et la méiose donnent le même ensemble de huit clauses. Les quartets phylogénétiques permettent de tester une difficulté globale déjà caractérisée en complexité.

## Une seule clause chez le pois

Considérons une lignée dans laquelle seul le locus A ségrège pour la pigmentation, avec présence de pigment dominante et les autres facteurs fonctionnels. Notons P, Q et E les états pigmentés des deux parents et du descendant. Deux parents blancs aa ne transmettent que a. Deux parents pigmentés hétérozygotes peuvent donner un descendant blanc. Avec un parent de chaque couleur, les deux issues sont possibles. Les sept combinaisons admises ont pour description exacte P ∨ Q ∨ ¬E. La relation exprime une possibilité de transmission pour des génotypes compatibles avec les trois couleurs. Elle ne donne aucune fréquence de descendance. D’autres loci, dont A2, interviennent dans la pigmentation et limitent la portée de l’exemple. [Hellens et al.](https://doi.org/10.1371/journal.pone.0013230)

## La glace et le pollen obéissent à la même règle locale

Dans le modèle de glace Ih sans défaut, chaque liaison O–O porte un proton proche de l’un de ses deux oxygènes. Autour de chaque oxygène, deux des quatre protons sont proches. En codant « proche » par 1, chacun des quatre triplets de liaisons doit contenir à la fois un 1 et un 0. Pour chaque triplet i,j,k on écrit (xᵢ ∨ xⱼ ∨ xₖ) et (¬xᵢ ∨ ¬xⱼ ∨ ¬xₖ). Les huit clauses sont équivalentes à « exactement deux sur quatre ». Les valeurs locales de la liaison partagée sont opposées chez ses deux oxygènes. Sur un graphe fermé de degré quatre, l’orientation d’un parcours eulérien dans chaque composante fournit une configuration idéale. Le réseau, les orientations fixées et les défauts physiques changent la question à décider. [Pauling](https://doi.org/10.1021/ja01315a102) · [Diffraction neutronique sur glace lourde](https://doi.org/10.1103/PhysRev.75.1348)

Pour deux oxygènes voisins, fixer les six liaisons extérieures et cacher la liaison commune. Trois protons proches sur les six extérieurs sont nécessaires, puisqu’un quatrième se trouve sur la liaison commune. Parmi les vingt configurations ayant ce total, seules dix-huit se prolongent. Les choix 000|111 et 111|000 sur les deux groupes de trois imposeraient à un seul côté trois protons déjà proches. Cette expérience mesure la possibilité de prolonger le bord au bloc de deux oxygènes. Un prolongement à un cristal entier dépendrait aussi des sites environnants. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Travail antérieur sur le support projeté]]

Les quatre grains de pollen issus d’une méiose ordinaire chez un parent hétérozygote satisfont aussi « deux sur quatre » à un marqueur biallélique, en l’absence de conversion et d’erreur de lecture. Trois grains portant le même allèle suffisent à contredire cette répartition, quelle que soit la valeur du quatrième. Chez Arabidopsis, Sun et ses collègues ont observé 186 tétrades à trois grains fluorescents et un non fluorescent sur 1 054 024 tétrades. Les auteurs ont compté séparément le sens de la déviation et discuté les causes alternatives. La règle locale permet ici de signaler une exception observée. Les liens entre tétrades diffèrent de ceux du cristal. [Sun et al., tableau 2](https://doi.org/10.1371/journal.pgen.1002968)

## Des incompatibilités phylogénétiques invisibles deux à deux

Dans un arbre évolutif binaire non enraciné, quatre espèces distinctes ont une des trois topologies AB|CD, AC|BD ou AD|BC. « Exactement une » se code par une clause ternaire positive et trois clauses binaires négatives. Quand plusieurs quartets portent sur des espèces communes, il faut encore qu’un même arbre les affiche tous. Plusieurs arbres témoins peuvent convenir. Le théorème 1 de Steel donne la NP-complétude de cette question d’existence pour des listes arbitraires de quartets résolus. Les observations biologiques permettent de proposer les quartets, avec une incertitude propre à cette étape. [Steel, théorème 1](https://doi.org/10.1007/BF02618470) · [Inférence de quartets à partir de données biologiques](https://doi.org/10.1093/bioinformatics/btu530)

Prenons cinq espèces abstraites A, B, X, Y et Z. Les demandes AX|YB, AY|ZB et AZ|XB imposent, le long du chemin de A vers B, que X précède Y, que Y précède Z et que Z précède X. Ces trois ordres sont incompatibles. Le contrôle ci-dessous examine les quinze arbres binaires non enracinés à cinq feuilles étiquetées. Chacun est déterminé par deux paires disjointes de feuilles sœurs, la cinquième feuille se rattachant au milieu. Un quartet donné est affiché si au moins une de ses deux paires est l’une des paires sœurs de l’arbre à cinq feuilles. Chacune des trois demandes prises par deux admet exactement un arbre. Prises ensemble, elles n’en admettent aucun. Varier le nombre d’espèces et la densité des quartets permettrait de mesurer à partir de quand un test local manque les incompatibilités.

## Trois autres phénomènes à explorer

- **Grains présolaires.** Daulton et ses collègues ont observé des empilements de carbure de silicium cubiques et hexagonaux dans des grains de la météorite de Murchison. Dans un domaine où les positions de couche sont A, B et C, coder un pas cyclique A→B→C→A par 1 et le pas inverse par 0. Sur trois couches, l’environnement central est hexagonal quand les deux couches extérieures occupent la même position, donc quand les deux pas diffèrent. Avec h pour l’indicateur hexagonal, h = a XOR b, soit quatre clauses ternaires. Ce bit dérivé renseigne sur une propriété géométrique observable. Un test consisterait à masquer le sens d’un pas sur une image de réseau, à le reconstruire avec l’environnement identifié indépendamment et à vérifier l’effet d’une faute d’empilement. [Micrographies de Murchison, figures 2 et 3](https://presolar.physics.wustl.edu/Laboratory_for_Space_Sciences/Publications_2002_files/Daulton-Science-02.pdf)
- **Vibrations stellaires.** Dans le modèle étudié par Van Beeck et ses collègues, un couplage direct entre trois modes exige un nombre pair de modes impairs par réflexion autour de l’équateur stellaire. En codant « impair » par 1, la partie discrète est x XOR y XOR z = 0. Une parité incompatible peut éliminer un triplet candidat, tandis que des parités compatibles laissent à vérifier la résonance et les autres règles de sélection. [Van Beeck et al., annexe E](https://doi.org/10.1051/0004-6361/202348369)
- **Groupes de damans.** Si trois liens sociaux sont codés amicaux ou antagonistes, la version forte du modèle d’équilibre prédit un nombre pair de liens négatifs. Dans une population de damans des rochers, les triades équilibrées étaient surreprésentées par rapport à un modèle aléatoire. Le résultat dépend du contrôle choisi, notamment pour les trois liens négatifs. On peut ainsi comparer une parité physique stricte à une préférence qui subit des exceptions fréquentes. Le test pertinent est une comparaison statistique avec un réseau aléatoire préservant les degrés. [Ilany et al.](https://www.tau.ac.il/~geffene/PDFs/93-Anim_Behav_2013b.pdf)

## Reproduire les deux témoins finis

Le programme Python suivant n’emploie que la bibliothèque standard.

```python
from itertools import combinations, product

def deux_sur_quatre(bits):
    # Les huit clauses demandent, dans chaque triplet, un 1 et un 0.
    return all(any(trio) and not all(trio) for trio in combinations(bits, 3))

assert all(deux_sur_quatre(b) == (sum(b) == 2) for b in product(range(2), repeat=4))
equilibres = {b for b in product(range(2), repeat=6) if sum(b) == 3}
admis = {
    b for b in product(range(2), repeat=6)
    if any(deux_sur_quatre((*b[:3], e)) and deux_sur_quatre((*b[3:], 1-e)) for e in (0, 1))
}
assert admis <= equilibres
print("Glace :", len(admis), "bords sur", len(equilibres), "équilibrés ; exclus", sorted(equilibres-admis))

taxons = "ABXYZ"
paires = [frozenset(p) for p in combinations(taxons, 2)]
arbres = [(u,v) for u,v in combinations(paires, 2) if u.isdisjoint(v)]
quartets = [("AX", "YB"), ("AY", "ZB"), ("AZ", "XB")]
def affiche(arbre, quartet):
    return any(frozenset(cote) in arbre for cote in quartet)

def compatibles(demandes):
    return sum(all(affiche(arbre, q) for q in demandes) for arbre in arbres)

print("Quartets :", len(arbres), "arbres ; par paire",
      [compatibles(p) for p in combinations(quartets, 2)], "; ensemble", compatibles(quartets))
assert len(arbres) == 15 and compatibles(quartets) == 0
assert all(compatibles(p) == 1 for p in combinations(quartets, 2))
assert len(admis) == 18 and len(equilibres) == 20
```

## Liaisons

- compare : [[1 - Fiches de fond/43-cristallographie-tomographie-et-sat|Ce que la cristallographie et la tomographie permettent de tester sur SAT]] (compare un motif de glace protonique et des observations par quartets aux pistes de)
- éprouve : [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Retrouver la garde d’une parité et le mot qui manque]] (teste sur deux oxygènes si un mot de bord a une extension, comme dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-regles-ternaires-dans-la-nature.md`](../../../fiches/2026-11-28-regles-ternaires-dans-la-nature.md)
