# Schéma transportable · Plafond sous le seuil de magnification

Relevé : 2 décembre 2026. Fiche de blocage étudiée : `fiches/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification.md`. Schéma suivi : `fiches/2026-12-01-resolution-riemann-par-releves-theta-iteres.md`. Document de travail, non indexé.

## Questions et réponses

**Dans quel cadre restreint le seuil d'un amplificateur de difficulté est-il déjà atteint ?** Dans le calcul uniforme à petit espace. Chen, Jin et Williams montrent qu'il suffirait de battre des algorithmes en temps n^(1+ε), en espace n^ε, avec n^ε bits de conseil. Pour SAT, sans conseil et en espace n^(o(1)), une borne en temps n^(1,80) est connue. Le seuil y est donc franchi, mais pour un langage complet, sans conseil.

**Où la preuve de ce cas modèle casse-t-elle quand on la transporte ?** Au pas de ralentissement. Il exige un langage complet pour le temps non déterministe linéaire. Or la magnification demande un langage creux ou compressible. `[Inférence]` Le théorème de Mahaney rend ces deux exigences incompatibles pour les réductions usuelles. On nomme ce point « complétude contre compressibilité ».

**Le plafond N log₂ N du carnet tient-il encore ?** Pas sous C-090 complète. Le transfert entre deux longueurs (CYC-0061, C-410) donne ε = 1 sous cette hypothèse. Le blocage s'est déplacé : il faut démontrer C-090, ou C-411, pour des lecteurs ordinaires. Or la restriction et le comptage passent aux portes-oracles (C-412). Seule l'hypothèse sur les lecteurs ordinaires peut donc porter l'argument non local.

## A · Routes abandonnées

La forme commune est la suivante. Un amplificateur fixe un seuil. La meilleure technique, même achevée, s'arrête juste en dessous.

1. **Auto-réductibilité d'Allender et Koucký** (JACM 2010) `[de mémoire]`. Pour certains problèmes complets pour NC¹, une borne n^(1+ε) contre TC⁰ séparerait TC⁰ de NC¹. On connaît n^(1+c^(−d)) en profondeur d (Impagliazzo, Paturi, Saks). L'exposant dépend de la profondeur, alors que le seuil n'en dépend pas. La route est arrêtée. Il n'y a pas d'impossibilité démontrée pour elle seule.
2. **Élimination de portes.** Le carnet donne 4n − O(log n) (fiche 05, `[lu]` par le carnet). Golovnev, Hirsch, Knop et Kulikov (2018) bornent ce qu'une forme formalisée de la méthode peut prouver `[de mémoire]`. C'est une impossibilité démontrée pour cette forme, pas pour toute borne linéaire.
3. **Rigidité de Valiant**, pour les circuits de profondeur logarithmique `[de mémoire]`. Alman et Williams (2017) montrent que la matrice de Walsh-Hadamard n'est pas assez rigide. Dvir et Liu (2019) étendent ce résultat aux matrices de Fourier et circulantes. Les candidats naturels sont réfutés. La route elle-même reste ouverte.
4. **Compromis par alternances pour SAT en temps et espace.** Williams obtient le temps n^c pour tout c < 2cos(π/7) ≈ 1,80, en espace n^(o(1)). Buss et Williams (*Computational Complexity* 24, 2015) prouvent que cet exposant est optimal pour ce type de preuve `[résumé seulement]`. C'est une impossibilité démontrée pour la technique.
5. **Gouffre en profondeur quatre, en algèbre** `[de mémoire]`. La réduction de profondeur (Agrawal et Vinay, Koiran, Tavenas) demande n^(ω(√d)). Les dérivées partielles décalées donnent n^(Ω(√d)), exactement sous ce seuil. Efremenko, Garg, Oliveira et Wigderson (2018) bornent les méthodes de rang. C'est une impossibilité démontrée pour cette famille.
6. **Magnification avec les techniques connues.** La barrière de localité (Chen et al., ITCS 2020, `[lu]` par la veille du carnet) est démontrée. C'est une impossibilité pour les techniques qui survivent aux portes-oracles de faible arité.
7. **Dans le carnet, la chaîne C-090 → C-091.** Le budget nN du lemme fixe le plafond N log₂ N. Les maillons du bas peuvent réfuter C-090, jamais la prouver. CYC-0061 contourne cette route.

## B · Cas modèles déjà résolus

