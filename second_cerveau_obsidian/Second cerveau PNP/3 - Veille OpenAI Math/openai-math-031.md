---
aliases:
  - "Famille 031 · Retrouver un plongement de corps à partir des symétries de Galois"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-031/README.md"
---

# Famille 031 · Retrouver un plongement de corps à partir des symétries de Galois

Statut — Aucun appui établi pour la conclusion du cycle P/NP 32.  
Relevé — 2026-11-28  
Mots-clés — conjecture d’Uchida, groupe de Galois, caractère cyclotomique, détection par Frobenius, cercle de lampes  
Concepts — transfert, decision, comptage
Repasse — 2026-12-02, GPT (repasse complète, lot 18)

## Questions et réponses

**Quand une application entre deux groupes de symétries détermine-t-elle une unique inclusion de corps en sens inverse ?** Pour les extensions galoisiennes de corps de nombres considérées, le manuscrit suppose que les deux corps supérieurs n’admettent aucune extension abélienne non triviale. Si l’application est continue et d’image ouverte, sa compatibilité avec l’action sur les racines de l’unité donne le plongement.

**Quelles observations locales permettent de reconnaître un caractère galoisien nul ?** Pour un caractère continu considéré à valeurs dans ℚℓ, l’annulation sur les Frobenius d’une infinité de places de degré résiduel absolu un, hors de ℓ, impose l’annulation globale.

**Les observations par paires des clauses ont-elles la même propriété de séparation ?** Au cycle 32, deux instances de verdicts opposés donnent les mêmes observations étiquetées jusqu’aux paires. Leurs données ne peuvent donc pas fournir directement des évaluations séparant les deux verdicts.

## En mots simples

On connaît une application entre deux groupes de symétries et on veut retrouver une inclusion entre les corps sur lesquels ils agissent. Cette inclusion doit aller en sens inverse de l’application donnée. Les observations faites en certaines places permettent de reconnaître un caractère qui est nul partout. En les combinant et en comparant des quotients finis, la preuve détermine comment les symétries agissent sur les racines de l’unité. Cette information suffit pour retrouver l’inclusion cherchée.

## Ce qui a débloqué

- **Familles** — local-global, réduction
- **Sphère de départ** — algèbre
- **Sphère d’accueil** — théorie des nombres
- **Outil** — Appliquer le critère cyclotomique de Hoshi après comparaison sur les quotients finis. — ancrage : « Cette compatibilité donne l’existence du plongement par le critère de Hoshi. »
- **Hypothèse qui rend l’outil applicable** — L’homomorphisme est continu et d’image ouverte entre les groupes des extensions décrites dans l’énoncé. — ancrage : « Pour tout homomorphisme continu $\alpha:G_1\to G_2$ dont l’image est ouverte, il existe un unique plongement $j:E_2\hookrightarrow E_1$ tel que $g\circ j=j\circ\alpha(g)$ pour tout $g\in G_1$. »
- **Forme d’obstacle levé** — Retrouver l’action sur les racines de l’unité au moyen des comparaisons finies. — ancrage : « En comparant ensuite les applications sur tous les quotients finis pertinents, la preuve retrouve leur action sur les racines de l’unité. »
- **Ce que l’outil ne donne pas** — Le théorème reconstruit le plongement sans spécifier son calcul à partir de données finies.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat du manuscrit

Un groupe de Galois décrit les symétries d’un corps qui fixent son corps de base. La conjecture d’Uchida demande si une application entre deux tels groupes suffit à retrouver une inclusion de corps en sens inverse. M1, l’unique manuscrit de la famille, donne une réponse affirmative sous des hypothèses précises. Pour deux corps de nombres $F_1,F_2$, on prend des extensions galoisiennes $E_i/F_i$, éventuellement infinies, telles que chaque $E_i$ n’admette aucune extension algébrique abélienne non triviale. On écrit $G_i=\operatorname{Gal}(E_i/F_i)$. Pour tout homomorphisme continu $\alpha:G_1\to G_2$ dont l’image est ouverte, il existe un unique plongement $j:E_2\hookrightarrow E_1$ tel que $g\circ j=j\circ\alpha(g)$ pour tout $g\in G_1$. Le noyau de $\alpha$ est arbitraire. L’énoncé ne spécifie ni codage fini de $\alpha$ ni coût de calcul de $j$. [M1, p. 1, théorème 1.1 et p. 3, conventions]. [Manuscrit du 5 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Open-Homomorphisms-of-Global-Solvably-Closed-Galois-Groups-October-5-2026/open-homomorphisms-solvably-closed-galois-groups.pdf)

La preuve utilise des observations locales qui distinguent des caractères, c’est-à-dire ici des homomorphismes continus du groupe de Galois absolu d’un corps de nombres $M$ vers le groupe additif $\mathbf Q_\ell$, pour un nombre premier $\ell$. Si un caractère vaut zéro sur les éléments de Frobenius d’une infinité de places premières de $M$ de degré résiduel absolu un, toutes hors de $\ell$, il est nul partout [M1, p. 8, proposition 3.2(i)]. Une autre étape borne uniformément, pour les premiers auxiliaires de la classe précisée au théorème 4.4, le nombre de places de $\mathbf Q(i)$ manquées par la correspondance locale. Ce nombre vaut au plus $2[K:\mathbf Q]+2$, où $K$ est le corps source fixé à cette étape [M1, p. 15–19, théorème 4.4 et proposition 5.3]. En comparant ensuite les applications sur tous les quotients finis pertinents, la preuve retrouve leur action sur les racines de l’unité. Cette compatibilité donne l’existence du plongement par le critère de Hoshi. L’unicité était déjà due à Uchida [M1, p. 5, théorème 2.5 et p. 20–22, proposition 6.1 et conclusion].

