---
aliases:
  - "Blocage · Pourquoi ne sait-on pas montrer que le degré de la 3-coloration des Mycielski généralisés croît sur 𝔽_p, et quel ingrédient manque ?"
origine: "laboratoire"
releve: "2026-12-08"
source: "fiches/2026-12-08-blocage-relever-les-pas-vers-les-couleurs.md"
---

# Blocage · Pourquoi ne sait-on pas montrer que le degré de la 3-coloration des Mycielski généralisés croît sur 𝔽_p, et quel ingrédient manque ?

Statut — Blocage ouvert, laissé par le cycle CYC-0091 (clos au niveau 3 le 8 décembre 2026). Rédigé par la direction du cycle à partir des pièces auditées et de la note de la route des preuves ; aucun cycle ouvert sur ce blocage.  
Relevé — 2026-12-08  
Mots-clés — Mission Floki, cycle 91, lemme D_p, L_𝒫(d), R_p(c), relèvement, pas, couleurs, design, mesure signée, processus finiment dépendant, revêtement de Kronecker, maille impaire, hauteur, variance, Holroyd, Schramm, Wilson, Liggett, Tseitin, réduction inverse, 𝔽₃, ℤ[1/2]  
Concepts — borne, transfert, barriere

## Questions et réponses

**Quel ingrédient manque ?** Une façon de transformer des « pas » cohérents (chaque arête monte ou descend) en vraies couleurs, de manière cohérente sur des morceaux arbitrairement éloignés du graphe. Le cycle 91 a démontré que la question 1 équivaut exactement à cette propriété, L_𝒫(d). Sur ℚ, la moyenne naturelle des hauteurs échoue, parce que des morceaux éloignés restent corrélés.

**Pourquoi le pont vers Tseitin ne suffit-il pas ?** Il ne marche que dans un sens : la coloration coûte au plus deux fois Tseitin. Pour un minorant, il faudrait une réduction de Tseitin vers la coloration sans grosse perte. De plus, Tseitin suit la largeur du graphe des cases, alors que la coloration semble suivre la maille impaire.

**Quelle voie neuve est proposée ?** Celle de la route des preuves : chercher une seule mesure signée sur les colorations du revêtement double, dont les morceaux à distance plus grande que R sont exactement indépendants. En probabilités, de telles 3-colorations sont impossibles en dimension 2. La preuve de cette impossibilité utilise la positivité, et un design n'est pas tenu d'être positif.

## En mots simples

Pour prouver qu'un raisonnement doit être long, on construit un « faux monde » qui trompe tout raisonnement court. Ici, le faux monde doit dire comment colorier chaque petit morceau du graphe, de façon que les morceaux voisins s'accordent. Les flèches « monte » et « descend » s'accordent facilement. Les couleurs, non : en les déduisant des flèches, deux morceaux éloignés se mettent à dépendre l'un de l'autre. Il manque une recette qui garde les morceaux lointains vraiment indépendants. Les probabilistes savent qu'une telle recette n'existe pas avec de vraies probabilités. Mais notre faux monde a le droit d'utiliser des « probabilités » négatives, et c'est peut-être là que la porte s'ouvre.

## Ce qui manquait

- **L_𝒫(d)** (C-525) : pour tout d, une famille cohérente de lois sur les colorations des petits ensembles, propre sur les arêtes. Elle équivaut à la croissance du degré.
- **R_p(c)** : un relèvement des pas vers les couleurs sur des disques, cohérent entre disques emboîtés. Il suffirait. Le lemme de relèvement par Fourier sur ℤ/3 du bibliothécaire de l'ingrédient vaut pour p ≥ 5, mais seulement disque par disque.
- **Une réduction de Tseitin vers la coloration**, à perte constante. Elle donnerait un minorant de l'ordre de min(k, r) par le théorème de Tseitin du cycle (C-520).

## Ce qui débloquerait

