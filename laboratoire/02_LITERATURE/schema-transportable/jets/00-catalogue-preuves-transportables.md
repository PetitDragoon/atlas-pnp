# Catalogue · Quand une nouvelle preuve d’un cas connu se transporte là où l’ancienne restait bloquée

Statut — Catalogue de méthode du 1er décembre 2026, hors index, pour les agents qui travaillent sur les fiches de blocage. Chaque cas porte son statut de source. Ordre : par date de la nouvelle preuve, sans aucun classement de proximité avec P contre NP.

## Questions et réponses

**Pourquoi chercher une nouvelle preuve d’un résultat déjà démontré ?** Parce que l’ancienne preuve s’appuie souvent sur une structure propre au cas facile (Frobenius, cohomologie, droites qui ont exactement q points). Une seconde preuve qui n’utilise que des ingrédients partagés avec le cas difficile (un comptage, un signe, un degré, une quantité monotone) peut alors être transportée. L’histoire en offre une douzaine d’exemples documentés, de Tate à Kedlaya et de Furstenberg à Ben-Sasson et Wigderson.

**Qu’est-ce qui se transporte, et qu’est-ce qui ne se transporte pas ?** Se transportent bien : le comptage de paramètres contre le degré, la positivité ou le signe d’une forme quadratique, une quantité qui ne fait que croître ou décroître, la dualité de Fourier et la formule de Poisson, un codage qui compte les mauvais cas. Se transportent mal : l’élévation à la puissance p, les théories cohomologiques, la structure linéaire de 𝔽_pⁿ, la monotonie d’un circuit, un module premier, et tout ce qu’un oracle ne voit pas.

**Comment tester d’avance qu’une preuve ne se transportera pas ?** En construisant un modèle qui partage tous les ingrédients de la preuve mais où la conclusion est fausse. Behrend pour le *cap set*, l’équation de Navier–Stokes moyennée de Tao, les oracles de Baker, Gill et Solovay et la limite de Razborov sur la méthode d’approximation jouent ce rôle.

## Le schéma

D’après la [fiche de résolution de Riemann](fiches/2026-12-01-resolution-riemann-par-releves-theta-iteres.md) : (1) revenir à une route délaissée ; (2) reprouver le cas facile par une preuve transportable ; (3) attaquer le point de blocage nommé de cette route. L’étape 2 est au centre de ce catalogue. Statuts : `[lu]` texte consulté, `[résumé seulement]` résumé ou présentation secondaire consultée ce jour, `[de mémoire]` non vérifié.

## Les cas

### 1. Selberg et Erdős (1949), puis les preuves « prétentieuses » (2017)

- **Cas facile** : le théorème des nombres premiers (Hadamard, de la Vallée Poussin, 1896).
- **Ancienne preuve** : analyse complexe et absence de zéros de ζ sur la droite Re s = 1. Elle dépend des zéros, donc d’informations qu’on ne possède pas pour d’autres sommes.
- **Nouvelle preuve** : l’identité de Selberg, élémentaire `[de mémoire]`. Plus tard, Granville, Harper et Soundararajan donnent une nouvelle preuve du théorème de Halász sur les moyennes de fonctions multiplicatives. Ils en tirent des preuves plus simples des théorèmes de Hoheisel et de Linnik.
- **Ce qui la rend transportable** : un raisonnement sur les fonctions multiplicatives et leurs convolutions, sans aucun zéro de fonction L.
- **Source** : Granville, Harper et Soundararajan, arXiv 1706.03749, *Compositio* 155 (2019) `[résumé seulement]` ; Selberg et Erdős `[de mémoire]`.

### 2. Tate (1950) : la thèse

- **Cas facile** : les équations fonctionnelles des fonctions L de Hecke, connues depuis Hecke.
- **Ancienne preuve** : des séries thêta construites corps par corps.
- **Nouvelle preuve** : l’analyse harmonique sur les adèles, avec une formule de Poisson et des intégrales zêta locales.
- **Où transportée** : à GL(n) par Godement et Jacquet (1972), puis dans le programme de Langlands. Ingrédients transportés : Fourier, local-global.
- **Source** : `[de mémoire]` ; à vérifier dans Cassels et Fröhlich (1967).

### 3. Stepanov (1969), Schmidt, Bombieri (1973) contre Weil

