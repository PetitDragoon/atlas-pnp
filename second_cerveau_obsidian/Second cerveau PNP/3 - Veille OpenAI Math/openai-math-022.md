---
aliases:
  - "Famille 022 · Approcher presque tout réel avec un décalage fixé"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-022/README.md"
---

# Famille 022 · Approcher presque tout réel avec un décalage fixé

Statut — Prépublication examinée · analogie de méthode avec CYC-0032  
Relevé — 2026-11-28  
Mots-clés — Duffin–Schaeffer, approximation diophantienne, mesure de Lebesgue, second moment, recouvrements  
Concepts — asymptotique, comptage, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 18)

## Questions et réponses

**Quand des intervalles se recouvrent, comment savoir si presque tout réel appartient à une infinité d’entre eux ?** On regroupe les dénominateurs en blocs et on pondère les intervalles pour limiter le poids des recouvrements. Si la série pondérée diverge, aucun ensemble de mesure positive ne peut éviter tous les blocs assez tardifs.

**Quelles observations d’un recouvrement entrent dans son estimation par second moment ?** On somme les indicatrices des ensembles qui couvrent chaque point. Le carré de cette somme fait intervenir les recouvrements par paires, comme pour les intervalles d’approximation à décalage fixé.

**Quel exemple fini fait échouer cette information pour décider si les clauses couvrent tout le cercle ?** Les deux montages à six lampes ont vingt mots admissibles, les mêmes huit comptes simples et les mêmes vingt-huit comptes doubles. L’un laisse pourtant survivre un mot que l’autre couverture ne laisse pas.

## En mots simples

Autour de chaque fraction décalée, on trace un petit intervalle. Si beaucoup de ces intervalles tombent au même endroit, additionner leurs longueurs peut donner une idée trompeuse de la place couverte. On leur attribue des poids et on mesure combien de fois deux intervalles couvrent un même point. On montre ainsi que presque tout point est atteint encore et encore, même quand les longueurs varient irrégulièrement.

## Ce qui a débloqué

- **Familles** — approximation, probabilités
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — analyse
- **Outil** — Pondérer les indicatrices par blocs de dénominateurs et contrôler leur second moment. — ancrage : « La preuve traite les recouvrements en construisant sur des blocs finis de dénominateurs une somme pondérée d’indicatrices d’intervalles. Elle contrôle la répartition d’une somme de comparaison, la masse perdue et le second moment de la somme retenue. »
- **Hypothèse qui rend l’outil applicable** — La masse pondérée par les résidus premiers au dénominateur a une somme divergente. — ancrage : « Le critère suffisant est la divergence de $\sum_{q\geq1}\varphi(q)\psi(q)/q$, où $\varphi(q)$ compte les entiers de 1 à $q$ premiers avec $q$. »
- **Forme d’obstacle levé** — Exclure qu’une partie de mesure positive reste toujours à découvert malgré les chevauchements. — ancrage : « Ensemble, ces estimations excluent qu’un ensemble de mesure positive évite tous les intervalles à partir d’un certain rang. »
- **Ce que l’outil ne donne pas** — Le théorème métrique ne donne pas de délai de recherche pour un point donné.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** Le manuscrit aide à formuler la question du cycle 32 sur les recouvrements, mais n’apporte aucun appui à une conclusion nouvelle sur SAT ou sur P contre NP. L’écart décisif est visible sur six lampes.

## Ce que démontre le manuscrit

À chaque dénominateur entier $q\geq1$, on place des points $(a+\gamma)/q$, pour tous les entiers $a$, et on autorise autour de chacun une erreur strictement inférieure à $\psi(q)/q$. À quelle condition presque tout réel tombe-t-il dans ces intervalles pour une infinité de dénominateurs ? M1, unique manuscrit de la famille, traite tout décalage réel fixé $\gamma$, même irrationnel, et toute suite de tolérances $\psi$ positives ou nulles, de valeurs finies, même très irrégulière. [M1, p. 3, théorème 1.1 et p. 6, § 2.1]

Le critère suffisant est la divergence de $\sum_{q\geq1}\varphi(q)\psi(q)/q$, où $\varphi(q)$ compte les entiers de 1 à $q$ premiers avec $q$. La conclusion est que, pour presque tout $x$ au sens de Lebesgue, $\|qx-\gamma\|<\psi(q)$ pour une infinité de $q$. Ici, $\|t\|$ est la distance de $t$ à l’entier le plus proche. L’ensemble exceptionnel peut dépendre de $\gamma$ et de $\psi$. Le mot « faible » signifie que le numérateur $a$ est libre, même lorsque $\gcd(a,q)>1$. Les données sont un réel et une suite infinie. Le théorème ne fixe ni longueur d’entrée binaire ni délai pour trouver une approximation. [M1, p. 3, théorème 1.1 et p. 4, § 1.1]

La preuve traite les recouvrements en construisant sur des blocs finis de dénominateurs une somme pondérée d’indicatrices d’intervalles. Elle contrôle la répartition d’une somme de comparaison, la masse perdue et le second moment de la somme retenue. Ensemble, ces estimations excluent qu’un ensemble de mesure positive évite tous les intervalles à partir d’un certain rang. Les grilles décalées et les diviseurs premiers des dénominateurs interviennent dans les estimations. [M1, p. 5, § 1.3, p. 33–34, proposition 5.10, et p. 84–85, § 10.6] [Manuscrit original, OpenAI, 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-weak-inhomogeneous-Duffin-Schaeffer-conjecture-September-25-2026/paper.pdf)

