---
aliases:
  - "Famille 298 · Deux entropies libres finies peuvent différer"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-298/README.md"
---

# Famille 298 · Deux entropies libres finies peuvent différer

Statut — Appui local au cycle 11 par un argument de la preuve  
Relevé — 2026-11-28  
Mots-clés — entropie libre, microétats, divergence relative, masque quadratique, coefficients cubiques  
Concepts — borne, uniforme, transfert, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 43)

## Questions et réponses

**Deux mesures de l’entropie d’une même famille d’opérateurs peuvent-elles différer alors que toutes deux sont finies ?** Oui. Un tuple dont les coordonnées présentent une structure commune en blocs donne deux valeurs finies séparées d’au moins une demi-unité avec les logarithmes du manuscrit.

**L’écart d’entropie libre provient-il de la valeur moins l’infini de l’entropie avec micro-états ?** Les deux entropies du tuple autoadjoint borné construit par les auteurs sont finies. Celle avec micro-états est strictement plus petite.

**Comment le test de CYC-0011 minore-t-il le déficit d’entropie des coefficients cubiques ?** Le test accepte toujours sous la loi masquée et rarement sous la loi uniforme. La divergence de ces deux lois est au moins celle du bit d’acceptation, supérieure à 1 017,66 bits pour le témoin à 49 variables.

## En mots simples

On mesure la même famille de variables de deux façons, par le volume des matrices qui l’imitent et par l’effet d’un bruit ajouté. Le signal est construit de façon que ses coordonnées partagent des blocs. Après ajout de bruit, on peut encore détecter ces blocs bien plus souvent que dans des matrices indépendantes. La seule fréquence de cet événement suffit à minorer l’écart d’entropie entre les lois matricielles. Une comparaison le long de l’ajout de bruit reporte ce déficit sur les mesures initiales.

## Ce qui a débloqué

- **Familles** — probabilités, construction
- **Sphère de départ** — analyse
- **Transformation** — Comparer deux lois de matrices au moyen du seul événement de concentration dans des blocs communs, puis transporter le déficit au temps initial.
- **Sphère d’accueil** — probabilités
- **Outil** — Contraction de la divergence lorsqu’on ne garde que l’indicatrice d’un événement. — ancrage : « La divergence relative entre les deux lois initiales est au moins celle entre les lois de ce bit. »
- **Hypothèse qui rend l’outil applicable** — La dernière coordonnée commute avec les autres et révèle leur décomposition commune en blocs. — ancrage : « La dernière coordonnée du signal initial commute avec les $p$ premières et indique une décomposition en blocs qu’elles partagent. »
- **Forme d’obstacle levé** — Il fallait faire remonter le déficit de la loi bruitée jusqu’au temps où les deux entropies sont comparées. — ancrage : « Le manuscrit ramène ce déficit d’entropie de la loi matricielle bruitée au temps initial pour obtenir son écart entre $\chi$ et $\chi^*$. »
- **Ce que l’outil ne donne pas** — La construction fixe un grand nombre de variables et laisse ouverte la séparation à un nombre plus petit imposé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Comment mesurer la « place » qu’occupe une famille de variables quand leur ordre de multiplication compte ? Une première définition, $\chi$, mesure le volume de grandes matrices qui reproduisent de mieux en mieux les moyennes des produits de ces variables. Une seconde, $\chi^*$, suit l’effet de l’ajout d’un bruit semi-circulaire libre et intègre une quantité appelée information de Fisher libre. L’égalité est connue pour une seule variable. La question est de savoir si, à plusieurs variables, la finitude de la première mesure suffit à garantir l’égalité. [M1, p. 1 et p. 3, § 2]

Le manuscrit unique construit un contre-exemple. Il existe un entier $n\ge 2$ et un $n$-uplet borné d’opérateurs autoadjoints $X$, dans une algèbre de von Neumann munie d’un état tracial normal fidèle, tels que

