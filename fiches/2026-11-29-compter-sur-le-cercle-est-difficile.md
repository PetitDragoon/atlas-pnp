# Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ?

Statut — CYC-0073 clos au niveau 3. Théorème démontré, corrigé par la critique, éprouvé par le calcul et audité ; priorité bibliographique indéterminée.  
Relevé — 2026-11-29  
Mots-clés — comptage, #P-complet, cercle, pas tous égaux, supports disjoints, matrice de transfert, interpolation, réduction de Turing, écart formel, largeur arborescente, incidence planaire  
Concepts — comptage, borne, transfert, recollement, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment compter toutes les configurations admissibles quand chaque règle supplémentaire doit porter sur des positions qui lui sont propres ?** Chaque occurrence d’une même variable reçoit sa propre position. On compte les configurations pour plusieurs espacements entre occurrences. De ces valeurs on déduit le compte à l’espacement zéro, qui est exactement celui de la formule de départ.

**Peut-on compter en temps polynomial les mots du cercle pour tout câblage disjoint ?** Non, sauf si tout comptage de modèles est polynomial : le problème est #P-complet. C’était la question laissée ouverte par la fiche sur les blocs disjoints. [C-457](../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-457)

**Quand le comptage redevient-il facile ?** Quand la largeur arborescente de l’instance est bornée, fenêtres comprises. Le cas des câblages planaires, ouvert à la clôture de ce cycle, est tranché par la [fiche suivante](2026-11-29-compter-sur-le-cercle-sans-croisement.md) : le comptage y reste #P-complet. [C-458](../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-458)

## En mots simples

Chaque règle exige ses propres positions, même si deux règles parlent du même choix. Il faut donc donner plusieurs places à ce choix, au risque de lui attribuer des valeurs différentes. On compte les configurations en faisant varier la distance entre ces places. Les nombres obtenus suivent une loi qui permet de retrouver leur valeur lorsque la distance devient nulle. Cette valeur compte les solutions de la formule initiale.

## Ce qui a débloqué

- **Familles** — réduction, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Ramener le compte des modèles d’une formule à plusieurs comptes de mots circulaires, puis évaluer la loi d’espacement à l’écart formel zéro.
- **Sphère d’accueil** — algèbre
- **Outil** — Extrapoler à l’écart formel zéro à partir des comptes mesurés à des espacements réalisables. — ancrage : « On mesure donc le compte à plusieurs écarts réels, puis on en déduit la valeur à l’écart zéro, qu’aucun cercle réel ne réalise. »
- **Hypothèse qui rend l’outil applicable** — La dépendance du compte à l’écartement est une somme de puissances de bases connues. — ancrage : « Mais ce compte varie avec ℓ selon une loi régulière : une somme de puissances de nombres connus. »
- **Forme d’obstacle levé** — L’écart formel zéro restitue l’égalité des copies et le compte de la formule. — ancrage : « Cette loi a un sens à l’écart zéro, où les copies se confondraient, et sa valeur y est exactement le nombre de modèles de la formule. »
- **Ce que l’outil ne donne pas** — Le compte à l’écart un ne détermine pas celui de la formule initiale.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le problème

Un cercle de n positions porte un bit par position. Trois positions consécutives ne doivent jamais porter trois fois la même valeur. On ajoute des clauses de trois littéraux, chacune sur trois positions qui lui sont propres. La [fiche des blocs disjoints](2026-11-28-blocs-disjoints-trouver-et-compter.md) montre qu’un mot existe toujours et se trouve par couplage, et compte les mots pour trois dispositions des clauses.

## Le résultat

Pour une disposition quelconque, compter les mots est aussi difficile que compter les modèles d’une formule 3-CNF. [Bilan](../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0073.md) · [Énoncé corrigé](../laboratoire/05_PROOFS/CRITICISM/CYC-0073-reponse.md)

## L’idée, en mots simples

On voudrait coder une formule sur le cercle en plaçant chaque variable à un seul endroit, mais une clause a besoin de positions qui lui sont propres. On donne donc à chaque occurrence sa propre position, et on écarte les copies d’une même variable de ℓ pas. À tout écart réel, les copies sont libres de différer, et le compte obtenu n’est pas celui de la formule. Mais ce compte varie avec ℓ selon une loi régulière : une somme de puissances de nombres connus. Cette loi a un sens à l’écart zéro, où les copies se confondraient, et sa valeur y est exactement le nombre de modèles de la formule. On mesure donc le compte à plusieurs écarts réels, puis on en déduit la valeur à l’écart zéro, qu’aucun cercle réel ne réalise.

## Ce que le calcul confirme

Sur cinq petites formules, l’extrapolation en entiers exacts redonne le nombre de modèles : 1, 2, 3, 3 et 0. La dernière formule est insatisfaisable alors que chaque cercle réel a des centaines de mots. [Expérience](../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0073-experience.md)

## Deux erreurs écartées par la critique

- Croire que les copies d’une même variable portent la même valeur à un écart réel : pour x ∨ y ∨ y, le mot (001)⁵ donne 0 et 1 aux deux occurrences de y.
- Croire qu’un seul compte suffit : deux formules de comptes 1 et 0 admettent les mêmes mots à l’écart un. [C-459](../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-459), réfutée.

## Limites

- Les théorèmes cités de Valiant, de Dyer et Greenhill et de Hall n’ont pas été relus dans leurs originaux.
- Aucune source trouvée ne publie ce résultat pour cette famille ; cela ne prouve pas qu’il est nouveau.
- Le résultat porte sur le comptage. Il ne dit rien de P contre NP.

## Provenance

Recherche d’antériorité, exploration, démonstration, critique et réponse : sessions GPT-6.2 Astra. Énoncé, expérience et direction : Claude. Audit : contexte Claude distinct, avec son propre code. Suite de [la carte des symétries](2026-11-29-symetries-des-contraintes-du-carnet.md).

## Autres questions

**Et trouver un seul mot ?** Cela reste polynomial, par couplage. La difficulté est dans le compte, pas dans l’existence.
