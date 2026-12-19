---
aliases:
  - "Famille 054 · Deux associations à une surface K3 peuvent subsister sur une cubique irrationnelle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-054/README.md"
---

# Famille 054 · Deux associations à une surface K3 peuvent subsister sur une cubique irrationnelle

Statut — Aucun appui établi aux conclusions P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — cubique de dimension quatre, rationalité, surface K3, discriminant de Hassett, recouvrements par paires  
Concepts — decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 20)

## Questions et réponses

**Comment exclure une paramétrisation rationnelle quand la cubique conserve les deux structures censées la reconnaître ?** Pour les discriminants admissibles assez grands et une cubique très générale dans le diviseur correspondant, la preuve suppose qu’une paramétrisation existe. Deux factorisations de la même application donnent alors des valeurs différentes pour un seul entier qui compte des diviseurs avec signe.

**Une surface K3 associée suffit-elle à garantir la rationalité d’une cubique de dimension quatre ?** Le manuscrit donne des cubiques irrationnelles qui conservent les deux associations examinées, en cohomologie et en catégorie. L’énoncé porte sur les discriminants admissibles assez grands.

**Quel est l’analogue de cette insuffisance pour les huit clauses du cycle 32 ?** La matrice entière des comptes individuels et par paires peut rester identique entre deux formules dont une seule admet une affectation. La valeur du détecteur est donc compatible avec les deux réponses.

## En mots simples

On espérait reconnaître les cubiques que l’on peut paramétrer rationnellement en leur associant une surface. Certaines conservent les deux associations proposées. Si une paramétrisation existait, on pourrait la décomposer de deux façons et compter avec signe les diviseurs retenus. Un calcul donne un et l’autre zéro pour le même entier, ce qui exclut cette paramétrisation.

## Ce qui a débloqué

