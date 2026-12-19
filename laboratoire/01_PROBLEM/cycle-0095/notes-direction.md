# CYC-0095 · Notes de la direction (transmises à aucun explorateur)

## Origine de la piste

Les cycles CYC-0089 et CYC-0093 ont démontré le plancher du schéma par horaires du manuscrit d’octobre. Le [cadrage du 9 décembre 2026](../../../fiches/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n.md) constate que ce schéma est un sous-modèle du modèle publié de Dias et Lima, où le meilleur plancher connu n’est que 2^{Ω(√n)}, et où la question est ouverte dans les deux sens. L’auteur du carnet a donné son accord le 9 décembre 2026 : « Oui, ouvre le cycle ».

## Transformations qui ouvrent la piste (orientation du 1er décembre 2026)

- **X1.** Lire les formes de remplacement comme une matrice de polynômes qui vaut l’identité en zéro, et les lignes de mesure comme ce qui la sépare, en chaque point, d’une matrice à motif imposé. Sphère d’accueil : algèbre (forme de Smith locale, rigidité matricielle).
- **X2.** Lire l’existence d’un schéma comme l’absence d’un certificat dual : des mots du dual d’un code de Reed–Solomon, couplés en chaque point par les espaces permis. Sphère d’accueil : information (codes), algèbre linéaire.

Fiche des transformations : le cadrage ci-dessus, section « Les transformations examinées ».

## Méthodes pressenties (hors de spec)

**Chute de rang.** Pour k occurrences de variables distinctes, N(T) = matrice k × k de leurs coefficients sur ces variables ; N(0) = I, deg det N ≤ kR ; si rang N(t) ≤ ρ alors (T − t)^{k−ρ} divise det N. D’où Σ_t (k − mauvais(t) − ρ_t) ≤ kR (retouche du bibliothécaire D : mauvais(t) compte les clauses de la famille dont le groupe contient une variable de la famille). Version avec Λ : produit de déterminants de familles disjointes, qui généralise le lemme 6.2. Absorption à d lignes : au plus kR/(k − d) points. Sondage exact : [programme](../../07_EXPERIMENTS/route-3sat-2026-12-09/sondage_chute_de_rang.py).

**Plancher général par famille aléatoire.** Sur 𝓕(λ₀), avec le lemme de mélange : (nombre de lignes) × (taille des groupes) ≳ n, donc 2^{Ω(√n)}. Limite : les coefficients qui restent dans le groupe de la clause sont traités comme arbitraires.

**Critère dual.** Pour des groupes et des lignes fixés, l’existence de P_o est un système linéaire ; elle équivaut à l’absence de (λ_t) avec λ_t orthogonal à l’espace permis en t, Σ_t t^j λ_t = 0 pour j = 1..R, et (Σ_t λ_t)_v ≠ 0. Calculable exactement sur de petits cas ; la minimisation sur les espaces de mesure est la partie difficile.

**Deux essais de construction du lead, qui échouent.** Mesures polynomiales en T : on retombe sur le minrang des cycles 89 et 93. Variables codées par des bits, groupes qui oublient des bits : le degré dépasse le nombre de points.

Je ne mets aucune de ces méthodes dans l’énoncé. L’énoncé cite la borne à une ligne de Dias et Lima (mineur 2 × 2), qui est publiée.

## Pronostic de la direction (non transmis)

[Inférence] Question 1 : absorption à d lignes en kR/(k − d) points, et l’inégalité sur les familles. Question 2 : 2^{Ω(√n)} sur 𝓕(λ₀), pas mieux ; l’argument s’arrête parce que le rang en un point ignore que les cases libres sont polynomiales. Question 3 : le schéma par horaires est dans le modèle ; son ρ_t est au plus r·h·c, peut-être strictement moins ; le plancher des cycles 89 et 93 est un plancher du compte du manuscrit, et son transport à ρ_t n’est pas acquis. Question 4 : je ne sais pas ; c’est la question dont l’issue est ouverte. Question 5 : probablement l’obstacle nommé, sans construction.

Points fragiles que j’attends du contradicteur : la définition exacte de « absorber » ; le rôle de Λ et des points non entiers ; le cas des occurrences d’une même variable ; le passage des coordonnées auxiliaires aux variables pour le schéma par horaires ; la certification du minimum dans les petits cas (recherche sur des sous-espaces) ; le corps (ℚ contre un corps fini dans les calculs).

## Ce que le carnet savait déjà (requêtes de la direction avant ouverture)

Voir la section du même nom dans le cadrage du 9 décembre : quatre recherches par les mots, quatre par le sens. Le carnet avait le modèle de Dias et Lima en résumé. Lecture de la direction sur les sources, le 9 décembre, sans outil qui résume : Dias 2026, définition 5.1, sections 5.1 et 5.2, lemmes 6.1 et 6.2, théorèmes 7.1 à 8.3, section 9 (formules contrôlées sur le balisage mathématique de la page) ; manuscrit d’OpenAI, section 2.7, étapes 3 et 4.

## Plafond et priorité

**Priorité : moyenne.** Motifs : question finie, posée dans un modèle publié, dont deux points sont déclarés ouverts par les auteurs ; réponse vérifiable par preuve courte et calcul exact ; issue possible dans les deux sens.

**Plafond cumulé : 9 appels d’agents**, dans cet ordre : C, bibliothécaire, A, B, seconde recherche si l’idée de C n’est pas retrouvée, rédacteur, contradicteur, formaliseur, auditeur. Enveloppe : 2,0 à 2,3 millions de tokens, d’après le coût mesuré de CYC-0093 (2,08 millions). Aucun appel de réserve au-delà.

**Progrès attendu :** (a) et (c) démontrés ; (b) démontré avec ce qui arrête l’argument ; la question 4 calculée et certifiée ; (d) nommé. Pièces : `demonstration`, `experience`, puis `critique` et `audit`.

**Critère d’arrêt.** Arrêter si l’antériorité contient déjà l’absorption à plusieurs lignes et le plancher général au-delà de √n ; ou si l’inégalité de chute de rang tombe à l’audit.

## Portée

Locale. Le cycle ne déplace aucune obligation de P contre NP. S’il montre que le modèle général fait strictement mieux que le schéma par horaires sur de petits cas, la route ouvre un cycle de construction. S’il oriente vers un plancher, la route se tourne vers la contraction.
