---
aliases:
  - "Résolution · Un fluide visqueux parti du repos peut-il voir sa vitesse devenir infinie en temps fini sous une force lisse ?"
origine: "laboratoire"
releve: "2026-12-01"
source: "fiches/2026-12-01-resolution-navier-stokes-explosion-avec-force-lisse.md"
---

# Résolution · Un fluide visqueux parti du repos peut-il voir sa vitesse devenir infinie en temps fini sous une force lisse ?

Statut — Résultat annoncé, lu en partie. Prépublication d’OpenAI du 8 septembre 2026, sans relecture par des pairs annoncée ; introduction, énoncé principal, vue d’ensemble (sections 1 à 3) et section 10 lues par extraction de texte, énoncé Lean du défi lu, preuve Lean non recompilée, le 1er décembre 2026.  
Relevé — 2026-12-01  
Mots-clés — Navier–Stokes incompressible, explosion en temps fini, singularité, énoncés (C) et (D) de Fefferman, problème du millénaire, force lisse à support compact, Euler sans force, Euler forcé, tourbillon auto-similaire anisotrope, impulsions oscillantes, flux moyen de quantité de mouvement, tension de Reynolds, cône de tensions admissibles, Lean, Comparator, construction, transformation, force lue comme résidu, problème d’annulation, concentrer sans dissiper  
Concepts — transfert, modele, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 2)

## Questions et réponses
**Comment fabriquer un écoulement visqueux dont la vitesse devient infinie en un temps fini, alors que la viscosité étale toute concentration et qu’on n’a droit qu’à une poussée extérieure lisse ?** On choisit d’abord l’écoulement, puis on appelle « force » ce qu’il manque pour que l’équation soit satisfaite. Le travail devient un problème d’annulation : rendre ce reste lisse jusqu’à l’instant de l’explosion. Un tourbillon qui se contracte laisse un reste trop grand dans un anneau ; de petites ondes rapides, amplifiées par le cisaillement du tourbillon lui-même, transportent juste la quantité de mouvement qui manque et annulent la partie singulière de ce reste.

**Que démontre le manuscrit d’OpenAI « Finite time blowup for Navier–Stokes » (septembre 2026) ?** Pour toute viscosité positive, il existe une force lisse à support compact en espace et en temps et une solution partie du repos, d’énergie cinétique bornée, dont la vitesse devient non bornée à l’instant 1 (théorème 1.1, p. 1). Le manuscrit en déduit l’alternative (C) de Fefferman sur l’espace entier et, par périodisation, l’alternative (D) sur le tore (corollaire 10.6, p. 125). Un second manuscrit traite à part l’équation d’Euler sans force.

**Quelle hypothèse ne peut-on pas retirer ?** La force. La preuve note qu’elle est non nulle, sinon la vitesse resterait nulle (p. 124). Les alternatives (A) et (B), sans force, ne sont pas traitées : l’explosion de Navier–Stokes sans force reste ouverte d’après ces sources.

## En mots simples

On veut qu’un fluide visqueux, parti immobile, développe en un temps fini une vitesse infinie en un point, alors que son énergie totale reste finie et qu’on ne le pousse que de façon douce. La viscosité étale les concentrations, et toute construction naïve exige une poussée qui devient elle-même brutale au moment critique. L’idée est de renverser la question : choisir le mouvement voulu, puis mesurer la poussée qu’il réclame, et retoucher le mouvement jusqu’à ce que cette poussée reste douce. Un tourbillon qui s’amincit fournit la concentration, mais réclame une poussée trop forte dans une couronne autour de lui. De petites vagues rapides placées dans cette couronne, nourries par le mouvement du tourbillon, redistribuent la quantité de mouvement à l’intérieur du fluide et compensent ce surplus. Des retouches successives font disparaître tous les restes brutaux.

## Ce qui a débloqué

