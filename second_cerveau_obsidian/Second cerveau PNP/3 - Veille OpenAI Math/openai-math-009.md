---
aliases:
  - "Famille 009 · Retrouver un corps à partir de ses produits ou de ses commutateurs"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-009/README.md"
---

# Famille 009 · Retrouver un corps à partir de ses produits ou de ses commutateurs

Statut — Lecture ciblée de trois manuscrits · aucun appui établi pour les détecteurs P/NP  
Relevé — 2026-11-28  
Mots-clés — corps de fonctions, K-théorie de Milnor, Galois, Frobenius, invariant, cercle de lampes  
Concepts — transfert, modele, verification, comptage
Repasse — 2026-12-02, GPT (repasse complète, lot 16)

## Questions et réponses

**Quand les relations entre paires d’éléments suffisent-elles à retrouver l’addition et la multiplication d’un corps ?** Les théorèmes supposent connu le noyau entier du produit entre les classes de degré un, ou le crochet sur toutes les paires dans la version par les groupes. En caractéristique égale au premier des coefficients, une correction scalaire commune permet de retrouver les droites projectives et le corps lui-même. Hors de la caractéristique, la conclusion porte sur les clôtures parfaites.

**Quelles données de Milnor le théorème de reconstruction d’un corps utilise-t-il ?** M1 part des groupes de degrés un et deux modulo un premier distinct des caractéristiques et du produit bilinéaire entier. Le corps de fonctions sur des constantes algébriquement closes a degré de transcendance au moins deux.

**Les produits scalaires entre tous les vecteurs de violations déterminent-ils le verdict du cercle ?** Les deux cercles examinés donnent les mêmes produits pour leurs huit vecteurs étiquetés sur vingt mots et pourtant leurs verdicts diffèrent. Ces observations par paires laissent une ambiguïté.

## En mots simples

On a oublié comment additionner les éléments d’un corps, mais on a conservé certaines relations entre paires. Pour retrouver les opérations, il faut savoir quelles paires et quelles combinaisons donnent zéro. Dans l’un des cas, cette information permet de reconnaître des droites. Leurs incidences restituent l’addition. Selon le choix du premier, on retrouve le corps lui-même ou sa clôture parfaite.

## Ce qui a débloqué

- **Familles** — invariants, géométrisation
- **Sphère de départ** — algèbre
- **Transformation** — Reconnaître des données géométriques dans les relations bilinéaires, puis reconstruire les opérations du corps.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Reconnaître les droites projectives après correction scalaire dans M2. — ancrage : « La preuve retrouve les droites projectives sur le sous-corps des puissances $p$-ièmes après une correction scalaire commune. »
- **Hypothèse qui rend l’outil applicable** — L’isomorphisme doit préserver le noyau entier du produit. — ancrage : « Le théorème porte sur tout isomorphisme linéaire du degré un qui transporte exactement le noyau du produit sur celui de l’autre corps. »
- **Forme d’obstacle levé** — Retrouver les opérations du corps à partir des seules relations conservées. — ancrage : « Peut-on retrouver l’addition et la multiplication d’un corps de fonctions quand on ne connaît que certaines relations entre ses éléments ou entre ses symétries ? »
- **Ce que l’outil ne donne pas** — Les comparaisons de structures potentiellement infinies ne fixent aucun coût de calcul sur une entrée finie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Peut-on retrouver l’addition et la multiplication d’un corps de fonctions quand on ne connaît que certaines relations entre ses éléments ou entre ses symétries ? Les trois manuscrits répondent pour des corps engendrés par un nombre fini d’éléments sur un corps de constantes algébriquement clos. Chacun exige au moins deux éléments algébriquement indépendants sur les constantes. La question du laboratoire est de savoir si les observations de ses détecteurs suffisent, elles aussi, à retrouver un objet caché ou à décider si une formule a une solution.

## Ce que reconstruisent les manuscrits

