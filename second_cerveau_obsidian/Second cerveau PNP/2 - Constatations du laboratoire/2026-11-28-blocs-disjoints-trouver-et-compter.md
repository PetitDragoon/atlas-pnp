---
aliases:
  - "Les 256 combinaisons du cercle : trouver un réglage et les compter tous"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-blocs-disjoints-trouver-et-compter.md"
---

# Les 256 combinaisons du cercle : trouver un réglage et les compter tous

Statut — Résultats mathématiques sur le cercle signé, avec prototype et contrôles finis  
Relevé — 2026-11-28  
Mots-clés — 3-SAT, cercle, lampes, clauses disjointes, transfert, frontière, emboîtement, recâblage, couplage, Hall, combinatoire, décomposition  
Concepts — comptage, decision, modele, compression, verification
Repasse — 2026-11-29, Claude (agent de repasse 1) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Si chaque variable figure dans au plus une clause supplémentaire de trois littéraux, en plus d’une contrainte qui interdit trois valeurs égales consécutives sur un cycle, peut-on toujours trouver une affectation qui satisfait tout ?** Oui. On groupe les variables voisines par blocs de deux, avec un bloc de trois si le cycle est impair, et l’on fait alterner les valeurs dans chaque bloc : retourner un bloc ne casse alors jamais la contrainte du cycle. Tout groupe de t clauses touche 3t variables, donc au moins t blocs, et un couplage attribue à chaque clause un bloc distinct qu’on oriente pour la satisfaire. La fiche n’établit de méthode rapide de comptage que pour certaines dispositions des clauses.

**Peut-on toujours trouver un réglage quand les clauses ajoutées sur le cercle portent sur des lampes disjointes ?** Oui, pour des clauses de trois lampes à supports disjoints. Tout groupe de t clauses touche 3t lampes, réparties dans au moins t blocs d’au plus trois lampes. Le théorème de Hall donne un bloc distinct à retourner pour satisfaire chaque clause, tout en gardant l’alternance dans les blocs.

**Est-ce aussi facile de compter tous les réglages que d’en trouver un ?** Un couplage construit un réglage en temps polynomial pour tout câblage disjoint. Le comptage exact exploite la disposition des clauses. Sur les mêmes 48 lampes, huit blocs successifs donnent 5 123 696 419 réglages, contre 3 438 121 159 en trois bandes alignées.

## En mots simples

Des variables sont rangées sur un cycle, et trois voisines ne doivent jamais prendre la même valeur. On ajoute des clauses de trois variables, chaque variable servant au plus une fois. Trouver une solution est facile : on regroupe les voisines en petits blocs qui peuvent basculer sans gêner le cycle, puis on attribue à chaque clause son propre bloc. Compter toutes les solutions est une autre affaire : il faut garder en mémoire les clauses encore ouvertes pendant qu’on parcourt le cycle, et leur nombre dépend de la façon dont elles sont disposées. Pour certaines dispositions, un découpage bien choisi garde cette mémoire petite ; pour les autres, aucune méthode rapide n’est établie.

## Ce qui a débloqué

- **Familles** — combinatoire, décomposition
- **Sphère de départ** — complexité et algorithmes (3-SAT sur un cercle avec clauses à supports disjoints)
- **Transformation** — grouper les lampes voisines en blocs alternés qu’on peut retourner sans casser la règle du cercle, puis attribuer un bloc distinct à chaque règle ; pour compter, découper le cercle en morceaux raccordés par des tables de transfert.
- **Sphère d’accueil** — combinatoire et graphes (couplages, tables de transfert)
- **Outil** — théorème de Hall ; produit de tables de taille 4 × 4 refermé sur le cercle ; résolution des intervalles emboîtés ; pliage du cercle en trois bandes. — ancrage : « Le théorème de Hall donne un bloc distinct à retourner pour satisfaire chaque clause, tout en gardant l’alternance dans les blocs. »
- **Hypothèse qui rend l’outil applicable** — chaque lampe appartient à au plus une règle supplémentaire, de sorte que t règles touchent 3t lampes, donc au moins t blocs d’au plus trois lampes. — ancrage : « Tout groupe de t clauses touche 3t lampes, réparties dans au moins t blocs d’au plus trois lampes. »
- **Forme d’obstacle levé** — il fallait satisfaire toutes les clauses à la fois sans casser la contrainte du cycle, alors qu’on savait seulement satisfaire chaque clause isolément. — ancrage : « Trouver une solution est facile : on regroupe les voisines en petits blocs qui peuvent basculer sans gêner le cycle, puis on attribue à chaque clause son propre bloc. »
- **Ce que l’outil ne donne pas** — une méthode rapide pour compter tous les réglages de tout câblage disjoint ; en 3-SAT générale, les règles peuvent partager des lampes, ce qui retire la garantie d’attribution des blocs.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le banc précédent employait 48 lampes sur un cercle. Chaque trio de voisines doit contenir une lampe allumée et une lampe éteinte. Huit règles supplémentaires portent chacune sur trois lampes distinctes. Dans le premier montage, ce sont les lampes 1, 3, 5 pour la première règle, puis 7, 9, 11 pour la suivante, et ainsi de suite. Le développement du cycle précédent gardait 256 combinaisons de règles. [[2 - Constatations du laboratoire/2026-11-28-quatre-regles-et-deux-lampes-communes|Le blocage dans le cycle précédent]]

## Trouver un réglage pour tout câblage disjoint

