---
aliases:
  - "Veille OpenAI 382 · Indépendance algébrique, périodes et géométrie arithmétique des tenseurs"
origine: "laboratoire"
releve: "2026-12-13"
source: "fiches/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs.md"
---

# Veille OpenAI 382 · Indépendance algébrique, périodes et géométrie arithmétique des tenseurs

Statut — Lecture ciblée des huit notices, de la portée formelle, de plusieurs déclarations Lean et de la preuve du lemme matriciel. Manuscrits datés du 11 décembre, publiés le 12. Ni recompilation locale ni audit des huit démonstrations.  
Relevé — 2026-12-13  
Mots-clés — OpenAI Math, famille 382, Schanuel, indépendance algébrique de e et π, exponentielle complexe, transcendance, logarithmes, périodes, monodromie, Mumford–Tate, valeurs zêta impaires, base de Hoffman, Leopoldt, Gross–Kuz’min, tenseurs, congruence, rang  
Concepts — borne, transfert, verification, coupure  
Format — 2026-12-13, Codex, veille interne et lecture ciblée.

## Questions et réponses

**Comment exclure toutes les relations polynomiales entre deux nombres quand on ne peut pas essayer une infinité d’équations ?** On peut minorer le nombre de quantités algébriquement indépendantes dans un ensemble plus grand. Si les autres quantités sont déjà déterminées algébriquement, le minorant se reporte sur les deux nombres cherchés.

**Que dit la conjecture de Schanuel pour des nombres complexes et leurs exponentielles ?** Pour $n$ nombres linéairement indépendants sur les rationnels, le corps engendré par eux et leurs exponentielles a degré de transcendance au moins $n$. Les nombres initiaux peuvent, eux, vérifier des relations polynomiales.

**Que devient le coût du partage d’un indice lorsqu’une erreur de calcul et une erreur de congruence se superposent ?** Le premier manuscrit donne un minorant qui dépend du dénominateur autorisé. À une coupure fixée, la preuve passe par un mineur non nul. Cette étape porte sur une matrice avant la sommation finale.

## En mots simples

Un lien entre des nombres peut être invisible si on les regarde séparément. On les place dans un système plus grand et on cherche combien de valeurs peuvent varier indépendamment. Une relation valable pour tout le système limite cette liberté. Un minorant suffisant exclut la relation.

## Une déduction contrôlable

Dans la [cible Schanuel](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/Schanuel.lean#L35-L42), prendre $1$ et $i\pi$. Une relation rationnelle linéaire entre eux est nulle par séparation des parties réelle et imaginaire. Les exponentielles valent $e$ et $-1$. Comme $i$ est algébrique, le corps engendré a le même degré de transcendance que $\mathbb Q(e,\pi)$. Le minorant deux exclut tout polynôme rationnel non nul s’annulant en $(e,\pi)$. C’est également l’objet d’une [cible distincte](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/AlgebraicIndependenceEPi.lean).

## Les huit textes et la portée des preuves

Chaque titre renvoie à la notice et aux sources de la révision du 12 décembre.

1. [Arithmetic tensor geometry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) mesure le partage d’un indice à $d$ valeurs par le demi-périmètre de l’enveloppe convexe des points concernés multiplié par $\log_2 d$. Le texte contrôle deux erreurs, l’une en norme et l’autre divisible par une puissance de deux. [Théorème plan et paramètres](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L274).
2. [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/README.md) relie des écarts locaux à la hauteur du tenseur sur un corps de nombres totalement imaginaire.
3. [Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/README.md) transporte les relations polynomiales entre périodes à une orbite de monodromie. La dimension de cette orbite contraint le degré de transcendance.
4. [Schanuel's conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/README.md) traite l’exponentielle complexe à partir de périodes.
5. [The Mumford–Tate conjecture for abelian varieties](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/README.md) compare deux groupes associés à une variété abélienne, pour chaque premier.
6. [Algebraic independence of odd zeta values](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/README.md) annonce l’indépendance algébrique simultanée de $\pi,\zeta(3),\zeta(5),\ldots$ sur les nombres algébriques et une base des valeurs zêta multiples. [Énoncés Hoffman](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/HoffmanBasis.lean).
7. [The conjectures of Leopoldt and Gross–Kuz'min](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/README.md) obtient des formules de rang à partir des logarithmes $p$-adiques normalisés.
8. [The p-adic Schanuel conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/README.md) place les arguments dans le disque **ouvert** de convergence de l’exponentielle $p$-adique.

**Contrôle externe.** La [notice de portée 382](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) renvoie à 17 fichiers distincts. Elle exclut des cibles Comparator les bornes tensorielles générales, le théorème de monodromie, Mumford–Tate et la décidabilité du corps réel exponentiel. Le [relevé de Sutherland](https://math.mit.edu/~drew/schanuel/) du 12 décembre à 22 h 01 UTC marque les neuf cibles complexes affichées comme réussies. Un rejeu global du noyau Lean est encore en cours sur cet instantané. Le contrôle porte sur les énoncés encodés.

## Ce que le carnet savait déjà

Par mots, « Schanuel » ne donnait rien. Par le sens, « Comment certifier que des nombres et leurs exponentielles sont algébriquement indépendants ? » ramenait en tête l’arithmétisation de preuves interactives. En revanche « tenseurs demi-périmètre » retrouvait la [[3 - Veille OpenAI Math/openai-math-379|famille 379]]. Sa géométrie exacte sert de point de comparaison aux deux erreurs.

## Ce qui reste à vérifier

- **Familles** — géométrisation, approximation
- **Sphère de départ** — algèbre
- **Sphère d’accueil** — géométrie et topologie, théorie des nombres

**[Lecture interne]** Le [[2 - Constatations du laboratoire/2026-12-13-methode-rang-de-coupure-et-deux-erreurs|test de rang]] isole la condition sur les dénominateurs. Le cycle 69 demande la valeur après contraction, qui peut s’annuler même avec une identité de rang plein. La [[2 - Constatations du laboratoire/2026-12-13-veille-openai-383-abc-effectif-et-exceptions|preuve directe d’abc]] et le [[2 - Constatations du laboratoire/2026-12-13-veille-openai-384-riemann-etendue-dedekind|manuscrit sur les zêtas de Dedekind]] réutilisent effectivement cette géométrie. Pour eux, la parenté ressort des textes sources.

## Liaisons

- prolonge : [[3 - Veille OpenAI Math/openai-math-379|Famille 379 — Géométrie des tenseurs, circuits arithmétiques et tournesols]] (prolonge le coût géométrique du partage exact par une comparaison autorisant deux erreurs dans le cadre arithmétique de la famille 382)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs.md`](../../../fiches/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs.md)
