---
aliases:
  - "Famille 269 · L’écart d’énergie de Laughlin et un certificat de couverture pour le cercle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-269/README.md"
---

# Famille 269 · L’écart d’énergie de Laughlin et un certificat de couverture pour le cercle

Statut — Appui local à la vérification d’un certificat de CYC-0032  
Relevé — 2026-11-28  
Mots-clés — écart spectral, état de Laughlin, perturbation scalaire, matrice de Gram, couverture des mots, spectral, flot et potentiel, écart uniforme  
Concepts — uniforme, borne, verification, transfert
Repasse — 2026-11-29, Claude (agent de repasse 2) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Comment montrer que l’écart entre l’énergie la plus basse et la suivante d’un système de particules ne se referme pas quand le nombre de particules grandit, y compris sous un faible potentiel extérieur ?** Sans perturbation, le second manuscrit établit une inégalité entre le carré de l’interaction et l’interaction elle-même, simultanément dans tous les secteurs à grand flux, qui minore chaque énergie positive. Sous un potentiel scalaire borné assez faible, le premier contrôle l’effet des observables locales par le nombre d’électrons manquants et construit une évolution par pertes locales qui fait décroître l’énergie. L’écart reste alors minoré par une constante uniforme et le fondamental reste unique.

**Quelle perturbation conserve la lacune de Laughlin au remplissage 1/3 ?** Sur la sphère, un potentiel scalaire réel à un corps borné, assez faible et projeté au plus bas niveau de Landau préserve une lacune uniforme et le fondamental unique à grand nombre de particules.

**Quel mot ferait échouer le certificat matriciel de couverture du cycle 32 ?** Sur le vecteur d’un mot non couvert, la forme du certificat vaut −1. Sa positivité sur le sous-espace comprimé certifie donc la couverture dans le cas de résidu nul.

## En mots simples

Des particules sont confinées sur une sphère, et leur état d’énergie la plus basse est connu exactement. Il faut montrer que l’état suivant reste à distance fixe en énergie quand le nombre de particules grandit, et que cette distance survit à une petite perturbation extérieure. La difficulté est que la perturbation totale peut croître avec le nombre de particules. Sans perturbation, une inégalité entre le carré de l’énergie et l’énergie elle-même, vérifiée par un calcul exact en fractions, donne l’écart. Avec perturbation, on mesure l’effet des perturbations locales par le nombre de particules manquantes, puis on fait évoluer l’état par pertes locales en faisant toujours baisser l’énergie.

## Ce qui a débloqué

