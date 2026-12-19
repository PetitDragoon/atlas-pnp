---
aliases:
  - "Famille 171 · Combien de sommets garantissent un hypercube monochrome ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-171/README.md"
---

# Famille 171 · Combien de sommets garantissent un hypercube monochrome ?

Statut — Appui au certificat de décision de CYC-0037, sous sa promesse de disjonction  
Relevé — 2026-11-28  
Mots-clés — hypercube, nombre de Ramsey, théorème de Hall, représentants distincts, clauses disjointes  
Concepts — borne, asymptotique, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 31)

## Questions et réponses

**Une taille proportionnelle au nombre de sommets du cube suffit-elle à garantir une copie dont toutes les arêtes ont la même couleur, quelle que soit sa dimension ?** Oui, une même constante de proportionnalité suffit pour toutes les dimensions et toute coloration des arêtes en deux couleurs. Après avoir placé les mots de poids impair, la preuve réserve un candidat distinct à chaque mot de poids pair.

**Pourquoi le placement des mots de poids pair dans un cube monochrome demande-t-il un couplage ?** Une fois les mots impairs placés, chaque mot pair a une liste de voisins communs admissibles. Le critère de Hall garantit qu’on peut choisir un sommet distinct dans chaque liste. La borne obtenue est $R(Q_n)\le C2^n$ avec la même constante pour tout $n$.

**Comment les supports disjoints certifient-ils un bloc par clause sur le cercle ?** Chaque clause distribue un tiers de masse par position. Un bloc reçoit au plus sa taille divisée par trois, donc au plus un. Hall donne des blocs distincts pour construire un mot admissible. Le nombre de prolongements demande un calcul supplémentaire.

## En mots simples

Il faut placer chaque mot binaire sur un sommet différent. Deux mots qui diffèrent en une seule position doivent être reliés par une arête de la couleur choisie. Une fois les mots de poids impair placés, les voisins déjà en place imposent une liste de candidats à chacun des mots restants. Une liste non vide pour chaque mot ne suffit pas si plusieurs mots se disputent le même sommet. La preuve contrôle les listes ensemble pour que chacun puisse prendre une place distincte.

## Le résultat sur l’hypercube

Le graphe $Q_n$ a pour sommets les $2^n$ mots de $n$ bits. Une arête relie deux mots qui diffèrent en une seule position. Imaginons un graphe complet à $M$ sommets dont chacune des $\binom M2$ arêtes est rouge ou bleue. Quelle taille $M$ garantit que, pour toute coloration, on peut placer les mots sur des sommets distincts de façon que toutes les arêtes du cube aient la même couleur ? Les couples de mots non voisins dans le cube n’imposent aucune condition. Le plus petit $M$ qui convient est le nombre de Ramsey $R(Q_n)$.

Dans l’unique manuscrit de la famille, OpenAI montre qu’il existe une **même constante** $C>0$ telle que $R(Q_n)\le C2^n$ pour tout entier $n\ge0$. La croissance est linéaire en nombre de sommets du cube. La borne inférieure $R(Q_n)\ge3\cdot 2^{n-1}-1$ pour $n\ge1$ en explique l’échelle. Pour $n\ge2$, on peut prendre deux groupes de $2^n-1$ et $2^{n-1}-1$ sommets, colorier en rouge à l’intérieur de chacun et en bleu entre eux. Chaque composante rouge est trop petite. Un cube bleu exigerait $2^{n-1}$ sommets dans chacun des deux groupes, puisque le cube est connexe et que ses deux classes de parité ont cette taille. Le texte laisse ouvertes la valeur optimale de $C$ et la convergence du rapport $R(Q_n)/2^n$. [M1, p. 1, théorème 1.1 et §1.1, puis p. 2] [Manuscrit du 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf)

La preuve suppose le rapport non borné. Dans la suite de contre-exemples ainsi obtenue, un biais de couleur exploitable permet de placer le cube. Les cas qui subsistent imposent au contraire des densités proches de la moitié sur les ensembles testés. Les auteurs découpent alors le cube en sous-cubes affectés à des paires de régions du graphe hôte. Une fois placés les mots de poids impair, chaque mot de poids pair dispose d’une liste de sommets voisins de toutes les images requises. Il faut encore que les mots pairs reçoivent des sommets **distincts**. Dans une branche, la preuve contrôle la charge totale des listes sur chaque sommet. Dans la dernière branche, elle garde deux candidats par liste et borne la probabilité qu’un groupe de listes ait trop peu de candidats distincts. Le théorème de Hall achève le placement. La contradiction borne le rapport sans fournir de valeur numérique pour $C$. [M1, p. 3–5, §1.3, et p. 164–165, lemme 18.6 et conclusion]

## Ce qui a débloqué

