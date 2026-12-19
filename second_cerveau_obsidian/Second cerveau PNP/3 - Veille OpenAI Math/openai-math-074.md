---
aliases:
  - "Famille 074 · Combien de place occupent des segments dans toutes les directions ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-074/README.md"
---

# Famille 074 · Combien de place occupent des segments dans toutes les directions ?

Statut — Appui élémentaire à deux étapes déjà établies des cycles 32 et 40.
Relevé — 2026-11-28
Mots-clés — Kakeya, tubes, dimension de Hausdorff, multiplicité, parité d’un chemin
Concepts — borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 22)

## Questions et réponses

**Comment montrer qu’un ensemble contenant un segment dans chaque direction occupe toute la dimension de l’espace malgré les recouvrements ?** En dimension quatre, M2 utilise une estimation sur les visites de trajectoires issues du problème à trois dimensions. Elle repère des boîtes où les incidences sont assez nombreuses pour une approximation quadratique. L’argument aboutit à la pleine dimension même sans hypothèse de mesurabilité.

**Comment le second moment du nombre de violations borne-t-il la couverture du cercle ?** Si d(w) compte les clauses violées par w, I est sa somme et J la somme de ses carrés. Pour I positif, Cauchy–Schwarz garantit au moins I²/J mots couverts, à partir des comptes simples et doubles.

**Sur quels témoins cette borne laisse-t-elle la décision ouverte ?** Les deux instances à six lampes donnent I=29 et J=49 sur vingt mots. La borne garantit dix-huit mots couverts, alors que les couvertures exactes en ont vingt et dix-neuf.

## En mots simples

Un segment peut se placer à un endroit différent pour chaque direction. Plusieurs segments peuvent se recouvrir, si bien que leur longueur totale renseigne peu sur la place qu’ils occupent ensemble. On suit leurs passages dans de petites boîtes et on compare le nombre de visites au nombre de cellules distinctes touchées. Les boîtes assez fréquentées permettent d’approximer les trajectoires et de conclure que leur réunion a toute la dimension de l’espace.

## Ce qui a débloqué

- **Familles** — réduction, géométrisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — M2 fait intervenir une estimation tridimensionnelle sur les visites de trajectoires pour obtenir la pleine dimension en dimension quatre.
- **Sphère d’accueil** — analyse
- **Outil** — Importer dans M2 la borne de visites de trajectoires affines pondérées de M1 pour localiser les approximations quadratiques. — ancrage : « M2 utilise une estimation de M1 sur des trajectoires affines pondérées. »
- **Hypothèse qui rend l’outil applicable** — Contrôler le poids des trajectoires entières dans chaque boîte et disposer d’assez d’instants marqués par trajectoire. — ancrage : « Si chaque boîte mobile contient peu de trajectoires entières en poids au regard de sa section, et si chaque trajectoire possède suffisamment d’instants marqués, le nombre pondéré de visites est majoré en fonction du nombre de cellules distinctes visitées. »
- **Forme d’obstacle levé** — Repérer des boîtes qui portent assez de visites pour ajuster localement les trajectoires. — ancrage : « M2 s’en sert pour trouver des boîtes portant assez d’incidences pour ses approximations quadratiques. »
- **Ce que l’outil ne donne pas** — La pleine dimension en dimension quatre reste compatible avec un volume nul.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les deux résultats de Kakeya

Un segment de longueur un peut occuper un endroit différent pour chaque direction. Même si ces segments se recouvrent beaucoup, leur réunion doit-elle avoir la dimension de l’espace ? Les deux prépublications d’OpenAI abordent cette question de deux façons.

**M1, en trois dimensions.** Fixons une direction $\omega$ et un rayon $0<\delta<1$. On déplace dans l’espace un cylindre de cette direction, de longueur un et de volume $\pi\delta^2$. Le supremum des moyennes de $|f|$ sur ces cylindres s’écrit $K_\delta f(\omega)$. Pour tout $\varepsilon>0$, il existe $C_\varepsilon<\infty$ tel que, pour tout rayon $0<\delta<1$ et toute fonction $f\in L^3(\mathbb R^3)$,

$$
\|K_\delta f\|_{L^3(S^2)}\le C_\varepsilon\delta^{-\varepsilon}\|f\|_{L^3(\mathbb R^3)}.
$$

