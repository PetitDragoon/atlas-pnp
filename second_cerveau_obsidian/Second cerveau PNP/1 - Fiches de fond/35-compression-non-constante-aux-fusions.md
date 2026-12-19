---
aliases:
  - "Reconnaître et comprimer un support non constant pendant une fusion"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/35-compression-non-constante-aux-fusions.md"
---

# Reconnaître et comprimer un support non constant pendant une fusion

Statut — Règle locale exacte sur succès, preuves et épreuves de CYC-0008  
Relevé — 2026-11-27  
Mots-clés — SAT, support non constant, triplets positifs, projection existentielle, résolution bornée, parité gardée, CNF sans auxiliaires, intervalle lexicographique  
Concepts — compression, decision, modele, verification, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Comment décrire les affectations encore possibles quand deux groupes de clauses sont réunis et que certaines variables deviennent invisibles ?** Si toutes les clauses sont positives, donner la valeur un aux variables oubliées satisfait chaque clause qui en contient une. Les clauses entièrement visibles décrivent alors exactement les affectations qui peuvent se prolonger.

**Comment comprimer le support non constant des clauses ternaires positives à une fusion ?** On fixe à un les variables oubliées. Seules les clauses entièrement visibles restent. Sur le témoin à 16 variables, 52 clauses représentent 34 052 clés acceptées parmi 65 536.

**Pourquoi une parité gardée échappe-t-elle à la compression en CNF explicite sur le bord ?** Un mot rejeté devient accepté dès qu’on change le bit de garde ou un bit de données. Toute clause qui l’exclut doit donc fixer les n+1 coordonnées. Il faut une clause pour chacun des 2^(n−1) mots rejetés.

## En mots simples

Deux morceaux d’une formule se rejoignent et seules certaines variables restent visibles. Il faut savoir quels choix sur ces variables se prolongent à l’intérieur des morceaux. Quand toutes les clauses sont positives, donner la valeur un aux variables cachées satisfait chaque clause qui en contient une. Il suffit alors de conserver les clauses qui portent entièrement sur les variables visibles.

## Ce qui a débloqué

- **Familles** — décomposition, logique
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Décrire les affectations prolongeables par des clauses sur les variables visibles.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Éliminer les variables oubliées en les mettant toutes à un pour ne conserver que les clauses visibles. — ancrage : « On fixe à un les variables oubliées. Seules les clauses entièrement visibles restent. »
- **Hypothèse qui rend l’outil applicable** — La fixation simultanée à un vaut pour les clauses positives. — ancrage : « Avec des clauses positives, on peut fixer à un toutes les variables oubliées. »
- **Forme d’obstacle levé** — L’énumération des affectations acceptées peut être remplacée par une formule sur la frontière. — ancrage : « À la fusion de deux sous-arbres, une CNF sur la frontière peut décrire les états acceptés sans les énumérer. »
- **Ce que l’outil ne donne pas** — Sur une parité gardée, chaque clause qui exclut un mot rejeté doit lire toutes les coordonnées.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

À la fusion de deux sous-arbres, une CNF sur la frontière peut décrire les états acceptés sans les énumérer. On réunit les clauses des enfants puis on élimine chaque variable quittant le bord. Deux occurrences de signes opposés produisent leurs résolvantes. La règle examine ces paires tant que la largeur reste au plus trois ; un dépassement fournit une paire à examiner. Deux mots du bord de valeurs opposées attestent la non-constance lorsque la recherche rapide de témoins aboutit. Un couple de témoins manquant laisse le descripteur exact utilisable. Un refus de largeur laisse ouvert le verdict SAT. [Règle figée](../../../laboratoire/01_PROBLEM/cycle-0008/regle.md)

Avec des clauses positives, on peut fixer à un toutes les variables oubliées. Restent exactement les clauses entièrement visibles. Sur les occurrences de tous les triplets positifs à 16 variables, 52 clauses couvrent les **34 052 clés acceptées parmi 65 536** au nœud que CYC-0006 matérialisait comme table. Sur le plan de CYC-0006, ces clauses forment un intervalle lexicographique. Les deux triplets extrêmes et les noms des variables du bord suffisent à le reconstruire. À 48 variables, chaque support non constant du plan se décrit encore par un intervalle. [Mesures et oracles](../../../laboratoire/07_EXPERIMENTS/CYC-0008/positifs.md) · [Codage par intervalles](../../../laboratoire/07_EXPERIMENTS/CYC-0008/intervalles.md)

Une 3-CNF à chaîne de parités et à clique extérieure force un nœud dont le support accepte lorsque le bit de garde vaut un ou que la parité de n données est paire. Toute clause sur le bord qui exclut un mot rejeté doit mentionner les n+1 coordonnées, puisque le changement de chacune rend le mot accepté. Sa seule affectation interdite est alors ce mot précis. Il faut exactement 2^(n−1) clauses explicites sur le bord. Un diagramme ordonné qui mémorise la parité du préfixe possède au plus 2n nœuds. Dans la CNF originale, un autre ordre qui commence par la garde permet également au moteur borné de terminer sur cette famille. [Contre-exemple et contrôle sur le même sélecteur](../../../laboratoire/07_EXPERIMENTS/CYC-0008/adversaire.md) · [Preuve locale dans Lean](../../../laboratoire/06_LEAN/CYC-0008/formalisation.md)

## Liaisons

- remplace : [[1 - Fiches de fond/32-choisir-arbre-et-supports|Choisir l’arbre des clauses et éprouver le choix du format de SAT]] (remplace par une CNF puis un intervalle les tables non constantes du même arbre étudié dans)
- prolonge : [[1 - Fiches de fond/28-supports-sat-par-resolution|Comprimer les états prolongeables de SAT par résolution binaire]] (généralise la projection par résolution sous une condition de largeur au-delà de)
- compare : [[1 - Fiches de fond/29-fusion-projection-diagrammes-sat|Pourquoi l’oubli de six bits peut faire grossir un diagramme de SAT]] (montre une parité gardée compacte en diagramme ordonné et difficile en CNF, à rapprocher de)

## Liens Obsidian

- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/35-compression-non-constante-aux-fusions.md`](../../../fiches/35-compression-non-constante-aux-fusions.md)
