# CYC-0088 · Branche de rejeu de VP ≠ VNP (OpenAI) : quelles informations du circuit supposé lit-elle, et tiennent-elles quand le circuit n'est juste que sur le cube ?

## Question

La preuve d'OpenAI de VP ≠ VNP (manuscrit du 23 novembre 2026, *VP and VNP are different*) distingue deux cas. Dans le cas où existe un « raccourcissement strict » (définition 2.1), le **théorème d'étirement** (§3, démontré aux §§ 3 à 9) conclut que tout circuit qui calcule f_n, ou sa composante de degré n, a plus de 2^(n^σ) portes. L'argument suppose un petit circuit, le place dans une famille paramétrée, le rejoue à l'intérieur d'un réseau, réduit modulo un premier, et aboutit à une identité de comptage contradictoire.

Ce cycle demande, **pour chaque étape de cette branche où le circuit supposé intervient** :

1. quelle information sur ce circuit l'étape utilise, classée en trois sortes :
   - **(V)** des valeurs du circuit en des points de {0,1}^N, sur le corps de base ou modulo p ;
   - **(E)** des valeurs du circuit en des points qui ne sont pas booléens ;
   - **(S)** des données formelles ou de structure : portes, câblage, constantes, coefficients, composantes homogènes, degré ;
2. si l'étape reste vraie quand on remplace l'hypothèse « C calcule f_n comme polynôme » par l'hypothèse **fonctionnelle** « C coïncide avec f_n sur {0,1}^(2n) », et sinon, où elle casse.

La réponse attendue est une table complète, avec un verdict par étape. Elle doit aussi désigner **la première étape qui casse**, avec un témoin, ou établir que toute la branche survit.

## Modèle et conventions

- **Source fixée.** Le texte TeX du 23 novembre, copie locale `laboratoire/02_LITERATURE/veille-vp-vnp/sources-openai/Paper.tex` (dépôt public openai/math, révision 3344da59). Les renvois (section, lemme, équation, ligne de la copie locale) portent sur ce texte. La formalisation Lean suit une autre rédaction : ne pas mélanger les numérotations. Le Lean ne se compile pas ; on peut en lire les énoncés.
- **Famille.** f_n(Z) = Σ_x c_x Z_(1,x₁) ⋯ Z_(n,xₙ), à 2n variables et de degré n, comme au §1 du texte.
- **Circuit.** Circuit arithmétique non uniforme, portes +, −, ×, constantes libres dans un corps F. Son polynôme formel est noté [C].
- **Calcul syntaxique.** [C] = f_n, ou bien la composante homogène de degré n de [C] vaut f_n (forme du théorème 1.1).
- **Calcul fonctionnel.** C(a) = f_n(a) pour tout a ∈ {0,1}^(2n), c'est-à-dire [C] ≡ f_n modulo l'idéal I = (Z² − Z, pour chaque variable Z). Aucune hypothèse sur le degré de [C].
- **Corps.** Le texte travaille sur tout corps et réduit modulo un premier. Pour chaque étape, préciser si le verdict dépend de la caractéristique, et traiter au moins un corps de caractéristique nulle et F₂.
- **Ce qui est acquis par le carnet.** Le degré de [C] ne compte pas : un circuit de taille s, de degré quelconque, donne ses composantes homogènes de degré au plus n en taille O(s·n²) (homogénéisation de Strassen). Pour un circuit fonctionnel, la composante de degré n de [C] est en revanche **arbitraire** : tout polynôme homogène de degré n est la composante de degré n d'un élément de I (fiche du 6 décembre 2026, constat 1).

## Résultats attendus

- **R1 · Antériorité et carnet.** Ce que le carnet savait déjà (section obligatoire). Puis le résultat publié le plus général qui donne tout ou partie de la réponse. Par exemple : une analyse d'un argument de diagonalisation ou de rejeu face à des circuits fonctionnels, ou un énoncé qui transfère une borne syntaxique à une borne fonctionnelle sous une hypothèse précise. Donner sa source exacte, ses hypothèses et leur traduction ici.
- **R2 · Table des usages.** Chaque étape des §§ 3 à 9 où le circuit supposé intervient, avec son renvoi au texte, sa sorte (V, E ou S, éventuellement plusieurs) et une phrase qui dit ce qu'elle en tire.
- **R3 · Verdicts.** Pour chaque ligne de R2 : « tient » (avec l'argument), « casse » (avec un témoin : un circuit fonctionnel explicite, de petite taille, pour lequel la conclusion de l'étape est fausse), ou « tient après modification » (laquelle, avec son coût en taille). Désigner la première étape qui casse dans l'ordre logique de la preuve.
- **R4 · Conséquence.** Si une partie de la branche survit, l'énoncé exact qu'elle donne pour les circuits fonctionnels. Sur F₂, un circuit fonctionnel équivaut à un circuit booléen à un facteur polynomial près ; dire ce que l'énoncé devient alors. Si elle casse, dire ce qu'il faudrait à la place de l'étape cassée, et si ce manque a déjà un nom dans la littérature.
- **R5 · Expérience.** Un programme exécutable (bibliothèque standard) qui illustre la première étape qui casse sur de petits n. Par exemple, il construit deux circuits fonctionnels de f_n et calcule la quantité que lit l'étape pour chacun, pour montrer qu'elle diffère ; ou il vérifie numériquement qu'elle coïncide. Le programme recalcule tout depuis les définitions, et les constantes non explicites du texte sont des paramètres.

## Exemples limites à traiter

- Le circuit syntaxique lui-même : toutes les étapes tiennent, puisque la preuve est annoncée correcte.
- Un circuit fonctionnel de la forme C′ = C + (Z₁² − Z₁)·Q, avec C syntaxique et Q un petit circuit choisi pour perturber l'étape examinée.
- Le cas n petit (n = 2 ou 3) pour R5, où f_n se calcule explicitement à partir de sa définition, même si les constantes du texte n'y ont pas de sens asymptotique.

## Hors périmètre

- La validité de la preuve d'OpenAI : on la prend comme annoncée, et l'on signale toute étape qui paraît fausse dès le cas syntaxique.
- La branche sans raccourcissement (§2.1) : on peut la mentionner, mais elle n'est pas à traiter.
- Toute conclusion sur P contre NP au-delà de R4.

## Réussite

Niveau 3 visé : une table complète, des verdicts démontrés ou réfutés par témoin, critiqués et audités, et l'expérience exécutable. Si le texte ne permet pas d'isoler l'usage du circuit à une étape, le cycle le dit et donne la première étape où il devient illisible.
