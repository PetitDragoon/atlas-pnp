---
aliases:
  - "Famille 350 · Quelle taille peuvent atteindre les zéros d’une onde propre ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-350/README.md"
---

# Famille 350 · Quelle taille peuvent atteindre les zéros d’une onde propre ?

Statut — Appui local à la vérification de la quatrième coupe de CYC-0023  
Relevé — 2026-11-28  
Mots-clés — conjecture de Yau, ensemble nodal, métrique lisse, changements de signe, glace, quatrième coupe  
Concepts — borne, asymptotique, verification, coupure, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 49)

## Questions et réponses

**La fréquence d’une vibration suffit-elle à borner la taille de l’ensemble des points qui restent immobiles ?** Sur une surface lisse fermée fixée, la longueur de cet ensemble est au plus proportionnelle à la fréquence. En dimensions trois et quatre, une même géométrie peut porter des vibrations pour lesquelles le rapport devient arbitrairement grand. Dès la dimension cinq, le dépassement peut même être d’un ordre supérieur d’une puissance fixe.

**Quelle borne contrôle la longueur nodale d’une fonction propre sur une surface lisse fermée ?** Pour une surface connexe fixée et une valeur propre positive λ, la longueur du lieu des zéros est au plus C√λ, avec la même constante pour tous les modes.

**Comment certifier les huit traversées de la quatrième coupe de glace ?** On choisit huit chemins sans arête commune dont les extrémités ont des valeurs opposées du signe associé à la coupe. Chacun rencontre une arête distincte du bord.

## En mots simples

Sur une surface qui vibre, on cherche la longueur totale des lignes immobiles. Certaines petites régions concentrent davantage de zéros que d’autres. Il suffit de contrôler en moyenne la croissance de l’amplitude sur ces régions pour additionner leurs longueurs. Quand la dimension augmente, on peut au contraire multiplier les passages entre signes opposés au point de dépasser toute constante fois la fréquence.

## Résultat

Sur une surface qui vibre selon un mode propre, certains points restent immobiles. Quelle longueur forment-ils ensemble ? En dimension $d$, on mesure ces zéros par leur mesure de Hausdorff de dimension $d-1$. Si $u$ est le mode, $Z(u)=\{x:u(x)=0\}$ et $-\Delta_g u=\lambda u$, sa fréquence est $\sqrt{\lambda}$. Yau demande si, à géométrie fixée, la mesure des zéros est encadrée par deux constantes positives fois cette fréquence. Les trois prépublications étudient la borne supérieure. Leur paramètre d’échelle est la valeur propre $\lambda$. Elles ne donnent pas de taille d’entrée binaire pour la métrique ou la fonction.

## Ce que disent les trois manuscrits

**M1 · Toutes les surfaces lisses fermées.** Pour toute surface riemannienne lisse, compacte, connexe et sans bord $(M,g)$, il existe une constante finie $C(M,g)$ telle que toute fonction propre réelle non nulle de valeur propre $\lambda>0$ vérifie $\mathcal H^1_g(Z(u))\le C(M,g)\sqrt{\lambda}$. La même constante couvre tous les modes, même dans un espace propre multiple. Le manuscrit contrôle en moyenne la croissance de la norme de $u$ sur des carrés de côté comparable à l’inverse de la fréquence. En additionnant les estimations de longueur sur ces carrés, il obtient la borne annoncée. La borne inférieure, déjà connue, donne alors l’encadrement sur les surfaces. [M1, p. 1, théorème 1.1 et p. 2, passage de la moyenne à la longueur](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-nodal-length-on-smooth-surfaces-September-23-2026/paper.pdf)

**M2 · Contre-exemples en dimensions trois et quatre.** Tout voisinage de la métrique ronde de $S^3$ pour la topologie $C^\infty$ contient une métrique $g$ admettant une suite de fonctions propres réelles non nulles $u_j$ telle que $\lambda_j\to\infty$ et $\mathcal H_g^2(Z(u_j))/\sqrt{\lambda_j}\to\infty$. Sur $S^2\times\mathbb T^2$, il existe aussi une métrique lisse pour laquelle le quotient correspondant, avec $\mathcal H_g^3$, tend vers l’infini. Dans chaque construction, toutes les fonctions de la suite sont propres pour **une même métrique**. Le taux de divergence n’est pas précisé. Dans la construction sur $S^3$, la preuve compte les changements de signe le long de courts segments pour minorer l’aire nodale. [M2, p. 1, théorèmes 1.1 et 1.2, et p. 17, proposition 3.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-counterexamples-to-Yaus-nodal-upper-bound-in-dimensions-three-and-four-September-23-2026/paper.pdf)

