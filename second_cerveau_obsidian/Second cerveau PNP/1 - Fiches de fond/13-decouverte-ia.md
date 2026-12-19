---
aliases:
  - "Ce que les IA de recherche savent construire et faire vérifier"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/13-decouverte-ia.md"
---

# Ce que les IA de recherche savent construire et faire vérifier
Statut — Résultats de recherche documentés, avec évaluations sur corpus et témoins finis
Relevé — 2026-11-27
Mots-clés — AlphaEvolve, AlphaProof Nexus, Ramsey, Erdős, Lean, hypothèse de type, tournesols, tenseurs
Concepts — recherche, verification, borne, transfert, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Comment savoir pour quels graphes une règle de reconstruction suggérée par des exemples donne toujours la bonne réponse ?** Dans la variante bipartie étudiée, les essais ont suggéré un algorithme dont la correction a ensuite été prouvée sous une condition de type. L’article laisse ouvert le cas biparti général.

**Quelle portée a la preuve obtenue avec AlphaProof Nexus pour la reconstruction des graphes bipartis ?** Des essais avec AlphaEvolve ont inspiré un algorithme. La preuve de correction exige une condition supplémentaire sur le type du graphe, et le cas biparti général reste ouvert dans l’article.

**Quel défaut des tentatives infructueuses faut-il contrôler lors du transfert à SAT ?** Plusieurs essais utilisaient comme acquis des lemmes inventés. Chaque lemme auxiliaire sur une formule SAT doit donc recevoir une vérification distincte.

## En mots simples

On veut retrouver un graphe à partir de plusieurs vues incomplètes. Dans chaque vue, on a effacé les liens qui touchent un sommet et gardé les sommets en place. Des essais ont suggéré une façon de reconstituer les liens. La preuve porte sur des graphes qui restent connexes quand on retire un sommet et où chaque sommet se distingue par le nombre de ses voisins et les degrés de ceux-ci. La question reste ouverte pour l’ensemble des graphes dont les liens vont toujours d’un groupe de sommets à l’autre.

## Ce qui a débloqué

- **Familles** — construction, logique
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Les essais sur les graphes suggèrent un algorithme. La recherche d’une preuve de correction précise ensuite les graphes auxquels il s’applique.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Faire suivre la proposition d’algorithme issue des essais par une preuve de correction sous hypothèse. — ancrage : « Des essais avec AlphaEvolve inspirent un algorithme pour une variante bipartie. AlphaProof Nexus démontre sa correction sous une condition supplémentaire sur le type du graphe. »
- **Hypothèse qui rend l’outil applicable** — Dans la variante à deux parties fixées, le graphe à reconstruire reste connexe après la suppression de tout sommet et les types de ses sommets sont deux à deux distincts. — ancrage : « Pour un graphe biparti à au moins trois sommets sur deux parties fixées, la preuve suppose que le graphe est biconnexe et que les types de ses sommets sont deux à deux distincts. »
- **Forme d’obstacle levé** — Il fallait déterminer les graphes pour lesquels on pouvait justifier la reconstruction suggérée par les essais. — ancrage : « AlphaProof Nexus démontre sa correction sous une condition supplémentaire sur le type du graphe. »
- **Ce que l’outil ne donne pas** — La reconstruction est démontrée pour la variante assortie de ses hypothèses.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Nagda, Raghavan et Thakurta ont employé AlphaEvolve pour faire évoluer des programmes qui cherchent des graphes. La version du 21 avril 2026 rapporte neuf améliorations de bornes de Ramsey. Ainsi, R(3,13) ≥ 61 découle d’un graphe explicite à 60 sommets sans triangle ni ensemble indépendant de taille 13. Le graphe suffit pour contrôler cette affirmation même si l’on ignore comment la recherche l’a découvert. [Prépublication, version 5](https://arxiv.org/abs/2603.09172v5).

Tsoukalas et ses coauteurs rapportent neuf succès sur 353 cibles déjà formalisées du répertoire Erdős, dont des sous-questions et des variantes, et 44 sur 492 conjectures de l’OEIS. Leur expérience de reconstruction des graphes illustre la coopération entre méthodes. Des essais avec AlphaEvolve inspirent un algorithme pour une variante bipartie. AlphaProof Nexus démontre sa correction sous une condition supplémentaire sur le type du graphe. Le cas biparti général reste ouvert dans l’article. Dans plusieurs essais infructueux, le modèle citait comme acquis des lemmes inventés. Pour SAT, chaque lemme auxiliaire mérite donc sa propre vérification. [Article, version du 8 juin 2026, sections 3 et 4](https://arxiv.org/html/2605.22763v2).

La section 4 de l’article précise l’expérience de reconstruction. Chaque vue conserve les sommets et efface les arêtes incidentes à un seul sommet. Pour un graphe biparti à au moins trois sommets sur deux parties fixées, la preuve suppose que le graphe est biconnexe et que les types de ses sommets sont deux à deux distincts. Le type enregistre le degré du sommet et les degrés de ses voisins. Sous ces hypothèses, les vues déterminent le graphe à un renommage près qui préserve les deux parties.

Une autre connexion apparaît dans la série arithmétique de la fiche 12. Un manuscrit du 24 novembre utilise la géométrie des tenseurs pour le problème des tournesols. La partie Lean énonce que pour tout r ≥ 3 fixé, plus de Cᵣᵏ ensembles distincts de cardinal k forcent r ensembles ayant les mêmes intersections deux à deux. Le texte donne aussi une dépendance quantitative en r. Pour P contre NP, la question à tester est celle du transfert d’un invariant entre modèles, en enregistrant aussi les contre-exemples. [Manuscrit et périmètre de la formalisation](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/README.md).

## Liaisons

- éclaire : [[1 - Fiches de fond/18-audit-formel|Ce que la vérification de la preuve de Riemann apprend à un projet sur SAT]] (illustre la recherche de témoins que l’on peut contrôler selon les principes de)

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/13-decouverte-ia.md`](../../../fiches/13-decouverte-ia.md)
