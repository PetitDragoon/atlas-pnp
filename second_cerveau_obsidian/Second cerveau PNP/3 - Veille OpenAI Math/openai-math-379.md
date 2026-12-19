---
aliases:
  - "Famille 379 — Géométrie des tenseurs, circuits arithmétiques et tournesols"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-379/README.md"
---

# Famille 379 — Géométrie des tenseurs, circuits arithmétiques et tournesols

Statut — Sept prépublications d’OpenAI, portée Lean documentée, transfert de comptage et contre-exemple vérifiés sur CYC-0003.  
Relevé — 2026-11-28  
Mots-clés — famille 379, tenseur, largeur moyenne, VP, VNP, permanent, cycle hamiltonien, Fourier, Weak ETH, multiplication matricielle, tournesol, CYC-0003  
Concepts — modele, borne, coupure, comptage, transfert, barriere, verification
Repasse — 2026-12-03, GPT (repasse complète, lot 52)

## Questions et réponses

**Comment montrer qu’un calcul doit être grand quand ses différentes parties peuvent couper les variables en deux groupes différents ?** Le deuxième manuscrit place les extrémités des arêtes dans un même espace euclidien. Il attribue ainsi un prix à chaque terme et borne le prix de leur somme, même quand les coupures changent. La comparaison porte sur des polynômes dont les entrées sont des variables indépendantes.

**Sur quelles entrées porte la séparation des classes de Valiant annoncée par M2 ?** Les sommets des chemins, arbres et grilles portent des tables de variables indépendantes. Le polynôme formel somme, sur les états des arêtes, le produit des entrées sélectionnées. Les trois familles séparent successivement formules, programmes de branchement, circuits arithmétiques et VNP sur tout corps.

**Que perd le remplacement d’un tournesol de clauses par son noyau dans la clique à privées ?** Imposer le seul noyau $x_1$ élimine les 185 modèles où $x_1=0$ dans le témoin à quatre publiques, faisant passer le compte de 545 à 360. La contraction garde ces modèles en sommant localement sur chaque bit privé, avec la table de poids $(1,2,2,2)$.

## En mots simples

Pour compter les choix compatibles sur un réseau, on peut écrire une table à chaque sommet et additionner les produits de leurs entrées. On cherche à savoir si un petit calcul peut produire cette somme quand chaque entrée de table varie librement. Chaque partie du calcul peut regrouper les sommets à sa façon, si bien qu’une seule coupure ne suffit pas pour les comparer. En plaçant les sommets dans un même espace, on peut évaluer tous ces regroupements avec un même prix. Si l’on fixe ensuite les tables pour compter les solutions d’un exemple particulier, le compte reste exact, mais le calcul peut devenir plus facile.

## Ce qui a débloqué

- **Familles** — géométrisation, invariants
- **Sphère de départ** — complexité et algorithmes (taille des circuits arithmétiques)
- **Transformation** — M2 place les indices du polynôme dans l’espace euclidien de M1 pour comparer le prix du résultat à celui des termes qu’un petit calcul peut produire.
- **Sphère d’accueil** — géométrie et topologie (géométrie métrique des tenseurs)
- **Outil** — Un point spectral transforme les sommes directes en sommes et les produits tensoriels en produits. Sa valeur ne peut pas augmenter sous une application linéaire locale. — ancrage : « Le point spectral sous-jacent s’additionne sur les sommes directes, se multiplie sur les produits tensoriels et décroît au sens large sous les applications linéaires locales. »
- **Hypothèse qui rend l’outil applicable** — Chaque entrée de table possède sa propre variable dans le polynôme formel. — ancrage : « Le théorème 7.1 de M2 porte sur un polynôme où chaque entrée de chaque table dispose de sa propre indéterminée. »
- **Forme d’obstacle levé** — Il fallait comparer tous les termes d’une somme alors que le partage des variables pouvait changer à chaque terme. — ancrage : « Le prix commun de M1 permet de comparer des termes de faible rang dont la coupure varie d’un terme à l’autre. »
- **Ce que l’outil ne donne pas** — La borne sur un polynôme formel ne se transporte pas automatiquement au compte obtenu après substitution ni à la décision booléenne.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Travaux antérieurs employés

