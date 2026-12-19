---
aliases:
  - "Famille 234 · La pression d’un verre de spins et le coût d’une correction de bits"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-234/README.md"
---

# Famille 234 · La pression d’un verre de spins et le coût d’une correction de bits

Statut — Appui local au comptage du cycle 37, par un argument de preuve  
Relevé — 2026-11-28  
Mots-clés — spins d’Ising, pression, rotations de Haar, masque de correction, cercle de lampes  
Concepts — asymptotique, comptage, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 38)

## Questions et réponses

**Comment calculer la pression quand le nombre de spins grandit, même à basse température ?** À toute température positive fixée, la pression limite s’obtient en minimisant sur des chemins qui décrivent les recouvrements entre configurations. La synchronisation exprime les recouvrements des groupes spectraux par des quantiles croissants simultanés. [M1, p. 3–4 et § 2]

**Quelles contraintes spectrales l’expression variationnelle de la pression exige-t-elle ?** Les vecteurs propres sont orthogonaux de Haar, la loi spectrale limite est compacte et les valeurs aberrantes asymptotiques sont exclues. La température est fixée, chaude ou froide.

**Pourquoi la correction de t blocs du cycle 37 coûte-t-elle au plus un facteur 2ᵗ dans le nombre de mots ?** Les positions corrigées sont connues. L’image et le masque de t bits restituent l’orientation initiale, donc une image possède au plus 2ᵗ antécédents.

## En mots simples

Chaque répartition des signes reçoit un poids qui dépend des interactions. Il y a trop de répartitions pour les énumérer quand leur nombre grandit. On compare deux répartitions en mesurant à quel point leurs signes s’accordent. Un chemin résume ces accords et permet de calculer la pression limite à température fixée.

## Ce qui a débloqué

- **Familles** — variations, spectral
- **Sphère de départ** — physique mathématique
- **Transformation** — Exprimer la pression par un minimum sur les profils de recouvrement, avec une contribution spectrale.
- **Sphère d’accueil** — analyse
- **Outil** — Synchroniser les recouvrements des groupes spectraux pour les décrire par des chemins de quantiles — ancrage : « La synchronisation exprime les recouvrements des groupes spectraux par des quantiles croissants simultanés. »
- **Hypothèse qui rend l’outil applicable** — Une rotation uniforme, un spectre limite compact et des extrêmes qui rejoignent ses bords — ancrage : « Les vecteurs propres sont orthogonaux de Haar, la loi spectrale limite est compacte et les valeurs aberrantes asymptotiques sont exclues. »
- **Forme d’obstacle levé** — Calculer la limite de la pression à toute température positive fixée — ancrage : « À toute température positive fixée, la pression limite s’obtient en minimisant sur des chemins qui décrivent les recouvrements entre configurations. »
- **Ce que l’outil ne donne pas** — La limite seule ne quantifie pas l’effet d’une seule configuration distinguée à taille finie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages de preuve qui y renvoient, dans la révision du dépôt citée ci-dessous.

Le tableau retient les appuis décisifs. La [liste complète des 17 travaux](../../../laboratoire/02_LITERATURE/openai-math-234-pression-verres-de-spins-travaux-anterieurs.md) précise l’emprunt et le manuscrit qui l’utilise.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Michael Aizenman, Robert Sims et Shannon L. Starr, *Extended variational principle for the Sherrington–Kirkpatrick spin-glass model* | 2003 | Cadre de la comparaison par cavité pour la borne inférieure. (M1, réf. 1) | à verser |
| Erwin Bolthausen et Alain-Sol Sznitman, *On Ruelle’s probability cascades and an abstract cavity method* | 1998 | Repondération de marques conditionnelles dans une cascade de Poisson. (M1, réf. 6) | à verser |
| Stefano Ghirlanda et Francesco Guerra, *General properties of overlap probability distributions in disordered spin systems. Towards Parisi ultrametricity* | 1998 | Identités entre recouvrements obtenues après perturbation. (M1, réf. 13) | à verser |
| Fu-Hsuan Ho, *A concavity theorem for the Parisi PDE* | 2026 | Concavité de la fonctionnelle du chemin de covariance, avec traduction des normalisations. (M1, réf. 17) | à verser |
| Dmitry Panchenko, *The Parisi ultrametricity conjecture* | 2013 | Contradiction par barycentres pour l’ultramétricité. (M1, réf. 23) | à verser |
| Dmitry Panchenko, *The free energy in a multi-species Sherrington–Kirkpatrick model* | 2015 | Synchronisation des composantes par comparaison avec leur somme. (M1, réf. 24) | à verser |
| David Ruelle, *A mathematical reformulation of Derrida’s REM and GREM* | 1987 | Construction hiérarchique de la cascade de Poisson. (M1, réf. 26) | à verser |

## Ce que démontre le manuscrit

Sur les $2^N$ sommets d’un cube, chaque configuration de spins $\sigma\in\{-1,1\}^N$ reçoit un poids exponentiel qui dépend des interactions entre ses spins. La pression $P_N$ est le logarithme de la moyenne de ces poids, divisé par $N$. La famille comporte un seul manuscrit, M1. Il détermine cette pression à la limite où le nombre de spins tend vers l’infini [M1, p. 1, équation (1.1)]. [Manuscrit du 25 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/All-temperature-pressure-for-orthogonally-invariant-Ising-spin-glasses-September-25-2026/paper.pdf)

