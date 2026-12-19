---
aliases:
  - "Famille 040 · La conjecture de Bloch pour les surfaces complexes de genre géométrique nul"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-040/README.md"
---

# Famille 040 · La conjecture de Bloch pour les surfaces complexes de genre géométrique nul

Statut — Prépublication de géométrie algébrique. Aucun appui établi pour une conclusion P/NP.  
Relevé — 2026-11-28  
Mots-clés — zéro-cycles, équivalence rationnelle, degré, variété d’Albanese, diagonale  
Concepts — transfert, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 19)

## Questions et réponses

**Quand peut-on transformer deux sommes de points d’un même degré l’une en l’autre à l’aide de fonctions sur les courbes d’une surface ?** Sur une surface projective complexe lisse et connexe de genre géométrique et d’irrégularité nuls, le manuscrit donne une réponse affirmative. Dans le cas de type général, une relation sur la diagonale annule les classes de degré zéro à coefficients rationnels. Le contrôle de la torsion donne la conclusion à coefficients entiers.

**Quand le degré détermine-t-il entièrement un zéro-cycle de surface à équivalence rationnelle près ?** Pour une surface projective complexe lisse connexe de genre géométrique et d’irrégularité nuls, le degré identifie le groupe de Chow des zéro-cycles à ℤ.

**Que compte la diagonale dans les deux exemples de lampes ?** Dans l’exemple satisfaisable, les sorties 00 et 11 totalisent deux modèles. Dans l’exemple contradictoire, elles totalisent zéro. La question posée par le décideur concerne la case 11 elle-même.

## En mots simples

Chaque point reçoit un coefficient entier et le degré est la somme de ces coefficients. Certaines opérations sur les courbes de la surface changent les points sans changer le degré. Pour montrer que ces opérations suffisent, on étudie la différence de deux sommes de même degré. Une relation géométrique annule d’abord cette différence à coefficients rationnels. Il reste à éliminer la torsion pour obtenir l’égalité avec les coefficients entiers de départ.

## Ce qui a débloqué

- **Familles** — invariants, décomposition
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Étudier l’action d’une relation de correspondances sur les cycles de degré zéro.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Isoler la diagonale dans une relation rationnelle sur le produit de la surface avec elle-même. — ancrage : « La démonstration du cas de type général construit sur une surface $X$ une relation à coefficients rationnels $0=c[\Delta_X]+\Gamma$. »
- **Hypothèse qui rend l’outil applicable** — Les autres termes de la relation agissent par zéro sur les cycles de degré zéro. — ancrage : « Chacun des produits extérieurs composant $\Gamma$ annule les cycles de degré zéro. »
- **Forme d’obstacle levé** — Il fallait encore passer de l’annulation rationnelle à l’annulation entière. — ancrage : « Enfin, le théorème de torsion de Roitman et $q=0$ permettent de passer des coefficients rationnels aux entiers. »
- **Ce que l’outil ne donne pas** — Un encodage calculable qui distingue les deux réponses pour des clauses données.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit selon ses auteurs

Sur une surface complexe $S$, on forme des sommes finies de points à coefficients entiers. Le **degré** est la somme des coefficients. On peut modifier une telle somme en ajoutant les zéros et en retranchant les pôles d’une fonction rationnelle sur une courbe de la surface, avec leurs multiplicités. Le groupe de Chow $\mathrm{CH}_0(S)$ identifie les sommes reliées par ces opérations. Deux points ont chacun degré un. Ont-ils forcément la même classe dans ce groupe ?

M1, seul manuscrit de la famille, répond **oui** pour toute surface projective complexe lisse et connexe vérifiant $p_g(S)=q(S)=0$. Ici $p_g$ est la dimension de l’espace des deux-formes holomorphes et $q$ l’irrégularité. Plus précisément, le degré donne un isomorphisme de $\mathrm{CH}_0(S)$ sur $\mathbb Z$. Si l’on suppose seulement $p_g(S)=0$, le résultat porte sur les cycles de degré zéro. Leurs classes sont alors déterminées exactement par leur image dans la variété d’Albanese, dont le groupe des points complexes peut être non trivial. Ces deux conclusions portent sur les **coefficients entiers**. [M1, p. 1, théorème 1.1 et corollaire 1.2]. [Prépublication du 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/paper.pdf)

