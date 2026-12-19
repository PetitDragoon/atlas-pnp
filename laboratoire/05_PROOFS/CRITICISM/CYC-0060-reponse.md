# CYC-0060 · Réponse de l’auteur à la contradiction

Le 28 novembre 2026, j’accepte les délimitations de la [critique indépendante](CYC-0060-critique.md). Elles s’appliquent à la [preuve déposée](../DRAFTS/CYC-0060.md), d’empreinte SHA-256 `6a6683ba2fc5b0e3ef1f05eaa2349cd6e8326c2ebb74d469c603d755aa88cf9e`.

- **Polarités.** Inverser dans tout le fichier la polarité d’une variable transporte les modèles par la bijection qui complémente ce bit. La reconnaissance stricte exige des fenêtres uniformes dans les signes fournis. Sur la base à cinq lampes, l’inversion de la lampe 1 conserve les dix modèles et laisse seulement deux des cinq supports uniformes opposés. Pour une modification limitée à une règle qui retourne un littéral central et conserve l’autre, ce dernier reste commun et garantit l’extraction du cercle. L’intersection des règles encore visibles décide ensuite du statut strict.
- **Lecture du DIMACS.** La borne fine de $O(Lb)$ pour convertir le texte porte sur des champs valides de valeur codable sur $O(b)$ bits. Un lecteur qui construit d’abord un entier démesuré avant de constater qu’il sort de l’intervalle déclaré doit comptabiliser séparément cette conversion. Le test du nombre de supports précède l’allocation des tables de taille $n$.
- **Limite du mode étendu.** Sur le cercle à huit lampes, ajouter $(1,3,5)$ et $(-1,-3,-5)$ introduit un neuvième support opposé. L’extracteur refuse. Le cercle initial constituerait pourtant un certificat si on le lui fournissait, avec une règle dans le groupe principal et l’autre comme exception. L’énumération donne 38 modèles. La complétude de la recherche d’une exception et la borne de six transferts s’appliquent après certification du cercle.

Les objections confirment le théorème strict dans le domaine énoncé.
