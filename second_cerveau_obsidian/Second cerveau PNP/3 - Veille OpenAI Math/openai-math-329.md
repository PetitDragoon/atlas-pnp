---
aliases:
  - "Famille 329 · Combien de copies d’un cube faut-il pour recouvrir un corps convexe ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-329/README.md"
---

# Famille 329 · Combien de copies d’un cube faut-il pour recouvrir un corps convexe ?

Statut — Appui local à la borne de CYC-0037 sur les états d’une lecture du cercle  
Relevé — 2026-11-28  
Mots-clés — entropie métrique, polaire, recouvrement, suffixe séparateur, lecture déterministe  
Concepts — borne, compression, coupure, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 47)

## Questions et réponses

**Peut-on choisir deux constantes qui comparent les nombres de copies nécessaires pour deux recouvrements, quelle que soit la dimension ?** Même si l’un des corps est un cube, toute paire de constantes proposée échoue dans une dimension convenable. À échelle fixée, le rapport des deux entropies peut même tendre vers zéro.

**Peut-on majorer uniformément l’entropie de recouvrement d’un convexe par celle de ses polaires ?** Pour tout choix des deux constantes proposées dans l’inégalité de Pietsch, le manuscrit trouve une dimension, un corps convexe symétrique et un cube qui violent cette majoration.

**Pourquoi une erreur uniforme strictement inférieure à un demi distingue-t-elle encore deux préfixes ?** Une clause de leur différence fournit un suffixe donnant les réponses zéro et un. Leurs intervalles d’approximation de rayon strictement inférieur à un demi sont disjoints.

## En mots simples

Pour couvrir une forme, on peut déplacer plusieurs copies d’une autre forme jusqu’à ce qu’elles la recouvrent. On voudrait estimer ce coût en échangeant les rôles des deux formes après avoir pris leurs polaires. La preuve construit un tableau dont les lignes sont si éloignées que chacune exige sa propre copie du cube. Du côté des colonnes, une courte liste suffit à approcher bien plus de points. En augmentant la dimension, on rend les deux coûts incompatibles avec toute comparaison uniforme.

## Le résultat du manuscrit

Combien de copies translatées d’un objet \(B\) faut-il pour couvrir un objet \(A\) ? Le minimum est \(N(A,B)\). Les centres peuvent se trouver n’importe où. Son logarithme naturel est l’entropie de recouvrement. Le polaire \(K^\circ\) d’un corps convexe \(K\) regroupe les vecteurs \(y\) tels que \(\langle x,y\rangle\le1\) pour tout \(x\in K\). La conjecture de Pietsch demandait si l’on pouvait estimer l’entropie de \(K\) recouvert par \(L\) à partir de celle de \(L^\circ\) recouvert par un multiple de \(K^\circ\), avec des constantes valables dans toutes les dimensions.

**M1, unique manuscrit.** Pour tous réels \(a,b\ge1\), il existe une dimension entière \(n\ge1\) et un corps convexe compact \(K\subset\mathbb R^n\), symétrique autour de l’origine et d’intérieur non vide, tels que, pour le cube \(L=[-1,1]^n\),

\[
\log N(K,L)>b\,\log N(L^\circ,a^{-1}K^\circ).
\]

C’est la borne supérieure conjecturée qui échoue. La dimension dépend des constantes proposées. À \(a\) fixé, les auteurs construisent même une suite où le rapport de l’entropie polaire à l’entropie initiale tend vers zéro. La dimension est le nombre de colonnes d’une matrice finie construite dans la preuve. L’énoncé ne fixe aucun codage algorithmique des corps. [M1, p. 1, théorème 1.1, et p. 12–13, choix des paramètres](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf)

Le lemme 2.1 distingue deux coûts sur une même matrice réelle. Si deux lignes distinctes diffèrent d’au moins 1 sur une coordonnée, les lignes multipliées par 3 sont à distance au moins 3 pour la norme du maximum. Un translaté du cube unité a pour diamètre 2 et couvre au plus une de ces lignes. Du côté des colonnes, les auteurs construisent des fonctions de distance sur des graphes issus de partitions. Pour approcher une combinaison positive de masse au plus 1, ils choisissent une partition présente sauf sur une petite masse et codent des représentants de classes. La liste obtenue, de taille \(Q\), donne une erreur uniforme d’au plus \(3\theta\), où \(\theta\) borne la fraction de partitions omises. En séparant coefficients positifs et négatifs, les combinaisons de somme des valeurs absolues au plus 1 ont une liste de taille au plus \(Q^2\) et d’erreur au plus \(6\theta\). Des formes multilinéaires sur un corps fini fournissent suffisamment de lignes séparées pour faire échouer la comparaison. [M1, p. 4–5, lemme 2.1, p. 6, proposition 3.2, p. 9, corollaire 3.3, et p. 11–13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf)

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Comparer sur une même matrice le nombre de lignes séparées et le coût de description des combinaisons de colonnes.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Construire des lignes séparées à l’aide de formes multilinéaires sur un corps fini. — ancrage : « Des formes multilinéaires sur un corps fini fournissent suffisamment de lignes séparées pour faire échouer la comparaison. »
- **Hypothèse qui rend l’outil applicable** — La séparation des lignes dépasse le diamètre d’une copie du cube après changement d’échelle. — ancrage : « Un translaté du cube unité a pour diamètre 2 et couvre au plus une de ces lignes. »
- **Forme d’obstacle levé** — Le coût du recouvrement polaire peut devenir négligeable devant celui du recouvrement initial. — ancrage : « À \(a\) fixé, les auteurs construisent même une suite où le rapport de l’entropie polaire à l’entropie initiale tend vers zéro. »
- **Ce que l’outil ne donne pas** — La compression des colonnes dépend de la structure des profils de distance.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le point de contact avec CYC-0037

