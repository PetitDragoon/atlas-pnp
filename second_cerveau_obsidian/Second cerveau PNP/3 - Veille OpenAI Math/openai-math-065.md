---
aliases:
  - "Famille 065 · Contraintes de Virasoro pour les intersections complètes et les tours de fibrés projectifs"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-065/README.md"
---

# Famille 065 · Contraintes de Virasoro pour les intersections complètes et les tours de fibrés projectifs

Statut — Aucun appui établi aux conclusions du laboratoire sur P/NP.  
Relevé — 2026-11-28  
Mots-clés — Gromov–Witten, contraintes de Virasoro, intersection complète, projectivisation, recollement  
Concepts — transfert, comptage, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 21)

## Questions et réponses

**Comment vérifier des relations de comptage quand certaines conditions sur les points ne passent pas d’un seul tenant aux morceaux ?** Le manuscrit sur les intersections complètes place l’erreur sur une copie et son conjugué sur une seconde. Leur contraction donne une norme au carré dont l’annulation force celle de l’erreur entière.

**Sur quelles cibles et insertions M2 établit-il les contraintes de Virasoro ?** Les cibles sont les intersections complètes lisses dans un espace projectif complexe. Les relations portent sur le potentiel ordinaire non réduit, en tout genre, y compris pour les insertions primitives ou impaires.

**Que doit restituer la somme de produits pour compter les modèles après fusion sous parité ?** Elle doit conserver les multiplicités des clés de raccord, trois et deux dans le témoin, puis sélectionner la clé de parité zéro. Le raccord géométrique utilise des contacts et un appariement cohomologique.

## En mots simples

On veut vérifier ensemble des relations entre des nombres de courbes. Couper la cible en morceaux simplifie les comptes, mais certaines conditions imposées aux points cessent de se prolonger séparément. La preuve compare alors l’erreur à son conjugué sur une seconde copie. Le résultat mesure le carré de sa taille. Si cette mesure vaut zéro, toutes les composantes de l’erreur disparaissent.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — algèbre (appariement cohomologique)
- **Outil** — Dans le manuscrit sur les intersections complètes, contracter l’erreur avec son conjugué sur une seconde copie. — ancrage : « Le manuscrit teste alors le tenseur d’erreur en le contractant avec son conjugué sur une seconde copie. »
- **Hypothèse qui rend l’outil applicable** — La positivité permet de conclure à partir de la norme au carré. — ancrage : « La positivité permet de remonter de l’annulation de sa norme au carré à celle du tenseur. »
- **Forme d’obstacle levé** — Traiter collectivement des insertions qui ne traversent pas individuellement la dégénérescence. — ancrage : « Certaines insertions primitives ne se prolongent pas individuellement à travers la dégénérescence. Le manuscrit teste alors le tenseur d’erreur en le contractant avec son conjugué sur une seconde copie. La positivité permet de remonter de l’annulation de sa norme au carré à celle du tenseur. »
- **Ce que l’outil ne donne pas** — Les relations sur la série ne chiffrent pas le calcul de l’un de ses coefficients.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

