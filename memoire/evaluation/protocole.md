# Test « mots + sens » sur le second cerveau PNP — protocole fixé avant tout calcul (28/11/2026)

## Corpus
Les fiches présentes à la fois dans l'index du projet (memoire/sens.json) et dans l'index local construit par la skill, au moment du test.
Les fichiers annexes des dossiers de dépôts (controle.md, verifications.md, CONTROLES.md) et toute fiche non indexée par le projet sont retirés des résultats de toutes les méthodes.

## Méthodes comparées (5)
- P-mots : `par_mots` de memoire.py (FTS5, tous les termes exigés, BM25 pondéré).
- P-sens : `par_sens` de memoire.py (étiquettes de concepts), dans l'ordre rendu.
- S-mots : BM25 de la skill sur les fragments (un terme suffit).
- S-sens : plongements bge-m3 locaux (Ollama, 127.0.0.1).
- S-mots+sens : fusion par les rangs de S-mots et S-sens, somme de 1/(60+rang) sur 100 places.

## Questions
36 questions écrites par un agent qui n'a lu aucune fiche et n'a reçu que la liste des thèmes : 30 avec réponse espérée, 6 prévues sans réponse.
Aucune question de l'auteur (limite déclarée).

## Jugement
Pour chaque question, réunion des 10 premières notes de chaque méthode, sans doublon, ordre tiré au sort (graine 20261128).
Juges : agents qui ne voient ni les méthodes ni les rangs, lisent chaque note en entier, rendent « pertinente » ou « non » avec une raison d'une ligne.
« Pertinente » : la note contient de quoi répondre, en tout ou en partie. « Non » : elle partage seulement un mot ou un thème.
Contrôle : 20 jugements tirés au sort (graine 20261128), relus par moi sans voir méthode ni verdict ; à partir de 4 désaccords, tout est rejugé une fois avant le calcul.
Une question sans aucune note jugée pertinente compte « sans réponse », même si elle n'était pas prévue ainsi.

## Mesure et règle de décision
Mesure principale : précision à 5 sur les questions avec réponse (notes pertinentes parmi les 5 premières, divisées par 5 ; une place vide compte non pertinente).
Critère rempli si, pour CHACUNE des deux mémoires du projet (P-mots et P-sens) :
  round(précision(S-mots+sens) − précision(P), 9) >= 0.10
  ET l'intervalle à 95 % de l'écart (bootstrap apparié sur les questions, 10 000 tirages, graine 20261128) exclut 0.
Mesures secondaires, données sans décider : réussite à 5 (au moins une pertinente), S-mots seul et S-sens seul, nombre de résultats rendus sur les questions sans réponse.
Calcul unique. Limites déclarées d'avance : juges de la même famille de modèles que moi, pas de contrôle par l'auteur, un seul coffre de 78 fiches.
