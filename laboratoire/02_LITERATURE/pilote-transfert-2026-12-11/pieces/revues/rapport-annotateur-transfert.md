# Rapport de l’annotateur « transfert »

30 notes annotées, 55 questions au total. Aucune note n’est restée sans rubrique.

Placement : chaque rubrique « ## Questions de transfert » est insérée juste avant « ## Liens Obsidian », la dernière section de chaque note. Dans les notes qui ont aussi une section « Liaisons » ou « Sources », la rubrique se trouve donc entre ces sections et « Liens Obsidian ». Rien d’autre n’a été modifié.

| Note | Mécanisme central | Questions |
|---|---|---:|
| openai-math-064 | Constance du nombre de Milnor le long d’une famille holomorphe, qui force la trivialité topologique ($f_t\circ\phi_t=f_0$) | 2 |
| openai-math-191 | Déterminant de Vandermonde sur la parabole d’un corps fini (directions deux à deux indépendantes), puis tirage et suppression | 2 |
| openai-math-047 | Coordonnée stable sans être coordonnée ; exclusion par rigidité des poids des dérivations localement nilpotentes | 2 |
| openai-math-041 | Semi-amplitude d’une classe isotrope (via une rotation hyperkählérienne), base identifiée à $\mathbb P^n$ | 2 |
| openai-math-068 | Comptage des points entiers de polytopes dilatés par inclusion-exclusion sur les faces (quasi-polynôme) ; descente par la norme | 2 |
| openai-math-131 | Mélange de la chaîne d’échanges de deux arêtes par comparaison spectrale ; les mouvements locaux ne suffisent plus si le graphe hôte est restreint | 2 |
| openai-math-231 | Sensibilité $2p_e(1-p_e)$ et facteur de variables indépendantes ; nullité d’une circulation sur un arbre, tests par cycles fondamentaux | 2 |
| openai-math-165 | Bornes de croisements par rangs et dimensions ; différence rectangulaire qui annule les effets ligne et colonne | 3 |
| openai-math-278 | Capacité de Pauli bornée puis passage à l’espérance ; classe du potentiel confrontée à la vitesse de décroissance de la densité | 2 |
| openai-math-233 | Signes indépendants par composante libre : $E[\sigma_x\sigma_y]$ vaut la probabilité d’appartenir au même amas | 1 |
| 2026-11-28-glace-quatrieme-coupe | Bilan d’une coupe invisible aux contrôles locaux ; réseau recodé en hypercube $Q_4$, classement de ses petites coupes | 2 |
| openai-math-286 | Norme de bloc constante sur une orbite et sommabilité des carrés, d’où nullité sur les orbites infinies ; dimensions entières réciproques | 1 |
| openai-math-301 | Poids d’idéal à valeurs $\{0,\infty\}$ : l’addition donne l’intersection et teste l’inclusion | 1 |
| openai-math-356 | Borne faible sur la hessienne transportée sur chaque géodésique, par des mesures concentrées et l’unicité du segment intérieur | 1 |
| openai-math-198 | Produit de projecteurs de signe qui commutent, effectué avant de sommer sur l’état partagé | 1 |
| openai-math-253 | Commutateur de permutations conditionnelles : $[g_U,h_V]=[g,h]_{U\cap V}$ | 2 |
| openai-math-206 | Composantes données par les translatés $x+U$ du sous-espace engendré ; reconstruction par paires dans le cas simple non abélien et son échec dans le cas abélien | 2 |
| 2026-11-28-quigley-minimum-largeur-quatre | Minorant par restriction : des résidus disjoints qui échappent à la largeur trois exigent chacun une clause large privée | 1 |
| openai-math-242 | Sélecteurs de cas disjoints qui fixent les variables inactives ; représentation à témoin unique par déterminisme et somme de carrés | 2 |
| openai-math-022 | Second moment de sommes pondérées d’indicatrices par blocs ; les comptes par paires ne décident pas de la couverture | 2 |
| openai-math-005 | Deux bornes incompatibles sur un même déterminant rationnel non nul ; certificat de non-nullité modulo un premier | 2 |
| 2026-12-03-resolution-stepanov-bombieri | Polynôme auxiliaire obtenu par algèbre linéaire, qui s’annule avec multiplicité ; bilan entre zéros et degré ou pôles | 2 |
| openai-math-150 | Élimination des modes de Fourier par les facteurs de phase des symétries ; seul le mode constant survit | 2 |
| openai-math-149 | Pièges polytopaux invariants (permanence uniforme) ; identité qui décompose un bilan de potentiel en flux de coupes | 2 |
| openai-math-239 | Singularité dominée par la collision de deux lignes ; mineur principal inversible d’ordre égal au rang, qui reconstruit la matrice | 2 |
| openai-math-213 | Absence d’amas infini au seuil (comparaison et assemblage de régions finies) ; couplage glouton $\ge m/7$ | 2 |
| openai-math-122 | Statistiques de traces qui séparent deux candidats dès leur premier désaccord ; mot manquant donné par différence de comptages ; seuil de $N/2$ requêtes | 3 |
| openai-math-118 | Écart non borné du programme linéaire par configurations, via une réduction qui préserve l’écart depuis la couverture de sommets | 1 |
| 43-cristallographie-tomographie-et-sat | Critère affine (le XOR de trois mots reste dans l’ensemble) ; mêmes recouvrements triples mais compatibilités opposées | 2 |
| 2026-12-07-resolution-eth-vue-comme-un-permanent-creux | Déformation polynomiale vers « petits blocs plus petit rang », dérivées aux points faciles, interpolation d’Hermite | 2 |

## Remarques pour le relecteur

- Notes où une seule question honnête a été retenue : 233, 286, 301, 356, 198, quigley, 118. Les autres pistes envisagées pour ces notes restaient dans la discipline de la note ou n’auraient transporté qu’un fait trivial ; elles ont été écartées.
- Justifications les plus conditionnelles, où les limites sont données dans le texte de la question : 278 (deuxième question, schéma potentiel contre décroissance seulement), 047 (première question, méthode des poids sans critère général), Stepanov (deuxième question, transport que la note elle-même présente comme une inférence), ETH (le résultat source n’est pas relu par des pairs).
- Vérification : un script `python3 -I` a contrôlé qu’il y a exactement une rubrique par note, placée avant « ## Liens Obsidian ». Le nombre de questions de chaque note est écrit dans `comptes.tsv`.
