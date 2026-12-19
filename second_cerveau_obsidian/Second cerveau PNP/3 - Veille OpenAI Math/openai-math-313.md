---
aliases:
  - "Famille 313 · La sphère de Morava et la somme sur un cycle impair"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-313/README.md"
---

# Famille 313 · La sphère de Morava et la somme sur un cycle impair

Statut — Appui local au lemme de l’ancre de CYC-0030.  
Relevé — 2026-11-28  
Mots-clés — sphère locale, homotopie stable, entiers p-adiques, norme de groupe, cycle impair  
Concepts — transfert, affine, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 45)

## Questions et réponses

**Une fois la hauteur et le degré fixés, peut-on exprimer tous les éléments du groupe de la sphère avec une seule liste finie de générateurs ?** On établit d’abord la finitude des groupes calculés après réduction modulo le premier. En combinant la borne sur les filtrations avec la complétude, on obtient en chaque degré une liste finie de générateurs sur les entiers p-adiques.

**Que signifie la finitude annoncée pour la sphère localisée de Morava ?** Pour chaque premier, chaque hauteur positive et chaque degré, le groupe d’homotopie est engendré par une liste finie sur les entiers p-adiques. Cette liste peut dépendre des trois paramètres.

**Pourquoi l’ancre binaire doit-elle être nulle sur une orbite de longueur impaire ?** La somme des équations de transition sur le cycle fait apparaître chaque bit de sommet deux fois. L’ancre apparaît un nombre impair de fois et reste donc seule dans la somme modulo deux.

## En mots simples

On cherche une liste finie à partir de laquelle écrire tous les éléments d’un groupe. On commence par un calcul où les multiples du premier sont effacés. En un degré fixé, seules certaines étapes contribuent et chacune apporte une quantité finie de données. La complétude permet de remonter de ce calcul à une liste de générateurs. Quand on change de hauteur ou de degré, la longueur de la liste peut changer.

## Ce que démontre le manuscrit

