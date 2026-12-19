---
aliases:
  - "Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/36-distinction-tables-masquees-gap-mcsp.md"
---

# Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ?

Statut — Hypothèse de CYC-0009 ouverte. Transfert conditionnel démontré sur papier et contrôles finis reproduits à l’ouverture.  
Relevé — 2026-11-27  
Mots-clés — Gap-MCSP, taille totale, circuits généraux, avantage de distinction, masque affine, variation totale, parité  
Concepts — modele, borne, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Comment exclure un petit circuit qui doit accepter toutes les tables faciles et rejeter toutes celles qui dépassent le seuil de taille ?** On tire des tables qui restent sous le seuil bas après masquage. Un circuit correct les accepte toujours, alors qu’il ne peut accepter qu’une fraction infime des tables uniformes. Une borne d’un quart sur cet écart pour tous les petits circuits les exclurait aux longueurs considérées assez grandes.

**Pourquoi un séparateur correct de Gap-MCSP accepte-t-il toujours la loi masquée F ⊕ H ?** La fonction F utilise au plus m portes. Ajouter le masque affine H et son XOR final donne un circuit intérieur d’au plus m+n+1 = a portes. Toute table ainsi obtenue appartient à la partie OUI.

**Pourquoi la faible masse uniforme du support ne prouve-t-elle pas la conjecture de distinction ?** Un test sans limite de taille peut accepter tout le support et obtenir un avantage proche de un. La conjecture demande de borner l’avantage de tous les DAG d’au plus n·2ⁿ portes aux mêmes bonnes longueurs.

## En mots simples

On fabrique au hasard des tables qu’un circuit correct est obligé d’accepter. Parmi toutes les tables tirées au hasard sans cette contrainte, ce circuit ne peut en accepter qu’une très faible part. Sa fréquence d’acceptation doit donc changer fortement entre les deux tirages. Il reste à montrer que, pour certaines tailles arbitrairement grandes, aucun circuit du budget considéré ne peut produire un tel écart.

## Ce qui a débloqué

- **Familles** — réduction, probabilités
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Tester le séparateur sur les tables faciles masquées puis sur les tables uniformes et comparer les probabilités d’acceptation.
- **Sphère d’accueil** — probabilités
- **Outil** — Dénombrer les tables sous le seuil haut pour majorer l’acceptation d’un séparateur correct sur l’entrée uniforme. — ancrage : « Sous U, il peut accepter au plus les |Eᵦ| tables situées sous le seuil haut. »
- **Hypothèse qui rend l’outil applicable** — L’ajout du masque doit tenir dans le budget intérieur qui définit le seuil bas. — ancrage : « Un dernier XOR avec F donne s(T)≤m+n+1=a. Tout séparateur correct accepte donc la loi μ avec probabilité 1. »
- **Forme d’obstacle levé** — La correction du séparateur impose un écart d’acceptation presque maximal entre les deux tirages. — ancrage : « Ainsi log₂|Eᵦ|=O(n2^(βn))=o(N) et l’avantage de tout séparateur correct est au moins 1−2^(−N+o(N)). »
- **Ce que l’outil ne donne pas** — Un test qui peut utiliser autant de portes qu’il veut reconnaît tout le support.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Pour N=2ⁿ, Eⱼ est l’ensemble des tables distinctes calculables en au plus j portes binaires intérieures de la base complète B₂. On tire F uniformément dans Eₘ et, indépendamment, une fonction affine H sur les adresses, uniformément parmi les 2^(n+1) fonctions. La loi μ est celle de T=F⊕H. Le test extérieur D est un DAG arbitraire avec partage libre. La conjecture borne par 1/4 la différence absolue des probabilités d’acceptation sous μ et sous la loi uniforme U. Elle vise tous les D de taille totale au plus nN, simultanément à des longueurs arbitrairement grandes pour chaque c ≥ 1 et chaque 0 < β ≤ 1/4 fixés. Le seuil bas est a=⌊2^(βn)/(cn)⌋, le seuil haut b=⌊2^(βn)⌋ et m=a−n−1 aux longueurs admissibles. [Énoncé et négation](../../../laboratoire/01_PROBLEM/cycle-0009/spec.md) · [Sources primaires](../../../laboratoire/01_PROBLEM/cycle-0009/litterature.md)

