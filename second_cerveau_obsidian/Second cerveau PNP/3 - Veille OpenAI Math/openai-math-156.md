---
aliases:
  - "Famille 156 · Le contre-exemple de Borsuk en dimension neuf et ses triangles"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-156/README.md"
---

# Famille 156 · Le contre-exemple de Borsuk en dimension neuf et ses triangles

Statut — Appui ciblé au comptage du cycle CYC-0035, vérifié sur deux instances.  
Relevé — 2026-11-28  
Mots-clés — diamètre, projecteurs orthogonaux, systèmes de triangles, clauses ternaires, lampes sur un cercle  
Concepts — comptage, borne, restriction, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 30)

## Questions et réponses

**Comment montrer qu’en dimension neuf dix morceaux ne suffisent pas à couvrir un ensemble si chacun doit avoir un diamètre plus petit ?** On représente les droites de l’espace à quatre dimensions par des points d’un compact. Une couverture en dix morceaux donnerait des étiquettes disjointes aux droites perpendiculaires. Les règles imposées aux groupes de trois et quatre étiquettes exigent alors deux prolongements là où un seul est possible.

**Comment un système de triangles garantit-il que tout quadruplet d’étiquettes contient un triangle retenu ?** Dans le système à six étiquettes de la fiche, le lien d’une étiquette est un cycle de longueur cinq. Parmi les trois autres étiquettes du quadruplet, deux sont voisines dans ce cycle.

**À quelle condition le test sur les quadruplets tronque-t-il le comptage des ports actifs ?** Lorsque tout quadruplet contient un triple interdit, aucune affectation valide n’a quatre ports actifs. Un quadruplet non couvert oblige à réexaminer les contributions de poids supérieur.

## En mots simples

On veut partager un ensemble de points de façon que deux points à la distance maximale ne se retrouvent jamais dans le même morceau. Dans l’ensemble construit, ces paires de points correspondent à des droites perpendiculaires. Si dix morceaux suffisaient, les étiquettes de ces morceaux devraient satisfaire plusieurs règles de voisinage. Une même configuration devrait alors se prolonger de deux façons et n’en admettrait qu’une.

## Ce qui a débloqué

- **Familles** — géométrisation, combinatoire
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Une couverture par dix morceaux de diamètre réduit imposerait des règles incompatibles aux supports de leurs poids.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Coder une couverture hypothétique par des poids lisses sur les droites. — ancrage : « Un recouvrement hypothétique donnerait dix poids lisses, positifs ou nuls et de somme un sur chaque droite. »
- **Hypothèse qui rend l’outil applicable** — Le diamètre de chacun des dix morceaux est strictement plus petit que le diamètre du compact. — ancrage : « C’est la marge **stricte** sur les diamètres qui autorise cet épaississement en ouverts. »
- **Forme d’obstacle levé** — Comparer le nombre de prolongements d’une face imposé par la parité et celui permis par les triangles. — ancrage : « En particulier, une face à trois étiquettes devrait se prolonger de deux façons en une face à quatre, alors que les blocs finaux de tailles 3, 2 et 2 lui laissent un seul prolongement. »
- **Ce que l’outil ne donne pas** — Le contre-exemple donne une borne inférieure sur le nombre de morceaux.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le résultat du manuscrit

Peut-on toujours couvrir un ensemble borné de diamètre positif en dimension $d$ avec $d+1$ morceaux, chacun de diamètre strictement inférieur ? M1, unique manuscrit de la famille, donne un compact explicite qui exige **au moins onze morceaux en dimension neuf**. À chaque droite de l’espace réel à quatre dimensions, on associe le projecteur $P_u=uu^{\mathsf T}$, où $u$ est un vecteur unitaire de la droite. Ces matrices symétriques de trace un vivent dans un espace affine de dimension $4\cdot5/2-1=9$. La distance de Frobenius vérifie $\|P_u-P_v\|_F^2=2-2\langle u,v\rangle^2$. Le diamètre vaut donc $\sqrt{2}$ et deux droites perpendiculaires le réalisent. Tout recouvrement du compact par dix sous-ensembles contient au moins un morceau de ce diamètre. Le nombre minimum exact de morceaux plus petits et la plus petite dimension où l’assertion échoue restent ouverts dans M1. Pour chaque entier $d\ge9$, le manuscrit construit aussi un compact de dimension ambiante $d$ qui requiert plus de $d+1$ morceaux. Le témoin de départ comprend toutes les droites, sans liste finie de points en entrée. [M1, p. 2, théorème 1.1 ; p. 4, équation (2.1) ; p. 17, corollaire 7.1]. [Manuscrit du 23 septembre 2026, révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026/paper.pdf)

