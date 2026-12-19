# CYC-0053 · Rapport du contradicteur

**Version examinée.** [Démonstration v1](../../05_PROOFS/DRAFTS/CYC-0053.md), SHA-256 `10000cfc054ee4e948c453dae99295cf82c47593fa8ace73519b0502c1eeaddc`. J’ai reçu l’[énoncé figé](../../01_PROBLEM/cycle-0053/spec.md) et la démonstration. J’ai reconstruit les liaisons à partir des coordonnées de la démonstration et vérifié les exemples ci-dessous indépendamment de son certificat.

## Le premier pas face à tous les détours

Peut-on démarrer par un cycle mêlant les couches et compenser les déplacements verticaux ? Dans P, une liaison verticale ne se traverse que dans le sens des couches croissantes. Un retour qui utilise au moins une de ces liaisons en utilise donc au moins \(n\), toutes dans la moitié B → A du cycle. Si le retour reste dans une couche, ses traversées B → A sont toutes de type 2, leur déplacement en \(y\) a le même signe, et les traversées A → B conservent \(y\). Là encore, la moitié B → A compte au moins \(n\) liaisons. Ce raisonnement couvre même les cycles qui emprunteraient la liaison observée. En les interdisant, on conserve le minorant.

Une orientation intermédiaire peut pourtant admettre des pas plus courts. En période 4, voici un contrôle par numéros de liaison. Depuis P, retourner successivement ces deux cycles dirigés de longueur 8, dans l’ordre de parcours indiqué.

1. `36, 103, 100, 167, 164, 231, 228, 39`
2. `37, 50, 49, 14, 13, 26, 25, 38`

Le premier utilise les types 0 et 3, le second les types 1 et 2. Ils n’ont aucune liaison commune. Le second reste donc dirigé après le premier pas. Dans l’orientation atteinte, `41, 36, 38, 25, 24, 42` forme un cycle caché dirigé de longueur 6. Il visite successivement, dans la couche 0, les sites \(A(2,2),B(1,2),A(1,2),B(1,1),A(2,1),B(2,1)\), puis revient en \(A(2,2)\). Ce témoin exclut l’extension à toutes les orientations du minorant sur la longueur d’un cycle de P. La v1 applique précisément ce minorant au premier pas, qui existe sur tout trajet de P à Q puisque les deux états diffèrent.

## Période 2 et observation

À \(n=2\), les signes opposés coïncident modulo 2, mais chaque A a encore quatre voisins B distincts. Les déplacements horizontaux changent des coordonnées différentes, et le voisin vertical est dans l’autre couche. Un cycle de désaccord visite deux sites A distincts et deux sites B distincts avant le retour. Les quatre cycles de quatre liaisons ainsi obtenus joignent P à Q en quatre pas. Dans la colonne \((x,y)=(1,0)\), le cycle extérieur vaut `4, 23, 20, 7` et évite la liaison observée. Le masquage porte sur une seule liaison étiquetée, la liaison 0. Les autres liaisons de type 0 peuvent changer.

## Comptage et optimalité

Pour chaque couche, un couple de liaisons du désaccord fait avancer l’abscisse de \(d_k\) et conserve \(x+y\) sur les sites A. Ces deux propriétés donnent la longueur exacte \(2n\) et les \(n\) composantes par couche. Le calcul indépendant retrouve, pour les périodes 2, 4, 6 et 8, respectivement 4, 16, 36 et 64 composantes, toutes de longueur \(2n\). Une recherche en largeur des plus courts retours dirigés depuis chaque site de P, après retrait de la liaison 0, donne respectivement 4, 8, 12 et 16 liaisons.

En période 4, l’énumération des masques de liaisons retournées sur les seize composantes produit 65 536 masques distincts. Chaque masque conserve les quotas, car les cycles sont disjoints et dirigés au moment de leur retournement. Le cycle de colonne `4, 71, 68, 135, 132, 199, 196, 7` renverse la liaison 4, qui reste fixe sur les 65 536 masques. Son état d’arrivée appartient donc à la composante accessible au plafond 8, hors de cette famille.

Le minorant de \(n^2\) pas au plafond \(2n\) tient même si un trajet utilise des liaisons d’accord ou répète des liaisons. Les \(2n^3\) liaisons où P et Q diffèrent doivent toutes être retournées au moins une fois. Le chemin construit atteint simultanément le plafond minimal et ce nombre de pas.

## Garanties transférables et verdict

Le calcul de la longueur initiale dépend de l’orientation uniforme par type dans P et du signe constant dans chaque couche. Le chemin explicite dépend du désaccord particulier de P et Q et de la possibilité de retourner chacun de ses cycles en évitant la lecture. Pour deux états compatibles quelconques, l’équilibre des degrés dans leur désaccord suffit à la décomposition en cycles simples dirigés, tous cachés. Cet argument donne le plafond suffisant \(2n^3\) sur la fibre entière. La paire P–Q impose le minorant \(2n\) pour cette fibre. La valeur exacte du plafond global reste à établir.

**Verdict.** J’accepte les énoncés de la v1 au périmètre indiqué. Les objections sur les petits pas intermédiaires, la période 2, l’observation, le nombre d’états et l’optimalité sont levées. Aucune correction de la démonstration n’est requise de l’auteur.
