---
aliases:
  - "Famille 113 · Compter les couplages parfaits et borner leur entropie"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-113/README.md"
---

# Famille 113 · Compter les couplages parfaits et borner leur entropie

Statut — Lecture ciblée de deux prépublications d’OpenAI du 23 septembre 2026  
Relevé — 2026-11-28  
Mots-clés — couplage parfait, comptage approché, entropie, degrés prescrits, glace Ih  
Concepts — comptage, borne, decision, restriction, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 26)

## Questions et réponses

**Comment estimer le nombre de manières de couvrir chaque sommet exactement une fois, même si le graphe contient des cycles impairs ?** Le premier manuscrit part du graphe complet et réduit progressivement le poids des arêtes à retirer. Il estime les rapports entre étapes pour obtenir une approximation relative du nombre de couplages parfaits, avec un test exact du zéro. Le second encadre l’entropie lorsque les probabilités de présence des arêtes sont fixées et réalisables.

**Comment réduire le comptage des orientations de glace sous observations à un problème de degrés prescrits ?** On sélectionne les liaisons orientées de A vers B. À chaque site le degré résiduel vaut deux moins les liaisons de ce sens déjà imposées. Tout choix de degrés prescrits détermine une seule orientation complète.

**Pourquoi compter les couplages entre clauses et blocs ne compte-t-il pas directement les mots du cercle ?** Sur six lampes et une clause positive en 1,3,5, la clause peut choisir trois blocs. Le nombre de mots est pourtant 19, car le réglage 111 a un prolongement et chacun des six réglages mixtes en a trois.

## En mots simples

On cherche combien de choix d’arêtes touchent chaque sommet exactement une fois. Le graphe peut comporter un nombre impair d’arêtes sur un cycle. Le calcul part d’un graphe où toutes les arêtes sont disponibles et réduit peu à peu le poids de celles qui doivent disparaître. Il estime à chaque étape la variation de la somme des poids. En combinant ces estimations, il obtient un compte approché dont il contrôle l’erreur.

## Ce qui a débloqué

- **Familles** — approximation, probabilités
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — M1 estime, à chaque étape, le rapport entre deux sommes de poids de couplages (§ 8). M2 fixe les probabilités de présence des arêtes et relie l’entropie maximale à la dimension de la plus petite face qui les contient (§§ 2–4).
- **Sphère d’accueil** — probabilités
- **Outil** — Refroidir les poids des arêtes absentes et estimer les rapports successifs par échantillonnage. — ancrage : « L’algorithme part du graphe complet, diminue progressivement le poids des arêtes absentes du graphe demandé et estime par échantillonnage les rapports successifs entre les sommes de poids. »
- **Hypothèse qui rend l’outil applicable** — Le graphe à compter est fini, simple, non orienté et non pondéré. — ancrage : « Étant donné un graphe fini, simple, non orienté et non pondéré, combien de choix de ce type existe-t-il ? »
- **Forme d’obstacle levé** — Contrôler l’erreur relative du compte jusque sur un graphe qui contient des cycles impairs. — ancrage : « Il estime les rapports entre étapes pour obtenir une approximation relative du nombre de couplages parfaits, avec un test exact du zéro. »
- **Ce que l’outil ne donne pas** — Pour traduire un événement conjoint sur les modèles de clauses, la connaissance des fréquences individuelles ne suffit pas.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict — M1 donne un appui précis à la branche « glace » du laboratoire en permettant d’estimer le nombre de prolongements d’observations sur le réseau explicite. Aucun des deux manuscrits ne tranche le comptage exact des mots du cycle 37 ni la question P contre NP.**

## Résultats des manuscrits

