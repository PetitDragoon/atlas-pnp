---
aliases:
  - "Famille 136 · Retrouver une extrémité malgré des portes défaillantes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-136/README.md"
---

# Famille 136 · Retrouver une extrémité malgré des portes défaillantes

Statut — Prépublication. Appui local pour retrouver un mot absent et contrôler des calculs de circuit.  
Relevé — 2026-11-28  
Mots-clés — PPAD, End-of-Line, circuits généralisés, transformée de Walsh, parité gardée, mot manquant  
Concepts — recherche, verification, transfert, comptage, promesse
Repasse — 2026-12-02, GPT (repasse complète, lot 28)

## Questions et réponses

**Comment trouver une extrémité différente de la source connue quand une fraction des vérifications du calcul peut échouer ?** Le calcul est encodé de sorte qu’une incohérence puisse être détectée en de nombreux endroits. À partir de toute affectation rationnelle de longueur admise qui respecte assez de portes à la tolérance fixée, le décodeur retrouve une extrémité en temps polynomial.

**Quels circuits décrivent une instance d’End-of-Line et que certifie la solution ?** Les circuits P et S donnent prédécesseur et successeur. Sous la promesse sur la source nulle, on cherche un autre sommet où les deux compositions cessent d’être les identités attendues.

**Pourquoi chaque entrée donne-t-elle une seule transcription des portes dans la réduction aux deux lampes ?** Les clauses de chaque porte imposent son équivalence dans les deux sens. Une induction en ordre topologique fixe toutes les sorties internes une fois les entrées données.

## En mots simples

Des circuits décrivent les chemins d’un graphe. On connaît une source et on cherche une autre extrémité. Une erreur concentrée sur quelques portes pourrait cacher une étape décisive. Le calcul est décrit avec assez de redondance pour qu’une incohérence laisse des traces en de nombreux endroits. Une affectation qui passe suffisamment de contrôles permet alors de lire une réponse.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Encoder le parcours dans un circuit généralisé, puis décoder une extrémité depuis une affectation suffisamment correcte.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Interpoler les résidus qui contrôlent les lignes de la transcription. — ancrage : « À l’intérieur de la preuve, les auteurs interpolent les résidus des équations qui vérifient une transcription du calcul. »
- **Hypothèse qui rend l’outil applicable** — Le test de cohérence interne analysé ici suppose les codes dupliqués exacts et l’horloge répétée valide. — ancrage : « Sous les hypothèses de codes exacts dupliqués et d’horloge répétée valide, une incohérence est ainsi visible sur une fraction constante des centres de test. »
- **Forme d’obstacle levé** — Retrouver une réponse alors que les portes défaillantes peuvent toutes être choisies dans la même région. — ancrage : « Les échecs peuvent être concentrés où l’on veut. »
- **Ce que l’outil ne donne pas** — Le décodeur prend une affectation acceptable en entrée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que garantit le manuscrit

Dans *End-of-Line*, deux circuits booléens explicites de prédécesseur $P$ et de successeur $S$ décrivent un graphe sur les mots de $n$ bits. On connaît une source, le mot nul. Sous les trois conditions $P(0)=0$, $S(0)\ne0$ et $P(S(0))=0$, on cherche un mot $v\ne0$ tel que $P(S(v))\ne v$ ou $S(P(v))\ne v$. Une telle réponse existe toujours. La taille $N$ comprend les deux circuits et leurs listes d’entrées et de sorties. [M1, p. 3–4, définition 1.1]

Le seul manuscrit de la famille, signé OpenAI le 25 septembre 2026, ramène cette recherche à l’affectation d’un circuit généralisé. Il fixe une fois pour toutes deux rationnels $0<\varepsilon<1/10$ et $0<\delta<1$, deux entiers $A\ge1$ et $b\ge0$, un polynôme $p$ et deux algorithmes déterministes. Pour **chaque** instance, le premier construit en temps polynomial un circuit de longueur binaire totale $M\le AN\lceil\log_2(N+2)\rceil^b$. Pour **toute** affectation rationnelle de longueur au plus $p(M)$ satisfaisant à la tolérance $\varepsilon$ toutes les portes sauf au plus $\lfloor\delta|T|\rfloor$, le second retrouve une réponse en temps polynomial en $N$ et en la longueur de l’affectation. Ici $T$ est l’ensemble des portes. Les échecs peuvent être concentrés où l’on veut. Chaque fil garde une valeur commune dans $[0,1]$ pour toutes ses utilisations. [M1, p. 4–6, définition 1.2 et théorème 1.3]

