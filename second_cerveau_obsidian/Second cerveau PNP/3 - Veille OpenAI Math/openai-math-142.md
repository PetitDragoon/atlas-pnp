---
aliases:
  - "Famille 142 · Factoriser sur un corps premier et vérifier une parité à trois fils"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-142/README.md"
---

# Famille 142 · Factoriser sur un corps premier et vérifier une parité à trois fils

Statut — Lecture ciblée. Appui local à la vérification de l’étage OU/ET de CYC-0014.  
Relevé — 2026-11-28  
Mots-clés — factorisation déterministe, corps premier, évaluation simultanée, PGCD, parité à trois ports  
Concepts — uniforme, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 29)

## Questions et réponses

**Comment retrouver tous les facteurs d’un polynôme quand le nombre premier qui fixe l’arithmétique fait lui aussi partie de l’entrée ?** Le manuscrit ramène le calcul à la séparation de racines distinctes. En grande caractéristique, une borne sur la valeur des nombres premiers auxiliaires permet d’exprimer le coût en fonction du nombre de bits de l’entrée.

**Quelle entrée faut-il fournir à la factorisation déterministe sur un corps premier ?** Le premier p est donné en binaire et le polynôme non nul par la liste explicite de ses coefficients modulo p. La sortie inclut le coefficient dominant, les facteurs unitaires et leurs multiplicités.

**Comment certifier algébriquement la table XOR d’un étage à trois ports ?** Coder les huit triplets par huit racines distinctes dans F₁₁. Le PGCD avec le polynôme représentant w−u−v+2uv sélectionne les racines où l’équation de parité est satisfaite.

## En mots simples

On cherche les facteurs et le nombre de fois que chacun apparaît. Deux racines que les calculs traitent toujours de la même façon restent dans le même groupe. Dès qu’un calcul donne zéro pour certaines racines seulement, on peut détacher ce groupe. Il faut aussi contrôler la taille des nombres employés pour que le coût reste borné quand le nombre premier varie.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — algèbre
- **Transformation** — Ramener la factorisation à des tests qui distinguent des racines et borner les nombres auxiliaires par un résultat analytique.
- **Sphère d’accueil** — théorie des nombres
- **Outil** — Un calcul simultané suivi d’un PGCD isole les racines où le test s’annule. — ancrage : « Le PGCD unitaire de $F$ et d’un résultat $a$ a précisément pour racines les cas où $a$ s’annule. »
- **Hypothèse qui rend l’outil applicable** — À l’étape de séparation, le polynôme est scindé sur le corps premier et toutes ses racines sont distinctes. — ancrage : « Soit $F$ un polynôme unitaire sur $\mathbf F_p$ de degré $N$, produit de facteurs linéaires distincts. »
- **Forme d’obstacle levé** — Il fallait contrôler la valeur des premiers auxiliaires pour obtenir une borne uniforme sur le nombre d’opérations. — ancrage : « Pour borner celle-ci et obtenir le théorème uniforme, M1 utilise une bande sans zéros pour les fonctions $L$ de Hecke dont il attribue la preuve au manuscrit compagnon. »
- **Ce que l’outil ne donne pas** — La borne uniforme à très grand exposant renseigne peu sur le coût pratique.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que montre le manuscrit

Factoriser un polynôme revient à retrouver ses facteurs irréductibles et le nombre de fois où chacun intervient. M1, l’unique manuscrit de la famille, annonce un même algorithme déterministe pour **tout** nombre premier $p$ donné en binaire et **tout** polynôme non nul $f$ de degré $n$ dont les $n+1$ coefficients modulo $p$ sont fournis. Il rend le coefficient dominant $c$ et les facteurs irréductibles unitaires distincts $g_i$, avec leurs multiplicités positives $e_i$, tels que $f=c\prod_i g_i^{e_i}$. Pour une constante, la liste est vide. Avec $L=\lceil\log_2 p\rceil$, sa borne est $O(((n+1)L)^{10^{12}})$ opérations sur bits, avec une constante absolue. Cet exposant garantit l’uniformité de la borne et ne renseigne guère sur un temps d’exécution pratique. [M1, p. 2–3, théorème 1.1.] [Manuscrit du 4 octobre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/Deterministic-Polynomial-Factorization-over-Prime-Fields.pdf)

La preuve ramène la factorisation à la séparation de racines distinctes. À degré pair, elle oriente chaque paire de racines et compare leurs nombres de victoires. Leur moyenne est un demi-entier, donc deux scores diffèrent. À degré impair, des calculs sur une courbe cyclique produisent des étiquettes et une obstruction de divisibilité impose que deux d’entre elles diffèrent. En grande caractéristique, l’algorithme algébrique utilise des nombres premiers auxiliaires. Son coût dépend de leur **valeur**. Pour borner celle-ci et obtenir le théorème uniforme, M1 utilise une bande sans zéros pour les fonctions $L$ de Hecke dont il attribue la preuve au manuscrit compagnon. [M1, p. 3, théorème 1.2 et (1.2) ; p. 9–10, §2.4 ; p. 18, proposition 4.6 ; p. 35, proposition 8.1 ; p. 44–46, théorème 11.1 et proposition 11.3.]

**Le lemme réutilisable.** Soit $F$ un polynôme unitaire sur $\mathbf F_p$ de degré $N$, produit de facteurs linéaires distincts. Dans $k[T]/(F)$, pour une extension finie explicite $k$ de $\mathbf F_p$, une seule opération effectue le même calcul en chacune des $N$ racines. Le PGCD unitaire de $F$ et d’un résultat $a$ a précisément pour racines les cas où $a$ s’annule. Il vaut $1$ si aucun cas ne s’annule, $F$ si tous s’annulent, et un facteur propre sinon. Le surcoût de chaque opération est polynomial en $N$, en $[k:\mathbf F_p]$ et en $\log p$. Ce test relève de l’évaluation dynamique et se justifie indépendamment de l’apport analytique du compagnon. [M1, p. 6–7, lemme 2.1 et (2.1).]

