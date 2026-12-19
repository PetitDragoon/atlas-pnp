---
aliases:
  - "Famille 052 · Quand deux directions tangentes donnent un produit"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-052/README.md"
---

# Famille 052 · Quand deux directions tangentes donnent un produit

Statut — Aucun appui établi aux conclusions du laboratoire P/NP.  
Relevé — 2026-11-28  
Mots-clés — géométrie kählérienne, fibré tangent, intégrabilité, revêtement universel, décomposition en produit  
Concepts — transfert, comptage, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 20)

## Questions et réponses

**Quand deux familles de directions données en chaque point permettent-elles de choisir indépendamment les deux coordonnées dans tout l’espace ?** Pour deux sous-fibrés intégrables sur une variété kählérienne compacte connexe, le produit existe sur le revêtement universel et respecte les directions données. Sur une variété projective lisse rationnellement connexe, le second manuscrit prouve l’intégrabilité des deux sous-fibrés et obtient le produit sur la variété elle-même.

**À quelle condition une décomposition donnée du fibré tangent se relève-t-elle en produit sur le revêtement universel ?** M1 suppose deux sous-fibrés holomorphes intégrables de rangs positifs sur une variété kählérienne compacte connexe. Les deux facteurs du revêtement réalisent alors les directions imposées.

**Que doit conserver une factorisation pour servir au comptage des configurations du cercle ?** Les facteurs devraient correspondre aux ports prescrits et conserver leurs prolongements. Le couplage du cycle 37 construit un réglage sous la promesse de supports disjoints, sans fournir ce produit des fibres.

## En mots simples

Près de chaque point, deux familles de directions peuvent servir de coordonnées indépendantes. Reste à prolonger ces coordonnées le long des chemins sans que deux parcours donnent des réponses différentes. Des rectangles de chemins réalisent ce prolongement sur le revêtement où les lacets se contractent. Dans le second cas, des courbes passant par des paires de points permettent déjà de vérifier que chaque famille de directions forme des feuilles.

## Ce qui a débloqué

