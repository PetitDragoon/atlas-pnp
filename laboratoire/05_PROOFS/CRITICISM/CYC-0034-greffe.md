# Contre-épreuve indépendante préalable · Greffe quadratique sur deux coordonnées

28 novembre 2026. Relecture des bilans CYC-0031, CYC-0027 et de leurs conventions. Le repère affiné de synthèse à 52 entrées a été proposé par la direction et vérifié ici par normalisation et arithmétique entière. Les dénombrements portent ci-dessous sur des fonctions, des corrections ou des incidences, selon l'objet indiqué.

## Une source sans contrôle

Sur des coordonnées disjointes, prendre un fond H de coût exact r≥2, b≥2 facteurs B, d≥1 entrées fictives D et deux entrées fraîches u,v. Poser P=H∏_{i∈B}x_i et F=P⊕uv. Toute entrée du bloc P ou de D laisse uv libre après sa fixation. Toute fixation de u ou v laisse disponible la section P à une valeur appropriée de l'autre entrée. Aucun indice de F ne force une constante. De plus, aucune dérivée première n'est identiquement un. Les dérivées en u,v sont v,u. Une dérivée intérieure au produit s'annule en annulant un facteur distinct de l'indice dérivé, et une dérivée en un indice fictif est nulle. Ainsi ces sources sont hors de chaque K_p, même K_1 au sens naturel.

Pour toute table multivariée T indépendante de u,v, s(T⊕uv)=s(T)+2. Le calcul explicite ajoute deux portes. La restriction u=1 puis v=0 économise deux portes et rend T. La première entrée est essentielle, la seconde l'est après la première fixation, et chaque résidu est encore multivarié. Le lemme d'élimination de CYC-0031 propage les constantes et les signes dans les tables binaires du DAG, partage compris. La fixation successive des b facteurs sur leur valeur un donne s(P)=r+b par le même lemme et la construction réciproque. Donc s(F)=M=r+b+2.

## Classe entière, partenaires et absence de compensation interne

Choisir x,y dans B et w dans D. Avec K=H∏_{B hors {x,y}}x_i, on a s(K)=r+b−2=M−4. Les 256 corrections distinctes de la classe de F s'écrivent G=(xyK⊕a(x,y,w))⊕uv. La table avant greffe reste multivariée pour tout a, sa restriction à x=y=1 et w fixé donnant K ou son complément. L'élimination des deux variables fraîches s'applique donc à chacune des 256 corrections.

Exactement 240 octets a dépendent de w, dont les 128 de poids impair, une table indépendante de w ayant poids pair. Pour ces 240 corrections, fixer w=0 économise une porte. Après cette fixation, la dérivée en x à y=1 vaut K⊕c, donc x est essentielle. Fixer ensuite x=1 laisse la dérivée en y égale à K⊕c' et y essentielle. Fixer y=1 restitue K ou son complément. Les trois résidus restent multivariés. La complémentation du fond, qui est multivarié, s'absorbe à la sortie de sa dernière porte. Ainsi s(G)≥s(K)+5=M+1. La face d'origine de F est paire, car indépendante de w. Les 128 octets de parité opposée ont dès lors tous coût strictement supérieur à M.

Pour chacune des adresses (1,1,e), e=0,1, le partenaire vaut [xy(K⊕[w=e])]⊕uv, de coût au plus s(K)+5, donc exactement M+1. Sur chaque face extérieure, le terme uv est constant sur les huit sommets et la source entière est indépendante de w. La face initiale de F et toutes les faces normalisées sont paires, donc la classe est haute de poids ρ=1. Les deux arêtes sont positives et survivent à toute annulation interne. Les six autres adresses ne sont pas nécessaires. Chacune des binom(b,2)d valeurs du triple certifie deux incidences distinctes. Pour une seule fonction F on obtient m(F)≥b(b−1)d.

## Calendrier et deux repères entiers

Fixer c≥1 et 0<β≤1/4. Prendre b=d=⌊n/5⌋, h=n−2b−2, t=⌊h/2⌋ et r=M(n)−b−2. Le majorant élémentaire (r+1)(t+r+2)[16(t+r+2)²]^r pour le nombre de descriptions sur t entrées a logarithme binaire O(2^{βn}) et le logarithme du nombre de tables est 2^t avec t=3n/10+O(1). À toute longueur assez grande, une table a donc coût supérieur à r. Sur un chemin depuis zéro jusqu'à elle, basculer un minterme ajoute au plus t portes, par conjonction de t littéraux puis XOR. Le prédécesseur du premier dépassement a coût j∈[r−t+1,r], avec j≥2. Les h−t entrées libres permettent d’ajouter r−j≤t−1 variables par XOR. Chaque ajout coûte exactement une porte par fixation et produit le fond recherché.

Le minorant m(F)/q≥b(b−1)d/q tend en son membre droit vers 6/125, pour q=binom(n,3). Le plafond 1/(6√k) tend vers zéro. L'existence est établie à toute longueur assez grande pour chaque couple fixé.

Pour (c,β)=(1,1/4), choisir les repères suivants, indépendamment du partage asymptotique. Les bits se rapportent au majorant affiné U calculé ci-après.

