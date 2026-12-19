---
aliases:
  - "Résolution · Peut-on montrer sans hypothèse qu'une formule n'est pas facile à prouver, sans savoir si elle est vraie ?"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante.md"
---

# Résolution · Peut-on montrer sans hypothèse qu'une formule n'est pas facile à prouver, sans savoir si elle est vraie ?

Statut — Résultat publié (Lu, Santhanam et Tzameret, arXiv:2509.16824v1, 20 septembre 2025 ; présenté à ITCS 2026 selon une notice, mention absente du texte). Lu en entier sur les 55 pages du texte extrait, le 11 décembre 2026, par un lecteur (agent Claude Opus). PDF téléchargé avec l'accord de l'auteur du carnet (« Oui, les deux »). Rédigé par le lead de la route « Montrer qu'une réfutation est longue ». Aucun contradicteur. Cette fiche sert au cadrage de T2.  
Relevé — 2026-12-11  
Mots-clés — AC⁰[p]-Frege, preuves algébriques de profondeur constante, IPS, circuits algébriques de profondeur constante, permanent, Limaye–Srinivasan–Tavenas, Forbes, diagonalisation, pari à deux issues, formule DNF de validité inconnue, amplification de profondeur, nécessité, rang tensoriel, principe du rang itéré, PCR, conjecture de Razborov, conjecture de Krajíček, corps finis, grands corps  
Concepts — borne, transfert, meta, barriere  
Repasse — 2026-12-11, lead de la route des preuves (Claude Opus), fiche écrite au format de la repasse  

## Questions et réponses

**Peut-on démontrer, sans aucune hypothèse, qu'une famille de formules n'a pas de preuves courtes dans un système donné, sans savoir si ces formules sont vraies ?** Oui. On obtient seulement que les formules ne sont pas faciles : ou bien ce sont des tautologies difficiles, ou bien ce ne sont pas des tautologies. Pour que ce soit sans hypothèse, il faut qu'une borne de circuits soit déjà démontrée, et elle sert de point d'appui.

**Que démontrent Lu, Santhanam et Tzameret ?** Pour tout premier p, il existe une suite explicite de DNF, de validité inconnue, qui n'a pas de preuves AC⁰[p]-Frege de taille polynomiale, pour une infinité de tailles (théorème 1.1, corollaire 5.7). Ces formules disent : « les preuves algébriques de profondeur constante ne réfutent pas brièvement l'énoncé "le permanent a de petits circuits de profondeur d" ». Le point d'appui est la borne de Limaye, Srinivasan et Tavenas, et de Forbes : le permanent n'est pas calculé par de petits circuits algébriques de profondeur constante.

**Qu'est-ce que l'article ne donne pas ?** On ne sait pas si les DNF sont des tautologies. Les auteurs en donnent seulement des indices : c'est le cas si un principe de rang tensoriel est difficile, et des variantes plus faibles sont démontrées, mais à partir de deux manuscrits non publiés. Les formules ont une taille exponentielle en n. La profondeur d′ qui convient existe sans être identifiée. Le cas p = 2 pose un problème non traité, puisque le permanent n'y est pas VNP-complet.

## En mots simples

C'est la même idée de miroirs que dans la [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|fiche des formules itérées]], avec une différence décisive. Là-bas, il fallait supposer VP ≠ VNP, une grande conjecture. Ici, on remplace cette conjecture par un théorème déjà démontré : le permanent n'a pas de petits circuits algébriques de faible profondeur (Limaye, Srinivasan et Tavenas 2021 ; Forbes 2024). On obtient alors, sans rien supposer, une famille de formules qui ne peut pas être facile pour AC⁰[p]-Frege.

Dans la métaphore de Floki, on n'a pas trouvé d'île, mais on a démontré qu'une certaine zone de la carte n'est pas de la terre ferme facile : c'est soit une île escarpée, soit de l'eau.

## Ce qui a débloqué

