---
aliases:
  - "Sous quelles formes peut-on poser P contre NP, et que demande chacune de construire ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-formes-de-p-contre-np.md"
---

# Sous quelles formes peut-on poser P contre NP, et que demande chacune de construire ?

Statut — Synthèse de la direction à partir des fiches du carnet et de sa mémoire. Les dates et attributions sont citées de mémoire ; aucune source externe n’a été relue pour cette fiche. Une passe de contrôle par une autre famille de modèles reste à faire.  
Relevé — 2026-11-29  
Mots-clés — reformulation, circuits, permanent, déterminant, complexité des preuves, méta-complexité, dérandomisation, complexité descriptive, polymorphismes, communication, comptage, construction  
Concepts — barriere, borne, transfert, recherche, modele, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Quand on cherche à montrer qu’aucun algorithme rapide ne résout un problème, que pourrait-on construire et vérifier à la place ?** On peut chercher un algorithme qui décide si une formule a une solution plus vite qu’en essayant tous les cas. Pour la classe de circuits concernée, ce gain entraîne une borne inférieure. Une autre formulation demande de construire un générateur qui remplace le hasard dans certains tests.

**Quelles formes transforment l’absence en construction ?** Trois nettement : « un algorithme donne une borne », « difficulté contre hasard », et les symétries des contraintes.

**Lesquelles n’ont pas de fiche dans le carnet ?** Quatre : la cryptographie, les preuves vérifiables par sondage, difficulté contre hasard et la forme logique. Les deux dernières sont celles que cette fiche propose d’ouvrir. Depuis, la forme logique a reçu une [[2 - Constatations du laboratoire/2026-11-29-la-forme-logique-sur-les-cercles|reconnaissance sur les cercles]].

## En mots simples

Pour montrer qu’aucun programme rapide ne convient, il faut écarter chaque programme qui respecterait la limite de temps. Dans certaines formulations, on peut chercher à construire un objet précis. Un exemple est un programme qui teste des formules plus vite qu’en essayant tous les cas. Pour savoir ce que sa construction établirait, il faut préciser quels circuits elle permettrait d’écarter.

## Les douze formes

- Familles : transformation, construction · sphère de départ : complexité et algorithmes · sphère visée : complexité et algorithmes, algèbre, logique et preuve

| Forme | Ce qu’il faut construire | Ce qu’une machine vérifie | Où elle bute | Dans le carnet |
|---|---|---|---|---|
| Circuits | rien : une pure absence de petit circuit | la taille exacte de petits circuits | preuves naturelles | [[1 - Fiches de fond/05-circuits\|fiche 5]], [[1 - Fiches de fond/03-preuves-naturelles\|fiche 3]] |
| Un algorithme donne une borne | un algorithme de satisfaisabilité un peu plus rapide que la recherche exhaustive | l’algorithme et son temps | il faut un algorithme pour des circuits plus forts | [[1 - Fiches de fond/06-williams\|fiche 6]], [[2 - Constatations du laboratoire/2026-11-29-du-temps-du-solveur-a-la-borne-de-circuits\|CYC-0062]] |
| Permanent contre déterminant | une borne inférieure de circuits arithmétiques pour le permanent | des identités polynomiales ; une preuve Lean | séparation VP ≠ VNP **annoncée** le 23 novembre 2026, non vérifiée par un mathématicien ; le passage au booléen reste ouvert | [[1 - Fiches de fond/12-vp-vnp\|fiche 12]] |
| Complexité des preuves | des formules dures pour chaque système de preuve | des réfutations courtes ou leur absence en petit | les systèmes forts | [[1 - Fiches de fond/09-complexite-preuves\|fiche 9]] |
| Méta-complexité et magnification | une borne à peine plus que linéaire pour un problème qui parle de complexité | des comptes sur de petites tailles | le seuil de magnification | [[1 - Fiches de fond/07-magnification\|fiche 7]] |
| Cryptographie | une fonction à sens unique, ou sa réfutation | des distingueurs | P ≠ NP est nécessaire, pas suffisant | absente |
| Symétries des contraintes | des polymorphismes (algorithme) ou leur point d’appui (dureté) | l’énumération des symétries en petite arité | la dureté suppose P ≠ NP | [[2 - Constatations du laboratoire/2026-11-29-un-couple-a-promesse-classe-difficile\|CYC-0078]] |
| Preuves vérifiables par sondage | des réductions qui créent un écart | la réduction sur de petits cas | tout est conditionnel à P ≠ NP | absente |
| Communication et relèvement | un gadget qui transporte une borne de requêtes en borne de communication | de petites matrices | la conjecture de composition | [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art\|état de l’art]] |
| Difficulté contre hasard | un générateur pseudo-aléatoire | la sortie du générateur contre des tests | borne et générateur s’impliquent l’un l’autre | absente |
| Forme logique | une propriété exprimable dans une logique et pas dans l’autre | des paires de structures indiscernables | l’ordre sur les structures | [[2 - Constatations du laboratoire/2026-11-29-la-forme-logique-sur-les-cercles\|reconnaissance sur les cercles]], [[2 - Constatations du laboratoire/2026-11-29-les-grilles-de-parites-et-la-forme-logique\|CYC-0080]] |
| Comptage | des réductions par interpolation | des comptes exacts | ne dit rien de la décision | [[2 - Constatations du laboratoire/2026-11-29-compter-sur-le-cercle-est-difficile\|CYC-0073]] |

