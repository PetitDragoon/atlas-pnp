# CYC-0099 · Expérience de contradiction

À la racine, exécuter `python3 -B laboratoire/07_EXPERIMENTS/CYC-0099/controle.py` sans désactiver les assertions. Python 3.14.8, bibliothèque standard. [Code](controle.py) et [sortie](resultats.txt). Empreintes SHA-256 respectives
`76283791f3c7344d8e17347363bc373ec2d6015bd2e6f3bc720d5c4dae81d95e` et
`7499c6f74a419b738a062c5fbe5560d133d7456157e9b006c37a2b13a52e8231`.

## Partage et erreurs d’effacement

Un bit par mot d’entrée, la colonne i alterne par blocs de 2^i. Oracle par disjonction sur tous les témoins. Avec le premier bit p, Q et R les cofacteurs en 0 et 1, utiliser deux fois le même OU p∨Q dans la conjonction avec ¬p∨R. C’est le sélecteur exact selon p. Pour les deux signes de p, une fixation de son support suffit. Tester toutes les copies par k coordonnées et leurs valeurs, annuler les positifs incompatibles et ne garder ¬p à vrai que si p est impossible. Chaque copie est contenue dans l’oracle et leur réunion l’égale. Effacer ¬p sans filtrer produit les erreurs « pivot ».

Autre DAG, exemple de C avec X tout zéro, Y tout un, p et q les deux premières permissions de X. Vérifier la réutilisation de q∨¬p dans les deux contextes, la version aveugle et la séparation des traces en deux couleurs (Y isolé). Le terme redondant de Y peut être conservé après effacement. Le mot X privé de q est un faux OUI de l’effacement aveugle.

| Fonction | Entrées | OUI | Faux OUI pivot | Faux OUI du OU partagé |
|---|---:|---:|---:|---:|
| F₂, n=4 | 16 777 216 | 3 049 713 | 6 550 044 | 176 658 |
| G, n=4 | 256 | 81 | 74 | 8 |
| G, n=5 | 1 048 576 | 23 137 | 507 642 | 768 |

## Changements de représentation

À quatre noms, réduction des 64 triplets ordonnés sur les 16 affectations. Après fusion il reste quatre unaires et quatre triples, chacun avec quatre états de présence. Sur les 65 536 systèmes, les verdicts UNSAT direct et SAT après inversion des permissions et gadget à quatre noms frais sont opposés, avec 3 073 SAT. Sur les 256 tables de G, la projection vers F₃ préserve le verdict, les 16 minimaux ont chacun 16 permissions après projection au lieu de quatre. À cinq noms, les contrôles de reconstruction de A extraient exactement les 32 minimaux parmi les 1 024 tables à un motif par support.

Ces tests portent sur des calculs explicitement choisis. Ils n’énumèrent ni tous les DAG ni toutes les traces. La séparation asymptotique et le marquage syntaxique reposent sur la preuve.
