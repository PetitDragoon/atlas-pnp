# Analyse de la direction, écrite avant la lecture du rapport scellé de C (15 décembre 2026)

Route « Importer une séparation algébrique ». Étude de faisabilité demandée par l'auteur du carnet après la publication des familles OpenAI 382 à 384. Ce fichier fige mon analyse avant d'ouvrir le rapport de l'explorateur C et avant de recevoir celui du lecteur des manuscrits. Ces deux rapports confirmeront, corrigeront ou réfuteront ce qui suit. Statuts : `[Démontré]` (preuve courte ci-dessous), `[Calculé]` (script `direction-scripts/tests_direction.py`, 43 contrôles, 0 échec, 0,11 s), `[Inférence]`, `[De mémoire]`.

## Questions et réponses

**La géométrie arithmétique des tenseurs agit-elle là où notre route bute ?** Probablement non. Elle rend le prix d'un indice partagé robuste à deux erreurs sur l'objet visé, une erreur numérique petite et une erreur divisible par 2^q. Notre blocage est de l'autre côté : il faudrait qu'un petit calcul booléen produise un objet de faible prix, et aucune décomposition de ce type n'existe sans borne de degré.

**Peut-on changer l'ambiguïté du cube en erreur de congruence ?** Non, dans la forme naturelle. Une substitution qui rend x² − x divisible par 2^q est constante modulo 2^q (lemme des idempotents) : elle ne garde que la valeur en un point du cube.

**Quel test simple élimine une transformation ?** Deux tests. Le premier est la disjonction d'ensembles : une fonction facile dont la table a un rang plein sur tout corps et modulo toute puissance de 2. Le second oppose le permanent au cycle hamiltonien : les deux sont difficiles comme polynômes formels, mais décider le premier est facile (couplage parfait).

## Deux côtés d'une borne inférieure

Une borne par le prix géométrique (familles 379 et 382) compare deux objets :
- **côté cible** : l'objet Y que le calcul doit produire (identité d'un indice partagé, polynôme de graphe) ;
- **côté calcul** : la preuve que tout petit calcul produit un objet Z décomposable en peu de termes de prix faible, chacun pour sa propre coupure.

Pour les polynômes formels, le côté calcul est fourni par une décomposition de type Valiant–Skyum–Berkowitz–Rackoff, qui exige une borne de degré `[Inférence, à confirmer par le lecteur sur M2]`. La famille 382 change le côté cible : Y = Z + G + E, avec G divisible par 2^q, E petit en norme et Z de dénominateur 2^b, et le rang survit en proportion q/(q + b) (fiche du rang de coupure). Elle ne dit rien, d'après les fiches, du côté calcul.

Or le blocage de la route est du côté calcul :
- les deux ingrédients manquants du cycle 94 sont un traitement par lots indépendant du degré et une réduction de degré bon marché sur le cube ;
- Hrubeš 2016 : multilinéariser une fonction facile peut être VNP-difficile ;
- le constat 1 du 6 décembre : l'idéal du cube modifie toute composante de degré ≤ n.

`[Inférence]` La géométrie arithmétique est donc orthogonale aux deux ingrédients du cycle 94, sauf si le lecteur trouve dans 382 un énoncé côté calcul.

## Transformations examinées

### T1 · Relever le cube en 2-adique : l'ambiguïté du cube comme erreur de congruence

**Idée.** Si C est un circuit à constantes entières juste sur {0,1}ⁿ, alors C(a + 2^q u) ≡ f(a) mod 2^q pour tout a du cube et tout u entier. L'ambiguïté C − f ∈ I_ℤ devient une erreur G divisible par 2^q au voisinage 2-adique du cube, exactement la forme de l'erreur de 382.

**Réfutation `[Démontré]`.** Pour garder une information formelle, il faudrait une substitution x = φ(y) en variables formelles avec φ² − φ ≡ 0 mod 2^q. Les idempotents de (ℤ/2^q)[y₁, …, y_m] sont 0 et 1. Réduits modulo 2, ils sont idempotents de 𝔽₂[y], anneau intègre, donc égaux à 0 ou 1. Un idempotent se relève de façon unique modulo l'idéal nilpotent 2·(ℤ/2^q)[y]. Contrôle `[Calculé]` : (ℤ/4)[y] et (ℤ/8)[y], degré ≤ 3, idempotents (0) et (1) seulement.

