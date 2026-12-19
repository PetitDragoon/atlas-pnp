---
aliases:
  - "Famille 053 · Une relation de Chow échappe au système de Pixton"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-053/README.md"
---

# Famille 053 · Une relation de Chow échappe au système de Pixton

Statut — Contre-exemple explicite dans le manuscrit, aucun appui établi pour P/NP  
Relevé — 2026-11-28  
Mots-clés — Pixton, courbes stables marquées, anneau de Chow, complétude, témoin de séparation  
Concepts — modele, restriction, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 20)

## Questions et réponses

**Comment exhiber une égalité géométrique vraie qui ne se déduit pas de toutes les règles de calcul proposées ?** Le manuscrit construit une classe et effectue deux tests sur elle. Un test linéaire qui s’annule sur les conséquences des règles détecte la classe, tandis qu’un calcul sur des supports de dimension décroissante prouve son annulation géométrique.

**Comment le témoin de Pixton distingue-t-il une vraie relation de Chow d’une conséquence du système original ?** Pour le genre 10 puissance 60 et trois marques par triplet de couleurs, la classe construite s’annule dans l’anneau de Chow. Un test linéaire qui annule les relations de Pixton détecte cependant cette classe.

**Quelle information est insuffisante dans le témoin analogue du cycle 32 ?** Deux formules peuvent avoir la même matrice de comptes simples et doubles avec des verdicts opposés. Cette collision délimite les observations par paires, indépendamment de l’idéal de relations de Pixton.

## En mots simples

