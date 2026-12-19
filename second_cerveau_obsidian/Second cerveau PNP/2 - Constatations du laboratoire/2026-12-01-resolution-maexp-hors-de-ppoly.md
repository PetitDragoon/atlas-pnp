---
aliases:
  - "Résolution · Peut-on prouver qu’une classe à temps exponentiel n’a pas de petits circuits par un argument qui échoue dans certains mondes à oracle ?"
origine: "laboratoire"
releve: "2026-12-01"
source: "fiches/2026-12-01-resolution-maexp-hors-de-ppoly.md"
---

# Résolution · Peut-on prouver qu’une classe à temps exponentiel n’a pas de petits circuits par un argument qui échoue dans certains mondes à oracle ?

Statut — Résultat publié (Buhrman, Fortnow et Thierauf, 1998). Énoncé, preuve et statut face aux barrières lus dans Aaronson et Wigderson (section 1, théorème 3.17) par extraction de texte, le 1er décembre 2026 ; l’article de 1998 n’a pas été lu.  
Relevé — 2026-12-01  
Mots-clés — MA_EXP, P/poly, borne inférieure de circuits, arithmétisation, diagonalisation, théorème de Kannan, théorème de Toda, effondrement à la Karp–Lipton, non relativisant, non naturel, algébrisation, contradiction, combiner deux techniques qui échappent chacune à une barrière  
Concepts — transfert, borne, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 2)

## Questions et réponses
**Comment prouver qu’une classe de problèmes à temps exponentiel n’a pas de petits circuits, par un argument qui échappe à la fois aux mondes à oracle et à l’argument des fonctions pseudo-aléatoires ?** En combinant deux techniques qui échappent chacune à une barrière. Si la classe avait de petits circuits, une conséquence algébrique des preuves interactives ferait s’effondrer des classes bien plus grandes dans cette classe. Or un argument de diagonalisation classique montre que ces grandes classes n’ont pas de petits circuits : contradiction.

**Que démontrent Buhrman, Fortnow et Thierauf, et comment Aaronson et Wigderson situent-ils ce résultat ?** Que MA_EXP, l’analogue en temps exponentiel de MA, n’est pas dans P/poly, et qu’il existe un oracle relativement auquel il y est : le résultat ne relativise pas. Aaronson et Wigderson le présentent comme la première borne de circuits qui « évite les deux barrières », par la combinaison de l’arithmétisation et de la diagonalisation, puis montrent qu’il algébrise (théorème 3.17).

**Pourquoi la méthode ne descend-elle pas jusqu’à NP ?** Parce qu’elle algébrise : selon Aaronson et Wigderson, NEXP contre P/poly et P contre NP exigent des techniques non algébrisantes. L’algébrisation expliquerait, selon eux, pourquoi on a des bornes superlinéaires pour PromiseMA et pas pour NP.

## En mots simples

On veut montrer qu’une famille de problèmes très coûteux ne peut pas être résolue par de petits circuits. Chacune des deux barrières classiques arrête une partie des méthodes connues : les unes valent dans tous les mondes imaginaires, les autres reposent sur une propriété que trop de fonctions possèdent. L’argument combine une méthode de chaque sorte. Une hypothèse de petits circuits ferait, par des preuves interactives, entrer des classes beaucoup plus grandes dans la famille étudiée. Or un vieil argument par l’absurde montre que ces grandes classes n’ont pas de petits circuits, ce qui contredit l’hypothèse.

## Ce qui a débloqué

- **Familles** — algébrisation, contradiction
- **Sphère de départ** — complexité et algorithmes (bornes inférieures de circuits)
- **Transformation** — faire passer l’hypothèse « petits circuits » par une conséquence algébrique des preuves interactives (arithmétisation), puis la confronter à un résultat de diagonalisation
- **Sphère d’accueil** — algèbre (arithmétisation des preuves interactives), logique et preuve (diagonalisation de Kannan)
- **Outil** — théorème 3.5 d’Aaronson et Wigderson, qui donne P^#P ⊆ MA sous l’hypothèse PP ⊂ P/poly ; théorème de Toda ; rembourrage ; théorème de Kannan Σ₂^EXP ⊄ P/poly — ancrage : « Par le théorème de Toda, Σ₂^P ⊆ MA ; par rembourrage, Σ₂^EXP ⊆ MA_EXP. »
- **Hypothèse qui rend l’outil applicable** — la classe visée est assez grande pour contenir, après effondrement, une classe que la diagonalisation sait séparer de P/poly — ancrage : « Si la classe avait de petits circuits, une conséquence algébrique des preuves interactives ferait s’effondrer des classes bien plus grandes dans cette classe. »
- **Forme d’obstacle levé** — il fallait une borne de circuits que n’arrêtent ni les mondes à oracle ni l’argument des fonctions pseudo-aléatoires, alors que chaque technique connue tombait sous l’une des deux barrières — ancrage : « Comment prouver qu’une classe de problèmes à temps exponentiel n’a pas de petits circuits, par un argument qui échappe à la fois aux mondes à oracle et à l’argument des fonctions pseudo-aléatoires ? »
- **Ce que l’outil ne donne pas** — une borne pour NEXP, et encore moins pour NP : l’argument algébrise
- **Rapport aux barrières** — relativisation : échappe (Buhrman, Fortnow et Thierauf, oracle A avec MA_EXP^A ⊂ P^A/poly, rapporté par Aaronson et Wigderson, section 1 ; démontré) ; preuves naturelles : échappe (Aaronson et Wigderson, section 1 : la diagonalisation est « inherently non-naturalizing » et ces bornes « evade both barriers » ; affirmé par les auteurs) ; algébrisation : soumis (Aaronson et Wigderson, théorème 3.17 ; démontré)