Deux certificats interviennent à des endroits différents. À l’intérieur de la preuve, les auteurs interpolent les résidus des équations qui vérifient une transcription du calcul. Une seule ligne fausse rend non nul le reste modulo $Z^h-1$, où $h$ est le nombre de lignes après remplissage. Sous les hypothèses de codes exacts dupliqués et d’horloge répétée valide, une incohérence est ainsi visible sur une fraction constante des centres de test. À la sortie, l’existence d’une affectation acceptable vient d’un point fixe. Pour tout circuit généralisé et tout rationnel fixé $0<\varepsilon<1/10$, il existe même une affectation satisfaisant toutes les portes à cette tolérance sur la grille de pas $1/\lceil20/\varepsilon\rceil$. La construction efficace d’une telle affectation reste distincte de son décodage. [M1, p. 7–8, stratégie de preuve, p. 35–36, lemme 4.5, et p. 64, lemme 6.13] [Manuscrit à la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/paper.pdf)

## CYC-0013 · Lire le mot absent dans les marges déjà calculées

**Fait du laboratoire.** Le cycle projette les variables privées d’un bloc de clauses. Chaque mot visible avec au moins un prolongement compte une fois. Le programme calcule pour chaque bit le nombre de 1 moins le nombre de 0. Ces marges lui servent à identifier une garde. Il cherche ensuite un désaccord dans deux diagrammes de décision, répare le mot trouvé et vérifie l’égalité exacte avec le support de parité attendu. [Démonstration de CYC-0013](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

**Inférence de transfert.** L’équation (4.16) du manuscrit représente un tableau par ses sommes signées de Walsh [M1, p. 35, lemme 4.5(iii)]. Prenons comme tableau l’indicatrice d’un support $B$ sur $k$ bits. En évaluant la somme au vecteur qui vaut 1 seulement en position $i$, on lit $W_i(B)=\sum_{u\in B}(-1)^{u_i}$, l’opposé de la marge du laboratoire. Le calcul se fait ici dans les entiers. Si le support observé $R$ est le support attendu $B$ privé du seul mot $w$, alors

$$W_i(B)-W_i(R)=(-1)^{w_i}.$$

Le signe $+1$ donne le bit 0 et le signe $-1$ le bit 1. Sur les $k\ge4$ ports du cycle, $W_i(B)=0$ pour chaque bit de données. Pour la garde, il vaut $-2^{k-2}$ si la garde active vaut 0 et $+2^{k-2}$ si elle vaut 1. Une fois la garde et sa polarité proposées, $k$ soustractions donnent donc le mot candidat. La phase paire ou impaire doit encore être validée. Le coût de construire le diagramme projeté demeure, et le cycle disposait déjà d’une recherche de désaccord en $O(k)$.

**Calcul et contre-épreuve.** J’ai énuméré les $2^{10}$ affectations des 19 clauses du bloc historique puis projeté sur les ports dans l’ordre 1, 2, 3, 4. Les douze mots donnent $W(B)=(0,0,0,-4)$. Retirer 1010 donne $(1,-1,1,-5)$ et la différence $(-1,+1,-1,+1)$ restitue 1010. Le calcul retrouve les douze omissions essayées séparément, ainsi que les douze témoins amputés du relevé archivé dont l’oracle fournit les marges, sur 4, 5 et 9 ports. Pour éprouver la réciproque, j’ai retiré 0000, 0110 et 1010, puis ajouté 0010 et 1110. Ce support a onze mots, exclut effectivement 0000 et a exactement le vecteur $(-1,-1,-1,-5)$ d’une omission isolée de 0000. Réinsérer 0000 laisse les deux intrus. L’égalité finale des diagrammes est donc nécessaire au diagnostic sur une entrée quelconque, ou doit être remplacée par une autre preuve exacte. [Bloc historique, 19 premières clauses](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [Marges archivées](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-mesures.json)

## Deux autres opérations déjà présentes au laboratoire

- **CYC-0018, compter les prolongements complets.** Le lemme 2.2 détermine chaque bit d’une transcription par induction dans l’ordre des portes, jusqu’à une éventuelle comparaison terminale fausse [M1, p. 10–11]. La même induction justifie la multiplicité un du montage à deux lampes, car chaque porte traduite en clauses impose son équivalence dans les deux sens. J’ai vérifié les huit triplets de chaque porte ET et OU puis les quatre clauses finales. Pour trois entrées, les exemples du cycle à une et à zéro solution rendent respectivement les effectifs $(1,7,7,1)$ et $(0,8,8,0)$ dans l’ordre 00, 01, 10, 11. L’appui porte sur la bijection après fixation des entrées. Trouver une entrée donnant 11 reste la décision du cycle. [Preuve et clauses de CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)
- **CYC-0033, actualiser une réponse de parité.** Le lemme 5.1 prépare la différence d’un certificat polynomial sous une modification additive connue, en ramenant les calculs auxiliaires à un degré moindre [M1, p. 40]. Pour l’anneau XOR déjà identifié, l’analogue sur le corps à deux éléments est élémentaire. La somme des ports change de 1 à chaque bascule d’un seul port. Sur les 4 096 mots de douze bits rangés en code de Gray, j’ai comparé cette mise à jour à la propagation des deux états initiaux autour de l’anneau. Il se ferme pour les deux états sur 2 048 mots et pour aucun sur les 2 048 autres. Le calcul suppose la parité identifiée et des requêtes successives à une bascule connue. Le banc du cycle mesure un solveur sans cache sur les clauses. [Protocole et résultats de CYC-0033](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0033.md)

**Verdict.** Les sommes signées de M1 expliquent comment proposer le mot absent à partir des marges déjà disponibles dans CYC-0013. Le témoin adverse délimite ce que cette proposition certifie. Le théorème principal fournit un décodeur de témoins pour une recherche totale, sans méthode établie ici pour décider SAT ou séparer P et NP.

**Portée de la lecture.** Lecture ciblée du texte paginé, en particulier des définitions, de la stratégie, des lemmes cités et de la conclusion de la preuve p. 63–64. Les p. 6, 10, 35, 40 et 64 du PDF ont aussi été examinées en image à 200 ppp. Les recalculs portent sur les opérations locales décrites ci-dessus. Les constructions de codes et la preuve géométrique n’ont pas été reproduites. L’index Lean fourni ne répertorie pas ce manuscrit. Cette contre-lecture est celle d’un seul lecteur, sans compilation Lean ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. [M1, p. 144–147](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/paper.pdf#page=144).

La [liste complète des 33 travaux](../../../laboratoire/02_LITERATURE/openai-math-136-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Aviad Rubinstein, *Settling the complexity of computing approximate two-player Nash equilibria* | 2016 | P. 6, 9, 68 et 113–117. Les chemins encodés, l’horloge locale, les certificats de sommes partielles et le champ de déplacement sont adaptés à la réduction. | à verser |
| Jean Bourgain et Alex Gamburd, *Uniform expansion bounds for Cayley graphs of SL2(Fp)* | 2008 | P. 16. L’écart spectral uniforme des graphes de groupes sur les corps premiers fournit l’expansion du quotient extérieur. | à verser |
| Emin Karayel, *Expander graphs* | 2023 | P. 17, 58 et 109. La formalisation donne la borne de norme pour ces huit mouvements à tout module, y compris composé. | à verser |
| L. E. J. Brouwer, *Über Abbildung von Mannigfaltigkeiten* | 1911 | P. 64. Un point fixe de l’application continue du cube fournit l’affectation qui sera arrondie sur la grille. | à verser |
| Mikhail Ershov et Andrei Jaikin-Zapirain, *Property (T) for noncommutative universal lattices* | 2010 | P. 86. La propriété spectrale des groupes élémentaires fournit un des deux ingrédients d’expansion du code intérieur. | à verser |
| Yehuda Shalom, *Bounded generation and Kazhdan’s property (T)* | 1999 | P. 86. Le contrôle uniforme du déplacement des translations fournit le second ingrédient d’expansion. | à verser |
| Katalin Friedl et Madhu Sudan, *Some improvements to total degree tests* | 2013 | P. 89. Le théorème 13 corrigé contrôle le test scalaire sur les droites, avant le passage aux alphabets vectoriels. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-136/README.md`](../../../fiches/openai-math-136/README.md)
