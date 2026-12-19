---
aliases:
  - "Résolution · Peut-on démontrer la pureté des poids de Weil II sans cohomologie ℓ-adique, par une transformation de Fourier ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-weil-ii-par-la-transformation-de-fourier.md"
---

# Résolution · Peut-on démontrer la pureté des poids de Weil II sans cohomologie ℓ-adique, par une transformation de Fourier ?

Statut — Résultat publié (Laumon, *Publ. Math. IHÉS* 65, 1987 ; Kedlaya, *Compositio Mathematica* 142, 2006). Article de Kedlaya lu en entier dans sa version arXiv 3 (20 juillet 2005) par un agent Claude le 3 décembre 2026 ; la preuve de Laumon n’est connue ici que par la description qu’en donne Kedlaya (§ 1.3).  
Relevé — 2026-12-03  
Mots-clés — conjectures de Weil, Weil II, Deligne, Laumon, Kedlaya, transformation de Fourier géométrique, faisceau d’Artin–Schreier, isocristal de Dwork, cohomologie rigide, F-isocristaux surconvergents, D-modules arithmétiques, théorème de monodromie locale p-adique, formule de Grothendieck–Ogg–Shafarevich, poids déterminantaux, astuce de Rankin, transformation, local-global, outil de l’ancienne preuve absent du nouveau cadre, grande monodromie  
Concepts — transfert, borne, comptage

## Questions et réponses

**Comment prouver que les valeurs propres d’un opérateur de comptage ont toutes la bonne taille quand l’outil qui le donnait dans un cadre voisin n’existe pas dans le nouveau cadre ?** En remplaçant cet outil par une opération qui se définit dans les deux cadres. Ici, l’ancienne preuve étudiait une famille de courbes et ses fibres singulières, ce qu’on ne savait pas faire dans le cadre p-adique. La nouvelle preuve ramène tout à la droite et applique une transformation de Fourier, qui s’écrit simplement comme l’échange de la multiplication par la coordonnée et de la dérivation. Un argument de dualité force alors le poids exact.

**Que démontre Kedlaya en transcrivant la preuve de Laumon en cohomologie rigide ?** Un analogue de Weil II « au-dessus d’un point » (théorème 6.6.2, p. 50) : pour un F-isocristal surconvergent ι-réalisable et ι-mixte de poids au plus w sur une variété X sur 𝔽_q, chaque H^i_{c,rig}(X/K, E) est ι-mixte de poids au plus w + i. Il en déduit une preuve purement p-adique des conjectures de Weil, hypothèse de Riemann comprise (§ 6.6, p. 51-52). La clé est le théorème 6.5.1 (p. 48) : sur la droite affine, la transformée de Fourier d’un module irréductible pur est irréductible, donc pure.

**Quelle hypothèse ne peut-on pas retirer ?** Le théorème de monodromie locale p-adique (conjecture de Crew, démontrée par André, Mebkhout et Kedlaya). Il « underpins this entire article » (p. 17) : sans lui, ni la finitude de la cohomologie à coefficients, ni la formule de Grothendieck–Ogg–Shafarevich qui rend la transformée de Fourier localement libre.

## En mots simples

On compte les solutions d’équations sur des corps finis, et l’on veut que l’écart au compte attendu soit aussi petit que la racine carrée de la taille. Ce contrôle revient à montrer que certains nombres, attachés à une opération qui permute les solutions, ont tous la même taille. La première preuve passait par une famille de courbes et par l’étude fine de ses fibres dégénérées, une technique liée à une théorie particulière. Dans une autre théorie, plus proche des équations elles-mêmes, cette technique n’était pas maîtrisée. Une seconde preuve remplace la famille par une opération de type Fourier, qui transforme un objet irréductible en un objet irréductible. Cette opération se réécrit dans la nouvelle théorie, et la preuve entière a pu y être transportée.

## Ce qui a débloqué

