---
aliases:
  - "Famille 368 · Lisser une déformation en trois dimensions en gardant exactement son image"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-368/README.md"
---

# Famille 368 · Lisser une déformation en trois dimensions en gardant exactement son image

Statut — Lecture ciblée de deux prépublications. Aucun appui établi pour la décision conditionnelle de CYC-0040.

Relevé — 2026-11-28

Mots-clés — Ball–Evans, élasticité, approximation de Sobolev, difféomorphismes, prolongement au bord

Concepts — transfert, decision, modele
Repasse — 2026-12-03, GPT (repasse complète, lot 50)

## Questions et réponses

**Comment lisser une déformation d’un solide en évitant les recouvrements et en remplissant exactement le même domaine à chaque étape ?** Les deux manuscrits approchent la déformation et ses dérivées premières par des applications lisses bijectives. En dimension trois, ils couvrent ensemble tous les exposants finis à partir de un et préservent l’image dès chaque approximation.

**Peut-on lisser un homéomorphisme de Sobolev entre deux domaines de ℝ³ en préservant exactement son image ?** Pour des domaines ouverts bornés connexes et tout exposant fini p ≥ 1, les deux manuscrits donnent des difféomorphismes sur le même domaine cible qui convergent en W¹,ᵖ.

**Pourquoi le lemme de recollement géométrique ne décide-t-il pas le témoin du cycle 40 ?** Son hypothèse fournit déjà l’accord sur le bord. Dans le circuit, l’existence d’une même affectation des états partagés compatible avec les deux blocs est précisément ce qu’il reste à décider.

## En mots simples

Quand on remplace la position de chaque point par une moyenne, deux points distincts risquent de se retrouver au même endroit. Il faut aussi que le solide remplisse exactement le même domaine après chaque lissage. Dans la construction pour les petits exposants, deux morceaux voisins reçoivent le même tracé sur leur face commune. On prolonge ce tracé à l’intérieur en contrôlant la déformation, puis on lisse en gardant la bijection.

## Ce qui a débloqué

- **Familles** — approximation, local-global
- **Sphère de départ** — analyse
- **Transformation** — Pour les petits exposants, prescrire une même face aux cellules voisines permet de construire un intermédiaire bijectif avant le lissage. Au-dessus de deux, M2 commande les coordonnées des faces par des surfaces du domaine de départ, avec une compression supplémentaire pour les exposants strictement entre deux et trois.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Dans le recollement de M1, faire un choix unique par face commune avant de prolonger à énergie contrôlée. — ancrage : « La construction fait un seul choix pour chaque face commune, puis prolonge à l’intérieur avec une borne sur l’énergie. »
- **Hypothèse qui rend l’outil applicable** — Les paramétrisations prescrites sur les faces s’accordent sur les arêtes qu’elles partagent. — ancrage : « Sur les faces prescrites, les changements de paramètres préservent les arêtes et coïncident sur les arêtes partagées. »
- **Forme d’obstacle levé** — Garantir la bijectivité à chaque approximation, avant de prendre une limite. — ancrage : « Un argument de degré établit la bijectivité avant le passage à la limite. »
- **Ce que l’outil ne donne pas** — La convergence des dérivées est établie dans le sens direct.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les manuscrits

Peut-on lisser une déformation d’un solide tout en empêchant deux points distincts de se retrouver au même endroit ? Un simple lissage par moyenne peut perdre cette propriété. Les deux manuscrits traitent une exigence supplémentaire. À chaque étape, la déformation lisse doit remplir exactement le même domaine que la déformation initiale.

**M1 traite les exposants de 1 à 2 inclus.** Soient deux ouverts non vides, bornés et connexes $\Omega,\Lambda$ de $\mathbb R^3$. Pour tout $1\le p\le2$ et tout homéomorphisme $f:\Omega\to\Lambda$ appartenant à $W^{1,p}$, il existe une suite de difféomorphismes $C^\infty$ de $\Omega$ sur $\Lambda$, chacun dans $W^{1,p}$, telle que