Donc C(φ(y)) est constant modulo 2^q : le voisinage 2-adique ne porte que la valeur en un point du cube. La version archimédienne, le voisinage réel a + δy, redonne les jets de l'idéal du cube, fermés le 6 décembre (constats 1 et 2, Hrubeš 2016). La reformulation adélique échoue dès l'entrée : l'idéal du cube n'est pas un phénomène de congruence. Il ne reste que les tables de valeurs, d'où T2.

### T2 · Le tableau de valeurs comme tenseur, avec un prix géométrique, exact ou arithmétique

**Idée.** T_f ∈ (𝔽²)^{⊗n} ⊗ 𝔽² est l'objet invariant par excellence : T_f(x, o) = [f(x) = o], et il ne dépend que de la fonction. Les opérations d'un circuit sont des restrictions locales :
- le produit point par point est l'image de T_f ⊗ T_g par l'application de copie e_a ⊗ e_b ↦ δ_{ab} e_a en chaque site ;
- la somme est l'image de T_f ⊕ T_g par (u, v) ↦ u + v.

Tout point spectral est donc sous-multiplicatif et sous-additif porte par porte.

**Réfutation 1, la borne de l'étoile `[Démontré]`.** Plaçons les entrées aux points a_i et la sortie au point o. T_f est l'image de ⊗_i Δ_{{a_i, o}}(2) par l'application locale en o qui envoie e_x sur e_{f(x)}. Donc H(T_f) ≤ Σ_i |a_i − o| pour **toute** fonction f, facile ou difficile. Le calcul local est gratuit : un circuit peut placer toutes ses portes en o. Le prix mesure une communication, pas un calcul.

**Réfutation 2, DISJ `[Démontré + Calculé]`.**
- La matrice de la disjonction d'ensembles est ⊗ [[1,1],[1,0]], de déterminant ±1, donc unimodulaire. Elle a un rang plein sur ℚ, 𝔽₂, 𝔽₃, 𝔽₅ et 𝔽₇ (contrôlé pour n ≤ 5, et sur 𝔽₂ jusqu'à n = 6).
- Si l'on fixe la sortie à 1, T_DISJ se restreint à une matrice de rang plein entre le site des x et celui des y, équivalente à Δ(2^n). D'où H(T_DISJ) ≥ n·|X − Y|, qui atteint la borne de l'étoile quand o est placé en X.
- La version arithmétique ne sauve rien. Une matrice unimodulaire se ramène à l'identité par des applications locales entières, qui préservent la divisibilité par 2^q et les dénominateurs. Le minorant de 382 s'applique donc tel quel, et le rang robuste de DISJ est maximal. Or DISJ se calcule par un circuit de taille linéaire.

**Pour comparaison, IP `[Calculé]`.** Le produit scalaire modulo 2 a :
- un rang n sur 𝔽₂ et 2ⁿ − 1 sur ℚ ;
- un relèvement explicite modulo 2^q, de rang ≤ Σ_{k≤q} C(n, k) : par exemple 10 au lieu de 16 pour n = 4, q = 2.

La congruence rend IP « facile » et laisse DISJ « difficile » : la mesure se trompe des deux côtés.

**Conclusion `[Inférence]`.** Tout objet tiré de f par des applications linéaires inversibles bit par bit a le même prix que la table : Fourier, Möbius, représentant multilinéaire. Aucun tenseur linéaire invariant par changement de représentation ne mesure la taille de circuit. Il faut un objet non linéaire en f, ou un objet qui dépend du calcul.

### T3 · Relèvement à lecture unique : chaque feuille a son site

**Idée.** Une formule de taille L devient une formule à lecture unique en L variables, et les coupures retrouvent un sens.

**Bilan.** L'objet résiste aux changements de représentation au niveau des formules (on prend le minimum sur les formules). Il échoue sur le partage libre : le relèvement d'un circuit avec partage est exponentiel. Les bornes de formules connues restent polynomiales (Nechiporuk 1966, Andreev 1987, de mémoire). Ce n'est pas une voie pour les circuits.

### T4 · Le mécanisme commun d'abc, ERH et Schanuel, et la méthode polynomiale

**Mécanisme `[Inférence, à confirmer par le lecteur]`.**
- Un objet auxiliaire non nul : un déterminant, un mineur ou un tenseur.
- Une forte divisibilité locale, en plusieurs places.
- Une borne globale de taille.
- Une contradiction par la formule du produit : un entier non nul divisible par 2^k vaut au moins 2^k en valeur absolue.

