# CYC-0093 · Notes de la direction (transmises à aucun explorateur)

## Origine de la piste

Le cycle CYC-0089 a laissé ouverte l’affirmation C-510 : des horaires qui ne peuplent pas toutes les étiquettes peuvent-ils lever le plafond sur le nombre de points ? Le [cadrage du 8 décembre 2026](../../../fiches/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md) a retenu une transformation (U1). L’auteur du carnet a donné son accord le 8 décembre 2026 : « Oui, ouvre le cycle ».

## Transformation qui ouvre la piste (orientation du 1er décembre 2026)

On lit les horaires comme les points d’un espace métrique fini de type négatif (la distance de Hamming divisée par Q), et un ensemble d’étiquettes sans arc comme deux parties éloignées de cet espace. Sphère d’accueil : géométrie des espaces métriques finis et optimisation (coupe la plus creuse). Fiche de la transformation : le cadrage ci-dessus, section « Les transformations examinées », ligne U1.

## Méthodes pressenties (hors de spec)

**Moyenne sur les potentiels.** Tirer ξ_t ⊂ [r] à chaque position, φ(x) = #{t : x_t ∈ ξ_t}. Pour une étiquette à distance m, φ(d) − φ(a) suit Bin(2m, ½) − m. Donc c_X(R) ≥ Σ_{(a,d) ∈ X} P[Bin(2m, ½) ≥ m + R]. Variante du bibliothécaire H : moitiés équilibrées de l’alphabet. Contrôlée par [sondage exact](../../07_EXPERIMENTS/route-3sat-2026-12-08/sondage_moyenne.py).

**Théorème de structure des métriques de type négatif.** Lee 2005 et Arora 2009, forme de Manurangsi 2018 (théorème 3.7) : deux parties de taille linéaire à distance Ω(Q/√log N). Pour une liste de paires : Arora 2008, théorème 3.1 (ensembles nuls aléatoires). Déductions dans les dossiers [G](../../02_LITERATURE/route-3sat-2026-12-08/G-metriques-de-type-negatif.md) et [H](../../02_LITERATURE/route-3sat-2026-12-08/H-concentration-inverse-et-minrang.md).

**Lemme d’expansion.** Sur une formule dont le graphe d’incidence est expanseur, tout partage équilibré laisse une fraction constante des occurrences hors du groupe de leur clause. Non écrit.

Je ne mets aucune de ces méthodes dans l’énoncé, pour ne pas orienter C. L’énoncé cite seulement les acquis du cycle 89 (ensemble sans cycle, potentiel).

## Pronostic de la direction (non transmis)

[Inférence] Question 1 : la borne par moyenne, avec constantes. Question 2 : c_X(R) ≥ p·#{étiquettes éloignées} dès que R/Q ≤ b/√log N(X), par un théorème cité, constantes non chiffrées ; au-delà, seulement la borne par moyenne, en e^{−κ(R/Q)²Q}, alors que le cube recopié suggère N^{−κ(R/Q)²}. Question 3 : E*_libre ≥ c·n·log log n/√log n sur des formules expansives. Question 4 : la version « à petite mesure » du théorème de structure ; l’écart d’un facteur log log n avec le modèle à étiquettes peuplées.

Points fragiles que j’attends du contradicteur : l’énoncé exact du théorème cité (étalement, points confondus, quantificateurs du théorème 3.1 d’Arora 2008) ; le passage des étiquettes aux occurrences (multiplicité h) ; le lemme d’expansion et l’existence de la famille ; la base (2|X| + 1) du coût ; le cas où peu d’occurrences sont éloignées ; les arrondis de q.

## Ce que le carnet savait déjà (requêtes de la direction avant ouverture)

Voir la section du même nom dans le cadrage du 8 décembre : quatre recherches par les mots, quatre par le sens. Le carnet n’avait ni la moyenne sur les potentiels, ni les métriques de type négatif dans cette route. Lecture du manuscrit par la direction, dans le TeX public : étape 4 de la section 2.7 (horaires, étiquettes portées, multiplicité h, contraintes d’équilibre), proposition « Common counting routine » (coût 2Qr·C_q·(2D+1)^{2τn}·2^{2n/r}), équation « hasse-order » (q = ⌊d_H/Q⌋) et borne deg H ≤ MR ≤ 3nR.

## Plafond et priorité

**Priorité : moyenne.** Motifs : question finie, qui décide si la route quitte le schéma par interpolation ; réponse attendue par un théorème publié et une preuve courte ; vérifiable par calcul exact pour la partie élémentaire. Elle ne vise pas à baisser l’exposant.

**Plafond cumulé : 9 appels d’agents**, dans cet ordre : C, bibliothécaire, A, B, seconde recherche si l’idée de C n’est pas retrouvée, rédacteur, contradicteur, formaliseur, auditeur. Enveloppe : 1,6 à 2,0 millions de tokens, d’après le coût mesuré de CYC-0089 (1,8 million). Aucun appel de réserve au-delà.

**Progrès attendu :** (a) démontré avec constantes ; (b) et (c) démontrés à partir d’un théorème cité relu sur sa source ; (d) nommé. Pièces qui le constateraient : `demonstration`, `experience`, puis `critique` et `audit`.

**Critère d’arrêt.** Arrêter si la relecture sur la source montre que le théorème cité ne s’applique pas à la distance de Hamming normalisée et qu’aucun autre mécanisme ne donne une borne en log N ; ou si la borne par moyenne tombe à l’audit.

**Lectures en PDF seulement.** Lee 2005 et la version de revue d’Arora 2009. Leur téléchargement est à demander à l’auteur du carnet avant d’affirmer un énoncé qui ne serait lu nulle part ailleurs.

## Portée

Locale. Le cycle ne déplace aucune obligation de P contre NP. S’il aboutit, la ligne « Accélérer 3-SAT » du tableau dit que le plancher du schéma par interpolation tient sans étiquettes toutes peuplées, à un facteur log log n près, et la route se tourne vers les schémas hors modèle.
