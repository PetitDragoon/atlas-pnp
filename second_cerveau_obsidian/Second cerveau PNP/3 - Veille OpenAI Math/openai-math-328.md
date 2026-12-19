---
aliases:
  - "Famille 328 · Points fixes et équilibre des signes sur une orbite"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-328/README.md"
---

# Famille 328 · Points fixes et équilibre des signes sur une orbite

Statut — Appui local sur une compensation déjà démontrée dans CYC-0027.
Relevé — 2026-11-28
Mots-clés — point fixe commun, application non expansive, espace réflexif, translation, parité
Concepts — transfert, comptage, borne
Repasse — 2026-12-03, GPT (repasse complète, lot 46)

## Questions et réponses

**Comment garantir qu’une famille de transformations qui commutent et n’augmentent aucune distance laisse au moins un même point en place ?** Le manuscrit le démontre sur un convexe non vide, fermé et borné d’un espace réel réflexif, avec la norme donnée. Il obtient aussi une rétraction non expansive sur l’ensemble des points fixes communs.

**Quand une famille d’applications non expansives admet-elle un point fixe commun ?** Le manuscrit le garantit pour des applications commutant deux à deux sur un convexe non vide fermé borné d’un espace de Banach réel réflexif.

**Que montrent les poids trois et quatre des deux tranches du noyau sur quatre entrées ?** Le coefficient cubique est la parité des huit sorties d’une tranche. Les deux poids ont des parités opposées, donc échanger les deux valeurs de la quatrième entrée échange les deux signes.

## En mots simples

Une transformation peut déplacer chaque point de très peu alors qu’on cherche un point qu’elle laisse exactement en place. S’il n’y en avait aucun, on pourrait isoler un ensemble invariant minimal dans lequel les points presque fixes finissent loin de chaque point choisi à l’avance. Les auteurs organisent les choix successifs en arbre et montrent qu’il reste à chaque profondeur un chemin compatible avec toutes les contraintes rencontrées. La compacité permet alors de garder un seul témoin le long d’une branche. Ce témoin devrait donner des valeurs à la fois éloignées de zéro et tendant vers zéro.

## Ce qui a débloqué

- **Familles** — contradiction, compacité et limite
- **Sphère de départ** — analyse
- **Transformation** — Ramener un contre-exemple à un convexe minimal, puis convertir des témoins à profondeur finie en un témoin commun sur une branche.
- **Sphère d’accueil** — analyse
- **Outil** — La compacité faible donne sur la branche un témoin dont les évaluations violent leur convergence vers zéro. — ancrage : « La compacité faible fournit finalement un témoin que les formes linéaires d’une branche évaluent toujours à au moins $1/2$, alors que leurs valeurs tendent vers zéro. »
- **Hypothèse qui rend l’outil applicable** — Le domaine est un convexe non vide fermé borné d’un espace réel réflexif, et les applications non expansives commutent deux à deux pour le résultat commun. — ancrage : « Le manuscrit le garantit pour des applications commutant deux à deux sur un convexe non vide fermé borné d’un espace de Banach réel réflexif. »
- **Forme d’obstacle levé** — Garder un témoin commun au-delà de chaque profondeur finie pour obtenir la contradiction. — ancrage : « À chaque profondeur, il reste un chemin avec un témoin commun. La compacité faible fournit finalement un témoin que les formes linéaires d’une branche évaluent toujours à au moins $1/2$, alors que leurs valeurs tendent vers zéro. »
- **Ce que l’outil ne donne pas** — Dans le transfert à une orbite finie, l’invariance impose des poids uniformes. Le signe moyen dépend encore de la parité des tranches.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat du manuscrit

Une transformation qui conserve ou diminue toutes les distances doit-elle laisser au moins un point à sa place ? L’unique manuscrit de la famille répond oui dans le cadre suivant. Soit $X$ un espace de Banach réel réflexif, autrement dit un espace normé complet que l’application canonique identifie à son bidual. Soit $C\subseteq X$ non vide, fermé pour la norme, borné et convexe. Pour toute application $F:C\to C$ telle que $\|F(a)-F(b)\|\leq\|a-b\|$ pour tous $a,b\in C$, il existe $x\in C$ tel que $F(x)=x$. La norme est celle donnée sur $X$. Dans les mêmes conditions, toute famille d’applications non expansives qui commutent deux à deux possède un point fixe commun. Il existe même une rétraction non expansive de $C$ sur l’ensemble de ces points, qui laisse chacun d’eux en place. L’énoncé porte aussi sur la dimension infinie et ne spécifie aucune taille d’entrée ni durée de calcul. [M1, p. 1, théorème 1.1 et corollaire 1.2] [Manuscrit d’OpenAI du 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fixed-Points-of-Nonexpansive-Maps-in-Reflexive-Banach-Spaces-September-24-2026/paper.pdf)

La preuve suppose l’existence d’un contre-exemple et le ramène à un convexe invariant minimal de diamètre un. Dans ce convexe, toute suite dont le déplacement tend vers zéro s’éloigne de chaque point prescrit jusqu’à la distance un [M1, p. 3–4, lemmes 2.2–2.3]. Les auteurs construisent un point d’ancrage que des moyennes finies peuvent approcher à une précision prescrite, même si les seuils des choix successifs dépendent des choix précédents [M1, p. 8, lemme 3.5]. Dans un arbre de tels choix, ils remplacent les feuilles une à une. Les variations successives à la racine s’additionnent par télescopage. Le déficit moyen total est au plus $5/128$. Une feuille dont le chemin échoue à un des tests contribue au moins la moitié de son poids à ce déficit. Les feuilles en échec ont donc un poids total au plus $5/64$. À chaque profondeur, il reste un chemin avec un témoin commun. La compacité faible fournit finalement un témoin que les formes linéaires d’une branche évaluent toujours à au moins $1/2$, alors que leurs valeurs tendent vers zéro. C’est la contradiction [M1, p. 14, proposition 5.1, p. 16–17, équations (5.10)–(5.11)].

