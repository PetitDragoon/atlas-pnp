---
aliases:
  - "Retrouver un cercle caché et décider ce que ses règles supplémentaires permettent"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-cercle-cache-et-regles-transversales.md"
---

# Retrouver un cercle caché et décider ce que ses règles supplémentaires permettent

Statut — Résultat mathématique sur une famille de 3-SAT, avec prototype et contrôles finis  
Relevé — 2026-11-28  
Mots-clés — lampes, cercle, clauses transversales, découpage, reconnaissance, programmation dynamique, réduction, 3-SAT  
Concepts — decision, modele, compression, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Comment décider si des contraintes sur des triples sont compatibles quand leur ordre circulaire est inconnu et que certaines relient des positions éloignées ?** On recherche d’abord un ordre dont toutes les fenêtres de trois positions portent les deux clauses requises. Une fois cet ordre vérifié, on retient en chemin les deux dernières valeurs et les clauses supplémentaires déjà satisfaites. Le coût reste polynomial lorsque le nombre de clauses supplémentaires est au plus logarithmique en la longueur de l’entrée.

**Comment reconnaître un cercle de contraintes signées quand l’ordre des lampes est caché ?** Les trios du cercle portent à la fois la clause toute positive et la clause toute négative. On recherche un cycle vérifié parmi ces trios, avec au plus quatre branches par trio excédentaire. Les règles restantes sont ensuite suivies dans le calcul.

**Pourquoi un nombre non borné de clauses transversales peut-il réintroduire toute la difficulté de 3-SAT ?** À chaque variable source, on associe une lampe et une compagne opposée dans le témoin construit. Cela satisfait toutes les fenêtres circulaires. Reporter les clauses sources sur les lampes libres conserve exactement l’existence d’une solution.

## En mots simples

Les mêmes deux règles s’appliquent à chaque groupe de trois positions consécutives, mais l’ordre des positions a été perdu. Les groupes qui portent les deux règles donnent des indices pour retrouver les voisines. Un ordre proposé peut être vérifié contre la liste complète. On peut alors avancer en retenant les deux dernières valeurs et les règles supplémentaires déjà satisfaites. Si ces règles deviennent trop nombreuses, la liste à retenir peut grossir même quand une solution est facile à trouver.

## Ce qui a débloqué

- **Familles** — décomposition, réduction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Reconstituer l’ordre à partir des recouvrements des trios, puis parcourir ses fenêtres en tenant compte des clauses restantes.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Pour un départ fixé, résumer chaque préfixe par ses deux dernières valeurs et les clauses supplémentaires déjà satisfaites. — ancrage : « Il suffit de se rappeler les deux dernières valeurs et, pour chaque règle supplémentaire, si un littéral déjà lu l'a rendue vraie. »
- **Hypothèse qui rend l’outil applicable** — Les trios consécutifs du cercle recherché sont repérables parmi ceux qui portent les deux clauses de signes opposés. — ancrage : « Les trios du cercle portent à la fois la clause toute positive et la clause toute négative. »
- **Forme d’obstacle levé** — Réunir les parcours qui permettent exactement les mêmes prolongements. — ancrage : « Deux parcours ayant le même résumé pour un même départ ont exactement les mêmes continuations possibles. »
- **Ce que l’outil ne donne pas** — Des clauses transversales en nombre libre peuvent encoder une formule arbitraire. Même sur les groupes disjoints de l’exemple, le prototype garde toutes les listes avant le contrôle final.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le [[2 - Constatations du laboratoire/2026-11-28-deux-voisins-apres-coupure|solveur à deux voisines]] hésitait devant un cercle de dix lampes auquel on avait ajouté la clause « au moins une des lampes 1, 4 ou 7 est allumée ». Sur ce cercle, chaque trio consécutif doit contenir une lampe allumée et une lampe éteinte. Deux clauses imposent cette règle à chaque trio. La nouvelle méthode travaille à partir de la liste des clauses, avec les lampes renumérotées et sans dessin du cercle.

## Comment reconnaître les voisines

On relève les trios qui apparaissent à la fois avec trois signes positifs et avec trois signes négatifs. Un cercle de n lampes, pour n au moins cinq, emploie n trios distincts, et chaque lampe appartient à trois de ces trios. Une lampe figure dans quatre trios candidats ? Au moins l'un des quatre peut être retiré de la recherche du cercle. On essaie les quatre possibilités. Toutes les clauses initiales seront ensuite prises en compte.

Dans un vrai cercle, deux voisines se retrouvent ensemble dans exactement deux fenêtres. Cette propriété donne un ordre candidat. Le programme contrôle qu'il fait le tour de toutes les lampes et que ses fenêtres correspondent exactement aux trios retenus. Une absence de cercle reconnu ne permet pas de déduire que les clauses sont contradictoires.

## Le résumé à transmettre