- **Familles** — spectral, flot et potentiel
- **Sphère de départ** — physique mathématique (électrons sur la sphère au plus bas niveau de Landau)
- **Transformation** — remplacer la question de l’écart par l’inégalité d’opérateurs $H_Q^2\geq\gamma H_Q$, simultanément dans tous les secteurs [M2, p. 1–2, théorème 1.1] ; sous perturbation, contrôler l’effet des observables locales sur les états d’énergie nulle par le nombre d’électrons manquants [M1, p. 4–5, § 1.3].
- **Sphère d’accueil** — algèbre (matrices de Gram, vérification rationnelle), équations et dynamique (évolution par pertes locales)
- **Outil** — le lemme de compression, selon lequel $WCW^*\succeq0$ équivaut à $GCG\succeq0$ pour $G=W^*W$, même singulière [M2, p. 10–11, lemme 5.1, et p. 19–20, annexe A.3] ; une évolution par pertes locales qui fait décroître l’énergie [M1, p. 46, théorèmes 6.6 et 7.1]. — ancrage : « Pour tout opérateur auto-adjoint $C$ sur l’espace des colonnes, $WCW^*\succeq0$ équivaut à $GCG\succeq0$. »
- **Hypothèse qui rend l’outil applicable** — $0<\gamma<\gamma_*$ et $Q\geq Q_\gamma$ ; sous perturbation, $q=3(N-1)$, $N\geq N_*$, $\|\varphi\|_\infty\leq1$, $|\lambda|\leq\lambda_*$, potentiel réel mesurable projeté sur le plus bas niveau de Landau. — ancrage : « Au même flux $q=3(N-1)$, le potentiel réel mesurable $\varphi$ est projeté sur le plus bas niveau de Landau et appliqué à chaque électron avec l’amplitude $\lambda$. Il existe $\lambda_*,\Delta_*>0$ et $N_*<\infty$ tels que, pour tout $N\geq N_*$, tout profil $\|\varphi\|_\infty\leq1$ et tout réel $|\lambda|\leq\lambda_*$, les deux plus basses énergies comptées avec multiplicité vérifient $E_1-E_0\geq\Delta_*$. »
- **Forme d’obstacle levé** — il fallait un écart d’énergie uniforme en la taille, alors que la perturbation totale peut croître comme le nombre de particules ; une évolution locale le long de laquelle l’énergie ne fait que décroître préserve l’écart. — ancrage : « La preuve doit gérer une perturbation totale dont la norme peut croître comme $N$. Elle contrôle l’effet des observables locales sur les états d’énergie nulle par le nombre d’électrons manquants, puis construit une évolution par pertes locales qui fait décroître l’énergie. »
- **Ce que l’outil ne donne pas** — sur la sphère finie, le seuil numérique de flux reste ouvert et l’extrémité $\gamma_*$ est exclue ; seul le corollaire planaire l’atteint.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les deux manuscrits

Des électrons se déplacent sur une sphère dans le plus bas niveau de Landau. Chaque paire contribue à l’énergie par un projecteur de coefficient un. Au flux de Laughlin, l’état de plus basse énergie est unique. Même si l’on connaît cet état exactement, il reste à montrer que le premier état excité ne s’en approche pas arbitrairement en énergie lorsque la sphère grandit. M2 établit cette séparation pour le système sans perturbation. M1 étudie ensuite ce qu’elle devient sous l’action d’un potentiel extérieur.

**M2 · Une borne uniforme avant perturbation.** Soit $Q$ le flux entier et $H_Q$ l’interaction agissant sur tous les secteurs de zéro à $Q+1$ électrons. Posons $\gamma_* = 4616733319001/10^{14}$. Pour tout $0<\gamma<\gamma_*$, il existe un entier $Q_\gamma$ tel que $H_Q^2\geq\gamma H_Q$ pour tout $Q\geq Q_\gamma$, simultanément dans tous les secteurs. Chaque valeur propre positive vaut donc au moins $\gamma$. Pour $Q=3(N-1)$ et tout nombre d’électrons $N$ suffisamment grand, le noyau est la droite de Laughlin et le premier état excité coûte au moins $1/25$ au-dessus du fondamental. Sur la sphère finie, l’énoncé laisse ouvert le seuil numérique de flux et exclut l’extrémité $\gamma_*$ de son quantificateur. Le corollaire planaire atteint cette extrémité, pour tout $N\geq2$. [M2, p. 1–2, théorème 1.1 et corollaire 1.2, p. 15, lemme 6.2, p. 16, corollaire 7.1]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026.pdf)