- **Familles** — transformation, logique
- **Sphère de départ** — logique et preuve (complexité des preuves : AC⁰[p]-Frege, preuves algébriques de profondeur constante, par diagonalisation)
- **Transformation** — une borne inférieure de circuits algébriques de profondeur constante, déjà démontrée, devient une « non-facilité » en complexité des preuves, par diagonalisation et formalisation interne de Grochow–Pitassi
- **Sphère d’accueil** — algèbre (complexité algébrique : bornes de Limaye, Srinivasan et Tavenas, et de Forbes ; VNP-complétude du permanent ; circuits universels de profondeur constante)
- **Outil** — le lemme 5.4 (Grochow–Pitassi en profondeur constante, formalisé dans le système), composé avec une réfutation courte supposée et la correction d'IPS — ancrage : « On obtient alors, sans rien supposer, une famille de formules qui ne peut pas être facile pour AC⁰[p]-Frege. »
- **Hypothèse qui rend l'outil applicable** — une borne de circuits déjà démontrée pour la classe visée (ici VAC⁰), et une simulation qui préserve la profondeur entre AC⁰[p]-Frege et IPS de profondeur constante en caractéristique p (théorème 5.6) — ancrage : « Ici, on remplace cette conjecture par un théorème déjà démontré : le permanent n'a pas de petits circuits algébriques de faible profondeur (Limaye, Srinivasan et Tavenas 2021 ; Forbes 2024). »
- **Forme d'obstacle levé** — pour obtenir une borne de preuve sans condition, il fallait d'habitude une tautologie connue et un argument de preuve « à la main » ; ici aucune borne de preuve n'est démontrée à la main — ancrage : « c'est soit une île escarpée, soit de l'eau »
- **Ce que l'outil ne donne pas** — le statut de tautologie ; des formules de taille polynomiale en n ; une borne pour une formule naturelle déjà connue comme vraie ; quoi que ce soit au-delà de la profondeur constante, faute de borne de circuits démontrée pour les classes plus grandes
- **Rapport aux barrières** — relativisation : non analysé (absente du texte) ; preuves naturelles : non analysé (absente du texte ; Pich et Santhanam 2019 n'est cité qu'une fois, comme autre usage de la diagonalisation) ; algébrisation : non analysé (absente du texte)

## Définitions exactes

- **ckt_d(perm_n, s)** : CNF qui dit que le permanent n × n a un circuit algébrique de profondeur d et de taille s sur 𝔽_p.
- **ref-IPS_d(φ, t)** : CNF qui dit que φ a une réfutation IPS de profondeur d et de taille t.
- **ψ_{d,d′,n} := ref-IPS_{d′}(ckt_d(perm_n, n^{O(1)}), N^{O(1)})**, avec N = |ckt_d(perm_n, n^{O(1)})| = O(2^{n^{O(1)}}). La DNF φ_n du théorème 1.1 est sa négation (note 4). Les auteurs préviennent que ces O(1) sont informels.
- **Version formelle** : Φ_{t,l,Δ′,n,s,Δ}, l'encodage CNF de IPSref(t, Δ′, l, φ^scnf_{n,s,l,Δ}). Elle tronque les coefficients aux monômes de degré au plus l = ⌈r^ε⌉. Sa taille vaut O(q·2^{(n+l)l}·poly(t, Δ)·|F|·N) : elle est exponentielle en n.

## Les énoncés

