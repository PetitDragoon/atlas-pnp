# Test cyclique du cas nº 16 : question figée (3 décembre 2026)

Décision de l'auteur du carnet, le 3 décembre 2026 : lancer ce test et la lecture du lemme 3.6 de Banakh et Michno avant de choisir entre la piste cyclique et la piste « loi 4/9 » du blocage C2 (cycle 82, C-485). Les deux programmes sont écrits par des intervenants distincts qui ne voient pas le travail l'un de l'autre.

## Modèle

- A = {00111, 01011, 01100, 01101, 10001, 10010} ⊆ {0,1}⁵ ; B = OU₅ = {0,1}⁵ ∖ {00000}.
- **Symétrie d'arité n** : f : {0,1}ⁿ → {0,1} telle que, pour toute matrice 5 × n dont chaque colonne est dans A, le mot de longueur 5 obtenu en appliquant f à chaque ligne est dans B. Autrement dit, il n'existe aucun choix de colonnes c₁, …, cₙ ∈ A tel que f s'annule sur les cinq lignes.
- **Pliée** : f(¬x) = ¬f(x). **Idempotente** : f(0…0) = 0 et f(1…1) = 1. **Cyclique** : f(x₁, …, xₙ) = f(x₂, …, xₙ, x₁).

## Acquis du cycle 82 (démonstration, proposition 6)

- En arité paire, aucune fonction pliée n'est cyclique.
- Une symétrie cyclique d'arité km donne, en identifiant les coordonnées modulo m, une symétrie cyclique d'arité m. L'absence à l'arité m entraîne donc l'absence à tout multiple de m.
- S'il existe des symétries cycliques d'arités impaires arbitrairement grandes, le minion des symétries ne vérifie la condition 2-à-1 aléatoire de Banakh et Michno pour aucun choix de paramètres : la méthode entière tombe, pas seulement C2.
- Mesuré sans certificat (un seul solveur pour l'arité 11) : aucune symétrie cyclique pliée et idempotente aux arités 9 et 11.

## Question

Pour chaque arité impaire n de 3 à 23, existe-t-il une symétrie pliée, idempotente et cyclique du cas nº 16 ?

## Livrables attendus de chaque programme

1. Pour chaque arité traitée : le verdict « existe », avec une table de vérité témoin, ou « n'existe pas ».
2. Un verdict « existe » est contrôlé par une vérification de la propriété de symétrie indépendante du solveur qui a trouvé le témoin.
3. Un verdict « n'existe pas » est **certifié** quand c'est possible : preuve DRAT ou LRAT produite par le solveur et contrôlée par un vérificateur. Le dépôt contient un vérificateur LRAT écrit pour le cycle 71 (`laboratoire/07_EXPERIMENTS/CYC-0071/verifier_rup.cpp`, `verifier_lrat.py`). Un verdict non certifié porte « mesure ». Les arités 9 et 11 sont à certifier en priorité.
4. Pour chaque symétrie cyclique trouvée : son influence totale et son influence maximale sous la loi uniforme et sous la loi μ_p avec p = 4/9 (chaque coordonnée vaut 1 avec probabilité p), en nombres exacts.
5. Les arités non atteintes faute de temps, avec le temps et la taille de la dernière instance.
6. Le coût mesuré (temps de calcul) et la version des solveurs.

## Ce que le test ne dit pas

Une absence aux arités testées ne démontre pas C2. Une existence aux arités testées ne réfute pas la méthode : il faut des arités arbitrairement grandes, ce qu'un calcul fini ne donne pas.