La localisation de Morava isole une hauteur dans l’homotopie stable. Une fois cette hauteur choisie, combien faut-il de générateurs pour décrire le groupe de la sphère en un degré donné ? M1, unique manuscrit de la famille, démontre que, pour **tout** premier $p$, toute hauteur entière $n\geq 1$ et tout degré $t\in\mathbb Z$, le groupe $\pi_t L_{K(n)}S_p^\wedge$ est un module de type fini sur les entiers $p$-adiques $\mathbb Z_p$. Ici $S_p^\wedge$ est la sphère complétée en $p$. Chaque élément du groupe s’écrit donc comme une combinaison d’une même liste finie de générateurs à coefficients dans $\mathbb Z_p$. La liste peut dépendre de $p,n,t$. Le théorème vaut aussi pour tout spectre fini $p$-local $F$ à la place de la sphère. Le manuscrit précise que cet énoncé ne fournit aucune borne uniforme sur le nombre de générateurs ou l’ordre de la torsion lorsque les paramètres varient. Il s’agit de paramètres mathématiques, sans encodage d’entrée ni temps de construction annoncé. [M1, p. 4, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/Finite-generation-for-the-Kn-local-sphere-September-24-2026.pdf#page=4)

La preuve passe par le spectre de Moore $S/p$, obtenu en prenant la cofibre de la multiplication par $p$ sur la sphère. La finitude des groupes de cohomologie intervenant dans la descente, puis une borne sur les filtrations qui contribuent à chaque degré, donnent la finitude de chaque groupe d’homotopie de $L_{K(n)}(S/p)$. Le lemme 12.2 remonte à la sphère intégrale grâce à la complétude dérivée en $p$ et à la génération modulo $p$. Un groupe de type fini sur $\mathbb Z_p$ peut lui-même être infini, comme $\mathbb Z_p$ en degré zéro à hauteur un pour un premier impair. [M1, p. 96–99, proposition 12.1, lemme 12.2 et proposition 12.4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/Finite-generation-for-the-Kn-local-sphere-September-24-2026.pdf#page=96)

## Ce qui a débloqué

- **Familles** — réduction, compacité et limite
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Calculer d’abord après réduction modulo le premier puis relever la génération finie au groupe complet.
- **Sphère d’accueil** — algèbre
- **Outil** — Passage des coefficients réduits à la sphère par complétude dérivée. — ancrage : « Le lemme 12.2 remonte à la sphère intégrale grâce à la complétude dérivée en $p$ et à la génération modulo $p$. »
- **Hypothèse qui rend l’outil applicable** — En chaque degré du calcul réduit, les groupes de coefficients sont finis et la filtration est bornée. — ancrage : « La finitude des groupes de cohomologie intervenant dans la descente, puis une borne sur les filtrations qui contribuent à chaque degré, donnent la finitude de chaque groupe d’homotopie de $L_{K(n)}(S/p)$. »
- **Forme d’obstacle levé** — Il fallait passer d’une information modulo le premier à des générateurs du groupe intégral. — ancrage : « Le lemme 12.2 remonte à la sphère intégrale grâce à la complétude dérivée en $p$ et à la génération modulo $p$. »
- **Ce que l’outil ne donne pas** — La génération finie est affirmée séparément pour chaque choix des paramètres.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1, références p. 100](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/Finite-generation-for-the-Kn-local-sphere-September-24-2026.pdf#page=100)

Le tableau retient les travaux décisifs. [Relevé complet des 31 travaux](../../../laboratoire/02_LITERATURE/openai-math-313-travaux-anterieurs.md)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Johannes Anschütz et Arthur-César Le Bras, *A Fourier transform for Banach–Colmez spaces* | 2025 | Transforme un morphisme entre faisceaux de sections en morphisme de fibrés en famille. (réf. 2, p. 31) | à verser |
| Ethan S. Devinatz et Michael J. Hopkins, *Homotopy fixed point spectra for closed subgroups of the Morava stabilizer groups* | 2004 | Relie la cohomologie continue des coefficients à l’homotopie de la sphère localisée. (réf. 12, p. 96) | à verser |
| Laurent Fargues et Peter Scholze, *Geometrization of the local Langlands correspondence* | 2026 | Fournit des repères locaux pour les fibrés de type constant. (réf. 14, p. 30) | à verser |
| Drew Heard, *The Spₖ,ₙ-local stable homotopy category* | 2023 | Donne la convergence forte et la borne de filtration à une page finie. (réf. 15, p. 96) | à verser |
| Michel Lazard, *Groupes analytiques p-adiques* | 1965 | Fournit la dimension cohomologique et la dualité des sous-groupes uniformes. (réf. 20, p. 12) | à verser |
| Akhil Mathew, *The Galois group of a stable homotopy theory* | 2016 | Fournit la descente et la droite d’annulation horizontale de la suite spectrale. (réf. 26, p. 96) | à verser |

## L’opération que reprend le laboratoire

**Dans M1.** Pour un groupe fini $H$ et son algèbre de groupe $k[H]$ sur un corps $k$, la norme additionne tous les translatés d’un vecteur. Sur une copie de $k[H]$, elle envoie la classe du vecteur de base de l’identité sur $\sum_{h\in H}h$. Le résultat reste fixe quand on permute ces termes par translation. Dans la preuve de la proposition 2.7, ce calcul identifie les coinvariants aux invariants sur les modules libres, puis sur leurs facteurs directs projectifs. [M1, p. 14, preuve de la proposition 2.7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/Finite-generation-for-the-Kn-local-sphere-September-24-2026.pdf#page=14)

**Dans CYC-0030.** Une couche du tore donne, sur chaque orbite de longueur première impaire $\ell$, les équations $a+b_i+b_{i+1}=0$ dans $\mathbb F_2$, avec indices modulo $\ell$. Le bit $a$ est la coordonnée de l’ancre dans un vecteur du noyau de la matrice d’incidence. Le rapport établit $a=0$, puis l’égalité de tous les $b_i$ sur l’orbite. Deux directions indépendantes permettent ensuite de propager l’égalité sur le tore entier. [Démonstration de CYC-0030, §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md)

**Transfert.** Prenons pour $H$ le groupe cyclique qui décale les indices d’un cran, pour $T$ ce décalage, et pour $\mathbf 1$ le vecteur constant de valeur un. L’équation devient $(1+T)b=a\mathbf 1$. La norme du manuscrit est ici $N=1+T+\cdots+T^{\ell-1}$. Puisque $T^\ell=1$, on a $N(1+T)=0$ en caractéristique deux. De l’autre côté, $N(a\mathbf 1)=\ell a\mathbf 1=a\mathbf 1$ car $\ell$ est impair. D’où $a=0$ et $Tb=b$. Cette application de la norme explique la somme des équations dans la preuve locale. Elle suppose l’orbite et ses équations identifiées. La découverte des couches dans les clauses et le coût du détecteur relèvent des autres étapes du cycle. [Rapport de CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Test de la condition.** Pour une orbite de cinq sommets, l’énumération des $2^6=64$ couples $(a,b)$ donne exactement $(0,00000)$ et $(0,11111)$. Sur quatre sommets, parmi $2^5=32$ couples, les deux mots constants avec $a=0$ subsistent et deux autres couples apparaissent, $(1,0101)$ et $(1,1010)$. Dans ce second calcul, la norme annule aussi le vecteur constant. La comparaison teste l’étape de parité sur une orbite.

**Verdict.** La norme utilisée dans M1 redonne une preuve du lemme de l’ancre déjà acquis par CYC-0030. Cet appui porte sur cette étape algébrique du détecteur.

## Contrôles et portée

Lecture ciblée du texte paginé, notamment des pp. 4–6, 13–14 et 96–99. Le théorème principal et la somme de norme ont été confrontés aux images des pp. 4 et 14. La contre-lecture a vérifié l’inclusion des degrés négatifs, la distinction entre groupe fini et module de type fini, et l’emploi de $\mathbb F_2$ pour les équations du tore. Les deux orbites ont été énumérées par calcul direct. Les 103 pages du manuscrit et ses dépendances n’ont pas fait l’objet d’un audit indépendant. L’index Lean fourni pour la révision citée ne répertorie pas le théorème de M1. Pour le lemme local, le laboratoire rapporte une compilation de la déclaration d’annulation de l’ancre avec Lean 4.24.0. Cette lecture n’a relancé aucune compilation. [Attestation du laboratoire](../../../laboratoire/06_LEAN/CYC-0030/formalisation.md)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-313/README.md`](../../../fiches/openai-math-313/README.md)