- **Familles** — décomposition, probabilités
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Découper le cube en sous-cubes et ramener la seconde moitié du placement à un choix simultané dans des listes.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Utiliser le critère de Hall pour terminer le placement des mots pairs dans des listes de voisins communs. — ancrage : « Le critère de Hall garantit qu’on peut choisir un sommet distinct dans chaque liste. »
- **Hypothèse qui rend l’outil applicable** — Pour le certificat de charge, chaque rôle distribue une unité de masse sur ses candidats et aucun candidat ne reçoit plus d’une unité. — ancrage : « À chaque rôle $v$, attribuons une distribution $p_v$ de masse totale un, portée par ses seuls candidats admissibles. Si chaque candidat $y$ reçoit au total $\sum_v p_v(y)\le1$, tout ensemble $S$ de rôles répartit une masse $|S|$ sur au moins $|S|$ candidats. »
- **Forme d’obstacle levé** — Éviter que plusieurs mots de poids pair reçoivent le même sommet. — ancrage : « Il faut encore que les mots pairs reçoivent des sommets **distincts**. »
- **Ce que l’outil ne donne pas** — Le facteur optimal entre le nombre de sommets suffisant et la taille du cube.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf) et les renvois dans sa démonstration. Les 19 travaux et leurs emplois figurent dans le [relevé complet](../../../laboratoire/02_LITERATURE/openai-math-171-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| D. Conlon, J. Fox, C. Lee et B. Sudakov, *Ramsey numbers of cubes versus cliques* | 2016 | [M1 réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf#page=1) · P. 1 et 115, coloriage minorant à deux blocs et pavage du cube en fixant des coordonnées initiales. | à verser |
| J. Fox et B. Sudakov, *Density theorems for bipartite graphs and related Ramsey-type results* | 2009 | [M1 réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf#page=29) · P. 29, échantillonnage de voisinages communs pour constituer les filtres de candidats. | à verser |
| P. Hall, *On representatives of subsets* | 1935 | [M1 réf. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf#page=12) · P. 12 et 34, transformer une borne de charge sur les listes en représentants tous distincts. | à verser |
| L. Lu et L. A. Székely, *Using Lovász local lemma in the space of random injections* | 2007 | [M1 réf. 27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf#page=13) · P. 13 et 157, lemme local asymétrique et dépendances négatives des contraintes partielles sur une injection. | à verser |
| R. A. Moser et G. Tardos, *A constructive proof of the general Lovász Local Lemma* | 2010 | [M1 réf. 28](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf#page=144) · P. 144, bandes de tirages indépendants et témoins reconstruits à rebours pendant le rééchantillonnage. | à verser |

## Le certificat commun avec le cycle 37

**Dans le manuscrit.** À chaque rôle $v$, attribuons une distribution $p_v$ de masse totale un, portée par ses seuls candidats admissibles. Si chaque candidat $y$ reçoit au total $\sum_v p_v(y)\le1$, tout ensemble $S$ de rôles répartit une masse $|S|$ sur au moins $|S|$ candidats. C’est exactement l’hypothèse de Hall qui garantit un représentant distinct pour chaque rôle. La normalisation de chaque ligne compte ici. Une ligne nulle attribuée à une expérience échouée ne certifie aucun représentant. [M1, p. 12, entre le lemme 3.3 et la définition 3.4]

**Dans le laboratoire.** Sur un cercle ordonné de $n\ge5$ lampes, chaque fenêtre de trois bits doit contenir les deux valeurs. Les clauses supplémentaires ont trois positions distinctes chacune et leurs supports sont disjoints. Le cycle 37 découpe le cercle en blocs de deux lampes, avec un seul bloc de trois lorsque $n$ est impair. Il veut réserver à chaque clause un bloc contenant l’un de ses littéraux. Une fois ces blocs distincts attribués, l’orientation alternée de chacun peut rendre vrai le littéral choisi, tout en satisfaisant les fenêtres. La preuve locale établit Hall en comptant les $3k$ positions de tout groupe de $k$ clauses. Le programme construit le couplage par chemins augmentants. [Démonstration de CYC-0037, §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Bilan de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Traduction.** Une clause $c$ joue le rôle d’une ligne et un bloc $B$ celui d’un candidat. Posons $p_c(B)=|\mathrm{supp}(c)\cap B|/3$. Chaque ligne somme à un. La disjonction des supports donne $\sum_c p_c(B)\le |B|/3\le1$. On obtient ainsi un certificat fractionnaire explicite pour toute la classe du cycle 37, signes quelconques. Ce calcul retrouve la garantie de couplage déjà utilisée dans la preuve locale. Si des clauses réutilisent une position, le calcul de charge perd sa justification. Le certificat fournit une existence et laisse ouvert le nombre de prolongements de chaque réglage.

**Essai sur sept lampes.** Prenons les blocs $123$, $45$, $67$ et les deux clauses positives sur les positions $\{1,2,4\}$ et $\{3,5,6\}$. Dans cet ordre des blocs, les lignes sont $(2/3,1/3,0)$ et $(1/3,1/3,1/3)$. Les charges sont $(1,2/3,1/3)$, y compris une colonne saturée. Le programme local produit le mot `0100101`. Il satisfait les deux clauses et les sept fenêtres circulaires. L’énumération séparée des $2^7=128$ mots en donne 24 admissibles. Le programme signale un compte inconnu sur cette entrée, tandis que son témoin de décision est exact. [Programme du cycle 37](../../../laboratoire/07_EXPERIMENTS/CYC-0037/cercle.py)

**Verdict.** La condition de charge de M1 redonne un certificat pour la construction du témoin de CYC-0037. La borne de Ramsey porte sur une coloration d’arêtes et ne procure ni accélération établie du solveur ni comptage général sur le cercle.

**Contrôles et portée.** Lecture ciblée du PDF de 172 pages et de son texte paginé. Les quantificateurs, les deux sens d’inégalité et la normalisation des lignes ont été relus sur les images des pages 1 et 12. La distinction entre les deux usages de Hall a été contrôlée sur le texte des pages 3–5 et 164–165. Les charges de l’exemple ont été recalculées en fractions exactes, le solveur exécuté, puis le témoin et le total vérifiés sur les mots binaires. L’index Lean fourni ne répertorie pas ce titre. La lecture et la contre-lecture ont été conduites par un seul lecteur, sans compilation Lean, reproduction intégrale des estimations probabilistes ni audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-171/README.md`](../../../fiches/openai-math-171/README.md)
