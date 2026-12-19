# CYC-0010 · Projection du gadget et reconnaissance du XOR

Le théorème principal `DetectionParite.projection_famille_gadgets` montre que remplacer chacune des clauses d'une famille par les quatre clauses du gadget conserve exactement les affectations sur les variables d'origine, après projection de toutes les paires auxiliaires. Pour une affectation donnée, les fonctions `u`, `v` et `w` associent à chaque occurrence les valeurs de ses trois littéraux. Chaque occurrence a sa propre paire fraîche et les littéraux d'origine peuvent partager des variables entre occurrences. [Source Lean](Parite.lean)

## Témoins de prolongement

Pour une occurrence, `projection_gadget` établit l'équivalence entre $u\lor v\lor w$ et la projection existentielle sur $t,s$ des clauses

$$
(u\lor t\lor s)\land(v\lor t\lor\neg s)\land(w\lor\neg t\lor s)\land(w\lor\neg t\lor\neg s).
$$

Le prolongement explicite fixe $t=w$ et $s=\neg u$. Ces choix satisfont simultanément les clauses de la famille dès que chacune des clauses d'origine est vraie. Cette identité s'applique à une sous-formule projetée lorsque chaque gadget concerné y figure en entier et que ses auxiliaires y sont privés.

## Équation de parité et clause résiduelle

`codage_xor` établit les deux sens du codage ternaire. Pour un second membre booléen $k$, les quatre clauses interdisent respectivement $(0,0,\neg k)$, $(0,1,k)$, $(1,0,k)$ et $(1,1,\neg k)$. Leur conjonction vaut exactement $u\oplus v\oplus w=k$. Le paramètre $k$ couvre les deux parités.

`projection_une_clause` montre que, pour une affectation fixée au bord, la partie entièrement visible $K$ se factorise hors de la projection. Si une clause résiduelle a trois littéraux, la projection de $E\land(L_1\lor L_2\lor L_3)$ est l'union des projections des trois conjonctions $E\land L_j$. La preuve autorise des prolongements différents dans les trois branches. Le prédicat $E$ est quelconque.

Ces quatre énoncés portent sur la sémantique des clauses. La sélection du nœud, le refus du détecteur à ce nœud, la projection de Gauss, le comportement du programme Python et le coût sont traités par les autres pièces du cycle.

## Reproduction

Le 27 novembre 2026, depuis la racine de PNP, la commande suivante s'est terminée avec le code 0.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0010/Parite.lean
```

Lean 4.24.0, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`. Les quatre commandes `#print axioms` indiquent chacune que le théorème ne dépend d'aucun axiome. Empreinte SHA-256 du source `7e3e91ba9ffd837b73c94cf379fbbe1c38b03ecb086b3ad33118084a20ce51a4`.
