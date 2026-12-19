---
aliases:
  - "Détecter une parité avant la fusion et comprendre un refus"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/39-detection-parite-masquee.md"
---

# Détecter une parité avant la fusion et comprendre un refus

Statut — Démonstration mathématique et campagnes reproductibles de CYC-0010  
Relevé — 2026-11-27  
Mots-clés — parité gardée, SAT, XOR, élimination de Gauss, paquets de clauses, lecture anticipée, variables privées, 3-CNF masquée, coNP, reconnaissance de parité, algébrisation, décomposition  
Concepts — affine, compression, decision, coupure, barriere, modele, verification, borne, transfert
Repasse — 2026-11-29, Claude (agent de repasse 1) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Comment éviter qu’une contrainte de parité, écrite sous forme de petites clauses, fasse exploser le nombre de clauses quand on élimine des variables internes ?** On reconnaît la parité avant d’éliminer : sur trois mêmes variables, quatre clauses qui interdisent exactement une classe de parité valent une équation modulo deux. Les clauses restantes qui touchent les variables internes se traitent par une branche par littéral, et chaque branche s’élimine comme un système linéaire. Sur la chaîne de parité gardée à 64 données, le calcul lit 253 clauses et fait 63 additions de lignes, alors qu’une liste explicite de clauses sur le même bord en demanderait 2⁶³.

**Comment reconnaître une parité cachée dans des paquets de clauses ternaires ?** Sur une même portée, quatre clauses qui interdisent une classe de parité donnent une équation sur F₂. Le compilateur traite les littéraux résiduels par branchement puis projette les équations par élimination de Gauss.

**Pourquoi un support sur deux ports décrit par une seule équation peut-il rester difficile à identifier ?** Même avec une 3-CNF satisfaisable et la promesse que son support est l’égalité ou l’ensemble des quatre paires, reconnaître le cas de l’égalité est coNP-difficile.

## En mots simples

Une formule peut cacher une contrainte de parité, c’est-à-dire une condition sur le nombre pair ou impair de variables vraies, sous la forme de nombreuses petites clauses. Écrite comme une liste de clauses sur le bord d’un sous-problème, une telle contrainte demande un nombre de clauses qui double à chaque variable ajoutée, alors qu’une seule équation la résume. On sait la retrouver quand ses clauses arrivent en paquets complets sur les mêmes variables. Si l’on brouille ces paquets avec des choix intermédiaires puis des copies de variables, la signature disparaît et le programme refuse de conclure. Même dans le cas le plus simple, avec deux variables au bord et deux comportements promis, décider lequel est présent est au moins aussi dur que montrer qu’une formule n’a pas de solution.

## Ce qui a débloqué

- **Familles** — algébrisation, décomposition
- **Sphère de départ** — complexité et algorithmes (projection de 3-CNF le long d’un arbre de sous-problèmes)
- **Transformation** — lire les clauses d’un sous-arbre avant de projeter ses descendants, remplacer quatre clauses ternaires d’une même portée qui interdisent une classe de parité par une équation binaire, et brancher sur chaque littéral résiduel.
- **Sphère d’accueil** — algèbre (équations sur F₂)
- **Outil** — élimination de Gauss dans chaque branche ; descripteur du bord à deux branches, « garde vraie » ou « somme des données paire ». — ancrage : « Chaque branche se projette par élimination de Gauss. Sur la chaîne de parité gardée, le descripteur du bord comporte deux branches, « garde vraie » ou « somme des données paire ». »
- **Hypothèse qui rend l’outil applicable** — les quatre clauses d’un paquet figurent sur une même portée ; après masquage par des choix privés, une condensation de deux noms privés portant les mêmes quatre occurrences retrouve les clauses sur les 14 présentations de la première famille adverse. — ancrage : « Quatre clauses ternaires d’une même portée qui interdisent exactement une classe de parité deviennent une équation binaire. »
- **Forme d’obstacle levé** — il fallait décrire le bord d’une chaîne de parité, dont la liste explicite de clauses double à chaque donnée, alors qu’on savait seulement manipuler des clauses une à une. — ancrage : « Écrite comme une liste de clauses sur le bord d’un sous-problème, une telle contrainte demande un nombre de clauses qui double à chaque variable ajoutée, alors qu’une seule équation la résume. »
- **Ce que l’outil ne donne pas** — copier un port du choix et imposer l’égalité des copies brise la signature, et les huit essais de cette variante aboutissent à un refus ; sur un bord de deux noms, identifier le support « x=y » ou « toutes les paires » est coNP-difficile, même sous promesse et sur une 3-CNF satisfaisable.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Le compilateur lit les clauses d’un sous-arbre avant la projection de ses descendants. Quatre clauses ternaires d’une même portée qui interdisent exactement une classe de parité deviennent une équation binaire. Une clause résiduelle qui touche les coordonnées privées se traite par une branche par littéral. Chaque branche se projette par élimination de Gauss. Sur la chaîne de parité gardée, le descripteur du bord comporte deux branches, « garde vraie » ou « somme des données paire ». À 64 données, le calcul lit 253 clauses du bloc et effectue 63 additions de lignes, tandis qu’une CNF explicite sur ce même bord demande 2⁶³ clauses. [Règle et démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0010.md) · [Tests de la chaîne](../../../laboratoire/07_EXPERIMENTS/CYC-0010/experience.md)

Remplacer chaque clause ternaire par un choix privé entre ses littéraux masque tous les paquets et préserve le support projeté. Une condensation de deux noms privés portant les mêmes quatre occurrences permet de retrouver les clauses sur les 14 présentations de la première famille adverse. En copiant un port du choix et en imposant l’égalité des copies, on brise cette signature tout en conservant le support. Les huit essais de cette variante aboutissent à un refus. [Masquage et réparation locale](../../../laboratoire/07_EXPERIMENTS/CYC-0010/masquage.md) · [Attaque de la réparation](../../../laboratoire/07_EXPERIMENTS/CYC-0010/ports_copies.py)

Sur un bord de deux noms, les supports « x=y » et « toutes les paires » tiennent chacun en au plus une équation. Même sous cette promesse et sur une 3-CNF globalement satisfaisable, identifier lequel des deux supports est présent est coNP-difficile. La réduction donne un nœud réel du sélecteur. Un certificat d’extension d’un mot inégal permet de vérifier le cas universel sous la promesse. [Réduction et vérification](../../../laboratoire/07_EXPERIMENTS/CYC-0010/egalite.py) · [Preuve complète](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0010.md)

## Liaisons

- résout : [[1 - Fiches de fond/35-compression-non-constante-aux-fusions|Reconnaître et comprimer un support non constant pendant une fusion]] (compile directement la parité gardée qui bloquait)
- résout : [[1 - Fiches de fond/22-fusion-clauses-parites|Compter les solutions en réunissant deux sous-arbres de clauses]] (retrouve des équations de parité à partir de clauses avant la projection de)
- éprouve : [[1 - Fiches de fond/32-choisir-arbre-et-supports|Choisir l’arbre des clauses et éprouver le choix du format de SAT]] (éprouve la sensibilité au recodage sur le même sélecteur que)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/39-detection-parite-masquee.md`](../../../fiches/39-detection-parite-masquee.md)
