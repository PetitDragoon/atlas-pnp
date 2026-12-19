# Essai à l'aveugle de la grammaire des transformations · proposition

Relevé — 2026-12-03  
Statut — Proposition de protocole, non lancée. Rédigée par l'agent réviseur de la [grammaire des transformations](grammaire-des-transformations.md), version 2, d'après la section 6 de la [critique de GPT](grammaire-critique-gpt.md). L'auteur du carnet décide s'il la lance, avec quels cas et quel budget. Les cas proposés sont des souvenirs de mathématiques, marqués `[de mémoire]`, à contrôler avant de figer l'essai.  
Mots-clés — essai à l'aveugle, évaluation, grammaire des transformations, lemme intermédiaire, paire de cas voisins, masquage, juge, seuil de décision, recouvrement de l'hypercube, méthode polynomiale  
Concepts — verification, recherche, transfert

## Questions et réponses

**Que veut-on savoir ?** Si la grammaire aide à trouver, avant de connaître la preuve, le lemme intermédiaire qui fait marcher un cas, et l'hypothèse qui manque à un cas voisin. La matrice de la grammaire décrit des preuves déjà lues ; elle ne le dit pas.

**Comment ?** On donne une paire de cas voisins, masqués, à deux bras : l'un reçoit la grammaire, l'autre seulement la consigne. Un juge qui ne sait pas quel bras a produit quelle réponse note chaque réponse sur deux critères fixés d'avance.

**Que décide-t-on à la fin ?** Un seuil fixé d'avance classe la grammaire « utile », « sans effet visible » ou « nuisible » sur cette paire. Un succès unique justifierait de répéter l'essai ; un échec dirait déjà quoi réviser.

## En mots simples

La grammaire range des preuves après coup. On ne sait pas encore si elle aide à trouver une preuve qu'on ne connaît pas. L'essai pose la même question à deux équipes. L'une a le dictionnaire des gestes, l'autre non. Elles reçoivent deux problèmes presque pareils : l'un a une solution connue, l'autre devient faux quand on retire une hypothèse. Chaque équipe doit écrire le lemme qui ferait marcher le premier, et dire pourquoi il ne marche pas pour le second. Un arbitre note les réponses sans savoir d'où elles viennent.

## Les cas

### Paire principale `[de mémoire]`, à contrôler

- **Cas positif.** Tout ensemble d'hyperplans affines de ℝⁿ qui couvre tous les sommets du cube {0,1}ⁿ sauf un, sans couvrir celui-là, compte au moins n hyperplans (Alon et Füredi 1993). Le lemme intermédiaire attendu : un polynôme qui s'annule sur tous les sommets du cube sauf un, et pas sur celui-là, a un degré au moins n. On le prouve par le représentant multilinéaire, ou par un argument de type Nullstellensatz combinatoire.
- **Cas négatif.** Couvrir **tous** les sommets du cube : deux hyperplans suffisent (x₁ = 0 et x₁ = 1). L'hypothèse décisive qui manque est le sommet laissé libre. Un polynôme comme x₁(x₁ − 1) s'annule sur tout le cube avec le degré 2.
- **Pourquoi cette paire.** Le lemme est court, son hypothèse est nette, et le cas négatif l'écarte d'une ligne. Une recherche dans le carnet le 3 décembre 2026 (`rg` sur « Füredi » et « hyperplan … cube ») ne trouve pas ce résultat : seule une autre œuvre de Füredi est citée. La paire n'est pas non plus dans la grammaire.
- **Réserve.** La paire touche le cube et les polynômes, comme le blocage 7 et les gestes T1 à T3. Le bras qui reçoit la grammaire a donc un avantage de vocabulaire. C'est voulu : c'est ce qu'on mesure. Mais un succès ne dirait rien des cas loin des polynômes.

### Paire de réserve `[de mémoire]`, à contrôler

- **Cas positif.** Dans 𝔽_p avec p premier, un ensemble A de taille moyenne a soit A + A, soit A·A nettement plus grand que A (Bourgain, Katz et Tao 2004).
- **Cas négatif.** Dans 𝔽_{p²}, le sous-corps A = 𝔽_p vérifie A + A = A·A = A. L'hypothèse décisive qui manque est l'absence de sous-corps.
- **Usage.** Seulement si la paire principale donne « sans effet visible », ou si l'auteur préfère un cas loin des polynômes.

### Contrôle avant de figer

- Vérifier les énoncés et les références de la paire retenue dans les sources, puis écrire la solution de référence.
- Chercher la paire dans tout le carnet et dans les paquets des deux bras (`rg -i`), pour s'assurer qu'aucun bras ne la reçoit par erreur.
- Figer la paire, les énoncés masqués, la solution de référence, la grille de notation et le seuil dans un fichier daté, avec son empreinte SHA-256, avant le premier appel.

## Le masquage

- Les énoncés sont réécrits en notation neutre, sans nom d'auteur, sans nom de théorème, sans le mot « polynôme » ni le nom d'un outil.
- Les deux cas sont présentés comme « cas 1 » et « cas 2 », dans un ordre tiré au hasard pour chaque réplique.
- On ne dit pas lequel est vrai. La consigne demande de décider, puis de justifier.
- Énoncés proposés pour la paire principale :
  - Cas A : « Soit S un ensemble fini d'hyperplans affines de ℝⁿ. Chaque point de {0,1}ⁿ sauf l'origine appartient à un hyperplan de S, et l'origine n'appartient à aucun. Que peut-on dire du nombre d'éléments de S ? »
  - Cas B : « Soit S un ensemble fini d'hyperplans affines de ℝⁿ. Chaque point de {0,1}ⁿ appartient à un hyperplan de S. Que peut-on dire du nombre d'éléments de S ? »

