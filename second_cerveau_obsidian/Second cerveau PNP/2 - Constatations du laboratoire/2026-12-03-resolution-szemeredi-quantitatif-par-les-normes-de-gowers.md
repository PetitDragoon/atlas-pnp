---
aliases:
  - "Résolution · Comment obtenir une borne explicite pour les progressions de longueur quatre et plus quand les fréquences de Fourier ne les voient pas ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers.md"
---

# Résolution · Comment obtenir une borne explicite pour les progressions de longueur quatre et plus quand les fréquences de Fourier ne les voient pas ?

Statut — Résultat publié (Gowers, *GAFA* 8, 1998, pour k = 4 ; *GAFA* 11, 2001, pour tout k). Articles originaux non lus (accès payant). Mécanisme lu dans les recensions zbMATH 0907.11005 (Heath-Brown) et 1028.11005 (Porubský), dans les notes de Green (arXiv math/0604089) et dans l’introduction de Green et Tao 2017, par un agent Claude le 3 décembre 2026.  
Relevé — 2026-12-03  
Mots-clés — théorème de Szemerédi, Roth, Gowers, normes de Gowers, norme U³, uniformité quadratique, analyse de Fourier d’ordre supérieur, phase quadratique, incrément de densité, théorème inverse, Freiman, Ruzsa, Balog–Szemerédi, von Neumann généralisé, sous-progression, borne en log log, spectral, combinatoire, mesure du hasard, écart au hasard invisible aux fréquences  
Concepts — transfert, borne, barriere

## Questions et réponses

**Comment compter les suites de quatre points à écarts égaux dans un ensemble dense quand toutes ses fréquences sont petites et que l’ensemble n’a pourtant pas le bon nombre de suites ?** On remplace la mesure du hasard par les fréquences, qui ne voit que les écarts linéaires, par une mesure plus fine qui moyenne la fonction sur des cubes de différences. Si cette mesure est petite, le nombre de suites est proche de celui d’un ensemble aléatoire. Si elle est grande, l’ensemble corrèle avec une phase quadratique sur une longue sous-progression, et l’on en tire une sous-progression où il est plus dense. On recommence jusqu’à une densité impossible.

**Que démontre Gowers avec les normes U^{k−1} ?** Tout sous-ensemble de {0, …, N} de taille au moins N(log log N)^{−c_k}, avec c_k = 2^{−2^{k+9}}, contient une progression de longueur k (recension zbMATH 1028.11005 ; introduction de Green et Tao 2017). En 1998, le cas k = 4 donnait N(log log log N)^{−c}. C’était la première borne explicite pour k ≥ 4.

**Quelle hypothèse ne peut-on pas retirer ?** Le théorème inverse n’est que local : il donne une corrélation avec une phase polynomiale sur une sous-progression, pas une description globale. Il passe par le théorème de Freiman, dont les pertes rendent les bornes trop faibles pour les progressions de nombres premiers (Heath-Brown). La forme globale exige les nilsuites de Green, Tao et Ziegler (2012).

## En mots simples

On veut trouver, dans une proportion fixe des entiers jusqu’à N, quatre points à intervalles réguliers, avec une estimation de N en fonction de la proportion. Pour trois points, on mesurait l’écart au hasard par les fréquences : si toutes sont petites, le compte est bon ; sinon une fréquence forte révèle une région plus dense. Pour quatre points, cette mesure ne suffit plus : certains ensembles construits avec des carrés ont des fréquences toutes petites et un mauvais compte. La solution change d’instrument : elle compare la fonction à elle-même sur des petits cubes de décalages. Elle garde le squelette de l’argument à trois points, mais avec cet instrument plus fin et un moyen de retrouver une structure quand il signale un écart.

## Ce qui a débloqué

