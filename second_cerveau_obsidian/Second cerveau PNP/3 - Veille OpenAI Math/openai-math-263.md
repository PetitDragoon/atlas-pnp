---
aliases:
  - "Famille 263 · Combien d’électrons peut-on retenir et à quel prix peut-on les retirer ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-263/README.md"
---

# Famille 263 · Combien d’électrons peut-on retenir et à quel prix peut-on les retirer ?

Statut — Appui local à une étape déjà établie de CYC-0017. La borne de collision aux tailles demandées reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — ionisation, atome de Coulomb, rayon extérieur, Thomas–Fermi, moyenne conditionnelle, collision de profils cubiques  
Concepts — borne, uniforme, asymptotique, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 40)

## Questions et réponses

**Comment prévoir l’énergie nécessaire pour retirer beaucoup d’électrons à un atome neutre si leur nombre reste petit devant la charge du noyau ?** On impose un prix par électron et on encadre le nombre voulu entre ceux que donnent deux prix différents. Lorsque le nombre d’électrons retirés et le rapport de la charge à ce nombre grandissent tous les deux, l’encadrement détermine le premier terme de l’énergie d’ionisation.

**Comment l’énergie nécessaire pour retirer m électrons croît-elle lorsque m et Z/m augmentent ?** Dans l’atome coulombien non relativiste à deux états de spin, elle est équivalente à la constante de Thomas–Fermi multipliée par m^(7/3).

**Pourquoi oublier la fonction tirée dans le mélange du cycle 17 donne-t-il une majoration de collision ?** Pour chaque profil, le carré de sa probabilité moyenne est au plus la moyenne des carrés des probabilités conditionnelles. La somme sur les profils donne la borne de mélange, dont la valeur numérique globale reste à établir.

## En mots simples

Le prix à payer pour enlever des électrons est une différence entre deux énergies. Il faut comparer des états dont le nombre de particules est imposé. En fixant plutôt un prix par électron, on peut obtenir deux nombres de particules de part et d’autre de la cible. Comme l’énergie décroît avec le nombre de particules, ces deux choix permettent d’encadrer l’énergie recherchée.

## Ce qui a débloqué

- **Familles** — variations, approximation
- **Sphère de départ** — physique mathématique
- **Sphère d’accueil** — analyse
- **Outil** — Encadrer le nombre de particules visé à l’aide de deux prix par électron. — ancrage : « La preuve impose un prix par électron, choisit deux prix dont les nombres de particules encadrent $Z-m$, puis utilise la décroissance de l’énergie avec le nombre de particules. »
- **Hypothèse qui rend l’outil applicable** — Faire croître simultanément le nombre d’électrons retirés et le rapport de la charge nucléaire à ce nombre. — ancrage : « Pour toute suite telle que $m\to\infty$ et $Z/m\to\infty$, le quotient $I_m(Z)/m^{7/3}$ tend vers la constante positive de Thomas–Fermi $a_{\rm TF}$. »
- **Forme d’obstacle levé** — Contrôler l’énergie à nombre de particules fixé à partir de deux problèmes où le prix est fixé. — ancrage : « La preuve impose un prix par électron, choisit deux prix dont les nombres de particules encadrent $Z-m$, puis utilise la décroissance de l’énergie avec le nombre de particules. »
- **Ce que l’outil ne donne pas** — La double asymptotique ne détermine pas de limite quantique pour un nombre fixé d’électrons retirés.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce que démontrent les trois manuscrits

**M1 · Lier un électron de plus.** Un électron supplémentaire est strictement lié si son ajout abaisse l’énergie minimale du système. Pour $M\ge1$ noyaux fixes à des positions distinctes quelconques de l’espace, de charges réelles $z_j\ge1$ de somme $Z$, le manuscrit établit une borne uniforme. Pour tout entier $n\ge1$, si l’énergie à $n$ électrons vérifie $E_n<E_{n-1}$, alors $n\le Z+CM$, avec un même $C$ fini pour toutes les charges et positions. Au-delà, les deux énergies sont égales. L’existence d’un état au seuil reste compatible avec cette égalité. Le modèle est celui de Coulomb non relativiste, avec deux états de spin et une énergie cinétique à un électron $-\Delta/2$. Pour un atome neutre de charge entière $Z\ge1$, l’énergie de première ionisation et le rayon qui laisse en moyenne un demi-électron au-dehors sont chacun compris entre deux constantes universelles strictement positives. La borne de rayon couvre tout état fondamental normalisé. M1 fournit aux deux manuscrits suivants les estimations d’écrantage, c’est-à-dire de la charge nucléaire masquée par les électrons. [M1, p. 3, théorèmes 1.1 et 1.2, corollaire 1.3, et p. 5, §1.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-excess-charge-for-Coulomb-molecules-and-the-outer-radius-of-neutral-atoms-September-24-2026/paper.pdf)

