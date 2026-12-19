# Chantier 1 · Format des fiches et qualité des questions-réponses (11 décembre 2026)

Agent « Format », un seul intervenant, sans relecture séparée. Périmètre : les 219 fiches de premier niveau `fiches/*.md` pour les missions 1 et 2, plus les 375 fiches `fiches/openai-math-*/README.md` pour l'échantillon de la mission 3. Aucune écriture dans `memoire/` (index, relations, bibliographie), dans `laboratoire/04_HYPOTHESES/` ni dans un fichier en lecture seule. Ni `memoire.py indexer`, ni `mettre_a_jour.sh`, ni git. Les index par les mots et par le sens ne voient donc pas encore ces modifications : la direction lancera `python3 -B memoire.py indexer` quand elle le jugera bon.

Sauvegardes avant modification : `.sauvegardes/2026-12-11-chantier1-format/` (27 copies, une par fiche modifiée).

Contrôle bibliographique (`verifier_bibliographie.py`) : aucune citation manquante dans ce rapport. Sur les 27 fiches modifiées, on compte 14 citations manquantes, exactement comme dans leurs sauvegardes : aucune n'a été introduite par cette passe. Ces 14 manques sont antérieurs à la passe et se trouvent surtout dans la fiche de blocage du 11 décembre sur n^{2/3} (Concini 1980, Bruns 1988, Bocci 2016, Kumar 2020, Kivva 2021, Ramya 2020, etc.).

## État avant et après

| Contrôle sur `fiches/*.md` (219 fiches) | Avant (11 déc., 16 h 24) | Après (11 déc., 16 h 35) |
|---|---|---|
| `verifier_repasse.py --format` : fiches en échec | 26 | 2 (les deux fiches verrouillées) |
| `verifier_repasse.py` complet : fiches en échec | 53 | 51 |
| dont échec dû seulement à R1 | 27 | 49 |

Les 22 fiches corrigées qui n'avaient pas de ligne « Repasse — » passent maintenant dans la colonne « seulement R1 », ce qui explique la hausse de 27 à 49.

## Mission 1 : fiches modifiées, une ligne par modification

Les modifications ne touchent que les lignes d'annotation (familles, sphères, ancrages, rapport aux barrières, mots-clés), sauf deux déplacements de question (R2) et une section « En mots simples » ajoutée (R7). Aucun énoncé, chiffre, preuve ni référence n'a changé. La comparaison avec la sauvegarde ne montre que ces lignes.

**R10 · ancrages introuvables (5 fiches).** Dans chaque cas, la citation d'origine venait de la source et non de la fiche. Je l'ai remplacée par une phrase exacte du corps qui porte la même idée.
- `2026-12-03-resolution-deligne-weil-i.md` : Outil, ancrage sur la phrase de l'étape 7 sur la perte fixe et les puissances k-ièmes (l'astuce de Rankin) au lieu de la citation de Deligne ; la mention « (p. 283) » de l'ancienne citation est retirée.
- `2026-12-03-resolution-lemme-de-commutation-par-codage.md` : Outil, l'ancrage avec « […] » est remplacé par le passage continu de la question 2 (« encodant chaque mauvaise restriction, de façon injective, … »).
- `2026-12-03-resolution-nombres-premiers-sans-zeros.md` : Outil, la citation anglaise d'Erdős est remplacée par la phrase de la question 2 sur les intervalles (x, x(1+c)).
- `2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md` : Forme d'obstacle levé, la citation commence maintenant à « technique… » (la majuscule de « La » empêchait la correspondance).
- `2026-12-03-resolution-these-de-tate.md` : Outil, la citation anglaise du résumé est remplacée par « L'outil est une formule de Poisson que Tate appelle le théorème de Riemann–Roch ».

**R2 · quatre questions (2 fiches).** La quatrième question a été déplacée telle quelle dans une section « Questions complémentaires » placée juste après « Questions et réponses ».
- `2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md` : déplacement de « Le critère est-il réfuté pour autant ? ».
- `2026-12-04-corbeaux-les-manques-des-blocages-face-au-catalogue.md` : déplacement de « Le corbeau de la longueur 49 était-il neuf ? ».

