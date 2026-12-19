# État du catalogue OpenAI Math au 11 décembre 2026

Relevé de l'agent « Catalogue » du chantier 2, en lecture seule sur le dépôt public `github.com/openai/math`. Aucun code du dépôt n'a été exécuté et le dépôt n'a pas été cloné. Les pages et les JSON ont été lus avec `curl` : `CONTENTS.md` et `history.md` bruts, et les routes `commits`, `compare` et `git/trees` de l'API publique de GitHub.

## Révision consultée

| | Révision | Date (UTC) | Message |
|---|---|---|---|
| Figée dans le carnet (`catalogue.json`) | `3344da59991ed94f9ba711217b29c1d760badfa6` | 2026-11-25 00:18:47 | Merge pull request #6 (mise à jour du 24 novembre) |
| Tête de `main` au 11 décembre 2026 | `231fff3d84657fd4e36282e32c099d048bbe6b68` | 2026-12-05 01:03:54 | Merge pull request #7 from openai/codex/update-12-04 |

Deux commits séparent les deux révisions : `14ea6cac63e09eabec378c78c21b8c106640cc33` (2026-12-05 00:56:16 UTC), « Add six manuscripts on exotic four-spheres and the accompanying Lean formalization », puis sa fusion `231fff3d`. Aucun autre commit n'a été publié depuis. Le dépôt date cet ajout du 4 décembre 2026 dans `history.md`.

## Effectifs du catalogue à jour

`CONTENTS.md` annonce à la tête **736 manuscrits en 376 familles**, contre 730 en 375 à la révision figée. Le recomptage confirme ces nombres : 376 numéros de famille distincts et 736 liens PDF distincts. Le relevé automatique n'en trouvait d'abord que 735, parce que le chemin du manuscrit `Sharp-integral-fillings-in-CAT(0)-spaces` de la famille 337 contient des parenthèses. Une fois ce chemin compté, les 730 PDF de `catalogue.json` figurent tous dans le `CONTENTS.md` à jour.

Le carnet a 375 dossiers `fiches/openai-math-NNN/`. Leurs numéros coïncident exactement avec les 375 familles de `catalogue.json`. La seule famille du catalogue à jour qui manque au carnet est la 381.

## Famille manquante

**381 · Exotic four-spheres and the smooth Poincaré conjecture.** Ajoutée le 4 décembre 2026 (commit `14ea6cac`, fusionné par `231fff3d`). Elle comprend six manuscrits, une page Lean (`lean/docs/381.md`) et un défi de comparaison Lean (`lean/ComparatorChallenges/SmoothPoincare.lean` et `.json`). Le résumé du catalogue annonce que la conjecture de Poincaré lisse en dimension quatre est fausse, avec deux voies : l'homologie de Khovanov (modules de lasagnes d'écheveaux) et des degrés de monopôles non abéliens. Il annonce aussi des résultats sur le nouage lisse, l'invariant de Yamabe et le monoïde des sommes connexes. Cette description est celle du dépôt et n'a pas encore été vérifiée par une lecture.

Le catalogue ne donne aucun auteur. La première page de chacun des six PDF indique « OpenAI » pour seul auteur. Les liens ci-dessous sont fixés à la révision `231fff3d`. La taille et l'empreinte Git sont celles de l'arbre Git de cette révision.

| M | Titre | Auteur | PDF du dépôt | Octets | Empreinte Git (blob) |
|---|---|---|---|---:|---|
| M1 | Exotic four-spheres detected by Khovanov homology | OpenAI | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) | 1 365 676 | `a034a58af9c6fb7cf5ef050df60a3037b49ac85c` |
| M2 | Gluing, sweep operators and skein width in dimension four | OpenAI | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Gluing-sweep-operators-and-skein-width-in-dimension-four-December-4-2026/paper.pdf) | 871 950 | `2dab3133877991780e3b116c027013fd14532d73` |
| M3 | A smoothly knotted two-sphere with infinite cyclic knot group | OpenAI | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-December-4-2026/paper.pdf) | 673 739 | `3b50280f9d06eef5df9fe17d6bf63264b928801c` |
| M4 | Polynomial monopole degrees and infinitely many exotic four-spheres | OpenAI | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/paper.pdf) | 633 037 | `2ba106feb83db4301abb8e757a0935e48233c289` |
| M5 | The exact Yamabe invariant of an exotic four-sphere | OpenAI | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/paper.pdf) | 713 958 | `5e4d23db4d59c68317effa485bc8d35bb680552a` |
| M6 | The connected-sum monoid of smooth homotopy four-spheres | OpenAI | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026/paper.pdf) | 585 317 | `18e01d24b76ced608610a2ac45f42363bab4c78b` |