**M3 · Un dépassement en puissance dès la dimension cinq.** Sur $S^4\times S^1$, il existe une métrique lisse $g$, un $\varepsilon_0>0$ et une suite de fonctions propres réelles non nulles de valeurs propres $\lambda_j\to\infty$ tels que $\mathcal H_g^4(Z(u_j))/\lambda_j^{1/2+\varepsilon_0}\to\infty$. La métrique et l’exposant sont fixés pour toute la suite. Pour cette métrique, même une borne de la forme $C_\varepsilon\lambda^{1/2+\varepsilon}$ échoue pour tout $0<\varepsilon\le\varepsilon_0$. Le produit avec une variété fermée de dimension supplémentaire donne un exemple en chaque dimension supérieure à cinq. Les contre-exemples de M2 et de M3 restent compatibles avec la borne inférieure. [M3, p. 1, théorème 1.1, et p. 33, corollaire 5.6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Power-law-violations-of-Yaus-nodal-upper-bound-September-23-2026/paper.pdf)

## Ce qui a débloqué

- **Familles** — spectral, construction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — M1 passe de la croissance des modes à la longueur totale sur une surface. Dans M2 et M3, les changements de signe le long de segments ou entre les bases de cylindres donnent au contraire une minoration de la mesure des zéros.
- **Sphère d’accueil** — analyse
- **Outil** — Pour la majoration de surface, M1 additionne les estimations locales après contrôle de la croissance moyenne. — ancrage : « Le manuscrit contrôle en moyenne la croissance de la norme de $u$ sur des carrés de côté comparable à l’inverse de la fréquence. En additionnant les estimations de longueur sur ces carrés, il obtient la borne annoncée. »
- **Hypothèse qui rend l’outil applicable** — La surface est lisse, fermée et fixée pendant que le mode varie. — ancrage : « Sur une surface lisse fermée fixée, la longueur de cet ensemble est au plus proportionnelle à la fréquence. »
- **Forme d’obstacle levé** — Il faut borner la longueur totale malgré les différences de croissance d’un carré à l’autre. — ancrage : « Il suffit de contrôler en moyenne la croissance de l’amplitude sur ces régions pour additionner leurs longueurs. »
- **Ce que l’outil ne donne pas** — Les exemples de dimensions trois et quatre de M2 établissent une divergence sans en chiffrer la vitesse.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Un certificat de traversée pour la quatrième coupe

**Dans M3.** Les deux bases d’un cylindre portent des signes strictement opposés. Par continuité, chaque segment qui joint leurs points correspondants rencontre un zéro. La projection de l’ensemble des zéros couvre donc la base entière. Les cylindres se trouvent dans des boules disjointes, ce qui permet d’additionner les contributions en mesure. [M3, p. 4, définition 2.1, et p. 33, preuve de (5.29)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Power-law-violations-of-Yaus-nodal-upper-bound-September-23-2026/paper.pdf)

**Dans le laboratoire.** En période deux, les 16 sites du réseau de glace forment un cube à quatre coordonnées binaires $(x,y,k,h)$ après le changement $h=x\oplus y\oplus k\oplus s$. Les agents ont identifié la région $R=\{h=1\}$. Une orientation équilibrée y fait entrer autant de flèches qu’elle en fait sortir. [Démonstration de CYC-0023](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0023.md)

