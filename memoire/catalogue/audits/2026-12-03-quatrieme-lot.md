# Audit du quatrième lot du catalogue étendu (3 décembre 2026)

## Questions et réponses

**Le catalogue des 41 sources est-il assez fidèle pour passer à la fusion ?** Oui. Sur ce lot, 240 lignes tirées dans les 12 dernières sources donnent 225 justes, 15 imprécises, aucune fausse et aucune inventée. Sur les quatre audits réunis, 819 lignes de 41 sources donnent 2 fausses et aucune inventée.

**Quel défaut domine maintenant ?** Les formules laissées « [à compléter] » alors que la page les donne : 6 des 15 lignes imprécises. Les trois relecteurs qui en ont rencontré proposent un indicateur dédié. Sur tout le catalogue, 736 lignes sur 27 926 (2,6 %) portent cette marque.

**Que change cet audit à la suite ?** Rien pour la consigne, puisque la vague est finie. Il précise les contrôles de la fusion et deux questions pour les tests d'annotation.

## Méthode

- Quatre relecteurs Claude Opus 5.5, une autre famille que le rédacteur (GPT), avec trois sources chacun. Leur consigne est celle du troisième audit, inchangée sauf la note propre à Blum 2017. Ils n'ont lu ni les rapports d'audit précédents, ni `memoire/evaluation/`.
- Échantillons : 20 lignes par source, graine 20261203 (`etendre.py audit`). Pour Wigderson 2019 et Jukna 2012, qui ont deux fichiers dans `sources.json`, le tirage a désigné la version cataloguée (correction du troisième audit).
- Lecture : chaque page est rendue en image par Ghostscript à 110 dpi, avec la page voisine quand l'énoncé déborde. Les relecteurs ont aussi ouvert les pages éloignées vers lesquelles renvoient certaines lignes.
- Les 12 sources ont toutes été cataloguées avec la consigne corrigée deux fois : tous leurs lots datent d'après 17 h 07, heure de la dernière modification de `cataloguer.py`.
- Verdicts ligne par ligne : `<source>.audit.json` dans ce dossier. Pour chaque fichier, la direction a recompté les verdicts et vérifié qu'ils concordent avec les comptes déclarés.

## Résultats par source

| Source | Juste | Imprécise | Fausse | Inventée | Non-outil | Ajout de mémoire | Méta | Écart de page |
|---|---|---|---|---|---|---|---|---|
| Arora 2009 | 19 | 1 | 0 | 0 | 0 | 0 | 2 | 0 |
| Wigderson 2019 | 18 | 2 | 0 | 0 | 3 | 1 | 1 | 0 |
| Jukna 2012 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Krajíček 2019 | 19 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| Saptharishi 2021 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gowers 2008 | 19 | 1 | 0 | 0 | 2 | 0 | 0 | 0 |
| Iwaniec 2004 | 16 | 4 | 0 | 0 | 1 | 0 | 0 | 0 |
| Friedlander 2010 | 19 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Schmidt 1976 | 19 | 1 | 0 | 0 | 2 | 0 | 0 | 0 |
| Katz 1980 | 18 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mok 2015 | 18 | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| Morgan 2007 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total (240)** | **225** | **15** | **0** | **0** | **9** | **1** | **3** | **3** |

Aucun code MSC n'est hors sujet. **Portée statistique.** Avec 0 ligne fausse sur 240, la borne haute à 95 % du taux est d'environ 1,2 %. Sur les quatre audits (819 lignes, 2 fausses), elle est d'environ 0,9 %.

## Bilan des quatre audits

| Audit | Sources | Lignes | Justes | Imprécises | Fausses | Inventées |
|---|---|---|---|---|---|---|
| Quatre audits réunis | 41 | 819 | 749 | 68 | 2 | 0 |
| dont le quatrième | 12 | 240 | 225 | 15 | 0 | 0 |

Toutes les sources cataloguées ont maintenant un échantillon audité.

## Les imprécisions

