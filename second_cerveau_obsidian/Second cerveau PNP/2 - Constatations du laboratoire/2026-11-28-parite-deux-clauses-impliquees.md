---
aliases:
  - "Deux clauses impliquées éprouvent la reconnaissance de la parité"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-parite-deux-clauses-impliquees.md"
---

# Deux clauses impliquées éprouvent la reconnaissance de la parité

Statut — Contrôle de robustesse reproduit après la clôture de CYC-0014  
Relevé — 2026-11-28  
Mots-clés — parité gardée, clause impliquée, compilation, localisation multibranche, ports, 75 clauses  
Concepts — affine, coupure, verification, modele, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Comment vérifier si une formule est toujours reconnue après l’ajout d’une contrainte qui conserve toutes ses solutions ?** On compare deux ajouts séparés à la même formule et on énumère les affectations du bloc dans chaque cas. Les douze solutions demeurent identiques. Une contrainte reliant deux étages suffit pourtant à faire refuser la compilation, tandis que l’autre ajout conserve la reconnaissance.

**Une clause déjà impliquée peut-elle faire refuser le compilateur d’un bloc à parité gardée ?** Oui. Ajouter x₇ ∨ ¬x₁₀, qui découle de x₁₀ ⇒ x₅ ⇒ x₇, entraîne le refus au bloc et à la racine. Ajouter à la place x₇ ∨ ¬x₈ laisse les deux XOR et les deux branches reconnus.

**Quelle vérification établit que les deux ajouts conservent la sémantique du bloc ?** Pour chaque version, l’énumération des 1 024 affectations aux dix variables locales retrouve les mêmes douze modèles complets et les mêmes douze mots sur les quatre ports.

## En mots simples

Une contrainte peut être vraie dans toutes les solutions et pourtant modifier les liens que voit un programme. Ici on essaie séparément deux contraintes qui ont cette propriété. L’une relie deux variables déjà voisines et le programme reconnaît encore les groupes. L’autre crée un voisin de plus pour les paires qu’il cherchait, ce qui empêche leur reconnaissance. En essayant toutes les affectations locales, on vérifie que les solutions sont restées exactement les mêmes.

## Ce qui a débloqué

- **Familles** — logique, combinatoire
- **Sphère de départ** — logique et preuve
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Énumérer toutes les affectations locales afin de comparer les modèles des trois versions. — ancrage : « L’énumération des 1 024 affectations aux dix variables locales retrouve exactement les mêmes douze modèles complets. »
- **Hypothèse qui rend l’outil applicable** — Comparer deux ajouts séparés, chacun limité à une occurrence dans le même encodage de départ. — ancrage : « Chacun des deux essais part du même DIMACS de 74 clauses. On ajoute une seule occurrence, en position 75. »
- **Forme d’obstacle levé** — Identifier le changement de voisinage qui fait disparaître les groupes reconnus. — ancrage : « Chacune des deux paires de variables internes qui révélait un XOR acquiert ainsi un quatrième voisin. Le compilateur ne retient plus aucun groupe. »
- **Ce que l’outil ne donne pas** — La reconnaissance de la parité est établie pour l’encodage étudié et échoue déjà sur une variante équivalente.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Chacun des deux essais part du même DIMACS de 74 clauses. On ajoute une seule occurrence, en position 75. Le premier bloc compte 19 clauses, et chacun des deux blocs modifiés en compte 20. Dans les trois cas, le bord mesuré dans l’arbre est formé des variables 1, 2, 3 et 4. L’énumération des 1 024 affectations aux dix variables locales retrouve exactement les mêmes douze modèles complets. Leurs projections donnent douze mots distincts sur les quatre ports. [DIMACS d’origine](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [Douze modèles et diagnostics](../../../laboratoire/07_EXPERIMENTS/CYC-0014/robustesse_clauses.json)

| Ajout | Justification dans les clauses d’origine | Compilation au bloc | Compilation à la racine | Bloc rendu par le localiseur multibranche |
|---|---|---|---|---|
| Aucun | — | Deux XOR, deux branches | SAT | Clauses 1 à 19 |
| $x_7 \lor \neg x_8$ | $x_8 \Rightarrow x_1 \Rightarrow x_7$ | Deux XOR, deux branches | SAT | Clauses 1 à 19 et 75 |
| $x_7 \lor \neg x_{10}$ | $x_{10} \Rightarrow x_5 \Rightarrow x_7$ | Refus | Refus | Clauses 1 à 19 et 75 |

Le premier ajout relie deux variables internes du premier étage qui étaient déjà voisines. Le second relie le premier étage au deuxième. Chacune des deux paires de variables internes qui révélait un XOR acquiert ainsi un quatrième voisin. Le compilateur ne retient plus aucun groupe. La résolution de secours rencontre une clause de largeur quatre au bloc comme à la racine. Les nœuds correspondants sont 119 et 148 en numérotation depuis zéro. Un modèle global est vérifié directement pour les deux variantes. [Banc de reproduction](../../../laboratoire/07_EXPERIMENTS/CYC-0014/robustesse_clauses.py)

Le localiseur multibranche rend dans les deux cas une seule réponse, comprenant la clause ajoutée. Il projette le bloc entier sur ses quatre ports. À garde 4 égale à zéro, il impose la parité paire des ports 1, 2 et 3. À garde égale à un, il accepte les huit combinaisons. Le succès de CYC-0014 sur la chaîne OU/ET est donc une propriété de l’encodage étudié. Ajouter une seule conséquence logique peut suffire à changer son verdict de compilation tout en conservant chaque modèle et le diagnostic du localiseur. [[1 - Fiches de fond/49-parite-par-groupes-de-portes|Fiche du compilateur]] · [[2 - Constatations du laboratoire/2026-11-28-plusieurs-fils-du-compteur|Localisation multibranche]]

Depuis la racine du projet, `python3 -B laboratoire/07_EXPERIMENTS/CYC-0014/robustesse_clauses.py` reconstruit séparément les deux DIMACS temporaires, vérifie les modèles complets et affiche les trois diagnostics.

## Liaisons

- précise : [[1 - Fiches de fond/49-parite-par-groupes-de-portes|Reconnaître une parité calculée par plusieurs portes]] (précise la sensibilité aux clauses impliquées du compilateur de)
- résout : [[2 - Constatations du laboratoire/2026-11-28-plusieurs-fils-du-compteur|Retrouver le compteur quand plusieurs fils servent au décor]] (retrouve le bloc entier dans les deux variantes par le localiseur de)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-parite-deux-clauses-impliquees.md`](../../../fiches/2026-11-28-parite-deux-clauses-impliquees.md)