- **Familles** — construction, transformation
- **Sphère de départ** — équations et dynamique (Navier–Stokes incompressible en dimension trois, régularité globale)
- **Transformation** — au lieu de résoudre l’équation pour une force donnée, choisir l’écoulement et lire la force comme son résidu ; la question d’existence devient un problème d’annulation : construire un écoulement qui explose et dont le résidu se prolonge de façon lisse à travers l’instant singulier
- **Sphère d’accueil** — équations et dynamique (problème inverse sur le résidu, ondes de haute fréquence le long d’un écoulement de fond), analyse (moyennes de produits oscillants, développements asymptotiques en échelles)
- **Outil** — profil auto-similaire anisotrope d’un tourbillon qui se contracte ; deux familles d’impulsions oscillantes annulaires dont les produits quadratiques moyens fournissent la tension manquante ; condition de cône de tensions admissibles ; cycle de corrections qui rend le résidu plat à tout ordre ; extérieur exact solution de l’équation de la chaleur radiale — ancrage : « Un tourbillon qui se contracte laisse un reste trop grand dans un anneau ; de petites ondes rapides, amplifiées par le cisaillement du tourbillon lui-même, transportent juste la quantité de mouvement qui manque et annulent la partie singulière de ce reste. »
- **Hypothèse qui rend l’outil applicable** — l’énoncé visé autorise une force lisse non nulle ; la tension requise dans l’anneau se trouve à l’intérieur du cône engendré par les flux des deux familles d’ondes ; le cisaillement du fond amplifie les ondes plus vite que la viscosité ne les amortit au début de chaque impulsion — ancrage : « Les profils sont choisis pour que T soit une combinaison à coefficients strictement positifs de deux directions de flux, le « cône de tensions admissibles » (lemme 4.5, proposition C.3). »
- **Forme d’obstacle levé** — il fallait concentrer l’énergie en un point malgré la dissipation, avec une poussée extérieure qui reste douce jusqu’au bout, alors qu’on savait seulement obtenir l’explosion avec une poussée peu régulière, dans des équations modifiées ou pour des solutions faibles — ancrage : « On veut qu’un fluide visqueux, parti immobile, développe en un temps fini une vitesse infinie en un point, alors que son énergie totale reste finie et qu’on ne le pousse que de façon douce. »
- **Ce que l’outil ne donne pas** — l’explosion sans force, alternatives (A) et (B) ; aucune affirmation sur des données génériques ou stables ; la force est fabriquée par la construction, elle n’est pas donnée à l’avance
- **Rapport aux barrières** — relativisation : sans objet (résultat d’équations aux dérivées partielles, pas une borne inférieure de complexité) ; preuves naturelles : sans objet (idem) ; algébrisation : sans objet (idem)

## Comment la preuve marche

D’après le manuscrit « Finite time blowup for Navier–Stokes » (OpenAI, 166 pages) :

1. **Reformulation, avant toute estimation (section 2, p. 3).** Pour tout écoulement incompressible, on peut définir la force comme le résidu de l’équation. Il reste à « choose a flow that blows up while this residual remains smooth » (p. 3). C’est l’étape où la transformation intervient ; tout le reste est une construction.
2. **Cœur auto-similaire (section 2.1, p. 3–4 ; section 3.1, p. 7–8).** Avec τ = 1 − t, le rayon du cœur décroît comme τ^(1/2) et sa hauteur comme τ^(1/2 − h), avec 0 < h < 1/100. Les vitesses azimutale et axiale croissent comme τ^(−1/2 − h). Le fluide spirale vers l’axe et s’échappe le long de l’axe. L’énergie du cœur est d’ordre τ^(1/2 − 3h) et tend vers zéro (p. 4 et p. 16).
3. **Résidu dans l’anneau (section 2.2, p. 5 ; section 3.2, p. 9–10).** Le raccord entre le cœur et l’extérieur laisse un résidu non borné quand t tend vers 1. Il s’écrit comme la divergence d’une tension T supportée dans un anneau. Les profils sont choisis pour que T soit une combinaison à coefficients strictement positifs de deux directions de flux, le « cône de tensions admissibles » (lemme 4.5, proposition C.3).
4. **Impulsions oscillantes (section 2.2, p. 6 ; section 3.3, p. 11–12).** Une force exponentiellement petite amorce chaque impulsion ; le cisaillement du fond l’amplifie, puis la viscosité l’emporte et elle décroît (lemmes 7.1 et 7.4). L’identité exacte R(u_B + w) = R(u_B) + L(w) + div(w ⊗ w) sépare l’évolution linéaire des ondes du terme quadratique, dont la moyenne annule la tension principale (propositions 7.5 et 9.5). Un tore auxiliaire sépare les supports des impulsions qui se chevauchent (lemme 6.1).
5. **Cycle de corrections (section 3.4, p. 13–15).** Corrections en puissances de q^(2h) du fond (proposition 5.5), puis cycle de quatre opérations qui améliore la décroissance du résidu à chaque passage (proposition 9.6). La somme avec des troncatures de plus en plus étroites rend le résidu plat à tout ordre près du point singulier (théorème 3.1, p. 15).
6. **Localisation et force (section 10, p. 116–124).** L’extérieur résout exactement l’équation de la chaleur radiale, donc n’a pas de résidu. Après troncature, toutes les dérivées du résidu ont une limite quand t tend vers 1 ; le lemme 10.3 prolonge la force au-delà de t = 1, avec un support dans K × [0, 2] (p. 124).
7. **Conclusion (p. 124–126).** Un lemme de comparaison d’énergie (lemme 10.5) force toute solution lisse d’énergie bornée à coïncider avec la solution construite avant t = 1, ce qui contredit l’explosion. Un changement d’échelle donne toute viscosité (10.22). La périodisation de supports disjoints donne le tore (corollaire 10.6).

