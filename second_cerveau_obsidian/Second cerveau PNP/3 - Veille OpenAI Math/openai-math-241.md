---
aliases:
  - "Famille 241 · Peut-on permuter les degrés de Turing en préservant leur ordre ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-241/README.md"
---

# Famille 241 · Peut-on permuter les degrés de Turing en préservant leur ordre ?

Statut — Lecture ciblée d’une prépublication. Appui à la borne de requêtes de CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — degrés de Turing, rigidité, catégorie de Baire, calcul avec oracle, mot manquant  
Concepts — oracles, borne, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 38)

## Questions et réponses

**Peut-on échanger deux degrés de calculabilité en conservant toutes les comparaisons entre degrés ?** Une bijection qui respecte les comparaisons dans les deux sens fixe chaque degré. La preuve récupère un réel à partir de données transformées, puis applique la comparaison obtenue aussi à la bijection inverse.

**Quelles symétries subsistent si l’on oublie tout des degrés de Turing sauf l’ordre ?** Le manuscrit montre que l’identité est le seul automorphisme de l’ordre complet des degrés. Chaque degré est donc fixé séparément.

**Un algorithme de CYC-0013 peut-il détecter une suppression sur un mot jamais interrogé ?** À réponses identiques sur tout le chemin des requêtes, une exécution déterministe garde son chemin et sa sortie. L’omission d’un mot non lu fournit une paire d’oracles indiscernables sur cette exécution.

## En mots simples

Un degré regroupe des problèmes pour lesquels les réponses de chacun suffisent à calculer celles des autres. On ne garde que les comparaisons entre ces degrés. Pour savoir si deux degrés peuvent changer de place, on retrouve un nombre à partir d’une suite de choix entre deux pas. Le même argument appliqué au renommage et à son inverse oblige chacun des degrés à garder sa place.

## Ce qui a débloqué

- **Familles** — logique, invariants
- **Sphère de départ** — logique et preuve
- **Transformation** — Représenter un automorphisme par une fonction sur les réels et récupérer un irrationnel par la fréquence de choix binaires.
- **Sphère d’accueil** — analyse
- **Outil** — Approcher le réel par la fréquence des pas, avec une erreur qui décroît explicitement — ancrage : « En sommant les pas, leur fréquence $A_N=N^{-1}\sum_{n<N}r_n$ approche $t$ avec $|t-A_N|<1/(N\delta)$ pour tout $N\ge1$. »
- **Hypothèse qui rend l’outil applicable** — Des fibres dénombrables et la possibilité de calculer la valeur sur une somme à partir des deux images — ancrage : « Chaque suite a au plus une infinité dénombrable d’antécédents et, pour tous réels $x,y$, les deux oracles $F(x),F(y)$ permettent de calculer $F(x+y)$ »
- **Forme d’obstacle levé** — Montrer que conserver l’ordre entier impose de fixer les degrés un à un — ancrage : « Dans l’unique manuscrit de la famille, OpenAI démontre dans ZFC que toute bijection de l’ensemble des degrés qui préserve l’ordre dans les deux sens fixe chaque degré. »
- **Ce que l’outil ne donne pas** — La récupération repose sur des suites infinies et sur une loi d’addition.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages de preuve qui y renvoient, dans la révision du dépôt citée ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| B. Kjos-Hanssen, *Permutations of the integers induce only the trivial automorphism of the Turing degrees* | 2018 | Stratégie de récupération d’un paramètre et passage à l’automorphisme inverse, adaptés à la catégorie. (M1, réf. 3) | à verser |
| A. Kumar et S. Shelah, *Large Turing independent sets* | 2023 | Évitement relatif d’un cône sur un ensemble comagre de couples. (M1, réf. 4) | à verser |
| D. Marker, *Descriptive Set Theory* | 2002 | Critère du graphe borélien pour la fonction représentant l’automorphisme. (M1, réf. 6) | à verser |
| T. A. Slaman, *Global properties of the Turing degrees and the Turing jump* | 2008 | Version publiée des résultats de représentation et de borélianité. (M1, réf. 10) | à verser |
| T. A. Slaman et W. H. Woodin, *Definability in Degree Structures* | 2005 | Représentation valable sur toutes les entrées et équivalence utilisée pour le corollaire de bi-interprétabilité. (M1, réf. 11) | à verser |

## Ce que démontre le manuscrit

Deux ensembles d’entiers ont le même **degré de Turing** si chacun permet de calculer les réponses aux questions d’appartenance à l’autre. Écrire $A\le_T B$ signifie qu’un programme qui peut interroger $B$ décide l’appartenance à $A$. Peut-on renommer tous les degrés en conservant exactement ces comparaisons ? Dans l’unique manuscrit de la famille, OpenAI démontre dans ZFC que toute bijection de l’ensemble des degrés qui préserve l’ordre dans les deux sens fixe chaque degré. La bijection peut être arbitraire, sans hypothèse de définissabilité. Les objets d’entrée sont ici des ensembles d’entiers potentiellement infinis. Le résultat porte sur la calculabilité, sans budget de temps en fonction d’une taille d’instance [M1, p. 1, théorème 1.1]. [M1, *Rigidity of the Turing degrees*, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Rigidity-of-the-Turing-degrees-September-24-2026/paper.pdf)

**Comment récupérer un réel.** Le manuscrit emprunte à Slaman et Woodin une représentation valable sur *toutes* les entrées pour chaque automorphisme [M1, p. 5, théorème 3.1]. Il en tire une fonction borélienne $F$ des réels vers les suites de bits. Chaque suite a au plus une infinité dénombrable d’antécédents et, pour tous réels $x,y$, les deux oracles $F(x),F(y)$ permettent de calculer $F(x+y)$ [M1, p. 5, lemme 3.2]. Pour toute fonction satisfaisant ces conditions et tout irrationnel $t\in(0,1)$, il existe un ensemble comagre de couples $(u,v)$ tel que, pour chacun d’eux, il existe un rationnel $0<\delta<1$ vérifiant

