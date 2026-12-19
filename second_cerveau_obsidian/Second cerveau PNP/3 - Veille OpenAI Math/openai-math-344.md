---
aliases:
  - "Famille 344 · Reconnaître une géométrie par la distance que minimisent ses géodésiques"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-344/README.md"
---

# Famille 344 · Reconnaître une géométrie par la distance que minimisent ses géodésiques

Statut — Appui local à la vérification du témoin de CYC-0037  
Relevé — 2026-11-28  
Mots-clés — conjecture de Blaschke, rayon d’injectivité, comparaison de volumes, convexité stricte, prolongements  
Concepts — modele, borne, comptage, verification
Repasse — 2026-12-03, GPT (repasse complète, lot 48)

## Questions et réponses

**Quelles formes peut avoir un espace où les géodésiques restent les plus courts chemins jusqu’à la même distance, quels que soient le point de départ et la direction ?** Le manuscrit classe, à un changement d’échelle près, les métriques fermées et connexes dont le rayon d’injectivité global égale le diamètre. Il reste plusieurs modèles possibles, dont la sphère ronde et les espaces projectifs standards.

**Qu’impose l’égalité du diamètre et du rayon d’injectivité global ?** Sur une variété riemannienne fermée connexe de dimension positive, le manuscrit retrouve, à l’échelle près, une sphère ronde, un espace projectif standard ou le plan de Cayley.

**Comment le produit des huit effectifs révèle-t-il la non-uniformité des ports ?** À effectifs égaux, leur produit serait (5/2)⁸. Le produit mesuré vaut 729, strictement inférieur à cette valeur.

## En mots simples

On suit depuis chaque point les chemins les plus directs. Tous restent les plus courts jusqu’à une même distance limite. Pour identifier l’espace, on compare son volume à celui d’un modèle de même diamètre. Un écart local apporte au calcul un terme positif, qui ne s’annule que si les deux densités coïncident. Lorsque la borne de volume est atteinte, cette égalité contraint donc les densités le long des chemins.

## Ce qui a débloqué

- **Familles** — invariants, local-global
- **Sphère de départ** — géométrie et topologie (métriques riemanniennes)
- **Transformation** — La comparaison de volumes se ramène à un écart de densité de signe fixé dont le cas d’annulation impose l’égalité locale.
- **Sphère d’accueil** — analyse (comparaison intégrale des densités)
- **Outil** — Test d’égalité pour le rapport de densités à l’aide de la fonction convexe de l’équation (4.11). — ancrage : « Chaque valeur de $\Phi$ est positive ou nulle, et seule la valeur $r=1$ l’annule. »
- **Hypothèse qui rend l’outil applicable** — Le terme logarithmique intégré a lui aussi un signe contrôlé. — ancrage : « Une estimation géométrique préalable assure que l’intégrale pondérée de $\log r$ est elle aussi positive ou nulle. »
- **Forme d’obstacle levé** — Il fallait déduire une contrainte locale du cas d’égalité d’une borne intégrée. — ancrage : « Si la borne intégrée est atteinte, le terme en $\Phi$ doit donc s’annuler. »
- **Ce que l’outil ne donne pas** — La comparaison des densités fournit le côté inférieur de l’encadrement en volume.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Sur une sphère ronde, on peut suivre un grand cercle depuis un point de départ jusqu’à son antipode en parcourant un plus court chemin. Au-delà, l’autre sens du cercle donne un trajet plus court. Le manuscrit demande quelles géométries ont une telle distance limite commune à tous les points de départ et à toutes les directions.

**M1, unique manuscrit.** Pour toute variété riemannienne lisse, connexe, compacte, sans bord et de dimension strictement positive, si le rayon d’injectivité global est égal au diamètre, la métrique est, à un facteur positif près, celle d’une sphère ronde, d’un espace projectif standard réel, complexe ou quaternionique, ou du plan de Cayley. Le rayon global est l’infimum des rayons d’injectivité aux points de la variété. Si sa valeur commune avec le diamètre est $D$, tout segment géodésique à vitesse unitaire minimise jusqu’à la longueur $D$ incluse. L’unicité du chemin minimisant est garantie aux longueurs strictement inférieures à $D$. La dimension est libre. L’énoncé classe des métriques et ne spécifie aucun encodage fini des entrées ni coût de décision. [M1, p. 1, théorème 1.1 et p. 3, lemme 2.1.] [Manuscrit du 23 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-metric-Blaschke-theorem-September-23-2026/paper.pdf)

