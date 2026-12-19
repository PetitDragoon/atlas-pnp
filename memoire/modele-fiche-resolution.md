# Modèle de fiche de résolution, de méthode et de livre

Ces fiches répondent aux [fiches de blocage](modele-fiche-blocage.md). Une fiche de blocage dit ce qui manquait ; une fiche de résolution dit ce qui a débloqué un problème, dans une autre sphère des mathématiques s’il le faut. La recherche de ponts rapproche les deux. Pour que ce rapprochement marche, les deux fiches emploient le même [vocabulaire des transferts](familles-methodes.md) et décrivent la forme de l’obstacle en mots simples.

Ces fiches n’ajoutent aucune affirmation au [registre](../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md). Elles rapportent des résultats publiés, avec leur source et leur statut de lecture.

## Trois sortes de fiches

| Sorte | Une fiche pour | Nom du fichier | Titre |
|---|---|---|---|
| Résolution | Un problème résolu par un changement de méthode ou de sphère | `fiches/AAAA-MM-JJ-resolution-<sujet>.md` | « Résolution · <la question résolue ?> » |
| Méthode | Une méthode, avec les cas où elle a servi et ceux où elle a échoué | `fiches/AAAA-MM-JJ-methode-<nom>.md` | « Méthode · <la question à laquelle elle répond ?> » |
| Livre | Un ouvrage : son accès et les méthodes qu’on en a tirées | `fiches/AAAA-MM-JJ-livre-<auteur>-<mot>.md` | « Livre · <titre> : qu’apporte-t-il aux transferts ? » |

Un livre ne fait pas une seule grosse fiche : on en tire une fiche par méthode, et la fiche-livre courte les relie. La limite de deux ou trois questions par fiche reste ainsi respectée.

## En-tête commun

```markdown
# Résolution · <la question résolue ?>

Statut — <Résultat publié | Résultat annoncé | … , lu en partie | Résumé seulement>. <qui a lu quoi, en une phrase>  
Relevé — AAAA-MM-JJ  
Mots-clés — <termes du domaine d’origine>, <familles de méthodes>, <termes neutres de la forme de l’obstacle>  
Concepts — transfert, <autres concepts de memoire/concepts.json>
```

« Résultat publié » désigne un article paru dans une revue ou des actes relus. Une prépublication sans relecture par des pairs est un « Résultat annoncé », même si sa preuve formelle est certifiée ; la certification se dit alors dans la phrase qui suit.

`memoire.py` exige ces quatre lignes et refuse un concept absent de [`concepts.json`](concepts.json). Le concept `transfert` est toujours présent sur une fiche de résolution ou de méthode.

## Questions et réponses : trois types, dans cet ordre

La section « Questions et réponses » est le signal principal de la recherche par le sens. Une fiche de résolution ou de méthode y pose ces questions, chacune en gras, suivie d’une réponse de deux à quatre phrases.

1. **Question de blocage, obligatoire.** Posée comme un chercheur bloqué la poserait, dans les mots du problème, sans nommer la méthode ni l’auteur. Exemple : « Comment montrer qu’aucun petit circuit ne distingue deux lois de probabilité ? » et non « Que dit le lemme de Yao ? ».
2. **Question de contenu, obligatoire.** Elle nomme l’outil, le théorème ou l’auteur. Exemple : « Que donne le flot de Ricci avec chirurgie sur une variété simplement connexe de dimension trois ? »
3. **Question de limite, facultative.** « Quand cette méthode échoue-t-elle ? » ou « Quelle hypothèse ne peut-on pas retirer ? »

L’ordre fixe le type : le protocole d’évaluation de la recherche mesure séparément ces trois types de questions.

## Sections d’une fiche de résolution

| Section | Contenu | Règle d’écriture |
|---|---|---|
| Questions et réponses | Les trois types ci-dessus | Voir plus haut |
| En mots simples | Le problème et l’obstacle en quatre à six phrases, sans symbole ni nom propre | Même registre que la section du même nom dans une fiche de blocage : décrire la forme de l’obstacle |
| Ce qui a débloqué | Les champs structurés ci-dessous | Une ligne par champ, termes du vocabulaire des transferts |
| Comment la preuve marche | Les étapes clés, cinq à dix lignes | Indiquer le chapitre, la section ou la page pour chaque étape |
| Travaux antérieurs employés | Chaque travail antérieur que la preuve utilise, avec son année, son rôle et sa fiche dans le carnet | Voir « Travaux antérieurs employés » ci-dessous |
| Ce qui avait échoué avant | Les tentatives antérieures et la raison de leur arrêt | Distinguer une tentative arrêtée d’une impossibilité démontrée |
| Sources | Références avec lien légal et statut de lecture | Voir « Sources et statut de lecture » |

### Champs de « Ce qui a débloqué »

```markdown
## Ce qui a débloqué

- **Familles** — <une ou deux familles de memoire/familles-methodes.md>
- **Sphère de départ** — <libellé du vocabulaire, précision éventuelle entre parenthèses>
- **Transformation** — <en une phrase : ce qu’on a changé dans la façon de poser le problème>
- **Sphère d’accueil** — <libellé du vocabulaire, précision entre parenthèses ; plusieurs sphères séparées par des virgules>
- **Outil** — <théorème, objet ou technique décisifs>
- **Hypothèse qui rend l’outil applicable** — <ce qui devait être vrai pour que l’outil s’applique>
- **Forme d’obstacle levé** — <une phrase dans les mots simples : « il fallait … alors qu’on savait seulement … »>
- **Ce que l’outil ne donne pas** — <la limite connue>
- **Rapport aux barrières** — relativisation : <valeur> ; preuves naturelles : <valeur> ; algébrisation : <valeur>
```