1. **ACC⁰ (Williams, JACM 2014).** L'amplificateur dit qu'un algorithme SAT un peu plus rapide que l'exhaustif donne une borne. Dans ACC⁰, ce gain est prouvé, si bien que NEXP ⊄ ACC⁰. C'est le seul cadre où un passage d'un gain faible à une séparation est achevé. Source : `fiches/2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md` `[lu]` ; l'article est `[lu]` par le bibliothécaire de la carte.
2. **Calcul uniforme à petit espace.** Chen, Jin et Williams (ECCC TR19-118) montrent qu'il suffit, pour la magnification, de battre le temps n^(1+ε), l'espace n^ε et n^ε bits de conseil, pour un langage de NP de creux 2^(n^(o(1))) `[lu]` (résumé ECCC). Pour SAT, la borne n^(1,80) en espace n^(o(1)) dépasse ce seuil `[résumé seulement]`. Le seuil est donc franchi dans un cadre restreint : langage complet, sans conseil, uniforme.
3. **Formules probabilistes, seuil serré.** Chen, Jin et Williams (STOC 2020) : MCSP[(log n)^c] n'a pas de formules probabilistes de taille n^(2−o(1)), alors que n^(2+ε) suffirait pour la magnification `[résumé seulement]`. Atserias et Müller (arXiv 2503.24061, v2 de juin 2025, non revu par des pairs) : leur théorème 10 donne inconditionnellement n^(2ε−δ) contre un seuil n^(2ε) `[lu]` (texte HTML). Le seuil est approché à n^δ près, sans être franchi.
4. **Circuits P-uniformes.** Atserias et Müller, théorème 11 : une borne n^(1+ε+o(1)) contre les circuits P-uniformes pour une approximation de MCSP donnerait P ≠ NP^⊕P `[lu]`. D'après eux, l'argument s'appuie sur la borne de Santhanam et Williams, qui « does not seem to localize » (section 1.5). L'hypothèse elle-même reste ouverte pour MCSP.
5. **Dans le carnet, CYC-0061.** Sous C-090, la restriction à une face donne ε = 1. Le plafond est levé de façon conditionnelle, avec un avis indépendant au niveau 3 (C-410, `fiches/2026-11-28-gap-mcsp-restriction-entre-longueurs.md`, `[lu]`).

## C · Preuve transportable

**ACC⁰.** Ingrédients : (i) la représentation de Beigel et Tarui, qui écrit un circuit ACC⁰ comme une porte symétrique au-dessus de conjonctions, en taille quasi polynomiale ; (ii) la multiplication rapide de matrices rectangulaires ; (iii) les témoins succincts ; (iv) la hiérarchie en temps non déterministe. Les ingrédients (iii) et (iv) ont un analogue général. L'ingrédient (i) n'en a pas pour les circuits généraux `[de mémoire]`. C'est l'ingrédient propre au cadre, comme la cohomologie de Deligne. Le transport casse là : aucune représentation connue ne donne un algorithme SAT non trivial pour P/poly.

**Petit espace uniforme (meilleur cas modèle).** Ingrédients de la preuve par alternances `[de mémoire]` : (i) l'accélération, qui simule DTISP par une machine alternante en devinant des configurations intermédiaires ; (ii) le ralentissement, qui retire des alternances grâce à l'hypothèse NTIME(n) ⊆ DTISP ; (iii) la contradiction avec la hiérarchie en temps. Analogues pour la cible de magnification :
- l'ingrédient (i) se transporte avec du conseil, car on peut deviner des configurations avec un conseil fixé `[Inférence]` ;
- l'ingrédient (ii) demande que le langage soit complet pour NTIME(n) sous des réductions quasi linéaires. Un langage creux ne peut pas l'être, sauf si P = NP, par Mahaney `[Inférence]`. **Le transport casse ici.** C'est le point de blocage nommé : *complétude contre compressibilité* ;
- l'ingrédient (iii) supporte mal le conseil. Les hiérarchies avec conseil ne sont connues que pour très peu de bits `[de mémoire]`.

`[Inférence]` Ce point recoupe la barrière de localité. La structure qui rend un problème magnifiable (creux, compressible) est celle qui lui donne de petits circuits à oracles. Elle lui retire aussi la complétude dont se servent les arguments non locaux.

**Formules probabilistes.** La preuve de n^(2−o(1)) passerait par la contraction des formules sous restrictions aléatoires ou par des générateurs locaux (Cheraghchi, Kabanets, Lu, Myrisiotis 2019) `[de mémoire, non vérifié]`. La contraction n'a pas d'analogue pour les DAG B₂ à partage libre que vise C-090. Chen et al. classent de telles techniques parmi celles qui se localisent `[de mémoire]`. Le transport casse au partage.

**Circuits uniformes.** L'ingrédient est la diagonalisation de Santhanam et Williams. Elle n'a pas d'analogue non uniforme : les lecteurs de C-090 sont non uniformes. Le transport casse à l'uniformité.

**CYC-0061.** Restriction, coût du masque quadratique et comptage : tout passe aux oracles (C-412). Le seul ingrédient qui peut casser la localité est C-090 elle-même, restreinte aux lecteurs ordinaires.

