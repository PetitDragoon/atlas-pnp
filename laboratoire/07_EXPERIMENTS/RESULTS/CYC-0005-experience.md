# CYC-0005 · Vérification des certificats sur des circuits explicites

Depuis la racine du projet, `python3 -B laboratoire/07_EXPERIMENTS/certificats_gap_mcsp.py` reproduit les résultats avec Python 3.10 ou une version ultérieure, sans dépendance externe. Le programme lit les 16 étiquettes de portes comme des tables de vérité binaires. Il calcule la valeur du DAG point par point par une première procédure. Une deuxième procédure traite les fils comme des formes affines et construit les équations ancrées. Le contrôle énumère **toutes** les solutions du système extrait, vérifie l’ancrage et la constance du résultat, puis compare la cardinalité au rang obtenu par élimination sur F₂. [Programme](../certificats_gap_mcsp.py) · [Sortie de référence](CYC-0005-certificats.json)

## Deux complétions de la même promesse

À n=3, a=0, b=1, l’énumération intérieure des sources et des 400 choix de porte sur deux sources ordonnées donne 5 tables OUI, 33 intermédiaires et 218 NON. Chaque séparateur extérieur est évalué sur les 256 tables et comparé à son oracle. La minoration numérique commune donne q ≥ 2.

| DAG extérieur | Critère d’acceptation | Portes non affines | Tables acceptées | Rangs des systèmes extraits aux cinq points OUI |
|---|---|---:|---:|---|
| A | Une des trois variables intérieures est inessentielle. | 11 | 38 | 7, 7, 7, 7, 7 |
| B/C | La fonction intérieure est affine et dépend d’au plus deux variables. | 6 | 14 | 5, 6, 5, 5, 5 |

Les cinq ancres sont parcourues par masque de table croissant, en codant la valeur de la ligne j dans le bit j. Chaque table représentable par au plus une porte dépend d’au plus deux variables, et toute fonction d’une paire est disponible en B₂. Cela justifie l’oracle d’A. Pour B/C, l’oracle engendre directement les tables des formes γ ⊕ λ·x avec au plus deux coefficients linéaires non nuls. Le DAG les reconnaît par une autre voie, en calculant les coefficients de la forme normale algébrique à partir de t. Il accepte 9 tables intermédiaires et A les accepte toutes. Les deux séparateurs rejettent bien les 218 NON.

## Épreuve de l’addition des codimensions

Pour le DAG B/C, tout espace affine accepté a au plus 14 points. Sa cardinalité étant une puissance de deux, il a dimension au plus trois et codimension au moins cinq dans F₂⁸. Pour chaque ancre OUI, choisir un coefficient linéaire qui y est nul. En gardant ce coefficient et les quatre coefficients de degré au moins deux à zéro, il reste la constante et deux coefficients linéaires libres. L’espace ainsi défini a huit points, tous acceptés. Le programme vérifie les trois espaces de huit points, leur rang et la couverture des cinq ancres.

La codimension minimale d’un certificat est donc cinq à chacune des cinq ancres, même si l’algorithme d’extraction donne parfois un rang supérieur. La somme des cinq minima vaut 25 pour six portes non affines, d’où 25 > q+1 = 7. Ce témoin réfute la charge additive naïve de certificats minimaux à un même DAG. Il laisse ouvertes les méthodes qui démontreraient une condition supplémentaire de non-réutilisation.

## Dernière équation, partages et sorties directes

À n=2, a=0 et b=1, chacune des 16 tables a taille intérieure au plus un. Le séparateur extérieur de parité paire accepte les quatre tables OUI (constantes et projections). Il utilise zéro porte non affine et accepte huit tables parmi seize. À chaque ancre OUI, ses points acceptés forment un hyperplan de codimension un. Supprimer la dernière équation d’acceptation dans le certificat admet huit points rejetés. Remplacer q+1 par q dans l’énoncé universel serait donc faux, même sur une promesse du cycle.

Le test géométrique porte aussi sur chacune des 16 portes extérieures avec toutes les paires ordonnées des quatre sources disponibles sur deux bits et chacune des quatre ancres, soit 1 024 certificats des deux couleurs. Il contrôle séparément les 16 cas de sortie sur source et les quatre ancres d’un DAG où la sortie d’une même porte ET est réutilisée dans les deux arguments d’un XOR. Les expériences vérifient ces objets finis. Le passage aux tailles arbitraires relève de la démonstration.
