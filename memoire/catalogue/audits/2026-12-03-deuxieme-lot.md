# Audit du deuxième lot du catalogue étendu (3 décembre 2026)

## Questions et réponses

**La consigne corrigée a-t-elle porté ?** Oui, sur les quatre défauts visés. Sur 100 lignes tirées dans cinq sources, une seule porte « [à compléter] » (contre 28 sur 159 au premier lot), aucun nom d'outil n'est fait des premiers mots d'une phrase, aucun énoncé complet n'est restitué de mémoire pour un outil seulement nommé, et les non-outils tombent de 11 % à 3 %.

**Faut-il corriger la consigne avant de continuer ?** Non. Aucune ligne n'est fausse ni inventée ; le seuil d'arrêt (plus de 10 % de lignes fausses ou inventées sur une source) n'est atteint par aucune source.

**Quel défaut reste-t-il ?** Un défaut plus discret que l'ancien : trois lignes ajoutent à un énoncé lu sur la page un détail venu de la mémoire du modèle (une hypothèse ou un ordre de grandeur absents de la page), et une ligne fond deux passages de pages différentes sous une seule page.

## Méthode

- Relecteur : Claude Opus 5.5, d'une autre famille que le rédacteur (GPT), selon la section « Extension à toute la bibliothèque et audit » de `memoire/catalogue-outils.md`, avec la même grille que le [premier lot](2026-12-03-premier-lot.md).
- Échantillons : `nordstrom-2008`, `krokhin-2022`, `borger-2009`, `kowalski-2013`, `poonen-2004` (`*.echantillon.json`, graine 20261203, 20 lignes chacun). Ce sont les premières sources cataloguées avec la consigne corrigée.
- Lecture : chaque page PDF indiquée, rendue en image par Ghostscript à 110 dpi, avec la page voisine quand l'énoncé déborde (Nordström 2008 p. 13-14, Kowalski 2013 p. 14-15 et 17-18, Poonen 2004 p. 5-6). Quand une phrase de la ligne manquait sur la page, le texte extrait des pages voisines a servi à la retrouver (Borger 2009 : page 7).
- Verdicts et motifs ligne par ligne : `<source>.audit.json` dans ce dossier.
- Classement : **juste**, **imprécise** (sens juste, détail ou hypothèse manquante ou ajoutée), **fausse**, **inventée** ; « MSC faux » et « non-outil » notés à part, sans compter comme faux.

## Résultats par source

| Source | Lignes | Juste | Imprécise | Fausse | Inventée | MSC faux | Non-outil | Fausse + inventée |
|---|---|---|---|---|---|---|---|---|
| Nordström 2008 | 20 | 20 | 0 | 0 | 0 | 0 | 1 | 0 % |
| Krokhin 2022 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 % |
| Borger 2009 | 20 | 18 | 2 | 0 | 0 | 0 | 1 | 0 % |
| Kowalski 2013 | 20 | 18 | 2 | 0 | 0 | 0 | 1 | 0 % |
| Poonen 2004 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 % |
| **Total** | **100** | **96** | **4** | **0** | **0** | **0** | **3** | **0 %** |

**Seuil.** Aucune source ne dépasse 10 %. Portée statistique : zéro erreur sur 20 lignes laisse un taux réel possible jusqu'à environ 14 % pour une source prise seule (borne à 95 %) ; sur les 100 lignes réunies, la borne tombe vers 3 %.

**Points forts constatés.** Toutes les lignes sont à la bonne page ou à sa voisine immédiate, sauf la moitié d'une ligne de Borger 2009 (défaut nouveau 2). Les hypothèses fines sont reprises : k ≥ 6 chez Nordström 2008, dim W ≤ r² − 1 et l'absence de section rationnelle chez Kowalski 2013, e ≤ d/(m+1) chez Poonen 2004. Deux lignes repèrent des coquilles de la source : l'application de l'exemple 3.1 de Krokhin 2022 (négatifs vers 0, le reste vers 1) envoie (1,0,0) sur un triplet constant, et la formule de la page 18 de Kowalski 2013 tend vers 0 alors que le texte la minore par une constante positive. Aucun code MSC n'est hors sujet.

## Les quatre défauts corrigés, comparés au premier lot

| Défaut visé par la correction | Premier lot (159 lignes) | Deuxième lot (100 lignes) | Toutes les lignes des cinq sources (507) |
|---|---|---|---|
| Lignes imprécises | 13 (8 %) | 4 (4 %) | non mesuré |
| « [à compléter] » | 28 (18 %) | 1 (1 %) | 2 (0,4 %) |
| Énoncé restitué de mémoire pour un outil seulement nommé | 4 | 0 | non mesuré |
| Nom d'outil fait des premiers mots d'une phrase | 4 | 0 | non mesuré |
| Non-outils | 18 (11 %) | 3 (3 %) | non mesuré |
| Type hors de la liste de la norme | 6 « notation » (type retiré depuis) | 1 « transformation » | 1 « transformation » |

