# Évaluation « méthodes » du second cerveau · protocole fixé avant tout calcul « après » (29 novembre 2026)

## Objet

Mesurer si les fiches de méthodes tirées d’ouvrages et d’articles, rédigées selon le gabarit de l’autre session du dossier (questions de blocage, de contenu et de limite ; section « Ce qui a débloqué »), aident un chercheur à retrouver la bonne méthode. Et en particulier si la **question de blocage**, posée dans les mots du problème sans nommer la méthode, apporte quelque chose par rapport à la question de contenu.

## Deux séries de questions, gelées

| Série | Fichier | Questions | Écrites par | Biais |
|---|---|---|---|---|
| a · ratés réels | `2026-11-29-methodes-questions-a.json` | 9 (5 blocage, 3 contenu, 1 limite), fiches attendues fixées | la direction, après lecture des fiches | favorise la recherche par mots ; sert de témoin de non-régression |
| b · à l’aveugle | `2026-11-29-methodes-questions-b.json` | 30 (14 blocage, 8 contenu, 3 limite, 5 sans réponse) | un contexte Claude Opus 5.5 neuf, **zéro appel d’outil** (compteur vérifié), à partir de la seule liste des thèmes | même famille de modèles que les juges |

Chaque question porte son empreinte SHA-256 et l’heure du gel. Le champ « réponse espérée » de la série b n’est jamais utilisé comme requête ni montré aux juges.

## Corpus

- « Avant » : les 529 fiches figées dans `2026-11-29-methodes-corpus-avant.json`, relevé du 29 novembre 2026, avant toute fiche de méthode.
- « Après » : le carnet après l’ajout du premier lot de fiches de méthodes, annoncé par l’autre session.

## Méthodes comparées

- **P-mots** : `memoire.py mots` (recherche plein texte).
- **P-sens** : `memoire.py sens` (questions-réponses et concepts).
- **S-mots+sens** : `mots_sens.py` sur l’index `~/.cache/second-cerveau/pnp` (mots et plongements `bge-m3`, fusion par les rangs). L’index n’existait pas au relevé « avant » : son classement « avant » sera calculé dès sa construction, en retirant des résultats toute fiche absente du corpus figé. Approximation déclarée : les statistiques de mots de l’index incluent alors les nouvelles fiches.

Programme : `2026-11-29-methodes-rejouer.py`, qui enregistre les dix premières fiches de chaque méthode pour chaque question.

## Mesures

**Série a** (fiches attendues connues) : rappel à 5, réussite à 5, rang réciproque moyen de la première fiche attendue, ventilés par type de question.

**Série b** (pas de fiche attendue fixée) : jugement à l’aveugle, une seule fois, **avant et après ensemble**.

- Pour chaque question, réunion des cinq premières fiches de chaque méthode, aux deux moments, sans doublon. Ordre tiré au sort (graine 20261129).
- Juges : contextes neufs qui ne voient ni la méthode, ni le moment, ni le rang ; ils lisent chaque fiche en entier et rendent « pertinente » ou « non », avec une raison d’une ligne.
- « Pertinente » : la fiche contient de quoi répondre, en tout ou en partie, et en particulier nomme une méthode qui s’applique. « Non » : elle partage seulement un mot ou un thème.
- Contrôle : 20 jugements tirés au sort (graine 20261129) relus par la direction sans voir le verdict ; à partir de 4 désaccords, tout est rejugé une fois avant le calcul.
- Mesure principale : **précision à 5** sur les 25 questions avec réponse espérée (une place vide compte non pertinente). Mesures secondaires : réussite à 5 ; nombre de résultats rendus aux 5 questions sans réponse.

## Règle de décision, fixée avant le calcul « après »

1. **Le lot améliore la recherche des méthodes** si, pour S-mots+sens (ou, à défaut d’index aux deux moments, pour P-sens) : `round(précision_après − précision_avant, 9) ≥ 0,10` sur la série b, et l’intervalle à 95 % de l’écart (bootstrap apparié sur les questions, 10 000 tirages, graine 20261129) exclut 0.
2. **Non-régression** : sur la série a, aucune question ne perd sa première fiche attendue des cinq premiers rangs pour P-sens et pour S-mots+sens.
3. **Hypothèse de la question de blocage** : on rapporte l’écart de précision à 5 séparément pour les questions de blocage et de contenu. Avec 14 et 8 questions, ce résultat est descriptif : il ne décide rien seul.

Calcul unique. Toute modification de ce protocole après le premier relevé « après » doit être datée et motivée ici, et le résultat d’origine conservé.

## Relevé « avant » (29 novembre 2026, 22 h 49)