$$
\int_\Omega \bigl(|f_j-f|^p+|Df_j-Df|^p\bigr)\,dx\longrightarrow 0.
$$

Les deux termes mesurent l’erreur sur les positions et sur les dérivées premières faibles. L’image est exacte dès chaque $j$. M1 construit d’abord un homéomorphisme localement bi-lipschitzien, c’est-à-dire qui contrôle localement les distances dans les deux sens. Il le lisse ensuite. Un argument de degré établit la bijectivité avant le passage à la limite. [M1, p. 1, théorème 1.1 et formule (1.1) ; p. 59, fin de la preuve] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/main.pdf)

**M2 traite tout $2<p<\infty$.** Sous les mêmes hypothèses sur $\Omega,\Lambda,f$, M2 établit la même conclusion et la même convergence. Sa construction commande deux coordonnées sur des faces polygonales au moyen de surfaces dans le domaine de départ. Elle réalise les correspondances de ces surfaces sous les hypothèses géométriques et énergétiques du théorème 4.11, que les sections suivantes vérifient. Une compression supplémentaire des intérieurs exceptionnels intervient pour $2<p<3$. La preuve finale distingue explicitement le cas $p\ge3$. [M2, p. 1, théorème 1.1 ; p. 3, stratégie ; p. 65, théorème 4.11 ; p. 114–115, conclusion] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/main.pdf)

Ensemble, les théorèmes couvrent les exposants finis $1\le p<\infty$ en dimension trois. Ils acceptent des bords irréguliers et un jacobien de $f$ qui peut s’annuler. La régularité des inverses de chaque approximation est une conclusion de lissage sur les ouverts. La convergence de leurs dérivées inverses est une question distincte. L’entrée des deux théorèmes est une application entre domaines continus. Les énoncés ne fixent ni codage fini de cette entrée ni nombre d’opérations pour atteindre une précision donnée. [M1, p. 1–2 ; M2, p. 1]

## Peut-on recoller deux blocs de clauses par leur bord ?

**Fait de M1.** Le lemme 4.6 conserve à la fois l’image d’une cellule et les valeurs prescrites sur son bord. Le plongement de départ est bi-lipschitzien et donné par un nombre fini de formules $C^1$ prolongeables au voisinage des morceaux fermés. Sur les faces prescrites, les changements de paramètres préservent les arêtes et coïncident sur les arêtes partagées. À $p=2$, leurs dérivées sur ces arêtes doivent en outre admettre des limites essentielles presque partout. La construction fait un seul choix pour chaque face commune, puis prolonge à l’intérieur avec une borne sur l’énergie. [M1, p. 55–56, lemme 4.6]

