Le seuil \(S_T(n)=\lfloor U_T(n)/K\rfloor\) est valide. La démonstration demande une correction locale indispensable à sa solidité sur les entrées négatives. En revanche, elle peut se passer de deux hypothèses du texte candidat : la séparation avec l’exposant supérieur précis \(12\), et la monotonie de \(T\) si l’on autorise le bourrage en variables déclarées.

## 1. Contre-exemple au vérificateur tel qu’il est décrit

Prenons une machine dont l’unique transition initiale recopie le symbole lu et mène à un état de rejet \(q_R\). Elle possède aussi un état acceptant absorbant \(q_A\), inaccessible depuis l’état initial. Construisons une deuxième ligne ayant exactement les symboles et les marques de tête imposés par la première transition, mais portant l’état \(q_A\). Prolongeons-la par des lignes acceptantes.

Si « transition permise » vérifie seulement l’enregistrement de la ligne courante, les trois contrôles énumérés laissent passer ce tableau. La transition initiale est permise, son effet sur les rubans est correct, les transitions ultérieures sont permises et la dernière ligne accepte. Pourtant, la machine rejette. Cela invalide précisément l’implication « formule de faute insatisfiable \(\Rightarrow x\in L\) ».

La réparation consiste à vérifier l’état initial et, pour chaque paire de lignes successives, à imposer
\[
q_{r+1}=\operatorname{état\ cible}(\delta_r),
\]
où \(\delta_r\) est la transition commune à tous les rubans, autorisée pour l’état et les symboles lus en ligne \(r\). Si le texte entendait déjà inclure ce test dans « transition permise », il faut l’expliciter. Il demande un nombre constant de lectures supplémentaires du circuit deviné. Avec ce test, l’induction sur les configurations est valide et l’ordre de la borne est conservé.

## 2. Théorème de transfert

Il existe un langage \(W\in E^{NP}\) et des entiers \(d,K\ge1\), fixés indépendamment du solveur, ayant la propriété suivante. Pour toute fonction entière non décroissante \(T\) et tout solveur déterministe exact satisfaisant \(H(T)\), posons
\[
U_T(n)=\max\bigl(\{0\}\cup
 \{v\in\mathbb N:1\le v\le 2^n,\ T(v)\le 2^n\}\bigr),
\qquad
S_T(n)=\left\lfloor U_T(n)/K\right\rfloor .
\]
Alors
\[
\forall N\ge1\quad\exists n\ge N\qquad C_W(dn)>S_T(n).
\]
Les constantes dépendent de la machine source, du tableau et du codage des circuits. La simulation ne calcule ni \(T\) ni \(U_T\). Aucune hypothèse supplémentaire de constructibilité ou d’espace n’est nécessaire.

**La séparation source peut être démontrée directement.** Il suffit d’un langage binaire
\[
L\in\mathrm{NTIME}(2^{O(n)})\setminus\mathrm{NTIME}(2^{6n}).
\]
Voici une construction qui évite de faire dépendre le transfert de l’attribution bibliographique de \(\mathcal H_{\mathrm{bin}}\).

Prenons un mot \(w\) contenant un code autodélimité de machine non déterministe \(M\), suivi d’un bourrage arbitraire de zéros et d’un marqueur final \(1\). Sur les entrées \(y=w0^r\), le dernier \(1\) délimite \(w\). Posons \(m=|w|\), \(n=|y|\) et \(b(m)=2^{9m}\). Définissons \(L\) par les règles suivantes.

- Si \(n<b(m)\), accepter exactement si \(M(y0)\) possède une branche acceptante en au plus \(2^{7(n+1)}\) pas.
- Si \(n=b(m)\), accepter exactement si \(M(w)\) ne possède aucune branche acceptante en au plus \(2^{7m}\) pas.
- Rejeter les autres entrées.

