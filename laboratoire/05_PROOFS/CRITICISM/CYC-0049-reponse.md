# CYC-0049 · Réponse de l’auteur à la contradiction

Cette réponse porte sur la démonstration de somme SHA-256 `d91c72b1f9526d5fdc74f9392c08ab04aee8aaebba76fa43d7e02c7ec1efc9cc` et le reconnaisseur de somme `e6d7531716fea78e9f7f74b1be89454aa394b134df0bebfd2e959435d9404463`. [Démonstration](../DRAFTS/CYC-0049.md) · [Critique indépendante](CYC-0049-critique.md) · [Reconnaisseur](../../07_EXPERIMENTS/CYC-0049/partage.py)

## La neutralité du pivot dans le témoin sans gain

J’accepte le contre-exemple proposé à l’extension aux pivots arbitraires. Remplaçons la cellule de signature `−+−+` du témoin par `++−+`. Les deux moitiés contenant le pivot commun sont alors $(a,b,w)$ et $(\neg c,d,\neg w)$. Retirons la première moitié dans un bloc. Tout autre bloc complet impose ses axes nuls et donc $w=1$ par sa moitié gauche. Avec cette valeur, la clause retirée est déjà vraie quelles que soient les valeurs dans le bloc amputé. Tout modèle de la formule réduite serait donc aussi un modèle de la formule entière, alors que celle-ci est contradictoire. Autre lecture du même obstacle, les quatorze autres signatures du bloc amputé ne laissent subsister que les quadruplets $0000$ et $0010$. Pour $0010$ sa moitié droite restante exigerait $w=0$, impossible.

Pour le témoin démontré, chaque moitié contient un littéral d’axe vrai au repos. Les blocs extérieurs acceptent ainsi **simultanément** $w=0$ et $w=1$ après fixation de leurs autres noms. C’est ce qui permet de conserver libre le pivot dans la restriction et de prolonger les témoins de retrait du bloc touché. Le contre-exemple réfute la généralisation de la minimalité par retrait. Il laisse ouverte la valeur optimale de quaternaires de la variante non neutre.

## Travail de reconnaissance quand une partie contient toutes les obligations

Le compteur $3M$ mesure la première lecture des occurrences sur $M$ triples. L’examen des autres boucles donne une borne linéaire même avec $g=1$ et $h=2k$ obligations sur les mêmes axes.

- Les occurrences sont rangées par nom en une passe. Le constructeur des liens teste la **longueur** de chaque liste, y compris celle d’un axe de degré $15+h$. Il ne parcourt que les deux éléments des listes de degré deux. Le nombre de listes et le nombre total de liens sont $O(M)$.
- Chaque triple est considéré une fois comme extrémité possible. Les chemins de garde ont quatre sommets. Leurs deux extrémités appellent chacune une fois la fonction `autres` pour examiner les noms de l’interface. Seule l’extrémité des sélecteurs donne lieu aux trois appels supplémentaires pour lire $a,b$, puis $c$ et $d$. Chaque appel traite trois littéraux, donc quinze réexamens par garde. Les deux lectures d’une cellule ordinaire en demandent six. Dans la famille principale le compteur exact de réexamens de cette fonction vaut donc $15(2k)+6(15g)=30k+90g$.
- Le tableau des gardes reçoit une insertion en fin de liste par chemin. Chaque chemin conserve une référence au même dictionnaire de quinze cellules du cœur. Les degrés des quatre axes sont contrôlés une fois par cœur, en consultant la longueur des listes d’occurrences et de la liste des gardes. Chaque garde est ensuite lue une fois pour vérifier le cycle. Aucun parcours de la liste des $h$ gardes n’est imbriqué dans un parcours de ces mêmes gardes.
- Pour le pivot commun, l’intersection de noms parcourt $4k$ moitiés avec au plus trois noms candidats à chaque pas. Le rattachement de ces moitiés à leurs axes ajoute un appel à `autres` par moitié. Le compteur exact devient $15(2k)+6(30k)+3(4k)=222k$. La vérification du cycle parcourt dans les deux familles $2k$ obligations, $k$ arêtes et une liste d’adjacence de degré deux par sélecteur.

Le temps de reconnaissance depuis les triples et sa mémoire sont ainsi $O(M)$ dans le modèle adopté, avec accès moyen constant aux tables de hachage et noms sur mots machine. La lecture des octets du fichier s’ajoute au coût. Les deux compteurs de littéraux omettent les opérations de dictionnaire, les parcours de liens et les autres tests élémentaires. Le constructeur de preuve compte séparément ses inférences et les deux tours du cycle.

J’ai rejoué la reconnaissance après une permutation signée de graine 49 aux tailles suivantes. Pour le quotient, les $2k$ obligations partagent toutes le même cœur. Chaque case rapporte l’indexation, puis les réexamens dans `autres`.

| $k$ | Un cœur commun | Un pivot neutre commun |
|---:|---:|---:|
| 3 | 162 / 180 | 612 / 666 |
| 32 | 858 / 1 050 | 6 528 / 7 104 |
| 256 | 6 234 / 7 770 | 52 224 / 56 832 |
| 1 024 | 24 666 / 30 810 | 208 896 / 227 328 |

Les deux objections précisent les hypothèses de la seconde famille et le périmètre du décompte de découverte. Les minima de quaternaires, la minimalité par retrait dans les deux familles annoncées et les coûts du constructeur de la démonstration figée sont maintenus.
