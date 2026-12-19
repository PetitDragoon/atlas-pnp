---
aliases:
  - "Résolution · Un ensemble qui contient une droite dans chaque direction occupe-t-il presque tout l’espace fini ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-resolution-kakeya-sur-les-corps-finis.md"
---

# Résolution · Un ensemble qui contient une droite dans chaque direction occupe-t-il presque tout l’espace fini ?

Statut — Résultat publié (Dvir, *Journal of the AMS*, 2009), lu dans le rendu HTML d’arXiv, version 3, par un agent Claude le 29 novembre 2026.  
Relevé — 2026-11-29  
Mots-clés — ensemble de Kakeya, corps finis, conjecture de Wolff, méthode polynomiale, polynôme de petit degré qui s’annule, comptage de paramètres, partie homogène de plus haut degré, Schwartz–Zippel, algébrisation, contradiction, borne par le nombre de monômes  
Concepts — transfert, borne, comptage
Repasse — 2026-12-02, GPT (repasse complète, lot 1)

## Questions et réponses
**Comment montrer qu’un ensemble qui contient une droite entière dans chaque direction occupe une part fixe de tout l’espace ?** En supposant l’ensemble petit et en fabriquant un polynôme de petit degré qui s’annule sur lui : il en existe un dès qu’il y a plus de monômes que de points. Comme l’ensemble contient une droite dans chaque direction, ce polynôme s’annule sur ces droites entières, ce qui force sa partie de plus haut degré à s’annuler partout. Le polynôme est alors nul, ce qui contredit son choix.

**Que démontre Dvir sur les ensembles de Kakeya dans 𝔽ⁿ par la méthode polynomiale ?** Que tout ensemble de Kakeya K dans 𝔽ⁿ, avec |𝔽| = q, vérifie |K| ≥ Cₙ qⁿ⁻¹ (théorème 1), puis |K| ≥ Cₙ qⁿ (théorème 3) grâce à une remarque d’Alon et de Tao. Cₙ ne dépend que de n.

**Où cette méthode s’arrête-t-elle ?** Elle utilise qu’un polynôme d’une variable de degré inférieur à q, nul sur les q points d’une droite, est nul. Dans l’espace réel, les droites ont une infinité de points et les ensembles de Kakeya sont mesurés par leur dimension : l’argument ne s’y transporte pas tel quel.

## En mots simples

On place dans un espace fini une droite complète dans chaque direction possible, en les superposant autant qu’on veut, et l’on demande combien de points cela occupe au minimum. Les méthodes de comptage faisaient chevaucher les droites et ne garantissaient qu’une puissance de la taille de l’espace nettement inférieure à la dimension. La solution consiste à supposer l’ensemble petit, puis à trouver une équation simple que tous ses points vérifient. La présence d’une droite entière dans chaque direction contraint tellement cette équation qu’elle devient triviale. La contradiction montre que l’ensemble n’était pas petit.

## Ce qui a débloqué

- **Familles** — algébrisation, contradiction
- **Sphère de départ** — combinatoire et graphes (géométrie combinatoire sur les corps finis ; motivation : analyse harmonique du cas réel)
- **Transformation** — remplacer l’ensemble par un polynôme de petit degré qui s’annule sur lui, et la condition « une droite dans chaque direction » par l’annulation des coefficients de ce polynôme le long des droites
- **Sphère d’accueil** — algèbre (polynômes sur un corps fini)
- **Outil** — comptage de paramètres : un système linéaire avec plus d’inconnues (les coefficients) que d’équations (les points) a une solution non nulle ; lecture du coefficient dominant le long d’une droite, qui donne la partie homogène de plus haut degré ; Schwartz–Zippel dans la version du théorème 2 — ancrage : « Si |K| est inférieur au nombre de monômes de degré au plus q − 1 en n variables, un polynôme P non nul de degré au plus q − 1 s’annule sur K, par comptage de paramètres. »
- **Hypothèse qui rend l’outil applicable** — le corps est fini, donc une droite a exactement q points, et un polynôme d’une variable de degré au plus q − 1 qui s’annule en q points est nul — ancrage : « Le polynôme a ↦ P(b + a·y), de degré au plus q − 1, s’annule en q points : il est nul. »
- **Forme d’obstacle levé** — il fallait montrer qu’une réunion de droites très chevauchantes reste grosse, alors qu’on savait seulement compter les chevauchements, ce qui perdait une puissance de la taille — ancrage : « Les méthodes de comptage faisaient chevaucher les droites et ne garantissaient qu’une puissance de la taille de l’espace nettement inférieure à la dimension. »
- **Ce que l’outil ne donne pas** — la conjecture de Kakeya dans l’espace réel ; une constante Cₙ explicite dans les énoncés, la preuve du théorème 3 donnant toutefois une borne binomiale explicite
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Comment la preuve marche

Preuve du théorème 3 (section 1.1, remarque d’Alon et de Tao) :