## Comment la preuve marche

Preuve du théorème 3.17 d’Aaronson et Wigderson, valable aussi dans le cas non relativisé :

1. Supposons MA_EXP ⊂ P/poly. Alors PP ⊂ P/poly.
2. Par le théorème 3.5, P^#P ⊆ MA.
3. Par le théorème de Toda, Σ₂^P ⊆ MA ; par rembourrage, Σ₂^EXP ⊆ MA_EXP.
4. Le théorème de Kannan donne Σ₂^EXP ⊄ P/poly, donc MA_EXP ⊄ P/poly : contradiction avec l’hypothèse.

Selon Aaronson et Wigderson, la même idée donne PP ⊄ SIZE(n^k) pour tout k fixé (Vinodchandran, théorème 3.16) et PromiseMA ⊄ SIZE(n^k) (Santhanam, théorème 3.18), qui algébrisent aussi.

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les §§ 2 à 4 de l’article de 1998, puis la bibliographie et les démonstrations des théorèmes 3.4, 3.5 et 3.17 d’Aaronson et Wigderson. Le § 4 de l’article de 1998 construit l’oracle séparément. [Buhrman, Fortnow et Thierauf](https://doi.org/10.1109/CCC.1998.694585) · [Aaronson et Wigderson](https://www.scottaaronson.com/papers/alg.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Babai et Moran, *Arthur-Merlin games* | 1988 | Le modèle du § 2 de Buhrman, Fortnow et Thierauf fixe l’ordre des opérations. Le prouveur envoie un témoin avant les tirages du vérificateur. Le passage au temps exponentiel définit la classe étudiée. | à verser |
| Kannan, *Circuit-size lower bounds and non-reducibility to sparse sets* | 1982 | Fournit dans les deux preuves la classe du deuxième niveau exponentiel qui contient un langage sans circuits de taille polynomiale. C’est la contradiction finale. | à verser |
| Babai, Fortnow, Nisan et Wigderson, *BPP has subexponential time simulations unless EXPTIME has publishable proofs* | 1993 | Dans la preuve de 1998, de petits circuits pour EXP entraîneraient EXP = MA. Le lemme 3.3 transporte ensuite l’inclusion par allongement des entrées. | à verser |
| Lund, Fortnow, Karloff et Nisan, *Algebraic methods for interactive proof systems* | 1992 | Dans la seconde preuve, le théorème 3.5 reprend l’autocorrection du comptage. Un circuit proposé sert de prouveur et le vérificateur en contrôle les réponses. | [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation\|Résolution sur les preuves interactives]] |
| Toda, *PP is as hard as the polynomial-time hierarchy* | 1991 | Dans le théorème 3.17, le comptage simule le deuxième niveau de la hiérarchie polynomiale. L’allongement des entrées transporte alors l’inclusion au temps exponentiel. | à verser |

## Ce qui avait échoué avant

- Jusqu’à la fin des années 1990, selon Aaronson et Wigderson, toute borne de circuits connue tombait sous la relativisation ou sous les preuves naturelles.
- La diagonalisation seule échappe aux preuves naturelles (elle vise une propriété précise, la capacité de simuler une classe de machines), mais elle relativise.
- L’arithmétisation seule échappe à la relativisation, mais ne donne pas de borne inférieure.

## Sources

- S. Aaronson et A. Wigderson, « Algebrization: A New Barrier in Complexity Theory », ECCC TR08-005, résumé, section 1 et théorèmes 3.5, 3.16, 3.17, 3.18 `[lu]` (extraction de texte).
- H. Buhrman, L. Fortnow et T. Thierauf, « Nonrelativizing Separations », CCC 1998 `[résumé seulement]`, par Aaronson et Wigderson.
- Carte de la revue : [transformations et barrières](../../../laboratoire/02_LITERATURE/transformations-et-barrieres/2026-12-01-carte.md), argument 3 ; méthode voisine : [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|IP = PSPACE par l’arithmétisation]].

## Autres questions

**Comment montrer qu’il existe un problème vérifiable en temps exponentiel pour lequel toute famille de circuits de taille polynomiale donne parfois une réponse fausse ?** Si tous les problèmes de la classe admettaient de petits circuits, le comptage permettrait à un vérificateur probabiliste muni d’un témoin de vérifier en temps polynomial les problèmes du deuxième niveau de la hiérarchie. En allongeant les entrées, on obtiendrait la même inclusion en temps exponentiel. La classe contiendrait alors des problèmes qui exigent déjà de grands circuits.

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|Résolution · Un vérificateur rapide peut-il se laisser convaincre de tout ce que calcule l’espace polynomial ?]] (s’appuie sur l’arithmétisation des preuves interactives de)
- éclaire : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (illustre une borne de circuits qui évite la barrière de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-01-resolution-maexp-hors-de-ppoly.md`](../../../fiches/2026-12-01-resolution-maexp-hors-de-ppoly.md)