**M2 · Retirer plusieurs électrons.** Pour deux entiers $Z>m\ge1$, l’énergie nécessaire pour retirer $m$ électrons de l’atome neutre vaut $I_m(Z)=E_Z(Z-m)-E_Z(Z)$, où $E_Z(N)$ désigne l’énergie minimale à $N$ électrons. Pour toute suite telle que $m\to\infty$ et $Z/m\to\infty$, le quotient $I_m(Z)/m^{7/3}$ tend vers la constante positive de Thomas–Fermi $a_{\rm TF}$. On obtient aussi cette constante en prenant d’abord la limite supérieure ou inférieure en $Z$ à $m$ fixé, puis la limite en $m$ du quotient. La preuve impose un prix par électron, choisit deux prix dont les nombres de particules encadrent $Z-m$, puis utilise la décroissance de l’énergie avec le nombre de particules. Une limite de l’énergie quantique à $m$ fixé reste hors de l’énoncé. [M2, p. 2, théorème 1.1, et p. 28–29, proposition 6.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-ionization-energies-for-full-Coulomb-atoms-September-24-2026/paper.pdf)

**M3 · Localiser les électrons extérieurs.** L’atome conserve ici ses $Z$ électrons. Pour $1\le m<Z$ entiers, $R_m(\Psi_Z)$ est l’infimum des rayons au-delà desquels le nombre moyen d’électrons est au plus $m$. Pour tout choix des états fondamentaux normalisés $\Psi_Z$, prendre la limite supérieure en $Z$ à $m$ fixé, multiplier par $m^{1/3}$, puis faire tendre $m$ vers l’infini donne $b_{\rm TF}=(81\pi^2/2)^{1/3}$. La même formule vaut pour la limite inférieure. L’ordre des deux opérations figure dans le théorème. La symétrie sphérique des états est superflue. M3 utilise les estimations de M1 pour identifier le profil neutre. Sa masse extérieure limite vaut $b_{\rm TF}^3/r^3$, d’où le rayon $b_{\rm TF}m^{-1/3}$ en résolvant l’équation de masse. Cette identité exacte concerne le profil limite. [M3, p. 2, théorème 1.1, et p. 3, équations (1.6)–(1.7)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-outer-electron-radii-of-neutral-Coulomb-atoms-September-24-2026/paper.pdf)

## Le passage réutilisable dans CYC-0017