**Fait du laboratoire.** Le cycle 40 doit décider si une affectation des ports se prolonge quand deux blocs de clauses partagent des états internes. Il conserve les états partagés dans la relation de bord et quantifie seulement les variables intérieures. Le mot public $0101$, écrit dans l’ordre $(u,x_1,x_2,x_3)$, montre pourquoi ce détail compte. Ici $t=u=0$ et $y_2=y_1\mathbin{\oplus}1$. Avec la seule liaison $t=y_1$, le couple $(y_1,y_2)=(0,1)$ convient. Avec la seule liaison $t=y_2$, il faut $(1,0)$. Les deux liaisons ensemble exigent $(0,0)$, incompatible avec la transition. [Rapport CYC-0040, garantie de remplacement et témoin 0101](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**Inférence de transfert.** L’opération commune est le recollement de solutions locales qui coïncident sur leur intersection. Dans M1, l’accord des données prescrites fait partie des hypothèses du prolongement. Dans CYC-0040, déterminer s’il existe une même affectation acceptable des deux côtés est précisément la décision à prendre. Pour appliquer le lemme, il faudrait construire à partir des clauses des données de bord dont les prolongements correspondent exactement aux états admis, y compris l’absence de prolongement pour $0101$. Aucun des deux manuscrits ne fournit cette traduction. **Verdict : le lemme éclaire la nécessité d’un bord commun, sans apporter de certificat ni de procédure supplémentaire au cycle.**

## Contrôles et portée

Les numéros cités sont ceux des pages PDF. Lecture ciblée des énoncés, des stratégies, du lemme de recollement et des conclusions des deux preuves. Les deux formules (1.1) ont été comparées sur les images des pages 1 et les conditions du lemme 4.6 sur l’image de M1, p. 55. La contre-lecture a contrôlé le partage au seuil $p=2$, l’exclusion de $p=\infty$, le sens direct de la convergence et l’image à chaque indice. Une énumération des quatre couples de bits a reproduit les deux témoins et leur incompatibilité. L’index officiel de la révision indiquée dans les liens ne comporte aucune entrée repérée pour ces manuscrits. Aucune compilation Lean locale. Ces contrôles par un seul lecteur portent sur les affirmations citées et le témoin, sans audit indépendant des deux preuves complètes.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, bibliographie p. 59](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/main.pdf#page=59) · [M2, bibliographie p. 127](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/main.pdf#page=127).

La [liste complète des 41 travaux](../../../laboratoire/02_LITERATURE/approximation-diffeomorphe-en-dimension-trois-travaux-anterieurs.md) précise leur emploi. Les étapes décisives figurent ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Marianna Csörnyei, Stanislav Hencl et Jan Malý, *Homeomorphisms in the Sobolev space W¹,ⁿ⁻¹* | 2010 | [M1, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/main.pdf#page=60) · M1, p. 31 et 42. La propriété de mesure nulle sur presque tout plan et la variation bornée locale de l’inverse donnent les estimations critiques. | à verser |
| Robert D. Edwards et Robion C. Kirby, *Deformations of spaces of imbeddings* | 1971 | [M1, réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/main.pdf#page=60) · M1, p. 7, et M2, p. 116. Le théorème de déformation des plongements prolonge une modification avec support prescrit. | à verser |
| A. J. S. Hamilton, *The triangulation of 3-manifolds* | 1976 | [M1, réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/main.pdf#page=60) · M1, p. 6, et M2, p. 66, 77 et 116. L’approximation relative par morceaux conserve les données fixées sur un voisinage. | à verser |
| Allen Hatcher, *Algebraic Topology* | 2002 | [M1, réf. 21](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/main.pdf#page=60) · M1, p. 7, et M2, p. 116. L’invariance du domaine et le degré relatif au bord garantissent l’égalité exacte des images. | à verser |
| Hassler Whitney, *Analytic extensions of differentiable functions defined in closed sets* | 1934 | [M1, réf. 41](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/main.pdf#page=62) · M1, p. 50. Le prolongement des jets compatibles donne les modèles différentiables près des morceaux fermés. | à verser |
| Giovanni Alberti et Andrea Marchese, *On the differentiability of Lipschitz functions with respect to measures in the Euclidean space* | 2016 | [M2, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/main.pdf#page=127) · M2, p. 9–11. Le champ des directions de décomposabilité et la sélection d’un ensemble négligeable isolent les directions transverses de la mesure transportée. | à verser |
| Guido De Philippis et Filip Rindler, *On the structure of A-free measures and applications* | 2016 | [M2, réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/main.pdf#page=128) · M2, p. 10. La réciproque du théorème de différentiabilité interdit trois directions indépendantes sur la partie singulière de la mesure. | à verser |
| Morris W. Hirsch, *Immersions of manifolds* | 1959 | [M2, réf. 27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/main.pdf#page=129) · M2, p. 20. Le théorème d’immersion relatif réalise un disque immergé dans la boule cible en conservant le collier du bord. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-368/README.md`](../../../fiches/openai-math-368/README.md)
