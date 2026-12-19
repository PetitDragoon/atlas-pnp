---
aliases:
  - "Comment décider avec de nombreux états partagés entre blocs ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/64-recollement-des-blocs-et-decision-par-parite.md"
---

# Comment décider avec de nombreux états partagés entre blocs ?

Statut — CYC-0044 clos au niveau 3 le 28 novembre 2026. [Audit indépendant](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0044-audit.md) · [C-330 à C-333](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-330)  
Relevé — 2026-11-28  
Mots-clés — recollement des blocs, états partagés, 2-SAT direct, mot public, graphe d’implication, fermeture des cycles, compilation de parité, lot de mots, projection existentielle  
Concepts — recollement, decision, affine, compression, coupure, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Comment décider si des solutions trouvées séparément dans plusieurs blocs peuvent satisfaire tout le cycle à la fois ?** Une fois les valeurs publiques fixées, les blocs doivent accepter les mêmes valeurs pour les états qu’ils partagent. Si les variables restantes sont propres à leur bloc et que les clauses publiques sont vraies, on peut réunir les solutions locales. Sur le cercle étudié, cette vérification se résume à une condition de parité du mot public.

**À quelle condition des solutions locales de blocs SAT se recollent-elles sur un cycle ?** Les projections doivent accepter une même affectation des états partagés, les clauses publiques doivent être vraies et les variables intérieures doivent être privées à leur bloc. Des projections en 2-CNF se réunissent alors par 2-SAT.

**Quand peut-on remplacer les appels de 2-SAT par un contrôle de parité sur une forêt ?** Si chaque arête impose une égalité ou une opposition avec décalage affine dans les ports, on propage depuis une racine et on impose une condition de fermeture par arête hors forêt. Sur le cercle testé, la décision accepte 2 048 des 4 096 mots.

## En mots simples

Chaque bloc indique quelles valeurs il accepte pour les états qu’il partage avec ses voisins. Il faut choisir une seule valeur pour chaque état, même si plusieurs blocs la réclament. Quand une liaison impose que ses deux états soient égaux ou opposés selon les valeurs visibles, le choix du premier détermine le suivant. En revenant au point de départ, il faut retrouver la valeur choisie. Sur le cercle étudié, on peut écrire cette condition une fois et la vérifier pour chaque nouveau mot.

## Ce qui a débloqué

- **Familles** — local-global, algébrisation
- **Sphère de départ** — logique et preuve
- **Transformation** — Réunir les projections sur les états partagés et, pour les liaisons affines, reporter sur les ports les conditions de fermeture des cycles.
- **Sphère d’accueil** — algèbre
- **Outil** — Propager une valeur de racine dans une forêt, puis contrôler la fermeture sur chaque arête restante. — ancrage : « On choisit une forêt, on propage une valeur de racine et on écrit une condition de fermeture pour chaque arête restante. »
- **Hypothèse qui rend l’outil applicable** — Chaque liaison de la compilation doit imposer une égalité ou une opposition dont le décalage est affine dans les ports. — ancrage : « Si chaque arête impose une égalité ou une opposition avec décalage affine dans les ports, on propage depuis une racine et on impose une condition de fermeture par arête hors forêt. »
- **Forme d’obstacle levé** — Il fallait rendre compatibles les extensions locales sur toutes les liaisons à la fois. — ancrage : « Toute solution commune permet alors de réunir les témoins intérieurs des blocs. »
- **Ce que l’outil ne donne pas** — Une relation entre trois états peut perdre une contrainte lorsqu’on ne garde que ses relations sur les paires.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Un mot public fixé se prolonge si toutes les projections exactes des blocs admettent **une même affectation de leurs états partagés**, et si les clauses publiques le permettent. Les variables intérieures doivent être propres à leur bloc. Toute solution commune permet alors de réunir les témoins intérieurs des blocs. Si les relations produites sont des 2-CNF sur les états, le 2-SAT décide leur réunion en temps linéaire dans sa taille, même pour des interfaces reliées en cycle. La découverte et la projection ont leur propre coût. [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|Fiche 63 sur les états à conserver]] · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0044.md)

Pour une égalité ou une opposition entre deux états, le décalage peut lui-même être une parité des ports publics. On choisit une forêt, on propage une valeur de racine et on écrit une condition de fermeture pour chaque arête restante. Sur un cercle de k=rd chemins, reliés par k égalités et partageant 2k états, les r paires de ports sont répétées d fois avec d impair. Il reste une seule condition publique, la parité paire des 2r bits. Pour Q mots, le 2-SAT direct sur les clauses brutes coûte Θ(k+Qk), contre Θ(k+Qr) pour compiler cette condition et la réutiliser. On compte les indices décodés sur RAM avec hachage amorti en moyenne. Pour un mot isolé ou à d borné les ordres coïncident. Un gain d’ordre non borné demande que d et Q croissent ensemble. Compiler directement les quartets du DIMACS atteint **la même borne** que la compilation via les interfaces. [Banc direct](../../../laboratoire/07_EXPERIMENTS/CYC-0044/direct_affine.py) · [Deux compilations appariées](../../../laboratoire/07_EXPERIMENTS/CYC-0044/affine-brut.json)

Le chemin de CYC-0040 donne 6 OUI sur 16. Le cercle à 780 clauses et 156 états partagés donne 2 048 OUI sur 4 096 mots. Préparation comprise, le 2-SAT direct y prend 1,15 ms pour le mot OUI isolé et 2 744 ms pour le lot. Les interfaces compilées prennent 4,55 ms et 13,29 ms. Dans une deuxième campagne appariée sur ce lot, les compilations directe et après projection prennent 10,81 et 12,90 ms. Un OU binaire sort de la compilation affine tout en restant décidable par 2-SAT. Un OU ternaire privé peut donner un faux OUI sur 000 si on le remplace par ses trois projections à deux états. [Résultats et portée](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md) · [Témoins et oracles](../../../laboratoire/07_EXPERIMENTS/CYC-0044/oracle.json)

## Liaisons

- prolonge : [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|Quels états partagés faut-il conserver dans une relation de remplacement ?]] (prolonge le remplacement conditionnel en une décision globale pour les blocs de)
- s'appuie sur : [[1 - Fiches de fond/28-supports-sat-par-resolution|Comprimer les états prolongeables de SAT par résolution binaire]] (applique la conservation exacte des états aux projections de)
- compare : [[1 - Fiches de fond/60-decision-du-bord-et-cout-du-retrait|Mesurer le gain d'un retrait sur la décision d'un mot du bord]] (compare les lots au solveur direct de)

## Liens Obsidian

- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/64-recollement-des-blocs-et-decision-par-parite.md`](../../../fiches/64-recollement-des-blocs-et-decision-par-parite.md)
