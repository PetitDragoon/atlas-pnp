---
aliases:
  - "Famille 267 · Combien de particules restent dans le condensat d’un gaz dilué ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-267/README.md"
---

# Famille 267 · Combien de particules restent dans le condensat d’un gaz dilué ?

Statut — Prépublications mathématiques. Appui local au diagnostic de perte d’information de CYC-0018, avec une application à la fusion de CYC-0040.  
Relevé — 2026-11-28  
Mots-clés — condensation de Bose–Einstein, déplétion quantique, sphères dures, affinité de deux mesures, lampes équilibrées  
Concepts — borne, uniforme, asymptotique, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 41)

## Questions et réponses

**Comment déterminer la fraction des particules qui quitte le mode constant quand la répulsion reste fixée et que le gaz devient très dilué ?** On fait d’abord grandir la boîte à densité fixée. Pour une répulsion bornée, on contrôle séparément les variations dans les cubes et entre leurs moyennes. Au fondamental, la fraction hors du mode constant est au premier ordre proportionnelle à la racine carrée de la densité, avec un coefficient fixé par la longueur de diffusion.

**Quel ordre des limites sert à calculer la déplétion quantique du gaz de sphères dures ?** On prend d’abord la limite thermodynamique à densité fixée, puis la limite de faible densité. Au fondamental, la fraction hors du mode constant est équivalente à 8√(ρa³)/(3√π).

**Pourquoi l’accord des distributions projetées ne certifie-t-il pas un modèle commun au cycle 18 ?** Des lois peuvent devenir identiques après oubli de variables alors que leurs supports complets sont disjoints. Une masse commune sur des modèles complets exige un témoin d’intersection.

## En mots simples

Une particule peut s’écarter du mouvement commun même lorsque le gaz est dans son état de plus basse énergie. Une mesure faite dans une seule petite boîte peut masquer un désaccord entre deux boîtes. On évalue donc les variations à l’intérieur des boîtes et on compare ensuite ce qui s’y passe en moyenne. On agrandit d’abord le système en gardant la même densité. On peut alors déterminer comment la fraction manquante diminue lorsque le gaz se raréfie.

## Ce qui a débloqué

- **Familles** — local-global, approximation
- **Sphère de départ** — physique mathématique
- **Transformation** — Séparer les fluctuations dans les cubes de la comparaison à grande distance, puis lire la déplétion dans la limite diluée.
- **Sphère d’accueil** — analyse
- **Outil** — Décomposition de l’écart au mode constant en variations internes et en variations des moyennes locales, pour la répulsion bornée. — ancrage : « Dans la preuve, la variation à l’intérieur des cubes et la variation entre leurs moyennes sont contrôlées séparément. »
- **Hypothèse qui rend l’outil applicable** — Le potentiel répulsif de la classe bornée considérée reste fixé dans les deux limites. — ancrage : « Pour chaque $v$ de la classe de M4, fixé dans les deux limites, soit $a_v>0$ sa longueur de diffusion. »
- **Forme d’obstacle levé** — Il fallait contrôler à la fois les fluctuations de chaque cube et le désaccord entre cubes. — ancrage : « Dans la preuve, la variation à l’intérieur des cubes et la variation entre leurs moyennes sont contrôlées séparément. »
- **Ce que l’outil ne donne pas** — Le résultat à température positive sur les sphères dures établit la condensation pour une température choisie à densité fixée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que mesurent les cinq manuscrits

Dans une boîte périodique de côté $L$ en trois dimensions, $N$ bosons interagissent. La fraction $B$ mesure combien occupent l’orbitale constante, l’état d’impulsion nulle. Une condensation signifie que cette fraction garde une borne inférieure strictement positive quand la boîte grandit à densité fixée. La déplétion $1-B$ mesure la fraction restante. Deux interactions sont étudiées. Des sphères dures interdisent deux centres à distance inférieure ou égale à $a$. Un potentiel borné autorise le rapprochement et lui associe un coût. Les paramètres de taille sont ici $N$ et $L$, avec $N/L^3\to\rho$.