**Traduction et vérification.** Sur un graphe, un chemin dont les extrémités portent des signes opposés contient une arête de changement de signe. Des chemins sans arête commune certifient autant d’arêtes distinctes du bord. Prenons le signe $(-1)^h$ et les huit chemins à une arête obtenus en fixant les trois bits $(x,y,k)$ et en faisant varier $h$. La projection qui oublie $h$ retrouve les huit triplets. On a **au moins huit** arêtes distinctes. Pour obtenir l’égalité, il faut encore vérifier que les trois autres directions préservent $h$. Le recalcul sur les 32 liaisons donne précisément les numéros $0,4,8,12,16,20,24,28$, avec 16 extrémités distinctes. Le bilan de glace impose alors quatre flèches dans chaque sens. Cinq flèches prescrites dans un même sens sur ce bord donnent $2\binom{8}{5}=112$ prescriptions incompatibles. La preuve que ces prescriptions épuisent les erreurs minimales des anciens filtres exige aussi le classement des autres petites coupes, réalisé par les agents. [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Résultats et domaine du classement]]

**Verdict.** Le certificat par traversées disjointes de M3 permet de revérifier le dénombrement du bord une fois la quatrième coupe fournie. La découverte de cette coupe et la décision pour d’autres réseaux restent à la charge des méthodes du laboratoire. Ce transfert local conserve le statut de CYC-0023.

## Portée des contrôles

Lecture ciblée sur les PDF paginés de 26, 60 et 34 pages. Les énoncés de première page ont été confrontés aux images des trois originaux, puis les pages 4 et 33 de M3 ont été relues en image à 200 ppp pour le certificat et son sens d’inégalité. La contre-lecture a vérifié l’ordre des quantificateurs sur la métrique et l’exposant, puis la nécessité d’une borne supérieure pour conclure que le bord comporte *exactement* huit arêtes. Les recalculs sur le cube couvrent le bord et les 112 choix orientés. Un seul lecteur a effectué ces contrôles. Un audit indépendant des démonstrations reste à faire.

L’index Lean de la révision fournie liste M2 et M3 parmi les manuscrits ayant un résultat principal formalisé. Il nomme les déclarations `OAI.YauCounterexamples.sphere_three`, `OAI.YauCounterexamples.sphere_two_torus_two` et `OAI.Yau.Target.yau_nodal_set_upper_bound_counterexample`. Le titre de M1 n’y figure pas. La vérification s’est limitée au catalogue, sans examen des types Lean, consultation d’un journal de compilation tiers ni compilation locale. Révision publique `3344da59991ed94f9ba711217b29c1d760badfa6`.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-nodal-length-on-smooth-surfaces-September-23-2026/paper.pdf#page=26), [M2, p. 59–60](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-counterexamples-to-Yaus-nodal-upper-bound-in-dimensions-three-and-four-September-23-2026/paper.pdf#page=59), [M3, p. 34](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Power-law-violations-of-Yaus-nodal-upper-bound-September-23-2026/paper.pdf#page=34) et les passages où chaque travail intervient.

Le tableau retient 4 travaux décisifs. Le [relevé complet des 19 travaux](../../../laboratoire/02_LITERATURE/mesure-ensembles-nodaux-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| G. Roy-Fortin, [*Nodal sets and growth exponents of Laplace eigenfunctions on surfaces*](https://doi.org/10.2140/apde.2015.8.223) | 2015 | M1, réf. 11, p. 24. Le théorème plan borne la longueur des zéros par la croissance locale. | à verser |
| N. Aronszajn, [*A unique continuation theorem for solutions of elliptic partial differential equations or inequalities of second order*](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf) | 1957 | M2, réf. 1, p. 55. La continuation unique empêche une fonction propre non nulle de s’annuler sur un ouvert (aussi M3, réf. 1, p. 29). | à verser |
| N. Dencker, J. Sjöstrand et M. Zworski, [*Pseudospectra of semiclassical (pseudo-) differential operators*](https://arxiv.org/abs/math/0301242v1) | 2004 | M2, réf. 4, p. 14. La construction en phase complexe sert de modèle aux quasi-modes tronqués de M2 et M3 (M3, réf. 3, p. 13). | à verser |
| Nelia Charalambous et Zhiqin Lu, *Heat kernel estimates and the essential spectrum on weighted manifolds* | 2015 | M3, réf. 2, p. 32. Le produit tordu avec un cercle réalise le laplacien pondéré comme un laplacien riemannien. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-350/README.md`](../../../fiches/openai-math-350/README.md)
