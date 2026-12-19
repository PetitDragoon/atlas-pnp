---
aliases:
  - "Cas nº 16 · Aucune symétrie cyclique à une arité impaire au moins 9"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-aucune-symetrie-cyclique-du-cas-16-a-toute-arite.md"
---

# Cas nº 16 · Aucune symétrie cyclique à une arité impaire au moins 9

Statut — Démontré et vérifié par Lean (cycle 83, niveau 4) : démonstration critiquée, formalisée contre une cible figée avant la démonstration, auditée. Affirmation C-487.  
Relevé — 2026-12-03  
Mots-clés — problème à promesse, polymorphisme, symétrie cyclique, pliage, idempotence, cas nº 16, majorité, colliers, fermeture par union disjointe, Lean, semigroupe numérique, condition 2-à-1 aléatoire  
Concepts — decision, verification, transfert

## Questions et réponses

**Une règle de vote qui respecte les contraintes du cas nº 16, qui est équitable et qui ignore la place des électeurs autour d'une table peut-elle exister pour neuf électeurs ou plus ?** Non, à aucune taille impaire à partir de neuf. Le théorème est démontré pour toutes les tailles à la fois, et la preuve est vérifiée par l'assistant de preuve Lean.

**Comment la preuve force-t-elle la contradiction ?** Elle montre d'abord que deux groupes gagnants séparés gagnent aussi ensemble. Elle en déduit que, sur toute rangée d'électeurs voisins, la règle vote comme la majorité. Enfin, quelques configurations permises, à cinq blocs, mettent la majorité en échec dès neuf électeurs.

**Qu'est-ce que cela change pour la dureté du cas nº 16 ?** Une voie de contre-exemple à la méthode de dureté étudiée au cycle 82 est fermée, à toute taille. La borne d'influence C2 et la dureté elle-même restent ouvertes.

## En mots simples

On cherche une règle de vote à n électeurs assis en cercle. Elle doit respecter les interdits du cas nº 16, inverser son résultat quand tous inversent leur vote, suivre l'unanimité, et ne pas dépendre de la place de chacun. Avec trois, cinq ou sept électeurs, seule la majorité convient. Le théorème dit qu'à partir de neuf aucune règle ne convient. La preuve coince la règle : elle la force à voter comme la majorité sur les rangées de voisins, puis construit une situation permise où la majorité se contredit. Il faut au moins neuf électeurs pour construire ce piège ; c'est pourquoi la majorité survit à sept. Sans la condition d'unanimité, le contraire de la majorité serait une solution à toute taille.

## Ce qui a débloqué

- **Familles** — combinatoire, logique
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Ramener une fonction invariante par rotation à ses valeurs sur des colliers à une ou deux plages, puis lire dans les preuves de la machine des gabarits affines en n et les démontrer pour toutes les tailles.
- **Sphère d'accueil** — combinatoire et graphes, logique et preuve
- **Outil** — Une fermeture par union disjointe, une récurrence sur la longueur des arcs et quatre matrices à cinq plages, vérifiées par un assistant de preuve. — ancrage : « Elle montre d'abord que deux groupes gagnants séparés gagnent aussi ensemble. »
- **Hypothèse qui rend l’outil applicable** — L'invariance par rotation, qui fait dépendre la fonction du seul collier, et l'idempotence, qui donne la fermeture. — ancrage : « Sans la condition d'unanimité, le contraire de la majorité serait une solution à toute taille. »
- **Forme d’obstacle levé** — Il fallait exclure l'invariance par rotation à toutes les tailles impaires, alors qu'on ne disposait que de certificats aux tailles de 9 à 23. — ancrage : « Le théorème est démontré pour toutes les tailles à la fois »
- **Ce que l’outil ne donne pas** — La borne d'influence C2, la condition 2-à-1 aléatoire ou la dureté du cas nº 16, ni l'invariance par d'autres groupes transitifs.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Pour tout n impair ≥ 9, aucune f : {0,1}ⁿ → {0,1} n'est à la fois une symétrie de (A, OU₅), pliée, idempotente et invariante par rotation (A = {00111, 01011, 01100, 01101, 10001, 10010}). Théorème `Cyc83.absence`, Lean 4.24.0, axiomes standard ; l'énoncé Lean a été figé avant la démonstration et l'audit l'a relu contre la question.

| Étape | Contenu | Seuil |
|---|---|---|
| Lemme 1 | F = f⁻¹(1) fermée par union disjointe (colonnes 00111, 01011, 01100) | toute arité |
| Lemme 2 | f vaut 0 sur tout arc de longueur ≤ (n−1)/2 (trois matrices par longueur) | toute arité impaire |
| Proposition 3 | quatre matrices à cinq plages tuent la majorité | n ≥ 13 |
| Arités 9 et 11 | trois matrices à la main ; cinq matrices à m = 5 | — |

Les trois explorateurs ont trouvé le lemme 1 indépendamment. L'idée des colliers à deux plages, venue de l'explorateur isolé, n'a été retrouvée ni dans le carnet ni dans la littérature. Corrections de formulation après critique : « sans idempotence » au lieu de « sans f(0…0) = 0 », et la réduction modulo m au lieu de « proposition 6 » pour les multiples de 3 (réponse de l'auteur). [Inférence] D'après le théorème 6 d'Asimi et Barto (2021), relu par l'audit, tout CSP fini intercalé entre A et OU₅ est NP-complet.

## Ce que le carnet savait déjà

La [[2 - Constatations du laboratoire/2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23|fiche des tailles 9 à 23]] donnait l'absence certifiée de 9 à 23 et le germe de la partition en trois. La [[2 - Constatations du laboratoire/2026-12-02-influence-bornee-suffit-pour-le-cas-16|fiche du cycle 82]] donnait l'enjeu (proposition 6). Le bibliothécaire n'a trouvé aucun antécédent : les théorèmes sur les polymorphismes cycliques (Barto et Kozik 2012) vont dans le sens de l'existence.

## Pièces

[Rapport de séance](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0083.md) · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0083.md) · [Réponse à la critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0083-reponse.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0083-audit.md) · [Preuve Lean](../../../laboratoire/06_LEAN/CYC-0083/Cycliques.lean) · [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0083-experience.md)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23|Cas nº 16 · Aucune symétrie cyclique aux arités impaires de 9 à 23]] (résout l'argument uniforme pour toute taille impaire au moins égale à neuf qui manquait dans)
- précise : [[2 - Constatations du laboratoire/2026-12-02-influence-bornee-suffit-pour-le-cas-16|Cas nº 16 · Une influence totale bornée des symétries suffirait à la dureté, mais pas sous 97/32]] (précise, pour toutes les arités, le contre-exemple cyclique envisagé contre la méthode étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-aucune-symetrie-cyclique-du-cas-16-a-toute-arite.md`](../../../fiches/2026-12-03-aucune-symetrie-cyclique-du-cas-16-a-toute-arite.md)