| Manuscrit et rôle | Énoncé et conditions |
|---|---|
| M5 · Condensation des sphères dures à température nulle | Il existe deux constantes absolues $\varepsilon_0,c_0>0$. Pour tous $a,\rho>0$ fixés avec $\rho a^3<\varepsilon_0$, pour toute suite $N,L\to\infty$ de densité tendant vers $\rho$ et pour tout choix de vecteurs propres fondamentaux bosoniques normalisés, même complexes, $\liminf B\ge c_0$. La même borne vaut pour les mélanges d’états fondamentaux. [M5, p. 3, théorème 1.1 et corollaire 1.2]. [PDF de M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ground-state-condensation-in-the-dilute-hard-sphere-gas-September-24-2026/paper.pdf) |
| M1 · Passage des sphères dures à température positive | Pour tout $a>0$, il existe $\rho_*(a)>0$ tel que, pour chaque densité fixée $0<\rho<\rho_*(a)$, il existe une température fixée $T(a,\rho)>0$ pour laquelle $\liminf B>0$ dans l’état canonique de Gibbs exact. La température reste fixe pendant la croissance du volume. La valeur critique de la transition reste indéterminée. [M1, p. 3, théorème 1.1]. [PDF de M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/positive-temperature-hard-spheres.pdf) |
| M2 · Quantité et répartition des particules déplétées pour les sphères dures | À température nulle, pour $a>0$ fixé, le profil des impulsions non nulles $k$, lues à l’échelle $k/\sqrt{8\pi\rho a}$ et pondérées par leurs occupations divisées par $N\sqrt{\rho a^3}$, tend vers la mesure de Bogoliubov contre toute fonction test continue bornée. Pour chaque test et chaque tolérance, le seuil de densité peut en dépendre. On prend **d’abord** la limite thermodynamique à chaque densité, **puis** la limite diluée $\rho\downarrow0$. Le test constant 1 donne $1-B=\frac{8}{3\sqrt\pi}\sqrt{\rho a^3}+o(\sqrt{\rho a^3})$, uniformément sur les états fondamentaux purs ou mixtes, pour toutes les valeurs d’accumulation thermodynamiques. [M2, p. 3, théorème 1.1 et corollaire 1.2]. [PDF de M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quantum-Depletion-and-Momentum-Distribution-in-the-Dilute-Hard-Sphere-Bose-Gas-October-5-2026/Quantum-Depletion-in-the-Dilute-Hard-Sphere-Bose-Gas.pdf) |
| M4 · Borne uniforme pour une répulsion bornée | Fixons un potentiel $v$ mesurable, borné, radial, positif ou nul, à portée finie, non nul sur un ensemble de mesure positive. Il existe $\rho_*(v),c_*(v)>0$ tels que, pour tout $0<\rho<\rho_*(v)$, dès que $L\ge L_0(\rho,v)$, on a $B\ge c_*(v)$ pour tout entier $N\ge1$ tel que $\rho/2\le N/L^3\le2\rho$ et toute température $0\le T\le\rho^2$, dans les unités du manuscrit. Le minorant est uniforme en densité, le seuil de volume dépend de celle-ci. [M4, p. 2, théorème 1.1]. [PDF de M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-density-uniform-condensate-bound-for-dilute-Bose-gases-September-27-2026/paper.pdf) |
| M3 · Coefficient de déplétion pour une répulsion bornée | Pour chaque $v$ de la classe de M4, fixé dans les deux limites, soit $a_v>0$ sa longueur de diffusion. À température nulle, pour tout $\epsilon>0$, à toute densité assez petite en fonction de $v,\epsilon$, la limite supérieure sur toute suite thermodynamique du supremum sur les états fondamentaux de l’écart absolu entre $(1-B)/\sqrt{\rho a_v^3}$ et $8/(3\sqrt\pi)$ est au plus $\epsilon$. Ce théorème porte sur la déplétion totale. Dans la preuve, la variation à l’intérieur des cubes et la variation entre leurs moyennes sont contrôlées séparément. [M3, p. 1–3, théorème 1.1 et équation (1.1)]. [PDF de M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quantum-Depletion-for-Fixed-Bounded-Repulsive-Potentials-October-5-2026/fixed-repulsion-quantum-depletion.pdf) |

