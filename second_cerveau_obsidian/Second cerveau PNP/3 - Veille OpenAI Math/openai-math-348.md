---
aliases:
  - "Famille 348 · Trois géométries d’Einstein et un certificat pour le cycle 50"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-348/README.md"
---

# Famille 348 · Trois géométries d’Einstein et un certificat pour le cycle 50

Statut — Lecture ciblée de trois prépublications. Appui local au cycle 50 pour la vérification d’une borne déjà établie.

Relevé — 2026-11-28

Mots-clés — géométrie d’Einstein, courbure sectionnelle, rigidité, énergie de Ricci, coefficients de Bernstein, triples de variables

Concepts — borne, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 48)

## Questions et réponses

**Comment classer un espace à quatre dimensions si la courbure de ses plans reste positive ou nulle et que l’écart à une même courbure moyenne dans toutes les directions est petit quand on l’intègre au carré ?** Pour une variété lisse, fermée et simplement connexe, M2 obtient trois types différentiables possibles quand l’intégrale du défaut quadratique est assez petite. Ce sont la sphère de dimension quatre, le plan projectif complexe et le produit de deux sphères de dimension deux. Il s’appuie sur la classification exacte de M1, qui inclut le cas où un plan a une courbure nulle.

**Que devient le revêtement universel d’une variété d’Einstein fermée de dimension quatre si un plan a une courbure nulle ?** Sous Ric = 3g et avec courbure sectionnelle partout non négative, c’est un produit de deux sphères rondes de rayon 1/√3.

**Comment les coefficients de Bernstein certifient-ils la borne 391/392 sur les triples ?** Les quatre coefficients de la différence entre la borne et la proportion calculée sont non négatifs. Le dernier est nul, ce qui donne l’égalité pour 47 variables essentielles.

## En mots simples

On connaît les formes possibles d’un espace lorsque sa courbure satisfait partout une relation précise. On voudrait encore reconnaître sa forme quand cette relation présente une petite erreur totale. On suppose qu’une suite de contre-exemples a une erreur qui tend vers zéro. Après lissage, une partie de la suite converge vers un espace qui satisfait exactement la relation et a le même type lisse que les termes assez avancés. Classer cet espace limite exclut la suite de contre-exemples.

## Ce qui a débloqué

- **Familles** — flot et potentiel, compacité et limite
- **Sphère de départ** — géométrie et topologie (métriques en dimension quatre)
- **Transformation** — M2 utilise le lissage par flot et la compacité pour appliquer la classification exacte de M1 à une limite de métriques presque d’Einstein.
- **Sphère d’accueil** — équations et dynamique (flot de Ricci)
- **Outil** — Lissage par flot de Ricci et extraction d’une limite qui garde le type différentiable. — ancrage : « Un lissage par flot de Ricci puis une extraction donnent une limite exactement d’Einstein à courbure sectionnelle non négative, difféomorphe aux termes de la sous-suite à partir d’un certain rang. »
- **Hypothèse qui rend l’outil applicable** — La classification exacte de M1 est requise comme prémisse de M2. — ancrage : « Le manuscrit prend explicitement le corollaire 1.2 de M1 pour prémisse. »
- **Forme d’obstacle levé** — Il fallait préserver le type lisse lors du passage de métriques à petit défaut à une métrique classée. — ancrage : « Un lissage par flot de Ricci puis une extraction donnent une limite exactement d’Einstein à courbure sectionnelle non négative, difféomorphe aux termes de la sous-suite à partir d’un certain rang. »
- **Ce que l’outil ne donne pas** — Dans l’application aux triples, un certificat de signe contrôle chaque support sans déterminer le solde de la population.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que classent les trois manuscrits

Une métrique d’Einstein est une métrique dont le tenseur de Ricci est un multiple constant de la métrique. La courbure sectionnelle mesure la courbure dans un plan tangent donné. Les trois textes portent sur des variétés lisses de dimension quatre, connexes et fermées (compactes sans bord). La dimension est fixée. Les énoncés ne supposent aucun codage fini de la métrique et ne donnent aucun temps de calcul en fonction d’une taille d’entrée.