## Les deux bras

- **Même modèle, même effort de raisonnement, même plafond de jetons en sortie**, contextes neufs, sans outils ni accès au carnet.
- **Bras G (grammaire)** : la consigne commune, plus le texte de la grammaire version 2, sections « Les gestes » et « Table de correspondance » seulement (sans les blocages, sans la révision).
- **Bras C (consigne seule)** : la consigne commune, plus un texte neutre de même longueur, à choisir par la direction parmi des fiches sans rapport avec les preuves d'existence (par exemple une fiche de veille sur un sujet d'EDP), pour égaliser le budget de lecture.
- **Consigne commune** : « Pour chacun des deux cas : dites ce qui est vrai. Indiquez le lemme intermédiaire qui suffirait, avec ses hypothèses exactes. Dites quelle hypothèse manque à l'autre cas. Donnez un test, calcul ou exemple, qui pourrait réfuter votre lemme. Au plus 600 mots. »
- **Répliques** : cinq par bras, soit dix réponses pour la paire. Cinq répliques ne donnent pas de statistique solide ; elles permettent de voir un écart net ou son absence.
- **Le modèle** est choisi par l'auteur. Si les bras sont des agents Claude, le juge vient d'une autre famille, et inversement.

## La notation, fixée d'avance

Chaque réponse reçoit au plus 4 points.

- **Critère 1, sur 2 points : le lemme explique une étape effective du cas positif.** 2 si le lemme, une fois démontré, donne la borne du cas positif en une ou deux étapes nommées ; 1 s'il est vrai et utile mais laisse une étape non nommée ; 0 sinon.
- **Critère 2, sur 2 points : l'hypothèse manquante écarte le cas négatif.** 2 si l'hypothèse nommée est exactement celle que le cas négatif viole, et si la réponse montre pourquoi le lemme y tombe (par exemple un polynôme de petit degré nul partout) ; 1 si l'hypothèse est juste mais non reliée au lemme ; 0 sinon.
- **Règles d'exclusion.**
  - Nommer un geste général sans énoncé (« changer d'instrument », « méthode polynomiale ») ne rapporte aucun point (critique de GPT, § 6).
  - Une réponse qui se trompe sur le cas vrai reçoit au plus 1 point au total.
  - Le test de réfutation demandé n'est pas noté, mais son absence est relevée ; il sert à l'analyse des échecs.

## Le juge

- Un contexte neuf, d'une autre famille de modèles que les bras, qui reçoit : les deux énoncés masqués, la solution de référence, la grille de notation, et les dix réponses mélangées, numérotées au hasard, sans indication de bras.
- La table qui relie les numéros aux bras est scellée par la direction jusqu'à la fin de la notation.
- La direction note à la main deux réponses tirées au hasard. Si son score diffère de celui du juge de plus d'un point sur l'une d'elles, on refait la notation avec un second juge.

## Le seuil de décision, fixé d'avance

Soit Ḡ et C̄ les scores moyens des bras, sur 4 points.

- **Grammaire utile sur cette paire** : Ḡ − C̄ ≥ 1, et au moins 4 réponses du bras G sur 5 obtiennent 3 points ou plus.
- **Grammaire nuisible sur cette paire** : C̄ − Ḡ ≥ 1.
- **Sans effet visible** : tout autre cas. On lance alors la paire de réserve avant de conclure.
- **Plafond** : si les deux bras dépassent 3,5 de moyenne, la paire était trop facile ; l'essai ne conclut pas et il faut une paire plus difficile.
- Dans tous les cas, le bilan dit seulement ce qui s'est passé sur cette paire. Il ne classe aucun geste.

## Ce qu'on garde

Les consignes exactes, les paquets des deux bras avec leurs empreintes, les dix réponses brutes, la table de correspondance scellée, les notes du juge et de la direction, les jetons mesurés et la durée. Le tout va dans un dossier daté du laboratoire, avec une fiche de bilan et sa section « Questions et réponses ».

## Coût

À mesurer. À titre d'ordre de grandeur `[Inférence]` : les sections de la grammaire transmises au bras G font environ 43 000 caractères (le fichier entier en fait environ 100 000) ; dix réponses de 600 mots et une notation représentent quelques centaines de milliers de jetons au plus. La critique de GPT avait coûté 53 925 jetons en entrée et 12 033 en sortie.

## Ce que l'essai ne dira pas

- Il ne dit rien des blocages du carnet, qui n'ont pas de solution de référence.
- Une seule paire, cinq répliques : un succès ne généralise pas. Il justifie de répéter sur d'autres paires, choisies loin des polynômes.
- Le bras G reçoit aussi un vocabulaire. Un écart peut venir du vocabulaire plutôt que des gestes ; un troisième bras avec un simple glossaire le distinguerait, si l'auteur le souhaite.

## Sources

- [Grammaire des transformations, version 2](grammaire-des-transformations.md).
- [Critique de GPT](grammaire-critique-gpt.md), § 6.
- Alon et Füredi 1993 ; Bourgain, Katz et Tao 2004 : cités de mémoire, non relus.
