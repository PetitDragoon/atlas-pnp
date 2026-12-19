---
aliases:
  - "Famille 243 · Ce que le comptage peut distinguer sans choisir un ordre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-243/README.md"
---

# Famille 243 · Ce que le comptage peut distinguer sans choisir un ordre

Statut — Appui méthodologique aux cycles 32 et 38. Transfert de borne ouvert.  
Relevé — 2026-11-28  
Mots-clés — calcul sans choix, choix symétrique avec témoins, automorphismes, grilles chargées, signatures par paires  
Concepts — modele, comptage, decision, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 38)

## Questions et réponses

**Comment distinguer deux réseaux dont un seul admet une solution si aucun ordre ne permet de choisir entre éléments équivalents ?** Une charge totale non nulle empêche toute solution. Sur des grilles assez grandes, un programme sans choix avec comptage ne distingue pourtant pas cette charge de son absence. Un choix accompagné de symétries qui préservent les décisions antérieures permet de séparer les deux grilles.

**Comment une question décidable par élimination de Gauss peut-elle échapper au calcul sans choix avec comptage ?** Le système modulo trois est résoluble en temps polynomial en choisissant des pivots. Sur les structures sans ordre de M1, chaque programme du modèle restreint rencontre des grilles assez grandes qu’il ne distingue pas, alors qu’une charge totale non nulle interdit la solution.

**Quelle conclusion autorise la collision entre les deux signatures du cycle 32 ?** Les huit comptes individuels et les 28 intersections par paires sont identiques sur des instances de verdict opposé. Cette paire réfute un décideur fondé sur ces seules données. Étendre la borne à un autre détecteur exige de préciser quelles observations il peut utiliser.

## En mots simples

Dans un réseau sans ordre donné, deux positions peuvent jouer exactement le même rôle. Un programme qui sait compter peut alors rester incapable de dire si une charge a été ajoutée, même quand elle rend les équations impossibles à satisfaire. On élargit ses possibilités en lui permettant de choisir une position parmi plusieurs. Pour chaque paire de candidats, il doit montrer comment envoyer le premier sur le second en respectant le réseau et les choix déjà faits. Cela suffit pour distinguer les deux réseaux étudiés.

## Ce qui a débloqué

- **Familles** — logique, invariants
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Construire deux structures de verdicts opposés et contrôler par leurs symétries toutes les observations autorisées.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Borner par les symétries les objets que construit un programme, à toute profondeur d’imbrication — ancrage : « La preuve utilise les symétries de la grille pour contrôler les objets que le programme peut construire, y compris les ensembles profondément imbriqués. »
- **Hypothèse qui rend l’outil applicable** — Le programme de calcul sans choix est fixé avant de prendre une grille suffisamment grande — ancrage : « En revanche, **pour chaque programme CPT fixé**, les réponses du programme coïncident sur les deux grilles dès que $L$ est assez grand pour ce programme. »
- **Forme d’obstacle levé** — Obtenir deux verdicts mathématiques opposés malgré l’égalité des observations du programme — ancrage : « Sur les structures sans ordre de M1, chaque programme du modèle restreint rencontre des grilles assez grandes qu’il ne distingue pas, alors qu’une charge totale non nulle interdit la solution. »
- **Ce que l’outil ne donne pas** — La séparation par choix certifié laisse ouverte sa portée pour l’ensemble du temps polynomial.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 à M2 et les passages de preuve qui y renvoient, dans la révision du dépôt citée ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Andreas Blass, Yuri Gurevich et Saharon Shelah, *Choiceless polynomial time* | 1999 | Sémantique du calcul par ensembles héréditairement finis et principe des supports. (M1, réf. 2) | à verser |
| Jin-Yi Cai, Martin Fürer et Neil Immerman, *An optimal lower bound on the number of variables for graph identification* | 1992 | Déplacement de la charge dans les gadgets pour maintenir l’indiscernabilité. (M1, réf. 4) | à verser |
| Peter J. Cameron, *Notes on classical groups* | 2000 | Dimension maximale d’un sous-espace isotrope pour une forme alternée. (M1, réf. 5) | à verser |
| Anuj Dawar, Erich Grädel, Bjarki Holm, Eryk Kopczyński et Wied Pakusa, *Definability of linear equation systems over groups and rings* | 2013 | Mise en forme du système d’équations à second membre constant pour le corollaire logique. (M1, réf. 7) | à verser |
| Anuj Dawar, David Richerby et Benjamin Rossman, *Choiceless polynomial time, counting and the Cai–Fürer–Immerman graphs* | 2008 | Transfert héréditaire des supports dans le modèle avec comptage. (M1, réf. 9) | à verser |
| Erich Grädel et Wied Pakusa, *Rank logic is dead, long live rank logic!* | 2019 | Syntaxe à deux sortes des opérateurs de rang et de résolubilité. (M1, réf. 10) | à verser |
| Erich Grädel, Wied Pakusa, Svenja Schalthöfer et Łukasz Kaiser, *Characterising choiceless polynomial time with first-order interpretations* | 2015 | Présentation du calcul sans choix par itérations d’interprétations du premier ordre. (M1, réf. 11) | à verser |
| Martin Grohe, Pascal Schweitzer et Daniel Wiebking, *Deep Weisfeiler Leman* | 2021 | Encodage et conventions des interprétations successives utilisées pour simuler les programmes. (M1, réf. 12) | à verser |
| Shamgar Gurevich et Ronny Hadani, *Notes on canonical quantization of symplectic vector spaces over finite fields* | 2009 | Produit du groupe de Heisenberg fini pour les états des arêtes. (M1, réf. 13) | à verser |
| Neil Immerman et Eric Lander, *Describing graphs: A first-order approach to graph canonization* | 1990 | Jeu de comptage à nombre borné de variables pour comparer les structures chargées. (M1, réf. 16) | à verser |
| L. H. Loomis et H. Whitney, *An inequality related to the isoperimetric inequality* | 1949 | Inégalité de projection en dimension trois pour minorer le bord d’une partie de la grille. (M1, réf. 18) | à verser |
| Victor Shoup, *A Computational Introduction to Number Theory and Algebra* | 2009 | Élimination linéaire en temps polynomial sur le corps à trois éléments. (M1, réf. 24) | à verser |
| Françoise Gire et H. Khanh Hoang, *An extension of fixpoint logic with a symmetry-based choice construct* | 1998 | Construction de témoins par cycles qui préservent les choix antérieurs. (M2, réf. 8) | à verser |
| Moritz Lichter et Pascal Schweitzer, *Choiceless polynomial time with witnessed symmetric choice* | 2023 | Sémantique du choix symétrique avec témoins, y compris les paramètres d’état. (M2, réf. 13) | à verser |
| OpenAI, *Choiceless polynomial time with counting does not capture polynomial time* | 2026 | Estimation des supports et comparaison des structures chargées reprises dans la séparation avec choix. (M2, réf. 15) | [[3 - Veille OpenAI Math/openai-math-243\|Famille 243, M1]] |

