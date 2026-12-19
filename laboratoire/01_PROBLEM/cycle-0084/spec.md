# CYC-0084 · La masse θₙ = |Eₘ₋d|/|Eₘ| du critère de CYC-0011 tend-elle vers zéro ?

## Question

Pour tout couple fixé de réels c ≥ 1 et β ∈ (0, 1), avec les paramètres ci-dessous, décider si θₙ = |Eₘ₋d| / |Eₘ| tend vers zéro quand n tend vers l'infini, et donner un majorant explicite de θₙ en fonction de n, c et β. Si θₙ ne tend pas vers zéro, exhiber une suite de longueurs et un minorant.

Ce qui fait l'enjeu : à toute longueur assez grande, les deux règles de lignes quadratiques et cubiques prolongées depuis n = 49 rejettent ensemble, sous ν, une masse au moins θₙ(1 − o(1)) (C-133, résultat reproduit). Les pièces disponibles ne disent pas si cette masse dépasse 1/4, seuil du critère C-090. Un contre-auditeur a estimé, sans le vérifier, que θₙ tend très vite vers zéro. La fiche du blocage « Critère faux à la seule longueur calculée » fait de cette comparaison une condition de réexamen.

## Modèle et conventions (ceux de CYC-0011)

- n ≥ 2 entier, N = 2ⁿ.
- **Eⱼ** contient une fois chaque fonction distincte F : {0,1}ⁿ → {0,1} calculable par un DAG d'au plus j portes de la base B₂ (les seize fonctions binaires). Les sources constantes 0 et 1 et la sortie directement sur un fil sont gratuites. Profondeur et partage sont libres. E₀ contient donc les constantes et les n projections.
- **Paramètres.** a = ⌊2^(βn)/(cn)⌋, m = a − n − 1, p = binom(n, 2), d = 2p + 3·binom(n, 3), θₙ = |Eₘ₋d| / |Eₘ|, défini dès que m ≥ d.
- Pour c, β fixés, m/n³ tend vers l'infini : la condition m ≥ d n'exclut qu'un préfixe fini de longueurs.

## Ce qui est acquis (registre du laboratoire)

- **C-129, résultat reproduit.** Pour m ≥ d, la projection de ν sur les coefficients quadratiques et cubiques domine θₙ fois l'uniforme. Ajouter à une fonction de Eₘ₋d une somme de monômes quadratiques et cubiques coûte au plus d portes, et ces translations sont injectives de Eₘ₋d dans Eₘ. Les deux écarts sur cette projection sont donc au plus 1 − θₙ. Aucune valeur numérique de θₙ n'est connue.
- **C-133, résultat reproduit.** À toute longueur assez grande, la masse rejetée en commun est au moins θₙ(1 − o(1)) > 0. La borne autorise θₙ à tendre vers zéro.
- À n = 49 et pour c = 1, β = 1/4, on a m = n = 49 < d : θ₄₉ n'est pas défini.

## Résultats attendus

- **R1 · Antériorité.** Un résultat publié qui donne directement le comportement de |Eⱼ₋ₖ| / |Eⱼ| (ou une quantité qui le commande) pour des tailles de circuits de cet ordre, avec sa source exacte, ses hypothèses et leur traduction. Sinon, les références examinées et pourquoi elles ne s'appliquent pas.
- **R2 · Énoncé.** Soit un majorant explicite θₙ ≤ f(n, c, β) démontré pour tout n assez grand, avec f → 0, et le premier n à partir duquel il s'applique ; soit un minorant qui empêche θₙ de tendre vers zéro sur une suite infinie. Préciser les constantes (coût exact dans la base B₂ de chaque construction employée).
- **R3 · Expérience.** Un programme exécutable (Python, bibliothèque standard) qui calcule exactement |Eⱼ| pour tout j aux petites longueurs n = 2, 3, 4, et qui contrôle, pour chaque j et chaque k où cela a un sens, l'inégalité ou l'identité finie sur laquelle repose R2. Distinguer ce qui est calculé de ce qui est extrapolé.
- **R4 · Portée.** Ce que le résultat change pour C-129, C-133 et le critère C-090 (Bₙ + Rₙ ≤ 1/4), et ce qu'il laisse ouvert. En particulier, dire si la comparaison de θₙ(1 − o(1)) au seuil 1/4 est décidée, pour quels couples (c, β) et à partir de quelle longueur.

## Exemples limites à traiter

- β proche de 1 : le majorant tend-il encore vers zéro ? Que se passe-t-il pour β ≥ 1 ?
- c très grand, avec β fixé.
- La plus petite longueur n où m ≥ d pour c = 1, β = 1/4, et la valeur du majorant à cette longueur.

## Hors périmètre

Toute conclusion sur P contre NP, sur Gap-MCSP ou sur la valeur de Bₙ + Rₙ. Le résultat visé porte sur une quantité de comptage du critère de CYC-0011.

## Réussite

Niveau 3 visé : un énoncé démontré, avec ses constantes, critiqué et audité, et une expérience exécutable qui contrôle les cas finis. Si seul un résultat partiel est obtenu (par exemple un majorant qui ne tend vers zéro que pour certains couples), le cycle donne l'énoncé démontré et le reste au même critère.