La première règle se simule non déterministement en \(2^{O(n)}\) sur multiruban. Une simulation universelle par balayages, de coût polynomial en la durée simulée et en la taille du code explicite, suffit. À la longueur terminale, \(m\) bits par pas suffisent à coder un choix de transition de la machine décrite. Une branche se décrit donc en au plus \(m2^{7m}\le b(m)=n\) bits. On peut les énumérer déterministement en \(2^{O(n)}\). La comparaison avec \(b(m)\) se fait en binaire, y compris aux longueurs courtes.

Supposons qu’une machine \(M\) décide \(L\) en \(O(2^{6n})\). Choisissons le bourrage de son propre code assez long pour que son temps soit au plus \(2^{7\ell}\) à toute longueur \(\ell\ge m\). Sur la chaîne allant de \(w\) à \(w0^{b(m)-m}\), la première règle impose que deux réponses successives soient égales. La règle terminale impose que la dernière réponse soit l’opposée de la première. Cette contradiction prouve la séparation requise. Elle suffit à R1 sans établir l’énoncé bibliographique plus précis avec \(2^{12n}\).

### Vérification des maillons

| Maillon | Hypothèse utilisée et garantie obtenue |
|---|---|
| Choisir les bits du tableau | Une branche de la machine de \(L\) a un tableau de \(2^{O(n)}\) bits, adressable en \(O(n)\) bits. Une requête NP de complétion de préfixe contient en unaire la longueur du tableau. Le certificat est ainsi polynomial dans la longueur de la requête, même pour le préfixe vide. En préférant zéro à chaque prolongement possible, on obtient le même tableau acceptant à chaque demande de bit. Sur une entrée négative, on choisit le tableau nul. Le nombre de requêtes et leur coût total d’écriture sont \(2^{O(n)}\). C’est ici qu’intervient l’oracle. |
| Définir \(W\) et absorber les adresses | À longueur \(dn\), on prend \(W(x,j,z)=\tau_x(j)\oplus\operatorname{parité}(z)\), avec \(|x|=n\), \(|z|=2n\) et \(d\) assez grand pour les adresses. Ailleurs, \(W=0\). Ainsi \(W\in E^{NP}\). Les \(2n\) bits de \(z\) sont essentiels. Le sous-graphe connecté menant à la sortie d’un circuit de \(g\) portes a donc au moins \(g+2n-1\) arêtes et au plus \(2g\). D’où \(g\ge2n-1\) pour un circuit correct. |
| Passer d’un circuit à une 3-CNF | Après fixation de \(x\) et de \(z=0\), un nombre constant de copies du circuit lit les cases voisines et les enregistrements nécessaires, y compris l’état suivant. Le nombre de rubans et l’alphabet sont fixes. Calculer les adresses et sélectionner un bit de l’entrée initiale coûte \(O(n)\) portes. Avec une variable par sortie de porte et les entrées libres, on obtient \(V\le a(g+n+1)\). Les quatre implications par porte binaire et la clause unitaire finale donnent au plus \(4G+1\le5V\) clauses pour \(G\) portes. La formule est satisfiable exactement quand une faute existe. |
| Fermer le budget | Avec \(K=3a\), un circuit correct de \(g\le S_T(n)\) portes vérifie \(V\le a(g+n+1)\le Kg\le U_T(n)\). Ici \(U_T(n)\ge1\), donc la monotonie donne \(T(V)\le2^n\). Le facteur \(K\) divise l’inverse **après** son calcul. La machine devine au plus \(2^n\) portes, contrôle la description, puis accepte seulement si le solveur termine en \(2^n\) pas avec la réponse « insatisfiable ». La construction en \(O((g+n+1)^4)\) et l’horloge tiennent dans \(O(2^{6n})\) sur toutes les branches. |
| Passer aux longueurs | Un petit circuit correct à longueur \(dn\) suffit simultanément pour tous les \(x\in L\) de longueur \(n\). Sur \(x\notin L\), même un circuit incorrect ne peut décrire un calcul acceptant sans faute. Si les petits circuits existaient à toute longueur \(dn\) assez grande, la simulation déciderait \(L\) après codage en dur des exceptions finies. La séparation exclut cette éventualité et donne exactement le quantificateur annoncé. |