Une égalité peut être vraie alors même qu’aucune suite de règles connues ne permet de l’obtenir. Pour le montrer, il faut vérifier deux propriétés de la même expression. Un test qui s’annule sur toute conséquence des règles donne une valeur non nulle sur cette expression. Un calcul indépendant repousse ce qui pourrait subsister en géométrie sur des ensembles de plus en plus petits, jusqu’à l’ensemble vide.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Tester la même classe dans l’algèbre formelle des graphes et sur les supports géométriques de sa réalisation.
- **Sphère d’accueil** — algèbre, combinatoire et graphes
- **Outil** — Combiner un test linéaire séparateur et une récurrence sur le support géométrique. — ancrage : « Un test linéaire qui s’annule sur les conséquences des règles détecte la classe, tandis qu’un calcul sur des supports de dimension décroissante prouve son annulation géométrique. »
- **Hypothèse qui rend l’outil applicable** — Le test linéaire doit s’annuler sur l’idéal entier au genre choisi. — ancrage : « À genre fixé, pour chaque nombre de marques $m\geq 0$, un test linéaire sur les graphes annule $\mathcal P_{g,m}$. »
- **Forme d’obstacle levé** — Séparer l’annulation géométrique de la déductibilité par les règles du système. — ancrage : « Le théorème donne simultanément $q_{g,n}(Y)=0$ et $Y\notin\mathcal P_{g,n}$. »
- **Ce que l’outil ne donne pas** — L’exemple ne détermine pas les plus petits paramètres où la complétude échoue.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. Les repères entre crochets renvoient à la numérotation des sources. [M1, p. 58–61](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-high-arity-counterexample-to-Pixton-completeness-in-Chow-September-24-2026/paper.pdf#page=58)

Le tableau reprend 8 travaux décisifs. La [liste complète des 47 travaux](../../../laboratoire/02_LITERATURE/relations-de-pixton-en-chow-travaux-anterieurs.md) donne le rôle de chacun.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| E. Arbarello et M. Cornalba, *Combinatorial and algebro-geometric cohomology classes on the moduli spaces of curves* | 1996 | M1 [AC] · Formules d’oubli, de recollement et de permutation pour les classes décorant les graphes (p. 8 et 13). | à verser |
| G. Ellingsrud, L. Göttsche et M. Lehn, *On the cobordism class of the Hilbert scheme of a surface* | 2001 | M1 [EGL] · Récurrence sur les schémas de points emboîtés et calcul des signes (p. 37–39). | à verser |
| T. Graber et R. Pandharipande, *Localization of virtual classes* | 1999 | M1 [GP] · Localisation de la classe virtuelle sur les lieux fixes (p. 29). | à verser |
| B. H. Gross et C. Schoen, *The modified diagonal cycle on the triple product of a pointed curve* | 1995 | M1 [GS] · Diagonale modifiée de la courbe pointée, reprise avec correction relative (p. 24). | à verser |
| B. Hassett, *Moduli spaces of weighted pointed stable curves* | 2003 | M1 [Has] · Espaces de courbes pondérées et morphismes de réduction et d’oubli (p. 44–48). | à verser |
| F. Janda, *Relations on M̅g,n via equivariant Gromov–Witten theory of P1* | 2017 | M1 [Jan] · Validité en Chow des relations initiales (p. 9). | à verser |
| B. Kong, *Tautological pushforwards of Hilbert schemes of points on curves and surfaces* | 2026 | M1 [Kong] · Calcul relatif des images directes avec sorties marquées, étendu p. 34. | à verser |
| A. Pixton, *Conjectural relations in the tautological ring of M̅g,n* | 2012 | M1 [Pix] · Définition et stabilité de l’idéal original que sépare le test linéaire (p. 9 et 17). | à verser |

## Ce que démontre le manuscrit

Peut-on déduire toutes les égalités entre certaines classes géométriques à partir des règles de Pixton ? On travaille sur l’espace compactifié des courbes stables complexes de genre $g$ à $n$ points marqués. Un graphe décoré décrit une façon d’assembler une courbe et des classes sur ses composantes. L’application $q_{g,n}$ envoie les combinaisons formelles de ces graphes dans l’anneau de Chow à coefficients rationnels. Son noyau rassemble exactement les combinaisons qui valent zéro en géométrie. On sait que les relations du système original de Pixton, y compris leurs conséquences par multiplication, recollement et oubli de marques, forment un idéal $\mathcal P_{g,n}$ contenu dans ce noyau. La conjecture demandait l’égalité pour **tout** couple stable [M1, p. 3, §1.1 et p. 9, proposition 2.2].

M1, seul manuscrit de la famille, construit une classe $Y$ pour **un** couple précis. Le genre est $g=10^{60}$. Les $g$ couleurs fournissent $D_*=\binom{g}{3}$ triplets croissants, avec trois marques par triplet, donc $n=3D_*$. Le théorème donne simultanément $q_{g,n}(Y)=0$ et $Y\notin\mathcal P_{g,n}$. La classe fournit donc une relation de plus. En appliquant l’application de classe de cycle, la même relation s’annule en cohomologie rationnelle, au degré $4D_*$. La non-appartenance à l’idéal se lit toujours dans l’algèbre formelle. Les auteurs ne revendiquent pas la minimalité du couple [M1, p. 3, théorème 1.1 et p. 4, corollaire 1.2]. [Manuscrit d’OpenAI du 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-high-arity-counterexample-to-Pixton-completeness-in-Chow-September-24-2026/paper.pdf)

**Pourquoi les deux conclusions tiennent ensemble.** Pour chaque triplet, les auteurs multiplient deux sommes de diviseurs et retranchent la moitié d’une classe portée par des ponts rationnels. Ils multiplient tous ces facteurs, puis prennent une somme signée sur les permutations qui préservent les couleurs. À genre fixé, pour chaque nombre de marques $m\geq 0$, un test linéaire sur les graphes annule $\mathcal P_{g,m}$. Pour $m=n$, il donne sur $Y$ un multiple non nul du produit des générateurs extérieurs associés aux triplets distincts. Cela établit la non-appartenance. L’annulation géométrique exige un second argument. Une identité sur le carré d’une famille de courbes contrôle les produits de coefficients cubiques. Au bord de la compactification, une récurrence force les termes restants à se concentrer sur des supports de dimension décroissante, jusqu’au support vide [M1, p. 5, §1.3, p. 10, définition 2.3 et proposition 3.1, pp. 18–19, §3.7, pp. 57–58, théorème 8.4 et conclusion].

**Contrôle de taille.** Le nombre de marques $n=g(g-1)(g-2)/2$ a 180 chiffres. Chaque facteur a codimension deux. La dimension ambiante excède donc le degré $2D_*$ de $Y$ de $(3g-3+n)-2D_*=3g-3+D_*>0$. On peut ainsi écarter une explication immédiate de l’annulation par dépassement de dimension. Ces paramètres dénombrent des objets géométriques dans un exemple fixé [M1, p. 10, après la définition 2.3].

## Comparaison avec le laboratoire

**Fait local.** Au cycle 32, deux formules sur un cercle ordonné de six lampes ont les mêmes nombres de réglages éliminés par chaque règle et par chaque paire de règles. J’ai énuméré les $2^6=64$ mots binaires en reprenant les clauses du banc. Vingt respectent la règle du cercle. Dans les deux formules, les huit comptes simples totalisent 29 et les 28 comptes doubles totalisent 10. Seul le trio de règles 6, 7 et 8 peut intervenir ensuite. Son intersection contient un mot dans la première formule et aucun dans la seconde. L’inclusion-exclusion laisse respectivement $20-29+10-1=0$ et $20-29+10-0=1$ solution. [Bilan du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md) · [Clauses et oracle du banc](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

**Inférence de transfert.** Le point commun est un témoin qui révèle la limite d’une information donnée. Le test de M1 sépare une classe d’un idéal de relations. Dans le cycle 32, la collision entre deux tableaux de comptes prouve que ces observations perdent l’information de satisfaisabilité. Pour déduire ce fait local de M1, il faudrait relier l’égalité des tableaux à une condition sur les graphes décorés et l’existence d’une affectation à une propriété de leur réalisation en Chow. Aucune telle traduction ne figure dans les pièces examinées. En outre, le témoin local laisse un solveur libre de lire les clauses elles-mêmes.

**Verdict — Aucun appui établi pour une conclusion P/NP du laboratoire.** Le contre-exemple réfute la complétude du système original de Pixton pour un couple stable précis. Il ne fournit ni décision de SAT ni borne sur le temps d’un solveur.

**Portée des vérifications.** J’ai contrôlé la continuité des 61 pages du texte extrait, confronté le théorème, son corollaire, la définition du témoin, le test linéaire et la conclusion aux images des pages PDF 3, 4, 10, 57 et 58 rendues à 200 ppp. La contre-lecture a vérifié le signe de la correction, le sens des inclusions et le passage de Chow à la cohomologie. J’ai recalculé les tailles et les deux verdicts du cercle. L’index Lean fourni ne répertorie pas M1. Aucune compilation Lean ni reconstruction locale des arguments d’intersection des sections 4 à 8 n’a été effectuée. Cette lecture ciblée par un seul lecteur reste distincte d’un audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-053/README.md`](../../../fiches/openai-math-053/README.md)