Pour le passage à un fibré projectif, M1 utilise un espace auxiliaire ayant la base et la projectivisation pour composantes fixes. Le transfert de M1 s’itère sur les bases obtenues grâce à M2 [M1, §1.2 et corollaire 8.6 ; M2, théorème 1.1].

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits ([M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/virasoro-constraints-under-projectivization.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/article.pdf)) et les passages qui emploient ces travaux. Les renvois dans le tableau ouvrent le passage du manuscrit à la révision citée. La [liste complète des 27 travaux](../../../laboratoire/02_LITERATURE/contraintes-de-virasoro-travaux-anterieurs.md) détaille leur rôle pour chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Coates, Givental et Tseng, *Virasoro constraints for toric bundles* | 2024 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/build/sections/04-localization.tex#L42) Adapte la factorisation par localisation des ancêtres des fibrés toriques au cas non scindé. [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/build/sections/induction.tex#L19) Transporte les contraintes aux projectivisations de sommes de fibrés en droites. | à verser |
| Fujisawa, *Polarizations on limiting mixed Hodge structures* | 2014 | [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/build/sections/firstpage.tex#L101) Apparie les résidus par la trace polarisée sur les structures limites. | à verser |
| Abramovich et Fantechi, *Orbifold techniques in degeneration formulas* | 2016 | [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/build/sections/evaluation.tex#L149) Propreté, classes virtuelles relatives et formule de dégénérescence orbifolde. | à verser |

## Ce que démontrent les manuscrits

Les deux articles étudient une série formelle qui rassemble des invariants associés aux courbes envoyées dans une variété complexe. Ses coefficients distinguent le genre de la courbe, sa classe dans la variété et les conditions imposées aux points marqués. Les contraintes de Virasoro sont des relations entre ces coefficients. En écrivant $Z_Y$ pour la série totale des descendants ordinaires de la variété $Y$, on note $V(Y)$ la propriété $L_k^Y Z_Y=0$ pour tout entier $k\geq -1$. Chaque $L_k^Y$ est un opérateur différentiel propre à la variété. L’annulation porte sur le résultat de l’opérateur et autorise des coefficients non nuls dans $Z_Y$. [M1 et M2, p. 2, introductions.]

**M2 fournit des bases où les relations sont établies.** Pour toute intersection complète lisse $X$ dans un espace projectif complexe, le potentiel ordinaire non réduit vérifie $V(X)$, en tout genre, pour chaque classe de courbe et pour toute liste finie d’insertions cohomologiques, y compris primitives ou impaires. Aucune hypothèse de semi-simplicité n’est requise. La preuve dégénère la cible en pièces de dimension ou de degré plus petit. Certaines insertions primitives ne se prolongent pas individuellement à travers la dégénérescence. Le manuscrit teste alors le tenseur d’erreur en le contractant avec son conjugué sur une seconde copie. La positivité permet de remonter de l’annulation de sa norme au carré à celle du tenseur. Pour distinguer les classes de courbes sur certaines surfaces, il faut aussi conserver des degrés de diviseurs supplémentaires. [M2, p. 2, théorème 1.1, p. 3–4, §§ 1.1–1.2, et p. 46–47, § 8.5.] [Manuscrit M2, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/article.pdf)

**M1 transporte les relations à un nouvel espace.** Soient $B$ une variété projective complexe lisse et connexe et $E$ un fibré vectoriel algébrique de rang $r\geq 2$ sur $B$. Au-dessus de chaque point, $\mathbb P_B(E)$ paramètre les droites de la fibre de $E$. Le théorème donne $V(B)\Rightarrow V(\mathbb P_B(E))$ pour tout tel fibré, même non scindé, sans condition de positivité. Il conserve les classes entières de courbes une à une et toutes les insertions. La preuve utilise un espace auxiliaire dont les deux composantes fixes sont la base et la projectivisation. Un prolongement des équations entre branches spectrales, puis des relations de commutation qui fixent les constantes, assurent le transfert. [M1, p. 2, théorème 1.1, p. 3–4, § 1.2, et p. 40, corollaire 8.6.] [Manuscrit M1, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/virasoro-constraints-under-projectivization.pdf)

**Conséquence de lecture.** Une intersection complète lisse et connexe peut servir de base initiale par M2. Pour toute tour finie de projectivisations de fibrés de rang au moins deux sur cette base, une application de M1 par étage donne les relations au sommet. Il s’agit d’une conséquence des deux théorèmes. Dans sa propre démonstration, M2 utilise le transfert déjà disponible pour les sommes de fibrés en droites [M2, p. 3 et 46]. Le rang, la dimension, le genre et les degrés sont ici des paramètres géométriques. Aucun des deux théorèmes ne fixe de longueur binaire d’entrée ni de coût d’extraction d’un coefficient.

## Confrontation au laboratoire

**Fait local.** Dans CYC-0002, une table de bord compte les affectations compatibles avec un sous-arbre de clauses. La fusion multiplie les comptes compatibles puis les additionne. Avec l’arbre fourni, le bilan donne un temps déterministe $O(4^w\operatorname{poly}(N))$, où $w$ est la plus grande dimension d’intersection à une coupure et $N$ la longueur binaire explicite de l’entrée. [Rapport CYC-0002](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**Test recalculé.** Sur le témoin de ce rapport, les clauses $(h\lor u)$ et $(h\lor v)$ permettent seulement $(u,v)=(1,1)$ si $h=0$, et les quatre couples si $h=1$. En classant par $u\oplus v$, on trouve donc trois affectations de parité zéro et deux de parité un. La clause imposant $t=1$, avec $t=1\oplus u\oplus v$, conserve les trois premières. Un bit libre $s$ double ce total, soit **6 solutions**. L’énumération des 16 quadruplets $(h,u,v,s)$ reproduit ce compte.

**Inférence de transfert.** L’opération commune est une somme de produits indexée par des données de raccord. Dans M2, les indices de contact et l’appariement cohomologique servent à recoller des contributions géométriques [M2, p. 3–4]. Pour appliquer ce résultat au témoin, il faudrait construire à partir des clauses des coefficients géométriques qui restituent les deux comptes 3 et 2, puis réaliser la sélection de la parité zéro avec le bon poids. Pour toute instance, il faudrait aussi borner la taille de cette construction et le coût de lecture du résultat en fonction de $N$. Les identités de Virasoro ne fournissent aucune de ces étapes. **Verdict — Aucun appui établi à la borne de CYC-0002 ni à une conclusion sur P contre NP.**

## Contrôles et portée

Lecture ciblée des textes paginés de M1 (p. 1–4, 38–40) et M2 (p. 1–4, passages des p. 33–34 et 46–47). Les deux pages 2 ont été relues sur leurs PDF rendus à 200 ppp. La contre-lecture a contrôlé le sens base vers espace total, le seuil $r\geq 2$, le premier mode $k=-1$ et la distinction entre degrés de diviseurs et classes de courbes. Le calcul booléen contrôle uniquement le témoin local. L’index officiel de la révision ne comporte aucune entrée correspondant aux deux manuscrits. Aucune compilation Lean de ces résultats n’a été reproduite. Les preuves géométriques complètes et leurs références externes restent hors de cette vérification ciblée, effectuée par un seul lecteur.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-065/README.md`](../../../fiches/openai-math-065/README.md)
