# Accès rapide

**Français** · [English](README.en.md)

**Consultation en ligne, sans téléchargement du dépôt**

[Ouvrir le second cerveau](https://petitdragoon.github.io/atlas-pnp/) · [Carte des cycles](https://petitdragoon.github.io/atlas-pnp/carte/) · [Réseau 3D](https://petitdragoon.github.io/atlas-pnp/3d/) · [Bibliographie](https://petitdragoon.github.io/atlas-pnp/#sources)

Le bouton **FR / EN** ouvre la [version anglaise](https://petitdragoon.github.io/atlas-pnp/en/) en conservant la fiche, le cycle, la pièce ou le nœud 3D sélectionné. Les textes de recherche ont été traduits localement avec Bergamot et relus en partie. Certains passages techniques restent en français. Vérifiez les notations et les affirmations dans la version française, qui fait foi. Les fichiers Lean, les titres bibliographiques et les documents du dépôt restent dans leur langue d’origine.

**Pour lire hors ligne**, extrayez le ZIP complet et ouvrez [index.html](index.html) dans un navigateur. Aucun serveur requis. La recherche et les cartes restent sur votre ordinateur. Une connexion est nécessaire pour suivre un lien externe.

| Je veux… | Où aller |
|---|---|
| Comprendre le point de départ | [Première fiche](../fiches/01-probleme.md) |
| Chercher un terme ou un concept | [Second cerveau](index.html#fiches) ou [index par mots](../memoire/par-mots.md) |
| Suivre un cycle et lire ses pièces | [Cycles](index.html#cycles) ou [carte des explorations](../laboratoire/carte/index.html) |
| Contrôler une affirmation | [Registre](../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md) et [mémoire des échecs](../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md) |
| Retrouver un article, un livre ou une édition | [Bibliographie](index.html#sources) et [47 entrées du catalogue](ouvrages.md) |
| Voir les voisinages entre notes | [Atelier 3D hors ligne](../second_cerveau_obsidian/atelier_3d/app/hors-ligne.html) |
| Lire dans Obsidian | Ouvrir le dossier [Second cerveau PNP](../second_cerveau_obsidian/Second%20cerveau%20PNP/) comme coffre |
| Comprendre les critères de validation | [Niveaux 0 à 4](../laboratoire/00_GOVERNANCE/QUALITY_GATES.md) |
| Revenir au sommaire | [README général](../README.md) |

## Mode d’emploi

Dans chaque rubrique, utilisez `/` pour chercher et **Effacer** pour retrouver la liste complète. Les mots sont combinés, sans distinction de casse ou d’accents. Les correspondances dans le titre sont prioritaires. Publier ou partager l’URL locale d’un fichier pourrait révéler un chemin personnel. Pour citer une entrée, préférez son identifiant ou son chemin relatif.

Dans *Second cerveau*, ouvrez les relations puis cliquez sur une autre fiche. Le numéro d’un cycle cité permet d’accéder à son bilan. Le rendu HTML simplifie le Markdown. En cas de doute sur une formule, ouvrez la fiche originale dans un lecteur Markdown. Certains liens historiques pointent vers des archives externes ou personnelles qui ne sont pas distribuées.

Dans *Cycles*, choisissez *En cours*, *Clos* ou un niveau de validation. Le menu *Pièces du cycle* donne accès au texte du registre. Pour les cycles ouverts, l’accueil limite la lecture à l’énoncé et à la bibliographie. L’interface de lecture n’est pas un mécanisme de confidentialité pour de futures données.

La vue 3D inclut des rapprochements calculés avant la diffusion. Sa recherche locale porte sur les titres. Elle ne recalcule pas de vecteurs. Si WebGL est indisponible, les fiches et les relations restent lisibles depuis l’accueil.

## Vérifier la copie

Ces commandes facultatives se lancent à la racine du dossier extrait. Utilisez Python 3.11 ou plus récent avec SQLite FTS5. La première commande contrôle les archives, les index, les chemins et l’accueil en lecture seule. La seconde liste les dépendances qui méritent une relecture. L’option `-B` évite des fichiers de cache Python.

**Windows, dans PowerShell**

```powershell
py -3 -X utf8 -B acces-rapide/verifier.py
py -3 -X utf8 -B laboratoire/affirmations.py fragiles
py -3 -X utf8 -B memoire.py mots "relativisation"
py -3 -X utf8 -B memoire.py sens "Comment compter les solutions ?"
```

**macOS ou Linux, dans un terminal**

```sh
python3 -X utf8 -B acces-rapide/verifier.py
python3 -X utf8 -B laboratoire/affirmations.py fragiles
python3 -X utf8 -B memoire.py mots "relativisation"
python3 -X utf8 -B memoire.py sens "Comment compter les solutions ?"
```

La commande `sens` exploite les questions, concepts et relations du carnet. Elle fonctionne sans téléchargement. Les recherches par plongements des séances historiques employaient en plus un modèle et un serveur locaux. Cette infrastructure et les caches personnels sont absents de l’édition.

## Actualiser après une modification locale

Gardez une copie intacte. Travaillez dans un autre dossier. Les commandes suivantes remplacent les index et vues dérivées. Le générateur Obsidian gère les fichiers indiqués dans son manifeste. Conservez vos annotations dans des notes séparées. Fermez les lecteurs SQLite et les fichiers CSV ouverts dans un tableur avant de reconstruire les index.

**Windows**

```powershell
py -3 -X utf8 -B memoire.py indexer
py -3 -X utf8 -B second_cerveau_obsidian/generer_coffre.py
py -3 -X utf8 -B acces-rapide/actualiser.py
py -3 -X utf8 -B acces-rapide/verifier.py
```

**macOS ou Linux**

```sh
python3 -X utf8 -B memoire.py indexer
python3 -X utf8 -B second_cerveau_obsidian/generer_coffre.py
python3 -X utf8 -B acces-rapide/actualiser.py
python3 -X utf8 -B acces-rapide/verifier.py
```

Ces opérations actualisent les fiches, le coffre, les références, les dépôts affichés et la carte des cycles. La carte 3D demeure un instantané de l’édition. Les scripts shell de l’atelier historique ont leurs propres dépendances, décrites dans le [dossier de l’atelier](../second_cerveau_obsidian/atelier_3d/README.md).

## Dépannage

Les essais natifs Windows restent à faire. Pour signaler une difficulté, précisez la version du système, celle du logiciel, la commande et le message d’erreur expurgé de toute donnée personnelle.

- **Scripts Unix** — pour les outils historiques qui utilisent `fcntl`, envisagez WSL. Les appels propres à macOS, dont `open`, et les chemins liés à la machine restent à adapter. Ces scripts sont facultatifs pour la lecture.

- **Page vide** — extrayez tous les dossiers et vérifiez que `acces-rapide/donnees` accompagne la page. Ouvrez-la dans un navigateur récent qui autorise les scripts locaux. Les index Markdown constituent une solution de lecture sans JavaScript.
- **Chemin Windows trop long** — choisissez une destination courte, par exemple `C:\Atlas`. Le chemin relatif maximal mesuré dans l’édition compte 177 caractères. Évitez les arborescences de synchronisation imbriquées.
- **Commande py inconnue** — essayez `python --version`. Si cette commande donne Python 3.11 ou plus récent, remplacez `py -3` par `python`.
- **Noyau Lean refusé** — le contrôle compare le binaire au [manifeste approuvé](../laboratoire/06_LEAN/noyaux.json). Lorsque le binaire approuvé est disponible, `PNP_LEAN` peut en désigner le chemin pour les tests. Un lanceur de versions comme `elan` ne possède pas forcément cette empreinte.
- **Ancien chemin ou dépendance manquante** — les archives de travail gardent la trace de leur contexte. Les instructions ci-dessus sont celles de la présente édition.

## Actualiser les données en ligne

Le site GitHub Pages est publié depuis le dossier `docs/` de la branche `main`. Après avoir reconstruit et contrôlé les vues locales, exécutez `python3 -B acces-rapide/generer_web.py` ou, sous Windows, `py -3 -X utf8 -B acces-rapide/generer_web.py`. Vérifiez les fichiers produits dans `docs/` avant publication. Le site ne nécessite aucun serveur de base de données. Le graphe 3D conserve les positions précalculées de cette édition.

Le générateur actualise les données françaises uniquement. Mettez à jour séparément la traduction dans `docs/en/` en conservant les identifiants, l’ordre et les liens. Avant publication, lancez `python3 -B acces-rapide/verifier_langues.py` ou, sous Windows, `py -3 -X utf8 -B acces-rapide/verifier_langues.py`. Ce contrôle vérifie la cohérence de la structure. Les textes scientifiques doivent être relus séparément.
