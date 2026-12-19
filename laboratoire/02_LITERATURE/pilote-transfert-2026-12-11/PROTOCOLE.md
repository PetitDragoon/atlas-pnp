# Pilote de transfert interdisciplinaire · protocole figé avant l'expérience

Figé le 11 décembre 2026 par la direction, avant toute rédaction de question et toute annotation. Décision de l'auteur du carnet du 11 décembre 2026 (chantier 3 de l'évolution du laboratoire).

## Question
Une question posée dans le vocabulaire d'une discipline retrouve-t-elle mieux une fiche d'une autre discipline quand cette fiche porte une courte annotation de transfert justifiée ? Une première expérience simulée sur la fiche 64 l'a fait passer du rang 101 au rang 1 pour une formulation, de hors classement au rang 5 pour une deuxième, et n'a rien changé pour une troisième.

## Fiches
Trente fiches tirées au hasard (graine 20261211), stratifiées par sphère de départ, plus la fiche 64 : [fiches-pilote.tsv](fiches-pilote.tsv). Les quotas sont : géométrie 5 (dont la 64), combinatoire 3, physique 3, analyse 3, algèbre 3, logique 2, nombres 3, dynamique 2, probabilités 2, information 1, optimisation 1, complexité 2.

## Rôles, tous distincts
| Rôle | Ce qu'il voit | Ce qu'il ne voit jamais |
|---|---|---|
| Rédacteurs de questions (deux agents, vocabulaires différents) | les trente fiches | les annotations |
| Annotateur de transfert | les trente fiches et le carnet | les questions gelées |
| Annotateur témoin | les trente fiches | les questions gelées, les annotations de transfert |
| Direction (mesure) | tout, après le gel | — |
| Relecteur des faux rapprochements | les annotations, les passages proposés, les fiches | — |

Les questions sont gelées (empreinte SHA-256 notée ici) avant le début de l'annotation, et rangées hors du dépôt, dans un dossier que les annotateurs ne reçoivent pas.

## Bras de l'expérience
1. **Référence** : l'index actuel du coffre.
2. **Transfert** : une copie du coffre où les trente fiches reçoivent une rubrique expérimentale « Questions de transfert » (une à trois questions, chacune avec sa justification mathématique vérifiable). Une fiche sans transfert justifiable n'en reçoit pas.
3. **Témoin** : une copie où les trente fiches reçoivent autant de questions supplémentaires, dans leur propre vocabulaire, sans transfert. Ce bras sépare l'effet du transfert de l'effet d'un simple ajout de texte.

La rubrique « Questions de transfert » est distincte de « Questions et réponses », qui garde ses deux ou trois questions.

## Jeux de questions
- **T** (transfert) : pour chaque fiche, des questions rédigées dans le vocabulaire d'une autre discipline, sans les mots-clés de la fiche, dont la fiche est une réponse pertinente.
- **N** (vocabulaire d'origine) : une question par fiche dans son propre vocabulaire, rédigée sans recopier ses questions.
- **Q** (non-régression globale) : les 1 811 questions-réponses existantes du carnet ; chacune doit retrouver sa propre fiche.

## Mesures
Pour les moteurs lexical, vectoriel et leur fusion, séparément : rappel au rang 5, rappel au rang 10, rang réciproque moyen, fiches cibles nouvellement retrouvées et perdues (au rang 10), et part des fiches non cibles du top 5 que le relecteur juge sans rapport. La qualité des passages proposés est jugée par le relecteur sur une échelle fermée (pertinent, partiel, hors sujet).
Études annexes : effet des notes de concepts et des sections de navigation, de bibliographie et de liens sur le classement, par des index où ces parties sont retirées.

## Critères de succès, fixés avant l'expérience
La généralisation est recommandée seulement si toutes les conditions suivantes tiennent, sur la fusion :
1. **Gain** : sur T, le rappel au rang 10 du bras transfert dépasse la référence d'au moins 15 points, et le rang réciproque moyen d'au moins 0,10.
2. **Le transfert compte** : sur T, le bras transfert dépasse le bras témoin d'au moins 10 points de rappel au rang 10.
3. **Généralité** : le gain au rang 10 est positif dans au moins deux tiers des sphères représentées.
4. **Non-régression** : sur N, le rappel au rang 10 ne baisse pas de plus de 3 points ; sur Q, le rappel au rang 5 ne baisse pas de plus de 1 point.
5. **Faux rapprochements** : au plus 10 % des annotations de transfert jugées injustifiées par le relecteur, et la part de fiches sans rapport dans le top 5 sur T n'augmente pas de plus de 5 points.

Si les conditions 1 à 4 tiennent mais pas la 5, l'annotation ne se généralise qu'avec une relecture obligatoire. Dans tous les autres cas, elle ne se généralise pas.

## Limites connues d'avance
Trente fiches et quelques dizaines de questions donnent des intervalles larges. Les rédacteurs de questions et l'annotateur sont des modèles de la même famille : leurs vocabulaires peuvent se recouper par hasard. Le gel limite la fuite, sans supprimer cette proximité.

## Gel des questions
Gelées le 11/12/2026 à 16 h 34 : 150 questions, dont 120 de transfert (T, deux par fiche et par rédacteur) et 30 dans le vocabulaire d'origine (N, une par fiche), rédigées par deux agents distincts. Empreinte SHA-256 du fichier gelé : `b6b7b05bd17360c15281b06370e2d9d6bb33fec27672de896ac4f1a918b8442b`. Le fichier est rangé hors du dépôt, en lecture seule, et n'est transmis à aucun annotateur.

## Amendement du 11 décembre 2026, avant toute annotation
La mesure de référence sur le jeu T montre un effet de plafond : la fusion retrouve déjà la cible au rang 10 pour 92,5 % des questions, et le moteur lexical seul pour 95,8 %. Un contrôle mécanique en donne la cause : 115 des 120 questions T partagent avec leur fiche cible au moins une racine rare, présente dans moins de 15 % des notes du coffre. Ces questions changent de discipline, mais pas de vocabulaire. Le critère 1 (+15 points au rang 10) est donc hors d'atteinte sur T, puisque la marge n'est que de 7,5 points.

Décision, prise avant toute annotation et sans connaître aucun résultat des bras transfert et témoin :
1. **Le jeu T reste mesuré et publié tel quel.** Sur T, les critères 1 et 2 sont jugés sur le rang réciproque moyen (+0,10 sur la référence, +0,05 sur le témoin), et sur les questions T que la référence ne place pas dans le top 5.
2. **Un jeu T2 est ajouté, « transfert difficile ».** Un troisième rédacteur, distinct des deux premiers et des annotateurs, rédige deux questions par fiche. Chacune ne partage avec sa fiche cible aucune racine rare, ce qu'un script vérifie (`recouvrement.py`, même découpage que le moteur lexical). Ce jeu reproduit les conditions de l'expérience sur la fiche 64. Les cinq critères s'y appliquent tels qu'ils ont été fixés.
3. **La recommandation de généraliser** exige que les critères tiennent sur T2, et que les critères amendés tiennent sur T.

## Gel du jeu T2
Gelé le 11/12/2026 à 16 h 53 : 60 questions de transfert difficile, deux par fiche, rédigées par un troisième agent. Un script vérifie qu'aucune ne partage de racine rare avec sa fiche. Empreinte SHA-256 : `a9d944f302be43c2b9871acff30dd462eb1f3cb888306ae3cf7eea1a00445bf2`. Le fichier, rangé hors du dépôt et en lecture seule, n'est transmis à aucun annotateur.
