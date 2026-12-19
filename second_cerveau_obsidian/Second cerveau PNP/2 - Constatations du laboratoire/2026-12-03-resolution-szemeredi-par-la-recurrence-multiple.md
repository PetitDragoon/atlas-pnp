---
aliases:
  - "Résolution · Comment prouver qu’un ensemble dense d’entiers contient de longues progressions en le changeant en système dynamique ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-szemeredi-par-la-recurrence-multiple.md"
---

# Résolution · Comment prouver qu’un ensemble dense d’entiers contient de longues progressions en le changeant en système dynamique ?

Statut — Résultat publié (Furstenberg, *Journal d’Analyse Mathématique* 31, 1977). Article original non lu (accès payant) ; mécanisme lu dans l’exposé de Tao (arXiv math/0604456, §§ 4–5) et dans le *Princeton Companion* (p. 570), par un agent Claude le 3 décembre 2026.  
Relevé — 2026-12-03  
Mots-clés — théorème de Szemerédi, Furstenberg, principe de correspondance, récurrence multiple, théorie ergodique, système qui préserve une mesure, décalage sur {0,1}^ℤ, limite faible de mesures, structure contre mélange, extension compacte, mélange faible, Furstenberg–Katznelson, Szemerédi multidimensionnel, compacité et limite, décomposition, densité positive, configuration inévitable, absence de borne quantitative  
Concepts — transfert, modele, uniforme

## Questions et réponses

**Comment montrer que toute partie assez dense des entiers contient des suites de longueur donnée à écarts égaux, quand l’argument fini se perd dans les cas particuliers ?** On remplace l’ensemble par un objet limite : un système dynamique où un point bouge selon une transformation qui préserve une probabilité. L’ensemble devient un événement de probabilité positive, et une progression devient un retour simultané de cet événement à plusieurs instants régulièrement espacés. Il suffit alors de prouver que ces retours simultanés ont une fréquence moyenne positive, ce qui se fait par une induction sur la structure du système.

**Que démontre Furstenberg avec la récurrence multiple ?** Pour tout système (X, μ, T) qui préserve la mesure, tout ensemble E de mesure positive et tout k ≥ 1, la moyenne de μ(E ∩ T^r E ∩ … ∩ T^{(k−1)r}E) sur 1 ≤ r ≤ N a une limite inférieure positive (Tao, théorème 4.5). Le principe de correspondance en déduit le théorème de Szemerédi : un ensemble d’entiers de densité supérieure positive contient des progressions de toute longueur finie.

**Qu’est-ce que cette méthode ne donne pas ?** Une borne explicite. Le passage à la limite efface toute dépendance quantitative entre la densité, la longueur et la taille de l’intervalle. Gowers résume que ni cette preuve ni celle de Szemerédi ne donnaient plus qu’une information « extrêmement faible » sur cette dépendance.

## En mots simples

On colorie une proportion fixe des entiers et l’on veut toujours trouver une suite de points coloriés à intervalles réguliers. La preuve d’origine raisonne directement sur les ensembles finis et devient très technique. La nouvelle preuve fabrique, à partir de l’ensemble, un monde limite où l’on se déplace pas à pas en conservant les proportions. Dans ce monde, trouver une suite régulière revient à revenir plusieurs fois de suite dans une même région. On montre que ces retours multiples arrivent souvent en découpant le monde en une partie prévisible, où les retours se calculent, et une partie qui se mélange, où ils sont presque indépendants et donc fréquents.

## Ce qui a débloqué

