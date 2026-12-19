---
aliases:
  - "Famille 311 · Les conjectures de Chai et de Hovey–Strickland"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-311/README.md"
---

# Famille 311 · Les conjectures de Chai et de Hovey–Strickland

Statut — Lecture ciblée. Appui méthodologique à l’explication des droites séparées dans CYC-0030.  
Relevé — 2026-11-28  
Mots-clés — groupe formel de Honda, hauteur chromatique, stabilisateur de Morava, annulateur, directions du tore  
Concepts — transfert, verification, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 45)

## Questions et réponses

**Comment reconnaître tous les systèmes d’équations qui restent inchangés quand on change le marquage d’un groupe formel ?** Pour les idéaux radicaux invariants de l’anneau de déformation considéré, la hauteur détermine la liste. Une relation sur le sous-groupe étudié donnerait une relation additive non nulle valable partout sur lui. La preuve géométrique exclut cette relation dans l’étape de densité locale.

**Combien d’idéaux tensoriels épais comporte la catégorie des spectres K(n)-locaux dualisables ?** À toute hauteur n ≥ 1 et pour tout premier, le manuscrit trouve n+2 idéaux, allant de la catégorie entière à l’idéal nul en une chaîne strictement décroissante.

**Quel témoin linéaire montre que les pas de translation ne couvrent pas le tore entier ?** Une forme linéaire non nulle qui annule tous les pas reste constante sur chaque classe atteignable. Elle certifie que le sous-espace engendré est propre.

## En mots simples

Un changement de marquage peut modifier les équations sans modifier ce qu’elles décrivent. On cherche la liste de toutes les conditions qui résistent à ces changements. Si une équation non nulle s’annule sur tout un sous-groupe, on peut en tirer une relation qui respecte son addition. Sur le sous-groupe construit dans la preuve, la géométrie exclut une telle relation. La hauteur ordonne alors les possibilités qui subsistent.

## Ce que classe le manuscrit

Peut-on décrire tous les systèmes d’équations qui résistent aux changements de marquage d’un groupe formel ? Le manuscrit M1 donne une réponse pour les idéaux radicaux de l’anneau de déformation de Lubin–Tate sur le corps résiduel fini fixé. Toutes les possibilités s’ordonnent par **hauteur**, l’entier qui mesure le premier terme non nul de la multiplication par \(p\) en caractéristique \(p\). Cette classification arithmétique sert ensuite à classer des familles de spectres en topologie. [M1, p. 1–3, introduction et théorèmes 1.1 et 1.2.] [Prépublication d’OpenAI, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Stabilizer-Orbits-and-Thick-Tensor-Ideals-of-Dualizable-Kn-Local-Spectra-September-24-2026/paper.pdf)

* **Conjecture de Chai.** Pour tout premier \(p\), toute hauteur entière \(n\geq1\) et tout sous-groupe ouvert du stabilisateur non étendu de Morava, les idéaux premiers propres invariants de \(E_0=W(\mathbb F_{p^n})[{}[u_1,\ldots,u_{n-1}]{}]\) sont exactement \(0,I_1,\ldots,I_n\), où \(I_h=(p,u_1,\ldots,u_{h-1})\). Le symbole \(W\) désigne les vecteurs de Witt. Pour les idéaux radicaux invariants, la liste inclut aussi l’anneau entier. Cette dernière liste vaut également pour le stabilisateur étendu canonique. [M1, p. 1, notations, et p. 2, théorème 1.1.]
* **Conjecture de Hovey–Strickland.** Dans la catégorie des spectres \(K(n)\)-locaux **dualisables**, les familles fermées sous les opérations exactes, les rétractes et le produit tensoriel par tout objet forment exactement \(n+2\) idéaux tensoriels épais, en chaîne strictement décroissante de la catégorie entière à zéro. Un spectre fini de type \(k\), après localisation, engendre le même idéal quel que soit le représentant de ce type, pour \(0\leq k\leq n\). Le spectre de Balmer compte \(n+1\) points, un par idéal propre de la chaîne. Par exemple, à hauteur 1 il y a trois idéaux, dont deux points de Balmer. La classification vaut pour tout premier. Les paramètres \(p,n\) décrivent des objets mathématiques et le théorème ne fixe aucune taille d’entrée algorithmique. [M1, p. 2, théorème 1.2, et p. 32, preuve et corollaire 6.7.]

