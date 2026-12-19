# CYC-0066 · Audit

Lus : `spec`, `formalisation`, `critique`, `experience`. `demonstration` non ouverte. Aucune erreur invalidante ; réserves de portée et de rédaction.

## 1. Classe E et D_6

**Redémontré.**
- *Suffisance.* Un décideur déterministe exponentiel d'un langage hors N_6 est une source de C-427 à tableau unique ; W′ est dans E.
- *Nécessité, pour la méthode seulement.* Un sélecteur de E livrant un tableau vérifiable d'une source hors N_6, même avec paramètre de O(n) bits essayé exhaustivement, place cette source dans E. Correct mais quasi tautologique, et relatif à l'exposant 6 du vérificateur.
- *D_6 ⟹ NP ≠ EXP.* Sens et justification corrects (NP ⊆ N_6, E ⊆ EXP).
- *Encadrement absent des pièces.* E = NE ⟹ D_6 par la hiérarchie non déterministe, donc P = NP ⟹ D_6 et ¬D_6 ⟹ P ≠ NP. La réciproque NP ≠ EXP ⟹ D_6 ne s'obtient pas par bourrage, qui ne descend pas. « Équivalence à contrôler » devrait se lire « équivalence non connue ».

**De mémoire, sans source consultée.** Aucune hiérarchie classique ne sépare un temps déterministe d'un temps non déterministe plus petit sous l'écart exponentiel. La diagonalisation de Žák exige un diagonaliseur non déterministe. NP ≠ EXP est ouvert et ne relativise pas (oracle de Heller, à confirmer). D_6 est un problème ouvert, hors de portée d'une diagonalisation connue.

## 2. Construction par le compte

**Redémontré.**
- A_M ∈ NE : au plus 2^(bn) tableaux de 2^O(n) bits.
- Cohérence : pour h = r(x) ≥ 1 la liste est exhaustive ; A_M y coïncide avec le W de C-427.
- Contre-exemple recalculé : 111, 011, 001 pour h = 1, 2, 3. Bien traité, la preuve n'utilise que h exact. Réserve de rédaction dans `critique` : l'exemple h < r est une sous-estimation ; une borne supérieure vide la liste.
- H_s suffit pour NE : le décideur devine le circuit spécialisé sans connaître a ni h. Le bourrage deviné plafonné à 2^n pas reste sûr.
- H_c suffit pour NE ∩ coNE ; la réciproque pour A_M est correcte.
- Les lignes « une requête » et « non adaptatif » sont de simples corollaires de NE ⊆ E^NP[1] ⊆ E^NP_∥ : trois lignes, un théorème.

**Ajouts.** D_6 ⟹ H_c ⟹ H_s. De mémoire, aucune hiérarchie n'est connue pour des sources à peu de témoins.

**Lu.** Exposant 6 uniforme pour toute machine source (hérité de C-427).

## 3. Descente par bourrage

**Redémontré.** Simulation en 2^O(n^k), bourrage à dm, restriction des zéros, borne 2^(m^(1/k²))/K : lecture correcte, recalculée sur huit cas.

**Réserves.** L'appartenance à E est conditionnelle à H(T), le langage dépend de k, la borne ne vaut qu'aux longueurs d·n^k. Ce n'est pas G(E). Le tableau final omet ces descentes sous H(T) seul.

## 4. Témoins faciles

**Redémontré.** L'inversion et les cinq seuils. Délimitation correcte : hypothèse illustrative, aucun p établi ; la perte détruit la borne démontrable par cette inversion, pas le taux réel.

**Réserves.** La `formalisation` ne cite que le premier régime : n·log n tombe aussi pour tout p > 1, n^(1/δ) dès que δp ≥ 1. De mémoire, le lemme de Murray–Williams suppose une borne sur une classe entière et perd par composition ; il ne livre pas tel quel un langage fixé avant T. Sources non contrôlées.

## 5. Portée

Le tableau ne dépasse pas le démontré s'il est lu « sous hypothèse ». Il est redondant (lignes à requêtes) et incomplet (point 3).

**Non :** le cycle n'établit pas qu'aucune classe sous E^NP n'admet de transfert sans hypothèse. Il prouve des suffisances et des nécessités relatives à une méthode. Une telle impossibilité serait fausse si D_6 est vraie. Aucune classe n'est montrée strictement sous E^NP ; aucun obstacle au sens du `spec` n'est démontré.

## 6. Niveau et décision

**Niveau 3** pour R0, R1, R2, R4, limités aux théorèmes conditionnels. **Niveau 1** pour R3.

**Décision : corriger**, puis clore. À corriger : chaîne D_6 ⟹ H_c ⟹ H_s et E = NE ⟹ D_6, fusion des lignes à requêtes, lignes de descente sous H(T), libellé de l'équivalence.

**Reste sur l'obstacle entier : inchangé.** Chaque descente exige une hypothèse au moins aussi dure que NP ≠ EXP, ou de statut inconnu. Question réorientante : existe-t-il une source hors N_6 à sous-famille de témoins désignable et petite ?
