# Amendement · contrôle d'antériorité externe des corbeaux (4 décembre 2026)

Décision de l'auteur du carnet, le 4 décembre 2026 : « Oui, ajoute le contrôle d'antériorité aux corbeaux ». Cet amendement vaut pour les **prochains** tests des corbeaux. Le [protocole](protocole.md) du 3 décembre reste gelé (empreinte inchangée) : ses verdicts et sa décision ne sont pas rejugés.

## Questions et réponses

**Pourquoi ce contrôle ?** Le contrôle « déjà connu » ne cherchait l'outil que dans le carnet (fiche du blocage, grammaire). Le corbeau de la longueur 49 a été jugé neuf alors que son argument est publié (Chow 2011, proposition 2 ; Jukna 2012, remarque 1.20). C'est la bibliothécaire du cycle CYC-0084 qui l'a trouvé, après la décision.

**Change-t-il ce que le test mesure ?** Non. Le test mesure si le catalogue rapporte l'ingrédient qui manque au carnet. Un corbeau déjà publié reste utile au carnet. Le contrôle change l'étiquette du corbeau et ce que l'on propose à l'auteur.

## Le contrôle

- **Quand** : après la lecture sur la page, pour chaque corbeau, avant de le proposer comme piste.
- **Qui** : un bibliothécaire Claude neuf, distinct du rédacteur, du trieur, du juge et du relecteur. Il reçoit le manque, la ligne du catalogue, la traduction et le reste écrits par le juge. Il ne reçoit ni les autres paires ni les verdicts des autres bras.
- **Où il cherche** :
  1. le carnet, par les mots et par le sens (commandes de `.claude/workflow-agentique.md`) ;
  2. la bibliothèque du projet (`bibliotheque/.extraits/`), en commençant par les pages voisines de l'outil dans sa source ;
  3. la littérature publique (arXiv, revues, livres), avec les mots du juge puis ses propres mots, dans toutes les branches où l'emploi a pu être publié.
- **Ce qu'il rend**, une des trois étiquettes :
  - **publié** : l'emploi de l'outil pour ce manque, ou pour un énoncé qui l'entraîne, est publié ; référence exacte, numéro du résultat, page lue ;
  - **voisin** : l'outil est publié pour une question proche, et la traduction au manque reste à faire ; référence et écart nommé ;
  - **non trouvé** : liste des requêtes et des sources consultées.

## Effet sur la décision

- La table de décision du protocole reste la même. B compte les corbeaux, publiés ou non.
- Le rapport donne en plus B_neuf, le nombre de blocages qui ont un corbeau « voisin » ou « non trouvé ».
- Un corbeau **publié** est proposé à l'auteur comme lecture : ligne de bibliographie, fiche de l'antécédent. S'il ouvre un cycle, c'est un cycle de vérification et d'adaptation, et le bilan le dit.
- Un corbeau **voisin** ou **non trouvé** est proposé comme piste, comme avant.
- Chaque référence trouvée a sa ligne dans `memoire/bibliographie.csv`.

## Application rétrospective, pour information

| Corbeau | Étiquette | Pièce |
|---|---|---|
| Longueur 49 (X001, X007) | publié : Chow 2011, prop. 2 ; Jukna 2012, rem. 1.20 | `laboratoire/02_LITERATURE/CYC-0084-litterature.md` |
| Recouvrements, X031 (DPLL) | publié : Filmus 2024, théorème 4.7 (système « Hitting ») ; Iwama 1989 pour la vérification par comptage | [`laboratoire/02_LITERATURE/2026-12-04-anteriorite-corbeau-recouvrements.md`](../../../laboratoire/02_LITERATURE/2026-12-04-anteriorite-corbeau-recouvrements.md) |
| Recouvrements, X030 (programme de branchement) | voisin : inégalité publiée (Krajíček 2019, remarque après le théorème 5.3.1), jamais employée comme certificat de comptage | même pièce |
| Point d'appui (X051) | déjà connu dans le carnet (cycle 78) | [journal](journal.md) |
