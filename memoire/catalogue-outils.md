# Catalogue des outils mathématiques : norme (2 décembre 2026)

## Questions et réponses

**Comment savoir qu'un outil existe quelque part en mathématiques sans avoir à deviner d'avance lequel servira ?** On catalogue tous les outils de chaque source, sans tri, à raison de quelques lignes par outil, et on range chacun dans la classification officielle des mathématiques (MSC 2020). La lecture approfondie n'est déclenchée que par un rapprochement constaté, par exemple un « Manque » du carnet qui ressemble à un « Fournit » du catalogue.

**Pourquoi ne pas choisir les chapitres utiles ?** Décision de l'auteur du carnet, 2 décembre 2026 : un outil sert souvent là où on ne l'attendait pas, donc tout choix selon l'utilité supposée est exclu, comme l'est le classement par proximité avec P contre NP. On évite seulement les doublons : un même outil présent dans plusieurs sources forme une seule entrée, avec toutes ses sources.

## Deux opérations séparées

| Opération | Portée | Coût | Qui la déclenche |
|---|---|---|---|
| **Cataloguer** | Tout outil de toute source, sans tri : définitions, théorèmes, lemmes, propositions, inégalités, constructions, techniques nommées | Faible : une ligne par outil | Le plan de couverture (sources, puis branches MSC vides) |
| **Lire en profondeur** | Un énoncé et sa preuve, formules lues sur l'image, fiche de méthode du carnet | Élevé (revue-livre, ou analyse-puissance-3 pour un scan) | Un rapprochement constaté (Manque contre Fournit, pont caché, blocage nommé) |

## Une ligne du catalogue

Fichier `memoire/catalogue-outils.csv`, séparateur « ; », en-tête :

`ID;Outil;Type;Énoncé en mots;Fournit;Hypothèses;Cadre;Famille;MSC;Source;Page;Formule à lire sur l'image;Doublon de;Statut`

