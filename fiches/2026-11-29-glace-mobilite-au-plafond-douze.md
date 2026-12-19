# Glace Ih de période six · chaque orientation dispose d’un mouvement au plafond douze

Statut — Résultat vérifié de CYC-0075 sur toute la fibre étiquetée de période six avec la liaison 0 de A vers B.  
Relevé — 2026-11-29  
Mots-clés — glace Ih, mobilité, cycle dirigé, orientation eulérienne, blocage, maille dirigée, certificat SAT, LRAT  
Concepts — modele, borne, restriction, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Quelle longueur de boucle suffit pour garantir un premier mouvement depuis toute orientation compatible ?** Sur le réseau de période six avec la flèche observée fixée, douze liaisons suffisent. Une orientation de référence ne permet aucun mouvement plus court, ce qui fixe exactement le seuil.

**Comment couvrir toute la fibre sans en dresser la liste ?** Une variable par liaison décrit chacun des 864 bits. Une clause fixe la lecture et 3 456 clauses imposent deux flèches dans chaque sens aux 432 sites. On exige ensuite qu’aucun des 55 857 cycles simples cachés du catalogue ne soit dirigé, en excluant ses deux sens. Cette formule est insatisfaisable. Les 313 969 ajouts de la réfutation complète ont été contrôlés jusqu’à la clause vide. Une version archivée plus courte permet de refaire la vérification avec Python seul. [Reproduction et certificat](../laboratoire/07_EXPERIMENTS/CYC-0075/experience.md)

**Que devient la question de connexité ?** Une fois le retournement effectué, l’état obtenu reste compatible. Cette garantie assure l’existence d’un voisin pour chaque état. Il reste à déterminer si tous ces voisins et ces états appartiennent à la même composante au plafond douze. La preuve de normalisation de la période quatre utilise le graphe propre à cette période. [Connexité en période quatre](2026-11-29-glace-decagones-et-connexite-de-la-fibre.md) · [Seuil pour les deux références](2026-11-28-glace-seuil-cycles-deux-orientations.md)

## En mots simples

Une flèche doit rester fixe et chaque sommet doit garder autant de flèches entrantes que sortantes. Pour pouvoir bouger, il faut une boucle suffisamment courte qui évite la flèche fixe et dont les flèches suivent toutes le sens du parcours. On cherche une orientation qui respecterait les contraintes et empêcherait chacune de ces boucles. La preuve exclut une telle orientation, sans dire si une suite de mouvements permet de passer entre deux orientations quelconques.

## Ce qui a débloqué

- **Familles** — contradiction, logique
- **Sphère de départ** — physique mathématique (orientations du réseau de glace)
- **Transformation** — Exprimer comme une formule l’existence d’une orientation compatible dépourvue de toute boucle autorisée.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Contrôler la réfutation de la formule qui cherche un état bloqué. — ancrage : « Les 313 969 ajouts de la réfutation complète ont été contrôlés jusqu’à la clause vide. »
- **Hypothèse qui rend l’outil applicable** — L’exclusion d’un mouvement doit porter sur les deux sens de chaque cycle simple caché du catalogue exhaustif. — ancrage : « On exige ensuite qu’aucun des 55 857 cycles simples cachés du catalogue ne soit dirigé, en excluant ses deux sens. »
- **Forme d’obstacle levé** — Il fallait garantir un mouvement pour toute orientation satisfaisant la lecture et les quotas. — ancrage : « Chaque orientation complète qui satisfait la lecture et les quotas dispose d’au moins un tel cycle. »
- **Ce que l’outil ne donne pas** — La possibilité de quitter chaque état laisse ouverte la connexité au même plafond.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Autres questions

**Existe-t-il un état bloqué lorsque les cycles cachés dirigés de longueur au plus douze sont autorisés ?** Non. Chaque orientation complète qui satisfait la lecture et les quotas dispose d’au moins un tel cycle. La référence P atteint la borne. Son plus court mouvement utilise exactement douze liaisons. Le plus petit plafond garantissant un premier mouvement à tout état vaut donc douze. [Démonstration](../laboratoire/05_PROOFS/DRAFTS/CYC-0075.md)
