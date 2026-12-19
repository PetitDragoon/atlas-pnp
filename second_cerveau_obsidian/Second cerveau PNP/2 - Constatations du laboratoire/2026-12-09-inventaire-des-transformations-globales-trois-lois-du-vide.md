---
aliases:
  - "Inventaire des transformations globales · Ce qui n'a jamais été évoqué, et pourquoi c'est vide"
origine: "laboratoire"
releve: "2026-12-09"
source: "fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md"
---

# Inventaire des transformations globales · Ce qui n'a jamais été évoqué, et pourquoi c'est vide

Statut — Inventaire sans cycle, demandé par l'auteur du carnet le 9 décembre 2026, avec pour consigne de chercher les transformations jamais évoquées plutôt que celles qui pourraient marcher. Sept agents Opus en contexte neuf, aux rôles séparés :
- A recense ce qui a été évoqué ;
- B, C et D proposent : B par la face cachée, C sans carnet, D par les gestes des grandes résolutions ;
- E1 et E2 contrôlent l'antériorité sur le web ;
- F contredit.

Synthèse de la direction. Rien n'est inscrit au registre. Les verdicts d'antériorité reposent sur des pages de résumé : aucun PDF n'a été ouvert. « Non trouvée » ne veut jamais dire « nouvelle ».  
Relevé — 2026-12-09  
Mots-clés — inventaire, transformation globale, jamais évoqué, espace négatif, grille MSC 2020, face cachée, hypothèses implicites, geste de Riemann, geste de Perelman, Alpöge, traduction par NP-complétude, structure de P, composition, relativisation, arithmétisation, comptage modulaire, ⊕P, quantificateur existentiel contre somme, Birget–Ol'shanskii–Rips–Sapir, Loeb, Furstenberg, Frobenius, δ-anneaux, opérateurs de Dunkl, théorème de fermeture  
Concepts — transfert, barriere, meta, modele

## Questions et réponses

**Quelles transformations de P contre NP n'ont jamais été évoquées ?** Sept propositions sur trente et une n'ont été trouvées nulle part dans les sources consultées.
- Venues de B : la réécriture de Squier (TC), la monodromie des témoins (TH), les entropies (TK).
- Venues de C : le h-principe (T6), la théorie de Galois différentielle (T10), l'ineffectivité de Roth (T11).
- Venue de D : les opérateurs de Dunkl (D3).

Le contradicteur montre pourtant que ces sept-là sont toutes des traductions d'un seul problème NP-complet, des métaphores, des modèles restreints ou de simples analogies. Le vide n'est pas un oubli : ce qui n'a pas été dit est ce qui ne transporte rien.

**Pourquoi ces transformations échouent-elles toutes, et de quelle façon ?** Elles obéissent à trois lois, constatées sur les trente et une propositions `[Inférence de la direction, d'après F]`.
1. Traduire un problème NP-complet dans une autre branche ne coûte rien et ne transporte rien : l'outil d'arrivée voit une instance, jamais la classe P.
2. Transporter fidèlement la classe P avec sa composition fait relativiser, car le dictionnaire transporte aussi la composition avec un oracle.
3. Arithmétiser, c'est-à-dire faire entrer l'algèbre ou la théorie des nombres, remplace « il existe » par « la somme vaut » : on aboutit au comptage modulaire (⊕P), pas à NP. Trois agents y arrivent indépendamment.

**Que manque-t-il alors, en une phrase ?** L'analogue de la multiplicité dans la preuve de Riemann : une image de la classe P qui ne soit ni une instance, ni une copie fidèle, ni une somme. Il faudrait un dictionnaire volontairement infidèle aux oracles, qui lise la structure locale du calcul comme l'arithmétisation, mais sans remplacer le quantificateur existentiel par une somme. Aucune des trente et une propositions ne le fournit.

## En mots simples

On a cherché les terres jamais visitées, et on en a trouvé. Mais en y débarquant, on s'aperçoit qu'elles sont vides pour une raison précise, pas par oubli.