Liste établie d’après les bibliographies des sept manuscrits M1 à M7 et les passages qui citent ces travaux dans les arguments. Le [relevé complet](../../../laboratoire/02_LITERATURE/tenseurs-circuits-tournesols-travaux-anterieurs.md) réunit 124 travaux distincts et indique, pour chaque emploi, le manuscrit, la référence et la page. [M1, p. 84–86](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf#page=84) · [M2, p. 19–21](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf#page=19) · [M3, p. 76–80](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf#page=76) · [M4, p. 39–41](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf#page=39) · [M5, p. 40–43](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/paper.pdf#page=40) · [M6, p. 108–111](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf#page=108) · [M7, p. 35–36](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf#page=35)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Volker Strassen, *The asymptotic spectrum of tensors* | 1988 | M1, réf. 37, p. 1 et 9. Donne les règles d’un point spectral et transforme une inégalité stricte en restriction de puissances tensorielles. | à verser |
| Kirill Khoruzhii, *Crossing decomposition for subquadratic noncommutative circuits* | 2026 | M1, réf. 17, p. 16. Donne une construction entière des deux factorisations du croisement. | à verser |
| OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* | 2026 | M2, réf. 23, p. 6. Donne un même prix euclidien pour comparer les rangs de termes portant sur des coupures différentes. | [[3 - Veille OpenAI Math/openai-math-379\|Famille 379]] |
| Leslie G. Valiant, *Completeness classes in algebra* | 1979 | M3, réf. 55, p. 2 et 13–14. Transporte les bornes par projections algébriques aux polynômes complets, avec la restriction de caractéristique du permanent. | à verser |
| Wassily Hoeffding, *Probability inequalities for sums of bounded random variables* | 1963 | M4, réf. 27, p. 16. Borne la fraction des lignes dont la somme sort de la fenêtre conservée à chaque fréquence. | à verser |
| David Harvey et Joris van der Hoeven, *Integer multiplication is at least as hard as matrix transposition* | 2025 | M5, réf. 29, p. 39. Ramène la transposition d’une matrice de bits à la multiplication à une longueur prescrite. | à verser |
| Alimzhan Amanov, Maxim van den Berg et Jeroen Zuiddam, *Multiplying matrices via polynomials: exposition and barriers* | 2026 | M6, réf. 5, p. 9–10. Fournit le majorant neuf quarts sur tout corps et le cas rectangulaire de demi-largeur. | [[3 - Veille OpenAI Math/openai-math-107\|Passage de la famille 107]] |
| Noga Alon, Amir Shpilka et Christopher Umans, *On sunflowers and matrix multiplication* | 2013 | M7, réf. 3, p. 5. Passe des ensembles aux mots en ne conservant que les ensembles transversaux à une partition. | à verser |

## Résultat

**[Résultat de la lecture]** La famille établit, selon ses auteurs, une séparation de classes de **polynômes formels** sur tout corps. Pour le laboratoire, elle apporte aussi une façon de représenter un compte par une somme sur les états des arêtes d’un graphe. Sur la clique à variables privées de CYC-0003, cette représentation restitue exactement le compte. Une autre idée suggérée par la famille, remplacer des clauses en tournesol par leur intersection, perd 185 des 545 modèles dès quatre sommets. Les sept manuscrits portent la date du 24 novembre 2026. Les références fixent la révision commune à **3344da59991ed94f9ba711217b29c1d760badfa6**. [Catalogue de la famille][catalogue] · [Énoncé de CYC-0003](../../../laboratoire/01_PROBLEM/cycle-0003/spec.md)

## Les sept manuscrits et leurs hypothèses

1. **[M1, p. 1–3, théorème 1.1 et figure 1] Géométrie des tenseurs.** Un fil permet à deux sites de porter le même indice. Sur tout corps, pour des sites placés dans un espace de Hilbert réel, le manuscrit construit un prix $H$. Le tenseur $\Delta_S(q)$ qui partage une valeur parmi $q\geq1$ entre les sites d’un ensemble fini non vide $S$ coûte $H(\Delta_S(q))=W(S)\log_2 q$. Ici $W(S)$ est la largeur moyenne de l’enveloppe convexe, normalisée pour donner sa longueur à un segment. Un bit partagé par les trois sommets d’un triangle coûte la moitié du périmètre. Trois bits indépendants, un sur chaque côté, coûtent le périmètre entier. Le point spectral sous-jacent s’additionne sur les sommes directes, se multiplie sur les produits tensoriels et décroît au sens large sous les applications linéaires locales. Ces propriétés permettent de comparer un tenseur au réseau qui l’alimente. [*Euclidean geometry in the asymptotic spectrum of tensors*][m1]

2. **[M2, p. 2–4, théorème 1.1 et équation (1.1)] Hiérarchie de Valiant.** Sur un graphe fini sans boucle, chaque arête reçoit l’un de $q$ états. Chaque sommet a une table de variables indépendantes indexée par les états de ses arêtes incidentes. Pour chaque étiquetage, on multiplie les entrées sélectionnées, puis on somme sur tous les étiquetages. Avec $q=n$, les chemins à $n$ sommets, les arbres binaires complets à $\lfloor\log_2(2n)\rfloor$ niveaux et les grilles $n\times n$ séparent, dans cet ordre, $\mathrm{VF}_F\subsetneq\mathrm{VBP}_F\subsetneq\mathrm{VP}_F\subsetneq\mathrm{VNP}_F$ sur tout corps $F$. VF utilise des formules, VBP des programmes de branchement algébriques, VP des circuits arithmétiques, VNP des sommes de vérificateurs VP sur des témoins binaires. Le degré et le nombre de variables croissent polynomialement. Les minorants respectifs sont $n^{\Omega(\log\log n)}$ pour les formules sur les chemins, $n^{\Omega(\sqrt{\log\log n})}$ pour les programmes de branchement sur les arbres, et $n^{\Omega((\log n)^{1/12})}$ pour les circuits sur les grilles. Ils autorisent même une limite algébrique sur la composante du degré visé. Le prix commun de M1 permet de comparer des termes de faible rang dont la coupure varie d’un terme à l’autre. [*Paths, trees and grids separate Valiant’s hierarchy*][m2]

3. **[M3, p. 1–3, théorème 1.1 et §1.1–1.3] Cycle hamiltonien et permanent.** Le premier polynôme somme les poids des permutations à un seul cycle, le second ceux de toutes les permutations. Le manuscrit minore la taille des circuits arithmétiques pour le premier en toute caractéristique, et pour le permanent en caractéristique différente de deux. En caractéristique deux, les signes disparaissent et le permanent coïncide avec le déterminant. Pour chaque caractéristique et toute dimension $N$ assez grande, la borne est $\exp(c(\log N)^2/(\log\log N)^2)$, avec $c>0$ absolu et un seuil dépendant seulement de la caractéristique. Elle vaut même en prenant la clôture de Zariski des composantes de degré $N$ des sorties. La précision qui gouverne l’interprétation booléenne figure p. 2, « We work with formal polynomials, including over finite fields. » [*Circuit lower bounds for Hamiltonian cycle and the permanent*][m3]

4. **[M4, p. 1–4, théorème 1.1, et p. 38, corollaire 8.2] Transformées de Fourier.** On calcule simultanément $J\geq1$ transformées directes ou inverses sur des groupes abéliens finis d’un même ordre $N\geq2$. Le corps doit rendre $N$ inversible et contenir une racine primitive de l’unité de l’ordre de l’exposant de chaque groupe. Une porte forme une combinaison linéaire pondérée de deux valeurs. Le minorant est $cJN\sqrt{\log N}$ et le majorant $C_\varepsilon JN(1+\log N)^{1/2+\varepsilon}$ pour tout $\varepsilon>0$, même si les portes mélangent les entrées des différents groupes. La question du majorant avec $\varepsilon=0$ reste ouverte. Pour les produits de polynômes formels de longueur $n$, l’exposant logarithmique annoncé est également $1/2$, sur tout corps, dans le modèle arithmétique sans division. [*The logarithmic exponent of finite Fourier transforms*][m4]

5. **[M5, p. 1–2, théorèmes 1.1–1.2, et p. 30–31, corollaires 6.1–6.2] Multiplication sur rubans.** Une même machine de Turing déterministe à plusieurs rubans écrit le produit entier de deux opérandes de $n$ bits en temps $n(1+\log n)^{1/2+o(1)}$ et visite $O(n)$ cases. Seul le minorant de pire cas $\Omega(n\sqrt{\log n})$, à chaque longueur assez grande, suppose **Weak ETH en nombre de variables**. Cette hypothèse exclut pour 3-SAT un temps $2^{O(v^{1-\delta})}L^{O(1)}$ pour une constante $0<\delta<1$, avec $v$ variables et $L$ bits d’entrée. Le manuscrit étend le majorant et le minorant conditionnel à la division exacte et à la racine carrée entière. **[Inférence]** Le majorant sous-exponentiel de la famille 378, dont l’exposant à largeur fixée est en $O(v\log\log v/\sqrt{\log v})$, ne donne pas l’économie en puissance fixe de $v$ que cette hypothèse exclut. [*The logarithmic exponent of integer multiplication on tapes*][m5] · [[3 - Veille OpenAI Math/openai-math-378|Fiche de la famille 378]]

6. **[M6, p. 1–3, théorème 1.1 et corollaire 1.2] Multiplication matricielle.** Sur tout corps $F$, le manuscrit établit $\omega_F=9/4$ pour le produit de deux matrices carrées en opérations arithmétiques formelles. À chaque côté $n\geq2$, il annonce au moins $\lceil n^{9/4}/2\rceil$ portes de multiplication ou de division non scalaires. L’exposant est un infimum, avec un majorant $O_{F,\varepsilon}(n^{9/4+\varepsilon})$ pour chaque $\varepsilon>0$. La preuve procède par contradiction. Une économie d’exposant permettrait de comprimer des réseaux au point de violer une borne sur le test d’absence de doublons dans des listes indépendantes. Le nombre d’opérations du corps et la durée binaire sur rubans de M5 sont deux mesures différentes. [*The matrix multiplication exponent is nine fourths*][m6]

7. **[M7, p. 1–3, théorème 1.1 et figure 1] Tournesols.** Un tournesol à $r$ pétales est constitué de $r$ ensembles distincts dont toutes les intersections deux à deux coïncident. Pour chaque $r\geq3$ fixé, une famille de plus de $B_r^k$ ensembles distincts de taille au plus $k\geq1$ en contient un. La base est indépendante de $k$ et de l’univers. On peut prendre $B_r=2^{C H^4 L^{5/2}}$, avec $H=\log_2(2r)$, $L=\log_2(2H)$ et $C$ absolue. Le passage aux mots fait apparaître la contrainte décisive. Dans un tournesol transversal, chaque colonne est constante ou porte des symboles tous distincts. Si la famille est sans tournesol, ne conserver que les tuples admissibles à chaque colonne isole les mots répétés. Leur nombre se contrôle par le prix du label partagé de M1. La question d’une base optimale en $O(r)$ reste ouverte. [*An exponential bound for sunflowers*][m7]

## Étendue des résultats signalés dans Lean

**[Notice du dépôt]** Pour M1, la construction est formalisée en dimension euclidienne finie. L’extension à tout espace de Hilbert reste dans le manuscrit. Pour M2, la notice donne les trois inclusions strictes et l’impossibilité de circuits de bord de taille polynomiale sur les grilles. Elle laisse ouvert dans Lean le minorant explicite de la grille. Pour M3, elle donne la croissance superpolynomiale des circuits exacts, avec l’exception du permanent en caractéristique deux. La borne quantitative sur la composante de degré $N$ reste à formaliser. [Notice, géométrie et bornes de circuits][lean] · [Déclaration démontrée pour VP et VNP][vp]

**[Notice du dépôt]** Pour M4, les bornes de Fourier sont couvertes, y compris en lots. Pour la multiplication polynomiale, la notice donne le majorant et laisse le minorant ouvert dans Lean même pour un seul produit. Pour M5, elle couvre le majorant de multiplication et le minorant sous Weak ETH, jusqu’aux bits de poids faible, et laisse la division et la racine carrée à formaliser. Pour M6, l’exposant carré $9/4$ est couvert. La borne sur les portes non scalaires à chaque taille reste dans le texte. Pour M7, la déclaration porte sur les familles d’ensembles tous de taille $k$ et garantit une base existentielle dépendant de $r$. Le manuscrit explique p. 1 comment compléter les ensembles plus petits avec des éléments privés. La notice ne donne pas la dépendance quantitative de $B_r$ en $r$. [Notice, portée par manuscrit][lean] · [Déclaration démontrée sur les tournesols][tournesol]

## Test de transfert sur la clique à variables privées

**[Source locale]** Dans CYC-0003, $F_n$ contient pour chaque paire $i<j$ la clause $(x_i\lor x_j\lor y_{ij})$, où $y_{ij}$ est privée. La largeur minimale des tables explicites croît avec $n$, tandis que le compte exact se calcule en temps polynomial sur cette famille par regroupement selon le nombre de $x_i$ nuls. C’est donc une épreuve où une méthode peut rencontrer une grande largeur et où l’on connaît indépendamment la bonne réponse. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0003/spec.md) · [[1 - Fiches de fond/24-comptage-clique-privee|Preuve du comptage par symétrie]]

