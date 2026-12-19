---
aliases:
  - "Où l’interpolation et l’ordre des variables rencontrent une limite"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/14-limites-compression.md"
---

# Où l’interpolation et l’ordre des variables rencontrent une limite

Statut — Résultat publié sur les diagrammes de décision et prépublication sur une méthode de comptage  
Relevé — 2026-11-27  
Mots-clés — Dias, Lima, interpolation, contraction, largeur d’arbre, OBDD, expanseur, Bova, Slivovsky  
Concepts — compression, barriere, modele, comptage, restriction, coupure, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Pourquoi le calcul peut-il rester trop long même quand on regroupe les clauses ou que l’on choisit librement l’ordre des variables ?** Pour l’évaluation point par point étudiée, un coût polynomial impose une limite à la taille des composantes. Dans les diagrammes ordonnés, il existe des formules de degré borné qui exigent une taille exponentielle quel que soit l’ordre. Chaque obstruction dépend de la représentation et de son mode d’évaluation.

**Quelles tailles de composantes permettent une interpolation point par point de coût polynomial ?** Dans le modèle de Dias et Lima, les composantes doivent avoir O(log³ n) variables. Leur variante par programmation dynamique exige une largeur d’arbre primale O(log² n).

**Un bon ordre des variables suffit-il à comprimer un diagramme de décision ordonné ?** Les familles à graphe d’incidence de degré borné construites à partir d’expanseurs exigent une taille exponentielle pour tout ordre. Cette obstruction concerne cette représentation.

## En mots simples

On peut regrouper les clauses pour évaluer chaque groupe séparément. Si les groupes gardent trop de variables, le coût de cette évaluation empêche d’obtenir le temps polynomial recherché. On peut aussi lire les variables dans un ordre choisi et réutiliser les calculs déjà faits. Certaines formules donnent pourtant un diagramme de taille exponentielle pour tous les ordres de lecture. Pour comprendre ce que ces limites excluent, il faut préciser la représentation utilisée et le coût de sa construction.

## Ce qui manquait

L’évaluation point par point exige des composantes de O(log³ n) variables pour un coût polynomial. Dans l’autre représentation étudiée, certaines formules à degré borné imposent un diagramme exponentiel pour tout ordre. Une limite de coût ne se transporte donc à une autre représentation qu’avec une justification de ce qu’elle mesure.

- Familles : décomposition, transformation · sphère de départ : complexité et algorithmes · sphère visée : complexité et algorithmes

## Résultat

Dias et Lima examinent comment certaines étapes de l’algorithme de comptage d’octobre pourraient devenir polynomiales. Leur question porte sur une forme précise d’interpolation qui décompose le calcul en produits de clauses. Avec leur comptabilisation des coûts, une évaluation point par point de coût polynomial exige des composantes de taille O(log³ n). Dans leur variante par programmation dynamique, elle exige une largeur d’arbre du graphe primal en O(log² n). Le graphe primal relie deux variables lorsqu’elles figurent dans une clause commune. La démonstration porte sur ces schémas d’évaluation. Des voies de contraction plus fines du manuscrit d’origine échappent à leur argument. [Dias et Lima, prépublication du 31 octobre 2026](https://arxiv.org/abs/2611.00517v1)

Un résultat antérieur indique pourquoi le simple choix d’un ordre est insuffisant. Un diagramme de décision ordonné lit les variables dans le même ordre sur chaque chemin, tout en réutilisant certains calculs. Bova et Slivovsky construisent des familles de formules à graphe d’incidence de degré borné dont tous les diagrammes de cette sorte ont une taille exponentielle. La preuve exploite des graphes expanseurs. Elle donne un adversaire concret à toute stratégie qui ne change que l’ordre de lecture. [Bova et Slivovsky, article publié en ligne en 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC6979531/)

**Conséquence pour l’expérience.** Quand un score annonce un calcul coûteux, préciser quelles représentations il couvre et comptabiliser la construction de chaque objet intermédiaire. Un rang élevé dans une représentation peut coexister avec un algorithme court dans une autre.

## Liaisons

- précise : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (borne le coût d’une variante de l’interpolation étudiée dans)
- éclaire : [[1 - Fiches de fond/15-controles-representation|Deux formules qui changent de taille quand on change de représentation]] (motive les contrôles de représentation décrits dans)

## Liens Obsidian

- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/14-limites-compression.md`](../../../fiches/14-limites-compression.md)
