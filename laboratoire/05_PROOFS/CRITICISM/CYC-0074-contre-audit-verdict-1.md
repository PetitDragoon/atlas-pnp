# Contre-audit géométrique du cycle 74 · premier verdict

**Le théorème corrigé résiste au contrôle.** Une formule brute à incidence non planaire a été routée, planarisée puis convertie par un tour d’arbre automatique en 1 671 cercles à incidence complète planaire. L’interpolation redonne exactement ses cinq modèles. Le test négatif retrouve six modèles après une modification qui détruit le plongement. Le présent verdict précède la consultation du rapport de l’auditeur du cycle. Le bilan public et l’énoncé corrigé signalaient déjà l’importance de l’ordre des copies.

**Pièces examinées.** Énoncé corrigé, dépôt `formalisation` SHA-256 `2b490af3224cb56b4bd51945dcda43770d0fc5487e3bfb4dd48ad142ac9831ff`. Preuve, dépôt `demonstration` SHA-256 `82b0ef0e58cca94d03c3076fc48ad324fda61aabb2c7a16dfe7aa200f9f1caea`. Les fichiers de travail correspondent aux empreintes SQLite. [Énoncé](CYC-0074-reponse.md) · [Preuve](../DRAFTS/CYC-0074.md)

## Du dessin initial au compte

La formule principale est $(x∨y∨z)∧(¬x∨y∨¬z)∧(x∨¬y∨z)$. Son incidence est $K_{3,3}$, avec neuf arêtes pour six sommets. La borne planaire bipartite vaut huit. Le banc reçoit les triplets signés. Il attribue les coordonnées par rang des sommets, intersecte les fils par arithmétique rationnelle et rencontre un croisement. Dans le dessin obtenu, les fils qui se coupent joignent respectivement $y$ à la première clause et $z$ à la troisième. Le code dispose aussi du routage général à colonnes et hauteurs privées. Un autre essai de cette voie donne cinq croisements, dont trois sur un même fil.

La carte fournit les ordres circulaires jusqu’au contour. Le disque présente les bornes $x,y,x',y'$ dans cet ordre à une rotation et une réflexion près. Une marche de face indépendante le vérifie sur l’incidence des 36 clauses. Un dénombrement de la CNF interne à 14 variables fixe successivement les 16 quadruplets de bord. Les cas `0000`, `0101`, `1010`, `1111` admettent chacun un prolongement. Les douze autres en admettent zéro. Les deux fils transmettent donc leurs bits et leur remplacement est parcimonieux. Sur chacun des huit états des variables d’origine, le nombre d’extensions de la CNF plane concorde avec la valeur de vérité de la formule brute.

Pour le cas principal, la CNF plane possède 17 variables et 43 clauses. Son contour donne 101 copies et 84 égalités. Les 84 paires d’implications ont des ordres opposés aux deux extrémités. Le contour retrouve la rotation autour de chaque variable et la rotation inverse autour de chaque clause, dans l’orientation globale choisie. Le contrôleur relit les signes des occurrences extérieures après l’inversion de la lecture. Les constantes et les égalités portent le nombre total de clauses de chaque cercle à 413.

| Source ou mutation | Croisements routés | Cercles requis | Positions du premier au dernier | Planéité sur les requêtes | Compte extrait / témoin brut |
|---|---:|---:|---:|---|---:|
| Trois clauses, incidence $K_{3,3}$ | 1 | 1 671 | 5 414 à 8 372 114 | 1 671 acceptés | 5 / 5 |
| $(x)∧(¬x)$ | 0 | 33 | 104 à 3 176 | 33 acceptés | 0 / 0 |
| $(x∨y∨z)∧(¬x∨¬y∨¬z)$, incidence $K_{3,2}$ | 0 | 73 | 240 à 15 792 | 73 acceptés | 6 / 6 |
| Même source, même ordre des fils parallèles aux deux bouts | 0 | 73 | 240 à 15 792 | 73 rejetés | 6 / 6 |
| $(x∨x∨¬x)$, avec une variable isolée déclarée | 0 | 21 | 68 à 1 268 | 21 acceptés | 4 / 4 |

Une requête supplémentaire par ligne teste la récurrence sur une valeur hors interpolation. Ces cinq requêtes sont comptées séparément. Le cas auxiliaire à cinq croisements atteint le premier cercle ($n=25 172$), avec contrôle des prolongements et expansion du graphe entier. Le tableau indique les cas soumis à toute l’interpolation.

