---
aliases:
  - "Famille 129 · Combien d’états faut-il pour reconnaître qu’un chemin existe ou qu’il est impossible ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-129/README.md"
---

# Famille 129 · Combien d’états faut-il pour reconnaître qu’un chemin existe ou qu’il est impossible ?

Statut — Appui méthodologique aux cycles 3 et 40 sur le choix de la représentation. Aucun transfert de borne à SAT établi.  
Relevé — 2026-11-28  
Mots-clés — automate à deux sens, complémentation, déterminisation, produit de relations, états partagés, tables de frontière  
Concepts — borne, modele, compression, coupure, transfert
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Pourquoi est-il si coûteux de reconnaître qu’aucun chemin ne traverse une suite de relations, même si on peut la relire ?** Un contexte qui fixe le point d’entrée et le point de sortie peut distinguer deux relations dès qu’un seul couple diffère. Pour l’absence de chemin, les traversées d’un segment imposent une contrainte d’inclusion inverse. Pour l’existence sans choix non déterministe, les appariements doivent préserver ces distinctions.

**Quelle opération reconnaît un mot dont chaque lettre est une relation binaire sur un ensemble d’états ?** Le produit relationnel compose les pas successifs. Avec extrémités libres, le mot est accepté si la relation composée contient un couple.

**Un chemin XOR avec k états partagés essentiels exige-t-il une représentation de taille 2ᵏ ?** Une table explicite a 2ᵏ entrées pour un mot fixé. Sur le chemin reconnu, k−1 équations de segment suffisent pour représenter la relation entre les états.

## En mots simples

Chaque lettre autorise certains passages entre deux positions successives. Deviner un chemin suffit pour constater qu’il en existe un. Pour certifier son absence, la machine doit tenir compte des passages que le reste du mot pourrait encore tester. Revenir en arrière ne lui évite pas d’avoir un grand nombre d’états. Il en va de même pour une machine qui doit reconnaître un chemin sans pouvoir le deviner.

## Ce qui a débloqué

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — algèbre
- **Outil** — Traduire les traversées en relations de bord pour M1 et en produits d’appariements pour M2 (M1, p. 4–5 ; M2, p. 18–19). — ancrage : « La preuve code les traversées d’un segment par quatre relations d’entrée et de sortie. »
- **Hypothèse qui rend l’outil applicable** — Le contexte dispose de toutes les relations, y compris les identités partielles qui sondent un couple (M1, p. 5 ; M2, p. 18–19). — ancrage : « La longueur $\ell$ est arbitraire et l’alphabet contient **toutes** les $2^{h^2}$ relations. »
- **Forme d’obstacle levé** — Imposer un nombre d’états suffisant pour distinguer les produits malgré les relectures (M2, p. 18–19). — ancrage : « Les compositions de ces appariements doivent représenter fidèlement les produits de relations que le contexte peut distinguer. »
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Deux questions sur les mêmes chemins

Sur un ensemble $H$ de $h\ge2$ points, chaque lettre est une relation binaire, c’est-à-dire la liste des déplacements autorisés en un pas. Un mot $R_1\cdots R_\ell$ est accepté s’il existe un chemin $p_0,\ldots,p_\ell$ qui emprunte successivement ces relations. Les extrémités sont libres. Le mot vide est accepté puisque son produit est l’identité. La longueur $\ell$ est arbitraire et l’alphabet contient **toutes** les $2^{h^2}$ relations. Une lettre écrite comme matrice booléenne occuperait déjà $h^2$ bits. Les deux manuscrits comptent les états de commande d’une machine munie d’une seule tête de lecture et dépourvue de ruban de travail. [M1, p. 1–3, §1] · [M2, p. 2–3, §1.1–1.2].

**M1 — reconnaître l’absence de chemin.** Pour tout $n\ge4$, avec $h=n-2$, un automate non déterministe à $n$ états reconnaît l’existence d’un chemin en devinant le point suivant. Tout automate non déterministe à deux sens qui reconnaît le complément sur le même alphabet doit avoir au moins $\tfrac12\,2^{\lfloor(n-4)/127\rfloor}-1$ états. La tête peut revenir sur ses pas autant de fois que nécessaire. Un mot est accepté dès qu’une branche finie atteint un état acceptant. La preuve code les traversées d’un segment par quatre relations d’entrée et de sortie. Pour une machine qui accepte exactement les mots dont le produit est la relation vide, ajouter des traversées possibles au diagramme impose une inclusion **inverse** entre les produits de relations représentés. [M1, p. 1, théorème 1.1, p. 4–5, théorème 2.1 et proposition 2.3, p. 15–16, preuve]. [Manuscrit sur la complémentation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/paper.pdf)