**Euler sans force, manuscrit séparé.** « Finite time blowup for the Euler equation » (OpenAI, 57 pages) construit une donnée lisse, à support compact et de divergence nulle sur l’espace entier, dont la solution d’Euler sans force a une durée de vie finie ; le gradient de vitesse devient non borné et l’intégrale en temps de la norme du tourbillon diverge (théorème 1.1, p. 1). La preuve ajoute à chaque étage un paquet d’ondes localisé à un écoulement « parent », suit sa phase en coordonnées de particules, et fait du gradient amplifié le cisaillement de l’étage suivant ; la donnée initiale est la limite des étages (section 2, p. 3–4 ; section 6).

**Ce que le manuscrit ne dit pas.** Le manuscrit Navier–Stokes ne fait exécuter aucun calcul au fluide et ne reprend pas l’idée d’un fluide qui simule une machine ; il cite le travail de Tao seulement pour l’équation moyennée (p. 2). Il ne mentionne ni assistance numérique ni Lean. [Inférence] Le mécanisme est donc distinct de celui de la famille 376 : là, la force code un programme ; ici, elle est le reste d’une construction analytique d’annulation.

**Vérification.** Le dépôt Lean `openai/NavierStokesAndEuler` (créé le 8 septembre 2026, dernier envoi le 10 septembre) déclare zéro `sorry` et les seuls axiomes `propext`, `Classical.choice`, `Quot.sound` pour `navier_stokes_breakdown_R3`, `navier_stokes_breakdown_periodic` et deux énoncés Euler (fichier `formalization.yaml`). Les énoncés de référence du contrôle par Comparator sont adaptés de la formalisation du problème par Formal Conjectures (Google DeepMind), écrite avant ce travail. J’ai lu ce fichier de défi : il reprend les conditions (4) à (7) et (8) à (11) de Fefferman, avec la pression périodique de l’erratum. Le même fichier `formalization.yaml` qualifie la relecture d’« self-assessed ». La formalisation a été produite par un modèle (GPT-6 Astra) selon la page d’OpenAI. La fidélité de l’énoncé formel au problème de Clay et la lecture humaine de l’argument analytique restaient, selon la page de RITS, un travail en cours de la communauté.

**Désaccord sur ce qui est démontré.** Les manuscrits tranchent : OpenAI démontre l’explosion de Navier–Stokes **avec** force lisse, sur l’espace entier (C) et sur le tore (D), et l’explosion d’Euler **sans** force sur l’espace entier. Alpöge et Buckmaster démontrent l’explosion d’Euler **avec** force lisse jusqu’à l’instant d’explosion inclus, dans un tore solide fixé (leur théorème 1.1, p. 2). Navier–Stokes sans force, alternatives (A) et (B), n’est traité par personne dans ces sources. Selon Fefferman, la preuve d’une seule des quatre alternatives suffit (p. 2). La page d’OpenAI décrit aussi des groupes d’agents chargés de variantes A, B, C, D ; cette description ne change pas l’énoncé des manuscrits.

**Crédit et données, sans prendre parti.** Buckmaster écrit qu’Alpöge et lui ont obtenu le 15 août 2026 l’explosion avec force lisse pour Boussinesq et Euler, vérifiée en Lean le 22 août, et qu’ils annoncent sans la publier une explosion pour Navier–Stokes hypodissipatif dont la vérification Lean n’est pas finie (déclaration, p. 1). Il attribue l’idée du programme à Córdoba et Martínez-Zoroa (p. 1). Il rapporte un appel du 6 septembre avec Bubeck, deux propositions de publication qu’il a refusées, et une question sur l’entraînement restée sans réponse (p. 2–3) ; il précise ne pas avoir vu la preuve d’OpenAI et n’accuser personne (p. 4). Bubeck juge cette présentation fausse et dit n’avoir pas demandé le retrait d’Alpöge (rapporté par RITS). La page d’OpenAI reconnaît la priorité d’Alpöge et Buckmaster sur Euler forcé. Elle affirme, après une enquête ajoutée le 10 septembre, que les requêtes de Buckmaster dans Codex n’ont pu influencer le système, y compris par l’entraînement ; RITS cite une formulation antérieure selon laquelle OpenAI ne pouvait pas exclure un effet de données dépersonnalisées.