Les six PDF pèsent 4 843 677 octets (environ 4,8 Mo) en tout. Ils restent sous les seuils fixés (dix manuscrits, 80 Mo). Chaque dossier de manuscrit contient aussi un `README.md` d'environ 1,9 Ko et un sous-dossier `build/`, qui n'ont pas été téléchargés.

Aucune trace de la famille 381 n'existe dans le carnet. `memoire/bibliographie.csv` n'a aucune ligne pour ces six titres, et aucune fiche, relevé ou index Markdown ne mentionne `openai-math-381` ou « famille 381 ». Les dossiers `memoire/evaluation/` et `memoire/repasse-complete/` n'ont pas été consultés.

## Changements dans les familles existantes

**Aucun.** Trois contrôles concordent :

1. Le `diff` des deux `CONTENTS.md` ne contient que deux changements : la ligne d'effectifs (730/375 → 736/376) et l'ajout du bloc de la famille 381, après la famille 380. Aucun titre, résumé ou lien d'une famille existante n'a changé.
2. L'arbre `preprints/` passe de 761 à 767 dossiers. Les 761 dossiers de la révision figée gardent la même empreinte d'arbre Git à la tête, donc les mêmes octets pour tous leurs fichiers, PDF compris. Les six dossiers ajoutés sont ceux de la famille 381. Aucun dossier n'a été retiré.
3. Hors de `lean/OAI/`, le commit ne modifie que `CONTENTS.md`, `README.md` (4 417 octets aux deux révisions, contenu modifié) et `history.md` (ajout de l'entrée du 4 décembre 2026), et il ajoute `lean/ComparatorChallenges/SmoothPoincare.{lean,json}`. Les fichiers ajoutés sous `lean/OAI/AlgebraicTopology/` relèvent de la formalisation de la famille 381.

Les 730 empreintes de `catalogue.json` restent donc valides à la tête.

## Fichiers téléchargés

Ces fichiers sont dans le dossier neuf `/local/Desktop/PNP/bibliotheque/openai-math/381/`, hors git (règle `/bibliotheque/` de `.gitignore`). Ils ont été téléchargés depuis `https://raw.githubusercontent.com/openai/math/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/<dossier>/paper.pdf`, le 11 décembre 2026. L'empreinte Git recalculée (`git hash-object --no-filters`) concorde avec celle de l'arbre de la révision pour les six fichiers. Les noms `M1.pdf` à `M6.pdf` suivent la convention de `preparer.py` (`cache/NNN/M{i}.pdf`) et l'ordre du catalogue.

| Fichier | Dossier source dans `preprints/` | Octets | SHA-256 | Pages |
|---|---|---:|---|---:|
| `bibliotheque/openai-math/381/M1.pdf` | `Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026` | 1 365 676 | `fc2b9ce0c5a479ce7c5f6106cace0d3c5aa79b10eb64e9ee08b169982358961a` | 177 |
| `bibliotheque/openai-math/381/M2.pdf` | `Gluing-sweep-operators-and-skein-width-in-dimension-four-December-4-2026` | 871 950 | `8a0118b503dfd1490c1103d7bca1566686357d0958749cd2297e4d5024e5bcd7` | 90 |
| `bibliotheque/openai-math/381/M3.pdf` | `A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-December-4-2026` | 673 739 | `1e5cf1290c73babb77b5d00e92198ead15c60aae8443f20260fffe1059da57f9` | 43 |
| `bibliotheque/openai-math/381/M4.pdf` | `Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026` | 633 037 | `849f57b6c0224f7ef8532260edb41f5473f7e36f34e6e74edcfe1d9b01cadebc` | 57 |
| `bibliotheque/openai-math/381/M5.pdf` | `The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026` | 713 958 | `bf9023c8ef251774d71dd938545a05baf6e1807330e59e8bdca7cd46ce58d3b4` | 61 |
| `bibliotheque/openai-math/381/M6.pdf` | `The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026` | 585 317 | `4d678f600db20f4923c3ebb0958100068c4159d9c495f9cc93565a7c7938cb93` | 37 |

Au total : 4 843 677 octets et 465 pages.

**Textes paginés.** Ils ont été extraits avec Ghostscript, sans Poppler : `pdftotext` n'est pas installé sur cette machine. La commande est `gs -dSAFER -dBATCH -dNOPAUSE -sDEVICE=txtwrite`, avec une page par fichier. Les pages ont ensuite été réunies par un petit script lancé avec `python3 -I`. Chaque page commence par le marqueur `=== M{i} · PAGE PDF {n} ===`, exactement celui de `preparer.py` et de `valider_references`.

- Textes réunis : `/tmp/session` à `M6.txt`.
- Pages séparées : `/tmp/session`, etc.
- Qualité : `txtwrite` garde la mise en page avec beaucoup d'espaces. Les formules perdent leur structure, par exemple √ isolé sur une ligne ou indices détachés. Quelques mots sont collés, entre 0 et 0,02 % des mots selon le manuscrit (par exemple dans le résumé de M5). Pour vérifier une formule, il faut regarder la page du PDF.
- Le scratchpad est temporaire. Ces textes doivent être recopiés ou régénérés avant la lecture (voir plus bas).

## Procédure pour les lectures interne et publique de la famille 381

Elle reprend le README de l'outillage et `analyser.py`, adaptés à deux lecteurs Claude distincts au lieu d'un lecteur GPT‑6.2 Astra appelé par Codex.

### 0. Décisions préalables de la direction (l'outillage ne gère pas encore la famille 381)

1. **La révision est unique dans l'outillage.** `analyser.py` et `preparer.py` lisent une seule révision, `CATALOGUE["revision"]` (`3344da…`). Elle sert aux liens de `sources()`, à la validation des liens de `valider_references()` et au téléchargement. Or les PDF de la famille 381 n'existent pas à cette révision. Deux voies sont possibles :
   - **Recommandée :** ajouter un champ `revision` à l'entrée de la famille 381 dans `catalogue.json`, puis adapter ces trois points pour lire `famille.get("revision", CATALOGUE["revision"])`. Les 375 fiches existantes, qui citent `3344da…`, restent alors valides pour `controler_lot.py`.
   - Faire passer toute la révision globale à `231fff3d…`. Les 730 empreintes restent justes, puisque les octets sont identiques. En revanche, les liens des 375 fiches existantes, à `3344da…`, deviendraient « hors catalogue » pour `valider_references` et pour le contrôle de lot.
2. **Entrée proposée pour `catalogue.json`.** Elle n'a pas été écrite. La direction l'ajoute elle-même après décision :

```json
{"id": "381", "titre": "Exotic four-spheres and the smooth Poincaré conjecture",
 "revision": "231fff3d84657fd4e36282e32c099d048bbe6b68",
 "manuscrits": [
  {"titre": "Exotic four-spheres detected by Khovanov homology", "pdf": "preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf", "git_blob": "a034a58af9c6fb7cf5ef050df60a3037b49ac85c", "octets": 1365676},
  {"titre": "Gluing, sweep operators and skein width in dimension four", "pdf": "preprints/Gluing-sweep-operators-and-skein-width-in-dimension-four-December-4-2026/paper.pdf", "git_blob": "2dab3133877991780e3b116c027013fd14532d73", "octets": 871950},
  {"titre": "A smoothly knotted two-sphere with infinite cyclic knot group", "pdf": "preprints/A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-December-4-2026/paper.pdf", "git_blob": "3b50280f9d06eef5df9fe17d6bf63264b928801c", "octets": 673739},
  {"titre": "Polynomial monopole degrees and infinitely many exotic four-spheres", "pdf": "preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/paper.pdf", "git_blob": "2ba106feb83db4301abb8e757a0935e48233c289", "octets": 633037},
  {"titre": "The exact Yamabe invariant of an exotic four-sphere", "pdf": "preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/paper.pdf", "git_blob": "5e4d23db4d59c68317effa485bc8d35bb680552a", "octets": 713958},
  {"titre": "The connected-sum monoid of smooth homotopy four-spheres", "pdf": "preprints/The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026/paper.pdf", "git_blob": "18e01d24b76ced608610a2ac45f42363bab4c78b", "octets": 585317}
 ]}
```

3. **Textes à côté des PDF.** `sources()` exige `M{i}.txt` à côté de chaque `M{i}.pdf` dans le cache (`bibliotheque/openai-math/381/`). Le README demande de régénérer ces textes avec Poppler à partir de la copie vérifiée. Comme Poppler est absent, la direction peut l'installer, puis passer `--pdftotext`, ou bien recopier les textes Ghostscript du scratchpad, qui utilisent le même marqueur. Elle consigne ce choix dans le reçu. L'option `--sources-publiques` lève une erreur sans binaire `pdftotext`.
4. **Formalisation Lean.** La consigne interne renvoie à `formalization.yaml` dans `cache.parent.parent`, soit `bibliotheque/formalization.yaml` avec le cache `bibliotheque/openai-math`. Ce fichier n'a pas été téléchargé : l'autorisation ne couvrait que les PDF. Il en va de même pour `lean/docs/381.md` et `lean/ComparatorChallenges/SmoothPoincare.lean`. Les obtenir demande une autorisation distincte. D'après la règle du carnet sur le Lean d'OpenAI, on lit l'énoncé de la formalisation sans la recompiler. La fiche distingue alors la déclaration présente, la preuve compilée par d'autres et l'absence de reproduction locale.
5. **Effectifs.** Le README de l'outillage et `CONTROLES.md` annoncent 375 familles et 730 manuscrits, et indiquent que chaque famille a un lecteur GPT‑6.2 Astra. Après dépôt, ces textes doivent annoncer 376 et 736 et mentionner la famille 381, lue par des agents Claude.

### 1. Lecture publique (premier agent Claude, contexte neuf)

- Il reçoit uniquement le paquet des sources : les six PDF, les six textes paginés et la consigne `consigne_publique()` d'`analyser.py`, que `preparer_lecture_publique` écrit dans `SOURCES.md`. Sans Poppler, la direction compose ce paquet à la main, avec le même contenu. Le lecteur n'a accès ni au carnet, ni aux cycles, ni à la fiche interne.
- Il choisit lui-même le titre, la question, les exemples et les passages à expliquer. Il décrit le rôle de chaque manuscrit, les passages réellement contrôlés et leur page PDF.
- Chaque manuscrit a au moins un lien Markdown exact vers son PDF à la révision de la famille (`https://github.com/openai/math/blob/231fff3d…/<pdf encodé>`), suivi de `#page=N`, et cette page doit exister. Le validateur refuse les URL en clair, les chemins locaux, les mentions du laboratoire (`CYC-`, `PNP`, `../`, etc.), le HTML et les commentaires.
- Le lecteur dépose son texte dans `<brouillons>/public/381/PUBLICABLE.md`.

### 2. Lecture interne (second agent Claude, distinct du premier)

- Sa consigne est le texte que produit `consigne(famille, cache)` dans `analyser.py` : il est l'unique agent de la fiche, travaille en lecture seule, ne consulte jamais `un dossier personnel hors du projet` et n'effectue aucune opération Git. Il applique « Analyse Puissance 3 » au format d'une fiche, avec relevé des quantificateurs, contre-lecture adverse et passe sur les formules. Il dispose des trajectoires locales (`laboratoire/carte/recits-*.json`) et de `laboratoire/04_HYPOTHESES`. La direction génère ce texte sans lancer Codex, en appelant la fonction ou en recopiant son gabarit, et garde son empreinte SHA‑256.
- La fiche suit ce format : `# Famille 381 · <titre français>`, puis les lignes `Statut —`, `Relevé —`, `Mots-clés —` et `Concepts —` (une à cinq valeurs de `memoire/concepts.json`). Vient ensuite `## Questions et réponses`, avec au moins deux questions en gras, l'une sur le résultat et ses hypothèses, l'autre sur le rapprochement local, même négatif. Le corps donne au moins un repère `[Mi, p. n, …]` et un lien vers chaque manuscrit. Il cite au moins une pièce locale en lien relatif. Il sépare les faits des manuscrits, les faits du laboratoire et l'inférence de transfert. Il s'achève sur le verdict, les contrôles et leurs limites.
- **Volume :** 465 pages, dont 177 pour M1. Le lecteur unique doit déclarer précisément ce qu'il a lu (énoncés principaux, pages) plutôt que prétendre à une lecture intégrale. Le verdict « aucun appui établi » est admis pour un domaine éloigné (topologie lisse en dimension quatre), à condition de l'expliquer par une différence précise.
- Conformément à l'orientation du carnet, le rapprochement porte sur les techniques de transformation, comme le passage par un invariant d'une autre théorie : invariants de Khovanov, monopôles, Yamabe. Il ne classe jamais la famille par sa proximité supposée avec P contre NP.
- Le lecteur dépose son texte dans `<brouillons>/interne/381/README.md`.

### 3. Relecture séparée

Les règles du carnet séparent rédaction, critique et audit. Un troisième agent Claude contre-lit donc les deux textes sur les pages citées : hypothèses, quantificateurs, sens des bornes, fidélité des liens. Il ne rédige rien. Aucune fiche ne se déclare validée par un deuxième lecteur.

### 4. Import et dépôt (direction)

- Depuis `laboratoire/02_LITERATURE/openai-math/`, lancer `python3 -B analyser.py ../../../bibliotheque/openai-math --familles 381 --brouillons <brouillons>`, sans `--appel-codex-interne`. Le premier argument est le parent du cache, puisque le script ajoute `/381`.
- L'import valide les deux textes, les dépose dans `fiches/openai-math-381/` et écrit les reçus `recus/381.json` et `recus/publiques/381-<horodatage>.json`. Il met aussi à jour `SUIVI.md` par `enregistrer_suivi()`.
- Le reçu d'import (`"execution": "import local"`) n'enregistre ni le modèle ni l'identifiant de session. La direction ajoute donc, dans `recus/`, une pièce qui nomme chaque agent Claude (rôle, modèle, identifiant, empreinte de la consigne). Ainsi la traçabilité reste équivalente à celle des 375 reçus GPT.

### 5. Après le dépôt

- Lancer `python3 -B laboratoire/02_LITERATURE/openai-math/controler_lot.py --cache bibliotheque/openai-math`.
- Ajouter six lignes à `memoire/bibliographie.csv`, sur le modèle des lignes OpenAI existantes : clé « OpenAI 2026 », auteur OpenAI, publication « OpenAI Math Release, prépublication », accès gratuit, URL à `231fff3d…`. Puis lancer `python3 -B memoire/verifier_bibliographie.py fiches/openai-math-381/README.md fiches/openai-math-381/PUBLICABLE.md`.
- Ajouter les liens éventuels dans `memoire/relations.json`, avec un verbe de la table des types. Puis lancer `python3 memoire.py indexer` et `python3 memoire.py relations`.
- Si un rapprochement avec un cycle est retenu, l'ajouter à `PAR-CYCLE.md`. Mettre aussi à jour les effectifs du README de l'outillage et de `CONTROLES.md`.
