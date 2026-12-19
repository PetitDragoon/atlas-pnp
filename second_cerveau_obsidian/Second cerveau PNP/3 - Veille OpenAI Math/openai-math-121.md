---
aliases:
  - "Famille 121 · Mesurer une distance d’édition et reconnaître un mot manquant"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-121/README.md"
---

# Famille 121 · Mesurer une distance d’édition et reconnaître un mot manquant

Statut — Prépublication. Appui limité au contrôle de l’omission unique sur des supports énumérés de CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — distance d’édition, alignement, approximation multiplicative, parité gardée, omission unique  
Concepts — borne, asymptotique, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 27)

## Questions et réponses

**Comment estimer le nombre minimal de changements entre deux chaînes sans comparer toutes les paires de positions ?** Des estimations grossières limitent les positions à examiner pour raccorder des morceaux des deux chaînes. À précision relative fixée, le temps espéré est presque linéaire et l’estimation finale respecte la précision demandée avec probabilité au moins deux tiers.

**Quelle représentation faut-il fournir à l’algorithme d’approximation de la distance d’édition ?** Les chaînes sont explicites. Pour des supports de SAT décrits par des clauses, il faut donc compter aussi le coût de production des listes avant de transférer une borne.

**Quand une distance d’édition égale à un certifie-t-elle une omission unique dans deux supports ?** Il faut encoder les mots entiers comme symboles, les trier et vérifier que les cardinaux diffèrent d’une unité. Une édition de coût un consiste alors à supprimer le mot absent.

## En mots simples

Une lettre peut être ajoutée, enlevée ou remplacée. Une insertion décale les lettres qui suivent et rend trompeuse une comparaison position par position. On commence par estimer le coût sur des morceaux pour resserrer les emplacements où chercher leurs extrémités. On obtient une estimation du nombre de changements, sans avoir à produire la suite des gestes.

## Ce qui a débloqué

- **Familles** — décomposition, approximation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Remplacer la recherche de tous les alignements par des estimations sur un arbre d’intervalles qui se précisent par étapes.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — L’arbre d’intervalles resserre la zone de recherche des extrémités d’un alignement. — ancrage : « Le manuscrit construit des estimations grossières sur un arbre d’intervalles, puis resserre les zones où il cherche les extrémités d’un alignement. »
- **Hypothèse qui rend l’outil applicable** — Les deux chaînes sont données explicitement et chaque opération sur une lettre a le même coût. — ancrage : « Chaque opération coûte un. L’unique manuscrit de la famille, *An Almost-Linear Approximation Scheme for Edit Distance* (OpenAI, 24 septembre 2026), estime ce minimum $D$ pour deux chaînes stockées explicitement. »
- **Forme d’obstacle levé** — Il fallait atteindre une précision relative fixée tout en évitant le coût d’une comparaison exhaustive. — ancrage : « À précision relative fixée, le temps espéré est presque linéaire et l’estimation finale respecte la précision demandée avec probabilité au moins deux tiers. »
- **Ce que l’outil ne donne pas** — Une valeur approchée ne livre pas l’alignement qui réalise ce coût minimum.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat du manuscrit

Combien d’insertions, de suppressions ou de substitutions d’un symbole faut-il, au minimum, pour transformer une chaîne $x$ en une chaîne $y$ ? Chaque opération coûte un. L’unique manuscrit de la famille, *An Almost-Linear Approximation Scheme for Edit Distance* (OpenAI, 24 septembre 2026), estime ce minimum $D$ pour deux chaînes stockées explicitement. Leur longueur totale est $N=|x|+|y|$. Leurs symboles sont des entiers de grandeur polynomiale en $N+2$, ce qui permet à l’alphabet de croître avec l’entrée. [M1, p. 3, théorème 1.1] [Manuscrit à la révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Almost-Linear-Approximation-Scheme-for-Edit-Distance-September-24-2026/paper.pdf)

Pour toute paire et tout rationnel $0<\varepsilon<1$, un même algorithme aléatoire rend un entier $\widehat D\geq 0$ vérifiant