- **Familles** — invariants, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Traduire la rationalité supposée en deux calculs d’un même compte signé de diviseurs.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Évaluer un même compte signé le long de deux factorisations d’une application supposée birationnelle. — ancrage : « Deux factorisations de la même application donnent alors des valeurs différentes pour un seul entier qui compte des diviseurs avec signe. »
- **Hypothèse qui rend l’outil applicable** — L’annulation des contributions intermédiaires dans la seconde factorisation demande de dépasser le seuil uniforme. — ancrage : « Au-dessus du seuil uniforme, la factorisation de Sarkisov donne $0$ par annulation des contributions intermédiaires. »
- **Forme d’obstacle levé** — Obtenir deux valeurs incompatibles pour le compte qu’imposerait la paramétrisation. — ancrage : « Sous les hypothèses sur le réseau transcendant de $X$, la factorisation en éclatements et contractions donne $1$. Au-dessus du seuil uniforme, la factorisation de Sarkisov donne $0$ par annulation des contributions intermédiaires. »
- **Ce que l’outil ne donne pas** — Le seuil de discriminant au-delà duquel le théorème s’applique n’est pas calculé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. Les repères entre crochets renvoient à la numérotation des sources. [M1, p. 58–62](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026.pdf#page=58)

Le tableau reprend 8 travaux décisifs. La [liste complète des 48 travaux](../../../laboratoire/02_LITERATURE/cubiques-irrationnelles-associations-k3-travaux-anterieurs.md) donne le rôle de chacun.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Dan Abramovich, Kalle Karu, Kenji Matsuki et Jarosław Włodarczyk, *Torification and factorization of birational maps* | 2002 | M1 [2] · Factorisation faible des applications birationnelles entre variétés projectives lisses (p. 9). | à verser |
| Arend Bayer, Martí Lahoz, Emanuele Macrì, Howard Nuer, Alexander Perry et Paolo Stellari, *Stability conditions in families* | 2021 | M1 [10] · Équivalence avec la catégorie dérivée ordinaire d’une surface associée (p. 55). | à verser |
| Caucher Birkar, *Singularities of linear systems and boundedness of Fano varieties* | 2021 | M1 [14] · Familles bornées de variétés de Fano sous contrôle des discrépances (p. 32). | à verser |
| Sung Rak Choi, Zhan Li et Chuyu Zhou, *Variation of cones of divisors in a family of varieties—Fano type case* | 2026 | M1 [21] · Variation des cônes et des chambres en famille pour obtenir la borne uniforme (p. 29–31). | à verser |
| Christopher D. Hacon et James McKernan, *The Sarkisov program* | 2013 | M1 [31] · Factorisation de Sarkisov et choix des perturbations aux deux extrémités (p. 25–28). | à verser |
| Brendan Hassett, *Special cubic fourfolds* | 2000 | M1 [33] · Existence des surfaces polarisées associées, espaces marqués et réseau de la cubique (p. 55–56). | à verser |
| Hsueh-Yung Lin et Evgeny Shinder, *Motivic invariants of birational maps* | 2024 | M1 [50] · Additivité du compte signé des diviseurs gagnés et perdus (p. 8). | à verser |
| Hsueh-Yung Lin, Evgeny Shinder et Susanna Zimmermann, *Factorization centers in dimension 2 and the Grothendieck ring of varieties* | 2023 | M1 [52] · Calcul des centres de surfaces par les classes virtuelles de Néron–Severi (p. 42 et 47). | à verser |

## Résultat du manuscrit

M1, unique manuscrit de la famille, étudie une hypersurface lisse $X$ définie par une équation cubique dans l’espace projectif complexe de dimension cinq. Dire que $X$ est rationnelle signifie qu’on peut, sur des ouverts denses, passer de ses points à ceux de l’espace projectif de dimension quatre par des formules rationnelles dans les deux sens. Deux structures associées à $X$, l’une en cohomologie et l’autre dans sa catégorie dérivée, avaient été proposées pour reconnaître cette propriété. M1 présente des cubiques irrationnelles qui possèdent les deux. [M1, p. 1–4, théorème 1.1 et corollaire 1.2] [OpenAI, *Irrational cubic fourfolds with geometric K3 categories*, 24 septembre 2026, PDF figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026.pdf)

Le paramètre entier $d$ est le déterminant d’un réseau de rang deux de classes de Hodge qui contient le carré de la classe d’hyperplan. Les cubiques admettant un tel marquage forment le lieu de Hassett $\mathcal C_d$. L’admissibilité demande $d>6$, $d\equiv0$ ou $2\pmod 6$, $4\nmid d$, $9\nmid d$, et $p\nmid d$ pour tout nombre premier impair $p\equiv2\pmod3$. Il existe un seuil entier $d_0$ tel que, **pour tout** $d$ admissible strictement supérieur à $d_0$, une cubique **très générale** de $\mathcal C_d$ est irrationnelle. Dans chaque $\mathcal C_d$, on exclut une réunion dénombrable de fermés algébriques propres. Le manuscrit rappelle l’existence de sous-lieux rationnels dans chaque diviseur. [M1, p. 2, équation (1.1) et théorème 1.1]

Pour ces mêmes cubiques, la composante de Kuznetsov $\mathrm{Ku}(X)$ est équivalente, par une équivalence exacte et $\mathbb C$-linéaire, à la catégorie dérivée ordinaire d’une surface K3 projective lisse. Du côté de Hodge, il existe une K3 à polarisation primitive $L$ de degré $L^2=d$ telle que l’orthogonal du marquage $K$ soit isométrique à $L^\perp(-1)$, avec inversion du signe de la forme d’intersection. Les deux surfaces témoins peuvent être distinctes. L’apport revendiqué par M1 est l’irrationalité en présence de ces associations déjà connues. Le sens réfuté est « association K3 implique rationalité ». [M1, p. 2, théorème 1.1, p. 4, corollaire 1.2, et p. 55, équations (7.2)–(7.3)]

La preuve suppose une application birationnelle $f$ de l’espace projectif de dimension quatre vers $X$. Elle évalue le même entier $c_u(f)$, qui compte avec signe les diviseurs gagnés ou perdus satisfaisant un test K3. Sous les hypothèses sur le réseau transcendant de $X$, la factorisation en éclatements et contractions donne $1$. Au-dessus du seuil uniforme, la factorisation de Sarkisov donne $0$ par annulation des contributions intermédiaires. Cette contradiction exclut $f$. [M1, p. 3–4, figure 1, p. 20, proposition 3.10, p. 53, théorème 6.6, et p. 54–55, proposition 7.1]

**Contrôle du seuil.** Pour $j\ge1$, les discriminants $2\cdot7^j$ commencent par $14,98,686$. Ils valent tous $2$ modulo $6$, contiennent exactement un facteur $2$, et leur seul facteur premier impair est $7\equiv1\pmod3$. Ils sont donc admissibles. Le seuil $d_0$ est ineffectif. Ce calcul justifie l’existence d’une infinité de termes auxquels le résultat finit par s’appliquer et laisse ouverte la comparaison de chacun des trois premiers avec $d_0$. [M1, p. 2 et p. 57, preuve du théorème 1.1]

## Fait du laboratoire et limite du rapprochement

Au cycle 32, deux formules portant sur six lampes en cercle et comportant chacune huit clauses supplémentaires ont les mêmes 36 comptes étiquetés de violations individuelles et par paires. Sur les 20 mots autorisés par le cercle, la somme des comptes individuels vaut 29 et celle des intersections par paires vaut 10 dans les deux formules. Seul le trio de clauses 6, 7 et 8 peut contribuer au rang trois. Son intersection contient un mot dans la première formule et aucun dans la seconde. Le nombre de solutions vaut donc respectivement $20-29+10-1=0$ et $20-29+10-0=1$. [Démonstration du cycle 32, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md) · [Affirmation réfutée C-274](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-274)

**Verdict de transfert.** Aucun appui établi. Le rapprochement porte sur la suffisance d’une information pour conclure. Dans M1, l’existence d’une K3 associée est compatible avec l’irrationalité. Dans le cycle 32, des valeurs identiques de toute une matrice de comptes sont compatibles avec deux verdicts de satisfaisabilité opposés. Pour déduire ce dernier fait du premier, il faudrait relier les deux formules à des objets géométriques en préservant à la fois l’information observée et le verdict. M1 ne fournit aucune traduction de ce type. Sa dimension est fixée à quatre, $d$ mesure un discriminant géométrique et le théorème ne porte sur aucune longueur d’entrée binaire ni sur un temps de décision. [Rapport du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

## Contrôles et portée

Lecture ciblée du texte paginé de M1 et confrontation aux images des pages PDF 2 et 57 pour l’admissibilité, les quantificateurs, le seuil et la suite $2\cdot7^j$. La contre-lecture a porté sur le sens de l’implication réfutée, les exceptions au sein de chaque diviseur et le signe des deux évaluations. Un calcul local a énuméré les $2^6$ mots des témoins du cycle 32 et retrouvé les 36 comptes identiques, les deux intersections triples et les verdicts annoncés. L’index de formalisation fourni ne répertorie pas M1. Aucun contrôle Lean n’a été exécuté. Ces vérifications de lecture par un seul lecteur et cette énumération finie ne constituent pas un audit indépendant de la preuve géométrique.

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-054/README.md`](../../../fiches/openai-math-054/README.md)
