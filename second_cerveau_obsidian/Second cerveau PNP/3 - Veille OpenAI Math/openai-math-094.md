---
aliases:
  - "Famille 094 · Réduire la dimension en préservant les distances dans un espace \\(L_p\\)"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-094/README.md"
---

# Famille 094 · Réduire la dimension en préservant les distances dans un espace \(L_p\)

Statut — Appui ciblé à CYC-0032 pour retrouver le graphe des recouvrements et délimiter l’information qu’il conserve.  
Relevé — 2026-11-28  
Mots-clés — géométrie des distances, dimension sous-polynomiale, défaut du parallélogramme, indicatrices, cercle signé  
Concepts — compression, borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 24)

## Questions et réponses

**Combien de coordonnées suffisent pour garder toutes les distances entre des points si l’on autorise une petite déformation fixe ?** Pour un exposant fixé strictement entre un et l’infini et distinct de deux, toute distorsion fixée supérieure à un permet une dimension qui croît moins vite que toute puissance positive du nombre de points. Si les distances doivent être exactes à l’échelle près, certains ensembles exigent au contraire un nombre quadratique de coordonnées.

**Quel défaut métrique détecte que deux indicatrices de violations ont des supports disjoints ?** Pour p différent de deux, l’annulation du défaut du parallélogramme dans l’espace Lp caractérise les supports disjoints. Appliqué aux indicatrices des règles, le test reconstitue leur graphe de recouvrements.

**Peut-on distinguer les deux formules à six lampes en conservant toutes ces distances ?** Les 136 distances du test coïncident. L’intersection triple change et un seul des deux montages admet le mot 001001 comme modèle.

## En mots simples

On voudrait décrire un ensemble de points avec moins de nombres tout en gardant les distances entre chaque paire. Si l’on exige une copie exacte, des lignes et des colonnes qui se croisent peuvent forcer une coordonnée différente pour chaque croisement. Une petite erreur permise change la question. On commence par contrôler les erreurs moyennes pour chaque manière de donner des poids aux paires. On en déduit un choix commun de coordonnées qui respecte toutes les distances à la précision demandée.

## Ce qui a débloqué

- **Familles** — approximation, probabilités
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Remplacer le contrôle simultané des distances par des estimations de moments pour chaque pondération des paires, puis échantillonner une loi commune.
- **Sphère d’accueil** — probabilités, optimisation
- **Outil** — Séparer des ensembles convexes pour obtenir une loi qui contrôle chaque paire et en tirer les coordonnées. — ancrage : « Une séparation convexe donne alors une loi convenant simultanément à toutes les paires, dont on échantillonne les coordonnées. »
- **Hypothèse qui rend l’outil applicable** — Pour chaque pondération strictement positive, la valeur cible et la borne d’amplitude doivent rester les mêmes. — ancrage : « Pour chaque pondération strictement positive des paires, elle contrôle l’erreur moyenne des moments d’ordre \(p\), avec une même valeur cible et une même borne d’amplitude pour toutes les pondérations. »
- **Forme d’obstacle levé** — Il fallait obtenir une seule représentation approchée qui respecte toutes les paires malgré le passage par des garanties moyennes. — ancrage : « Une séparation convexe donne alors une loi convenant simultanément à toutes les paires, dont on échantillonne les coordonnées. »
- **Ce que l’outil ne donne pas** — La preuve donne l’existence des images à distorsion fixée. Elle ne chiffre ni le coût de leur construction ni le comportement uniforme près de l’isométrie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat du manuscrit

Combien de coordonnées réelles faut-il pour reproduire les distances entre \(n\) points si l’on tolère une petite déformation ? Dans l’unique manuscrit, OpenAI fixe un exposant réel \(1<p<\infty\) et impose le même exposant dans l’espace d’arrivée \(\ell_p^d\). Pour tout ensemble de \(n\) points distincts \(x_i\) d’un espace réel \(L_p\), on cherche des images \(y_i\) et une seule échelle \(s>0\) telles que, pour chaque paire, \(s\|x_i-x_j\|_p\leq\|y_i-y_j\|_p\leq Ds\|x_i-x_j\|_p\). La dimension minimale qui convient à tous ces ensembles est \(d_p(n,D)\). Le paramètre \(n\) compte les points, quelle que soit la dimension de départ. [M1, p. 1, (1.1)]

Pour \(p\ne2\) fixé, pour chaque distorsion \(D>1\) fixée, il existe une constante \(C_{p,D}\) telle que, pour tout entier \(n\ge2\),

$$
\frac{\log n}{\log(1+2D)}
\le d_p(n,D)\le
\exp\!\bigl(C_{p,D}(\log n)^{\gamma(p)}\bigr),
\qquad
\gamma(p)=
\begin{cases}
2-p & (1<p<2),\\
1-2/p & (2<p<\infty).
\end{cases}
$$

