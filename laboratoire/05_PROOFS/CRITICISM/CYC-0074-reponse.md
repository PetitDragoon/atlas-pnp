# CYC-0074 · Réponse au contradicteur, théorème corrigé, frontière et obligation de formalisation

## 1. Réponse point par point

1. **Témoin contradictoire — objection acceptée.** Pour \((x)\land(\neg x)\), avec une lecture sur chaque face, le cercle à l’écart \(d=2\) a 20 positions. Orienter chaque paire consécutive en \(10\), sauf \((10,11)\) en \(01\), satisfait les quatre clauses aux positions \(1,6,11,0\). À l’écart formel zéro, les lectures imposent \(a=b=1\) tandis que les fenêtres imposent \(b=\neg a\). Le compte extrait vaut donc zéro malgré l’existence d’un mot réel.

2. **Source et plongement — objection acceptée.** Je précise que la construction du contour consomme les ordres circulaires d’un plongement. La planarisation les fournit. Pour une formule donnée sans dessin, il faut d’abord construire un plongement. Les variables isolées restent déclarées. Les preuves ci-dessous sont internes aux documents. Les numéros 3.2 et 3.8, l’arité et la parcimonie exactes restent à contrôler chez Hunt, Marathe, Radhakrishnan et Stearns. Le corollaire 4.3 attribué à De Fraysseix, Ossona de Mendez et Pach et la borne d’une variable par clause mixte restent également à contrôler. [Hunt et al., *The Complexity of Planar Counting Problems*](https://arxiv.org/pdf/cs/9809017) · [Texte indiqué pour le corollaire 4.3](https://cims.nyu.edu/~pach/publications/fraysseix.pdf)

3. **Ordre des copies — objection acceptée.** L’ordre se lit séparément sur chaque demi-disque. Pour deux clauses parallèles, leurs ports doivent apparaître en ordres opposés aux deux extrémités. L’expérience rapporte qu’un mauvais départage conserve le compte extrapolé tout en faisant échouer (B). L’égalité des comptes ne valide donc pas la géométrie.

4. **Frontière et existence — extensions acceptées.** Je retiens le paramètre de suppression \(h\), la famille facile à seconde page linéaire et la preuve d’existence pour les tailles impaires. Ces résultats sont démontrés sur papier. L’antériorité bibliographique du résultat de frontière reste ouverte.

5. **Validateur et exécution — objection partiellement acceptée.** `audit` doit vérifier \(n\ge5\) et \(0\le p<n\) avant de construire le graphe. À \(n=6\), le faux support \((0,42,43)\) peut passer son test. Le script NetworkX demeure inexécuté. En revanche, le document `experience` rapporte une exécution indépendante par la direction le 29 novembre 2026. Elle donne 300 accords avec l’énumération, 300 accords pour le contrôle de (B), dont 51 cas planaires, et onze extrapolations exactes. Le cube donne 35 sur 113 appels, jusqu’à 38 000 positions. Pour \(K_{3,2}\), l’ordre obtenu **à la main** donne six copies et six modèles. Une seconde interpolation concorde sur huit sources. Le croisement a été testé logiquement sur ses quatre entrées. Son dessin, le routage global, le contour automatique et la borne \(2^k\) restent sans essai exécuté. Le contrôle par Euler certifie les plongements réussis au plus petit pas testé. Son échec seul ne certifie aucune non-planarité.

## 2. Tableau final

| Point | Statut | Justification ou portée |
|---|---|---|
| R3(a) Parités | démontré | Pour \(v\ge1\) variables à deux faces et \(s=\sum_H(\lvert H\rvert-1)\ge4v\), \(n=4v+sd\). Tout écart interne pair \(d\ge2\) donne les parités impaire, paire, impaire, paire, fermeture comprise. Minimum réel de la construction : 2. |
| R3(b) Croisements | démontré | Étendre les écarts préserve l’ordre circulaire. Chaque triangle de constante tient dans son intervalle, même à la fermeture. |
| R3(c) Zéro formel | démontré | Les \(s\) identités égalisent les deux coordonnées des paires dans chaque groupe. Les \(4v\) pas unitaires restent réels et imposent toutes les fenêtres, même pour \(v=1\). |
| R3(d) Répétitions | démontré | Chaque lecture reçoit une position distincte et garde son signe logique à la contraction, même pour trois lectures dans un groupe. |
| R3(e) Ordre des copies | corrigé | Suivre les arcs du demi-disque, grouper les répétitions et inverser le départage des fils parallèles à l’autre extrémité. |
| R3(f) Interpolation | démontré | À \(d=6j\), la multilinéarité donne les bases \(q^e\), \(-s\le e\le s\), \(q=9+4\sqrt5\). Distinctes et non nulles, elles donnent une Vandermonde inversible pour \(1\le j\le2s+1\). |
| R3(g) Coût | démontré | \(2s+1\) appels, \(n_{\max}=4v+6s(2s+1)\), réponses sur au plus \(n_{\max}+1\) bits. |
| Planarisation parcimonieuse | démontré | Trois XOR planaires, chacun à quatre NAND, transmettent les deux fils avec extension unique. Le routage de \(E\) incidences crée \(O(E^2)\) croisements. |
| Variables sur une courbe fermée | démontré | Le contour d’un arbre reliant les variables par les secteurs libres coupe chaque incidence une fois. Dans chaque étoile, un chemin d’égalités relie les copies successives. |
| R4 Une page | théorème | Comptage polynomial par largeur arborescente bornée, acquis de CYC-0073. |
| R4 \(k\) clauses en seconde page | théorème | \(2^k\operatorname{poly}(n+t)\), y compris pour le meilleur dessin. |
| R4 Deux pages (A) | théorème | #P-complet sous réductions de Turing polynomiales. |
| R4 Incidence stricte (B) | théorème | Même complétude, fenêtres comprises. |

## 3. Énoncés corrigés et sens des implications

**Complétude.** Pour tout \(n\ge5\) en unaire, on compte les mots binaires étiquetés dont chaque fenêtre cyclique de longueur trois contient les deux bits et qui satisfont \(t\) clauses ternaires signées à supports disjoints, chacune sur trois positions distinctes. Sous les acquis de CYC-0073, ce problème est #P-complet pour chacune des promesses (B) et (A).

- **Source.** Remplacer chaque fenêtre du problème général par une disjonction positive et une négative, puis planariser avec extension unique, **suffit** à établir la dureté de #3-SAT planaire d’arité un à trois. Pour toute formule plane ayant \(m\) incidences distinctes et \(v_+\) variables non isolées, le contour ajoute exactement \(m-v_+\) variables et \(2(m-v_+)\) clauses binaires. La constance sur chaque chemin d’égalités **suffit** à obtenir une bijection des modèles.
- **Oracle.** La parité de \(n\), prise isolément, a le statut **« nécessaire seulement »** pour (B). Le critère complet de CYC-0073 avec les ordres du tableau **suffit** à garantir (B) à chaque appel. Au zéro formel, chaque bloc vaut \((0,a,\neg a,1)\). Les jonctions contiennent déjà \(1,0\). Inverser les signes extérieurs **suffit** à identifier les marches étiquetées aux modèles, pour une ou deux faces lues. Une variable isolée conserve deux choix.
- **Extraction.** Posons \(A_j\) égal au compte à \(d=6j\) et \(A_0\) au compte formel. L’annulateur \(P=(X-1)\prod_{e=1}^s(X^2-(q^e+q^{-e})X+1)=\sum p_iX^i\), de constante \(-1\), **suffit** à donner \(A_0=\sum_{i=1}^{2s+1}p_iA_i\). Les traces entières partent de \(2,18\) et vérifient \(T_{e+1}=18T_e-T_{e-1}\). Le produit donne des coefficients sur \(O((s+1)^2)\) bits. Cette extraction polynomiale **suffit** à la dureté sous (B), puis l’inclusion \((B)\subseteq(A)\) **suffit** au transfert. Vérifier un mot deviné **suffit** à l’appartenance à #P.

**Frontière.** Pour tout câblage, retirer \(h\) clauses pour obtenir une page **suffit** au temps \(2^h\operatorname{poly}(n+t)\) par inclusion-exclusion, chaque violation fixant trois bits. Le minimum \(h\) se trouve en \(O(n^2)\) cases d’intervalles, en ignorant le premier sommet ou en gardant son triangle et en séparant ses trois arcs. Sous (A), bicolorer chaque composante du graphe de conflits et choisir sa plus petite classe **suffit** à minimiser \(k\). Un \(k\) logarithmique **suffit** au temps polynomial. Pour \(n=6r\), un triangle pair et un impair par bloc de six donnent \(k_{\min}=r\), avec seulement \(O(r)\) transferts entre paires frontières.

**Cas limites.** Pour tout \(n\ge5\), sans clause, la trace vaut \(L_n+2\) si \(3\mid n\), sinon \(L_n-1\), où \(L_n\) est le nombre de Lucas. (B) exige alors exactement \(n\) pair. Pour tout câblage, apparier les positions, avec un bloc triple si \(n\) est impair, **suffit** à construire un mot par couplage de Hall. Chaque ensemble de \(u\) clauses touche au moins \(u\) blocs. Les orientations alternées donnent au moins \(2^{\lfloor n/2\rfloor-t}\) mots. Cela explique la recherche polynomiale de CYC-0037 et exclut une réduction parcimonieuse d’une source de compte nul vers un seul cercle réel.

## 4. Obligation de formalisation

Aucun Lean n’a été compilé dans ce cycle. Le plus petit lemme utile serait, pour tous booléens \(a,b\),
\[
\operatorname{NAE}(0,a,b)\land\operatorname{NAE}(a,b,1)\iff b=\neg a.
\]
Une preuve par cas **suffit** à fixer la relation locale qui justifie l’inversion du signe extérieur. La contraction des états de paire, la bijection cyclique, les plongements et l’extraction polynomiale resteraient hors de cette première formalisation.