**R4 et R9 · familles, sphères et barrières (17 fiches).**
- `2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes.md` : familles ramenées à « invariants, géométrisation » ; « combinatoire » ajouté aux mots-clés.
- `2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md` : familles ramenées à « combinatoire, spectral » (« réduction » figure déjà dans les mots-clés, « réduction CL ») ; sphère d'accueil récrite « combinatoire et graphes (…), information (en appui, codes : …) ».
- `2026-12-04-la-masse-garantie-par-c-133-tend-vers-zero.md` : familles « transformation, combinatoire » ; « probabilités » ajouté aux mots-clés ; sphère de départ « complexité et algorithmes (…) » ; ancrage de l'Outil remplacé par la formule exacte du tableau de résultats ; preuves naturelles : « non analysé (`[Inférence]` …) ».
- `2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes.md` : familles « transformation, combinatoire » (« analyse de Fourier » hors vocabulaire, déjà dans les mots-clés) ; sphère de départ « complexité et algorithmes (…) » ; preuves naturelles : « non analysé (`[Inférence]` …) ».
- `2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif.md` : sphère de départ « complexité et algorithmes (complexité des circuits : négations, monotonie) » ; preuves naturelles : « non analysé (`[Inférence]` …) ».
- `2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np.md` : familles « transformation, logique » (« vérification » hors vocabulaire) ; sphère de départ « complexité et algorithmes (circuits généraux ; 3-coloration) » ; preuves naturelles : « non analysé (`[Inférence]` …) ».
- `2026-12-06-recablage-des-portes-et-test-de-densite-sur-la-sphere.md` : familles « combinatoire, probabilités » ; « transformation » ajouté aux mots-clés ; sphère de départ « complexité et algorithmes (…) » ; preuves naturelles : « non analysé (`[Inférence]` …) ».
- `2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit.md` : familles « transformation, algébrisation » (« comptage modulo p » déjà dans les mots-clés) ; sphère de départ « complexité et algorithmes (complexité algébrique : …) » ; le rapport aux barrières en texte libre devient « relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé (heuristique marquée comme telle : … ) ». Le texte d'origine est conservé mot pour mot dans la parenthèse.
- `2026-12-07-test-de-la-conjecture-h-aux-tailles-accessibles.md` : familles « combinatoire, probabilités » ; sphère de départ « complexité et algorithmes (…) » ; barrières « sans objet » pour les trois, avec la précision « (pour une expérience) ».
- `2026-12-08-blocage-grouper-les-requetes-du-rejeu.md` : familles « transformation, algébrisation » ; sphère de départ entourée de « complexité et algorithmes (…) » ; barrières « sans objet » pour les trois, avec le texte d'origine en parenthèse.
- `2026-12-08-cadrage-c496-la-borne-d-openai-au-dela-du-degre-n.md` : familles « transformation, algébrisation » ; sphère de départ entourée de « complexité et algorithmes (…) ».
- `2026-12-11-la-borne-d-etirement-au-dela-du-degre-n.md` : mêmes deux corrections (fiche modifiée à 15 h 19, avant l'heure limite).
- `2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises.md` : familles « transformation, algébrisation » (« transfert » hors vocabulaire) ; « décomposition » ajouté aux mots-clés ; sphère de départ « complexité et algorithmes (complexité des preuves) ».
- `2026-12-06-veille-rumeur-p-egale-bqp-et-alerte-nsa.md` : ligne ajoutée dans « Ce qui touche le carnet » : « Familles : réduction », départ et visée « complexité et algorithmes ».
- `2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md` : ligne ajoutée en fin de « Ce qui manquait » : « Familles : compacité et limite, logique », visée « logique et preuve (structures pseudofinies, …) ».
- `2026-12-08-blocage-relever-les-pas-vers-les-couleurs.md` : ligne ajoutée en fin de « Ce qui débloquerait » : « Familles : probabilités, construction », visée « probabilités (colorations finiment dépendantes, mesures signées) ».
- `2026-12-07-clique-negations-a380-et-kardes.md` : ligne ajoutée en fin de « La transformation » : « Familles : réduction, combinatoire » ; section « En mots simples » ajoutée (six phrases, tirées de « La transformation » et de « Comparaisons »), qui règle aussi R7.

Les quatre lignes de familles ajoutées de toutes pièces (veille, cadrage T1, relever les pas, clique) portent la marque « `[Inférence]` annotation de forme du 11 décembre 2026 (chantier 1), tirée de cette section ». Elles sont une lecture de l'agent Format, à valider par la direction.

**Choix de valeur pour R9.** La liste permise est `échappe`, `soumis`, `non analysé`, `sans objet` : il n'existe pas de valeur « non examinée ». Quand la fiche donnait une `[Inférence]` sans conclusion sourcée, j'ai écrit « non analysé » et gardé l'inférence entière entre parenthèses. Deux cas mériteraient que la direction tranche entre « non analysé » et « échappe » avec une source : le recâblage (l'inférence s'appuie sur Razborov 1997) et la branche de rejeu (l'heuristique sur l'algébrisation).

**Reformulations de la mission 3 (3 fiches, voir plus bas).** `2026-11-29-glace-couverture-des-720-profils.md`, `2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee.md`, `2026-11-28-quatre-regles-et-deux-lampes-communes.md` : une question reformulée dans chacune.

Au total : 27 fiches modifiées, 24 pour la forme et 3 pour les questions.

## Cas de vocabulaire manquant (rien n'a été ajouté à `familles-methodes.md`)

| Terme employé dans la fiche | Fiches | Entrée retenue | Remarque |
|---|---|---|---|
| comptage modulaire | branche de rejeu, grouper les requêtes, cadrage C-496, borne d'étirement | algébrisation | lecture d'un compte modulo p comme représentant polynomial ; terme déjà présent dans les mots-clés |
| traitement par lots | grouper les requêtes | aucune (retiré des familles) | déjà dans les mots-clés |
| borne de ressources | cadrage C-496, borne d'étirement | aucune (retiré) | aucune famille ne décrit un budget de ressources |
| vérification | tranche de clique | logique | formalisation et preuve vérifiée par machine |
| analyse de Fourier | profil sous la boule | spectral, la plus proche, mais non retenue faute de place (deux familles au plus) | déjà dans les mots-clés |
| combinatoire analytique ; probabilités (concentration) | recâblage | combinatoire ; probabilités | « concentration » est déjà dans les mots-clés |
| expérience ; échantillonnage | test de la conjecture H | aucune ; probabilités | aucune famille pour une expérience |
| transfert | pont vers Tseitin | transformation | |
| complexité ; complexité des circuits ; complexité algébrique ; complexité des preuves ; « le rejeu d'OpenAI » (sphères) | 9 fiches | complexité et algorithmes (précision d'origine entre parenthèses) | |

