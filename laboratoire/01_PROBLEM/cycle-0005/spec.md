# CYC-0005 · Combien de portes non affines faut-il pour séparer la promesse Gap-MCSP ?

## Modèles et entrées

Fixons un entier n ≥ 1 et N = 2ⁿ. Une entrée t ∈ {0,1}ᴺ est la table complète d’une fonction sur n bits, en ordre lexicographique. Un circuit **intérieur** calcule cette fonction à partir de ses n arguments. On note s(t) son nombre minimal de portes dans un DAG booléen à une sortie, avec les 16 fonctions binaires de la base B₂, constantes 0 et 1 disponibles comme sources, fils partageables et profondeur libre. Les portes seules coûtent une unité. Une sortie directement prise sur une source coûte zéro.

Pour tous entiers 0 ≤ a ≤ b, posons M(n,b) = |{t : s(t) ≤ b}|. Un circuit **extérieur** D prend les N bits de t comme entrées. Il est correct si D(t) = 1 pour chaque t de taille intérieure s(t) ≤ a et D(t) = 0 pour chaque t de taille intérieure s(t) > b. Entre ces deux régions, sa sortie est libre. Le circuit extérieur a la même base B₂, avec profondeur et réutilisation des fils libres, sans condition d’uniformité entre longueurs. Soit q(D) son nombre de portes dont la fonction locale n’est pas de la forme α ⊕ λu ⊕ μv sur F₂. Les portes affines sont permises en nombre arbitraire et ne contribuent pas à q(D).

## Lemme candidat

Pour tout n ≥ 1, tous 0 ≤ a ≤ b, tout DAG extérieur D correct sur la promesse et toute table OUI t₀, il existe un sous-espace affine V de F₂ᴺ qui contient t₀, de codimension au plus q(D)+1, tel que D(t) = 1 pour **tout** t ∈ V. En particulier,

$$
q(D)\ \ge\ \max\{0,\ N-1-\lfloor\log_2 M(n,b)\rfloor\}.
$$

L’objet vérifiable est une preuve pour ces quantificateurs, ou un contre-exemple. Pour le certificat géométrique, décrire comment extraire de (D,t₀) des équations affines définissant V et comment contrôler leurs rang, point d’ancrage et valeur de sortie sur V. Un contrôle exhaustif de ce dernier point est recevable sur un petit exemple. Le lemme ne demande aucune procédure efficace pour reconnaître les instances NON à partir de leur table.

## Valeur pour la magnification

Aux seuils a = ⌊2^(βn)/(cn)⌋ et b = ⌊2^(βn)⌋, avec c ≥ 1 fixé et 0 < β < 1 fixé, dériver ou contester la borne cible q(D) ≥ N − O((b+1) log₂(n+b+2)) = N − o(N), pour tout n assez grand et tout D correct. Il faut fournir un décompte de descriptions des circuits **intérieurs**, y compris le choix de sortie, les valeurs constantes et les tailles inférieures à b. La taille totale du circuit extérieur est au moins q(D).

La prémisse de magnification exige davantage. Pour le c universel du théorème 1.4 d’Oliveira, Pich et Santhanam, il faudrait un même ε > 0 et un β₀ > 0 tels que, pour chaque 0 < β < β₀, à des longueurs n arbitrairement grandes, aucun circuit général de taille au plus N^(1+ε) ne soit correct sur la promesse correspondante. Cela impliquerait NP ⊄ P/poly, puis SAT ∉ P. Indiquer où la mesure par la dimension d’un seul sous-espace plafonne et quel supplément serait nécessaire pour atteindre ce seuil. La conclusion mathématique du cycle se limite au lemme affiché et à sa spécialisation.

## Mise à l’épreuve et critère d’abandon

À n=3, a=0 et b=1, énumérer les réalisations intérieures à zéro et à une porte et vérifier la stricte inégalité du côté NON. Traiter aussi b assez grand pour que la région NON soit vide, les sorties constantes et les portes réutilisées. Un seul triplet (D, promesse, t₀) admissible sans sous-espace de la dimension annoncée réfuterait le certificat. Un D correct avec q(D) sous le membre de droite réfuterait l’inégalité numérique. Une seule complétion correcte sur la promesse suffit pour une réfutation, et le point t₀ choisi doit être OUI.