- **Familles** — compacité et limite, décomposition
- **Sphère de départ** — combinatoire et graphes (combinatoire additive, voisine de la théorie des nombres)
- **Transformation** — remplacer l’ensemble A d’entiers par la mesure invariante limite des translatés de son indicatrice dans {0,1}^ℤ, puis l’absence de progression par l’annulation de μ(E ∩ T^r E ∩ … ∩ T^{(k−1)r}E) pour tout r ≠ 0
- **Sphère d’accueil** — équations et dynamique (systèmes dynamiques, théorie ergodique), analyse (théorie de la mesure)
- **Outil** — théorème de récurrence multiple de Furstenberg, démontré par un théorème de structure : le système s’obtient par étages d’extensions où la récurrence se transmet, la partie mélangeante ne comptant pas dans les moyennes
- **Hypothèse qui rend l’outil applicable** — l’énoncé est invariant par translation et ne porte que sur des configurations finies, de sorte qu’une limite faible de mesures sur les translatés conserve la densité et l’absence de configuration
- **Forme d’obstacle levé** — il fallait trouver une configuration fixe dans tout ensemble assez dense, alors qu’on ne savait raisonner que sur des ensembles finis dont la structure s’emboîte sans borne uniforme
- **Ce que l’outil ne donne pas** — aucune borne explicite sur la taille d’intervalle nécessaire, la limite faible ne conservant aucune vitesse ; aucune information propre aux ensembles de densité nulle, comme les nombres premiers, sans argument de transfert supplémentaire
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Comment la preuve marche

D’après Tao, arXiv math/0604456, §§ 4 et 5 `[lu]`, et le *Princeton Companion*, V.9, p. 690–691 `[lu]` pour le cas d’un seul retour :

1. Énoncé ergodique (Tao, théorème 4.5). Pour k = 2, c’est la récurrence de Poincaré (remarque 4.6). Le *Companion* montre comment le théorème ergodique de von Neumann en donne une forme moyenne, due à Khinchin : la moyenne de μ(A ∩ T^{−n}A) est au moins μ(A)² (p. 690–691).
2. Principe de correspondance (Tao, § 4). On suppose que A a une densité supérieure positive et aucune progression de longueur k. On regarde les translatés aléatoires de l’indicatrice de A comme des points de {0,1}^ℤ. Une limite faible de leurs lois donne une mesure invariante par décalage, pour laquelle l’ensemble E = {x : x₀ = 1} a une mesure positive. Pourtant, ses retours simultanés aux instants 0, r, …, (k−1)r ont tous une mesure nulle. La récurrence multiple est donc contredite.
3. Forme finie équivalente (Tao, théorème 4.8). Une fonction de moyenne au moins δ sur ℤ/Nℤ porte au moins c(k, δ)N² progressions, avec c indépendant de N. Tao attribue l’équivalence à un moyennage dû à Varnavides. La constante c(k, δ) n’est pas explicitée.
4. Structure contre mélange (Tao, § 5). Une fonction se coupe en une partie mesurable par rapport à un facteur caractéristique et une partie mélangeante, négligeable pour les moyennes de longueur k. La récurrence se prouve d’abord sur la partie structurée, par induction sur l’ordre. Tao traite k = 2 (théorème de von Neumann) et k = 3 (facteur de Kronecker et fonctions presque périodiques), puis esquisse l’ordre 2.
5. Dans le texte de 1977, le théorème de structure général est la chaîne d’extensions compactes terminée par une extension faiblement mélangeante, dite de Furstenberg–Zimmer `[de mémoire]`. La fiche [[3 - Veille OpenAI Math/openai-math-154|Famille 154]] en cite un correctif de 2026 pour le cas non dénombrable.

## Travaux antérieurs employés

Liste établie d’après l’exposé de Tao et la mémoire du rédacteur, à vérifier sur la bibliographie de Furstenberg 1977, non lue.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| E. Szemerédi, *On sets of integers containing no k elements in arithmetic progression* | 1975 | Énoncé à reprouver ; Furstenberg en donne une preuve indépendante. | à verser |
| H. Poincaré, récurrence | 1890 | Cas k = 2 de la récurrence multiple (Tao, remarque 4.6). | non versé : cas trivial de l’énoncé |
| J. von Neumann, théorème ergodique en moyenne | 1932 | Base de la décomposition pour k = 2 et k = 3 (Tao, § 5 ; *Companion* V.9). | à verser |
| H. Furstenberg, *Disjointness in ergodic theory* | 1967 | Langage des couplages et des facteurs repris dans la théorie de structure `[de mémoire]`. | cité par la [[3 - Veille OpenAI Math/openai-math-145\|Famille 145]] |
| P. Varnavides, moyennage | 1959 | Équivalence entre la forme infinie et la forme finie avec c(k, δ) (Tao, § 4). | à verser |

