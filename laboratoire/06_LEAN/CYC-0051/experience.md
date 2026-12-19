# Calcul contrôlé par le noyau et assemblage de la preuve

Lean 4.24.0 a accepté la proposition conjointe `Circle51.deuxMinima`. Les théorèmes `shared_lower` et `neutral_lower` quantifient sur tout DAG admissible. Les deux théorèmes `Construction.shared_upper` et `Construction.neutral_upper` produisent chacun un DAG concret au sens de l’existence en Lean. Pour le même DAG, le minorant et le majorant forcent l’égalité des coûts. Les noms du compilateur et des modules sont disponibles dans le [script de rejeu](rejouer.py) et les [déclarations finales](Minima51.lean).

## Ce que calcule le noyau

Le résidu comporte 33 axiomes sur 21 variables. Son certificat fournit 186 clauses distinctes, une binaire et 185 ternaires. Le noyau contrôle l’inclusion des axiomes, l’exclusion du vide et la fermeture pour **tout** pivot et toute paire de membres ayant une résolvante exacte de largeur au plus trois. Le lissage entre les comparaisons calculables et la représentation canonique de la cible est prouvé en Lean. Cette propriété d’invariant suffit au minorant. [Certificat local et théorème de fermeture](Obstruction.lean) · [Canonisation calculable](Calcul51.lean)

Pour le témoin, le noyau vérifie un tableau local fini de 30 axiomes et 40 résolutions, avec une seule étiquette quaternaire. Le théorème de transport couvre chaque cœur, y compris la variable commune de la signature 1010. Les gardes et les deux tours sont assemblés paramétriquement. Un lemme de compilation réalise un DAG valide à partir de ces inférences et conserve la borne sur les étiquettes. La longueur totale minimale des réfutations est hors du mandat. [Circuit et tours](Construction.lean) · [Compilation en DAG](Compile51.lean)

## Contrôle reproductible

Depuis la racine du projet, lancer `python3 -B laboratoire/06_LEAN/CYC-0051/rejouer.py`. Le script rassemble les sources du paquet dans un répertoire temporaire, recompile leurs dépendances, lit les axiomes de la déclaration finale et fait compiler séparément la cible. Le registre dispose en plus de sa propre procédure d’homologation et d’une empreinte du binaire Lean. La connexité du graphe d’incidence et les modèles après retrait d’un axiome sont des résultats de la preuve mathématique auditée CYC-0049. Ces deux affirmations ne figurent pas dans la cible Lean gelée. [Définition du coût et des formules](Base51.lean) · [Cible autonome](Cible.terme)
