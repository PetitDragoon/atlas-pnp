---
aliases:
  - "Famille 310 · La conjecture de Quillen en homologie rationnelle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-310/README.md"
---

# Famille 310 · La conjecture de Quillen en homologie rationnelle

Statut — Appui local à CYC-0030 pour certifier l’égalité de deux coordonnées du noyau d’incidence.  
Relevé — 2026-11-28  
Mots-clés — groupes finis, conjecture de Quillen, homologie réduite, tore, coordonnées binaires  
Concepts — transfert, verification, affine
Repasse — 2026-12-02, GPT (repasse complète, lot 45)

## Questions et réponses

**Quand aucun sous-groupe normal non trivial d’ordre une puissance du premier choisi ne subsiste, comment trouver un cycle qui ne soit pas un bord ?** On prend les chaînes d’inclusions entre sous-groupes abéliens élémentaires pour former un complexe. Aux premiers impairs, la preuve construit des classes en degré maximal pour les extensions unitaires requises. Au premier deux, elle élimine les composantes d’un éventuel contre-exemple minimal.

**Que sait-on de l’homologie du complexe de Quillen si le groupe fini ne possède aucun p-sous-groupe normal non trivial ?** Son homologie réduite rationnelle est non nulle en au moins un degré. Lorsque p ne divise pas l’ordre du groupe, la convention augmentée donne le degré −1.

**Comment certifier que deux coordonnées du tore coïncident sur tout le noyau de la matrice d’incidence ?** Il suffit d’écrire la somme de leurs deux formes coordonnées comme une somme binaire de lignes. Elle s’annule alors sur chaque vecteur du noyau.

## En mots simples

On range certains sous-groupes selon ceux qu’ils contiennent. Leurs chaînes d’inclusions forment un espace où un cycle peut être le bord d’un objet de dimension supérieure. Il faut en trouver au moins un qui ne se remplisse pas ainsi. Pour les premiers impairs, on peut le construire dans des groupes particuliers auxquels la question se ramène. Au premier deux, on montre qu’un plus petit contre-exemple ne pourrait avoir aucune des composantes requises.

## Ce que le manuscrit établit

Comment détecter, parmi les symétries d’un groupe fini $G$, un sous-groupe normal non trivial d’ordre une puissance d’un nombre premier $p$ ? Le manuscrit considère les sous-groupes de $G$ isomorphes à $(\mathbb Z/p\mathbb Z)^r$ pour $r\geq1$. Il fait de chacun un sommet et de chaque chaîne strictement croissante de ces sous-groupes un simplexe. On note $\mathcal A_p(G)$ l’ensemble ordonné ainsi obtenu et $O_p(G)$ le plus grand sous-groupe normal de $G$ d’ordre une puissance de $p$.

Pour **tout** groupe fini et **tout** premier, si $O_p(G)=1$, le manuscrit démontre qu’il **existe** un degré $i$ où $\widetilde H_i(\mathcal A_p(G);\mathbb Q)\ne0$. Autrement dit, on y trouve un cycle à coefficients rationnels qui ne peut être le bord d’une chaîne de dimension supérieure. La convention augmentée couvre même le cas où $p\nmid |G|$. L’ensemble ordonné est alors vide et son homologie réduite vaut $\mathbb Q$ au degré $-1$. Pour un ensemble non vide, un complexe contractile a une homologie réduite nulle, d’où la conclusion de Quillen. L’énoncé porte sur le groupe et le premier donnés abstraitement, sans encodage du groupe ni borne de calcul en fonction d’une longueur binaire. [M1, p. 2, théorème 1.1 et p. 5, §2.1]

M1 est l’unique manuscrit de la famille. Pour les premiers impairs, il établit la non-annulation en degré maximal sur les extensions unitaires requises par la réduction. Pour $p=2$, il écarte successivement les composantes possibles d’un contre-exemple d’ordre minimal. Le degré maximal intervient dans la première branche pour ces extensions précises. La conclusion générale garantit seulement l’existence d’un degré. [M1, p. 6, théorèmes 2.1–2.2 et p. 61, §10] [Manuscrit original, OpenAI, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Rational-homology-and-Quillens-conjecture-September-24-2026/paper.pdf)

## Ce qui a débloqué