## Ce que les agents avaient établi

Dans CYC-0014, le détecteur isole un groupe de variables privées relié à trois ports. Il projette toutes les clauses incidentes sur ces ports en demandant, pour chacun des huit triplets, s’il existe un réglage privé compatible. Dans l’étage historique, neuf clauses imposent $r=u\lor v$, $s=u\land v$ et $w=r\land\neg s$. Le détecteur remplace le groupe par quatre clauses une fois vérifié que les triplets admis sont exactement ceux d’une parité. La recherche d’un groupe à trois ports peut elle-même échouer, comme dans l’exemple renforcé à 117 clauses. [Règle du cycle](../../../laboratoire/01_PROBLEM/cycle-0014/regle.md) · [Preuve, §§3 et 6](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0014.md) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0014.md)

## Transfert calculé sur les neuf clauses

**Inférence.** Les huit triplets jouent le rôle des huit racines du lemme. Codons $(u,v,w)$ par $j=4u+2v+w$ et prenons $F(T)=\prod_{j=0}^7(T-j)$ sur $\mathbf F_{11}$. Les huit racines sont distinctes. Les bits $u,v,w$ deviennent des fonctions de $j$ représentées par interpolation modulo $F$. Les clauses forcent les deux fils privés dès que $u,v$ sont fixés. Le test à effectuer sur chaque port est donc l’annulation de $a=w-u-v+2uv$, puisque le XOR de deux bits vaut $u+v-2uv$.

Dans l’ordre $j=0,\ldots,7$, les huit résidus de $a$ sont $(0,1,10,0,10,0,0,1)$. L’interpolation puis l’algorithme d’Euclide donnent

$$
\gcd(F,a)=T^4+8T^3+8T^2+9T=T(T-3)(T-5)(T-6)\quad\text{dans }\mathbf F_{11}[T].
$$

Ses racines décodent exactement $000,011,101,110$. J’ai aussi évalué les neuf clauses avec les deux bits privés libres sur les 32 affectations totales. Leur projection donne les mêmes quatre triplets. Pour un groupe quelconque à $k$ variables privées, ce calcul ne fournit pas leurs valeurs. Il resterait, par exemple, à réunir les supports des $2^k$ réglages. De plus, représenter de cette façon tous les mots de $b$ ports demande un module de degré $2^b$. [Les neuf clauses du laboratoire](../../../laboratoire/06_LEAN/CYC-0014/Projection.lean)

**Verdict.** Le lemme 2.1 donne un certificat algébrique élémentaire de la projection déjà obtenue pour cet étage de CYC-0014. Aucun gain de temps ni amélioration du repérage des groupes n’a été établi. Le cycle conserve son niveau et la question P contre NP reste ouverte.

**Contrôles effectués.** Lecture ciblée du texte paginé de M1, avec confrontation aux images du PDF à 200 ppp pour les pages 2, 3 et 7. J’ai revérifié l’exposant, le régime des premiers auxiliaires et les hypothèses de scindage et d’absence de racines multiples. Le calcul modulo 11 et la projection des clauses ont été refaits localement. L’index fourni ne recense pas M1 comme résultat principal formalisé. La preuve analytique du compagnon et l’algorithme complet n’ont pas été reproduits. Il s’agit de la contre-lecture d’un seul lecteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 47–48](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/Deterministic-Polynomial-Factorization-over-Prime-Fields.pdf#page=47).

Sont retenus les outils de calcul algébrique, les résultats géométriques et les estimations analytiques employés pour obtenir la borne uniforme. La [liste complète des 22 travaux](../../../laboratoire/02_LITERATURE/factorisation-corps-premiers-travaux-anterieurs.md) détaille les autres étapes.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| E. R. Berlekamp, *Factoring polynomials over finite fields* | 1967 | M1 [2], §9.1, p. 38. Les éléments fixés par le Frobenius séparent les facteurs irréductibles par calcul de noyau. | à verser |
| J. Della Dora, C. Dicrescenzo et D. Duval, *About a new method for computing in algebraic number fields* | 1985 | M1 [5], p. 4 et lemme 2.1, p. 7. Un test de zéro divergent scinde le calcul simultané dans l’algèbre quotient. | à verser |
| E. Hasanalizade, Q. Shen et P.-J. Wong, *Counting zeros of Dedekind zeta functions* | 2022 | M1 [11], p. 45. Le comptage uniforme des zéros par tranche de hauteur contrôle l’erreur de la formule explicite. | à verser |
| G. Ivanyos, P. Kutas et L. Rónyai, *Computing explicit isomorphisms with full matrix algebras over $\mathbf{F}_q(x)$* | 2018 | M1 [14], p. 4 et 25. Le calcul par intersection d’ordres maximaux est repris dans une présentation cyclique qui évite l’oracle de factorisation. | à verser |
| OpenAI, *Primitive roots for every admissible integer base* | 2026 | M1 [21], théorème 11.1 et proposition 11.3, p. 44–46. Le théorème 1.2 du compagnon fournit la bande sans zéros qui borne les premiers auxiliaires. | [[3 - Veille OpenAI Math/openai-math-029\|Famille 029]] |
| B. Poonen et E. F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line* | 1997 | M1 [24], §4.2, p. 14. Les diviseurs de ramification et l’action du revêtement fournissent le modèle de descente enrichi par le diviseur à l’infini. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-142/README.md`](../../../fiches/openai-math-142/README.md)
