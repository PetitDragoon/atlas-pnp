---
aliases:
  - "Glace Ih — toutes les orientations du profil 0000 0401 0000 0401 au poids huit rejoignent P"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-raccord-du-profil-0401.md"
---

# Glace Ih — toutes les orientations du profil 0000 0401 0000 0401 au poids huit rejoignent P

Statut — Résultat local de CYC-0064 avec vérification exhaustive en période quatre.  
Relevé — 2026-11-28  
Mots-clés — glace Ih, fibre étiquetée, profil 0401, désaccord, poids huit, composantes horizontales, cycle dirigé, couverture exhaustive  
Concepts — modele, borne, restriction, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Comment rejoindre une même orientation depuis tous les états dont les frontières entre couches ne diffèrent qu’en deux colonnes, en gardant fixe une flèche observée ?** Pour le profil étudié au poids huit en période quatre, on prépare chaque couche séparément, puis on retourne une colonne commune. Tous les états de départ rejoignent la référence par des cycles d’au plus huit liaisons. Jusqu’au premier alignement des quatre masques, le plus petit pic de désaccord vaut six.

**Combien d’orientations complètes du profil rejoignent la référence P ?** Les 1 185 581 126 728 états compatibles avec la liaison 0 de A vers B. Les quatre interfaces sont de la forme (U,U,V,V). Les colonnes 0 et 10 échangent leurs deux bits entre U et V. Dans les quatorze autres positions, les quatre interfaces coïncident.

| Position de l’unique bit de U parmi les colonnes 0 et 10 | Masques U de départ | Classes de départ | Orientations reliées à P |
|---|---:|---:|---:|
| 0 | 3 432 | 19 126 | 249 708 928 574 |
| 10 | 3 432 | 19 902 | 935 872 198 154 |

**Comment un même raccord sert-il à toutes les orientations d’une classe ?** Chaque couche se prépare indépendamment par des mouvements horizontaux jusqu’à une orientation où la colonne choisie peut être retournée. On ne retient la transition que si les quatre couches la permettent pour cette même colonne. La conservation des quotas avant et après l’inversion rend le cycle dirigé. Cette construction s’applique de nouveau à la classe suivante, quel que soit l’état qui vient d’y entrer. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0064.md)

## En mots simples

Deux états qui présentent les mêmes bords entre les couches peuvent différer à l’intérieur. On prépare séparément chaque couche jusqu’à ce que toutes permettent de retourner la même colonne. Le mouvement commun peut alors partir de tout état de la classe après cette préparation. Pour faire coïncider les quatre bords, le nombre de désaccords doit passer de quatre à six avant de tomber à zéro. La flèche observée garde son sens tout au long du chemin.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — physique mathématique
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Préparer les couches indépendamment jusqu’à rendre possible le retournement voulu. — ancrage : « Chaque couche se prépare indépendamment par des mouvements horizontaux jusqu’à une orientation où la colonne choisie peut être retournée. »
- **Hypothèse qui rend l’outil applicable** — Le passage entre classes exige que la même colonne convienne aux quatre couches. — ancrage : « On ne retient la transition que si les quatre couches la permettent pour cette même colonne. »
- **Forme d’obstacle levé** — Enchaîner les passages entre classes quel que soit le représentant atteint. — ancrage : « Cette construction s’applique de nouveau à la classe suivante, quel que soit l’état qui vient d’y entrer. »
- **Ce que l’outil ne donne pas** — La couverture exhaustive porte sur ce profil au poids huit.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Autres questions

**De combien le désaccord doit-il monter pour aligner les masques ?** Pour chaque état du tableau, le plus petit pic est six. La préparation, par les quatorze octogones des colonnes communes et les cycles horizontaux cachés, conserve le désaccord quatre. L’une de deux sorties prend ensuite les valeurs 4, 6, 4, 4, 0. La borne inférieure six vaut déjà pour tout ce profil par CYC-0059. Le nombre de pas de préparation dépend du départ. [Les deux sorties](../../../laboratoire/07_EXPERIMENTS/CYC-0064/experience.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-barriere-du-desaccord|Barrière inférieure]]

Chaque composante du graphe auxiliaire rencontre aussi les deux secteurs de poids 1 et 15, déjà rattachés à P. Les deux méthodes s’appliquent en gardant la lecture étiquetée. La connexité de toute la fibre de période quatre reste ouverte. [[2 - Constatations du laboratoire/2026-11-28-glace-connexite-globale-au-plafond-huit|Acquis de CYC-0056]] · [Commande de reproduction](../../../laboratoire/07_EXPERIMENTS/CYC-0064/reproduire.py)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-glace-barriere-du-desaccord|Glace Ih en période quatre — combien faut-il remonter avant d’aligner les interfaces ?]] (résout la question de couverture du profil de poids huit laissée par)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-glace-connexite-globale-au-plafond-huit|Glace Ih de période quatre : quels états rejoignent la référence avec des cycles courts ?]] (utilise les composantes de couches et les familles rattachées à P dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-raccord-du-profil-0401.md`](../../../fiches/2026-11-28-glace-raccord-du-profil-0401.md)