La **découverte du circuit** ne fait pas partie de la garantie. Son existence fournit une branche non déterministe pour chaque entrée positive. C’est la sélection du tableau qui est uniforme avec oracle. La preuve ne fournit ni algorithme efficace construisant les circuits supposés petits, ni procédure efficace repérant les longueurs difficiles.

## 3. Inversion et cas limites

Les logarithmes sont binaires, les paramètres sont fixes et l’on peut ajuster les premières valeurs pour définir les expressions dès \(V=1\).

| Temps \(T(V)\) | Ordre de \(S_T(n)\) |
|---|---|
| \(V^b2^{AV/\sqrt{\log V}}\), \(A>0,\ b\ge0\) | \(\Theta(n\sqrt{\log n}/A)\) |
| \(2^{V/\log V}\) | \(\Theta(n\log n)\) |
| \(2^{V^\delta}\), \(0<\delta<1\) | \(\Theta(n^{1/\delta})\) |
| \(2^{(\log V)^k}\), \(k>0\) | \(\Theta\!\left(2^{\min(n,n^{1/k})}\right)\) |
| \(V^k\), \(k>0\) | \(\Theta\!\left(2^{\min(n,n/k)}\right)\) |

Pour la première ligne, substituer \(v\sim\lambda n\sqrt{\log n}/A\) donne \(\log T(v)/n\to\lambda\), car \(\log v\sim\log n\) et \(b\log v=o(n)\). Les valeurs \(\lambda<1\) et \(\lambda>1\) encadrent l’inverse. Pour la deuxième ligne, la même substitution avec \(v\sim\lambda n\log n\) donne la même limite. Les trois dernières lignes s’obtiennent en résolvant respectivement \(v^\delta\le n\), \((\log v)^k\le n\) et \(k\log v\le n\), avec le plafond \(v\le2^n\). À longueur réelle \(t=dn\), le cas de référence donne donc \(C_W(t)>c\,t\sqrt{\log t}\) pour une constante \(c>0\) et une infinité de \(t\).

**Temps \(2^V\).** On a exactement \(U_T(n)=n\). La borne \(\lfloor n/K\rfloor\) est déjà dépassée par les \(2n-1\) portes qu’impose la parité à chaque longueur \(dn\). Le transfert n’apporte aucun gain dans ce cas.

**Saut de l’exposant.** Pour les paliers du document, à \(n=N_{j+1}=N_j^2\), on a \(T(n)=2^{\sqrt n+1}\) mais \(T(v)\ge2^{n+1}\) pour tout \(v>n\). Ainsi \(U_T(n)=n\). C’est un contre-exemple à l’extrapolation du gain observé en \(n\) jusqu’à la taille de la formule de vérification. Il porte sur l’inversion d’une fonction, sans supposer qu’un solveur réalise ces paliers.

**Temps polynomial.** Une 3-CNF explicite arbitraire se ramène en temps polynomial à la promesse : renuméroter les variables utilisées, puis déclarer au moins \(\lceil m/5\rceil\) variables pour \(m\) clauses. Un solveur polynomial sous la promesse entraîne donc \(P=NP\). Dans ce cas, les requêtes NP de longueur \(2^{O(n)}\) se traitent en temps déterministe \(2^{O(n)}\). Le même \(W\) appartient à \(E\) et la table donne \(2^{\Omega(t)}\) infiniment souvent.

Les entrées de la table correspondant à un temps sous-linéaire en \(V\) sont des inversions formelles sous le codage séquentiel explicite usuel. Par exemple, deux formules peuvent partager les \(V\) clauses unitaires \((x_1),\ldots,(x_V)\) et finir l’une par \((x_1)\), l’autre par \((\neg x_1)\). Elles respectent la densité et ont des réponses opposées. Atteindre leur différence coûte déjà \(\Omega(V)\) pas dans ce codage.

## 4. Portée exacte et hypothèses qu’on peut retirer