**[Inférence testée à partir de M2]** Subdivisons chaque arête de la clique par un sommet représentant sa clause et donnons deux états à chaque fil du graphe obtenu. Au sommet $i$, la table vaut 1 si tous les fils incidents ont le même bit $x_i$, et 0 sinon. Au sommet de la clause, sommer d’abord sur $y_{ij}$ donne la table $(1,2,2,2)$ dans l’ordre $(00,01,10,11)$. En effet, la paire $00$ force $y_{ij}=1$ et chaque autre paire laisse deux choix. La somme d’états de M2, calculée ici sur les rationnels, vaut donc $\#F_n$. Cette spécialisation fixe toutes les entrées de table. Le théorème 7.1 de M2 porte sur un polynôme où chaque entrée de chaque table dispose de sa propre indéterminée. Une borne inférieure pour ce polynôme peut disparaître après substitution. [M2, équation (1.1) p. 2 et théorème 7.1 p. 16][m2]

| Vérification exhaustive | Triangle $n=3$ | Clique $n=4$ |
|---|---:|---:|
| Affectations booléennes de la formule examinées | 64 | 1 024 |
| Étiquetages du graphe subdivisé examinés | 64 | 4 096 |
| Modèles par évaluation directe des clauses | 45 | 545 |
| Somme des produits des tables après substitution | 45 | 545 |
| Compte par la formule de symétrie du cycle | 45 | 545 |