$$
\Pr\!\left[D\leq\widehat D\leq(1+\varepsilon)D\right]\geq 2/3.
$$

Deux chaînes égales donnent toujours zéro. Pour chaque précision rationnelle **fixée**, le temps espéré au pire cas sur les entrées de longueur totale $N$ est $N^{1+o(1)}$ sur une machine à mots de taille logarithmique. L’espérance porte sur les tirages internes et le temps inclut la préparation, les calculs numériques et les tirages. Sous certains seuils, le programme revient au calcul exact quadratique. Le théorème ne donne ni dépendance polynomiale en $1/\varepsilon$ ni suite des opérations réalisant la distance. [M1, p. 3, théorème 1.1, p. 7, §2.2 et p. 43, théorème 10.4]

**Un lemme utilisable séparément.** Pour deux sous-chaînes, l’écart absolu des longueurs minore leur distance. En effet, seules l’insertion et la suppression changent la longueur, d’une unité chacune. En sens inverse, pour majorer la distance du parent, on peut additionner les coûts de ses morceaux et payer les écarts entre les extrémités des morceaux cibles, chevauchements compris. Le manuscrit construit des estimations grossières sur un arbre d’intervalles, puis resserre les zones où il cherche les extrémités d’un alignement. Une estimation intermédiaire peut être inférieure au coût vrai. L’encadrement probabiliste ci-dessus porte sur la sortie finale. [M1, p. 6, lemme 2.1 et équation (2.1), p. 9, théorème 3.1, p. 14, théorème 4.1 et p. 34, §8.3]

## Ce que demande CYC-0013

Le cycle reçoit des clauses et une liste de $k$ bits visibles. Son support $R$ contient chaque mot prolongeable une seule fois, quel que soit le nombre de prolongements privés. Pour un modèle candidat $T$ de parité gardée, la dernière étape doit reconnaître $R=T$ ou $R=T\setminus\{w\}$ et, dans ce second cas, rendre $w$. Avec un diagramme de décision binaire ordonné réduit pour chaque support, le cycle suit une branche de désaccord, rétablit le mot proposé et compare exactement les racines. La recherche et la vérification du candidat prennent $O(k)$ opérations de diagramme après filtrage. La projection préalable peut demander une place exponentielle. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0013/spec.md) · [Démonstration, vérification suffisante et coût](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

## Transfert et contrôle adverse

**Inférence.** Écrivons les mots distincts de chaque support par ordre lexicographique, chaque mot entier valant **un symbole**. Supposons le candidat $T$ fixé et $|T|=|R|+1$. Le lemme 2.1 donne $D\geq1$ entre les deux listes. Une distance égale à un impose alors une suppression. Réciproquement, supprimer l’unique mot absent laisse les autres dans le bon ordre, donc $D=1$. Avec $0<\varepsilon<1$, le seul entier de $[1,1+\varepsilon]$ est $1$. Sur l’événement de succès, la sortie du théorème distingue donc une omission unique de tout autre défaut de même cardinal. Pour obtenir le témoin sur listes explicites, on repère le premier décalage, ou le dernier mot si tout le préfixe coïncide, puis on vérifie que sa suppression rend les listes identiques.

**Test exact sur quatre ports.** Prenons la première coordonnée pour garde, active à zéro, avec parité paire sur les trois autres bits. Le modèle $T$ contient douze mots. J’ai calculé la distance par programmation dynamique pour chacun des $\binom{16}{11}=4\,368$ supports $R$ à onze mots. Les douze suppressions possibles donnent exactement les douze distances égales à un. À titre de contrôle adverse, enlever `0000` et `0011`, puis ajouter `0001`, garde le même effectif de onze et donne une distance de deux. Ce calcul porte sur les listes et sur la distance exacte.

**Verdict.** Le lemme fournit une caractérisation exacte et un contrôle externe du diagnostic de CYC-0013 sur ses petits supports énumérés. Un modèle idéal à $k\geq4$ ports contient déjà $3\cdot2^{k-2}$ mots. Les écrire ferait perdre le bénéfice de la représentation partagée. Sur des listes disponibles, un parcours exact suffit déjà à localiser et vérifier le mot en temps linéaire. Aucun gain de coût ni de portée pour le détecteur symbolique ou pour SAT général n’est établi. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Fiche et mesures de CYC-0013]]

