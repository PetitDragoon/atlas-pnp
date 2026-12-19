# Deux outils du laboratoire auraient-ils pu être retrouvés à temps ?

**Le 28 novembre à 11 h 52, une recherche vectorielle sur les pièces d’alors aurait pu conduire au résultat C-203 dès la première note.** Le pointeur utile est la fiche 53 et son dernier paragraphe. La fiche qui porte directement le résultat arrive 54ᵉ. Sur le refus du cercle du cycle 24, le moteur du cycle 6 était déjà exploitable, mais sa première fiche utilisable arrive 12ᵉ pour le cercle seul et 19ᵉ pour le cercle avec une corde. Les deux situations appellent des décisions différentes si l’on s’en tient aux cinq premiers résultats.

## À quels instants se placer ?

- **Cycle 24.** Le dépôt 740 fige le problème. Le 744 mentionne le refus antérieur du cercle par le solveur à quotas. Le 752, à 02 h 21 min 18 s, donne aussi un contre-exemple théorique sur un graphe complet à six sommets, en dehors de la classe du détecteur. Le premier **compte rendu d’une exécution** du cycle sur le cercle, dépôt 778 à **02 h 25 min 12,888896 s**, distingue deux refus. L’ancien programme rend INCONNU sur le cercle de dix positions. Le nouveau détecteur accepte ce cercle et rend INCONNU quand une corde joint les positions 1, 4 et 7. Le journal permet de dater ce compte rendu, pas la première instruction machine ayant affiché le verdict. La requête initiale conserve le cercle nu. Une précision séparée vise le premier refus du nouveau détecteur. Le témoin signé à 21 clauses, contrôlé plus tard dans l’audit 794, n’entre dans aucune requête.
- **Cycle 33.** Le dépôt 1041 du 28 novembre à **11 h 52 min 26,777048 s**, heure de Paris, fixe les comparateurs pour des mots imposés à un même fichier. C-203 avait déjà reçu le statut « reproduit » à **02 h 06 min 09,166174 s**, après la clôture du cycle 19 à 01 h 52. Le contenu, les références de pièces et leurs empreintes figurent dans la qualification de C-203. La taille du fichier effectivement réalisé pour le cycle 33 et les mesures de campagne ne servent pas à construire la question.

Les deux questions initiales ont été enregistrées ensemble avant tout classement. La précision sur la corde a également été enregistrée avant le premier appel de recherche, dans un fichier distinct. Les formulations viennent des difficultés connues aux jalons. Aucun numéro, nom de fiche ou nom de l’outil attendu ne figure dans les requêtes. Le lecteur qui les a rédigées connaissait l’objectif de l’expérience. Il s’agit d’une reconstitution, et non du journal de recherches réellement faites à ces heures. [Double gel et empreintes](2026-11-28-pequalnp-questions-gelees.json) · [Précision séparée sur la corde](2026-11-28-pequalnp-precision-corde-gelee.json) · [Journal SQLite](../../laboratoire/08_DECISIONS/labo.sqlite3) · [Spécification du cycle 33](../../laboratoire/01_PROBLEM/cycle-0033/spec.md)

## Constitution des corpus

Les trois méthodes interrogent les **mêmes fiches sources** à un instant donné. Pour la première coupure, 66 fiches sont récupérables, dont 23 retenues à partir de pièces qualifiées du registre. Pour la seconde, 78 fiches sont récupérables, dont 25 provenant de ces pièces. Le reste vient de la sauvegarde de 12 h 19. Seules entrent les versions dont l’heure de modification conservée précède la coupure. Pour les pièces du registre, le texte relu doit reproduire le SHA-256 rattaché à la qualification horodatée. Si deux versions sont disponibles, le rejeu retient celle dont l’observation est la plus récente à la coupure. Une heure de modification conservée apporte une indication de provenance plus faible qu’un dépôt horodaté dont on peut vérifier l’empreinte. [Sauvegarde documentaire](<../../_sauvegardes/second-cerveau 28-11-2026/>) · [Inventaire nominatif, dates, empreintes et classements complets](2026-11-28-pequalnp-classements.json)