- **Familles** — transformation, local-global
- **Sphère de départ** — théorie des nombres (nombre de points des variétés sur les corps finis, poids des valeurs propres de Frobenius)
- **Transformation** — remplacer l’étude d’un pinceau de courbes et de ses cycles évanescents par une transformation de Fourier sur la droite affine (Laumon, d’après une construction de Deligne), puis réécrire cette transformation comme l’automorphisme de l’anneau D† des opérateurs différentiels surconvergents qui envoie x sur ∂ et ∂ sur −x (Kedlaya, § 4.2)
- **Sphère d’accueil** — géométrie et topologie (cohomologie rigide p-adique), analyse (équations différentielles p-adiques, anneau de Robba, D†-modules), algèbre (groupes de monodromie et catégories tannakiennes)
- **Outil** — transformation de Fourier p-adique (§ 4.2-4.3, proposition 4.3.1 : elle coïncide avec la transformée géométrique, cohomologie tordue par l’isocristal de Dwork) ; proposition 4.3.2 (irréductibilité préservée) ; théorème 6.5.1 (pureté sur la droite affine) — ancrage : « La clé est le théorème 6.5.1 (p. 48) : sur la droite affine, la transformée de Fourier d’un module irréductible pur est irréductible, donc pure. »
- **Hypothèse qui rend l’outil applicable** — la finitude de la cohomologie rigide à coefficients et la dualité de Poincaré (Kedlaya, « Finiteness of rigid cohomology with coefficients »), qui reposent sur le théorème de monodromie locale p-adique (proposition 2.5.2, p. 17) ; la formule de Grothendieck–Ogg–Shafarevich p-adique (théorème 4.4.1, p. 33), qui rend constante la dimension des fibres ; un corps K contenant une racine p-ième de l’unité (p. 25) — ancrage : « Le théorème de monodromie locale p-adique (conjecture de Crew, démontrée par André, Mebkhout et Kedlaya). »
- **Forme d’obstacle levé** — il fallait établir que toutes les valeurs propres ont la taille attendue dans un cadre où l’outil de l’ancienne preuve, l’étude des fibres dégénérées d’une famille, n’était pas compris, alors qu’on savait seulement y transcrire la partie formelle de l’argument (poids déterminantaux, séries de Dirichlet) — ancrage : « Dans une autre théorie, plus proche des équations elles-mêmes, cette technique n’était pas maîtrisée. »
- **Ce que l’outil ne donne pas** — le Weil II relatif, faute d’une catégorie munie des six opérations de Grothendieck (remarque 6.6.3, p. 51) ; l’équirépartition des valeurs propres (analogue de Chebotarev, § 1.4, p. 7) ; la pureté d’un isocristal irréductible sur une variété de dimension plus grande que un, faute d’un analogue de Bertini (§ 1.4 et remarque 6.3.5, p. 46) ; une preuve de la formule d’indice sans détour par l’analyse complexe (remarque 4.4.4, p. 35)
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (énoncé sur les valeurs propres de Frobenius, ni borne inférieure ni séparation de classes)

## Comment la preuve marche

D’après Kedlaya, arXiv math/0210149 v3 :