- **Cas facile** : l’hypothèse de Riemann pour les courbes sur un corps fini (Weil, 1940–1948).
- **Ancienne preuve** : l’intersection sur C × C ou la jacobienne. Elle ne se traduit pas à Spec ℤ, car Spec ℤ × Spec ℤ = Spec ℤ (van Frankenhuijsen, p. 3, cité par le carnet).
- **Nouvelle preuve** : une fonction auxiliaire construite en comptant les dimensions (Riemann–Roch). Des coefficients puissances p^μ-ièmes forcent des zéros multiples, et le nombre de zéros est borné par le degré.
- **Où transportée** : aux sommes exponentielles, avec Heath-Brown et Konyagin (2000), qui emploient une variante de la méthode pour la somme de Heilbronn et des sommes de Gauss. Puis à la méthode polynomiale. Enfin, d’après l’annonce de 2026, aux entiers : la multiplicité y serait remplacée par une chaîne de relèvements thêta.
- **Ce qui ne passe pas** : les puissances p-ièmes, qui donnent la multiplicité gratuitement.
- **Sources** : fiche de Riemann du carnet `[lu]` ; Heath-Brown et Konyagin, *Quart. J. Math.* 51 (2000) 221–235 `[résumé seulement]` ; Bombieri, Bourbaki exposé 430 `[résumé seulement]`.

### 4. Furstenberg (1977) contre Szemerédi (1975)

- **Cas facile** : le théorème de Szemerédi, déjà prouvé de façon combinatoire.
- **Ancienne preuve** : combinatoire et très technique. Elle n’a pas été étendue aux dimensions supérieures à l’époque.
- **Nouvelle preuve** : un principe de correspondance qui ramène l’énoncé à de la récurrence multiple pour des systèmes qui préservent une mesure.
- **Où transportée** : au Szemerédi multidimensionnel (Furstenberg et Katznelson, 1978), présenté en 1982 comme la seule preuve connue de ce cas. Puis au Szemerédi polynomial (Bergelson et Leibman, 1996) et au Hales–Jewett dense. Ingrédients transportés : compacité, structure contre aléa.
- **Retour** : la régularité des hypergraphes et le projet Polymath ont plus tard donné des preuves combinatoires et quantitatives `[de mémoire]`.
- **Source** : Furstenberg, Katznelson et Ornstein, *Bull. AMS* 7 (1982) `[résumé seulement]`.

### 5. Razborov (1985) : la méthode d’approximation, puis l’interpolation (1997)

- **Cas facile** : les bornes exponentielles pour les circuits monotones qui calculent la clique.
- **Transport** : Pudlák étend cette borne aux circuits réels monotones. Comme les réfutations en plans sécants s’interpolent par de tels circuits, il obtient la première borne exponentielle pour les plans sécants. Pendant une vingtaine d’années, ce fut la seule méthode connue pour ce système.
- **Non-transport démontré** : Razborov (1989) montre que la méthode d’approximation ne peut pas dépasser une borne quadratique, environ n·n₀, contre les circuits généraux.
- **Sources** : Pudlák, *JSL* 62 (1997) 981–998 `[résumé seulement]` ; Razborov, STOC 1989, 167–176, par Pich (arXiv 2212.09285) `[résumé seulement]`.

### 6. Razborov et Smolensky (1987)

- **Cas facile** : les bornes contre AC⁰.
- **Nouvelle preuve** : l’approximation par des polynômes de bas degré sur 𝔽_p.
- **Où transportée** : aux portes modulo un nombre premier.
- **Arrêt** : les modules composés, comme 6. Williams contourne cet arrêt par une autre route, un algorithme SAT plus rapide.
- **Sources** : méthode polynomiale et fiche Williams du carnet `[lu]` ; le détail est `[de mémoire]` dans le carnet lui-même.

### 7. Håstad (1986), puis Razborov (1993) et Beame (1994)

- **Cas facile** : le lemme de commutation et la borne exponentielle pour la parité en profondeur constante.
- **Ancienne preuve** : des probabilités conditionnelles.
- **Nouvelle preuve** : un comptage par codage. Chaque mauvaise restriction s’encode de façon injective par une restriction plus fixée et quelques bits.
- **Où transportée** : aux variantes de restrictions qu’emploie la complexité des preuves, notamment pour le principe des tiroirs en Frege de profondeur bornée `[de mémoire]`. Razborov la voulait formalisable en arithmétique bornée `[de mémoire]`.
- **Source** : présentation encyclopédique du lemme de commutation ; primer de Beame, 1994 `[résumé seulement]`.

