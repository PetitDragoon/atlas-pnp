---
aliases:
  - "Famille 048 · Une surface singulière à faisceau tangent libre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-048/README.md"
---

# Famille 048 · Une surface singulière à faisceau tangent libre

Statut — Contre-exemple de Lipman–Zariski présenté dans un préprint. Aucun appui établi pour P/NP.  
Relevé — 2026-11-28  
Mots-clés — Lipman–Zariski, singularité de surface, dérivations, caractéristique zéro, encodage booléen  
Concepts — transfert, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 20)

## Questions et réponses

**Deux champs qui forment partout une base sur une surface suffisent-ils à exclure un point singulier ?** On construit deux champs qui forment une base hors d’une courbe puis se prolongent après contraction de cette courbe. Le calcul d’intersection montre que le point obtenu est singulier, alors que les dérivations restent libres de rang deux.

**Un module des dérivations libre de rang deux garantit-il la régularité d’une surface affine ?** Le manuscrit donne une surface normale complexe dont le module est libre de rang deux sur toute la surface et qui possède néanmoins un point singulier isolé.

**Pourquoi le module des dérivations de l’encodage booléen direct ne distingue-t-il pas les doubles allumages ?** Pour chaque bit b, dériver b²=b donne (2b−1)D(b)=0. Comme (2b−1)²=1, la dérivation annule chaque générateur et le module est nul quel que soit le verdict.

## En mots simples

On voudrait reconnaître un point singulier en observant les champs de directions sur une surface. On commence avec deux champs qui forment une base en dehors d’une courbe. On réduit ensuite toute la courbe à un point, et les champs comme leurs coefficients s’y prolongent. Un calcul sur la courbe montre pourtant que ce point est singulier.

## Ce qui a débloqué