**Limite du contrôle, à signaler à la direction.** Le contrôle retire les parenthèses dans une sphère, mais pas dans une famille. Écrire « probabilités (concentration) » échoue donc, et la consigne « garder la précision entre parenthèses » ne peut pas s'appliquer aux familles sans changer `verifier_repasse.py`. J'ai donc placé la famille écartée dans les mots-clés quand elle n'y était pas, ce que la repasse permet pour les termes du vocabulaire. Deux voies possibles, que je n'ai pas appliquées : accepter les parenthèses dans les familles, ou ajouter « comptage modulaire » au vocabulaire, puisque quatre fiches de la route algébrique l'emploient.

**Seconde limite.** L'expression régulière des sphères ne reconnaît que « Sphère d'accueil » écrit avec l'apostrophe typographique. Vingt-deux fiches l'écrivent avec l'apostrophe droite et échappent au contrôle ; douze d'entre elles seraient hors vocabulaire (par exemple « combinatoire du cube » dans la fiche C-133). Je ne les ai pas corrigées, puisque le contrôle ne les signale pas ; c'est un chantier à décider.

## Fiches verrouillées laissées de côté

Ces deux fiches avaient été modifiées avant 16 h 00 quand j'ai fait les sauvegardes, puis un autre agent les a modifiées à **16 h 29 min 22 s**, pendant ma passe. Mon script a refusé de les toucher. Elles échouent encore à R4 (aucune ligne de familles) et à R1.
- `fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md`. Ligne préparée, non appliquée : « Familles : transformation, logique · sphère de départ : complexité et algorithmes (la classe P et sa composition) · sphère visée : logique et preuve (quantificateur existentiel, élimination des quantificateurs), algèbre (semi-anneaux idempotents) », à placer après le paragraphe « L'objet manquant ».
- `fiches/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md`. Ligne préparée, non appliquée : « Familles : algébrisation, combinatoire · sphère de départ : complexité et algorithmes (lecture d'un calcul qui garde le quantificateur existentiel, amplification) · sphère visée : algèbre (semi-anneaux idempotents, chaînes, treillis distributifs) », à placer en fin de « La forme exacte du mur, et ses portes ».

Leurs copies de sauvegarde, devenues périmées, ont été retirées du dossier.

## Mission 2 : fiches sans ligne « Repasse — » (R1)

Je n'ai ajouté aucune ligne « Repasse — ». Liste des 51 fiches de premier niveau qui n'en portent pas, avec leur état au contrôle de forme après la mission 1 :

Passent `--format` (49) :
`2026-12-03-aucune-symetrie-cyclique-du-cas-16-a-toute-arite` · `2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23` · `2026-12-03-lignes-neutres-fournit-manque-ne-trouvent-pas-de-ponts` · `2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes` · `2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation` · `2026-12-03-resolution-deligne-weil-i` · `2026-12-03-resolution-dichotomie-csp-par-l-algebre-universelle` · `2026-12-03-resolution-kneser-par-borsuk-ulam` · `2026-12-03-resolution-lemme-de-commutation-par-codage` · `2026-12-03-resolution-nombres-premiers-sans-zeros` · `2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes` · `2026-12-03-resolution-pcp-par-amplification-de-l-ecart` · `2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie` · `2026-12-03-resolution-stepanov-bombieri` · `2026-12-03-resolution-szemeredi-par-la-recurrence-multiple` · `2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers` · `2026-12-03-resolution-taille-par-la-largeur-en-resolution` · `2026-12-03-resolution-these-de-tate` · `2026-12-03-resolution-weil-ii-par-la-transformation-de-fourier` · `2026-12-04-corbeaux-les-manques-des-blocages-face-au-catalogue` · `2026-12-04-la-masse-garantie-par-c-133-tend-vers-zero` · `2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes` · `2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif` · `2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits` · `2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct` · `2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np` · `2026-12-06-recablage-des-portes-et-test-de-densite-sur-la-sphere` · `2026-12-06-veille-rumeur-p-egale-bqp-et-alerte-nsa` · `2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant` · `2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit` · `2026-12-07-clique-negations-a380-et-kardes` · `2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation` · `2026-12-07-resolution-codage-d-index-par-le-minrang` · `2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral` · `2026-12-07-resolution-eth-vue-comme-un-permanent-creux` · `2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat` · `2026-12-07-test-de-la-conjecture-h-aux-tailles-accessibles` · `2026-12-08-blocage-grouper-les-requetes-du-rejeu` · `2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points` · `2026-12-08-blocage-relever-les-pas-vers-les-couleurs` · `2026-12-08-cadrage-c496-la-borne-d-openai-au-dela-du-degre-n` · `2026-12-08-deux-clauses-ternaires-exigent-quatre-termes` · `2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees` · `2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises` · `2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n` · `2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus` · `2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers` · `2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee` · `2026-12-11-la-borne-d-etirement-au-dela-du-degre-n`

Échouent encore à `--format` (2, fiches verrouillées) : `2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide` · `2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler`.

### Proposition pour l'arbitrage de la direction : distinguer « écrite au format » et « repassée »

Aujourd'hui, la ligne « Repasse — » mêle deux faits. D'abord, la fiche respecte la forme. Ensuite, une version antérieure a été reprise, et la comparaison mot à mot ne montre que des ajouts et des déplacements (R8). Une fiche écrite directement au format remplit la première condition, mais la seconde n'a pas d'objet pour elle. Si on lui ajoutait « Repasse — », on attesterait une comparaison qui n'a jamais eu lieu.

**Proposition principale.** Créer une ligne sœur, au même endroit (juste après `Concepts`) :

```markdown
Format — AAAA-MM-JJ, <auteur>, <modèle suivi : résolution | blocage | cadrage | veille | résultat>
```

- Elle déclare que la fiche a été **rédigée** selon un modèle, à la date donnée, par l'auteur nommé. Elle ne certifie aucune comparaison avec une version antérieure.
- `verifier_repasse.py` sans option accepterait « Repasse — » **ou** « Format — » pour R1. Il signalerait une fiche qui porte les deux, car elle aurait été écrite au format puis repassée : c'est un cas légitime, mais il doit rester visible.
- La règle d'or reste : une fiche « Format — » qu'on reprend plus tard selon les exigences de la repasse reçoit une ligne « Repasse — » en plus, avec la comparaison mot à mot.
- Pour les 49 fiches listées, l'auteur se retrouve dans `Statut` (« Lecture par un agent Claude le 3 décembre 2026 », etc.) et la date dans `Relevé`. La ligne pourrait donc être ajoutée par script, avec un auteur « d'après Statut » quand il n'est pas nommé. C'est à décider : je ne l'ai pas fait.

**Variante sans nouvelle ligne.** Le contrôle complet pourrait exempter de R1 toute fiche dont le `Relevé` est postérieur à l'adoption des modèles (2 ou 3 décembre 2026) et qui passe `--format`. C'est plus simple, mais implicite : une fiche ancienne mal datée passerait, et rien dans la fiche elle-même ne dirait comment elle a été produite.

**Variante légère.** Écrire « Repasse — sans objet (écrite au format), AAAA-MM-JJ, <auteur> ». Elle ne demande aucun changement du contrôle, puisque celui-ci ne lit que le préfixe. En revanche, elle affaiblit le sens de « Repasse — » pour tout lecteur qui filtre sur ce préfixe, comme l'évaluation ou les comptes de repasse.

Je recommande la proposition principale, parce qu'elle sépare deux attestations différentes sans rien affaiblir.

## Mission 3 : qualité des questions-réponses

### Tirage

- Cadre : `extraire_questions` de `memoire.py`, appliquée aux fichiers triés par chemin. Il compte **657 questions dans les 219 fiches du carnet** et **1 125 dans les 375 fiches OpenAI**, soit 1 782 ; avec les 40 questions des autres dossiers de `fiches/`, on arrive à 1 822 questions dans 608 fiches. L'écart avec les 1 811 questions et 603 fiches annoncées vient des fiches ajoutées depuis et des deux questions que j'ai déplacées vers « Questions complémentaires », section que `extraire_questions` ne lit pas.
- Tirage : `random.Random(1211)`, `sample(carnet, 75)`, puis `sample(openai, 75)` avec le même générateur. Ce cadre vaut l'état du 11 décembre vers 16 h 30, après la mission 1. Le script et les données brutes sont dans `/tmp/session`.
- Échantillon complet avec verdicts : `/tmp/session` (une ligne de métadonnées, puis 150 lignes).

### Méthode de jugement

Pour chaque question, j'ai donné un caractère principal, **spécifique** ou **générique**, et des défauts qui peuvent se cumuler : **jargon interne**, **réponse infidèle**, **trop longue**. Un verdict principal exclusif suit l'ordre de priorité infidèle, jargon, trop longue, générique, spécifique.
- **Générique** : la question ne se comprend qu'avec le contexte de la fiche, ou conviendrait à beaucoup de fiches (« Qu'est-ce qui reste ouvert ? », « Est-ce nouveau ? », « cette méthode », « une telle propriété »).
- **Jargon interne** : la **question** emploie un numéro de cycle ou d'affirmation, une métaphore ou un nom propre au laboratoire (lampes, cercle signé, témoin de glace, la direction, INCONNU, clique privée), une notation interne non définie (« P » pour l'orientation de référence, « passage M vers M+1 »), ou un sigle de manuscrit (« M1 »). Les termes techniques définis dans la fiche ne comptent pas comme jargon.
- **Trop longue** : question de plus de 30 mots ou réponse de plus de 120 mots.
- **Réponse infidèle** : j'ai fait un contrôle automatique d'appui, qui cherche les nombres et les mots rares de la réponse dans le corps de la fiche, hors de la section Q&R, puis j'ai relu à la main chaque réponse signalée. Je n'ai pas relu en entier le corps des 150 fiches. Le taux de 0 % ne vaut donc que pour les écarts de chiffres et de termes, pas pour un contresens qui reprendrait les mots du corps.
- Un seul juge, sans double lecture : les frontières entre générique et spécifique, et entre jargon et terme technique, restent discutables. Je les ai tranchées de façon constante, avec la règle ci-dessus.