$$
-\infty<\chi(X)\le\chi^*(X)-\tfrac12<\infty.
$$

Les deux valeurs portent sur **le même** $X$. Pour $\chi$, les microétats sont des matrices hermitiennes $d\times d$ soumises à une borne de norme d’opérateur, avec une limite supérieure lorsque $d$ croît. La construction admet $p=2^{64}$ et $n=p+1$. Elle laisse ouvert ce qui arrive pour un nombre plus petit de variables prescrit à l’avance. [M1, p. 2, théorème 1.1, p. 7, § 4 et p. 9, équation (11)]. [Manuscrit M1, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf)

La dernière coordonnée du signal initial commute avec les $p$ premières et indique une décomposition en blocs qu’elles partagent. Un premier bruit de variance $h>0$, choisi assez petit, rend $\chi(X)$ finie tout en préservant ces blocs. Après un second bruit de variance $t=p^{3/4}$, le contrôle des cumulants d’ordre supérieur rapproche l’entropie analytique de sa référence semi-circulaire. Du côté des matrices, sur la même suite de dimensions choisie pour la borne de volume, l’événement $E_d$ « une part suffisante de l’énergie se concentre dans de petits blocs communs, sous la borne de norme prescrite » reste de probabilité au moins $1/2$. Pour des matrices gaussiennes indépendantes de mêmes variances, sa probabilité est au plus $\exp(-4d^2)$. Ces deux estimations valent pour tout $d$ assez grand de cette suite, à $p,h,t$ fixés. [M1, p. 6, proposition 3.2, p. 9, lemme 4.2, p. 10, lemme 5.1 et p. 12, lemme 6.1]

Le passage réutilisable consiste à ne garder que le bit « $E_d$ a eu lieu ». La divergence relative entre les deux lois initiales est au moins celle entre les lois de ce bit. Les probabilités précédentes donnent une divergence d’au moins $2d^2-\log 2$ en logarithmes naturels. Le manuscrit ramène ce déficit d’entropie de la loi matricielle bruitée au temps initial pour obtenir son écart entre $\chi$ et $\chi^*$. [M1, p. 13–14, preuve du théorème 1.1]

## Ce que fournit déjà le cycle 11

À 49 variables, le laboratoire tire uniformément une **fonction distincte** calculable avec au plus 49 portes, enlève sa partie affine, puis ajoute un masque quadratique homogène uniforme et indépendant. Le test lit les coefficients de degré trois, que ce masque préserve. Il accepte si, pour au moins un choix de deux indices et d’un troisième indice exclu, l’une des deux lignes de coefficients correspondantes est nulle ou si elles sont égales. Cet événement $E$ se produit toujours sous la loi masquée. Sous la loi uniforme du quotient, les $\binom{49}{3}=18\,424$ coefficients cubiques sont des bits indépendants et équitables. Chacune des trois conditions impose $\binom{46}{2}=1\,035$ contraintes pour un choix d’indices fixé. En additionnant les probabilités sur les $3\binom{49}{2}\cdot47=165\,816$ conditions, on obtient $U(E)\le165\,816\,2^{-1\,035}$. Ce majorant appartient au **test cubique**. [Preuve du cycle 11](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0011.md) · [Précision du rédacteur sur les deux tests](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0011-reponse.md)

## Transfert et vérification

**Inférence.** Soit $P$ la loi du seul vecteur des coefficients cubiques après masquage, et $U_3$ la loi uniforme sur ses $18\,424$ bits. Le test dépend entièrement de ce vecteur. Puisque $P(E)=1$, la divergence entre les deux lois du bit d’acceptation vaut exactement $\log_2(1/U_3(E))$. Avec des logarithmes en base deux, l’étape de M1 donne donc

$$
18\,424-H(P)=D_{\mathrm{KL},2}(P\|U_3)
\ \ge\ \log_2\!\frac1{U_3(E)}
\ \ge\ 1\,035-\log_2(165\,816)
\ >\ 1\,017{,}66\ \text{bits}.
$$

