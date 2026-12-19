---
aliases:
  - "Famille 244 · Le principe de partition et le choix d’un représentant"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-244/README.md"
---

# Famille 244 · Le principe de partition et le choix d’un représentant

Statut — Prépublication analysée. Appui au contrôle d’un comptage des cycles 35 et 37.  
Relevé — 2026-11-28  
Mots-clés — principe de partition, axiome du choix, modèle symétrique, première clause violée, témoin  
Concepts — modele, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 39)

## Questions et réponses

**Si toute partition permet d’associer à ses lots des objets distincts pris dans leur réunion, peut-on aussi choisir un objet dans chaque lot ?** Le manuscrit sépare les deux exigences sous l’hypothèse que la théorie des ensembles de départ est cohérente. Dans le modèle construit, l’association est possible pour toute partition, mais une famille particulière de parties non vides n’admet aucun choix de représentants.

**Le principe de partition peut-il coexister avec le choix pour les familles indexées par les ordinaux et l’échec du choix général ?** Oui au sens de la cohérence relative. À partir de la cohérence de ZF, les auteurs obtiennent celle de ces trois assertions ajoutées à ZF.

**Comment attribuer à une seule clause un mot qui en viole plusieurs dans les cycles 35 et 37 ?** Ordonner les clauses puis attribuer le mot à sa première violation partitionne les mots rejetés. La somme des classes compte alors chaque mot une seule fois.

## En mots simples

Imaginons des objets répartis dans des lots. On voudrait désigner un objet différent pour chaque lot. Si on exige en plus que chaque objet provienne de son propre lot, la tâche change. Le manuscrit construit un monde où la première règle vaut pour toutes les partitions et où la seconde échoue pour une famille précise.

## Ce que démontre le manuscrit

Répartissons des objets en lots non vides. Le principe de partition (PP) affirme qu’on peut associer à chaque lot un objet distinct. L’axiome du choix (AC) exige qu’on puisse prendre cet objet **dans le lot correspondant**, pour toute famille de lots non vides disjoints. En termes de fonctions, toute surjection $f:X\to Y$ donne, sous PP, une injection $j:Y\to X$. Choisir dans chaque fibre impose en plus $f(j(y))=y$ pour tout $y\in Y$. [M1, p. 3, introduction]

Le seul manuscrit de la famille établit un résultat de cohérence relative. Si la théorie des ensembles de Zermelo et Fraenkel (ZF) est cohérente, alors ZF avec PP, le choix pour toute famille d’ensembles non vides indexée par un ordinal, et la négation d’AC est aussi cohérente. Un second énoncé part d’une hypothèse plus forte. Pour **tout modèle transitif dénombrable** $V$ de ZFC, il existe une extension générique $V[G]$ contenant un modèle symétrique transitif $W$ intermédiaire. Ce dernier vérifie les trois propriétés, a les mêmes ordinaux que $V$, et toute suite dénombrable d’éléments de $V$ appartenant à $W$ appartient déjà à $V$. Dans $W$, l’ensemble $A$ des étiquettes ne peut être bien ordonné. La famille de toutes ses parties non vides prises dans $W$ y est dépourvue de fonction de choix. Les théorèmes portent sur des ensembles de rang arbitraire, sans paramètre de taille d’entrée algorithmique. [M1, p. 3, théorèmes 1.1 et 1.2, p. 37, lemme 7.4 et théorème 7.5, p. 42–43, §8.5–8.6] [Manuscrit d’OpenAI, 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Partition-Principle-does-not-imply-Choice-September-24-2026/partition-principle-without-choice.pdf)

Pour obtenir PP, l’auteur montre que toute image surjective non bien ordonnable de $A$ est en bijection avec $A$. Il regroupe les classes d’un quotient selon les sous-diagrammes où elles restent représentables. Le lemme 5.1 identifie les fibres correspondantes lors d’une restriction, de façon compatible avec les restrictions successives. Le théorème 6.3 assemble les bijections dans $W$. Le lemme 7.1 passe alors aux surjections quelconques. Son équation (7.1) contient une opération finie réutilisable. Dans une famille ordonnée d’images qui recouvrent la cible, on attribue chaque élément à **la première image qui le contient**. Les morceaux ainsi formés sont disjoints et couvrent la cible. [M1, p. 26–28, lemmes 4.2, 4.3 et 5.1, p. 33–34, théorème 6.3, p. 34–35, lemme 7.1]