- **Familles** — local-global, décomposition
- **Sphère de départ** — géométrie et topologie
- **Transformation** — M1 prolonge les cartes locales sur le revêtement. M2 teste le crochet sur des courbes rationnelles pour établir l’intégrabilité qui donne le produit sur la variété elle-même.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Dans M1, prolonger les produits locaux par rectangles de chemins sur le revêtement simplement connexe. — ancrage : « Pour les prolonger, les auteurs construisent des rectangles de chemins puis utilisent la simple connexité du revêtement. »
- **Hypothèse qui rend l’outil applicable** — Les deux directions de M1 sont des sous-fibrés holomorphes intégrables de rang positif sur une variété compacte connexe kählérienne. — ancrage : « M1 suppose deux sous-fibrés holomorphes intégrables de rangs positifs sur une variété kählérienne compacte connexe. »
- **Forme d’obstacle levé** — Obtenir un produit global dont les facteurs correspondent aux deux directions prescrites. — ancrage : « Les deux facteurs du revêtement réalisent alors les directions imposées. »
- **Ce que l’outil ne donne pas** — Dans M1, le revêtement produit peut être infini.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de chacun des deux manuscrits et les passages où les auteurs emploient ces travaux. Les repères entre crochets renvoient à la numérotation des sources. [M1, p. 31–33](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-cover-splitting-for-compact-Kahler-manifolds-September-23-2026/paper.pdf#page=31) et [M2, p. 15–16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/main.pdf#page=15)

Le tableau reprend 5 travaux décisifs. La [liste complète des 20 travaux](../../../laboratoire/02_LITERATURE/scindement-du-fibre-tangent-travaux-anterieurs.md) donne le rôle de chacun.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| R. Brody, *Compact manifolds and hyperbolicity* | 1978 | M1 [4] · Normalisation locale de la dérivée dans le lemme de petite aire (p. 8). | à verser |
| Andreas Höring, *Uniruled varieties with split tangent bundle* | 2007 | M1 [19] · Intégrabilité pour le corollaire non uniréglé (p. 3). M2 [6] · Test du crochet sur des courbes rationnelles et théorème de produit appliqué au corollaire (p. 2 et 11). | à verser |
| S. M. Ivashkovich, *The Hartogs-type extension theorem for meromorphic maps into compact Kähler manifolds* | 1992 | M1 [21] · Prolongement méromorphe d’une boîte à son enveloppe d’holomorphie (p. 7). | à verser |
| S. Ivashkovich, *Extra extension properties of equidimensional holomorphic mappings: results and open questions* | 2008 | M1 [22] · Version du théorème de prolongement utilisée pour la boîte (p. 4–7). | à verser |
| A. Höring, *The structure of uniruled manifolds with split tangent bundle* | 2008 | M2 [7] · Préservation des directions sur la fibre générale et fibrations obtenues en application (p. 12–13). | à verser |

## Les deux résultats

Sur une variété complexe $X$, supposons que chaque déplacement infinitésimal se décompose de façon unique suivant deux familles de directions, $E_1$ et $E_2$. Peut-on choisir indépendamment les deux coordonnées d’un point dans tout l’espace, en respectant **ces deux familles précises** ? Les manuscrits, tous deux datés du 23 septembre 2026, traitent deux étapes de la question.

**M1 — Passer du local au global.** Soit $X$ une variété kählérienne compacte et connexe de dimension complexe $n\geq 2$. Pour toute décomposition holomorphe donnée $T_X=E_1\oplus E_2$ en deux sous-fibrés intégrables de rangs $r_1,r_2>0$, le revêtement universel ordinaire $\pi:\widetilde X\to X$ est biholomorphe à un produit $Y_1\times Y_2$. Les facteurs sont complexes, connexes et simplement connexes, de dimensions respectives $r_1,r_2$. La différentielle de ce biholomorphisme envoie chaque $E_i$ relevé sur les directions du facteur $Y_i$. L’intégrabilité signifie que le crochet de deux champs holomorphes locaux du même sous-fibré y reste. Elle fournit des coordonnées de produit au voisinage de chaque point. Pour les prolonger, les auteurs construisent des rectangles de chemins puis utilisent la simple connexité du revêtement. Les facteurs peuvent être non compacts et le théorème ne garantit aucun revêtement **fini** en produit. [M1, p. 2, introduction, p. 3, théorème 1.1, et p. 17, fin de la preuve] · [PDF de M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-cover-splitting-for-compact-Kahler-manifolds-September-23-2026/paper.pdf)

**M2 — Établir l’intégrabilité.** Soit $X$ une variété complexe projective, lisse et connexe, de dimension au moins deux. On suppose qu’il existe un ouvert de Zariski non vide de $X\times X$ tel que, pour **chaque paire** de cet ouvert, l’image d’un morphisme de la droite projective $\mathbb P^1$ vers $X$ contienne les deux points. Le morphisme peut dépendre de la paire. Alors, pour **toute** décomposition holomorphe donnée de $T_X$ en deux sous-fibrés de rang strictement positif, **les deux** sont intégrables. Les auteurs testent sur des courbes rationnelles la composante du crochet qui sortirait du sous-fibré. Sur la courbe de test, cette composante est constante pour les sections choisies et s’annule en un point. La famille de courbes permet de conclure à son annulation partout. Un théorème antérieur de Höring donne alors un produit compatible $X\simeq X_1\times X_2$ de variétés projectives lisses, sur $X$ lui-même. [M2, p. 1, théorème 1.1, p. 2, corollaire 1.2, et p. 11, preuve du théorème 1.1] · [PDF de M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/main.pdf)

## Le rapprochement avec le comptage des lampes

**Fait du laboratoire.** Dans CYC-0037, un couplage construit en temps polynomial un réglage du cercle dès que les clauses supplémentaires ont des supports disjoints. Le comptage polynomial est établi pour trois dispositions reconnues. Même dans le petit cercle de six lampes, le nombre de prolongements dépend du réglage des ports. [Bilan de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md) · [Démonstration et témoin à six lampes](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Test recalculé.** J’ai énuméré les $2^6=64$ mots du cercle étiqueté. Il faut que chaque fenêtre cyclique de trois bits contienne les deux valeurs et qu’au moins un des ports en positions 1, 3 et 5 vaille 1. Le réglage de ports $111$ a un seul prolongement. Chacun des six réglages contenant à la fois un 0 et un 1 en a trois. Le réglage $000$ viole la clause. Il reste donc $1+6\times3=19$ mots. Dans un produit cartésien dont la première projection donne les ports, chaque réglage admissible aurait le même nombre de prolongements. Les poids 1 et 3 excluent précisément ce produit.

**Inférence de transfert.** Le point commun est la compatibilité d’un produit avec des directions ou des coordonnées imposées. Pour appliquer M1 ou M2 aux lampes, il faudrait traduire les instances en variétés satisfaisant leurs hypothèses et ramener les facteurs aux réglages de ports tout en préservant les prolongements à compter. Le témoin montre où échoue cette identification directe. Les manuscrits donnent une dimension géométrique et des rangs, sans encodage fini des instances ni coût en fonction de leur longueur binaire. **Verdict — aucun des deux résultats ne fournit un algorithme ni une borne de complexité supplémentaire pour le laboratoire.**

## Portée des contrôles

La lecture ciblée a porté sur les introductions, les énoncés et les passages de preuve cités dans les textes paginés des deux PDF (33 et 16 pages). J’ai relu en image à 200 ppp les pages 2 et 3 de M1 et les pages 1, 2 et 11 de M2, après relevé des quantificateurs, des rangs et des objets mis en produit. La contre-lecture a vérifié en particulier quelle variété se décompose et à quel moment l’intégrabilité intervient. Le recalcul porte sur le seul témoin à six lampes.

L’index officiel de la révision fournie répertorie pour M1 la déclaration Lean `OAI.UniversalCoverSplitting.main` dans `OAI/Geometry/KahlerSplitting/Main.lean`. Je n’y ai pas trouvé M2 sous son titre. Cette consultation atteste l’indexation de M1. Je n’ai examiné ni le code Lean ni un journal de compilation tiers, et je n’ai effectué aucune compilation locale. La lecture et la contre-lecture sont celles d’un même lecteur, sans audit indépendant des démonstrations. [Index de formalisation figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-052/README.md`](../../../fiches/openai-math-052/README.md)