1. Partie commune à Deligne et à Laumon (§ 1.3, p. 5 ; chapitre 6, § 6.1-6.3) : poids déterminantaux, groupe de monodromie globale par la dualité tannakienne (proposition 6.2.1), puis astuce de Rankin sur les puissances tensorielles paires (lemme 6.3.2, p. 45) ; théorème 6.3.4 : sur une courbe, les constituants d’un isocristal ι-réel sont purs. Cette partie, « essentially motivic » (p. 5), avait déjà été transcrite par Crew.
2. Formule des traces de Lefschetz pour Frobenius (Étesse et Le Stum ; § 5.3, théorème 5.3.2).
3. Lemme de chute des poids et monodromie locale (§ 6.4, lemme 6.4.1 et proposition 6.4.4).
4. Transformation de Fourier (chapitre 4) : définie sur D† par x ↦ ∂, ∂ ↦ −x (p. 29), identifiée à la transformée géométrique tordue par l’isocristal de Dwork L_{sx} (proposition 4.3.1, p. 30-31). Par Grothendieck–Ogg–Shafarevich (proposition 4.4.5, p. 36), après torsion par L_{rxⁿ}, n grand et premier à p, la dimension de H¹ ne dépend pas du point : la transformée est un module localement libre, irréductible si M l’est (proposition 4.3.2).
5. Pureté sur la droite (théorème 6.5.1, p. 48-49) : la transformée de M et celle de son dual sont pures d’un même poids j ; l’accouplement de Poincaré H¹ × H¹ → K′(−1) est de poids 2, donc j + j = 2 et j = 1.
6. Dégénérescence (§ 3.3-3.4, théorème 3.3.1 ; théorème 6.5.3, p. 49) : une fibre spéciale s’injecte dans la monodromie locale d’une famille dont les fibres génériques sont pures, d’où la borne sur la droite.
7. Récurrence sur la dimension (théorème 6.6.2, p. 50-51) : un ouvert dense de X s’envoie de façon finie étale sur l’espace affine (proposition 6.6.1), et l’on fibre en droites.

`[Inférence]` L’étape 5 est le cœur transporté : une dualité symétrique impose le poids, une fois l’irréductibilité acquise. Le gain ne vient pas d’une propriété propre à la cohomologie ℓ-adique.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de Kedlaya (version 3, p. 54-58) et les passages où il l’invoque. Seuls les travaux qui interviennent dans la preuve sont retenus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| G. Laumon, *Transformation de Fourier, constantes d’équations fonctionnelles et conjecture de Weil* | 1987 | Squelette transcrit : réduction à la droite, transformée de Fourier, grande monodromie (p. 6) | à verser |
| P. Deligne, *La conjecture de Weil II* | 1980 | Énoncé visé et partie commune (poids déterminantaux, lemme 1.5.2, lemme de chute des poids 1.8.1) | à verser |
| R. Crew, *F-isocrystals and their monodromy groups* ; *Finiteness theorems for the cohomology of an overconvergent isocrystal on a curve* | 1992, 1998 | Transcription des poids déterminantaux et cohomologie des courbes (§ 2.6, § 6.1-6.3) | à verser |
| K. S. Kedlaya, *Finiteness of rigid cohomology with coefficients* | 2002-2005 | Finitude, dualité de Poincaré, images directes (§ 2.1, chapitre 3) | à verser |
| Y. André ; Z. Mebkhout ; K. S. Kedlaya, théorème de monodromie locale p-adique | 2002, 2002, 2004 | Hypothèse centrale (proposition 2.5.2) | à verser |
| G. Christol et Z. Mebkhout, théorème de l’indice IV | 2001 | Formule d’Euler–Poincaré par l’irrégularité (théorème 4.4.1, point a) | non versé : outil technique |
| R. Crew ; S. Matsuda ; N. Tsuzuki, irrégularité égale conducteur de Swan | 2000, 2002, 1998 | Formule de Grothendieck–Ogg–Shafarevich (théorème 4.4.1, point b) | non versé : outil technique |
| J.-Y. Étesse et B. Le Stum, *Fonctions L associées aux F-isocristaux surconvergents I* | 1993 | Formule des traces (théorème 5.3.2) | non versé : outil technique |
| Z. Mebkhout, finitude de la cohomologie p-adique d’une variété affine | 1997 | Propose d’imiter Laumon et introduit la transformée p-adique (p. 6, p. 25) | non versé : rôle historique |
| C. Huyghe, transformation de Fourier des D-modules arithmétiques | 1995 | Cadre général dont la transformée utilisée est un cas particulier (p. 6, p. 25) | non versé : outil technique |
| N. M. Katz, *L-functions and monodromy: four lectures on Weil II* | 2001 | Lemme de dégénérescence et idées simplificatrices reprises (p. 6, p. 21) | à verser |
| N. Tsuzuki, isocristaux de rang un | 2002 | Proposition 6.1.2 : un isocristal de rang un devient constant après revêtement | non versé : outil technique |

