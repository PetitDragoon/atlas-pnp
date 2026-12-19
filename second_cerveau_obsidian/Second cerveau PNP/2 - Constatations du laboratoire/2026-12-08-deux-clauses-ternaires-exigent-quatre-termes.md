---
aliases:
  - "Deux clauses à trois littéraux se comptent-elles en moins de quatre termes sommables ?"
origine: "laboratoire"
releve: "2026-12-08"
source: "fiches/2026-12-08-deux-clauses-ternaires-exigent-quatre-termes.md"
---

# Deux clauses à trois littéraux se comptent-elles en moins de quatre termes sommables ?

Statut — CYC-0090 clos au niveau 3 le 8 décembre 2026. Résultat local sur une méthode de comptage. [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0090-audit.md) · [C-515 à C-518](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-515)  
Relevé — 2026-12-08  
Mots-clés — tenseur de clause, rang de stabilisateur, terme élémentaire, sous-espace affine, phase quadratique, phase cubique, inclusion-exclusion, clauses mixtes, CNF-XOR, comptage, rigidité par restriction, classification des écritures, contraction, argument des rôles, hypothèse de doublement, clauses qui se recouvrent  
Concepts — comptage, affine, borne, compression, verification, recollement

## Questions et réponses

**Peut-on compter les solutions de deux clauses à trois littéraux avec trois termes faciles à sommer, comme pour deux clauses à deux littéraux ?** Non. Quand les deux clauses n'ont aucune variable commune et que l'une a trois littéraux ou plus, il faut exactement quatre termes, autant que l'inclusion-exclusion. Le troisième terme de l'identité des clauses binaires devient une phase de degré trois, qui n'est plus sommable, et aucune autre écriture à trois termes n'existe.

**Comment prouve-t-on qu'aucune écriture courte n'existe ?** On classe d'abord toutes les écritures à trois termes de deux clauses binaires : il y en a exactement deux. Une écriture à trois termes de la grande fonction se restreint à chaque petite copie en l'une de ces deux écritures, ce qui fixe le rôle de chaque terme et force l'un d'eux à être la phase interdite. Une seconde preuve, indépendante, réduit le problème à trois bits par contraction et y exclut tout par un calcul exhaustif.

**Quand trois termes suffisent-ils encore ?** Quand les deux clauses se recouvrent : deux variables communes, une clause ternaire et une binaire qui en partagent une, ou une variable commune de signes opposés. Avec une seule variable commune de même signe, deux clauses ternaires exigent encore quatre termes.

## En mots simples

Pour compter les réglages qui respectent des règles, on écrit chaque règle comme une somme de quelques objets faciles à additionner. Deux règles ensemble coûtent en principe le produit des deux sommes. Pour des règles à deux entrées, on connaît une écriture plus courte : trois objets au lieu de quatre. On voulait savoir si le même raccourci existe pour des règles à trois entrées. Il n'existe pas tant que les deux règles ne partagent aucune entrée : on démontre qu'il faut quatre objets. La raison tient à un seul objet, qui était facile à additionner avec deux entrées et ne l'est plus avec trois.

## Ce qui a débloqué

- **Familles** — décomposition, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Lire l'indicatrice d'une clause comme un tenseur et compter les termes « sous-espace affine fois phase quadratique » nécessaires pour écrire un produit de clauses.
- **Sphère d'accueil** — algèbre, information
- **Outil** — Rigidité par restriction : classer les écritures optimales d'une petite copie, puis recoller les contraintes copie par copie. — ancrage : « Une écriture à trois termes de la grande fonction se restreint à chaque petite copie en l'une de ces deux écritures, ce qui fixe le rôle de chaque terme et force l'un d'eux à être la phase interdite. »
- **Hypothèse qui rend l'outil applicable** — Les deux clauses n'ont aucune variable commune, et la restriction d'un terme élémentaire à un sous-espace affine reste élémentaire. — ancrage : « Quand les deux clauses n'ont aucune variable commune et que l'une a trois littéraux ou plus, il faut exactement quatre termes »
- **Forme d'obstacle levé** — Il fallait exclure toute écriture courte, y compris celles dont les termes mêlent les deux blocs. — ancrage : « aucune autre écriture à trois termes n'existe »
- **Ce que l'outil ne donne pas** — La valeur exacte pour trois clauses, une constante sous 2 pour des groupes plus grands, le rang approché, et le cas général des clauses qui se recouvrent.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (borne sur une méthode de comptage, aucune séparation de classes)

## Résultat

**Cadre.** Un terme élémentaire sur 𝔽₂ⁿ est une fonction 1_A · i^ℓ · (−1)^q, avec A un sous-espace affine, ℓ une forme linéaire et q un polynôme de degré au plus deux. Sa somme sur les solutions d'un système de parités se calcule en temps polynomial. R(f) est le plus petit nombre de termes d'une écriture exacte de f, à coefficients complexes ; R_ℝ est la version réelle. C_k est l'indicatrice d'une clause de k littéraux, et R(k, m) le rang du produit de m clauses de largeur k sans variable commune. Ce rang est le rang de stabilisateur exact de l'information quantique. [Énoncé figé](../../../laboratoire/01_PROBLEM/cycle-0090/spec.md)

