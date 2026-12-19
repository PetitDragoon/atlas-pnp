---
aliases:
  - "Quelle densité peut fournir un détecteur unilatéral de tables faciles ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-detecteur-unilateral-boules-et-circuits.md"
---

# Quelle densité peut fournir un détecteur unilatéral de tables faciles ?

Statut — Bornes inconditionnelles sur les boules de Hamming de Chow, seuil exact du montage par copies et implications conditionnelles pour les DAG généraux. La marge ordinaire de C-411 reste ouverte.  
Relevé — 2026-11-29  
Mots-clés — C-411, Gap-MCSP, détecteur unilatéral, Chow, Razborov et Rudich, approximation, boule de Hamming, parités, densité, circuit général  
Concepts — borne, barriere, comptage, uniforme
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Quelle proportion de tables peut-on rejeter sans jamais écarter une table produite par un petit circuit ?** Pour un test qui rejette toutes les tables à distance bornée d’un centre, une table facile se trouve toujours assez près du centre pour limiter le rayon permis. La proportion rejetée est alors trop petite, même en répétant ce test sur des faces disjointes dans le budget fixé. Le seuil nécessaire à ces répétitions se calcule exactement.

**Pourquoi un centre de Hamming choisi comme conseil échoue-t-il ?** Chaque centre est proche d’un producteur facile. Une quadratique fournit des signes à quatre évaluations indépendantes. Une fonction sur d bits, de coût ≤m, choisit ensuite le signe favorable dans chacun de 2^d blocs. On peut prendre 2^d de l’ordre de m log m. La queue binomiale majore la densité de toute boule disjointe par 2^(−Ω(m log m)). Un argument de volume atteint le même ordre dans l’exposant à j=k. Le même plafond vaut en demandant seulement que la boule évite la vraie projection du support masqué. Deux bits fixés à un sur une face propre permettent de relever la correction locale en une fonction nulle sur tous les pivots (deux portes), et le masque extérieur donne toute quadratique locale. Reconnaître la boule coûte O(W) portes. Même 2ⁿ copies ont un rejet cumulé tendant vers zéro pour tout β fixé. Au test à n=320, β=1/4, j=40, il faut rejeter plus de 2^−122, tandis qu’une boule sûre a une densité inférieure à 2^(−258 180 334). [Calcul rejouable](../../../laboratoire/07_EXPERIMENTS/CYC-0068/experience.py) · [Chow, théorème 5](https://timothychow.net/almost.pdf#page=8) · [Approximation de fonctions booléennes, Andreev, Clementi et Rolim](https://eccc.weizmann.ac.il/report/1995/041/)

**Quelle propriété changerait le verdict ?** À j=k, une seule face suffit si l’on peut décider l’appartenance à E_u dans le budget extérieur n2ⁿ. L’inclusion E_u⊆E_b donne déjà la densité uniforme requise. Une autre possibilité est une sous-propriété disjointe de tous les producteurs de taille 2^(σj), reconnaissable par des DAG de taille C W^d et de densité ≥c₀W^(−a) à toutes les grandes arités, avec des constantes fixes et σ>0. L’amplification donne alors des témoins pour chaque 0<β≤min(1/4,σ/(d+a)), y compris à l’égalité par un ajustement logarithmique de la dimension de face. Réciproquement une queue de témoins ordinaires à un seul β₀ relève, par le quotient, une telle propriété sur les tables complètes. La faible acceptation de ces couvertures se transporte à chaque β<β₀. Une longueur isolée ou une seule sous-suite lacunaire ne fournit pas cette prémisse de queue. La barrière publiée de Razborov et Rudich dépend d’une hypothèse de dureté cryptographique. [CYC-0063, réduction exacte à une couverture](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0063.md) · [[1 - Fiches de fond/03-preuves-naturelles|Fiche 03]] · [Razborov et Rudich, source primaire](https://eccc.weizmann.ac.il/report/1994/010/)

## En mots simples

On voudrait reconnaître toutes les tables faciles tout en rejetant une grande partie des autres. Une idée est de choisir une table de référence et de rejeter les tables qui lui ressemblent assez. Mais tout centre possible est déjà proche d’une table facile, ce qui oblige à restreindre le voisinage rejeté. Même en répétant ce test sur de nombreuses parties disjointes, on rejette trop peu de tables. Un autre test conviendrait si on savait le calculer avec le nombre de portes autorisé.

## Ce qui a débloqué

- **Familles** — approximation, probabilités
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Approcher tout centre par une table facile, puis convertir la distance obtenue en borne de densité sous la loi uniforme.
- **Sphère d’accueil** — probabilités
- **Outil** — Utiliser une quadratique à quatre évaluations indépendantes et choisir le signe favorable bloc par bloc. — ancrage : « Une quadratique fournit des signes à quatre évaluations indépendantes. Une fonction sur d bits, de coût ≤m, choisit ensuite le signe favorable dans chacun de 2^d blocs. »
- **Hypothèse qui rend l’outil applicable** — La boule de rejet doit éviter toutes les tables de coût producteur au plus égal au seuil local. — ancrage : « Pour W=2^j, le lecteur de g portes ordinaires doit accepter toute table de coût producteur u=m+j²+1 ou moins. »
- **Forme d’obstacle levé** — La proximité d’une table facile avec chaque centre limite assez le rejet pour faire échouer même de très nombreuses copies. — ancrage : « Même 2ⁿ copies ont un rejet cumulé tendant vers zéro pour tout β fixé. »
- **Ce que l’outil ne donne pas** — Un test exact de l’appartenance à l’ensemble des tables faciles aurait la densité requise sur une face. Sa réalisation en portes ordinaires dans le budget reste ouverte.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : soumis (pour la propriété dense, reconnaissable et exclusive à toute grande arité, sous l’hypothèse cryptographique de Razborov et Rudich, théorème 4.1, application démontrée au § 6 de la démonstration citée) ; algébrisation : non analysé

## Portée du cycle

Cycle clos au niveau 3 pour les résultats locaux et les implications. [Registre C-434 à C-440](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-434) · [Audit de CYC-0068](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0068-audit.md)

## Autres questions

**Quelle densité locale permet de faire échouer la marge stricte ?** Fixer c=10, β∈(0,1/4], γ=β/2, puis la longueur n admissible. Pour W=2^j, le lecteur de g portes ordinaires doit accepter toute table de coût producteur u=m+j²+1 ou moins. Avec t copies sur des faces disjointes du quotient, le coût vaut t(g+1)−1 et le rejet local requis est α≥1−δ_k^(1/t). Le feuilletage parallèle permet 2^(n−j)−(n−j)−1 copies avant de payer les portes. Le nombre peut augmenter si l’on change l’orientation des faces. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0068.md)

**Que gagne une description par systèmes de parités ?** Si le rejet est une union de q systèmes affines et j≥2, sa densité est ≤q·2^(−h−1) avec h=min(W,⌊(u+1)/j⌋). Tout système cohérent de rang ≤h admet une solution de poids ≤h dont les positions à un se codent par un circuit de taille ≤u. À β fixé, même 2^poly(n) systèmes par copie sont trop peu nombreux sur la queue. La taille d’un DAG général ne donne pas un tel plafond sur les feuilles de parité. [Preuve, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0068.md)

## Liaisons

- remplace : [[2 - Constatations du laboratoire/2026-11-28-marge-stricte-couverture-support-masque|Quel lecteur pourrait faire échouer la marge stricte de C-411 ?]] (remplace le rejet d’une demi-table uniforme par le seuil exact des faces de)
- compare : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (compare la couverture quantitative des producteurs exponentiels à la notion d’utilité de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-detecteur-unilateral-boules-et-circuits.md`](../../../fiches/2026-11-29-detecteur-unilateral-boules-et-circuits.md)