### 8. Laumon (1987), puis Kedlaya (2002–2006)

- **Cas facile** : le théorème « Weil II » de Deligne en cohomologie ℓ-adique.
- **Ancienne preuve** : les pinceaux de Lefschetz et la monodromie.
- **Nouvelle preuve** : Laumon passe par une transformation de Fourier ℓ-adique géométrique.
- **Où transportée** : Kedlaya transcrit la preuve de Laumon en cohomologie rigide, p-adique. Combinée à des résultats sur les équations différentielles p-adiques, elle donne une preuve purement p-adique des conjectures de Weil. Ingrédient transporté : la transformation de Fourier.
- **Source** : Kedlaya, arXiv math/0210149, *Compositio* 142 (2006) 1426–1450 `[résumé seulement]`.

### 9. Gowers (1998, 2001) contre Roth et Szemerédi

- **Cas facile** : Roth (k = 3), prouvé par Fourier avec un incrément de densité.
- **Ancienne preuve et son arrêt** : les coefficients de Fourier ne contrôlent pas les progressions de longueur 4, à cause des phases quadratiques.
- **Nouvelle preuve** : les normes de Gowers U^k, avec un théorème inverse partiel. Elle reprend le squelette de Roth en remplaçant l’outil, et donne des bornes explicites pour tout k.
- **Où transportée** : aux nombres premiers (Green et Tao, via un Szemerédi relatif) et à l’analyse de Fourier d’ordre supérieur.
- **Source** : Gowers, *GAFA* 8 (1998) 529–551 et *GAFA* 11 (2001) 465–588 `[résumé seulement]`.

### 10. Ben-Sasson et Wigderson (1999, 2001)

- **Cas facile** : les bornes exponentielles connues pour la résolution (Haken pour les tiroirs, Urquhart pour Tseitin).
- **Nouvelle preuve** : une réfutation courte est étroite, d’où une borne de taille dès que la largeur est grande. Cela donne des preuves simples et unifiées des bornes connues.
- **Où transportée** : à de nombreuses familles de formules, à l’écart entre résolution générale et arborescente, et à une recherche de preuve par programmation dynamique. Ingrédient transporté : une mesure (la largeur) qu’une restriction fait décroître.
- **Source** : *JACM* 48 (2001) 149–169 `[résumé seulement]`.

### 11. Perelman (2002–2003) reprend Hamilton : étape 3, pas étape 2

- **Route** : le flot de Ricci de Hamilton, qui traitait la courbure de Ricci positive.
- **Blocage nommé** : les singularités et le contrôle de la chirurgie.
- **Levée** : de nouvelles quantités monotones, l’entropie W et le volume réduit, qui empêchent l’effondrement.
- **Source** : `[de mémoire]` ; Morgan et Tian, arXiv math/0607607, non lu.

### 12. Dvir (2008), puis Guth et Katz

- **Statut du cas** : Kakeya sur 𝔽_qⁿ était ouvert (Wolff) ; ce n’est pas une nouvelle preuve d’un cas connu.
- **Ce qui ne passe pas au réel** : le fait qu’une droite ait exactement q points.
- **Transport** : le comptage de monômes contre degré passe au réel par la partition polynomiale, d’abord pour les *joints* puis pour les distances distinctes d’Erdős.
- **Sources** : fiche Kakeya du carnet `[lu]` ; Guth et Katz `[de mémoire]`.

### 13. Buhrman, Fortnow et Thierauf (1998) contre les bornes qui relativisent

- **Cas facile** : les bornes de Kannan, qui relativisent `[de mémoire]`.
- **Réécriture** : diagonalisation plus arithmétisation donne MA_EXP ⊄ P/poly, un énoncé faux relativement à un oracle. La preuve évite la relativisation mais algébrise.
- **Source** : fiche MA_EXP du carnet `[lu]`.

## Contre-modèles : les tests de non-transport

- **Behrend** : dans les entiers, il existe des ensembles sans progression de taille N^{1−o(1)}. Le rang du *cap set* ne peut donc pas passer aux entiers (fiche *cap set* du carnet).
- **Tao (2014), équation de Navier–Stokes moyennée** : elle garde l’identité d’énergie et les estimations harmoniques, et pourtant elle explose. Une preuve de régularité « has to use finer structure on the nonlinear portion » (arXiv 1402.0290, résumé) `[résumé seulement]`.
- **Barrières de complexité** : les oracles (Baker, Gill, Solovay), les preuves naturelles (Razborov, Rudich), l’algébrisation (Aaronson, Wigderson), la limite de 1989 sur l’approximation. Toutes ont la même forme : un modèle qui partage les ingrédients de la preuve et où la conclusion est fausse.