**M1 · Estimer le nombre de couplages.** Un couplage parfait choisit des arêtes de sorte que chaque sommet soit couvert exactement une fois. Étant donné un graphe fini, simple, non orienté et non pondéré, combien de choix de ce type existe-t-il ? M1 rappelle que l’existence se décide en temps polynomial et que le comptage exact est \(\#\mathrm P\)-complet même sur les graphes bipartis. Son apport porte sur la précision avec laquelle on peut estimer ce nombre sur un graphe quelconque. [M1, p. 3, § 1.1]

Soit \(Z\) le nombre cherché. Un même algorithme aléatoire classique traite tout graphe de cette classe et tous rationnels \(0<\varepsilon<1\) et \(0<\delta<1/2\). Il rend un rationnel \(\widehat Z\geq0\) tel que
\[
\Pr\!\left[(1-\varepsilon)Z\leq\widehat Z\leq(1+\varepsilon)Z\right]\geq1-\delta .
\]
Si \(Z=0\), la sortie vaut zéro avec certitude. **Chaque exécution** prend un temps en bits polynomial en la longueur du codage de l’entrée, en \(\varepsilon^{-1}\) et en \(\log(1/\delta)\). L’algorithme part du graphe complet, diminue progressivement le poids des arêtes absentes du graphe demandé et estime par échantillonnage les rapports successifs entre les sommes de poids. [M1, p. 2, théorème 1.1 et p. 4, § 1.2]

Le corollaire utile au laboratoire donne la même garantie pour compter les sous-ensembles d’arêtes ayant un degré prescrit \(f_v\) à chaque sommet, ainsi que les couplages de cardinalité prescrite. Sommets et arêtes sont explicitement listés, les demandes entières sont codées en binaire. Dans la réduction du premier problème, chaque solution possède exactement \(\prod_v(d_v-f_v)!\) antécédents parmi les couplages parfaits du graphe auxiliaire, où \(d_v\) est le degré disponible et \(0\leq f_v\leq d_v\). Diviser par ce facteur connu conserve l’erreur relative. Pour tout rationnel \(0<\tau<1\), le corollaire fournit aussi, sur une instance réalisable, une solution à chaque exécution, de loi à distance au plus \(\tau\) de l’uniforme en variation totale. [M1, p. 41, corollaire 10.1 et p. 42, équation (10.1)] [Publication M1, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Fully-Polynomial-Randomized-Approximation-Scheme-for-Perfect-Matchings-in-General-Graphs-September-23-2026/main.pdf)

**M2 · Ce que les probabilités de chaque arête disent du couplage entier.** Soit un multigraphe fini non orienté, sans boucle, sur \(2m\geq2\) sommets, admettant au moins un couplage parfait. Les arêtes parallèles sont distinguées. On prescrit pour chaque arête \(e\) sa probabilité de présence \(x_e\). Le vecteur \(x\) doit être **réalisable** par une loi sur les couplages parfaits, autrement dit appartenir à leur polytope \(P(G)\). Si \(H(x)\) est l’entropie maximale parmi toutes les lois ayant ces probabilités, alors, pour **tout** \(x\in P(G)\), bord compris,
\[
F(x)-\left(2-\frac2m\right)B(x)\leq H(x)\leq F(x),
\qquad
F(x)=-\sum_e x_e\ln x_e,\quad
B(x)=-\sum_e(1-x_e)\ln(1-x_e),
\]
avec \(0\ln0=0\). En maximisant \(F+B\) sur \(P(G)\), on obtient une valeur comprise entre \(\ln Z\) et \(\ln Z+3m-2\). La preuve utilise la plus petite face \(\mathcal F_x\) contenant \(x\). La borne \(\lvert\{e:x_e>0\}\rvert-\dim\mathcal F_x\leq3m-2\) est atteinte pour chaque \(m\geq1\). Cette optimalité concerne la dimension. [M2, p. 1, théorème 1.1, p. 9, équation (10), p. 15, corollaire 4.2 et p. 18, proposition 5.2]

Le manuscrit donne aussi un algorithme **déterministe** pour un graphe à \(n\) sommets dont les multiplicités d’arêtes sont des entiers codés en binaire. En temps polynomial en la longueur de ce codage, même lorsque \(n\) est codé en binaire et que seules les paires présentes sont listées, il rend un entier \(A\) vérifiant \(Z/512^n\leq A\leq Z\). Le zéro est donc exact, mais le facteur permis croît exponentiellement avec \(n\). [M2, p. 4, théorème 1.2] [Publication M2, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Entropy-and-Face-Dimension-of-the-Perfect-Matching-Polytope-September-23-2026/main.pdf)

## Confrontation avec le laboratoire

**Glace Ih · Transfert par une bijection.** Le cycle 16 décide par flot si les flèches observées se prolongent en une orientation complète à deux entrées et deux sorties par site. Au cycle 20, sur 16 sites et 32 liaisons, quatre observations laissent 16 orientations. Ajouter `16=0` les conserve toutes. Ajouter `16=1` les élimine toutes, bien que la propagation et les six contrôles de tranche acceptent encore. [Audit archivé du cycle 16](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Témoin du cycle 20]]

**Inférence.** Dans ce réseau biparti, sélectionnons les liaisons orientées de \(A\) vers \(B\). Chaque site \(A\) a exactement deux sorties sélectionnées et chaque site \(B\) exactement deux entrées sélectionnées. Après retrait des liaisons observées, le degré encore demandé au site \(v\) est donc \(f_v=2-r_v\), où \(r_v\) compte ses liaisons déjà fixées de \(A\) vers \(B\). Tout sous-ensemble des liaisons libres ayant ces degrés détermine une unique orientation complète, en orientant les autres de \(B\) vers \(A\). Le corollaire 10.1 s’applique ainsi au nombre de **configurations complètes** compatibles avec un masque donné. J’ai recompté les sous-ensembles de degrés prescrits sur le témoin du cycle 20 et retrouvé respectivement **16, 16 et 0**. Le flot fournit déjà la décision exacte. L’apport de M1 est la garantie d’approximation du nombre sur le réseau explicite.