## Trois formes qui changent la tâche

- **Un algorithme donne une borne.** Trouver un algorithme de satisfaisabilité plus rapide que l’essai de tous les cas, pour une classe de circuits, entraîne qu’une fonction échappe à cette classe. C’est la seule voie qui ait donné une borne nouvelle contre une classe de circuits naturelle depuis les années 1980, de mémoire.
- **Difficulté contre hasard.** Une fonction assez dure fournit un générateur qui remplace le hasard, et réciproquement retirer le hasard de certains tests entraîne des bornes de circuits. La question d’absence devient : construire un générateur. La veille en a un exemple récent sur l’espace logarithmique (famille 103, résultat annoncé).
- **Symétries des contraintes.** Le côté facile se prouve en exhibant une symétrie, le côté dur en montrant que toutes les symétries gardent un point d’appui borné. Le carnet en a un cas vérifié par machine.

## Deux formes à ouvrir

- **La forme logique.** P et NP se décrivent comme deux pouvoirs d’expression. Séparer revient à exhiber deux structures que la logique faible confond et que la forte distingue : c’est la technique de la [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|paire indiscernable]]. Deux familles de la veille (133 et 243) en donnent des exemples, et l’une de leurs paires ressemble aux anneaux de parités du carnet. `[Inférence]` : ce rapprochement vient d’un agent et n’est pas éprouvé.
- **La complexité des preuves par certificats.** Plusieurs impossibilités de la veille reposent sur un certificat dual de degré borné. La question pour le carnet : quel degré de certificat faut-il sur les cercles de lampes, et croît-il avec leur taille ?

## Limites

- **Correction du 29 novembre 2026.** La première version de cette fiche disait « bornes polynomiales seulement » pour permanent contre déterminant. C’était faux : la fiche 12 du carnet consignait depuis le 27 novembre l’annonce d’une séparation superpolynomiale. L’erreur venait de la mémoire de la direction, antérieure à cette annonce, utilisée à la place du carnet.

- Fiche de synthèse : les colonnes « où elle bute » résument en quelques mots des obstacles qui demandent chacun une fiche.
- Aucune des douze formes n’a résolu le problème. Chacune a déplacé la difficulté.
- Les quatre formes sans fiche dans le carnet n’ont pas reçu de recherche d’antériorité.

## Provenance

Rédaction : Claude (direction). Les exemples tirés de la veille viennent de la lecture de 44 fiches par trois contextes Claude Opus 5.5. Voir [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|comment prouve-t-on qu’une chose n’existe pas]].

## Autres questions

**Pourquoi ranger les formes du problème ?** Prouver qu’aucun algorithme rapide n’existe est une preuve d’absence. Certaines réécritures du problème changent cette tâche en une construction, que des agents et un vérificateur savent mener.

**Quel est le critère ?** Pour chaque forme : que faut-il construire, et qu’est-ce qu’une machine peut vérifier ?

## Liaisons

- prolonge : [[1 - Fiches de fond/01-probleme|Ce qui déciderait P contre NP]] (complète par un critère de construction la présentation du problème de)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]] (s’appuie sur le catalogue des preuves d’absence de)
- s'appuie sur : [[1 - Fiches de fond/06-williams|Comment accélérer SAT donne une borne inférieure de circuits]] (reprend la voie où un algorithme donne une borne, décrite dans)
- s'appuie sur : [[1 - Fiches de fond/12-vp-vnp|Séparer VP et VNP, puis comprendre le passage au booléen]] (reprend la forme algébrique décrite dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|Quelle transformation du problème choisir ? État de l’art de quatre pistes]] (reprend l’état des transformations candidates dressé dans)
- éclaire : [[2 - Constatations du laboratoire/2026-11-29-un-couple-a-promesse-classe-difficile|Le couple à promesse (R, NAE₄) est-il facile ou difficile ?]] (illustre la forme des symétries par le cas classé dans)
- s'appuie sur : [[1 - Fiches de fond/09-complexite-preuves|Quelle borne sur les preuves suffirait à séparer P et NP ?]] (reprend la forme des systèmes de preuve décrite dans)
- compare : [[4 - Dépôts extérieurs/veille-barriere-localite|Une preuve de borne résiste-t-elle à quelques portes-oracles locales ?]] (relie la forme de la méta-complexité à la barrière décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-formes-de-p-contre-np.md`](../../../fiches/2026-11-29-formes-de-p-contre-np.md)