Le prix tensoriel remplace le déterminant de Stepanov quand celui-ci coûte trop cher.

**Analogue booléen connu.** La méthode polynomiale : Razborov 1987 et Smolensky 1987 (approximation de bas degré sur 𝔽_p), Beigel et Tarui 1994 (amplification de module), Williams 2014. C'est la seule lignée **nativement fonctionnelle** :
- elle porte sur la fonction sur le cube ;
- elle supporte le partage libre, puisque le degré d'approximation se compose couche par couche.

Sa limite est la profondeur. Le degré croît comme une puissance de log s par couche, et il n'existe aucune réduction de degré pour les circuits généraux. C'est encore l'ingrédient (ii) du cycle 94.

**Version tensorielle.** Remplacer « approximant de bas degré » par « approximant de faible prix arithmétique ». La première implication manquante est un lemme d'approximation pour le prix : pour chaque porte booléenne, des approximants des entrées de prix ≤ h₁, h₂ et d'erreur (ε, q) donnent un approximant de la sortie de prix ≤ h₁ + h₂ + O(log 1/ε). Il faudrait aussi que les objets de prix ≤ h forment une famille « petite ».

**Objection immédiate.** Par la borne de l'étoile, les objets fonctionnels ont un prix borné par n·diam. Le prix doit donc porter sur une représentation de l'approximant, et non sur sa fonction, et le partage redevient coûteux.

État : spéculatif, et plus près de la méthode polynomiale connue (barrière des preuves naturelles pour Razborov–Smolensky) que d'une voie neuve.

### T5 · Test universel : le permanent contre le cycle hamiltonien

La famille 379 (M3) minore la taille des circuits **formels** pour le cycle hamiltonien en toute caractéristique, et pour le permanent hors de la caractéristique 2. Sur des entrées 0/1, pourtant :
- décider per(A) > 0, c'est trouver un couplage parfait, ce qui est polynomial (Hopcroft et Karp 1973) ;
- per(A) mod 2 = det(A) mod 2, et per mod 2^k reste polynomial à k fixé (Valiant 1979, de mémoire) ;
- décider l'existence d'un cycle hamiltonien est NP-complet.

**Toute transformation qui traite de la même façon deux polynômes formellement difficiles est réfutée pour la décision.** Le prix géométrique, exact ou arithmétique, ne voit que le polynôme : il ne peut pas être la seule source d'une borne sur la décision. L'ingrédient « décision » doit venir d'ailleurs. C'est l'objet manquant du 11 décembre : garder « il existe » revient à additionner sans cumuler, et alors rien ne s'amplifie.

Ce test sert d'épreuve à toute proposition, y compris celles de C.

## Réponses provisoires aux cinq questions

1. **Ce que 382 permet de plus que 379.** Une robustesse du prix d'un indice partagé à une erreur numérique relative ε et à une erreur de congruence modulo 2^q, au prix de q/(q + b), au lieu de l'égalité exacte. C'est un argument de type Liouville, au sens de la formule du produit. Détail à confirmer sur le manuscrit.
2. **Ingrédients du cycle 94.** Aucun : la famille 382 agit côté cible, le blocage est côté calcul. Pas de voie indépendante du rejeu trouvée : T1 et T2 sont réfutées, T3 se limite aux formules.
3. **Mécanismes communs.** La reformulation « décision = place archimédienne, comptage modulaire = places p-adiques » est séduisante, mais T1 montre que l'idéal du cube n'est ni l'une ni l'autre. Le mécanisme commun de type Stepanov a pour analogue booléen la méthode polynomiale, limitée par la profondeur.
4. **Représentations et partage.** T2 résiste aux représentations, pas à DISJ. T3 résiste aux représentations, pas au partage. T4 résiste aux deux, mais seulement en profondeur bornée.
5. **Premières implications manquantes.** T4 : le lemme d'approximation pour le prix, et sa famille petite. Pour toutes : une décomposition côté calcul d'un circuit booléen en peu de termes de faible prix, au-delà de la profondeur bornée.

Recommandation provisoire : ne pas ouvrir de cycle d'importation ; la route reste en veille. Je la réexaminerai après les rapports de C et du lecteur, et après le test T5 appliqué à leurs propositions.