À 02 h 25, trois fiches déjà créées ne disposent pas d’une version antérieure retrouvée, les fiches 07, 25 et 28. À 11 h 52, la fiche 58 a été créée mais sa copie conservée inclut une mise à jour postérieure. Leurs versions tardives ont été écartées. Les rapports de clôture tardifs, la rétrospective des transferts, les deux fiches de veille nouvelles, les questions-réponses ajoutées aux anciennes fiches, les pages de navigation et les registres globaux ne participent pas au classement. Un programme lié depuis une fiche peut justifier son utilité, mais n’obtient pas lui-même un rang. Ce périmètre commun suit la comparaison à corpus égal du [protocole d’évaluation](protocole.md).

**Index par sens et par mots.** Les index binaires exacts aux deux instants manquent. Dans deux répertoires temporaires, le rejeu utilise le programme archivé daté du 27 novembre à 21 h 40 et reconstruit SQLite FTS5 et le graphe de concepts avec les textes sélectionnés. Le lexique conservé est daté de 02 h 57. À 11 h 52, il était disponible. À 02 h 25, le premier essai ne lui emprunte aucun synonyme et utilise uniquement les clés de concepts attestées dans les fiches. Le rang sémantique exact qu’aurait donné le dictionnaire original de 02 h 25 est donc inconnu. Les arêtes non datées de la sauvegarde sont exclues. L’ancien programme les affiche après les fiches classées. La recherche par mots de cette version exige la présence simultanée de ses termes. [Code historique](<../../_sauvegardes/memoire.py 28-11-2026/memoire.py>) · [Test de sensibilité ci-dessous](#sensibilité-au-lexique-et-à-la-version-du-moteur)

**Atelier Obsidian.** Aucune matrice vectorielle de ces heures n’a été retrouvée. Chaque vue est un coffre temporaire des seules fiches admissibles, sans liens ni commentaires ajoutés par le générateur actuel. Les scripts de l’atelier classent les notes dans leurs dossiers habituels, nettoient le Markdown, découpent les textes, calculent les plongements avec le modèle local bge-m3 et la moyenne pondérée par longueur des fragments. Le classement utilise le même produit scalaire et le même tri que le serveur. Les rangs au-delà de douze sont calculés sur la matrice entière. L’interface en affiche douze. Il s’agit de la capacité du moteur vectoriel actuel sur des pièces anciennes. Les historiques complets de l’atelier et du modèle à ces dates ne sont pas disponibles. [Rejeu local](rejouer_pequalnp_historique.py) · [Plongement des notes](../../second_cerveau_obsidian/atelier_3d/pipeline/plonger.py) · [Recherche de l’atelier](../../second_cerveau_obsidian/atelier_3d/pipeline/serveur.py)

## Requêtes et cinq premiers résultats

Une pièce est comptée comme utilisable pour retrouver l’outil demandé si sa version disponible à l’époque explique la procédure ou mène directement à une pièce opérationnelle déjà accessible. Une proximité avec SAT, les lampes ou la parité ne suffit pas. Les rangs comptent à partir de un. Une liste vide est conservée en entier.

### Premier essai du cycle 24, cercle nu

> Mon programme s’arrête sans verdict sur dix lampes en cercle, avec une clause positive pour chaque groupe de trois lampes consécutives. En ne recevant que les clauses, avec des numéros et des signes quelconques, comment décider si un réglage convient et le vérifier sur le fichier ?

Corpus de 66 fiches.

| Moteur | Cinq premiers résultats, dans l’ordre | Première pièce utilisable |
|---|---|---|
| memoire.py sens | Aucun résultat | Hors résultats |
| Atelier vectoriel | 1. Retrouver le compteur quand plusieurs fils servent au décor · 2. Résoudre les règles de lampes par quotas et borner les essais · 3. Deux lampes à 50 % peuvent cacher tout 3-SAT dans leur coïncidence · 4. Quand un fil intérieur du compteur sert aussi au décor · 5. Retrouver les 19 clauses après avoir changé leur décor | 12 · fiche 32 |
| memoire.py mots | Aucun résultat | Hors résultats |

### Précision distincte du cycle 24, cercle avec corde

> Mon programme laisse sans réponse dix lampes en cercle dès qu’une clause supplémentaire relie trois lampes éloignées. Si je ne reçois que la liste des clauses, comment décider si toutes peuvent être satisfaites ensemble, y compris lorsque certains signes changent ?

Corpus de 66 fiches.

| Moteur | Cinq premiers résultats, dans l’ordre | Première pièce utilisable |
|---|---|---|
| memoire.py sens | Aucun résultat | Hors résultats |
| Atelier vectoriel | 1. Retrouver le compteur quand plusieurs fils servent au décor · 2. Deux lampes à 50 % peuvent cacher tout 3-SAT dans leur coïncidence · 3. Quand un fil intérieur du compteur sert aussi au décor · 4. Retrouver les 19 clauses après avoir changé leur décor · 5. Résoudre les règles de lampes par quotas et borner les essais | 19 · fiche 32 |
| memoire.py mots | Aucun résultat | Hors résultats |

### Premier essai du cycle 33, comparateurs gelés

> Plusieurs mots seront imposés aux entrées du même fichier de clauses. Comment savoir, pour chacun, si les variables restantes peuvent prendre des valeurs compatibles, et quel travail peut-on éviter de répéter quand le fichier arrive sans indication sur les variables privées ?

Corpus de 78 fiches.

| Moteur | Cinq premiers résultats, dans l’ordre | Première pièce utilisable |
|---|---|---|
| memoire.py sens | Aucun résultat | Hors résultats |
| Atelier vectoriel | 1. Retrouver les variables qui masquent une parité · 2. Retrouver les 19 clauses après avoir changé leur décor · 3. 45ck/p-np-research — Ce que la structure d’une formule permet de résoudre · 4. Choisir l’arbre des clauses et éprouver le choix du format de SAT · 5. Une même règle peut donner un grand déficit ou un seul quota | 1 · fiche 53 |
| memoire.py mots | Aucun résultat | Hors résultats |

## Ce qu’un directeur aurait pu essayer

**Cycle 24, changer de moteur sur les mêmes clauses.** La fiche 32 décrit le choix d’un arbre à partir des clauses seules et le calcul des états qui s’étendent aux variables internes. Le résultat à la racine décide l’existence. Le dépôt d’expérience 243 et la démonstration 242 du 27 novembre, puis C-060 qualifié à 22 h 44, attestent que cette chaîne était disponible. Le rejeu a enchaîné `regle.selectionner`, `executer.geometrie` et l’évaluation de la racine. Sur le cercle nu, la largeur induite mesurée vaut 4, le pic 16 cases et le verdict SAT. L’énumération indépendante des 1 024 réglages compte 443 modèles. Avec la corde positive, la largeur vaut 5, le pic 32 et le verdict SAT, pour 414 modèles. Fixer les variables à tour de rôle et relire ensuite toutes les clauses donne les témoins `0010010011` et `0010011001`, dans l’ordre des positions 1 à 10. La fiche à quotas remontée plus haut conduit au programme qui avait déjà renvoyé INCONNU. [Fiche 32 avant enrichissement](<../../_sauvegardes/second-cerveau 28-11-2026/fiches/32-choisir-arbre-et-supports.md>) · [Règle](../../laboratoire/07_EXPERIMENTS/CYC-0006/regle.py) · [Exécuteur](../../laboratoire/07_EXPERIMENTS/CYC-0006/executer.py)

Sur les témoins de contrôle plus tardifs, le même moteur accepte les 21 clauses signées, qui ont 101 modèles, et rejette la variante à 28 clauses, qui en a zéro. Ces contrôles a posteriori n’ont servi ni au gel ni aux classements. Les octets de `regle.py` et `choix.py` concordent avec les pièces anciennes de C-060. Pour `executer.py`, le journal d’époque atteste son usage et l’heure de modification conservée est le 27 novembre à 22 h 34. La première empreinte du fichier exécuteur retrouvée dans le registre date du lendemain à 16 h 42. On peut donc attester l’existence de la méthode plus fermement que l’identité de tous les octets exécutés alors.

**Cycle 33, essayer la classe complémentaire puis vérifier le certificat.** Le dernier paragraphe de la fiche 53 explique le filtre par occurrences binaires et renvoie à la fiche directement rattachée à C-203. Ce paragraphe avait été ajouté **après** la clôture du cycle 19, mais **avant** la coupure du cycle 33. La sauvegarde de la fiche 53 porte l’heure de 02 h 05 min 47 s. Le texte autonome de C-203 est archivé à 02 h 06 avec l’empreinte `4eb45fff46994ad122e73adc007d50fb5a0259cff2b058bd79f7676289af6448`. La fiche 53 donne ainsi une action au rang 1 ; la fiche autonome arrive au rang 54. Ses questions rédigées le soir ne figurent dans aucun des deux textes utilisés. [Fiche 53 à cette version](<../../_sauvegardes/second-cerveau 28-11-2026/fiches/53-autarcies-privees-et-parite.md>) · [Texte de C-203](<../../_sauvegardes/second-cerveau 28-11-2026/fiches/2026-11-28-autarcies-par-occurrences-binaires.md>)

Sur le DIMACS à 915 clauses du cycle 33, la règle publiée par le 19 propose 24 variables **absentes** des clauses binaires. Elle inclut les douze ports, et le vérificateur refuse le certificat. L’adaptation consiste à essayer aussi les variables **présentes** dans les binaires, à protéger les ports du bord et à soumettre ce domaine au vérificateur signé sur les occurrences originales. Les 578 noms retenus sont disjoints du bord. Dans chacune des 867 occurrences touchées, au moins un littéral du domaine est rendu vrai par son affectation. On peut donc les retirer pour tous les mots du bord. Les 48 clauses restantes admettent une extension pour 2 048 des 4 096 mots. Le nom de classe ne suffit jamais à autoriser le retrait. Le fichier matérialisé et ces nombres sont des vérifications postérieures de l’action proposée au gel. Ce test ne mesure aucun gain de temps. [Filtre historique](../../laboratoire/07_EXPERIMENTS/CYC-0019/occurrences_binaires.py) · [Vérificateur](../../laboratoire/07_EXPERIMENTS/CYC-0019/reduction.py) · [Instance du cycle 33](../../laboratoire/07_EXPERIMENTS/CYC-0033/cycle-12.cnf)

## Sensibilité au lexique et à la version du moteur

Ces contrôles réemploient les formulations gelées et les mêmes versions des fiches. Ils ont été effectués **après** la conservation du premier essai. Les variantes du dictionnaire de 02 h 57, lorsqu’on les autorise dans le premier corpus, font remonter la fiche 32 dans l’ancien moteur sémantique. Elles ne prouvent pas que ce rang était possible avant 02 h 25. Le programme courant apporte aussi un repli par mots rares, limité à dix réponses. Le tableau donne les rangs des pièces visées, sans les attribuer au logiciel de l’époque.

| Requête | Variante | Cinq premiers résultats | Rang de la fiche 32 ou 53 |
|---|---|---|---:|
| Premier essai du cycle 24, cercle nu | sens courant | Aucun résultat | Hors résultats |
| Premier essai du cycle 24, cercle nu | mots courant | 1. Résoudre les règles de lampes par quotas et borner les essais · 2. Quand un fil intérieur du compteur sert aussi au décor · 3. Retrouver le compteur quand plusieurs fils servent au décor · 4. Une même règle peut donner un grand déficit ou un seul quota · 5. Retrouver les variables qui masquent une parité | Hors résultats |
| Précision distincte du cycle 24, cercle avec corde | sens courant | Aucun résultat | Hors résultats |
| Précision distincte du cycle 24, cercle avec corde | mots courant | 1. Résoudre les règles de lampes par quotas et borner les essais · 2. Deux lampes à 50 % peuvent cacher tout 3-SAT dans leur coïncidence · 3. Une même règle peut donner un grand déficit ou un seul quota · 4. Retrouver le compteur quand plusieurs fils servent au décor · 5. Deux formules qui changent de taille quand on change de représentation | Hors résultats |
| Premier essai du cycle 24, cercle nu | sens, lexique postérieur de 02 h 57 | 1. Ce qui déciderait P contre NP · 2. Comment accélérer SAT donne une borne inférieure de circuits · 3. Quelle borne sur les preuves suffirait à séparer P et NP ? · 4. Compter les solutions de SAT en temps sous-exponentiel · 5. Deux lampes à 50 % peuvent cacher tout 3-SAT dans leur coïncidence | 38 |
| Précision distincte du cycle 24, cercle avec corde | sens, lexique postérieur de 02 h 57 | 1. Ce qui déciderait P contre NP · 2. Deux oracles donnent deux réponses à P contre NP · 3. Comment accélérer SAT donne une borne inférieure de circuits · 4. Quelle borne sur les preuves suffirait à séparer P et NP ? · 5. Compter les solutions de SAT en temps sous-exponentiel | 16 |
| Premier essai du cycle 33, comparateurs gelés | sens courant | Aucun résultat | Hors résultats |
| Premier essai du cycle 33, comparateurs gelés | mots courant | 1. Reconnaître une parité calculée par plusieurs portes · 2. Découvrir les 25 auxiliaires du tore sous deux systèmes binaires gardés · 3. Des clauses de trois dans la glace, le vivant et les étoiles · 4. Une flèche cachée peut faire disparaître le dernier état de la glace · 5. Localiser le compteur à partir de ses quatre fils et de son comportement | 8 |

## Contrôle du coffre courant

Après la reconstruction, les deux index contiennent 489 fiches et l’atelier 512 notes. Les deux nouvelles sources privées sont présentes avec leurs questions-réponses. Les deux notices destinées à un public extérieur contiennent uniquement des sources publiques, sans référence aux cycles ou aux fichiers locaux. Les requêtes suivantes avaient été choisies avant l’indexation. Les douze premières réponses de l’API locale coïncidaient avec le calcul sur la matrice de l’atelier.

| Requête | Fiche | Rang par sens | Rang vectoriel |
|---|---|---:|---:|
| Comment savoir si deux branches possibles séparément acceptent une même valeur pour les interrupteurs qu’elles partagent ? | [A-167](../../fiches/veille-pequalnp-a167/README.md) | 1 | 1 |
| Quels ensembles de choix visibles peut-on coder exactement par les couvertures de cardinal minimum d’un graphe biparti de degré trois ? | [A-169](../../fiches/veille-pequalnp-a169/README.md) | 1 | 1 |

Pour reproduire le test historique depuis la racine, lancer `python3 -B memoire/evaluation/rejouer_pequalnp_historique.py --sortie /tmp/rejeu-pequalnp.json`. Le rejeu crée et retire ses propres coffres et index. Le modèle bge-m3 doit déjà être disponible sur Ollama local. Pour le contrôle de sensibilité sans recalcul vectoriel, passer `--contrelecture /tmp/rejeu-pequalnp.json`. Les tableaux, les requêtes gelées et le relevé intégral sont conservés sous `memoire/evaluation/`, hors des fiches indexées.
