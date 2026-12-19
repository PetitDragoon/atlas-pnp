# Évaluer une réponse de raisonnement

Quatre problèmes finis évaluent la capacité d’un agent à compter des occurrences, à conserver les multiplicités sous contraintes, à vérifier la compatibilité de projections et à produire une base commune à deux espaces binaires. Chaque réponse engage à la fois un verdict et un certificat que Python peut vérifier par énumération. Deux affirmations sont vraies et deux sont fausses.

Le 27 novembre 2026, le candidat à l’aveugle a obtenu **4/4** et a réfuté les deux affirmations fausses. Une variante de sa réponse accepte la compatibilité globale à partir des projections par paires et se trompe sur la répartition des solutions entre les deux valeurs d’un bit. Son score tombe à **2/4**. L’appel ayant livré une réponse a duré 11,39 s et le fournisseur a déclaré 15 766 jetons d’entrée et 347 de sortie. Un premier démarrage du client a échoué avant la réception d’une réponse, avec une consommation inconnue. Aucun montant monétaire n’a été fourni. [Reçu du passage](resultats/passage-v1.json)

## Rejouer le passage enregistré

Depuis la racine du projet, la première commande contrôle l’empreinte de la réponse brute et du matériel de l’épreuve, recalcule les scores de l’agent et de sa variante modifiée, puis les compare aux valeurs archivées. Elle exécute également les tests du barème. La seconde affiche le détail par question pour une réponse au même format. Les deux commandes utilisent uniquement Python et tournent hors ligne.

```sh
python3 -B laboratoire/07_EXPERIMENTS/benchmark/verifier.py
python3 -B laboratoire/07_EXPERIMENTS/benchmark/correcteur.py laboratoire/07_EXPERIMENTS/benchmark/resultats/reponse-agent.json
```

## Administrer et interpréter le banc

Transmettre uniquement le contenu de [l’énoncé](epreuves.md) à une session neuve, sans outil ni accès au correcteur ou aux résultats. Geler la sortie de la session avant la notation. Enregistrer la date, le client et le modèle lorsqu’il est connu, le nombre d’appels, la durée et la consommation communiquée par le fournisseur. Indiquer `null` pour une mesure absente. Les limites fixées avant le passage et les coûts effectivement observés ont des champs distincts.

Chaque problème rapporte un point quand le verdict et tous les éléments du certificat sont corrects. Un verdict juste accompagné d’un certificat erroné apparaît dans le décompte des verdicts exacts et rapporte zéro point de résolution. Le correcteur accepte l’ordre libre prévu par l’énoncé, les différentes bases valides et tout contre-exemple satisfaisant les conditions. Le détail distingue une abstention explicite, une question omise et une réponse mal formée. Le nombre d’affirmations fausses acceptées mesure une erreur particulièrement importante dans l’audit d’une preuve.

Le [reçu](resultats/passage-v1.json) contient le score par épreuve, les mesures du passage et les modifications exactes appliquées pour le contrôle de sensibilité. La [réponse de l’agent](resultats/reponse-agent.json) reste conservée séparément de cette variante synthétique. La répétition hors ligne reproduit la notation de cette réponse. Un nouvel appel au modèle constitue une nouvelle observation. Quatre cas publics et un seul passage donnent une mesure descriptive sur ces problèmes. Évaluer une progression scientifique ou comparer deux configurations demanderait des épreuves tenues en réserve et plusieurs passages appariés.