- **Théorème 5.3.** Soit q un premier constant. Pour toute constante Δ, il existe des constantes c₁ et Δ′ telles que, pour toute constante c₂ assez grande et toutes constantes Δ″ et c₀, pour une infinité de n, t(n), s(n) avec t(n) > |φ^scnf_{n,s,l,Δ}|^{c₁} et n^{c₁} < s(n) < n^{c₂}, la formule Φ_{t,l,Δ′,n,s,Δ} n'a aucune réfutation IPS de taille au plus |Φ|^{c₀} et de profondeur au plus Δ″.
- **Corollaire 5.7 (théorème 1.1).** Il se déduit du théorème 5.3 par la simulation de Grochow et Pitassi : en caractéristique p, IPS p-simule AC⁰[p]-Frege, et la profondeur d devient O(d).
- **Amplification existentielle de profondeur** (§ 1.3.1). Il existe une profondeur fixe d′ telle que, si IPS de profondeur d′ échoue sur certaines bornes du permanent, aucune profondeur constante ne réussit.
- **Nécessité** (théorème 1.6, formalisé en 5.10, preuve seulement esquissée). Pour toute classe de circuits « raisonnable » C, si C-IPS n'est pas p-borné sur 𝔽_p, la famille analogue Φ^C_n n'a pas de réfutations courtes infiniment souvent.
- **Grands corps** (théorème 1.7, corollaire 7.23). L'extension vaut pour tout premier q < (|φ*|+1)³, avec une arithmétique binaire et un premier choisi entre n³ et (n + 1)³.
- **Indices de validité.**
  - *Corollaire 1.3, d'après un manuscrit.* Si le principe de rang tensoriel TRankP demande des réfutations IPS de taille 2^{n^δ} en profondeur Δ′, alors Φ est insatisfaisable.
  - *Corollaires 1.4 et 1.5.* Des variantes en PCR sur 𝔽₂ sont démontrées insatisfaisables, par le principe du rang itéré.
  - *Lien avec les conjectures.* Ces indices se rattachent aux conjectures de Razborov 1996 et de Krajíček 2004b : Frege étendu ne prouverait efficacement aucune borne superpolynomiale de circuits booléens.

## Comment la preuve marche

1. On suppose le contraire : Φ est réfutable brièvement presque partout.
2. Le lemme 5.4 part de la borne de Limaye, Srinivasan et Tavenas, et de Forbes (théorème 2.14 : le permanent n'est pas dans VAC⁰ sur tout corps). Cette borne rend φ^scnf insatisfaisable, donc φ^scnf a un certificat IPS^alg dans VNP (lemme 2.25, d'après Grochow et Pitassi). Par la complétude de Valiant, une substitution fait du permanent ce certificat. Des identités polynomiales gratuites transportent l'égalité des coefficients, ce qui dérive IPSref de la petite instance à partir de γ = φ^scnf à grande dimension.
3. On compose cette dérivation avec l'hypothèse : γ a une réfutation courte, donc la formule IPSref correspondante est satisfaisable. L'hypothèse, prise à la profondeur Δ‴ + Δ″, la rend réfutable, donc insatisfaisable par correction : contradiction.
4. Aucune borne de preuve n'est démontrée à la main. Tout repose sur la diagonalisation et sur une borne de circuits déjà connue.

## Ce que les auteurs laissent ouvert

- Les ψ sont-elles insatisfiables ?
- L'analogue algébrique de la conjecture de Razborov et Krajíček : pour tout d, il existerait d′ tel que les preuves IPS de profondeur d′ et de taille polynomiale ne prouvent aucune borne superpolynomiale de profondeur d. Les auteurs notent que la conjecture d'origine est ouverte même pour AC⁰-Frege.
- La difficulté du principe de rang tensoriel pour IPS de profondeur constante, que les auteurs jugent « reasonable to expect » (§ 1.3.1).

## Ce que cela donne pour la route des preuves

`[Inférence du lead]`
- **Le patron est une transformation.** Une borne de circuits déjà démontrée dans une sphère (la complexité algébrique de profondeur constante) devient une non-facilité dans une autre (la complexité des preuves). C'est le genre de transport que l'orientation du carnet demande, à ceci près que le résultat porte sur des formules de validité inconnue.
- **La recette tient en trois ingrédients :**
  1. un système de preuve qui simule, en préservant la structure, un système algébrique où Grochow–Pitassi se formalise ;
  2. une borne de circuits démontrée pour la classe correspondante ;
  3. la correction du système.

  Ce qui monte en puissance avec les bornes de circuits connues, c'est la classe de profondeur, pas la nature des formules.
- **Pour T2.** Les auteurs rattachent leurs indices de validité aux générateurs de Razborov 2015 : la preuve du corollaire 1.5 imite sa réduction des générateurs itérés aux formules de majoration de circuits. Le principe du rang (Krajíček 2009) y joue le rôle d'un générateur. Le cadrage de T2 doit donc lire ensemble générateurs, principe du rang et formules itérées.
- **Pour nos familles.** Comme pour la fiche voisine, la méthode ne fournit pas de borne pour une tautologie connue, comme un énoncé de coloration. Elle ne concurrence donc pas les cycles 87 et 91. Elle les complète par un autre type de résultat.