| n | M | b | d | h | t | r | bits de U | 2^t | j minimal | triples | incidences | q | k | 36k m_min²−q² |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 49 | 49 | 20 | 9 | 18 | 9 | 27 | 270 | 512 | 19 | 1710 | 3420 | 18424 | 23 | 9345175424 |
| 52 | 104 | 20 | 10 | 20 | 10 | 82 | 1001 | 1024 | 73 | 1900 | 3800 | 22100 | 25 | 12507590000 |

Une porte à deux fils identiques, avec un argument constant ou de table inessentielle donne un fil constant ou unaire. Dans un circuit minimal pour une fonction multivariée, elle s'élimine par propagation de signes ou de constantes. Pour chaque paire non ordonnée de fils distincts, les dix tables essentielles se répartissent en cinq classes modulo complément de sortie. Les représentants sont les quatre conjonctions de littéraux et le XOR. En traitant les portes dans l'ordre topologique, incorporer chaque signe de fil dans la table des consommateurs puis choisir un représentant pour la sortie de la nouvelle porte. La table de sortie se retrouve à un bit près. Une sortie multivariée minimale utilise sa dernière porte. Pour t entrées, la population des tables de coût ≤r est donc majorée par

    U=2+2t+2∑_{ℓ=1}^r ∏_{i=0}^{ℓ−1} [5 binom(t+i,2)].

Le terme initial couvre toutes les constantes et tous les littéraux. Le facteur deux des autres termes couvre les deux signes de sortie. À 52 entrées, log₂ du dernier produit vaut environ 999,132028, log₂U environ 1000,132099. Le test matériel emploie U.bit_length()≤2**t. Pour les coûts 49 et 104, le rayon se calcule par isqrt(isqrt((1<<n)//n**4))−n−1. L'algorithme de remplissage fournit l'existence des deux fonds, sans construire les tables correspondantes sur 49 et 52 entrées.

## Contrôle fini directement sur les tables

Sur sept entrées étiquetées w,x,y,u,v,z₀,z₁, poser K=z₀⊕z₁ et F=xyK⊕uv. La source possède six entrées essentielles et cinq portes explicites, donc s(F)=5. Une exécution indépendante avec tables entières de 128 bits a formé les 256 corrections distinctes. Elles sont toutes sans contrôle. Les 240 corrections dépendant de w, dont tous les 128 octets impairs, ont sept entrées essentielles. Elles exigent dès lors au moins six portes par la borne du nombre d'entrées essentielles d'une sortie de DAG. Les deux cibles des adresses (1,1,0) et (1,1,1) coïncident bit pour bit avec les circuits à six portes donnés ci-dessus. Cet univers fini sert à contrôler la classe. Son rayon cinq n'est pas un repère du calendrier.

## Population que l'on peut aussi majorer

Soit T_p l’ensemble des fonctions distinctes à n entrées de coût exact M≥n qui s’écrivent F=P⊕uv, pour une paire étiquetée de variables fraîches et un P ayant au moins p contrôles (de toutes polarités) sur les n−2 autres entrées. Prendre 2≤p≤n−4. Alors p! |T_p|≤V_M−V_{M−1}. Cela couvre ces greffes en autorisant les contrôles et les éventuels indices supplémentaires de P à varier. Fixer la paire puis appliquer CYC-0031 donnerait une perte binom(n,2). On peut la supprimer.

Relier deux indices essentiels quand leur dérivée mixte n'est pas identiquement nulle. Pour une fonction canalisante Q multivariée, un contrôle i est adjacent à chaque autre indice essentiel j. La dérivée en j sur la branche absorbante est nulle, celle sur la branche de continuation ne l'est pas. Les indices essentiels de Q appartiennent donc à une seule composante. Pour P comme ci-dessus, s(P)=M−2≥n−2, et au moins trois de ses entrées sont essentielles, puisque toute table sur au plus deux entrées coûte au plus une porte. Dans F, la paire {u,v} constitue l'unique composante de taille deux. Les fictives sont isolées. Lire la paire puis la fixer en (0,0) restitue P.

Marquer une permutation des p premiers contrôles de P et remplacer P par le noyau codé Q de CYC-0031, en alternant les verdicts et en laissant le dernier étage intact. On a s(Q)=s(P)=M−2, et Q possède encore son contrôle extérieur. La greffe Q⊕uv a coût exactement M par le lemme précédent. Elle révèle la paire comme unique composante de taille deux, puis Q en fixant celle-ci à zéro. Le décodeur de CYC-0031 restitue P et la permutation. Ainsi p! marquages par source s'injectent dans la couche exacte M sur n entrées.

Pour tout sous-ensemble de T_p, la contribution en arêtes survivantes divisée par qV_M est donc au plus 8/p!, y compris après sélection des sources exceptionnelles. À triple fixé la contribution signée en valeur absolue divisée par 8V_M est au plus 1/p!, lorsque la somme porte sur les poids normalisés w_I(F) des arêtes brutes ou survivantes. Une correction signée distincte sert au minterme observé, et T_p tel que défini avec le produit uv positif n'est pas a priori invariant par translations. Le témoin individuel et le codage de la sous-population laissent ouverts le solde du complément dans son ensemble, C-238 et les cinq autres passages de C-208.