## Résultat

**Verdict.** Les deux manuscrits expliquent comment prouver qu’un mode d’observation manque une différence décisive, et quand une symétrie permet de choisir entre candidats. Le cycle 32 dispose déjà de son propre témoin d’insuffisance. Appliquer la borne aux détecteurs du laboratoire demanderait une traduction qui préserve leurs entrées et leurs verdicts. La question P contre NP reste ouverte.

## Résultats des manuscrits

**M1 · Une question dans P échappe au calcul sans choix avec comptage.** Une structure finie décrit des éléments et leurs relations sans imposer d’ordre aux éléments. Un algorithme ordinaire peut utiliser leur ordre dans le fichier pour choisir le premier pivot disponible. Le modèle CPT peut former des ensembles, les imbriquer et compter leurs membres. Il ne peut désigner arbitrairement un élément parmi plusieurs éléments indiscernables. Son budget polynomial porte sur le calcul et les objets mobilisés, sans plafond fixe sur la profondeur d’imbrication. [M1, p. 2, §1]

Sur **toute** structure finie à huit relations binaires fixées, la propriété $Q$ demande si un système d’équations linéaires modulo trois possède une solution. Pour $n$ éléments, ce système compte au plus $2n$ inconnues et $n+n^2$ équations. L’élimination de Gauss le décide en temps polynomial, avec une réponse indépendante de l’ordre des lignes et colonnes. Aucun programme CPT ne décide $Q$ sur toutes ces entrées. [M1, p. 3, théorème 1 et proposition 2]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Choiceless-polynomial-time-with-counting-does-not-capture-polynomial-time-September-23-2026/paper.pdf)

Les témoins sont deux structures tirées d’une grille cubique de côté $L$, chacune de taille $\Theta(L^3)$. Dans la première, toutes les charges aux sommets sont nulles et une solution explicite existe. Dans la seconde, un seul sommet porte la charge 1. Une solution obligerait la somme des charges à être nulle modulo trois, car chaque arête contribue avec deux signes opposés. Ainsi, pour **tout** $L\geq 2$, les réponses à $Q$ diffèrent. En revanche, **pour chaque programme CPT fixé**, les réponses du programme coïncident sur les deux grilles dès que $L$ est assez grand pour ce programme. La preuve utilise les symétries de la grille pour contrôler les objets que le programme peut construire, y compris les ensembles profondément imbriqués. [M1, p. 5, §1.4, p. 9, proposition 5, et p. 29, preuve du théorème 1]