- **Familles** — spectral, combinatoire
- **Sphère de départ** — combinatoire et graphes (combinatoire additive, progressions arithmétiques)
- **Transformation** — remplacer la mesure de l’écart au hasard par les coefficients de Fourier, qui détecte les phases linéaires, par les normes U^{k−1}, moyennes de la fonction sur des parallélépipèdes de dimension k − 1 qui détectent les phases polynomiales de degré k − 2
- **Sphère d’accueil** — analyse (analyse de Fourier d’ordre supérieur, sommes d’exponentielles), combinatoire et graphes (théorie de Freiman des ensembles à petite somme)
- **Outil** — théorème de von Neumann généralisé (une petite norme U^{k−1} donne le bon nombre de progressions de longueur k) et théorème inverse local (une grande norme U^{k−1} donne une corrélation avec une phase polynomiale sur une longue sous-progression), obtenu par une version quantitative du théorème de Freiman
- **Hypothèse qui rend l’outil applicable** — la configuration cherchée est un système d’équations linéaires de « complexité » k − 2, contrôlé par la norme U^{k−1} ; l’ambiant est un intervalle d’entiers, où une phase polynomiale est presque constante sur des sous-progressions assez courtes
- **Forme d’obstacle levé** — il fallait détecter et exploiter un écart au hasard que les fréquences ne voient pas, alors qu’on savait seulement relier le compte des configurations aux fréquences linéaires
- **Ce que l’outil ne donne pas** — des bornes de forme N^{1−ε}, interdites dans les entiers par la construction de Behrend ; un théorème inverse global ; des bornes assez fortes pour les nombres premiers
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Comment la preuve marche

1. Squelette de Roth (1953), par incrément de densité. Le nombre de progressions de longueur trois s’écrit avec les coefficients de Fourier. Une borne de Cauchy–Schwarz et de Parseval montre qu’un écart à ce nombre force un grand coefficient non trivial (Green, propositions 1.8 et 1.9, où l’opérateur Λ₃ qui compte ces progressions est contrôlé par la norme U²) `[lu]`. Un grand coefficient donne une sous-progression plus dense, et l’on itère `[de mémoire]` pour ce dernier pas.
2. Arrêt pour k = 4 (Green, lemme 1.12) `[lu]`. Sur 𝔽₅ⁿ, la fonction f(x) = ω^{xᵀx} a une norme U³ égale à 1 alors que tous ses coefficients de Fourier sont au plus N^{−1/2}. Heath-Brown le dit pour les entiers : « the usual notion of uniform distribution is not sufficient » (recension 0907.11005).
3. Uniformité quadratique (Gowers 1998, d’après Heath-Brown) `[résumé seulement]`. On pose a_n = 1_A(n) − η. A est quadratiquement uniforme si Σ a_n a_{n+k} e(nθ) est petit, uniformément en θ, pour presque tout décalage k. Un ensemble quadratiquement uniforme contient le bon nombre de progressions de longueur quatre. Le compte est contrôlé par la norme U³, définie par une moyenne sur des parallélépipèdes de dimension trois (Green, définition 1.10 et proposition 1.11) `[lu]`.
4. Théorème inverse local (Gowers 1998) `[résumé seulement]`. Si A n’est pas uniforme, beaucoup de k ont une corrélation forte en une fréquence γ(k)/N. Le graphe {(k, γ(k))} a alors un ensemble de différences à peine plus grand que lui. La version quantitative du théorème de Freiman due à Ruzsa y trouve une longue progression. On en déduit une corrélation de A avec une phase e(αn² + βn) sur une longue progression P.
5. Incrément et itération. Une sous-progression Q de P porte une densité nettement plus grande. On recommence jusqu’à dépasser 1, ce qui donne η ≪ (log log log N)^{−c} pour k = 4 (Heath-Brown) `[résumé seulement]`.
6. Cas général (Gowers 2001) `[résumé seulement]`. La même architecture vaut avec les normes U^{k−1} et des phases polynomiales de degré k − 2. Elle donne c_k = 2^{−2^{k+9}} et, en corollaire, une borne en tour de hauteur k pour le nombre de van der Waerden à deux couleurs, pour k ≥ 9 (recension 1028.11005). Le relais combinatoire du théorème inverse emploie aussi le lemme de Balog et Szemerédi, dans une forme quantitative propre à Gowers `[de mémoire]`.

## Travaux antérieurs employés

