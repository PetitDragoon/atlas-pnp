---
aliases:
  - "Deux états locaux se factorisent, trois suffisent pour le permanent"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-ponderee-seuil-trois-etats.md"
---

# Deux états locaux se factorisent, trois suffisent pour le permanent

Statut — Démonstration mathématique du cycle CYC-0042, modèle de glace Ih à poids indépendants par site.  
Relevé — 2026-11-28  
Mots-clés — glace Ih, glace pondérée, permanent, Valiant, fonction de partition, VNP, projection, binôme, factorisation, permutation  
Concepts — modele, comptage, borne, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Combien de choix faut-il autoriser à chaque site pour que la somme des poids compte une fois chaque façon d’associer les lignes aux colonnes ?** Pour une matrice d’ordre au moins trois, deux choix par site ne suffisent pas. Trois choix au plus suffisent avec des poids propres à chaque site, car chaque permutation détermine alors une orientation unique de même poids.

**Pourquoi compte-t-on des permutations pour calculer le permanent avec un réseau de glace ?** Chaque ligne de la matrice choisit une colonne, et chaque colonne reçoit exactement une ligne. Un tel choix est une permutation. Le réseau lui fait correspondre une seule orientation, de poids égal au produit des entrées choisies. La somme de ces produits est le permanent.

**Combien d’endroits du réseau doivent offrir un troisième choix ?** Dès l’ordre trois, deux choix par site sont insuffisants et trois suffisent. Pour une matrice d’ordre m ≥ 3, le nombre minimal de sites à trois choix est compris entre m(m−2) et 2m(m−2), même avec des poids rationnels négatifs. [[2 - Constatations du laboratoire/2026-11-28-glace-borne-quadratique-sites-ternaires|Démonstration de la borne]]

## En mots simples

Chaque ligne doit choisir une colonne et chaque colonne doit être choisie une seule fois. Avec deux états par site, le choix fait en un point fixe les autres choix de sa composante. Le produit des contributions ainsi séparées ne peut pas représenter la somme voulue dès qu’il y a trois lignes. Un troisième état permet à un trajet de choisir où il quitte sa ligne pour entrer dans une colonne. Une fois ces choix faits, tous les trajets de retour sont fixés et chaque permutation est comptée une seule fois.

## Ce qui a débloqué

- **Familles** — construction, décomposition
- **Sphère de départ** — physique mathématique
- **Sphère d’accueil** — algèbre
- **Outil** — Avec au plus deux états, séparer les choix du réseau en composantes dont les contributions se multiplient. — ancrage : « Sinon chaque composante fournit un ou deux produits de poids, et le polynôme entier est le produit des contributions des composantes. »
- **Hypothèse qui rend l’outil applicable** — Les poids locaux se règlent entrée par entrée par une constante rationnelle ou une variable. — ancrage : « À chaque entrée d’une table locale, on substitue une constante rationnelle ou l’une des variables de la matrice. »
- **Forme d’obstacle levé** — Empêcher plusieurs orientations de compter le même choix des colonnes. — ancrage : « La permutation détermine ainsi chaque flèche du tore. »
- **Ce que l’outil ne donne pas** — Le seuil sur le nombre de choix par site laisse un intervalle pour le nombre de sites qui ont besoin du troisième choix.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

**À partir d’une matrice d’ordre trois, le plus petit nombre maximal d’états autorisés par site pour représenter son permanent est exactement trois.** Le résultat concerne une projection au sens de Valiant. À chaque entrée d’une table locale, on substitue une constante rationnelle ou l’une des variables de la matrice. Les entrées identiquement nulles désactivent des états. La construction positive utilise exclusivement 0, 1 et les variables. Le minimum concerne le maximum sur les sites, dont la plupart sont entièrement fixés.

## Ce que représentent les orientations

Chaque site du réseau de glace périodique a quatre voisins et six façons de recevoir deux flèches. À chaque orientation complète, on attribue le produit des poids de tous ses états locaux. On somme ces produits pour obtenir le polynôme de partition. Dans la construction, chaque orientation admise correspond à une permutation π, avec poids ∏ᵢ Xᵢ,π(i). Aucun facteur global ne multiplie la somme.

