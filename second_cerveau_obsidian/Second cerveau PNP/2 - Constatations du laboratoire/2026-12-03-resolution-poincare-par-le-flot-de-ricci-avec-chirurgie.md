---
aliases:
  - "Résolution · Comment reconnaître la sphère de dimension trois en laissant sa géométrie évoluer, quand l’évolution se brise en chemin ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie.md"
---

# Résolution · Comment reconnaître la sphère de dimension trois en laissant sa géométrie évoluer, quand l’évolution se brise en chemin ?

Statut — Résultat annoncé par Perelman (trois prépublications arXiv, 2002–2003, jamais soumises à une revue), rédigé en détail et publié par Morgan et Tian (*Clay Mathematics Monographs* 3, AMS, 2007), ainsi que par Cao et Zhu (2006) et Kleiner et Lott (2008). Introduction de Morgan et Tian (p. ix–xxxix) lue dans le PDF de la bibliothèque par un agent Claude le 3 décembre 2026 ; les chapitres techniques ne sont pas lus.  
Relevé — 2026-12-03  
Mots-clés — conjecture de Poincaré, conjecture de géométrisation, flot de Ricci, Hamilton, Perelman, chirurgie, singularités, longueur réduite, volume réduit, non-effondrement, κ-solutions, voisinages canoniques, extinction en temps fini, surfaces minimales, somme connexe, géométrie riemannienne, EDP parabolique, flot et potentiel, local-global, quantité monotone, continuer une déformation au-delà de ses ruptures  
Concepts — transfert, barriere

## Questions et réponses

**Comment montrer qu’un espace fermé de dimension trois sans boucle non contractile est une sphère, quand on ne sait pas lister toutes les formes possibles ?** On laisse la géométrie de l’espace évoluer selon une équation qui lisse la courbure comme la chaleur lisse la température. Là où l’évolution se brise, on découpe le long de petites sphères, on recolle des bouchons standard et on repart. Une quantité qui varie toujours dans le même sens garantit que les zones de rupture ont l’une de quelques formes connues. Pour un espace simplement connexe, tout disparaît en temps fini, et chaque morceau disparu était une sphère.

**Que donne le flot de Ricci avec chirurgie de Perelman sur une variété fermée de dimension trois ?** Il existe toujours, pour tout temps positif, avec un ensemble discret d’instants de chirurgie. Chaque chirurgie est une décomposition en somme connexe suivie du retrait de composantes de types connus (Morgan et Tian, théorème 0.3, p. xii). Si le groupe fondamental est un produit libre de groupes finis et de groupes cycliques infinis, le flot s’éteint en temps fini (théorème 0.4, p. xiii). La conjecture de Poincaré en découle (corollaire 0.2, p. x).

**Quelle hypothèse ne peut-on pas retirer ?** La dimension trois. La classification des modèles de singularités, et en particulier la courbure « pincée vers le positif » (p. xxiii), est propre à cette dimension. La [[3 - Veille OpenAI Math/openai-math-351|Famille 351]] du carnet montre qu’en grande dimension une courbure scalaire bornée ne suffit même pas à prévenir une singularité.

## En mots simples

On veut reconnaître une forme fermée de dimension trois sans pouvoir la dessiner. On lui donne une géométrie quelconque puis on la laisse évoluer : les régions très courbées se lissent, comme une température qui s’égalise. Si tout se passe bien, la forme devient ronde et l’on reconnaît une sphère. Mais l’évolution se brise souvent en certains endroits, où la courbure explose. La percée consiste à montrer que ces brisures ressemblent toujours à quelques modèles simples, comme des cous étroits. On peut alors les couper proprement, recoller des bouchons et continuer, en sachant exactement comment la forme a changé.

## Ce qui a débloqué

