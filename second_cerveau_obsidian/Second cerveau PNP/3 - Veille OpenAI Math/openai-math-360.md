---
aliases:
  - "Famille 360 · Ce que la géométrie garantit au transport optimal"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-360/README.md"
---

# Famille 360 · Ce que la géométrie garantit au transport optimal

Statut — Appui local au certificat de Hall de CYC-0037  
Relevé — 2026-11-28  
Mots-clés — transport optimal, courbure de Ma–Trudinger–Wang, convexité, régularité höldérienne, condition de Hall  
Concepts — uniforme, borne, decision, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 50)

## Questions et réponses

**Quand deux points de départ sont très proches, jusqu’où leurs destinations peuvent-elles s’écarter dans un transport de coût minimal ?** Une hypothèse sur la courbure du coût et deux bornes sur les densités donnent une estimation commune à toutes les répartitions admissibles. Cette estimation vaut dans les deux sens du transport.

**Que dit la condition faible de Ma–Trudinger–Wang des vitesses dont les géodésiques restent minimisantes ?** Sur la variété riemannienne fermée étudiée avec coût quadratique, ces vitesses forment en chaque point un domaine convexe dans l’espace tangent.

**Comment une répartition par tiers certifie-t-elle la condition de Hall pour les clauses ?** Chaque clause distribue une unité entre ses trois positions. Les supports disjoints et les capacités des blocs bornent la masse reçue par chacun à un, de sorte qu’un ensemble de clauses touche au moins autant de blocs.

## En mots simples

On répartit une masse en minimisant la moyenne des distances parcourues au carré. Même avec un tel choix, il faut encore savoir où arrivent deux points de départ très voisins. La géométrie permet de suivre les destinations qui restent en contact avec le potentiel de transport. Les bornes sur les densités permettent alors de contrôler la distance entre les destinations, avec la même estimation pour toutes les répartitions admises.

## Ce qui a débloqué

- **Familles** — géométrisation, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Le support global des potentiels relie les ensembles de départ à leurs images, dont les volumes se comparent grâce aux bornes sur les densités. M1 établit ce support et la convexité des domaines de vitesses minimisantes, y compris en présence de points de coupure conjugués.
- **Sphère d’accueil** — analyse
- **Outil** — Combiner le support global du potentiel avec le contrôle des masses. — ancrage : « M2 reprend le support global de M1, puis utilise les bornes de masse pour contrôler les variations du transport. »
- **Hypothèse qui rend l’outil applicable** — Fixer la condition de courbure faible et encadrer les densités supérieurement et loin de zéro. — ancrage : « Le second manuscrit borne cet écart sous une hypothèse de courbure et des bornes sur les densités. »
- **Forme d’obstacle levé** — Contrôler la variation du transport dans les deux sens par une même puissance de la distance de départ. — ancrage : « Pour $F=T$ et pour $F=T^{-1}$, on a $d(F(a),F(b))\leq C\,d(a,b)^\alpha$ pour tous les points $a,b$. »
- **Ce que l’outil ne donne pas** — La preuve d’existence de l’exposant ne le chiffre pas.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Pour déplacer une masse répartie sur une surface, on peut choisir une destination pour chaque point de départ en minimisant la distance au carré parcourue en moyenne. Deux points de départ très proches peuvent-ils avoir des destinations éloignées ? Le second manuscrit borne cet écart sous une hypothèse de courbure et des bornes sur les densités. Le premier établit la géométrie nécessaire avant même de choisir la masse à déplacer.

## Résultats des manuscrits

**M1. Les directions qui restent minimisantes.** Les deux textes se placent sur une variété riemannienne lisse, compacte, connexe, sans bord, de dimension au moins deux, munie de sa distance $d$ et du coût $c(x,y)=d(x,y)^2/2$. Fixons un point $x$. Pour une vitesse initiale $v$, $\exp_x(v)$ est la position atteinte au temps un. Le domaine $I(x)$ regroupe les vitesses dont la géodésique demeure un plus court chemin jusqu’à un temps strictement supérieur à un. La condition faible de Ma–Trudinger–Wang (MTW) exige que le tenseur du coût soit positif ou nul pour toute paire de directions orthogonales et toute vitesse dans $I(x)$. Alors, pour tout $x$, toutes vitesses $v_0,v_1\in I(x)$ et tout $\theta\in[0,1]$, la vitesse $(1-\theta)v_0+\theta v_1$ appartient aussi à $I(x)$. La convexité porte sur le segment droit dans l’espace tangent au départ. La preuve admet les points de coupure conjugués. [M1, p. 2, théorème 1.1 et (1.1)–(1.3)]

