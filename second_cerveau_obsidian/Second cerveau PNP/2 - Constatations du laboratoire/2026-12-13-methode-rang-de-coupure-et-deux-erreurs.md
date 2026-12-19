---
aliases:
  - "Deux erreurs peuvent-elles faire disparaître le rang d’une matrice d’égalité ?"
origine: "laboratoire"
releve: "2026-12-13"
source: "fiches/2026-12-13-methode-rang-de-coupure-et-deux-erreurs.md"
---

# Deux erreurs peuvent-elles faire disparaître le rang d’une matrice d’égalité ?

Statut — Fiche de méthode du 13 décembre 2026. Argument de rang relu dans la famille OpenAI 382. Exemple de perte de rang vérifié en arithmétique exacte, sans revendication d’antériorité. Aucun transfert démontré à la décision SAT.  
Relevé — 2026-12-13  
Mots-clés — matrice identité, indice partagé, égalité, rang d’aplatissement, coupure, mineur, déterminant, approximation, erreur réelle, norme de Frobenius, congruence, divisibilité, dénominateur dyadique, précision binaire, sensibilité du rang, CYC-0069, géométrie arithmétique des tenseurs  
Concepts — coupure, borne, transfert, verification  
Format — 2026-12-13, Codex, relecture ciblée et contrôles rationnels.

## Questions et réponses

**Peut-on confondre deux colonnes proportionnelles avec deux colonnes indépendantes en arrondissant les entrées et en ne gardant que leur reste ?** Oui. Le tableau de lignes $(1,1/256)$ et $(256,1)$ a rang un. Après arrondi à l’entier le plus proche puis réduction modulo 256, il devient la matrice identité. Le dénominateur joue un rôle décisif.

**Que garantit le minorant de rang de coupure de la famille OpenAI 382 ?** Pour un produit d’indices partagés, le rang subsiste presque entièrement si l’erreur relative tend vers zéro et si les bits du dénominateur deviennent négligeables devant les bits de congruence.

**Pourquoi un rang élevé avant sommation ne certifie-t-il pas une valeur finale non nulle ?** La matrice identité de taille deux a rang deux. La multiplier à gauche par $(1,1)$ et à droite par $(1,-1)^\top$ donne zéro. Avec $(1,1)^\top$ à droite on obtient deux.

## En mots simples

Chaque ligne d’une matrice d’égalité désigne une réponse différente. On accepte à la fois un petit écart numérique et des corrections entières qui disparaissent quand on prend un reste. Le premier écart limite la taille d’un déterminant. Le second le force à être divisible par une grande puissance de deux après élimination des dénominateurs. Comparer les deux contraintes donne une limite à la compression.

## De la coupure à un déterminant

[OpenAI, *Arithmetic tensor geometry*, énoncé et démonstration du minorant de rang](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L457-L514). Dans un produit de contraintes d’égalité, on met d’un côté de la coupure les indices de ligne et de l’autre ceux de colonne. Les indices indépendants traversant la coupure donnent une identité de taille $r$ égale au produit de leurs nombres de valeurs. Les autres indices donnent des répétitions et des zéros. Le rang de cette matrice $Y$ vaut $r$.

On écrit $Y=Z+G+E$, avec $2^b Z$ entier entrée par entrée, $G$ à entrées dans $2^q\mathbb Z$, $b\ge0$, $q\ge1$ entiers, et $\|E\|_F\le\varepsilon\|Y\|_F$ pour $0\le\varepsilon<1$. Le rang $R$ de $Z$ sur les réels satisfait
$$
R\ \ge\ (1-\varepsilon^2)r\,
\frac{q-\log_2(1+\varepsilon/\sqrt{1-\varepsilon^2})}{q+b}.
$$

1. Parmi les blocs identité disjoints qui portent les entrées non nulles de $Y$, la moyenne en norme au carré en donne un où $\|E_0\|_F^2\le\varepsilon^2 r$. Sur le noyau de $B=I_r-E_0=Z_0+G_0$, l’erreur agit comme l’identité. Donc $s=\mathrm{rang}(B)\ge(1-\varepsilon^2)r>0$.
2. Choisir un mineur non nul $D$ d’ordre $s$ de $B$. Si $R\le s$, développer par lignes. Un terme non nul utilise au plus $R$ lignes de $Z_0$. Il appartient donc à $2^{q(s-R)-bR}\mathbb Z$, tout comme la somme. La non-nullité donne $|D|\ge 2^{q(s-R)-bR}$.
3. Les valeurs singulières du mineur donnent $|D|\le(1+\varepsilon\sqrt{r/s})^s$ par moyenne quadratique. Comparer les logarithmes et utiliser le minorant de $s$ si le numérateur est positif. Si ce dernier est négatif ou nul, $R\ge0$ suffit. Pour $R>s$, la conclusion suit déjà de la première étape.