## Comparaison avec les observations du cycle 32

Le laboratoire pose lui aussi une question de détermination. Sur un cercle de six lampes dont l’ordre est connu, huit règles supplémentaires excluent chacune certains mots binaires. Connaissant le nombre de mots exclus par chaque règle et par chaque paire, peut-on décider s’il reste un mot admis ? J’ai repris les deux instances du cycle et énuméré les $2^6=64$ mots. Vingt respectent la contrainte du cercle qui interdit trois bits consécutifs égaux, y compris à la jonction. Les huit comptes individuels et les vingt-huit comptes de paires coïncident d’une instance à l’autre. Leurs sommes respectives sont 29 et 10. Seul le trio des règles 6, 7 et 8 peut contribuer à l’ordre trois, et aucun mot ne viole quatre règles. [Démonstration du cycle 32, § 3–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

| Instance | Mots exclus en commun par les règles 6, 7 et 8 | Mots admis après les huit règles |
|---|---:|---|
| U | 1 | $20-29+10-1=0$ |
| S | 0 | $20-29+10-0=1$, le mot `001001` |

**Inférence de transfert.** Dans les deux travaux, on demande quelles observations distinguent deux objets. Chez Uchida et dans M1, la structure arithmétique contraint les valeurs observables. Dans le cycle, deux instances de verdicts opposés ont exactement les mêmes observations jusqu’aux paires. Pour appliquer la proposition 3.2(i), il faudrait construire à partir des clauses des caractères dont les évaluations distinguent les verdicts, puis borner le coût de cette construction et de ces évaluations. M1 ne fournit aucune de ces traductions. **Verdict — Le test sur les lampes confirme la limite des observations par paires. Le théorème d’Uchida ne renforce pas cette conclusion et ne tranche pas P contre NP.** [Rapport du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Portée des contrôles.** Lecture ciblée du texte paginé et contre-lecture des hypothèses, du sens des flèches et de la borne sur les exceptions dans le PDF de 23 pages. Les pages 1, 8, 18 et 22 ont été relues en image à 200 ppp. L’énumération locale reproduit les deux verdicts du témoin. L’index Lean fourni pour la révision du corpus ne contient pas d’entrée repérée pour M1. Aucune compilation Lean ni vérification indépendante de la preuve arithmétique n’a été effectuée pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 22–23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Open-Homomorphisms-of-Global-Solvably-Closed-Galois-Groups-October-5-2026/open-homomorphisms-solvably-closed-galois-groups.pdf#page=22).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Bass, *Generators and relations for cyclotomic units* | 1966 | M1 [1], p. 10, 18. Décrit le caractère du module des unités et des unités hors d’un ensemble fini pour borner une multiplicité. | à verser |
| Dasgupta, *Ranks of matrices of logarithms of algebraic numbers. I: The theorems of Baker and Waldschmidt–Masser* | 2023 | M1 [2], p. 6. Présente les bornes par déterminants d’interpolation du rang des matrices de logarithmes. | à verser |
| Hoshi, *Homomorphisms of global solvably closed Galois groups compatible with cyclotomic characters* | 2025 | M1 [3], p. 5, 22. Ramène l’existence du plongement à la compatibilité des caractères cyclotomiques. | à verser |
| Laurent, *Sur quelques résultats récents de transcendance* | 1991 | M1 [5], p. 6. Fournit la méthode des déterminants d’interpolation utilisée pour la borne de rang. | à verser |
| Masser, *On polynomials and exponential polynomials in several complex variables* | 1981 | M1 [7], p. 6. Donne avec Waldschmidt le théorème de rang dont relève le lemme logarithmique. | à verser |
| Neukirch, *Algebraic Number Theory* | 1999 | M1 [11], p. 17. Situe l’identification cohomologique des classes de Kummer non ramifiées utilisée pour contrôler les places manquées. | à verser |
| Uchida, *Isomorphisms of Galois groups of solvably closed Galois extensions* | 1979 | M1 [14], p. 4, 12. Donne le théorème d’isomorphisme pour le centralisateur et la construction d’extensions auxiliaires à module régulier. | à verser |
| Uchida, *Homomorphisms of Galois groups of solvably closed Galois extensions* | 1981 | M1 [15], p. 4–5, 18. Fournit la trichotomie locale, la finitude des places manquées et l’unicité du plongement. | à verser |
| Waldschmidt, *Transcendance et exponentielles en plusieurs variables* | 1981 | M1 [16], p. 6. Fournit avec Masser la borne de rang pour les logarithmes en plusieurs variables. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-031/README.md`](../../../fiches/openai-math-031/README.md)
