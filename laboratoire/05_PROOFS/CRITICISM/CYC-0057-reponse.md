# Réponse et amélioration de la précision en cours de sélection

## Rectification du modèle d’observation

Les couples de témoins ont en commun le nombre de variables, le nombre de clauses et les portées ordonnées. En DIMACS décimal, le signe négatif peut employer un caractère de plus. Les fichiers ternaires originaux à t=1 ont 197 et 199 octets. Nous livrons aussi la présentation négative avec deux espaces supplémentaires dans l’en-tête, qui conserve chaque jeton. Elle a exactement les mêmes 199 octets **en longueur** que la présentation positive. Pour tout t, la différence de signe porte sur une clause courte ou ses deux extensions ternaires, d’où un ou deux octets à égaliser. Pour la représentation canonique à bits de signes de largeur fixe, les deux longueurs sont déjà égales. Le prédicat d’impossibilité porte sur les observations résiduelles et les métadonnées communes. La séquence des valeurs intermédiaires internes (par exemple les branches conditionnées sur des variables d’une équation) et le contenu des clauses ne sont pas des entrées de l’algorithme de décodage exclu. [DIMACS négatif de même longueur](../../07_EXPERIMENTS/CYC-0057/triplets-zero-meme-longueur.cnf) · [DIMACS positif](../../07_EXPERIMENTS/CYC-0057/triplets-multiple.cnf)

## Une précision décroissante que le contre-exemple laisse possible

Le contradicteur propose de garder un entier que l’algorithme de référence a déjà produit. Cette amélioration porte sur le **même appel au compteur**. Soit C le compte inconnu d’une feuille clairsemée. Après j choix gloutons exacts, le préfixe A laisse U=N(A)=C+D_j survivants, avec

    0 ≤ D_j ≤ B_j = floor(2^n 3^j / 4^j).

Pour tout candidat h, les C vrais modèles restent. Le nombre N_h=N(A;h) est entre C et U. En particulier 0≤U−N_h≤W_j=min(U,B_j). Pour W_j>0, prenons ell égal à la longueur binaire de W_j, autrement dit 2^ell>W_j. Un appel qui ne fournit que r_h=N_h modulo 2^ell suffit cette fois. En effet,

    N_h = U − ((U − r_h) modulo 2^ell).

La différence entre U et le compte cherché est dans un intervalle de largeur strictement inférieure au module. Au cas W_j=0, il n’y a plus aucun faux survivant, ou bien U=0 : le compte est déjà U. Ce décodage établit aussi la validité de la variante de classement qui poursuit sans arrêt spécifique aux réponses positives. Un module égal à la largeur ne suffit pas en général, car il confond ses deux extrémités. La connaissance de U et du progrès déjà certifié distingue cette situation des deux transcriptions résiduelles identiques.

**Algorithme pour une décision.** Lire et normaliser la 3-CNF comme dans la proposition d’interpolation et garder les mêmes replis et la même sparsification. Une feuille impossible est NON, une feuille sans clause est OUI. Pour toute autre feuille non traitée par le repli, utiliser les mêmes premières lignes et les mêmes candidats que la source. Obtenir le minimum exact du premier tour par le compteur avec la précision sûre b sur chaque branche non triviale de b variables (démonstration §2). Ceci donne j=1 et U pour poursuivre. Ensuite :

1. Si U=0, la feuille est NON. Si U>B_j, la feuille est OUI, car C=U−D_j≥U−B_j>0.
2. Sinon 1≤U≤B_j. Tout N_h est entre 0 et U. Prendre ell égal à la longueur binaire de U. Calculer le résidu de chaque compte à cette précision : son représentant non négatif **est l’entier N_h**. Le décodage général ci-dessus donne le même résultat. Garder un minimiseur avec le départage d’origine, puis mettre à jour U et j.
3. Rendre OUI pour le fichier au premier verdict de feuille positif, ou NON si toutes ses feuilles sont négatives. On peut aussi traiter toutes les feuilles et prendre leur disjonction pour comparer les majorations.

Un appel résiduel est réalisable depuis la liste des équations. Dans chaque branche interne à b variables, traiter les systèmes constants directement. Pour une branche non triviale, calculer le relèvement avec min(b,ell) couches. Si b<ell, cette précision restitue déjà l’entier exact de la branche. Sinon elle rend son reste au module demandé. Additionner les sorties de branches modulo 2^ell. Conserver les calculs d’Hermite sur les rationnels comme dans le texte. Les contrôles de faisabilité du plan ou l’énumération exhaustive des replis produisent, selon le cas, les mêmes entiers exacts ou leurs résidus. Choisir le premier minimiseur exact en cas d’égalité donne les mêmes préfixes que dans la source à chaque tour exécuté. La contraction des faux survivants s’applique donc par induction ; les arrêts anticipés ont la justification de l’étape 1. Le minimum du tour précédent donne U immédiatement, sans nouvel appel pour le préfixe.

## Effet sur le calcul entier

Le nombre maximum de tours par feuille traitée par la sélection devient

    j* = floor(n/log₂(4/3)) + 1,

car B_j=0 dès que 2^n(3/4)^j<1 et la feuille est alors décidée. Ainsi j*≈2,4094n au lieu de 3n. Il s’agit d’une borne sur le **nombre de tours spécifié** (et sur les appels aux compteurs candidats), pas d’un pourcentage mesuré du temps complet. Une implémentation n’a pas besoin d’évaluer le logarithme : elle calcule B_j par un produit entier et un décalage de 2j bits, sans arrondi flottant. Pour j≤3n, le numérateur 2^n3^j a O(n) bits ; le maintien de 3^j par multiplication par 3, le décalage, les comparaisons et le décodage ont un coût polynomial en n. Chaque résidu et minimum emploie au plus n+1 bits. Un candidat peut nécessiter encore près de n couches en début de sélection. Plus tard, un candidat en cours de décision emploie au plus bit_length(B_j), potentiellement bien moins. En particulier, si U est petit, c’est bit_length(U) qui s’applique.

Le prétraitement, les coûts par branche et par interpolation, les tailles rationnelles et les coûts d’énumération sont bornés comme au §2 de la démonstration. La borne est désormais de j*·(2m_feuille)^P appels de candidats au plus sur une feuille non triviale, sans dernier appel identique. En reprenant le réglage des paramètres pour toutes les tailles et toutes les densités, la décision complète demeure en poly(L+n+m)·2^{O(n(log log n)²/√log n)} opérations binaires et espace polynomial. Le gain de tours ne change pas cet ordre d’exposant. Il ne bat pas la borne générale plus fine de l’annexe tensorielle. Le premier tour exact peut déjà être coûteux, et les facteurs de mesures, d’affectations locales et de sparsification demeurent dans l’analyse. Nous ne déduisons aucune minoration du temps de décision sur toute 3-CNF.

Le témoin principal exclut une précision exclusivement résiduelle uniformément sous-linéaire à tous les tours. Il n’exclut pas la combinaison d’un entier exact initial, d’un budget prouvé pour les faux survivants et de précisions plus courtes ensuite. Les deux résultats sont des conséquences distinctes de la même analyse de l’information utilisée dans le compteur. [Démonstration figée](../DRAFTS/CYC-0057.md) · [Critique](CYC-0057-critique.md)