**M2 — reconnaître l’existence du chemin sans deviner.** Pour tout $h\ge2$, la source non déterministe utilise $h+3$ états, dont un état de rejet, et aucun déplacement à gauche. Tout automate déterministe à deux sens équivalent, à $s$ états, vérifie $4(s+2)^2\ge2^{\lfloor(h-2)/31\rfloor}$. Si l’état initial acceptant vaut succès immédiat, $s+1$ remplace $s+2$. La preuve représente chaque lettre par un appariement de points de raccordement. Les compositions de ces appariements doivent représenter fidèlement les produits de relations que le contexte peut distinguer. Cette preuve directe donne une borne de déterminisation plus forte que celle déduite de la complémentation en M1. Les deux résultats excluent un polynôme en nombre d’états qui conviendrait à tous les alphabets finis. Le même énoncé sur un alphabet fixé demanderait une autre preuve. [M2, p. 2, théorème 1.1, p. 18–19, proposition 5.1 et lemme 5.2] · [M1, p. 17, corollaire 5.3]. [Manuscrit sur la déterminisation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-exponential-two-way-deterministic-state-lower-bound-for-one-way-liveness-September-25-2026/main.pdf)

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 et M2 et les passages de démonstration qui précisent chaque emprunt, dans la révision du dépôt citée par la fiche. [M1, bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/paper.pdf#page=17) · [M2, bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-exponential-two-way-deterministic-state-lower-bound-for-one-way-liveness-September-25-2026/main.pdf#page=19).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M1 [1] · Viliam Geffert, Carlo Mereghetti et Giovanni Pighizzini, *Complementing Two-Way Finite Automata* | 2005 | M1, p. 17. La version de conférence fournit les conventions des marqueurs et la normalisation employées dans ce corollaire. | à verser |
| M1 [2] · Viliam Geffert, Carlo Mereghetti et Giovanni Pighizzini, *Complementing Two-Way Finite Automata* | 2007 | M1, p. 17. La complémentation déterministe à surcoût linéaire convertit la borne de complémentation en corollaire de déterminisation. | à verser |
| M1 [4] · Christos Kapoutsis, *Small Sweeping 2NFAs Are Not Closed under Complement* | 2006 | M1, § 1. Le langage témoin de Kapoutsis pour les parcours en balayage est repris avec des retours cette fois autorisés en tout point. | à verser |
| M1 [5] · Paul Martin et Volodymyr Mazorchuk, *Partitioned binary relations* | 2013 | M1, § 2. Le produit des relations binaires partitionnées encode le raccord des traversées possibles aux bords d’un segment. | à verser |
| M1 [6] · OpenAI, *An exponential two-way deterministic state lower bound for one-way liveness* | 2026 | M1, p. 3 et 10. Le manuscrit adapte l’amplification par conjugaison de son compagnon M2 aux traversées non déterministes. | [famille 129, M2](#deux-questions-sur-les-mêmes-chemins) |
| M1 [7] · William J. Sakoda et Michael Sipser, *Nondeterminism and the Size of Two Way Finite Automata* | 1978 | M1 et M2, p. 1. La famille de mots sur toutes les relations fournit le langage témoin pour les deux bornes. | à verser |
| M2 [1] · Kehinde Adeogun et Christos Kapoutsis, *A Quadratic Lower Bound for 2DFAs against One-Way Liveness* | 2026 | M2, § 5. Le contexte qui isole un couple distingue les relations. Le lemme 5.2 vérifie cette propriété pour le modèle du manuscrit. | à verser |
| M2 [3] · Karl Auinger, *Krohn–Rhodes Complexity of Brauer Type Semigroups* | 2012 | M2, p. 4–5. Le coin d’une projection de rang inférieur fournit le modèle de la réduction à moins de ports, étendue aux idempotents. | à verser |
| M2 [4] · Richard Brauer, *On Algebras Which are Connected with the Semisimple Continuous Groups* | 1937 | M2, § 2. Les diagrammes de Brauer donnent les appariements dont la multiplication recolle les ports. | à verser |
| M2 [7] · James East et Robert D. Gray, *Diagram Monoids and Graham–Houghton Graphs: Idempotents and Generating Sets of Ideals* | 2017 | M2, p. 4. Le rang transversal du monoïde d’appariements est la quantité suivie dans les produits. | à verser |
| M2 [10] · Klaus-Jörn Lange, Pierre McKenzie et Alain Tapp, *Reversible Space Equals Deterministic Space* | 2000 | M2, p. 13. La simulation réversible par parcours des configurations est adaptée aux emplacements de transition et aux feuilles ajoutées. | à verser |
| M2 [12] · Jean-Éric Pin, *Syntactic Semigroups* | 1997 | M2, p. 5. Le monoïde local d’un idempotent fournit le cadre de la réduction du nombre de ports. | à verser |
| M2 [16] · Michael Sipser, *Halting Space-Bounded Computations* | 1980 | M2, p. 3 et 13. Le parcours de l’arbre des configurations inspire la simulation des transitions, redémontrée pour les diagrammes. | à verser |

## Ce que le contexte peut distinguer

**Faits du laboratoire.** Dans CYC-0040, un état partagé est une variable booléenne non publique présente des deux côtés d’une coupure. Pour remplacer un bloc, la relation projetée conserve le verdict pour chaque affectation des ports et de ces variables. Sur un chemin XOR reconnu à $k\ge2$ sites partagés, les $k-1$ équations entre sites consécutifs suffisent. Tous les sites peuvent influer sur le verdict. Une table exhaustive pour un mot public fixé écrirait $2^k$ valeurs. Dans CYC-0003, sur la clique à témoins privés à $v\ge3$ sommets, tout arbre doit écrire au moins $2^{\lceil2v/3\rceil}$ enregistrements s’il matérialise chaque clé positive séparément. Regrouper les affectations par nombre de sommets à zéro donne pourtant le compte exact en temps polynomial. [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|États partagés de CYC-0040]] · [Borne et compteur de CYC-0003](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md)

**Test de transfert.** L’objet commun est la relation entre deux extrémités après élimination des points internes. Dans les manuscrits, fixer l’entrée à $p$ et la sortie à $q$ au moyen des identités partielles $I_{\{p\}}$ et $I_{\{q\}}$ distingue chaque case d’une relation $R$. Sur deux points, le calcul a vérifié les $16\times4=64$ égalités de verdict entre « $I_{\{p\}} R I_{\{q\}}$ est non vide » et « $(p,q)\in R$ ». Sur le chemin du cycle 40, une fois les ports fixés, chaque pas conserve ou inverse le bit. Pour les huit mots de trois bits, la composition donne exactement deux relations entre extrémités, l’identité pour une parité paire et l’inversion pour une parité impaire. Ces deux relations sont distinctes dans un contexte qui fixe les deux bouts, mais leurs compositions ne peuvent engendrer les seize relations requises dès $h=2$. [M1, p. 5, proposition 2.3] · [M2, p. 18–19, lemme 5.2] · [Équations du chemin, §6](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0040.md)

**Verdict.** Les deux manuscrits appuient la distinction du laboratoire entre l’information qu’un contexte peut tester et le coût de la représenter. Pour importer leur borne, il faudrait montrer qu’une petite représentation locale produirait, à coût contrôlé, une petite machine du modèle visé sur la famille complète de relations. Le calcul XOR montre précisément où cette identification échoue. Les bornes en états n’établissent donc aucune borne de temps pour SAT ni de séparation entre P et NP.

**Contrôles.** Lecture ciblée des textes paginés et des passages de preuve cités, avec contrôle visuel à 200 ppp des deux inégalités sur les pages PDF 1 de M1 et 2 de M2. La contre-lecture a porté sur le sens de l’inclusion, l’acceptation initiale, l’alphabet croissant et l’unité de coût. Les deux calculs finis ci-dessus ont été exécutés pour cette fiche. L’index Lean de la révision étudiée répertorie les déclarations `OAI.TwoWayComplementation.complementation_lower_bound_finite` et `OAI.OneWayLiveness.main_theorem`. La vérification s’arrête au référencement. Elle ne comprend ni examen d’un journal de compilation par un tiers, ni recompilation locale, ni audit indépendant des démonstrations. [Index Lean figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-129/README.md`](../../../fiches/openai-math-129/README.md)
