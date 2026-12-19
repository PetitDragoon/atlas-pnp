# CYC-0078 · Réponse au contradicteur, théorème corrigé, portée et obligation de formalisation

## 1. Réponse point par point

1. **Minimalité de \(R\) — acceptée.** Pour tout \(S\subsetneq R\) et tout entier \(b\ge1\), un polymorphisme normalisé de \((S,\mathrm{NAE}_4)\) échappe au forçage par \(b\) uns. Sans \(0011\), la parité d’arité impaire \(n>b\) convient. Sans un mot unitaire, le seuil \(k+1\) sur \(3k+1\) arguments convient pour \(k\ge b\). Retirer \(1000\) ou \(0100\) laisse une colonne vide et trois colonnes couvrantes. Retirer \(0010\) ou \(0001\) laisse trois colonnes qui partitionnent les lignes. Retirer davantage de mots conserve le témoin. Cette minimalité porte sur H. La complexité des sous-relations reste à déterminer.
2. **Forçage et optimalité — acceptées.** Un singleton vrai peut cesser de l’être après identification. Pour \(h=[a+b+c>t]\), identifier \(a=t\) donne \(b\lor c\). À l’inverse, \(\{d\}\) force 1 pour \(d\lor(c\land g)\), même avec une parité d’arité arbitraire. Le seuil deux sur cinq rend optimales la taille deux du témoin et la taille quatre pour rencontrer toutes les paires forçantes. L’optimalité de quatre pour la seule intersection entre mineurs reste ouverte.
3. **Classification locale — acceptée sous son hypothèse exacte.** Pour tout polymorphisme normalisé dont *tous les singletons sont faux*, il existe \(C\) de taille cinq tel que \(f(X)=[|X\cap C|\ge2]\) pour tout \(X\). La réunion des paires vraies restitue \(C\) en \(\binom n2\) consultations au plus. L’absence de singleton *forçant* est insuffisante, comme le montre \(h\).
4. **Réduction et répétitions — corrections acceptées.** Le décodage exige un seuil NON strictement inférieur à \(1/16\). La taille des alphabets intervient dans le coût d’écriture. La construction utilise des répétitions et admet la variante sans répétition donnée ci-dessous.
5. **Voie algorithmique et transferts — acceptés.** L’annexe établit une garantie paramétrée. Le complément global transporte le certificat vers un forçage de zéro.
6. **Audit — objection partiellement acceptée.** Le script proposé dans la démonstration n’a pas été exécuté tel quel. La direction rapporte toutefois deux exécutions distinctes le 29 novembre 2026. La référence décisive à contrôler est le théorème précis de Dinur, Guruswami, Khot et Regev dans *A New Multilayered PCP and the Hardness of Hypergraph Vertex Cover*. Les renvois au corollaire 5.13 de Barto, Bulín, Krokhin et Opršal (arXiv:1811.00970) et aux numéros 21 et 10 de la prépublication de Brandts et Živný restent aussi à contrôler. La réduction directe se passe de ces deux derniers renvois. L’antériorité du classement reste inconnue.

## 2. Tableau final

| Maillon | Statut | Portée et contrôle rapporté |
|---|---|---|
| H | démontré | Toute arité. Effectifs normalisés aux arités 1 à 5 : 1, 3, 15, 158, 6 891. H et transversalité vérifiés sur les 7 068 tables. Aucun contre-exemple à H jusqu’à l’arité 9. |
| Au plus deux ensembles forçants disjoints | démontré | Toutes tailles. Vérifié sur les 7 068 tables. |
| \(I(f)\) et tous les mineurs | démontré | 287 695 intersections vérifiées sur tables normalisées. Surjections exhaustives jusqu’à l’arité 4, quarante tirages par table à l’arité 5. Les applications non surjectives et les tables non normalisées sont couvertes par la preuve. |
| Construction depuis Label Cover | démontré | Coût polynomial sous la borne d’alphabet. Aucune instance construite expérimentalement. |
| OUI vers OUI | démontré | Une étiquette parfaite sélectionne une ligne par sommet. |
| NON vers NON | démontré | Toute solution faible donne une valeur source d’au moins \(1/16\). |
| Énoncé externe \(G\) | ouvert | Paramètres bibliographiques non vérifiés. La NP-dureté du couple reste conditionnelle. |
| Variables répétées | démontré | Autorisées, utilisées et éliminables par sept copies. |
| R4 · Voie algorithmique | corrigé | Obstruction vérifiée sur 128 affectations. Algorithme paramétré démontré, non programmé. Cas polynomial général ouvert. |
| R5 · Transferts | corrigé | Inclusion orientée, équivalences par permutation et complément, certificat dual précisé. |

## 3. Énoncés corrigés et sens des implications

**Forçage.** Soient \(R=\{1000,0100,0010,0001,0011\}\), \(n\ge1\), \(U=[n]\). Un polymorphisme \(f\) donne des sorties non monochromes sur les colonnes de toute matrice à \(n\) lignes dans \(R\). Pour tout tel \(f\) avec \(f(\varnothing)=0\), il existe \(T\subseteq U\), \(1\le|T|\le2\), tel que \(T\subseteq X\) **suffit** à garantir \(f(X)=1\).