$$
C(t)\le_T F(u)\oplus F(u-v)\oplus F(v-u+\delta t)\oplus F(v-u+\delta(t-1)).
$$

Ici $C(t)$ dit quels rationnels sont strictement inférieurs à $t$, et $\oplus$ donne accès aux quatre suites. « Comagre » signifie que les exceptions sont contenues dans une union dénombrable d’ensembles dont l’adhérence est d’intérieur vide. Le rationnel et le programme peuvent dépendre de $t,u,v$ [M1, p. 6, proposition 4.1 et p. 8, remarque 4.2].

À partir de $s_0=0$, un bit $r_n$ choisit entre deux pas selon $s_{n+1}=s_n+\delta(t-r_n)$. Près de chaque extrémité d’un intervalle contenu dans $(-1,1)$, le bit impose un pas vers l’intérieur. Les quatre oracles permettent de calculer les choix successifs. En sommant les pas, leur fréquence $A_N=N^{-1}\sum_{n<N}r_n$ approche $t$ avec $|t-A_N|<1/(N\delta)$ pour tout $N\ge1$. Pour comparer un rationnel à $t$, on attend qu’il sorte de l’intervalle d’erreur. L’irrationalité assure l’arrêt [M1, p. 7, (4.7) et p. 8, figure 1 et (4.9)]. Le lemme d’évitement par catégorie permet ensuite d’éliminer les deux oracles auxiliaires pour obtenir $\pi^{-1}(a)\le_T a$ pour tout degré $a$. La même inégalité pour l’automorphisme inverse donne $\pi(a)\le_T a$, tandis qu’appliquer $\pi$ à la première donne $a\le_T\pi(a)$. L’antisymétrie conclut. Une équivalence antérieure de Slaman et Woodin en déduit la bi-interprétabilité sans paramètres avec l’arithmétique complète du second ordre [M1, p. 4, lemme 2.3 et p. 9, (5.2) et corollaire 5.1].

## Ce que cette preuve apporte au cycle du mot manquant

**Fait du laboratoire.** Dans CYC-0013, un modèle connu $T$ sur $k\ge4$ bits de bord autorise tous les mots sur une valeur de la garde et impose une parité sur l’autre. Le cycle distingue le support intact d’un support amputé d’un seul mot. Quand les clauses sont fournies, il construit un diagramme du support projeté et cherche un chemin de désaccord. Quand chaque requête dit seulement si *un* mot se prolonge, le cycle établit déjà une borne de $3\cdot2^{k-2}$ requêtes distinctes sur l’entrée intacte pour tout algorithme déterministe exact. [Démonstration de CYC-0013, « Limite de l’observation mot par mot »](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

**Inférence de transfert.** Une étape de la preuve du lemme 2.3 se transporte exactement. Une exécution déterministe qui s’arrête après un nombre fini de questions conserve son chemin et sa sortie sur tout oracle donnant les mêmes réponses à ces questions. Le manuscrit l’applique à des réponses de coupures rationnelles compatibles sur un rectangle ouvert [M1, p. 5, preuve du lemme 2.3]. Dans le cycle, les coordonnées interrogées sont les mots du bord. S’il reste un mot $w$ admis et jamais interrogé, $T$ et $T\setminus\{w\}$ donnent les mêmes réponses jusqu’à l’arrêt, même si la question suivante dépend des réponses précédentes. Il faut donc couvrir la branche libre et la branche de parité, soit $2^{k-1}+2^{k-2}$ mots. Ce transfert retrouve la borne du cycle. La méthode de récupération par quatre valeurs demanderait, elle, quatre suites infinies obéissant à la loi d’addition de $F$. Les requêtes de prolongeabilité du cycle renvoient chacune un seul bit. Le manuscrit ne fournit ainsi ni accélération du détecteur sur clauses ni borne pour SAT général.

**Contrôle fini.** J’ai énuméré les 16 mots à quatre bits, avec parité paire quand la garde vaut zéro. Huit mots sont admis dans la branche libre et quatre dans l’autre. Pour chacun des douze retraits possibles, j’ai comparé les deux tables sur les quinze autres mots. Elles coïncident à chaque fois et diffèrent au mot retiré. La nécessité d’interroger chacun des douze mots autorisés se voit donc dès cette taille.

## Vérifications et verdict

J’ai lu les dix pages du texte paginé et vérifié sur les rendus PDF à 200 ppp des pages 1 et 5 à 9 les quantificateurs, les quatre arguments, les signes des deux pas et le sens des réductions. La contre-lecture a distingué l’existence du programme pour chaque couple d’un choix uniforme de programme. L’index officiel mentionne la déclaration Lean « OAI.TuringRigidity.ManuscriptMain.rigidity ». Cette lecture n’a contrôlé ni journal de compilation tiers ni compilation locale, et le théorème de représentation emprunté n’a pas été audité à sa source. La contre-lecture et le test fini ont été effectués par le même lecteur. [Index Lean à la révision examinée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

**Verdict.** L’argument sur les réponses déjà lues justifie la borne de CYC-0013 dans le modèle des requêtes mot par mot. La rigidité des degrés n’apporte pas de conclusion sur le coût des algorithmes qui disposent des clauses.

## Liens Obsidian

- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-241/README.md`](../../../fiches/openai-math-241/README.md)