`2026-11-29-methodes-avant.json`, sans index S-mots+sens.

| Série a | P-mots | P-sens |
|---|---|---|
| Blocage (5) : rappel à 5 / réussite à 5 / rang réciproque | 0,43 / 0,60 / 0,63 | 0,33 / 0,60 / 0,31 |
| Contenu (3) | 0,67 / 0,67 / 0,67 | 0,44 / 0,67 / 0,67 |
| Limite (1) | 0,50 / 1,00 / 0,50 | 0,50 / 1,00 / 0,50 |

Constat brut, avant tout jugement : sur la série b, P-sens ne rend **aucun résultat** pour 16 questions sur 30 ; P-mots rend toujours dix fiches. La question A01, celle des deux lois indiscernables, ne retrouve toujours pas la fiche 36, ni par les mots ni par le sens.

## Relevé « avant, avec la fiche de veille » (29 novembre 2026, ajouté avant tout relevé « après »)

La fiche `2026-11-29-bibliotheque-transversale-des-methodes`, écrite par l’autre session après le gel du corpus, a été indexée avant les fiches de méthodes. Second relevé : `2026-11-29-methodes-avant-avec-veille.json`. Série a inchangée. Série b : la fiche de veille entre 4 fois dans un top 5 (P-mots et P-sens confondus) ; P-sens rend un résultat à une question de plus (15 questions sans résultat au lieu de 16). La comparaison « après » se fera contre les deux relevés : contre « avant » pour l’effet total, contre « avant avec veille » pour l’effet des seules fiches de méthodes.

## Relevé « après » du premier lot (29 novembre 2026, au soir)

Lot annoncé par l’autre session : `2026-11-29-resolution-sensibilite-par-le-spectre`, `…-resolution-kakeya-sur-les-corps-finis`, `…-resolution-cap-set-par-le-rang`, `…-methode-polynomiale`, plus trois liens et un statut modifiés dans la fiche de veille `2026-11-29-bibliotheque-transversale-des-methodes`. Relevé : `2026-11-29-methodes-apres.json`, sans index S-mots+sens.

- Série a : aucune régression (règle 2 vérifiée pour P-mots et P-sens).
- Série b, constats bruts avant jugement : les fiches du lot entrent 10 fois dans un top 5 de P-mots et 2 fois dans un top 5 de P-sens ; P-sens reste sans résultat pour 16 questions sur 30.
- Le jugement à l’aveugle n’est pas lancé. L’auteur du carnet a demandé le même soir une repasse de toutes les fiches au nouveau standard, avec un avant/après des ponts cachés. Proposition à son arbitrage : juger une seule fois, après la repasse, les relevés avant, après le premier lot et après la repasse. Ce report ne change ni les questions, ni les mesures, ni la règle de décision.

## Recherche par plongements (S-mots+sens), 29 novembre 2026, au soir

Index `~/.cache/second-cerveau/pnp` construit après l’arrêt de la compilation Lean, sur le coffre qui contenait la fiche de veille mais pas encore le premier lot : relevé `2026-11-29-methodes-S-avant-avec-veille.json` (seule la colonne S-mots+sens de ce fichier est un état « avant avec veille » ; les colonnes P y reflètent déjà le premier lot). Puis coffre, atelier et index régénérés avec le lot : relevé `2026-11-29-methodes-apres-lot1.json`.

- Série a, S-mots+sens, avant et après le lot, identique : blocage (5) rappel à 5 0,37, réussite à 5 0,80, rang réciproque 0,53 ; contenu (3) 0,78 / 1,00 / 1,00 ; limite (1) 1,00 / 1,00 / 1,00. La question A01 (deux lois indiscernables) ne retrouve toujours pas la fiche 36.
- Série b : S-mots+sens rend toujours des résultats (aucune question vide, contre 16 pour P-sens) ; les fiches du lot entrent 15 fois dans un top 5.
- L’atelier a été recalculé avec le lot : la photographie des ponts « avant » (20 h 39) précède donc le premier lot comme la repasse.

## Pilote de repasse sur 20 fiches (29 novembre 2026, nuit)

Tirage stratifié, graine 20261129 : `2026-11-29-repasse-pilote-tirage.json` ; état avant : `2026-11-29-repasse-pilote-avant/` ; repasse faite par l’autre session avec deux agents Opus, sans accès à ce dossier. Relevé : `2026-11-29-methodes-apres-pilote.json`, comparé à `…-apres-lot1.json` (même index, avant le pilote). Ponts : `2026-11-29-ponts-avant-pilote/` contre l’atelier recalculé.

