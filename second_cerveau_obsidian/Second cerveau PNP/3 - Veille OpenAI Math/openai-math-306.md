---
aliases:
  - "Famille 306 · Peut-on retrouver la pente d’une chirurgie sur un nœud ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-306/README.md"
---

# Famille 306 · Peut-on retrouver la pente d’une chirurgie sur un nœud ?

Statut — Lecture ciblée, appui méthodologique à un contrôle d’annulation de CYC-0048  
Relevé — 2026-11-28  
Mots-clés — chirurgie de Dehn, nœud, orientation, involution, poids, appariement  
Concepts — comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 44)

## Questions et réponses

**Comment reconnaître la pente d’un recollement si l’on ne connaît que l’espace orienté obtenu sur un même nœud ?** Dans la sphère de dimension trois, deux pentes distinctes sur un nœud lisse non trivial donneraient des espaces orientés différents. Une identification préservant l’orientation entre deux pentes distinctes ne resterait possible que pour les pentes opposées de valeur absolue deux sur un nœud de genre deux. Dans ce cas, le manuscrit oppose un compte signé non nul à l’annulation du bord d’un espace de solutions.

**Deux pentes distinctes de chirurgie sur un même nœud peuvent-elles produire des espaces orientés homéomorphes ?** Pour un nœud lisse non trivial dans la sphère de dimension trois, le manuscrit annonce qu’un homéomorphisme préservant l’orientation force l’égalité des pentes.

**Pourquoi le type 111 du cycle 48 résiste-t-il à l’annulation par paires ?** Même en appariant les contributions de signes opposés à poids égal, le solde des deux côtés vaut −8. Ce résidu empêche une compensation complète dans cette classe.

## En mots simples

On retire un voisinage d’un nœud et on recolle une pièce le long du bord. On voudrait que l’espace orienté obtenu distingue la direction du recollement, même si on ne sait plus où se trouve la pièce. Dans le dernier cas à exclure, la preuve organise des solutions en une famille dont les extrémités doivent se compenser. Certaines extrémités vont par paires de même poids et de signes opposés. Les autres laissent un total non nul, ce qui exclut l’identification supposée.

## Ce qui a débloqué

- **Familles** — invariants, contradiction
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Comparer un nombre d’instantons signé non nul au bord orienté de la famille de solutions. — ancrage : « Sous l’hypothèse d’une identification orientée, il construit un nombre entier signé d’instantons $\Omega\ne0$ et un espace de solutions de dimension un. »
- **Hypothèse qui rend l’outil applicable** — L’identification hypothétique respecte l’orientation et concerne les deux pentes encore possibles sur un nœud de genre deux. — ancrage : « Une identification préservant l’orientation entre deux pentes distinctes ne resterait possible que pour les pentes opposées de valeur absolue deux sur un nœud de genre deux. »
- **Forme d’obstacle levé** — Il fallait exclure le dernier cas où les deux recollements pourraient donner le même espace orienté. — ancrage : « Dans ce cas, le manuscrit oppose un compte signé non nul à l’annulation du bord d’un espace de solutions. »
- **Ce que l’outil ne donne pas** — L’unicité annoncée ne chiffre pas la recherche de la pente à partir d’une description de l’espace.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que montre le manuscrit

On enlève un voisinage tubulaire d’un nœud puis on recolle un tore solide. La *pente* indique quelle courbe du bord devient le bord d’un disque dans le tore recollé. Deux choix de pente pourraient-ils donner le même espace orienté ? Pour tout nœud lisse non trivial $K$ de la sphère $S^3$ et toutes pentes $r,s\in\mathbb Q\cup\{\infty\}$, le manuscrit conclut que si les deux espaces remplis $S^3_r(K)$ et $S^3_s(K)$ sont homéomorphes par une application qui préserve l’orientation, alors $r=s$. L’application porte sur les espaces entiers et peut déplacer le tore recollé. Le théorème ne fixe ni nombre maximal de croisements ni taille d’un codage, et ne donne pas de coût de reconstruction de la pente. [M1, p. 3, théorème 1.1]. [OpenAI, manuscrit du 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf)

Les résultats antérieurs ramènent un éventuel contre-exemple à un nœud de genre deux et aux deux pentes $-2$ et $2$ [M1, p. 4, proposition 1.2]. L’apport de cet unique manuscrit est d’écarter ce dernier cas. Sous l’hypothèse d’une identification orientée, il construit un nombre entier signé d’instantons $\Omega\ne0$ et un espace de solutions de dimension un. Les extrémités de cet espace doivent avoir une somme orientée nulle. Pour toute solution principale régulière sur une face où se détache une pièce à bord lenticulaire, et pour chaque branche locale, basculer le bit de cette pièce conserve le poids de la branche et inverse la contribution orientée munie de son signe prescrit. Toutes ces extrémités s’annulent deux à deux. Après exclusion des autres dégénérescences, les extrémités issues des instantons imposent $0=\sigma_0 2^\eta\Omega$, où $\sigma_0$ vaut $+1$ ou $-1$ et $\eta$ est l’indice complexe de Dirac diminué de un. Cet indice est strictement positif. Même quand il vaut un, le facteur $2^0=1$ donne la contradiction. [M1, p. 65–66, théorème 5.11, p. 137, proposition 10.5, p. 139–140, théorème 10.6].

