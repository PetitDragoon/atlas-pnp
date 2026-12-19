# Catalogue de travail · manières de prouver une absence

Chaque technique a un code. « Prise » = ce que la preuve doit saisir pour fonctionner.

- **A1 · Absurde et contre-exemple minimal.** On suppose l'objet, on en prend un plus petit, on en fabrique un plus petit encore (descente infinie). Prise : un ordre bien fondé.
- **A2 · Invariant.** Une quantité que toutes les opérations permises conservent, et que l'objet cherché violerait (parité, coloriage, dimension, degré). Prise : l'invariant.
- **A3 · Quantité monotone.** Une quantité qui ne peut que croître ou décroître (énergie, entropie, potentiel) interdit de revenir ou d'atteindre l'état cherché. Prise : la monotonie.
- **A4 · Comptage et compression.** Il y a plus de cibles que de moyens : la plupart des objets n'ont pas de description courte (pigeons, dimension, incompressibilité). Prise : deux dénombrements.
- **A5 · Diagonalisation et autoréférence.** L'objet supposé permettrait de se contredire lui-même (arrêt, hiérarchies, incomplétude). Prise : l'universalité.
- **A6 · Réduction.** Si l'objet existait, un autre déjà connu impossible existerait (indécidabilité, NP-dureté, transfert d'impossibilité). Prise : une traduction fidèle.
- **A7 · Certificat dual.** Un objet positif dont l'existence exclut celle de la solution (lemme de Farkas, théorème de Hall, coupe minimale, certificats de sommes de carrés, Nullstellensatz). Prise : une dualité exacte.
- **A8 · Obstruction de symétrie.** Les symétries de l'objet cherché sont incompatibles avec celles des moyens (Galois, représentations, théorie géométrique de la complexité). Prise : un groupe.
- **A9 · Obstruction topologique.** Un invariant global (degré, cohomologie, point fixe, classe caractéristique) empêche l'existence locale de se recoller. Prise : un invariant d'homotopie.
- **A10 · Rang, degré, méthode polynomiale.** Tout objet petit engendre un espace de petite dimension ou un polynôme de petit degré, que la cible dépasse. Prise : une mesure algébrique sous-additive.
- **A11 · Restriction et adversaire.** On fixe une partie des entrées (au hasard ou par un adversaire) : l'objet petit s'effondre, la cible non. Prise : une famille de restrictions.
- **A12 · Goulot d'information.** L'information nécessaire ne peut pas traverser une coupure, un canal ou une mémoire trop étroits (communication, entropie, discrépance). Prise : une coupure.
- **A13 · Approximation.** Tout objet petit est proche d'un objet simple ; la cible est loin de tous les objets simples. Prise : une classe simple et une distance.
- **A14 · Estimation a priori et rigidité.** Une inégalité valable pour toute solution force la solution à être triviale ou d'un seul type (théorèmes de Liouville, rigidité, isopérimétrie). Prise : une inégalité.
- **A15 · Construction arithmétique impossible.** On fabrique un entier non nul trop petit, ou une forme trop divisible (irrationalité, transcendance). Prise : intégralité et taille.
- **A16 · Recherche exhaustive certifiée.** On réduit à un nombre fini de cas, vérifiés par machine (quatre couleurs, preuves SAT, Lean). Prise : une réduction finie.
- **A17 · Indépendance.** On construit deux mondes, l'un avec l'objet, l'autre sans : aucune preuve ne peut trancher (forçage, modèles symétriques). Prise : un modèle.
- **A18 · Contre-exemple construit.** L'absence d'un théorème général se prouve en exhibant un objet. Prise : la construction.
- **A19 · Barrière.** On prouve qu'une famille entière de méthodes ne peut pas aboutir (relativisation, preuves naturelles, algébrisation, localité). Prise : un monde ou une hypothèse où la méthode se trompe.

# Formes de P contre NP (pour les ponts)

F1 circuits · F2 algorithme rapide ⇒ borne (Williams) · F3 permanent contre déterminant · F4 complexité des preuves · F5 méta-complexité et magnification · F6 cryptographie (fonctions à sens unique) · F7 symétries des contraintes et promesses · F8 preuves vérifiables par sondage et approximation · F9 communication et relèvement · F10 difficulté contre hasard (générateurs pseudo-aléatoires) · F11 forme logique (pouvoir d'expression) · F12 comptage (#P, interpolation).