## Travaux antérieurs employés

Liste établie d’après les 22 références du manuscrit sur le fluide visqueux (p. 165–166), les rapprochements faits par ses auteurs au § 1.1 (p. 2–3) et les renvois dans la démonstration du lemme 10.5 et dans la conclusion du § 10 (p. 122–126). [Manuscrit, bibliographie](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=165)

**Énoncé et estimation invoqués dans la démonstration**

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Fefferman, *Existence and smoothness of the Navier–Stokes equation* | 2006 | Énoncé de référence [13]. La fin de la section 10 vérifie les conditions de l’alternative (C) sur l’espace entier, puis celles de (D) après périodisation. | à verser |
| Stein, *Singular Integrals and Differentiability Properties of Functions* | 1970 | Dans le lemme 10.5, la bornitude des transformées de Riesz dans les espaces de puissance intégrable permet d’estimer la pression au bord d’une boule qui s’agrandit (p. 122, réf. [20], équation 10.18). | à verser |

**Précédents techniques cités par les auteurs au § 1.1**

Le manuscrit rapproche les travaux suivants de trois étapes de sa construction. Il décrit ensuite ses propres estimations pour l’amplification des ondes, la tension qu’elles produisent et la régularité de la force.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Lifschitz et Hameiri, *Local stability conditions in fluid dynamics* | 1991 | Précédent [17] pour suivre la direction et la polarisation d’une onde le long d’un écoulement de fond. | à verser |
| Friedlander et Vishik, *Instability criteria for the flow of an inviscid incompressible fluid* | 1991 | Autre antécédent [14] du transport des vecteurs d’onde et des polarisations par l’écoulement de fond. | à verser |
| Craik et Criminale, *Evolution of wavelike disturbances in shear flows* | 1986 | Sur un fond affine, l’interaction quadratique d’une onde avec elle-même s’annule, ce qui donne une onde exacte d’amplitude finie [9]. | à verser |
| Leibovich et Stewartson, *A sufficient condition for the instability of columnar vortices* | 1983 | Critère d’instabilité centrifuge d’un tourbillon en colonne, cité comme précédent pour la croissance des ondes [15]. | à verser |
| Billant et Gallaire, *Generalized Rayleigh criterion for non-axisymmetric centrifugal instabilities* | 2005 | Précédent [2] pour les instabilités centrifuges qui brisent la symétrie autour de l’axe. | à verser |
| Billant et Gallaire, *A unified criterion for the centrifugal instabilities of vortices and swirling jets* | 2013 | Précédent [3] pour l’instabilité centrifuge des tourbillons et des jets en rotation. | à verser |
| Singh et Sridhar, *Plane shearing waves of arbitrary form* | 2017 | Les solutions exactes décrivent des ondes en présence à la fois de cisaillement et de viscosité [19]. | à verser |
| Daneri et Székelyhidi, *Non-uniqueness and h-principle for Hölder-continuous weak solutions of the Euler equations* | 2017 | Précédent [10] pour réaliser par des oscillations une tension prescrite. Dans le manuscrit, c’est le flux moyen des impulsions qui réalise la tension de l’anneau. | à verser |
| Córdoba et Martínez-Zoroa, *Blow-up for the incompressible 3D-Euler equations with uniform force* | 2023 | L’étirement aux grandes échelles amplifie des couches tourbillonnaires plus fines sous une force de régularité limitée [6]. | à verser |
| Córdoba, Martínez-Zoroa et Zheng, *Finite time blow-up for the hypodissipative Navier Stokes equations with a force* | 2026 | Transposent cette amplification au cas d’une dissipation d’ordre plus faible, en contrôlant la régularité de la force [8]. | à verser |
| Córdoba et Martínez-Zoroa, *Finite time singularities of smooth solutions for the 2D incompressible porous media (IPM) equation with a smooth source* | 2024 | Des approximations d’ordre croissant gardent bornée chaque dérivée spatiale de la source dans un modèle de milieu poreux [7]. | à verser |

