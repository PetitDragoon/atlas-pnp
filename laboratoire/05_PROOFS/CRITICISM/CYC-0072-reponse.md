# CYC-0072 · Réponse au contradicteur, tables corrigées, résidu et obligation de formalisation

## 1. Réponse aux objections

1. **Glace — acceptée.** Mon contre-exemple réfute le flot à une unité par variable lorsque les signes coïncident. J’en avais tiré une conclusion trop large. Deux occurrences au plus suffisent à décider la glace signée à variables libres. Le prolongement de flèches déjà fixées demande de respecter ces fixations.
2. **Fermetures — acceptée.** Les formules de dénombrement des échecs pour les clauses confirment leurs masques. Les 48 échecs prédits pour chacune de la majorité et de la minorité sur la glace restent un résultat sur papier. La sortie publiée donne le masque, sans ces effectifs. Une relation vide est préservée par vacuité, mais son occurrence rend l’instance insatisfaisable.
3. **F17 — acceptée.** L’inclusion-exclusion s’étend aux contraintes dont la violation possède une description affine effectivement disponible. La borne sur arbre fourni demande une preuve distincte.
4. **Gabarits — acceptée.** J’avais décrit des sous-langages ou d’autres présentations pour CYC-0018, F61, F64 et CYC-0045. R2 reprend les langages de l’expérience. Le coût de découverte d’une structure cachée reste à justifier.
5. **Comptage, promesses et nouveauté — acceptée.** Une construction de modèle ne donne pas sa multiplicité. Une inclusion de relations ne certifie aucun usage algorithmique. Les deux candidats de R5 restent des questions bibliographiques ouvertes.

## 2. Tables finales

**R1.** La sortie exécutée du 29 novembre 2026 est celle du document *Expérience*. \(0,1\) désignent les opérations constantes unaires, \(H,V,M,X\) désignent ET, OU, majorité et XOR ternaire. Une ligne familiale donne l’intersection des masques.

| Relation ou famille testée | Masque |
|---|---|
| Clauses toutes signées, largeurs 2 / 3 / 4 | \(M\) / ∅ / ∅ |
| Clause positive ternaire | \(1,V\) |
| Implication | \(0,1,H,V,M\) |
| Égalité, copie ternaire | Les six |
| Opposition | \(M,X\) |
| Parités des deux seconds membres, arités 2 / 3 / 4 | \(M,X\) / \(X\) / \(X\) |
| Portes ET / OU | \(0,1,H\) / \(0,1,V\) |
| Exactement un sur trois, NAE ternaire, deux sur quatre | ∅ pour chacune |
| Au plus un / au moins deux sur trois | \(0,H,M\) / \(1,V,M\) |
| Égalité gardée / parité paire ternaire gardée, garde positive fraîche | \(0,1,V\) / \(0,1\) |
| Observations des deux valeurs réunies | \(H,V,M,X\) |

Aucun masque comparable ne diverge. Une observation isolée conserve aussi sa constante. NAE admet la négation. Sur papier, les deux relations nullaires conservent les six opérations. Une clause à \(p\) positifs et \(n\) négatifs, sur \(r=p+n\ge2\) coordonnées distinctes, conserve \(0,1,H,V,M\) respectivement sous \(n>0,p>0,p\le1,n\le1,r=2\), jamais \(X\). Une parité isolée de second membre \(b\), en arité \(r\ge3\), conserve \(X\) et les constantes \(a\) vérifiant \(ra\equiv b\bmod2\).

Pour \(|x\oplus s|=q\), \(r\ge3\), \(0<q<r\), seules subsistent les constantes admises. Aux quotas extrêmes, le singleton conserve aussi \(H,V,M,X\). L’expérience ne généralise pas son énumération aux arités quelconques. Les unions affines et retraits d’un mot hors cube entier demandent leurs prédicats précis.

**R2 et R3.** La sortie classe neuf langages NP-complets (NPC) et quatre polynomiaux. La colonne centrale rapporte les résultats du carnet. Chaque entrée de la dernière colonne indique une **source à contrôler** sur la fiche citée. Aucune référence structurelle externe précise n’est fournie.

