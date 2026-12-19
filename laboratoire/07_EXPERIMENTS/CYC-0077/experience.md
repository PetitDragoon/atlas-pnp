# Reproduire CYC-0077

Les programmes partent des incidences de `reseau(6)`, avec les étiquettes d’origine. Depuis la racine, exécuter les commandes suivantes avec Python sans optimisation. Les calculs sur les couplages compilent leurs noyaux avec un compilateur C++17 dans un dossier temporaire.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/verticales.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/a_feuillets.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/a_excursions.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/boule.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/verifier_rayon.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/verifier_detour.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/verifier_poids.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/b_invariants.py
```

## Poids verticaux 0 et 36

Le test des doubles tours retient les 25 paires préparables dans chaque classe des trois modes de couche. Les onze classes rejoignent la classe de référence dans les trois modes. Le nombre exact d’orientations couvertes égale 335 790 045 872 033 544 564 903 936 000 000. Le fichier c_verifier.py permet aussi de rejouer la construction initiale par paquets de 36 retournements. Elle atteint 859 867 sextuplets sur 1 771 561 par sens vertical. Le double tour démontre le raccord des sextuplets restants également.

## Type 0 uniforme

Le calcul dans les feuillets obtient 281 268 couplages par feuillet. Les 21 classes internes peuvent toutes être utilisées. Les doubles excursions relient les sextuplets par réglages consécutifs avec restauration des auxiliaires. Le résidu de six sextuplets possédant uniquement des singletons est contrôlé par les passages à un tour. L’ensemble compte 495 133 088 900 261 982 469 829 305 012 224 orientations. Le programme a_tours_bloques.py vérifie sur un état complet la limite de la première préparation bichrome.

## Désaccord avec P

Les deux énumérations restituent 781, 22 260 et 319 032 départs aux distances respectives 12, 16 et 20. La seconde vérifie un trajet non croissant d’au plus cinq pas pour chacun. Dès la distance 24, le témoin de l’hélice a 893 voisins et chacun est plus loin de P. Le trajet explicite rejoint la région normalisée. La portée de la descente monotone change donc exactement à cette distance.

## Premier changement de poids

Au poids 18, les 55 857 supports sont testés dans l’état déposé. Parmi eux, 1 112 sont dirigés et tous préservent le poids. Les 138 cycles donnés dans poids18.json conduisent à un état au poids 0. Le programme contrôle chaque support et les 432 quotas à chaque pas.

## Invariants

Le contrôle entier trouve successivement les rangs 429, 429, 429 et 432 aux plafonds six, huit, dix et douze. Les mouvements réalisables depuis P ou un voisin suffisent à atteindre le dernier rang avec des pivots unités. La projection de la composante de P sur chaque paire d’étoiles réalise en tout 3 320 415 motifs étiquetés. Pour chacune des 54 autres affectations considérées, un troisième site subit un excès de bits égaux.

La recherche des règles globales a rencontré des états hors de P où aucun pas ne diminue le rang du 71. Des listes de deux ou trois pas corrigent certains de ces états. La couverture de tous les états par des listes de pas légaux reste à établir. La recherche d’un ensemble fermé défini par des bits imposés n’a fourni aucun certificat de séparation. Ces essais exploratoires ne servent pas de prémisse aux preuves de raccord ci-dessus.