L’interaction est la matrice $U_N^\top\Lambda_N U_N$ de taille $N\times N$. Les valeurs propres diagonales de $\Lambda_N$ sont déterministes et $U_N$ est une rotation ou réflexion uniforme au sens de Haar. Pour toute température positive fixée, absorbée dans ces valeurs propres, le théorème suppose que leur loi empirique converge faiblement vers une loi $\mu$ à support compact **et** que les deux valeurs extrêmes convergent aux deux bords correspondants. Alors $P_N$ converge presque sûrement, et son espérance converge, vers la même valeur $\inf_p\{S(p)+G_1(p)\}$. Le chemin croissant $p$ décrit les quantiles de recouvrement, c’est-à-dire du produit scalaire normalisé entre configurations. Le terme spectral $G_1$ dépend de $\mu$. Le supremum sur les champs auxiliaires qui définit $S(p)$ se prend à $p$ fixé, à l’intérieur de l’infimum. Les rotations de tailles différentes peuvent être dépendantes [M1, p. 2–3, théorème 1.1, équations (1.7)–(1.9)].

Deux prolongements précisent la portée du résultat. En l’absence de champ, on peut prendre la limite de taille à température fixée, puis faire tendre la température vers zéro pour obtenir l’énergie maximale par spin. Un champ extérieur déterministe est aussi admis si sa loi empirique converge en distance de transport $W_1$ vers une loi de premier moment absolu fini [M1, p. 44–45, corollaire 7.5, et p. 48–49, théorème 8.1].

## Le masque du lemme 8.4 et le cercle du cycle 37

**Fait du manuscrit.** Pour imposer des moyennes de spins dans des groupes, la preuve envoie chaque configuration vers une configuration admissible la plus proche, en tranchant les ex æquo de façon déterministe. L’image et la liste des positions retournées reconstituent exactement le départ. L’entropie perdue par la correction est donc au plus celle du masque des retournements. Pour des moyennes intérieures rationnelles, des proportions de groupes rationnelles positives et une hauteur de covariance bornée, la preuve estime à $O(\sqrt n)$ le nombre moyen de retournements sur les tailles admissibles. La perte entropique est alors $O(\sqrt n\log(n+1))$ [M1, p. 54–55, lemme 8.4, preuve de (8.22)].

**Fait du laboratoire.** Sur le cercle ordonné de $n\ge5$ lampes, chaque fenêtre de trois doit contenir les deux valeurs. Les $t$ clauses signées ont chacune trois positions distinctes et des supports deux à deux disjoints. Le cycle forme $m=\lfloor n/2\rfloor$ blocs, chacun doté de deux orientations alternées. Un couplage de Hall attribue à chaque clause un bloc distinct contenant un de ses littéraux. [Démonstration du cycle 37, §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Transfert.** Fixons ce couplage et un littéral témoin par clause. Partons des $2^m$ orientations et corrigeons les blocs attribués pour rendre vrais tous les témoins. Le masque de M1 porte ici sur les **orientations des blocs**. Il tient dans les $t$ positions connues du couplage. Chaque image admet donc au plus $2^t$ antécédents, puisque l’image et le masque restituent le départ. On retrouve au moins $2^{m-t}$ mots complets admissibles. Ce raisonnement reprend l’étape réversible du lemme. Le couplage qui garantit la correction vient du cycle.

**Contrôle sur six lampes.** Avec la clause positive sur les positions 1, 3 et 5, fixons à 1 la première lampe du premier bloc. Les huit orientations donnent quatre images, chacune avec deux antécédents. L’énumération des 64 mots trouve 19 solutions au total, dont sept parmi les huit orientations de départ. Le masque rend donc compte des quatre mots garantis, tandis que le comptage exact doit aussi traiter les autres solutions. [Témoin du cycle 37, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

## Une limite sur les deux lampes du cycle 18

Dans la construction locale, $n$ entrées et une lampe libre donnent $D=2^{n+1}$ modèles complets. Si la formule source a exactement une solution, un seul de ces modèles allume les deux lampes. Pour tester la sensibilité d’une somme de poids, donnons poids 2 au double allumage et poids 1 ailleurs. Le logarithme de la moyenne passe de zéro à $\log(1+1/D)\le 1/D$. Les deux exemples à trois entrées donnent respectivement des moyennes de $17/16$ et de $1$. Leur différence peut donc disparaître à la limite, même avant la division par le nombre d’entrées. Ce calcul sur les modèles du montage n’invoque aucune rotation de Haar. La limite du théorème 1.1 ne fournit ni erreur finie à cette échelle ni test de coïncidence sur une instance. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Construction et deux exemples du cycle 18]]

**Verdict.** Le masque de correction de M1 redonne la borne de multiplicité du cycle 37. Le comptage exact pour tout câblage disjoint et la décision générale de SAT restent ouverts dans ce rapprochement.

**Vérifications.** Lecture ciblée du texte paginé de 59 pages, puis contrôle sur les images PDF à 200 ppp des hypothèses, des normalisations et des passages cités aux pages 1–3, 44, 49 et 54–55. La contre-lecture a distingué le coût moyen de correction de M1 et le nombre maximal de blocs corrigibles du cycle. Les témoins à six et à trois lampes d’entrée ont été recomptés par énumération. Aucune entrée correspondant au manuscrit n’a été repérée dans l’index Lean fourni pour la révision figée. Vérifications par un seul lecteur, sans compilation Lean ni audit indépendant de la démonstration.

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-234/README.md`](../../../fiches/openai-math-234/README.md)
