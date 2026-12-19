---
aliases:
  - "Famille 354 · Quelle surface enferme un volume donné dans le tore cubique ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-354/README.md"
---

# Famille 354 · Quelle surface enferme un volume donné dans le tore cubique ?

Statut — Appui partiel à la borne sur les petites coupes de glace de CYC-0046, pour les rives formées de cellules entières.  
Relevé — 2026-11-28  
Mots-clés — isopérimétrie, tore plat cubique, boule, tube, tranche, glace Ih, bord de cellules  
Concepts — coupure, borne, modele, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 49)

## Questions et réponses

**Comment exclure qu’une troisième forme enferme le même volume avec la même aire au seuil où deux formes optimales se rejoignent ?** Dans le tore cubique, il suffit de classer tous les minimiseurs aux deux transitions. Au passage du tube à la tranche, l’emboîtement des sections force un excès de périmètre que l’étude de chaque section isolée ne détecte pas.

**Quelles formes minimisent successivement l’aire dans le tore cubique unité jusqu’au demi-volume ?** La boule domine jusqu’au volume 4π/81, le tube jusqu’à 1/π, puis la tranche. Aux volumes de transition les deux formes voisines atteignent la même aire.

**Quelle restriction permet de conclure qu’une petite rive a au plus trois cellules ?** La rive doit conserver les cellules A–B entières. Pour une période au moins quatre, le profil isopérimétrique exclut quatre cellules ou davantage du petit côté lorsque le bord compte au plus douze liaisons.

## En mots simples

Dans un cube dont les faces opposées sont recollées, plusieurs formes peuvent enfermer le même volume. Au volume où deux formes connues ont la même aire, une autre forme pourrait les égaler. Pour l’écarter, on regarde comment les coupes horizontales se placent les unes dans les autres. Une partie vide dans la coupe du bas impose un détour au bord de certaines coupes intermédiaires. Leurs détours additionnés rendent la forme concurrente trop coûteuse en aire.

## Le résultat du manuscrit

Imaginons un cube de côté un dont chaque face est recollée à la face opposée. Une région peut s’enrouler autour de cet espace. Quelle est la moindre aire de surface qui sépare un volume donné de son complément ? Pour tout volume réel $0<V<1$, écrivons $v=\min(V,1-V)$. Parmi **toutes** les régions de périmètre fini dans $\mathbb R^3/\mathbb Z^3$ de volume $V$, le minimum vaut

$$
I_{\rm unit}(V)=\min\{(36\pi)^{1/3}v^{2/3},\ 2\sqrt{\pi v},\ 2\}.
$$

Pour $V\leq 1/2$, les trois formes successives sont la boule jusqu’à $4\pi/81$, le tube circulaire plein autour d’une plus courte géodésique fermée de $4\pi/81$ à $1/\pi$, puis la tranche comprise entre deux plans de coordonnées parallèles jusqu’à $1/2$. Aux deux transitions, les deux formes voisines réalisent le minimum. Cette liste est exhaustive à isométrie et ensemble de mesure nulle près. Au-delà du demi-volume, on prend les compléments. La dimension et la métrique sont fixées, et le paramètre est un volume réel. [M1, p. 1, théorème 1.1 et équation (1.1)]. [Manuscrit unique de la famille, OpenAI, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Isoperimetric-Conjecture-for-the-Cubic-Flat-Three-Torus-September-24-2026/article.pdf)

La preuve ramène la classification à celle de **tous** les minimiseurs aux deux transitions. Il faut en particulier écarter une troisième forme qui réaliserait la même aire à un seul de ces volumes [M1, p. 5, proposition 2.4]. Au seuil tube–tranche, un cas résiste à l’estimation du périmètre de chaque section plane prise isolément. Après réflexion et choix des axes, les sections sont emboîtées. Le coin inoccupé de la section du bas limite donc la hauteur que peut atteindre une section intermédiaire à son extrémité. Cette contrainte oblige certains bords de section à s’allonger. En intégrant cet excès, les auteurs excluent la forme concurrente [M1, p. 15, figure 2 et lemme 6.3 ; p. 19, proposition 6.7 ; p. 20, §7]. Les contrôles arithmétiques finaux portent sur un intervalle de courbures [M1, annexe B, p. 22, proposition B.1 et p. 29, tableau 2].