**[M2, p. 16, théorème 7.1]** La classification précise où intervient cette liberté des tables. Une même borne polynomiale en nombre de sommets plus nombre d’états, valable sur toute une famille de graphes et pour tout $q\geq2$, existe pour les circuits si et seulement si la largeur arborescente et le degré maximal sont bornés. Pour les programmes de branchement, le critère est la largeur de coupe minimale sur les ordres de sommets. Pour les formules, c’est la bornitude simultanée du degré maximal et de la taille de la plus grande composante connexe. Dans le test, toutes les tables d’égalité sont fixées, quelle que soit leur arité. [Classification des sommes d’états][m2]

**[Contre-épreuve à partir de M7]** Dans $F_4$, les trois clauses incidentes au sommet 1 ont pour unique intersection deux à deux $\{x_1\}$. Remplaçons ces trois clauses par la clause unitaire $(x_1)$ en conservant les dix variables déclarées. Les 1 024 affectations donnent **360 modèles après remplacement**, exactement les modèles initiaux où $x_1=1$. Les **185 autres** satisfaisaient les pétales avec $x_1=0$. Avec la clause extérieure $(\neg x_1)$, la formule initiale admet donc 185 modèles et la formule modifiée est insatisfaisable. Ce témoin utilise un tournesol donné explicitement, sans supposer atteint le seuil asymptotique de M7. [M7, définition p. 1][m7] · [Générateur et oracle du cycle](../../../laboratoire/07_EXPERIMENTS/clique_privee.py)