## Ce qui avait échoué avant

- **Deligne, pinceaux et cycles évanescents.** L’analogue rigide des cycles évanescents n’était pas compris, de sorte qu’on ne voyait pas comment transcrire cette preuve (p. 5-6). Tentative non engagée, pas une impossibilité démontrée.
- **Faltings, cohomologie cristalline relative.** Esquisse d’une preuve purement p-adique, jamais menée à terme à la connaissance de l’auteur (p. 3). Tentative arrêtée.
- **Chiarellotto, poids en cohomologie rigide.** Pas purement p-adique : repose sur Katz et Messing, qui reposent sur Deligne (p. 3).
- **Berthelot, finitude et dualité.** Donne la rationalité et l’équation fonctionnelle, mais « not enough » pour transposer les poids de Deligne (p. 4).
- **Cohomologie étale p-adique, cohomologie de Witt de Serre.** Espaces « too small » pour être des cohomologies de Weil (p. 3). **Lubkin** : résultats sans preuves adéquates (p. 3).

## Ce qui se transporte et ce qui ne se transporte pas

- **Se transporte** `[Inférence]` : la transformation de Fourier, parce qu’elle admet une présentation purement algébrique, l’échange de la multiplication et de la dérivation (p. 6, p. 29) ; la partie formelle de l’argument (poids déterminantaux, astuce de Rankin), qui n’utilise qu’une fonctorialité limitée (p. 5) ; l’argument de dualité j + j = 2.
- **Ne se transporte pas tel quel** : les cycles évanescents (p. 5-6) ; l’argument de Bertini, qui s’appliquerait aussi aux F-isocristaux convergents, où un isocristal irréductible devient réductible à cause de sa filtration par les pentes (p. 7) ; l’équirépartition, dont l’énoncé cherché échoue pour les isocristaux convergents (p. 7).
- **Ce qu’il a fallu fabriquer** : le théorème de monodromie locale p-adique, résultat profond sur les équations différentielles p-adiques, sans lequel rien ne marche (p. 17).
- `[Inférence]` Le cas confirme le critère du catalogue « la dualité de Fourier passe » et le nuance : ce n’est pas la cohomologie en bloc qui ne passe pas, c’est une technique précise, l’étude des fibres dégénérées, qu’il a suffi de contourner.

## Sources

