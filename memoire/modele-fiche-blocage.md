# Modèle de fiche de blocage

Une fiche de blocage décrit un endroit où la recherche s’arrête, et pourquoi. Elle sert deux lecteurs : l’agent qui reprendra la piste, et la carte par le sens, qui rapproche ce blocage de travaux venus d’autres domaines. Elle ne crée aucune affirmation : elle cite celles du [registre](../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md) et renvoie à la [mémoire des échecs](../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md) pour les témoins.

## Quand l’écrire

- Un cycle s’arrête ou est abandonné sans que la cible soit atteinte.
- Un bilan constate que le reste est inchangé après un théorème local.
- Une lecture de la chaîne montre qu’un maillon plafonne sous le seuil dont dépend le maillon suivant.

Un blocage par fiche. Si deux obstacles se cumulent, écrire deux fiches et les relier.

## Nom et en-tête

Nom du fichier : `fiches/AAAA-MM-JJ-blocage-<sujet>.md`. Le titre commence par « Blocage · » et pose la question bloquée.

```markdown
# Blocage · <la question bloquée ?>

Statut — Blocage ouvert. <d’où vient le constat, en une phrase>  
Relevé — AAAA-MM-JJ  
Mots-clés — <termes du domaine, puis termes neutres>  
Concepts — barriere, <autres concepts de memoire/concepts.json>
```

Le statut devient « Blocage levé par … » ou « Blocage contourné par … » quand une fiche ultérieure le résout ; on ne supprime pas la fiche.

## Sections, dans cet ordre

| Section | Contenu | Règle d’écriture |
|---|---|---|
| Questions et réponses | Deux ou trois questions en gras, chacune avec sa réponse courte | Comme les autres fiches |
| En mots simples | Le blocage en quatre à six phrases, sans symbole ni nom propre au cycle | C’est la section qui porte les ponts : écrire pour un lecteur d’un autre domaine |
| Ce qui manquait | L’inégalité, l’objet ou la garantie qu’il fallait, avec le seuil chiffré | Citer l’affirmation du registre |
| Témoin | Le fait vérifié qui montre l’arrêt : valeur, contre-exemple, plafond | Citer la pièce ; aucune valeur sans source |
| Ce qui débloquerait | Les genres d’outils qui lèveraient l’obstacle, puis une ligne « Familles : » qui nomme une ou deux familles et la sphère visée, avec les libellés de [familles-methodes.md](familles-methodes.md) | Chaque ligne est une hypothèse de lecture, marquée comme telle ; la ligne « Familles » permet de rapprocher le blocage de la section « Ce qui a débloqué » des fiches de résolution |
| Conditions de réexamen | Le fait nouveau qui justifierait de rouvrir | Une condition vérifiable par ligne |
| Pièces | Liens vers le registre, les bilans et les fiches | Liens relatifs |

## Écrire « En mots simples »

La carte par le sens compare des textes. Un blocage décrit avec le vocabulaire du cycle ne trouve que des voisins du même cycle. Décrire donc la forme de l’obstacle : ce qu’on sait mesurer, ce qu’il faudrait mesurer, l’écart entre les deux.

- À éviter : « le solde du passage adjacent reste sans contrôle au rayon prescrit ».
- À préférer : « il faut montrer qu’une somme de termes positifs et négatifs est presque nulle, alors qu’on sait seulement compter les termes ».

## Relier et indexer

Dans [`relations.json`](relations.json), relier la fiche au résultat qu’elle délimite et aux autres blocages de la même chaîne. Verbes adaptés : « isole », « précise », « borne », « relie », « motive ». Puis :

```sh
python3 memoire.py indexer
second_cerveau_obsidian/mettre_a_jour.sh
```

Le premier appel reconstruit les deux index, le second le coffre et la carte par le sens. Sa dernière étape compare la seule section « En mots simples » de chaque blocage au reste du coffre et liste les candidats dans [`Ponts des blocages.md`](../second_cerveau_obsidian/atelier_3d/Ponts%20des%20blocages.md). Un candidat est une note à lire, pas un lien établi.