## Un lemme sur le recouvrement de deux lois

**Manuscrit.** Pour comparer deux cellules, M1 marque une particule dans l’une ou l’autre et conserve l’information sur les autres particules. L’occupation s’écrit comme une moyenne d’affinités entre les mesures ainsi obtenues. Dans un espace fini, l’affinité de $P,Q$ vaut $\sum_z\sqrt{P(z)Q(z)}$. Le lemme 9.1 donne un certificat quantitatif. Si une mesure $\nu$ de masse $m>0$ est absolument continue par rapport à $P$ et à $Q$, et si les intégrales des carrés de ses densités respectives sont majorées par $C_P,C_Q$, alors $\operatorname{Aff}(P,Q)\ge m^2/\sqrt{C_PC_Q}$. Appliquer la même projection aux deux mesures peut **augmenter** leur affinité. Dans le gaz, les estimations de trajectoires servent à construire la mesure commune et à payer ses seconds moments. [M1, p. 44–45, §9.1, lemme 9.1 et équation (9.3)].

**Laboratoire.** Dans CYC-0018, chaque affectation des $n$ entrées sources et de la lampe $U$ détermine toutes les autres variables. Si $s$ affectations satisfont la formule source et $D=2^n$, les $2D$ modèles complets comprennent $s$ doubles allumages. Chacune des deux lampes est allumée dans exactement $D$ modèles. [Construction et décompte de CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Transfert et calcul.** Prenons $P$ uniforme sur les modèles où $U=1$, et $Q$ uniforme sur ceux où $V=1$. Sur les modèles complets, chaque double allumage apporte $1/D$ à l’affinité, qui vaut donc exactement $s/D$. Pour un témoin commun connu $z$, la masse unité en $z$ a $C_P=C_Q=D$ et le lemme donne $1/D$, borne atteinte si $s=1$. Après projection sur les entrées sources, les deux lois sont uniformes sur les mêmes $D$ affectations, y compris si $s=0$. L’affinité projetée vaut toujours 1. Sur les deux exemples à trois entrées de la fiche locale, l’énumération des 16 modèles donne respectivement 1 et 0 doubles allumages, soit des affinités complètes $1/8$ et $0$. La probabilité inconditionnelle du premier double allumage vaut, elle, $1/16$. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Exemples du cycle des deux lampes]]