## Deux contrôles du cercle final

Le vérificateur de géométrie prend uniquement $n$ et la liste des clauses signées. Il vérifie les bornes, les trois positions distinctes, la disjonction de tous les supports et la parité. Sur l’incidence complète, la fenêtre $W_i$ a pour voisins $P_{i-1},P_i,P_{i+1}$, indices modulo $n$. Pour $n$ pair, ce graphe forme le prisme à deux rails alternant positions et fenêtres. Ses $n$ faces latérales sont des quadrilatères. Après insertion des étoiles, le vérificateur suit les permutations de bord des deux faces restantes et contrôle $V-E+F=2$ avec $V=2n+t$, $E=3n+3t$. Il compare aussi ce calcul à la marche explicite de toutes les demi-arêtes au premier pas de chaque source et sur plusieurs autres requêtes.

Un second lecteur en C++ reçoit chaque cercle par un flux comprenant la taille **en unaire** et tous les triplets signés. Il déplie chaque fenêtre et identifie ses trois arêtes avec les deux arêtes de rail et le barreau correspondants, y compris au raccord. À chaque page il parcourt les ports avec une pile pour détecter l’alternance. Ces deux contrôles concordent sur les 1 876 cercles des cinq séries, contrôles supplémentaires compris. Le lecteur a déplié 7 009 076 868 fenêtres. Il accepte les 1 802 cercles corrects et rejette les 74 cercles mutés.

Le premier objet fautif de la mutation est la paire d’implications de la variable $x$, entre les copies d’indices 2 et 5 (indices commençant à zéro). Au premier cercle, $n=240$, leurs supports pairs sont $\{94,208,214\}$ et $\{100,220,226\}$. Les quatre ports $94,100,208,220$ alternent. Ils donnent même un mineur $K_5$ du graphe complet. Réduire les quatre arcs du rail entre ces ports à un cycle de longueur quatre. Les deux chemins par les clauses ajoutent les diagonales. Contracter le rail opposé en un sommet et garder ses quatre barreaux ajoute le cinquième sommet adjacent aux quatre autres. Le défaut est géométrique, et les deux calculs entiers donnent toujours six.

## Extraction exacte et portée du calcul

L’oracle reçoit le cercle final. Il utilise les états de paire pour les fenêtres et des sélecteurs binaires d’inclusion-exclusion pour les clauses. Le calcul par contraction de tenseurs et le compteur par parcours du cercle sont vérifiés sur des mots énumérés directement. Pour les quatre dernières lignes du tableau, tous les comptes d’oracle et toute la somme d’interpolation sont évalués dans les entiers. En particulier, la source contradictoire donne des comptes réels strictement positifs à chaque requête et un compte extrait nul.

Pour $K_{3,3}$, le premier compte d’oracle est calculé intégralement (3 673 bits). Pour l’ensemble des 1 671 coefficients de la somme, le calcul utilise des comptes certifiés modulo 219 602. Voici pourquoi le résultat entier est déterminé sans connaître le dénombrement brut.

1. Les positions d’un port aux écarts 6 et 12 déterminent sa pente $j$ et son indice de groupe $g$ dans $p(d)=1+g+jd\pmod{n(d)}$. Le contrôleur vérifie ces positions et ces signes à **toutes** les requêtes. Les deux indices sont croissants au sens large dans l’ordre déplié. À zéro, on obtient réellement les fenêtres sur les $4v$ groupes.
2. Le contrôleur lit les clauses de constante, impose les deux fenêtres du bloc et reconnaît les paires d’implications dans la formule contractée. Une union des égalités laisse 17 bits libres avant les autres contraintes. Ainsi $0≤A_0≤2^{17}=131 072$. Cette borne est obtenue des cercles, indépendamment du compte de la formule source.
3. $U^{54}=I\pmod{219602}$ par calcul matriciel exact. Les 1 671 cercles donnent neuf réseaux numériques distincts dans cet anneau après réduction des longueurs des arcs. Le contrôleur compare le réseau de chaque cercle avant de réutiliser une contraction. Les neuf résidus sont 30 027, 1 737, 55 333, 213 833, 178 855, 181 455, 109 219, 8 311 et 5. Le premier a aussi été obtenu à partir de l’entier complet.
4. L’annulateur **entier** a pour terme constant $-1$. Sa relation se réduit dans cet anneau sans division. La somme pondérée des 1 671 réponses vaut 5 modulo 219 602 et la requête supplémentaire annule le résidu de la récurrence décalée. Le seul entier de l’intervalle certifié qui convienne est 5. L’énumération séparée des huit affectations donne ensuite le même nombre.

