# CYC-0072 · Classer par leurs symétries les contraintes du carnet

## Question

Le carnet manipule depuis ses premiers cycles des parités, des clauses binaires, des quotas, des relations de bord. Le théorème de Schaefer classe tout langage de contraintes booléennes en « polynomial » ou « NP-complet » selon les symétries qu’il admet. Aucune fiche ne le cite. Ce cycle demande : que dit ce théorème de chaque type de contrainte et de chaque gabarit du carnet, où le carnet a-t-il réussi **malgré** un verdict NP-complet, et grâce à quoi ?

## Modèle et conventions

- **Relation.** Un ensemble R de tuples de bits de même longueur k.
- **Symétrie (polymorphisme).** Une opération f à n arguments préserve R si, pour tous tuples t₁…tₙ de R, le tuple obtenu en appliquant f coordonnée par coordonnée est dans R.
- **Les six opérations.** Constante 0, constante 1, ET, OU, majorité à trois arguments, minorité x ⊕ y ⊕ z.
- **Langage et problème.** Un gabarit Γ est un ensemble fini de relations. CSP(Γ) : décider si une conjonction quelconque de contraintes de Γ, posées sur des variables quelconques, a une solution. Aucune restriction sur la structure de l’instance.
- **Théorème de Schaefer (1978), forme moderne.** CSP(Γ) est polynomial si une même des six opérations préserve toutes les relations de Γ ; sinon il est NP-complet. Source : vérification du 29 novembre 2026, fiche « Quelle transformation du problème choisir ? ». Les classes correspondantes sont dites 0-valide, 1-valide, Horn, dual-Horn, bijonctive, affine.
- **Littéraux signés et observations.** Quand un cycle du carnet autorise des littéraux signés, le gabarit contient toutes les variantes de signe de la relation. Quand il fixe des valeurs, le gabarit contient les deux constantes unaires.
- **Trois sources de facilité à distinguer.** Le langage (les symétries de Γ), la structure (forme de l’instance : arbre, cercle, largeur bornée, deux occurrences par variable), la promesse (l’instance est garantie d’un certain type).
- **Gabarit à promesse.** Un couple (A, B) de gabarits avec chaque relation de A incluse dans celle de B : accepter si l’instance est satisfaisable au sens de A, refuser si elle ne l’est pas au sens de B.

## Résultats attendus

- **R1 · Table des types.** Pour chaque type de contrainte de l’inventaire déposé en littérature : la liste des six opérations qui le préservent, démontrée et recalculée.
- **R2 · Table des gabarits.** Pour chaque gabarit de l’inventaire : le verdict de Schaefer, le verdict du carnet, et quand ils diffèrent la source de facilité (structure ou promesse) qui l’explique.
- **R3 · Dictionnaire.** Pour chaque restriction de structure employée par le carnet (un nombre borné de clauses hors parités, quelques variables à retirer, un arbre fourni, deux occurrences par variable, etc.), la notion connue qui lui correspond, avec sa source à contrôler, ou la mention « non identifiée ».
- **R4 · Promesses implicites.** Les couples (A, B) que le carnet utilise sans les nommer.
- **R5 · Résidu.** Les résultats du carnet que ni le langage, ni une notion connue de structure, ni une promesse n’expliquent : ce sont les candidats à une nouveauté. Pour chacun, la question précise à poser.
- **R6 · Sens de chaque maillon.** « Suffit » ou « nécessaire seulement », et l’hypothèse consommée.

## Exemples limites à traiter

- Le gabarit réduit à l’égalité, préservé par les six opérations.
- « Pas tous égaux » : préservé par la négation, par aucune des six opérations.
- La règle de la glace, deux entrantes sur quatre : NP-complète comme langage, résolue par flot dans le carnet où chaque flèche n’apparaît que dans deux sites.
- Parités et clauses mélangées : le comptage en 2^t éliminations pour t clauses hors parités.
- Le comptage : le théorème porte sur la décision ; dire ce qu’on sait du comptage pour chaque classe, source à contrôler.

## Hors périmètre

Toute conclusion sur P contre NP : ce théorème classe des langages, il ne sépare rien. La classification des gabarits à promesse, réservée au cycle suivant.

## Réussite

Niveau 3 visé : tables R1 et R2 démontrées et recalculées par énumération exhaustive, dictionnaire R3 avec ses sources marquées, et un résidu R5 court et précis. La nouveauté attendue pour le domaine est faible ; la valeur est la carte qui manquait au carnet et la liste R5.
