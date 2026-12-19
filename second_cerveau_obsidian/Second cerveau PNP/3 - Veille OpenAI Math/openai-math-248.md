---
aliases:
  - "Famille 248 · Le groupe de Thompson F et l’annulation par translation"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-248/README.md"
---

# Famille 248 · Le groupe de Thompson F et l’annulation par translation

Statut — Prépublication mathématique. Appui à une étape de comptage du cycle 43.

Relevé — 2026-11-28

Mots-clés — groupe de Thompson, moyennabilité, critère de Følner, différence symétrique, solde signé

Concepts — borne, comptage, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 39)

## Questions et réponses

**Peut-on trouver des ensembles finis que chacune des translations imposées change dans une proportion aussi petite qu’on le souhaite ?** Pour le groupe considéré, le manuscrit construit des translations qui empêchent cette approximation. Quel que soit l’ensemble fini non vide choisi ensuite, au moins une de ces translations change une proportion d’éléments supérieure ou égale à une constante positive fixée.

**Comment la preuve de non-moyennabilité de F utilise-t-elle une boule de Hilbert ?** Une moyenne approximativement invariante donnerait des points presque fixes pour une application lipschitzienne spécialement choisie dont le déplacement est uniformément positif.

**Quand deux termes du solde signé du cycle 43 s’annulent-ils par translation ?** Une translation préservant leur poids et changeant leur signe les apparie avec contributions opposées. Seuls les termes non appariés peuvent encore contribuer au solde.

## En mots simples

On choisit quelques déplacements, puis on essaie de former une collection finie qui change très peu sous chacun d’eux. Si l’essai réussissait avec une erreur arbitrairement petite, deux moyennes devraient devenir arbitrairement proches. Or la construction les compare grâce à une application qui déplace chaque point d’une distance minimale fixée. Il y a donc toujours au moins un déplacement qui modifie une part mesurable de la collection.

## Ce que démontre le manuscrit

Peut-on choisir une collection finie de transformations de façon que chacune de plusieurs translations données la modifie aussi peu qu’on le souhaite, en proportion de sa taille ? Une réponse positive est nécessaire à la moyennabilité d’un groupe discret. L’unique manuscrit de cette famille répond par la négative pour le groupe de Thompson $F$. Ses éléments sont les homéomorphismes croissants de $[0,1]$, affines sur un nombre fini de morceaux, dont les points de rupture sont des rationnels dyadiques et les pentes des puissances entières de deux. [M1, p. 1, critère (1.1) et théorème 1.1.] [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Thompsons-group-F-is-nonamenable-September-23-2026/paper.pdf)

La preuve fixe une application de constante de Lipschitz $L>0$ qui déplace tout point de la boule unité d’un espace de Hilbert réel d’au moins $\delta>0$. L’annexe en construit une avec $\delta=1/2$. Pour un entier $D\ge2$ tel que $D>4L^2/\delta^2$, les auteurs construisent un ensemble fini $S$ de translations. Pour **tout** ensemble fini non vide $A\subset F$, la proposition 2.3 donne

$$
\max_{h\in S}\frac{|hA\mathbin{\triangle}A|}{|A|}
\ \ge\ \frac{\delta^2/L^2-4/D}{4(1-1/D)}\ >\ 0.
$$

La différence symétrique compte les éléments perdus ou gagnés. $S$ et la borne sont fixés avant $A$. Seule la finesse de la partition dyadique utilisée pour traiter simultanément $A$ et ses translatés peut dépendre de $A$. La taille qui intervient dans la moyenne est le cardinal $|A|$. Le théorème porte sur un groupe fixé. [M1, p. 4, (2.3)–(2.5) ; p. 5, proposition 2.3 ; p. 8, proposition A.1.]

Le passage réutilisable apparaît p. 5. En comparant les sommes d’une même fonction à valeurs dans $[-1,1]$ sur $A$ et $hA$, les éléments communs s’annulent, si bien que l’écart des sommes est au plus $|hA\triangle A|$. La preuve l’applique aux corrélations entre deux intervalles dyadiques strictement séparés, transportés sur une paire de référence. Les intervalles emboîtés échappent à cette comparaison, mais ils occupent exactement $D$ des $D^2$ termes du produit mixte. Une fois les corrélations communes annulées, l’estimation de la distance entre moyennes contredirait le déplacement minimal $\delta$ si toutes les frontières étaient trop petites. Les conséquences pour les représentations et la percolation utilisent deux théorèmes compagnons. [M1, p. 4, lemme 2.2 ; p. 5, (2.7) ; p. 6, (2.10)–(2.14) ; p. 7, figure 1 et (2.15)–(2.16) ; pp. 7–8, corollaires 3.1–3.2.]

