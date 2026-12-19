---
aliases:
  - "Quand un fil intérieur du compteur sert aussi au décor"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-un-fil-du-compteur-sert-au-decor.md"
---

# Quand un fil intérieur du compteur sert aussi au décor

Statut — Expérience finie sur un compteur de parité, avec contrôles et contre-exemple  
Relevé — 2026-11-28  
Mots-clés — SAT, parité gardée, localisation, dérivation, projection, fil partagé  
Concepts — coupure, verification, modele
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Que faut-il conserver d’un bloc de contraintes quand une variable intérieure intervient aussi à l’extérieur ?** Il faut inclure la variable partagée dans la table du bloc. On conserve également la clause qui la relie à l’extérieur et on élimine la variable une fois les deux contraintes réunies.

**Quel état supplémentaire conserver quand un fil intérieur du compteur est utilisé par une clause du décor ?** On garde ce fil avec les quatre ports dans la table projetée et on conserve la clause binaire de liaison. Le fil peut être caché après le raccordement, une fois sa compatibilité avec le décor vérifiée.

**Quelle expérience délimite le détecteur qui autorise une seule liaison supplémentaire ?** Il retrouve les six compteurs à une liaison et rejette les deux leurres. Sur le compteur où deux fils intérieurs distincts possèdent chacun une liaison, il ne propose aucun bloc.

## En mots simples

Un bloc de contraintes peut être remplacé par la liste de ses combinaisons autorisées sur les fils visibles. Si un autre morceau du circuit réutilise un fil intérieur, cette liste oublie une condition. Le circuit simplifié peut alors accepter une combinaison impossible dans le montage entier. On garde le fil partagé dans la liste assez longtemps pour vérifier la contrainte extérieure. On peut ensuite l’effacer.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Projeter sur les quatre ports et le fil partagé, raccorder la clause puis éliminer ce fil (§ Recherche dans des montages anonymisés). — ancrage : « La clause de liaison reste présente dans la formule. »
- **Hypothèse qui rend l’outil applicable** — Le détecteur essaie une seule liaison binaire dont le retrait isole le groupe recherché (§ Conditions et limite). — ancrage : « La recherche suppose un intérieur connexe d'une à six variables après retrait virtuel d'une seule liaison binaire. »
- **Forme d’obstacle levé** — Éviter qu’un remplacement local n’admette un choix incompatible avec l’extérieur (§ Un réglage impossible avec des lampes). — ancrage : « Sur les 32 réglages visibles de A, B, C, G et Z, la formule entière en accepte quatre. Avec ce raccourci, elle en accepterait cinq. »
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le [[1 - Fiches de fond/47-localiser-le-compteur-par-ses-quatre-fils|compteur de la fiche 47]] avait quatre fils visibles depuis le reste du circuit. Ici, on ajoute une clause binaire entre un fil intérieur et une variable déjà utilisée ailleurs dans le décor. Cela permet d'éprouver l'hypothèse d'isolement tout en gardant les 19 clauses du compteur. Cette expérience complète les travaux sur le partage des fils de [CYC-0014](../../../laboratoire/01_PROBLEM/cycle-0014/spec.md).

## Un réglage impossible avec des lampes

Dans le fichier historique recâblé, les variables 1, 2, 3 sont les lampes A, B, C. La variable 4 est l'interrupteur G. En position 1 il les laisse libres. Le fil intérieur T (variable 5) vaut 1 exactement quand A et B sont différentes. On ajoute la règle « T ou Z doit être allumé », où Z (variable 11) appartient au décor.

| A | B | C | G | Z | T calculé | Montage entier |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 0 | Réalisable |
| 1 | 1 | 1 | 1 | 0 | 0 | Impossible |

Si on remplace les 19 clauses par la seule parité gardée, T devient libre et peut artificiellement valoir 1 dans la deuxième ligne. Sur les 32 réglages visibles de A, B, C, G et Z, la formule entière en accepte quatre. Avec ce raccourci, elle en accepterait cinq. La deuxième ligne est l'unique erreur. Le calcul direct sur les 75 clauses retrouve ces quatre réglages.