**M1 · K-théorie hors de la caractéristique.** Fixons un nombre premier $\ell$ différent des caractéristiques des deux corps $K$ et $L$. Pour chaque corps $F$, on connaît les groupes de Milnor de degrés un et deux modulo $\ell$, ainsi que leur produit bilinéaire **complet**. Le degré un représente les éléments non nuls à multiplication près par une puissance $\ell$-ième. Dans le produit, toutes les paires $x,1-x$ pour $x\ne 0,1$ donnent zéro. Le théorème porte sur tout isomorphisme linéaire du degré un qui transporte exactement le noyau du produit sur celui de l’autre corps. À un facteur global de $\mathbb F_\ell^\times$ près, il provient d’un isomorphisme des clôtures parfaites qui transporte les constantes. Cet isomorphisme est unique à composition près par une puissance entière du Frobenius en caractéristique positive, et unique en caractéristique zéro. L’existence de l’isomorphisme compatible force même l’égalité des caractéristiques et des degrés de transcendance. [M1, p. 2, théorème 1.1 et formule (1.1)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Reconstruction-of-Function-Fields-from-Mod-ell-Milnor-K-Theory-October-5-2026/mod-ell-bogomolov-pop.pdf)

**M2 · K-théorie dans la caractéristique.** Les deux corps sont cette fois de même caractéristique première $p$ et les groupes sont pris modulo $p$. Sous la même condition sur le noyau du produit, chaque classe d’isomorphismes compatibles modulo $\mathbb F_p^\times$ provient d’un **unique** isomorphisme $K\to L$ transportant les constantes. Le résultat porte sur les corps eux-mêmes. La preuve retrouve les droites projectives sur le sous-corps des puissances $p$-ièmes après une correction scalaire commune. La distinction avec M1 se lit dans l’action du Frobenius en degré un. L’endomorphisme $x\mapsto x^p$ envoie toute classe sur la classe nulle. [M2, p. 1, théorème 1.1, et p. 10, preuve et remarque 5.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Reconstruction-from-Milnor-K-theory-modulo-the-characteristic-October-5-2026/paper.pdf)

**M3 · Groupes de Galois.** Pour tout premier $\ell$ différent des caractéristiques, on conserve le plus grand quotient pro-$\ell$ du groupe de Galois absolu dans lequel les commutateurs sont centraux. Son abélianisé porte ainsi un crochet à valeurs dans le noyau central. Tout isomorphisme continu des abélianisés, de $L$ vers $K$, compatible avec ce crochet sur **toutes** les paires, provient à une unité globale de $\mathbb Z_\ell^\times$ près d’un isomorphisme des clôtures parfaites, de $K$ vers $L$, transportant les constantes. L’ambiguïté sur les corps est celle de M1. Les valuations et les sous-corps de courbes utilisés dans la preuve sont retrouvés à partir de cette donnée. [M3, p. 2, théorème 1.1, et p. 24, preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Bogomolov-Pop-reconstruction-theorem-September-23-2026/paper.pdf)

## Le test sur les six lampes du laboratoire

**Fait du laboratoire.** CYC-0032 fournit deux cercles ordonnés de six lampes. Leurs huit règles supplémentaires ont les mêmes nombres de violations individuelles et les mêmes nombres de violations communes pour chacune des 28 paires. J’ai repris les clauses du banc et énuméré les 64 mots binaires. Vingt respectent le cercle de base. Sur ces vingt mots, la somme des huit comptes vaut 29 et celle des 28 recouvrements vaut 10 dans les deux fichiers. Seul le trio de règles 6, 7, 8 peut échouer simultanément. Son intersection contient un mot dans le premier fichier et zéro dans le second. Le nombre de solutions vaut donc $20-29+10-1=0$ puis $20-29+10-0=1$. Le mot qui survit est 001001. [Clauses du banc](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py) · [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Fiche du témoin]]