1. Si |K| est inférieur au nombre de monômes de degré au plus q − 1 en n variables, un polynôme P non nul de degré au plus q − 1 s’annule sur K, par comptage de paramètres.
2. Écrire P comme somme de ses parties homogènes P₀, …, P_{q−1}.
3. Pour chaque direction y, K contient une droite {b + a·y}. Le polynôme a ↦ P(b + a·y), de degré au plus q − 1, s’annule en q points : il est nul.
4. Son coefficient en a^{q−1} vaut P_{q−1}(y). Donc P_{q−1} s’annule en tout point, et, ses degrés partiels étant inférieurs à q, c’est le polynôme nul.
5. On recommence avec les parties de degré inférieur. P se réduit à une constante, nulle puisque P s’annule sur K : contradiction.

Le théorème 2 (section 2) traite les ensembles où seule une proportion δ des directions a une droite remplie à une proportion γ. Il emploie un polynôme homogène, l’homogénéité pour propager les zéros, et le lemme de Schwartz–Zippel (lemme 2.1) pour conclure.

## Travaux antérieurs employés

Liste établie d’après la [bibliographie de Dvir, version 3](https://arxiv.org/html/0803.2336v3), le § 1.1 pour le théorème 3 et le § 2 pour le théorème 2. La communication privée est documentée par Dvir.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| N. Alon et T. Tao, *Communication privée à Z. Dvir* | 2008 | Leur observation donne le théorème 3. L’annulation sur une droite entière force le coefficient dominant à s’annuler dans sa direction. En répétant l’argument, on élimine toutes les composantes homogènes. | non versé : communication privée rapportée au § 1.1 |
| J. T. Schwartz, *Fast probabilistic algorithms for verification of polynomial identities* | 1980 | Au § 2, le lemme 2.1 borne le nombre de zéros d’un polynôme non nul. Il donne la contradiction finale pour les droites partiellement remplies du théorème 2. | [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation\|borne sur les zéros dans la vérification d’identités]] |
| R. Zippel, *Probabilistic algorithms for sparse polynomials* | 1979 | Seconde source du même lemme 2.1. Le degré borne la proportion de zéros, même quand une partie seulement des directions est représentée. | [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation\|borne sur les zéros dans la vérification d’identités]] |

## Ce qui avait échoué avant

- Wolff (1999) pose la question sur les corps finis et obtient Cₙ q^{(n+2)/2}.
- Meilleure borne générale avant Dvir : Cₙ q^{4n/7}, par Rogers et par Mockenhaupt et Tao, d’après Katz et Tao. Ces travaux s’appuyaient sur un lemme de combinatoire additive sur les sommes A + r·B, dont l’idée remonte à Bourgain.
- Il s’agissait de tentatives arrêtées, pas d’une impossibilité : rien n’interdisait la borne qⁿ, atteinte à constante près.


## Corrections

- 2 décembre 2026 : signalé par la repasse GPT (lot 1), vérifié sur la source et corrigé par l’auteur de la fiche. « Ce que l’outil ne donne pas » écrivait « une constante Cₙ explicite dans l’article ». Les énoncés laissent Cₙ symbolique, mais la preuve du théorème 3 minore |K| par un coefficient binomial explicite en q et n ([Dvir, version 3](https://arxiv.org/abs/0803.2336v3)).

## Sources

- Zeev Dvir, « On the size of Kakeya sets in finite fields », *Journal of the AMS* 22 (2009), 1093–1097 ; [arXiv 0803.2336](https://arxiv.org/abs/0803.2336), version 3, sections 1, 1.1 et 2 `[lu]` (rendu HTML d’arXiv, par un agent). La version arXiv lue énonce qⁿ⁻¹ au théorème 1 et qⁿ au théorème 3, la version publiée met qⁿ en avant.
- Fiche voisine du carnet sur le cas réel : [[3 - Veille OpenAI Math/openai-math-074|famille 074, segments dans toutes les directions]].
- Méthode : [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]].

## Autres questions

**Quelle proportion des points d’un espace fini faut-il garder pour contenir une droite entière dans chaque direction, même si les droites se recouvrent ?** À dimension fixée, la proportion est minorée par une constante positive indépendante de la taille du corps. Quand il y a plus de coefficients disponibles que de points, une équation de petit degré s’annule sur l’ensemble. Sur chaque droite entière, son coefficient dominant est nul. Toutes les directions étant représentées, on élimine ainsi chaque degré.

## Liaisons

- éclaire : [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ?]] (illustre la méthode décrite dans)
- compare : [[3 - Veille OpenAI Math/openai-math-074|Famille 074 · Combien de place occupent des segments dans toutes les directions ?]] (compare la version sur les corps finis aux résultats euclidiens de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-resolution-kakeya-sur-les-corps-finis.md`](../../../fiches/2026-11-29-resolution-kakeya-sur-les-corps-finis.md)
