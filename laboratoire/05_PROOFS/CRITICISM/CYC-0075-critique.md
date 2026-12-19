# CYC-0075 · Relecture contradictoire du verdict de mobilité

29 novembre 2026. Version examinée de la [démonstration](../DRAFTS/CYC-0075.md), SHA-256 `2cd66e4b349bb85a8b9fb338b3c96e95a934117aae26d17bbd39333a743ce5b1`. L’[énoncé figé](../../01_PROBLEM/cycle-0075/spec.md) et cette démonstration ont été lus avant le code. **Avis favorable** pour l’existence universelle d’un premier mouvement caché de longueur au plus douze et pour l’optimalité de douze dans cette fibre.

### Un blocage donne-t-il bien un modèle ?

Oui. Une clause positive sur trois variables interdit trois zéros. Sa négation littéral par littéral interdit trois uns. Les quatre choix de triplet laissent exactement les affectations de poids deux. Le bit de lecture est vrai et figure dans les quotas de ses deux extrémités, les sites 0 et 1. Chacun de ces sites a donc exactement un bit vrai parmi ses trois liaisons cachées. Cela donne une sortie cachée et deux entrées au site A, une entrée cachée et deux sorties au site B. Appliquer le quota initial de deux entrées et deux sorties aux trois liaisons restantes rendrait la formule artificiellement contradictoire. Le [constructeur](../../07_EXPERIMENTS/CYC-0075/mobilite.py) ajoute bien la lecture aux listes d’incidence avant de la retirer des adjacences de recherche.

Pour un support ordonné, prenons la clause dont le premier littéral est positif. Elle est fausse exactement sur le motif de bits `0,1,0,1,…`. Son opposée est fausse sur `1,0,1,0,…`. Ce sont les deux sens dirigés puisque le parcours alterne les sites A et B. Les étiquettes, ordonnées tout au long du cycle, servent à construire les clauses. Leur tri sert uniquement à détecter les doublons. Chaque support effectivement ajouté est vérifié contre les incidences du graphe. Une omission affaiblirait la formule et laisserait valide la déduction depuis l’insatisfiabilité. L’ajout d’un faux support ou d’une mauvaise clause pourrait en revanche invalider cette déduction.

### L’élagage peut-il manquer un support ?

Soit un cycle de longueur `m ≤ 12`, de plus petit sommet `s`. Au sommet atteint après `j` pas, les deux portions du cycle fournissent dans le sous-graphe des indices au moins égaux à `s` des chemins de longueurs `j` et `m−j` vers `s`. La distance calculée vaut donc au plus `min(j,m−j) ≤ 6`, et la somme utilisée pour élaguer vaut au plus `j + (m−j) ≤ 12`. Les contraintes de simplicité acceptent chaque préfixe, et le test sur les deux voisins de `s` retient un seul sens. Le générateur en période six donne 864 couples d’extrémités distincts et aucune boucle.

J’ai refait l’inventaire à partir de `reseau(6)` avec un autre algorithme. Pour chaque minimum `s` et chaque demi-longueur de deux à six, j’ai groupé par extrémité les chemins simples partant de `s` dont les autres sommets sont supérieurs à `s`. Chaque paire non ordonnée de chemins de même longueur aux intérieurs disjoints donne un cycle simple. Réciproquement, le sommet opposé à `s` détermine sa paire. Ce décompte, sans la borne de distance du constructeur, donne 0, 858, 1 284, 10 248 et 43 467 supports aux longueurs 4, 6, 8, 10 et 12.

### La référence atteint-elle bien douze ?

Le même calcul vérifie deux entrées et deux sorties à chacun des 432 sites de P avant le masquage de la lecture. Parmi les cycles inventoriés, 781 supports de longueur douze alternent les bits de P et aucun support plus court ne les alterne. Un parcours dirigé de P passe successivement par les liaisons `1, 46, 45, 66, 65, 86, 85, 106, 105, 126, 125, 2`. Ce contrôle par paires de chemins recoupe la recherche de plus courts retours du [compte rendu d’expérience](../../07_EXPERIMENTS/CYC-0075/experience.md).

### Jusqu’où porte la réfutation ?

Le [contrôleur RUP](../../07_EXPERIMENTS/CYC-0071/verifier_lrat.py) suppose chaque littéral de la clause dérivée faux, vérifie chaque propagation sur une clause active et exige un conflit final. Les suppressions affaiblissent la base courante. La dérivation de la clause vide donne donc la contradiction voulue. J’ai relu ce mécanisme. Le compte rendu d’expérience documente le rejeu numérique des 313 969 ajouts.

L’inversion de tous les arcs transporte le verdict à la fibre où la lecture vaut B vers A, en conservant le masquage de 0, les quotas et toutes les longueurs. Si le plafond descend à onze, P n’a aucun mouvement admissible. Si les quotas sont abandonnés, l’orientation complète de A vers B est acyclique et contredit l’universalité. Changer la période ou la liaison masquée demande un argument propre au nouveau graphe ou une symétrie établie. L’existence d’un voisin à chaque état ne tranche pas la connexité. Le verdict examiné s’arrête à la mobilité.

Je confirme cet avis pour la version finale d’empreinte `cef66502e48c419f0366cdd69c26fdfdcf5cbfec73df176d1687a1dee6fb366b` après vérification du préfixe identique de 5 290 octets, de la concordance des nombres avec le [rapport de B](../../07_EXPERIMENTS/CYC-0075/b.md) et des douze arcs du cycle de P cité dans sa note.
