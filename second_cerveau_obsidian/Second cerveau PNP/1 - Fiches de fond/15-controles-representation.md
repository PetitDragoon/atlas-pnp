---
aliases:
  - "Deux formules qui changent de taille quand on change de représentation"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/15-controles-representation.md"
---

# Deux formules qui changent de taille quand on change de représentation

Statut — Contrôles locaux reproduits et justifications pour toute taille  
Relevé — 2026-11-27  
Mots-clés — rang de coupe, égalité, parité, XOR, 3-CNF, auxiliaires, matrice identité  
Concepts — modele, compression, recherche, comptage, barriere, affine, coupure
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Comment raccourcir l’écriture d’une contrainte sans changer le nombre de solutions ?** Pour exprimer la parité, on peut introduire des variables qui enregistrent les résultats intermédiaires. Chaque entrée acceptée leur impose une seule suite de valeurs. On peut ainsi recompter les solutions dans l’écriture courte sans compter plusieurs prolongements de la même entrée.

**Comment les paires d’égalités qui traversent une coupure déterminent-elles le rang ?** Avec k paires traversantes, les lignes compatibles se répartissent en 2ᵏ supports non vides et disjoints. Le rang sur F₂ vaut donc 2ᵏ.

**Quel exemple montre l’effet des auxiliaires sur la taille d’une CNF de parité ?** Pour huit entrées, la parité impaire demande exactement 128 clauses sans auxiliaires. Une chaîne à sept auxiliaires et 29 clauses donne une extension unique à chaque entrée acceptée.

## En mots simples

La longueur d’une formule dépend de la manière dont on écrit ses contraintes. Pour demander que le nombre de bits valant un soit impair, on peut enregistrer la parité après chaque étape. Dès que les bits d’entrée sont fixés, tous les résultats intermédiaires sont imposés. Chaque solution est ainsi comptée une seule fois dans la formule raccourcie. De même, pour comparer des paires de bits, l’ordre de lecture peut changer le rang de la table à une coupure alors que le nombre de comparaisons reste le même.

## Ce qui a débloqué

- **Familles** — transformation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — On compare des écritures d’une même contrainte en suivant ce qui est préservé. Pour la parité, on passe d’une formule sur les seules entrées à une formule avec des variables intermédiaires.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Enchaîner des sommes modulo deux et représenter leurs valeurs intermédiaires par des variables auxiliaires. — ancrage : « Une chaîne de sommes modulo 2 représente la parité impaire de m entrées par 4(m−1)+1 clauses de largeur au plus trois, avec m−1 variables auxiliaires. »
- **Hypothèse qui rend l’outil applicable** — L’entrée acceptée doit imposer une valeur unique à chaque variable auxiliaire pour que le comptage soit conservé. — ancrage : « Pour chaque entrée acceptée, ces variables sont déterminées de manière unique. »
- **Forme d’obstacle levé** — Il fallait raccourcir la formule sans faire apparaître plusieurs témoins pour la même entrée. — ancrage : « Une chaîne à sept auxiliaires et 29 clauses donne une extension unique à chaque entrée acceptée. »
- **Ce que l’outil ne donne pas** — Le rang de la table finale peut être nul alors que la table est difficile à construire.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Égalités.** Exigeons que chaque bit xᵢ soit égal à yᵢ pour p paires. Fixons un ordre de lecture et séparons-le en deux. La matrice contient un 1 lorsque l’affectation de gauche et celle de droite satisfont ensemble la formule. Si k paires traversent cette coupure, son rang sur le corps à deux éléments vaut 2ᵏ. En effet, les lignes compatibles se groupent selon les k valeurs à transmettre, avec un support non vide distinct et disjoint pour chaque groupe. Les paires entièrement à gauche ou à droite filtrent seulement les lignes ou les colonnes.

En lisant tous les x puis tous les y, le rang maximal vaut 2ᵖ. En lisant chaque paire à la suite, il vaut 2 pour tout p ≥ 1. L’algorithme qui compare les paires effectue p comparaisons dans les deux cas. Le programme a vérifié toutes les coupures des deux ordres pour p de 1 à 6. [Calcul reproductible](../../../experiences/representations.py) · [Résultats détaillés](../../../experiences/resultats.json)

**Parité.** Une chaîne de sommes modulo 2 représente la parité impaire de m entrées par 4(m−1)+1 clauses de largeur au plus trois, avec m−1 variables auxiliaires. Pour chaque entrée acceptée, ces variables sont déterminées de manière unique. Sans auxiliaires, une clause qui exclut seulement des entrées paires doit fixer chaque bit pour être fausse. Elle exclut donc au plus une entrée. Il faut exactement 2ᵐ⁻¹ clauses, soit 128 à huit entrées, contre 29 dans notre chaîne. L’équivalence et l’unicité ont été vérifiées exhaustivement de deux à huit entrées. L’augmentation est un résultat classique sur les CNF. [Emdin et coll., MFCS 2022](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2022.47)

Ces contrôles écartent deux raccourcis pour le comptage. Le coût dépend de la représentation et l’élimination d’une variable doit préserver le nombre de témoins. Le rang de la table finale est nul pour toute formule insatisfiable, y compris quand il est difficile de construire cette table.

## Liaisons

- éclaire : [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|Blocage · Une borne pour les circuits arithmétiques survit-elle quand le circuit n’a qu’à être juste sur les entrées 0 et 1 ?]] (illustre, par le rang de la table à une coupure, mesure qui ne dépend que des valeurs sur {0,1} et que l’ordre de lecture fait varier, la mesure fonctionnelle demandée dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/15-controles-representation.md`](../../../fiches/15-controles-representation.md)