### Proportions

| | Carnet (75) | OpenAI (75) | Total (150) |
|---|---|---|---|
| Spécifique | 58 (77,3 %) | 69 (92,0 %) | 127 (84,7 %) |
| Générique | 17 (22,7 %) | 6 (8,0 %) | 23 (15,3 %) |
| Jargon interne | 11 (14,7 %) | 22 (29,3 %) | 33 (22,0 %) |
| Réponse infidèle | 0 | 0 | 0 |
| Trop longue | 6 (8,0 %) | 1 (1,3 %) | 7 (4,7 %) |
| Spécifique sans aucun défaut | 44 (58,7 %) | 48 (64,0 %) | 92 (61,3 %) |

Les colonnes ne s'additionnent pas : une question peut cumuler plusieurs défauts. En verdict principal exclusif, on compte 92 spécifiques, 18 génériques, 33 jargon et 7 trop longues.

**Où se concentrent les défauts.**
- Le jargon vient surtout de la question 3, celle de l'usage au laboratoire : c'est le cas de 18 des 22 questions OpenAI et de 6 des 11 questions du carnet. R2 autorise cette question à parler du laboratoire, mais elle est alors indexée comme les autres par la recherche par le sens, avec des numéros de cycle et des métaphores qu'aucune requête extérieure ne contiendra.
- Les questions génériques sont presque toutes des questions 3 (13 sur 17 dans le carnet, 6 sur 6 chez OpenAI) : « Que reste-t-il ouvert ? », « Est-ce nouveau ? », « Pourquoi cette question comptait-elle ? ».
- Les questions trop longues sont des questions 1 de blocage (cinq sur six dans le carnet). La règle R3, qui demande les mots d'un chercheur bloqué, pousse à tout dire en une phrase.
- La question 1 est le point fort : une seule question 1 du carnet porte du jargon (« le cycle 95 », corrigé), alors que R3 l'interdit et que le contrôle ne repère que `CYC-` et `C-123`. Proposition : ajouter `cycle \d+` au motif de R3.