La démonstration du cas de type général construit sur une surface $X$ une relation à coefficients rationnels $0=c[\Delta_X]+\Gamma$. La diagonale $\Delta_X$ agit comme l’identité sur les zéro-cycles. Chacun des produits extérieurs composant $\Gamma$ annule les cycles de degré zéro. Toute classe rationnelle $z$ de degré zéro satisfait donc $cz=0$. Il reste à garantir $c\ne0$. Sur le modèle minimal, le manuscrit distingue les valeurs de l’auto-intersection canonique $1\le K^2\le8$ et $K^2=9$. Dans ce dernier cas, il compare deux surfaces et obtient un coefficient intermédiaire de $6+6=12$, puis un coefficient total strictement positif. Enfin, le théorème de torsion de Roitman et $q=0$ permettent de passer des coefficients rationnels aux entiers. [M1, p. 29, théorème 5.4 ; p. 30, corollaire 5.5 ; p. 31 et 36, propositions 6.1 et 7.1 ; p. 41, §8.1].

## Ce que demande le laboratoire

Dans CYC-0018, les deux coordonnées sont les valeurs de deux lampes. À partir de toute formule 3-SAT $F$, le laboratoire construit en temps polynomial un montage dans lequel chaque lampe est allumée dans la moitié des modèles. Un réglage de $F$ admet un prolongement avec les deux lampes allumées exactement quand il satisfait $F$. Un décideur uniforme polynomial de cette coïncidence sur tous les montages promis équivaudrait à P = NP. [Démonstration de CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Contrôle sur les deux exemples du cycle.** Pour $F=a\land b\land c$, puis pour $F\land\neg a$, j’ai énuméré les huit réglages de $(a,b,c)$ et les deux valeurs de la première lampe. Dans l’ordre $00,01,10,11$, les effectifs obtenus sont $(1,7,7,1)$ et $(0,8,8,0)$. La première paire d’effectifs diagonaux totalise deux modèles, la seconde zéro. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Exemples du laboratoire]]

## Verdict de transfert et portée des contrôles

**Aucun appui établi.** L’objet commun est la diagonale d’un produit, où les deux coordonnées sont égales. M1 calcule son action sur des classes de cycles modulo équivalence rationnelle. CYC-0018 demande si le couple précis $11$ possède un témoin parmi les modèles d’une formule. Pour exploiter M1, il faudrait traduire les clauses en données géométriques de taille polynomiale, prouver qu’un invariant distingue les deux réponses et le calculer en temps polynomial en la longueur des clauses. Le manuscrit ne fournit ni cet encodage ni une borne de calcul en bits.

**Vérifications effectuées.** Cartographie des 45 pages du PDF et lecture ciblée du texte, notamment p. 1–5, 27–31, 35–39 et 41–42. Les pages 1, 30 et 41 ont été relues sur les images rendues à 200 ppp. La contre-lecture a porté sur la portée de $q=0$, le signe du coefficient et le passage aux coefficients entiers. L’index officiel de formalisation fourni ne contient aucune entrée pour M1. Aucune compilation Lean effectuée. Le calcul sur les lampes vérifie uniquement les deux exemples. Cette lecture par un seul agent ne constitue pas un audit indépendant des calculs de localisation du manuscrit.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où il emploie ces travaux, à la révision du dépôt citée dans la fiche.

La [liste complète des 23 travaux](../../../laboratoire/02_LITERATURE/openai-math-040-travaux-anterieurs.md) donne un passage d’utilisation par manuscrit concerné. Les entrées ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| S. Bloch, A. Kas, D. Lieberman, *Zero cycles on surfaces with p_g=0* | 1976 | Établit l’annulation entière du noyau d’Albanese pour les surfaces de dimension de Kodaira inférieure à deux. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/build/sections/conclusion.tex#L36) | à verser |
| T. Graber, R. Pandharipande, *Localization of virtual classes* | 1999 | Localise la classe virtuelle sur les composantes fixes de l’action. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/build/sections/derived.tex#L593) | à verser |
| D. I. Cartwright, V. Koziarz, S.-K. Yeung, *On the Cartwright–Steger surface* | 2017 | Construit la surface auxiliaire, quotient compact de la boule, utilisée pour le calcul au carré canonique neuf. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/build/sections/rankone.tex#L133) | à verser |
| A. A. Roitman, *The torsion of the group of 0-cycles modulo rational equivalence* | 1980 | Donne l’injectivité de l’application d’Albanese sur la torsion, pour passer des coefficients rationnels aux entiers. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/build/sections/conclusion.tex#L27) | à verser |
| S. Bloch, *Torsion algebraic cycles and a theorem of Roitman* | 1979 | Donne l’injectivité de l’application d’Albanese sur la torsion, pour passer des coefficients rationnels aux entiers. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/build/sections/conclusion.tex#L27) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-040/README.md`](../../../fiches/openai-math-040/README.md)
