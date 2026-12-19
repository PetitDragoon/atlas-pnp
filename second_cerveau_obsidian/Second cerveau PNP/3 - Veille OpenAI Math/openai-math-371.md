---
aliases:
  - "Famille 371 · Une singularité stable pour l’équation de Schrödinger sur un tore"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-371/README.md"
---

# Famille 371 · Une singularité stable pour l’équation de Schrödinger sur un tore

Statut — Appui local au contrôle d’une probabilité de collision de CYC-0017  
Relevé — 2026-11-28  
Mots-clés — Schrödinger défocalisante, explosion en temps fini, support gaussien, calcul d’erreur, empreintes cubiques  
Concepts — verification, borne, comptage, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 51)

## Questions et réponses

**Une onde peut-elle devenir infiniment haute en un temps fini même si l’on change un peu sa forme initiale ?** Sur le tore de dimension douze, le manuscrit construit un profil d’explosion et contrôle les perturbations en ajustant les paramètres de symétrie sur un graphe stable. Il obtient ainsi un ouvert de données initiales avec explosion pour un exposant impair fixé assez grand. [M1, § 5 et § 6, théorème 1.1.]

**L’explosion en temps fini reste-t-elle possible après une petite perturbation de la donnée de Schrödinger ?** Pour un exposant impair assez grand fixé sur le tore de dimension douze, le manuscrit obtient un ouvert non vide de données de Sobolev qui présentent cette explosion.

**Comment des encadrements de fréquences certifient-ils le test de collision du cycle 17 ?** Pour chaque fréquence, on majore l’écart à l’uniforme par l’écart du centre estimé plus son erreur certifiée. Si K fois la somme de leurs carrés vaut au plus 1/16, le test est satisfait.

## En mots simples

Une petite modification de la forme initiale d’une onde pourrait faire disparaître un pic prévu par un calcul exact. Il faut donc savoir ce que deviennent les écarts autour du profil qui forme ce pic. La preuve autorise notamment le lieu et l’instant du pic à changer. En dimension douze, toute une boule de données initiales forme encore un pic dont la hauteur croît sans borne en temps fini.

## Ce qui a débloqué

- **Familles** — construction, spectral
- **Sphère de départ** — équations et dynamique
- **Transformation** — Étudier les perturbations d’un profil d’explosion et tenir compte des symétries qui en déplacent les paramètres.
- **Sphère d’accueil** — analyse
- **Outil** — Ajuster les paramètres de symétrie pour placer la perturbation sur le graphe stable. — ancrage : « Sur le tore de dimension douze, le manuscrit construit un profil d’explosion et contrôle les perturbations en ajustant les paramètres de symétrie sur un graphe stable. »
- **Hypothèse qui rend l’outil applicable** — Le cadre est le tore de dimension douze avec un exposant impair fixé assez grand. — ancrage : « Pour un exposant impair assez grand fixé sur le tore de dimension douze, le manuscrit obtient un ouvert non vide de données de Sobolev qui présentent cette explosion. »
- **Forme d’obstacle levé** — Garantir la persistance de l’explosion après une petite modification de la donnée initiale. — ancrage : « La stabilité signifie ici qu’une petite modification de la donnée initiale peut encore conduire à l’explosion. »
- **Ce que l’outil ne donne pas** — L’ajout de coordonnées donne des exemples en dimension supérieure. La preuve d’ouverture y reste à établir.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Une onde dont l’amplitude diverge

**Fait du manuscrit.** Une onde initialement régulière peut-elle développer un pic infini en temps fini, même si son énergie reste positive et conservée ? Pour une équation défocalisante en douze dimensions, M1 construit tout un voisinage de données qui produisent ce phénomène. La stabilité signifie ici qu’une petite modification de la donnée initiale peut encore conduire à l’explosion. Le temps et le lieu du pic peuvent varier.

Plus précisément, pour l’équation $i\partial_t u+\Delta u=|u|^{p-1}u$ sur le tore $(\mathbb R/2\pi\mathbb Z)^{12}$, il existe un entier impair $p\ge3$, choisi suffisamment grand, puis un entier fini $k>8$ et un ouvert non vide $\mathcal U$ de l’espace de Sobolev complexe $H^k$. Pour **chaque** donnée $u_0\in\mathcal U$, l’unique solution locale reste continue dans $H^k$ jusqu’à un temps fini $T>0$ exclu. Il existe un point $x_*$ et une constante $c_0>0$ tels que $(T-t)^{1/(p-1)}|u(t,x_*)|\to c_0$ quand $t$ croît vers $T$. L’amplitude y diverge, ce qui interdit un prolongement continu dans $H^k$. La donnée est une fonction sur le tore, sans paramètre de taille d’entrée en bits. M1 est l’unique manuscrit de la famille. [M1, p. 1, théorème 1.1 et équation (1.1)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Stable-Self-Similar-Blowup-for-a-Supercritical-Defocusing-Schrodinger-Equation-on-the-Torus-September-24-2026/paper.pdf)

Pour les mêmes $p,k$ et **tout** $\alpha>k+6$, tirer indépendamment chaque coefficient de Fourier d’indice $n\in\mathbb Z^{12}$ suivant une gaussienne complexe standard multipliée par $(1+|n|^2)^{-\alpha/2}$ donne presque sûrement une donnée de $H^k$. La probabilité d’explosion est strictement positive et peut dépendre de $\alpha$. La preuve approche une donnée de l’ouvert par un nombre fini de modes. Ces modes ont une densité partout positive. Indépendamment, la queue de la série a une probabilité positive d’être assez petite pour rester dans l’ouvert. En dimension supérieure, la construction par ajout de coordonnées muettes donne des exemples lisses déterministes, avec une garantie d’ouverture et de probabilité établie ici seulement en dimension douze. [M1, p. 2, corollaire 1.2, et p. 48–49, §6.4 et exemple en dimension supérieure]

