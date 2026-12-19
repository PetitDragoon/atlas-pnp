# CYC-0036 · Protocole et résultats reproductibles

Le programme d’acquisition relit le DIMACS sur disque. L’unique argument descriptif des deux projections est la suite des ports publics. Une requête lit ses bits dans cet ordre. Le générateur et les corrections de signe pour juger les sorties résident dans le banc externe. [Découverte, projection et compilation](interface.py) · [Banc de mesure](mesures.py) · [Oracle indépendant](oracle.py)

## Référence binaire, sans ports

Sur le fichier historique, les 578 noms présents dans une binaire forment un unique domaine. Les indices renvoyés par le certificat brut sont les 867 indices attendus, pour le fichier d’origine et pour la présentation signée, permutée et remélangée. Chaque occurrence a été contrôlée avec le témoin effectivement rendu. Sur le fichier attaché, ce même groupe sans exclusion compte 580 noms dont deux ports et rencontre 879 occurrences. Le certificat refuse. La projection de deux occurrences XOR sur ce groupe donnerait deux unités contraires. [Fichier de 915 occurrences](../CYC-0033/cycle-12.cnf) · [Contrôles et témoins](oracle.json)

## Découverte et décision

Sur le fichier de 919 occurrences, la localisation isole les 578 privés et 871 occurrences reliées aux trois ports. Les deux voies les remplacent par les deux clauses de la relation et transmettent le même résidu de 50 clauses au décideur de CYC-0033. La garde occupe la troisième place dans un essai où les trois littéraux publics découverts sont tous négatifs. La campagne déterministe compare 720 mots sur dix présentations, soit 2 160 décisions. L’oracle énumère toutes les affectations privées pour six petites présentations et vérifie aussi les extensions pour les valeurs des états du contexte, avec 48 appels indépendants à CaDiCaL sur les deux grandes présentations. Avec un seul maillon enlevé au petit anneau, une septième ligne devient possible, et la tomographie signale le défaut d’équilibre. [Entrée canonique de 919 occurrences](cycle-12-deux-egalites.cnf) · [Comparaison signée](comparaison.json) · [Oracle](oracle.json)

| Travail de projection, bloc à 871 occurrences | Huit réglages | Tomographie |
|---|---:|---:|
| Résolutions complètes du bloc | 8 | 0 |
| Graphes de tranches projetés | 0 | 2 |
| Occurrences lues pour les résolutions ou les deux tranches | 6 968 | 1 742 |
| Visites de voisins | 23 184 | 5 812 |

Aux deux tranches s’ajoute le repérage de la garde dans le bloc. Les visites sont celles des deux graphes effectivement utilisés, deux parcours sur des listes orientées pour 2-SAT, un parcours sur les voisinages symétrisés pour chaque tranche équilibrée. L’horloge paie également les lectures de garde, la construction des graphes et la gérance de leurs données.

## Temps CPU depuis la lecture jusqu’au verdict

Mesures dans le même processus Python, imports déjà chargés. Fichier relu à chaque préparation, sans vider le cache disque du système. Un lot compte une préparation puis chaque décision individuelle sans cache. Le protocole fixe d’avance les mots du lot. Le temps inclut l’accumulation des compteurs et de l’empreinte des réponses, qui est ensuite contrôlée contre l’oracle hors chronométrage. Les mots uniques OUI, NON de parité, NON pair de l’interface sont respectivement l’entier 0, l’entier 1 et l’entier 513, sur douze bits.

| Lot | Direct | Huit réglages | Tomographie |
|---|---:|---:|---:|
| Un OUI | 1,87 ms | 10,95 ms | 2,80 ms |
| Un NON impair compatible avec le bloc | 1,85 ms | 10,97 ms | 2,78 ms |
| Un NON pair refusé par le bloc | 1,86 ms | 10,94 ms | 2,71 ms |
| Les 4 096 mots | 5 188,52 ms | 150,72 ms | 146,96 ms |

Chaque entrée est la médiane du temps total, sur six passages par voie pour un mot et trois pour le lot, en rotation. Une autre mesure décompose la préparation en douze passages par voie. Les médianes locales pour lecture, localisation, projection et compilation sont respectivement 0,514, 0,433, 9,872 et 0,013 ms pour les huit réglages et 0,518, 0,427, 1,734 et 0,010 ms pour la tomographie. Ces médianes par phase et les médianes des totaux proviennent de séries distinctes. [Durées et compteurs des passages](chronos.json) · [Durées par phase](phases.json)

Les 4 096 décisions se répartissent dans les trois voies en 1 536 OUI et 2 560 NON, dont 512 NON pairs. Les deux voies compilées totalisent chacune 204 288 lectures de clauses et 294 912 visites d’arcs pendant les décisions. Le direct effectue 3 764 224 lectures et 12 263 424 visites. Le temps total pour Q mots est Θ(n+k+Qn) dans les deux voies compilées sur des identifiants indexés. Le gain sur les huit résolutions se concentre dans une préparation payée une seule fois.

## Rejouer depuis la racine

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0036/interface.py laboratoire/07_EXPERIMENTS/CYC-0033/cycle-12.cnf --voie binaire
python3 -B laboratoire/07_EXPERIMENTS/CYC-0036/interface.py laboratoire/07_EXPERIMENTS/CYC-0036/cycle-12-deux-egalites.cnf --ports 1 2 3 4 5 6 7 8 9 10 11 12 --voie tomographie --mot 001000000001
python3 -B laboratoire/07_EXPERIMENTS/CYC-0036/mesures.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0036/oracle.py
```

L’option `--chronos` de mesures.py effectue les mesures temporelles sur la machine qui exécute la commande et remplace les deux relevés de durée. La comparaison déterministe et l’oracle s’exécutent par défaut en relecture des résultats publiés.