**M3 · Tous les plans ont une courbure strictement positive.** Pour toute variété d’Einstein satisfaisant ces hypothèses, même non orientable, il existe un facteur d’échelle positif tel que la variété munie de la métrique redimensionnée soit isométrique à la sphère ronde $S^4$, au plan projectif complexe $\mathbb{CP}^2$ muni de la métrique de Fubini–Study, ou à l’espace projectif réel rond $\mathbb{RP}^4$. Une étape centrale de la preuve montre que l’un des deux blocs du tenseur de Weyl s’annule identiquement après choix d’une orientation sur le revêtement orienté si nécessaire. [M3, p. 1, théorème 1.1, et p. 2–3, stratégie de preuve.] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positively-curved-Einstein-four-manifolds-September-23-2026/paper.pdf)

**M1 · Que change un seul plan de courbure nulle ?** Supposons $\mathrm{Ric}_g=3g$ et $K_g(\sigma)\geq 0$ pour tout plan tangent $\sigma$ en tout point. S’il existe au moins un plan où $K_g=0$, le revêtement riemannien universel est isométrique au produit de deux sphères rondes de rayon $1/\sqrt{3}$. Sur ce produit, un plan engendré par une direction de chaque facteur a bien une courbure nulle. La preuve traite l’égalité dans les estimations couplées des deux blocs de Weyl. Avec le cas strictement positif, le corollaire donne les trois revêtements possibles sous $\mathrm{Ric}_g=3g$ et $K_g\geq0$ : $S^4$ ronde de courbure 1, $\mathbb{CP}^2$ de Fubini–Study à cette normalisation, ou le produit précédent. [M1, p. 1, théorème 1.1, p. 2, corollaire 1.2, et p. 3, stratégie de preuve.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Zero-Plane-Rigidity-for-Einstein-Four-Manifolds-October-4-2026/einstein-boundary.pdf)

**M2 · Que reste-t-il si la métrique est seulement proche d’être d’Einstein ?** Le manuscrit prend explicitement le corollaire 1.2 de M1 pour prémisse. Il existe alors une constante universelle $\varepsilon_0>0$ telle que toute variété de la classe considérée, **simplement connexe** et à courbure sectionnelle non négative, soit difféomorphe à $S^4$, $\mathbb{CP}^2$ ou $S^2\times S^2$ dès que

$$
\int_M\left|\mathrm{Ric}_g-\frac{\mathrm{Scal}_g}{4}g\right|_g^2\,d\mu_g<\varepsilon_0 .
$$

L’intégrale mesure le carré du défaut d’Einstein sur toute la variété et est invariante par changement d’échelle. La conclusion identifie le type lisse, sans orientation prescrite. Pour obtenir le seuil, les auteurs supposent qu’il existe des contre-exemples de défaut tendant vers zéro. Un lissage par flot de Ricci puis une extraction donnent une limite exactement d’Einstein à courbure sectionnelle non négative, difféomorphe aux termes de la sous-suite à partir d’un certain rang. La classification de M1 s’applique à cette limite. [M2, p. 1–2, hypothèse 1.1 et théorème 1.2, p. 11, proposition 5.1, et p. 12, fin de preuve.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L2-Einstein-Gap-for-Nonnegatively-Curved-Four-Manifolds-October-5-2026/einstein-gap.pdf)

## Un certificat de signe pour CYC-0050

**Fait du manuscrit.** Un polynôme écrit dans la base de Bernstein sur un intervalle est une moyenne pondérée de ses coefficients. Les poids sont non négatifs et leur somme vaut un en chaque point. Si tous les coefficients sont au moins zéro, le polynôme est donc non négatif sur tout l’intervalle, bords compris. M3 utilise ce critère pour justifier des inégalités polynomiales dans la preuve géométrique. M1 le reprend au bord du domaine de courbure. [M3, p. 39, lemme 7.1.] [M1, annexe A, p. 41, lemme A.1.]

**Fait du laboratoire.** Au repère de 49 entrées et 49 portes, soit $k$ le nombre de variables essentielles d’une fonction. Si au moins deux des trois pivots sont fictifs, leur triple ne contribue pas au prix positif dans le calcul du solde. Le cycle borne ce prix par la proportion $b_k$ des triples contenant au moins deux variables essentielles. Pour tous les supports $k\leq47$, son maximum est $b_{47}=391/392$. Le laboratoire le prouve en observant que remplacer une variable essentielle par une fictive ne peut qu’augmenter le nombre de triples exclus. [Démonstration du cycle 50, formule de $b_k$ et optimisation](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0050.md) · [Bilan et rôle de la borne](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0050.md)

