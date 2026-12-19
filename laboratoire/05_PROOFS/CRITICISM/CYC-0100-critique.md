# CYC-0100 · Critique indépendante avant confrontation aux expériences

## Questions et réponses

**La compression perd-elle un rang au seuil ?** Non. Pour un budget entier positif ou nul $U$, elle suffit dès que $p<2^U$. L’égalité réclame déjà un NON supplémentaire avec cette construction.

**Des blocs de variables disjoints imposent-ils des coupures distinctes ?** Non. Même la demi-clique admet deux inversions sur supports disjoints avec une seule coupure.

**Le témoin facile est-il uniforme ?** La construction établit directement une famille non uniforme. Le choix exact de son paramètre mérite une justification pour conclure à P.

## Témoin à rejouer

Pour tout $v=2k$ avec $k≥3$, partager les sommets en deux moitiés. Prendre comme positifs les cliques isolées sur ces moitiés, comme négatifs deux graphes réduits chacun à une arête transversale différente, $e$ et $e'$. Apparier chaque positif à un négatif. Les deux unions de supports sont disjointes. Prendre le rang $z=x_e∨x_{e'}$, donné par l’entrée du seul NON de l’expression $H∧(z∨¬z)$, avec $H$ en disjonction monotone de cliques. Les deux inversions donnent le même intervalle $(0,1]$. Le coût de cette réalisation peut être exponentiel. Le témoin attaque seulement la déduction de disjonction à partir des supports. Il respecte la réserve du brouillon sur l’inclusion du négatif dans le positif suivant. Pour choisir les inversions indépendamment, garantir cette inclusion pour tout couple admissible entre blocs voisins ou prouver l’existence de choix compatibles.

## Hypothèses et coûts

Le gel requiert un ordre topologique et l’emploi des **entrées** des NON. Le premier désaccord garantit la comparaison, même pour un mot absent. La croissance du rang survit sans monotonie de la fonction. L’incomparabilité des inversions exige celle-ci. Une attribution libre sur une antichaîne ne garantit aucune reconnaissance économique. La reconstruction exige les coupes et les feuilles en circuits monotones, avec partage facturé une fois. Le sélecteur paie bien un NON par niveau et les indicatrices de préfixes. La description topologique couvre les choix câblés.

Le minimum porte sur les fusions contiguës sans inversion. Une feuille commune peut déjà suffire malgré toutes les inversions voisines. Le choix glouton et la recherche du premier positif sont existentiels. Aucun algorithme polynomial de reconnaissance d’un regroupement valide n’en découle. Le surcoût reste polynomial pour $s≤b^D$, $D$ fixé, grâce à $M<2b$. Le séparateur spécialisé suppose des fils et constantes gratuits. Une substitution par circuits devrait ajouter leur coût.

L’interpolation exige la monotonie des étiquettes et conserve un rang prescrit seulement en payant ses coupes. Elle dépend du dialogue et ne simule ni consultation du DAG ni exploration exhaustive d’une fibre. Les bandes donnent une garantie polynomiale pour $2^Δ=O(\log b)$. Le comptage final demande une difficulté superpolynomiale **uniforme** sur tous les blocs, des bits libres disjoints et une montée par bloc. Il ne couvre pas les restrictions qui réutilisent des bits.

## Réserve sur les familles

Pour garantir P sans devoir calculer exactement un plafond de logarithme réel élevé à une puissance fractionnaire, choisir $L_b=⌈\log b⌉$, puis $u=⌈\sqrt{L_b^5}⌉$ par arithmétique entière. Calculer $d$ par comparaison de $2^q u^2$ à $b+u^2$. Cette variante conserve les ordres annoncés si le minorant cité vaut pour ces paramètres.

Sous les minorants invoqués, $T_*≤d$ à toute taille assez grande et les deux conclusions sur $p$ suivent pour chaque $D$ fixé, éventuellement à vide. Le théorème d’existence à déficit fixé ne donne aucune uniformité quand le déficit diverge. Les énoncés externes restent à contrôler séparément. Seuls l’énoncé et le brouillon ont été lus.