Liste établie d’après les recensions zbMATH des deux articles et la mémoire du rédacteur, à vérifier sur les bibliographies de Gowers 1998 et 2001.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| K. F. Roth, *On certain sets of integers* | 1953 | Squelette par incrément de densité, repris tel quel (Heath-Brown). | à verser |
| E. Szemerédi, progressions de longueur quatre puis de longueur k | 1969, 1975 | Énoncés à reprouver avec une borne explicite (Heath-Brown, Porubský). | à verser |
| G. A. Freiman, *Foundations of a structural theory of set addition* | 1973 | Structure d’un ensemble à petit ensemble de différences, cœur du théorème inverse (Heath-Brown). | à verser |
| I. Z. Ruzsa, *Generalized arithmetical progressions and sumsets* | 1994 | Version quantitative de Freiman appliquée au graphe des fréquences (Heath-Brown). | à verser |
| A. Balog et E. Szemerédi, *A statistical theorem of set addition* | 1994 | Passage d’une information statistique à une petite somme exacte `[de mémoire]` ; Gowers en donne une forme quantitative. | cité par la [[3 - Veille OpenAI Math/openai-math-162\|Famille 162]] |
| B. L. van der Waerden, progressions monochromes | 1927 | Énoncé coloré dont Gowers améliore les bornes en corollaire (Porubský). | non versé : énoncé seulement |

## Ce qui avait échoué avant

- Szemerédi (1969, 1975) et Furstenberg (1977) prouvaient le théorème sans borne utile. Leur dépendance en la densité était « extremely weak » (résumé de Gowers, ICM 1998). C’était un manque d’outil, pas une impossibilité.
- Roth avait donné en 1972 une seconde preuve pour k = 4, par une approche voisine de celle de k = 3 (Wikipédia `[lu]`). Elle ne s’étendait pas au-delà de quatre `[de mémoire]`.
- L’analyse de Fourier linéaire est démontrée insuffisante pour k = 4 : l’exemple des phases quadratiques (point 2) a des fréquences toutes petites et un compte faux. C’est une impossibilité démontrée pour cet outil, pas pour l’énoncé.
- La [[2 - Constatations du laboratoire/2026-11-29-resolution-cap-set-par-le-rang|fiche cap set]] rapporte une autre limite de Fourier : pour trois termes dans 𝔽₃ⁿ, Meshulam ne gagne qu’un facteur n.

## Ce qui se transporte et ce qui ne se transporte pas

- **Se transporte : le squelette.** Le squelette de Roth survit, seul l’instrument change (critère 3 du catalogue, confirmé par Heath-Brown : l’argument commence comme celui de Roth).
- **Se transporte : les normes U^k.** Elles sont passées aux nombres premiers, via Green–Tao et le théorème inverse de Green–Tao–Ziegler `[de mémoire]` pour le rôle. Elles sont passées aux modèles sur corps finis, avec un théorème inverse global pour U³ sur 𝔽₅ⁿ (Green, proposition 2.2) `[lu]`. Le carnet emploie déjà la norme U³ sur le corps à deux éléments dans le jet « somme signée » `[lu]`.
- **Ne se transporte pas : la quantité.** Les étapes de Freiman coûtent des exponentielles empilées. Heath-Brown note qu’elles rendent l’argument trop faible pour quatre nombres premiers en progression. Les progrès suivants ont tous remplacé cette étape : Green et Tao 2017 pour k = 4, en N(log N)^{−c} ; Leng, Sah et Sawhney 2024 pour k ≥ 5 ; Kelley et Meka 2023 pour k = 3, d’après Wikipédia `[lu]` (source secondaire).
- **Contre-modèle.** Behrend (1946) construit dans {1, …, N} des ensembles sans progression de trois termes, de taille N^{1−o(1)}. Aucune version de la méthode ne peut donc donner une économie en puissance de N dans les entiers.
- `[Inférence]` La norme U^k d’une table de vérité se calcule en temps polynomial en la taille de la table. Un argument de la forme « petite norme U^k entraîne la difficulté » serait donc constructif au sens de Razborov et Rudich. Aucune source lue ne se prononce sur ce point ; le champ des barrières reste « sans objet », car le résultat n’est pas une borne inférieure.

## Sources

