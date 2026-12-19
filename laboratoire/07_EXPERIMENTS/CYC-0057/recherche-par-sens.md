# Recherche par le sens avant indexation du cycle

**Problème abstrait.** Un ensemble fini porte une application v vers des vecteurs binaires. Un instrument retourne la taille de l’image réciproque d’un sous-espace, réduite modulo une puissance de deux. En choisissant les sous-espaces successivement d’après les résultats, peut-on distinguer une fibre vide d’une fibre non vide au-dessus de l’origine ?

Requête initiale de la commande locale « memoire.py sens --origine laboratoire » :

> Un entier mesure la taille d’une fibre. Comment détecter zéro lorsque seuls ses restes sont observés, en regroupant les éléments par symétrie ?

Réponse : Aucune correspondance. Consulter memoire/par-sens.md ou memoire/par-mots.md.

Reformulation effectivement soumise au même index avant d’y ajouter la fiche du cycle :

> Étant donnée une application, chaque fibre est-elle une union de classes de même taille ? Comment distinguer la fibre vide d’une fibre non vide par son comptage modulo deux, à partir du rang et du noyau ?

Premiers résultats dans l’ordre rendu :

- 14-limites-compression · Où l’interpolation et l’ordre des variables rencontrent une limite (Compter les solutions, Mesurer les dépendances entre groupes de variables)
- 15-controles-representation · Deux formules qui changent de taille quand on change de représentation (Compter les solutions, Mesurer les dépendances entre groupes de variables)
- 16-coupures-affines · Un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées (Compter les solutions, Mesurer les dépendances entre groupes de variables)
- 17-clauses-mixtes · Compter les interactions entre clauses après élimination des parités (Compter les solutions, Mesurer les dépendances entre groupes de variables)
- 19-comptage-structure · Quelle amélioration viser sur le comptage de clauses et de parités ? (Compter les solutions, Mesurer les dépendances entre groupes de variables)

La fiche 16 exploite les fibres d’une application linéaire et l’identité ou la disjonction de leurs supports. La fiche 17 complète une base sur des coordonnées conditionnées et dégage les paramètres libres. On emprunte le fait élémentaire que la projection qui oublie t coordonnées binaires libres a des fibres de taille 2^t. Dans la construction du cycle, fixer les sélecteurs rend exactement ces bascules invisibles à v. Toutes les observations qui dépendent seulement de v restent donc constantes sur chacune de ces fibres. Cette hypothèse est vérifiée sur les témoins. L’application v d’une entrée générale peut être non linéaire. Le mécanisme révèle une perte d’information, sans donner de réduction universelle par élimination de coordonnées. [Fiche 16](../../../fiches/16-coupures-affines.md) · [Fiche 17](../../../fiches/17-clauses-mixtes.md)