## Ce qui a débloqué

- **Familles** — construction, local-global
- **Sphère de départ** — logique et preuve
- **Transformation** — Classer les images d’un ensemble d’étiquettes, puis passer de cette classification aux surjections entre ensembles de rang arbitraire.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Recoller les bijections sur les fibres compatibles des sous-diagrammes. — ancrage : « Le théorème 6.3 assemble les bijections dans $W$. »
- **Hypothèse qui rend l’outil applicable** — La classification doit couvrir toutes les images surjectives non bien ordonnables de l’ensemble d’étiquettes. — ancrage : « Pour obtenir PP, l’auteur montre que toute image surjective non bien ordonnable de $A$ est en bijection avec $A$. »
- **Forme d’obstacle levé** — Associer des objets distincts aux lots tout en faisant échouer le choix d’un membre dans chacun de certains lots. — ancrage : « La famille de toutes ses parties non vides prises dans $W$ y est dépourvue de fonction de choix. »
- **Ce que l’outil ne donne pas** — Une injection en sens inverse d’une surjection peut envoyer un indice hors de sa fibre.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Transfert aux cercles de lampes

**Faits du laboratoire.** Le cycle 35 compte des mots circulaires en excluant ceux qui violent au moins une clause supplémentaire. Sur huit clauses disjointes, sa méthode de repli conserve 256 fixations. Pour le témoin périodique de 48 lampes, le cycle 37 trouve 5 123 696 419 modèles en conservant les deux bits nécessaires au raccord entre blocs de six lampes. [Rapport du cycle 35](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0035.md) · [Preuve du cycle 37, §1 et §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Inférence et test.** On ordonne les clauses et on appelle $E_i$ l’ensemble des mots du cercle qui violent la clause $i$. La règle de la page 35 attribue à cette clause exactement les mots de $E_i\setminus\bigcup_{k<i}E_k$. Sur douze lampes, prenons les deux clauses positives aux positions $(1,3,5)$ et $(7,9,11)$. L’énumération des 4 096 mots donne 324 mots dont aucun triplet circulaire n’est constant. Parmi eux, 27 violent la première clause, 26 satisfont la première et violent la seconde. Il reste $324-27-26=271$ modèles.

Sur les huit blocs du témoin à 48 lampes, j’ai refait ce calcul avec quatre états de bord. Pour compter la première violation au bloc $i$, on exige la satisfaction dans les blocs précédents, on fixe les trois ports à zéro dans ce bloc et on laisse les suivants libres, toujours sous les contraintes du cercle. La somme des huit comptes vaut 5 626 260 705. La différence avec les 10 749 957 124 mots du cercle donne **5 123 696 419**, le total publié par les agents. Cette vérification réutilise leur représentation à quatre états. Pour un câblage quelconque, calculer un seul morceau peut déjà demander de traiter simultanément toutes les clauses précédentes.

**Limite pour la recherche d’un témoin.** Sur six lampes avec la clause positive aux ports 1, 3 et 5, j’ai énuméré les 64 mots. Les ports `111` ont un seul prolongement, `101010`, et chacun des six autres réglages acceptés en a trois. Partant d’une sélection d’un prolongement par réglage, on peut échanger les images de `111` et `001` en gardant l’injectivité. Les ports du mot donné à `001` valent alors `111`. Le certificat du cycle 37 exige précisément l’incidence qui manque ici, puisque chaque clause doit recevoir un bloc contenant un de ses littéraux. Cette garantie vient de son couplage de Hall. [Démonstration du couplage et exemple à six lampes](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Verdict.** Le découpage par première occurrence fournit un contrôle exact du comptage des cycles 35 et 37 sur leur témoin périodique. Le coût sur les câblages disjoints arbitraires et la question P contre NP restent ouverts.

**Contrôles de lecture.** J’ai confronté le texte paginé aux pages PDF 3, 28, 34 et 35, rendues à 200 ppp. La contre-lecture a porté sur le sens de l’injection, l’hypothèse de transitivité et la disjonction des morceaux de la cible. Les calculs finis ci-dessus ont été exécutés pour cette fiche. L’index de formalisation fourni répertorie M1 comme article sans artefact Lean associé à son entrée. La construction par forcing n’a été ni reproduite localement ni soumise ici à un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et ses renvois dans le texte, à la révision citée dans la fiche. Les numéros entre crochets sont ceux des manuscrits. [M1, p. 43–44](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Partition-Principle-does-not-imply-Choice-September-24-2026/partition-principle-without-choice.pdf#page=43)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Andreas Blass, *Injectivity, projectivity, and the axiom of choice* | 1979 | M1 [2] · La présentation surjective par un ensemble fixe de paramètres ramène les rangs arbitraires à un problème local (p. 4, puis lemme 7.1). | à verser |
| Andreas Blass, Dhruv Kulshreshtha, *[Cardinal well-foundedness and choice](<https://arxiv.org/abs/2310.09643>)* | 2026 | M1 [3] · Les implications entre comparaisons de cardinaux donnent les conséquences supplémentaires de la cohérence relative (p. 36). | à verser |
| Nachum Dershowitz, David A. Plaisted, *[Rewriting](<https://www.cs.tau.ac.il/~nachum/papers/hand-final.pdf>)* | 2001 | M1 [5] · Le lemme 5.13 donne le passage de la confluence locale et de la terminaison à l’unicité des formes irréductibles (p. 8). | à verser |
| Peter Holy, Jonathan Schilhan, *[The ordering principle and higher dependent choice](<https://arxiv.org/abs/2510.14821>)* | 2025 | M1 [9] · Le produit de deux forçages et les restrictions à des supports communs sont adaptés aux diagrammes (§§ 3.2–3.3). | à verser |
| Thomas Jech, *Set Theory* | 2003 | M1 [10] · La relation de forçage symétrique sert à vérifier les schémas d’axiomes dans le modèle (§ 8.3). | à verser |
| Asaf Karagila, *Approaching a Bristol model* | 2026 | M1 [11] · Le théorème du modèle symétrique s’applique au filtre normal de sous-groupes construit (p. 19 et 40). | à verser |
| Asaf Karagila, *[Lecture notes: Forcing & symmetric extensions](<https://karagila.org/files/Forcing-2023.pdf>)* | 2026 | M1 [12] · La proposition 10.26 explique la précaution prise avec les témoins locaux en l’absence de principe du maximum (p. 41). | à verser |
| M. H. A. Newman, *[On theories with a combinatorial definition of “equivalence”](<https://doi.org/10.2307/1968867>)* | 1942 | M1 [13] · Les réductions terminantes et localement confluentes donnent des formes irréductibles uniques (p. 8). | à verser |
| David Pincus, *Adding dependent choice* | 1977 | M1 [14] · Antécédent indirect des tours héréditairement presque disjointes, repris par Holy et Schilhan (p. 4). | à verser |
| Calliope Ryan-Smith, *Local reflections of choice* | 2025 | M1 [15] · La preuve du lemme 7.1 adapte le découpage ordinal et l’assemblage d’injections des propositions 3.17 et 3.20 (p. 34). | à verser |
| Toshimichi Usuba, *[Geology of symmetric grounds](<https://arxiv.org/abs/1912.10246>)* | 2021 | M1 [16] · Donne la formulation injective des petites violations du choix, distinguée de la formulation surjective utilisée au lemme 7.1 (p. 4). | à verser |
| P. D. Welch, *[Axiomatic set theory](<https://people.maths.bris.ac.uk/~mapdw/current-axiomatic-set-theory.pdf>)* | 2020 | M1 [17] · Le passage à l’univers constructible fournit les instances d’axiomes requises pour la cohérence relative (p. 39). | à verser |
| Kameryn J. Williams, *[Math655 lecture notes: Part 2.1, an introduction to forcing](<https://juliakw.net/teaching/2019/math655/part2.1.pdf>)* | 2019 | M1 [18] · Le quotient de forçage sur un modèle éventuellement mal fondé sert de modèle à la construction symétrique (§ 8.4). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-244/README.md`](../../../fiches/openai-math-244/README.md)
