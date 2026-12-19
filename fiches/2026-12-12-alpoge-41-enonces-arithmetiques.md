# Alpöge, 8 décembre 2026 · Que contient l’annonce sur abc, Roth, Mordell, Vojta et les fonctions L ?

Statut — Résultats annoncés. Les 41 cibles de l’archive arithmétique sont disponibles. Chaque théorème principal porte un témoin de preuve manquante. Contrôle du texte source, sans compilation locale.  
Relevé — 2026-12-12  
Mots-clés — Levent Alpöge, Alpoge, abc, Szpiro, Roth effectif, Mordell effectif, sous-espaces, hauteurs, Shafarevich, Faltings, Vojta, Bombieri–Lang, Zilber–Pink, Skolem, hypothèse de Riemann étendue, Dedekind, Artin, shtukas absolus, statements_only, Lean, 8 décembre 2026  
Concepts — borne, verification, decision  
Format — 2026-12-12, Codex, création et contrôle sur l’archive originale.

## Questions et réponses

**Comment passer de la finitude des points rationnels à une recherche dont on sait quand s’arrêter ?** Une borne de hauteur calculable à partir des données peut ramener la recherche à un ensemble fini qu’on peut énumérer. L’annonce donne des formules candidates pour plusieurs problèmes. La justification de ces bornes reste à examiner sur les preuves.

**Qu’ont publié Levent Alpöge et son collègue sur abc, Vojta et l’hypothèse de Riemann étendue le 8 décembre 2026 ?** L’annonce avec Claude renvoie à 41 fichiers Lean. Trois portent sur les fonctions zêta ou L, les autres sur des énoncés diophantiens et leurs conséquences. Les 41 théorèmes se terminent par `:= sorry`.

**La preuve de novembre pour les fonctions L de Dirichlet couvre-t-elle déjà la zêta de tout corps de nombres ?** Le contrôle de novembre portait sur une autre cible. En décembre, `ExtendedRiemannHypothesis.lean` quantifie sur tout corps de nombres. Ce fichier partage le statut des quarante autres.

## En mots simples

Savoir qu’il existe seulement un nombre fini de solutions ne dit pas jusqu’où les chercher. Une borne écrite en fonction de l’entrée donne une règle d’arrêt si l’on démontre qu’aucune solution ne lui échappe. On peut déjà examiner la formule proposée, ses hypothèses et sa taille. Le calcul qui garantit cette couverture est la pièce à retrouver.

## Quelle fiche consulter selon le blocage ?

| Question | Où vérifier la portée et les hypothèses |
|---|---|
| Jusqu’où chercher toutes les solutions rationnelles d’une équation ? | [Mordell et Faltings, hauteur des coordonnées et cas des translatés](2026-12-12-alpoge-mordell-faltings-hauteur-points.md) |
| Où s’arrête une approximation trop précise et comment décrire ses directions exceptionnelles ? | [Roth, Ridout et le théorème des sous-espaces](2026-12-12-alpoge-roth-effectif-sous-espaces.md) |
| Comment décrire les points écartés par une majoration ou réunir les intersections atypiques ? | [Vojta, Bombieri–Lang et Zilber–Pink](2026-12-12-alpoge-vojta-bombieri-lang-zilber-pink.md) |
| Que déduire des seuls premiers qui apparaissent dans une somme ? | [abc, Szpiro et le passage aux unités](2026-12-12-alpoge-abc-szpiro-radical.md) |
| Une recherche de zéro dans une suite peut-elle s’arrêter sur une réponse négative ? | [Skolem et la borne sur un premier témoin](2026-12-12-alpoge-skolem-borne-premier-zero.md) |

## Ce que contient l’annonce

