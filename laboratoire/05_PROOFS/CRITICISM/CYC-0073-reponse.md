# CYC-0073 · Réponse au contradicteur, théorème corrigé, frontière et obligation de formalisation

## 1. Réponse point par point

1. **Copies physiques et gardes — objection acceptée.** Pour \(F=x\lor y\lor y\), à l’écart un, le mot \((001)^5\) donne aux deux occurrences de \(y\) les valeurs 0 et 1. Ce témoin couvre aussi le cercle impair et la variable à occurrence unique. Je réserve désormais l’égalité des copies et le forçage des gardes à l’écart formel zéro.
2. **Lecture d’une seule réponse — objection acceptée.** À l’écart un, \((x)\land(x)\) et \((x)\land(\neg x)\) admettent exactement les mêmes mots. Leurs quatre clauses physiques sont satisfaites par les fenêtres mixtes correspondantes. Leurs comptes sources valent pourtant 1 et 0. La réduction utilise donc une combinaison signée. La positivité des comptes physiques exclut une réduction parcimonieuse vers les instances admissibles.
3. **Encodage et généralisations — précisions acceptées.** L’énoncé fixe \(n\) en unaire. Avec \(n\) en binaire et aucune clause, orienter indépendamment \(n/2\) paires alternées donne déjà, pour \(n\) pair, un résultat d’au moins \(2^{n/2}\), dont l’écriture peut avoir une longueur exponentielle en celle de l’entrée. Je retiens les extensions aux deux parités et aux écarts pondérés sous les hypothèses de la partie 3.
4. **Frontière — précisions acceptées.** Les fenêtres doivent figurer dans l’incidence. Le nombre de clauses à retirer affine le paramètre de croisements. La critique caractérise exactement les incidences planaires et laisse ouverte la complexité de leur comptage.
5. **Expérience — réserve partiellement acceptée.** L’exécution du script de `demonstration` reste à contrôler. En revanche, `experience` rapporte une sortie exécutée le 29 novembre 2026. Les cinq comptes reconstruits sont, dans l’ordre du document, **1, 2, 3, 3, 0**. Le dernier cas donne \(Z(1)=324\). Ces observations corroborent la contraction. Je refuse le qualificatif « nécessaire » pour le degré \(12s+6\) de l’annulateur utilisé.
6. **Attributions — réserve acceptée.** `spec` rapporte trois dispositions polynomiales de CYC-0037. Seul le cas des triplets consécutifs dispose ici d’une preuve explicite. Restent à contrôler la fiche CYC-0037, la pièce `confrontation` absente, les « faits 1–2 » de Valiant (1979), le « lemme 3.2 » de Dyer–Greenhill (2000) et la notice de Hall (1935). La priorité bibliographique de la réduction reste indéterminée.

## 2. Tableau final

| Point | Statut | Conclusion |
|---|---|---|
| R3 · Supports disjoints | démontré | Une marque privée par occurrence, répétitions comprises, à toute distance \(\ell\ge1\). |
| R3 · Écart zéro | corrigé | \(U^0=I_4\) identifie les couples entiers. Zéro est une évaluation formelle. |
| R3 · Bits forcés | corrigé | Les gardes admissibles imposent \(u_i=0,v_i=1\) après contraction. |
| R3 · Fenêtres aux jonctions | démontré | Les triples contractés contiennent 0 et 1, fermeture comprise. |
| R3 · Produits de racines | démontré | \(12s-18\) produits possibles pour \(s\ge4\), avant annulation. L’annulateur expérimental a degré \(12s+6\). |
| R3 · Inversibilité | démontré | Aux multiples de six, les \(2s+1\) bases sont distinctes et non nulles. |
| R3 · Taille de l’arithmétique | démontré | Coefficients, réponses et sommes partielles occupent \(O(s^2)\) bits. |
| R5 · Largeur arborescente | théorème | Toute borne fixe sur la largeur de l’incidence complète suffit. |
| R5 · Planarité | question ouverte | La promesse se reconnaît sur les supports. Son comptage reste à classer. |
| R5 · Croisements | théorème | Retirer \(d\) clauses pour éliminer les croisements suffit à un coût \(2^{O(d)}\operatorname{poly}(n+t)\). |

## 3. Énoncés corrigés et autonomes