Il y a trois façons d'emporter P contre NP sur une autre île.
- **Le bagage seul.** On emporte un seul problème difficile. Personne n'a fait certains de ces voyages, parce qu'on arrive sans rien qui serve.
- **Toute la cargaison.** On emporte la classe entière des calculs rapides, avec la façon dont ils s'enchaînent. Mais on emporte du même coup le passager clandestin, l'oracle, et l'île ne peut plus faire la différence.
- **La conversion en monnaie.** On change la cargaison contre la monnaie de l'algèbre. Mais cette monnaie compte, elle ne cherche pas, et on débarque avec une question de parité au lieu d'une question d'existence.

Perelman et Alpöge n'ont pas traduit leur problème. Ils ont trouvé l'unique pièce qui manquait et l'ont fabriquée ailleurs. Pour P contre NP, la pièce qui manque porte maintenant un nom : une façon de voir les calculs rapides qui ne soit ni un seul problème, ni une copie fidèle, ni une somme.

## Ce que le carnet savait déjà

Recherche par le sens (`mots_sens.py --index ~/.cache/second-cerveau/pnp -k 8`), le 9 décembre 2026 :
- « Comment Alpöge et Claude ont démontré l'hypothèse de Riemann, quelle transformation » : la fiche 18, puis [[2 - Constatations du laboratoire/2026-12-01-resolution-riemann-par-releves-theta-iteres|Riemann par relèvements thêta itérés]], Weil II, Navier–Stokes. Fiche lue en entier.
- « Transformations jamais évoquées pour P contre NP, branches des mathématiques absentes » : la bibliothèque transversale des méthodes, la branche de rejeu, les quatre pistes de transformation, [[2 - Constatations du laboratoire/2026-11-29-formes-de-p-contre-np|les douze formes de P contre NP]], le panorama. Aucune carte du vide.
- « Perelman, flot de Ricci, chirurgie, faire évoluer l'objet plutôt que le mesurer » : [[2 - Constatations du laboratoire/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie|Poincaré par le flot de Ricci avec chirurgie]], lue en entier.