## Travaux antérieurs employés

Santhanam et Tzameret 2021b (cadre de diagonalisation) ; Grochow et Pitassi 2018 ; Limaye, Srinivasan et Tavenas 2021 ; Forbes 2024 ; Bhargav, Dutta et Saxena 2024 ; Elbaz, Govindasamy, Lu et Tzameret 2025 ; deux manuscrits de Garlík et coauteurs (2025) ; Raz 2010 ; Valiant 1979 ; Alekseev, Grigoriev, Hirsch et Tzameret 2020 ; Krajíček 2004 et Krajíček 2004b ; Razborov 1996 ; Razborov 2015. Tous sont cités d'après l'article `[non lus]`.

## Ce que le carnet savait déjà

Ce sont les mêmes requêtes que pour la [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|fiche des formules itérées]], plus `rg -i "Limaye|Srinivasan|Tavenas"` sur `fiches/` et `laboratoire/02_LITERATURE/`. Le carnet avait la notice de Lu 2026, avec un résumé lu le 9 décembre par un bibliothécaire, dans le [dossier des théorèmes de fermeture](../../../laboratoire/02_LITERATURE/route-blocs-2026-12-11-theoremes-de-fermeture.md). Aucune fiche n'en traitait.

## Relations proposées à l'orchestration

| Cible | Libellé |
|---|---|
| `2026-12-11-resolution-formules-de-borne-inferieure-iterees.md` | prolonge le cadre de diagonalisation en le rendant inconditionnel pour AC⁰[p]-Frege, grâce à une borne de circuits déjà démontrée |
| `2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus.md` | établit un pari à deux issues inconditionnel en complexité des preuves |
| `2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md` | précise la transformation T2 : le principe du rang tensoriel sert de générateur pour la validité des formules diagonales |

## Non vérifié

- **Caractéristique 2.** Le théorème 2.9 l'exclut de la complétude du permanent, mais le lemme 5.4 l'invoque sans restriction, alors que le théorème 1.1 annonce « tout premier p ».
- **Troncature en degré l.** L'équation (26) semble exiger l ≥ m. Le texte ne dit pas en quel argument l est évalué. Si l < n, « VNP = VAC⁰ » serait satisfaisable par le circuit nul.
- **Le paramètre m = 6(L′ + P′)** a deux descriptions incompatibles (p. 28 et p. 32).
- **La mention ITCS 2026**, tout résultat attribué aux deux manuscrits, l'extension aux grands corps et les constantes du théorème 6.5 : à vérifier avant toute citation.

## Sources

- J. Lu, R. Santhanam et I. Tzameret, « AC⁰[p]-Frege Cannot Efficiently Prove that Constant-Depth Algebraic Circuit Lower Bounds are Hard », arXiv:2509.16824v1, https://arxiv.org/abs/2509.16824 ; copie locale dans `bibliotheque/03-complexite-des-preuves/lu-santhanam-tzameret-2025/` (hors git, SHA-256 50bfd15d…262db2) `[lu]`. Texte extrait par Ghostscript.
- Les références de l'article, citées d'après lui `[non lu]`.

## Pièces

- [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|Fiche des formules itérées]].
- [Dossier des théorèmes de fermeture](../../../laboratoire/02_LITERATURE/route-blocs-2026-12-11-theoremes-de-fermeture.md).

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|Résolution · Une formule qui dit « la précédente n'a pas de preuve courte » peut-elle être facile ?]] (prolonge le cadre de diagonalisation en le rendant inconditionnel pour AC⁰[p]-Frege, grâce à une borne de circuits déjà démontrée)
- résout : [[2 - Constatations du laboratoire/2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus|Que donne l’échec de la mesure ? Les blocages des quatre routes relus comme des paris à deux issues]] (établit un pari à deux issues inconditionnel en complexité des preuves)
- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (précise la transformation T2 : le principe du rang tensoriel sert de générateur pour la validité des formules diagonales)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante.md`](../../../fiches/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante.md)
