# Pilote de transfert sur 30 fiches : rapport du 11 décembre 2026

Ce rapport donne les résultats du pilote défini dans le [protocole](PROTOCOLE.md), figé avant toute annotation et amendé une fois, avant l'annotation elle aussi. La question posée : une rubrique expérimentale « Questions de transfert », ajoutée aux fiches, aide-t-elle le moteur de recherche du carnet à retrouver une fiche quand on lui pose la question dans le vocabulaire d'une autre discipline ? Le mécanisme visé est celui de l'expérience sur la fiche 64, que le moteur plaçait au rang 101.

## Verdict

- **Critères 1 à 4 : atteints**, sur le jeu de transfert difficile T2.
- **Critère 5 : non atteint.** Le relecteur indépendant juge 11 annotations sur 55 forcées ou fausses, soit 20 %, alors que le seuil était 10 %.
- **Analyse de sensibilité.** Si l'on retire ces 11 annotations, le gain tombe sous les seuils des critères 1 et 2.
- **Conséquence.** La règle fixée d'avance dit : « généraliser seulement avec une revue obligatoire ». La direction recommande de **ne pas généraliser maintenant**. La décision revient à l'auteur du carnet, avec les options données plus bas.

## Ce qui a été mesuré

**Les trente fiches.** Elles ont été tirées au hasard (graine 20261211), stratifiées par sphère, avec la fiche 64 incluse ([liste](fiches-pilote.tsv)).

**Les jeux de questions.** Tous ont été rédigés par des agents distincts des annotateurs, puis gelés par empreinte, et ils n'ont jamais été transmis aux annotateurs.

| Jeu | Contenu | Rédaction |
|---|---|---|
| T | 120 questions de transfert, deux par fiche et par rédacteur | Deux rédacteurs |
| N | 30 questions dans le vocabulaire d'origine | Deux rédacteurs |
| T2 | 60 questions de transfert difficile, sans aucune racine rare commune avec la fiche (contrôle par `recouvrement.py`) | Un troisième rédacteur |
| Q | Les 1 809 questions-réponses existantes du carnet | Déjà dans le carnet |

**Les bras de l'expérience.** Chacun est un index distinct, construit sur une copie du coffre, et l'index du carnet n'a pas été touché.

| Bras | Contenu |
|---|---|
| Référence | Le coffre tel quel |
| Transfert | 55 questions de transfert justifiées, de 1 à 3 par fiche |
| Témoin | Autant de questions supplémentaires, fiche par fiche, dans le vocabulaire de la fiche |
| Transfert filtré | Le bras transfert sans les 11 annotations jugées forcées ou fausses (analyse de sensibilité ajoutée après la relecture, hors des critères) |

**Les moteurs.** On a mesuré séparément le moteur lexical (BM25), le moteur vectoriel (bge-m3) et leur fusion par les rangs, c'est-à-dire les réglages de `mots_sens.py`.

## Résultats

### Jeu difficile T2 (60 questions)

| Bras | Fusion R@5 | Fusion R@10 | Fusion MRR | Lexical R@10 | Vectoriel R@10 |
|---|---|---|---|---|---|
| Référence | 0,483 | 0,650 | 0,399 | 0,567 | 0,467 |
| Témoin | 0,483 | 0,667 | 0,398 | 0,567 | 0,467 |
| Transfert | 0,667 | **0,800** | **0,601** | 0,800 | 0,617 |
| Transfert filtré | 0,617 | 0,733 | 0,538 | 0,683 | 0,583 |

- **Cibles retrouvées par le bras transfert.** Au rang 10, la fusion gagne 9 cibles et n'en perd aucune.
- **Gains par sphère.** La fusion gagne dans 8 sphères sur 12. Dans deux des quatre autres, la référence était déjà à 1,00.

### Jeu T (120 questions) : effet de plafond

Ici, la référence retrouve déjà 92,5 % des cibles au rang 10. 115 des 120 questions partagent en effet des mots rares avec leur fiche, d'où l'amendement du protocole.

| Bras | Fusion R@10 | Fusion MRR |
|---|---|---|
| Référence | 0,925 | 0,719 |
| Témoin | 0,925 | 0,720 |
| Transfert | 0,958 | 0,794 |

### Non-régression

| Jeu | Référence | Transfert | Témoin |
|---|---|---|---|
| N : fusion R@10 et MRR | 1,000 ; 0,939 | 1,000 ; 0,939 | 1,000 ; 0,939 |
| Q : fusion R@5 et R@10 | 0,909 ; 0,942 | 0,909 ; 0,942 | 0,909 ; 0,943 |

Aucune perte n'est visible, ni sur N ni sur Q.

### Faux liens et qualité des passages

Deux juges indépendants ont jugé à l'aveugle 800 propositions non cibles des cinq premiers résultats. Les juges ne savaient pas de quel bras venait chaque paire ([clé](pieces/revues/revue-secret.json)).

| Bras et jeu | Places du top 5 occupées par une fiche sans rapport | Propositions non cibles utiles | Passages hors sujet parmi les non-cibles |
|---|---|---|---|
| Référence, T2 | 80,3 % | 30 | 90,0 % |
| Transfert, T2 | 76,3 % | 31 | 89,2 % |
| Référence, T | 69,7 % | 81 | 87,2 % |
| Transfert, T | 68,8 % | 80 | 87,0 % |

