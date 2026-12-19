---
aliases:
  - "Famille 062 · Variétés de contact projectives et conjecture de LeBrun–Salamon"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-062/README.md"
---

# Famille 062 · Variétés de contact projectives et conjecture de LeBrun–Salamon

Statut — Aucun appui établi aux conclusions P/NP du laboratoire  
Relevé — 2026-11-28  
Mots-clés — géométrie de contact, variétés de Fano, espaces de Wolf, reconnaissance du cercle signé  
Concepts — transfert, promesse, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 21)

## Questions et réponses

**Quand un hyperplan tangent donné en chaque point détermine-t-il tout l’espace avec ses symétries ?** Dans le cas projectif positif étudié, le manuscrit construit assez de champs de contact globaux pour engendrer chaque espace tangent. Les symétries agissent alors transitivement et l’identification avec le modèle conserve les hyperplans donnés.

**Quelles variétés de contact sont classées par les variétés adjointes dans le résultat de LeBrun–Salamon ?** Il s’agit des variétés projectives complexes lisses connexes de dimension impaire au moins trois, avec distribution de contact et fibré anticanonique ample. Le modèle est associé à une algèbre de Lie simple.

**Reconnaître le cœur d’un montage à renommage près suffit-il pour décider les clauses ?** Deux entrées peuvent partager le même cœur et changer de verdict par des clauses supplémentaires. Une classification utilisable devrait aussi encoder ces clauses extérieures.

## En mots simples

À chaque point, on a choisi un hyperplan de directions. On voudrait reconnaître tout l’espace à partir de ces données locales et d’une condition de positivité. La preuve construit des mouvements qui respectent les hyperplans et dont les directions engendrent toutes les directions tangentes. Ces mouvements permettent d’aller d’un point à un autre. Le modèle obtenu conserve les hyperplans de départ.

## Ce qui a débloqué

- **Familles** — construction, local-global
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Construire sur les couples de points une section dont le terme quadratique contrôle les jets. — ancrage : « Il lisse deux droites de contact en une conique, puis construit sur les couples de points une section symétrique dont le terme quadratique le long de la diagonale est le carré de la forme de contact. »
- **Hypothèse qui rend l’outil applicable** — Dans la branche de construction, le fibré quotient engendre le groupe de Picard. — ancrage : « Après deux cas explicites, le manuscrit traite le cas où le fibré quotient $L=T_X/F$ engendre le groupe de Picard. »
- **Forme d’obstacle levé** — Passer de la distribution donnée en chaque point à une action transitive sur toute la variété. — ancrage : « Les champs de contact globaux engendrent alors chaque espace tangent, et le groupe des symétries de contact agit transitivement »
- **Ce que l’outil ne donne pas** — La classification ne chiffre pas le calcul de l’isomorphisme.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit ([M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Contact-Fano-manifolds-and-the-LeBrun-Salamon-conjecture-September-23-2026/paper.pdf)) et les passages qui emploient ces travaux. Les renvois dans le tableau ouvrent le passage du manuscrit à la révision citée. La [liste complète des 25 travaux](../../../laboratoire/02_LITERATURE/varietes-projectives-de-contact-travaux-anterieurs.md) détaille leur rôle pour chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Beauville, *Fano contact manifolds and nilpotent orbits* | 1998 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Contact-Fano-manifolds-and-the-LeBrun-Salamon-conjecture-September-23-2026/build/sections/homogeneous.tex#L77) Identifie l’orbite adjointe et sa géométrie à partir du plus haut poids. | à verser |
| Kebekus, *Lines on contact manifolds* | 2001 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Contact-Fano-manifolds-and-the-LeBrun-Salamon-conjecture-September-23-2026/build/sections/lines.tex#L20) Donne la famille couvrante de droites de contact et ses propriétés tangentes. | à verser |
| LeBrun, *Fano manifolds, contact structures, and quaternionic geometry* | 1995 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Contact-Fano-manifolds-and-the-LeBrun-Salamon-conjecture-September-23-2026/build/sections/homogeneous.tex#L255) Récupère la métrique quaternionique normalisée à partir des twisteurs. | à verser |

## Ce que classe le manuscrit

Une structure de contact choisit un hyperplan dans l’espace tangent en chaque point d’une variété. La condition de contact impose que le crochet des champs tangents à ces hyperplans, pris modulo l’hyperplan, donne une forme non dégénérée. La question est de savoir si, sous une hypothèse de positivité, tous ces espaces proviennent de modèles connus dont les symétries transportent tout point en tout autre.

Dans l’unique manuscrit de la famille, OpenAI affirme que pour toute variété projective complexe lisse et connexe $X$, de dimension $2n+1$ avec $n\geq1$, munie d’une distribution de contact $F$ et dont le fibré anticanonique est ample (condition de Fano), il existe une algèbre de Lie complexe simple de dimension finie et un isomorphisme algébrique de $X$ vers sa variété adjointe. Ce modèle est la projectivisation de sa plus petite orbite adjointe nilpotente non nulle. La différentielle de l’isomorphisme transporte la distribution **donnée** vers la distribution canonique du modèle [M1, p. 1, théorème 1.1]. Le texte en déduit l’existence d’une métrique de Kähler–Einstein de courbure scalaire positive pour la structure complexe donnée [M1, p. 2, corollaire 1.2]. [Manuscrit M1, révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Contact-Fano-manifolds-and-the-LeBrun-Salamon-conjecture-September-23-2026/paper.pdf)