La comparaison se fait avec le modèle standard de **même diamètre**. Le volume de la variété est supérieur ou égal à celui du modèle, avec égalité exactement en cas d’isométrie. Pour voir comment l’égalité contraint la géométrie, le manuscrit compare, le long d’une géodésique, sa densité $f$ avec la densité de référence $w$. Là où elles sont positives, il pose $r=f/w$ et utilise $\Phi(r)=r-1-\log r$. Chaque valeur de $\Phi$ est positive ou nulle, et seule la valeur $r=1$ l’annule. Une estimation géométrique préalable assure que l’intégrale pondérée de $\log r$ est elle aussi positive ou nulle. Si la borne intégrée est atteinte, le terme en $\Phi$ doit donc s’annuler. La continuité prolonge l’égalité des densités aux couples exceptionnels. La borne supérieure de volume dans le cas quaternionique de dimension réelle $4r$, $r\ge2$, vient ensuite d’un calcul topologique distinct. [M1, p. 2, théorème 1.2 et corollaire 1.3, p. 14, théorème 4.2, p. 17–18, équation (4.11) et preuve du théorème 1.2, p. 37–39, théorème 9.4 et corollaire 10.3.]

## Ce que vérifie le laboratoire

Sur un cercle de six lampes, chaque fenêtre de trois lampes consécutives doit contenir les deux valeurs. On observe les ports aux positions 1, 3 et 5. L’audit de CYC-0037 relève qu’avant application de la clause supplémentaire, les mots de ports 000 et 111 ont chacun un prolongement aux six lampes, et que chacun des six mots mixtes en a trois. Une clause positive sur les trois ports enlève le seul prolongement de 000 et laisse $1+6\times3=19$ mots complets. [Démonstration du cycle, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Audit du témoin de six lampes](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0037-audit.md)

**Inférence de transfert.** On peut emprunter à (4.11) son test d’égalité pour vérifier si tous les mots de ports ont le même nombre de prolongements. Pour une table finie de $k$ effectifs strictement positifs $c_i$, soit $a$ leur moyenne. La somme des $c_i/a-1$ est nulle. Il vient

$$
\sum_{i=1}^k \Phi(c_i/a)=\log\!\left(\frac{a^k}{\prod_{i=1}^k c_i}\right).
$$

L’égalité du produit à $a^k$ certifie donc que **chaque** effectif vaut $a$. Sur le témoin, l’énumération des 64 mots donne $a=20/8=5/2$ et un produit de $3^6=729$. Le test exact donne $2^8\,3^6=186\,624<390\,625=5^8$. Les huit mots de ports ont donc des poids inégaux. Ici, la moyenne non entière suffit déjà à le voir. Après la clause, les sept mots admis conservent eux aussi deux poids, 1 et 3. La comparaison réutilise la convexité stricte. Le signe de l’intégrale logarithmique dépend, lui, de la géométrie de M1 et ne se transpose pas. Calculer le produit exige ici de disposer des effectifs. Le test ne fournit ni leur calcul rapide sur un câblage quelconque ni une borne de complexité pour SAT.

**Verdict.** Le cas d’égalité fournit un contrôle exact de la non-uniformité sur le témoin déjà clos de CYC-0037. Il laisse ouverte la question du comptage pour les câblages disjoints généraux.

**Contrôles effectués.** Le PDF compte 41 pages. La lecture ciblée du texte paginé a porté notamment sur les p. 1–4, 14, 17–18 et 37–39. Lecture de l’original en image p. 1, puis des passages relatifs aux inégalités p. 2 et 17 sur rendus à 200 dpi. La contre-lecture a porté sur le diamètre commun, l’unicité avant $D$, la positivité requise pour le logarithme et l’origine de chacun des deux signes dans (4.11). Les 64 mots ont été parcourus en testant les six fenêtres cycliques puis regroupés par ports. Aucun résultat Lean de cette famille n’a été trouvé dans l’index fourni et aucune compilation n’a été effectuée. Ces contrôles par un lecteur unique ne constituent pas un audit indépendant de la démonstration.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. Le tableau reprend les appuis décisifs parmi les 20 travaux du [relevé complet](../../../laboratoire/02_LITERATURE/rigidite-metrique-de-blaschke-travaux-anterieurs.md). [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-metric-Blaschke-theorem-September-23-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jerry L. Kazdan, *An inequality arising in geometry* | 1978 | Fournit l’annulation pondérée dont dérive l’identité logarithmique. (M1, p. 13, réf. 11) | à verser |
| Zoltán I. Szabó, *The Lichnerowicz conjecture on harmonic manifolds* | 1990 | Identifie la métrique harmonique compacte simplement connexe à un modèle symétrique. (M1, p. 18, réf. 25) | à verser |
| Allen Hatcher, *Algebraic Topology* | 2002 | Transforme l’isomorphisme en homologie en équivalence d’homotopie dans le cas simplement connexe. (M1, p. 38, réf. 9) | à verser |
| Chung-Tao Yang, *Any Blaschke manifold of the homotopy type of CPn has the right volume* | 1991 | Donne le volume du modèle dans le cas du type d’homotopie projectif complexe. (M1, p. 38, réf. 28) | à verser |
| Burkhard Wilking, *Index parity of closed geodesics and rigidity of Hopf fibrations* | 2001 | Rapporte l’égalité des volumes à période fixée sous l’hypothèse d’homéomorphisme. (M1, p. 39, réf. 27) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-344/README.md`](../../../fiches/openai-math-344/README.md)
