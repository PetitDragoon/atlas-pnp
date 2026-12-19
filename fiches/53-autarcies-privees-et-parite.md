# Retrouver les variables qui masquent une parité

Statut — Démonstration locale et expériences reproductibles de CYC-0019  
Relevé — 2026-11-28  
Mots-clés — autarcie privée, parité gardée, clauses impliquées, XOR, anneau, tore, 2-SAT, 117 clauses, 360 clauses, 899 clauses  
Concepts — affine, coupure, compression, verification, modele, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Comment retirer des variables internes sans perdre un seul choix possible pour les variables visibles ?** Il suffit de fixer des variables internes de façon qu’elles satisfassent à elles seules toutes les clauses qui les mentionnent. Après leur retrait, chaque solution du reste se complète avec les mêmes valeurs internes. Le nombre de solutions complètes peut changer.

**Que préserve le retrait d’une autarcie sur les variables privées d’un bloc SAT ?** Si ses littéraux satisfont toutes les clauses touchées, l’affectation privée se recopie dans tout modèle du résidu. Chaque mot de bord garde son verdict d’existence. Le nombre de prolongements peut changer.

**Pourquoi les domaines candidats locaux peuvent-ils manquer une autarcie de 25 variables ?** Dans la grille périodique 5 × 5, suivre un seul littéral sépare cinq cycles. Les contraintes horizontales et verticales les lient tous. Sur le bloc de 269 clauses, les 188 domaines proposés échouent.

## En mots simples

On veut simplifier une formule tout en gardant exactement les choix possibles pour les variables visibles. Si un groupe de variables internes suffit à satisfaire toutes les clauses qui le touchent, on peut mettre ces clauses de côté. On complète ensuite chaque solution du reste en recopiant les mêmes valeurs. La difficulté est de trouver le groupe entier quand chacune de ses parties paraît indépendante. Dans la grille étudiée, les liens horizontaux et verticaux obligent à prendre tout le groupe.

## Ce qui a débloqué

- **Familles** — décomposition, logique
- **Sphère de départ** — logique et preuve
- **Transformation** — Isoler les clauses qu’une affectation interne suffit à satisfaire, puis décider sur les clauses restantes.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Retirer les clauses touchées et prolonger chaque modèle restant avec l’affectation privée. — ancrage : « Une fois ces clauses retirées, tout modèle du reste se prolonge en recopiant l’affectation, sans toucher au bord. »
- **Hypothèse qui rend l’outil applicable** — Chacune des clauses qui mentionnent une variable choisie doit être satisfaite par un littéral privé déjà fixé. — ancrage : « Une autarcie privée est une affectation de quelques variables internes qui satisfait, par ses propres littéraux, toutes les clauses où l’une de ces variables apparaît. »
- **Forme d’obstacle levé** — Il fallait pouvoir enlever des clauses sans changer les choix visibles qui admettent une solution. — ancrage : « Chaque réglage visible conserve donc son verdict. »
- **Ce que l’outil ne donne pas** — La vérification d’un groupe donné ne borne pas la taille du groupe à découvrir.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Une autarcie privée est une affectation de quelques variables internes qui satisfait, par ses propres littéraux, toutes les clauses où l’une de ces variables apparaît. Une fois ces clauses retirées, tout modèle du reste se prolonge en recopiant l’affectation, sans toucher au bord. Chaque réglage visible conserve donc son verdict. Le nombre de prolongements privés peut changer. [Preuve et coût](../laboratoire/05_PROOFS/DRAFTS/CYC-0019.md) · [Lemme vérifié en Lean](../laboratoire/06_LEAN/CYC-0019/formalisation.md)

Dans le fichier de **117 clauses**, fixer 11 à zéro et 12 à un suffit à satisfaire 20 des 39 clauses du bloc. Les 19 autres révèlent les deux étages de parité. Dans le fichier de **75 clauses** où une clause relie les étages, aucun ensemble de variables privées ne peut jouer ce rôle. La clause gênante est en revanche une conséquence des deux implications 10 → 5 et 5 → 7. Le détecteur trouve ce chemin en excluant la clause de son graphe. La retirer rétablit la compilation exacte. [Essais sur les DIMACS historiques](../laboratoire/07_EXPERIMENTS/CYC-0019/temoins.json)

## Quand il faut fixer tous les auxiliaires

Les nouveaux montages relient r variables privées en cycle. Une affectation vraie doit se propager vers le successeur, et une affectation fausse vers le prédécesseur. Tout certificat non vide doit donc couvrir les r variables, même si l’on cherche aussi parmi les anciens fils du bloc. Le support visible reste « garde vraie ou parité paire ». Le choix de r est libre dans la famille uniforme. Aucune taille fixe de domaine ne couvre tous ces montages.

Deux fichiers de **360 clauses et 39 variables** précisent la difficulté. Dans le premier, les mêmes couples de littéraux du cycle se répètent. Ils révèlent les onze auxiliaires et le vérificateur 2-SAT autorise la suppression de 110 clauses. Dans l’autre, les arcs sont distribués entre des cycles différents. Le détecteur par couples refuse au bloc et à la racine. Le regroupement des ternaires autour d’un même littéral retrouve les onze noms, puis le même vérificateur certifie leur retrait au bloc. [Table comparative](../laboratoire/07_EXPERIMENTS/CYC-0019/experience.md) · [Témoin dispersé](../laboratoire/07_EXPERIMENTS/CYC-0019/anneau-disperse.cnf)

Dans une troisième construction, 25 auxiliaires occupent les points d’une grille périodique 5 × 5. Un littéral ne montre que cinq cycles séparés. Ensemble, les contraintes horizontales et verticales forcent pourtant les 25 variables à participer à la même autarcie. Le fichier a **899 clauses**. Sur le bloc de 269 clauses, aucun des 188 domaines proposés ne convient. Présenter les 25 noms au vérificateur lui permet de retirer 250 clauses, puis de retrouver les 12 mots sur 16. L’obstacle démontré sur les plans finis de taille croissante concerne la recherche par littéral. Sur le DIMACS entier de 899 clauses, les noms absents des binaires donnent directement les 25 auxiliaires en un parcours. Le même critère retrouve les onze auxiliaires du DIMACS dispersé de 360 clauses, avant et après renommage signé. [Contrôle depuis les fichiers entiers](2026-11-28-autarcies-par-occurrences-binaires.md) [Preuve complémentaire](../laboratoire/07_EXPERIMENTS/CYC-0019/par_litteral.md) · [DIMACS vérifiable](../laboratoire/07_EXPERIMENTS/CYC-0019/tore-5x5.cnf)