Le même sens d’inégalité éclaire la fusion de CYC-0040. Pour le mot public **0101**, chaque liaison prise isolément a un prolongement, et les deux ensemble imposent $y_1=y_2$, incompatible avec $x_1=1$. Un témoin commun doit donner les mêmes valeurs aux états partagés des deux blocs. L’oubli de ces valeurs avant la comparaison peut créer un recouvrement apparent, exactement comme la projection des deux lois de lampes. Le cycle fournit déjà la méthode pour conserver ces états à la frontière. [Témoin de CYC-0040](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**Verdict.** Le lemme d’affinité permet de quantifier la perte d’information dans CYC-0018 et d’expliquer un faux positif de fusion dans CYC-0040. Construire une mesure commune de masse positive sur les modèles complets demande encore de certifier leur intersection à partir des clauses. Les estimations géométriques du gaz ne fournissent ni ce certificat en temps polynomial sur toute entrée promise, ni une amélioration mesurée du solveur.

**Contrôles et portée.** Lecture ciblée des cinq textes paginés et contre-lecture des quantificateurs sur les originaux de la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. Les pages PDF M1 p. 3 et 44, M2 p. 3, M3 p. 2, M4 p. 2 et M5 p. 3 ont été examinées sur rendus à 200 dpi. Le calcul fini des lampes a été rejoué par énumération de la règle des deux sorties. Le cas CYC-0040 est repris du rapport cité. L’index officiel de formalisation consulté ne répertorie aucun des cinq manuscrits. La lecture par un seul intervenant ne comprend ni compilation Lean locale, ni vérification ligne à ligne des preuves physiques, ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1 (références p. 54)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/positive-temperature-hard-spheres.pdf#page=54), [M2 (références p. 78)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quantum-Depletion-and-Momentum-Distribution-in-the-Dilute-Hard-Sphere-Bose-Gas-October-5-2026/Quantum-Depletion-in-the-Dilute-Hard-Sphere-Bose-Gas.pdf#page=78), [M3 (références p. 48)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quantum-Depletion-for-Fixed-Bounded-Repulsive-Potentials-October-5-2026/fixed-repulsion-quantum-depletion.pdf#page=48), [M4 (références p. 39)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-density-uniform-condensate-bound-for-dilute-Bose-gases-September-27-2026/paper.pdf#page=39), [M5 (références p. 51)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ground-state-condensation-in-the-dilute-hard-sphere-gas-September-24-2026/paper.pdf#page=51).

La [liste complète des 34 travaux](../../../laboratoire/02_LITERATURE/condensation-et-depletion-du-gaz-dilue-travaux-anterieurs.md) précise les emprunts de chaque manuscrit. Les étapes principales figurent ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *A density-uniform condensate bound for dilute Bose gases* | 2026 | Loi des chemins et moments des rencontres entre deux itinéraires. M5, p. 31 (réf. 29). Voir aussi M1, p. 5, 37 et M3, p. 3–6 pour les queues de densité. | [[3 - Veille OpenAI Math/openai-math-267\|fiche de la famille 267]] |
| Ádám Timár, *Boundary-connectivity via graph theory* | 2013 | Connexité de la frontière extérieure utilisée pour contourner les cellules défectueuses. M5, p. 32 (réf. 34). Voir aussi M1, p. 40, M2, p. 53 et M4, p. 25. | à verser |
| OpenAI, *Ground-state condensation in the dilute hard-sphere gas* | 2026 | Estimations cinétiques et insertion normalisée qui préserve la marginale des anciennes particules. M1, p. 7–13 (réf. 36). Voir aussi M2, p. 5–7 pour les lois conditionnelles de trajectoires. | [[3 - Veille OpenAI Math/openai-math-267\|fiche de la famille 267]] |
| Giulia Basti, Morris Brooks, Serena Cenatiempo, Alessandro Olgiati et Benjamin Schlein, *The Lee–Huang–Yang energy for a dilute gas of hard spheres: an upper bound* | 2026 | Majoration de l’énergie des sphères dures à l’ordre requis pour la déplétion. M2, p. 5, 11 (réf. 1). | à verser |
| S. Fournais, L. Junge, T. Girardot, L. Morin, M. Olivieri et A. Triay, *The free energy of dilute Bose gases at low temperatures interacting via strong potentials* | 2026 | Termes d’excitation positifs qui contrôlent l’écart au vide quadratique local. M2, p. 5, 18–24 (réf. 13). Voir aussi M3, p. 8. | à verser |
| Giulia Basti, Serena Cenatiempo et Benjamin Schlein, *A new second-order upper bound for the ground state energy of dilute Bose gases* | 2021 | Majoration de l’énergie au second ordre pour le potentiel borné fixé. M3, p. 8 (réf. BCS21). | à verser |
| OpenAI, *Quantum Depletion and Momentum Distribution in the Dilute Hard-Sphere Bose Gas* | 2026 | Comparaison mésoscopique et borne des rencontres loin d’une extrémité commune. M3, p. 3, 37 (réf. Ope26b). | [[3 - Veille OpenAI Math/openai-math-267\|fiche de la famille 267]] |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-267/README.md`](../../../fiches/openai-math-267/README.md)
