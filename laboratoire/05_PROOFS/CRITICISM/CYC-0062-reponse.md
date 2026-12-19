# CYC-0062 · Réponse au contradicteur, énoncé corrigé et obligation de formalisation

## 1. Réponse aux objections

- **Contre-exemple au vérificateur — accepté.** Après une transition vers \(q_R\), le tableau pouvait inscrire \(q_A\) sur la ligne suivante tout en respectant la mise à jour des rubans. J’ajoute deux contrôles explicites. La première ligne doit porter l’état initial de la machine. Pour chaque ligne non terminale \(r\), le vérificateur lit la transition commune \(\delta_r\), vérifie qu’elle est autorisée pour l’état \(q_r\) et les symboles effectivement lus, puis impose \(q_{r+1}=\operatorname{cible}(\delta_r)\). Une discordance constitue une faute. Ces lectures supplémentaires sont en nombre constant.
- **Séparation source et monotonie — objections acceptées.** Une diagonalisation directe fournit la séparation utilisée. Le bourrage en variables déclarées permet de choisir une taille admissible même si \(T\) décroît ou présente des sauts. Les deux arguments figurent dans la preuve.
- **Uniformité — précision acceptée.** L’oracle sélectionne un tableau cohérent. L’existence d’un petit circuit fournit une branche qui le devine. La preuve ne localise ni ce circuit ni les longueurs difficiles.
- **Inversion et cas extrêmes — acceptés.** Pour les cinq temps du `spec`, dans l’ordre indiqué ci-dessous, les seuils sont, à facteurs constants près et pour des paramètres fixes (\(A,k>0,\ b\ge0,\ 0<\delta<1\)).

  | \(T(v)\), logarithmes binaires | Ordre de \(S_T(n)\) |
  |---|---|
  | \(v^b2^{Av/\sqrt{\log v}}\) | \(n\sqrt{\log n}/A\) |
  | \(2^{v/\log v}\) | \(n\log n\) |
  | \(2^{v^\delta}\) | \(n^{1/\delta}\) |
  | \(2^{(\log v)^k}\) | \(2^{\min(n,n^{1/k})}\) |
  | \(v^k\) | \(2^{\min(n,n/k)}\) |

  Pour les deux premières lignes, substituer \(v\sim\lambda\) fois l’ordre annoncé donne \(\log T(v)/n\to\lambda\). Les trois autres résultent directement des deux inégalités définissant \(U_T\). Pour \(T(v)=2^v\), \(U_T(n)=n\) et la parité donne déjà davantage. Dans l’exemple à paliers, \(T(n)=2^{\sqrt n+1}\) mais tout \(v>n\) dépasse le budget, donc \(U_T(n)=n\) aux longueurs indiquées. Les temps sous-linéaires restent des inversions formelles en codage séquentiel explicite, où la dernière clause peut décider de la réponse après \(\Omega(v)\) pas de lecture.
- **Portée des promesses — acceptée.** Une garantie moyenne ne borne pas le temps sur la formule du témoin. Des tailles rapides éparses suffisent si un bourrage admissible les atteint dans le budget. Une infinité arbitraire ne l’assure pas. Une réponse « insatisfiable » erronée peut faire accepter une entrée négative.
- **Validation — partiellement acceptée.** Le document `experience` rapporte une exécution le 28 novembre 2026 sur six familles. Je n’ai exécuté aucun calcul. Ces observations portent sur l’inversion aux tailles testées. L’attribution du cas de référence au corollaire 1.4 de *The Exponential Time Hypothesis is False* (OpenAI, révision du 25 octobre 2026) vient du `spec` et reste à contrôler. L’attribution de la séparation précise \(12/6\) à Seiferas, Fischer et Meyer, *Separating Nondeterministic Time Complexity Classes*, reste également à contrôler.

## 2. Théorème de transfert, version 2

Il existe un langage binaire \(W\in E^{NP}\) et des entiers \(d,K\ge1\) tels que, pour toute fonction \(T:\mathbb N_{\ge1}\to\mathbb N\) et toute machine déterministe multiruban décidant exactement, en au plus \(T(v)\) pas au pire cas, toute 3-CNF à \(v\ge1\) variables déclarées et au plus \(5v\) clauses de largeur au plus trois, on ait
\[
\begin{gathered}
U_T(n)=\max\bigl(\{0\}\cup\{1\le v\le2^n:T(v)\le2^n\}\bigr),
\qquad S_T(n)=\lfloor U_T(n)/K\rfloor,\\
\forall N\ge1\quad\exists n\ge N\qquad C_W(dn)>S_T(n).
\end{gathered}
\]
Les indices sont entiers. \(C_W(t)\) compte le minimum de portes hors entrées, d’arité au plus deux, toutes fonctions binaires et réutilisation permises. \(E^{NP}\) désigne le temps déterministe \(2^{O(t)}\) avec oracle NP. Les constantes dépendent de la machine source et des codages. Aucune monotonie, calculabilité ou borne d’espace de \(T\), ni aucune prémisse bibliographique de hiérarchie, n’est requise.