- **Familles** — flot et potentiel, local-global
- **Sphère de départ** — géométrie et topologie (topologie des variétés de dimension trois)
- **Transformation** — remplacer la question topologique « cette variété est-elle une sphère ? » par l’étude du comportement en temps long d’une équation d’évolution de métriques riemanniennes, ∂g/∂t = −2 Ric(g), prolongée par des chirurgies
- **Sphère d’accueil** — équations et dynamique (EDP parabolique faiblement non linéaire), géométrie et topologie (géométrie riemannienne, limites géométriques)
- **Outil** — la longueur réduite et le volume réduit de Perelman, monotones le long du flot, qui donnent le non-effondrement ; la classification des κ-solutions et la courbure bornée à distance bornée, qui donnent des voisinages canoniques ; la chirurgie le long de 2-sphères ; l’aire minimale de sphères et de disques, qui force l’extinction
- **Hypothèse qui rend l’outil applicable** — dimension trois (pincement vers le positif, liste finie de modèles de voisinages) ; aucun plan projectif réel plongé qui sépare localement ; pour l’extinction, une hypothèse sur le groupe fondamental (π₁ produit libre de groupes finis et cycliques infinis)
- **Forme d’obstacle levé** — il fallait poursuivre une déformation au-delà de ses points de rupture en gardant le contrôle de la forme, alors qu’on savait seulement la mener à terme sous une hypothèse de positivité globale
- **Ce que l’outil ne donne pas** — à lui seul, la géométrisation complète, qui demande en plus l’analyse en temps infini et une théorie de l’effondrement (p. xv) ; une version en dimension quatre ou plus ; une borne sur le nombre total de chirurgies sur [0, ∞[, qui pourrait être infini (p. xxxvii)
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Comment la preuve marche

D’après l’introduction de Morgan et Tian `[lu]` (pages du livre ; page du PDF = page du livre + 1) :

1. Programme de Hamilton (p. x–xi). Les points fixes du flot, à homothétie près, sont les métriques à courbure de Ricci constante. Si la courbure de Ricci initiale est positive, la variété rétrécit en un point et, renormalisée, converge vers une métrique de courbure constante positive (Hamilton 1982).
2. Obstacle (p. ix et xi). En général, des singularités en temps fini apparaissent sur des parties propres de la variété, parfois imposées par la topologie. Il faut donc un flot avec chirurgie, introduit par Hamilton en dimension quatre (p. xi), dont on contrôle la géométrie et la topologie à chaque instant singulier.
3. Non-effondrement (p. xxv–xxvii). Perelman introduit la longueur réduite le long de courbes de l’espace-temps et le volume réduit, qui décroît le long des L-géodésiques. Un voisinage très effondré aurait un petit volume réduit. On obtient ainsi un non-effondrement κ à toutes les échelles, avec une constante qui ne dépend que de la métrique initiale.
4. Modèles de singularités (p. xxvii–xxx). Les solutions anciennes non effondrées, à courbure positive ou nulle, appelées κ-solutions, forment un espace compact à homothétie près. Perelman montre aussi que la courbure reste bornée à distance bornée dans les limites d’explosion. Hamilton évitait ce point en se plaçant aux maximums de courbure (p. xxx). Tout point de grande courbure a alors un voisinage canonique : un cou, un bouchon ou une composante de forme connue.
5. Chirurgie et existence en tout temps (p. xxxiii–xxxvii). On coupe le long des 2-sphères centrales des cous, on recolle des bouchons standard, et l’on prouve par récurrence que le non-effondrement et les voisinages canoniques se maintiennent. Chaque chirurgie retire au moins un volume fixé, alors que le volume croît au plus exponentiellement en temps. Il n’y a donc qu’un nombre fini de chirurgies sur tout intervalle borné (p. xxxvii).
6. Extinction (p. xxxvii–xxxix). L’aire minimale W₂(t) des 2-sphères essentielles vérifie dW₂/dt ≤ −4π + 3W₂/(4t + 1). Elle deviendrait négative en temps fini, si bien que π₂ meurt. Pour π₃, Perelman remplace les sphères par des familles de lacets et leurs disques minimaux. Colding et Minicozzi proposent une variante par la largeur.
7. Conclusion (p. xiii). L’extinction et la description des chirurgies donnent, par récurrence descendante, la décomposition en somme connexe du théorème 0.1. Le cas simplement connexe donne S³.

`[Inférence]` Le catalogue du carnet attribue le non-effondrement à « l’entropie W et au volume réduit ». Dans la rédaction de Morgan et Tian, le non-effondrement passe par la longueur et le volume réduits (p. xxv). L’entropie W de la première prépublication de Perelman n’y apparaît pas dans l’introduction ; le résumé de cette prépublication annonce une expression monotone sans hypothèse de courbure, interprétée comme une entropie `[résumé seulement]`.

## Travaux antérieurs employés

Liste établie d’après l’introduction et la bibliographie de Morgan et Tian (pages PDF 556–561) `[lu]`. Les rôles viennent de l’introduction.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| R. S. Hamilton, *Three-manifolds with positive Ricci curvature* | 1982 | Définit le flot et traite la courbure de Ricci positive ; c’est le cas facile (réf. [29], p. x–xi). | à verser |
| R. S. Hamilton, *The Harnack estimate for the Ricci flow* | 1993 | Inégalité de Harnack pour une courbure positive, utilisée dans l’étude des solutions anciennes (réf. [32], p. xxiii). | à verser |
| R. S. Hamilton, *A compactness property for solutions of the Ricci flow* | 1995 | Compacité des suites de flots pointés, sous non-effondrement et courbure bornée (réf. [33], théorème 0.7, p. xxiv). | à verser |
| R. S. Hamilton, *Four-manifolds with positive isotropic curvature* | 1997 | Introduit la chirurgie et montre qu’elle préserve le pincement (réf. [35], p. xi et xxv). | à verser |
| R. S. Hamilton, *Non-singular solutions of the Ricci flow on three-manifolds* | 1999 | Pincement vers le positif en dimension trois ; argument des disques minimaux repris pour l’extinction (réf. [36], p. xxiii et xxxviii). | à verser |
| W.-X. Shi, *Deforming the metric on complete Riemannian manifolds* | 1989 | Estimations des dérivées de la courbure, qui permettent les limites lisses (réf. [65], p. xxiv). | à verser |
| G. Perelman, trois prépublications | 2002, 2003 | Longueur réduite, κ-solutions, chirurgie, extinction (réf. [53]–[55]). | à verser |
| T. H. Colding et W. P. Minicozzi, *Estimates for the extinction time…* | 2005 | Variante de l’extinction par la largeur (réf. [15], p. xxxix). | à verser |
| S. Altschuler et M. Grayson, *Shortening space curves and flow through singularities* | 1992 | Régularisation du raccourcissement des courbes, employée par Perelman pour l’extinction (réf. [2] ; résumé de math/0307245). | à verser |

## Ce qui avait échoué avant

- La conjecture a été attaquée « without success, using various topological methods » pendant un siècle (quatrième de couverture de Morgan et Tian). L’introduction rappelle aussi les nombreuses preuves erronées (p. x). Ce sont des tentatives arrêtées, aucune impossibilité n’a été démontrée.
- Le programme de Hamilton butait sur un point nommé : « The difficulty was to deal with singularities in the Ricci flow » (p. ix). Son théorème de 1982 exige une courbure de Ricci positive ; la recension zbMATH 0504.53034 ajoute qu’il repose sur l’annulation du tenseur de Weyl en dimension trois.
- Hamilton avait introduit la chirurgie et préservé le pincement (p. xxv). Il lui manquait le non-effondrement et la classification des modèles de singularités, qui sont les deux apports de Perelman (p. xxv).

## Ce qui se transporte et ce qui ne se transporte pas

- **Se transporte.** Une quantité monotone sur une famille de géométries, qui interdit l’effondrement et rend les limites compactes, fait partie des « ingrédients qui passent » selon le catalogue du carnet (critère 1). La fiche [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Prouver une absence]] range l’entropie de Perelman parmi les quantités monotones.
- **Se transporte.** Le schéma : faire évoluer, classer les singularités par leurs limites d’explosion, couper et recoller. Il sert à la géométrisation complète, avec des outils supplémentaires (p. xv), et à des théorèmes de sphères en dimension supérieure sous des hypothèses de courbure `[de mémoire]`.
- **Ne se transporte pas.** La liste finie de modèles. Elle repose sur le pincement et sur la dimension trois. La Famille 351 du carnet donne un contre-exemple en grande dimension à une version scalaire du contrôle des singularités (résultat annoncé en 2026, lu par le carnet).
- **Ne se transporte pas.** La chirurgie le long de 2-sphères n’est utile que parce que la somme connexe est bien comprise. Une chirurgie le long de tores pourrait changer n’importe quelle variété en n’importe quelle autre (p. xii).
- `[Inférence]` La transformation échange une question discrète, isomorphe ou non, contre la dynamique d’une quantité continue qui ne fait que décroître. Elle demande trois choses : un flot dont les points fixes sont les formes cibles, une quantité monotone qui donne la compacité, et une classification locale des ruptures. Sans la troisième, le flot ne dit rien de la topologie.

## Sources

- J. W. Morgan et G. Tian, *Ricci Flow and the Poincaré Conjecture*, Clay Mathematics Monographs 3, Clay Mathematics Institute et AMS, 2007 ; [arXiv math/0607607](https://arxiv.org/abs/math/0607607) ; PDF gratuit du Clay, copie dans `bibliotheque/08-geometrie-et-topologie/Ricci-pdf.pdf`. Quatrième de couverture, introduction p. ix–xxxix (théorèmes 0.1, 0.3, 0.4, corollaires 0.2 et 0.5) et bibliographie `[lu]` (texte extrait du PDF ; chapitres 1 à 19 non lus).
- J. W. Morgan et G. Tian, « Correction to Section 19.2 of Ricci Flow and the Poincaré Conjecture », [arXiv 1512.00699](https://arxiv.org/abs/1512.00699), 2015 `[résumé seulement]`. La correction porte sur une constante du raccourcissement des courbes et ne change pas l’extinction.
- G. Perelman, [arXiv math/0211159](https://arxiv.org/abs/math/0211159) (2002), [math/0303109](https://arxiv.org/abs/math/0303109) et [math/0307245](https://arxiv.org/abs/math/0307245) (2003) `[résumé seulement]`.
- J. F. Oprea, recension zbMATH 1179.57045 du livre de Morgan et Tian `[lu]`.
- C.-c. Hwang, recension zbMATH 0504.53034 de Hamilton 1982 `[lu]`.
- R. S. Hamilton 1993, 1995, 1997, 1999 ; W.-X. Shi 1989 ; T. H. Colding et W. P. Minicozzi 2005 ; S. Altschuler et M. Grayson 1992 `[résumé seulement]`, d’après Morgan et Tian.
- H.-D. Cao et X.-P. Zhu 2006 ; B. Kleiner et J. Lott 2008 (*Geom. Topol.* 12, 2587–2855) `[de mémoire]` pour leur contenu ; notices vérifiées.
- Catalogue de méthode du carnet, [cas 11](../../../laboratoire/02_LITERATURE/schema-transportable/jets/00-catalogue-preuves-transportables.md#11-perelman-20022003-reprend-hamilton--%C3%A9tape-3-pas-%C3%A9tape-2) `[lu]`.

## Ce que le carnet savait déjà

- `memoire.py mots "Perelman"` : la bibliothèque transversale, qui renvoie à Morgan et Tian ; [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Prouver une absence]], qui cite l’entropie de Perelman comme quantité monotone ; et la [[3 - Veille OpenAI Math/openai-math-345|Famille 345]], qui cite Morgan et Tian pour l’elliptisation.
- `mots "flot de Ricci"` : les familles [[3 - Veille OpenAI Math/openai-math-351|351]] (courbure scalaire et singularités, lue en partie), 348, 338, 091 et 345.
- `mots "Poincaré"` : douze fiches, dont la bibliothèque transversale et la [[2 - Constatations du laboratoire/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique|résolution VP ≠ VNP]], sans rapport direct.
- `mots_sens.py "Comment montrer qu'une variété simplement connexe de dimension trois est une sphère en déformant sa métrique ?"` : les familles 341, 351, 368, 041, 358, 342 et 345, et la note de concept « Transporter un résultat entre deux problèmes ». Aucune fiche de résolution.
- `memoire/bibliographie.csv` contenait Morgan 2007, Perelman 2002, Hamilton 1982, Hamilton 1995, Shi 1989 et Cao 2006, tous « cité, non lu ». La liste `laboratoire/02_LITERATURE/lectures-necessaires.md` demandait la lecture de Morgan et Tian.
- Bilan : le carnet citait ce cas comme exemple type (cas 11 du catalogue, de mémoire) sans l’avoir lu. Cette fiche lit l’introduction. Elle corrige l’attribution du non-effondrement : il passe par le volume réduit dans la rédaction de Morgan et Tian.

## Liaisons

- éclaire : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]] (illustre par une quantité monotone, le volume réduit, qui interdit l'effondrement et force l'extinction, la démarche de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie.md`](../../../fiches/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie.md)
