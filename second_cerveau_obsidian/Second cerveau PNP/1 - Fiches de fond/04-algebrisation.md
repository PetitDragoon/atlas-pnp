---
aliases:
  - "L’algébrisation étend le test de l’oracle"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/04-algebrisation.md"
---

# L’algébrisation étend le test de l’oracle
Statut — Théorème présenté en 2008 et publié en revue en 2009
Relevé — 2026-11-27
Mots-clés — algébrisation, arithmétisation, oracle, Aaronson, Wigderson, degré individuel
Concepts — barriere, modele, transfert, oracles
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Quelle information manque quand on connaît aussi les valeurs d’un polynôme qui prolonge les réponses binaires ?** Le prolongement donne des évaluations en dehors des entrées binaires. Même avec cet accès supplémentaire, chacune des deux réponses à la question de séparation rencontre un contre-exemple. Il faut donc repérer une étape dont la validité dépend de davantage que ces évaluations.

**Comment l’algébrisation répartit-elle l’oracle booléen et son prolongement de faible degré ?** Pour une inclusion, le côté gauche reçoit l’oracle booléen A et le droit son prolongement Ã. Pour une séparation, le côté gauche reçoit Ã et le droit A. La condition porte sur tout couple admissible.

**Pourquoi arithmétiser une preuve ne suffit-il pas à résoudre P contre NP ?** Les deux réponses possibles admettent des contre-exemples à l’algébrisation. Une preuve doit tirer parti d’une information qui dépasse les évaluations du prolongement de faible degré.

## En mots simples

Une machine reçoit des réponses sur des entrées binaires. Une autre peut aussi demander les valeurs d’un polynôme qui reproduit ces réponses et dont le degré est borné dans chaque variable. Le côté qui reçoit cet avantage dépend du sens de l’énoncé à prouver. Pour chacune des deux conclusions envisagées, il existe un choix de réponses qui la met en défaut. Une preuve doit donc exploiter une information que ces consultations ne livrent pas.

## Ce qui manquait

Le test accorde à l’un des deux côtés l’accès au prolongement de faible degré. Les contre-exemples laissent ouverte la nature de l’information supplémentaire qu’une preuve sur les machines ordinaires pourrait exploiter.

- Familles : algébrisation, construction · sphère de départ : complexité et algorithmes · sphère visée : algèbre

## Résultat

Un oracle booléen A peut être prolongé par un oracle qui évalue un polynôme sur un corps fini. Le polynôme coïncide avec A sur les entrées booléennes et son degré en chaque variable est borné par une constante. Aaronson et Wigderson désignent ce prolongement par Ã. Pour qu’une inclusion C ⊆ D algébrise, il faut que C avec A soit inclus dans D avec Ã pour tout couple admissible. Pour qu’une séparation C ⊈ D algébrise, il faut que C avec Ã échappe à D avec A pour tout couple admissible. L’asymétrie donne à chaque énoncé sa portée précise. [Article des auteurs, définition 2.3 et théorèmes 5.1 et 5.3](https://www.scottaaronson.com/papers/alg.pdf)

## Incidence sur une tentative de preuve

Les auteurs donnent des contre-exemples à l’algébrisation des deux réponses possibles à P contre NP. Certaines arithmétisations peuvent donc dépasser la relativisation ordinaire tout en rencontrant cette seconde barrière. Pour examiner une preuve qui remplace des bits par des polynômes, il faut repérer quelle étape exploite davantage que les évaluations fournies par le prolongement de faible degré. Le simple emploi d’identités polynomiales laisse cette question ouverte.

## Liaisons

- prolonge : [[1 - Fiches de fond/02-relativisation|Deux oracles donnent deux réponses à P contre NP]] (étend l’analyse par oracles introduite dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Fiche d'origine, qui fait foi : [`fiches/04-algebrisation.md`](../../../fiches/04-algebrisation.md)