## Ce qui a débloqué

- **Familles** — réduction, variations
- **Sphère de départ** — géométrie et topologie
- **Transformation** — La classification à tous les volumes se ramène aux deux volumes de transition. Au second, les sections doivent être comparées entre elles.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Au seuil tube–tranche, l’intégration de l’excès de périmètre élimine le concurrent. — ancrage : « En intégrant cet excès, les auteurs excluent la forme concurrente [M1, p. 15, figure 2 et lemme 6.3 ; p. 19, proposition 6.7 ; p. 20, §7]. »
- **Hypothèse qui rend l’outil applicable** — Les sections planes peuvent être rendues emboîtées après réflexion et choix des axes. — ancrage : « Après réflexion et choix des axes, les sections sont emboîtées. »
- **Forme d’obstacle levé** — Il faut écarter une forme concurrente qui n’apparaîtrait qu’au volume exact d’une transition. — ancrage : « Il faut en particulier écarter une troisième forme qui réaliserait la même aire à un seul de ces volumes [M1, p. 5, proposition 2.4]. »
- **Ce que l’outil ne donne pas** — La comparaison par cubes utilisée sur le réseau exige des cellules entières.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## L’étape du laboratoire

Sur le réseau de glace de période quatre, une impossibilité due à sept lectures au plus impose une coupe de bord $b\leq12$. En effet, les sorties prescrites d’une rive doivent être strictement plus nombreuses que $b/2$ pour attester le défaut de couplage, et $b$ est pair. Les agents établissent ensuite que toute coupe d’un tel bord a une rive d’au plus six sites. Leur preuve couvre les 128 sites, y compris les rives qui séparent les deux sites A et B d’une même cellule. [CYC-0046, démonstration, §§1–3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0046.md)

## Transfert par les faces des cellules

**Inférence.** Supposons que chaque cellule A–B soit entièrement sur une rive. Dans le générateur de la glace, une liaison reste dans chaque cellule, et les autres relient les cellules voisines suivant les trois axes. L’alternance de sens horizontal d’une couche à l’autre laisse exactement une liaison pour chaque face entre deux cellules voisines, à toute période paire $n\geq4$. Représentons chaque cellule par un cube de côté $1/n$ dans le tore unitaire. Si la petite rive contient $k$ cellules, son volume est $k/n^3$ et le périmètre de leur union vaut **exactement** $b/n^2$. Chaque face exposée contribue $1/n^2$, et une face intérieure ne contribue rien. [Générateur et ordre des quatre liaisons](../../../experiences/reseau_glace.py)

Le théorème 1.1 donne alors

$$
b\ \geq\ n^2I_{\rm unit}(k/n^3)
=\min\{(36\pi)^{1/3}k^{2/3},\ 2\sqrt{\pi n k},\ 2n^2\}
\qquad (1\le k\le n^3/2).
$$

Si $k\geq4$ et $n\geq4$, les trois termes valent au moins $(576\pi)^{1/3}$, $8\sqrt{\pi}$ et $32$. Tous dépassent $12$, le premier parce que $\pi>3$. Ainsi **un bord d’au plus douze liaisons impose une rive d’au plus trois cellules, soit six sites**, à toute période paire dès quatre, sous l’hypothèse de cellules entières. C’est une preuve de l’étape géométrique de CYC-0046 sur cette sous-classe. La conclusion sur le minimum de lectures pour toutes les rives dépend encore de la preuve discrète. Le témoin transportable à huit lectures contient par exemple le site 3 sans son partenaire 2. La représentation par cubes entiers y perd la liaison intérieure à leur cellule. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Témoin et ses quatorze liaisons de bord]]

## Contrôles et portée du verdict