Le binôme C obtient ce résultat en période n = 2m+4 pour une matrice d’ordre m. Une couche envoie un signal par ligne. Le signal choisit la colonne où il tourne pour descendre dans la seconde couche. Son virage apporte le poids de l’entrée correspondante de la matrice. La colonne ne peut recevoir deux signaux et sa sortie en exige un. Des trajets disjoints de poids fixés referment les colonnes sur les lignes à travers les autres couches. La permutation détermine ainsi chaque flèche du tore. Le réseau compte 2(2m+4)³ sites. Exactement 2m(m−1) ont trois états permis. [Tables, coordonnées et preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0042.md)

## Pourquoi deux états ne suffisent plus

Avec deux états possibles en un site, un bit choisit son état. Chaque flèche incidente est alors constante, égale au bit ou égale à son opposé. Le fait qu’une liaison entre à un seul de ses deux bouts impose une égalité, une opposition, une valeur fixe, ou une contrainte constante. Dans chaque composante reliée par ces équations, un bit détermine tous les autres. Une contradiction donne zéro. Sinon chaque composante fournit un ou deux produits de poids, et le polynôme entier est le produit des contributions des composantes. Une fois le support donné, le calcul demande un nombre linéaire d’opérations arithmétiques en la taille du réseau.

Même après substitution de constantes rationnelles signées et répétition de variables, on obtient donc un produit de monômes ou de binômes. Le permanent générique est irréductible. En effet, dans une factorisation, la multiaffinité répartit les variables entre les facteurs. Deux entrées d’une même ligne ou d’une même colonne ne peuvent se trouver dans des facteurs différents, car un produit de deux de leurs monômes ferait alors apparaître ces deux entrées ensemble. Les lignes et colonnes relient toutes les variables. Dès m=3 le permanent a au moins six monômes, ce qui exclut même un unique facteur binomial. Ce seuil est inconditionnel et vaut pour un tore de taille quelconque.

L’ordre 1 se réalise avec un unique état par site. Pour l’ordre 2, une seule boucle binaire à deux orientations suffit à réaliser ad+bc. Un seul état par site donnerait au plus un monôme. [Contrôle du régime binaire](../../../experiences/glace_deux_etats.py)

## Confrontation des binômes

| Binôme | Construction | Vérification ayant départagé les pistes |
|---|---|---|
| A | Deux familles de circuits et trois diagonales auxiliaires en période 4m. | Un cycle de fond laissé libre double chaque coefficient. A2 dénombre tous les supports jusqu’à m=3 et identifie le facteur de fond dans la variante relâchée. |
| B | Une diagonale joue à la fois le rôle de retour et de sélection. Période 2m. | La fermeture donne une sélection par ligne et colonne. Une contraction indépendante retrouve les 720 monômes distincts pour m=6. |
| C | Deux couches et des retours fixés distincts, avec au plus trois états par site. | À m=4 le test de parité laisse 512 candidats. Les tables en gardent exactement 24, chacun une seule fois. |

