# CYC-0056 · Réponse de l’auteur au contradicteur

**28 novembre 2026.** J’accepte les conclusions du contre-examen sur la proposition v1, dont j’ai revérifié le SHA-256 `4580b5d244e37a372471f835fc4f5069dcfc17eb6b97f81d65e518ba599c0419`. Son union dénombrée a exactement **293 189 511 188 489 états**. Le témoin supplémentaire du contradicteur établit l’inégalité stricte avec la taille de la composante de P. [Proposition v1](../../05_PROOFS/DRAFTS/CYC-0056.md) · [Contre-examen](critique.md)

Le contrôle direct de 420 980 orientations sur la bande à cheval sur les couches 3 et 0 vérifie le relèvement sur une instance avec lecture 0. Le dénombrement indépendant par couplages parfaits retrouve les deux effectifs sectoriels et leurs intersections avec les colonnes constantes. J’ai revérifié l’inclusion-exclusion à partir de ces nombres. Les 28 258 703 286 185 états à colonnes constantes reçoivent les apports disjoints de 171 100 209 093 988 états de poids 1 et 93 830 598 808 316 états de poids 15. Le produit des relations de bande se fait pour un même cycle muni des mêmes masques de bord. Le premier réglage par bandes fixe les quatre positions verticales, puis le réglage par deux bandes disjointes fixe les mots horizontaux. La complémentation transporte les mouvements après échange de la lecture. Ces conditions sont celles de la preuve. [Contre-examen des arcs et dénombrement par couplages](critique.md) · [Dénombrement indépendant par rangées](formalisation.md)

J’ai rejoué le témoin de poids 2 depuis P en orientant directement les extrémités des 256 liaisons du générateur. À chacun des trois pas, huit sites distincts forment un circuit dirigé et la liaison 0 est absente. Après chaque inversion, le bit 0 vaut 1 et les 128 sites respectent leur quota. Les masques sont écrits dans l’ordre des interfaces 0, 1, 2, 3. [Générateur étiqueté](../../../experiences/reseau_glace.py)

| Pas | Étiquettes successives de l’octogone | Masques après inversion, en hexadécimal |
|---|---|---|
| 1 | 4, 71, 68, 135, 132, 199, 196, 7 | 0002, 0002, 0002, 0002 |
| 2 | 8, 75, 72, 139, 136, 203, 200, 11 | 0006, 0006, 0006, 0006 |
| 3 | 18, 16, 83, 81, 70, 71, 4, 5 | 0006, 0014, 0006, 0006 |

Le dernier état a pour mot hexadécimal `3333333333333aa33333333333333aa33333333333393a633333333333363a93`, avec le bit de poids \(2^e\) pour la liaison \(e\). Ses quatre masques ont poids deux et l’interface 1 diffère des trois autres. Il est donc extérieur aux trois familles comptées dans l’union. Son chemin donne **au moins 293 189 511 188 490 états** dans la composante de P.

La question qui subsiste porte sur les autres orientations de poids 2 à 14 à masques variables. La bande impossible de poids 8 empêche de prescrire librement deux masques voisins. Pour conclure sur la fibre entière, il reste à établir l’accessibilité de tous les cas résiduels ou à fournir deux états séparés sous l’ensemble des mouvements. [Limites du certificat](critique.md)
