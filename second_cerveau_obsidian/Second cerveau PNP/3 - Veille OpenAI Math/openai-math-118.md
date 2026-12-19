---
aliases:
  - "Famille 118 · Combien de boîtes manque-t-il au rangement fractionnaire ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-118/README.md"
---

# Famille 118 · Combien de boîtes manque-t-il au rangement fractionnaire ?

Statut — Lecture ciblée du préprint, avec un appui vérifié sur deux témoins de CYC-0029  
Relevé — 2026-11-28  
Mots-clés — rangement en boîtes, écart d’intégralité, couverture de sommets, MAX-SAT, cercle signé  
Concepts — promesse, borne, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 27)

## Questions et réponses

**Combien de boîtes supplémentaires peut-il falloir quand chaque objet doit entrer en entier dans une boîte ?** On peut choisir d’avance n’importe quel nombre de boîtes supplémentaires et construire une liste pour laquelle il ne suffit pas. Le minimum calculé en fractionnant les agencements est pourtant déjà entier.

**L’écart additif entre le bin packing entier et sa relaxation par configurations admet-il un plafond universel ?** Le manuscrit construit des instances explicites pour lesquelles cet écart dépasse toute constante choisie à l’avance.

**Comment vérifier le verdict du cercle signé par une réduction de MAX-SAT à la couverture de sommets ?** On représente les clauses par des triangles et relie les occurrences incompatibles. La couverture code le défaut de satisfaisabilité des témoins. Le coût de sa recherche intervient dans toute comparaison avec le solveur du cercle.

## En mots simples

On autorise d’abord des fractions de plusieurs façons de remplir une boîte. Ensemble, ces fractions couvrent exactement la liste des objets. Pour ranger les objets réels, il faut choisir des boîtes entières dont les contenus vont ensemble. On peut préparer une liste pour laquelle même une réserve de boîtes fixée à l’avance ne suffit pas.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — optimisation
- **Transformation** — Coder une couverture de sommets par des objets à ranger, puis décoder tout rangement assez court en une petite couverture.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Une réduction d’une cible de couverture à un seuil de boîtes permet de décoder les rangements de faible coût. — ancrage : « Tout rangement en au plus $B+c$ boîtes fournit une couverture de taille au plus $k+\rho n$. »
- **Hypothèse qui rend l’outil applicable** — Le graphe est simple et explicite, possède une arête et la cible est un entier entre zéro et le nombre de sommets. — ancrage : « La construction part d’un graphe simple explicite à $n$ sommets, avec au moins une arête, et d’une cible entière $0\leq k\leq n$. »
- **Forme d’obstacle levé** — Il fallait exclure tous les rangements proches du coût fractionnaire, même ceux qui utiliseraient d’autres agencements. — ancrage : « Pour chaque entier $c\geq 0$, il existe une liste finie et un entier $B$ pour lesquels le minimum fractionnaire vaut exactement $B$, tandis que le minimum entier dépasse strictement $B+c$. »
- **Ce que l’outil ne donne pas** — Le contrôle du verdict par couverture laisse ouvert le coût de la recherche d’une couverture sur les graphes obtenus.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce qu’établit le manuscrit

On dispose d’une liste explicite d’objets de tailles rationnelles écrites en binaire et de boîtes de capacité un. Le rangement réel utilise un nombre entier de boîtes. Son programme linéaire de configurations autorise, par exemple, une demi-boîte d’un agencement et une demi-boîte d’un autre, à condition de couvrir la demande de chaque objet. **Le nombre de boîtes manquantes peut dépasser toute constante fixée à l’avance.** Pour chaque entier $c\geq 0$, il existe une liste finie et un entier $B$ pour lesquels le minimum fractionnaire vaut exactement $B$, tandis que le minimum entier dépasse strictement $B+c$. L’égalité fractionnaire vaut avec des configurations par taille et avec des configurations qui distinguent les copies physiques. Tous les objets dépassent $1/6$, d’où cinq objets au plus par boîte. Prendre $c=1$ réfute la conjecture de l’arrondi supérieur augmenté d’une boîte. [M1, p. 1–2, définition 1.1 et théorème 1.2]

La construction part d’un graphe simple explicite à $n$ sommets, avec au moins une arête, et d’une cible entière $0\leq k\leq n$. Une couverture est un ensemble de sommets qui rencontre chaque arête. Pour $c\geq0$ entier et $\rho>0$ fixés, le manuscrit produit en temps polynomial $5B$ objets. Une couverture de taille au plus $k$ donne un rangement en $B$ boîtes. Tout rangement en au plus $B+c$ boîtes fournit une couverture de taille au plus $k+\rho n$. Les constantes du coût dépendent de $c$ et $\rho$. Sur le graphe complet à quatre sommets, avec $k=2$, le mélange à parts égales de deux états de chaque sommet couvre exactement les objets. Chaque configuration contenant au plus cinq objets, sa valeur totale ne peut descendre sous $5B/5=B$. Or une couverture réelle exige trois sommets, et $2+4/8=5/2<3$ pour $\rho=1/8$. Cela exclut tous les rangements en au plus $B+c$ boîtes. [M1, p. 8, théorème 3.1, p. 17–19, proposition 5.1, p. 23, équation (7.1)]

Pour chaque entier $c\geq0$ fixé, distinguer les instances qui tiennent dans $B$ boîtes de celles qui en exigent strictement plus de $B+c$ est NP-difficile, avec $B$ fourni. Cette preuve utilise une promesse d’écart sur la proportion de clauses satisfaisables. Un algorithme déterministe polynomial garantissant partout au plus $\mathrm{OPT}+C$ boîtes, pour une constante absolue $C$, existe si et seulement si P = NP. L’écart d’intégralité précédent vaut indépendamment de cette égalité. [M1, p. 2, théorème 1.3 et corollaire 1.4, p. 24–25, démonstrations.] [Préprint M1, version du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Additive-hardness-and-unbounded-configuration-gaps-in-bin-packing-September-24-2026/Additive-hardness-and-unbounded-configuration-gaps-in-bin-packing-September-24-2026.pdf)