### Corrections faites (fiches du carnet, non verrouillées, cas nets de jargon)

| Fiche | Avant | Après |
|---|---|---|
| `2026-11-29-glace-couverture-des-720-profils.md` (Q2) | « Combien d'orientations complètes rejoignent P ? » | « Combien d'orientations complètes rejoignent l'orientation de référence ? » |
| `2026-12-11-blocage-entre-n-deux-tiers-…-epuisee.md` (Q1) | « Pourquoi le plancher du cycle 95 s'arrête-t-il à n^{2/3} ? » | « Pourquoi le plancher démontré pour les schémas à produit de clauses s'arrête-t-il à n^{2/3} ? » |
| `2026-11-28-quatre-regles-et-deux-lampes-communes.md` (Q2) | « … quatre règles quand vingt règles ont deux lampes en commun ? » | « … quatre clauses quand vingt clauses ont deux littéraux en commun ? » |

Pour chacune, j'ai vérifié le sens sur une pièce. Dans la preuve du cycle 70, « La référence P porte le bit 1 sur les types de liaison 0 et 1 ». Le titre de la fiche du 10 décembre rattache le plancher n^{2/3} au cycle 95. La question 1 de la fiche des lampes dit déjà « les clauses partagent deux littéraux ». Les réponses sont inchangées. Aucune réponse infidèle nette n'a été trouvée, donc aucune réponse n'a été corrigée.