**Portée de la relecture.** Lecture ciblée du texte paginé, notamment des pages PDF 3 à 7, 9, 14, 33 à 34 et 43. Contrôle visuel à 200 dpi des quantificateurs et des inégalités aux pages 3, 6 et 14. La contre-lecture a porté sur la précision fixée, les sous-estimations intermédiaires et les supports de même cardinal qui contiennent un intrus. Le petit calcul reproduit ci-dessus éprouve la traduction sur listes. L’algorithme aléatoire complet n’a pas été exécuté et cette relecture individuelle ne constitue pas un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques et leurs renvois dans le texte de [M1, bibliographie p. PDF 44–46](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Almost-Linear-Approximation-Scheme-for-Edit-Distance-September-24-2026/paper.pdf#page=44).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Alexandr Andoni, Robert Krauthgamer et Krzysztof Onak, *[Polylogarithmic approximation for edit distance and the asymmetric query complexity](https://arxiv.org/abs/1005.4033v1)* | 2010 | L’arbre de décalages et ses précisions locales donnent les premières estimations (M1, §§3.1–3.2). | à verser |
| Alexandr Andoni, Robert Krauthgamer et Krzysztof Onak, *[Streaming algorithms via precision sampling](https://arxiv.org/abs/1011.1263v2)* | 2011 | L’échantillonnage de précisions inégales sert à estimer une somme en élaguant l’arbre (M1, §3.2). | à verser |
| Marguerite Frank et Philip Wolfe, *[An algorithm for quadratic programming](https://doi.org/10.1002/nav.3800030109)* | 1956 | Le gradient conditionnel réalise l’optimisation finie de l’objectif régularisé (M1, §9). | à verser |
| Yoav Freund et Robert E. Schapire, *[A decision-theoretic generalization of on-line learning and an application to boosting](https://doi.org/10.1006/jcss.1997.1504)* | 1997 | La pondération exponentielle et son potentiel sous-tendent l’estimation d’entropie par blocs (M1, §7.2). | à verser |
| Piotr Indyk et David Woodruff, *[Optimal approximations of the frequency moments of data streams](https://www.cs.cmu.edu/afs/cs/user/dwoodruf/www/iw05.pdf)* | 2005 | Antécédent de l’échantillonnage à plusieurs échelles et à précision non uniforme (M1, §3.2). | à verser |
| Martin Jaggi, *[Revisiting Frank–Wolfe: Projection-free sparse convex optimization](https://proceedings.mlr.press/v28/jaggi13.html)* | 2013 | Le pas fixé du gradient conditionnel donne la récurrence d’erreur pour l’objectif lissé (M1, §9). | à verser |
| Xiao Mao et Aviad Rubinstein, *[Approximation schemes for edit distance and LCS in quasi-strongly subquadratic time](https://arxiv.org/abs/2603.29702v1)* | 2026 | Le contrôle des écarts de l’alignement à plusieurs échelles inspire l’arbre de comparaison pondéré (M1, §6). | à verser |
| Alexander Rakhlin et Karthik Sridharan, *[Online learning with predictable sequences](https://proceedings.mlr.press/v30/Rakhlin13.html)* | 2013 | La prédiction régularisée adapte les coûts à la variation entre étapes successives (M1, §7.2). | à verser |
| Joel A. Tropp, *[ACM 217: Probability in high dimensions](https://tropp.caltech.edu/notes/Tro21-Probability-High-LN-corr.pdf)* | 2021 | La borne de concentration du théorème 4.16 contrôle les estimations échantillonnées (M1, p. 11 et 22). | à verser |
| Robert A. Wagner et Michael J. Fischer, *[The string-to-string correction problem](https://doi.org/10.1145/321796.321811)* | 1974 | Le calcul exact quadratique évalue les petits cas et sert de recours en dessous du seuil (M1, §§1.1 et 2.2). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-121/README.md`](../../../fiches/openai-math-121/README.md)