**Comptage.** Pour tout \(n\ge5\) écrit en unaire, on compte les mots binaires sur \(n\) positions circulaires étiquetées dont chaque fenêtre de trois bits est mixte et qui satisfont \(t\) disjonctions signées sur trois positions distinctes, à supports deux à deux disjoints. Cette fonction est \(\#P\)-complète sous réductions de Turing polynomiales non adaptatives, y compris pour chaque parité de \(n\) prise séparément. Deviner puis vérifier un mot suffit à l’appartenance à \(\#P\). Pour la dureté, il suffit de réduire \(\#3\)-SAT, où le codage d’un vérificateur par équivalences de portes conserve une extension unique par témoin accepté.

**Contraction.** Pour toute 3-CNF \(F\) sur \(q\) variables explicites, une clause vide donne zéro et la formule vide sur zéro variable donne un. Sinon, compléter les clauses courtes par répétition suffit à préserver les modèles. Disposer cycliquement les groupes \(x_i,u_i,v_i\), avec une marque par occurrence de \(x_i\) ou une marque libre si elle est absente, puis trois marques négatives pour la clause de \(u_i\) et trois positives pour celle de \(v_i\). Avec \(s=\sum_g(r_g-1)\ge4q\) pour \(r_g\) marques par groupe, les distances internes \(\ell\ge1\) et les jonctions unitaires donnent \(N=3q+s\ell\) positions.

Soit \(U_{ab,bc}=1\) pour les triples mixtes, les autres entrées valant zéro. Le compte \(Z(\ell)\) somme sur les couples marqués l’indicatrice des clauses sur leurs premiers bits, multipliée par les entrées de \(U^\ell\) aux intervalles internes et de \(U\) aux jonctions. Le raccordement des chemins suffit à compter chaque mot étiqueté une fois. À zéro, chaque groupe porte un couple \((a_g,b_g)\). La jonction impose \(b_g=a_{g+1}\). Insérer les gardes dans la suite cyclique \((x_i,0,1)_i\) suffit alors à satisfaire chaque fenêtre, même pour \(q=1\). Chaque modèle, variables inutilisées comprises, a exactement une extension. Ainsi \(Z(0)=\#F\).

**Extraction.** Le spectre donné par `spec` est \(\varphi,-\varphi^{-1},\omega,\omega^2\), avec \(\varphi=(1+\sqrt5)/2\) et \(\omega\) cubique primitive de l’unité. La diagonalisation suffit à écrire \(Z(\ell)=\sum_\mu c_\mu\mu^\ell\) pour tout \(\ell\ge0\), avec \(\mu\) produit de \(s\) racines. À \(\ell=6j\), les bases deviennent \(\varphi^{6h}\), \(-s\le h\le s\). Leur Vandermonde reste inversible aux indices \(1,\ldots,2s+1\). Avec les nombres de Lucas \(L_0=2,L_1=1,L_{m+2}=L_{m+1}+L_m\), posons
\[
Q(T)=(T-1)\prod_{h=1}^s(T^2-L_{6h}T+1)=\sum_j b_jT^j.
\]
Annuler toutes les bases avec \(b_0=-1\) suffit à obtenir \(\#F=\sum_{j=1}^{2s+1}b_jZ(6j)\). L’expérience emploie \(P(X)=Q(X^6)\), entier de degré \(12s+6\), aux écarts consécutifs. Les requêtes sont fixées d’avance, \(N=O(s^2)\), et \(\sum|b_j|\le2\prod_h(2+L_{6h})\) suffit à la borne en bits. Pour des distances \(d_e\ell\), \(d_e\ge1\) entiers, remplacer \(s\) par \(S=\sum_e d_e\) suffit si \(S\) est polynomial. Ajouter au besoin une variable fraîche forcée à un suffit à prescrire la parité puisque \(N(6j)\equiv q\bmod2\).

**Recherche et frontière.** Pour toute instance, alterner des blocs de deux, avec un bloc de trois si nécessaire, suffit pour les fenêtres. Toute famille de \(j\) clauses touche au moins \(j\) blocs. Le couplage de Hall suffit à orienter un bloc par clause en temps polynomial. Sans clause, le compte vaut \(\operatorname{tr}(U^n)\). Pour des clauses consécutives, filtrer leurs transitions suffit à compter par trace du produit.

À largeur d’incidence fixée \(w\), remplacer chaque contrainte des sacs par ses trois positions suffit à compter par programmation dynamique sur des sacs de taille \(\le3(w+1)\). Après retrait de \(d\) clauses, trianguler le polygone sans croisements, ajouter aux sacs les voisins circulaires puis les positions retirées suffit pour une taille \(\le9+3d\). Brancher sur les deux clauses d’une paire croisée suffit à découvrir le retrait. Des croisements non bornés coexistent avec une largeur constante dans l’exemple des trois arcs.

Pour la planarité, \(n\) pair est **nécessaire seulement** car l’incidence impaire des fenêtres contient un mineur \(K_{3,3}\). Dans le prisme pair, seules les deux grandes faces accueillent trois positions. Chaque clause doit donc être monoparité, sans croisement entre triangles d’une même parité. Cette condition jointe à la parité paire suffit à dessiner les étoiles dans leurs faces.

## 4. Obligation de formalisation

Aucun Lean n’est compilé dans ce cycle. Le premier lemme à figer porte sur un cycle de \(m\ge1\) couples. Pour toute suite binaire cyclique \(a\), le nombre de suites \(b\) satisfaisant toutes les transitions \(U_{(a_g,b_g),(a_{g+1},b_{g+1})}=1\) vaut l’indicatrice que chaque triple de \(a\) est mixte. Le témoin unique est \(b_g=a_{g+1}\). Ce lemme suffit à fixer la multiplicité aux jonctions. Le placement, les gardes, l’interpolation, les bornes de complexité et la frontière resteraient hors de cette première formalisation.