- D. R. Heath-Brown, recension zbMATH [0907.11005](https://zbmath.org/?q=an:0907.11005) de Gowers 1998, *GAFA* 8, 529–551 `[lu]` (recension ; article `[résumé seulement]`).
- Š. Porubský, recension zbMATH [1028.11005](https://zbmath.org/?q=an:1028.11005) de Gowers 2001, *GAFA* 11, 465–588 `[lu]` (recension ; article `[résumé seulement]`).
- W. T. Gowers, « Fourier analysis and Szemerédi’s theorem », *Doc. Math.* Extra Vol. ICM 1998 I `[résumé seulement]` (résumé dans zbMATH 0999.11012).
- B. Green, « Montreal lecture notes on quadratic Fourier analysis », [arXiv math/0604089](https://arxiv.org/abs/math/0604089), 2006, propositions 1.8, 1.9, 1.11, 2.2, définition 1.10, lemme 1.12 `[lu]` (rendu HTML ar5iv, lu par extraction d’un agent ; fin du texte non lue).
- B. Green et T. Tao, « New bounds for Szemerédi’s theorem, III: a polylogarithmic bound for r₄(N) », *Mathematika* 63 (2017), 944–1040, [arXiv 1705.01703](https://arxiv.org/abs/1705.01703), introduction et théorème 1.1 `[lu]` (rendu HTML ar5iv).
- K. F. Roth 1953 ; E. Szemerédi 1969, 1975 ; G. A. Freiman 1973 ; I. Z. Ruzsa 1994 `[résumé seulement]`, par les recensions ci-dessus.
- F. A. Behrend 1946 ; A. Balog et E. Szemerédi 1994 ; B. Green, T. Tao et T. Ziegler 2012 `[de mémoire]` pour leur rôle.
- Wikipédia (anglais), *Szemerédi’s theorem*, consultée le 3 décembre 2026 `[lu]` (source secondaire, bornes récentes).
- Catalogue de méthode du carnet, [cas 9](../../../laboratoire/02_LITERATURE/schema-transportable/jets/00-catalogue-preuves-transportables.md#9-gowers-1998-2001-contre-roth-et-szemer%C3%A9di) `[lu]` ; jet [somme signée](../../../laboratoire/02_LITERATURE/schema-transportable/jets/03-somme-signee.md) `[lu]`.

## Ce que le carnet savait déjà

- `memoire.py mots "Gowers"` : les familles 086, 159, 161, 164 et 154, et la bibliothèque transversale. `mots "normes de Gowers"` : la seule [[3 - Veille OpenAI Math/openai-math-086|Famille 086]] (cube de Gowers dans la transformée de Hilbert trilinéaire).
- `mots_sens.py "Comment compter les progressions de longueur quatre quand les coefficients de Fourier ne suffisent pas ?"` : la [[3 - Veille OpenAI Math/openai-math-159|Famille 159]] en tête, lue en entier, puis les familles 130 et 161, la fiche 05 (circuits) et le *cap set*.
- Lue en entier, la Famille 159 rapporte un manuscrit d’OpenAI du 23 septembre 2026 : r_k(N) ≤ C_k N exp(−c_k (log N)^{ε_k}). Il prolonge Leng, Sah et Sawhney par un incrément de densité sur des régions polynomiales. C’est un résultat annoncé, non audité dans le carnet. Si la preuve tient, la borne de Gowers est largement dépassée : pour les résultats de 2026, le carnet fait foi.
- La [[3 - Veille OpenAI Math/openai-math-161|Famille 161]] emploie le lemme 3.3 de Gowers et Wolf ; le jet « somme signée » emploie le théorème inverse U³ sur GF(2)ⁿ.
- Bilan : le carnet employait les normes de Gowers comme outils dans la veille. Il n’avait aucune fiche sur la transformation qui les a fait naître, ni sur la raison de l’échec de Fourier pour k = 4.

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-11-29-resolution-cap-set-par-le-rang|Résolution · Un ensemble sans progression arithmétique de trois termes est-il exponentiellement plus petit que l’espace 𝔽₃ⁿ ?]] (compare deux limites de l'analyse de Fourier, contournées l'une par les normes U³ dans les entiers, l'autre par le rang dans 𝔽₃ⁿ, à)
- éclaire : [[3 - Veille OpenAI Math/openai-math-086|Famille 086 · Une borne pour la transformée de Hilbert trilinéaire]] (éclaire l'origine du cube de Gowers employé pour la transformée de Hilbert trilinéaire dans)
- éclaire : [[3 - Veille OpenAI Math/openai-math-161|Famille 161 · Quand deux densités ne suffisent pas à reconnaître le hasard]] (éclaire l'origine de l'uniformité quadratique utilisée via Gowers et Wolf dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers.md`](../../../fiches/2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers.md)