- **Coût mesuré** : 335 486 tokens pour 20 fiches, soit 15 600 par fiche de travail (fond, laboratoire) et 17 900 par fiche de veille.
- **Aucune perte** : comparaison mot à mot indépendante de la direction ; le seul passage signalé (question déplacée dans « Autres questions ») figure intact plus bas. Les fiches passent de 18 378 à 27 401 mots (× 1,49).
- **Série b** (présences, pas de jugement) : fiches du pilote dans un top 5, P-mots 11 → 27, S-mots+sens 8 → 14, P-sens 7 → 7. P-sens reste sans résultat pour 17 questions sur 30.
- **Série a, règle 2 enfreinte une fois** : A05 (compter les solutions plus vite) perd sa fiche attendue (famille 378, à la 5ᵉ place) pour P-sens et S-mots+sens, repoussée par deux fiches du laboratoire repassées sur le comptage. Cause probable : une fiche repassée l’emporte sur une fiche voisine non repassée ; la famille 378 n’est pas encore repassée. Effet propre à une repasse partielle.
- **Ponts cachés** (atelier, 200 premiers) : 8 nouveaux, tous touchant une fiche du pilote ; les ponts touchant le pilote passent de 8 à 14. Non lus : plusieurs relient des familles de veille voisines par leur numéro et pourraient être évidents.

## Fiches de résolution ETH et VP ≠ VNP (29 novembre 2026, nuit)

Ajout par l’autre session de `2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique` et `2026-11-29-resolution-eth-par-deformation-et-interpolation`. Relevé : `2026-11-29-methodes-apres-eth-vpvnp.json`. Sur A05, la recherche par plongements met la nouvelle fiche ETH au 1ᵉʳ rang ; sur A02, la nouvelle fiche VP ≠ VNP au 2ᵉ. Ces fiches ne figurent pas dans les fiches attendues de la série a, fixées avant leur écriture : le rappel à 5 de la série a les compte comme des erreurs et baisse (P-sens, blocage : rappel 0,17). Limite connue des fiches attendues figées ; le jugement à l’aveugle de la série b n’a pas ce défaut.

## Lot « transformations et barrières » (1er décembre 2026)

Six fiches écrites par l'autre session d'après la carte figée `laboratoire/02_LITERATURE/transformations-et-barrieres/2026-12-01-carte.md` : `2026-12-01-resolution-ip-pspace-par-l-arithmetisation`, `…-resolution-maexp-hors-de-ppoly`, `…-resolution-williams-un-algorithme-donne-une-borne`, `…-methode-magnification`, `…-methode-geometrie-de-la-complexite`, `…-methode-verification-locale`. L'agent de la carte et l'autre session n'ont pas lu ce dossier. Coffre, atelier et index régénérés ; relevé `2026-11-29-methodes-apres-lot-barrieres.json`, comparé à `…-apres-eth-vpvnp.json`.

- Série b (présences, pas de jugement) : fiches du lot dans un top 5, P-mots 0 → 12, S-mots+sens 0 → 25, P-sens 0 → 0. P-sens reste sans résultat pour 17 questions sur 30.
- Série a, règle 2 enfreinte une fois : A02 (rang et diagonalisation pour les circuits arithmétiques) perd sa fiche attendue `deux-preuves-de-vp-vnp-par-la-methode` des cinq premiers rangs de S-mots+sens (4ᵉ → au-delà du 5ᵉ), repoussée par les fiches MA_EXP et magnification. La fiche `resolution-vp-vnp` reste 3ᵉ. Même limite que pour le lot ETH : les fiches attendues, figées avant l'écriture des fiches de résolution, ne savent pas qu'une fiche voisine répond aussi. Le jugement à l'aveugle de la série b n'a pas ce défaut.
- Effet de bord de P-mots, hors règle 2 : sur A06, P-mots ne rend plus qu'une fiche (géométrie de la complexité). Par construction, `chercher_mots` ne rend que les fiches qui contiennent tous les termes dès qu'il en existe une ; la nouvelle fiche contient tous les mots de la question, ce qui masque les autres. Comportement de l'outil, non corrigé ici pour ne pas changer une méthode mesurée en cours d'évaluation.
- Recouvrement avec la série b : la carte ne mentionne ni Razborov–Smolensky (B23) ni les sommes de carrés (B25) ; aucune fiche du lot n'est consacrée à ces méthodes (la fiche Williams renvoie à la méthode polynomiale pour Razborov–Smolensky). Au jugement final, rapporter B23 et B25 avec et sans ce renvoi.

## Deux fiches commandées par la direction, qui tient l'évaluation (1er décembre 2026)