Le champ « Rapport aux barrières », ajouté le 1er décembre 2026, sert l’orientation du laboratoire : chercher des transformations qui sortent des barrières connues. Chaque valeur est l’une des suivantes :

- `échappe` : une source établit ou affirme que l’argument échappe à cette barrière ;
- `soumis` : une source établit que l’argument relativise, est naturel ou algébrise ;
- `non analysé` : aucune source lue ne se prononce ; c’est la valeur par défaut ;
- `sans objet` : le résultat n’est pas une borne inférieure ni une séparation de classes de complexité, la barrière ne le concerne pas.

Toute valeur `échappe` ou `soumis` cite sa source entre parenthèses, avec son degré de certitude : démontré, affirmé par les auteurs ou discuté. Le champ ne contient aucune inférence de la personne qui rédige la fiche ; une inférence va dans « Comment la preuve marche », marquée `[Inférence]`.

La ligne « Forme d’obstacle levé » répond à la section « En mots simples » d’une fiche de blocage : c’est elle que la recherche de ponts doit pouvoir rapprocher d’un manque.

Les lignes « Fournit » et « Manque » (2 décembre 2026) ne s'écrivent plus : lignes retirées le 3 décembre 2026 : le test gelé a échoué sur T2 (2 ponts forts sur 30, seuil 30 %) ; [résultats](evaluation/2026-12-03-fournit-manque-resultats.md), archive des lignes dans `evaluation/2026-12-03-fournit-manque-lignes-retirees.jsonl`.

### Travaux antérieurs employés

Section ajoutée le 2 décembre 2026, à la demande de l’auteur du carnet : pour chaque résolution, la liste exhaustive des travaux antérieurs que la preuve emploie, et la décision de les verser ou non au second cerveau. Elle se distingue de « Ce qui avait échoué avant », qui décrit des tentatives, et de « Sources », qui dit ce qu’on a lu pour écrire la fiche.

```markdown
## Travaux antérieurs employés

Liste établie d’après <la bibliographie du manuscrit lue | un résumé | la mémoire du rédacteur, à vérifier>.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| <auteurs, titre court> | <année> | <ingrédient, étape ou résultat utilisé, en une phrase> | <lien vers la fiche> · <à verser> · <non versé : raison> |
```

Règles :

- « Exhaustive » veut dire : tout ce que la source citée permet de connaître. La première ligne de la section dit d’où vient la liste.
- La colonne « Dans le carnet » prend l’une des trois formes indiquées. « À verser » signale une fiche de méthode ou de résolution à écrire ; elle ne crée aucune obligation de lecture immédiate.
- Au-delà d’une quinzaine de lignes, la liste complète va dans `laboratoire/02_LITERATURE/<sujet>-travaux-anterieurs.md`, comme pour la preuve de Riemann. La fiche garde alors les travaux décisifs et un lien vers ce fichier.

## Sections d’une fiche de méthode

| Section | Contenu |
|---|---|
| Questions et réponses | Les trois types ci-dessus |
| En mots simples | Ce que fait la méthode et la forme d’obstacle qu’elle lève |
| Fonctionnement | Les étapes génériques |
| Hypothèses | Ce qui doit être vrai pour qu’elle s’applique |
| Ce qui a débloqué | D’abord les lignes `- **Familles** — …` et `- **Sphère d’accueil** — …` de la méthode, puis une ligne par cas documenté : problème, sphère de départ, sphère d’accueil, lien vers la fiche de résolution |
| Échecs connus et barrières | Où elle a échoué, en distinguant tentative arrêtée et impossibilité démontrée, avec la référence de la barrière s’il y en a une |
| Variantes et combinaisons | Méthodes voisines et méthodes avec lesquelles elle se combine |
| Sources | Comme pour une résolution |

## Sections d’une fiche-livre

| Section | Contenu |
|---|---|
| Questions et réponses | Deux questions : à quels blocages ce livre répond-il, et quelle méthode y trouve-t-on qu’on ne trouve pas ailleurs ? |
| Accès | Lien légal, gratuit ou payant, édition, licence ; date de la vérification |
| Méthodes extraites | Liens vers les fiches de méthode et de résolution tirées du livre, avec chapitres |
| Reste à lire | Chapitres non encore traités, par ordre d’intérêt |

## Sources et statut de lecture

Chaque source porte l’un de ces statuts, entre crochets après la référence :

- `[lu]` : le passage cité a été lu dans le texte, avec chapitre, section ou page ;
- `[résumé seulement]` : seul le résumé ou une recension a été lu ;
- `[de mémoire]` : écrit d’après la mémoire d’un modèle, à vérifier avant tout usage dans un cycle.

Une fiche dont toutes les sources sont `[de mémoire]` porte le statut « Résumé seulement » et ne sert pas à décider.

## Relier et indexer

Dans [`relations.json`](relations.json), relier une fiche de résolution à sa fiche de méthode (« illustre », « applique ») et une fiche de méthode à sa fiche-livre (« s’appuie sur »). Ne relier une résolution à un blocage qu’après lecture des deux, avec un libellé qui dit pourquoi le transfert est plausible (« relie … sous l’hypothèse … »). Un rapprochement proposé par l’atelier reste un candidat à lire, pas un lien. Puis :

```sh
python3 memoire.py indexer
second_cerveau_obsidian/mettre_a_jour.sh
```
