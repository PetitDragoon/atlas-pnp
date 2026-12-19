---
aliases:
  - "Comment accélérer SAT donne une borne inférieure de circuits"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/06-williams.md"
---

# Comment accélérer SAT donne une borne inférieure de circuits

Statut — Théorèmes publiés, Williams en 2011 et 2014, Murray et Williams en 2018.
Relevé — 2026-11-27
Mots-clés — Williams, ACC⁰, NEXP, NQP, satisfaisabilité, hiérarchie en temps
Concepts — decision, borne, modele, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Comment montrer qu’un problème échappe à toute une classe de petits circuits quand on sait chercher vite une entrée acceptée par un circuit donné ?** Supposons que tous les problèmes de temps exponentiel non déterministe aient de petits circuits du type étudié. De longs témoins auraient alors des descriptions courtes dont on pourrait vérifier la cohérence trop vite pour respecter la hiérarchie en temps.

**Comment un algorithme SAT pour ACC⁰ conduit-il à une borne de circuits pour NEXP ?** Si NEXP avait de petits circuits ACC⁰, de longs témoins auraient une représentation succincte. Vérifier assez vite la cohérence des témoins ainsi représentés contredirait la hiérarchie en temps non déterministe.

**Quels changements de classe seraient nécessaires pour en déduire P ≠ NP ?** Il faudrait un langage difficile dans NP et une borne contre les circuits booléens généraux de taille polynomiale. Williams obtient la séparation pour NEXP face à la classe ACC⁰.

## En mots simples

On veut prouver que certains problèmes échappent à une famille de petits circuits. On suppose que ces circuits suffisent pour tous les problèmes considérés. De très longs témoins auraient alors une description courte. En cherchant assez vite une incohérence dans ces descriptions, on obtiendrait un calcul plus rapide que ne le permet la hiérarchie des temps de calcul.

## Ce qui a débloqué

- **Familles** — contradiction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — On utilise un algorithme de satisfaisabilité pour mettre en défaut l’hypothèse que tous les langages considérés possèdent de petits circuits.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Tester la cohérence d’un témoin succinct assez vite pour contredire la hiérarchie en temps non déterministe. — ancrage : « L’algorithme permettrait d’en vérifier la cohérence assez vite pour contredire un théorème de hiérarchie en temps non déterministe. »
- **Hypothèse qui rend l’outil applicable** — L’accélération doit être garantie au pire cas sur la classe entière de circuits visée. — ancrage : « La contradiction utilise un gain garanti dans le pire cas, pour toute la classe de circuits visée. »
- **Forme d’obstacle levé** — Il fallait exclure les petits circuits même si l’on pouvait en choisir un différent à chaque longueur. — ancrage : « Williams démontre qu’il existe un langage de NEXP qu’aucune famille non uniforme de circuits ACC⁰ de taille polynomiale ne reconnaît. »
- **Ce que l’outil ne donne pas** — La séparation obtenue concerne NEXP et les circuits ACC⁰.
- **Rapport aux barrières** — relativisation : échappe (Williams, JACM 2014, section 1, paragraphe « How do we avoid the barriers? », p. 39:7 : il existe des oracles relativement auxquels NEXP est inclus dans ACC ; affirmé par l’auteur) ; preuves naturelles : échappe (même passage, « intuitively », par la diagonalisation ; discuté) ; algébrisation : échappe (même passage, oracle attribué à une communication personnelle d’Aaronson ; affirmé par l’auteur)

## La séparation obtenue

Williams démontre qu’il existe un langage de NEXP qu’aucune famille non uniforme de circuits ACC⁰ de taille polynomiale ne reconnaît. NEXP autorise le temps exponentiel non déterministe. Un circuit ACC⁰ a une profondeur constante et peut utiliser ET, OU, NON et des portes de comptage modulo un entier fixé. La non-uniformité autorise un circuit différent pour chaque longueur d’entrée. [Article publié au Journal of the ACM, 2014](https://doi.org/10.1145/2559903)

## Pourquoi un algorithme fournit la séparation

L’algorithme accéléré cherche si un circuit ACC⁰ accepte au moins une entrée. Si tous les langages de NEXP avaient de petits circuits ACC⁰, certains très longs témoins pourraient se représenter succinctement. L’algorithme permettrait d’en vérifier la cohérence assez vite pour contredire un théorème de hiérarchie en temps non déterministe. La contradiction utilise un gain garanti dans le pire cas, pour toute la classe de circuits visée. [Preuve de Williams](https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf)

## Quel obstacle subsiste ?

Murray et Williams ont rapproché le langage difficile de NP en obtenant une séparation pour le temps quasi polynomial non déterministe, même avec une couche inférieure de portes à seuil. Pour contribuer à P contre NP par cette voie, il reste à obtenir une séparation pour un langage de NP contre des circuits booléens généraux de taille polynomiale. Ni une série de chronométrages SAT ni l’étude d’une seule famille de formules ne fournit la garantie uniforme en pire cas dont dépend cet argument. [Murray et Williams, STOC 2018](https://dspace.mit.edu/entities/publication/6ed03303-811b-4f76-bcee-426edddcf7e0)

## Corrections

- 2 décembre 2026 : champ « Rapport aux barrières », ajouté par la repasse du lot 4, précisé après vérification sur le texte de l’article (JACM 2014, section 1, p. 39:7, demandée par l’autre session). Les trois valeurs « échappe » sont confirmées ; la page et le degré de certitude remplacent la mention obscure « affirmé à partir d’oracles ». Pour les preuves naturelles, l’article dit seulement « intuitively » : le statut est discuté.

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/06-williams.md`](../../../fiches/06-williams.md)