| Gabarit | Décision libre et résultat du carnet | R3 · notion, source à contrôler |
|---|---|---|
| F17 | NPC. Comptage en \(2^t\) ou \(4^w\), à facteur polynomial près | Inclusion-exclusion et Gauss. Largeur affine sur arbre fourni non identifiée |
| CYC-0003 (F23–24) | P par \(1,V\). Comptage polynomial sur toutes les paires | Variable privée par paire, dénombrement par nombre de zéros |
| CYC-0004 (F28) | NPC. Projections polynomiales sur arbre fourni | Conditionnement logarithmique vers 2-SAT (*strong backdoor*), découverte et représentation des projections |
| CYC-0018 | NPC pour portes ET, OU et sorties fixées. Dureté rapportée sous équilibre | Réduction préservant l’équilibre individuel |
| CYC-0024 | NPC. Décision polynomiale après deux retraits au plus par composante | Suppression vers largeur arborescente deux, graphe et décomposition |
| CYC-0029 | NPC. Décision en \(2^t\mathrm{poly}(N)\), NPC pour \(t\) libre | Cercle caché, reconnaissance et paramètre des clauses |
| CYC-0037 | NPC. Modèle par couplage, ordre fourni et supports disjoints | Couplage. Classe des trois dispositions comptées non identifiée |
| CYC-0016/0042 | NPC. Prolongement par flot | Flot d’incidence, parcours eulérien signé. Permanent pondéré à vérifier |
| F61 | NPC pour les huit relations. Critère du mot sur trois ports | Parité globale et garde locale. Le sous-langage positif conserve \(0\) |
| F64 | P par \(M\) pour les six relations. Un 2-SAT à mot public fixé | Projection bijonctive et fixation publique |
| CYC-0045 | P par \(M,X\) pour égalité et opposition. Contradiction sur cercle | Résolution restreinte, mesure des quaternaires déduites |
| A-169 | P par \(H,V,M\). Bijection rapportée | Couvertures minimums biparties, deux sens de la bijection |
| CYC-0069 (F69) | NPC. Échec du test de présence rapporté sous \(m\le5v\) | Densité bornée, témoin à contrôler |

Hors des treize calculs, le solveur quotas combine branchement par composante et flot, CYC-0035/0060 utilise un ordre ou une paire commune sur cercle, F65 élimine une variable privée par résolution. Pour chaque notion, **source à contrôler** sur la fiche correspondante.

**R4.** \(\mathrm{ExactementUn}_3\subsetneq\mathrm{NAE}_3\), comme le montre \(110\) pour la stricte inclusion. L’expérience rapporte 36 polymorphismes ternaires du couple. Son usage par le carnet reste conjectural. Le \(B\) de la Veille reste inconnu. L’équilibre individuel restreint les entrées.

**R5.**

| Candidat | Question et vérification bibliographique |
|---|---|
| CYC-0037 | Peut-on compter en temps polynomial pour tout câblage disjoint admissible ? Chercher un résultat couvrant les multiplicités modèle–couplages et leur coût au-delà des trois dispositions. |
| CYC-0045 | Un résultat connu implique-t-il le minimum de \(2k\) quaternaires ? Comparer famille, clauses initiales, règles autorisées et unité de dénombrement. |

## 3. Énoncés conservés et sens des implications

- **Langage.** Pour toute relation, vérifier la fermeture sur tous les tuples d’entrée suffit à inscrire l’opération. Un contre-exemple suffit à l’exclure. Pour tout langage booléen fini complet, signes et observations autorisés inclus, un masque commun non vide suffit à la décision libre en P. Un masque vide suffit à la NP-complétude. Source à contrôler pour la formulation moderne : Schaefer, *The Complexity of Satisfiability Problems* (1978).
- **Comptage libre.** Pour tout langage affine explicite, Gauss suffit au comptage polynomial. Dans chacune des classes 0-valide, 1-valide, Horn, dual-Horn et bijonctive, une relation non affine suffit à la \(\#\mathrm P\)-complétude selon Creignou et Hermann, *Complexity of Generalized Satisfiability Counting Problems* (1996), type de réduction à contrôler.
- **Glace.** Pour toute instance explicite à variables indexées libres, degrés pairs, quotas demi-degré et au plus deux occurrences, tester que chaque composante sans extrémité libre a un nombre pair d’arêtes de même signe suffit à décider et construire en temps linéaire. Compter les incidences vraies suffit à prouver la nécessité. Sur un circuit eulérien, alterner au site et changer de bit sur les arêtes de signes opposés suffit à fermer le parcours sous cette parité. Avec extrémités libres, les relier à un sommet auxiliaire puis couper le circuit à chaque visite suffit. Pour des liaisons opposées et quotas entiers non négatifs de somme \(|E|\), un flot entier de valeur \(|E|\) respectant les fixations suffit, et toute orientation admissible fournit ce flot.
- **F17.** Pour tout système affine \(P\) et \(t\) violations affines constructibles en temps polynomial, sommer \((-1)^{|J|}\#P_J\) sur tous les sous-ensembles suffit au comptage exact. \(P_J\) impose les violations de \(J\). L’inclusion-exclusion annule chaque affectation fautive. \(t=O(\log N)\) suffit au temps polynomial.
- **Promesse.** L’inclusion symbole par symbole est **nécessaire seulement**. Pour tout couple ainsi inclus, une procédure totale acceptant toute instance satisfaisable dans \(A\) et rejetant toute instance insatisfaisable dans \(B\) suffit à établir l’usage.

## 4. Obligation de formalisation

Aucun Lean n’est compilé dans ce cycle. Le premier lemme proposé fixe le masque de la glace : pour chacune des six opérations, il existe des entrées de poids deux sur quatre bits dont la sortie a un poids différent de deux. Cet énoncé fini laisse hors formalisation le théorème de Schaefer, la construction eulérienne, ses coûts et la fidélité de l’inventaire.