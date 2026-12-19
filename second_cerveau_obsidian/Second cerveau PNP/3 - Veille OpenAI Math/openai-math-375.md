---
aliases:
  - "Famille 375 · La transition entre deux phases est plane en dimension huit"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-375/README.md"
---

# Famille 375 · La transition entre deux phases est plane en dimension huit

Statut — Prépublication étudiée. Appui méthodologique à la vérification d’une coupure de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — conjecture de De Giorgi, équation d’Allen–Cahn, monotonie stricte, stabilité, conservation du flux  
Concepts — borne, coupure, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 51)

## Questions et réponses

**Une transition entre deux phases peut-elle rester courbe en dimension huit si elle croît partout dans la même direction ?** Pour l’équation étudiée et des valeurs strictement comprises entre les deux phases, la dérivée strictement positive dans une direction impose un profil plan. Tous les niveaux sont alors des hyperplans parallèles.

**Quelle forme prend une solution entière de l’équation d’Allen–Cahn en dimension huit qui croît strictement dans la huitième direction ?** Si les valeurs de la solution sont dans (−1,1), elle est la tangente hyperbolique d’une fonction affine divisée par √2. Ses ensembles de niveau sont des hyperplans parallèles.

**Pourquoi huit flèches sortantes suffisent-elles à exclure la région de glace du cycle 26 ?** La règle locale impose un flux net nul. Le bord de quatorze liaisons ne peut contenir que sept sorties, même si les six liaisons encore libres sont toutes orientées vers l’intérieur.

## En mots simples

Une quantité passe d’une phase à l’autre et augmente partout quand on avance dans une direction fixée. Cette règle semble permettre à la surface de transition d’onduler. La preuve examine les profils vus très loin dans les deux sens, puis la forme de la transition quand on la regarde de plus en plus loin. En dimension huit, il ne reste qu’une seule transition plane, ce qui fixe aussi la forme du profil à son échelle initiale.

## Ce qui a débloqué

- **Familles** — variations, compacité et limite
- **Sphère de départ** — équations et dynamique
- **Transformation** — Passer des profils limites en dimension sept à une frontière qui minimise le périmètre à grande échelle.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Identifier à grande échelle un cône minimisant dirigé et utiliser sa planéité. — ancrage : « À grande échelle, la frontière minimisante obtenue est un cône dirigé, nécessairement plan en dimension huit. »
- **Hypothèse qui rend l’outil applicable** — La dérivée dans une direction doit être strictement positive partout. Une dérivée seulement positive ou nulle admettrait une solution constante de valeur nulle. — ancrage : « En contre-lecture, remplacer $>0$ par $\geq0$ admettrait $u=0$, qui résout l’équation et ne possède pas le profil annoncé. »
- **Forme d’obstacle levé** — Déduire le profil exact de la limite plane en vérifiant qu’elle compte une seule transition. — ancrage : « Le contrôle de sa multiplicité donne la densité d’une seule transition, qui permet de revenir au profil exact. »
- **Ce que l’outil ne donne pas** — Le bilan de flux transporté au réseau vérifie une région que l’on doit déjà connaître.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Une fonction $u$ décrit une transition entre deux phases, dont les valeurs idéales sont $-1$ et $1$. Si sa valeur augmente partout dans une même direction, la surface où $u=0$ peut-elle onduler ? En dimension huit, le manuscrit conclut que cette surface est un hyperplan et que tous les autres niveaux lui sont parallèles.

**Énoncé précis.** Pour toute fonction $u\in C^2(\mathbb R^8,(-1,1))$ qui vérifie $\Delta u=u^3-u$ et $\partial_8u>0$ en tout point, il existe un vecteur unitaire $e\in\mathbb S^7$ de huitième composante $e_8>0$ et un réel $c$ tels que, pour tout $x\in\mathbb R^8$,

$$u(x)=\tanh\!\left(\frac{e\cdot x-c}{\sqrt 2}\right).$$

Les limites $-1$ et $1$ le long de la huitième direction sont des conséquences. Le chiffre huit désigne la dimension de l’espace où vit la solution. Le théorème porte sur des fonctions entières et ne définit aucune taille de fichier d’entrée. [M1, p. 2, théorème 1.1]. [Manuscrit unique de la famille, OpenAI, 26 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/article.pdf)

**Pourquoi la dimension sept intervient.** Les deux profils limites de $u$ sont des solutions stables en dimension sept. La stabilité exige que la seconde variation de l’énergie soit positive ou nulle pour **toute** perturbation $C^1$ à support compact. Pour toute solution stable $v\in C^2(\mathbb R^7,[-1,1])$, le théorème 1.2 ne laisse que les deux constantes $-1$, $1$ ou le même profil plan, de direction unitaire dans $\mathbb R^7$. Le théorème 1.3 établit d’abord cette classification en dimensions 4 à 7 sous une borne de densité, c’est-à-dire une borne uniforme sur l’énergie des boules centrées en zéro divisée par le rayon à la puissance $n-1$. En dimension sept, le manuscrit exclut ensuite le cas de densité non bornée. La classification des profils limites conduit à la minimisation de l’énergie de $u$. À grande échelle, la frontière minimisante obtenue est un cône dirigé, nécessairement plan en dimension huit. Le contrôle de sa multiplicité donne la densité d’une seule transition, qui permet de revenir au profil exact. [M1, p. 2, théorème 1.2 et (1.2) ; p. 3, §1.2 et théorème 1.3 ; p. 6, lemme 3.1 ; p. 11–13, lemme 3.4 et §3.4 ; p. 93, fin de la preuve du théorème 1.2.]