Un cas reste à signaler. La réponse à la question corrigée de la fiche des 720 profils donne le nombre 879 114 997 664 000 et « 120 paires de colonnes », que le corps de la fiche ne contient pas : ils viennent de la preuve liée du cycle 70. Elle n'est pas infidèle, mais elle n'est pas appuyée par la fiche. Je propose d'ajouter le nombre au corps, ou d'en citer la source dans la réponse.

### Questions jugées non spécifiques ou défectueuses, avec la reformulation proposée

Pour les fiches du carnet, il s'agit de propositions que je n'ai pas appliquées : ce ne sont pas des cas nets de jargon ou d'infidélité, ou bien la question 3 a le droit de parler du laboratoire. Pour les fiches OpenAI, ce sont des propositions seulement, comme le demandait la mission.

**Carnet**

| n° | Fiche | Défaut | Question actuelle | Reformulation proposée |
|---|---|---|---|---|
| 2 | 68-sparsification-partition-et-recouvrement | générique | Quel témoin fixe la portée de la comparaison des deux arbres ? | Quelle famille de formules fait produire aux deux arbres de décision le même nombre exponentiel de feuilles, toutes rejetées ? |
| 4 | 2026-12-08-deux-clauses-ternaires-exigent-quatre-termes | générique | Quand trois termes suffisent-ils encore ? | Quand deux clauses de 3-SAT se représentent-elles encore avec trois termes au lieu de quatre ? |
| 7 | 2026-12-01-resolution-navier-stokes-explosion-avec-force | trop longue | (Q1, 31 mots) | Comment fabriquer un écoulement visqueux qui explose en temps fini avec une force extérieure lisse ? |
| 11 | 2026-12-03-aucune-symetrie-cyclique-du-cas-16-a-toute-arite | générique | Comment la preuve force-t-elle la contradiction ? | Comment montre-t-on qu'une règle de vote à symétrie cyclique vote comme la majorité, puis échoue dès neuf électeurs ? |
| 14 | 2026-12-03-resolution-dichotomie-csp-par-l-algebre-universelle | générique | Quand cette méthode cesse-t-elle de s'appliquer ? | Pourquoi l'algèbre universelle des polymorphismes ne s'applique-t-elle plus aux problèmes de contraintes à promesse ? |
| 16 | 2026-11-28-masse-des-sources-a-controles-multiples | jargon | … certaines incidences de coût M vers M+1 ? | Comment deux entrées de contrôle empêchent-elles d'apparier une fonction de coût minimal M avec une voisine de coût M+1 ? |
| 18 | 2026-12-03-resolution-kneser-par-borsuk-ulam | trop longue | (Q1, 31 mots) | Comment prouver qu'un graphe sans grande clique exige beaucoup de couleurs quand le comptage ne le montre pas ? |
| 20 | 2026-11-28-solde-du-passage-au-rayon-prescrit | jargon | … les orientations du passage M vers M+1 … ? | Comment normaliser le solde des fonctions de taille minimale M que l'ajout d'un monôme cubique fait passer à M+1 ? |
| 21 | 2026-12-08-cadrage-c496-la-borne-d-openai-au-dela-du-degre-n | générique | Pourquoi est-ce une question courte et bien posée ? | Pourquoi relire le budget par requête de la preuve d'étirement suffit-il à savoir si elle s'étend aux circuits de degré D ? |
| 23 | 2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation | générique | Qu'est-ce qui reste ouvert ? | Le plancher du comptage par interpolation tient-il quand les horaires ne peuplent qu'une partie des étiquettes ? |
| 29 | 24-comptage-clique-privee | générique | Quel coût binaire rend ce comptage polynomial sur les entrées promises ? | Combien de bits faut-il pour accumuler le comptage des cliques sur les entrées promises ? |
| 31 | 23-largeur-clique-privee | jargon | Quelle stratégie de compression la clique privée réfute-t-elle ? | Pourquoi supprimer les clés nulles d'un arbre de comptage optimisé laisse-t-il encore un nombre exponentiel d'écritures ? |
| 32 | 69-existence-et-annulations-dans-la-contraction | jargon | Que gagne le laboratoire en traitant les clauses avant la déformation ? | Que gagne-t-on à supprimer les variables pures avant de déformer le comptage ? |
| 34 | 2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23 | générique | Pourquoi cette question comptait-elle ? | Pourquoi l'absence de symétries cycliques aux grandes arités impaires protège-t-elle la méthode de Banakh et Michno ? |
| 36 | 2026-11-28-glace-fleche-forcee | trop longue | (Q1, 34 mots) | Comment savoir, sans énumérer les états, si le sens d'une arête cachée est forcé quand chaque sommet a deux entrées et deux sorties ? |
| 38 | 2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees | générique | Que reste-t-il ouvert ? | Quel écart reste-t-il entre le plancher et le majorant du comptage par horaires libres ? |
| 39 | 2026-11-28-blocs-disjoints-trouver-et-compter | trop longue | (Q1, 35 mots) | Une contrainte de cycle plus au plus une clause par variable laisse-t-elle toujours une affectation qui satisfait tout ? |
| 40 | 2026-11-29-detecteur-unilateral-boules-et-circuits | générique, trop longue | Quelle propriété changerait le verdict ? (réponse de 159 mots) | Quelle propriété décidable dans le budget extérieur suffirait à un détecteur unilatéral de boules contre les circuits ? Réponse à raccourcir. |
| 49 | 2026-11-28-masse-et-compensation-des-classes-fortes | jargon | Où se produisent les annulations dans le contrôle exhaustif à n = M = 4 ? | Où se compensent les contributions des classes fortes quand on énumère toutes les fonctions à quatre entrées ? |
| 50 | 2026-12-10-schemas-a-produit-de-clauses-… | générique, jargon | Qu'est-ce que cela change pour les cycles 89 et 93 ? | Les planchers antérieurs, qui comptent des lignes, valent-ils pour le coût du modèle publié ? |
| 54 | 2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat | trop longue | (Q1, 33 mots) | Pourquoi le comptage sous-exponentiel ne bat-il les méthodes connues qu'à des tailles inaccessibles, et ce retard tient-il aux constantes ? |
| 56 | 2026-11-29-prouver-une-absence | générique | Lesquelles construisent quelque chose ? | Parmi les façons de prouver une absence, lesquelles produisent un objet que des agents peuvent vérifier ? |
| 59 | 03-preuves-naturelles | générique | Sous quelle hypothèse une telle propriété échoue-t-elle contre P/poly ? | Sous quelle hypothèse une propriété naturelle ne peut-elle pas exclure les circuits de taille polynomiale ? |
| 61 | 2026-11-29-un-couple-a-promesse-classe-difficile | générique | Est-ce nouveau ? | La difficulté de ce couple à promesse est-elle déjà publiée ? |
| 67 | 2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran | générique, jargon | Que propose la direction pour le premier cycle ? | Quelle transformation ouvrir d'abord pour montrer que le degré de réfutation de la 3-coloration croît sans borne ? |
| 70 | 2026-11-28-solveur-quotas-et-branchements | jargon | Que signifie INCONNU sur le cercle de dix clauses positives du test de quotas ? | Pourquoi le solveur à quotas ne conclut-il pas sur le cercle de dix clauses positives, alors qu'un témoin existe ? |
| 72 | 2026-12-07-test-de-la-conjecture-h-aux-tailles-accessibles | générique | Pourquoi les approximations échouent-elles ? | Pourquoi tirer une fonction au hasard en réduisant des circuits surestime-t-il le déséquilibre sur la couronne de poids 3 ? |
| 75 | 2026-12-07-resolution-eth-vue-comme-un-permanent-creux | générique | Que dit l'exposé des limites de la méthode ? | Quelles limites l'exposé donne-t-il à la déformation du comptage vue comme un permanent creux ? |