**Transfert recalculé.** Pour appliquer le lemme de M1, on traduit le comptage en polynôme. Sur les $\binom{49}{3}=18\,424$ triples, $\binom{k}{3}$ contiennent trois essentielles et $(49-k)\binom{k}{2}$ en contiennent deux. La proportion a donc pour prolongement polynomial

$$
b(k)=\frac{k(k-1)(145-2k)}{49\cdot48\cdot47}.
$$

En posant $z=k/47$, le polynôme $391/392-b(47z)$ s’écrit $\sum_{i=0}^3 h_i\binom{3}{i}z^i(1-z)^{3-i}$. Ses quatre coefficients exacts, dans l’ordre, sont

$$
(h_0,h_1,h_2,h_3)=\left(\frac{391}{392},\frac{7183}{7056},\frac{419}{7056},0\right).
$$

Leurs signes certifient la borne pour tout $z\in[0,1]$, donc pour les 48 tailles entières de support concernées. Le dernier coefficient nul donne l’égalité pour $k=47$. À cette taille, un triple exclu doit contenir les deux fictives et une des 47 essentielles. On retrouve directement $1-47/18\,424=391/392$.

**Verdict.** Le lemme de Bernstein fournit un certificat algébrique pour cette étape du cycle 50. La répartition des fonctions entre supports et la compensation entre contributions positives et négatives restent nécessaires pour connaître le solde. Les théorèmes sur les variétés ne fournissent pas ces données.

## Portée des contrôles

Lecture ciblée du texte paginé de M1 (p. 1–3 et annexe A), de M2 (p. 1–3 et 11–12) et de M3 (p. 1–3 et §7.1). Les images des premières pages des trois PDF, puis celles de M1 p. 41, M2 p. 2 et M3 p. 39, ont servi à contrôler les quantificateurs, le seuil strict et le sens du critère de Bernstein. La contre-lecture a porté en particulier sur la distinction entre variété, revêtement universel et type lisse. Le certificat a été recalculé en arithmétique rationnelle puis confronté au dénombrement binomial pour chacun des 48 entiers. L’index de formalisation fourni ne contient aucune entrée au titre de ces trois manuscrits. Cette lecture par un seul intervenant couvre les énoncés et le lemme transféré. Une reproduction des preuves géométriques intégrales, une compilation Lean et un audit indépendant restent hors de ce contrôle.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 à M3 et les passages où chaque manuscrit emploie les travaux cités. Le tableau reprend les appuis décisifs parmi les 37 travaux du [relevé complet](../../../laboratoire/02_LITERATURE/rigidite-et-stabilite-des-metriques-einstein-travaux-anterieurs.md). [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Zero-Plane-Rigidity-for-Einstein-Four-Manifolds-October-4-2026/einstein-boundary.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L2-Einstein-Gap-for-Nonnegatively-Curved-Four-Manifolds-October-5-2026/einstein-gap.pdf) · [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positively-curved-Einstein-four-manifolds-September-23-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| G. de Rham, *Sur la réductibilité d’un espace de Riemann* | 1952 | Transforme les deux distributions parallèles en un produit riemannien global. (M1, p. 40, réf. 9) | à verser |
| OpenAI, *Positively curved Einstein four-manifolds* | 2026 | Fournit le cas strictement positif, les identités différentielles et les certificats polynomiaux. (M1, p. 2, 5 et 40, réf. 20) | [[3 - Veille OpenAI Math/openai-math-348\|Famille 348]] |
| OpenAI, *Zero-Plane Rigidity for Einstein Four-Manifolds* | 2026 | Classe la limite exactement d’Einstein, prémisse du résultat de stabilité. (M2, p. 2, réf. 11) | [[3 - Veille OpenAI Math/openai-math-348\|Famille 348]] |
| R. S. Hamilton, *A compactness property for solutions of the Ricci flow* | 1995 | Extrait une limite lisse du flot. (M2, p. 11, réf. 8) | à verser |
| M. J. Gursky et C. LeBrun, *On Einstein manifolds of positive sectional curvature* | 1999 | Donne l’inégalité de gradient raffinée et son coefficient pour le tenseur de Weyl. (M1, p. 23, réf. 12 · M3, p. 23, réf. 18) | à verser |
| F. Boudaoud, F. Caruso et M.-F. Roy, *Certificates of Positivity in the Bernstein Basis* | 2008 | Certifie le signe des polynômes à partir de leurs coefficients sur des intervalles et des simplexes. (M1, p. 40, réf. 2 · M3, p. 38, réf. 5) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-348/README.md`](../../../fiches/openai-math-348/README.md)