**Ce qui est établi, niveau 3.**

| Résultat | Statut |
|---|---|
| R(2, 2) = R_ℝ(2, 2) = 3 | minoration démontrée à la main par les supports ; majoration publiée (Laakkonen 2022b) |
| R(C_j ⊗ C_k) = R_ℝ = 4 pour j, k ≥ 2 et max(j, k) ≥ 3, sans variable commune ; donc R(3, 2) = 4 | deux preuves indépendantes ; une étape de calcul exhaustif dans chacune |
| 4 ≤ R(2, 3) ≤ R_ℝ(2, 3) ≤ 5 | valeur exacte ouverte |
| 5 ≤ R(3, 3) ≤ 8 | le 5 est certifié par calcul seulement, trois programmes |
| Deux clauses ternaires avec une variable commune de même signe : rang 4 | hors énoncé figé, validé par l'audit |
| Deux variables communes ; ternaire et binaire avec une variable commune ; une variable commune de signes opposés : rang 3 | hors énoncé figé, identités explicites vérifiées |

[Démonstration déposée](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0090.md) · [Version corrigée après la critique](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0090-v2.md) · [Réponse de l'auteur](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0090-reponse.md)

**Preuve principale, par la rigidité.** Deux clauses binaires ont exactement deux écritures à trois termes : { −δ⊗δ, ½·1⊗1, ½·v⊗v } et { δ⊗δ, ½·v⊗1, ½·1⊗v }, où δ est l'indicatrice de « clause fausse » et v = (−1)^δ. Supposons une écriture à trois termes de C₂ ⊗ C_k avec k ≥ 3. Sa restriction à chaque plan du second bloc est l'une de ces deux écritures. Les valeurs des termes en deux points communs à toutes les copies désignent le même terme dans le rôle de v partout. Ce terme vaudrait alors (−1)^δ sur un bloc de trois variables : une phase de degré trois, qui n'est pas élémentaire. La classification est certifiée par quatre programmes écrits séparément ; le reste est démontré à la main, et le cœur de l'argument est contrôlé par Lean.

**Seconde preuve, par contraction.** Fixer une variable ou sommer sur une variable contre un terme élémentaire ne fait pas croître le rang. En posant x₃ = 0 et en sommant sur y₂ et y₃ dans C₃ ⊗ C₃, on obtient une fonction de trois bits, C₂ ⊗ (3, 4). Aucun ensemble de un, deux ou trois des 1 080 termes à trois bits ne l'engendre : cinq programmes écrits séparément le confirment, en arithmétique exacte. Il faut contracter les deux blocs différemment : la contraction symétrique garde une écriture à trois termes.

**Lecture de la différence entre largeur deux et largeur trois.** Avec deux variables par bloc, chaque bloc n'a qu'une façon d'être réduit. Avec trois, on peut réduire les deux blocs de deux façons différentes, et l'identité à trois termes n'existe que si les deux réductions s'accordent. Si l'on autorisait des phases de degré trois, trois termes suffiraient de nouveau : c'est bien la limite au degré deux qui fait la différence. [Critique et retraits d'hypothèses](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0090-critique.md)

**Formalisation.** 33 déclarations Lean, sans `sorry` ni `native_decide` : les identités, les deux contractions, le fait que δ sur trois bits n'est égal à aucun des 128 polynômes de degré au plus deux, et l'argument des rôles sous l'hypothèse de la classification. Lean ne connaît ni les termes ni le rang : le résultat reste au niveau 3. [Formalisation et lacune](../../../laboratoire/06_LEAN/CYC-0090/formalisation.md) · [Expérience indépendante](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0090-experience.md)

## Portée

- **Pour le comptage « parités + clauses ».** Regrouper par paires des clauses ternaires sans variable commune ne fait rien gagner sur les 2ᵗ termes de l'inclusion-exclusion ([[1 - Fiches de fond/17-clauses-mixtes|fiche 17]]). Le gain publié en largeur deux, trois termes pour deux clauses et cinq pour trois, ne passe pas à la largeur trois par paires.
- **Ce que le résultat ne dit pas.** Il ne borne pas les groupes de trois clauses ou plus : trois clauses ternaires pourraient coûter entre cinq et huit termes. Il ne dit rien du rang approché. Il ne dit rien des formules où les clauses se recouvrent beaucoup, où des identités à trois termes existent pour des raisons élémentaires.
- **Hypothèse de doublement** (C-518, conjecture de l'explorateur C) : ajouter une clause de largeur trois ou plus doublerait toujours le rang. Elle donnerait 2^m termes pour m clauses ternaires disjointes. Premier test : le produit de deux clauses binaires et d'une ternaire a-t-il rang six ? Une écriture en cinq termes la réfuterait.
- **Portée générale.** C'est un résultat local sur une méthode de comptage. Il ne déplace aucune obligation de P contre NP.
- **Nouveauté.** Non revendiquée. La littérature lue ne contient ni la minoration ni la classification, mais le principe de rigidité par restriction est publié pour le rang tensoriel (Chen 2018), et une même famille de modèles a produit toutes les pièces du cycle.

## Ce que le carnet savait déjà

- **Avant le cycle** : la [[2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct|fiche de cadrage de la route des blocs]] posait la question et établissait l'antériorité du cas binaire (Laakkonen 2022b, Koch 2023). Aucune source lue ne traitait le cas ternaire.
- **Bibliothécaire du cycle** ([livrable](../../../laboratoire/02_LITERATURE/CYC-0090-litterature.md), requêtes et résultats dans sa section du même nom) : théorème antérieur le plus général retenu, Lovitz 2022, théorème 4.1, pour une famille voisine à deux qubits, avec un ensemble fini d'exceptions dont la clause binaire fait partie.
- **Seconde recherche avec les mots de C** ([dépôt](../../../laboratoire/02_LITERATURE/CYC-0090-recherche-c.md)) : « retrouvée par la bibliographie » pour le principe, publié en rang tensoriel ; ni le carnet ni la littérature lue ne contenaient la classification, le théorème du rang quatre ou l'hypothèse de doublement.
- **Limite signalée** : l'index par le sens datait d'avant la dernière révision de la fiche de cadrage quand le bibliothécaire l'a interrogé.

## Le cycle en image, et les réflexes des agents

On espérait qu'une voile taillée pour deux rames servirait aussi à trois. Trois équipages sont partis sans se parler et sont revenus avec la même réponse : cette voile ne se monte pas.

- **L'explorateur C**, parti de l'énoncé seul, a eu le meilleur réflexe : au lieu de chercher une écriture, il a classé toutes celles du petit cas, puis montré que le grand cas ne peut en accueillir aucune. Son argument est le seul qui se lise à la main.
- **L'explorateur A** a remarqué qu'il fallait réduire les deux blocs différemment : la réduction symétrique, la plus naturelle, cache l'obstruction.
- **Le contradicteur** a trouvé la phrase manquante de la preuve et, surtout, la limite de portée : dès que deux clauses se recouvrent, la conclusion peut tomber.
- **Le rédacteur** a refait la classification en arithmétique exacte, ce qui a refermé le point faible que C avait lui-même déclaré.

## Provenance et coûts

- **Rôles.** Protocole 2. Dix intervenants distincts, tous des agents Claude Opus : bibliothécaire, explorateurs A, B et C (C scellé jusqu'à la confrontation), seconde recherche, rédacteur, expérimentateur, contradicteur, formaliseur, auditeur. Direction : le lead de la route des blocs. Relectures d'origine interne : une relecture humaine ou par une autre famille de modèles est conseillée avant toute communication extérieure.
- **Coûts mesurés.** Bibliothécaire 300 634 tokens ; C 248 165 ; A 272 609 ; B 229 900 ; seconde recherche 197 324 ; rédacteur 362 594 (démonstration puis réponse) ; expérimentateur 226 869 ; formaliseur 175 386 ; contradicteur 266 666 ; auditeur 274 417. Total : 2 554 564 tokens, pour un plafond annoncé de 1,1 à 1,2 million. La session de direction n'est pas mesurée.
- **Incidents.** L'expérimentateur a été interrompu par une limite d'usage, puis relancé. En arrêtant un premier essai, il a tué par erreur les processus d'un calcul du rédacteur ; ce calcul a été relancé en entier et sa sortie est complète.
- **Pièce non figée.** Le registre a refusé un second dépôt de démonstration : la version corrigée et la réponse de l'auteur sont rattachées au cycle par leurs empreintes, citées dans la décision de clôture.

## Pièces

[Énoncé](../../../laboratoire/01_PROBLEM/cycle-0090/spec.md) · [Carte](../../../laboratoire/01_PROBLEM/cycle-0090/carte.md) · [Exploration A](../../../laboratoire/03_EXPLORATION/CYC-0090-A.md) · [Exploration B](../../../laboratoire/03_EXPLORATION/CYC-0090-B.md) · [Confrontation](../../../laboratoire/03_EXPLORATION/CYC-0090-confrontation.md) · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0090.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0090-critique.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0090-audit.md) · [Programmes](../../../laboratoire/07_EXPERIMENTS/CYC-0090) · [Mémoire des échecs, C-517](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct|Blocage · Recoller des blocs par leurs frontières peut-il coûter moins que lire le fichier d’un seul tenant ?]] (résout par la négative, pour les clauses sans variable commune, la question restée ouverte des deux clauses ternaires en moins de quatre termes, posée dans)
- précise : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (précise que regrouper par paires des clauses ternaires disjointes ne fait rien gagner sur les 2ᵗ termes de l'inclusion-exclusion de)
- précise : [[1 - Fiches de fond/19-comptage-structure|Quelle amélioration viser sur le comptage de clauses et de parités ?]] (borne ce qu'un regroupement de clauses rapporte sur une famille à parités de largeur quelconque, trois termes pour deux clauses binaires et quatre pour deux ternaires, cible posée dans)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-08-deux-clauses-ternaires-exigent-quatre-termes.md`](../../../fiches/2026-12-08-deux-clauses-ternaires-exigent-quatre-termes.md)