- **ID** : `OUT-` suivi d'un numéro, attribué à la fusion.
- **Outil** : le nom que la source lui donne (« Théorème 9.28 », « inégalité de Bonami »), dans la langue de la source.
- **Type** : définition, théorème, lemme, proposition, corollaire, fait, conjecture, inégalité, construction, technique ou exemple (fait et conjecture ajoutés, notation retirée, après l'audit du 3 décembre 2026).
- **Énoncé en mots** : une ou deux phrases en français, sans formule recopiée de mémoire. Si l'énoncé exact tient à une formule mal extraite, la colonne « Formule à lire sur l'image » vaut `oui`.
- **Fournit** : ce que l'outil fabrique, décrit par sa fonction en mots neutres, dans le vocabulaire de `familles-methodes.md`, sans nom de méthode ni d'auteur. C'est la colonne que le rapprochement compare aux « Manque » du carnet.
- **Hypothèses** : ce qui rend l'outil applicable.
- **Cadre** : l'objet sur lequel il porte (fonctions booléennes, courbes sur un corps fini, graphes…).
- **Famille** : une ou deux familles de `familles-methodes.md`.
- **MSC** : un code principal de MSC 2020, au niveau le plus fin que la source permet d'établir, puis des codes secondaires séparés par des virgules. Une branche ou un niveau incertain s'écrit `?`.
- **Source** : la clé « Nom année » de `bibliographie.csv`. **Page** : la page imprimée, et entre parenthèses la page du PDF si elle diffère.
- **Doublon de** : vide à la saisie, rempli à la fusion.
- **Statut** : `catalogué` (ligne écrite d'après le texte), `lu` (énoncé contrôlé sur l'image) ou `fiché` (fiche du carnet).

## Règles

- Rien d'inventé : chaque ligne vient du passage de la source à la page indiquée. Un énoncé qui n'a pas été lu en entier porte `[à compléter]`.
- Aucune sélection selon l'utilité supposée. Les exemples et exercices ne sont catalogués que s'ils introduisent un outil réutilisé ailleurs dans la source.
- Formules : le texte extrait par Ghostscript abîme les indices, les exposants et les sommes. On ne recopie pas une formule d'après ce texte ; on marque `oui` dans « Formule à lire sur l'image ».
- Sources de remplissage, dans l'ordre : les ouvrages de la bibliothèque, chacun en entier ; les colonnes « Rôle dans la preuve » des travaux antérieurs de la repasse ; puis, pour chaque branche MSC sans entrée, une source de survol, puis un ouvrage de référence.

## Témoin

Premier ouvrage : R. O'Donnell, *Analysis of Boolean Functions* (2014). Il a été choisi parce que sa couche de texte est fiable et que son texte est en accès libre, et non pour son utilité supposée. Le témoin fixe le format avant l'extension à toute la bibliothèque.

## Extension à toute la bibliothèque et audit (règle fixée le 3 décembre 2026, avant les premiers lots)

Décision de l'auteur : étendre d'abord le catalogue à toute la bibliothèque avec la consigne actuelle, puis chercher la meilleure technique d'annotation par des tests sur des échantillons variés.

- **Chaîne.** `memoire/catalogue/etendre.py` : sources de `memoire/catalogue/sources.json` (47 fichiers, 44 travaux ; une seule version par travail), lots de 30 pages, GPT sans outils, contrôle automatique, réponses dans `memoire/catalogue/lots/<source>/`. Le texte extrait des livres et les journaux de GPT restent dans `bibliotheque/.extraits/`, hors git. Ordre de passage : taille croissante (coût), jamais l'utilité supposée.
- **Audit par une autre famille.** Pour chaque source, un relecteur Claude reçoit 20 lignes tirées au hasard (graine 20261203, toutes les lignes si la source en a moins de 20) et lit la page du PDF sur l'image. Il classe chaque ligne : **juste** ; **imprécise** (sens juste, détail ou hypothèse manquante) ; **fausse** (énoncé déformé, hypothèse inventée, mauvais objet) ; **inventée** (aucun outil de ce nom à cette page) ; et note séparément un code MSC manifestement faux.
- **Seuil d'arrêt.** Si, sur une source, les lignes fausses ou inventées dépassent 10 % de l'échantillon, on corrige la consigne avant les sources suivantes, et l'on reprend celle-ci. Les lignes imprécises et les codes MSC faux sont comptés et publiés ; ils ne déclenchent pas l'arrêt.
- **Scans.** Cantor 1891 et Weyl 1916 n'ont pas de couche de texte : ils seront catalogués à part, sur l'image.

**Corrections de la consigne après l'audit du premier lot (3 décembre 2026).** Audit de 159 lignes sur l'image ([rapport](catalogue/audits/2026-12-03-premier-lot.md)) : aucune fausse ni inventée, 13 imprécises, 18 non-outils. Seuil non atteint ; la consigne est tout de même précisée avant la vague, sans toucher à la colonne « Fournit » (réservée aux tests d'annotation) : formules décrites en mots quand elles font l'outil, non-outils exclus (jamais un outil jugé peu utile), aucun énoncé restitué de mémoire, noms descriptifs entre crochets, type « notation » retiré. Les huit premières sources gardent leurs lignes de la première consigne (copie : `catalogue/lots/cataloguer-consigne-v1.py.txt`). Les pages restent des pages PDF ; le décalage vers la page imprimée sera appliqué par source à la fusion.

**Seconde précision, après l'audit du deuxième lot (3 décembre 2026, vers 17 h 30).** Audit de 100 lignes ([rapport](catalogue/audits/2026-12-03-deuxieme-lot.md)) : 96 justes, 4 imprécises, aucune fausse ni inventée ; les corrections ont porté (« [à compléter] » de 18 % à 1 %, non-outils de 11 % à 3 %). Défaut nouveau : des ajouts vrais mais absents de la page. La consigne interdit désormais tout ajout, décrit l'outil plutôt que le texte et donne la page de l'énoncé. La vague a été relancée ; les lots déjà faits gardent la consigne précédente.

**Troisième audit (3 décembre 2026, soir).** 320 lignes de 16 sources, lues sur l'image par quatre relecteurs Claude ([rapport](catalogue/audits/2026-12-03-troisieme-lot.md)) : 282 justes, 36 imprécises, 2 fausses (Kazhdan 1984, Saptharishi 2014), aucune inventée. Aucune source n'atteint le seuil ; la consigne ne change pas en cours de vague. Les ajouts de mémoire deviennent rares (3 sur 240 avec la seconde précision), mais des détails viennent de pages éloignées. Erreur de chaîne corrigée : le tirage d'audit prenait parfois une autre version du PDF que celle cataloguée. Les défauts restants sont reportés à la fusion (contrôles mécaniques) et aux tests d'annotation (statut théorème ou conjecture, colonne de pages distincte).

**Quatrième audit et fin de la vague (3 décembre 2026, nuit).** La vague a catalogué les 41 sources : 27 926 lignes, sans échec. Les 12 dernières sources ont été auditées sur 240 lignes, lues sur l'image par quatre relecteurs Claude ([rapport](catalogue/audits/2026-12-03-quatrieme-lot.md)) : 225 justes, 15 imprécises, aucune fausse, aucune inventée. Sur les quatre audits réunis, 819 lignes de 41 sources donnent 2 fausses et aucune inventée. Le défaut principal est désormais la formule laissée « [à compléter] » alors que la page la donne (736 lignes sur 27 926 portent la marque). Il passe aux contrôles de la fusion, avec les lignes qui nomment un lemme à la page où il est seulement appliqué.

**Fusion de la vague (3 décembre 2026, nuit).** `python3 -I memoire/catalogue/fusionner.py vague` verse les 41 sources dans `catalogue-outils.csv`. Le catalogue compte désormais **27 914 outils** : les 1 087 du témoin O'Donnell, inchangés, et 26 827 lignes nouvelles. 12 lignes mal formées ont été écartées au contrôle. Une relance donne un fichier identique : les identifiants `OUT-…` restent stables, y compris quand deux lignes d'une source partagent nom et page. Deux colonnes sont ajoutées :
- **Page imprimée.** Elle vient d'un décalage estimé par source, à partir des numéros lus en tête et en pied des pages extraites (`catalogue/decalages.json`). Le décalage est retenu pour 36 sources sur 41, quand au moins 30 % des pages l'appuient. Les cinq autres (Bost 1996, Deligne 1974, Jacquet 1985, Rallis 1984, Nordström 2016) gardent seulement la page du PDF.
- **Contrôles.** Les contrôles mécaniques demandés par les audits 3 et 4 signalent sans rien corriger :
  - `renvoi_page`, une page éloignée citée dans l'énoncé : 1 071 signalements ;
  - `a_completer`, « [à compléter] » : 708 ;
  - `rappel_de`, un résultat numéroté déjà catalogué plus tôt dans la même source, donc probablement cité et non énoncé : 495 ;
  - `msc_inconnu`, un code MSC « ? » : 421 ;
  - `fournit_double`, la même ligne « Fournit » mot pour mot dans une même source : 87 ;
  - `remplissage`, une valeur de remplissage : 4.

  2 629 lignes portent au moins un contrôle.

La colonne « Doublon de » relie 2 089 outils de même nom, dont 1 105 entre deux livres différents, comme « union bound », « Fourier transform » ou « Möbius inversion ». Elle ne relie pas les noms numérotés, les noms génériques (« Claim ») ni les noms très courts. La clé de nom garde désormais les lettres grecques : avant, « ψ(x) » et « ϑ(x) » passaient pour doublons. Sauvegarde du catalogue avant fusion : `.sauvegardes/2026-12-03-catalogue-outils-avant-fusion.csv`.