Ici $H(P)$ est l’entropie de Shannon, en bits. **Verdict.** Le test déjà construit certifie un déficit de plus de 1 017,66 bits sur les seuls coefficients cubiques à 49 variables. Le calcul convertit les probabilités du cycle en une borne d’entropie. Aux grandes tailles, la probabilité d’acceptation sous la loi masquée reste à borner, et la complexité de Gap-MCSP reste ouverte. [Bilan et limites du cycle 11](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md)

**Contrôles effectués.** Lecture ciblée du texte paginé du manuscrit de 15 pages et confrontation aux images du PDF des pages 2, 9, 12 et 13. Relecture du sens de la divergence, de la sous-suite de dimensions et de l’attribution de la borne uniforme dans la réponse du rédacteur. Le recalcul des deux coefficients binomiaux et du logarithme donne $1\,017{,}660776\ldots$ bits. Cette contre-lecture par le même lecteur porte sur les énoncés et le transfert. Elle ne constitue pas un audit indépendant de la preuve. Aucune entrée correspondant à M1 repérée dans l’index Lean fourni, aucune compilation locale effectuée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf) et les passages où la démonstration emploie ces travaux. Les numéros de page renvoient au manuscrit citant.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| L. Ge, [*Prime factors*](<https://doi.org/10.1073/pnas.93.23.12762>) | 1996 | [M1, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf#page=2) — Utilisation des contraintes de commutation pour limiter le volume des microétats, p. 2. | à verser |
| D. Jekel et J. Pi, [*An elementary proof of the inequality χ≤χ∗ for conditional free entropy*](<https://doi.org/10.4171/DM/969>) | 2024 | [M1, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf#page=10) — Comparaison entre informations de Fisher matricielle et libre pour transporter le déficit au temps initial, p. 10. | à verser |
| A. Nica et R. Speicher, *Lectures on the Combinatorics of Free Probability* (ISBN 9780511735127) | 2006 | [M1, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf#page=4) — Calcul des cumulants, coefficients des partitions et liberté asymptotique avec un tuple déterministe, p. 4–5 et 8. | à verser |
| R. Speicher, [*Multiplicative functions on the lattice of non-crossing partitions and free convolution*](<https://doi.org/10.1007/BF01459754>) | 1994 | [M1, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf#page=2) — Calcul des cumulants par partitions non croisées, p. 2. | à verser |
| S. J. Szarek, [*Metric entropy of homogeneous spaces*](<https://arxiv.org/abs/math/9701213>) | 1998 | [M1, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf#page=2) — Recouvrement volumétrique du groupe unitaire pour borner la probabilité des blocs, p. 2. | à verser |
| D. Voiculescu, [*Limit laws for random matrices and free products*](<https://doi.org/10.1007/BF01245072>) | 1991 | [M1, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf#page=4) — Liberté asymptotique des matrices aléatoires utilisées dans la régularisation, p. 4. | à verser |
| D. Voiculescu, [*The analogues of entropy and of Fisher’s information measure in free probability theory. II*](<https://doi.org/10.1007/BF01231539>) | 1994 | [M1, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf#page=1) — Définition par volumes de microétats avec coupure de norme, p. 1. | à verser |
| D. Voiculescu, [*The analogues of entropy and of Fisher’s information measure in free probability theory. V. Noncommutative Hilbert transforms*](<https://doi.org/10.1007/s002220050222>) | 1998 | [M1, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf#page=1) — Définition par intégration de l’information de Fisher libre le long du bruit, p. 1. | à verser |

## Liaisons

- précise : [[1 - Fiches de fond/42-deux-avantages-au-meme-n|À quelle longueur les deux tests de Gap-MCSP distinguent-ils ensemble ?]] (déduit un déficit d’entropie du test cubique à 49 variables de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-298/README.md`](../../../fiches/openai-math-298/README.md)