Les entiers complets des 1 670 dernières réponses du grand test ne sont pas développés. L’extraction du compte source est exacte. [Sortie du rejeu](../../07_EXPERIMENTS/RESULTS/CYC-0074-contre-audit-sortie.txt)

## Invariants et bornes générales

| Transformation | Invariant et borne |
|---|---|
| Formule brute vers CNF plane | À chaque disque les bornes alternent, les deux fils se prolongent à l’identique, et les NAND sont fonctionnelles. Les égalités dans une bande conservent la valeur du fil. Le signe reste au bout de la clause. Un nombre constant de segments par incidence et des colonnes et hauteurs privées donnent $O(E^2)$ croisements sans intersection triple, pour $E$ incidences. Taille $O(v_0+m_0+E^2)$ en comptant les variables isolées et les clauses d’origine. |
| CNF plane vers ordre à deux faces | Les arcs auxiliaires empruntent des secteurs consécutifs de la rotation des clauses. Un arbre couvrant par composante a un voisinage en disque. Son bord coupe chaque incidence une fois. Les chemins d’égalités à l’intérieur forcent une valeur par étoile, et les clauses gardent à l’extérieur leurs fils initiaux. Concaténer les composantes conserve les dessins. Pour $m$ incidences distinctes et $v_+$ variables actives, l’augmentation est de $m-v_+$ variables et $2(m-v_+)$ clauses. Le tour a taille linéaire dans la carte. |
| Ordre à deux faces vers cercle | Les occurrences répétées ont des ports privés contigus. Chaque liaison parallèle utilise des ordres locaux opposés. Les quatre groupes traversent des écarts internes pairs et des jonctions unitaires, fermeture comprise. Les étoiles des clauses se placent dans les deux faces du prisme. Avec $v$ blocs et $s$ écarts internes, $n=4v+sd$, et $s$ est linéaire dans la taille de la formule à deux faces. |
| Cercle vers extraction | $U^{18}-19U^{12}+19U^6-I=0$ se vérifie sur les quatre états. Le polynôme de $U^6$ ainsi obtenu se factorise en $(X-1)(X^2-18X+1)$, à racines distinctes. La contraction est multilinéaire dans ses $s$ matrices étirées, donc les seules bases sont $q^e$, $-s≤e≤s$, $q=9+4\sqrt5$. À zéro, les constantes et les fenêtres donnent $(0,a,¬a,1)$. Les lectures extérieures inversées restituent le littéral source. Il y a $2s+1$ appels prédéterminés, $n_{max}=4v+6s(2s+1)$, au plus $n_{max}+1$ bits par réponse et $O((s+1)^2)$ bits par coefficient. Taille unaire totale $O(sv+s^3)$. Le coût de répondre à l’oracle est distinct du coût polynomial de la réduction. |

**Portée.** La chaîne géométrique complète est reproduite depuis une incidence non planaire avec croisement obligatoire, et la généralité repose sur les invariants ci-dessus. Aucune défaillance trouvée pour le constructeur correct. Le contrôle est indépendant de son code, dans le même contexte de contre-audit. Le verdict porte sur la réduction du 74. Les antériorités et un nouvel audit intégral du 73 sont hors du présent examen.

## Reproduction

Depuis la racine du projet, employer Python 3 avec NumPy et un compilateur C++17. Sur ce poste, le Python fourni avec Codex contient NumPy. Le flux unaire est traité en mémoire et le binaire de vérification est compilé dans un répertoire temporaire.

```sh
"$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3" -B -u laboratoire/07_EXPERIMENTS/CYC-0074/contre_audit.py
```

[Orchestration et entrées brutes](../../07_EXPERIMENTS/CYC-0074/contre_audit.py) · [Planarisation et contour](../../07_EXPERIMENTS/CYC-0074/routage_contour.py) · [Contrôles indépendants](../../07_EXPERIMENTS/CYC-0074/controle_incidence.py) · [Lecteur de l’incidence en flux](../../07_EXPERIMENTS/CYC-0074/fenetres_flux.cpp) · [Oracles de comptage](../../07_EXPERIMENTS/CYC-0074/oracle_cercle.py)
