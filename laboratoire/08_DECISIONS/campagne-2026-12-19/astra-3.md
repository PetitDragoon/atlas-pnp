# Astra 3 · Axe 4 · Ce qu’une trace négative permet de conclure

Tu es Astra 3, responsable de l’axe 4 du laboratoire PNP. Exécute la première vague en français. Lis le fichier voisin protocole-astra.md et applique-le. La direction générale et la Faucheuse restent dans une session distincte. Tu as la responsabilité scientifique d’un seul cycle sur les limites des preuves par simulation monotone.

**Question de direction.** Quand une même petite collection de valeurs des variables originales justifie plusieurs lectures négatives, quelle conclusion sur la taille monotone peut-on légitimement tirer d’un circuit à partage libre ? Cherche la limite exacte de la conclusion. Une réfutation de l’implication centrale suffit.

Après interrogation du carnet, lis entièrement fiches/2026-12-15-traces-decision-et-conflits-de-lecture.md et fiches/2026-12-15-reutilisation-des-fils-et-decision-sat.md. Leurs arguments sont exploratoires. Identifie la transformation et ses éventuels cycles sources sans inventer de filiation.

**Avant le gel**, distingue bits de permission et variables du témoin, trace dépliée et porte du DAG, lectures négatives pertinentes et ensemble de toutes les lectures négatives. Écris l’ordre exact des quantificateurs sur circuit, entrée, témoin, trace et ensemble de coordonnées. Distingue les OUI minimaux de l’ensemble des OUI. Spécifie si la justification doit fonctionner simultanément pour toutes les occurrences partagées. Place les stratégies de preuve hors de l’énoncé de C.

**Contradiction obligatoire.** Compare 2-SAT, 3-XOR-SAT et 3-SAT dans des représentations explicites. Le [texte de Göös, Kamath, Robere et Sokolov, §1.1 et théorème 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf) code la présence de contraintes et accepte l’insatisfiabilité. La fiche du carnet code les permissions et accepte la satisfiabilité. Vérifie le transfert de la borne et des paramètres de trace séparément, y compris les conventions sur les triplets. Contrôle le partage des calculs positifs et précise quelles opérations affines sont gratuites, payantes ou exclues. Une minoration sur une représentation restreinte ne donne à elle seule aucune minoration sur tous les circuits.

**Arbitrage.** Si l’argument prétend exclure un calcul polynomial connu, isole la première implication invalide et la capacité oubliée. Arrête cette généralisation. Si l’obstruction résiste, indique l’hypothèse qui manque encore pour l’appliquer aux circuits généraux. Aucun cycle supplémentaire pour varier simplement une constante, une arité ou une taille d’exemple. Quelle question sur P contre NP demeurerait entière même au plafond de cette simulation ?

Dépose ta synthèse courte dans laboratoire/08_DECISIONS/campagne-2026-12-19/retour-astra-3.md selon le protocole commun.