## Ce qui avait échoué avant

- Il n’y a pas d’échec au sens strict : Szemerédi avait déjà prouvé le théorème en 1975 par une voie combinatoire (*Companion*, p. 570). La nouvelle preuve ne résout pas une question ouverte. Elle remplace un outil.
- L’arrêt portait sur les extensions. La preuve combinatoire ne s’était pas étendue aux configurations de plusieurs dimensions. La version ergodique de Furstenberg et Katznelson (1978) l’a fait la première, et les preuves combinatoires de ce cas, par la régularité des hypergraphes, sont venues ensuite, de Gowers et de Nagle, Rödl, Schacht et Skokan (Wikipédia, page *Szemerédi’s theorem* `[lu]` ; dates 2006–2007 `[de mémoire]`). C’était une tentative arrêtée, pas une impossibilité démontrée.
- Le cas k = 3 (Roth, 1953) se traitait par l’analyse de Fourier ; cet outil ne contrôle pas les progressions de longueur quatre (voir la [[2 - Constatations du laboratoire/2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers|fiche sur les normes de Gowers]]).

## Ce qui se transporte et ce qui ne se transporte pas

- **Se transporte.** Le principe de correspondance s’applique à tout énoncé de densité invariant par une action de groupe sur des configurations finies. Il a donné le Szemerédi multidimensionnel (Furstenberg et Katznelson, 1978), le Szemerédi polynomial (Bergelson et Leibman, 1996) et le Hales–Jewett dense (Furstenberg et Katznelson, 1991) `[de mémoire]` pour l’attribution du contenu ; les notices sont vérifiées.
- **Se transporte.** La dichotomie structure contre mélange est réutilisée ailleurs. Elle se retrouve dans le Szemerédi relatif de Green et Tao pour les nombres premiers `[de mémoire]`. Elle se retrouve aussi dans les familles 145 et 154 du carnet, sur le mélange multiple et les moyennes à plusieurs vitesses.
- **Ne se transporte pas.** Toute information quantitative. Le résumé de l’exposé de Gowers à l’ICM 1998 le dit pour les deux premières preuves (recension zbMATH 0999.11012 `[résumé seulement]`).
- **Ne se transporte pas.** Un énoncé sans invariance. Sans action qui préserve une mesure, il n’existe pas de système limite. `[Inférence]` Ce point délimite l’usage pour des objets finis qui n’ont pas de translation naturelle.
- `[Inférence]` La transformation échange un « pour toute taille N, une borne uniforme » contre « un objet idéal, une propriété qualitative ». Elle sert donc quand le blocage tient à l’absence de borne uniforme sur des cas finis emboîtés. Elle échoue quand le livrable est la borne elle-même.

## Sources