Réunissons les lampes voisines par blocs de deux. Si le cercle est impair, un bloc en contient trois. On fait alterner les valeurs dans chaque bloc : `01` ou `10` pour les paires, `010` ou `101` pour le bloc de trois. Chaque trio de voisines contient maintenant deux lampes opposées d’un même bloc. On peut retourner un bloc sans casser la règle du cercle.

Chaque règle supplémentaire demande qu’au moins un de ses trois littéraux soit vrai. Le programme attribue à chaque règle un bloc distinct contenant l’une de ses lampes. Il oriente ensuite ce bloc pour satisfaire le littéral choisi. Pourquoi une telle attribution existe-t-elle toujours ? Prenons, par exemple, quatre règles. Elles touchent douze lampes différentes. Comme un bloc contient au plus trois lampes, ces quatre règles touchent au moins quatre blocs. Le raisonnement vaut pour tout nombre de règles et pour tout sous-ensemble d’entre elles. C’est exactement la condition du théorème de Hall. [Article de Philip Hall](https://doi.org/10.1112/jlms/s1-10.37.26)

Le programme construit ainsi un réglage en temps polynomial, quels que soient les signes et l’emplacement des lampes de ces règles, tant que chacune des lampes appartient à **au plus une règle supplémentaire**. Les contraintes de voisinage du cercle restent présentes partout.

## Compter sur trois montages de 48 lampes

Pour le premier montage, il suffit de mémoriser les deux lampes à la sortie de chaque bloc de six. Les quatre possibilités sont `00`, `01`, `10`, `11`. Une table de quatre lignes et quatre colonnes indique combien de bouts de cercle relient chaque entrée à chaque sortie tout en satisfaisant la règle du bloc. On multiplie ces tables puis on referme le cercle en faisant coïncider la dernière sortie avec la première entrée.

Trois façons de brancher les mêmes huit règles positives à des positions impaires donnent des comptes différents.

| Disposition des règles | Comment compter | Réglages complets |
|---|---|---:|
| Huit blocs successifs | Raccorder huit copies d’une table de taille 4 × 4 | **5 123 696 419** |
| Règles emboîtées | Résoudre d’abord les intervalles intérieurs, puis replacer chacun dans la règle qui l’entoure | **4 224 873 501** |
| Trois bandes alignées | Plier le cercle en trois lignes et lire ensemble les trois lampes d’une règle | **3 438 121 159** |

Dans le premier montage, les huit blocs sont identiques. Trois produits de matrices suffisent après lecture des clauses et construction de la table. Le même raccourci, testé sur 4 096 clauses identiques à translation près, donne le compte exact en douze produits. Les entiers du calcul grandissent avec le cercle : le résultat du grand test occupe 16 515 bits.

Dans le troisième montage, un parcours ordinaire peut arriver au tiers du cercle avec les huit règles encore en cours, dans 256 situations distinguables. Le pliage change l’ordre du calcul. Une colonne garde trois paires de lampes, soit au plus 64 configurations possibles. À la fin, on raccorde la première ligne à la deuxième, la deuxième à la troisième et la troisième à la première. Il faut conserver l’information nécessaire à cette fermeture. Le nombre de configurations de colonne et le nombre de coefficients de la table sont deux mesures distinctes.

Le dénombrement porte sur **toutes** les lampes, même celles qu’aucune règle supplémentaire ne mentionne. Sur six lampes, par exemple, une seule règle positive sur 1, 3, 5 permet sept réglages sur ces trois positions. Six de ces réglages ont chacun trois prolongements possibles sur les autres lampes ; celui qui allume les trois n’en a qu’un. Cela fait 19 mots complets.

## Ce qui reste ouvert

On peut permuter les branchements dans la bande centrale pour que les trois lampes d’une même règle cessent de s’aligner. Les supports restent disjoints. Le couplage trouve toujours une solution. Sur un exemple où les trois découpages rapides échouent, le programme distingue le compte inconnu d’un compte nul. Le cycle n’établit pas de méthode rapide pour compter tous les réglages de tout câblage disjoint. En 3-SAT générale, les règles supplémentaires peuvent en outre partager des lampes, ce qui retire la garantie d’attribution des blocs.

Sur le témoin où les clauses sont rangées en grille de côté $q$, la critique décrit une quatrième lecture, cellule par cellule. Sa frontière est proportionnelle à $q$. Avec $t=q^2$ clauses, son coût est au plus $2^{O(√t)}$ pour **cette grille précise**. Cette borne est théorique. Le prototype livré teste les trois premiers découpages.

Pour reproduire les mesures enregistrées depuis la racine du dépôt, exécuter

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0037/essai.py | cmp - laboratoire/07_EXPERIMENTS/CYC-0037/mesures.json
```

[Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Programmes et mesures](../../../laboratoire/07_EXPERIMENTS/CYC-0037) · [Bilan des cinq agents](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0037-audit.md)

## Liaisons

- remplace : [[2 - Constatations du laboratoire/2026-11-28-quatre-regles-et-deux-lampes-communes|Quatre règles toutes reliées : quels groupes faut-il vraiment tester ?]] (remplace sur le témoin disjoint le développement exponentiel de)
- s'appuie sur : [[1 - Fiches de fond/26-recurrence-tests-et-largeur|Pourquoi la fusion compte juste et pourquoi la largeur reste un obstacle]] (applique à des frontières de deux lampes ou trois paires la méthode de)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-blocs-disjoints-trouver-et-compter.md`](../../../fiches/2026-11-28-blocs-disjoints-trouver-et-compter.md)
