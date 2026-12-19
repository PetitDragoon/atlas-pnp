# CYC-0034 · Réponse du rédacteur à la contradiction

28 novembre 2026. La démonstration soumise reste conservée dans sa version examinée. Les formulations suivantes précisent les sections 3, 6 et 7.

## Périmètre des deux soldes et du seuil

Au §7, remplacer la phrase contenant « est distincte de » par les identités

    δ(D)=δ(U)+δ(R),       δ(S_M)=δ(D)+δ(K_p).

Elles distinguent les populations à sommer. On a δ(S_M)=δ(D) exactement lorsque δ(K_p)=0, ce qui arrive notamment à n=M=4, où K₂ est vide. Les neuf degrés donnent alors 1 312/13 624 pour D et pour la couche entière, tandis que les seules sources sans contrôle donnent 1 296/13 624.

Les identités additives et le certificat sur R valent dès 2≤p≤n−2. La fenêtre asymétrique pour la **couche entière** emploie, sous l'hypothèse **p≥4**, le résultat antérieur p!|K_p|≤|S_M| et l'encadrement 0≤δ(K_p)≤1/p!. Avec t=1/(24√k), η=t/2 et la définition donnée de Z, la condition suffisante est alors −η+r≤Z≤η−r−1/p!. Pour **D seul**, la fenêtre suffisante est −η+r≤Z≤η−r, pour chaque p admissible. Si l'on souhaite une condition pour la couche entière aux paramètres p=2,3, la borne bilatérale |δ(K_p)|≤1/p! donne |Z|+η+r+1/p!≤t comme condition suffisante, éventuellement vide. Les deux fenêtres numériques publiées pour Z utilisent bien p=20.

## Hypothèse de l'estimation signée

Au §3, le constat intermédiaire se lit « lorsque I∩P≠∅, on a w(F)≥1−ε ». Un indice partagé avec P permet de faire disparaître A de la parité de face. Si I∩P=∅, la preuve n'utilise que w(F)≥−1, puis majore la masse pondérée de cette exception par min(μ,q₀u), et, au degré j, par (j/8)min(|U_j|/V,q₀u). La forme définitive de l'intervalle reste la même.

## Nombre de contrôles certifié par la greffe

La construction du §6 fournit un bloc ayant **au moins b** contrôles et un bloc indépendant uv non constant. La source greffée a zéro contrôle direct, donc appartient à D pour chaque p admissible. Son appartenance à U_p est garantie pour 2≤p≤b. Pour ces p, choisir p des b contrôles et intégrer leurs b−p facteurs restants dans h donne l'écriture requise. Si p>b, la construction ne certifie pas son appartenance à U_p. Aux repères, b=p=20. Pour l'assertion asymptotique, b=p=⌊n/5⌋, avec (c,β) fixés et n suffisamment grand.

## Vérifications et limite du résultat

Le cas de collision entre deux supports P du contradicteur confirme l'intérêt de communiquer P au décodeur, ce que paie le facteur binom(n,p). La preuve à P fixé et la récupération de la couche exacte n'exigent aucune modification. L'exemple de changement de signe de ρ_O sous une translation extérieure confirme l'usage de sa valeur absolue dans W. La parité de l'étiquette change simultanément, de sorte que le score signé est transporté avec la classe. Le test des 128 places montre que les neuf degrés doivent partager les mêmes capacités de parité. La seconde énumération reproduit les neuf strates et les 142 classes retenues sur 256.

Le majorant η|W|/V est démontré pour la contribution agrégée de W. Les rayons publiés pour δ(R) et Z sont des conditions suffisantes arrondies vers l'intérieur. Aucun encadrement mesuré de Z ne permet de conclure au seuil entier aux repères 49, 52 ou asymptotiquement. La greffe assure la survie des incidences certifiées à l'intérieur de leur classe. Les compensations entre classes demeurent possibles.