Un recouvrement hypothétique donnerait dix poids lisses, positifs ou nuls et de somme un sur chaque droite. Les droites orthogonales auraient des ensembles disjoints d’étiquettes de poids positif. C’est la marge **stricte** sur les diamètres qui autorise cet épaississement en ouverts. Pour $k\ge3$ et exactement $k(k+1)/2$ étiquettes, le degré modulo deux d’une extension impaire impose que chaque support maximal ait $k$ étiquettes et que la somme de ces faces ait un bord nul modulo deux. Pour $k=4$, le complément des quatre étiquettes de toute face maximale porte alors un système de triangles sur six étiquettes. Les systèmes voisins sont incompatibles entre eux. En particulier, une face à trois étiquettes devrait se prolonger de deux façons en une face à quatre, alors que les blocs finaux de tailles 3, 2 et 2 lui laissent un seul prolongement. [M1, p. 4–5, lemme 2.4 ; p. 9, théorème 4.3 ; p. 13–16, lemmes 6.1–6.4 et théorème 6.5].

## Le lemme qui sert au laboratoire

**Manuscrit.** Un système sur six étiquettes retient exactement un des deux triples de chaque paire complémentaire et chaque paire d’étiquettes figure dans deux triangles. Il y a dix triangles, puisque les quinze paires fournissent trente incidences et que chaque triangle en reçoit trois. **Tout ensemble de quatre étiquettes contient un triangle retenu.** Pour le voir, fixons une des quatre étiquettes. Les triangles qui la contiennent dessinent un cycle de longueur cinq sur les étiquettes restantes. Parmi les trois autres étiquettes choisies, deux au moins sont voisines dans ce cycle. [M1, p. 12, définition 5.1 et lemmes 5.2–5.3(2)].

**Laboratoire.** Dans CYC-0035, une clause sur trois lampes échoue quand chacune atteint sa valeur interdite. Le cercle a un ordre fourni et interdit trois bits consécutifs égaux, fermeture comprise. Quand chaque port a une valeur interdite cohérente et que **tous** les triples des ports sont des clauses, le cycle compte les mots ayant au plus deux ports à leur valeur interdite. Sur huit ports parmi seize lampes, les 56 clauses donnent 205 modèles. Retirer le triple $(1,3,5)$ donne 209 modèles et fait échouer la reconnaissance du bloc complet. [Démonstration du cycle, § 1 et 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md) · [Prototype des compteurs](../../../laboratoire/07_EXPERIMENTS/CYC-0035/groupes.py)

**Inférence de transfert.** Lisons les triples retenus comme les supports de clauses, les étiquettes comme les ports, et appelons « actifs » les ports à leur valeur interdite. Dès que **tout quadruplet de ports contient un triple retenu**, quatre ports actifs enfreignent forcément une clause. Un mot satisfait donc le bloc exactement quand il a au plus deux ports actifs, ou quand ses ports actifs forment **exactement** un triple absent. Ces cas sont disjoints. Il suffit d’ajouter au compteur de quota du cycle un comptage par triple absent, avec ses trois ports fixés à leur valeur interdite et tous les autres ports du bloc fixés à la valeur opposée. Le lemme 5.3(2) garantit la condition pour les systèmes à six étiquettes. Pour un autre bloc, on peut vérifier directement chacun des $\binom r4$ quadruplets des $r$ ports après lecture et déduplication des clauses. Cette traduction suppose une seule valeur interdite par port dans tout le bloc.

| Contrôle recalculé | Compte avec au plus deux ports actifs | Modèles ajoutés par les triples absents | Contrôle direct du cercle |
|---|---:|---:|---:|
| Témoin de CYC-0035, 55 supports sur huit ports impairs | 205 | 4 pour le seul triple absent | 209 sur 2 206 mots du cercle |
| Système du lemme 5.3, dix supports sur six ports impairs | 100 | 62 pour dix triples absents | 162 sur 324 mots du cercle |

