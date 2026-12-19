# Lecture des PDF de l'inventaire · 11 décembre 2026

Lecture de la direction, après l'accord de l'auteur du carnet du 11 décembre 2026. Les deux PDF sont rangés dans `bibliotheque/` (hors git) et inscrits à son index. Leur texte a été extrait par Ghostscript. Le troisième ouvrage demandé, *Les petits cailloux* de Poizat (1995), n'a pas de copie légale gratuite : il n'a pas été téléchargé.

## Questions et réponses

**La version 1 de Brown, Freedman, Lin et Susskind écarte-t-elle le flot de Ricci ?** Oui. Sa note 22 dit que le flot de renormalisation de la géométrie de complexité « cannot be Ricci flow » : les points fixes conjecturés ne sont pas des métriques d'Einstein. La proposition D4 passe de « voisine » à « déjà évoquée, et écartée par ses auteurs ».

**Beals et Thakur lisent-ils P contre NP comme une question sur des séries formelles ?** Non. Ils classent les séries de Laurent sur un corps fini par classes d'espace, où somme, produit et inverse restent dans la classe (théorèmes 2 à 4). Pour le temps, ils posent une question ouverte : quelles classes de temps ont de bonnes propriétés algébriques, puisque le produit naïf coûte un temps exponentiel (dernière section, p. 817). TB reste « voisine ».

**Que change cette lecture pour l'inventaire ?** Le lemme du contradicteur F répond à la question de Beals et Thakur pour la classe P : le produit de Cauchy garde P si et seulement si Mod_q P = P. Cela illustre la loi de la monnaie algébrique : en espace, la somme est gratuite ; en temps, elle coûte un compte modulo q. `[Inférence]` Ce lemme semble immédiat une fois posé, et il est peut-être déjà connu ; son antériorité est à vérifier dans les travaux qui citent Beals et Thakur.

## Détails

- **Brown, Freedman, Lin et Susskind**, arXiv 2111.12700v1, titre de la v1 « Effective Geometry, Complexity, and Universality ».
  - Note 22 (ligne 847 du texte extrait) : le flot de Ricci est écarté parce que les points fixes conjecturés ne sont pas des métriques d'Einstein.
  - Le texte emprunte le langage de la renormalisation (« UV/IR decoupling »), sans flot géométrique explicite.
  - Le moteur de recherche d'E2 avait annoncé cette note ; E2 ne l'avait pas trouvée dans le texte de PMC, et pour cause : elle n'est que dans la v1.
- **Beals et Thakur**, IMRN 1998, no 15.
  - Théorèmes 2, 3 et 4 : DSPACE(S) et NSPACE(S), pour S(n) ≥ n, sont clos par somme, produit et inverse.
  - Le produit se calcule en parcourant tous les couples (i, N − i) dans l'espace réutilisé (théorème 3).
  - Remarques après le théorème 5 : clôture par dérivée et par dérivée logarithmique ; produit de Hadamard ; caractérisation logique de PSPACE.
  - Questions finales : les « good time complexity » classes avec de bonnes propriétés algébriques, sans réponse.
  - Rien sur NP comme projection ou diagonale de séries.