On fixe les deux valeurs de départ, puis on parcourt le cercle. Il suffit de se rappeler les deux dernières valeurs et, pour chaque règle supplémentaire, si un littéral déjà lu l'a rendue vraie. Deux parcours ayant le même résumé pour un même départ ont exactement les mêmes continuations possibles. À la fin, le programme contrôle les deux trios à cheval sur la fermeture et vérifie que toutes les règles supplémentaires sont satisfaites.

Soit t le nombre de clauses distinctes en plus des deux clauses par trio du cercle, après normalisation. Il existe au plus 2ᵗ listes de règles déjà satisfaites, car chacune est soit cochée soit en attente. Pour le coût de découverte, appelons q le surplus de trios candidats au-delà de n. Chacun de ces q trios apporte deux clauses supplémentaires, donc 2q ≤ t. La recherche du cercle visite au plus un arbre à quatre branches de profondeur q. Dès qu'un cercle a été vérifié, le complément contient exactement t clauses, même si d'autres cercles seraient possibles. La recherche et le parcours se font l'un après l'autre. Le coût total est ainsi borné par 2ᵗ fois un polynôme en la longueur de l'entrée, reconnaissance incluse. En particulier, le temps reste polynomial pour t au plus égal à une constante fixée fois le logarithme de cette longueur.

## Ce qu'un cercle peut cacher

Plaçons côte à côte une lampe libre et sa compagne, pour chaque variable d'une 3-SAT quelconque. Donnons toujours à la compagne la valeur opposée. Tout trio consécutif contient une paire complète, même lorsque le cercle se referme. Les règles locales sont donc satisfaites pour **tous** les choix des lampes libres.

Recopions alors chaque clause de la 3-SAT sur les lampes libres correspondantes. Toute solution de départ s'étend au cercle par les compagnons opposés. Inversement, toute solution du montage satisfait les clauses de départ sur les lampes libres. La construction ajoute un nombre linéaire de lampes et de clauses. La difficulté reste entière avec un nombre non borné de règles supplémentaires, même si le dessin du cercle est fourni. La réduction porte sur l'existence d'un modèle. Un modèle peut avoir plusieurs prolongements. [3-SAT de départ, Tovey](https://www.sciencedirect.com/science/article/pii/0166218X84900817)

## Quand le résumé grossit sur un problème facile

Prenons 6t lampes organisées en paires, avec 3t lampes libres. Regroupons les lampes libres par trois et ajoutons une clause positive pour chacun des t groupes disjoints. Allumer toutes les lampes libres, et éteindre leurs compagnes, satisfait cette formule. Pourtant, avant le contrôle final, le prototype représente les 2ᵗ listes possibles de règles déjà satisfaites. En effet, pour chaque groupe, on peut donner à ses trois lampes libres la valeur du choix « cocher » ou « laisser en attente ». Les compagnes opposées garantissent que le parcours respecte toutes les fenêtres. Cette explosion concerne le résumé conservé par le prototype. Dans un parcours où un groupe est entièrement lu, une amélioration à tester serait d'écarter aussitôt les états qui n'ont pas satisfait sa clause et de retirer cette dernière de la mémoire des autres états.

## Pièces et reproduction

Sur le [témoin de dix lampes](../../../laboratoire/07_EXPERIMENTS/CYC-0029/temoin-10.cnf), le prototype retrouve le cercle et allume par exemple les lampes 3, 4, 7 et 10. Les 21 clauses acceptent ce réglage. L'énumération des 1 024 affectations en trouve 101. Lorsque toutes les huit clauses signées possibles sur le trio 1, 4, 7 sont imposées, aucun de ses huit réglages ne convient. Le prototype établit le refus. Le contrôle indépendant retrouve 21 modèles si l'on retire la seule clause entièrement positive de ces huit clauses.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0029/cercle.py laboratoire/07_EXPERIMENTS/CYC-0029/temoin-10.cnf
python3 -B laboratoire/07_EXPERIMENTS/CYC-0029/essai.py
```

L'option `--preuve` joint les couches de calcul au verdict d'impossibilité sur le domaine reconnu. La démonstration spécifie comment les vérifier dans la borne annoncée. Le banc livré utilise une énumération indépendante des préfixes pour les petits cas. L'audit a aussi essayé un numéro de lampe de 4 301 chiffres décimaux. La limite de conversion par défaut de CPython 3.14.8 demande alors de lancer la commande avec `python3 -X int_max_str_digits=0 -B`. L'API sur entiers Python et la borne mathématique s'appliquent aux grands identifiants. Le prototype est distinct du solveur général de CYC-0024.

[Prototype](../../../laboratoire/07_EXPERIMENTS/CYC-0029/cercle.py) · [Banc indépendant](../../../laboratoire/07_EXPERIMENTS/CYC-0029/essai.py) · [Mesures](../../../laboratoire/07_EXPERIMENTS/CYC-0029/mesures.json) · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0029.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0029-audit.md)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-deux-voisins-apres-coupure|Deux lampes à fixer, deux voisines à retenir]] (décide le cercle à corde signée et explique la difficulté des transversales arbitraires du témoin de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-cercle-cache-et-regles-transversales.md`](../../../fiches/2026-11-28-cercle-cache-et-regles-transversales.md)
