---
aliases:
  - "Famille 058 · Revêtements universels semi-algébriques et symétrie des domaines bornés"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-058/README.md"
---

# Famille 058 · Revêtements universels semi-algébriques et symétrie des domaines bornés

Statut — Lecture ciblée de deux prépublications · aucun appui établi pour une conclusion P/NP  
Relevé — 2026-11-28  
Mots-clés — Kollár–Pardon, revêtement universel, domaine symétrique, quotient compact, 3-SAT  
Concepts — promesse, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 21)

## Questions et réponses

**Quand des inégalités polynomiales et un quotient compact imposent-ils une symétrie autour de chaque point d’un domaine borné ?** Le second manuscrit traite un domaine non vide et connexe sur lequel le groupe agit proprement discontinûment. Il construit un modèle quadratique et en déduit une involution holomorphe autour de chaque point.

**En quoi consiste la symétrie locale d’un domaine borné symétrique ?** Chaque point est un point fixe isolé d’une involution holomorphe du domaine. Ces domaines figurent parmi les facteurs des revêtements universels semi-algébriques classés.

**Pourquoi les seize modèles encodés par x(x−1)=0 ne vérifient-ils pas les hypothèses de M2 ?** Ils forment seize points isolés, alors que M2 suppose la connexité. En ne gardant que la case 11, l’hypothèse de non-vacuité devient le verdict que le cycle doit calculer.

## En mots simples

Un domaine borné peut avoir un bord compliqué même si quelques conditions polynomiales le décrivent. On suppose que des transformations du domaine permettent de le ramener à un quotient compact. La preuve examine alors le domaine près du bord et y fait apparaître un modèle quadratique. Elle en déduit que chaque point du domaine est le point fixe isolé d’une symétrie.

## Ce qui a débloqué

- **Familles** — transformation, géométrisation
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — analyse (domaines complexes)
- **Outil** — En dimension positive, passer à un modèle quadratique et appliquer le théorème de Vey. — ancrage : « En dimension complexe $n\geq1$, la preuve construit un modèle quadratique avec $k$ directions normales, $1\leq k\leq n$, et $n-k$ directions tangentielles, puis y applique le théorème de Vey. »
- **Hypothèse qui rend l’outil applicable** — Sur le domaine borné semi-algébrique non vide et connexe du deuxième manuscrit, disposer d’une action proprement discontinue à quotient compact. — ancrage : « S’il existe un groupe de biholomorphismes qui agit proprement discontinûment sur $U$ avec quotient compact, alors $U$ est lisse et biholomorphe à un domaine borné symétrique. »
- **Forme d’obstacle levé** — Déduire une symétrie en chaque point d’hypothèses globales sur le domaine et son quotient. — ancrage : « S’il existe un groupe de biholomorphismes qui agit proprement discontinûment sur $U$ avec quotient compact, alors $U$ est lisse et biholomorphe à un domaine borné symétrique. »
- **Ce que l’outil ne donne pas** — L’application aux affectations discrètes demanderait une autre représentation, qui conserve le verdict recherché.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

M1 sépare le facteur symétrique, les directions affines et le facteur projectif compact du revêtement universel. Le modèle quadratique décrit ici intervient dans la preuve indépendante de M2 [M1, théorème 1.1 et §8 ; M2, théorèmes 5.2 et 6.1].

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits ([M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Semialgebraic-universal-covers-of-normal-projective-varieties-September-24-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symmetry-of-semialgebraic-bounded-domains-with-compact-quotient-September-24-2026/paper.pdf)) et les passages qui emploient ces travaux. Les renvois dans le tableau ouvrent le passage du manuscrit à la révision citée. La [liste complète des 62 travaux](../../../laboratoire/02_LITERATURE/revetements-semi-algebriques-et-domaines-bornes-travaux-anterieurs.md) détaille leur rôle pour chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Kollár et Pardon, *Algebraic varieties with semialgebraic universal cover* | 2012 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Semialgebraic-universal-covers-of-normal-projective-varieties-September-24-2026/build/sections/compact.tex#L204) Critère de fibration holomorphe pour le morphisme vers une base à revêtement contractile. | à verser |
| OpenAI, *The abelianity conjecture for special compact Kähler manifolds* | 2026 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Semialgebraic-universal-covers-of-normal-projective-varieties-September-24-2026/build/main.tex#L122) Rend virtuellement abélien le groupe de la variété compacte spéciale. | [[3 - Veille OpenAI Math/openai-math-057\|Fiche 057]] |
| Vey, *Sur la division des domaines de Siegel* | 1970 | [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symmetry-of-semialgebraic-bounded-domains-with-compact-quotient-September-24-2026/build/05_symmetry.tex#L27) Déduit la symétrie du modèle quadratique admettant le quotient requis. | à verser |

## Ce que démontrent les manuscrits

Un ensemble semi-algébrique se décrit par un nombre fini d’égalités et d’inégalités polynomiales réelles combinées par « et », « ou » et « non ». Les deux textes demandent quelle géométrie une telle description impose à un espace complexe, sous des hypothèses supplémentaires. Dans un domaine borné symétrique, chaque point est un point fixe isolé d’une symétrie holomorphe qui, appliquée deux fois, donne l’identité. [M1 et M2, p. 1 de chaque PDF]

**M1 — Quels espaces peuvent être des revêtements universels ?** Pour toute variété complexe projective, normale et connexe $X$, son revêtement universel ordinaire $\widetilde X$ est biholomorphe à un ouvert semi-algébrique d’une variété projective **si et seulement si** il existe un entier $m\geq 0$, un domaine borné symétrique $D$ et une variété projective normale simplement connexe $F$ tels que $\widetilde X\simeq D\times\mathbb C^m\times F$. L’ouverture s’entend dans la topologie complexe usuelle. L’équivalence est holomorphe dans les deux sens. Les transformations du revêtement peuvent ne pas être algébriques. Chacun des facteurs $D$ et $F$ peut se réduire à un point, et $F$ peut avoir des singularités. La preuve isole d’abord le domaine symétrique, puis sépare les directions affines et le facteur compact. Elle utilise notamment un résultat externe sur les groupes fondamentaux de certaines variétés kählériennes compactes. [M1, p. 1, théorème 1.1, p. 2 et p. 60, §8] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Semialgebraic-universal-covers-of-normal-projective-varieties-September-24-2026/paper.pdf)