## Test de la condition sur les dénominateurs

Dans l’exemple à deux lignes, le déterminant vaut $1-256/256=0$. L’arrondi efface le coefficient en haut à droite. La réduction modulo une puissance de deux efface celui en bas à gauche. Aucun de ces petits calculs ne donnerait à lui seul l’identité. Le cas général ci-dessous sépare l’effet de l’arrondi de celui de la congruence.

**[Calcul de lecture]** Fixons $r\ge2$ et $q\ge1$. Pour $0\le i,j<r$, posons $Z_{ij}=2^{q(i-j)}$. Toutes ses colonnes sont proportionnelles et son rang vaut un. Prenons $G=-Z$ strictement sous la diagonale et zéro ailleurs, puis $E=-Z$ strictement au-dessus et zéro ailleurs. Alors $Z+G+E=I_r$. La partie basse est divisible par $2^q$. La partie haute vérifie
$$
\frac{\|E\|_F^2}{\|I_r\|_F^2}=
\frac1r\sum_{d=1}^{r-1}(r-d)2^{-2qd}<
\frac1{2^{2q}-1}.
$$
La case en haut à droite exige $b=(r-1)q$ bits de dénominateur. Pour $r$ fixé et $q$ croissant, le minorant de la source tend donc vers $r q/(q+b)=1$. Cette famille atteint la limite de la borne dans ce régime.

**Contrôle reproductible.** Pour $r=2,\ldots,17$ et $q$ dans $\{1,2,4,8,12,16,24,32\}$, vérifier sur chaque entrée les deux conditions d’intégralité, la somme et l’identité $Z_{ij}=Z_{i0}Z_{0j}$. Sommer les carrés au-dessus de la diagonale avec des fractions. Les 128 couples passent. À $r=16,q=8$, on obtient $b=120$, une erreur relative d’environ $0{,}00378224$ et un minorant d’environ $0{,}999305$. Seules les valeurs décimales sont approchées.

## Ce qui a débloqué

- **Familles** — algébrisation, approximation
- **Sphère de départ** — algèbre
- **Sphère d’accueil** — théorie des nombres, analyse
- **Outil** — Comparer la divisibilité et la taille d’un même mineur. — ancrage : « Choisir un mineur non nul $D$ d’ordre $s$ de $B$. »
- **Hypothèse qui rend l’outil applicable** — Les lignes coûteuses en dénominateurs ne peuvent être trop nombreuses dans un terme qui survit. — ancrage : « Un terme non nul utilise au plus $R$ lignes de $Z_0$. »
- **Forme d’obstacle levé** — Une correction de grande norme peut respecter la congruence tout en ayant plein rang. — ancrage : « La partie basse est divisible par $2^q$. »

## Ce que le carnet savait déjà

« tenseurs demi-périmètre » retrouve la [[3 - Veille OpenAI Math/openai-math-379|famille 379]], qui mesure le coût du partage exact. La question sur la certification de l’indépendance d’un nombre et de son exponentielle ne faisait pas remonter cette méthode. La [[2 - Constatations du laboratoire/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs|famille 382]] la situe dans la construction arithmétique.

**[Limite de transfert]** Au [[1 - Fiches de fond/69-existence-et-annulations-dans-la-contraction|cycle 69]], une sommation signée décide de la nullité du scalaire final. Avant d’invoquer le lemme, il faudrait extraire d’un calcul de décision une matrice d’égalité, borner son rang à partir du coût du calcul et contrôler simultanément $b,q,\varepsilon$. Une erreur petite après sommation ne garantit aucune de ces trois propriétés. La piste reste en pause.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs|Veille OpenAI 382 · Indépendance algébrique, périodes et géométrie arithmétique des tenseurs]] (précise par un calcul de rang un et une famille à dénominateurs croissants la limite du lemme matriciel de)
- compare : [[1 - Fiches de fond/69-existence-et-annulations-dans-la-contraction|Que perd-on en gardant seulement la présence d’une contribution tensorielle ?]] (compare le rang avant sommation à la détection d’une annulation après contraction dans)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-13-methode-rang-de-coupure-et-deux-erreurs.md`](../../../fiches/2026-12-13-methode-rang-de-coupure-et-deux-erreurs.md)