**OpenAI (propositions seulement, aucune modification)**

| n° | Fiche | Défaut | Question actuelle (extrait) | Reformulation proposée |
|---|---|---|---|---|
| 76 | openai-math-232 | jargon | … quatre boucles libres du témoin de glace … facteur 16 ? | Pourquoi quatre boucles libres d'un état du modèle de glace multiplient-elles par 16 le nombre d'orientations ? |
| 84 | openai-math-315 | jargon | … transforme-t-elle le triangle signé en contradiction ? | Pourquoi changer un seul signe d'un triangle de contraintes de parité le rend-il insatisfaisable ? |
| 89 | openai-math-089 | jargon | … du graphe à dix lampes ne décident-elles pas les quotas ? | Pourquoi deux instances de même graphe et de mêmes distances peuvent-elles différer sur la satisfaisabilité des quotas ? |
| 90 | openai-math-195 | jargon | … sépare les classes du tore du cycle 30 ? | Quelle forme linéaire, constante le long des pas permis, sépare les classes accessibles sur un tore 11 × 11 ? |
| 95 | openai-math-031 | générique | … ont-elles la même propriété de séparation ? | Deux formules de verdicts opposés peuvent-elles avoir les mêmes observations jusqu'aux paires de clauses ? |
| 96 | openai-math-001 | générique, jargon | … cette rationalité sur les deux lampes du cycle 18 ? | Que faudrait-il décider en temps polynomial pour exploiter la rationalité du compte des modèles où deux variables valent 1 ? |
| 97 | openai-math-060 | jargon | … coquille sphérique globale d'après M1 ? | Quelles surfaces de classe VII possèdent une coquille sphérique globale ? |
| 98 | openai-math-118 | jargon | Comment vérifier le verdict du cercle signé … ? | Comment vérifier la satisfaisabilité d'un cycle de contraintes signées par une réduction de MAX-SAT à la couverture de sommets ? |
| 105 | openai-math-269 | trop longue | (Q1, 34 mots) | Comment montrer que l'écart spectral d'un système de particules ne se referme pas quand leur nombre grandit, même sous un faible potentiel ? |
| 106 | openai-math-175 | jargon | … deux lampes allumées parmi 1, 3 et 5 … du faisceau ? | Pourquoi deux variables vraies parmi trois suffisent-elles à certifier vingt clauses positives par un argument de seuil ? |
| 107 | openai-math-084 | générique | Peut-on réutiliser cette probabilité … ? | L'indépendance des bits triples vaut-elle encore sous la loi uniforme des fonctions de complexité bornée ? |
| 108 | openai-math-090 | jargon | … zéro modèle sur le témoin U ? | Comment un résidu inférieur à un certifie-t-il qu'une formule n'a aucun modèle ? |
| 111 | openai-math-114 | générique | Quels quotas permettent d'écarter immédiatement une observation ? | Quand un quota de liaisons sur un site rend-il nul le nombre de prolongements d'une observation ? |
| 114 | openai-math-125 | jargon | … des règles du cercle déterminent-ils son verdict ? | Les comptes d'ordre un et deux des clauses déterminent-ils la satisfaisabilité d'une formule ? |
| 117 | openai-math-003 | jargon | Jusqu'à quelle frontière M1 exclut-il … ? | Jusqu'à quelle partie réelle le manuscrit exclut-il les zéros des fonctions L de Dirichlet ? |
| 119 | openai-math-335 | jargon | … le bord de la région de glace à huit sites ? | Combien de flèches sortantes l'équilibre deux entrées, deux sorties autorise-t-il sur le bord d'une région de huit sites ? |
| 120 | openai-math-042 | générique, jargon | … cette approximation au montage des lampes ? | Que doit préserver une approximation pour garder le verdict d'une réduction où une variable copie ou inverse une autre ? |
| 125 | openai-math-251 | jargon | … orienter les liaisons du cycle 46 ? | Comment un défaut de la condition de Hall certifie-t-il qu'aucune orientation à deux entrées et deux sorties n'existe ? |
| 127 | openai-math-130 | jargon | … dans la fusion témoin ? | Quand faut-il sommer sur l'état partagé en fusionnant deux tables de comptage ? |
| 128 | openai-math-102 | jargon | … sur le cercle signé à clauses disjointes ? | Pourquoi l'optimum et la relaxation coïncident-ils sur un cycle de contraintes signées à clauses disjointes ? |
| 129 | openai-math-236 | jargon | Pourquoi le cycle 2 fixe-t-il le bord … ? | Pourquoi faut-il fixer la valeur de bord avant de multiplier les comptes de deux pièces ? |
| 131 | openai-math-074 | générique | Sur quels témoins cette borne laisse-t-elle la décision ouverte ? | Sur quelles instances la borne de couverture ne tranche-t-elle pas entre vingt et dix-neuf mots couverts ? |
| 133 | openai-math-215 | jargon | … le cœur XOR du cycle 36 … ? | Comment deux façons de refermer un bloc XOR révèlent-elles la parité du mot public ? |
| 136 | openai-math-105 | jargon | … dans le test de projection du cycle 36 ? | Combien de valeurs de garde réalisent chaque couple visible quand on projette la garde d'un bloc ? |
| 143 | openai-math-200 | jargon | … borne-t-il les ports à la valeur interdite ? | Comment le nombre de triples absents des clauses borne-t-il le nombre de ports fixés à la valeur interdite ? |
| 146 | openai-math-291 | jargon | … les marges de deux lampes … au cycle 18 ? | Contrôler les marges de deux variables suffit-il à déterminer leur probabilité conjointe ? |
| 147 | openai-math-230 | jargon | … les deux témoins de CYC-0032 ? | La borne par moments distingue-t-elle deux formules dont les comptes de rang un et deux coïncident ? |

Ces reformulations ont été rédigées d'après la question et sa réponse, sans relecture complète de chaque fiche. Avant de les appliquer, il faut les confronter au corps de la fiche.

### Suites proposées à la direction

1. Ajouter `cycle \d+` et les métaphores déjà listées (lampes, cercle signé, glace) au motif d'échec de R3 pour la question 1, et en faire un signal « à relire » pour les questions 2 et 3.
2. Pour la question 3 des fiches OpenAI, garder la question d'usage, mais la formuler avec l'objet mathématique (« un cycle de contraintes signées ») plutôt qu'avec le nom interne (« le cercle signé du cycle 37 »). Le numéro de cycle irait dans la réponse.
3. Interdire les questions 3 sans objet (« Que reste-t-il ouvert ? », « Est-ce nouveau ? ») : la question doit nommer ce qui reste ouvert.
4. Faire juger un second échantillon par un autre intervenant, à partir du même fichier JSONL, pour mesurer l'accord entre juges.
