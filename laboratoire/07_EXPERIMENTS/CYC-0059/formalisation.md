# CYC-0059 · Quantificateurs et contrôle du certificat fini

## Proposition examinée

Soit \(X\) l’ensemble des orientations complètes de \(\mathrm{reseau}(4)\) ayant deux entrées et deux sorties en chaque site et le bit 1 sur la liaison 0. Un pas inverse un cycle simple de longueur au plus huit, évitant la liaison 0 et dirigé dans l’orientation courante. Le profil \(J_*\) est la suite de masques hexadécimaux (0000, 0401, 0000, 0401). Son poids total vaut quatre.

Pour **tout** état de \(X\) de profil \(J_*\) et **tout** chemin fini issu de cet état aboutissant à \(D<4\), la longueur est au moins quatre et un sommet du chemin vérifie \(D\ge6\). **Il existe** un état de poids huit de ce profil et un même chemin qui atteint ces deux bornes, avec les valeurs successives 4, 6, 4, 4, 0. La question de l’existence d’une sortie depuis tout état de désaccord positif reste ouverte.

## Pourquoi une baisse équivaut ici à atteindre zéro

Dans chaque couche \(k\), les seize sites A portent en tout 32 bits positifs (les sorties de A). Les seize sites B en portent aussi 32 (les entrées en B). Après retrait des verticales, les deux comptages portent sur les mêmes liaisons horizontales et donnent \(32-|I_k|=32-|I_{k+1}|\). Ce raisonnement s’applique **à chaque état**, quelle que soit la variation de son poids commun en chemin. Entre deux masques de même poids, une distance de Hamming positive vaut au moins deux. Sur la liste cyclique des quatre masques, une inégalité entre voisins en impose au moins une seconde. Ainsi \(D>0\) implique \(D\ge4\). La seule parité du nombre de transitions dans chaque colonne autoriserait \(D=2\), par exemple pour les masques 0, 0, 0, 1, qui enfreignent l’égalité des poids.

## Exhaustivité et projection des chemins

Après retrait de la liaison 0, le graphe reste biparti et simple. Tout cycle considéré a longueur \(2r\), avec \(2\le r\le4\). Choisir deux sommets opposés, puis le plus petit pour origine, décompose le cycle en deux chemins simples de longueur \(r\) aux intérieurs disjoints. Réciproquement, deux tels chemins distincts ayant la même origine et la même arrivée forment un cycle simple. L’énumérateur parcourt toutes ces paires, puis dédoublonne les ensembles d’arêtes. J’ai aussi énuméré les cycles directement depuis leur plus petit sommet, en gardant le sens où le numéro de la première liaison est inférieur à celui de la dernière. Les deux procédés donnent 250 supports de longueur six et 653 de longueur huit.

Écrivons \(J(I)_k=I_k\mathbin{\oplus}I_{k+1}\) et \(D=|J|\), le poids étant pris sur les 64 bits. Si \(V(s)\) désigne les verticales d’un support \(s\), l’effet sur \(J\) de son inversion est l’addition XOR de \(a_s=J(V(s))\), indépendamment du reste de l’état. Soit \(A\) l’ensemble de ces incréments sur les 903 supports. Pour **toute** suite de pas légaux \(s_1,\ldots,s_t\) partant du profil \(J_*\), le désaccord final est \(J_*\oplus a_{s_1}\oplus\cdots\oplus a_{s_t}\). Prendre tous les mots sur \(A\) autorise à chaque pas tous les supports, y compris ceux devenus dirigés, les répétitions, les changements de plusieurs interfaces et les hausses arbitraires de \(D\). Cette inclusion suffit pour les exclusions. Pour l’existence, on contrôle la direction à chaque étape sur l’état complet.

Le calcul donne \(|A|=289\), \(0\in A\) et \(|A\oplus A|=38\,009\), où les deux termes peuvent être égaux. Pour chacun des 289 choix de \(a\), \(J_*\oplus a\notin A\oplus A\). Compléter par des zéros couvre aussi les mots de longueur inférieure à trois. Aucune baisse n’est donc possible en trois pas ou moins.

Depuis \(J_*\), le contrôle par support donne 123 fois le poids quatre, 160 fois six, 540 fois huit, 16 fois dix et 64 fois douze. Le contrôle vérifie en plus que **tout incrément non nul** donne un poids d’au moins six. Un chemin qui finit à \(J=0\) possède un premier incrément non nul. Auparavant \(J=J_*\), même si les autres liaisons de l’état ont changé pendant un nombre arbitraire de pas. Ce premier changement impose donc le pic d’au moins six.

## Correspondance avec la démonstration

J’ai rapproché le [manuscrit](../../05_PROOFS/DRAFTS/CYC-0059.md) de SHA-256 `c1857d43dd93f7b8b113146f2c50d3ee414a659b424a4e3e258b766061caf4d9` du [certificat](../RESULTS/CYC-0059-barriere.json) et du [vérificateur](../../../experiences/glace_barriere_desaccord.py). Le manuscrit énonce les deux bornes pour le profil entier et leur atteinte simultanée pour un témoin désigné. Les inclusions et calculs ci-dessus justifient ces quantificateurs. L’égalité des poids est établie dans chaque état. Le témoin conserve le poids huit sur les cinq états dénombrés.

Le bit de poids \(2^e\) code la liaison \(e\). J’ai recomposé les cinq mots complets du manuscrit et contrôlé leurs masques et leurs valeurs de \(D\). Sur chacun des quatre octogones, les huit sommets sont distincts, les flèches se suivent tête à queue et se referment dans l’état courant, et la liaison 0 est absente. Les cinq orientations respectent les quotas aux 128 sites et la lecture fixée. Le programme du cycle reproduit le JSON octet pour octet. Ce contrôle de correspondance apporte la vérification mathématique finie prévue au niveau 3. Aucune cible Lean n’a été compilée.