L’annonce d’Alpöge avec un collègue non nommé date du 7 décembre à 23 h 21 UTC, soit le **8 décembre à 0 h 21 à Paris**. L’auteur attribue à Claude une part importante du travail. Le tableau regroupe les **41 noms distincts** de l’archive, sans extension `.lean`. Les décomptes portent sur des fichiers, plusieurs contenant une conjonction d’énoncés. [Annonce](https://x.com/__alpoge__/status/2130080183470411888) · [Archive de l’auteur](https://alpo.ge/statements_only.tar.gz) · [Lecture fichier par fichier, §§ III à X](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

| Domaine | Fichiers dans l’archive |
|---|---|
| Fonctions zêta et L (3) | ExtendedRiemannHypothesis, ArtinHolomorphy, DedekindConjecture |
| abc et Szpiro (5) | AbcInequalityRationals, AbcInequalityFields, AbcInequalityRelative, SzpiroConjecture, SzpiroConjectureSharp |
| Approximation diophantienne (3) | EffectiveRoth, EffectiveRidout, EffectiveSubspace |
| Courbes, points rationnels, variétés abéliennes (10) | EffectiveMordell, EffectiveMordellSharp, SharpMordellConjecture, MordellPlaneCurves, UniformMordellCount, UniformMordellCountSharp, EffectiveFaltings, EffectiveFaltingsCosets, EffectiveShafarevich, ShafarevichVarieties |
| Hauteurs, lieux exceptionnels et intersections atypiques (9) | VojtaConjecture, BombieriLangConjecture, BombieriLangHeights, BombieriLangHypersurface, UniformBombieriLang, HeightConjecture, ZilberPinkConjecture, ZilberPinkHeights, BogomolovMiyaokaYau |
| Autres applications arithmétiques et combinatoires (11) | SkolemProblem, SkolemPositivity, ErdosSzemeredi, TorsionConjecture, SerreUniformityQuestion, LangSilvermanConjecture, ClassGroupsAndFields, FourTermEquation, PolynomialValues, FueterPolyaConjecture, FueterPolyaExplicit |

**Exemple contrôlé sur les définitions.** Pour des entiers strictement positifs $a,b$ premiers entre eux, avec $a+b=c$, la cible rationnelle d’abc majore $c$ par $K_n\operatorname{rad}(abc)^{1+1/(n+1)}$. Le radical multiplie les facteurs premiers distincts. Pour tout entier $n\geq 0$, $K_n$ est une tour de trois puissances de deux au-dessus de $12n+90$. L’ordre des quantificateurs rend la constante indépendante du triplet. Dans `EffectiveRoth`, le seuil porte sur le dénominateur de l’approximation et dépend entre autres du degré et des coefficients du polynôme. Une borne explicite peut être immense.

**Portée des trois cibles analytiques.** La première porte sur les zéros de la zêta de Dedekind de tout corps de nombres, après annulation du pôle en 1. La deuxième demande un prolongement entier pour la fonction L d’une représentation d’Artin irréductible non triviale. La troisième comprend la divisibilité analytique des fonctions zêta d’une extension et un énoncé sur les composita. Les « absolute shtuki » évoqués dans l’annonce n’ont pas de fichier dédié dans cette livraison. [Archive Lean](https://alpo.ge/statements_only.tar.gz) · [Guide, §§ I et IV](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

## Ce qui manque pour reprendre un résultat

- **Familles** — logique
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — logique et preuve

Les 41 fichiers contiennent chacun la déclaration finale `theorem statement : Statement := sorry`. Contrôle local du 12 décembre sur les octets de l’archive, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. On peut vérifier une constante et le domaine d’un quantificateur dès maintenant. Pour importer un théorème, il faudra rattacher la preuve à cette version de la cible et comparer les définitions propres à l’archive aux définitions mathématiques usuelles. Le guide de Waterloo traduit les fichiers et signale ses limites dès le § I.

## Ce que le carnet savait déjà

La recherche par mots « abc Vojta » et par le sens « Quels énoncés sur les équations diophantiennes ont été annoncés en Lean avec leurs preuves en attente ? » ramenait notamment la [fiche Riemann de novembre](2026-12-01-resolution-riemann-par-releves-theta-iteres.md) et la [fiche d’audit formel](18-audit-formel.md). Sur « Comment passer de la finitude des points rationnels à une borne que l’on peut calculer ? », le premier résultat portait sur le [comptage sur corps finis](2026-12-03-resolution-stepanov-bombieri.md). Pour une conséquence de décision énoncée dans la nouvelle archive, voir la [fiche sur le premier zéro d’une récurrence](2026-12-12-alpoge-skolem-borne-premier-zero.md).
