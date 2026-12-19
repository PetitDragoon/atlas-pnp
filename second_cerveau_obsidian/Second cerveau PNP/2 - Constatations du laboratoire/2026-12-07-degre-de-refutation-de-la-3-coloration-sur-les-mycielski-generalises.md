---
aliases:
  - "Le degré d'une réfutation algébrique de la 3-coloration des graphes de Mycielski généralisés reste 3 sur 𝔽₂ ; sur ℚ, il croît au plus linéairement, et la croissance n'est pas démontrée"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises.md"
---

# Le degré d'une réfutation algébrique de la 3-coloration des graphes de Mycielski généralisés reste 3 sur 𝔽₂ ; sur ℚ, il croît au plus linéairement, et la croissance n'est pas démontrée

Statut — Résultat du cycle CYC-0087 (protocole 2), route « Montrer qu'une réfutation est longue », transformation T3 de la [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|fiche de cadrage]]. Le majorant sur 𝔽₂ est démontré en Lean pour tous k, r ; le reste est démontré à la main, relu par un contradicteur et audité : niveau 4 pour le majorant sur 𝔽₂, niveau 3 pour le théorème 1 complet, les bornes sur ℚ et la proposition 2.6, niveau 2 pour la monotonie, niveau 1 pour le lemme L(d). Affirmations C-499 à C-503 du registre. Résultat sur une famille et un codage : il ne dit rien de P contre NP. **Le résultat sur 𝔽₂ (degré 3) est pour l'essentiel un corollaire de De Loera, Hillar, Malkin et Omar (2010, théorème 2.1) et de la structure de quadrangulation du plan projectif (Youngs 1996), comme l'a établi le bibliothécaire du cycle ; le résultat propre du cycle est du côté de ℚ.**
Relevé — 2026-12-07  
Mots-clés — Mission Floki, cycle 87, Nullstellensatz, calcul polynomial, degré de réfutation, 3-coloration, graphes de Mycielski généralisés, cycle impair, enroulement, caractéristique 2, caractéristique 0, design, graphe de transfert, graphe exponentiel, homomorphisme de graphes, Lean
Concepts — borne, transfert, verification
Repasse — 2026-12-07, lead de la route des preuves (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Faut-il des polynômes de degré de plus en plus grand pour prouver que des graphes bâtis par étages autour d'un cycle impair ne sont pas coloriables en trois couleurs ?** Non, si l'on calcule modulo 2 : le degré 3 suffit toujours, et le degré 2 ne suffit jamais. Avec des nombres rationnels, il faut au moins 5 partout, au plus un nombre qui grandit linéairement, et on ne sait pas encore si le degré croît sans borne.

**D'où vient la différence entre calculer modulo 2 et calculer avec des fractions ?** Le long du cycle de base, chaque arête fait monter ou descendre la couleur d'un cran. Un calcul de degré 3 montre que les montées sont exactement la moitié des pas. Le cycle a un nombre impair de pas : modulo 2, c'est déjà une contradiction. Avec des fractions, il reste à prouver qu'un nombre de pas ne peut pas être une demi-unité, et ce fait de parité coûte un degré qui grandit avec la longueur.

**Qu'est-ce qui manque pour conclure sur ℚ ?** Une fausse loi de probabilité sur les colorations des petits morceaux du graphe, cohérente jusqu'à un degré qui grandit : un « design ». Il doit avoir des dénominateurs pairs, sinon il marcherait aussi modulo 2, où il n'existe pas.

## En mots simples

Floki devait savoir si la carte du chemin impossible s'allonge quand l'archipel grandit. Les îles forment un anneau d'un nombre impair d'îles, avec des étages et un phare au centre. On ne peut pas les peindre en trois couleurs sans que deux voisines se ressemblent.

Avec une boussole qui ne lit que « pair ou impair », la preuve tient toujours en trois lignes, quelle que soit la taille de l'anneau. Trois équipages l'ont trouvée séparément, et le vérificateur Lean l'a contrôlée pour tous les archipels de la famille.

Avec une boussole qui lit les fractions, la carte s'allonge peut-être. Elle ne s'allonge jamais plus vite que l'anneau. Le seul indice d'allongement est l'archipel nº 4, à 37 îles, qu'aucune carte de degré 5 ne couvre quand on calcule modulo deux grands nombres premiers.

## Ce qui manquait

- **Familles** — algébrisation, invariants
- **Sphère de départ** — complexité et algorithmes (complexité des preuves : degré du Nullstellensatz et du calcul polynomial)
- **Sphère d'accueil** — combinatoire et graphes (graphes de Mycielski généralisés, graphe de transfert des colonnes, graphe exponentiel K₃^H) ; géométrie et topologie (quadrangulation du plan projectif, enroulement)
- **Outil** — Pour le majorant, l'enroulement le long d'un cycle impair, transporté par des identités locales de degré 3 sur ℤ ; pour le minorant, des designs (fonctionnelles duales), dont l'existence équivaut à l'absence de réfutation — ancrage : « il existe une identité entière 2T(C₀) − (2k + 1) = Σ g_p·p de degré 3 »
- **Hypothèse qui rend l'outil applicable** — Le graphe doit contenir des 4-cycles qui relient le cycle impair au sommet central : c'est la structure de Mycielski. Pour un graphe 4-chromatique sans 4-cycle, la voie de l'identité est vide (critique, portée).
- **Forme d'obstacle levé** — Sur 𝔽₂ : l'« échelle sans borne » n'existe pas pour cette famille et ce codage. Sur ℚ : la croissance est bornée par une fonction linéaire, et elle ne peut venir que du régime où le nombre d'étages r grandit.
- **Ce que l'outil ne donne pas** — Aucun minorant au-delà de 3, sur aucun corps.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet. Il s'agit d'une borne pour un système de preuve fixé, sur une famille fixée, pas d'une séparation de classes.

## Résultat

| Énoncé | Contenu | Statut |
|---|---|---|
| Théorème 1, minorant | Aucune réfutation NS ni PC de degré 2 pour la 3-coloration d'un graphe quelconque, sur tout corps | démontré (trois explorateurs, rédacteur), relu par le contradicteur |
| Théorème 1, majorant | Pour tous k, r ≥ 1, il existe une identité entière 2T(C₀) − (2k + 1) = Σ g_p·p de degré 3, qui n'emploie que les axiomes (S) et (A) ; modulo 2, c'est une réfutation | démontré ; **vérifié par Lean 4.24.0** (`Cyc87.majorant_F2`, cible figée avant la démonstration) ; le passage « identité en tout point de ℤ^m ⇒ identité dans ℤ[x] » reste hors de Lean |
| Théorème 1 | d_NS^{𝔽₂}(G_{k,r}) = d_PC^{𝔽₂}(G_{k,r}) = 3 pour tous k, r ≥ 1 | démontré ; pour l'essentiel corollaire de De Loera et coauteurs 2010 (théorème 2.1) et de Youngs 1996 ; apport propre : codage booléen, certificat entier, vérification Lean |
| Généralisation (critique) | d^{𝔽₂}(M_r(G)) = 3 pour tout graphe G non biparti, et pour toute image homomorphe d'un G_{k,r} | démontré par le contradicteur, non audité séparément |
| Théorème 2 (c) | Sur ℚ : d_NS ≤ min(2k + 4, r + 5) et d_PC ≤ min(2k + 3, r + 4) ; sur la diagonale G_{k,k−1}, au plus k + 4 | démontré (corrige la borne 2r + 6 de l'exploration B) |
| Théorème R | r ≤ 2 : d_NS ≤ 5 et d_PC ≤ 4 pour tout k, en caractéristique ≠ 2, 3 | démontré, certificat local entier extrait et vérifié |
| Proposition 2.6 | Sur tout corps, y compris 𝔽₃ : d_NS ≤ 4r + 7, uniformément en k ; ≤ 6 et ≤ 8 pour r = 1 et 2 | démontré (idée de l'explorateur C, rendue rigoureuse par le rédacteur) |
| Monotonie | Si G → H est un homomorphisme, alors d(H) ≤ d(G). Avec G_{k,r} → G_{k',r} (k ≥ k') et G_{k,r} → G_{k,r−2} : **d_NS^ℚ(G_{k,r}) ≥ 5 pour tous k ≥ 2, r ≥ 1**, d_NS^ℚ(G_{k,1}) = d_NS^ℚ(G_{k,2}) = 5, et 5 ≤ d_NS^ℚ(G_{k,k−1}) ≤ k + 4. La question 1 sur ℚ équivaut à D_r → ∞, où D_r est la limite en k à r fixé | proposé par le contradicteur, démontré et prolongé par l'auditeur ; niveau 2 (à relire par un tiers) |
| Obstruction 2-adique | Tout design de degré ≥ 3 sur ℚ a un dénominateur pair | démontré |
| Lemme L(d) | Existence, pour tout d, de designs de degré d sur G_{k,k−1} pour k assez grand | **ouvert** |
| Petits cas | G_{2,1} : 3 (𝔽₂), 5 (𝔽₃), 5 (ℚ exact) ; G_{3,2} : 3, 5, 5 (ℚ exact) ; G_{1,1} : 4 (ℚ) ; G_{4,3} : ≥ 6 modulo 1 000 003 et 999 983 (substitut de ℚ) | calculé, trois solveurs distincts concordants |
| Rapport extérieur | Le témoin de pequalnp (G_{3,2} indécidé au degré 4, réfuté au degré 5) coïncide avec les valeurs sur 𝔽₃ et sur ℚ, pas avec 𝔽₂ | calculé |

## Ce que le carnet savait déjà

- **Avant le cycle.** Le carnet n'avait aucune fiche sur le degré du Nullstellensatz pour la coloration. Il avait la fiche de cadrage de la route, la [[2 - Constatations du laboratoire/2026-12-03-resolution-kneser-par-borsuk-ulam|fiche Kneser]] (bornes topologiques du nombre chromatique) et la [[2 - Constatations du laboratoire/2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np|fiche du démenti de pequalnp]].
- **Requêtes du bibliothécaire** (dossier de littérature du cycle, par les mots et par le sens). Elles ont retrouvé De Loera, Hillar, Malkin et Omar (2010, théorème 2.1) : leur critère du degré 1 sur 𝔽₂, au codage de Bayer, se transpose au codage booléen et donne déjà le cas du graphe de Grötzsch (G_{2,1}).
- **Seconde recherche avec les mots de C** (5 questions par le sens, 8 requêtes par les mots, 11 recherches web). Le graphe de transfert des colonnes est le graphe exponentiel K₃^{H_r} de Tardif (2001) et de Simons (2016). Le passage à une borne de degré n'avait d'antécédent nulle part.
- **Antériorité du résultat sur 𝔽₂.** Le bibliothécaire l'a établie avant les explorations : le théorème 2.1 de De Loera, Hillar, Malkin et Omar (2010), qui caractérise le degré 1 sur 𝔽₂ par des familles de 4-cycles de parité impaire, s'applique à toute quadrangulation non bipartie du plan projectif, et les G_{k,r} en sont (Youngs 1996). **Le degré 3 sur 𝔽₂ en est pour l'essentiel un corollaire.** Le contradicteur a ajouté Li, Lowenstein et Omar (2016), lu en entier le 7 décembre 2026 avec l'accord de l'auteur du carnet (copie dans `bibliotheque/03-complexite-des-preuves/li-lowenstein-omar-2016/`). Au codage de Bayer sur GF(2), leur théorème 1.6 dit qu'un graphe se réfute au premier degré si et seulement s'il est « couvert par des chemins de longueur 2 » : chaque arête est dans un nombre pair de chemins, chaque paire non adjacente est extrémité d'un nombre pair de chemins, et un compte de parité sur les sommets du milieu est impair. Notre identité de degré 3 est faite des mêmes briques : les identités E2 portent sur des chemins de longueur 2, et l'imparité finale est la même parité. Un calcul de la direction (`laboratoire/07_EXPERIMENTS/CYC-0087/direction/couverture_chemins.py`, élimination sur GF(2)) montre que tous les G_{k,r} avec k, r ≤ 4 satisfont leur critère, et que les contrôles négatifs (C₅, G_{k,r} privé d'une arête) échouent ; la roue W₅ de leur exemple 1.7 passe. L'article ne nomme pas les graphes de Mycielski ; ses tableaux couvrent tous les graphes 4-critiques d'au plus 12 sommets, donc G_{1,1} et G_{2,1}. Il donne aussi la monotonie pour les sous-graphes (lemme 3.3, repris du lemme 3.14 de De Loera, Lee, Margulies et Onn 2009) : la monotonie par homomorphisme du cycle en est une extension. Enfin, son problème 3.4 (trouver un graphe de degré > 4 au codage de Bayer, sur un corps fini) était ouvert à sa parution. Ce qui est propre au cycle sur 𝔽₂ se réduit au codage booléen, au certificat entier qui n'emploie que (S) et (A), et à la vérification Lean. **Le résultat propre du cycle est du côté de ℚ** : bornes min(2k + 4, r + 5), borne 4r + 7 sur tout corps, monotonie, obstruction 2-adique et lemme L(d) nommé.
- **Échelle.** Des familles explicites de degré linéaire existent déjà (Lauria et Nordström 2017 ; Conneryd et coauteurs 2023). Ce cycle ne fournit pas de nouvelle borne inférieure.

## Ce qui débloquerait

- **L'ingrédient manquant, nommé :** un design de degré croissant sur ℚ, à dénominateurs pairs. Il doit reproduire, sur toutes les fenêtres de taille d, l'annulation de signe global que montre le modèle de Potts associé (nul sur le plan projectif, positif sur son revêtement, la sphère).
- **La question qui réoriente la suite :** la limite D_r = lim_k d^ℚ(G_{k,r}) tend-elle vers l'infini avec r ? Les valeurs connues sont D_1 ≤ 5 et D_2 ≤ 5 ; le calcul modulo p donne D_3 ≥ 6.
- **Le trou du troisième mécanisme :** sur 𝔽₃, le degré mesuré vaut 5, alors que les voies démontrées donnent seulement 6, 8 et 11 pour r = 1, 2, 3.
- **Sources à chercher** (consigne « rester adaptatif ») : constructions de designs à dénominateurs pairs ou de pseudo-mesures signées dans d'autres branches. Pistes : les pseudo-distributions de la hiérarchie de Lasserre et de la somme de carrés pour Tseitin modulo p (Grigoriev 2001), le modèle de Potts antiferromagnétique à 3 états et ses zéros sur les surfaces non orientables, et les designs de Buss et Pitassi pour le principe de comptage modulo q.

## Décision de recherche

- **Si le lemme L(d) est démontré.**
  - On tient une famille explicite dont le degré sur ℚ croît sans borne, alors qu'il vaut 3 sur 𝔽₂. La croissance est au plus linéaire, puisque le degré vaut au plus k + 4 sur la diagonale.
  - La décision qui change : la route ouvre un cycle sur le calcul polynomial, puis sur la taille, selon le critère de réexamen des notes de la direction. La transformation T3 est alors conservée sur ℚ comme outil de minoration, avec un design tiré de l'annulation de signe topologique.
  - Ce ne serait pas une meilleure borne que Lauria et Nordström (2017). Ce serait un mécanisme nouveau : une minoration qui sépare la caractéristique 0 de la caractéristique 2 sur une même famille.
- **Résultats qui feraient abandonner la voie sur ℚ.**
  - Une famille de réfutations de degré borné par une constante D pour tous les G_{k,r}, c'est-à-dire D_r borné. Par monotonie, il suffit de la donner pour chaque r et k grand.
  - Ou bien un calcul exact sur ℚ qui ramène G_{4,3} au degré 5, ce qui ferait de « ≥ 6 modulo p » un artefact, avec l'identification du troisième mécanisme sous une forme qui se généralise en r.
  - Dans les deux cas, T3 se ferme pour ce codage sur tous les corps, et la route revient à la fiche de cadrage.

## Pièces

[Énoncé](../../../laboratoire/01_PROBLEM/cycle-0087/spec.md) · [Littérature](../../../laboratoire/02_LITERATURE/CYC-0087-litterature.md) · [Seconde recherche](../../../laboratoire/02_LITERATURE/CYC-0087-recherche-c.md) · [Confrontation](../../../laboratoire/03_EXPLORATION/CYC-0087-confrontation.md) · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0087.md) · [Expérience](../../../laboratoire/07_EXPERIMENTS/CYC-0087/experience.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0087-critique.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0087-audit.md) · [Formalisation Lean](../../../laboratoire/06_LEAN/CYC-0087/formalisation.md) · [Cible figée](../../../laboratoire/06_LEAN/CYC-0087/cible.lean.txt)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (précise la question transformée : non sur 𝔽₂ (degré 3), ouverte sur ℚ (5 ≤ degré ≤ min(2k + 4, r + 5)), posée dans)
- résout : [[2 - Constatations du laboratoire/2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np|Ce que pequalnp.com apporte le 6 décembre 2026 : tranche de clique, démenti d'une annonce de P = NP, production en série]] (explique par la caractéristique impaire ou nulle le témoin de pequalnp (G_{3,2}, degré 5) relevé dans)
- s'appuie sur : [[1 - Fiches de fond/09-complexite-preuves|Quelle borne sur les preuves suffirait à séparer P et NP ?]] (s'appuie sur le critère dual du Nullstellensatz (designs) pour borner le degré sur une famille explicite, présenté dans)
- précise : [[1 - Fiches de fond/10-parites|Une borne assistée par IA sur les preuves qui manipulent des parités]] (isole la parité de l'enroulement comme ce qui sépare la caractéristique 2 de la caractéristique 0, en regard de)
- compare : [[2 - Constatations du laboratoire/2026-12-03-resolution-kneser-par-borsuk-ulam|Résolution · Pourquoi faut-il n − 2k + 2 couleurs pour séparer les parties disjointes, quand tous les comptages en promettent beaucoup moins ?]] (compare la borne topologique du nombre chromatique au degré de réfutation : la topologie garantit l'absence de coloration sans forcer un degré élevé sur 𝔽₂, d'après)
- compare : [[2 - Constatations du laboratoire/2026-11-29-blocage-certificat-qui-paie-les-recouvrements|Blocage · Un certificat qui ne regarde que quelques règles à la fois peut-il prouver qu’il n’y a aucune solution ?]] (rapproche le degré constant sur 𝔽₂ du certificat de degré croissant du cycle 32, décrit dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises.md`](../../../fiches/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises.md)