## Ce que compte le laboratoire

CYC-0048 fixe trois entrées d’un circuit booléen. Une correction sur ces entrées possède huit bits, un par ligne de leur table de vérité. Parmi les 256 corrections possibles, 128 ont un nombre pair de bits à un et 128 un nombre impair. À chaque correction $b$, le cycle attribue un degré $j_b$ entre zéro et huit, qui compte les basculements vers la couche de coût minimal $M+1$, après mise à zéro des positions écartées. Le solde brut d’une classe est la somme des degrés des corrections paires moins celle des corrections impaires. [Rapport CYC-0048](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048.md)

## Transfert et contre-épreuve

L’objet commun est une somme signée. Transposer le basculement de la proposition 10.5 exigerait d’apparier chaque correction paire à une correction impaire **de même degré après le filtre**. La seconde condition est décisive. À partir des histogrammes publiés par le laboratoire pour le type $h=111$ du panel à 49 entrées, on peut la tester sans reconstruire les circuits. [Relevé des degrés, ligne contenant 111](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt)

| Corrections | Degré 0 | Degré 1 | Degré 2 | Somme des degrés |
|---|---:|---:|---:|---:|
| Paires | 104 | 16 | 8 | 32 |
| Impaires | 96 | 24 | 8 | 40 |

Les degrés supérieurs ont un effectif nul. On peut former $96+16+8=120$ paires de même degré, annulant un poids de 32 de chaque côté. Il reste huit corrections paires de degré zéro en face de huit impaires de degré un. Le solde vaut donc $32-40=-8$. Même en choisissant librement les partenaires, le minimum de la somme des écarts absolus vaut huit. Le signe change bien sous un basculement de bit, mais la construction géométrique qui préserve le poids dans M1 ne fournit aucune symétrie des coûts minimaux des circuits.

**Verdict.** La proposition 10.5 éclaire le contrôle d’annulation terme à terme déjà utilisé en CYC-0048. Sur le type 111, ce contrôle retrouve le résidu exact de −8 et exclut une annulation complète par appariement interne. La somme sur les classes encore ouvertes et le problème P contre NP restent ouverts.

**Contrôles effectués.** Lecture ciblée du texte paginé, notamment des p. 3–6, 65–66 et 137–140 sur les 144 pages du PDF. Comparaison sur les images des p. 3 et 137–140 de l’orientation requise, des poids de branche et de l’exposant final. Recalcul des masses et de l’appariement à partir du relevé local. Le calcul part des degrés archivés. La lecture, effectuée par un seul lecteur, ne constitue pas un audit indépendant des constructions analytiques. L’index Lean fourni ne contient pas d’entrée au titre de M1. Aucune compilation Lean locale n’a été effectuée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf) et les passages où il emploie ces travaux.

La [liste complète des 43 travaux](../../../laboratoire/02_LITERATURE/chirurgies-cosmetiques-des-noeuds-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous interviennent dans les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Aliakbar Daemi, Tye Lidman et Mike Miller Eismeier, [*Filtered instanton homology and cosmetic surgery*](<https://arxiv.org/abs/2410.21248v2>) | 2025 | [M1, réf. 10, p. 3–4, 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf#page=3). Exclut les pentes opposées de numérateur un et fournit un modèle de famille de chirurgie en homologie des instantons. | à verser |
| Jonathan Hanselman, *Heegaard Floer homology and cosmetic surgeries in S³* | 2023 | [M1, réf. 31, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf#page=3). Restreint les pentes à deux familles et impose le genre deux dans le cas des pentes de valeur absolue deux. | à verser |
| Lucas Culler, Aliakbar Daemi et Yi Xie, *Surgery, polygons and SU(N)-Floer homology* | 2020 | [M1, réf. 9, p. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf#page=9). Fournit les familles polygonales de métriques associées aux chirurgies. | à verser |
| P. B. Kronheimer et T. S. Mrowka, *Embedded surfaces and the structure of Donaldson’s polynomial invariants* | 1995 | [M1, réf. 36, p. 41, 45–47, 52](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf#page=41). Fournit les classes de base et les formules d’éclatement utilisées pour obtenir un compte non nul. | à verser |
| Paul M. N. Feehan et Thomas G. Leness, *PU(2) monopoles. II: Top-level Seiberg–Witten moduli spaces and Witten’s conjecture in low degrees* | 2001 | [M1, réf. 20, p. 126](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf#page=126). Calcule la classe de la droite de poids deux au bord d’un voisinage de la strate réductible. | à verser |
| Karen K. Uhlenbeck, *Connections with Lp bounds on curvature* | 1982 | [M1, réf. 56, p. 108](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf#page=108). Met une connexion de petite courbure en jauge contrôlée. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-306/README.md`](../../../fiches/openai-math-306/README.md)