## Du bilan local au certificat de coupure

**Dans M1.** Le tenseur des contraintes associe à chaque point un flux dans chaque direction. L’équation d’Allen–Cahn rend sa divergence nulle. Le manuscrit teste cette identité avec le champ radial puis applique le théorème de la divergence sur une boule pour relier l’énergie intérieure à une intégrale sur sa frontière. Cette étape classique précède les théorèmes de rigidité. [M1, p. 5–6, §2.2, (2.2)–(2.3).]

**Dans le laboratoire.** Sur le réseau de glace de CYC-0026, deux flèches doivent entrer et deux sortir à chaque site. Pour toute période paire $n\geq4$, le cycle fournit une région $R$ de huit sites de degré quatre, reliés par neuf liaisons internes. Son bord compte donc $4\times8-2\times9=14$ liaisons. [Démonstration du cycle 26](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Transfert.** On peut vérifier le certificat avec la même opération de passage au bord. Le flux discret d’une flèche vaut $+1$ à son départ et $-1$ à son arrivée. Sommer les bilans sur $R$ annule chaque liaison interne. Le flux sortant net du bord doit donc être nul. Avec huit sorties imposées, même les six autres liaisons toutes entrantes laisseraient $8-6=2$ unités en excès. L’analogue porte sur la loi de conservation, que le cycle possède déjà. Il demande que la région soit fournie et n’indique pas comment la découvrir. Une formule SAT générale ne fournit ni cette loi locale ni une solution monotone de l’équation d’Allen–Cahn. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Témoin et portée du cycle 26]]

**Verdict.** Le passage de la divergence au flux de bord explique une étape exacte du certificat de CYC-0026. La classification de De Giorgi n’ajoute ni garantie de détection ni borne de complexité au laboratoire.

## Contrôles effectués

Lecture ciblée du texte paginé, avec examen des pages PDF 2, 3 et 5 en image. En contre-lecture, remplacer $>0$ par $\geq0$ admettrait $u=0$, qui résout l’équation et ne possède pas le profil annoncé. Les exemples non plans rappelés en dimension neuf portent sur la monotonie stricte, ceux rappelés en dimension huit sur la seule stabilité [M1, p. 2 et annexe A, p. 94]. Les nombres de bords et l’excès minimal ont été recalculés sur les cinq enregistrements archivés, aux périodes 4, 6, 8, 12 et 16. La portée uniforme repose sur la construction du cycle. L’index Lean fourni ne répertorie pas ce titre. Cette lecture individuelle ne comprend ni compilation Lean, ni reproduction intégrale des estimations analytiques, ni audit indépendant. [Mesures archivées du cycle](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0026-glace.json)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1, les passages de preuve sur les profils limites, les feuillets et la stabilité, et l’annexe A sur la limite en dimension neuf. [Manuscrit et références](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/article.pdf)

La [liste complète des 21 travaux](../../../laboratoire/02_LITERATURE/transition-plane-dimension-huit-travaux-anterieurs.md) donne également les références qui établissent les limites de dimension.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| David Jerison et Régis Monneau, *Towards a counter-example to a conjecture of De Giorgi in high dimensions* | 2004 | M1 [14] · Le th. 1.3 transforme la minimalité des profils extrêmes en minimalité sans contrainte de la solution (§ 3). | à verser |
| Luciano Modica, *A gradient bound and a Liouville theorem for nonlinear Poisson equations* | 1985 | M1 [16] · La borne de gradient assure la positivité du défaut mesurant l’écart à une transition plane (§§ 2.1 et 4). | à verser |
| Herbert Federer, *The singular sets of area minimizing rectifiable currents with codimension one and of area minimizing flat chains modulo two with arbitrary codimension* | 1970 | M1 [9] · Le th. 1 borne la dimension de l’ensemble singulier, réduit au plus au sommet du cône en dimension huit. | à verser |
| Oliver C. Schnürer, *Regularity and splitting of directed minimal cones* | 2003 | M1 [22] · Le th. 4.5 et le cor. 4.6 donnent l’argument de planéité pour un cône minimal dirigé (lem. 3.4). | à verser |
| Kelei Wang, *A new proof of Savin’s theorem on Allen–Cahn equations* | 2017 | M1 [25] · Le th. 11.1 ramène une densité proche d’une seule transition à une solution unidimensionnelle (§ 3.4). | à verser |
| Enric Florit-Simon et Joaquim Serra, *On stable solutions to the Allen–Cahn equation with bounded energy density in ℝ⁴* | 2025 | M1 [10] · Les résultats préliminaires des §§ 3–5 fournissent les bonnes boules, les feuillets et l’atteinte de la densité critique jusqu’en dimension sept. | à verser |
| Kelei Wang et Juncheng Wei, *Second order estimate on transition layers* | 2019 | M1 [26] · Le th. 1.1 et la prop. 10.1 contrôlent les couches de transition une fois vérifiées les bornes sur le gradient et sa direction. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-375/README.md`](../../../fiches/openai-math-375/README.md)