Un potentiel $u$ s’obtient comme l’enveloppe supérieure des fonctions $x\mapsto-c(x,y)-v(y)$ pour une donnée continue $v$. Tout sous-gradient ordinaire $p$ de $u$ en $x$ donne une destination $y=\exp_x(p)$ et un support valable partout, au sens où $u(x')\geq u(x)+c(x,y)-c(x',y)$ pour tout $x'$. L’application $(x,p)\mapsto\exp_x(tp)$ est un homéomorphisme du graphe des sous-gradients sur la variété à chaque temps $0<t<1$. À l’arrivée, plusieurs points de départ peuvent avoir la même destination pour un potentiel quelconque. La preuve prolonge l’injectivité depuis les temps courts et passe à la limite pour obtenir le support au temps un. [M1, p. 2–3, théorème 1.2(i) et p. 4, §1.4] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf)

**M2. Une même estimation pour toutes les densités admissibles.** Fixons cette géométrie et $0<\lambda\leq\Lambda<\infty$ tels que la classe soit non vide. Il existe $\alpha\in(0,1]$ et $C<\infty$ qui conviennent à **toute paire** de densités mesurables de masse un, comprises entre $\lambda$ et $\Lambda$ presque partout pour le volume riemannien. Le transport optimal, unique presque partout, admet un représentant homéomorphe $T$. Pour $F=T$ et pour $F=T^{-1}$, on a $d(F(a),F(b))\leq C\,d(a,b)^\alpha$ pour tous les points $a,b$. M2 reprend le support global de M1, puis utilise les bornes de masse pour contrôler les variations du transport. L’exposant est obtenu par contradiction et sa valeur reste implicite. Les constantes peuvent dépendre de la métrique et des deux bornes de densité. Les données sont une géométrie et des fonctions mesurables. Les manuscrits ne fixent aucun encodage fini ni coût de calcul en bits. [M2, p. 2, théorème 1.1 et p. 6, théorème 2.5] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf)

## Une étape commune avec le cercle de lampes

**Dans la preuve de M2.** La relation de contact $\mathcal C$ réunit les couples où $u(x)+c(x,y)+v(y)=0$ pour les potentiels duaux. Toute la masse du plan optimal y est portée. La masse issue d’un ensemble borélien $A$ arrive donc dans son image $\mathcal C(A)$. Les applications de contact étant presque partout inverses, la masse cible de cette image égale ici la masse source de $A$. En comparant chacune au volume, on obtient $(\lambda/\Lambda)\operatorname{vol}(A)\leq\operatorname{vol}(\mathcal C(A))\leq(\Lambda/\lambda)\operatorname{vol}(A)$. [M2, p. 26–27, lemme 5.1]