**Classe du langage.** Le choix lexicographique met ce \(W\) dans \(E^{NP}\). Son appartenance à \(E\) sous \(H(T)\) général reste ouverte dans cet argument. Une procédure déterministe en \(2^{O(n)}\) donnant les bits du tableau canonique, avec la convention nulle sur les entrées négatives, suffirait pour ce même \(W\). Une procédure donnant un tableau acceptant quelconque mais cohérent sur chaque entrée positive suffirait déjà pour construire **un autre témoin** dans \(E\) : on peut lire et vérifier le tableau entier en temps \(2^{O(n)}\), puis choisir le tableau nul si la vérification échoue. Cette distinction importe dès qu’on abandonne le choix lexicographique.

**Longueurs.** Il existe une obstruction concrète même pour une source binaire. À partir du \(L\) difficile, codons \(x\) par \(x1\), suivi d’un zéro si nécessaire pour atteindre une longueur paire. Le codage est injectif, décodable, et ajoute au plus deux bits. Son image \(L'\) conserve la séparation : un décideur en \(O(2^{6n})\) pour \(L'\) déciderait \(L\) dans le même ordre de temps. Or \(L'\) est vide à toute longueur impaire. Pour cette source admissible, le \(W\) construit vaut exactement \(\operatorname{parité}(z)\) à chaque longueur \(dn\) avec \(n\) impair. Sa complexité y vaut **exactement \(2n-1\)**, la borne supérieure étant réalisée par une chaîne de XOR. La séparation source ne peut donc pas garantir un seuil superlinéaire à toute longueur \(dn\) assez grande pour cette construction. Une source qui exclurait toute machine rapide correcte sur une infinité de tranches entières suffirait à renforcer le quantificateur.

**Densité et monotonie.** La densité cinq est une propriété des formules produites. Un solveur général les couvre, et toute promesse \(m\le\rho V\) avec \(\rho>0\) fixe convient après ajout de variables déclarées inutilisées. Cela multiplie \(a\), puis \(K\), par une constante.

Le même bourrage permet de **retirer entièrement la monotonie de \(T\)** en conservant la formule de R1. Après construction de la formule à \(V\) variables, la branche devine un entier \(v\) avec \(V\le v\le2^n\) et porte le nombre déclaré à \(v\). Si un circuit correct de taille au plus \(S_T(n)\) existe, alors \(V\le U_T(n)\) et une branche peut choisir \(v=U_T(n)\). Par définition, \(T(v)\le2^n\). Le bourrage préserve la satisfaisabilité et la densité. Sa construction tient dans le budget, même si les variables sont listées explicitement. La conclusion et le coût asymptotique se transfèrent donc sans algorithme de recherche d’une bonne taille ; c’est la devinette non déterministe qui prend en charge cette recherche.

**Temps garanti seulement à certaines tailles ou en moyenne.** Si un solveur reste exact, un ensemble de bonnes tailles peut suffire lorsqu’une branche peut atteindre par bourrage une bonne taille dans le budget requis. Par exemple, une garantie polynomiale à toutes les puissances de deux se transfère à toutes les tailles, puisque la puissance suivante est inférieure à \(2V\) pour \(V\ge1\). Une infinité arbitraire de bonnes tailles ne fournit pas cette couverture. Une moyenne ne contrôle pas non plus le temps sur la formule particulière d’un témoin correct. Enfin, si une réponse erronée « insatisfiable » est possible sur une formule de faute satisfiable, la solidité sur les entrées négatives disparaît.

**Statut de validation.** Le transfert corrigé, la séparation suffisante et la table sont démontrés symboliquement. Aucune expérience n’a été exécutée. L’auditeur dispose notamment de deux contrôles exacts sans arrondi flottant : \(U_T(3h)=2^h\) pour \(T(V)=V^3\), et \(U_T(h^2)=2^h\) pour \(T(V)=2^{(\log_2 V)^2}\), pour \(h\ge1\). L’attribution du cas de référence au corollaire 1.4 de *The Exponential Time Hypothesis is False* provient du `spec` et reste à contrôler dans la révision indiquée. L’énoncé précis attribué à Seiferas, Fischer et Meyer dans *Separating Nondeterministic Time Complexity Classes* reste également à contrôler si l’on souhaite citer la séparation avec les exposants \(12\) et \(6\).