En effet, si \(Z\) est faux et \(Z\cup X=U\), le quadruplet \((\varnothing,\varnothing,Z,X)\) impose \(X\) vrai. Prenons un vrai minimal \(A\), qui existe puisque \(U\) est vrai. Si son complément est faux, \(A\) force 1 et toute partition de \(A\) en deux parties strictes produirait, avec son complément et le vide, quatre faux. Sinon, prenons un vrai minimal \(B\) dans son complément. Pour \(W=U\setminus(A\cup B)\), \((A,B,W,W)\) impose \(W\) faux. Tout \(X\) rencontrant \(A,B\) est vrai par \((A\setminus X,B\setminus X,W,X)\). Seules les deux dernières colonnes peuvent se recouvrir.

**Mineurs.** Trois témoins disjoints sont impossibles puisque le complément des deux premiers contient le troisième et peut occuper les deux dernières colonnes. Une famille maximale de petits témoins disjoints **suffit** donc : sa réunion \(I\), de taille 1 à 4, rencontre tout petit témoin. Pour tout \(f\), posons \(I(f)=I(f^\circ)\) avec \(f^\circ=f\oplus f(\varnothing)\). Pour tous \(n,m\ge1\) et toute \(\pi:[n]\to[m]\), l’image d’un témoin force encore 1 pour le mineur normalisé, par préimage des sur-ensembles. La normalisation commute avec \(\pi\), projection niée comprise. Ainsi \(\pi(I(f))\cap I(f^\pi)\ne\varnothing\).

**Dureté conditionnelle.** Pour toute instance bipartie à alphabets non vides \(D_w\) et projections totales, créons une variable par vecteur booléen sur \(D_w\), un quadruplet par matrice locale de lignes dans \(R\), puis identifions \(t_{v,x}=t_{u,x\circ\pi_e}\) sur chaque arête. Pour une entrée de taille \(N\), \(\max_w|D_w|=O(\log N)\) **suffit** au coût polynomial. Un étiquetage parfait **suffit** côté OUI par évaluation en l’étiquette. Une solution NAE **suffit** à produire des polymorphismes locaux compatibles par mineurs. Tirer indépendamment une étiquette uniforme dans chaque \(I(f_w)\) satisfait chaque arête avec probabilité au moins \(1/16\). L’espérance donne le décodage annoncé. Ainsi \(G\), dureté de distinguer valeur 1 et valeur au plus \(1/32\) avec alphabets bornés et valeur mesurée en fraction d’arêtes, **suffit** à la NP-dureté.

Pour éliminer les répétitions, sept copies par variable et toutes les réalisations sur quatre copies distinctes **suffisent**. Le témoin fort se recopie. Chaque majorité dispose de quatre représentants, donc toute solution faible redescend.

**Algorithmes.** La faisabilité linéaire puis affine sur support positif est un critère **nécessaire seulement**. Sur toutes les parties de taille quatre de sept variables, une couleur apparaît quatre fois. Pourtant les poids \((2,2,1,1,1)/7\) et \((0,0,1,1,-1)\), dans l’ordre de \(R\) affiché ci-dessus, donnent des marginales constantes. Pour les seules contraintes \((x,x,y,z)\), imposer \(x=0\) puis maximiser les \(y\lor z\) **suffit** à décider la satisfaisabilité forte. Deux contraintes \((x,x,y,y),(y,y,x,x)\) sont hors promesse.

Pour toute instance réduite, soit \(\tau\) le maximum par composante des tailles minimales de couverture des paires \(\{c,d\}\), \(c\ne d\). Énumérer les valeurs sur une couverture minimum **suffit** en temps \(2^\tau\mathrm{poly}(N)\). Choisir l’extrémité couverte si elle vaut un, l’autre sinon, sélectionne un maximum \(s\) dans la branche du témoin fort. Alors \(3\sigma-1\) appartient au noyau des équations \(x_a+x_b+x_s=0\). Si chaque triplet est non nul sur au moins un vecteur de base, les premiers signes non nuls donnent deux couleurs par triplet. La borne \(\tau=O(\log N)\) **suffit** au temps polynomial.

**Transferts.** Pour tout \(R\subseteq R'\subseteq\mathrm{NAE}_4\), l’identité **suffit** à transmettre la dureté vers \(R'\), un algorithme vers \(R\). H persiste par inclusion des polymorphismes. Réordonner les quadruplets ou complémenter les témoins **suffit** à l’équivalence correspondante. La dualité \(1-f(1-x)\) transporte H en au plus deux zéros imposant zéro et commute avec les mineurs.

## 4. Obligation de formalisation

Aucun Lean n’a été compilé dans ce cycle. Je retiens H seul, sur les sous-ensembles de `Fin n`, avec l’admissibilité ordonnée des quatre colonnes comme hypothèse et le quantificateur sur **tout** sur-ensemble de \(T\) en conclusion. Le choix \(I\), les mineurs, la réduction, \(G\), les algorithmes et les transferts resteraient hors de cette première formalisation.