**Inférence de transfert.** Le rapprochement a un objet mathématique précis. Si l’on représente chaque règle par son vecteur de violations sur les vingt mots, les observations du détecteur sont les produits scalaires de ces huit vecteurs. Même étiquetés, tous ces produits sont identiques pour les deux verdicts. M1 et M2 exigent le produit de Milnor complet sur un espace issu d’un corps. M3 exige le crochet continu d’un groupe de Galois. Aucun des trois manuscrits ne donne de construction qui transforme les observations du cercle en une telle donnée tout en préservant le verdict. Le témoin exclut toute construction qui aurait pour seule entrée ces 36 comptes. Compter le trio décisif est une opération déjà justifiée par l’inclusion-exclusion sous la condition vérifiée sur ce cercle. [Bilan CYC-0032](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Verdict —** Aucun appui établi pour une nouvelle opération de détection P/NP, y compris sur ces deux cercles. Un transfert à partir d’une description plus riche demanderait un encodage fidèle, une procédure de lecture du verdict et un coût borné en fonction de la taille du fichier de clauses. Les trois théorèmes classent des isomorphismes de structures potentiellement infinies, sans fixer de taille binaire d’entrée ni de borne de temps pour ce calcul.

**Contrôles.** Lecture des trois énoncés dans le texte paginé et sur les pages PDF rendues à 200 ppp (M1 p. 2, M2 p. 1, M3 p. 2). Contre-lecture des conclusions des preuves (M1 p. 35, M2 p. 10, M3 p. 24–25), avec contrôle du sens des flèches, du seuil inclusif et des ambiguïtés. L’énumération ci-dessus contrôle les deux instances. L’index de formalisation de la révision ne répertorie aucun des trois titres. La présente lecture ciblée n’inclut ni compilation Lean locale ni audit indépendant des démonstrations.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui appellent les travaux. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Reconstruction-of-Function-Fields-from-Mod-ell-Milnor-K-Theory-October-5-2026/mod-ell-bogomolov-pop.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Reconstruction-from-Milnor-K-theory-modulo-the-characteristic-October-5-2026/paper.pdf) · [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Bogomolov-Pop-reconstruction-theorem-September-23-2026/paper.pdf)

La [liste complète des 25 travaux](../../../laboratoire/02_LITERATURE/openai-math-009-travaux-anterieurs.md) donne le passage d’emploi dans chaque manuscrit. Les entrées ci-dessous portent sur les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *The Bogomolov–Pop reconstruction theorem* | 2026 | Fournit la construction à support borné et la reconnaissance des sous-corps de courbes adaptées aux coefficients finis. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Reconstruction-of-Function-Fields-from-Mod-ell-Milnor-K-Theory-October-5-2026/build/sections/05-curve-fields.tex#L11) | [[3 - Veille OpenAI Math/openai-math-009\|Famille 009]] |
| Adam Topaz, *Recovering function fields from their integral ℓ-adic cohomology with the Galois action* | 2019 | Reconnaît la dimension et les données de quasi-diviseurs à partir des sous-espaces alternants. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Reconstruction-of-Function-Fields-from-Mod-ell-Milnor-K-Theory-October-5-2026/build/sections/02-local.tex#L264) Reconnaît les caractères valuatifs et leur valuation la plus grossière. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Bogomolov-Pop-reconstruction-theorem-September-23-2026/build/local-theory.tex#L129) | à verser |
| J. I. Hall, *Classical Groups and Geometry* | 2015 | Restitue l’addition à partir des droites par le théorème fondamental de la géométrie projective. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Reconstruction-from-Milnor-K-theory-modulo-the-characteristic-October-5-2026/build/build/sections/05-fields.tex#L7) | à verser |
| John Milnor, *Algebraic K-theory and quadratic forms* | 1970 | Identifie le quotient tensoriel au groupe de Milnor de degré deux. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Reconstruction-from-Milnor-K-theory-modulo-the-characteristic-October-5-2026/build/build/sections/01-introduction.tex#L24) | à verser |
| Alexander S. Merkurjev et Andrei A. Suslin, *K-cohomology of Severi–Brauer varieties and the norm residue homomorphism* | 1983 | Identifie le noyau du cup-produit aux tenseurs engendrés par les relations de Steinberg. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Bogomolov-Pop-reconstruction-theorem-September-23-2026/build/local-theory.tex#L75) | à verser |
| Florian Pop, *On the minimized decomposition theory of valuations* | 2015 | Donne le critère de relations de courbe adapté pour reconnaître les constantes finies. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Reconstruction-of-Function-Fields-from-Mod-ell-Milnor-K-Theory-October-5-2026/build/sections/03-residual-curves.tex#L252) Reconnaît le cas des constantes algébriques sur un corps fini par les courbes résiduelles. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Bogomolov-Pop-reconstruction-theorem-September-23-2026/build/local-theory.tex#L416) | à verser |
| Florian Pop, *On the birational anabelian program initiated by Bogomolov I* | 2012 | Restitue le corps et ses isomorphismes à partir des quotients rationnels reconnus. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Bogomolov-Pop-reconstruction-theorem-September-23-2026/build/reconstruction.tex#L47) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-009/README.md`](../../../fiches/openai-math-009/README.md)