## Critères de transportabilité

`[Inférence]` Les critères ci-dessous sont tirés des cas ci-dessus. Aucune source ne les énonce sous cette forme.

1. **Ingrédients qui passent.**
   - Le comptage de dimensions contre le degré : cas 3 et 12, méthode polynomiale.
   - Un signe ou une positivité : Guinand–Weil dans le cas de Riemann.
   - Une quantité monotone : incrément de densité (cas 4 et 9), largeur (cas 10), entropie (cas 11).
   - La dualité de Fourier et la formule de Poisson : cas 2, 8 et 9.
   - Un codage injectif qui compte les mauvais cas : cas 7.
   - La compacité et la correspondance : cas 4.
   - Une convolution multiplicative sans zéros : cas 1.
2. **Ingrédients qui ne passent pas.**
   - Le Frobenius et les puissances p-ièmes.
   - Une cohomologie propre au cas facile.
   - Un produit de dimension deux, comme C × C.
   - La structure linéaire de 𝔽_pⁿ.
   - Un nombre exact de points sur une droite.
   - La monotonie d’un circuit.
   - Un module premier.
   - Tout ce qui relativise ou algébrise.
3. **Le transport remplace un outil, pas le squelette.** Le squelette de Roth survit chez Gowers, celui de Stepanov chez Alpöge, celui de Razborov chez Pudlák. Seul l’outil qui fournissait le gain change.
4. **Isoler l’ingrédient gratuit.** La bonne question est : quel ingrédient le cas facile donnait-il gratuitement ? Par exemple, la multiplicité par Frobenius, ou les q points d’une droite. L’étape 3 consiste à le fabriquer autrement, souvent dans une autre sphère : relèvements thêta, partition polynomiale, chirurgie.
5. **Chercher un contre-modèle d’abord.** Avant d’investir dans un transport, chercher un objet qui partage les ingrédients retenus et où la conclusion est fausse. S’il existe, l’ingrédient manquant est nommé.
6. **Mesurer la perte.** Les transports perdent souvent un exposant : 2/3 a priori dans l’annonce de Riemann, une borne quadratique contre des circuits généraux. Une mesure de cette perte indique où agir.

## Ce qui reste à vérifier

- Lire les sources primaires des cas 1, 2, 4, 7, 8 et 10. Seuls des résumés ont été consultés.
- Vérifier la motivation de Razborov pour sa preuve du lemme de commutation et la chronologie exacte de Kannan.
- Consulter la famille 074 du carnet sur le Kakeya réel.

## Ce que le carnet savait déjà

- `memoire.py mots "nouvelle preuve transportable"` : trois familles de géométrie, sans rapport. `memoire.py sens "Quelle nouvelle preuve d’un cas déjà connu a pu se transporter là où l’ancienne échouait ?"` : aucune correspondance.
- `mots "Stepanov Weil"` : la fiche de Riemann et la bibliothèque transversale, lues. `mots "Szemerédi Gowers"` et `"Perelman Hamilton"` : la bibliothèque seule, qui liste ces cas sans fiche. `mots "Håstad commutation"` et `"preuve élémentaire nombres premiers"` : rien de pertinent. `mots "approximation Razborov"` et `"relativisation circuits"` : la méthode polynomiale, les fiches Williams et MA_EXP, lues en partie.
- `mots_sens.py`, sur trois questions (reprouver un cas facile, route abandonnée, preuve combinatoire contre preuve analytique) : la fiche Williams, la méthode polynomiale et la note de concept « Transporter un résultat entre deux problèmes », qui n’est qu’une liste.
- Lues : `memoire/familles-methodes.md`, la bibliothèque transversale, la méthode polynomiale, et les fiches de résolution Riemann (en entier), Kakeya, *cap set*, sensibilité, Williams, MA_EXP, IP = PSPACE, Navier–Stokes et ETH (sections clés).
- Bilan : le carnet connaissait Stepanov et Razborov–Smolensky de mémoire, et les limites de transport de Dvir et du *cap set* (Behrend). Il n’avait aucune fiche sur l’étape 2 comme méthode, ni sur Furstenberg, Gowers, Tate, Laumon–Kedlaya, Ben-Sasson–Wigderson, Pudlák ou l’équation moyennée de Tao.
