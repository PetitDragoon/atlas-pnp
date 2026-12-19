# Atelier 3D d'un second cerveau (modèle)

> Document historique. Pour consulter cette édition sur Windows, macOS ou Linux, suivez le [guide d’accès rapide](../../acces-rapide/README.md). Certaines commandes ci-dessous dépendent du poste de travail d’origine.

Une carte en 3D d'un coffre Obsidian, qui superpose deux réseaux :
- les liens posés par l'auteur ;
- les proximités de sens calculées en local, avec `bge-m3` par Ollama.

Elle fait ressortir les **ponts cachés**. La méthode est décrite dans `references/explorer.md` de la skill.

## Installer pour un coffre

1. Copie ce dossier `atelier3d/` à côté du coffre, par exemple sous le nom `Atelier 3D/`. N'écris jamais dans le coffre lui-même.
2. Copie `atelier.exemple.json` en `atelier.json`, puis règle au moins :
   - le chemin du coffre ;
   - son nom dans Obsidian ;
   - le titre ;
   - les dossiers d'ouvrages, s'il y en a.
3. Lance une fois `./installer.sh`, avec l'accord de l'utilisateur. Il crée `.venv` avec Python 3.11, puis télécharge environ 300 Mo depuis PyPI (numpy, scikit-learn, umap-learn).
4. Vérifie qu'Ollama tourne avec `bge-m3` :

   ```bash
   python3 -I <skill>/scripts/index_vectoriel.py verifier
   ```

5. Lance `./lancer.sh --recalculer`. Comptez environ une heure pour 1 400 notes au premier calcul. Les calculs suivants ne refont que les morceaux modifiés, grâce au cache.

## Ce que fait chaque étape

| Script | Sortie |
|---|---|
| `pipeline/corpus.py` | Lit le coffre en lecture seule, avec les filtres d'Obsidian, puis produit `donnees/corpus.json` : métadonnées, liens résolus, hubs |
| `pipeline/plonger.py` | Calcule les plongements des morceaux (environ 4 000 caractères chacun), avec un cache SQLite, puis produit `donnees/vecteurs.npy` |
| `pipeline/analyser.py` | Projection UMAP en 3D, groupes HDBSCAN, voisins sémantiques et ponts cachés, dans `donnees/analyse.json` |
| `pipeline/assembler.py` | Ajoute les noms et les phrases issus des lectures, puis produit `app/data.js` et `Ponts cachés.md` |
| `pipeline/a_relire.py` | Prépare dans `donnees/lecture/` les groupes à nommer et les ponts à lire |
| `pipeline/serveur.py` | Le serveur local de la page, lancé par `lancer.sh`. Il répond aussi à la **recherche par le sens** (`/api/sens`) : la question est plongée par `bge-m3` (Ollama local), puis comparée aux vecteurs des notes |

## Les lectures, faites par des agents

Les noms de groupes et les phrases des ponts ne sont pas calculés : ils viennent de la **lecture des notes**. Avant cela, la carte affiche « À nommer · famille » et un Top 20 vide.

1. Lance `./lancer.sh --recalculer`, puis ouvre `donnees/lecture/` :
   - `groupes_a_nommer.json` liste les notes centrales et de bordure de chaque groupe. Il faut en lire au moins 8 par groupe, puis écrire `noms_lot1.json` avec, pour chaque groupe, son `id`, son `nom`, sa `description` et ses `notes_lues` ;
   - `ponts_a_lire.json` liste les 40 meilleurs ponts. Pour chacun, il faut lire les deux notes, puis écrire `ponts_phrases_lot1.json` avec `rang`, `a`, `b`, `verdict` (fort, evident ou faible), `raison_verdict`, `phrase` et `usage`.
2. Relance `.venv/bin/python -I pipeline/assembler.py`.

Les consignes de lecture (verdicts, phrase d'hypothèse, 35 mots au plus) sont dans `references/explorer.md`.

## Réglages (`atelier.json`)

| Clé | Rôle | Défaut |
|---|---|---|
| `coffre` | Chemin du coffre, absolu ou relatif à l'atelier | `../Second cerveau` |
| `nom_obsidian` | Nom du coffre dans Obsidian, pour le bouton « Ouvrir » | nom du dossier |
| `titre`, `surtitre` | En-tête de la page | « Atelier du second cerveau », vide |
| `dossiers_ouvrages` | Dossiers de premier niveau dont chaque sous-dossier est un ouvrage, c'est-à-dire une source | aucun |
| `dossiers_meme_origine` | Autres dossiers dont chaque sous-dossier forme une même origine (une vidéo, par exemple) | aucun |
| `familles_a_auteur` | Familles dont les noms de notes commencent par un auteur | aucune |
| `dossier_concepts` | Notes de concepts : jamais traitées comme hubs | `Concepts` |
| `pilier` | Expression régulière des dossiers qui sont des piliers ou des thèmes | `^\d+ - ` |
| `struct` | Noms des notes de navigation | index, cartes, journaux… |
| `meta` | Notes méta, jamais candidates aux ponts | audits, racine, Lisez-moi, dossiers `_…` |
| `modele`, `hote` | Modèle et serveur Ollama, en local seulement | `bge-m3`, `127.0.0.1:11434` |
| `port` | Port de la page locale | 8770 |

Les réglages de projection et de groupes s'adaptent tout seuls aux petits coffres. On ne fait pas de groupes de moins de 3 notes.

## Garanties

- **Lecture seule.** Rien n'est écrit dans le coffre.
- **Tout reste sur la machine.** Les plongements passent par un Ollama local, et Three.js 0.160 est stocké dans `app/vendor/` (licence MIT, aucun CDN).
- **Résultats reproductibles.** La graine est fixée : une relance sans changement du coffre redonne exactement les mêmes données.
