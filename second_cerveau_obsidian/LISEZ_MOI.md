# Second cerveau Obsidian du projet PNP

> Document historique. Pour consulter cette édition sur Windows, macOS ou Linux, suivez le [guide d’accès rapide](../acces-rapide/README.md). Certaines commandes ci-dessous dépendent du poste de travail d’origine.

Ce dossier contient le coffre Obsidian du projet et son atelier 3D, construits avec la skill `second-cerveau-ia` (version 3.0.4). Les fiches de `fiches/` et les registres de `memoire/` restent la source : le coffre en est une vue fabriquée, que l'on régénère.

| Élément | Rôle |
|---|---|
| `Second cerveau PNP/` | Le coffre à ouvrir dans Obsidian |
| `generer_coffre.py` | Fabrique le coffre à partir des fiches, des relations et des concepts |
| `atelier_3d/` | La carte 3D : liens de l'auteur, liens par le sens, ponts cachés |
| `mettre_a_jour.sh` | Régénère le coffre puis recalcule l'atelier |
| `types-liaisons.json` | Table des types de liaisons pour `graphe_liaisons.py` de la skill |

## Ouvrir

**Le coffre.** Dans Obsidian, choisir « Ouvrir un dossier comme coffre » et désigner `second_cerveau_obsidian/Second cerveau PNP`. Le point d'entrée est la note « 00 - Carte du coffre ». Cette étape se fait une fois ; elle rend aussi actif le bouton « Ouvrir dans Obsidian » de l'atelier.

**L'atelier 3D.** Depuis la racine du projet :

```sh
second_cerveau_obsidian/atelier_3d/lancer.sh
```

La page s'ouvre sur http://127.0.0.1:8773/. La recherche « par le sens » interroge `bge-m3` par l'Ollama local ; rien ne sort de la machine.

## Mettre à jour après de nouvelles fiches

```sh
python3 memoire.py indexer
second_cerveau_obsidian/mettre_a_jour.sh
```

Le premier appel reconstruit les deux index du projet, le second le coffre et l'atelier. Seuls les morceaux de texte modifiés repassent par le modèle. Si l'atelier annonce des groupes à nommer ou des ponts à lire, les lectures se font à partir de `atelier_3d/donnees/lecture/`, selon `atelier_3d/README.md`.

## Ponts des fiches de blocage

Une fiche de blocage (`fiches/AAAA-MM-JJ-blocage-….md`, modèle dans `memoire/modele-fiche-blocage.md`) décrit un endroit où la recherche s'arrête. Sa section « En mots simples » dit l'obstacle sans le vocabulaire du cycle. La dernière étape de la mise à jour, `atelier_3d/pipeline/ponts_blocages.py`, compare cette seule section à toutes les notes du coffre et écrit `atelier_3d/Ponts des blocages.md`.

- **Pourquoi la section seule.** Comparée en entier, une fiche de blocage ne trouve que des voisines de sa série : le 28 novembre 2026, aucun des 200 ponts cachés de la carte ne touchait une fiche de blocage.
- **Ce qui est écarté.** Les notes à deux liens d'auteur au plus, les 25 plus proches par la fiche entière, les notes de navigation et les autres blocages.
- **Ce que vaut un candidat.** C'est une note à lire, pas un lien. Au premier calcul les proximités sont modestes (0,53 à 0,62, soit 1,8 à 2,7 écarts-types au-dessus de la moyenne du coffre) : une part des candidats est du bruit.
- **Lire.** Les trois premiers candidats de chaque blocage sont listés dans `atelier_3d/donnees/lecture/ponts_blocages_a_lire.json`. Un verdict se dépose dans un fichier `ponts_blocages_lus*.json` du même dossier, au format donné en tête du script ; il apparaît à la mise à jour suivante.
- **Réglages** facultatifs dans `atelier.json` : `blocages` (motif du chemin), `section_simple`, `blocages_voisins_exclus`, `blocages_candidats`, `blocages_a_lire`.

