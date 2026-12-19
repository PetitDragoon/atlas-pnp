---
aliases:
  - "Une borne presque linéaire pour les portes non affines de Gap-MCSP"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/30-certificats-affines-gap-mcsp.md"
---

# Une borne presque linéaire pour les portes non affines de Gap-MCSP

Statut — Résultat reproduit et audité au niveau 3, CYC-0005  
Relevé — 2026-11-27  
Mots-clés — Gap-MCSP, certificat affine, complexité multiplicative, DAG booléen, seuil de magnification  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment une seule table que le circuit doit accepter peut-elle déjà imposer un nombre minimal de portes non affines ?** On fixe une entrée de chacune de ces portes à sa valeur sur la table choisie. Une dernière équation fixe la sortie et donne un ensemble entier de tables acceptées. Cet ensemble doit tenir parmi les tables de taille intérieure au plus égale au seuil supérieur.

**Comment construire un certificat affine de codimension au plus q+1 à une table OUI ?** On fixe au point choisi une entrée de chacune des q portes non affines du DAG, qui devient alors affine dans son autre entrée. Une dernière équation impose la sortie acceptante.

**Quelle borne le comptage des tables admissibles donne-t-il sur les portes non affines ?** Si M(n,b) compte les tables de taille intérieure au plus b, le certificat donne q ≥ N−1−⌊log₂ M(n,b)⌋. Aux seuils étudiés cela atteint N−o(N), sous le seuil superlinéaire de magnification.

## En mots simples

Un circuit doit accepter certaines tables et en rejeter d’autres. Autour d’une table à accepter, on peut fixer des conditions qui gardent la sortie inchangée. Moins on fixe de conditions indépendantes, plus il reste de tables acceptées. Si leur nombre dépassait celui des tables permises, le circuit accepterait une table qu’il doit rejeter.

## Ce qui a débloqué

- **Familles** — algébrisation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Passer des portes non affines à des équations autour d’une table acceptée, puis comparer le nombre de points au nombre de tables permises.
- **Sphère d’accueil** — algèbre
- **Outil** — Fixer une entrée de chaque porte non affine à sa valeur au point choisi. — ancrage : « On obtient les équations en fixant une entrée de chaque porte non affine à sa valeur en t₀. »
- **Hypothèse qui rend l’outil applicable** — Le séparateur répond correctement sur la promesse, donc chacun des points acceptés a une taille intérieure au plus égale au seuil supérieur. — ancrage : « Tous ont une taille intérieure au plus b, car chaque table plus complexe est obligatoirement rejetée. »
- **Forme d’obstacle levé** — Il fallait forcer la même réponse sur de nombreuses tables en contrôlant le nombre d’équations indépendantes. — ancrage : « À chaque table OUI t₀, une restriction affine de codimension au plus q+1 force l’acceptation. »
- **Ce que l’outil ne donne pas** — Le rang autour d’une seule table est plafonné par le nombre de bits de celle-ci. Le test d’égalité à cette table suffit pour la promesse réduite à un seul point à accepter.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Le contradicteur a fait préciser le contrôle explicite du rang pour un certificat fourni par un tiers. L’auditeur valide l’induction et son application asymptotique dans le modèle ci-dessous. [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0005-audit.md) · [Qualification du lemme](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-015)

Un séparateur D lit les N=2ⁿ bits d’une table et répond correctement sur la promesse. Compter dans son DAG les q portes binaires dont la fonction locale est non affine sur F₂. À chaque table OUI t₀, une restriction affine de codimension au plus q+1 force l’acceptation. On obtient les équations en fixant une entrée de chaque porte non affine à sa valeur en t₀. La porte devient affine dans l’autre entrée. Son fil reste utilisable partout dans le DAG. Une dernière équation fixe la sortie. Cette construction explicite la restriction à un point sous-jacente aux certificats de parité de la littérature. [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0005.md) · [Lemmes 3 et 5 de Chistopolskaya et Podolskii](https://eccc.weizmann.ac.il/report/2018/174/revision/1/download/)

Les points du certificat peuvent comprendre des tables hors promesse. Tous ont une taille intérieure au plus b, car chaque table plus complexe est obligatoirement rejetée. Si M(n,b) compte les tables de taille au plus b, comparer les cardinalités donne q ≥ max(0, N−1−⌊log₂ M(n,b)⌋). Aux seuils du théorème de magnification, le codage des circuits intérieurs de taille au plus b donne q ≥ N−O(n·2^(βn)) = N−o(N) pour tout β fixé dans (0,1). La taille totale de chaque DAG extérieur est au moins q. [Énoncé gelé](../../../laboratoire/01_PROBLEM/cycle-0005/spec.md) · [Promesse et théorème 1.4](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

Le rang d’un certificat sur N bits plafonne à N. Une approche par un seul rang peut donc au mieux forcer N−1 portes par l’inégalité q ≥ rang−1. Le seuil requis porte sur la taille totale N^(1+ε), pour un **même** ε > 0 et tout β positif assez petit. La prémisse demeure ouverte. [[1 - Fiches de fond/31-partage-certificats-gap-mcsp|Témoin sur la réutilisation des portes]]

On peut mesurer précisément quelle hypothèse de correction manque à un raisonnement qui n’utilise qu’un point OUI. Fixons t₀ et gardons toutes les obligations de rejet, mais exigeons seulement l’acceptation de t₀. Le test d’égalité à t₀ satisfait cette promesse réduite en au plus 2N−1 portes totales, en prenant la conjonction de N littéraux. Ainsi toute preuve de la prémisse devra exploiter une information que cette promesse réduite ne conserve pas. [Portée de l’exemple et réponse du rédacteur](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0005-reponse.md)

## Liaisons

- résout : [[1 - Fiches de fond/27-gap-mcsp-portes-non-affines|Un circuit qui distingue les tables faciles peut-il utiliser peu de portes non affines ?]] (établit la minoration proposée dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/30-certificats-affines-gap-mcsp.md`](../../../fiches/30-certificats-affines-gap-mcsp.md)
