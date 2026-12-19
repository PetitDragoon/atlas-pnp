---
aliases:
  - "Résolution · Un ensemble sans progression arithmétique de trois termes est-il exponentiellement plus petit que l’espace 𝔽₃ⁿ ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-resolution-cap-set-par-le-rang.md"
---

# Résolution · Un ensemble sans progression arithmétique de trois termes est-il exponentiellement plus petit que l’espace 𝔽₃ⁿ ?

Statut — Résultat publié (Ellenberg et Gijswijt, *Annals of Mathematics*, 2017, après Croot, Lev et Pach), lu dans le rendu HTML d’arXiv, version 1, par un agent Claude le 29 novembre 2026.  
Relevé — 2026-11-29  
Mots-clés — cap set, progression arithmétique de trois termes, Croot–Lev–Pach, méthode polynomiale, rang d’une matrice de polynômes, rang de tranche, monômes réduits, grandes déviations, Cramér, combinatoire additive, algébrisation, borne exponentielle, comparaison au comptage par Fourier  
Concepts — transfert, borne, comptage, coupure
Repasse — 2026-12-02, GPT (repasse complète, lot 1)

## Questions et réponses
**Comment montrer qu’un ensemble sans trois points en progression arithmétique est exponentiellement plus petit que l’espace entier ?** En lui associant un polynôme de petit degré et la matrice de ses valeurs sur les paires de points de l’ensemble. L’absence de progression rend cette matrice diagonale, donc son rang compte ses coefficients diagonaux non nuls. Comme le polynôme est de petit degré, ce rang est petit. Le compte des monômes de petit degré, qui est exponentiellement plus petit que la taille de l’espace, borne alors l’ensemble.

**Que démontrent Ellenberg et Gijswijt avec le lemme de rang de Croot, Lev et Pach ?** Si A ⊆ 𝔽_qⁿ ne contient pas de solution non triviale de αa₁ + βa₂ + γa₃ = 0 (avec α + β + γ = 0 et γ ≠ 0), alors |A| ≤ 3·m_{(q−1)n/3}, où m_d compte les monômes réduits de degré au plus d (théorème 4). Pour q = 3, cela donne |A| = o(2,756ⁿ) (corollaire 5).

**La méthode s’étend-elle aux entiers ?** Non, et ce n’est pas un simple échec : la construction de Behrend donne, dans {1, …, N}, des ensembles sans progression de taille supérieure à N^{1−ε} pour tout ε > 0. Aucune borne exponentiellement plus petite n’y est donc vraie.

## En mots simples

On cherche le plus grand ensemble de points d’un espace fini où trois points ne sont jamais alignés à intervalles réguliers. Les méthodes de comptage par fréquences gagnaient à peine sur la taille totale. La solution consiste à écrire chaque point comme les valeurs d’un polynôme, puis à ranger ces valeurs dans un tableau indexé par les paires de points de l’ensemble. L’absence d’alignement vide le tableau hors de sa diagonale. Le petit degré du polynôme limite la richesse du tableau, ce qui limite le nombre de points. Pour chiffrer ce nombre, il suffit de compter des monômes, ce qu’un calcul de probabilités sur des dés fait très bien.

## Ce qui a débloqué

- **Familles** — algébrisation, combinatoire
- **Sphère de départ** — combinatoire et graphes (combinatoire additive, voisine de la théorie des nombres)
- **Transformation** — remplacer l’ensemble par un polynôme de degré au plus d qui s’annule hors de −γA, puis la condition « sans progression » par le fait qu’une matrice de valeurs B_{ab} = P(αa + βb) est diagonale
- **Sphère d’accueil** — algèbre (rang de matrices de polynômes), probabilités (grandes déviations pour le décompte final)
- **Outil** — lemme de rang (proposition 2, généralisant le lemme 1 de Croot, Lev et Pach) : le rang de B est au plus 2·m_{d/2}, parce que chaque monôme de degré au plus d se coupe en une partie de degré au plus d/2 en a ou en b ; isomorphisme entre polynômes réduits et fonctions sur 𝔽_qⁿ ; estimation de Cramér pour m_{(q−1)n/3} — ancrage : « En effet, la matrice B_{ab} = P(αa + βb) est diagonale et somme de 2·m_{d/2} matrices de rang un. »
- **Hypothèse qui rend l’outil applicable** — l’espace est un espace vectoriel sur un corps fini de taille bornée, donc les polynômes réduits ont des exposants au plus q − 1 et un degré total au plus (q − 1)n ; la condition est linéaire en trois variables — ancrage : « les monômes dont chaque exposant est au plus q − 1 forment une base de l’espace S_n des fonctions de 𝔽_qⁿ dans 𝔽_q. »
- **Forme d’obstacle levé** — il fallait montrer qu’un ensemble sans configuration interdite perd un facteur exponentiel, alors qu’on savait seulement gagner un facteur polynomial en la dimension — ancrage : « Pour trois valeurs par coordonnée, la taille maximale perd un facteur exponentiel en la dimension. »
- **Ce que l’outil ne donne pas** — la constante optimale (la meilleure construction connue citée donne environ 2,2ⁿ), et aucune extension aux entiers, où la borne est fausse
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Comment la preuve marche