## Ce qui avait échoué avant

- **Solutions faibles de Leray (1934).** Solutions globales d’énergie finie, mais la régularité pour des données lisses est restée ouverte (manuscrit, p. 2). Tentative arrêtée.
- **Critères de régularité.** Caffarelli, Kohn et Nirenberg bornent l’ensemble singulier d’une solution faible convenable, sans exclure des singularités isolées ; Escauriaza, Seregin et Šverák donnent la régularité sous une norme critique L∞L³ bornée, pour le problème sans force (manuscrit, p. 2). Ce sont des contraintes sur une explosion, pas des preuves d’impossibilité.
- **Régularité pour données petites ou temps court.** Connue en dimension trois (Fefferman, p. 2). Tentative arrêtée pour des données quelconques.
- **Équation moyennée de Tao (2014-2016).** Explosion pour une équation qui garde l’identité d’énergie ; l’article en conclut qu’une preuve de régularité doit utiliser une structure plus fine que les estimations d’analyse harmonique et l’identité d’énergie (résumé arXiv). C’est une impossibilité démontrée pour une classe de preuves de régularité. Le programme proposé pour passer à la vraie équation, par un fluide qui simulerait une machine auto-réplicante, n’avait pas abouti `[de mémoire]` ; tentative arrêtée, non réfutée.
- **Non-unicité.** Buckmaster et Vicol pour les solutions faibles d’énergie finie ; Albritton, Brué et Colombo pour des solutions de Leray–Hopf convenables issues du repos, avec une force dans L¹L² singulière à l’instant initial (manuscrit, p. 2). Ces résultats ne donnent pas d’explosion d’une solution lisse.
- **Explosions d’Euler.** Elgindi en régularité C^(1,α) ; Chen et Hou pour des données lisses dans un cylindre à paroi, avec estimations numériques rigoureuses (manuscrit Euler d’OpenAI, p. 1–2 ; résumé arXiv) ; Córdoba et Martínez-Zoroa pour Euler forcé avec une force seulement C^(1,1/2−ε), puis avec Zheng pour Navier–Stokes hypodissipatif (manuscrit Navier–Stokes, p. 2). Tentatives arrêtées par la régularité de la donnée ou de la force, ou par la présence d’une paroi.

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 2).** Dans « Forme d'obstacle levé », « concentrer l'énergie en un point » est inexact. Ce qui devient non borné, c'est la vitesse, dans un cœur qui se resserre vers l'axe. L'énergie du cœur, elle, est d'ordre τ^(1/2 − 3h) et tend vers zéro (étape 2 ci-dessus ; manuscrit, p. 4 et p. 16). Lire : il fallait faire croître la vitesse sans borne dans une région qui rétrécit, malgré la dissipation, avec une poussée extérieure qui reste douce jusqu'au bout. La même réserve vaut pour « vitesse infinie en un point », dans « En mots simples » : la vitesse devient non bornée à l'instant 1 (théorème 1.1, p. 1).

## Sources

- OpenAI, « Finite time blowup for Navier–Stokes », 8 septembre 2026, https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf, sections 1 à 3 (p. 1–16) et section 10 (p. 116–126) `[lu]` (extraction de texte) ; sections 4 à 9 et annexes non lues.
- OpenAI, « Finite time blowup for the Euler equation », 8 septembre 2026, https://cdn.openai.com/pdf/315b36cd-ec98-4023-8342-93345194ece1/euler.pdf, p. 1–4 `[lu]` (extraction de texte) ; reste non lu.
- Dépôt Lean https://github.com/openai/NavierStokesAndEuler : `README.md`, `formalization.yaml`, `ComparatorChallenges/NavierStokes.lean` et ses fichiers JSON `[lu]` ; preuves non lues, non recompilées.
- OpenAI, « Navier–Stokes solution », https://openai.com/index/navier-stokes-solution/, sections « The result », « How we found the proof », « Concurrent work » `[lu]` (extraits obtenus par un outil de lecture automatique).
- RITS, NYU Shanghai, « OpenAI Navier–Stokes proof credit dispute », https://rits.shanghai.nyu.edu/ai/openai-navier-stokes-proof-credit-dispute/ `[résumé seulement]` (lu par un outil de résumé ; l’article se dit lui-même en partie rédigé par une IA).
- T. Buckmaster, déclaration du 8 septembre 2026, https://cims.nyu.edu/~tristanb/statement.pdf, p. 1–4 `[lu]` (extraction de texte).
- L. Alpöge et T. Buckmaster, « Blowup for the Euler equations with smooth forcing », https://cims.nyu.edu/~tristanb/euler.pdf, résumé et p. 1–3, théorème 1.1 `[lu]` (extraction de texte) ; prépublications Boussinesq et milieux poreux `[de mémoire]`, non lues.
- C. L. Fefferman, « Existence and smoothness of the Navier–Stokes equation », Clay Mathematics Institute, https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf, p. 1–2 `[lu]` (extraction de texte).
- T. Tao, « Finite time blowup for an averaged three-dimensional Navier–Stokes equation », arXiv:1402.0290 `[résumé seulement]` ; programme du fluide-machine `[de mémoire]`.
- J. Chen et T. Y. Hou, « Stable nearly self-similar blowup of the 2D Boussinesq and 3D Euler equations with smooth data I », arXiv:2210.07191 `[résumé seulement]`.
- Leray 1934, Caffarelli–Kohn–Nirenberg, Escauriaza–Seregin–Šverák, Buckmaster–Vicol, Albritton–Brué–Colombo, Córdoba–Martínez-Zoroa, Elgindi `[résumé seulement]`, par l’introduction des deux manuscrits d’OpenAI.