Par les mots, « pequalnp » rend [[2 - Constatations du laboratoire/2026-11-29-pequalnp-organisation-du-travail-et-memoire|l'organisation de pequalnp]] : un travail par unités Lean, pas une carte des transformations.

Bilan. Le carnet avait :
- douze formes de P contre NP ;
- trente fiches de résolution ;
- [la carte des transformations et des barrières](../../../laboratoire/02_LITERATURE/transformations-et-barrieres/2026-12-01-carte.md) ;
- le constat que le comptage « ne dit rien de la décision » ;
- le théorème de fermeture manquant ([[2 - Constatations du laboratoire/2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus|quatre blocages relus]]).

Il n'avait ni la carte de ce qui n'a jamais été évoqué, ni le tri des dictionnaires selon ce qu'ils transportent. Les agents ont eux aussi interrogé le carnet : leurs requêtes figurent dans chaque rapport.

## Ce que l'inventaire a trouvé

**Le rivage (agent A).** A recense 58 transformations déjà évoquées :
- 8 équivalences démontrées, dont Birget 2002, Krajíček 2016, la complexité descriptive, la complexité des preuves de Cook et Reckhow, et les gabarits infinis de Bodirsky et Grohe ;
- 2 équivalences partielles, 9 implications, 4 traductions par NP-complétude ;
- le reste : des analogies, des annonces ou des programmes.

Sur la grille MSC 2020, 26 sections sur 63 sont occupées, 20 l'ont été en passant, et 17 sont vides dans les sources consultées : K-théorie, analyse complexe, théorie du potentiel, analyse harmonique euclidienne, entre autres. Des vides existent aussi dans des sections occupées : aucune correspondance de type Furstenberg, rien par les formes automorphes, aucun flot géométrique, ni topos ni o-minimalité.

Le quota de recherche web de A s'est épuisé : douze sections vides n'ont eu aucune requête dédiée, et ce sont les moins sûres.

**Les propositions et leur sort.** Trente et une propositions en tout : 8 de B, 11 de C, 12 de D. Le tableau suit les verdicts d'antériorité de E1 et E2 et la qualification de F.

| Ce que la transformation transporte (F) | Propositions | Antériorité (E1, E2) |
|---|---|---|
| La classe P avec sa composition, en uniforme | TA (groupe des bijections polynomiales), TE (logique douce), TD (corps pseudofini, dans un seul sens), T7 (doctrine de Lawvere) | toutes voisines (Birget 2019, Poizat, Maurel, Otto). Toutes tautologiques ou formelles, donc elles relativisent tant qu'on n'ajoute rien |
| P/poly avec sa composition | T3 (graphe de Cayley de Alt(2ⁿ)), D4 (géométrie de Nielsen) | voisines (Birget 2007 ; Brown 2023) |
| En partie, ou en moyenne | D1 (δ₂ sur ℤ₂), T4 et D6 (Loeb–Furstenberg, convergence de deux agents), T9 (renormalisation) | voisines ; T9 est déjà chez Coppersmith 2006 |
| Une seule instance NP-complète | TB, TC, TH, TK, T1, T2, T5, D7 | T1 publiée (Birget 2002) ; TC, TH, TK non trouvées |
| Métaphore ou modèle restreint | TF, T6, T8, T10, T11, D8, D9, D12, et le flot de D4 | T6, T10, T11 non trouvées |
| Déjà connue | D2 (Smolensky), D5 (restrictions), D9 (Lovász), D10 (magnification) | déjà évoquées |

**Les vérifications de F.**
- Les trois preuves courtes de B tiennent. La bijection τ de TA est fausse telle qu'écrite (contre-exemple par script) et juste après réparation. TD est juste, sans doute déjà connue.
- Les calculs de D sont exacts. Mais le barreau PH de D11 est une tautologie, et l'étape 1 de la route de Barvinok casse pour D7 : connaître le degré de χ_φ est NP-difficile.

**Deux lemmes propres, démontrés par F.**
- Pour TB, le produit de Cauchy des séries formelles garde les ensembles de P si et seulement si Mod_q P = P.
- Pour T5, l'invariant spectral décide SAT par le test « vaut 0 », mais le calculer revient à calculer MAX-SAT ; et son code-barre ne distingue pas les 2-CNF des 3-CNF.

## La face cachée : trois lois du vide

Cette lecture est celle de la direction `[Inférence]`, à partir du tableau de F et des convergences relevées par E1. Elle n'a pas été soumise à un contradicteur.

1. **Loi de la traduction gratuite.** Un dictionnaire qui envoie un problème NP-complet vers un objet d'une autre branche existe presque toujours, puisque tout problème NP-complet en fournit un. L'outil d'arrivée voit alors une instance, jamais la classe P. Huit propositions sur trente et une sont de ce type, et toutes celles de B et de C qui n'ont jamais été évoquées en font partie (TC, TH, TK), ou bien sont des métaphores et des modèles restreints (T6, T10, T11). `[Inférence]` C'est la raison du vide : ces traductions sont trop faciles pour avoir été écrites.
2. **Loi de la copie fidèle.** Un dictionnaire qui transporte la composition polynomiale sans rien perdre transporte aussi la composition avec un oracle (remarque de F). Les quatre propositions qui transportent P en uniforme relativisent toutes. `[Inférence]` C'est la barrière de Baker, Gill et Solovay vue du côté des dictionnaires : une transformation qui peut voir la différence doit être volontairement infidèle aux oracles.
3. **Loi de la monnaie algébrique.** Trois agents, partis de trois endroits, aboutissent au comptage modulaire et pas à NP :
   - les séries formelles de B (TB) ;
   - la dérivation 2-adique de D (D1) ;
   - le p-rang du Frobenius de C (T2).
   
   Les branches dont les outils sont puissants (algèbre, géométrie arithmétique, théorie des nombres) parlent de sommes, de traces et de nombres de points. `[Inférence]` L'arithmétisation, principale technique connue qui soit infidèle aux oracles, remplace « il existe un témoin » par « le nombre de témoins vaut ». La preuve d'Alpöge et Claude vit précisément dans le monde des comptes, ce qui explique pourquoi son geste, copié, mène à ⊕P.

**L'objet manquant.** Les deux lois restantes imposent une condition à toute transformation qui pourrait voir P ≠ NP : elle doit être infidèle aux oracles, et le moyen principal connu de l'être est d'arithmétiser, ce qui convertit l'existence en somme. `[Inférence]` L'objet manquant est donc une façon de lire la structure locale d'un calcul qui garde le quantificateur existentiel. Ce rôle est l'analogue de la multiplicité chez Stepanov. Le carnet nommait déjà le théorème de fermeture manquant ; cet objet en est la condition préalable.

## Suite du 11 décembre 2026 : les trois lois contredites

La passe ciblée du 11 décembre (fiche [[2 - Constatations du laboratoire/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler|L'objet manquant]]) a soumis les trois lois à un contradicteur, L. Aucune ne tient telle qu'écrite plus haut :
- **Loi 1** : elle tient sous une forme plus étroite. Le modèle de la branche d'arrivée se trompe de frontière. Et la phrase « trop faciles pour avoir été écrites » est fausse : quatre de ces traductions sont publiées.
- **Loi 2** : la forme littérale est fausse. La lecture par polynômes de bas degré respecte la composition sans relativiser ; c'est la preuve, et non le dictionnaire, qui doit être infidèle aux oracles.
- **Loi 3** : elle tient sous la forme « sans soustraction, pas d'amplification », démontrée pour les semi-anneaux séparés par peu de chaînes.

L'« objet manquant » était mal posé : le PCP et MIP = NEXP gardent ∃ sans relativiser, mais algébrisent. Le texte ci-dessus est conservé tel quel, pour la trace.

- Familles : transformation, logique · sphère de départ : complexité et algorithmes (la classe P et sa composition) · sphère visée : logique et preuve (quantificateur existentiel, élimination des quantificateurs), algèbre (semi-anneaux idempotents)

## Ce qui reste à faire

- **Lire trois sources en PDF**, avec l'accord de l'auteur pour les télécharger :
  - Beals et Thakur 1998, la source la plus proche de TB ;
  - la version 1 de Brown, Freedman, Lin et Susskind 2023, qui pourrait exclure le flot de Ricci de D4 ;
  - le livre de Poizat, pour la séparation de TD.
- **Lancer une passe ciblée sur l'objet manquant**, avec un contradicteur distinct : existe-t-il une lecture de la structure locale du calcul qui reste existentielle ?
  - Branches où « il existe » est natif : l'élimination des quantificateurs en théorie des modèles, les semi-anneaux idempotents et la déquantification de Maslov, où la limite à température nulle d'un compte est un maximum, et les corps réels clos.
  - Ce sont des pistes de la direction, à faire vérifier avant tout jugement. Les circuits tropicaux (Jukna) existent déjà, comme modèle monotone restreint.
- **Combler les sections MSC vides sans requête dédiée :** 33, 39, 40, 44 à 46, 58, 70, 74, 85, 86 et 97.

## Ce que l'inventaire ne dit pas

- Il ne propose aucune transformation qui ouvre une voie : aucune piste n'est déclarée, rien n'est inscrit au registre.
- Les verdicts d'antériorité reposent sur des pages de résumé et des restitutions du moteur de recherche, sans PDF.
- Les trois lois sont une lecture de la direction, faite sur trente et une propositions écrites par des modèles de la même famille. Elles ne sont pas des théorèmes. La loi 2 est une remarque de F, non démontrée en général.
- Le même modèle a conçu l'inventaire, écrit la synthèse et choisi les questions.

## Provenance et coûts

Coût mesuré : 1 920 145 tokens pour les sept agents, plus 272 912 pour deux bibliothécaires. Le premier a complété les auteurs de 26 notices, le second a identifié 43 citations faites de mémoire. Total : 2 193 057 tokens.

| Agent | Rôle | Tokens |
|---|---|---|
| A | rivage | 328 210 |
| B | face cachée | 357 086 |
| C | sans carnet | 158 021 |
| D | gestes | 311 874 |
| E1 | antériorité de B et C | 262 718 |
| E2 | antériorité de D | 221 569 |
| F | contradicteur | 280 667 |

L'estimation annoncée était de 2,5 à 3 millions. Les agents A, B, C et D ont été interrompus une fois par une limite d'usage, puis repris.

## Pièces

Dossier `laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/` :
- [notes de la direction](../../../laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/notes-direction.md) ;
- [A, le rivage](../../../laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/A-rivage.md) ;
- [B, la face cachée](../../../laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/B-face-cachee.md) ;
- [C, sans carnet](../../../laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/C-sans-carnet.md) ;
- [D, les gestes](../../../laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/D-gestes.md) ;
- [E1, antériorité de B et C](../../../laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/E1-anteriorite-B-C.md) ;
- [E2, antériorité de D](../../../laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/E2-anteriorite-D.md) ;
- [F, le contradicteur](../../../laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/F-contradicteur.md).

## Sources

Citées à travers les rapports de l'inventaire, statuts de lecture dans les registres `memoire/bibliographie-a-integrer/2026-12-09-inventaire-*.csv` :
- Birget 2002 (Birget, Ol'shanskii, Rips et Sapir, fonctions isopérimétriques et NP) ; Birget 2007 et Birget 2019 ;
- Coppersmith 2006 ; Beals 1998 ; Brown 2023 ; Mittmann 2014 ; Bhrushundi 2017 ;
- Krajíček 2011 et Krajíček 2016 ; Book 1974 ; Baker 1975 ; Valiant 1986 ; Toda 1991 ;
- Alpöge 2026 et Morgan 2007, par les fiches de résolution ; Jukna 2012 pour les circuits tropicaux.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-29-formes-de-p-contre-np|Sous quelles formes peut-on poser P contre NP, et que demande chacune de construire ?]] (prolonge les douze formes par la carte de ce qui n'a jamais été évoqué et le tri de ce que chaque dictionnaire transporte, à partir de)
- précise : [[2 - Constatations du laboratoire/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles|Cadrage T1 · une seule structure pour toutes les tailles : structures pseudofinies et degré de réfutation]] (précise que tout dictionnaire qui transporte fidèlement la composition de P relativise, ce qui rejoint le constat sur les reformulations de)
- prolonge : [[2 - Constatations du laboratoire/2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus|Que donne l’échec de la mesure ? Les blocages des quatre routes relus comme des paris à deux issues]] (complète le théorème de fermeture manquant par sa condition préalable, une lecture locale du calcul qui garde l'existence, après)
- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|Blocage · Que doit lire une séparation algébrique pour dire quelque chose d'un calcul sur des bits ?]] (précise que trois arithmétisations indépendantes aboutissent au comptage modulaire, première candidate déjà nommée dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-01-resolution-riemann-par-releves-theta-iteres|Résolution · Comment imiter sur les entiers l’annulation d’ordre élevé qui prouve l’hypothèse de Riemann sur les corps finis ?]] (s'appuie sur le geste de la multiplicité fabriquée ailleurs, décrit dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie|Résolution · Comment reconnaître la sphère de dimension trois en laissant sa géométrie évoluer, quand l’évolution se brise en chemin ?]] (s'appuie sur le geste du flot avec chirurgie, décrit dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md`](../../../fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md)
