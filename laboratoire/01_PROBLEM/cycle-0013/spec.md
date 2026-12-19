# CYC-0013 · Reconnaître une parité gardée et localiser un mot absent

Énoncé commun transmis aux trois explorations indépendantes avant leur réponse.

> À partir du bloc de 3-CNF et de son bord fourni sans identifier la garde, retrouver un bit activant la parité sur les autres bits, détecter et localiser exactement une solution de bord absente, comparer des tailles croissantes, distinguer essai et garantie.

## Conventions de la famille étudiée

Ces précisions de la direction explicitent l’interprétation du témoin de la fiche 43. Le texte cité ci-dessus est celui qui a circulé dans les trois contextes.

Le bloc F est une conjonction de clauses de largeur au plus trois. Le bord B est une liste de n coordonnées distinctes, dont l’ordre sert à écrire les mots. Le support R réunit les mots x sur B admettant au moins une extension qui satisfait F. Une solution absente désigne un mot du bord. Les multiplicités d’extensions privées sont ignorées.

Pour n ≥ 4 ports, dont n−1 données, un modèle idéal M(g,a,p) admet tous les mots de la tranche x_g ≠ a. Sur la tranche x_g = a, il admet exactement les mots de parité p sur l’ensemble B privé de g. Le rôle g, la valeur activante a et le second membre p sont inconnus. La famille cible comprend M et M privé d’un seul de ses mots z. L’omission peut toucher l’une ou l’autre tranche. On attend un diagnostic exact avec (g,a,p), et, dans le second cas, le mot z dans l’ordre fourni. En dehors de la famille, éprouver le refus sur les formes adverses et justifier les conditions du rejet. L’unicité des paramètres et la borne d’arité demandent une preuve.

Aux arités auxiliaires de deux et trois ports, restituer tous les modèles compatibles lorsqu’il y a ambiguïté. La campagne principale commence à quatre ports. Comparer le bloc historique et des tailles croissantes, en indiquant ce qui est fourni au calcul et ce qui est réservé à l’oracle. Mesurer le coût de projection et le coût de reconnaissance avec des unités identifiées. Un calcul exhaustif aux petites tailles sert de contrôle indépendant. Préciser le domaine de correction logique et ce qui est établi sur les ressources. Le problème du choix du bloc et du bord dans une formule SAT générale dépasse ce cycle. Niveau envisagé après relecture, 2 ou 3.