## Opération du laboratoire

Le cycle 27 étudie le passage d’une fonction booléenne $F$ de coût minimal $M$ à $F\oplus x_1x_2x_3$ de coût $M+1$, le coût étant le nombre de portes. Son solde compte les extrémités de signe positif moins celles de signe négatif. Le signe est $(-1)^t$, où $t$ est le coefficient du monôme cubique des trois entrées distinguées. Inverser une entrée extérieure préserve les deux coûts et commute avec le basculement du monôme. Pour une famille précise du rapport B et $n\geq4$, au rayon $M=n$, cette symétrie échange deux signes opposés. Le rapport compte exactement $2(n-3)$ extrémités de chaque signe dans cette famille. [Rapport B, noyau et prolongement](../../../laboratoire/03_EXPLORATION/TEAM_B/CYC-0027.md) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0027.md)

## Transfert et vérification sur quatre entrées

Sur une orbite finie $O$ de fonctions sous les translations extérieures, prenons pour $C$ les distributions de probabilité sur $O$, dans l’espace euclidien $\mathbb R^O$. Chaque translation permute les coordonnées, donc conserve les distances, et ces permutations commutent. Le corollaire 1.2 donne une distribution fixe commune. Comme toute fonction de l’orbite s’obtient à partir de toute autre par translation, l’invariance impose la même masse à chacune, soit $1/|O|$. Calculer le signe moyen revient alors à compter les deux orientations sur cette orbite avec leurs poids exacts.

Pour voir quand ce calcul donne zéro, reprenons le noyau du rapport B, $K(x,y,z,w)=(x\lor y)\land(\neg z\lor(w\land\neg x))$. Sur les huit triplets $(x,y,z)$, le nombre de sorties à un vaut **3** pour $w=0$ et **4** pour $w=1$. Le coefficient cubique d’une tranche est la parité de ces huit valeurs. Les deux fonctions $K(x,y,z,w)$ et $K(x,y,z,1-w)$ ont donc des signes $-1$ et $+1$ sur la tranche $w=0$. Sur cette orbite de taille deux, la distribution fixe vaut $(1/2,1/2)$ et le signe moyen vaut zéro. L’hypothèse décisive est le changement de parité entre les deux tranches. Une orbite dont toutes les tranches ont la même parité admet tout autant une distribution fixe, mais son signe moyen a valeur absolue un. [Noyau et preuve des coûts 4 et 5](../../../laboratoire/03_EXPLORATION/TEAM_B/CYC-0027.md)

**Verdict.** Le corollaire donne une autre justification de la moyenne uniforme utilisée par les agents. Le calcul des signes explique l’annulation sur la famille B, qui compte 92 extrémités de chaque signe à $n=M=49$. L’existence d’un point fixe ne borne ni le biais des autres orbites ni leur contribution au solde total. Ce transfert conserve le statut de C-238. [Audit du cycle 27](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0027-audit.md)

**Contrôles.** Le texte paginé du manuscrit a servi à suivre l’argument. Les pages PDF 1 et 16 ont été relues sur des rendus à 200 ppp pour les quantificateurs, le sens des inégalités et les constantes. Une énumération locale des seize affectations du noyau a retrouvé les poids 3 et 4. Les minima de portes proviennent du rapport B. L’index public associe au manuscrit la déclaration Lean `OAI.ReflexiveFixedPoints.exists_fixedPoint_of_canonicallyReflexive` dans `OAI/Analysis/Nonexpansive/Main.lean`. Cette lecture de l’index atteste la déclaration répertoriée. Aucune compilation locale, vérification d’un journal de compilation tiers ou relecture indépendante de la présente fiche n’a été effectuée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages de démonstration de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fixed-Points-of-Nonexpansive-Maps-in-Reflexive-Banach-Spaces-September-24-2026/paper.pdf). Les repères entre crochets reprennent les entrées de la bibliographie.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Ronald E. Bruck, Jr., *A common fixed point theorem for a commuting family of nonexpansive mappings* | 1974 | [3] · Son théorème 1 donne le point fixe commun et la rétraction une fois établie la propriété de point fixe requise sur les convexes invariants. | à verser |
| Ronald E. Bruck, Jr., *A common fixed-point theorem for compact convex semigroups of nonexpansive mappings* | 1975 | [4] · Le §3 reprend l’estimation de composition pour les points presque fixes et construit son semi-groupe de transformations. | à verser |
| Robert Ellis, *Distal transformation groups* | 1958 | [7] · Le lemme 3.3 adapte l’argument d’idempotent dans un semi-groupe compact à la convention de composition du manuscrit. | à verser |
| Kazimierz Goebel, *On the structure of minimal invariant sets for nonexpansive mappings* | 1975 | [9] · Le lemme 2.3 reprend le comportement diamétral des points presque fixes. Le lemme 3.1 reprend la construction des résolvantes. | à verser |
| L. A. Karlovitz, *Existence of fixed points of nonexpansive mappings in a space without normal structure* | 1976 | [13] · Le lemme 2.3 redémontre le résultat sur les distances à une suite presque fixe dans un convexe invariant minimal. | à verser |
| W. A. Kirk, *A fixed point theorem for mappings which do not increase distances* | 1965 | [14] · La preuve reprend la réduction à un convexe invariant minimal avant de construire ses témoins par compacité. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-328/README.md`](../../../fiches/openai-math-328/README.md)