J’ai comparé avec le générateur les paires de cellules adjacentes, avec multiplicité, aux faces de la grille périodique. Elles coïncident pour $n=4$ (192 faces entre cellules) et $n=6$ (648). Une tranche de demi-volume réalise respectivement 32 et 72 traversées, soit $2n^2$. Pour $n=4$, j’ai aussi dénombré les $\binom{64}{4}=635\,376$ choix de quatre cellules. Leur bord minimal vaut 16, compatible avec la borne continue d’environ 12,186. Ce dernier calcul vérifie la direction de l’inégalité et montre la marge laissée par la comparaison continue.

J’ai confronté l’énoncé et les seuils à l’image de la page 1, le mécanisme d’emboîtement à la figure et au lemme de la page 15, et les étapes citées au texte paginé du PDF. Au premier seuil les deux aires valent $4\pi/9$, et au second le tube et la tranche ont tous deux une aire de 2. La formule utilisée pour la glace est celle du tore **unitaire** ; la preuve intermédiaire du manuscrit emploie une aire normalisée deux fois plus petite [M1, p. 2, §2]. Cette contre-lecture par le même lecteur et les calculs discrets ci-dessus laissent sans audit indépendant la preuve géométrique et sans reproduction locale les certificats numériques de l’annexe B.

**Verdict.** Le profil isopérimétrique fournit une borne exploitable sur les petites coupes de CYC-0046 qui préservent les cellules A–B. L’extension aux rives arbitraires, indispensable pour conclure sur toutes les prescriptions de flèches, reste hors de ce transfert.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 29–30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Isoperimetric-Conjecture-for-the-Cubic-Flat-Three-Torus-September-24-2026/article.pdf#page=29) et les passages où chaque travail intervient.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| S. Blatt, [*On the analyticity of solutions to non-linear elliptic partial differential equations*](https://arxiv.org/abs/2009.08762v2) | 2024 | M1, réf. 3, p. 7. La régularité analytique et l’identité analytique excluent qu’une fonction de Jacobi s’annule sur un ouvert sans être nulle partout. | à verser |
| L. Hauswirth, J. Pérez, P. Romon et A. Ros, [*The periodic isoperimetric problem*](https://doi.org/10.1090/S0002-9947-03-03362-2) | 2004 | M1, réf. 5, p. 3,5. Les résultats de régularité, de genre et de courbure des bords minimisants restreignent les configurations à examiner. | à verser |
| E. Milman, [*Isoperimetric inequalities on slabs with applications to cubes and Gaussian slabs*](https://doi.org/10.1002/cpa.70020) | 2026 | M1, réf. 6, p. 5. La comparaison du profil et la classification dans les branches lisses ramènent la preuve aux volumes de transition. | à verser |
| M. Ritoré, [*Superficies con curvatura media constante*](https://www.ugr.es/~ritore/preprints/tesis.pdf) | 1994 | M1, réf. 8, p. 2–3. Le théorème de symétrie par réflexion est le précédent de la construction que M1 redémontre au §3. | à verser |
| M. Ritoré et A. Ros, [*Stable constant mean curvature tori and the isoperimetric problem in three space forms*](https://doi.org/10.1007/BF02566501) | 1992 | M1, réf. 9, p. 3. La stabilité des tores à courbure moyenne constante entre dans la classification de genre un utilisée via la référence 5. | à verser |
| M. Ritoré et A. Ros, [*The spaces of index one minimal surfaces and stable constant mean curvature surfaces embedded in flat three manifolds*](https://doi.org/10.1090/S0002-9947-96-01496-1) | 1996 | M1, réf. 10, p. 3. Le résultat sur les surfaces stables des variétés plates complète le cas de genre un de cette classification. | à verser |
| A. Ros, [*The isoperimetric problem*](https://www.claymath.org/wp-content/uploads/2022/03/cmip02.pdf) | 2005 | M1, réf. 11, p. 7. La description en graphe d’une partie du bord justifie l’emboîtement des sections. | à verser |

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Huit lectures de glace incompatibles à toutes les périodes paires dès quatre]] (borne les petites coupes qui gardent les cellules entières dans)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-354/README.md`](../../../fiches/openai-math-354/README.md)