- K. S. Kedlaya, « Fourier transforms and p-adic “Weil II” », *Compositio Mathematica* 142 (2006), 1426-1450, doi:10.1112/S0010437X06002338 ; [arXiv math/0210149](https://arxiv.org/abs/math/0210149), version 3 : résumé, § 1.1-1.6 (p. 2-8), § 2.5 (p. 16-17), chapitre 4 (p. 25-36), chapitre 6 (p. 40-53), bibliographie (p. 54-58) `[lu]` (rendu des pages par l’outil de lecture, à partir de la copie en cache de l’outil de consultation web). Volume, pages et DOI de la revue relevés par une recherche web, non vérifiés sur la page de l’éditeur.
- G. Laumon, *Publ. Math. IHÉS* 65 (1987), 131-210, doi:10.1007/BF02698937, [Numdam](https://www.numdam.org/item/PMIHES_1987__65__131_0/) `[résumé seulement]` : notice Numdam lue ; contenu connu par Kedlaya, § 1.3.
- P. Deligne, « La conjecture de Weil II », *Publ. Math. IHÉS* 52 (1980) ; N. M. Katz, « L-functions and monodromy », *Adv. Math.* 160 (2001) ; R. Crew 1992, 1998 ; Y. André 2002 ; Z. Mebkhout 1997, 2002 ; Christol et Mebkhout 2001 ; Étesse et Le Stum 1993 ; Huyghe 1995 ; Tsuzuki 1998, 2002 ; Matsuda 2002 ; Faltings 1990 ; Chiarellotto 1998 ; Berthelot 1997 ; Lubkin 1968 `[résumé seulement]`, par la bibliographie et le texte de Kedlaya.
- K. S. Kedlaya, *Weil cohomology in practice*, chapitre 5, « Two approaches to RH for curves » (PDF de la bibliothèque du carnet, 5 p.) `[lu]` : il traite de Bombieri–Stepanov (§ 5.1) et de la seconde preuve de Weil par le théorème de l’indice de Hodge (§ 5.2), pas de Laumon ni de Weil II.
- Catalogue : [cas 8](../../../laboratoire/02_LITERATURE/schema-transportable/jets/00-catalogue-preuves-transportables.md#8-laumon-1987-puis-kedlaya-20022006), premier jet `[résumé seulement]`, dont la référence est confirmée.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "Laumon Fourier"`, `"Kedlaya rigide"` : aucune fiche ne contient les deux mots ; les plus proches (familles 077, 075, 130 sur Fourier ; VP ≠ VNP) sont sans rapport. `"Weil II"` : famille 027 seulement. `"conjectures de Weil"` : la bibliothèque transversale et les familles 032 et 014. `"Deligne"` : la fiche de Riemann, la bibliothèque transversale, des familles de géométrie.
- `mots_sens.py` sur « transporter une preuve de l’hypothèse de Riemann pour les courbes d’une cohomologie à une autre » : la bibliothèque transversale, la [[2 - Constatations du laboratoire/2026-12-01-resolution-riemann-par-releves-theta-iteres|résolution de Riemann]] (lue en entier), la note de concept sur le transport. Sur « transformation de Fourier géométrique et poids de Frobenius » : familles 014, 130, 379, 077, sans rapport direct.
- Lues : la [[2 - Constatations du laboratoire/2026-12-01-resolution-riemann-par-releves-theta-iteres|résolution de Riemann]], qui note la route de Deligne comme « tentative arrêtée » pour Spec ℤ ; la ligne Deligne 1974 de la [[2 - Constatations du laboratoire/2026-11-29-bibliotheque-transversale-des-methodes|bibliothèque transversale]] ; la section du cas 8 du catalogue.
- Bilan : le carnet connaissait le cas par un résumé d’arXiv, sans la structure de la preuve. Le PDF déposé sous le nom de Kedlaya ne couvre pas ce cas ; il complète plutôt la fiche de Riemann.

## Autres questions

**Pourquoi la transformée de Fourier sert-elle à prouver une égalité de poids ?** Parce qu’elle envoie un objet irréductible sur un objet irréductible, et qu’un objet irréductible a un seul poids. La transformée d’un module et celle de son dual ont alors le même poids, et leur accouplement, de poids deux, force ce poids à valoir un.

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-12-01-resolution-riemann-par-releves-theta-iteres|Résolution · Comment imiter sur les entiers l’annulation d’ordre élevé qui prouve l’hypothèse de Riemann sur les corps finis ?]] (compare la voie de la cohomologie p-adique et de la transformation de Fourier à la voie des relèvements thêta pour transporter Riemann depuis les corps finis dans)
- compare : [[2 - Constatations du laboratoire/2026-12-03-resolution-these-de-tate|Résolution · Comment obtenir d'un seul coup le prolongement et l'équation fonctionnelle de toutes les fonctions L de Hecke ?]] (compare le rôle de la transformation de Fourier dans les poids à son rôle dans l'équation fonctionnelle de)
- prolonge : [[2 - Constatations du laboratoire/2026-12-03-resolution-deligne-weil-i|Résolution · Comment connaître la taille exacte des valeurs propres de Frobenius d'une variété sur un corps fini ?]] (prolonge à la pureté générale de Weil II le résultat sur les variétés projectives lisses de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-weil-ii-par-la-transformation-de-fourier.md`](../../../fiches/2026-12-03-resolution-weil-ii-par-la-transformation-de-fourier.md)
