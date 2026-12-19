---
aliases:
  - "Quand un arbre de clauses se résume-t-il à une clause de frontière ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/65-projection-des-arbres-de-clauses.md"
---

# Quand un arbre de clauses se résume-t-il à une clause de frontière ?

Statut — CYC-0047 clos au niveau 3 le 28 novembre 2026. Piste arrêtée pour équivalence avec le direct. [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0047-audit.md) · [C-346 à C-348](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-346)  
Relevé — 2026-11-28  
Mots-clés — arbres de clauses, variables intérieures, résolution des feuilles, relation de frontière, occurrences privées opposées, orientation des arêtes, préparation réutilisable, compilation directe  
Concepts — frontiere_arbres, compression, coupure, decision, recollement, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Comment savoir, à partir des seules valeurs visibles, si toutes les clauses d’un arbre peuvent être satisfaites ?** Chaque variable interne peut satisfaire une seule des deux clauses où elle apparaît avec des signes opposés. Les arêtes d’un arbre peuvent ainsi couvrir toutes les clauses sauf une. Il suffit que les valeurs visibles satisfassent un littéral dans une clause pour pouvoir couvrir toutes les autres.

**Comment l’orientation des arêtes donne-t-elle la clause de frontière ?** On prend pour racine une clause dont un littéral public est vrai et on oriente les arêtes vers les descendants. Chaque clause autre que la racine reçoit alors une arête. La condition sur les valeurs publiques est la disjonction des littéraux publics de l’arbre.

**Pourquoi la comparaison avec le traitement direct a-t-elle clos la piste ?** Sur la famille étudiée, les deux préparations produisent les mêmes clauses publiques et le même coût total pour un lot de mots. Sur les neuf arbres du témoin, elles acceptent toutes deux 144 des 1 024 mots, comme le solveur indépendant.

## En mots simples

Chaque variable interne relie deux clauses et sa valeur décide laquelle des deux elle satisfait. Un arbre a une liaison de moins qu’il n’a de clauses. Les variables internes ne peuvent donc pas satisfaire seules toutes les clauses. Dès qu’une valeur visible en satisfait une, on part de celle-ci et chaque liaison peut prendre en charge la clause suivante. Il suffit ainsi de conserver la liste des termes visibles dont au moins un doit être vrai.

## Ce qui a débloqué

- **Familles** — géométrisation, combinatoire
- **Sphère de départ** — logique et preuve
- **Transformation** — Représenter les clauses par des sommets et les variables intérieures par des arêtes que leur valeur oriente.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Orienter l’arbre à partir d’une clause déjà satisfaite par un littéral public. — ancrage : « En orientant l’arbre depuis une clause satisfaite par le mot, on couvre toutes les autres. »
- **Hypothèse qui rend l’outil applicable** — Une variable intérieure doit relier deux occurrences de clauses distinctes avec des signes opposés. — ancrage : « Dans le DIMACS, chaque variable intérieure apparaît exactement deux fois, avec des signes opposés dans deux occurrences de clauses distinctes. »
- **Forme d’obstacle levé** — Il fallait décider le prolongement d’un mot sans fixer une à une les variables internes de l’arbre. — ancrage : « Une composante privée qui est un arbre admet un prolongement si et seulement si le mot public satisfait au moins un littéral de cet arbre. »
- **Ce que l’outil ne donne pas** — Sur la famille comparée, les préparations ont le même ordre de coût. Avec davantage de littéraux publics dans un arbre, les déplacements du projecteur testé peuvent devenir quadratiques.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Dans le DIMACS, chaque variable intérieure apparaît exactement deux fois, avec des signes opposés dans deux occurrences de clauses distinctes. Ses deux occurrences forment une arête, orientée vers la clause dont elle satisfait le littéral. Une composante privée qui est un arbre admet un prolongement si et seulement si le mot public satisfait au moins un littéral de cet arbre. En effet, ses v−1 arêtes peuvent couvrir toutes les clauses sauf une. En orientant l’arbre depuis une clause satisfaite par le mot, on couvre toutes les autres. La relation publique est donc la disjonction de tous les littéraux publics de l’arbre. Elle peut être vide (faux) ou tautologique (vrai). Une composante avec un cycle privé peut être entièrement couverte par ses arêtes. [Démonstration et limites](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0047.md)

Dans la famille de CYC-0047, r arbres binaires de hauteur h ont pour feuilles les ports x_j et x_(j+1), répétés en alternance dans l’arbre j. La projection par résolution des feuilles et le comptage des incidences sur le fichier entier découvrent tous deux la conjonction des r clauses x_j∨x_(j+1). Les deux méthodes reçoivent les mêmes octets et les mêmes ports, compilent une fois, puis utilisent le même évaluateur. Après découverte et construction en Θ(r2^h), un lot de Q mots explicites coûte au total Θ(r2^h+Qr). Ces bornes portent sur les identifiants décodés, avec hachage amorti en moyenne. Le direct conserve aussi sa borne linéaire de préparation lorsque davantage de publics sont présents dans un arbre. Pour le projecteur testé, le déplacement de grands ensembles de littéraux peut alors devenir quadratique. [Spécification et arrêt convenu](../../../laboratoire/01_PROBLEM/cycle-0047/spec.md) · [[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|Fiche 64 sur la comparaison des lots]]

À neuf arbres et hauteur cinq, 567 clauses et 558 variables intérieures se réduisent à neuf clauses publiques. Sur les 1 024 mots de dix bits, les deux méthodes et le solveur indépendant CaDiCaL obtiennent 144 OUI et 880 NON. Les temps médians du lot initial, lecture et préparation comprises, sont 2,470 ms par projection et 2,304 ms en direct. L’équivalence de coût démontrée à toute taille clôt la piste. [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0047.md) · [Mesures par phase](../../../laboratoire/07_EXPERIMENTS/CYC-0047/chronos.json) · [Oracle indépendant](../../../laboratoire/07_EXPERIMENTS/CYC-0047/oracle.json)

## Liaisons

- prolonge : [[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|Comment décider avec de nombreux états partagés entre blocs ?]] (prolonge la comparaison avec un traitement direct réutilisable menée dans)
- s'appuie sur : [[1 - Fiches de fond/28-supports-sat-par-resolution|Comprimer les états prolongeables de SAT par résolution binaire]] (applique le principe de projection existentielle par résolution étudié dans)
- précise : [[1 - Fiches de fond/62-composantes-privees-et-projection-par-resolution|Retrouver le bloc gardé quand le contexte contient des binaires]] (précise le coût de la découverte depuis les incidences privées abordée dans)

## Liens Obsidian

- Concept : [[Concepts/Éliminer les variables intérieures d'un arbre de clauses|Éliminer les variables intérieures d’un arbre de clauses]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/65-projection-des-arbres-de-clauses.md`](../../../fiches/65-projection-des-arbres-de-clauses.md)