## Ce que l’on peut vérifier sur le cercle du laboratoire

**Fait du laboratoire.** CYC-0029 impose sur dix lampes deux clauses par trio consécutif, pour exclure les trios constants. Imposer les huit clauses signées sur les lampes 1, 4 et 7 élimine tout modèle. Enlever la seule clause entièrement positive laisse 21 modèles. En général, le cycle décide les cercles reconnus en temps $2^t$ fois un polynôme en la longueur de l’entrée, avec $t$ clauses supplémentaires. [[2 - Constatations du laboratoire/2026-11-28-cercle-cache-et-regles-transversales|Fiche du cycle]] · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0029.md)

**Transfert.** Le §7.2 de M1 offre un contrôle exact du verdict. Pour une formule à $M\geq1$ clauses de trois littéraux, créer un triangle par clause, puis relier les occurrences de littéraux opposés. Un ensemble indépendant choisit au plus un littéral par clause et ses choix peuvent tous être rendus vrais. Réciproquement, une affectation donne un sommet indépendant par clause satisfaite en y choisissant un littéral vrai. La couverture minimale vaut donc $3M-\mathrm{MAXSAT}$, où $\mathrm{MAXSAT}$ compte les clauses simultanément satisfaisables au mieux. Le surplus au-dessus de $2M$ est exactement le nombre minimal de clauses violées. [M1, p. 24, équations (7.2)–(7.3)]

| Clauses ajoutées au cercle | Clauses totales $M$ | Maximum satisfait sur 1 024 réglages | Modèles complets | Couverture minimale | Cible $2M$ |
|---|---:|---:|---:|---:|---:|
| Sept, sans la clause entièrement positive | 27 | 27 | 21 | 54 | 54 |
| Les huit signes | 28 | 27 | 0 | 57 | 56 |

Avec $\rho=1/96$, le second graphe a 84 sommets et $56+84/96=56+7/8<57$. Pour tout $c$ fixé, le théorème 3.1 transporte donc le premier témoin vers un rangement en $B$ boîtes et le second vers une instance exigeant plus de $B+c$ boîtes, avec le seuil $B$ propre à chaque instance. Une seule clause violée sur un cercle arbitrairement grand ne garantit plus le dépassement de $\rho n$ à $\rho$ fixé.

**Verdict.** Le graphe de M1 fournit une vérification des deux décisions de CYC-0029 et mesure leur écart à la satisfaisabilité. Pour en tirer un solveur plus rapide, il faudrait encore calculer la couverture sur ces graphes à un coût inférieur à celui de la méthode du cercle. La question P contre NP reste ouverte.

**Contrôles et portée.** Lecture ciblée du texte paginé de M1 et contrôle visuel à 200 dpi des pages PDF 2, 8, 23 et 24. À partir du cœur du fichier du laboratoire, j’ai énuméré les 1 024 affectations de chaque variante, puis construit une couverture de la taille indiquée et vérifié chacune de ses 270 ou 294 arêtes. La minimalité suit de l’équation (7.3) et du maximum énuméré. Les grandes instances de boîtes n’ont pas été matérialisées. L’index officiel répertorie la déclaration Lean `OAI.BinPackingGap.main_results`. Sa compilation n’a pas été vérifiée ici. Un seul lecteur a effectué les contrôles, sans audit indépendant. [Témoin à dix lampes](../../../laboratoire/07_EXPERIMENTS/CYC-0029/temoin-10.cnf)

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques et leurs renvois dans le texte de [M1, bibliographie p. PDF 25–26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Additive-hardness-and-unbounded-configuration-gaps-in-bin-packing-September-24-2026/Additive-hardness-and-unbounded-configuration-gaps-in-bin-packing-September-24-2026.pdf#page=25).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J. M. Anthonisse, *[A note on equivalent systems of linear Diophantine equations](https://ir.cwi.nl/pub/28046)* | 1973 | L’agrégation en grande base encode plusieurs équations entières dans une taille rationnelle (M1, §3.3). | à verser |
| Parinya Chalermsook et Julia Chuzhoy, *[Resource minimization for fire containment](https://doi.org/10.1137/1.9781611973075.108)* | 2010 | Le comptage des branches disjointes inspire les deux arbres concurrents du lemme 2.1 (M1, §2). | à verser |
| P. C. Gilmore et R. E. Gomory, *[A linear programming approach to the cutting-stock problem](https://doi.org/10.1287/opre.9.6.849)* | 1961 | Le programme par configurations reprend le modèle de découpe qui sert de minimum fractionnaire (M1, §1.1). | à verser |
| Johan Håstad, *[Some optimal inapproximability results](https://doi.org/10.1145/502090.502098)* | 2001 | L’écart de satisfaisabilité de son théorème 6.5 fournit les instances difficiles de la seconde réduction (M1, §7.2). | à verser |
| Klaus Jansen, Lis Pirotton et Malte Tutas, *[The support of bin packing is exponential](https://doi.org/10.4230/LIPIcs.ESA.2025.48)* | 2025 | Précédent de l’encodage arithmétique en rangement. M1 redémontre la version à cinq objets (§3.3). | à verser |
| Richard M. Karp, *[Reducibility among combinatorial problems](https://doi.org/10.1007/978-1-4684-2001-2_9)* | 1972 | Le complément du graphe de compatibilité devient un graphe sur les occurrences des littéraux (M1, §7.2). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-118/README.md`](../../../fiches/openai-math-118/README.md)