## Recherche dans des montages anonymisés

Le programme reçoit uniquement les clauses. Il envisage chacune des règles à deux variables comme liaison possible et essaie ses deux sens. Il recherche autour de l'extrémité supposée intérieure un groupe connexe qui, en mettant cette clause de côté, aurait quatre voisins. Il vérifie la parité gardée sur les quatre ports trouvés. Pour chaque bloc confirmé, il conserve aussi la table sur les quatre ports **et le fil intérieur partagé**. La clause de liaison reste présente dans la formule. Quand on raccorde cette table à la clause, on peut enfin cacher le fil intérieur et obtenir le comportement exact en fonction de la lampe extérieure. [Détecteur](../../../experiences/localiser_parite_avec_derivation.py)

| Épreuve | Détection à quatre ports de la fiche 47 | Recherche d'une liaison supplémentaire |
|---|---:|---:|
| Six compteurs à une liaison | 0 sur 6 | 6 sur 6, chacun avec une seule réponse |
| Deux leurres dont un signe change le comportement | 0 sur 2 | 0 sur 2 |
| Un compteur intact | 1 sur 1 | 0 sur 1 |
| Un compteur à deux liaisons sur deux fils intérieurs distincts | 0 sur 1 | 0 sur 1 |

Les six succès portent sur les 19 indices de clauses, la position de la liaison, ses deux extrémités, les quatre ports, l'interrupteur et son rôle signé. Sur le compteur et sa liaison seuls, oublier le fil intérieur admet de trois à dix réglages supplémentaires selon le montage. Le test du tableau des lampes ci-dessus comprend aussi les 55 clauses du décor. Les graines, le corrigé et le décompte par essai figurent dans les [mesures](../../../laboratoire/07_EXPERIMENTS/RESULTS/parite-avec-derivation.json).

## Conditions et limite

La recherche suppose un intérieur connexe d'une à six variables après retrait virtuel d'une seule liaison binaire. Chacune des clauses du bloc touche cet intérieur. Les quatre ports apparaissent aussi dans le décor, et l'autre extrémité de la liaison lui appartient en propre. Sous ces conditions, la liaison réelle figure parmi celles essayées. En partant de son extrémité intérieure, on peut faire entrer successivement toutes les variables du groupe et laisser ses quatre voisins à la frontière. L'algorithme vérifie chaque candidat. Plusieurs candidats peuvent décrire des blocs différents. Une contre-vérification a énuméré les affectations indépendamment et retrouvé les mêmes nombres de réglages sur les six compteurs raccordés.

L'essai à deux liaisons donne une limite reproductible sur un montage déterminé. La question suivante est de reconnaître plusieurs sorties partagées et de conserver leurs contraintes communes à un coût mesurable. Cet essai local ne tranche aucune question de complexité générale sur 3-SAT. Le principe de combiner les contraintes portant sur une variable avant de l'éliminer est classique. [Dechter, 1999](https://ics.uci.edu/~dechter/publications/r76A.pdf)

### Rejouer

Depuis la racine de PNP, cette commande reproduit les mesures avec la bibliothèque standard Python.

```sh
python3 -B experiences/essai_parite_avec_derivation.py
```

Sur un fichier DIMACS, la commande suivante applique les deux recherches. Elle peut donc signaler dans un même fichier un bloc isolé et un autre dont le décor réutilise un fil. Les numéros de clauses affichés commencent à 1.

```sh
python3 -B experiences/localiser_parite_avec_derivation.py --cnf chemin/vers/formule.cnf
```

## Liaisons

- éprouve : [[1 - Fiches de fond/47-localiser-le-compteur-par-ses-quatre-fils|Localiser le compteur à partir de ses quatre fils et de son comportement]] (teste ce qui arrive quand une règle extérieure utilise un fil intérieur du compteur de)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-un-fil-du-compteur-sert-au-decor.md`](../../../fiches/2026-11-28-un-fil-du-compteur-sert-au-decor.md)