- **Familles** — réduction, contradiction
- **Sphère de départ** — algèbre
- **Transformation** — Passer des sous-groupes au complexe de leurs chaînes, puis traiter les composantes requises selon le premier.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Non-annulation sur les extensions unitaires et élimination des composantes à deux. — ancrage : « Pour les premiers impairs, il établit la non-annulation en degré maximal sur les extensions unitaires requises par la réduction. Pour $p=2$, il écarte successivement les composantes possibles d’un contre-exemple d’ordre minimal. »
- **Hypothèse qui rend l’outil applicable** — Le groupe est fini et son plus grand sous-groupe normal d’ordre une puissance du premier est trivial. — ancrage : « Pour **tout** groupe fini et **tout** premier, si $O_p(G)=1$, le manuscrit démontre qu’il **existe** un degré $i$ où $\widetilde H_i(\mathcal A_p(G);\mathbb Q)\ne0$. »
- **Forme d’obstacle levé** — Il fallait distinguer un cycle rationnel des bords possibles. — ancrage : « Autrement dit, on y trouve un cycle à coefficients rationnels qui ne peut être le bord d’une chaîne de dimension supérieure. »
- **Ce que l’outil ne donne pas** — Le degré maximal obtenu pour les extensions unitaires ne figure pas dans la conclusion générale.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1, références p. 61](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Rational-homology-and-Quillens-conjecture-September-24-2026/paper.pdf#page=61)

Le tableau retient les travaux décisifs. [Relevé complet des 19 travaux](../../../laboratoire/02_LITERATURE/openai-math-310-travaux-anterieurs.md)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Michael Aschbacher et Stephen D. Smith, *On Quillen’s conjecture for the p-groups complex* | 1993 | Fournit les réductions aux composantes et la propagation par chaînes maximales. (réf. 2, p. 7) | à verser |
| Antonio Díaz Ramos, *On Quillen’s conjecture for p-solvable groups* | 2018 | Fournit le comptage des cycles constructibles adapté aux coefficients vectoriels. (réf. 6, p. 26) | à verser |
| Kevin Iván Piterman, *An approach to Quillen’s conjecture via centralisers of simple groups* | 2021 | Fournit les chaînes et les mélanges qui propagent une classe au groupe ambiant. (réf. 14, p. 7) | à verser |
| Kevin Iván Piterman, *Components in characteristic p and Quillen’s conjecture* | 2026 | Délimite les composantes restantes et fournit le modèle ordonné associé au centralisateur. (réf. 16, p. 6) | à verser |
| Kevin Iván Piterman et Stephen D. Smith, *Some results on Quillen’s conjecture via equivalent-poset techniques* | 2025 | Fournit la réduction aux extensions unitaires et le remplacement des ensembles ordonnés. (réf. 18, p. 56) | à verser |
| Daniel Quillen, *Homotopy properties of the poset of nontrivial p-subgroups of a group* | 1978 | Permet de remplacer un ordre par un autre en contrôlant les fibres contractiles. (réf. 20, p. 9) | à verser |

## L’opération commune avec le tore de CYC-0030

**Dans M1.** Pour distinguer les positions d’un groupe de signes, le texte compare deux coordonnées sur un sous-espace binaire $U$. En notant $e_i^*$ la forme qui lit la coordonnée $i$, ces lectures coïncident partout sur $U$ exactement lorsque $e_i^*+e_j^*\in U^\perp$. Ici $U^\perp$ est l’espace des formes nulles sur $U$. C’est le test qui précède le lemme 8.2. Dans un autre passage, la preuve utilise le fait qu’une translation de vecteur non nul sur un espace affine sur $\mathbb F_p$ a des orbites de longueur $p$. [M1, p. 46, §8.1, avant le lemme 8.2, et p. 31, §6.1, preuve de (47)]

**Au laboratoire.** Pour retrouver les variables auxiliaires du tore, le détecteur forme une matrice binaire $M$ à partir des supports des sous-clauses minimales. Il regroupe les coordonnées qui prennent toujours la même valeur sur $\ker M$. Sur une couche conservée de pas $s$, une ligne impose $b_a+b_z+b_{z+s}=0$, où $a$ est l’ancre. Les sites $z$ vivent dans $\mathbb F_p^2$ avec $p$ impair, tandis que les valeurs $b_z$ sont binaires. En sommant les $p$ lignes d’une orbite, chaque site intervient deux fois et l’ancre un nombre impair de fois. Donc $b_a=0$, puis $b_z=b_{z+s}$. Les classes du tore sont les translatés de l’espace engendré par les pas conservés. [Démonstration de CYC-0030, §2 et §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md) · [Bilan et limite du détecteur](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Transfert.** Prendre $U=\ker M$ dans le test de M1 donne un certificat lisible sur les lignes de la matrice, puisque celles-ci engendrent précisément $(\ker M)^\perp$. Pour prouver que deux noms $i,j$ ont même valeur sur tout le noyau, il suffit donc de présenter une somme binaire de lignes égale à $e_i^*+e_j^*$. Après élimination de l’ancre, les lignes le long d’un chemin donnent cette somme, car les coordonnées intérieures du chemin figurent deux fois. Dans le sens opposé, l’indicatrice d’une classe sépare deux sites de classes distinctes. Cette étape établit quelles coordonnées fusionnent. Le retrait des clauses demande encore le contrôle de leurs signes sur les occurrences d’origine.

## Contrôle et verdict

J’ai construit sur les 25 sites de $\mathbb F_5^2$ les 50 lignes $e_z^*+e_{z+s}^*$ pour deux pas $s$, après élimination de leurs ancres. Une élimination binaire a testé l’appartenance à l’espace des lignes pour chacune des $\binom{25}{2}=300$ paires de sites.

| Pas conservés | Rang de la matrice réduite | Classes de coordonnées | Paires égales sur le noyau |
|---|---:|---|---:|
| $(1,0),(2,0)$ | 20 | 5 classes de 5 | 50 |
| $(1,0),(0,1)$ | 24 | 1 classe de 25 | 300 |

**Verdict.** Le critère dual employé dans la preuve de M1 fournit une justification et un certificat de fusion pour une étape déjà établie de CYC-0030. L’expérience porte sur le bloc linéaire de deux configurations. Le coût de découverte sur une formule générale et la question P contre NP restent hors de sa portée.

**Portée de la lecture.** Lecture ciblée du texte paginé, notamment pp. 2–6, 23–24, 28–31, 45–46 et 61. J’ai relu le théorème sur l’image de la p. 2 et les passages sur les translations et l’annulateur sur deux rendus à 200 ppp des pp. 31 et 46. La contre-lecture a porté sur le sens de l’implication, le cas vide, le degré garanti et la distinction entre le premier impair du tore et les coefficients binaires. Les 63 pages n’ont pas fait l’objet d’une vérification ligne à ligne. Aucune entrée Quillen relevée dans l’index Lean fourni, aucune compilation locale. Lecture, calcul et contre-lecture proviennent d’un seul lecteur, sans audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-310/README.md`](../../../fiches/openai-math-310/README.md)
