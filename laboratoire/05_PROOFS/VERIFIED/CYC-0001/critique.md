# CYC-0001 — Relecture contradictoire du comptage

**Intervenant.** Agent contradicteur indépendant des trois explorateurs. Cette relecture porte sur la question de comptage gelée dans `08_DECISIONS/recette/spec.md`.

## Objections et cas témoins

1. **Confondre valeurs et positions changerait la réponse.** Prenons la liste `[a, a, b]` et les prédicats « vaut a » et « vaut b ». Les quatre comptes, dans l’ordre A, B, union, intersection, valent (2, 1, 3, 0). Un dédoublonnage donnerait (1, 1, 2, 0) et satisferait encore l’identité. Vérifier la seule égalité ne détecterait donc pas cette erreur d’interprétation. Dans la preuve écrite, enlever la tête retire exactement une occurrence. Dans le texte Lean, `compte` est défini par `List.countP` et `Controle.lean` énonce la cible directement avec cette opération. Ces deux éléments lèvent l’objection.
2. **L’addition naïve a une condition nécessaire et suffisante.** Elle donne le compte de l’union exactement lorsque l’intersection est vide sur les positions de la liste. Les prédicats peuvent se recouper sur des valeurs absentes. Le cas précédent vérifie l’addition naïve. Sur le singleton `[a]` avec A et B toujours vrais, les comptes valent (1, 1, 1, 1). La somme 2 contredit l’addition naïve et satisfait l’égalité corrigée. Le témoin est minimal puisque la liste vide donne quatre zéros. Avec deux occurrences communes sur `[a, a, b]`, A « vaut a » et B toujours vrai, on obtient (2, 3, 3, 2).
3. **Les masques libres imposent de préciser le domaine de l’expérience.** Sur une liste fixée comportant deux valeurs égales, un prédicat sur les valeurs doit répondre de la même façon aux deux positions. Le programme essaie aussi des masques qui les distinguent. Chaque paire de masques reste réalisable sur une liste de valeurs toutes distinctes, et toutes les entrées légitimes avec répétitions sont représentées. L’exhaustion jusqu’à la longueur 6 vérifie la relation sur ces profils. La généralisation à toute longueur repose sur la récurrence. Sa base est vide et ses quatre cas locaux couvrent toutes les réponses des deux prédicats, sans exiger d’égalité décidable sur le type des éléments.

## Contrôle indépendant exécuté

J’ai utilisé un programme Python distinct de l’expérience fournie. Pour chaque longueur de 0 à 5, il parcourt toutes les listes sur l’alphabet `{a,b,c}` par produit cartésien et les 64 paires de sous-ensembles qui définissent les deux prédicats. Pour chaque triplet (liste, A, B), il somme directement les réponses « appartient à A », « appartient à B », « appartient à A ou à B » et « appartient à A et à B » sur les occurrences. Sur les 23 296 triplets examinés, 22 272 comportaient une valeur répétée. Aucun écart pour l’identité corrigée et 11 712 écarts pour l’addition naïve.

J’ai également recalculé les totaux de l’expérience publiée. À la longueur n, les quatre profils locaux donnent 4ⁿ paires de masques. Les trois profils sans double appartenance donnent 3ⁿ paires où l’addition naïve réussit. En sommant de 0 à 6, on obtient 5 461 paires et 4 368 contre-exemples, les valeurs du fichier `07_EXPERIMENTS/RESULTS/recette_comptage.json`.

## Conclusion du contradicteur

Aucune objection mathématique ouverte contre l’identité de comptage. Le contre-exemple demandé figure dans la fiche de l’hypothèse rejetée et ci-dessus. La relecture statique des deux fichiers Lean établit comment ils représentent les occurrences. La certification de la compilation, des axiomes et du niveau final relève du dossier d’audit du cycle.