1. **Formule laissée « [à compléter] » alors qu'elle se lit sur la page**, dans 6 lignes : Katz 1980 (borne de 1.4.2.1, dont le terme additif est aussi perdu), Iwaniec 2004 (lemme 5.5 et majoration de r₂ₖ), Friedlander 2010 (facteur √2 du théorème 14.1), Wigderson 2019 (p. 309). Un cas de plus, chez Friedlander (théorème A.3), ne perd rien : la page elle-même ne fait que renvoyer à une condition numérotée.
2. **Lemme cité au lieu de l'énoncé**, dans 3 lignes : Mok 2015 (lemmes 5.3.1 et 5.7.6) et Krajíček 2019 (théorème 2.5.6). La ligne porte le nom d'un résultat, mais elle pointe une page où celui-ci est seulement appliqué ou évoqué, et elle paraphrase cet usage. L'énoncé est des dizaines de pages plus tôt.
3. **Adjectif mal attribué dans les hypothèses**, dans 2 lignes. Iwaniec 2004, théorème 11.39 : la ligne dit « multiplicative » pour la fonction, alors que c'est le caractère qui l'est. Schmidt 1976, p. 81 : elle dit « additif » pour le polynôme, alors que c'est l'équation qui l'est.
4. **Détail vrai mais absent de la page**, dans 3 lignes : Arora 2009 (espace fini, pris p. 466), Wigderson 2019 (« coordonnée par coordonnée »), Katz 1980 (mixité étendue aux groupes non tordus).
5. **Propriété omise**, dans 1 ligne : Gowers 2008 (intégrale orientée).

## Défauts récurrents

- **Renvois à des pages éloignées dans l'énoncé** (« la page 648 souligne… »), chez Krajíček, Katz, Mok, Iwaniec et Schmidt. Tous ceux qu'on a vérifiés sont exacts. La grille ne dit pas s'ils comptent comme « détail absent de la page » : deux relecteurs ne les ont pas comptés comme tels, un autre les a signalés. Le défaut est le même qu'au troisième audit. Il plaide pour une colonne « pages » distincte de l'énoncé.
- **Non-outils**, 9 sur 240 (4 %), surtout dans les livres de synthèse (Wigderson, Gowers) et chez Schmidt : motivations, remarques, rappels de chapitres antérieurs.
- **Codes MSC « ? »**, chez Krajíček, Saptharishi et Morgan. C'est la marque que pose le contrôle automatique quand le code proposé n'existe pas.
- **Faits élémentaires en double**, chez Jukna : deux pages donnent le même « Fournit » mot pour mot.
- **Coquille du livre corrigée sans le dire**, chez Arora (lemme 20.23). La ligne rétablit la bonne condition.

## Verdict

Aucune source n'atteint le seuil d'arrêt. La vague est terminée : 41 sources et 27 926 lignes, avant fusion. Les défauts relevés vont aux deux étapes déjà prévues.

- **À la fusion** (`fusionner.py`), contrôles mécaniques :
  - les 736 lignes « [à compléter] », à repasser sur la page, en priorité celles qui amputent une formule ;
  - les codes « ? » ;
  - les renvois de page écrits dans l'énoncé ;
  - les doublons internes à une source ;
  - les lignes dont le nom désigne un résultat numéroté énoncé à une autre page (à rapprocher de la ligne qui porte l'énoncé).
- **Aux tests d'annotation**, à comparer sous protocole gelé :
  - un indicateur `a_completer` dans la grille d'audit, en distinguant le trou qui ampute la page du trou derrière un simple renvoi ;
  - un indicateur « référence plutôt qu'énoncé » ;
  - la colonne « pages » ;
  - l'indicateur de statut (théorème, conjecture, heuristique) ;
  - une règle sur les corrections de coquilles par le rédacteur.

## Coût

Quatre relecteurs : environ 848 000 tokens au total (213 000, 191 000, 211 000 et 233 000), 343 appels d'outils, 5 à 7 minutes chacun.
