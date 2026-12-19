---
aliases:
  - "Recherches sur P contre NP, corpus et chemins de preuve"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-panorama-p-contre-np.md"
---

# Recherches sur P contre NP, corpus et chemins de preuve

Statut — Revue bibliographique datée, décompte des notices vérifié, problème classique ouvert  
Relevé — 2026-11-28  
Mots-clés — P contre NP, OpenAlex, bibliographie, Woeginger, Corroboration, Du, Quigley, Fournier, Koiran, transferts, algorithmes SAT, circuits, tentatives de preuve  
Concepts — recherche, decision, modele, transfert, verification, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Comment reconnaître qu’un algorithme censé décider si des contraintes ont une solution se trompe, et que peut-on en conclure ?** Il suffit d’une instance pour laquelle le verdict contredit l’existence ou l’absence de solution. Le corpus donne deux familles infinies de témoins, l’une avec des solutions rejetées et l’autre avec des cas impossibles acceptés. Chaque famille réfute l’algorithme examiné.

**Quels types de contre-exemples distinguent les solveurs proposés par Du et Quigley ?** Les familles publiées montrent que l’algorithme de Du peut rejeter des formules satisfaisables et que celui de Quigley peut accepter des formules insatisfaisables. Chaque réfutation concerne le solveur qu’elle analyse.

**Sous quelles hypothèses le résultat de Fournier et Koiran se transfère-t-il au problème booléen ?** Le modèle réel additif doit être ordonné et dépourvu de paramètres réels arbitraires. L’égalité des classes P et NP dans ce modèle est alors équivalente à l’égalité classique.

## En mots simples

Un catalogue réunit des annonces, des versions et des critiques qui peuvent parler de la même proposition. Deux algorithmes recensés se trompent de façons opposées. L’un refuse des contraintes qui ont une solution et l’autre en accepte qui n’en ont aucune. Dans chaque cas, on connaît une infinité d’exemples de l’erreur. Quand une preuve concerne une autre façon de calculer, il faut aussi vérifier sous quelles hypothèses sa conclusion se transporte.

## Transfert recensé dans le panorama

- **Familles** — transformation
- **Sphère de départ** — complexité et algorithmes (modèle réel additif ordonné sans paramètres réels arbitraires)
- **Sphère d’accueil** — complexité et algorithmes (modèle booléen classique)

## Résultat

Le [panorama de littérature](../../../laboratoire/02_LITERATURE/panorama-p-np/README.md) rassemble 3 384 notices OpenAlex retenues sur 3 624 identifiants distincts avant tri. Le [répertoire nominatif](../../../laboratoire/02_LITERATURE/panorama-p-np/repertoire-des-annonces.md) couvre 159 dossiers dans deux collections, dont 78 annoncent l’égalité, 73 la séparation et 8 une autre conclusion. Les collections se recouvrent avec le catalogue. Une notice bibliographique peut aussi représenter une version, une critique ou un jeu de données. La [méthode](../../../laboratoire/02_LITERATURE/panorama-p-np/methode.md) donne les requêtes et les limites du dénombrement. [Statut officiel](https://www.claymath.org/millennium/p-vs-np/) · [Registre des annonces](https://www.corroboration.org/pvnp/)

Deux familles de témoins publiées aident à lire les nouvelles propositions de solveurs. L’algorithme de Lizhi Du peut rejeter des instances satisfaisables. Celui de Robert Quigley peut accepter des instances insatisfaisables. Les deux critiques donnent des familles infinies et portent sur les algorithmes qu’elles analysent. Le cas Quigley documente aussi la limite de couverture du registre historique et de son complément. [Critique de Du](https://arxiv.org/abs/2404.04395) · [Critique de Quigley](https://arxiv.org/abs/2510.22985)

Un résultat sur un autre modèle peut se transférer au problème officiel grâce à un véritable théorème. Dans le modèle réel additif **ordonné et sans paramètres réels arbitraires**, Fournier et Koiran établissent une équivalence entre l’égalité locale P = NP et l’égalité booléenne classique. La [fiche sur les variantes](../../../laboratoire/02_LITERATURE/panorama-p-np/variantes.md) compare ce transfert à des séparations déjà acquises dans d’autres modèles. Cette collecte documentaire ne modifie la qualification d’aucun cycle de démonstration. [Fournier et Koiran, théorème 1](https://webusers.imj-prg.fr/~herve.fournier/publications/inside-ph.pdf)

## Liaisons

- prolonge : [[1 - Fiches de fond/01-probleme|Ce qui déciderait P contre NP]] (prolonge la présentation de l’énoncé classique par les publications, tentatives et transferts autour de)
- compare : [[1 - Fiches de fond/12-vp-vnp|Séparer VP et VNP, puis comprendre le passage au booléen]] (compare le transfert exact sur les réels ordonnés au passage arithmétique vers le booléen étudié dans)
- précise : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (précise la place du comptage sous-exponentiel dans les tentatives de décider SAT recensées autour de)

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-panorama-p-contre-np.md`](../../../fiches/2026-11-28-panorama-p-contre-np.md)
