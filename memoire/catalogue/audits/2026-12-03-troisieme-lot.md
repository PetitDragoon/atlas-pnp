# Audit du troisième lot du catalogue étendu (3 décembre 2026)

## Questions et réponses

**La vague peut-elle continuer sans corriger la consigne ?** Oui. Sur 320 lignes tirées dans 16 sources, 2 sont fausses et aucune n'est inventée. La source la plus touchée en a une sur 20 (5 %), sous le seuil d'arrêt de 10 % fixé d'avance.

**La seconde précision de la consigne (aucun ajout absent de la page) a-t-elle porté ?** En partie seulement. Les ajouts de mémoire repérés tombent à 3 sur 240 lignes, mais la part de lignes imprécises ne baisse pas (12 % contre 10 % avec la consigne précédente, sur des sources différentes). L'imprécision dominante a changé de forme : des détails pris plusieurs pages plus loin, et des formules laissées « [à compléter] » dans deux livres très denses.

**Qu'a-t-on trouvé d'autre ?** Une erreur de chaîne, sans effet sur le catalogue : l'outil de tirage désignait, pour Fleming 2019, une autre version du PDF que celle qui a été cataloguée. Elle est corrigée.

## Méthode

- Quatre relecteurs Claude Opus 5.5, une autre famille que le rédacteur (GPT), quatre sources chacun, avec une consigne commune (grille des deux premiers lots, plus quatre indicateurs : ajout de mémoire, méta-commentaire, écart de page au-delà de la voisine, non-outil). Les relecteurs n'ont lu ni les rapports d'audit précédents, ni `memoire/evaluation/`.
- Échantillons : 20 lignes par source, graine 20261203 (`etendre.py audit`).
- Lecture : chaque page rendue en image par Ghostscript à 110 dpi, avec la page voisine quand l'énoncé déborde. Le texte extrait n'a servi qu'à situer un passage.
- Verdicts ligne par ligne : `<source>.audit.json` dans ce dossier.
- Versions de la consigne : quatre sources ont été faites avant la seconde précision (« corrigée une fois »), douze après (« corrigée deux fois »).

## Résultats par source

| Source | Consigne | Juste | Imprécise | Fausse | Inventée | Non-outil | Ajout de mémoire | Méta | Écart de page |
|---|---|---|---|---|---|---|---|---|---|
| Blum 2017 (preuve réfutée) | 1 fois | 16 | 4 | 0 | 0 | 2 | 0 | 1 | 0 |
| Saptharishi 2014 | 1 fois | 18 | 1 | **1** | 0 | 0 | 0 | 0 | 0 |
| Deligne 1974 | 1 fois | 18 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| van Frankenhuijsen 2008 | 1 fois | 19 | 1 | 0 | 0 | 2 | 0 | 0 | 0 |
| Fleming 2019 | 2 fois | 19 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| Shpilka 2010 | 2 fois | 19 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| Buss et Nordström 2021 | 2 fois | 17 | 3 | 0 | 0 | 2 | 0 | 1 | 1 |
| Heath-Brown 2002 | 2 fois | 17 | 3 | 0 | 0 | 2 | 0 | 0 | 0 |
| Bost 1996 | 2 fois | 13 | 7 | 0 | 0 | 1 | 1 | 0 | 0 |
| Gan 2012 | 2 fois | 17 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jacquet 1985 | 2 fois | 17 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| Kazhdan 1984 | 2 fois | 17 | 2 | **1** | 0 | 0 | 1 | 0 | 0 |
| Kubota 1969 | 2 fois | 18 | 2 | 0 | 0 | 1 | 0 | 0 | 0 |
| Kudla 1996 | 2 fois | 19 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Zhu 2025 | 2 fois | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Rallis 1984 | 2 fois | 18 | 2 | 0 | 0 | 1 | 0 | 0 | 0 |
| **Consigne corrigée une fois (80)** | | **71** | **8** | **1** | **0** | **4** | **0** | **1** | **0** |
| **Consigne corrigée deux fois (240)** | | **211** | **28** | **1** | **0** | **9** | **3** | **1** | **2** |
| **Total (320)** | | **282** | **36** | **2** | **0** | **13** | **3** | **2** | **2** |

Aucun code MSC n'est hors sujet. Sur Blum 2017, les 20 énoncés portent bien la marque « [preuve réfutée] ».