## Ce qui a débloqué

- **Familles** — contradiction, approximation
- **Sphère de départ** — algèbre
- **Transformation** — Comparer les corrélations sur des ensembles translatés au déplacement minimal d’une application sur une boule.
- **Sphère d’accueil** — analyse
- **Outil** — Annuler les corrélations communes pour comparer la distance des moyennes au déplacement minimal. — ancrage : « Une fois les corrélations communes annulées, l’estimation de la distance entre moyennes contredirait le déplacement minimal $\delta$ si toutes les frontières étaient trop petites. »
- **Hypothèse qui rend l’outil applicable** — L’application sur la boule a un déplacement uniformément positif et une constante de Lipschitz finie. — ancrage : « La preuve fixe une application de constante de Lipschitz $L>0$ qui déplace tout point de la boule unité d’un espace de Hilbert réel d’au moins $\delta>0$. »
- **Forme d’obstacle levé** — Empêcher qu’un ensemble fini soit presque conservé par toutes les translations choisies. — ancrage : « Une fois les corrélations communes annulées, l’estimation de la distance entre moyennes contredirait le déplacement minimal $\delta$ si toutes les frontières étaient trop petites. »
- **Ce que l’outil ne donne pas** — Dans l’application aux circuits, les différences entre classes translatées restent à estimer quand les degrés ne sont pas déjà calculés.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## L’opération commune avec le cycle 43

**Fait du laboratoire.** À 49 entrées et au budget de 49 portes, le cycle 43 ramène certaines classes de circuits au passage de 5 à 6 portes sur quatre entrées. Trois entrées forment un triple et la quatrième commande un sélecteur. Dans une classe de paramètre $h$, les 256 octets $b$ représentent toutes les tables possibles sur le triple. Le degré $j_b$ compte combien de ses huit voisins atteignent le coût 6 lorsque $b$ a le coût 5. Il vaut zéro hors de la couche retenue. Le cycle calcule le solde $C$ en additionnant les degrés des octets de poids pair et en retranchant ceux de poids impair. Pour certains $h$ de poids impair, une inversion du sélecteur préserve les degrés en échangeant les signes. [Démonstration du cycle 43, §§ 1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0043.md)

**Transfert de (2.7).** Pour chaque seuil $t=1,\ldots,8$, prendre $A_t=\{b:j_b\ge t\}$ et traduire cet ensemble par XOR avec un masque $q$ de poids impair. Le signe $(-1)^{|b|}$ change sous cette translation, où $|b|$ désigne le nombre de bits à un. La somme signée sur le translaté est donc l’opposée de celle sur $A_t$. En soustrayant les deux sommes, l’intersection s’annule exactement comme dans M1. Chaque degré $j_b$ figurant dans $j_b$ seuils, on obtient

$$
|C|\ \le\ \tfrac12\sum_{t=1}^{8}
   |A_t\triangle(A_t\oplus q)|.
$$

Le facteur $1/2$ vient du changement de signe. Un seuil vide contribue zéro. Une symétrie exacte annule le solde. Une symétrie partielle donne une borne dès que l’on sait compter les éléments qui échappent à l’appariement.

**Test sur deux classes du cycle.** J’ai recalculé les coûts des 65 536 tables sur quatre entrées avec le programme du laboratoire. Pour chaque classe $h$, l’octet bas de la table vaut $b$ et son octet haut vaut $b\oplus h$. Les entiers du tableau sont en base dix. La borne par effectifs utilise seulement les huit tailles $|A_t|$ et vaut $\sum_t\min(|A_t|,256-|A_t|)$. [Calcul des coûts et des degrés](../../../laboratoire/07_EXPERIMENTS/solde_selecteur_biaise.py)

| Classe $h$ | Masque $q$ | Sources de coût 5 | Borne par effectifs | Borne par translation | Solde exact $C$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 80 | 4 | 0 | 0 |
| 6 | 35 | 108 | 248 | 152 | 40 |