## Comment le coffre est fabriqué

- **Quatre familles.** Les fiches numérotées vont dans « 1 - Fiches de fond », les fiches datées dans « 2 - Constatations du laboratoire », chaque famille de veille dans « 3 - Veille OpenAI Math », les dépôts examinés dans « 4 - Dépôts extérieurs ».
- **Liaisons typées.** Chaque relation de `memoire/relations.json` devient une ligne de la section « Liaisons » de la note de départ : le type vient de `memoire/types-relations.json`, le libellé rédigé reste la justification. Une relation dont le libellé ne commence par aucun verbe de la table est écrite « lien non typé ».
- **Concepts.** Chaque concept de `memoire/concepts.json` a sa note dans « Concepts », reliée aux fiches qui le portent.
- **Liens.** Un lien entre deux fiches devient un lien du coffre, écrit depuis sa racine. Un lien vers le laboratoire ouvre le fichier du dépôt par une adresse `file://` : le coffre est donc propre à cette machine et se régénère après un déplacement du projet.
- **Ce qui est conservé.** Le dossier `.obsidian/` et les fichiers ajoutés à la main ne sont jamais touchés. Une note fabriquée, elle, est écrasée à la régénération : une correction se fait dans la fiche d'origine.

## Réglages propres à PNP

- **Les concepts comptent comme notes de navigation.** Les vingt concepts sont des étiquettes larges, dont une couvre plus de huit fiches sur dix. Les compter comme voisins communs supprimerait tous les ponts cachés. Le réglage `dossier_concepts` de `atelier_3d/atelier.json` désigne donc un dossier absent, et la règle du degré aberrant s'applique à eux.
- **Les fiches les plus reliées aussi.** La même règle classe en navigation quelques fiches pivots du laboratoire. Elles restent visibles sur la carte mais n'entrent pas dans les ponts cachés.
- **Port 8773.** Les ports 8770 (livre), 8771 et 8772 (THOMOS) servent déjà d'autres ateliers.

## Écarts par rapport au modèle de la skill

Le dossier `atelier_3d/` est une copie de `assets/atelier3d/` de la skill, avec trois retouches marquées « PNP : » dans le code et une étape ajoutée, `pipeline/ponts_blocages.py`. Elles sont à proposer à la skill plutôt qu'à garder ici.

| Fichier | Retouche | Raison |
|---|---|---|
| `pipeline/corpus.py` | Toute adresse à schéma (`file:`, pas seulement `http:`) est externe | Les liens vers le dépôt étaient comptés comme liens cassés |
| `pipeline/corpus.py` | La barre d'alias échappée dans un tableau est acceptée | La forme `[[note\|alias]]` demandée par la règle « Noms et liens » n'était pas résolue |
| `pipeline/texte.py` | Les propriétés en tête de note sont retirées du texte comparé | Elles entraient dans le calcul de proximité et dans les extraits |

## Limites

- Les noms de groupes et les phrases des ponts viennent de lectures faites par des agents de la même famille de modèles que celle qui a écrit les fiches. La règle d'audit par une autre famille n'est donc pas satisfaite ; ces phrases sont des hypothèses.
- Une proximité de sens n'est pas un lien d'idée. Seuls les ponts lus portent une phrase.
- Les groupes bougent quand le carnet grandit. Le 28 novembre 2026, l'ajout de 18 fiches a fait passer la carte de 8 à 9 groupes, dont 3 à renommer. Le même jour, à 515 notes, elle n'en compte plus que 3. Un groupe garde son nom s'il conserve au moins la moitié de ses notes ; sinon il s'affiche « À nommer » jusqu'à une nouvelle lecture.
- Après un recalcul, relancer `atelier_3d/lancer.sh` : le serveur garde en mémoire les vecteurs chargés à son démarrage.
- Git ignore le coffre, l'environnement Python, les calculs et `app/data.js`, qui se régénèrent. Les lectures de `atelier_3d/donnees/lecture/` sont suivies.