Le contrôle du remplacement se reproduit depuis la racine du projet. Le premier bit du masque représente $x_1$. Les variables des pétales restent déclarées dans les deux comptes.

~~~python
from runpy import run_path

oracle = run_path("laboratoire/07_EXPERIMENTS/clique_privee.py")
clauses = oracle["clauses_clique"](4)
apres = [1] + [clause for clause in clauses if not (clause & 1)]
for formule in (clauses, apres):
    modeles = [a for a in range(1 << 10) if all(a & c for c in formule)]
    print(len(modeles), sum((a & 1) == 0 for a in modeles))
# 545 185
# 360 0
~~~

**[Verdict]** Retenir l’identité de contraction pondérée pour le comptage. Écarter le remplacement d’un tournesol par son noyau comme règle générale de simplification de SAT. Le premier transfert conserve toutes les multiplicités. Le second exigerait une condition sur le contexte qui préserve la branche où le noyau est faux. Pour tirer de M2 ou M3 une séparation booléenne, il resterait à transporter le minorant sur les polynômes formels à un problème de décision de NP et à tous les algorithmes polynomiaux censés le résoudre. Le test n’apporte pas ce passage. [Objectif du laboratoire](../../../laboratoire/01_PROBLEM/PROBLEM_SPEC.md)