Dans la première classe, les quatre degrés non nuls valent un. Les paires $(104,105)$ et $(150,151)$ s’annulent et reproduisent le témoin publié par les agents. Dans la seconde, les tailles des différences symétriques sont $80,96,64,48,16,0,0,0$. Leur somme vaut 304. Le masque 35, de poids trois, donne donc 152. Cette seconde classe montre à la fois le gain sur la borne par effectifs et la marge qui subsiste jusqu’au solde 40. Une fois les degrés connus, on peut sommer les signes directement. L’intérêt pour une classe plus grande dépend de la possibilité de borner ces différences **sans** calculer tous les degrés. [Témoin du cycle et résultats archivés](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0043-selecteurs.txt)

**Verdict.** La comparaison de deux sommes translatées de M1 explique un certificat d’annulation de CYC-0043 et donne une borne vérifiable lorsque des paires échappent au certificat. La non-moyennabilité de $F$ ne donne aucune estimation des défauts d’appariement dans les classes de circuits restantes. Le solde global et la question P contre NP demeurent ouverts. [Bilan et obstacle du cycle 43](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0043.md)

## Portée des contrôles

Lecture du texte paginé des 13 pages du PDF, dont la bibliographie aux pp. 12–13. Relecture sur rendus à 200 dpi des pp. 4–7, avec contrôle de l’ordre des quantificateurs, du sens de la borne et des paires emboîtées de la figure 1. Pour les deux classes, le calcul des écarts de degrés par paire et le décompte par seuils donnent les mêmes bornes. L’index de la publication répertorie la déclaration Lean `OAI.ThompsonNonamenability.thompson_F_nonamenable_composition` dans `OAI/GroupTheory/Thompson/Main.lean`. Ce relevé atteste son inscription au catalogue. Je n’ai consulté aucun journal de compilation et n’ai pas recompilé la preuve. La contre-lecture et les calculs sont ceux d’un seul lecteur. [Index de formalisation de la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et ses renvois dans le texte, à la révision citée dans la fiche. Les numéros entre crochets sont ceux des manuscrits. [M1, p. 12–13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Thompsons-group-F-is-nonamenable-September-23-2026/paper.pdf#page=12)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Y. Benyamini, Y. Sternfeld, *[Spheres in infinite-dimensional normed spaces are Lipschitz contractible](<https://doi.org/10.1090/S0002-9939-1983-0699410-7>)* | 1983 | M1 [2] · L’existence d’une application lipschitzienne à déplacement positif est l’ingrédient du lemme 1.2, reconstruit en annexe. | à verser |
| J. W. Cannon, W. J. Floyd, W. R. Parry, *[Introductory notes on Richard Thompson’s groups](<https://www.imo.universite-paris-saclay.fr/~emmanuel.breuillard/Cannon.pdf>)* | 1996 | M1 [5] · Le modèle des partitions dyadiques permet de restreindre et transporter simultanément des intervalles (§ 2.1). | à verser |
| Erling Følner, *[On groups with full Banach mean value](<https://doi.org/10.7146/math.scand.a-10442>)* | 1955 | M1 [7] · La moyennabilité imposerait des parties finies presque invariantes pour toutes les translations choisies (p. 1). | à verser |
| Justin Tatch Moore, *[Amenability and Ramsey theory](<https://doi.org/10.4064/fm220-3-6>)* | 2013 | M1 [14] · Le théorème 1.2 donne la version par translations à gauche du critère utilisé dans (1.1). | à verser |
| OpenAI, *[Nonuniqueness of percolation on nonamenable quasi-transitive graphs](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/paper.pdf>)* | 2026 | M1 [16] · Après la non-moyennabilité, son corollaire 1.2 donne les conclusions de percolation (§ 3.2). | [[3 - Veille OpenAI Math/openai-math-214\|fiche de la famille 214]] |
| OpenAI, *[Unitarizability implies amenability for discrete groups](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Unitarizability-Implies-Amenability-for-Countable-Groups-September-23-2026/paper.pdf>)* | 2026 | M1 [17] · Après la non-moyennabilité, son théorème 1.1 donne une représentation non unitarisable (§ 3.1). | [[3 - Veille OpenAI Math/openai-math-251\|fiche de la famille 251]] |

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-solde-signe-et-selecteurs-biaises|De combien la compensation de deux orientations resserre-t-elle le passage 49→50 ?]] (borne l’annulation partielle par translation des classes de sélecteurs étudiées dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-248/README.md`](../../../fiches/openai-math-248/README.md)