Le résultat propre au dossier est l’implantation sur le tore Ih spécifié, son unicité et l’optimalité du support trois sous les projections retenues. La correspondance historique entre glace carrée à bord imposé et matrices à signes alternants contient déjà le lien avec les permutations. La littérature comporte aussi des classifications de comptage pour les modèles à six sommets sur des familles de graphes. Aucune priorité bibliographique mondiale n’est établie ici. Les six agents appartiennent à la même famille GPT-6.2 Astra et ont travaillé en effort Ultra. [Six avis et confrontation](../../../laboratoire/07_EXPERIMENTS/CYC-0042/confrontation.md) · [Kuperberg](https://arxiv.org/abs/math/9712207) · [Cai, Fu et Xia](https://arxiv.org/abs/1702.02863)

## Combien de sites doivent offrir le troisième état ?

Supposons les constantes positives ou nulles et au plus trois états permis à chaque site. Notons t le nombre de sites qui en autorisent trois. Choisir entre un état distingué et les deux autres en chacun de ces t sites partage les orientations en au plus 2ᵗ branches binaires. Dans une branche qui contribue, la positivité garantit que chaque monôme est une permutation. Chaque composante binaire qui offre deux monômes distincts change l’appariement sur au moins deux lignes. Les jeux de lignes de ces composantes sont disjoints. Une branche peut donc représenter au plus 2^⌊m/2⌋ permutations. On en déduit

$$
t \ge \lceil\log_2(m!)\rceil-\lfloor m/2\rfloor.
$$

À l’ordre 5, cette borne exige au moins cinq sites ternaires, et la construction explicite en utilise quarante. En général l’écart va de Ω(m log m) à O(m²). La première borne repose sur l’absence d’annulation entre branches. Le seuil de trois états démontré plus haut admet, lui, des constantes rationnelles signées. [Démonstration et cas d’égalité pour une branche](../../../laboratoire/07_EXPERIMENTS/CYC-0042/sites-ternaires.md)

## Portée pour Valiant et pour 3SAT

La famille à trois états est VNP-complète sur les rationnels. L’appartenance à VNP s’obtient en sommant sur un bit d’orientation par liaison, la vérification du poids d’un témoin s’effectuant par un petit circuit. La projection apporte la dureté par le théorème de complétude du permanent. Par composition, toute borne inférieure sur les circuits arithmétiques du permanent vaut pour le calcul de cette famille à la taille correspondante. En caractéristique deux, l’identité de projection subsiste et le permanent coïncide avec le déterminant. La portée établie est le calcul symbolique avec des tables qui peuvent varier d’un site à l’autre. Le problème d’existence étudié par le flot et la décision du 3SAT général restent deux problèmes distincts de ce calcul. [Valiant, 1979](https://doi.org/10.1145/800135.804419) · [[1 - Fiches de fond/12-vp-vnp|Résultat algébrique des 23–24 novembre]] · [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Certificat de flot de CYC-0026]]

## Suite

- **Renvoi ajouté le 2 décembre 2026 par la direction, sur remarque de GPT pendant la repasse complète (lot 12).** Le paragraphe « Combien de sites doivent offrir le troisième état ? » donne l'écart de l'époque : de Ω(m log m), par le comptage des permutations, à O(m²). La borne inférieure a été relevée depuis à m(m−2), avec des constantes rationnelles signées et des sites binaires gratuits ([[2 - Constatations du laboratoire/2026-11-28-glace-borne-quadratique-sites-ternaires|Démonstration de la borne quadratique]]). Le minimum est donc compris entre m(m−2) et 2m(m−2), comme le dit la réponse de tête. Seul le facteur deux reste ouvert. Le paragraphe d'origine reste écrit tel quel, comme trace.

## Reproduction

L’énumérateur générique vérifie, sur le tore physique complet, les permutations et tous leurs coefficients jusqu’à l’ordre 5 pour les trois états. À cet ordre on obtient 120 monômes distincts et 5 488 sites, dont seulement 40 à trois états. L’évaluateur à deux états est confronté à une énumération indépendante sur 48 jeux de poids signés et trois exemples d’ordre 2. [Programme à trois états](../../../experiences/glace_trois_etats.py) · [Mesures](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0042-trois-etats.json) · [Méthodes et commandes](../../../laboratoire/07_EXPERIMENTS/CYC-0042/experience.md) · [Implantation de contrôle à diagonales auxiliaires](../../../laboratoire/07_EXPERIMENTS/CYC-0042/trame-experience.md)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Huit lectures de glace incompatibles à toutes les périodes paires dès quatre]] (complète par la projection inverse le couplage étudié dans)
- éclaire : [[1 - Fiches de fond/12-vp-vnp|Séparer VP et VNP, puis comprendre le passage au booléen]] (illustre sur le tore de glace la complétude algébrique expliquée dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-ponderee-seuil-trois-etats.md`](../../../fiches/2026-11-28-glace-ponderee-seuil-trois-etats.md)