Sur le premier témoin, chacun des 70 quadruplets contient encore au moins trois clauses. Une seule fixation complète des ports explique les quatre modèles supplémentaires. Sur le second, numérotons les ports $1,\ldots,6$ dans l’ordre des positions $1,3,5,7,9,11$ du cercle, avec zéro pour valeur interdite partout. Les triples choisis sont 123, 124, 135, 146, 156, 236, 245, 256, 345 et 346. Sur les 64 réglages de ces ports, le nombre accepté pour chaque poids de 0 à 6 vaut respectivement 1, 6, 15, 10, 0, 0, 0. Les prolongements sur tout le cercle ont été comptés avec leurs multiplicités. Le prototype existant, en mode automatique à budget deux, a pris la voie de fusion et effectué respectivement 219 et 32 appels à son compteur de fixations. La formule ci-dessus emploie respectivement un et dix appels en plus d’un transfert de quota par instance. Ces nombres comparent les appels, sans mesure du temps total.

**Verdict.** Le lemme sur les quadruplets fournit un certificat de comptage pour certains blocs incomplets du cycle 35 et explique ses quatre modèles supplémentaires sur le bloc à 55 clauses. Si quatre ports peuvent être actifs sans contenir de clause, la décomposition demande aussi des termes de poids supérieur. Le résultat sur P contre NP reste ouvert.

**Vérifications et portée.** Lecture du texte paginé de M1, p. 1–18, et contre-lecture sur rendus du PDF à 200 ppp des passages cités p. 2, 4, 9, 12, 16 et 17. Les deux comptes ont été confrontés aux clauses directement sur les $2^{16}$ et $2^{12}$ mots binaires, puis au prototype du laboratoire. L’index Lean officiel répertorie `OAI.BorsukNine.main_theorem` dans `OAI/Geometry/Borsuk/Counterexample.lean`. L’index consulté porte la mention de revue `unchecked` et ne documente ici aucune exécution de compilation constatée. La présente lecture a été réalisée par un seul intervenant, sans compilation locale de Lean ni audit indépendant. [Index officiel de formalisation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026/paper.pdf) et les passages du manuscrit qui reprennent ces travaux. Les numéros de référence sont ceux de chaque texte.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Andriy V. Bondarenko, *On Borsuk’s conjecture for two-distance sets* | 2014 | M1, réf. 2. La preuve du corollaire 1 donne le précédent de l’ajout de points à distance diamétrale pour passer aux dimensions supérieures. | à verser |
| John H. Conway, Ronald H. Hardin et Neil J. A. Sloane, *Packing lines, planes, etc.: Packings in Grassmannian spaces* | 1996 | M1, réf. 4. Le théorème 2 du § 5 fournit la représentation par projecteurs et sa métrique. M1 en fixe la normalisation pour les droites. | à verser |
| Allen Hatcher, *Algebraic Topology* | 2002 | M1, réf. 8. M1 utilise le degré impair, la cohomologie de l’espace projectif et l’identification des homologies simpliciale et singulière aux §§ 3–4. | à verser |
| Allen Hatcher, *Vector bundles and K-theory* | 2017 | M1, réf. 9. La naturalité de la première classe de Stiefel–Whitney, théorème 3.1(a), identifie la classe du revêtement dans l’équation (4.8). | à verser |
| Aicke Hinrichs et Christian Richter, *New sets with large Borsuk numbers* | 2003 | M1, réf. 11. Le lemme 9 fournit la construction d’extension en dimension que le corollaire 7.1 exprime par une seule matrice de Gram. | à verser |
| Gil Kalai, *Some old and new problems in combinatorial geometry I: Around Borsuk’s problem* | 2015 | M1, réf. 14. Le § 2.3 décrit l’image complète des projecteurs de rang un employée comme compact de départ. | à verser |
| John M. Lee, *Introduction to Smooth Manifolds* | 2013 | M1, réf. 15. Les théorèmes 2.23 et 6.10 et le corollaire 5.14 autorisent la partition de l’unité, le choix d’une valeur régulière et le calcul de la dimension de sa fibre. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-156/README.md`](../../../fiches/openai-math-156/README.md)