**Au laboratoire.** Dans CYC-0037, $n\geq5$ lampes forment un cercle. Chaque fenêtre de trois doit contenir les deux valeurs et les $t$ clauses supplémentaires ont chacune trois positions distinctes, avec supports disjoints. Les agents répartissent le cercle en blocs de deux, avec un bloc de trois si $n$ est impair. Chaque bloc admet deux orientations alternées. Pour satisfaire simultanément toutes les clauses, il suffit d’attribuer à chacune un bloc incident différent, puis d’orienter ce bloc pour satisfaire un littéral. [Démonstration du cycle, §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Transfert vérifié.** Gardons de M2 l’opération qui compare la masse d’un ensemble à la capacité de son image. Chaque clause distribue une unité de masse à raison de $1/3$ par position. La masse totale reçue par un bloc vaut au plus un, car ses trois positions au plus appartiennent chacune à une clause au plus. Pour tout ensemble $A$ de clauses, sa masse $|A|$ arrive dans les seuls blocs voisins $N(A)$. D’où $|A|\leq |N(A)|$, exactement l’hypothèse du théorème de Hall qui donne l’attribution distincte. L’égalité des masses dans M2 demanderait ici une précaution supplémentaire, car un bloc de $N(A)$ peut aussi recevoir de la masse d’une clause extérieure à $A$. Le calcul rétablit l’argument de capacité déjà présent dans le cycle.

**Contrôle fini.** Sur sept lampes, avec les blocs $123$, $45$, $67$, il y a $\binom73\binom43/2=70$ paires non ordonnées de triples disjoints. Pour chacune, le calcul a visité ses trois sous-ensembles de clauses non vides. Sur les 210 tests, l’écart $|N(A)|-|A|$ vaut zéro 4 fois, un 158 fois et deux 48 fois. Les signes des littéraux n’interviennent pas dans les voisinages. Le calcul vérifie le certificat à cette taille. La preuve de capacité traite tout $n$ sous la promesse de disjonction. [Portée de la décision et limites du comptage](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Verdict.** Un argument de masse du lemme 5.1 de M2 permet de revérifier le certificat de Hall de CYC-0037. Le comptage exact pour un câblage disjoint arbitraire et le traitement des clauses à supports partagés demandent d’autres arguments.

## Portée de la lecture

Lecture ciblée des deux originaux de 24 et 41 pages et de leurs extractions paginées. Les énoncés de la page 2 de chaque PDF, la suite du théorème 1.2 en page 3 de M1 et les inégalités du lemme 5.1 en page 27 de M2 ont été contrôlés sur l’image. La contre-lecture a porté sur la stricte restriction $t<1$, la dépendance des constantes et le passage de l’égalité des masses à la seule inégalité requise pour Hall. L’index Lean signale les déclarations OAI.WeakMTWGlobalSupport.current_main_convexity et OAI.WeakMTWTransport.uniform_biHolder_transport. Leur référencement a été vérifié, sans reproduction locale d’une compilation. La lecture, la contre-lecture et l’énumération viennent d’un seul lecteur. Un audit indépendant des preuves reste à faire. [Index Lean de la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, bibliographie p. 23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf#page=23) · [M2, bibliographie p. 40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf#page=40).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Giovanni Alberti et Luigi Ambrosio, *A geometrical approach to monotone functions in Rⁿ* | 1999 | [M1, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf#page=23) · M1, p. 3 et 21. Les coordonnées du graphe monotone servent de modèle à la paramétrisation locale des sous-gradients. | à verser |
| Danny Calegari, *Notes on Riemannian geometry* | 2015 | [M1, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf#page=23) · M1, p. 4–5. La forme d’indice contrôle les variations d’une géodésique minimisante. | à verser |
| Dario Cordero-Erausquin, Robert J. McCann et Michael Schmuckenschläger, *A Riemannian interpolation inequality à la Borell, Brascamp and Lieb* | 2001 | [M1, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf#page=23) · M1, p. 8 et 11. La variation de la géodésique et l’inégalité de raccourcissement contrôlent la coupure. M2, p. 28, emploie la différentielle du transport et son équation jacobienne. | à verser |
| Claudio Gorodski, *Variational calculus* | 2016 | [M1, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf#page=23) · M1, p. 4. La formule de variation seconde de l’énergie accepte les champs de variation avec composante tangentielle. | à verser |
| Allen Hatcher, *Algebraic Topology* | 2002 | [M1, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf#page=23) · M1, p. 16. Le relèvement des chemins et des homotopies donne l’injectivité globale du revêtement. | à verser |
| Robert J. McCann, Brendan Pass et Micah Warren, *Rectifiability of optimal transportation plans* | 2012 | [M1, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf#page=23) · M1, p. 3 et 21. Les coordonnées diagonales des plans de transport précèdent la carte du graphe employée dans l’argument de degré. | à verser |
| Jean-Jacques Moreau, *Proximité et dualité dans un espace hilbertien* | 1965 | [M1, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf#page=23) · M1, p. 13 et 21, et M2, p. 5. La minimisation avec un coût quadratique sert à paramétrer le graphe aux temps intermédiaires. | à verser |
| Leon Simon, *Introduction to geometric measure theory* | 2018 | [M1, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf#page=24) · M1, p. 21–22, et M2, p. 27 et 35. La différentiabilité presque partout et la formule de l’aire permettent de compter les antécédents et d’écarter des ensembles exceptionnels. | à verser |
| Luis A. Caffarelli, *The regularity of mappings with a convex potential* | 1992 | [M2, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf#page=40) · M2, p. 2. La comparaison des volumes d’une section et de son image est reprise dans la preuve de régularité. | à verser |
| Michael G. Crandall, Hitoshi Ishii et Pierre-Louis Lions, *User’s guide to viscosity solutions of second order partial differential equations* | 1992 | [M2, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf#page=40) · M2, p. 35. Le lemme du maximum pour fonctions semi-convexes donne des points de contact hors de l’ensemble exceptionnel. | à verser |
| Alessio Figalli, Young-Heon Kim et Robert J. McCann, *Hölder continuity and injectivity of optimal maps* | 2013 | [M2, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf#page=40) · M2, p. 2. Le contrôle par sections et volumes de contact fournit un antécédent pour les densités peu régulières. | à verser |
| Alessio Figalli, Ludovic Rifford et Cédric Villani, *Necessary and sufficient conditions for continuity of optimal transport maps on Riemannian manifolds* | 2011 | [M2, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf#page=41) · M2, p. 3. La nécessité de la condition de courbure complète l’implication démontrée pour obtenir l’équivalence avec la continuité du transport. | à verser |
| Robert J. McCann, *Polar factorization of maps on Riemannian manifolds* | 2001 | [M2, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf#page=41) · M2, p. 2. La factorisation polaire donne le potentiel de coût et l’unicité presque partout de l’application optimale. | à verser |
| OpenAI, *Global Support and Convex Injectivity Domains under Weak MTW* | 2026 | [M2, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf#page=41) · M2, p. 4–6. Le manuscrit compagnon donne le support global et les estimations de contact aux temps intermédiaires. | [Fiche de famille](#résultats-des-manuscrits) |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-360/README.md`](../../../fiches/openai-math-360/README.md)