La dernière colonne vient d'un comptage automatique, en lecture seule, des réponses de `memoire/catalogue/lots/` pour ces cinq sources.

- **Formules.** Le défaut principal du premier lot a disparu : les bornes et égalités qui font l'outil sont décrites en mots (κ_p/p avec erreur en p^(-3/2) chez Kowalski 2013, fraction q^(-(m+1)e) chez Poonen 2004, largeur au plus W(F) + log L chez Nordström 2008). 43 lignes sur 100 gardent la marque « Formule à lire = oui », mais leur énoncé reste utilisable sans l'image. Aucune des quatre lignes imprécises ne l'est pour une formule différée.
- **[à compléter].** La seule occurrence de l'échantillon (Kowalski 2013, résultat de rareté des éléments non pseudo-Anosov) est mal employée : elle porte sur des exceptions que la source elle-même ne précise pas, et l'énoncé le dit déjà.
- **Noms.** 33 lignes sur 100 ont un nom descriptif entre crochets, bien formé (« [longueur polynomiale en espace constant] », « [troncature du nombre de diviseurs premiers] »). Les autres portent le numéro ou le nom de la source.
- **Non-outils restants (3).** Une incise (« P est clos par complément », Nordström 2008), une remarque de motivation (l'anneau des entiers est initial, Borger 2009), un rappel de l'état de l'art dans une parenthèse (Kowalski 2013, premiers dont le translaté de deux est presque premier). Les trois tombent sous les exclusions de la consigne corrigée (raisonnement générique, remarque, théorème seulement cité) ; le défaut est rare, il n'a pas disparu.

## Défauts nouveaux

### 1. Complément de mémoire ajouté à un énoncé lu (3 lignes imprécises)

L'énoncé vient bien de la page, mais la ligne y ajoute un élément absent de la page, vrai en général, que le modèle tire de sa mémoire :

- Borger 2009, constructibilité de l'image directe à support propre : la page dit « constructible, donc lisse hors d'un ensemble fini de premiers » ; la ligne ajoute que le faisceau « devient constant après une extension finie ».
- Kowalski 2013, classification des classes de difféomorphismes : la page prend g ≥ 1, la ligne pose un genre supérieur à un.
- Kowalski 2013, premiers dont le translaté de deux est presque premier : la page dit seulement « du bon ordre de grandeur », la ligne donne l'ordre x/(log x)².

C'est la forme atténuée du défaut 3 du premier lot : la consigne interdit l'énoncé de mémoire pour un outil seulement nommé, mais rien n'interdit le complément de mémoire d'un énoncé lu. **Correction possible** (règle « Énoncé en mots ») : « N'ajoute à l'énoncé aucune hypothèse, borne ou conséquence qui ne figure pas dans le passage, même si tu la sais vraie. »

### 2. Deux passages fondus sous une seule page (1 ligne imprécise)

Borger 2009, foncteur d'oubli de la base : la définition est page 2, la propriété « fidèle sans être plein » page 7. Le lot couvrait les deux pages ; la ligne les a fusionnées en gardant la page 2. **Correction possible** : « Une ligne ne reprend que le passage de la page indiquée et de sa voisine ; si un même outil reçoit une propriété plus loin, crée une seconde ligne à cette page ou indique les deux pages. »

### 3. Défauts mineurs, sans effet sur le verdict

- **Méta-commentaires.** 11 énoncés sur 100 parlent du texte au lieu de l'outil (« Le passage énonce que… », « Dans la partie reproduite… », « le complément du produit transcrit page 18 tend vers zéro »). Ils ne faussent rien mais ajoutent du bruit à la recherche par le sens. Deux d'entre eux portent une remarque critique sur une coquille de la source : sa place serait une colonne de remarque, pas « Énoncé en mots ».
- **Type hors liste.** Une ligne de Poonen 2004 (déshomogénéisation) a le type `transformation`, absent de la liste de la norme ; le contrôle automatique de la chaîne devrait le refuser.

## Verdict

Aucune source n'atteint le seuil fixé d'avance (plus de 10 % de lignes fausses ou inventées) : la vague peut continuer sans nouvelle correction obligatoire. Les corrections du premier lot ont porté sur les quatre défauts visés. Les deux corrections proposées ci-dessus (pas de complément de mémoire, une page par passage) sont des améliorations à décider par l'auteur, comme celles du premier lot.

## Remarque hors du périmètre de l'audit

Le fichier de Kowalski porte l'année 2012 dans son nom (« Sieve in discrete groups, especially sparse (2012).pdf »), alors que la clé de la source est « Kowalski 2013 ». L'écart tient sans doute à la date de prépublication et à celle des actes ; la clé de `bibliographie.csv` mérite une vérification.