La borne supérieure croît plus lentement que \(n^\varepsilon\) pour chaque \(\varepsilon>0\). Si l’on exige des distances exactes à l’échelle près, la dimension du pire cas devient quadratique : \(\lfloor(n-1)/4\rfloor^2\le d_p(n,1)\le\binom n2\) pour \(n\ge9\). Le cas \(p=2,\ D>1\) relève de la borne classique \(O_D(\log n)\). Les images peuvent dépendre de l’ensemble et le plongement peut être non linéaire. Le manuscrit établit une existence, sans coût de construction garanti ni estimation uniforme quand \(D\) tend vers 1. [M1, p. 1–2, théorème 1.1 et commentaire] [Prépublication du 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Subpolynomial-dimension-reduction-in-Lp-September-23-2026/paper.pdf)

La preuve de la borne approchée construit des coordonnées aléatoires. Pour chaque pondération strictement positive des paires, elle contrôle l’erreur moyenne des moments d’ordre \(p\), avec une même valeur cible et une même borne d’amplitude pour toutes les pondérations. Une séparation convexe donne alors une loi convenant simultanément à toutes les paires, dont on échantillonne les coordonnées. La preuve de la borne exacte utilise un autre mécanisme : pour \(p\ne2\), le défaut du parallélogramme est nul exactement quand les deux vecteurs ont des supports disjoints. Sur une grille de \(k\) lignes et \(k\) colonnes, chaque ligne rencontre chaque colonne et deux lignes distinctes sont disjointes, de même pour les colonnes. En incluant l’origine et les opposés des indicatrices, la preuve force toute image isométrique des \(4k+1\) points à conserver ces incidences, ce qui exige au moins \(k^2\) coordonnées. [M1, p. 4–5, lemme 3.1 et preuve ; p. 15, § 8.3, (8.1)–(8.2)]

## Faits du laboratoire