**M2 — Quand un domaine borné est-il symétrique ?** Soit $U$ un ouvert non vide, connexe, semi-algébrique et borné dans un plongement algébrique fermé d’une variété affine complexe réduite. S’il existe un groupe de biholomorphismes qui agit proprement discontinûment sur $U$ avec quotient compact, alors $U$ est lisse et biholomorphe à un domaine borné symétrique. Les stabilisateurs finis sont permis, même si le quotient a des singularités. En dimension zéro, $U$ est un point. En dimension complexe $n\geq1$, la preuve construit un modèle quadratique avec $k$ directions normales, $1\leq k\leq n$, et $n-k$ directions tangentielles, puis y applique le théorème de Vey. M2 répond à une question distincte de Kollár et Pardon et sa preuve est indépendante de la classification de M1. [M2, p. 1, théorème 1.1, p. 2, p. 18, théorème 5.2, et p. 21–22, théorème 6.1 et application] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symmetry-of-semialgebraic-bounded-domains-with-compact-quotient-September-24-2026/paper.pdf)

## Confrontation avec les deux lampes du laboratoire

**Fait du laboratoire.** Le cycle 18 reçoit les clauses explicites d’une formule satisfaisable et deux bits de sortie qui valent chacun 1 dans la moitié des modèles complets. Il demande s’il existe un modèle où tous deux valent 1. Il ramène toute 3-SAT à cette question en conservant son nombre de solutions dans la case 11. Sur le témoin à trois bits, j’ai énuméré les huit affectations et les deux positions de la première lampe. Pour la formule qui impose les trois bits à 1, la seconde lampe copie la première sur une affectation et l’inverse sur sept. Les effectifs dans l’ordre 00, 01, 10, 11 sont donc $(1,7,7,1)$. En ajoutant la clause qui impose aussi le premier bit à 0, ils deviennent $(0,8,8,0)$. Dans les deux montages, chaque lampe reste allumée huit fois sur seize. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0018/spec.md) · [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Réduction et témoins]]

**Inférence de transfert.** Les combinaisons booléennes de conditions polynomiales offrent un langage commun. On peut représenter un bit par l’équation $x(x-1)=0$. Avec cet encodage direct, les seize modèles de chaque montage forment seize points isolés. Leur ensemble entier échoue à l’hypothèse de connexité de M2. Si l’on prend seulement la case 11, la non-vacuité requise par M2 est précisément la réponse recherchée. M1 demanderait pour sa part de construire un revêtement universel de variété projective normale connexe dont un facteur permette de lire cette réponse. Les textes ne fournissent ni cette traduction ni son coût. Les dimensions géométriques de leurs théorèmes ne mesurent pas la longueur en bits du fichier de clauses, qui gouverne le temps polynomial du cycle.

**Verdict.** Aucun appui établi pour décider la coïncidence, renforcer le cycle 18 ou conclure sur P contre NP.

## Étendue des vérifications

Les textes paginés comportent 65 pages pour M1 et 23 pour M2, conformément aux PDF. La lecture a porté sur les énoncés, les introductions et les passages de preuve cités. J’ai confronté les deux théorèmes 1.1 et le théorème 5.2 de M2 aux pages rendues à 200 dpi. La contre-lecture a vérifié le sens de l’équivalence de M1, les cas de dimension zéro, la non-vacuité et les stabilisateurs de M2. Le calcul des lampes porte sur le témoin indiqué. Cette vérification par un seul lecteur laisse ouvertes la reproduction des démonstrations et leur évaluation indépendante.

L’index Lean figé (`formalization.yaml`, version du dépôt `3344da59991ed94f9ba711217b29c1d760badfa6`) associe à M2 la déclaration `OAI.Release061.main` dans `OAI/Analysis/SymmetricDomains/Main.lean`. Le titre de M1 n’apparaît pas dans la liste des sources. Pour M2, le contrôle porte sur la déclaration répertoriée. La compilation par un tiers n’a pas été vérifiée et aucune compilation locale n’a été effectuée.

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-058/README.md`](../../../fiches/openai-math-058/README.md)
