---
aliases:
  - "Quelle transformation du problème choisir ? État de l’art de quatre pistes"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art.md"
---

# Quelle transformation du problème choisir ? État de l’art de quatre pistes

Statut — Veille bibliographique du 29 novembre 2026, avant tout cycle. Énoncés vérifiés dans les sources par un agent Claude avec recherche web ; aucune piste n’est encore choisie.  
Relevé — 2026-11-29  
Mots-clés — transformation du problème, polymorphismes, théorème de Schaefer, dichotomie des CSP, CSP à promesse, homomorphisme de minions, conjecture KRW, composition, fonctions tranches, Berkowitz, relèvement, algorithmes holographiques, Holant, antériorité  
Concepts — recherche, barriere, transfert, borne, comptage
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Comment prouver qu’une fonction exige un grand circuit quand elle a une petite description dès qu’on autorise des valeurs réelles ?** Pour les fonctions tranches, il existe des formules monotones réelles de taille linéaire. Une borne qui vaudrait aussi pour ces formules se heurte donc à cette petite représentation. La fiche signale que l’application de cet obstacle à la piste étudiée est une déduction du bibliothécaire.

**Existe-t-il une propriété structurelle qui dit si un problème de contraintes est facile, et qui résiste aux changements de représentation ?** Oui, pour les problèmes de contraintes à gabarit fixé : un gabarit fini est polynomial s’il possède une certaine symétrie, et NP-complet sinon. Cette propriété classe les problèmes ; elle ne sépare pas P de NP.

**Quelle piste a une frontière ouverte accessible au calcul exhaustif ?** Les problèmes de contraintes « à promesse » : la classification des gabarits booléens non symétriques est ouverte, et les petits cas s’énumèrent.

## En mots simples

On cherche des fonctions pour lesquelles tout circuit de la sorte considérée devrait être grand. Un argument envisagé donne la même borne même quand on autorise des valeurs réelles. Or les fonctions visées ont alors une description dont la taille ne croît que proportionnellement au nombre d’entrées. Une borne plus grande qui s’étendrait à ces descriptions ne peut donc pas établir le résultat recherché.

## Ce qui manquait

Pour la piste des fonctions tranches, le relèvement envisagé s’applique aussi aux circuits monotones réels, alors que toute tranche admet dans ce modèle une formule de taille linéaire. La fiche attribue ce rapprochement au bibliothécaire et indique que l’article sur les formules réelles a été lu par citation.

- Familles : réduction · sphère de départ : complexité et algorithmes · sphère visée : complexité et algorithmes

## Pourquoi cette veille

La série de cycles envisagée porte sur la transformation du problème : transporter vers le cas général un effet qui ne fonctionne que dans un univers restreint. Avant de choisir, il fallait vérifier que les pistes ne sont ni déjà démontrées ni déjà infirmées. Les énoncés ci-dessous étaient cités de mémoire par la direction ; ils ont été contrôlés dans les sources, et les écarts sont notés.

## Piste 1 · Symétries des contraintes