## Ce que le carnet savait déjà

Requêtes du 1er décembre 2026, depuis la racine du projet :

- `memoire.py mots "Navier Stokes explosion"` : aucune fiche ne contient tous les mots ; en tête, [[3 - Veille OpenAI Math/openai-math-376|famille 376]], puis [[3 - Veille OpenAI Math/openai-math-371|famille 371]] (explosion stable pour Schrödinger sur un tore) et [[3 - Veille OpenAI Math/openai-math-362|famille 362]] (régularité globale de Vlasov–Maxwell).
- `memoire.py mots "Euler fluide"` : la famille 376 et des fiches sans rapport (indicatrice d’Euler).
- `memoire.py sens "Comment fabriquer une concentration d'énergie qui ne se dissipe pas dans un fluide visqueux ?"` et `memoire.py sens "un fluide peut-il simuler une machine de calcul ?"` : aucune correspondance.
- `mots_sens.py` sur l’index du second cerveau, « explosion en temps fini d’un fluide incompressible, Navier–Stokes ou Euler » : familles 376, 371, 362 en tête ; « un écoulement de fluide qui exécute un calcul ou simule une machine » : famille 376 en tête, puis la famille 103 et des fiches sans rapport.
- Recherche du mot « Navier » dans `fiches/`, `laboratoire/02_LITERATURE/` et `memoire/` : seules la famille 376, sa page publiable, le catalogue de la veille et le lot 2 des preuves d’absence le citent.

Fiches lues en entier : familles 376, 371 et 362. Le carnet ignorait l’annonce du 8 septembre 2026, les deux manuscrits d’OpenAI, le dépôt Lean et les prépublications d’Alpöge et Buckmaster. Il connaissait par la famille 376 des écoulements visqueux forcés, issus du repos et restant lisses, dont la force code un programme ; la régularité pour des données quelconques y était notée comme une autre question. La famille 371 documente une explosion auto-similaire stable pour une autre équation dispersive, et la famille 362 une régularité globale obtenue par un argument de bilan.

## Autres questions

**Comment la vitesse d’un fluide parti du repos peut-elle croître sans borne alors que son énergie reste bornée et que la poussée extérieure reste lisse ?** Le tourbillon se resserre et sa vitesse augmente, même si l’énergie de son cœur tend vers zéro. Dans la couronne qui l’entoure, des ondes transportent la quantité de mouvement nécessaire pour compenser la partie singulière de la poussée. Des corrections successives rendent cette poussée lisse jusqu’à l’instant critique.

## Liaisons

- compare : [[3 - Veille OpenAI Math/openai-math-376|Famille 376 · Quand un écoulement visqueux exécute un programme]] (compare une explosion où la force est le reste d’une construction analytique aux écoulements forcés dont la force code un programme dans)
- compare : [[3 - Veille OpenAI Math/openai-math-371|Famille 371 · Une singularité stable pour l’équation de Schrödinger sur un tore]] (rapproche l’explosion auto-similaire de Navier–Stokes forcé de l’explosion auto-similaire stable de Schrödinger sur un tore décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-01-resolution-navier-stokes-explosion-avec-force-lisse.md`](../../../fiches/2026-12-01-resolution-navier-stokes-explosion-avec-force-lisse.md)
