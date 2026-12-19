# CYC-0096 · Confrontation : 3d hors de la caractéristique 2, 2d en caractéristique 2, et un lemme de contraction en toute caractéristique

## Questions et réponses

**Les trois explorations s'accordent-elles ?** Oui, sur les valeurs, et chacune les obtient par ses propres calculs et ses propres programmes.
- D_F(T) = 3d si car F ≠ 2, et D_F(T) = 2d si car F = 2, pour tous les témoins.
- Le degré ne voit pas le rang limite : au format 2 × 2 × 3, W complété et S ont le même degré.

**Qu'apporte chacune en propre ?**
- **A** démontre, en toute caractéristique, le lemme qui manquait pour d ≥ 4. Ce lemme dit que tout T de rang > 2 dont les aplatissements sont de rang ≤ 2 se contracte sur W. A en déduit le théorème pour tout d, et donne un critère exact du degré 2d.
- **B** fournit le tableau de valeurs le plus complet, avec certificats et témoins duaux revérifiés, et une énumération exhaustive au format 2⁴ sur 𝔽₂, 𝔽₃ et 𝔽₄.
- **C** isole l'obstruction arithmétique : au niveau 1, 2·TᵀCT = 0. Il construit en caractéristique 2 un certificat par une quadrique nulle sur les tenseurs de rang un.

**L'annonce de Xie 2026 tient-elle ?** Oui sur ℚ et sur 𝔽_p pour p impair, avec une preuve qui se passe des théorèmes de caractéristique 0 qu'elle importait. Non sur 𝔽₂, où elle est fausse pour **tout** tenseur de rang > 2. La direction l'a vérifié indépendamment sur W : un certificat de degré 6 dont la somme vaut exactement 1 dans 𝔽₂[V] (`laboratoire/07_EXPERIMENTS/CYC-0096/direction/verif_w_f2.py`).

## Pièces ouvertes

Les trois rapports sont ouverts ensemble à la phase 5 :
- A : laboratoire/03_EXPLORATION/CYC-0096-A.md, empreinte 04f34f04…3528 ;
- B : CYC-0096-B.md, empreinte ab406904…c7ca ;
- C : CYC-0096-C.md, empreinte c1bddf45…47f6.

Les autres pièces :
- la littérature : CYC-0096-litterature.md, empreinte 9a62cb2e…1344 ;
- la seconde recherche : CYC-0096-recherche-c.md, empreinte c084a1b7…dbe5.

Il n'y a pas eu de générateurs, donc pas de dépôt `recuperation`.

## Prémisses communes

1. **Graduation par étiquette.** Les trois explorations l'utilisent : A la note F2, B l'appelle « graduation fine », C en fait son lemme 1. Elle donne D ∈ dℤ, et elle permet de chercher les certificats parmi les monômes équilibrés.
2. **Restriction et transport.** Si T′ = (⊗A_t)T, alors D(T) ≤ D(T′). Le regroupement des modes transporte un certificat d'ordre m en un certificat d'ordre d. C'est le lemme A.5 de Xie, généralisé : lemmes 3 et 4 de C, lemme R de B, §3 de A.
3. **Deux certificats de base entiers.** Celui de I₃ en degré 6 (mineur 3 × 3) et celui de W en degré 9. Ils sont donc valables sur tout corps.
4. **Extension des scalaires.** D_F = D_{F̄}, par l'algèbre linéaire.

Les trois explorations partagent ces prémisses : ce sont des faits élémentaires, refaits séparément, et non une source commune de biais. Le biais possible est ailleurs : les trois rapports viennent de la même famille de modèles (claude-opus-5-5). Le contradicteur et l'auditeur en tiendront compte.

## Mécanismes distincts

| Point | A | B | C |
|---|---|---|---|
| Minorant 3d (car ≠ 2) | forme L de Xie, valeurs dans ℤ[1/2] | témoin « moitié-moitié » a₁ = a₂ = T/2, universel | niveau 1 : C′ = −Cᵀ, (C + Cᵀ)T = 0, d'où 2·TᵀCT = 0 contre −1 |
| Majorant, aplatissement de rang ≥ 3 | télescopage A.2 | calcul | regroupement en 2 paquets, puis I₃ |
| Majorant, cas B, d ≥ 4 | **lemme B démontré en toute caractéristique** (concision, regroupement des modes 3..d, faisceau 2 × 2, choix de formes 0–1 par minimalité) | énumération exhaustive 2⁴ sur 𝔽₂, 𝔽₃, 𝔽₄ : aucun tenseur sans contraction vers W | lemme L cité de mémoire en caractéristique 0, ouvert en caractéristique p |
| Caractéristique 2 | critère exact (§4) : D > 2d si et seulement s'il existe a₁ + a₂ = T avec mêmes mineurs 2 × 2 ; contradiction 0 = 3 = 1 dès un aplatissement de rang ≥ 3 ; certificat explicite de I₃ via 1 − 2y₁ ∈ I | valeurs 2d calculées pour tous les témoins | quadrique q nulle sur Segre, B(T, ·) = 0, q(T) ≠ 0 (q = σ₂ pour I₃, somme de trois mineurs pour W) ; le certificat entier de W en degré 9 se réduit modulo 2 en celui de degré 6 |
| r ≥ 3 | I₄ : 6 sur 𝔽₂ et 𝔽₃, 8 pour p ≥ 5 ; I₅ : 6 sur 𝔽₃ | — | minorant 3d pour r ≥ 3 en toute caractéristique ; I₄ et un tenseur 2 × 2 × 4 chutent sur 𝔽₂ et 𝔽₃ |

