# CYC-0040 · Vérifier les prolongements à valeurs fixées des états

## Entrée

Le petit chemin compte trois transitions y_(i+1)=y_i⊕x_i. Ses ports sont, dans l’ordre canonique, u,x₁,x₂,x₃. La clause publique x₂∨x₃ donne quatre mots NON même sans liaison. Le bloc contient t=u et les liaisons présentes parmi t=y₁ et t=y₂. Le DIMACS canonique à deux liaisons contient 19 occurrences. Les deux programmes de découverte reçoivent les seules occurrences relues et la liste publique. Les dictionnaires de permutation et les sites du générateur sont réservés à l’évaluation. [DIMACS entier](chemin-deux-liaisons.cnf) · [Générateur distinct](instances40.py) · [Découverte et projection par résolution](partage.py) · [Projection affine du cœur](affine40.py)

## Deux liaisons, mêmes états observés

| Liaisons | Mots publics OUI / NON, sur 16 | Affectations OUI / NON des ports et de y₁,y₂, sur 64 | OUI / total avec les seuls états découverts |
|---|---:|---:|---:|
| Aucune | 12 / 4 | 24 / 40 | 12 / 16 |
| t=y₁ | 12 / 4 | 12 / 52 | 12 / 32 |
| t=y₂ | 12 / 4 | 12 / 52 | 12 / 32 |
| Les deux | 6 / 10 | 6 / 58 | 6 / 64 |

Chaque ligne a été contrôlée mot par mot, avant et après remplacement, par énumération des témoins. Les deux liaisons ensemble imposent y₁=y₂=u et donc x₁=0. Le mot public 0101 a un prolongement sous chacune séparément et aucun sous leur réunion. Avec les deux présentes, oublier y₁ donne un faux OUI conditionnel pour 010110, oublier y₂ pour 010101, dans l’ordre u,x₁,x₂,x₃,y₁,y₂. Pour y₁ seul déjà lié, le mot public 0010 s’étend, mais forcer y₁=1 en plus ne s’étend pas puisque u=0. Sur la variante ajoutant (¬t ∨ u ∨ y₂) à t=u et t=y₁, deux états sont incidents au contexte. Seul y₁ influence effectivement la relation locale. [Tables, témoins et essais signés](oracle.json)

## Projections sur les deux côtés

La frontière est calculée sur les occurrences brutes, avant simplification. Les composantes résiduelles sont projetées par la routine de résolution de la fiche 28 sur leurs ports incidents et leurs états partagés, éventuellement après fixation d’une garde publique commune aux ternaires. Le test d’influence peut ensuite supprimer les noms d’états dont le basculement ne change aucune valeur du support local. Le contexte conserve ces noms et peut continuer de les contraindre. Le côté XOR admet une autre représentation. Sur un chemin simple reconnu, la somme des transitions entre états consécutifs retenus donne les équations exactes. Sur un cycle s’ajoute le retour au début. Les extrémités d’un segment et son exposant de parité sont exprimés sur les noms DIMACS physiques, ce qui conserve la signification sous listes publiques signées.

L’oracle du bloc de liaisons compare 24 présentations exhaustives et éprouve 1 160 petites 2-CNF, y compris 172 contenant la clause vide. Un vérificateur distinct des équations affines confronte 34 présentations à l’énumération brute du cœur, du contexte et de la formule entière. Ses 2 848 affectations des ports et des états testent les deux équivalences, locale et globale, avec des sites adjacents ou non. Il vérifie aussi le refus d’une branche et d’une étiquette de port répétée. [Oracle sur les liaisons](oracle40.py) · [Contrôles du cœur affine](controle_affine.py)

Le banc de croissance comprend 24 substitutions sur fichier, 24 tailles et huit contrôles de limites. Il teste sur le petit anneau à quatre ports les deux ponts y₁=a₁ et y₂=a₂, individuellement et ensemble. Les ensembles de mots publics admis ont respectivement 6, 6, 6 et 4 éléments sur 16. Sur le même observable à deux états, on trouve 12, 6, 6 et 4 clés admises sur 64. La régression à douze ports utilise les 919, 921, 921 et 923 occurrences et vérifie un échantillon de 64 mots et toutes les valeurs des états découverts pour chaque mot. [Campagne déterministe](couts.json)

## Coût mesuré et taille de sortie

Sur le chemin à m=s=64, le bloc de liaisons a pour relation « tous les 64 sites sont égaux à u ». L’élimination du témoin t par le code de la fiche 28 écrit 4 160 binaires distinctes, essaie 4 225 paires de parents et utilise 64 tests d’influence. Le même prédicat peut être écrit directement en 128 clauses avec une paire d’implications par site. Les 2⁶⁴ réglages pour un mot fixé restent une taille de table théorique. Le banc polynomial ne les matérialise pas.

Les temps CPU médians de quatre rotations sont de 0,857 ms pour lire le DIMACS et découvrir la frontière à 64 sites, puis 224,374 ms pour projeter et tester l’influence sur le bloc déjà localisé. Sur le grand anneau avec les deux ponts, les médianes sont respectivement 2,074 ms et 73,627 ms. Les coûts déterministes et les durées restent dans des fichiers différents. Le temps de production d’une table complète et celui du vérificateur exhaustif ne sont pas inclus. [Mesures par taille et phases](chronos.json)

## Reproduire depuis la racine

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0040/partage.py laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf --ports 1 2 3 4
python3 -B laboratoire/07_EXPERIMENTS/CYC-0040/affine40.py laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf --ports 1 2 3 4
python3 -B laboratoire/07_EXPERIMENTS/CYC-0040/oracle40.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0040/controle_affine.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0040/mesures40.py
```