**Fait du laboratoire.** Sur le cercle à \(6t\) lampes en trois bandes, chaque clause positive porte sur trois ports, un par bande. Après la première bande, les \(t\) ports lus peuvent avoir satisfait n’importe quel sous-ensemble \(S\) des clauses. Pour tester si \(j\in S\), le suffixe \(y_j\) met à zéro les ports futurs de la clause \(j\), à un ceux des autres clauses, et fait suivre chaque port de son complément. Toutes les fenêtres de trois lampes contiennent ainsi deux valeurs opposées. Le mot est accepté exactement quand \(j\in S\). Le cycle en déduit \(2^t\) comportements distincts à cette coupure de l’ordre physique. Un comptage dans l’ordre replié traite ces mêmes supports en \(O(t)\) additions. [Démonstration de CYC-0037, § 3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Transfert.** Prenons pour ligne \(R_S\) les réponses du préfixe aux suffixes, avec 0 pour refus et 1 pour acceptation. Si \(S\ne S'\), une clause de leur différence symétrique fournit une coordonnée \(y_j\) où les réponses diffèrent de 1. On peut reprendre l’argument de diamètre du lemme 2.1 sans construire les corps convexes. Un même vecteur réel ne peut approcher deux de ces lignes avec erreur uniforme \(\varepsilon<1/2\), car l’inégalité triangulaire donnerait \(1\le2\varepsilon\). Il faut donc encore \(2^t\) profils si l’on veut seulement approcher toutes les réponses avec cette précision. Le seuil est exact. Le profil constant \(1/2\) approche toutes les lignes à erreur \(1/2\). Cette conclusion concerne le nombre de profils à la coupure spécifiée. La compression des **colonnes** de M1 suppose des profils de distance issus de partitions, hypothèse qui reste à établir pour la matrice du cercle.

**Vérification sur douze lampes.** Pour \(t=2\), j’ai énuméré les 256 suffixes de huit bits pour les quatre préfixes formés de deux paires port–complément. Le test évalue directement les douze fenêtres circulaires et les deux clauses. Sur les seules colonnes \(y_1,y_2\), les quatre lignes restreintes valent \(00,01,10,11\). Sur les 256 colonnes, les six distances entre lignes valent toutes 1.

**Verdict.** Le lemme de diamètre explique pourquoi même des résumés réels d’erreur strictement inférieure à un demi doivent distinguer les préfixes de CYC-0037. La borne dépend de l’ordre de lecture et laisse ouverte la complexité du comptage général.

**Portée des contrôles.** J’ai rapproché le texte paginé des images originales du théorème p. 1 et du lemme p. 4, puis relu les quantificateurs, le sens du rapport p. 13 et le cas limite \(\varepsilon=1/2\). L’index officiel associe au résultat la déclaration Lean « OAI.MetricEntropyDuality.exists_entropy_duality_counterexample_with_covers ». J’ai vérifié cette entrée, sans consulter de journal de compilation ni recompiler la preuve. La contre-lecture et l’énumération proviennent du même lecteur. [Index officiel de formalisation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf) et les passages où le manuscrit emploie chaque travail.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J. T. Schwartz, *Fast probabilistic algorithms for verification of polynomial identities* | 1980 | [M1, réf. Sch80, p. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf#page=9) · Borne le nombre de zéros d’un polynôme non nul sur le corps fini, dans le lemme 4.1. | [[2 - Constatations du laboratoire/2026-11-29-resolution-kakeya-sur-les-corps-finis\|Emploi de la borne sur les zéros]] |
| Richard Zippel, *Probabilistic algorithms for sparse polynomials* | 1979 | [M1, réf. Zip79, p. 2, 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf#page=2) · Antécédent de l’évaluation aléatoire cité pour la borne de zéros que M1 redémontre. | [[2 - Constatations du laboratoire/2026-11-29-resolution-kakeya-sur-les-corps-finis\|Emploi de la borne sur les zéros]] |
| Miguel Ferrero et Artibano Micali, *Sur les n-applications* | 1979 | [M1, réf. FM79, p. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf#page=10) · Récupère une forme multilinéaire symétrique sur sa diagonale lorsque la factorielle est inversible. | à verser |
| Aleš Drápal et Petr Vojtěchovský, *Symmetric multilinear forms and polarization of polynomials* | 2009 | [M1, réf. DV09, p. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf#page=10) · Donne la formulation par polarisation de cette récupération, vérifiée ici sur les coordonnées. | à verser |
| S. Artstein, V. Milman, S. Szarek, N. Tomczak-Jaegermann, [*On convexified packing and entropy duality*](<https://arxiv.org/abs/math/0407238v1>) | 2004 | [M1, réf. AMSTJ04, p. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf#page=14) · Le théorème 2 de dualité pour l’empilement convexifié donne la comparaison auxiliaire malgré l’échec pour le recouvrement ordinaire. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-329/README.md`](../../../fiches/openai-math-329/README.md)