Au cycle 32, \(E_i\) est l’ensemble des mots autorisés par le cercle de base qui violent la clause supplémentaire \(i\). Le graphe relie \(i\) à \(j\) lorsque \(E_i\cap E_j\) contient un mot. Deux formules à six lampes, U et S, ont chacune huit événements sur les vingt mots du cercle. Toutes les tailles simples et doubles coïncident. Le graphe a un seul triangle, sur les clauses 6, 7 et 8. Son intersection triple contient le mot \(\mathtt{001101}\) dans U et est vide dans S. L’inclusion-exclusion donne zéro modèle pour U et un pour S. [Démonstration et données des deux formules, § 3–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md) · [Rapport du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

## Transfert éprouvé sur les deux formules

Prenons \(p=3\) et un axe par mot du cercle. Le vecteur \(u_i=\mathbf1_{E_i}\) vaut 1 sur les mots qui violent la clause \(i\). Le défaut employé en (8.1) prend alors une valeur entière précise :

$$
\|u_i+u_j\|_3^3+\|u_i-u_j\|_3^3
-2\|u_i\|_3^3-2\|u_j\|_3^3=4|E_i\cap E_j|.
$$

En effet, une coordonnée commune contribue \(2^3-2-2=4\) et toute autre contribue zéro. Ainsi, les distances exactes entre \(0\) et les indicatrices munies de leurs opposés suffisent à reconstruire le graphe. Le recalcul donne un défaut de 16 sur la paire \((1,5)\), de 8 sur \((3,7)\) et de 4 sur \((2,7),(6,7),(6,8),(7,8)\). Les autres paires ont un défaut nul. Les **136 distances** entre les 17 points étiquetés \(0,\pm u_1,\ldots,\pm u_8\) coïncident d’une formule à l’autre. Le choix d’une représentation plus compacte à partir de cette seule matrice laisse donc la même ambiguïté.

On peut vérifier ce qui manque en mesurant une quantité de plus sur les vecteurs d’origine. En développant le cube coordonnée par coordonnée, \(\|u_6+u_7+u_8\|_3^3\) vaut la somme des trois tailles simples, plus six fois la somme des trois tailles doubles, plus six fois la taille triple. Les deux premières contributions valent \(9+6\times3=27\) dans les deux formules. Le cube vaut **33 dans U et 27 dans S**, ce qui retrouve exactement le compte triple 1 ou 0. Former cette somme requiert les indicatrices sur un même ensemble de mots, ou une mesure équivalente du triple. Le théorème de plongement ne fournit pas l’image d’une somme à partir des trois images. Le cycle calcule déjà le triple directement à partir des clauses, sans énumérer tous les mots. [Compteur et certificat du cycle, § 1 et 3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Verdict.** Le critère exact de supports de M1 restitue le graphe utilisé par CYC-0032 et explique pourquoi même sa représentation par toutes ces distances exactes laisse subsister deux verdicts. Aucun gain de calcul pour la requête triple ni changement de portée du cycle n’est établi.

## Contrôles et limites

Lecture du PDF et de son texte paginé, avec vérification sur l’image des pages 1 et 15 des exposants, du seuil \(n\ge9\), du facteur \(2^p-4\) et du sens de l’équivalence (8.1). Une énumération locale des 64 mots de six bits à partir des clauses du § 4 a retrouvé les 20 mots du cercle, comparé les 136 distances au cube, calculé les deux moments triples et retrouvé \(\mathtt{001001}\) comme unique modèle de S. Ce contrôle fini et la contre-lecture ont été réalisés par le même lecteur. La démonstration probabiliste complète n’a pas fait l’objet d’un audit indépendant dans cette fiche. L’index officiel associe le manuscrit à la déclaration Lean \(\texttt{OAI.SubpolynomialLp.source_main}\) dans \(\texttt{OAI/Analysis/LpDimension/Main.lean}\). Seule cette référence a été contrôlée, sans inspection d’un reçu de compilation ni reproduction locale.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 17–19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Subpolynomial-dimension-reduction-in-Lp-September-23-2026/paper.pdf#page=17) et les passages de preuve ou d’application où les travaux interviennent. Les numéros entre crochets renvoient à la bibliographie du manuscrit indiqué.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Keith Ball, *Isometric embedding in ℓp-spaces* | 1990 | M1 [1] · Lemme 2.1. Le cône des matrices de distances fournit la borne supérieure exacte en nombre de coordonnées. | à verser |
| R. Tyrrell Rockafellar, *Convex Analysis* | 1970 | M1 [20] · Lemmes 2.1 et 3.1. La séparation convexe et la représentation par une combinaison finie donnent les coordonnées exactes, puis la loi commune aux paires. | à verser |
| Gilles Pisier, *Remarques sur un résultat non publié de B. Maurey* | 1981 | M1 [19] · §1 et lemme 3.1. L’échantillonnage empirique transforme une loi sur des coordonnées en un nombre fini de coordonnées. | à verser |
| Alexandros Eskenazis, *ε-isometric dimension reduction for incompressible subsets of ℓp* | 2024 | M1 [6] · §1, p. 3. Le travail antérieur applique l’échantillonnage aux matrices de distances avec une erreur additive. M1 construit le contrôle relatif nécessaire ici. | à verser |
| Wassily Hoeffding, *Probability inequalities for sums of bounded random variables* | 1963 | M1 [9] · Lemme 3.1, p. 5. Une borne de concentration pour des sommes bornées contrôle l’échantillonnage simultané des paires. M1 en démontre la version utilisée. | à verser |
| Ori Gurel-Gurevich, Asaf Nachmias et Sushant Sachdeva, *A Tight Bound on Localization of Electrical Flows* | 2026 | M1 [7] · Lemme 4.1 et annexe A. Le contrôle de localisation des courants est repris avec sa preuve par noyau de chaleur et entropie, puis pondéré. | à verser |
| Allen Hatcher, *Algebraic Topology* | 2002 | M1 [8] · §4, p. 6. Le point fixe du corollaire 2.15 fournit la pondération simultanée. | à verser |
| Rick Durrett, *Probability: Theory and Examples* | 2019 | M1 [5] · P. 8 et annexe B. L’unicité des fonctions caractéristiques identifie les lois marginales. Les résultats de convergence justifient le passage aux moments tronqués. | à verser |
| Piotr Indyk, *Stable distributions, pseudorandom generators, embeddings, and data stream computation* | 2006 | M1 [10] · §§1 et 6. Les projections stables sont l’antécédent de la construction pour les exposants inférieurs à deux. M1 en établit la troncature. | à verser |
| Haskell P. Rosenthal, *On the subspaces of Lp (p>2) spanned by sequences of independent random variables* | 1970 | M1 [21] · §7 et annexe B. La comparaison des moments de sommes indépendantes guide le majorant pour les exposants supérieurs à deux. | à verser |
| Iosif Pinelis, *Exact Rosenthal-type bounds* | 2015 | M1 [18] · §1 et annexe B. Les bornes fines de type Rosenthal précèdent la version à coefficient dominant proche de un, établie dans l’annexe. | à verser |
| John Lamperti, *On the isometries of certain function-spaces* | 1958 | M1 [12] · §8.3. Le cas d’égalité pour le défaut du parallélogramme caractérise les supports disjoints et force la dimension de la grille isométrique. | à verser |
| William B. Johnson et Joram Lindenstrauss, *Extensions of Lipschitz mappings into a Hilbert space* | 1984 | M1 [11] · §1, p. 1. Le lemme 1 fournit séparément le cas classique de l’exposant deux cité dans la fiche. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-094/README.md`](../../../fiches/openai-math-094/README.md)
