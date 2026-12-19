---
aliases:
  - "Un verdict juste peut cacher un certificat faux"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/21-benchmark-certificats.md"
---

# Un verdict juste peut cacher un certificat faux

Statut — Observation méthodologique sur quatre épreuves finies et un passage à l’aveugle  
Relevé — 2026-11-27  
Mots-clés — benchmark, certificat, contrôle négatif, contre-exemple, multiplicité, mémoire négative, combinatoire, décomposition, certificat ventilé  
Concepts — verification, recherche, comptage, modele
Repasse — 2026-11-29, Claude (agent de repasse 1) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Comment savoir si une réponse qui annonce le bon nombre de solutions d’un petit système de contraintes a vraiment été calculée ?** Le total seul ne suffit pas : une réponse peut annoncer le bon nombre avec une répartition fausse des solutions. On exige donc un certificat plus fin, comme la répartition des solutions selon la valeur d’une variable, que le correcteur contrôle par énumération. Dans l’épreuve de parité, quatre affectations satisfont les contraintes, trois avec le dernier bit à 0 et une avec ce bit à 1 ; une variante qui annonce deux et deux perd le point malgré le bon total.

**Quel certificat départage deux réponses qui annoncent quatre solutions au problème de parité ?** Le dernier bit doit valoir zéro dans trois solutions et un dans une seule. Un partage deux et deux échoue au contrôle même si le total vaut quatre.

**Que permet de conclure le score de 4/4 du benchmark de certificats ?** Le passage conservé a donné quatre verdicts accompagnés de certificats vérifiables, dont deux réfutations. Une comparaison de modèles demanderait plusieurs passages sur des questions réservées.

## En mots simples

Quand on demande seulement combien de solutions a un petit système de contraintes, une réponse juste ne montre pas que le calcul qui la porte est juste. Une réponse peut tomber sur le bon total avec une répartition fausse des solutions. Il faut donc exiger, avec le verdict, une pièce qu’un correcteur contrôle seul, par exemple le nombre de solutions pour chaque valeur d’une variable. Cette pièce sépare deux réponses de même total et indique quel calcul refaire. Une seule série de quatre questions publiques décrit une réponse, pas la valeur comparée de plusieurs modèles.

## Ce qui a débloqué

- **Familles** — combinatoire, décomposition
- **Sphère de départ** — complexité et algorithmes (vérification de réponses à des épreuves finies)
- **Transformation** — remplacer le verdict sur un total par un certificat ventilé, ici la répartition des solutions selon la valeur du dernier bit, que le correcteur contrôle par énumération.
- **Sphère d’accueil** — combinatoire et graphes (dénombrement par énumération)
- **Outil** — correcteur rejouable qui contrôle chaque certificat par énumération ; variante synthétique de la réponse conservée pour éprouver le barème. — ancrage : « On exige donc un certificat plus fin, comme la répartition des solutions selon la valeur d’une variable, que le correcteur contrôle par énumération. »
- **Hypothèse qui rend l’outil applicable** — les épreuves sont finies et le correcteur peut contrôler chaque certificat par énumération. — ancrage : « Chaque point demandait un verdict juste et un certificat que le correcteur pouvait contrôler par énumération. »
- **Forme d’obstacle levé** — il fallait distinguer une réponse juste d’une réponse fausse qui annonce le même total, alors qu’on savait seulement comparer les totaux. — ancrage : « Le total seul ne suffit pas : une réponse peut annoncer le bon nombre avec une répartition fausse des solutions. »
- **Ce que l’outil ne donne pas** — une comparaison de modèles, qui demanderait plusieurs passages sur des épreuves tenues en réserve.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le laboratoire a proposé à une session neuve quatre épreuves sur les occurrences d’une liste, les solutions d’un système de parité avec clauses, les projections d’une relation et l’intersection de deux espaces binaires. Chaque point demandait un verdict juste et un certificat que le correcteur pouvait contrôler par énumération. Le seul candidat a obtenu 4/4, dont deux réfutations correctes. Cette mesure décrit sa réponse à ces quatre questions publiques. Une comparaison de modèles demanderait plusieurs passages sur des épreuves tenues en réserve. [Énoncé](../../../laboratoire/07_EXPERIMENTS/benchmark/epreuves.md) · [Réponse conservée](../../../laboratoire/07_EXPERIMENTS/benchmark/resultats/reponse-agent.json)

Dans l’épreuve de parité, quatre affectations satisfont les contraintes. Trois ont le dernier bit égal à 0 et une a ce bit égal à 1. Pour éprouver le barème, le laboratoire a fabriqué une variante qui conserve le total quatre mais annonce une répartition de deux et deux. Le correcteur lui retire le point malgré le bon verdict sur le total. La même variante accepte aussi un recollement de projections incompatible avec l’équation du problème. Elle obtient trois verdicts exacts et deux certificats accompagnés du verdict attendu sur quatre épreuves. Cette variante est une modification de la réponse conservée. Le reçu distingue le passage observé du contrôle synthétique. [Reçu et détail des deux notations](../../../laboratoire/07_EXPERIMENTS/benchmark/resultats/passage-v1.json) · [Correcteur rejouable](../../../laboratoire/07_EXPERIMENTS/benchmark/correcteur.py)

La répartition par bit indique précisément quel calcul refaire. Le registre scientifique conserve cette précision à l’échelle d’une piste en rattachant chaque réfutation à une version de l’énoncé, à ses hypothèses, à son témoin et à une condition de réexamen. Ainsi, le triplet de clauses de la fiche 17 invalide la multiplication des trois probabilités déduite de leur seule indépendance deux à deux. La question du comptage sur un arbre fourni reste une conjecture distincte, sous HYP-0002. [Registre des affirmations](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md) · [Mémoire négative et témoins](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md)

## Liaisons

- s'appuie sur : [[1 - Fiches de fond/20-recette-laboratoire|Une identité de comptage peut masquer une erreur sur le sens des données]] (reprend le contrôle séparé des comptes mis en évidence dans)
- compare : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (relie le contrôle des projections au contre-exemple d’indépendance collective exposé dans)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/21-benchmark-certificats.md`](../../../fiches/21-benchmark-certificats.md)