**Portée statistique.** Sur 320 lignes, 2 fausses donnent un taux de 0,6 %, avec une borne haute à 95 % vers 2 %. La comparaison entre les deux versions de la consigne porte sur des sources différentes (algèbre et théorie des nombres d'un côté, formes automorphes surtout de l'autre) : elle ne mesure pas l'effet de la consigne seule.

## Les deux lignes fausses

- **Kazhdan 1984, théorème 1.4.2 (p. 54).** La page donne un facteur μ(h)², où μ est défini page 25. La ligne parle de « la racine carrée du facteur modulaire », une notion que la page n'emploie pas : le complément de mémoire fausse la formule d'un facteur μ(h). Consigne corrigée deux fois.
- **Saptharishi 2014, lemme 24 (p. 31).** La page pose ε = log d / (c√d) avec c grande ; la ligne écrit « une constante assez grande fois log d/√d » : la constante passe du dénominateur au numérateur. Consigne corrigée une fois.

## Défauts récurrents

1. **Détails pris plus loin que la page voisine.** La ligne cite sa page, mais un détail vrai vient de plusieurs pages plus loin (Buss et Nordström 9→11 et 61→78, Heath-Brown 7→10 et 37→46). Ce défaut touche surtout les sources faites avec la seconde précision, qui demande la page de l'énoncé : [Inférence] le modèle écrit alors « comme le précise la page N » dans l'énoncé, ce qui mêle la description du document à celle de l'outil. Tous les renvois vérifiés sont exacts.
2. **Formules lisibles laissées « [à compléter] ».** Neuf des quinze imprécisions de Bost, Gan, Jacquet et Kazhdan, surtout Bost 1996 et Jacquet 1985. Ce n'est pas un effet général de la seconde précision : sur toutes les réponses, la part de lignes qui portent « [à compléter] » reste vers 4 % avant comme après (63 sur 1 478, puis 149 sur 3 877).
3. **Hypothèses resserrées ou détails ajoutés**, rares et vrais (t > 0 au lieu de t ≥ 0 chez Kubota, « cas métaplectique » chez Kudla, « dans VNP » chez Saptharishi).
4. **Non-outils**, 13 sur 320 (4 %) : motivations, annonces de plan, remarques non démontrées, une question citée en introduction.

## Défauts nouveaux

1. **Mauvais PDF au tirage (erreur de chaîne, corrigée).** Deux fichiers de `sources.json` portent la clé « Fleming 2019 » : la version cataloguée (révision 5, 168 pages) et une version antérieure de 163 pages, marquée « même travail ». `echantillon_audit` prenait la première ligne de la clé. Le relecteur l'a vu (pages 165 et 166 inexistantes dans le fichier désigné) et a audité sur la bonne version. Le tirage ne retient plus que la version cataloguée. Les deux autres clés à plusieurs fichiers (Jukna 2012, Wigderson 2019) n'avaient pas encore été tirées.
2. **Statut conjectural effacé.** Chez Gan 2012, une paramétrisation que la page donne comme attendue, prouvée en petite dimension seulement, est décrite comme un fait. Classée imprécise. Un indicateur « statut » (théorème, conjecture, heuristique) serait utile pour les livres qui mêlent les trois.
3. **Restes techniques.** Une valeur de remplissage « pointPLACEHOLDER » dans la colonne Famille (van Frankenhuijsen 2008, seule occurrence dans toutes les réponses). Des codes MSC « ? » : c'est la marque que pose le contrôle automatique quand le code proposé n'existe pas, pas un code faux.
4. **Doublon interne.** Chez Saptharishi 2014, un problème ouvert de la page 6 revient sous un nom descriptif page 43.
5. **Coquille de la source corrigée sans le dire** (Heath-Brown 2002 : ω pour Ω).

## Verdict

Aucune source n'atteint le seuil d'arrêt : la vague continue sans changer la consigne. Changer la consigne en cours de vague multiplierait les versions dans le catalogue, alors que les défauts restants ne faussent rien. Ils sont reportés à deux étapes déjà prévues :

- **À la fusion** (`fusionner.py`), contrôles mécaniques : valeurs de remplissage, « [à compléter] », codes « ? », renvois de page écrits dans l'énoncé, doublons internes à une source.
- **Aux tests d'annotation** voulus par l'auteur, à comparer sous protocole gelé : un indicateur de statut (théorème, conjecture, heuristique) ; une colonne « pages » distincte de l'énoncé, pour que l'outil ne cite plus le document ; la consigne « pas de détail au-delà de la page voisine ».