## D · Propositions

L'ordre suit le coût et la disponibilité des outils. D1 demande surtout de la lecture et une vérification sur papier. D2 demande d'adapter un théorème récent. D3 demande un outil lourd, sans résultat connu pour cette loi.

**D1 · Ralentissement pour un langage creux avec conseil.** Familles : réduction, contradiction. Départ : complexité et algorithmes (métacomplexité, langage C-413 du carnet). Accueil : logique et preuve (alternances, hiérarchie en temps). Outil : compromis par alternances de Williams, avec la reformulation de Chen, Jin et Williams. Question : pour le langage fixe de C-413, ou pour un langage creux de NP, quel est le premier pas de la preuve par alternances qui échoue avec n^ε bits de conseil et en espace n^ε ? Peut-on le remplacer par une réduction non uniforme vers SAT qui préserve le temps quasi linéaire ? Barrières de l'outil : relativisation non analysé, preuves naturelles non analysé, algébrisation non analysé (aucune source lue ne se prononce). Pour la magnification elle-même, preuves naturelles : échappe (Chen et al. 2020, résumé, « certaines instanciations », carte, notice 5).

**D2 · Version uniforme de C-091 par des matrices distinctives.** Familles : transformation, réduction. Départ : complexité et algorithmes (Gap-MCSP, loi masquée μ). Accueil : information (codes correcteurs, empreintes de faible poids). Outil : les matrices distinctives et le théorème 11 d'Atserias et Müller. Question : le transfert C-091 et C-410 se restreint-il aux lecteurs P-uniformes, de sorte qu'une version uniforme de C-090 suffise ? Cette version est-elle à portée d'une diagonalisation à la Santhanam et Williams ? Barrières : localisation semble contournée (Atserias et Müller, section 1.5, affirmé par les auteurs) ; relativisation, preuves naturelles et algébrisation : non analysé par cette source.

**D3 · Borne de Fourier sur Rₙ pour les tests de faible degré.** Familles : transformation, spectral. Départ : complexité et algorithmes (Rₙ de C-411). Accueil : analyse (Fourier sur F₂ⁿ, normes de Gowers). Outil : normes de Gowers et théorèmes inverses. Question : borner l'avantage des tests qui calculent un polynôme de degré au plus k des bits du quotient par une norme de Gowers de la densité de η. Ces tests contiennent les parités et les extractions de coefficients des cycles 0009 et 0011. Contrôle obligatoire : la borne doit échouer en présence de portes-oracles locales, sinon elle contredirait C-412. Barrières : relativisation, preuves naturelles et algébrisation non analysé (aucune source lue).

## Ce qui reste à vérifier

- Les preuves de Chen, Jin et Williams (TR19-118 et STOC 2020) : seul leur résumé a été lu.
- Le statut de l'argument par alternances face aux trois barrières : aucune source n'a été lue.
- Les références marquées `[de mémoire]` : Allender et Koucký, Golovnev et al., Alman et Williams, Dvir et Liu, Efremenko et al., Cheraghchi et al.

## Ce que le carnet savait déjà

- `memoire.py mots "magnification seuil localité"` : fiche 07, la fiche de blocage, la veille sur la localité. Toutes lues en entier.
- `memoire.py sens "Quel théorème de magnification part d'une borne presque linéaire, de l'ordre de N log N ?"` : fiches 30, 07, 25, la restriction entre longueurs, la méthode de magnification et plusieurs fiches de solde signé. J'ai lu en entier les fiches 07 et 25, la restriction et la méthode.
- `memoire.py sens "Dans quels cadres restreints une borne faible amplifiée a-t-elle été démontrée inconditionnellement ?"` : concept jugé trop général. Fiches 05, 06, 08 et autres ; 05 et 08 lues en entier.
- `mots_sens.py` sur le contournement de la localité : méthode de magnification, veille sur la localité, fiche de blocage, restriction entre longueurs. Sur MCSP en modèles restreints : méthode de magnification, famille 135 (sans rapport), intervalle collectif.
- Mots « temps espace alternance », « rigidité Valiant », « dérivées partielles décalées », « uniformité diagonalisation Santhanam » : rien de pertinent. Le carnet ignorait les bornes temps-espace, la rigidité, le gouffre algébrique, Atserias et Müller et les seuils serrés.
- Lus aussi en entier : la fiche 36, les bilans CYC-0009 et CYC-0011, la résolution de Williams, `memoire/familles-methodes.md` et la carte des barrières. Ce que le carnet savait : l'implication d'Oliveira, Pich et Santhanam, la barrière de localité, le plafond nN, sa levée conditionnelle par CYC-0061 et le contre-exemple à oracles C-412.