**Lampes · Limite du transfert.** Au cycle 37, un couplage attribue à chaque clause un bloc distinct et permet de construire un mot satisfaisant. Sur le cercle de six lampes avec la seule clause positive \((1,3,5)\), la clause peut recevoir l’un de trois blocs. J’ai énuméré les \(2^6=64\) mots en vérifiant aussi chaque fenêtre circulaire de trois lampes. Le réglage `111` des trois ports possède un prolongement, chacun des six réglages mixtes en possède trois. Le compte cherché est donc \(1+6\times3=19\). Compter les trois choix de bloc répond à une autre question, et compter les sept réglages admissibles des ports perd leurs multiplicités. La réduction à nombre constant d’antécédents de M1 ne s’applique pas à cette projection. [Démonstration du cycle 37](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Réfutation C-299](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-299)

M2 précise une autre limite. Dans son exemple à huit sommets, j’ai retrouvé cinq couplages parfaits. Imposer \(x_e=1/3\) sur chaque arête contraint la loi à être uniforme sur trois d’entre eux. Ainsi \(H(x)=\ln3\), alors que le logarithme du compte total vaut \(\ln5\). Au cycle 18, les deux fréquences individuelles des lampes valent chacune \(1/2\) et la question porte sur l’existence d’un **double** allumage dans les modèles des clauses. Appliquer M2 demanderait une traduction de ces modèles en couplages qui préserve cet événement conjoint. Les deux fréquences ne fournissent pas cette traduction. [M2, p. 19, § 5.3] [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Fiche du cycle 18]]

## Portée des contrôles

Les repères renvoient aux **pages PDF**. J’ai vérifié la continuité des 45 pages de chacun des deux textes paginés, puis relu les énoncés retenus dans les originaux. La passe sur les formules a utilisé des rendus à 200 dpi de M1 p. 2, 41 et 42, et de M2 p. 1, 4, 9, 15, 18, 19 et 42. La contre-lecture a porté sur le zéro, les deux sens des inégalités, les multiplicités binaires et le nombre d’antécédents des projections. Les trois petits dénombrements ci-dessus ont été refaits en lecture seule. Ils contrôlent les exemples. Les algorithmes généraux des manuscrits n’ont pas été exécutés.

L’index Lean fourni répertorie M2 et les déclarations `OAI.MatchingEntropy.entropy_main`, `OAI.BinaryMatching.deterministic_approximate_counting` et `OAI.LoopMatching.fullEndpoint`, cette dernière concernant la variante avec boucles de l’annexe C. Je n’y ai trouvé aucune entrée identifiant le schéma aléatoire de M1. L’index indique une portée partielle et un statut de revue `unchecked`. J’ai constaté la présence de ces déclarations, sans reçu de compilation par un tiers ni reproduction Lean locale. Cette contre-lecture par un seul lecteur constitue un contrôle ciblé, sans audit indépendant des preuves.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, p. 44–45](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Fully-Polynomial-Randomized-Approximation-Scheme-for-Perfect-Matchings-in-General-Graphs-September-23-2026/main.pdf#page=44) · [M2, p. 43–45](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Entropy-and-Face-Dimension-of-the-Perfect-Matching-Polytope-September-23-2026/main.pdf#page=43)

Les 26 travaux et leurs passages d’emploi figurent dans la [liste complète](../../../laboratoire/02_LITERATURE/couplages-parfaits-travaux-anterieurs.md). Les étapes décisives sont reprises ici.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Edmonds, *Paths, trees, and flowers* | 1965 | M1, réf. 5, p. 5, 43 · Décide d’abord si un couplage parfait existe, y compris au cours de l’échantillonnage. | à verser |
| Jerrum et al., *A polynomial-time approximation algorithm for the permanent of a matrix with nonnegative entries* | 2004 | M1, réf. 11, p. 33 · Estime des rapports successifs en refroidissant les poids à partir du graphe complet. | à verser |
| Tutte, *A short proof of the factor theorem for finite graphs* | 1954 | M1, réf. 18, p. 41–42 · Réduit les degrés prescrits aux couplages parfaits. M1 compte les antécédents de chaque solution. | à verser |
| Jerrum et Sinclair, *Approximating the permanent* | 1989 | M1, réf. 10, p. 3, 7 · Superpose des couplages et échange des chemins alternants en préservant les poids pour construire les comparaisons. | à verser |
| Chung et al., *Some intersection theorems for ordered sets and graphs* | 1986 | M2, réf. 5, p. 13 · Majore l’entropie du couplage par les entropies de ses restrictions aux étoiles des sommets. | à verser |
| Edmonds, *Maximum matching and a polyhedron with 0,1-vertices* | 1965 | M2, réf. 9, p. 6 · Décrit le polytope des couplages parfaits par les contraintes de degrés et de coupes impaires. | à verser |
| Singh et Vishnoi, *Entropy, optimization and counting* | 2014 | M2, réf. 23, p. 11 · Dualité d’entropie maximale sur la face minimale du polytope. | à verser |
| Svensson et Tarnawski, *The matching problem in general graphs is in Quasi-NC* | 2017 | M2, réf. 24, p. 31 · Décroise les coupes serrées pour construire une famille laminaire qui engendre les contraintes de la face. | à verser |

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Glace Ih après propagation locale jusqu’à stabilisation]] (applique le comptage approché des sous-graphes à degrés prescrits aux prolongements de)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-113/README.md`](../../../fiches/openai-math-113/README.md)