À la demande de l'auteur du carnet, la direction a fait rédiger par deux agents Opus en contexte neuf `2026-12-01-resolution-riemann-par-releves-theta-iteres` et `2026-12-01-resolution-navier-stokes-explosion-avec-force-lisse`. Les consignes partent des sources et du gabarit ; elles ont été écrites sans relire les séries a et b, et les agents n'ont pas accès à ce dossier. La direction connaît pourtant ces séries : ce n'est pas une production indépendante de l'évaluation.

Contrôle fait après le lancement, par recherche de mots dans les questions : B10 (singularité d'une équation de fluide reliée à la simulation d'une machine) porte directement sur le sujet de la fiche Navier–Stokes, et la consigne de cet agent cite le programme de Tao, qui en est la réponse attendue la plus probable. B01 (borne tirée de la géométrie de l'ensemble des zéros) partage seulement le mot « zéros » avec la fiche Riemann. Au jugement final, rapporter la précision à 5 avec et sans ces deux fiches, et B10 à part.

Relevé après leur versement : `2026-11-29-methodes-apres-riemann-ns.json`, comparé à `…-apres-lot-barrieres.json`. Série a : aucune question ne change (règle 2 vérifiée). Série b : P-sens toujours vide pour 17 questions ; les deux fiches entrent dans un top 5 pour B10 (1ʳᵉ par P-mots et par S-mots+sens, fiche Navier–Stokes, recouvrement signalé ci-dessus), B28 (schéma de volumes finis pour un écoulement compressible : 2ᵉ par P-mots, 1ʳᵉ par S-mots+sens, vraisemblablement non pertinente, à juger) et B21 (3ᵉ par P-mots).

## Pilote de repasse par GPT et clôture du cycle 82 (2 décembre 2026)

Entre `…-apres-riemann-ns.json` et `…-apres-pilote-gpt.json`, deux changements : la repasse de 14 fiches par GPT (gpt-6.2-astra, effort très élevé, avec ancrage mot pour mot ; tirage `2026-12-02-repasse-pilote-gpt-tirage.json`, copies avant dans `2026-12-02-repasse-pilote-gpt-avant/`) et une fiche nouvelle, `2026-12-02-influence-bornee-suffit-pour-le-cas-16` (cycle 82). Les fiches repassées s'allongent de 1 700 à 5 800 caractères (sections « En mots simples », « Ce qui a débloqué », « Travaux antérieurs employés »).

Série a : 6 classements à 5 changent sur 27. Bilans presque identiques ; P-mots perd un peu sur la question de type limite (MRR 0,333 → 0,25) et sur les blocages (0,292 → 0,289). Aucune hausse.

Série b, à l'aveugle : 19 classements à 5 changent sur 90. Les fiches repassées entrent 8 fois dans un top 5 et en sortent 3 fois (série a : 3 entrées, 1 sortie) ; la fiche du cycle 82 entre une fois (B19). [Inférence] L'allongement des fiches donne plus de prise à la recherche par les mots : 12-vp-vnp entre pour B01 et B12. Seul le jugement à l'aveugle dira si ces entrées sont pertinentes ; aucune conclusion avant.

## Fiches sorties du top 5 pendant les deux pilotes (mesure du 2 décembre 2026)

Comparaisons `…-apres-lot1` → `…-apres-pilote` (pilote Opus) et `…-apres-riemann-ns` → `…-apres-pilote-gpt` (pilote GPT), séries a et b, classements enregistrés à profondeur 10. 59 fiches sortent d'un top 5 : 30 pour P-mots, 25 pour S-mots+sens, 4 pour P-sens (vide pour 33 des 78 classements de départ, donc peu de fiches à perdre). 57 restent aux rangs 6 à 10 ; les 2 autres viennent de P-sens. Les 3 fiches attendues de la série a qui sortent restent au rang 6, 7 ou 8 : `11-sat-sous-exponentiel` pour A05 (P-sens et S-mots+sens), `12-vp-vnp` pour A07 (S-mots+sens). [Inférence] Le phénomène ne vient pas de l'outil défaillant `memoire.py sens` : il touche surtout les deux méthodes fiables. Une liste de 10 résultats pour le bibliothécaire le neutralise sur ces deux pilotes ; l'évaluation reste au top 5 pour garder des chiffres comparables. Effet de la taille du carnet non mesuré : à suivre en relevant, à chaque relevé, le rang de chaque fiche attendue.

## Limites déclarées d’avance

Juges et rédacteur de la série b de la même famille de modèles ; série a écrite par la direction ; petits effectifs par type ; un seul carnet ; aucun contrôle humain prévu, sauf demande de l’auteur.