**Doublons.** Le critère du degré 2d de A (§4) et le critère quadratique de C décrivent le même espace dual, l'un par ses solutions, l'autre par ses certificats. Les valeurs de B recoupent celles de A et de C cellule par cellule : aucune divergence sur les douze cases communes (six témoins × deux familles de corps).

**Une divergence d'interprétation, pas de valeur.** Pour r ≥ 3, A écrit qu'on « ne peut pas en déduire une règle car p ≤ r ». C et la seconde recherche proposent la frontière « chute si et seulement si car F ≤ r ». Les données de A sur I₅ en laissent un cas ouvert : D_{𝔽₂}(I₅) ∈ {8, 10}. C'est un test, noté plus bas.

## Idée de C

- **Idée.** Le « 3 » de 3d est arithmétique et non géométrique. Au niveau 1, la seule obstruction est le facteur 2. En caractéristique 2, une quadrique nulle sur les tenseurs de rang un, dont la forme polaire a T dans son radical et q(T) ≠ 0, donne un certificat de degré 2d.
- **Seconde recherche.** Verdict : **non retrouvée après la seconde recherche** pour le cœur, c'est-à-dire le certificat de degré 2d en caractéristique 2 et la réfutation de « 3d » sur 𝔽₂. Le reste était déjà dans le carnet par le dossier de littérature : la graduation (lemme A.3 de Xie), le regroupement (lemme A.5 généralisé), et l'obstruction de niveau 1 (même facteur 2 que le dénominateur de la forme L).
- **Source la plus proche.** Havlicek, Odehnal et Saniga 2012 construisent, en caractéristique 2, une quadrique contenant la variété de Segre de (F²)^{⊗m}. Elle est régulière et ne parle d'aucun certificat.
- **Test de la seconde recherche.** La frontière « car F ≤ r » pour r ≥ 3, à éprouver sur I₅ en caractéristique 2.
- **Ce que l'idée est devenue.** Elle est **retenue**. Le théorème de caractéristique 2 en est le cœur, et A en donne une seconde preuve, par le critère dual, qui la confirme. La direction conserve l'idée de C comme idée absente du carnet (`idee-c-absente`).

## Choix de la piste et ce que doit faire la démonstration

**Piste retenue.** Un seul théorème, à rédiger d'un tenant :

> **Théorème.** Soit F un corps, d ≥ 2, et T un tenseur d'ordre d sur F, de rang > 2 sur F̄. Alors D_F(T) = 3d si car F ≠ 2, et D_F(T) = 2d si car F = 2.

La démonstration assemble cinq pièces :
- la graduation et l'extension des scalaires ;
- le minorant, par l'obstruction de niveau 1 de C ou par le témoin moitié-moitié de B, en donnant les deux ;
- le majorant du cas A, par le regroupement en deux paquets et I₃ ;
- le lemme B de A, rédigé complètement, avec le transport du certificat de W ;
- la caractéristique 2 : minorant par la graduation, majorant par le certificat de I₃ (cas A) et celui de W (cas B), transportés.

Corollaire : la question 2. Le degré ne voit pas le rang limite, sur aucun corps.

**Expérience.** Elle consolide le rejeu des trois dossiers :
- les certificats et les témoins de tous les témoins, sur ℚ, 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇ et 𝔽₁₀₀₀₀₀₃ ;
- l'énumération du lemme B ;
- les cas r = 3 et 4.

Un expérimentateur distinct des explorateurs rejoue tout depuis zéro, sans modifier les dossiers A, B et C. Il tranche D_{𝔽₂}(I₅), 8 ou 10, si c'est faisable.

**Hors de la preuve, marqué comme conjecture :** la chute pour r ≥ 3 quand car F ≤ r.

## Décision de recherche

1. **Si la piste réussit, quelle décision change ?**
   - La question (a) du cadrage T2 se ferme. Le degré du Nullstellensatz à deux termes, à variables libres, ne voit pas le rang limite, sur aucun corps. Il ne dépend que de d et de la caractéristique.
   - La piste « le degré voit le rang limite » s'arrête pour r = 2. Elle ne survit, éventuellement, que pour r ≥ 3, dans la zone car F ≤ r, et pour le faisceau nilpotent de Xie (3m + 3 ≤ δ ≤ 3m + 6).
   - La route des preuves bascule vers les questions (b1) et (b2) du cadrage, la taille en caractéristique impaire, comme l'annonçait le critère d'arrêt de la piste.
   - Le carnet gagne deux choses : un contre-exemple vérifié à un théorème publié récemment, en caractéristique 2, et une preuve sans import de caractéristique 0.
2. **Quel résultat ferait prendre une autre direction ?**
   - Si le contradicteur casse le lemme B, il faut chercher un tenseur d'ordre ≥ 4, sur 𝔽̄_p, à aplatissements de rang ≤ 2 et sans contraction vers W, puis calculer son degré.
   - Si un tel tenseur a un degré ≠ 3d, le degré voit une structure que le rang limite ne voit pas, et la piste repart.
   - Pour l'idée de C, une autre direction viendrait d'un tenseur de caractéristique 2 sans quadrique adaptée, ce que le critère de A exclut si le lemme B tient. La première question qui jugera l'idée est donc la solidité du lemme B.

## Mémoire utile

Deux fiches du carnet ont servi, au sens du protocole 3 (pièces citées) :
- la fiche de Kunisky et Yu (2026-12-11-resolution-degre-sos-des-principes-du-rang.md), retrouvée par la requête « degré du Nullstellensatz et rang des tenseurs ». C'est un transfert démontré : le cas d = 2, degré 6, a servi de calibrage aux trois solveurs ;
- le cadrage T2 (2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md), corrections de l'étape 0, point 6. Il a fixé la convention de degré et l'ordre 3 comme premier cas informatif : il a changé une décision de recherche.