La rubrique n'ajoute pas de faux liens : leur part baisse légèrement.

En revanche, ce tableau révèle **un défaut général du moteur**, présent dans tous les bras : hors de la cible, quatre propositions sur cinq sont sans rapport, et les passages montrés servent rarement la question.

### Relecture des annotations

| Verdict | Nombre |
|---|---|
| Justifiée | 29 |
| Partielle | 15 |
| Forcée | 10 |
| Fausse | 1 |

- **Le cas faux** (famille 253, Barrington) affirme que les commutateurs itérés s'annulent dans tout groupe résoluble. Seule la série dérivée s'annule.
- **Les annotations forcées** présentent surtout des identités triviales comme le mécanisme d'un manuscrit.
- Détail des verdicts : [verdicts](pieces/revues/verdicts-annotations.jsonl).

### Études annexes : concepts et sections de navigation

On a retiré de l'index de référence les notes de concepts, ou les sections de sources, pièces, relations et liens.

| Index | Q : fusion R@10 | T2 : fusion R@10 |
|---|---|---|
| Complet | 0,942 | 0,650 |
| Sans notes de concepts | 0,944 | 0,633 |
| Sans sections de navigation | 0,945 | 0,617 |

Les écarts restent dans le bruit d'un échantillon de 60 questions. Ces parties n'aident ni ne gênent la recherche de façon mesurable.

## Lecture des critères fixés d'avance

| Critère | Seuil | Mesure sur T2 | Verdict |
|---|---|---|---|
| 1. Gain sur la référence | R@10 fusion +15 points et MRR +0,10 | +15,0 points ; +0,20 | atteint, au seuil exact |
| 2. Transfert contre témoin | R@10 +10 points | +13,3 points | atteint |
| 3. Sphères | gain positif dans au moins 2/3 des sphères | 8 sur 12 | atteint, au seuil exact |
| 4. Non-régression | N : R@10 −3 points au plus ; Q : R@5 −1 point au plus | 0 ; 0 | atteint |
| 5. Annotations et faux liens | au plus 10 % d'annotations injustifiées ; part de fiches sans rapport en hausse de 5 points au plus | 20 % ; −4 points | **non atteint** (première moitié) |

Sur T, les critères amendés (MRR +0,10 sur la référence, +0,05 sur le témoin) sont tout juste manqués : MRR +0,075 et +0,074.

## Ce que les chiffres ne disent pas

1. **Un gain de recherche ne prouve pas un transfert mathématique.** Plusieurs des plus grands gains viennent de fiches dont la seule annotation est jugée forcée : 233 (du rang 101 au rang 1), 301 (d'absent au rang 1) et 198. Une annotation forcée apporte quand même le vocabulaire de l'autre discipline, et le moteur la trouve. Le moteur récompense donc aussi bien le rapprochement trivial que le vrai transfert. Sans les annotations forcées ou fausses, le gain sur la référence n'est plus que de +8,3 points, et l'écart avec le témoin de +6,6 points.
2. **Un seul modèle a tout fait.** Rédacteurs, annotateurs et juges sont des agents Claude. Sur les 9 gains de la fusion, 7 concernent des questions qui partagent des mots rares avec l'annotation de leur fiche. Les annotateurs n'ont jamais vu les questions, mais les deux rôles ont pu penser au même rapprochement. Le gain mesuré peut donc surestimer ce que verrait une question écrite par une autre famille de modèles ou par un humain.
3. **Les échantillons sont petits.** Avec 60 questions T2, un écart de 15 points représente 9 questions. Les critères 1 et 3 sont atteints exactement au seuil.
4. **La fiche 64**, point de départ de l'expérience, est retrouvée dès la référence par les questions T2 qui la visent. Ce n'est plus le cas qui avait motivé le pilote : sa fiche a changé depuis.

## Options pour l'auteur du carnet

1. **Ne pas généraliser maintenant** (recommandation de la direction). On garde la rubrique dans les copies d'expérience seulement, et on ne modifie aucune fiche du carnet.
2. **Généraliser avec une revue obligatoire**, comme le prévoit la règle du critère 5. Chaque question de transfert passe par un relecteur distinct, et seules les questions jugées « justifiées » entrent dans la fiche. Le gain attendu est celui du bras filtré, et même un peu moins, puisque les partielles en sortiraient aussi : environ +8 points au rang 10 sur le jeu difficile, pour un coût d'au moins deux agents par lot de fiches.
3. **Refaire le test avec des questions venues d'ailleurs** avant de choisir : 60 questions de transfert difficile écrites par l'auteur ou par une autre famille de modèles, contre les mêmes quatre index, déjà construits.

Indépendamment de ce choix, le défaut de précision du moteur (quatre propositions non cibles sur cinq sans rapport) mérite son propre chantier. Il ne vient pas de la rubrique.

## Pièces

Tout se trouve dans [pieces/](pieces) :
- les questions gelées (W1, W2 et W3, empreintes dans le protocole) ;
- les résultats bruts par bras et par jeu ;
- les verdicts des trois relecteurs et la clé des bras ;
- le harnais de mesure, le calcul des métriques et le contrôle de recouvrement.

Les index et les copies du coffre sont restés dans un dossier de travail temporaire. On les reconstruit avec `index_vectoriel.py construire`.
