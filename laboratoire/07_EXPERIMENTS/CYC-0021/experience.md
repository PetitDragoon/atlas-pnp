# CYC-0021 · Deux moyens de masquer les occurrences binaires du tore

28 novembre 2026. Chaque recherche reçoit uniquement le DIMACS entier. La table de correspondance des variables, les quatre ports et la liste des clauses historiques du bloc servent au contrôle après découverte. Le constructeur connaît la séparation entre bloc et extérieur pour leur attribuer des noms frais distincts. La campagne relit le fichier de 899 clauses et les deux nouveaux DIMACS. [Script de campagne](masques.py) · [Mesures et empreintes SHA-256](campagne.json)

| DIMACS entier | Noms | Binaires | Noms proposés par l’absence de binaires | Rang, dimension du noyau | Domaine trouvé | Occurrences touchées | Résidu bloc / entier |
|---|---:|---:|---:|---|---:|---:|---|
| [Tore initial, 899 clauses](../CYC-0019/tore-5x5.cnf) | 67 | 643 | 25 | 66, 1 | 25 | 250 | 19 / 649 |
| [Toutes les clauses ternaires, 1 592 clauses](tore-ternaire.cnf) | 71 | 0 | 71 | 70, 1 | 25 | 250 | 46 / 1 342 |
| [Chaque nom présent dans une binaire, 924 clauses](tore-sature.cnf) | 67 | 668 | 0 | 66, 1 | 25 | 275 | 19 / 649 |

### Conservation des modèles et des mots du bord

Quatre clauses ternaires remplacent chaque ancienne binaire. Le même choix zéro pour les quatre noms frais prolonge simultanément tous les anciens modèles. Réciproquement, un gadget satisfait impose l’ancienne disjonction. Les 16 valuations du gadget sont testées. Dans le second masque, 25 implications sont ajoutées entre voisins du tore. L’ancienne affectation qui ne met à vrai que le premier auxiliaire parmi les 25 peut violer la nouvelle clause (−11, 16). Les projections sur tous les noms hors des 25 auxiliaires sont préservées, car une affectation constante de ceux-ci prolonge tout modèle du résidu. [Construction et témoin](masques.py) · [Démonstration](../../05_PROOFS/DRAFTS/CYC-0021.md)

Pour chaque masque, le script teste la présentation canonique et les graines 21 et 1592. Chaque graine permute les noms, inverse de façon cohérente les signes de la moitié d’entre eux, et mélange l’ordre des clauses et de leurs littéraux. Sur chacune des six entrées, un seul candidat est proposé. Le témoin signé produit et les deux témoins constants transportés satisfont toutes les occurrences touchées. Les ensembles exacts d’indices sont comparés à travers la permutation. Le bloc brut constitue dans chaque cas un nœud sélectionné et garde ses quatre ports.

Les 16 affectations des ports sont fixées tour à tour. Avant comme après retrait, le bloc en admet 12, exactement celles où la garde vaut un ou la somme des trois données est paire. Sur le fichier entier, la clique extérieure réduit ces possibilités à `0111`, `1011`, `1101`, `1111`, dans l’ordre données puis garde. Cela donne 428 appels à DPLL avec le fichier historique, dont 12 tests de satisfaisabilité globale sans fixation. Ces appels contrôlent l’expérience et sont absents de l’algorithme de découverte. [Détail des six présentations](campagne.json)

### Résistance à une clause impliquée

Le gadget de la binaire historique (−1, 7) implique toute ternaire qui la contient. On vérifie directement que le bloc avec 1 vrai et 7 faux est insatisfaisable. Ajouter l’une des ternaires ci-dessous conserve tous les modèles du fichier masqué et les 12 mots admis localement. L’auxiliaire positif ajouté permet à l’autarcie tout-vrai de satisfaire elle-même la nouvelle occurrence.

| Ajouts à la version à 1 592 clauses | Rang | Recherche directe | Recherche avec une omission | Occurrences certifiées sur le domaine fourni |
|---|---:|---|---|---:|
| (−1, 7, 11) | 71 | Aucun candidat | Les 25 auxiliaires | 251 |
| Deux occurrences de (−1, 7, 11), littéraux réordonnés | 71 | Aucun candidat | Les 25 auxiliaires | 252 |
| (−1, 7, 11) et (−1, 7, 12) | 71 | Aucun candidat | Aucun certificat | 252 |

La variante omet un **support non signé distinct** pour proposer les domaines, avec toutes les colonnes d’origine. Elle vérifie ensuite toutes les occurrences brutes de la formule intacte, y compris celles de ce support. Omettre un support extérieur à une base de lignes laisse le rang et le noyau inchangés. Il suffit donc d’essayer les supports d’une seule base, ici 71. Une occurrence (−1, 7, −11) à la place de la seconde copie impose le signe contraire sur 11 et fait échouer le certificat. Si une restriction rétablie comporte trois noms sans être tautologique, le vérificateur limité à 2-SAT refuse le domaine. Ces deux cas ont chacun une assertion dédiée. [Calcul et contrôles](omission.py) · [Mesures des trois essais](omission.json)

### Contrôles du repéreur et commandes

Les contrôles comparent les classes calculées par élimination à l’énumération exhaustive sur 1 609 petites matrices. Ils vérifient aussi 16 configurations signées sur une paire, sept cas dégénérés, 96 permutations signées et des identifiants espacés dépassant 10¹⁸. L’ajout de 80 ternaires disjointes porte la dimension du noyau à 161 et conserve le seul certificat du tore. Deux copies disjointes donnent deux certificats distincts. [Contrôles du noyau, des signes et des occurrences brutes](controles_incidence.py)

Depuis la racine du projet, les deux premières commandes appliquent le repéreur au fichier entier. Les trois suivantes rejouent les mesures et contrôles indépendants.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0021/incidence.py --cnf laboratoire/07_EXPERIMENTS/CYC-0021/tore-ternaire.cnf
python3 -B laboratoire/07_EXPERIMENTS/CYC-0021/incidence.py --cnf laboratoire/07_EXPERIMENTS/CYC-0021/tore-sature.cnf
python3 -B laboratoire/07_EXPERIMENTS/CYC-0021/masques.py | cmp - laboratoire/07_EXPERIMENTS/CYC-0021/campagne.json
python3 -B laboratoire/07_EXPERIMENTS/CYC-0021/omission.py | cmp - laboratoire/07_EXPERIMENTS/CYC-0021/omission.json
python3 -B laboratoire/07_EXPERIMENTS/CYC-0021/controles_incidence.py
```