- **Familles** — construction, local-global
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Contracter une courbe après avoir préparé une base de champs hors de celle-ci, puis transporter la base sur une surface affine.
- **Sphère d’accueil** — géométrie et topologie, algèbre
- **Outil** — Recoller des développements de deux champs et les relever en champs holomorphes. — ancrage : « Des conditions de résidus en six points permettent de recoller des développements finis de deux champs, puis de les relever en champs holomorphes. »
- **Hypothèse qui rend l’outil applicable** — Le déterminant des champs est inversible hors de la courbe après restriction du voisinage. — ancrage : « Après restriction du voisinage, ces champs forment donc une base hors de \(C\). »
- **Forme d’obstacle levé** — Garder une base de dérivations après contraction malgré la singularité du point obtenu. — ancrage : « Le calcul d’intersection montre que le point obtenu est singulier, alors que les dérivations restent libres de rang deux. »
- **Ce que l’outil ne donne pas** — Dans le codage booléen direct, le module des dérivations est nul pour les deux verdicts.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. Les repères entre crochets renvoient à la numérotation des sources. [M1, p. 35–37](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/paper.pdf#page=35)

Le tableau reprend 5 travaux décisifs. La [liste complète des 18 travaux](../../../laboratoire/02_LITERATURE/surface-singuliere-faisceau-tangent-libre-travaux-anterieurs.md) donne le rôle de chacun.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M. Artin, *Algebraic approximation of structures over complete local rings* | 1969 | M1 [1] · Approximation simultanée des équations et des relations en gardant leur produit nul (p. 29 et 33). | à verser |
| H. Grauert, *Ein Theorem der analytischen Garbentheorie und die Modulräume komplexer Strukturen* | 1960 | M1 [13] · Théorème des fonctions formelles pour relever les champs après rétrécissement (p. 27). | à verser |
| H. Grauert, *Über Modifikationen und exzeptionelle analytische Mengen* | 1962 | M1 [14] · Contraction propre de la courbe négative vers un point normal (p. 27). | à verser |
| H. Hironaka, *Formal line bundles along exceptional loci* | 1969 | M1 [20] · Détermination finie du germe à partir des équations et de leurs relations (p. 29). | à verser |
| J.-P. Serre, *Un théorème de dualité* | 1955 | M1 [26] · Critère de réalisabilité des parties principales par les résidus (p. 12). | à verser |

## Ce que démontre le manuscrit

Sur une surface complexe lisse, les champs de vecteurs s’écrivent localement comme combinaisons de deux champs de base, avec des fonctions pour coefficients. La conjecture de Lipman–Zariski demandait si cette propriété suffit à garantir que tout point est lisse. L’unique manuscrit de la famille construit une surface où **une même paire de champs forme une base du module des dérivations sur toute la surface**, y compris au voisinage d’un point singulier. [M1, p. 1, théorème 1.1] [OpenAI, *A singular normal affine surface with free tangent sheaf*, 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/paper.pdf)

Précisément, il existe une algèbre intègre normale \(A\) de type fini sur \(\mathbb C\), de dimension de Krull deux, et un idéal maximal \(\mathfrak m\) tels que \(\operatorname{Der}_{\mathbb C}(A)\simeq A^{\oplus 2}\) et que l’anneau local \(A_{\mathfrak m}\) soit non régulier. La surface affine peut être choisie lisse hors de ce seul point. Le théorème porte sur l’existence d’un objet sur \(\mathbb C\). Il ne fixe aucune taille d’entrée informatique. [M1, p. 1, théorème 1.1 et paragraphe suivant]

**Pourquoi les deux propriétés coexistent.** Dans une surface lisse \(Y\), les auteurs aménagent le voisinage d’une courbe \(C\) de genre 21 et d’auto-intersection \(C^2=-10\). Des conditions de résidus en six points permettent de recoller des développements finis de deux champs, puis de les relever en champs holomorphes. Dans une coordonnée transverse \(t\), leur déterminant ordinaire est \(t^5u(t,z)\), avec \(u(0,z)=1\). Après restriction du voisinage, ces champs forment donc une base hors de \(C\). On contracte \(C\) en un point \(x\). Sur la surface normale ainsi obtenue, les dérivations et les coefficients dans cette base se prolongent à travers \(x\). [M1, p. 15, prop. 3.3, p. 24, prop. 4.3, p. 27, lemme 5.3, p. 28–29, équation (5.5) et prop. 5.4]

**Contrôle du point singulier.** Si \(x\) était lisse, le tiré en arrière d’une forme volume locale aurait pour diviseur \(aC\) avec \(a\geq 0\). Le diviseur canonique \(K_Y\) vérifierait alors \(K_Y\cdot C=aC^2=-10a\leq 0\). La formule d’adjonction donne au contraire \(K_Y\cdot C=2\times21-2-(-10)=50\). Enfin, pour passer de ce germe analytique à la surface affine, les auteurs approchent ensemble les équations et une matrice de relations, en préservant exactement leur produit nul. Ils obtiennent le même anneau local complété, puis une base algébrique des dérivations sur un voisinage affine du point. [M1, p. 28, prop. 5.4, p. 32, prop. 6.2, p. 33–35, preuve]

## Le test de transfert vers les deux lampes

**Fait du laboratoire.** Dans CYC-0018, à toute formule \(F\) de 3-SAT on associe en temps polynomial un montage dont chacune des deux lampes est allumée dans la moitié des états complets. Le nombre d’états où elles sont allumées ensemble est exactement le nombre d’affectations satisfaisant \(F\). Un décideur uniforme polynomial pour la coïncidence sur tous les montages promis existe si et seulement si P = NP. [Démonstration du cycle 18](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Inférence et calcul.** On peut exprimer les contraintes du montage dans une algèbre de polynômes sur \(\mathbb C\), ce qui permet de tester concrètement le rapprochement avec M1. Pour chaque lampe \(b\), imposons \(b^2=b\). Toute dérivation \(D\) de l’algèbre quotient vérifie alors \((2b-1)D(b)=0\). Or \((2b-1)^2=4(b^2-b)+1=1\), donc \(D(b)=0\). Les variables booléennes engendrent l’algèbre, et l’ajout des équations de clauses conserve ce calcul pour chacune d’elles. Le module des dérivations est ainsi nul, que le montage admette ou non un double allumage. Pour exploiter M1, il faudrait un autre codage, uniforme et de taille polynomiale, ainsi qu’un critère géométrique qui distingue effectivement les deux réponses.

**Verdict — Aucun appui établi.** La surface de M1 réfute une implication entre liberté du module tangent et régularité. Dans l’encodage direct du cycle 18, ce module prend la même valeur pour les deux réponses possibles, et le manuscrit ne fournit ni décideur ni borne de complexité pour les clauses.

## Portée des contrôles

Lecture du texte paginé de M1 (37 pages, bibliographie comprise). Vérification visuelle à 200 dpi des pages PDF 1, 24, 28, 29, 32 et 35. La contre-lecture a porté sur la liberté globale, le point singulier isolé, le passage par les complétés et les signes du calcul d’adjonction. L’index officiel fourni ne contient aucune entrée repérée sous ce titre ou sous Lipman–Zariski. Aucune compilation Lean de M1 n’est attestée ici ni reproduite localement. Cette lecture ciblée par un seul lecteur ne constitue pas un audit indépendant de la construction.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-048/README.md`](../../../fiches/openai-math-048/README.md)