- T. Tao, « The ergodic and combinatorial approaches to Szemerédi’s theorem », [arXiv math/0604456](https://arxiv.org/abs/math/0604456), 20 avril 2006, §§ 1, 4 (théorèmes 4.5, 4.7, 4.8, remarque 4.6) et 5 `[lu]` (rendu HTML ar5iv, lu par extraction d’un agent ; la seconde moitié n’a pas été lue).
- T. Gowers, J. Barrow-Green, I. Leader (dir.), *The Princeton Companion to Mathematics*, 2008 : IV.19 (N. Alon et M. Krivelevich), p. 570, et V.9, p. 690–691 `[lu]` (fichier de la bibliothèque, texte extrait).
- H. Furstenberg, « Ergodic behavior of diagonal measures and a theorem of Szemerédi on arithmetic progressions », *J. Analyse Math.* 31 (1977), 204–256, [doi:10.1007/BF02813304](https://doi.org/10.1007/BF02813304) `[de mémoire]` (notice Crossref vérifiée, texte payant non lu).
- H. Furstenberg, Y. Katznelson, D. Ornstein, « The ergodic theoretical proof of Szemerédi’s theorem », *Bull. AMS* 7 (1982), 527–552 `[résumé seulement]` (recension zbMATH 0556.28016 : preuve simplifiée et autonome).
- H. Furstenberg et Y. Katznelson, *J. Analyse Math.* 34 (1978), 275–291 et 57 (1991), 64–119 ; V. Bergelson et A. Leibman, *J. AMS* 9 (1996), 725–753 `[de mémoire]` (notices Crossref vérifiées).
- W. T. Gowers, « Fourier analysis and Szemerédi’s theorem », *Doc. Math.* Extra Vol. ICM 1998 I `[résumé seulement]` (résumé repris par zbMATH 0999.11012).
- Wikipédia (anglais), *Szemerédi’s theorem*, consultée le 3 décembre 2026 `[lu]` (source secondaire, pour la chronologie des extensions).
- Catalogue de méthode du carnet, [cas 4](../../../laboratoire/02_LITERATURE/schema-transportable/jets/00-catalogue-preuves-transportables.md#4-furstenberg-1977-contre-szemer%C3%A9di-1975) `[lu]`.

## Ce que le carnet savait déjà

- `memoire.py mots "Furstenberg"` : treize familles de veille, dont la [[3 - Veille OpenAI Math/openai-math-145|Famille 145]] (mélange multiple de Rokhlin) et la [[3 - Veille OpenAI Math/openai-math-154|Famille 154]] (moyennes ergodiques multiples), lues. Aucune fiche de résolution.
- `memoire.py mots "Szemerédi"` et `"récurrence multiple"` : la [[3 - Veille OpenAI Math/openai-math-159|Famille 159]], lue (bornes quasi polynomiales annoncées en 2026 par incrément de densité), et la bibliothèque transversale, qui cite Green–Tao. Le reste ne porte pas sur ce sujet.
- `mots_sens.py "Comment montrer qu'un ensemble dense d'entiers contient de longues progressions arithmétiques en passant par un système dynamique ?"` : la Famille 159 en tête, puis le *cap set*, la méthode polynomiale et Kakeya. Aucune fiche sur le principe de correspondance.
- `memoire/bibliographie.csv` contenait déjà Furstenberg 1977, 1978 et Furstenberg–Katznelson–Ornstein 1982, cités dans les familles 018 et 154 sans être lus.
- Bilan : le carnet connaissait les conséquences ergodiques récentes et le cas 4 du catalogue, présenté d’après des résumés. Il n’avait aucune fiche sur la transformation elle-même, ni sur sa limite quantitative.

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers|Résolution · Comment obtenir une borne explicite pour les progressions de longueur quatre et plus quand les fréquences de Fourier ne les voient pas ?]] (compare la preuve qualitative de Szemerédi par passage à la limite à la preuve quantitative par les normes U^k de)
- éclaire : [[3 - Veille OpenAI Math/openai-math-154|Famille 154 · Ce que les paires laissent invisible dans une moyenne multiple]] (éclaire l'origine des moyennes ergodiques multiples dont la convergence ponctuelle est étudiée dans)
- éclaire : [[3 - Veille OpenAI Math/openai-math-145|Famille 145 · Le mélange multiple de Rokhlin et la parité de trois fils]] (éclaire par la dichotomie structure contre mélange le mélange multiple de Rokhlin étudié dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-szemeredi-par-la-recurrence-multiple.md`](../../../fiches/2026-12-03-resolution-szemeredi-par-la-recurrence-multiple.md)
