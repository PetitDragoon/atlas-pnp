# Expérience et rejeu des préparations

La spécification a fixé les deux méthodes et autorisé leur compilation avant toute exploration. Chaque passage ouvre le même fichier et lit les mêmes littéraux publics signés. P découvre la forêt, puis projette par résolution des feuilles. D indexe les incidences brutes, puis parcourt chaque composante et compile son test public en comparant ses nombres de clauses et d’arêtes. Chaque voie prépare son plan une fois par lot. Les valeurs r et h, les arbres attendus, le mot de référence et la relation attendue restent dans le banc. [Énoncé figé](../../01_PROBLEM/cycle-0047/spec.md) · [Projection](projection.py) · [Direct](direct.py) · [Décideur commun](commun.py)

## Temps écoulé sur le DIMACS de référence

Médianes locales en millisecondes pour six rotations appariées, Python 3.14.8 sur arm64. La médiane de chaque phase est calculée séparément de celle du total. Chaque passage recommence à la lecture et inclut tous les verdicts. Les fichiers et le processus bénéficient des caches du système. La génération des cas, les copies de contrôle et l’oracle restent hors chronomètre. Les deux sorties sont comparées en tant que multiensembles de clauses signées, indépendamment de l’ordre de traversée. Cet ordre permet d’éviter un tri dans les deux préparations. [Protocole et contrôles](mesures.py) · [432 passages archivés](chronos.json)

| Présentation | Requête | Voie | Lecture | Découverte des incidences | Projection P ou compilation D | Décisions | Total |
|---|---|---|---:|---:|---:|---:|---:|
| originale | 1 OUI | P | 0,263 | 0,380 | 0,064 | 0,003 | 0,725 |
| originale | 1 OUI | D | 0,263 | 0,155 | 0,096 | 0,003 | 0,517 |
| originale | 1 NON | P | 0,261 | 0,360 | 0,060 | 0,003 | 0,694 |
| originale | 1 NON | D | 0,262 | 0,159 | 0,095 | 0,003 | 0,516 |
| originale | 1 024 mots | P | 0,264 | 0,357 | 0,061 | 1,786 | 2,470 |
| originale | 1 024 mots | D | 0,263 | 0,156 | 0,098 | 1,762 | 2,304 |
| signée | 1 OUI | P | 0,302 | 0,522 | 0,079 | 0,003 | 0,906 |
| signée | 1 OUI | D | 0,297 | 0,223 | 0,116 | 0,004 | 0,645 |
| signée | 1 NON | P | 0,293 | 0,493 | 0,079 | 0,003 | 0,868 |
| signée | 1 NON | D | 0,292 | 0,219 | 0,116 | 0,003 | 0,638 |
| signée | 1 024 mots | P | 0,309 | 0,514 | 0,083 | 1,893 | 2,790 |
| signée | 1 024 mots | D | 0,295 | 0,218 | 0,115 | 1,933 | 2,544 |

## Tailles et décisions

Six couples (r,h) font varier r à hauteur fixée et h à r fixé. Chacun est essayé dans la numérotation d’origine et après permutation des noms, signes, clauses et littéraux. Sur T(9,5), le fichier contient 567 clauses, 1 404 occurrences de littéraux et 558 privés. Les 558 résolutions réalisent 828 propositions d’insertion de littéraux publics dans les résolvants parents en présentation originale. Les deux méthodes émettent neuf clauses à deux littéraux. L’évaluateur parcourt les dix bits et les dix-huit littéraux pour chaque réponse. Il rend 144 OUI et 880 NON, y compris après transport des ports signés. [Compteurs pour chaque taille](couts.json) · [DIMACS de départ](arbres-r9-h5.cnf)

L’oracle brut énumère 299 184 affectations sur six petites tailles sous trois présentations et obtient les mêmes 132 décisions que les deux procédures. Quinze témoins couvrent 24 mots, dont les composantes cycliques, les multiplicités fautives, les signes privés égaux et le bord vide. Sur le grand DIMACS, l’oracle CaDiCaL vérifie les 1 024 mots, et chacun de ses 144 modèles a été vérifié sur toutes les clauses et les hypothèses publiques. [Oracle indépendant](oracle.py) · [Résultats](oracle.json)

## Reproduire

Depuis la racine du projet, les deux premières commandes rejouent les vérifications. Le banc de temps peut renouveler son archive avec l’option --chronos. La dernière commande applique une seule préparation directe à deux mots sur le fichier conservé. Remplacer direct par projection reproduit les deux mêmes décisions.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0047/mesures.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0047/oracle.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0047/decider.py laboratoire/07_EXPERIMENTS/CYC-0047/arbres-r9-h5.cnf --voie direct --ports 1 2 3 4 5 6 7 8 9 10 --mot 1111111111 --mot 0000000000
```