**Contrôle du « presque tout ».** Prenons $\gamma=1/2$ et $\psi(q)=1/4$ aux puissances $q=2^k$, $k\geq1$, avec $\psi(q)=0$ ailleurs. Chaque puissance de deux contribue $1/8$ à la série, car la moitié de ses résidus sont impairs. La série diverge. Pourtant $x=0$ échoue pour tout $q$, puisque sa distance à l’entier le plus proche dans le test vaut toujours $1/2$. Même avec des données aussi simples, la conclusion autorise donc un point prescrit à manquer tous les intervalles.

## Ce que le laboratoire peut en tirer

**Fait du laboratoire.** Le cycle 32 donne deux formules sur le même cercle de six lampes. Parmi les 64 mots binaires, 20 respectent la règle du cercle. Pour chacun de ces 20 mots, soit $X$ le nombre de clauses supplémentaires qu’il viole. Une énumération des deux exemples retrouve les mêmes huit effectifs individuels et les mêmes 28 effectifs d’intersection par paires. La somme des premiers vaut 29, celle des seconds 10. Ainsi $\sum X=29$ et $\sum X^2=29+2\times10=49$ dans les deux cas. Pourtant le nombre de mots avec $X=0$ vaut **zéro** dans une formule et **un** dans l’autre. L’intersection des clauses violées numéros 6, 7 et 8 contient respectivement un mot et zéro. [Démonstration du cycle 32, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md) · [Rapport audité](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Inférence de transfert.** L’objet commun est une somme d’indicatrices dont le carré fait apparaître les recouvrements par paires. Un transfert vers la décision finie devrait fournir, à partir des clauses, des poids ou des informations supplémentaires qui détectent même un unique mot survivant, avec un coût polynomial en la taille de la formule. Le calcul ci-dessus montre précisément ce qui manque aux comptes par paires, même étiquetés. La preuve arithmétique exploite au contraire des relations de divisibilité et une suite arbitrairement longue de blocs. La traduction de ces deux ingrédients en opérations sur les clauses reste à établir.

**Portée des contrôles.** Lecture ciblée du texte paginé de M1, p. 1–7, 33–34 et 84–85. Les p. 3 et 33 du PDF ont été examinées en image à 200 ppp. La contre-lecture a porté sur l’ordre des quantificateurs, le seuil strict et la dépendance de l’ensemble exceptionnel. Les six premiers termes non nuls de l’exemple ont été recalculés en fractions exactes, puis la formule générale vérifiée par parité. Les deux instances du laboratoire ont été réénumérées à partir de leurs clauses. L’index Lean fourni ne répertorie pas M1. Ces contrôles de lecture, conduits par un seul lecteur, laissent ouverte la vérification indépendante de la preuve arithmétique détaillée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 86–87](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-weak-inhomogeneous-Duffin-Schaeffer-conjecture-September-25-2026/paper.pdf#page=86).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Beresnevich, Hauke et Velani, *Borel–Cantelli, zero-one laws and inhomogeneous Duffin–Schaeffer* | 2024 | M1 [1], p. 5. Précédent pour le passage des blocs à la pleine mesure. M1 redémontre le passage pour ses tableaux pondérés. | à verser |
| Beresnevich et Velani, *A mass transference principle and the Duffin–Schaeffer conjecture for Hausdorff measures* | 2006 | M1 [2], p. 85. Transfère la conclusion de pleine mesure aux mesures de Hausdorff dans le corollaire. | à verser |
| Chow et Technau, *Littlewood and Duffin–Schaeffer-type problems in Diophantine approximation* | 2024 | M1 [4], p. 19. Précédent pour la primitivité adaptée au décalage. M1 définit ses propres modèles rationnels. | à verser |
| Green et Walker, *Extremal problems for GCDs* | 2021 | M1 [7], p. 38. Fournit le schéma de récurrence par retrait des facteurs premiers et pivot commun. | à verser |
| Hauke-Treuer, Vazquez et Walker, *Proving the Duffin–Schaeffer conjecture without GCD graphs* | 2026 | M1 [9], p. 38. Fournit la variante pondérée de ce schéma pour les couples de dénominateurs. | à verser |
| Koukoulopoulos et Maynard, *On the Duffin–Schaeffer conjecture* | 2020 | M1 [12], p. 4, 52. Donne l’antécédent homogène de l’analyse des diviseurs communs et la formulation de la majoration de recouvrement. | à verser |
| Pollington et Vaughan, *The k-dimensional Duffin and Schaeffer conjecture* | 1990 | M1 [13], p. 52. Modèle homogène du criblage des déterminants. M1 démontre son estimation décalée. | à verser |
| Selberg, *On an elementary method in the theory of primes* | 1947 | M1 [15], p. 34. Donne le crible majorant pour compter les couples de grilles proches. | à verser |
| Uchiyama, *A note on the sieve method of A. Selberg* | 1962 | M1 [17], p. 34. Précise la forme quadratique du même crible, recalculée dans M1. | à verser |

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Le trio qui distingue deux cercles de six lampes]] (éprouve l'information de second moment sur les deux cercles du cycle 32 : ΣX = 29 et ΣX² = 49 dans les deux, d'où au plus deux survivants par Cauchy–Schwarz (au plus un par Bonferroni), sans séparer zéro de un, ce que tranche l'intersection triple des règles 6, 7 et 8 de)

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-022/README.md`](../../../fiches/openai-math-022/README.md)
