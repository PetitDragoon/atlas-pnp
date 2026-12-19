# CYC-0028 · Rapport du contradicteur

## Verdict

La preuve établit que le détecteur propose et certifie H pour toute la famille décrite, sous les faits finis annoncés sur F. Je n'ai trouvé aucun contre-exemple dans cette famille. Le résultat hors famille distingue bien la perte de H à la découverte de l'existence persistante de son certificat. Le statut expérimental des faits de référence et des relectures relève du rapprochement d'audit décrit plus bas.

La critique porte sur l’[énoncé figé](../../01_PROBLEM/cycle-0028/spec.md) et la [démonstration soumise](../DRAFTS/CYC-0028.md).

## Objections examinées

1. **Une acquisition pourrait modifier l'ordre de propagation et faire disparaître une contradiction binaire.** Sous des hypothèses fixes, une fermeture enrichie sans conflit contient tous les littéraux propagés dans l'ancienne fermeture. Chaque ancienne clause résiduelle de largeur au plus deux provient d'une occurrence précise. Sous les valeurs supplémentaires, elle est satisfaite ou subsiste avec au plus autant de littéraux. Si l'ancien résidu était incompatible, sa restriction reste incompatible, y compris lorsqu'une clause devient vide. Les anciennes sondes restent éligibles car les clauses de F sont toujours présentes. L'induction sur les tours simultanés conserve donc les anciennes acquisitions par propagation.

2. **Le raccord pourrait cacher une partie de l'incompatibilité de A et B.** Pour la sonde qui falsifie p et q, les gardes disparaissent ensemble. Les deux formules sont alors présentes dans le résidu avant propagation, à tautologies et copies près. Après toute propagation sans conflit, toute clause de leur restriction non satisfaite figure encore dans le résidu de largeur au plus deux. Le test sur la conjonction entière suffit au premier tour. Cela couvre également les unités gardées et les littéraux répétés dans une clause.

3. **La sonde renforcée pourrait casser la parité dans une ancienne ternaire.** Toute conséquence ancienne s'applique déjà à F puisque tout modèle de F s'étend par p=q=1. Pour une ligne de support extérieur v et de paire intérieure (−i,j), il faut distinguer deux arguments. La fibre libre sur H réfute la paire intérieure, par le choix i=1, j=0. Pour réfuter une paire mixte avec v non forcé, on conserve l'extérieur d'un modèle qui falsifie v et l'on choisit la constante intérieure qui falsifie le littéral restant. Si v est forcé, l'unité acquise domine chaque paire contenant v. La paire intérieure reste réfutée. Enfin, le raccord a exactement une sous-clause minimale, p ∨ q. Toutes ces lignes ont donc une intersection paire avec H, quels que soient les autres succès de sonde.

4. **H pourrait se scinder ou absorber une variable fraîche dans la classe du noyau.** Les couches des littéraux 1 et 2 sont préservées par le point précédent. La somme sur un cycle impair annule les coordonnées intérieures et impose zéro à la coordonnée extérieure. La connexité des deux couches réunies force l'égalité sur tout H. L'indicatrice de H appartient elle-même au noyau et distingue la forme commune de chaque forme extérieure, y compris pour un nom frais dont les lignes auraient disparu.

5. **Une occurrence copiée ou une inversion de signe pourrait invalider le témoin brut.** Pour H, chacune des 250 anciennes occurrences touchées contient un littéral intérieur vrai sous l'affectation constante vraie. Le raccord contient alors h vrai. La vérification se fait à chaque indice brut et se transporte par la bijection signée, témoin et ports compris. Une fois les indices touchés retirés, tout modèle du résidu s'étend par ce même témoin. Cela vaut séparément dans le sous-fichier et dans l'entier et donne les deux inclusions sur les projections. La preuve transfère les valeurs historiques des tables de ports, dont les valeurs de départ demandent leur pièce finie.

6. **Un grand alphabet frais pourrait faire perdre l'uniformité.** Une ternaire normalisée engendre au plus trois paires candidates. Avec s sondes, chaque tour productif consomme au moins une sonde jusque-là infructueuse et le dernier tour vérifie la stabilisation. La borne annoncée de s(s+1) appels est valide. File d'unités, listes d'occurrences et composantes fortement connexes donnent le coût linéaire annoncé par sonde sur la formule enrichie. L'élimination dense et le contrôle des indicatrices entrent dans la borne cubique. Ces bornes reposent sur une renumérotation dense des noms effectivement lus. Elles ne mesurent ni le temps d'une implémentation particulière ni les appels au solveur des tables de ports.

## Contrôle du témoin adverse

J'ai énuméré indépendamment les 256 affectations des sept noms frais et de h à partir des treize clauses de la section 7. Le raccord isolé admet 32 modèles. Parmi toutes les unités et paires contenues dans ces clauses, la seule impliquée est p ∨ q. Pour chacune des configurations de gardes 01, 10 et 11, h peut prendre chacune de ses deux valeurs. Comme F admet chacune des constantes intérieures, l'adjonction de F préserve ces réfutations de sous-clauses.

Sous 00, le raccord propage seulement h. Les quatre binaires acceptent x=y=u=0, v=1 et les deux relations de parité restent entièrement ternaires. Leurs conséquences sur t sont incompatibles mais absentes du résidu binaire. Un modèle ancien avec h vrai satisfait les acquisitions anciennes. L'induction jusqu'au point fixe tient donc, et la ligne conservée du raccord rencontre H une seule fois. Le témoin est hors famille car il contient huit ternaires sans garde. Il borne la portée du résultat sans en contredire l'énoncé.

## Points à rapprocher des expériences

Les pièces empiriques doivent permettre à l'auditeur de retrouver les deux unités extérieures apprises, les 90 contre-modèles, la fibre libre et les couches utilisées dans la preuve. Les sorties des relectures doivent également couvrir les trois fichiers de 1 594, 1 596 et 1 597 clauses, chaque indice brut certifié et les seize mots avant et après retrait pour le bloc et l'entier, avec le transport des ports sous permutation signée. Ces pièces expérimentales n'ont pas été consultées pour cette critique indépendante.
