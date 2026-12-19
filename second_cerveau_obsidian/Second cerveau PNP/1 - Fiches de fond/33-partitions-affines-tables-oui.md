---
aliases:
  - "Quelles portes ont leurs deux entrées variables sur les tables OUI ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/33-partitions-affines-tables-oui.md"
---

# Quelles portes ont leurs deux entrées variables sur les tables OUI ?

Statut — Fiche d’ouverture de CYC-0007. Deux épreuves finies reproduites à l’ouverture. Lemme ensuite audité au niveau 3.  
Relevé — 2026-11-27  
Mots-clés — Gap-MCSP, partage des portes, partition, enveloppe affine, tables OUI, circuit général  
Concepts — modele, borne, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment regrouper des tables à accepter tout en gardant leurs combinaisons à l’écart des tables interdites ?** Pour chaque groupe, on vérifie que toutes les combinaisons affines de ses tables ont une taille au plus égale au seuil supérieur. Sur chacune des deux petites promesses étudiées, l’enveloppe du groupe entier contient une combinaison trop complexe. Dans les deux cas, on peut en revanche répartir les tables en deux groupes admissibles.

**Comment définir un bloc admissible d’ancres OUI pour un séparateur Gap-MCSP ?** Son enveloppe affine entière doit rester parmi les tables de complexité intérieure au plus b. Le paramètre κ est le nombre minimal de tels blocs dans une partition de l’ensemble d’ancres Y.

**Quel petit exemple interdit de mettre toutes les ancres dans une seule enveloppe affine ?** À n = 3, a = 0 et b = 1, l’enveloppe des deux constantes et des trois projections contient la parité des trois variables. Une seule porte binaire ne peut la calculer. Deux blocs suffisent.

## En mots simples

On voudrait traiter par groupes plusieurs tables que le circuit doit accepter. Pour vérifier un groupe, on regarde aussi les tables qu’on obtient en combinant ses membres. Si l’une de ces tables dépasse la taille permise, il faut scinder le groupe. Dans les deux exemples étudiés, deux groupes conviennent et un seul est impossible.

## Ce qui a débloqué

- **Familles** — algébrisation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Mesurer le nombre minimal de groupes dont les enveloppes affines évitent les tables interdites, puis calculer ce nombre sur deux promesses finies.
- **Sphère d’accueil** — algèbre
- **Outil** — Énumérer les blocs en partant du plus petit élément restant et contrôler les variations sur les fils du circuit. — ancrage : « L’énumération parcourt tous les blocs possibles du plus petit élément à chaque étape et mesure v sur les fils réels. »
- **Hypothèse qui rend l’outil applicable** — Les tables choisies doivent être acceptées et l’enveloppe affine de chaque bloc doit rester dans l’ensemble des tables qui ne dépassent pas le seuil supérieur. — ancrage : « Si Y est une partie non vide de Eₐ, son nombre κ est le minimum de blocs nécessaires pour partitionner Y avec l’enveloppe affine de chaque bloc incluse dans Eᵦ. »
- **Forme d’obstacle levé** — Il fallait identifier une table interdite que le regroupement de toutes les tables imposerait. — ancrage : « L’enveloppe de Y tout entier contient la parité des trois variables, irréalisable avec une seule porte binaire. »
- **Ce que l’outil ne donne pas** — Le nombre de blocs et le nombre de tables permis plafonnent les minorations envisagées, même si les inégalités candidates sont établies.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

La preuve définitive et le gain par rapport à CYC-0005 figurent dans la [[1 - Fiches de fond/34-gain-partage-simplexe-gap-mcsp|fiche du résultat audité]].

Pour une table de N=2ⁿ bits, Eⱼ désigne l’ensemble des tables calculables par un circuit intérieur d’au plus j portes binaires. Un séparateur général D accepte Eₐ et rejette les tables hors de Eᵦ. Si Y est une partie non vide de Eₐ, son nombre κ est le minimum de blocs nécessaires pour partitionner Y avec l’enveloppe affine de chaque bloc incluse dans Eᵦ. Sur le même DAG, v compte les portes non affines dont chacun des deux fils d’entrée prend les deux valeurs parmi les tables de Y. La conjecture est κ ≤ 2ᵛ et κ·2^max(0,N−q−1) ≤ |Eᵦ|, où q compte toutes les portes non affines de D. Une porte peut servir à un nombre quelconque de tables dans cette formulation. [Énoncé quantifié, critères de réfutation et portée](../../../laboratoire/01_PROBLEM/cycle-0007/spec.md) · [[1 - Fiches de fond/31-partage-certificats-gap-mcsp|Limite de l’addition des codimensions]]

À n=2 et a=b=0, Y=E₀ comporte quatre tables. Toute paire est une droite sur F₂. L’enveloppe de Y contient aussi 1⊕x₁⊕x₂, qui requiert au moins une porte. Deux paires suffisent donc et un seul bloc échoue. On a κ=2 et M=4. La seconde inégalité candidate donnerait q≥2, contre q≥1 en n’utilisant qu’une table OUI. Le cycle précédent avait établi par une autre voie que deux portes non affines sont nécessaires et suffisantes sur cette promesse. [Témoin audité, section des objections](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0005-audit.md)

À n=3, a=0 et b=1, Y=E₀ contient cinq tables. Le bloc {0,1,x₁,x₂} est admissible, car ses combinaisons affines dépendent d’au plus deux variables. Le singleton {x₃} complète la partition. L’enveloppe de Y tout entier contient la parité des trois variables, irréalisable avec une seule porte binaire. Donc κ=2. Sur le DAG à six portes non affines du cycle précédent, une seule porte a ses deux entrées variables sur Y. La conjecture κ ≤ 2ᵛ atteint ici l’égalité. L’énumération parcourt tous les blocs possibles du plus petit élément à chaque étape et mesure v sur les fils réels. Elle se rejoue depuis la racine avec `python3 -B laboratoire/07_EXPERIMENTS/partitions_gap_mcsp.py`. [Programme du contrôle](../../../laboratoire/07_EXPERIMENTS/partitions_gap_mcsp.py) · [Circuit et promesse d’origine](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0005-experience.md)

Quelle que soit l’issue du lemme, κ ≤ |Y| ≤ M ≤ 2ᴺ. Les deux membres qui pourraient minorer les coûts, ⌈log₂ κ⌉ et N−1−⌊log₂(M/κ)⌋, plafonnent respectivement à N et N−1. La prémisse superlinéaire du théorème 1.4 demeure ouverte. [Oliveira, Pich et Santhanam](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

## Liaisons

- précise : [[1 - Fiches de fond/31-partage-certificats-gap-mcsp|Pourquoi les codimensions des certificats ne s’additionnent-elles pas ?]] (compte les blocs d’ancres et les portes variables pour traiter le partage observé dans)
- compare : [[1 - Fiches de fond/30-certificats-affines-gap-mcsp|Une borne presque linéaire pour les portes non affines de Gap-MCSP]] (compare une minoration simultanée candidate à la borne ponctuelle de)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/33-partitions-affines-tables-oui.md`](../../../fiches/33-partitions-affines-tables-oui.md)