## Ce qui a débloqué

- **Familles** — invariants, transformation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Traduire le classement des familles de spectres en un classement des idéaux invariants de l’anneau de déformation par la hauteur.
- **Sphère d’accueil** — algèbre
- **Outil** — Passage d’une équation d’annulation à un homomorphisme pour la loi formelle. — ancrage : « La proposition 2.5 remplace une équation quelconque par une équation compatible avec l’addition du groupe. »
- **Hypothèse qui rend l’outil applicable** — Une série non nulle à coefficients dans le corps résiduel algébriquement clos s’annule sur tout le sous-groupe. — ancrage : « Si une série formelle **non nulle à coefficients dans \(k\)** s’annule sur un sous-groupe \(S\) de \(\Gamma_h^r(\mathfrak m_C)\), il existe des endomorphismes \(a_1,\ldots,a_r\) de \(\Gamma_h\) sur \(k\), non tous nuls, dont la somme \(a_1(s_1)+_{\Gamma_h}\cdots+_{\Gamma_h}a_r(s_r)\) est nulle pour **tout** \(s\in S\). »
- **Forme d’obstacle levé** — Il fallait exclure toute relation sur le sous-groupe pour établir la densité. — ancrage : « Dans la preuve de densité locale, un argument géométrique exclut précisément un tel homomorphisme pour le sous-groupe construit à partir du point étudié. »
- **Ce que l’outil ne donne pas** — Le certificat du plan fini suppose que les pas de translation soient déjà identifiés.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1, références p. 33](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Stabilizer-Orbits-and-Thick-Tensor-Ideals-of-Dualizable-Kn-Local-Spectra-September-24-2026/paper.pdf#page=33)

Le tableau retient les travaux décisifs. [Relevé complet des 20 travaux](../../../laboratoire/02_LITERATURE/openai-math-311-travaux-anterieurs.md)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Paul Balmer, *The spectrum of prime ideals in tensor triangulated categories* | 2005 | Convertit l’inclusion des supports en appartenance à un idéal tensoriel épais. (réf. Bal05, p. 31) | à verser |
| Tobias Barthel, Drew Heard et Niko Naumann, *On conjectures of Hovey–Strickland and Chai* | 2022 | Relie le support dans l’anneau des coefficients au classement des idéaux tensoriels. (réf. BHN22, p. 31) | à verser |
| Michael J. Hopkins et Benedict H. Gross, *The rigid analytic period mapping, Lubin–Tate space, and stable homotopy theory* | 1994 | Fournit l’application des périodes pour étudier la fibre générique. (réf. HG94b, p. 29) | à verser |
| Arthur-César Le Bras, *Espaces de Banach–Colmez et faisceaux cohérents sur la courbe de Fargues–Fontaine* | 2018 | Identifie les faisceaux de sections après basculement et image directe. (réf. LB18, p. 13) | à verser |
| Jonathan Lubin et John Tate, *Formal moduli for one-parameter formal Lie groups* | 1966 | Fournit les paramètres de hauteur et les isomorphismes universels de déformation. (réf. LT66, p. 14) | à verser |

## L’étape réutilisable

**Dans M1.** La proposition 2.5 remplace une équation quelconque par une équation compatible avec l’addition du groupe. Soient \(h,r\geq1\), \(\Gamma_h\) le groupe formel de Honda de hauteur \(h\), \(k=\overline{\mathbb F}_p\) et \(\mathfrak m_C\) les éléments de norme strictement inférieure à un dans \(C=\mathbb C_p^\flat\). Si une série formelle **non nulle à coefficients dans \(k\)** s’annule sur un sous-groupe \(S\) de \(\Gamma_h^r(\mathfrak m_C)\), il existe des endomorphismes \(a_1,\ldots,a_r\) de \(\Gamma_h\) sur \(k\), non tous nuls, dont la somme \(a_1(s_1)+_{\Gamma_h}\cdots+_{\Gamma_h}a_r(s_r)\) est nulle pour **tout** \(s\in S\). Le même homomorphisme teste donc toutes les directions du sous-groupe. Dans la preuve de densité locale, un argument géométrique exclut précisément un tel homomorphisme pour le sous-groupe construit à partir du point étudié. [M1, p. 9, proposition 2.5, p. 4, plan de preuve, et p. 26, fin de la preuve du théorème 5.1.]

**Dans le laboratoire.** Les pas de translation que conserve le détecteur de CYC-0030 engendrent un sous-espace \(V\) du plan \(\mathbb F_p^2\), avec \(p\) premier impair. Les classes d’auxiliaires repérées sur le tore sont les ensembles \(z+V\). Le cycle établit que le détecteur réunit le tore entier exactement lorsque les pas couvrent les deux dimensions. Dans son témoin de côté 11, seules les huit directions horizontales \((1,0),\ldots,(8,0)\) survivent à la première méthode. [Rapport CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md) · [Construction des pas adverses](../../../laboratoire/01_PROBLEM/cycle-0030/seuil-directions.md)

**Inférence et calcul.** L’opération commune consiste à chercher un homomorphisme non nul qui s’annule sur tous les déplacements. Pour le plan fini, l’algèbre linéaire donne l’équivalence : \(V\) est propre exactement lorsqu’une forme non nulle \(\ell(x,y)=ax+by\) annule chaque pas. Une telle forme reste constante dans chaque classe \(z+V\). Sur le témoin, les huit équations donnent \(a=0\). L’énumération des 121 couples \((a,b)\) modulo 11 fournit dix formes non nulles, toutes multiples de \(y\). Les onze valeurs de \(y\) séparent exactement onze droites de onze sommets. Lorsque la variante du cycle conserve aussi le pas \((0,1)\), elle impose \(b=0\). Le calcul de l’orbite depuis l’origine retrouve alors les 121 sommets. Avec les directions fournies, la paire \((0,1)\) des coefficients de la forme certifie donc la séparation dans le premier cas, en un produit scalaire par pas.

**Limite de la traduction.** Au même premier \(p\), le plan fini est tué par \(p\), tandis que la multiplication par \(p\) sur les points de \(\Gamma_h(\mathfrak m_C)\) est \(t\mapsto t^{p^h}\), qui a pour seul zéro l’origine. Une injection de groupes du plan dans ce produit de groupes de points est donc impossible. Le certificat fini a sa propre preuve et suppose les pas identifiés. Il n’extrait ni les directions ni les noms d’auxiliaires d’une formule de clauses. [M1, p. 5, §2.1.] [Portée du détecteur de CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Verdict.** La recherche d’un annulateur donne un certificat court qui explique l’échec du détecteur sur les droites parallèles de CYC-0030. Elle apporte une lecture du critère déjà démontré dans le cycle, sans nouveau résultat de complexité.

**Contrôles.** Lecture ciblée du texte paginé de l’unique manuscrit (34 pages), avec contrôle sur les images des pages PDF 1, 2, 5 et 9. La contre-lecture a porté sur l’ouverture du sous-groupe, l’idéal unité, le sens de la chaîne, la loi d’addition formelle et l’obstruction de torsion. Les formes linéaires et les orbites du témoin fini ont été énumérées séparément pour cette fiche. L’index de formalisation de la révision fournie ne mentionne pas le manuscrit sous son titre. Aucune compilation Lean ni reproduction intégrale de la preuve géométrique. Ces vérifications ont été effectuées par le lecteur de la fiche, sans audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-311/README.md`](../../../fiches/openai-math-311/README.md)