La norme à gauche agrège les directions avec la mesure de surface. Dans une région bornée fixée, prenons des tubes de directions $\delta$-séparées et marquons dans chacun une partie mesurable occupant au moins une fraction $\lambda$, avec $0<\lambda\le1$. Leur réunion marquée a un volume au moins égal à $c_\varepsilon\delta^\varepsilon\lambda^3$ fois la somme des volumes des tubes. La constante est uniforme en $\lambda$. [M1, p. 2, théorème 1.1 et p. 3, (1.1)] · [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/paper.pdf)

**M2, en quatre dimensions.** Pour tout $K\subset\mathbb R^4$, si, pour chaque direction $e\in S^3$, il existe $a_e\in\mathbb R^4$ tel que $a_e+te\in K$ pour tout $0\le t\le1$, alors $\dim_{\rm H}K=4$. La dimension de Hausdorff se définit par des recouvrements dénombrables dont les pièces peuvent avoir des diamètres différents. La conclusion vaut même si $K$ et le choix des segments sont dépourvus de mesurabilité. Elle est compatible avec un volume nul. L’estimation de l’opérateur maximal en dimension quatre est une assertion plus forte que M2 distingue de son théorème. Les paramètres des deux énoncés décrivent des objets continus et des échelles géométriques, sans longueur d’entrée binaire spécifiée. [M2, p. 3, théorème 1.1 et p. 4, §1.1] · [Manuscrit du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf)

**Lien entre les preuves.** M2 utilise une estimation de M1 sur des trajectoires affines pondérées. Si chaque boîte mobile contient peu de trajectoires entières en poids au regard de sa section, et si chaque trajectoire possède suffisamment d’instants marqués, le nombre pondéré de visites est majoré en fonction du nombre de cellules distinctes visitées. M2 s’en sert pour trouver des boîtes portant assez d’incidences pour ses approximations quadratiques. Le renvoi imprimé « [24, Lemma 2.3] » est décalé dans la version figée. Les hypothèses et l’inégalité de M2 correspondent au **lemme 3.3** de M1, équations (3.7)–(3.8). Le numéro 2.3 de M1 désigne la définition d’un exposant critique. [M2, p. 4 et p. 17–18, lemme 2.15] · [M1, p. 8, définition 2.3 et p. 20, lemme 3.3]

## Ce que les agents peuvent reprendre

**Cycle 32 · Certifier que des clauses couvrent tous les mots.** Dans la preuve du lemme 2.4, M1 utilise Cauchy–Schwarz pour minorer le nombre de cellules occupées à partir du total des incidences et du total de leurs carrés. L’inégalité de cette étape vaut pour toute famille finie. La majoration que M1 en tire ensuite exploite la séparation des pentes des droites. [M1, p. 9, preuve du lemme 2.4]