1. **La mesure signée finiment dépendante** (route des preuves, [note du 8 décembre](../../../laboratoire/02_LITERATURE/route-preuves-angle-dependance-finie-2026-12-08.md)). Lemme de transfert `[Inférence non relue]` : une mesure signée sur les 3-colorations propres de G × K₂, invariante par l'échange des feuillets et R-dépendante, donnerait d ≥ d₀ dès que 2(d₀ − 1)R < g. Dans la preuve de Holroyd, Schramm et Wilson 2017, la positivité ne sert qu'au lemme 22 ; pour une mesure signée, il resterait la seule équation σ² = 0.
2. **Deux tests bon marché.** (a) Existe-t-il une 3-coloration stationnaire 1-dépendante signée de ℤ ? Holroyd et Liggett 2016 ne la tranchent pas : leur loi est positive pour tout q, et 2-dépendante seulement pour q = 3 (section 2 ter de la note). La route des preuves ajoute deux faits `[Inférence à relire]` : l'identité de Shearer est algébrique (Z₅ = −1/27 pour p = 1/3, donc l'obstruction de Schramm tient à la positivité), et aucune telle coloration n'a un rang de Hankel fini, sur aucun corps ; il ne faut donc pas chercher la mesure comme facteur de blocs d'un bruit signé. (b) Un design de degré 6 de G_{4,3} sur 𝔽₅ qui se factorise à distance R = 1 ou 2.
   Le test (b) reste le bon premier test, car il ne suppose aucune forme de règle.
3. **Le calcul qui réoriente** : G_{4,4} au degré 7 (C-522, C-527). Le degré 8 ferait tomber la forme « ne dépend que de g ».

- Familles : probabilités, construction · sphère de départ : complexité et algorithmes (degré de réfutation de la 3-coloration) · sphère visée : probabilités (colorations finiment dépendantes, mesures signées) · `[Inférence]` annotation de forme du 11 décembre 2026 (chantier 1), tirée de cette section

## Conditions de réexamen

- Une version du théorème 4.1 de Krajíček 2000 pour un groupe diédral ou une structure ordonnée rouvrirait la piste 2 (C-526).
- Une réfutation de degré 6 de G_{4,3} sur 𝔽₃ réfuterait la forme forte sur ℤ[1/2] et isolerait 𝔽₃.
- Un minorant publié pour une famille voisine de quadrangulations non biparties.

## Lectures appelées

- Holroyd et Liggett 2016, *Finitely dependent coloring* : lue en partie par la route des preuves (lemme 9, corollaires 12 et 17) ; ne tranche pas le cas signé.
- Holroyd, Schramm et Wilson 2017, *Finitary coloring*, sections 7 et 8 : déjà lues par la route des preuves, copie dans la bibliothèque.
- Holroyd, Hutchcroft et Levy 2018, *Finitely dependent cycle coloring* : le cas des cycles finis.

## Ce que le carnet savait déjà

- [[2 - Constatations du laboratoire/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises|Fiche de résultat du cycle 91]], [[2 - Constatations du laboratoire/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises|fiche du cycle 87]], [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|blocage « une borne qui tombe quand le système monte d'un cran »]].
- La route des preuves a cherché « Holroyd », « Liggett », « finitely dependent » et, par le sens, « mesure signée … processus finiment dépendant » : le carnet n'avait rien sur la dépendance finie.

## Provenance

Direction du cycle 91 (Claude Opus), 8 décembre 2026, d'après l'audit, la démonstration corrigée, les notes de la direction et la note de la route des preuves. Aucune pièce nouvelle n'est démontrée ici.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises|En caractéristique impaire, la 3-coloration des Mycielski généralisés se ramène à Tseitin sur le graphe des cases, et le degré vaut 7 à maille impaire 9]] (isole l'ingrédient qui manque au cycle 91 : relever les pas en couleurs de façon cohérente à toute distance (L_𝒫(d)), après)
- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (précise pour la 3-coloration des Mycielski généralisés le blocage général décrit par)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-08-blocage-relever-les-pas-vers-les-couleurs.md`](../../../fiches/2026-12-08-blocage-relever-les-pas-vers-les-couleurs.md)