**[Contrôles effectués]** Les sept tailles en octets et les sept empreintes d’objet des PDF ont été comparées au catalogue. Les repères d’extraction forment sept suites sans lacune de 86, 21, 80, 41, 43, 111 et 36 pages, soit 418 pages. La lecture ciblée a confronté les résultats aux définitions, aux restrictions de modèle et à la notice Lean. Les formules centrales ont été relues sur des agrandissements de rendus à 200 ppp de M1 p. 2, M2 p. 2, M3 p. 1, M4 p. 1, M5 p. 1, M6 p. 2 et M7 p. 1–2. Les deux déclarations Lean liées ci-dessus ont été lues, sans recompilation locale. Pour le tableau, deux boucles exhaustives indépendantes ont parcouru respectivement les affectations de la CNF et les étiquetages binaires des fils. La seconde annule les configurations qui violent une égalité, puis multiplie les poids des clauses. La commande `python3 -B laboratoire/07_EXPERIMENTS/clique_privee.py` a aussi reproduit les comptes antérieurs jusqu’à $n=6$. La vérification porte sur ces contrôles et sur les énoncés cités. Les démonstrations complètes des sept manuscrits n’ont pas fait l’objet d’un audit indépendant. [Catalogue local et empreintes](../../../laboratoire/02_LITERATURE/openai-math/catalogue.json) · [Résultats antérieurs du cycle](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0003-experience.md)

[catalogue]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/CONTENTS.md?plain=1#L9170-L9233
[m1]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf
[m2]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf
[m3]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf
[m4]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf
[m5]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/paper.pdf
[m6]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf
[m7]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf
[lean]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/379.md
[vp]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Computability/VPVNP/ClassSeparation.lean
[tournesol]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Combinatorics/Sunflower/FixedBase.lean

## Liaisons

- résout : [[1 - Fiches de fond/24-comptage-clique-privee|Comment compter les mêmes solutions sans écrire la table ?]] (retrouve par contraction le compte de la clique et teste le remplacement des clauses en tournesol de)
- précise : [[1 - Fiches de fond/12-vp-vnp|Séparer VP et VNP, puis comprendre le passage au booléen]] (précise les énoncés et la portée formelle de la séparation présentée dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-379/README.md`](../../../fiches/openai-math-379/README.md)
