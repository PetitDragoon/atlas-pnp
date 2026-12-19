---
aliases:
  - "Famille 187 · Former un serpent en 21 coups malgré chaque riposte"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-187/README.md"
---

# Famille 187 · Former un serpent en 21 coups malgré chaque riposte

Statut — Fiche de lecture avec reproduction du certificat à 21 coups et appui local au cycle 35

Relevé — 2026-11-28

Mots-clés — Snaky, jeu Maker–Breaker, stratégie, intersection, clauses du cercle

Concepts — borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 33)

## Questions et réponses

**Comment former une figure de six cases en un nombre borné de coups face à un adversaire libre de jouer sur tout le quadrillage ?** Le premier joueur prépare plusieurs suites gagnantes et occupe les cases communes aux régions dont elles ont besoin. Après chaque riposte, il peut continuer dans une région épargnée. Depuis le quadrillage vide, cette stratégie termine la figure en au plus vingt et un coups du premier joueur, quelles que soient les ripostes légales.

**Comment le pivot de Snaky protège-t-il une suite gagnante contre toute riposte ?** Après le pivot, Maker possède toutes les cases communes aux régions des suites candidates. Toute riposte légale évite donc au moins une région, dont la suite gagne dans le délai prévu. Les 21 coups comptent uniquement les coups de Maker.

**Que prouve l’intersection vide des quatre ensembles de violations du cycle 35 ?** Chaque mot licite satisfait au moins une des quatre clauses. Les deux premières violations forceraient le bit 3 à un et les deux dernières le forceraient à zéro. Compter les mots satisfaisant les quatre clauses demande le complément de l’union, qui en donne 88.

## En mots simples

