---
aliases:
  - "Comprimer les états prolongeables de SAT par résolution binaire"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/28-supports-sat-par-resolution.md"
---

# Comprimer les états prolongeables de SAT par résolution binaire

Statut — Preuve mathématique et contrôles exhaustifs sur instances finies de CYC-0004  
Relevé — 2026-11-27  
Mots-clés — 2-CNF, 2-SAT, Krom, résolution, support satisfaisable, transversal, backdoor, projection existentielle, temps de fusion, clause vide, bord vide  
Concepts — compression, decision, uniforme, verification, bord_vide
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment décrire tous les choix sur les variables partagées qui se prolongent en solution sans en écrire la liste ?** Lorsque chaque clause contient au plus deux littéraux, on peut éliminer les variables privées et conserver de courtes clauses sur les variables restantes. Le nombre de clauses du résumé croît au plus comme le carré du nombre de variables de bord. Au bord vide, une clause vide indique qu’aucun prolongement n’existe.

**Comment représenter les clés de bord prolongeables d’une 2-CNF après résolution ?** On élimine les variables privées en conservant une conjonction d’au plus max(1, 2b²) clauses de largeur au plus deux sur b variables de bord. La représentation autorise la clause vide.

**Comment distinguer le vrai et le faux quand le bord de la projection est vide ?** La conjonction sans clause accepte l’unique affectation vide. La projection de (x) ∧ (¬x) contient une clause vide et rejette cette affectation.

## En mots simples

Deux morceaux d’une formule doivent pouvoir se dire quels choix communs restent possibles. Écrire un par un tous ces choix peut prendre beaucoup de place. Quand les conditions portent sur deux variables au plus, on peut éliminer les variables privées et garder une courte liste de conditions sur les autres. Même quand aucune variable ne reste, cette liste doit encore dire si le morceau avait une solution.

## Ce qui a débloqué

- **Familles** — logique, décomposition
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Décrire les clés prolongeables par les clauses qui subsistent après élimination des variables privées.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Réunir les clauses des enfants puis éliminer les variables privées par résolution. — ancrage : « Une fusion réunit les listes, élimine les variables devenues privées par résolution, trie et déduplique. »
- **Hypothèse qui rend l’outil applicable** — Les clauses ont au plus deux littéraux, et le résumé autorise la clause vide. — ancrage : « On élimine les variables privées en conservant une conjonction d’au plus max(1, 2b²) clauses de largeur au plus deux sur b variables de bord. La représentation autorise la clause vide. »
- **Forme d’obstacle levé** — Il fallait conserver exactement les choix qui ont au moins un prolongement. — ancrage : « On conserve exactement les clés qui se prolongent en solution du sous-arbre. »
- **Ce que l’outil ne donne pas** — En présence de clauses ternaires, le calcul se ramifie sur un ensemble de variables qui les rencontre toutes. Des clauses disjointes peuvent imposer un grand ensemble.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Une clé du bord dit quelles valeurs on fixe aux variables partagées entre un sous-arbre de clauses et le reste de la formule. On conserve exactement les clés qui se prolongent en solution du sous-arbre. Pour une 2-CNF, une conjonction de clauses de largeur au plus deux représente cet ensemble avec au plus max(1, 2b²) clauses pour b variables de bord. Une fusion réunit les listes, élimine les variables devenues privées par résolution, trie et déduplique. Pour s variables dans les deux bords réunis, le coût est O((s+1)³ log(s+2)) opérations sur mots. Cette garantie vaut sur chaque arbre fourni, même si sa frontière est large. Les tests comparent 225 212 clés à l’énumération des témoins. [Expérience binaire](../../../laboratoire/07_EXPERIMENTS/CYC-0004/deux_cnf/Rapport.md)

Au bord vide, la seule clé est l’affectation vide. Dans (x) ∧ (¬x), aucune valeur de x ne la prolonge en solution. Oublier x par résolution produit la clause vide, de largeur zéro, qui représente le faux. La conjonction vide, qui contient zéro clause, représente le vrai. [Preuve de CYC-0004, sections 1 et 2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0004.md)

Dans une 3-CNF normalisée, fixer les d variables d’un ensemble qui rencontre chaque clause ternaire donne une 2-CNF pour chacune des 2ᵈ affectations. Les enfants utilisent la même affectation de ces variables lors d’une fusion. On prend ensuite la disjonction des réponses des branches qui respectent la clé demandée. Une recherche par branchement trouve cet ensemble en O(3ᵈ · poly(N)), pour une entrée de N bits et un ensemble minimal en cardinalité d. Toute la méthode reste ainsi polynomiale lorsque d ≤ c log₂ N pour une constante c fixée. Des clauses ternaires disjointes rendent d arbitrairement grand. L’expérience contrôle 4 036 clés sur 93 formules et deux arbres. [Programme et oracle](../../../laboratoire/07_EXPERIMENTS/CYC-0004/passage_ternaire.py) · [Travail de Nishimura, Ragde et Szeider sur les backdoors](https://ac.tuwien.ac.at/files/pub/nishimura-ragde-szeider-2004.pdf)

## Liaisons

- remplace : [[1 - Fiches de fond/26-recurrence-tests-et-largeur|Pourquoi la fusion compte juste et pourquoi la largeur reste un obstacle]] (remplace la table dense par les clauses exactes sur la clique binaire étudiée dans)
- résout : [[4 - Dépôts extérieurs/45ck-p-np-research|45ck/p-np-research — Ce que la structure d’une formule permet de résoudre]] (retrouve par conditionnement le rôle des ensembles de variables traitables étudiés dans)

## Liens Obsidian

- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Représenter le vrai ou le faux après élimination de la dernière variable|Représenter le vrai ou le faux après élimination de la dernière variable]]
- Fiche d'origine, qui fait foi : [`fiches/28-supports-sat-par-resolution.md`](../../../fiches/28-supports-sat-par-resolution.md)