**M1 · Stabilité sous un potentiel scalaire.** Au même flux $q=3(N-1)$, le potentiel réel mesurable $\varphi$ est projeté sur le plus bas niveau de Landau et appliqué à chaque électron avec l’amplitude $\lambda$. Il existe $\lambda_*,\Delta_*>0$ et $N_*<\infty$ tels que, pour tout $N\geq N_*$, tout profil $\|\varphi\|_\infty\leq1$ et tout réel $|\lambda|\leq\lambda_*$, les deux plus basses énergies comptées avec multiplicité vérifient $E_1-E_0\geq\Delta_*$. Le fondamental reste donc unique, même si son vecteur change. Le profil peut dépendre de $N$. La preuve doit gérer une perturbation totale dont la norme peut croître comme $N$. Elle contrôle l’effet des observables locales sur les états d’énergie nulle par le nombre d’électrons manquants, puis construit une évolution par pertes locales qui fait décroître l’énergie. La minoration finale concerne le secteur à $N$ électrons. [M1, p. 3, théorème 1.1, p. 4–5, § 1.3, p. 46, théorèmes 6.6 et 7.1, p. 55, (8.11)]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/uniform-stability-spherical-laughlin-gap.pdf)

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages de preuve des deux manuscrits. M2 traite l’interaction sans perturbation. M1 reprend sa borne et démontre la stabilité sous un potentiel extérieur. [M2, p. 20–22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026.pdf#page=20) · [M1, p. 68–69](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/uniform-stability-spherical-laughlin-gap.pdf#page=68).

La [liste complète des 21 travaux](../../../laboratoire/02_LITERATURE/openai-math-269-travaux-anterieurs.md) précise le rôle de chacun. Les emprunts décisifs figurent ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| G. Ortiz, Z. Nussinov, J. Dukelsky et A. Seidel, *Repulsive interactions in quantum Hall systems as a pairing problem* | 2013 | M2 [18], p. 4–5 et 10. La forme en annihilateurs de paires, le couplage des moments angulaires et le changement diagonal de coordonnées fournissent les représentations adaptées aux comparaisons de flux. | à verser |
| G. C. Wick, *The evaluation of the collision matrix* | 1950 | M2 [27], p. 5. La mise en ordre normal développe le carré de l’interaction en contributions à deux, trois et quatre corps. | à verser |
| Helfried Peyrl et Pablo A. Parrilo, *Computing sum of squares decompositions with rational coefficients* | 2008 | M2 [19], p. 20. Le signe des coefficients du polynôme caractéristique permet d’écarter toute valeur propre négative dans les matrices symétriques du certificat. | à verser |
| OpenAI, *A Fock-space inequality and the Laughlin spectral gap* | 2026 | M1 [16], p. 8, 47 et 56. Le théorème 2.2 reprend la lacune uniforme sans perturbation de M2. L’annexe adapte ses sept carrés rationnels en conservant davantage de blocs à quatre corps. | [famille 269, M2](#ce-que-démontrent-les-deux-manuscrits) |
| E. H. Lieb et D. W. Robinson, *The finite group velocity of quantum spin systems* | 1972 | M1 [8], p. 14. L’itération des commutateurs contrôle jusqu’où une observable initialement locale peut se propager dans le temps. | à verser |
| G. Lindblad, *On the generators of quantum dynamical semigroups* | 1976 | M1 [10], p. 51. Le générateur de l’évolution par pertes locales a la forme d’un semi-groupe quantique préservant la trace. M1 vérifie également la positivité directement. | à verser |
| S. Bachmann, S. Michalakis, B. Nachtergaele et R. Sims, *Automorphic equivalence within gapped phases of quantum lattice systems* | 2012 | M1 [2], p. 14, 25 et 54. Le flot spectral exact transporte la droite fondamentale tant que l’écart d’énergie reste ouvert le long du chemin. | à verser |

## Du lemme de compression au cercle de CYC-0032

**Fait de M2.** La preuve compare des sommes de carrés sur des blocs de spin. Des vecteurs censés décrire un bloc peuvent être linéairement dépendants. Si $W$ rassemble ces vecteurs en colonnes, $G=W^*W$ désigne leur matrice de Gram. Pour tout opérateur auto-adjoint $C$ sur l’espace des colonnes, $WCW^*\succeq0$ équivaut à $GCG\succeq0$. La notation signifie que la forme quadratique est positive ou nulle sur tout vecteur. Les deux tests vérifient la positivité de $C$ sur le même sous-espace, puisque $\operatorname{im}(G)=\operatorname{im}(W^*)$. Ils fonctionnent même lorsque $G$ est singulière. Le manuscrit exploite cette propriété dans sa vérification rationnelle. [M2, p. 10–11, lemme 5.1, et p. 19–20, annexe A.3].

**Fait du laboratoire.** Les mots admissibles du cercle ne contiennent aucune fenêtre cyclique de trois bits égaux. Chaque clause supplémentaire définit un événement $E_i$ constitué des mots qui la violent. Si ces événements couvrent tous les mots admissibles, la formule est insatisfaisable. Le cycle calcule la population du cercle, les tailles des événements et celles de leurs intersections deux à deux. Son certificat majore le nombre de survivants par le résidu $\|u-Aa\|^2$, où $u$ est la colonne de uns, les colonnes de $A$ sont les indicatrices des événements et $a$ est un vecteur de coefficients. Un résidu strictement inférieur à un certifie la couverture. [Démonstration du cycle 32, § 1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Transfert vérifié sur le cas du résidu nul.** Prenons $W=[u\;A]$ et $C=\operatorname{diag}(-1,k,\ldots,k)$ avec $k>0$. La matrice sur les mots est $WCW^*=kAA^*-uu^*$. Si elle est positive, tout mot doit être couvert. En effet, sur le vecteur unitaire d’un mot non couvert, la forme vaut $-1$. Le lemme de M2 permet de vérifier cette positivité sur $GCG$, une matrice de taille $t+1$ pour $t$ clauses, entièrement déterminée par les comptages du cycle. Si $u=Aa$, l’inégalité de Cauchy–Schwarz donne le certificat avec tout $k\geq\|a\|^2$ strictement positif. Cela reformule le cas où les indicatrices représentent exactement la constante.

**Calcul sur cinq lampes.** L’énumération des 32 mots donne dix mots admissibles. Sur les positions $(1,2,4)$, les huit orientations de $000$ à $111$ ont respectivement pour effectifs $(1,0,2,2,2,2,0,1)$. Les huit indicatrices somment à $u$, donc $a$ tout à un et $k=8$ conviennent. L’élimination rationnelle confirme que $GCG$ est positive, malgré deux événements vides. Si l’on retire l’orientation $000$, le mot $00101$ survit seul. Sur ce mot, l’inégalité échoue et la matrice comprimée échoue également au test de positivité. [Témoin et seuil du cycle 32, § 2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Verdict.** Le lemme de M2 fournit une vérification matricielle du certificat de couverture à résidu nul de CYC-0032. Le cycle sait déjà vérifier ce cas et traite aussi les résidus strictement compris entre zéro et un. Aucun gain de coût n’a été mesuré. Les deux instances du cycle à six lampes ayant les mêmes comptes simples et doubles gardent la même matrice comprimée, bien que leurs verdicts diffèrent. Le seuil de stabilité de M1 ne fournit aucune de leurs intersections triples. [Rapport du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

## Contrôles et portée

Lecture ciblée des deux textes paginés et de leurs preuves aux passages cités. Les pages PDF 3 et 30 de M1 et 1, 2, 10 et 11 de M2 ont aussi été examinées sur des extraits rendus à 200 dpi. La contre-lecture a distingué la borne sur les énergies positives en espace de Fock de la borne entre les deux premières énergies au remplissage de Laughlin. Le test sur les lampes a été recalculé par énumération et élimination en fractions exactes. Les sept lignes du certificat physique de M2 n’ont pas été rejouées. L’index Lean de la révision citée recense M2 et la déclaration `OAI.Laughlin.mainTarget_proved`. Aucun journal de compilation externe n’a été contrôlé et aucune compilation locale n’a été effectuée. La fiche procède d’un lecteur unique, sans audit indépendant ni changement de niveau du cycle. [Notice Lean indiquée par le catalogue de la famille](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/269.md)

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-269/README.md`](../../../fiches/openai-math-269/README.md)