- **Théorème de Schaefer (1978).** Un problème de contraintes booléen est polynomial si son gabarit est 0-valide, 1-valide, Horn, dual-Horn, bijonctif ou affine, et NP-complet sinon. En forme moderne : le gabarit admet pour symétrie une constante, le ET, le OU, la majorité, ou la minorité x ⊕ y ⊕ z. [Exposé](https://en.wikipedia.org/wiki/Schaefer%27s_dichotomy_theorem) · [arXiv:cs/0306134](https://arxiv.org/abs/cs/0306134)
- **Dichotomie générale (Bulatov 2017 ; Zhuk 2017).** Pour un gabarit fini sur un domaine fini, le problème est polynomial s’il existe une opération « presque unanime faible » qui préserve le gabarit, NP-complet sinon. [Zhuk, théorème 1.4](https://arxiv.org/abs/1704.01914)
- **Réductions par gadgets.** Un problème à promesse se réduit par gadgets à un autre exactement quand il existe un homomorphisme de minions entre leurs ensembles de symétries, en sens inverse de la réduction. [Krokhin et Opršal 2022, théorème 2.20](https://arxiv.org/abs/2208.13538)
- **Cas booléen symétrique à promesse.** Dichotomie complète. [Ficak, Kozik, Olšák, Stankiewicz 2019](https://arxiv.org/abs/1904.12424)

**Correction à la mémoire de la direction.** Une réduction par gadgets ne conserve pas les symétries elles-mêmes : elle correspond à un homomorphisme entre ensembles de symétries.

**Ouvert, selon le survey de 2022.**

1. La dichotomie des problèmes à promesse booléens non symétriques, décrite comme largement ouverte. Un cas ordonné est traité sous condition. [arXiv:2102.11854](https://arxiv.org/abs/2102.11854)
2. Le problème « un parmi trois contre B » : la conjecture dit traitable exactement quand un certain gabarit entier s’envoie dans B. Un premier cas est résolu NP-dur. [Krokhin et Vagnozzi 2025](https://arxiv.org/abs/2508.14606)
3. Tout problème à promesse traitable encadre-t-il un problème de contraintes traitable, éventuellement infini ?
4. La combinaison de deux relaxations linéaires résout-elle tous les problèmes à promesse traitables ?

Accessibilité des petits cas au calcul exhaustif : bonne.

## Piste 2 · Composition

- **Conjecture de Karchmer, Raz et Wigderson (1991, 1995).** La profondeur d’une composition de deux fonctions est à peu près la somme de leurs profondeurs. Elle entraînerait que P n’est pas contenu dans NC¹. [arXiv:2007.02740](https://arxiv.org/abs/2007.02740) · [arXiv:2306.00615](https://arxiv.org/abs/2306.00615)
- **Démontré.** La composition de la relation universelle avec elle-même ; toute fonction composée avec la relation universelle ; toute fonction composée avec la parité ; une version monotone pour certaines fonctions internes ; une composition forte (Meir 2023).

**Correction.** La forme faible suffit, et les résultats obtenus par relèvement sont monotones ou semi-monotones, pas généraux.

**Ouvert.** Toute fonction composée avec le multiplexeur, qui donnerait la séparation ; sa version monotone est le cas jugé le plus proche.

Accessibilité des petits cas : faible.

## Piste 3 · Fonctions tranches

- **Berkowitz (1982).** Pour une fonction tranche, la complexité monotone est au plus deux fois la complexité générale plus O(n log² n). Une borne monotone y vaut donc borne générale. [Notes de Savage](https://cs.brown.edu/courses/csci2560/lectures/lect.12.CircuitComplIV.pdf)
- **Relèvement de Garg, Göös, Kamath et Sokolov.** La largeur de résolution d’un problème de recherche se relève en taille de circuit monotone, et l’énoncé vaut aussi pour les circuits monotones réels. [ECCC TR17-175](https://eccc.weizmann.ac.il/report/2017/175/)

**Correction.** La borne relevée dépend de la largeur de réfutation, pas de sa taille.

**Verdict : piste fermée telle quelle.** Aucun travail trouvé ne donne de borne monotone sur une tranche par relèvement, et deux obstacles s’y opposent. Toute tranche a des formules monotones réelles de taille linéaire (Rosenbloom 1997, cité dans [arXiv:2001.02144](https://arxiv.org/abs/2001.02144)), alors que le relèvement vaut aussi en réel. Les méthodes monotones classiques échouent sur les tranches ([Wegener 1985](https://www.sciencedirect.com/science/article/pii/0304397585902099)). Le premier obstacle est une déduction du bibliothécaire, non lue telle quelle.

Accessibilité des petits cas : moyenne.

## Piste 4 · Changement de base holographique

- **Théorème Holant de Valiant (2004).** La valeur d’un réseau de contraintes se conserve par changement de base et se calcule, dans les bons cas, comme un nombre de couplages parfaits. [Cai et Choudhary, ECCC TR05-118](https://eccc.weizmann.ac.il/report/2005/118/)
- **Dichotomies.** Plusieurs classifications complètes existent, dont celle du modèle à six sommets. [Cai, Fu et Xia 2018](https://arxiv.org/abs/1702.02863) · [Shao et Cai 2020](https://arxiv.org/abs/2005.07906)

**Verdict.** Sur le domaine booléen et les graphes quelconques, ces dichotomies ferment l’espoir de nouveaux cas exacts traitables. Il n’en subsiste que pour les graphes planaires ou les domaines plus grands. [arXiv:2307.16078](https://arxiv.org/abs/2307.16078)

Accessibilité des petits cas : moyenne.

## Ce que dit le carnet

Le 29 novembre 2026, 204 fiches parlent de parités ou de XOR et 19 de 2-CNF. Aucune ne cite le théorème de Schaefer ni les polymorphismes. Parités et 2-CNF sont deux des six classes faciles de ce théorème : le laboratoire a retrouvé ces îles une par une, sans la classification qui les relie. C’est un pont entre les cycles de comptage et de recollement du carnet et la piste 1.

## Non vérifié

- L’article original de Berkowitz et l’auteur du terme O(n log² n).
- L’article de Rosenbloom, lu seulement par citation.
- Le critère exact de Bulatov et les définitions des deux classes traitables du modèle à six sommets.
- Le statut des cas suivants du problème « un parmi trois ».

## Provenance

Vérification par un agent Claude avec recherche web, 61 consultations, le 29 novembre 2026. La direction n’a relu aucune source elle-même. Aucun cycle n’est ouvert sur ces pistes.

## Autres questions

**Quelle piste est fermée avant même de commencer ?** Obtenir par relèvement une borne monotone sur une fonction tranche : deux obstacles sourcés s’y opposent.

## Liaisons

- compare : [[1 - Fiches de fond/10-parites|Une borne assistée par IA sur les preuves qui manipulent des parités]] (relie les classes faciles de parités du carnet à la classification des contraintes absente de)
- compare : [[1 - Fiches de fond/09-complexite-preuves|Quelle borne sur les preuves suffirait à séparer P et NP ?]] (compare le relèvement de la largeur de résolution vers les circuits monotones avec les bornes de preuves de)
- compare : [[2 - Constatations du laboratoire/2026-11-29-du-temps-du-solveur-a-la-borne-de-circuits|Que vaut un solveur SAT plus rapide, en portes de circuit ?]] (compare quatre transformations candidates au transfert algorithme vers borne déjà instruit dans)
- précise : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (précise par des théorèmes de classification ce que le changement de base peut encore apporter au comptage de)

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art.md`](../../../fiches/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art.md)