1. **Source.** Il suffit de construire \(L\in\mathrm{NTIME}(2^{O(n)})\setminus\mathrm{NTIME}(2^{6n})\). Soit \(w\) le code autodélimité d’une machine \(M\), suivi de zéros puis d’un \(1\). Sur \(y=w0^r\), posons \(m=|w|,\ n=|y|,\ B=2^{9m}\). Si \(n<B\), testons non déterministement si \(M(y0)\) accepte en \(2^{7(n+1)}\) pas. À \(n=B\), acceptons si aucune branche de \(M(w)\) n’accepte en \(2^{7m}\) pas. Rejetons ailleurs. La simulation universelle a un surcoût polynomial. Au terme, les choix d’une branche occupent au plus \(m2^{7m}\le B\) bits, donc leur énumération tient en \(2^{O(n)}\). Si \(M\) décidait \(L\) en \(O(2^{6n})\), un bourrage assez long garantirait son arrêt en \(2^{7\ell}\) pas pour tout \(\ell\ge m\). Les réponses seraient égales de proche en proche jusqu’au terme, où la dernière inverse la première.
2. **Tableau.** La borne exponentielle de la machine source suffit. Son tableau a \(2^{O(n)}\) bits. Une requête NP de complétion de préfixe, avec la taille du tableau en unaire, permet de choisir le premier tableau acceptant lexicographique, prolongé par acceptation absorbante. On choisit zéro en l’absence de témoin. La sélection coûte \(2^{O(n)}\) avec oracle. À longueur \(dn\), posons \(W(x,j,z)=\tau_x(j)\oplus\operatorname{parité}(z)\), avec \(|x|=n,\ |z|=2n\) et \(d\) assez grand pour l’adresse \(j\). Les bits inutilisés et les autres longueurs valent zéro.
3. **Taille.** L’arité deux suffit. Les \(2n\) bits essentiels de \(z\) appartiennent au sous-graphe connecté menant à la sortie. Avec \(h\) portes, il contient entre \(h+2n-1\) et \(2h\) arêtes. Tout circuit correct a donc \(g\ge2n-1\) portes.
4. **Faute.** Il suffit de fixer \(x,z=0^{2n}\) dans des copies du circuit deviné, \(x\) étant fixé à l’entrée reçue. Une adresse libre désigne une violation de l’initialisation, des contrôles d’état corrigés, des mises à jour locales des rubans et des têtes, des bords ou de l’acceptation finale. L’induction sur les lignes garantit qu’un tableau sans faute est acceptant. Adressage et multiplexage coûtent \(O(n)\) portes. Avec \(G\) portes de test, quatre clauses par porte et une clause finale donnent au plus \(4G+1\le5V\) clauses, où \(1\le V\le a(g+n+1)\). La formule est satisfiable exactement lorsqu’une faute existe.
5. **Budget.** \(K=3a\) suffit. Pour un circuit correct de taille \(g\le S_T(n)\), on a \(V\le Kg\le U_T(n)\). La branche devine \(V\le v\le2^n\) et déclare les variables inutilisées. Le choix \(v=U_T(n)\) respecte le budget. Toutes les branches plafonnent la devinette à \(2^n\) portes, rejettent les descriptions invalides et acceptent uniquement sur réponse « insatisfiable » en \(2^n\) pas. Construction, bourrage et horloge tiennent en \(O(2^{6n})\).
6. **Contradiction.** Un petit circuit à chaque longueur \(dn\) assez grande suffit pour accepter chaque entrée positive par une branche correcte. Le contrôle des fautes exclut toute acceptation négative. Coder les exceptions finies donnerait le décideur rapide exclu à l’étape 1.

## 3. Verdict par goulot

- **Classe \(E^{NP}\) — ouvert.** Sous l’hypothèse générale, peut-on produire en temps déterministe \(2^{O(n)}\) les bits du tableau canonique pour ce même \(W\), ou un tableau cohérent pour un autre témoin dans \(E\) ? Si \(T\) est polynomial, renumérotation et bourrage ramènent toute 3-CNF à la promesse, d’où \(P=NP\) et \(W\in E\).
- **Infinité de longueurs — limite prouvée de cette construction.** Coder \(x\) par \(x1\), complété au besoin d’un zéro, conserve la séparation avec au plus deux bits supplémentaires. La source est vide aux longueurs impaires, où \(W\) est la parité, de taille exactement \(2n-1\) par la chaîne de XOR et l’étape 3.
- **Densité — levé.** Pour toute constante \(\rho>0\), déclarer au moins \(\lceil m/\rho\rceil\) variables pour \(m\) clauses assure \(m\le\rho V\) avec un facteur constant absorbé dans \(a\).

## 4. Obligation de formalisation

Ce cycle ne vise pas le niveau 4. Aucun Lean n’est compilé. Je retiens le lemme de bourrage entier. Pour toute \(T:\mathbb N\to\mathbb N\), tout \(n\) et tout \(V\ge1\), avec le maximum fini défini ci-dessus,
\[
V\le U_T(n)\iff\exists v,\quad V\le v\le2^n\ \land\ T(v)\le2^n .
\]
Le sens direct choisit le maximum, positif grâce à \(V\ge1\). La réciproque utilise sa maximalité. Les machines, les circuits, la réduction en clauses et la séparation de temps resteraient hors de cette formalisation.