**Pourquoi la loi suffit si la conjecture est vraie.** Pour r variables sélectionnées, le masque utilise au plus r−1 XOR si r>0, puis éventuellement une négation. Si r=0, il est une source constante. Un dernier XOR avec F donne s(T)≤m+n+1=a. Tout séparateur correct accepte donc la loi μ avec probabilité 1. Sous U, il peut accepter au plus les |Eᵦ| tables situées sous le seuil haut. Avec S=n+b+2, on a |Eᵦ|≤S(16S²)^b. Il suffit de compléter chaque circuit à b portes avec des portes inutilisées, puis de coder ses portes en ordre topologique et son fil de sortie. Ainsi log₂|Eᵦ|=O(n2^(βn))=o(N) et l’avantage de tout séparateur correct est au moins 1−2^(−N+o(N)). La conjecture exclurait tous les séparateurs de taille ≤N log₂ N aux longueurs retenues. La borne de CYC-0007 plafonnait à N−1. Le théorème de magnification exige pour sa part N^(1+ε) avec un même ε>0. [[1 - Fiches de fond/34-gain-partage-simplexe-gap-mcsp|Résultat de CYC-0007]] · [Oliveira, Pich et Santhanam, théorème 1.4](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

**Ce que le masque laisse observable.** Pour un ensemble non vide I d’adresses, le XOR des T(x) pour x dans I contient les deux termes aléatoires (|I| mod 2)d et ⟨λ,⊕I⟩. Si au moins un de leurs coefficients est non nul, la parité est uniforme. Si |I| est pair et si le XOR des adresses vaut zéro, la parité de T égale exactement celle de F. Cette identité se vérifie pour les 255 parités non vides sur trois variables. La parité des huit bits appartient à la seconde catégorie. Le masque ne suffit donc pas à assurer l’indistinguabilité générale. [Contrôle des 255 parités](../../../laboratoire/07_EXPERIMENTS/distinction_gap_mcsp.py)

**Deux épreuves finies.** À n=3, les 38 tables de E₁ donnent 608 tirages équiprobables après masquage, et les 152 tables de E₂ en donnent 2 432. Le DAG partagé ci-dessous prend p et q, les parités des deux moitiés de la table, puis calcule p OU (p XOR q). Il utilise huit portes et réemploie p. La dernière colonne donne le maximum sur toute fonction de décision, obtenu en acceptant exactement les tables dont la masse sous μ dépasse 1/256.

| m | Avantage de la parité entière, 7 portes | Avantage du DAG partagé, 8 portes | Avantage maximal sans limite de taille |
|---|---:|---:|---:|
| 1 | 1/2 | 41/76 | 3/4 |
| 2 | 3/38 | 9/76 | 13/76 |

Le seuil local 1/4 échoue pour m=1 et tient pour tout test pour m=2. Ces m jouets sont indépendants de la formule asymptotique pour a. Dans le régime du lemme, un test de taille illimitée peut accepter tout le support, de masse 1 sous μ et o(1) sous U. La difficulté est donc de contrôler l’avantage avec le budget de portes imposé. Depuis le dossier PNP, lancer `python3 -B laboratoire/07_EXPERIMENTS/distinction_gap_mcsp.py`. [Programme et comptages exacts](../../../laboratoire/07_EXPERIMENTS/distinction_gap_mcsp.py)

## Liaisons

- prolonge : [[1 - Fiches de fond/34-gain-partage-simplexe-gap-mcsp|Quel gain donnent plusieurs tables OUI aux paramètres de magnification ?]] (prolonge, en visant un coût total superlinéaire après son plafond, la borne de partage de)
- s'appuie sur : [[1 - Fiches de fond/25-promesse-magnification|À quel seuil une table devient-elle un cas NON de Gap-MCSP ?]] (utilise les seuils et le côté NON strict étudiés dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/36-distinction-tables-masquees-gap-mcsp.md`](../../../fiches/36-distinction-tables-masquees-gap-mcsp.md)