Deux distinctions fixent la portée de la classification.

- **Sans supposer $X$ de Fano**, le corollaire 1.3 sépare les cas par le deuxième nombre de Betti. Si $b_2(X)=1$, l’isomorphisme avec le modèle adjoint préserve le contact. Si $b_2(X)\geq2$, il existe une variété projective complexe lisse et connexe $Z$ de dimension $n+1$ telle que $X$ soit biholomorphe au projectivisé du cotangent de $Z$. Dans cette branche, la conclusion porte uniquement sur la variété sous-jacente [M1, p. 2, corollaire 1.3].
- **Pour la conjecture riemannienne de LeBrun–Salamon**, soit une variété riemannienne lisse, compacte sans bord et connexe, de dimension réelle $4m$ avec $m\geq2$. Si l’holonomie est contenue dans $\mathrm{Sp}(m)\mathrm{Sp}(1)$ dans sa représentation standard et si la courbure scalaire est strictement positive, le manuscrit conclut que la métrique est, à un facteur constant positif près, celle d’un espace symétrique compact de Wolf. Le tenseur de courbure est parallèle. Le théorème algébrique s’applique à l’espace des twisteurs de dimension complexe $2m+1$. La métrique de la base se récupère après normalisation [M1, p. 2, corollaire 1.4, et p. 37–38, § 9].

Le passage à l’homogénéité explique la nature du résultat. Après deux cas explicites, le manuscrit traite le cas où le fibré quotient $L=T_X/F$ engendre le groupe de Picard. Il lisse deux droites de contact en une conique, puis construit sur les couples de points une section symétrique dont le terme quadratique le long de la diagonale est le carré de la forme de contact. Cette identité permet de prescrire en chaque point la valeur et les dérivées premières d’une section de $L$. Les champs de contact globaux engendrent alors chaque espace tangent, et le groupe des symétries de contact agit transitivement [M1, p. 6, proposition 2.2, p. 15, proposition 4.4, p. 28, corollaire 6.2, p. 29, proposition 7.2, et p. 31, théorème 7.5].

## Ce que demande le cycle sur le cercle signé

Le cycle CYC-0029 travaille sur une liste finie de clauses. Pour au moins cinq variables, il recherche un ordre cyclique tel que chaque fenêtre de trois variables porte les deux clauses qui interdisent les valeurs toutes égales. Pour une formule de longueur encodée $N$ possédant ce cœur, il le découvre et décide la satisfaisabilité en temps $O(2^t\,\mathrm{poly}(N))$, où $t$ compte les clauses normalisées hors du cœur. Quand $t$ est libre, la famille encode toute instance de 3-SAT, même si l’ordre du cercle est fourni. [Énoncé et réduction du cycle 29](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0029.md) · [Rapport du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0029.md)

**Contrôle fini recalculé.** Fixons le même cercle de six variables et les douze clauses de son cœur. L’énumération des $2^6=64$ affectations en conserve 20. Sur les positions 1, 3 et 5, ajoutons sept clauses signées, chacune interdisant l’un des sept triplets autres que 111. Une seule affectation survit, 101010 dans l’ordre du cercle. L’ajout de la huitième clause, qui interdit 111, ramène le compte à zéro. L’ordre et le cœur sont identiques dans les deux décisions.

**Inférence de transfert.** Le rapprochement le plus précis est l’identification d’une structure à isomorphisme près, ici un espace de contact, dans le cycle un cœur à renommage des variables près. Deux instances ayant le même cœur peuvent ainsi donner des réponses opposées, selon les clauses ajoutées. Pour tirer un algorithme de M1, il faudrait coder aussi les clauses hors du cœur dans un objet géométrique vérifiant les hypothèses, prouver qu’une propriété du modèle obtenu équivaut à la satisfaisabilité et borner en fonction de $N$ le coût du codage et de la lecture de cette propriété. Dans M1, $n$ et $m$ mesurent des dimensions géométriques. L’énoncé ne fixe ni encodage fini ni coût de calcul de l’isomorphisme. **Verdict — aucun appui établi pour améliorer la borne de CYC-0029 ou conclure sur P contre NP.**

## Vérifications et limites

Lecture ciblée du texte paginé du PDF de 40 pages, avec contrôle visuel à 200 dpi des pages 1, 2 et 31. La contre-lecture a porté sur les dimensions minimales, la branche $b_2\geq2$, le terme quadratique et la portée de la récupération métrique. Les références sont des pages PDF. L’index officiel de formalisation fourni ne donne aucune entrée sous ce titre. Aucune compilation Lean n’a été reproduite. Le contrôle des 64 affectations porte sur le cercle décrit ci-dessus. La preuve géométrique complète et les théorèmes antérieurs qu’elle invoque restent hors de ce contrôle individuel de lecture, sans audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-062/README.md`](../../../fiches/openai-math-062/README.md)
