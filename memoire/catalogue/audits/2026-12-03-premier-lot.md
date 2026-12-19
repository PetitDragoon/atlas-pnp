# Audit du premier lot du catalogue étendu (3 décembre 2026)

## Questions et réponses

**Le catalogue écrit par GPT invente-t-il des outils ou déforme-t-il les énoncés ?** Pas sur ce lot : sur 159 lignes tirées au hasard dans huit sources, aucune n'est fausse ni inventée. 146 sont justes et 13 imprécises.

**Faut-il corriger la consigne avant de continuer ?** Le seuil d'arrêt (plus de 10 % de lignes fausses ou inventées sur une source) n'est atteint par aucune source. Les cinq défauts récurrents relevés plus bas ne déclenchent pas l'arrêt ; les corrections proposées sont des améliorations, à décider par l'auteur.

**Quel est le défaut le plus fréquent ?** Une formule lisible et courte, qui fait tout le contenu de l'outil (une borne, une égalité de définition), renvoyée à « [à compléter] ». C'est la cause des 13 lignes imprécises.

## Méthode

- Relecteur : Claude Opus 5.5, d'une autre famille que le rédacteur (GPT), conformément à la section « Extension à toute la bibliothèque et audit » de `memoire/catalogue-outils.md`.
- Échantillons : les huit fichiers `*.echantillon.json` de ce dossier (graine 20261203 ; 19 lignes pour Jukna 2017, qui n'en a que 19 ; 20 pour les autres).
- Lecture : chaque page PDF indiquée, ainsi que ses voisines, rendue en image par Ghostscript (110 dpi, 250 dpi pour un énoncé de Stepanov 1969), puis lue sur l'image. L'outil de lecture PDF intégré était indisponible (pas de `pdftoppm`).
- Verdicts et motifs ligne par ligne : `<source>.audit.json` dans ce dossier.
- Classement : **juste**, **imprécise** (sens juste, détail ou hypothèse manquante), **fausse**, **inventée** ; « MSC faux » et « non-outil » notés à part, sans compter comme faux.

## Résultats par source

| Source | Lignes | Juste | Imprécise | Fausse | Inventée | MSC faux | Non-outil | Fausse + inventée |
|---|---|---|---|---|---|---|---|---|
| Jukna 2017 | 19 | 17 | 2 | 0 | 0 | 0 | 2 | 0 % |
| Kedlaya 2019 | 20 | 20 | 0 | 0 | 0 | 0 | 1 | 0 % |
| Chevalley 1952 | 20 | 19 | 1 | 0 | 0 | 0 | 2 | 0 % |
| Bombieri 1974 | 20 | 14 | 6 | 0 | 0 | 0 | 3 | 0 % |
| Bombieri 2000 | 20 | 20 | 0 | 0 | 0 | 0 | 4 | 0 % |
| Kopparty 2013 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 % |
| Nordström 2016 | 20 | 20 | 0 | 0 | 0 | 0 | 3 | 0 % |
| Stepanov 1969 | 20 | 16 | 4 | 0 | 0 | 0 | 3 | 0 % |
| **Total** | **159** | **146** | **13** | **0** | **0** | **0** | **18** | **0 %** |

**Seuil.** Aucune source ne dépasse 10 %. Portée statistique : zéro erreur sur 20 lignes laisse un taux réel possible jusqu'à environ 14 % pour une source prise seule (borne à 95 %) ; sur les 159 lignes réunies, la borne tombe vers 2 %.

**Points forts constatés.** Les hypothèses sont reprises avec soin, y compris dans le texte russe : n impair, p > 9n², m ≤ √(p/3n), d < p^(n/2−1) chez Kopparty. Deux lignes repèrent même une coquille de la source : l'ordre des termes de I(Δ·Δ) chez Chevalley 1952, et l'écart d'une unité sur |S_j| chez Kopparty 2013. Aucun code MSC n'est hors sujet.

## Défauts récurrents et corrections proposées

### 1. Formule lisible renvoyée à « [à compléter] » (13 lignes imprécises sur 159 ; 28 lignes portent la marque)

La consigne interdit à raison de recopier une formule du texte extrait. Mais quand la formule est tout l'outil, la ligne devient inutilisable pour le rapprochement. Exemples : la borne de Weil (4) et la borne (8) chez Bombieri 1974 ; les lemmes 1 et 2 chez Stepanov 1969 ; la relation −1/(r−1) de la coloration vectorielle chez Jukna 2017 ; σ(X) = d(X) + d′(X) − I(X·Δ) chez Chevalley 1952.

**Correction de la consigne** (`cataloguer.py`, règle « Énoncé en mots », et `catalogue-outils.md`, Règles) :
« Quand une borne, une égalité ou une condition est le contenu même de l'outil, décris en mots sa forme et son ordre de grandeur, même si les constantes exactes sont illisibles (par exemple : "au plus le cardinal du corps plus un terme d'ordre racine carrée du cardinal, à constante dépendant du genre"). Réserve "[à compléter]" aux constantes et indices exacts. »
**Correction de la chaîne** : une ligne dont « Énoncé en mots » contient « [à compléter] » et qui porte « Formule à lire = oui » entre dans une file de lecture sur l'image avant la fusion, au lieu de passer directement au statut « catalogué ».

### 2. Non-outils catalogués (18 lignes sur 159, 11 %)

Remarques historiques (Stark ; Euler ; Davenport et Mordell), théorèmes seulement cités sans énoncé (Riemann–Roch dans trois sources), notations et vocabulaire (ord f, K_r, composantes d'un cycle, F_2, identification variables-arêtes), sous-règles d'une définition déjà cataloguée (l'instruction Forget du jeu Procureur–Défenseur), conventions (somme symétrique sur les zéros), usage banal de la récurrence. Cause probable : la phrase « Ajoute aussi les outils non numérotés que le texte nomme et utilise » de `cataloguer.py`.

**Correction de la consigne** : remplacer cette phrase par « Ajoute aussi les outils non numérotés que le texte énonce ou définit et utilise ensuite. Ne crée pas de ligne pour : une remarque historique ou une attribution ; un théorème seulement cité sans énoncé dans le passage ; une notation ou une convention ; un cas ou une règle qui fait partie d'une définition déjà cataloguée (mets-le dans la ligne de cette définition) ; un raisonnement générique (récurrence, linéarité de l'espérance) sans énoncé propre. » Le principe « aucun tri selon l'utilité » reste intact : on écarte ce qui n'est pas un outil, jamais un outil jugé peu utile.

### 3. Énoncé restitué de mémoire quand la page ne fait que nommer (4 lignes)

Le nombre chromatique et le nombre de clique chez Jukna 2017, le critère de multiplicité chez Stepanov 1969 (la page renvoie seulement à un autre ouvrage), les trois valeurs du symbole de Legendre. Les énoncés sont justes, mais ils viennent de la mémoire du modèle, contre la règle « Rien d'inventé ».

**Correction de la consigne** : « Si le passage ne fait que nommer un outil ou renvoyer à une autre source, n'écris pas son énoncé de mémoire : ou bien ne crée pas de ligne (défaut 2), ou bien écris dans "Énoncé en mots" : "nommé seulement ; énoncé dans [renvoi de la source]". »

### 4. Écart entre la norme et la chaîne : types et pages (39 lignes et toutes les lignes)

- **Types.** 39 lignes sur 159 (25 %) ont le type `fait` (32), `notation` (6) ou `conjecture` (1). Ces types sont permis par `cataloguer.py` (ensemble `TYPES`), mais absents de la liste de `catalogue-outils.md`. **Correction** : aligner la norme sur la chaîne pour `fait` et `conjecture`, et retirer `notation` de `TYPES` (une notation rejoint la ligne de l'objet qu'elle désigne, défaut 2).
- **Pages.** La norme demande « la page imprimée, et entre parenthèses la page du PDF si elle diffère », mais `cataloguer.py` demande la seule page PDF. Les pages imprimées diffèrent pourtant fortement : 53 à 56 chez Chevalley 1952, 234 à 240 chez Bombieri 1974, 1171 à 1181 chez Stepanov 1969. **Correction** : garder la page PDF à la saisie (elle est contrôlable automatiquement), et ajouter un décalage par source dans `sources.json`, que la fusion convertit en « page imprimée (page PDF) ». Sinon, modifier la norme pour n'exiger que la page PDF.

Toutes les lignes auditées étaient à la bonne page ou à sa voisine immédiate : aucun décalage de page n'a été constaté.

### 5. Noms d'outil fabriqués (défaut mineur, sans effet sur le verdict)

« We have also » (Bombieri 1974), « (2) » pour l'équation fonctionnelle, « Выразить интересующую нас величину » (Stepanov 1969), « Lemma 7 (Proof) » (Kopparty 2013). Les premiers mots d'une phrase ne sont pas un nom d'outil et gênent la recherche par les mots.

**Correction de la consigne** (règle « Outil ») : « À défaut de nom ou de numéro dans la source, donne un nom descriptif court entre crochets, par exemple [équation fonctionnelle (2)] ; n'utilise jamais les premiers mots d'une phrase du texte. »

## Remarques hors du périmètre de l'audit

- Bombieri 1974 est rédigé en anglais (seul l'en-tête du Séminaire Bourbaki est en français), et non en français.
- Le fichier de Chevalley 1952 porte le nom « Weil - Hypothese de Riemann pour les corps de fonctions II (Bourbaki 1).pdf », alors que l'exposé est signé Claude Chevalley et daté de mars 1949 en tête. La clé et l'année dans `bibliographie.csv` mériteraient une vérification (date de l'exposé ou date de l'édition).
