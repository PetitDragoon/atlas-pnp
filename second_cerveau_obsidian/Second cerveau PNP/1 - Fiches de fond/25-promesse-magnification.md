---
aliases:
  - "À quel seuil une table devient-elle un cas NON de Gap-MCSP ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/25-promesse-magnification.md"
---

# À quel seuil une table devient-elle un cas NON de Gap-MCSP ?

Statut — Convention primaire vérifiée et implication publiée. La borne de circuits requise reste ouverte  
Relevé — 2026-11-27  
Mots-clés — Gap-MCSP, seuil strict, seuil de Gap-MCSP, promesse, magnification, circuits généraux, P/poly  
Concepts — meta, transfert, borne, modele, promesse
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Quand deux seuils de taille délimitent les tables à accepter ou à rejeter, que doit faire un circuit sur une table juste au seuil supérieur ?** Si les seuils sont distincts, l’égalité au seuil supérieur laisse la réponse libre. Au-delà, le circuit doit rejeter la table. Pour appliquer l’implication publiée, il reste à établir la borne de taille pour tous les circuits corrects sur les deux parties de la promesse.

**Une table de complexité exactement s₂ est-elle NON pour Gap-MCSP ?** Lorsque s₁ < s₂, elle est hors promesse. La partie OUI comprend les tailles au plus s₁ et la définition numérotée réserve NON aux tailles strictement supérieures à s₂.

**Pourquoi l’obligation d’écrire les clés d’une table explicite ne déclenche-t-elle pas la magnification ?** Le théorème exige une borne pour tous les circuits généraux de taille N^(1+ε) aux seuils prescrits. Un tel DAG peut calculer son verdict sans matérialiser ces clés.

## En mots simples

On classe les tables selon la taille du plus petit circuit capable de les produire. Les petites doivent être acceptées et celles qui dépassent le seuil supérieur doivent être rejetées. Lorsque les seuils sont distincts, atteindre exactement le second laisse le choix de la réponse. Une dépense imposée à un programme qui écrit chaque case ne dit pas combien de portes utilise un circuit libre de calculer la réponse autrement.

## Ce qui a débloqué

- **Familles** — logique, réduction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Lire dans la définition de la promesse quelle réponse est imposée quand la taille atteint le seuil supérieur.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Lire les inégalités dans la définition numérotée d’Oliveira, Pich et Santhanam. — ancrage : « La définition 2.4 d’Oliveira, Pich et Santhanam classe une table OUI si sa complexité en circuits est au plus s₁ et NON si elle dépasse **strictement** s₂. »
- **Hypothèse qui rend l’outil applicable** — Le cas limite distingué ici suppose que le seuil inférieur soit strictement plus petit que le seuil supérieur. — ancrage : « Pour s₁ < s₂, une table de complexité exactement s₂ sort donc de la promesse. »
- **Forme d’obstacle levé** — Il fallait décider si le séparateur a une obligation de rejet à l’égalité. — ancrage : « La partie OUI comprend les tailles au plus s₁ et la définition numérotée réserve NON aux tailles strictement supérieures à s₂. »
- **Ce que l’outil ne donne pas** — Le théorème 1.4 donne une implication. L’obligation d’écrire des clés dans une table explicite laisse ouverte la borne de taille sur les circuits généraux.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

La définition 2.4 d’Oliveira, Pich et Santhanam classe une table OUI si sa complexité en circuits est au plus s₁ et NON si elle dépasse **strictement** s₂. Pour s₁ < s₂, une table de complexité exactement s₂ sort donc de la promesse. La phrase introductive de l’article et la première rédaction de la fiche 07 emploient « au moins ». Pour un test sur une taille finie ou une traduction en preuve formelle, le laboratoire retient la définition numérotée. [Définition 2.4](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf) · [[1 - Fiches de fond/07-magnification|Fiche de 2026 sur la magnification]]

Le théorème 1.4 fixe une constante universelle c ≥ 1. Avec N = 2ⁿ bits d’entrée, il suffirait d’un ε > 0 commun à tout β > 0 assez petit pour exclure les familles de circuits généraux de taille N^(1+ε) correctes sur les deux parties de la promesse, aux seuils 2^(βn)/(cn) et 2^(βn). Il en résulterait un langage de NP hors de P/poly. Le cycle CYC-0003 a établi une obligation d’écriture de clés dans des tables explicites. Un DAG général peut ignorer cette représentation. Aucune réduction du théorème cité n’impose à ses circuits de matérialiser ces clés. [Théorème 1.4](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf) · [Comparaison des deux pistes](../../../laboratoire/01_PROBLEM/cycle-0003/litterature.md) · [[1 - Fiches de fond/23-largeur-clique-privee|Portée des tables]]

## Liaisons

- précise : [[1 - Fiches de fond/07-magnification|Une petite borne ciblée suffirait-elle à séparer P et NP ?]] (précise le seuil supérieur de la promesse dans)
- précise : [[4 - Dépôts extérieurs/khanukov-p-np2|Ce que formalise le dépôt `khanukov/p-np2`]] (distingue une implication établie de sa prémisse ouverte, comme l’analyse de)

## Liens Obsidian

- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Fiche d'origine, qui fait foi : [`fiches/25-promesse-magnification.md`](../../../fiches/25-promesse-magnification.md)