1. Section 2 : les monômes dont chaque exposant est au plus q − 1 forment une base de l’espace S_n des fonctions de 𝔽_qⁿ dans 𝔽_q. S_n^d désigne ceux de degré au plus d, de dimension m_d.
2. Proposition 2 : si P ∈ S_n^d s’annule en αa + βb pour tous a ≠ b dans A, alors au plus 2·m_{d/2} éléments a de A vérifient P(−γa) ≠ 0. En effet, la matrice B_{ab} = P(αa + βb) est diagonale et somme de 2·m_{d/2} matrices de rang un.
3. Preuve du théorème 4 : l’espace V des P ∈ S_n^d nuls hors de −γA a une dimension au moins m_d − qⁿ + |A|. Un élément de V de support maximal a un support au moins dim V et, par la proposition 2, au plus 2·m_{d/2}.
4. Donc |A| ≤ 2·m_{d/2} + (qⁿ − m_d) ≤ 2·m_{d/2} + m_{(q−1)n−d}, car un monôme réduit de degré supérieur à d a un complémentaire (exposants q − 1 − e_i) de degré inférieur à (q−1)n − d. Le choix d = 2(q−1)n/3 donne |A| ≤ 3·m_{(q−1)n/3}.
5. m_{(q−1)n/3}/qⁿ est la probabilité que la moyenne de n dés uniformes sur {0, …, q−1} soit au plus (q−1)/3. Le théorème de Cramér donne une décroissance exponentielle, d’où une constante c < q. Pour q = 3 : 3·e^{−I(2/3)} < 2,756.

## Travaux antérieurs employés

Liste établie d’après la [bibliographie d’Ellenberg et Gijswijt, version 1](https://arxiv.org/html/1605.09223v1), la remarque 3 et le calcul qui suit le théorème 4. Les références [4] et [7] interviennent dans la démonstration.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Ernie Croot, Vsevolod Lev et Peter Pach, *Progression-free sets in ℤ₄ⁿ are exponentially small* | 2016 | Remarque 3. La proposition 2 étend leur lemme 1 en groupant les monômes de petit degré dans l’une ou l’autre variable pour borner le rang. | [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale\|méthode polynomiale]] |
| F. Rassoul-Agha et T. Seppäläinen, *A Course on Large Deviations with an Introduction to Gibbs Measures* | 2015 | Après le théorème 4, le § 2.4 du livre donne le taux de décroissance de la probabilité qui compte les monômes. Le corollaire 5 l’évalue pour trois valeurs par coordonnée. | à verser |

## Ce qui avait échoué avant

- Brown et Buhler (1982) : o(3ⁿ). Meshulam (1995) : O(3ⁿ/n), par l’analyse de Fourier (méthode citée de mémoire). Bateman et Katz (2012) : O(3ⁿ/n^{1+ε}).
- Ces bornes étaient des tentatives arrêtées : rien n’interdisait une borne exponentielle dans 𝔽₃ⁿ.
- Dans les entiers, en revanche, la construction de Behrend est une impossibilité démontrée pour toute borne de la forme N^{1−δ}. Il faut distinguer les deux cas.
- Croot, Lev et Pach (mai 2016) ont introduit le lemme de rang pour (ℤ/4ℤ)ⁿ : |A| < 4^{cn} avec c ≈ 0,926.


## Corrections

- 2 décembre 2026 : signalé par la repasse GPT (lot 1), vérifié sur la source et corrigé par l’auteur de la fiche. Étape 4 : l’ancien texte écrivait « (qⁿ − m_d) = m_{(q−1)n−d} » ; l’article donne une majoration, les monômes complémentaires étant de degré strictement inférieur au seuil ([preuve du théorème 4](https://arxiv.org/abs/1605.09223v1)). La borne finale ne change pas.

## Sources

- Jordan S. Ellenberg et Dion Gijswijt, « On large subsets of 𝔽_qⁿ with no three-term arithmetic progression », *Annals of Mathematics* 185 (2017) ; [arXiv 1605.09223](https://arxiv.org/abs/1605.09223), version 1, proposition 2, théorème 4 et corollaire 5 `[lu]` (rendu HTML d’arXiv, par un agent).
- Ernie Croot, Vsevolod Lev et Peter Pach, « Progression-free sets in ℤ₄ⁿ are exponentially small », [arXiv 1605.01506](https://arxiv.org/abs/1605.01506) `[résumé seulement]`.
- Méthode : [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]].

## Autres questions

**Dans un espace où l’on additionne les coordonnées modulo trois, de combien faut-il réduire la taille d’un ensemble si l’on interdit trois points distincts à intervalles réguliers ?** Pour trois valeurs par coordonnée, la taille maximale perd un facteur exponentiel en la dimension. L’absence de progression force les valeurs hors diagonale à s’annuler, et le nombre de monômes de petit degré borne le rang du tableau. Les bornes antérieures citées ne gagnaient qu’un facteur polynomial en la dimension.

## Liaisons

- éclaire : [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ?]] (illustre le geste du rang de la méthode décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-resolution-cap-set-par-le-rang.md`](../../../fiches/2026-11-29-resolution-cap-set-par-le-rang.md)