**Fait du manuscrit.** Dans la preuve du lemme 5.2, M3 majore une masse électronique conditionnelle par une moyenne de comptes d’électrons dans une couronne agrandie, après changement d’échelle. L’inégalité de Jensen pour le carré donne à cette moyenne une norme quadratique au plus égale à celle du compte de départ. Ce contrôle permet ensuite de borner la contribution des observations exceptionnelles par une constante fois la racine de leur probabilité. [M3, p. 14, lemme 5.2, preuve de (5.7)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-outer-electron-radii-of-neutral-Coulomb-atoms-September-24-2026/paper.pdf#page=14)

**Fait du laboratoire.** Le cycle tire uniformément une fonction distincte $F$ réalisable dans le budget de portes. Pour une origine uniforme dans le cube, $q_F(y)$ est la probabilité d’obtenir l’empreinte $y$ sur les $k$ coefficients cubiques observés après translation. Comme ces translations permutent la population de fonctions, $p_y=\mathbb E_F q_F(y)$ est aussi la fréquence du profil dans la population d’origine. Deux fonctions indépendantes ont le même profil avec probabilité $\sum_y p_y^2$. Le cycle compare la quantité normalisée $X=2^k\sum_y p_y^2-1$ à un seuil. [Démonstration de CYC-0017, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

**Inférence de transfert.** On peut reprendre exactement l’étape de Jensen en oubliant l’identité de $F$. Pour chaque profil, $p_y^2\le\mathbb E_F[q_F(y)^2]$. La somme sur les profils donne le majorant des collisions du cycle. La preuve locale donne même la perte exacte de cette majoration, soit $2^k\sum_y\operatorname{Var}_F(q_F(y))$. Ainsi, mélanger les fonctions avant de compter les collisions peut changer la réponse au test. Le manuscrit apporte une seconde application du même argument. Les estimations de M1 sur les comptes d’électrons ne donnent aucune valeur de ces variances dans la population de circuits. [Bilan de CYC-0017 et condition C-169](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Contrôle chiffré.** À quatre entrées et quatre portes au plus, $k=1$. Les deux effectifs archivés, 8 360 et 5 264, donnent $8\,360^2+5\,264^2=97\,599\,296$ collisions ordonnées avec remise. Le recalcul donne $X=2(97\,599\,296)/13\,624^2-1=149\,769/2\,900\,209<1/16$. Le majorant moyen par fonction relevé vaut $1\,023/1\,703>1/16$. La différence exacte est $1\,592\,400/2\,900\,209$. Ces quatre entrées sont hors du calendrier asymptotique du cycle. [Effectifs et énergie par translation](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md)

## Vérifications et verdict

Lecture ciblée des textes paginés des trois manuscrits et de la preuve locale. Les PDF comptent respectivement 84, 33 et 17 pages. La contre-lecture a porté sur le seuil strict de M1, les deux conditions simultanées de M2 et l’ordre des limites de M3. Les pages M1 p. 3, M2 p. 2 et 29, M3 p. 2, 3 et 14 ont été relues sur des rendus à 200 ppp. Les fractions du test ont été recalculées à partir des effectifs publiés. L’index officiel figé mentionne la déclaration Lean OAI.CoulombAtom.generalized_ionization. L’examen s’est limité à cette entrée, sans inspection du terme de preuve ni compilation locale. La lecture et la contre-lecture relèvent du même lecteur, sans audit indépendant des démonstrations.

**Verdict.** Le lemme 5.2 de M3 appuie la majoration par mélange déjà acquise dans CYC-0017. La borne $X\le1/16$ aux longueurs et budgets prescrits, et sa portée pour P contre NP, restent ouvertes.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-excess-charge-for-Coulomb-molecules-and-the-outer-radius-of-neutral-atoms-September-24-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-ionization-energies-for-full-Coulomb-atoms-September-24-2026/paper.pdf), [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-outer-electron-radii-of-neutral-Coulomb-atoms-September-24-2026/paper.pdf). Les numéros entre crochets renvoient aux références de chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Mathieu Lewin, *Geometric methods for nonlinear many-body quantum systems* | 2011 | La localisation par secteurs conserve l’information de corrélation des électrons dans le cœur conditionnel. (M1 [6] · M1, p. 13) | à verser |
| Elliott H. Lieb, *Bound on the maximum negative ionization of atoms and molecules* | 1984 | Le test pondéré par le potentiel réciproque fournit une première borne sur la charge. (M1 [8]) | à verser |
| Elliott H. Lieb et Barry Simon, *The Thomas–Fermi theory of atoms, molecules and solids* | 1977 | Les équations variationnelles et la comparaison des champs donnent le profil extérieur et le calcul de son énergie. (M1 [10], M2 [7], M3 [LS77]) | à verser |
| Elliott H. Lieb et Walter E. Thirring, *Bound for the kinetic energy of fermions which proves the stability of matter* | 1975 | L’inégalité cinétique assure un premier contrôle intégral de la densité électronique. (M1 [11], M2 [8]) | à verser |
| Michel Rumin, *Balanced distribution-energy inequalities and related entropy bounds* | 2011 | La décomposition spectrale de l’énergie donne la preuve de la borne cinétique grossière. (M1 [17], M2 [10]) | à verser |
| Jan Philip Solovej, *The ionization conjecture in Hartree–Fock theory* | 2003 | La localisation de l’énergie cinétique et la comparaison des potentiels écrantés contrôlent l’extérieur, même sans symétrie radiale. (M1 [21], M2 [13], M3 [S03] · M2, p. 31 et M3, p. 11) | à verser |
| G. M. Zhislin, *A study of the spectrum of the Schrödinger operator for a system of several particles* | 1960 | La condition de liaison stricte fournit les secteurs atomiques où un état fondamental existe. (M1 [24]) | à verser |
| G. M. Zhislin et A. G. Sigalov, *The spectrum of the energy operator for atoms with fixed nuclei on subspaces corresponding to irreducible representations of the group of permutations* | 1965 | Le résultat spectral sur les secteurs de symétrie accompagne le critère de liaison atomique. (M1 [25]) | à verser |
| Philippe Bénilan et Haïm Brezis, *Nonlinear problems related to the Thomas–Fermi equation* | 2004 | La loi classique d’ionisation faible identifie la constante du terme dominant. (M2 [2] · M2, p. 29) | à verser |
| Elliott H. Lieb, *Thomas–Fermi and related theories of atoms and molecules* | 1981 | Les paquets d’ondes cohérents donnent l’essai semi-classique pour la majoration de l’énergie. (M2 [5]) | à verser |
| OpenAI, *Uniform excess charge for Coulomb molecules and the outer radius of neutral atoms* | 2026 | M2 et M3 utilisent les estimations d’écrantage de M1 pour comparer les états extérieurs aux profils limites. (M2 [9], M3 [Oa] · M2, p. 31 et M3, §5) | [[3 - Veille OpenAI Math/openai-math-263\|Fiche de famille]] |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-263/README.md`](../../../fiches/openai-math-263/README.md)