## Un contrôle réutilisable pour les empreintes du cycle 17

**Fait du manuscrit.** Pour certifier des comparaisons intervenant dans le comptage de racines, l’annexe A conserve pour chaque coefficient une valeur centrale et un majorant de son erreur. Pour deux facteurs réels connus à $e$ et $f$ près autour de $x$ et $y$, le produit s’écarte de $xy$ d’au plus $e|y|+|x|f+ef$. Cette spécialisation aux constantes de la règle (A.1) reste valable lorsque les deux facteurs sont le même nombre incertain. [M1, p. 49, annexe A.1, règle (A.1)]

**Fait du laboratoire.** Le cycle 17 tire deux fonctions indépendantes, uniformes parmi les fonctions booléennes distinctes calculables avec le budget de portes fixé. Si l’empreinte observée prend $K$ valeurs possibles et si $p_w$ est la probabilité du mot $w$, le cycle cherche à certifier $X=K\sum_w p_w^2-1\le 1/16$. À 52 entrées et 104 portes, il établit que chacun des mots complets de 50 bits a plus de $2^{293}$ réalisations. La positivité de toutes ces fréquences laisse ouverte la taille de leurs écarts à l’uniforme sur les coordonnées observées. [Bilan de CYC-0017](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Inférence de transfert.** L’objet commun à l’annexe et au test est le carré d’une quantité connue avec erreur. Comme $\sum_w p_w=1$, on a exactement $X=K\sum_w(p_w-1/K)^2$. Si des comptages donnent des centres $q_w$ et des erreurs certifiées $|p_w-q_w|\le e_w$, la règle de produit de l’annexe donne

$$
X\le K\sum_w\bigl(|q_w-1/K|+e_w\bigr)^2.
$$

Le calcul peut donc s’arrêter dès que ce majorant atteint ou descend sous $1/16$. Un dépassement laisse la décision ouverte.

**Essai sur le témoin publié.** À quatre entrées et quatre portes, les deux empreintes observées comptent 8 360 et 5 264 fonctions sur 13 624. Prenons les centres rationnels $3/5$ et $2/5$. L’erreur réelle dans chaque case vaut $116/8515<1/64$. Même en ne retenant que le plafond $1/64$, la règle donne $X\le4(1/10+1/64)^2=1369/25600<1/16$. Le recalcul exact donne $X=149769/2900209$. Les centres ont été choisis pour illustrer la tolérance sur ce témoin déjà tranché, hors du calendrier asymptotique. Pour les longueurs demandées par C-169, il reste à produire des encadrements de fréquences assez serrés. [Effectifs vérifiés par le laboratoire](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md) · [Énoncé du calendrier](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md)

**Verdict.** L’arithmétique de M1 fournit un certificat suffisant pour le test de collision lorsque les fréquences sont encadrées. Le théorème d’explosion et la positivité gaussienne ne chiffrent aucune de ces fréquences. Le résultat de CYC-0017 sur P contre NP reste inchangé.

**Contrôles et portée.** Lecture ciblée du texte paginé, en particulier des p. 1–4 et 47–50, et comparaison aux images des p. 1, 2, 48 et 49 du PDF de 56 pages. La contre-lecture a porté sur l’ordre de choix de $p,k$, la stricte inégalité sur $\alpha$, la portée de l’extension en dimension supérieure et le terme $ef$ de la règle de produit. Les fractions de l’essai ont été recalculées à partir des effectifs publiés. La classification spectrale et le vérificateur Python de l’annexe n’ont pas été reproduits. Le catalogue Lean fourni ne répertorie pas ce manuscrit. Aucune compilation locale ni relecture indépendante de cette fiche.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages des §§ 2.1, 5 et 6. La première référence identifie une fonction spéciale. Les deux autres sont les antécédents méthodologiques que M1 cite lors de la construction du graphe et du choix des paramètres. Il démontre la stabilité de son propre profil. [Manuscrit et références](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Stable-Self-Similar-Blowup-for-a-Supercritical-Defocusing-Schrodinger-Equation-on-the-Torus-September-24-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| National Institute of Standards and Technology, *NIST Digital Library of Mathematical Functions* | 2026 | M1 [18] · Les formules 13.4.4 et 13.3.22 identifient la solution lente au § 2.1. Le manuscrit établit les bornes sur les rayons imaginaires. L’année est celle de la consultation. | à verser |
| Kevin Buck, Alvaro Carballeira, Javier Gómez-Serrano et Jia Shi, *Blow-up for energy supercritical defocusing nonlinear Schrödinger equations in dimensions three, four and five* | 2026 | M1 [4] · Antécédent méthodologique des § 5 et 6 pour la décroissance du semi-groupe et le graphe stable. Le manuscrit démontre ces deux propriétés pour son propre profil. | à verser |
| Zexing Li, *On stability of self-similar blowup for mass supercritical NLS* | 2024 | M1 [13] · Le § 6.3 est cité comme antécédent du choix topologique des paramètres de symétrie. Le raccord au graphe du tore est démontré dans le manuscrit. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-371/README.md`](../../../fiches/openai-math-371/README.md)