**M2 · Ce qu’ajoute un choix certifié.** Sur le même vocabulaire de huit relations, il existe une formule fixe et un polynôme de ressources fixe tels que la formule donne vrai ou faux sur **toute** entrée finie. Aucune formule CPT avec comptage n’accepte exactement les mêmes entrées. La nouvelle formule contient une seule occurrence de l’opérateur de choix symétrique avec témoins (WSC), qui peut servir à plusieurs choix successifs. Pour **chaque paire** de candidats à une étape, le programme doit produire parmi ses témoins un automorphisme qui envoie le premier sur le second, préserve toutes les relations de l’entrée et fixe les paramètres et chacun des états déjà atteints. [M2, p. 2, théorème 1.1, et p. 5, condition (*)]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Witnessed-symmetric-choice-is-strictly-stronger-than-choiceless-polynomial-time-with-counting-September-24-2026/paper.pdf)

Sur les grilles, la formule choisit des états d’arêtes hors d’un arbre couvrant. Une transformation locale puis une circulation le long d’un cycle relient les choix possibles en préservant l’historique. L’arbre permet ensuite de vérifier si les choix se prolongent. La formule accepte la grille sans charge et rejette la grille à charge unité pour tout $L\geq2$. L’entrée vide distingue les deux questions. Pour M1, le système vide a une solution, l’affectation vide. Pour M2, l’ensemble des paramètres admissibles est vide et la formule vaut faux. L’accord sur les grilles suffit pourtant aux deux preuves. La capacité de CPT + WSC à exprimer toute question dans P reste également ouverte. [M2, p. 2–4, introduction, p. 18, proposition 4.4, p. 22, théorème 5.5, et p. 43–44, théorème 9.3 et conclusion] [M1, p. 3, convention sur le système vide]

## Témoins du laboratoire et portée du rapprochement

**Cycle 32 · Signature insuffisante.** Le cercle est fourni dans l’ordre. Chaque clause supplémentaire élimine un ensemble de mots admis par le cercle. J’ai énuméré les $2^6=64$ mots des deux témoins à huit clauses et retrouvé les 20 mots admis avant l’ajout des clauses. Les huit tailles individuelles et les 28 intersections de deux clauses coïncident entrée par entrée. Leurs sommes respectives valent 29 et 10. Seul le trio des clauses 6, 7 et 8 a une intersection non vide dans le premier témoin, réduite au mot `001101`. Dans le second témoin, toutes les intersections triples sont vides. L’inclusion-exclusion donne donc **$20-29+10-1=0$** solution dans le premier et **$20-29+10=1$** dans le second, le mot `001001`. Toute règle qui reçoit uniquement la signature commune doit rendre la même réponse sur ces deux entrées. [Rapport du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md) · [Clauses et mesures](../../../laboratoire/07_EXPERIMENTS/CYC-0032/mesures.json)

**Cycle 38 · L’identité du bloc caché.** Deux copies de l’anneau peuvent toucher les mêmes ports et satisfaire la même signature. Le localiseur retourne les deux composantes, chacune projetable. Le même fichier est compatible avec les deux désignations historiques. Choisir une copie pour calculer sa projection et retrouver celle que l’auteur avait en tête sont donc deux demandes différentes. [Rapport du cycle 38, « Garantie et limites de la découverte »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md)

**Inférence de transfert.** L’objet commun est une paire d’entrées comparée au moyen d’observations spécifiées. Au cycle 32, une collision finie suffit à réfuter la signature par paires. Dans M1, un seuil dépendant du programme permet de traiter tous les programmes CPT. Pour en déduire une borne sur un détecteur de clauses, il faudrait transformer les grilles en instances du laboratoire par une construction exprimable dans CPT, préserver leurs réponses opposées et exprimer le détecteur dans ce même modèle. Les noms du fichier et l’ordre fourni au programme peuvent influencer ses choix intermédiaires. Au cycle 38, une transposition explicite de deux candidats, vérifiée sur toutes les clauses et fixant les ports et l’historique, pourrait autoriser un choix WSC entre eux. Elle autoriserait le calcul d’une réponse indépendante de ce choix. L’identité historique exigerait, elle, une information supplémentaire.

## Contrôles et limites

Lecture ciblée des textes paginés et contre-lecture des quantificateurs, des signes et de la portée des deux requêtes. Contrôle visuel à 200 dpi des pages PDF 3 et 9 de M1 et 2, 5, 18 et 43 de M2. L’énumération locale porte sur les deux instances du cycle 32. Les preuves complètes des manuscrits et les expériences du cycle 38 n’ont pas été reproduites. L’index officiel associe à M1 la déclaration Lean `OAI.CPTSeparation.main` et le fichier `OAI/ModelTheory/Choiceless/Separation.lean`. Aucun résultat correspondant à M2 n’y a été repéré. L’index atteste le référencement de M1. Je n’ai ni consulté de journal de compilation par un tiers, ni compilé la preuve, ni inspecté ses axiomes. Ce relevé et sa contre-lecture ont un seul auteur. [Index officiel figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-243/README.md`](../../../fiches/openai-math-243/README.md)