Le joueur prépare plusieurs façons de terminer le serpent. Il combine ces suites à un moment où toutes les cases communes aux régions à protéger lui appartiennent. Son adversaire ne peut alors pas gêner toutes les suites en posant une seule pierre. Le joueur choisit après la riposte celle qu’il peut poursuivre. En comptant la plus longue suite à chaque choix, on obtient un délai qui vaut pour toute la partie.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Décrire une suite par les cases requises, la région à protéger et le nombre de coups restants, puis composer ces descriptions au tour du premier joueur.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Un coup pivot réunit plusieurs continuations gagnantes. — ancrage : « Pour combiner plusieurs suites gagnantes, Maker joue un pivot. »
- **Hypothèse qui rend l’outil applicable** — Le premier joueur possède les cases requises et l’intersection des régions à protéger. — ancrage : « À cet instant, il possède toutes les cases requises par les suites et toutes les cases communes à leurs régions. »
- **Forme d’obstacle levé** — Il fallait garder une suite jouable quelle que soit la case choisie en riposte. — ancrage : « Une riposte légale échappe donc à au moins une région, dont la suite reste jouable. »
- **Ce que l’outil ne donne pas** — Les bornes fournies pour la durée et le terrain sont des bornes suffisantes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 (p. 13) et les attributions des §§2 et 5. La première construction à vingt et un coups emploie la règle du §2. L’attaque du §5 constitue un résultat local séparé. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Snaky-in-21-Maker-moves-September-25-2026/article.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Immanuel Halupczok et Jan-Christoph Schlage-Puchta, [Achieving Snaky](https://math.colgate.edu/~integers/hg2/hg2.pdf) | 2007 | [3], §3, repris dans M1 §5. L’attaque perpendiculaire depuis quatre pierres alignées précède le résultat local de la proposition 7, établi sous ses propres hypothèses. | à verser |
| Nándor Sieben, [Proof trees for weak achievement games](https://math.colgate.edu/~integers/ig7/ig7.pdf) | 2008 | [7], §§2–3, repris dans M1 §2. Les situations et l’intersection des territoires des continuations précèdent la règle de composition qui compte les coups réels du premier joueur. | à verser |

## Le résultat sur le jeu

Deux joueurs occupent à tour de rôle une case libre d’un quadrillage infini, initialement vide. Le premier, Maker, cherche à former *Snaky*, un serpent de six cases. Quatre cases sont alignées, puis deux cases de la rangée voisine prolongent la figure, la première à hauteur de la quatrième. Les translations, quarts de tour et réflexions sont permis. Le second joueur, Breaker, tente de l’en empêcher. Dans M1, l’unique manuscrit de la famille, OpenAI construit **une stratégie choisie avant la partie qui gagne contre toute suite de ripostes légales, en au plus 21 coups de Maker**. Cela donne au plus 20 ripostes et 41 coups individuels. La même borne vaut sur un terrain précis de 251 cases et sur le carré de 17 × 17 qui le contient. La forme et les règles sont fixées. La minimalité du nombre de coups et celle du terrain restent ouvertes dans l’article. [M1, p. 1, théorème 1 et p. 8, corollaire 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Snaky-in-21-Maker-moves-September-25-2026/article.pdf)

Chaque étape du certificat indique des cases que Maker doit déjà posséder, une région que Breaker doit avoir laissée libre et le nombre de coups restants. Pour combiner plusieurs suites gagnantes, Maker joue un pivot. À cet instant, il possède toutes les cases requises par les suites et toutes les cases communes à leurs régions. Une riposte légale échappe donc à au moins une région, dont la suite reste jouable. Si Maker possédait déjà le pivot, il prend une autre case libre et compte ce coup ainsi que la riposte éventuelle. À la dernière carte, 32 suites ont pour seule case commune le pivot (8, 8). La plus longue demande encore 20 coups. Deux autres constructions donnent des bornes de 25 et 35 coups par des ouvertures différentes. [M1, p. 3–4, lemme 3, p. 6–7, proposition 5 et tableau 1, p. 18, proposition 9, p. 23, théorème 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Snaky-in-21-Maker-moves-September-25-2026/article.pdf)

## Ce que le lemme apporte aux agents

**Fait du laboratoire.** Dans CYC-0035, dix lampes sont disposées en cercle. Un mot est licite si aucune fenêtre circulaire de trois lampes n’est constante. Quatre clauses supplémentaires ont pour ensembles de violation respectifs $F_1,\ldots,F_4$. Sur les 1 024 mots possibles, j’ai énuméré les 122 mots licites. Les quatre intersections triples ont pour tailles 5, 3, 2 et 1 dans l’ordre lexicographique des indices. En intersectant les ensembles de violation dans l’ordre du fichier, il reste successivement **27, 11, 5 et 0** mots. Les deux premières violations exigent des zéros aux lampes 1 et 2, ce qui force un 1 en position 3. Les deux dernières exigent des 1 aux lampes 4 et 5, ce qui force un 0 en position 3. Cette contradiction certifie la dernière valeur. [Démonstration du cycle 35, § 6](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md)

**Inférence de transfert.** Dans le lemme 3, une case représente une riposte et chaque région rassemble les ripostes capables de compromettre une suite donnée. Dans le calcul du cycle, une case est remplacée par un mot licite et une région par l’ensemble des mots qui violent une clause donnée. L’opération commune consiste à intersecter ces ensembles et à s’arrêter dès que l’intersection devient vide, car toute intersection ultérieure restera vide. Sur le témoin du cycle, cela certifie que **tout mot licite satisfait au moins une des quatre clauses**. Pour satisfaire la formule, il faut un même mot qui les satisfasse toutes. Ce second calcul porte sur le complément de l’union des violations et donne 88 mots. Le choix d’une suite après la riposte, essentiel au jeu, ne construit pas un tel mot. [Rapport du cycle 35](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0035.md)

**Verdict.** Le lemme 3 fournit un appui à la vérification du terme d’intersection quadruple déjà traité par CYC-0035. La borne de 21 coups porte sur le serpent fixé et ne donne aucune borne de temps pour SAT.

## Contrôles et portée

J’ai confronté le texte paginé aux images des pages PDF 3 et 7 rendues à 200 ppp, puis reconstruit les 722 lignes de l’annexe D. Leur empreinte SHA-256 concorde avec celle de la page 12. En appliquant la règle de composition aux six bases puis aux 722 lignes, j’ai retrouvé les 728 cartes, une dernière région de 251 cases dans le carré annoncé, un ensemble requis vide et une hauteur de 21. Hors pivot, les six groupes successifs de la dernière carte laissent 35, 31, 21, 12, 4 puis 0 cases communes. La généralisation à toutes les ripostes repose sur la preuve du lemme. Les deux autres certificats ont été lus au niveau de leurs énoncés. L’annexe C, pages 28–29, décrit une formalisation Lean de sept propriétés finies de la table à 35 coups. L’index fourni ne liste pas *Snaky* parmi les résultats principaux formalisés. La présente lecture par un seul agent comprend la reconstruction à 21 coups et l’énumération du cercle, sans compilation Lean ni audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-187/README.md`](../../../fiches/openai-math-187/README.md)