Dans le cycle 32, l’entrée fournit l’ordre des $n\ge5$ lampes et les clauses supplémentaires. Les cellules peuvent ici être remplacées, exactement, par les mots $w$ autorisés par le cercle. Soit $d(w)$ le nombre de clauses supplémentaires que viole $w$. Si $I=\sum_w d(w)>0$ et $J=\sum_w d(w)^2$, le nombre de mots couverts est au moins $I^2/J$ par Cauchy–Schwarz. Il suffit de connaître les tailles des événements de violation et de leurs intersections deux à deux. En effet, $J$ est la somme des tailles simples plus deux fois celle des tailles doubles. Cette borne est le cas du certificat de Gallot–Kounias du laboratoire où tous les coefficients valent $I/J$. Avec $N$ mots autorisés, le résidu vaut alors $N-I^2/J$. S’il est strictement inférieur à un, tous les mots sont couverts. [Preuve du cycle 32, §1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Calcul vérifié.** J’ai énuméré en Python les 64 mots de six bits et gardé les 20 dont aucune fenêtre cyclique de trois bits n’est constante. Avec les huit motifs interdits sur les mêmes trois lampes, chaque mot viole exactement une règle. On obtient $I=J=20$ et le certificat établit la couverture complète. Sur les deux instances séparatrices du cycle, on obtient dans les deux cas $I=29$, $J=49$. La borne impose au moins $\lceil841/49\rceil=18$ mots couverts. L’énumération en trouve respectivement 20 et 19. L’intersection triple des règles 6, 7 et 8 distingue les deux instances dans le cycle. [Témoins du cycle 32, §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Cycle 40 · Retrouver la parité entre les extrémités.** Dans M2, trois arêtes d’un graphe biparti portent les sommes $u+v_1$, $u_1+v_1$, $u_1+v$ dans un groupe abélien. Leur somme alternée redonne exactement $u+v$. Le lemme utilise de nombreux chemins de cette forme dans un graphe dense pour borner la taille d’un ensemble de sommes. Dans le groupe des bits, addition et soustraction sont toutes deux le XOR. Chaque état intérieur du chemin apparaît deux fois et s’annule. J’ai vérifié l’identité pour les 16 affectations des quatre sommets. Le cycle 40 applique déjà cette annulation sur des chemins de longueur quelconque pour éliminer les états intérieurs d’une chaîne de transitions XOR. L’équation entre les deux extrémités s’en déduit. Sa suffisance repose aussi sur la propagation des transitions à partir d’une extrémité. Le calcul partagé explique cette partie de la projection. La reconnaissance préalable des transitions dans les clauses repose sur un mécanisme propre au laboratoire. [M2, p. 109, preuve du lemme 7.1] · [Démonstration du cycle 40](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0040.md)

**Verdict.** Deux calculs des preuves éclairent des certificats existants du laboratoire. Aucun gain de coût ni conclusion supplémentaire sur P contre NP ne découle ici des théorèmes géométriques.

**Portée des contrôles.** Lecture ciblée des textes paginés, des preuves locales citées et comparaison des renvois entre manuscrits. Les énoncés et formules retenus ont été relus sur les rendus PDF à 200 ppp de M1 (p. 2, 3, 8, 9 et 20) et de M2 (p. 3, 18 et 109). Les numéros sont ceux des PDF. L’index Lean fourni mentionne deux déclarations contenant « kakeya » sous le comparateur *LocalSmoothing*. Cette lecture de l’index n’atteste aucune compilation des deux théorèmes étudiés. Les contrôles finis ci-dessus ont été exécutés localement. La vérification intégrale des deux preuves, leur reproduction en Lean et l’audit par un lecteur indépendant restent hors de cette lecture. Les sources ont été figées à la révision 3344da59991ed94f9ba711217b29c1d760badfa6.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques de [M1, p. 96–97](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/paper.pdf#page=96), [M2, p. 173–175](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf#page=173) et les passages qui les emploient. Les pages indiquées dans le tableau sont celles des PDF. Le [relevé complet des 26 travaux](../../../laboratoire/02_LITERATURE/kakeya-tubes-en-dimensions-trois-et-quatre-travaux-anterieurs.md) précise les autres emprunts.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Larry Guth, Hong Wang, Joshua Zahl, *A streamlined proof of the Kakeya set conjecture in ℝ³* | 2026 | Minore le volume de l’union pour les tubes soumis au contrôle de concentration convexe. [M1, p. 18, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/paper.pdf#page=18) Donne l’estimation d’union employée en amont de la borne sur les trajectoires. [M2, p. 4, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf#page=4) | à verser |
| Kevin Ren et Hong Wang, *Furstenberg sets estimate in the plane* | 2025 | Borne les incidences planaires à partir de la répartition des fibres. [M1, p. 81, réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/paper.pdf#page=81) | à verser |
| Larry Guth, *The endpoint case of the Bennett–Carbery–Tao multilinear Kakeya conjecture* | 2010 | Donne l’exposant terminal de l’estimation pour trois familles transverses. [M1, p. 23, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/paper.pdf#page=23) Contrôle le cas terminal de la borne multilinéaire. [M2, p. 90, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf#page=90) | à verser |
| OpenAI, *The Kakeya maximal conjecture in three dimensions* | 2026 | Borne les visites de trajectoires pondérées dans les boîtes mobiles. [M2, p. 72, réf. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf#page=72) | [[3 - Veille OpenAI Math/openai-math-074\|Famille 074]] |
| Tuomas Orponen, Nicolas de Saxcé, Pablo Shmerkin, *On the Fourier decay of multiplicative convolutions* | 2024 | Contrôle la concentration de convolutions multiplicatives. [M2, p. 112, réf. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf#page=112) | à verser |
| Hong Wang et Joshua Zahl, *Sticky Kakeya sets and the sticky Kakeya conjecture* | 2026 | Contrôle les produits scalaires de triplets restreints dans la réduction plane. [M2, p. 76, réf. 31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf#page=76) | à verser |
| Benny Sudakov, Endre Szemerédi, Van H. Vu, *On a question of Erdős and Moser* | 2005 | Utilise des chemins de trois arêtes pour extraire un sous-graphe à petit ensemble de sommes. [M2, p. 109, réf. 28](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf#page=109) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-074/README.md`](../../../fiches/openai-math-074/README.md)
