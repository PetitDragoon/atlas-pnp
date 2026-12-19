# CYC-0047 · Projection d’une forêt de clauses

Pour un mot public fixé, toute clause d’un arbre enraciné fini peut être satisfaite simultanément si et seulement si un littéral public de l’arbre est vrai. Le théorème `CYC0047.tree_projection` le démontre pour tout nombre de fils à chaque sommet. Les arbres binaires complets de la famille principale en sont un cas particulier. [Source Lean](Arbres.lean)

## Modèle

Une clause porte une liste de littéraux publics. Le champ `sign` est la valeur du nom qui satisfait son occurrence. Le théorème `publicTrue_spec` relie le test booléen à l’existence d’un littéral vrai dans cette liste. Un même nom peut réapparaître dans plusieurs clauses et composantes, avec des signes différents. Son évaluation utilise toujours le même mot.

Le type `Orientation t` associe à chaque arête exactement un bit. Si celui-ci vaut vrai, l’occurrence privée du fils est satisfaite. S’il vaut faux, celle du père est satisfaite. Pour une présentation signée qui respecte les deux occurrences opposées d’un nom privé frais par arête, ce bit indique la vérité de l’occurrence du fils. Sa polarité détermine donc la valeur du nom privé. Le prédicat `Covered` exige pour chaque sommet un appui de son père, d’un de ses fils ou d’un littéral public. À la racine, le paramètre d’appui du père vaut faux.

## Démonstration et recollement

La nécessité s’établit par induction sur l’arbre. Un sommet sans appui de son père et sans littéral public vrai doit recevoir l’appui d’un fils. L’arête correspondante ne satisfait alors pas ce fils. L’hypothèse d’induction y donne un littéral public vrai dans son sous-arbre.

Pour la réciproque, `orient` attribue au père l’arête de chaque fils dont le sous-arbre contient un littéral public vrai. Les autres fils obtiennent l’appui de leur père. Le lemme `orient_covers` vérifie par induction que cette affectation couvre un sous-arbre dès qu’il contient un littéral public vrai ou reçoit l’appui de son père.

Le théorème `forest_projection` construit une affectation privée simultanée pour toutes les composantes à partir de leurs témoins et du mot commun. Avec zéro composante la condition universelle est vraie. Le corollaire `isolated_projection` traite la clause publique isolée et donne faux si sa liste est vide. Le lemme `resolve_leaf` élimine un pivot booléen entre deux clauses en établissant l’équivalence avec la disjonction de leurs parties résiduelles.

## Vérification et portée

Depuis la racine du projet, exécuter `.outils/lean-4.24.0-darwin_aarch64/bin/lean laboratoire/06_LEAN/CYC-0047/Arbres.lean`. Lean 4.24.0 termine avec le code 0. Les commandes `#print axioms` donnent `propext` et `Quot.sound` pour `tree_projection` et `forest_projection`, et `propext` pour `resolve_leaf`.

La formalisation commence à l’arbre enraciné où chaque arête représente déjà un nom privé distinct à signes opposés. La lecture du DIMACS, les contrôles d’incidence et de signe, la reconnaissance des cycles, la correspondance du générateur avec cette représentation, l’implémentation des comparateurs P et D et leurs coûts relèvent des autres pièces du cycle. La construction Lean de l’orientation peut recalculer la présence d’un appui dans des sous-arbres. Sa preuve établit l’existence du témoin.
