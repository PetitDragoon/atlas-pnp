# Grammaire des transformations · les gestes qui reviennent dans les résolutions du carnet (version 2)

Relevé — 2026-12-03  
Statut — Version 2, révisée le 3 décembre 2026 par un agent Claude dans le rôle de réviseur, distinct du rédacteur de la version 1 et du critique. Elle répond à la [critique de GPT](grammaire-critique-gpt.md), objection par objection (section « Révision du 3 décembre 2026 »). Synthèse de lecture faite à partir des fiches du carnet ; aucune source externe n'a été rouverte. Les rappels de mathématiques qui ne sont pas dans une fiche portent `[de mémoire]`. Toute mise en relation qui n'est écrite ni dans une fiche ni dans une source porte `[Inférence]`. La version 1 (19 gestes) est conservée dans `.sauvegardes/2026-12-03-grammaire-avant-critique.md`. Cette version 2 n'a pas encore été relue par un contexte distinct.  
Mots-clés — grammaire des transformations, geste de transformation, hypothèse d'entrée, conclusion intermédiaire, lemme intermédiaire, transport de preuve, comptage de dimensions, encadrement d'un rang, multiplicité, idéal idempotent, épaississement, puissance tensorielle, involution, certificat dual, isolation, comptage inductif, variables auxiliaires, filtre des barrières, corpus établi, annonces non vérifiées, blocages  
Concepts — transfert, barriere, recherche, borne, verification

## Questions et réponses

**Qu'est-ce qu'un « geste de transformation » dans cette version ?** Une étape de preuve qui part d'une hypothèse nommée et rend une conclusion intermédiaire nommée. On ne garde un geste que si l'on connaît aussi un exemple où l'hypothèse ou la conclusion manque. Avec ce critère, les 19 gestes de la version 1 deviennent 34.

**Que reste-t-il de la piste « multiplicité sans dérivée » pour la partie multilinéaire ?** Un programme, pas une correspondance. Dans l'algèbre des fonctions sur le cube, tout idéal est égal à son carré : une chaîne d'ordres d'annulation n'y dit rien. Il faudrait relever les circuits sans dépendre du représentant, ou borner tous les petits circuits d'une même fonction. Aucun de ces lemmes n'existe.

**Les gestes passent-ils les barrières ?** La grammaire ne le dit plus geste par geste. Un verdict demande un emploi précis : l'énoncé relativisé, l'oracle et son prolongement, la propriété des tables de vérité, ou les portes locales ajoutées. Hors des cas déjà analysés dans les fiches, la réponse est « à instruire ».

## En mots simples

Quand un problème célèbre a été résolu, on l'a souvent fait passer dans un cadre où un outil existait déjà. Ces passages se ressemblent d'un domaine à l'autre. Cette fiche en fait la liste : ce sont les « gestes ».

La première version rangeait sous un même nom des manœuvres trop différentes. Elle prêtait aussi à un geste la force de toute une preuve. Cette version découpe plus finement. Chaque geste dit ce qu'il demande en entrée, ce qu'il rend, et un cas où il ne marche pas. Elle sépare aussi les résultats acceptés des annonces qu'aucun mathématicien n'a encore vérifiées.

Ce n'est pas un pronostic. C'est un dictionnaire, pour reconnaître un geste quand un cas nouveau en offre l'occasion, et pour écrire tout de suite le lemme qu'il faudrait démontrer.

## Ce qui change dans la version 2

- **Critère d'entrée.** Un geste a une hypothèse d'entrée, une conclusion intermédiaire et un exemple où l'une manque (critère de la critique de GPT, § 2, appliqué partout).
- **Découpage.** 19 gestes deviennent 34. Huit gestes sont découpés (G2, G3, G4, G9, G13, G16, G17, G19), les autres sont restreints ou corrigés, et trois gestes entièrement nouveaux viennent de GPT (T5, T14, T16) ; le quatrième qu'il proposait, l'isolation (T31), reprend aussi une partie de G19. La table de correspondance est plus bas.
- **Corpus.** 22 sources établies, 4 annonces, et des lectures dérivées qui ne comptent plus. La fiche de Riemann et la lecture de son code ne font qu'une source.
- **Blocages.** Pour chacun : un geste candidat, le lemme intermédiaire qu'il faudrait, et un test qui pourrait le réfuter. Le blocage 7 perd sa « correspondance exacte ».
- **Barrières.** Les verdicts F1 à F4 ne sont plus attribués à des gestes. Ils sont donnés emploi par emploi, quand une fiche les documente.

## Comment lire une entrée

- **Hypothèse d'entrée** : ce qui doit être vrai pour que le geste s'applique.
- **Conclusion intermédiaire** : ce que le geste rend, avant la fin de la preuve.
- **Où cela manque** : un exemple où l'hypothèse ou la conclusion fait défaut, avec sa source.
- **Cas établis** : ● si le geste est central dans la fiche, ○ s'il y est présent en second plan. Seules les 22 sources établies comptent ici.
- **Cas annoncés** : les quatre annonces non vérifiées, marquées à part.
- **Hors corpus** : des exemples connus ailleurs, `[de mémoire]`, ou des fiches du carnet qui ne sont pas des fiches de résolution.
- **Ancien numéro** : le geste de la version 1 dont l'entrée vient.

Les gestes de la version 2 sont notés T1 à T34, pour ne pas les confondre avec G1 à G19 de la version 1 et de la critique.

## Le corpus

**Sources établies (22)** : résultats publiés et acceptés, chacun lu dans sa fiche de résolution.

- Combinatoire : *cap set* (Ellenberg et Gijswijt 2017), Kakeya sur les corps finis (Dvir 2009), Szemérédi par Furstenberg (Furstenberg 1977), Szemerédi par Gowers (Gowers 2001), Kneser (Lovász 1978).
- Arithmétique : Stepanov–Bombieri (Stepanov 1969, Bombieri 1974), Weil I (Deligne 1974), Weil II par Fourier (Laumon 1987, Kedlaya 2006), thèse de Tate (Tate 1950), nombres premiers sans zéros (Selberg 1949, Erdős 1949).
- Topologie : Poincaré (Perelman 2003, rédigé par Morgan et Tian 2007).
- Complexité et logique : sensibilité (Huang 2019), IP = PSPACE (Shamir 1992), MA_EXP ⊄ P/poly (Buhrman, Fortnow et Thierauf 1998), Williams (Williams 2014), dichotomie des CSP (Bulatov 2017, Zhuk 2020), arbres algébriques (Ben-Or 1983), clique monotone (Razborov 1985), lemme de commutation (Håstad 1986), parité hors de AC⁰[p] (Razborov 1987, Smolensky 1987), PCP de Dinur (Dinur 2007), taille par la largeur (Ben-Sasson et Wigderson 2001).

Les deux preuves de Szemerédi, et les deux preuves de Weil (I et II), sont des mécanismes distincts : elles comptent chacune.

**Annonces non vérifiées (4)** : statut « annoncé » dans leur fiche, aucune relecture humaine.

- Riemann (diffusion du 20 novembre 2026, preuve Lean certifiée). La fiche et la lecture du code (plan du navire, § 6) sont deux lectures d'une même preuve : **une seule source**. Selon la fiche, la chaîne de relèvements seule s'arrêterait à 2/3 et demande un moyennage.
- Navier–Stokes avec force lisse (OpenAI).
- ETH par déformation et interpolation (OpenAI).
- VP ≠ VNP (deux manuscrits, Anthropic et OpenAI, lus dans une même fiche) : une source dans la matrice.

**Lectures dérivées, non comptées** : la méthode polynomiale, la vérification locale, la magnification et la géométrie de la complexité. Ce sont des fiches de méthode qui relisent des preuves déjà comptées, ou des programmes sans preuve achevée. La version 1 les comptait comme lignes de la matrice.

**Une réserve sur l'indépendance.** La grille des blocages a été construite autour du schéma attribué à la preuve de Riemann. Retrouver son vocabulaire dans un blocage n'est donc pas une validation indépendante (critique de GPT, § 6).

## Les gestes

### A. Polynômes, dimensions et rangs

#### T1 · Trouver un objet non nul dans un noyau, en comptant les dimensions

- **Familles** : algébrisation, construction.
- **Hypothèse d'entrée** : un espace d'objets (polynômes de degré borné, fonctions auxiliaires) de dimension D connue, et un ensemble supposé **petit**, qui n'impose que N < D conditions linéaires.
- **Conclusion intermédiaire** : un objet non nul s'annule sur l'ensemble.
- **Où cela manque** : Kakeya dans ℝⁿ. Un ensemble de mesure nulle peut être infini et même dense au sens de Zariski. Rien ne donne alors un polynôme non nul de degré contrôlé qui s'annule sur lui (critique de GPT). La fiche Kakeya dit seulement que le cas réel n'est pas atteint.
- **Cas établis** :
  - ● Kakeya sur les corps finis : « Si |K| est inférieur au nombre de monômes de degré au plus q − 1 », un polynôme non nul s'annule sur K ([fiche](../../fiches/2026-11-29-resolution-kakeya-sur-les-corps-finis.md)).
  - ● Stepanov–Bombieri : une fonction auxiliaire par algèbre linéaire, avec plus d'inconnues que de conditions (lemme clé, p. 237–238, [fiche](../../fiches/2026-12-03-resolution-stepanov-bombieri.md)).
  - ○ *Cap set* : le polynôme de degré au plus d nul hors de −γA, avant l'encadrement du rang ([fiche](../../fiches/2026-11-29-resolution-cap-set-par-le-rang.md)).
- **Cas annoncés** : code de Riemann, geste 3 du [plan du navire](riemann-lean-plan-du-navire.md) (un objet auxiliaire beaucoup plus gros que le problème).
- **Ancien numéro** : G3, première moitié. Correction : la version 1 parlait d'un ensemble « trop grand » ; dans Kakeya, c'est l'ensemble supposé trop petit qui laisse un polynôme exister.

#### T2 · Propager les zéros jusqu'à forcer la nullité

- **Familles** : algébrisation, contradiction.
- **Hypothèse d'entrée** : un objet non nul de degré ou de hauteur bornés, et des sous-objets où trop de zéros forcent la nullité. Exemples : une droite de q points, une annulation d'ordre p^μ aux points fixes du Frobenius, un nombre algébrique trop divisible.
- **Conclusion intermédiaire** : l'objet est nul sur chaque sous-objet, d'où une contradiction ou une borne sur le nombre de zéros.
- **Où cela manque** :
  - Spec ℤ, où aucune puissance de la caractéristique ne donne d'annulation d'ordre élevé (fiche Stepanov, « Ce qui se transporte »).
  - L'algèbre des fonctions sur le cube, où tout idéal est égal à son carré (critique de GPT, § 4).
- **Cas établis** :
  - ● Kakeya : le coefficient dominant s'annule sur chaque droite.
  - ● Stepanov–Bombieri : zéros d'ordre p^μ, bilan zéros contre pôles, inégalité (7).
  - ○ IP = PSPACE : un polynôme non nul de degré d d'une variable a au plus d racines, ce qui rend le tirage sûr ([fiche](../../fiches/2026-12-01-resolution-ip-pspace-par-l-arithmetisation.md)).
- **Cas annoncés** : code de Riemann, geste 4 (la formule du produit contre la divisibilité).
- **Ancien numéro** : G3, seconde moitié.
- **Pourquoi deux entrées** : T1 et T2 forment ensemble la [méthode polynomiale](../../fiches/2026-11-29-methode-polynomiale.md). T2 sert pourtant sans T1 (IP = PSPACE), et T1 sans T2 (*cap set*, qui encadre un rang au lieu de propager des zéros).

#### T3 · Encadrer un même rang ou une même dimension

- **Familles** : algébrisation, combinatoire.
- **Hypothèse d'entrée** : une quantité linéaire (rang d'une matrice, dimension d'un espace de fonctions) que la structure de l'objet minore et qu'une décomposition majore.
- **Conclusion intermédiaire** : une inégalité entre la taille de l'objet et un nombre de monômes.
- **Où cela manque** : dans les entiers, la construction de Behrend 1946 donne de grands ensembles sans progression. La majoration par découpage des monômes demande des exposants bornés, donc un corps fini de taille bornée (fiche *cap set*).
- **Cas établis** :
  - ● *Cap set* : la matrice B_ab = P(αa + βb) est diagonale. Le nombre de ses entrées diagonales non nulles minore son rang. Le découpage de chaque monôme en deux moitiés de degré au plus d/2 le majore par 2·m_{d/2} (proposition 2 ; Ellenberg et Gijswijt 2017, après Croot, Lev et Pach 2016).
  - ● Parité hors de AC⁰[p], p premier impair : sur l'ensemble G où le circuit coïncide avec un polynôme de petit degré, toute fonction s'écrit avec des monômes de degré au plus n/2 + √n. Le compte 3^|G| est donc majoré par le nombre de tels polynômes ([fiche](../../fiches/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md)).
- **Hors corpus** `[de mémoire]` : la reformulation symétrique par le rang de tranche (Tao 2016) est une autre notion de rang pour le même geste.
- **Ancien numéro** : G3 et G6 pour le *cap set*. Correction : la version 1 attribuait au *cap set* le rang de tranche ; la fiche décrit le rang d'une matrice.

### B. Mesures et descriptions

#### T4 · Remplacer une mesure par une mesure intermédiaire, reliée par une inégalité universelle

- **Familles** : réduction, invariants.
- **Hypothèse d'entrée** : une inégalité « mesure visée ≥ f(mesure intermédiaire) » valable pour tout objet de la classe, avec son sens et ses paramètres, et une borne sur la mesure intermédiaire pour l'objet visé.
- **Conclusion intermédiaire** : une borne sur la mesure visée.
- **Où cela manque** :
  - L'inégalité perd trop. Le compromis entre taille et largeur ne peut pas être amélioré au-delà d'un facteur racine carrée (Bonet et Galesi 1999, cités par la fiche largeur). Une largeur en O(√n) ne dit donc rien de la taille.
  - La mesure intermédiaire plafonne. Sur {0,1}ⁿ, il y a au plus 2ⁿ composantes, et la borne de Milnor–Thom ne donne que O(n) (fiche arbres algébriques).
- **Cas établis** :
  - ● Taille d'une réfutation par sa largeur : w ≤ 4√(n log S) + k (Ben-Sasson et Wigderson 2001 ; [fiche](../../fiches/2026-12-03-resolution-taille-par-la-largeur-en-resolution.md), lemmes 18.12 et 18.13).
  - ● Profondeur d'un arbre algébrique par le nombre de composantes connexes (Ben-Or 1983 ; [fiche](../../fiches/2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes.md)).
  - ● Nombre de progressions contrôlé par la norme U^{k−1}, par le théorème de von Neumann généralisé (Gowers 2001 ; [fiche](../../fiches/2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers.md)).
  - ○ Sensibilité : la réduction de Gotsman et Linial 1992 aux sous-graphes induits du cube ([fiche](../../fiches/2026-11-29-resolution-sensibilite-par-le-spectre.md)).
- **Cas annoncés** : VP ≠ VNP, où le rang sur des coupures équilibrées devient une longueur métrique.
- **Ancien numéro** : G6, sans le *cap set*. La critique demandait d'en faire une simple annotation ; on garde l'entrée parce qu'elle a son hypothèse propre (une inégalité universelle) et son échec propre (Bonet et Galesi). Mais l'entrée exige désormais le sens de l'inégalité et ses paramètres.

#### T5 · Ajouter des variables pour rendre les contraintes locales, puis projeter

- **Familles** : géométrisation, réduction.
- **Hypothèse d'entrée** : des contraintes de grand degré qu'on réécrit, avec de nouvelles variables, en contraintes de petit degré ; une projection qui conserve ce qu'on mesure (satisfaisabilité, nombre de composantes) ; un coût en variables plus petit que le gain.
- **Conclusion intermédiaire** : une description locale, de taille contrôlée, de l'objet de départ.
- **Où cela manque** : quand le coût en variables dépasse le gain. Avec 2^d nouvelles variables pour ramener le degré à 2, la borne d(2d − 1)^{n+h−1} de la fiche devient sans intérêt `[Inférence]` (calcul sur la formule de la fiche).
- **Cas établis** : ● arbres algébriques. Une nouvelle inconnue par nœud ; l'astuce de Rabinowitsch écrit p ≠ 0 comme 1 − z·p = 0 ; une projection ne crée pas de composante (fiche, « Hypothèse qui rend l'outil applicable »).
- **Hors corpus** `[de mémoire]` : Tseitin 1968 nomme chaque sous-formule par une variable et obtient un codage en clauses de taille linéaire, qui garde la satisfaisabilité.
- **Ancien numéro** : aucun. Geste proposé par GPT, retenu. La version 1 n'avait gardé de Ben-Or que les composantes.

### C. Amplifier, accumuler, transporter

#### T6 · Amplifier un écart en réparant le coût à chaque tour

- **Familles** : construction, variations.
- **Hypothèse d'entrée** : une opération qui multiplie l'écart par un facteur plus grand que 1 mais fait croître un coût (l'alphabet), et une seconde opération qui ramène ce coût à sa valeur de départ en ne perdant qu'une constante.
- **Conclusion intermédiaire** : après O(log m) tours, un écart constant pour une taille linéaire.
- **Où cela manque** : sans expansion, le lemme de puissance ne vaut pas (propriétés 1 à 3, fiche Dinur). Sans réparation, la répétition fait exploser l'alphabet (fiche Dinur, « Forme d'obstacle levé »).
- **Cas établis** : ● PCP de Dinur : puissance de graphe, gain √t (lemme 18.31), puis réduction d'alphabet (Dinur 2007 ; [fiche](../../fiches/2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md)).
- **Ancien numéro** : G4, partie Dinur.

#### T7 · Accumuler un gain par composition, puis équilibrer gain et coût

- **Familles** : construction, variations.
- **Hypothèse d'entrée** : une opération composable ; chaque application ajoute une copie du gain (un ordre de divisibilité, un facteur de solidité) ; le coût croît sans être réparé.
- **Conclusion intermédiaire** : un gain d'ordre m, avec m choisi pour équilibrer le gain et le coût.
- **Où cela manque** : dans l'algèbre des fonctions sur le cube, I^m = I. Composer n'y crée aucun ordre (critique de GPT, § 4).
- **Cas établis** : aucun dans le corpus.
- **Hors corpus** `[de mémoire]` : la répétition parallèle (Raz 1998) multiplie la solidité, au prix d'un alphabet qui croît.
- **Cas annoncés** :
  - ● Riemann : m relèvements thêta donnent m copies de la divisibilité, avec m ≈ √X (plan, geste 2). Seule, la chaîne s'arrêterait à 2/3 ([fiche](../../fiches/2026-12-01-resolution-riemann-par-releves-theta-iteres.md)).
  - ○ VP ≠ VNP chez OpenAI : compression itérée par époques (lemme 7.1).
- **Ancien numéro** : G4, partie Riemann.

#### T8 · Rembourrer l'entrée pour transporter une inclusion

- **Familles** : réduction.
- **Hypothèse d'entrée** : une inclusion entre classes à une échelle donnée, et un rembourrage qui allonge l'entrée en traduisant les bornes de temps.
- **Conclusion intermédiaire** : la même inclusion à une échelle plus grande. Exemple : Σ₂^P ⊆ MA donne Σ₂^EXP ⊆ MA_EXP.
- **Où cela manque** : le rembourrage transporte des inclusions vers le haut. Il ne transporte pas une difficulté à toutes les longueurs. Une difficulté à une infinité de longueurs laisse des intervalles faciles aussi longs qu'on veut (critique de GPT, blocage 4).
- **Cas établis** : ○ MA_EXP ⊄ P/poly ([fiche](../../fiches/2026-12-01-resolution-maexp-hors-de-ppoly.md)).
- **Ancien numéro** : aucun ; la version 1 le mettait dans G4. Distingué sur la remarque de GPT (§ 2).

#### T9 · Effacer une perte sous-exponentielle par les puissances tensorielles

- **Familles** : compacité et limite, spectral.
- **Hypothèse d'entrée** : une inégalité a^k ≤ C_k·b^k pour toutes les puissances k, avec log C_k = o(k).
- **Conclusion intermédiaire** : a ≤ b, par racine k-ième quand k tend vers l'infini.
- **Où cela manque** : si C_k croît comme c^k, la racine k-ième garde le facteur c `[Inférence]` (calcul).
- **Cas établis** : ● Deligne, Weil I : puissances tensorielles ⊗^{2k}F, lemmes 3.3 à 3.7, puis k → ∞ (Deligne 1974 ; [fiche](../../fiches/2026-12-03-resolution-deligne-weil-i.md)). Chez Deligne, deux autres ingrédients préparent l'inégalité à tensoriser. La positivité (T12) l'obtient. La grande monodromie, par Kazhdan et Margulis (5.4, 5.10), calcule les invariants des puissances. Ni l'une ni l'autre n'est une condition du geste lui-même.
- **Hors corpus** : la fiche Deligne rapproche ce ressort de la capacité de Shannon (rapprochement écrit dans la fiche).
- **Ancien numéro** : G5. Corrections : la positivité terme à terme n'est pas nécessaire ; la multiplicativité doit être démontrée pour la notion précise employée (critique de GPT).

#### T10 · Terminer par un progrès quantifié

- **Familles** : flot et potentiel, variations.
- **Hypothèse d'entrée** : une quantité bornée par un budget B, et un pas garanti δ > 0 à chaque étape.
- **Conclusion intermédiaire** : au plus B/δ étapes.
- **Où cela manque** : une suite strictement croissante et bornée peut avoir une infinité d'étapes, comme 1 − 1/k. Il faut la dépense garantie (critique de GPT). Pour le flot de Ricci, le nombre total de chirurgies sur [0, ∞[ pourrait être infini (fiche Poincaré, p. xxxvii) : l'extinction demande un argument à part.
- **Cas établis** :
  - ○ Gowers : la densité ne dépasse pas 1 et chaque incrément ajoute une quantité minorée `[Inférence]` (la fiche ne chiffre pas le pas).
  - ○ Poincaré : l'aire minimale de sphères et de disques force l'extinction en temps fini ([fiche](../../fiches/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie.md)).
- **Ancien numéro** : G16, partie incrément.

#### T11 · Une quantité monotone le long d'un flot donne un contrôle a priori

- **Familles** : flot et potentiel.
- **Hypothèse d'entrée** : une équation d'évolution et une fonctionnelle monotone le long d'elle.
- **Conclusion intermédiaire** : un contrôle uniforme, ici le non-effondrement, qui survit aux passages à la limite.
- **Où cela manque** : l'équation moyennée de Tao a une énergie monotone et explose pourtant (Tao 2016, `[résumé seulement]`, fiche Navier–Stokes). La monotonie d'une énergie ne suffit pas à exclure l'explosion.
- **Cas établis** : ● Poincaré. Le volume réduit décroît le long des L-géodésiques, d'où un non-effondrement κ à toutes les échelles (Perelman 2002 ; fiche, étape 3).
- **Ancien numéro** : G16, partie flot. Corrections :
  - La condition « un flot dont les points fixes sont les objets cibles » vient du programme de Hamilton 1982 (fiche, étape 1). La preuve par extinction ne l'utilise pas : la sphère ronde rétrécit et s'éteint (critique de GPT).
  - La quantité monotone citée par la fiche à l'étape 3 est le volume réduit. La longueur réduite sert à le définir ; la fiche la dit aussi « monotone » dans « Ce qui a débloqué », formulation à vérifier.
  - La classification des κ-solutions reste un ingrédient de Poincaré, mais elle relève de T26.

### D. Signes, identités et dualités

#### T12 · Rendre tous les termes positifs, pour qu'une borne d'un seul côté suffise

- **Familles** : invariants, spectral.
- **Hypothèse d'entrée** : une opération (torsion, puissance paire, choix de résidus) qui rend les termes positifs sans tuer le terme principal.
- **Conclusion intermédiaire** : une borne d'un seul côté conclut. Exemples : le rayon de convergence d'une série à coefficients positifs, le lemme de Landau.
- **Où cela manque** : quand les signes sont imposés et portent l'information. Chez Huang, les signes opposés sont voulus : ils annulent les termes hors diagonale (critique de GPT). Au blocage 3, les signes viennent des circuits.
- **Cas établis** : ● Deligne : l'astuce de Rankin donne des coefficients positifs.
- **Cas annoncés** : ● code de Riemann, gestes 6 et 7 (résidus positifs, torsion quadratique).
- **Ancien numéro** : G11, sans la sensibilité et sans l'argument d'extremum d'Erdős, qui n'est pas un argument de positivité.

#### T13 · Une identité exacte annule le terme principal ou les termes croisés

- **Familles** : combinatoire, invariants.
- **Hypothèse d'entrée** : une identité algébrique exacte où le terme principal figure des deux côtés, ou où les termes hors diagonale s'annulent.
- **Conclusion intermédiaire** : il ne reste qu'un reste à borner, ou bien le spectre est fixé.
- **Où cela manque** :
  - Une identité exacte peut coûter le degré maximal. L'union de r indicatrices indépendantes a pour unique représentant multilinéaire 1 − ∏(1 − x_i), de degré r (critique de GPT, blocage 5).
  - Seule, la formule de Selberg perd un facteur deux sur les bornes supérieures, perte que Tao 2014 rattache au problème de parité du crible (fiche nombres premiers). Cette limite est propre au crible, pas au geste.
- **Cas établis** :
  - ● Nombres premiers : Λ*Λ + Λ·log = μ*log² (Selberg 1949, puis Erdős 1949 ; [fiche](../../fiches/2026-12-03-resolution-nombres-premiers-sans-zeros.md)).
  - ● Sensibilité : A_n² = nI annule exactement les termes hors diagonale. La trace nulle fixe ensuite les multiplicités. L'entrelacement de Cauchy, sur une sous-matrice de plus de la moitié des sommets, conclut (Huang 2019).
- **Cas annoncés** : ● code de Riemann, geste 5 (`star_inequality`) ; ○ ETH, coefficients de Taylor locaux par inclusion–exclusion.
- **Ancien numéro** : G18.

#### T14 · Annuler une somme signée par une involution

- **Familles** : combinatoire, invariants.
- **Hypothèse d'entrée** : une involution des termes qui conserve le poids absolu **pour la mesure voulue**, change le signe, et dont les points fixes se comptent.
- **Conclusion intermédiaire** : la somme est égale à la somme sur les points fixes.
- **Où cela manque** : quand l'involution ne conserve pas la bonne mesure. Au blocage 3, tirer un circuit porte par porte pondère chaque fonction par la masse de ses descriptions ; une involution sur les fonctions ne respecte pas ce poids (critique de GPT). Réordonner les termes ne change pas la somme : la famille 097 ferme cette voie (fiche du blocage 3).
- **Cas établis** : aucun dans le corpus.
- **Hors corpus** `[de mémoire]` : Franklin 1881 apparie les partitions en parts distinctes ; les exceptions donnent les nombres pentagonaux. Gessel et Viennot 1985, après Lindström 1973, échangent des morceaux de chemins après leur premier croisement ; les familles de chemins qui se croisent s'annulent dans un déterminant.
- **Dans le carnet** : le [blocage 3](../../fiches/2026-11-28-blocage-somme-signee-sans-annulation.md) nomme ce geste comme première piste : « une involution qui renverse le signe et couvre presque tous les termes ». Les familles déjà appariées de la série en sont des emplois partiels.
- **Ancien numéro** : aucun. Proposé par GPT, retenu. La version 1 le rangeait sous G10, qui demande une classification, ou sous G11, qui demande une positivité.

#### T15 · Une dualité fournit l'implication inverse

- **Familles** : transformation, local-global.
- **Hypothèse d'entrée** : l'objet s'écrit comme une transformée, et une formule de dualité vaut pour la classe. Exemples : Poisson sur un réseau qui est son propre annulateur ; une transformation qui préserve l'irréductibilité, jointe au théorème des poids ; une forme alternée non dégénérée.
- **Conclusion intermédiaire** : une équation fonctionnelle, ou l'inégalité inverse.
- **Où cela manque** : le cas non abélien de GL(n), qui demande la théorie de Godement et Jacquet 1972 (fiche Tate).
- **Ce qui n'est pas un contre-modèle** : les phases quadratiques. Elles montrent que les grandes fréquences linéaires ne contrôlent pas les progressions de longueur quatre ; elles respectent la dualité (critique de GPT).
- **Cas établis** :
  - ● Tate : Poisson sur le groupe **additif** des adèles (théorème 4.2.1, dit « Riemann–Roch ») et équation fonctionnelle locale (lemme 2.4.2). L'intégrale zêta vit, elle, sur le groupe **multiplicatif** des idèles (Tate 1950 ; [fiche](../../fiches/2026-12-03-resolution-these-de-tate.md)).
  - ● Weil II : la transformée de Fourier p-adique d'un module irréductible **pur** est irréductible, donc pure (théorème 6.5.1 ; Kedlaya 2006, d'après Laumon 1987 ; [fiche](../../fiches/2026-12-03-resolution-weil-ii-par-la-transformation-de-fourier.md)). L'hypothèse « pur » ne s'omet pas : une torsion constante change le poids sans changer l'irréductibilité (critique de GPT).
  - ○ Deligne : la dualité de Poincaré fournit la forme alternée.
- **Ancien numéro** : G12.

#### T16 · Produire un certificat dual

- **Familles** : contradiction, construction.
- **Hypothèse d'entrée** : un problème et son dual, avec une dualité faible et une alternative exacte : une solution, ou un séparateur.
- **Conclusion intermédiaire** : l'impossibilité ou l'optimalité est certifiée par un objet du dual, qu'on peut vérifier.
- **Où cela manque** : les programmes en nombres entiers, où un écart de dualité peut rester `[de mémoire]`.
- **Cas établis** : aucun dans le corpus.
- **Hors corpus** `[de mémoire]` : Farkas 1902 (Ax = b, x ≥ 0 est impossible si et seulement s'il existe y avec Aᵀy ≥ 0 et bᵀy < 0) ; Ford et Fulkerson 1956 (un flot maximal et une coupe de même valeur).
- **Dans le carnet** : le certificat dual est l'une des six techniques qui construisent quelque chose dans le catalogue de [prouver une absence](../../fiches/2026-11-29-prouver-une-absence.md). Le certificat Q_d du blocage 5 en est une forme `[Inférence]`.
- **Ancien numéro** : aucun. Proposé par GPT, retenu.

### E. Circuits : prolonger, approcher, restreindre, coder

#### T17 · Prolonger exactement en polynôme, puis évaluer hors du domaine de départ

- **Familles** : algébrisation, probabilités.
- **Hypothèse d'entrée** : la quantité (somme exponentielle, formule quantifiée, compte) a un prolongement exact de petit degré ; on a accès à la formule elle-même ; le corps est assez grand devant le degré.
- **Conclusion intermédiaire** : la quantité se vérifie, ou se reconstitue, à partir d'évaluations hors du cube (tirage au hasard, interpolation).
- **Où cela manque** : quand on ne peut consulter la formule que comme une boîte noire (fiche IP = PSPACE, « Forme d'obstacle levé »).
- **Cas établis** :
  - ● IP = PSPACE : protocole de somme (Lund, Fortnow, Karloff et Nisan 1992 ; Shamir 1992).
  - ○ MA_EXP ⊄ P/poly : P^#P ⊆ MA **sous l'hypothèse PP ⊂ P/poly** (théorème 3.5 d'Aaronson et Wigderson 2009, fiche). La version 1 avait omis cette hypothèse.
- **Cas annoncés** : ● ETH. Un polynôme H(T) avec H(0) = #F est évalué en t = 1, …, Q, puis H(0) est retrouvé par interpolation d'Hermite `[Inférence]` (le rapprochement avec le protocole de somme n'est pas dans la fiche).
- **Ancien numéro** : G9, première opération.

#### T18 · Approcher le circuit porte par porte dans une classe simple, puis compter les erreurs

- **Familles** : approximation, réduction.
- **Hypothèse d'entrée** : une classe simple (polynômes de petit degré sur 𝔽_p ; OU de peu d'indicatrices de petites cliques), stable à une petite erreur près par chaque porte du modèle, et une borne d'erreur par porte.
- **Conclusion intermédiaire** : le circuit coïncide avec un objet simple, sauf sur un ensemble d'erreurs qu'on borne.
- **Où cela manque** :
  - Portes modulo 6 et portes à seuil (fiche AC⁰[p]).
  - p = 2 pour la parité : la parité est déjà un polynôme de degré 1 sur 𝔽₂, et une seule porte la calcule (critique de GPT). Le geste exige p ≠ 2.
  - Circuits avec négation pour la clique : couplage parfait et fonction de Tardos ([fiche clique](../../fiches/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation.md)).
- **Cas établis** :
  - ● Parité hors de AC⁰[p], p premier impair (Razborov 1987, Smolensky 1987).
  - ● Clique monotone : tournesols et deux lois de graphes test (Razborov 1985, Alon et Boppana 1987).
- **Ancien numéro** : G13 pour les approximateurs, G9 pour 𝔽₃.

#### T19 · Simplifier par restriction

- **Familles** : probabilités, réduction.
- **Hypothèse d'entrée** : une restriction, au hasard ou choisie, qui fixe bien plus de variables qu'elle n'en laisse, et des portes qui se simplifient quand on fixe une entrée (ET, OU, clauses).
- **Conclusion intermédiaire** : l'objet devient simple. Une DNF étroite devient une CNF étroite ; les clauses larges disparaissent.
- **Où cela manque** : un compteur modulaire ne se simplifie pas quand on fixe des entrées (fiche AC⁰[p], « Forme d'obstacle levé »).
- **Cas établis** :
  - ● Lemme de commutation (Håstad 1986 ; [fiche](../../fiches/2026-12-03-resolution-lemme-de-commutation-par-codage.md)).
  - ○ Taille par la largeur : fixer le littéral le plus fréquent tue une fraction W/2n des clauses larges.
- **Ancien numéro** : G13, partie restrictions.

#### T20 · Compter les mauvais cas par un codage injectif

- **Familles** : combinatoire.
- **Hypothèse d'entrée** : on sait retrouver chaque mauvais objet à partir d'un code pris dans un ensemble connu d'avance comme petit.
- **Conclusion intermédiaire** : le nombre de mauvais objets est au plus la taille de cet ensemble.
- **Où cela manque** : quand le décodage demande plus d'information que le gain `[Inférence]`.
- **Cas établis** : ● lemme de commutation, dans la preuve de Razborov 1993 (ρ ↦ (τ, w), Jukna 2012, p. 344).
- **Ancien numéro** : G13, partie codage. Le rapprochement de la version 1 avec le blocage 9 est retiré.

### F. Contradiction

#### T21 · Un algorithme à peine plus rapide contredit une hiérarchie

- **Familles** : construction, contradiction.
- **Hypothèse d'entrée** : un algorithme de satisfaisabilité qui bat la recherche exhaustive d'un facteur superpolynomial pour toute la classe de circuits visée ; des témoins succincts sous l'hypothèse de petits circuits ; une hiérarchie en temps non déterministe pour le même modèle.
- **Conclusion intermédiaire** : NEXP n'a pas de tels circuits.
- **Où cela manque** : pour les circuits généraux, aucun tel algorithme n'est connu (fiche Williams).
- **Cas établis** : ● Williams 2014 ([fiche](../../fiches/2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md)).
- **Cas annoncés** : ○ VP ≠ VNP chez Anthropic : un accélérateur et une diagonalisation indirecte (annexe K).
- **Ancien numéro** : G17, partie algorithme.

#### T22 · Un effondrement conditionnel, puis une diagonalisation

- **Familles** : contradiction, algébrisation.
- **Hypothèse d'entrée** : une implication « petits circuits ⇒ effondrement de classes », ici par les preuves interactives ; un rembourrage (T8) ; une diagonalisation pour la grande classe (Kannan 1982).
- **Conclusion intermédiaire** : la classe contient un langage sans petits circuits.
- **Où cela manque** : l'argument ne donne rien pour NEXP ni pour NP (fiche MA_EXP).
- **Cas établis** : ● MA_EXP ⊄ P/poly (Buhrman, Fortnow et Thierauf 1998).
- **Ancien numéro** : G17, partie effondrement. La version 1 exigeait pour G17 un algorithme plus rapide que la recherche exhaustive, ce que ce cas n'utilise pas (critique de GPT).

### G. Construire une solution

#### T23 · Choisir la solution, puis calculer la donnée qu'elle impose

- **Familles** : construction, transformation.
- **Hypothèse d'entrée** : la donnée du problème est une sortie libre (une force, un terme source), et son admissibilité se vérifie.
- **Conclusion intermédiaire** : la question d'existence devient une question d'annulation : rendre admissible la donnée calculée.
- **Où cela manque** : quand la donnée est imposée. L'explosion sans force (alternatives A et B) n'est pas atteinte ([fiche Navier–Stokes](../../fiches/2026-12-01-resolution-navier-stokes-explosion-avec-force-lisse.md)).
- **Cas établis** : aucun dans le corpus. C'est le seul geste qui ne repose que sur une annonce.
- **Cas annoncés** : ● Navier–Stokes avec force lisse (OpenAI, section 2).
- **Ancien numéro** : G2, première moitié.

#### T24 · Corriger le défaut par des ondes oscillantes, tour après tour

- **Familles** : construction, variations.
- **Hypothèse d'entrée** : une solution approchée dont le défaut tombe dans un cône de défauts admissibles, et des perturbations oscillantes dont les moyennes quadratiques fournissent ce défaut.
- **Conclusion intermédiaire** : le défaut diminue à chaque cycle de corrections ; à la limite, il est plat à tout ordre.
- **Où cela manque** : quand le défaut sort du cône admissible `[Inférence]`. L'équation moyennée de Tao n'est pas un contre-modèle de ce geste : elle réfute seulement l'espoir de tirer la régularité des seules estimations d'énergie (critique de GPT).
- **Cas établis** : aucun dans le corpus. Précédent établi cité par la fiche : Daneri et Székelyhidi 2017.
- **Cas annoncés** : ● Navier–Stokes avec force lisse (lemme 4.5, proposition C.3).
- **Ancien numéro** : G2, seconde moitié.

### H. Structures, limites et dichotomies

#### T25 · Lire la complexité dans les identités que vérifient les polymorphismes

- **Familles** : algébrisation, réduction.
- **Hypothèse d'entrée** : les polymorphismes d'un gabarit, c'est-à-dire les applications A^r → A qui préservent les relations (elles ne sont pas inversibles en général) ; des réductions par gadgets qui se traduisent en applications entre ensembles de polymorphismes, compatibles avec les mineurs ; une classification des identités.
- **Conclusion intermédiaire** : la complexité du problème est fixée par les identités vérifiées.
- **Où cela manque** : les problèmes à promesse. Les applications A^r → B restent fermées par prise de mineurs mais ne se composent plus ; la théorie structurelle ne s'applique pas (Krokhin et Opršal 2022, p. 12). La correspondance du théorème 2.20, et les critères bâtis sur elle, restent disponibles. La fiche CSP et la version 1 écrivaient « seul le théorème 2.20 survit », ce qui va plus loin que la source (critique de GPT).
- **Cas établis** : ● dichotomie des CSP (Bulatov 2017, Zhuk 2020 ; [fiche](../../fiches/2026-12-03-resolution-dichotomie-csp-par-l-algebre-universelle.md)).
- **Ancien numéro** : G10, restreint. La monodromie de Deligne et la géométrie de la complexité n'en relèvent pas. Le mot « symétries » de la version 1 désignait des objets non inversibles ; le carnet le garde seulement comme mot simple (par exemple dans le blocage 8).

#### T26 · Passer à un objet limite par compacité

- **Familles** : compacité et limite, local-global.
- **Hypothèse d'entrée** : un principe de correspondance ou de compacité qui conserve la propriété visée (invariance par translation ; non-effondrement et bornes de courbure).
- **Conclusion intermédiaire** : l'énoncé se démontre sur un objet limite plus structuré, puis revient.
- **Où cela manque** :
  - Aucune borne quantitative ne survit (fiche Furstenberg).
  - Sans invariance par translation, la limite faible ne conserve pas la densité (même fiche).
  - En grande dimension, la famille 351 montre qu'une courbure scalaire bornée ne prévient pas une singularité (fiche Poincaré).
- **Cas établis** :
  - ● Furstenberg 1977 ([fiche](../../fiches/2026-12-03-resolution-szemeredi-par-la-recurrence-multiple.md)).
  - ● Poincaré : compacité des κ-solutions, qui donne des voisinages canoniques (Perelman 2003 ; Morgan et Tian 2007).
- **Cas annoncés** : ○ VP ≠ VNP chez Anthropic : dichotomie par compacité (théorème D.2).
- **Ancien numéro** : G14.

#### T27 · Un théorème inverse, puis un incrément

- **Familles** : décomposition, contradiction.
- **Hypothèse d'entrée** : une statistique d'uniformité **nommée** (norme U^{k−1}, mélange faible) qui contrôle le compte visé, et un théorème inverse : si la statistique est grande, une structure explicite corrèle avec l'objet.
- **Conclusion intermédiaire** : ou bien le compte conclut, ou bien on gagne sur la structure (incrément de densité, extension compacte).
- **Où cela manque** : quand aucune branche n'est pseudo-aléatoire. Chez Zhuk, chaque issue exhibe une structure (absorbant, central, polynomialement complet, linéaire) : ce n'est pas ce geste (critique de GPT). Chez Gowers, le théorème inverse est local, pas global (fiche).
- **Cas établis** :
  - ● Gowers 2001 : von Neumann généralisé, puis théorème inverse local par Freiman.
  - ● Furstenberg 1977 : partie mélangeante contre étages compacts.
- **Cas annoncés** : ○ VP ≠ VNP (cas plat contre cas contractant). La statistique d'uniformité reste à nommer avant de garder cette marque.
- **Ancien numéro** : G15, sans la dichotomie des CSP.

#### T28 · Une obstruction topologique à une application équivariante

- **Familles** : géométrisation, invariants.
- **Hypothèse d'entrée** : un complexe associé à l'objet, très connexe, muni d'une action libre de ℤ₂ ; la propriété visée fournirait une application équivariante vers une sphère de petite dimension.
- **Conclusion intermédiaire** : une telle application n'existe pas (Borsuk–Ulam), d'où une borne.
- **Où cela manque** : sur les graphes sans C₄, les bornes topologiques sont faibles (Matoušek et Ziegler 2002, § 4, cités par la fiche Kneser). Elles ne sont pas nulles : le complexe de voisinage de C₅ est un cycle, donc connexe, et donne χ(C₅) ≥ 3, la valeur exacte (critique de GPT, calcul refait).
- **Cas établis** :
  - ● Kneser (Lovász 1978 ; [fiche](../../fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md)).
  - ○ La preuve combinatoire par le lemme de Tucker (Matoušek 2004) relève aussi de T33.
- **Hors corpus** `[de mémoire]` : Kahn, Saks et Sturtevant 1984 tirent d'un théorème de point fixe une borne sur l'évasivité des propriétés monotones de graphes. C'est un emploi en complexité des requêtes, à vérifier.
- **Ancien numéro** : G8, restreint. Les arbres algébriques passent en T4 et T5 ; VP ≠ VNP en T4.

### I. Répartir, isoler, compter

#### T29 · L'expansion oblige une erreur à se voir en beaucoup d'endroits

- **Familles** : combinatoire, spectral.
- **Hypothèse d'entrée** : un graphe (de contraintes, ou clauses–variables) où tout petit ensemble a une grande frontière.
- **Conclusion intermédiaire** : deux formes, à nommer à chaque emploi. Une marche aléatoire sort vite d'un petit ensemble (mélange). Ou bien un petit ensemble de clauses a beaucoup de voisins propres (expansion de frontière).
- **Où cela manque** : un graphe sans trou spectral, où les chemins restent dans l'ensemble des contraintes violées (fiche Dinur).
- **Cas établis** :
  - ● PCP de Dinur (mélange).
  - ● Taille par la largeur (expansion de frontière ; formules de Tseitin et principe des tiroirs).
- **Ancien numéro** : G19, partie expansion. La critique demandait de séparer mélange et expansion de frontière ; on garde une entrée parce que l'hypothèse est la même, mais les deux conclusions sont nommées.

#### T30 · Contrôler les recouvrements par un moment second, des codegrés ou un ensemble creux

- **Familles** : probabilités, combinatoire.
- **Hypothèse d'entrée** : une famille d'objets dont on contrôle les intersections deux à deux (moment second presque minimal, codegrés bornés, ensemble sans progression).
- **Conclusion intermédiaire** : peu de collisions ; la réunion se comporte presque comme une somme.
- **Où cela manque** : quand les intersections ne sont pas contrôlées deux à deux mais à plusieurs `[Inférence]`.
- **Cas établis** : aucun dans le corpus.
- **Hors corpus** `[de mémoire]` : les *designs* combinatoires des générateurs pseudo-aléatoires de Nisan et Wigderson 1994.
- **Cas annoncés** :
  - ● Code de Riemann, gestes 11 et 14 : moment second d'après Welch 1974 et Wolsey 1982 ; places creuses d'après Behrend 1946 et Shapira 2006.
  - ● ETH : *design* (r, τ, D).
- **Ancien numéro** : G19, partie recouvrements.

#### T31 · Isoler une solution en perturbant l'instance

- **Familles** : probabilités, réduction.
- **Hypothèse d'entrée** : des poids ou des contraintes tirés au hasard ; une probabilité d'isolation minorée ; un coût de perturbation connu ; une information exploitable une fois l'unicité obtenue.
- **Conclusion intermédiaire** : avec une probabilité au moins p, il reste une seule solution, ou un unique minimum.
- **Où cela manque** : « un minimum unique », « le premier témoin dans un ordre fixé » et « un minimum certifié » sont trois conclusions différentes. Un poids aléatoire peut isoler un autre témoin que le premier (critique de GPT).
- **Cas établis** : aucun dans le corpus.
- **Hors corpus** `[de mémoire]` : Valiant et Vazirani 1986 (hachage) ; Mulmuley, Vazirani et Vazirani 1987 (poids aléatoires sur les arêtes, puis un déterminant).
- **Dans le carnet** : le lemme d'isolation de Calabro, Impagliazzo, Kabanets et Paturi 2008, avec le prix de ses répétitions ([fiche de veille](../../fiches/veille-cikp-2008/README.md)) ; les poids isolants de Reinhardt et Allender 2000, cités par la grille au blocage 9.
- **Ancien numéro** : aucun. Proposé par GPT, retenu. La version 1 rangeait les poids isolants sous G19.

#### T32 · Certifier une absence par un compte exact, obtenu de proche en proche

- **Familles** : contradiction, combinatoire.
- **Hypothèse d'entrée** : le nombre d'objets d'un niveau se calcule, de façon vérifiable, à partir du nombre exact du niveau précédent.
- **Conclusion intermédiaire** : connaissant le compte exact, on certifie qu'un objet n'est pas dans l'ensemble.
- **Où cela manque** : sans le compte exact. Le carnet en a un témoin : choisir un calcul adresse par adresse sans connaître leur nombre exact donne des bits incohérents (C-433, réfutée ; [fiche du blocage 9](../../fiches/2026-11-29-blocage-temoin-choisi-par-oracle.md)).
- **Cas établis** : aucun dans le corpus.
- **Hors corpus** `[de mémoire]` : Immerman 1988 et Szelepcsényi 1988 (NL = coNL).
- **Dans le carnet** : la [grille](schema-transportable/GRILLE.md) le nomme pour les blocages 4 et 9, avec l'hypothèse H_c du cycle 66.
- **Ancien numéro** : la version 1 le rangeait sous G16 (quantité monotone), dont il n'a ni l'hypothèse ni la conclusion.

### J. Transporter une preuve

#### T33 · Reprouver une étape nommée d'une preuve connue avec un autre outil

- **Familles** : transformation, décomposition.
- **Hypothèse d'entrée** : une preuve qui marche dans un cadre restreint, dont on isole une étape sous la forme d'un énoncé L, et un outil qui donne L dans le cadre visé.
- **Conclusion intermédiaire** : la preuve entière passe au cadre visé.
- **Où cela manque** : quand aucune étape n'est conservée. Le *cap set* par le rang ne garde pas le squelette d'incrément de densité de Meshulam 1995 (critique de GPT). La preuve élémentaire des nombres premiers ne garde pas le plan de 1896. Ce sont des preuves nouvelles, pas des transports.
- **Cas établis** :
  - ● Gowers. L = « si le compte de progressions s'écarte du compte attendu, la densité augmente sur une sous-progression ». Fourier est remplacé par U^{k−1}.
  - ● Weil II. Kedlaya reprend la preuve de Laumon par Fourier dans la cohomologie rigide, sur l'anneau D†.
  - ○ Kneser. Matoušek 2004 remplace Borsuk–Ulam par le lemme de Tucker.
  - ○ Clique. Pudlák 1997 garde l'approximation pour les circuits monotones réels et les plans sécants.
- **Cas annoncés** : ● Riemann : le squelette de Stepanov, avec la multiplicité fournie par la chaîne de relèvements.
- **Ancien numéro** : G7, restreint aux cas où L est nommé dans les deux preuves. Les autres mentions de la version 1 (Tate et Matchett, Dinur, *cap set*, nombres premiers, geste 12 du plan du navire) deviennent de simples annotations « emprunt d'un outil ».

#### T34 · Fabriquer un substitut, avec un théorème de retour

- **Familles** : construction, transformation.
- **Hypothèse d'entrée** : la propriété exacte que fournissait l'outil absent, nommée en une phrase ; un monde où un objet la fournit ; un théorème qui la rapporte au cadre visé.
- **Conclusion intermédiaire** : la propriété est disponible dans le cadre visé.
- **Où cela manque** : quand l'outil vient d'un théorème antérieur, publié à part. La monodromie locale p-adique (André 2002, Mebkhout 2002, Kedlaya 2004) précède la preuve de Weil II par Kedlaya. Ce n'est pas un substitut construit dans cette preuve (critique de GPT).
- **Cas établis** : ○ Tate. L'analyse harmonique sur les adèles et les idèles donne l'équation fonctionnelle pour toute une famille de séries. Matchett 1946 avait le cadre idélique mais, d'après Tate (p. 1.01, cité par la fiche), suivait encore Hecke pour l'équation fonctionnelle.
- **Cas annoncés** : ● Riemann : la dérivée, absente sur les entiers, est remplacée par des jets de fonctions thêta CM (plan, geste 1).
- **Ancien numéro** : G1, restreint. Aucun cas établi n'est central : l'entrée repose surtout sur une annonce.

## Table de correspondance

| Version 1 | Version 2 | Motif |
|---|---|---|
| G1 fabriquer l'outil | T34 ; Weil II retiré | La monodromie p-adique est un théorème antérieur |
| G2 lire le résidu | T23 et T24 | Choisir la solution et corriger le défaut sont deux opérations |
| G3 objet qui s'annule | T1, T2, et T3 pour le *cap set* | Noyau, propagation des zéros et encadrement d'un rang sont distincts |
| G4 amplifier | T6, T7, et T8 pour le rembourrage | Réparer le coût, accumuler un gain, rembourrer |
| G5 puissances | T9 | Positivité retirée des conditions |
| G6 ombre | T4 ; *cap set* en T3 | Sens et paramètres de l'inégalité exigés |
| G7 squelette et instrument | T33 ; le reste en annotation | L'étape conservée doit être nommée |
| G8 espace topologique | T28 ; Ben-Or en T4 et T5 ; VP ≠ VNP en T4 | Obstruction équivariante seulement |
| G9 arithmétiser | T17 ; 𝔽₃ en T18 | Prolongement exact et approximation porte par porte sont distincts |
| G10 symétries | T25 ; Deligne en annotation de T9 | Polymorphismes non inversibles ; identités de mineurs |
| G11 un seul côté | T12 | Sensibilité et extremum d'Erdős retirés |
| G12 dualité | T15 | Hypothèse de pureté rétablie ; adèles et idèles distingués |
| G13 simplifier et compter | T18, T19, T20 | Approximation, restriction et codage sont distincts |
| G14 limite | T26 | Inchangé, sauf le filtre |
| G15 structure ou hasard | T27 | La dichotomie des CSP retirée |
| G16 quantité monotone | T10, T11 ; comptage inductif en T32 | Terminaison, contrôle a priori, compte exact |
| G17 contredire par un algorithme | T21, T22 | Algorithme rapide et effondrement conditionnel sont distincts |
| G18 identité exacte | T13 | Parité du crible limitée au crible |
| G19 répartir | T29, T30, T31 | Expansion, recouvrements et isolation sont distincts |
| (aucun) | T5, T14, T16, et T31 en partie | Gestes manquants proposés par GPT |

## La matrice

Branches : AR arithmétique et géométrie arithmétique ; CA combinatoire (additive, graphes) ; CX complexité et logique ; TG topologie et géométrie ; ED équations et dynamique ; AL algèbre ; AN analyse ; PR probabilités. La branche du **problème** vient de la « sphère de départ » de la fiche ; celle des **outils** vient de la « sphère d'accueil ».

### Par source établie

| Source | Problème | Outils | ● | ○ |
|---|---|---|---|---|
| *Cap set* | CA | AL, PR | T3 | T1 |
| Kakeya, corps finis | CA | AL | T1, T2 | |
| Sensibilité | CX | AL, CA | T13 | T4 |
| IP = PSPACE | CX | AL, PR | T17 | T2 |
| MA_EXP ⊄ P/poly | CX | AL, CX | T22 | T8, T17 |
| Williams | CX | CX | T21 | |
| Stepanov–Bombieri | AR | AL | T1, T2 | |
| Deligne, Weil I | AR | TG, AL, AN | T9, T12 | T15 |
| Weil II | AR | TG, AN, AL | T15, T33 | |
| Tate | AR | AN | T15 | T34 |
| Nombres premiers sans zéros | AR | AR, AN | T13 | |
| Szemerédi, Furstenberg | CA | ED, AN | T26, T27 | |
| Szemerédi, Gowers | CA | AN, CA | T4, T27, T33 | T10 |
| Kneser | CA | TG | T28 | T33 |
| Poincaré | TG | ED, TG | T11, T26 | T10 |
| Dichotomie CSP | CX | AL | T25 | |
| Arbres algébriques | CX | TG | T4, T5 | |
| Clique monotone | CX | CA, PR, CX | T18 | T33 |
| Lemme de commutation | CX | PR, CA | T19, T20 | |
| Parité hors de AC⁰[p] | CX | AL, PR | T3, T18 | |
| PCP de Dinur | CX | CA | T6, T29 | |
| Taille par la largeur | CX | CA, CX | T4, T29 | T19 |
| **Total** | | | **35** | **12** |

### Par annonce

| Annonce | Problème | Outils | ● | ○ |
|---|---|---|---|---|
| Riemann (fiche et code, une source) | AR | AR, AN | T1, T2, T7, T12, T13, T30, T33, T34 | |
| Navier–Stokes | ED | ED, AN | T23, T24 | |
| ETH | CX | AL, CA | T17, T30 | T13 |
| VP ≠ VNP (deux manuscrits, une fiche) | CX | TG, CX | T4 | T7, T21, T26, T27 |
| **Total** | | | **13** | **5** |

### Par geste

« Sources » compte les sources établies distinctes où le geste figure (● ou ○). Les colonnes de branches ne portent que sur ces sources.

| Geste | ● | ○ | Sources | Annonces | Problèmes | Outils |
|---|---|---|---|---|---|---|
| T1 noyau | 2 | 1 | 3 | ● Riemann | CA, AR | AL |
| T2 propager les zéros | 2 | 1 | 3 | ● Riemann | CA, AR, CX | AL |
| T3 encadrer un rang | 2 | 0 | 2 | | CA, CX | AL |
| T4 mesure intermédiaire | 3 | 1 | 4 | ● VP ≠ VNP | CA, CX | AN, TG, CX, CA |
| T5 variables auxiliaires | 1 | 0 | 1 | | CX | TG |
| T6 amplifier et réparer | 1 | 0 | 1 | | CX | CA |
| T7 accumuler | 0 | 0 | 0 | ● Riemann, ○ VP ≠ VNP | | |
| T8 rembourrer | 0 | 1 | 1 | | CX | CX |
| T9 puissances tensorielles | 1 | 0 | 1 | | AR | AL |
| T10 progrès quantifié | 0 | 2 | 2 | | CA, TG | CA, TG |
| T11 quantité monotone | 1 | 0 | 1 | | TG | ED |
| T12 positivité | 1 | 0 | 1 | ● Riemann | AR | AN |
| T13 identité exacte | 2 | 0 | 2 | ● Riemann, ○ ETH | CX, AR | AL, AR |
| T14 involution | 0 | 0 | 0 | | | |
| T15 dualité | 2 | 1 | 3 | | AR | AN, TG |
| T16 certificat dual | 0 | 0 | 0 | | | |
| T17 prolongement exact | 1 | 1 | 2 | ● ETH | CX | AL |
| T18 approcher porte par porte | 2 | 0 | 2 | | CX | CA, AL |
| T19 restriction | 1 | 1 | 2 | | CX | PR, CX |
| T20 codage injectif | 1 | 0 | 1 | | CX | CA |
| T21 algorithme et hiérarchie | 1 | 0 | 1 | ○ VP ≠ VNP | CX | CX |
| T22 effondrement et diagonalisation | 1 | 0 | 1 | | CX | CX |
| T23 choisir la solution | 0 | 0 | 0 | ● Navier–Stokes | | |
| T24 corriger le défaut | 0 | 0 | 0 | ● Navier–Stokes | | |
| T25 identités de mineurs | 1 | 0 | 1 | | CX | AL |
| T26 objet limite | 2 | 0 | 2 | ○ VP ≠ VNP | CA, TG | ED, TG |
| T27 inverse et incrément | 2 | 0 | 2 | ○ VP ≠ VNP | CA | ED, AN |
| T28 obstruction équivariante | 1 | 0 | 1 | | CA | TG |
| T29 expansion | 2 | 0 | 2 | | CX | CA |
| T30 recouvrements | 0 | 0 | 0 | ● Riemann, ● ETH | | |
| T31 isolation | 0 | 0 | 0 | | | |
| T32 compte exact | 0 | 0 | 0 | | | |
| T33 reprouver une étape | 2 | 2 | 4 | ● Riemann | CA, AR, CX | AN, TG, CA, CX |
| T34 substitut et retour | 0 | 1 | 1 | ● Riemann | AR | AN |
| **Total** | **35** | **12** | | **13 ●, 5 ○** | | |

### Ce que la matrice montre `[Inférence]`

- **Fréquence.** T4 et T33 ont chacun quatre sources établies. T4 a le plus de marques centrales (3). Aucun geste n'a plus de quatre sources : la matrice décrit des preuves après lecture, elle ne mesure pas une probabilité de succès.
- **Branches des problèmes.** T2 et T33 touchent trois branches de problèmes. T1, T3, T4, T10, T13 et T26 en touchent deux. Onze gestes n'apparaissent que sur des problèmes de complexité (T5, T6, T8, T17 à T22, T25, T29).
- **Branches des outils.** Les problèmes de complexité empruntent surtout leurs outils à l'algèbre (T3, T13, T17, T25) et à la combinatoire (T6, T18, T20, T29), une fois à la topologie (T4 et T5 chez Ben-Or). Seuls T8, T21 et T22 restent entièrement dans la complexité. C'est la distinction que demandait GPT : la version 1 étiquetait CX la ligne des arbres algébriques alors que l'outil vient de la géométrie réelle.
- **Gestes sans cas établi dans le corpus (8)** : T7, T14, T16, T23, T24, T30, T31, T32. Quatre ont des cas établis hors corpus, de mémoire ou dans d'autres fiches du carnet (T14, T16, T31, T32). T7 et T30 n'ont qu'un exemple de mémoire. T24 a un précédent établi cité par sa fiche. T23 ne repose que sur une annonce.
- **Gestes surtout portés par une annonce** : T7, T23, T24, T30 et T34. Ils sont plus fragiles que les autres.
- **Sources qui combinent le plus de gestes** : Gowers (3 ●, 1 ○), puis Deligne, Poincaré et la largeur (2 ●, 1 ○). L'annonce de Riemann en a 8 ●, parce que son code a été lu en détail : le nombre de gestes dépend de la profondeur de lecture.
- **Complexité.** 11 sources établies sur 22 ont un problème de complexité. Le corpus a été choisi pour raconter des transferts vers ce domaine.

### Recompte de la matrice de la version 1

GPT avait raison sur les trois écarts (§ 2) :

- G7 avait 3 ● et **7** ○ dans la matrice, et non 8 comme dans le décompte.
- G11 avait 2 ● et **2** ○, et non 3.
- La ligne du code de Riemann avait 6 ● et **2** ○, et non 3.

## Les gestes face aux neuf blocages

Tout ce qui suit est `[Inférence]`, sauf ce qui est cité. Aucun résultat n'est annoncé. Pour chaque blocage : ce qui manque d'après sa fiche, les corrections de la version 1, puis un ou deux gestes candidats. Pour chaque candidat : le lemme intermédiaire qu'il faudrait, et un test qui pourrait le réfuter. L'ordre est celui de la [grille](schema-transportable/GRILLE.md), pas une préférence. Rien ici ne classe un blocage ou un geste par sa proximité supposée avec P contre NP.

### 1. Critère faux à la seule longueur calculée (longueur 49)

[Fiche](../../fiches/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md). Ce qui manque : une longueur, puis une infinité, où la somme des deux maxima de distinction est au plus 1/4 (C-090, conjecture). L'échec à 49 ne réfute pas C-090, qui ne demande que des longueurs arbitrairement grandes.

- **Corrections de la version 1** : il faut d'abord écrire la loi, la classe de tests et l'avantage visé. La grille parle de tests qui calculent la forme normale algébrique ; la fiche parle de pseudo-aléa contre tous les circuits de taille nN. La version 1 parlait du pseudo-aléa des coefficients eux-mêmes.
- **Candidat T27 (théorème inverse)**.
  - Lemme : pour la loi des tables faciles masquées à la longueur n, tout test de taille au plus nN dont l'avantage dépasse ε corrèle avec une structure S nommée d'avance (par exemple un polynôme de degré au plus d sur les bits de la table), dont on sait borner la masse sous cette loi.
  - Test : la loi uniforme conditionnée à une parité paire a toutes ses projections sur n − 1 bits uniformes, mais une porte de parité la distingue (critique de GPT). Calculer exactement l'avantage des tests de parité de degré au plus d sur la loi masquée à n = 4 et 5. Un lemme fondé sur la seule indépendance bornée tombe si ces tests ont un grand avantage.
- **Candidat T26 (limite en longueur)**.
  - Lemme : des lois compatibles d'une longueur à l'autre, dont la limite donne un sens au ratio à toutes les longueurs à la fois.
  - Test : une deuxième longueur calculable exactement (fiche). Si le défaut de 49 se reproduit sous la même forme, une loi de décroissance devient douteuse.
- **Barrières** : F3 est la question naturelle, puisque l'énoncé est un pseudo-aléa contre tous les petits circuits. À instruire : la propriété de tables, sa constructivité, sa densité, son utilité.

### 2. Plafond sous le seuil de magnification

[Fiche](../../fiches/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification.md). Ce qui manque : exclure les circuits de taille N^(1+ε) aux seuils du théorème 1.4 d'Oliveira, Pich et Santhanam 2021 ; la chaîne, même achevée, donne N log₂ N.

- **Corrections de la version 1** :
  - Mahaney 1982 dit qu'un langage creux NP-dur pour les réductions many-one polynomiales entraînerait P = NP. Ce n'est pas une incompatibilité pour toute forme de complétude, avec conseil ou avec d'autres réductions (critique de GPT). La grille et la version 1 l'énonçaient trop fort.
  - La magnification n'est pas un emploi de T6 ou de T7 : elle transporte une borne faible, elle n'amplifie pas un écart par composition.
- **Candidat : l'examen local de la grille**, qu'aucun geste ne remplace.
  - Lemme : le ralentissement par alternances (Buss et Williams 2015) vaut encore pour un langage creux complet sous des réductions avec conseil de longueur ℓ(n), à préciser.
  - Test : si le lemme n'emploie que des réductions many-one polynomiales uniformes, le théorème de Mahaney 1982 en ferait un énoncé équivalent à P = NP. Repérer le premier pas des alternances qui exige l'uniformité.
- **Candidat T4 (mesure intermédiaire)**.
  - Lemme : une mesure M, qui n'est pas plafonnée par le budget nN, minore la taille de tout séparateur, avec M ≥ N^(1+ε) sur la cible.
  - Test de localité (F4, fiche) : la technique de minoration vaut-elle encore avec des portes-oracles d'arité N^ε ? Si oui, elle ne peut pas atteindre le seuil.
- **Barrières** : F4 est ici la bonne question. À spécifier : la fonction cible, le modèle enrichi, le nombre et l'arité des portes ajoutées, la borne supérieure connue dans ce modèle.

### 3. Somme signée sans annulation

[Fiche](../../fiches/2026-11-28-blocage-somme-signee-sans-annulation.md). Ce qui manque : contrôler la somme signée résiduelle au seuil de C-238, 1/(24√k).

- **Corrections de la version 1** :
  - La version 1 écrivait que « la somme signée vaut 267 à 325 fois le seuil ». C'est faux. La fiche donne un **encadrement** [−0,8239 ; 0,9999] d'une valeur inconnue (CYC-0050). Les nombres 267 et 325 sont les rapports des bornes de l'encadrement au seuil 0,00308. La critique de GPT a raisonné sur cette phrase fautive : sa conclusion conditionnelle est juste, mais sa prémisse n'est pas établie.
  - GPT a raison sur deux points. Tirer un circuit porte par porte pondère chaque fonction par la masse de ses descriptions, ce qui n'est pas compter les fonctions une fois. Mettre la somme au carré introduit des termes croisés dont le signe reste à contrôler.
- **Candidat T14 (involution)**.
  - Lemme : une involution des circuits tirés, entre les tailles M et M + 1, conserve le poids de tirage, renverse le signe, et ses points fixes ont une masse relative au plus 1/(24√k).
  - Test : comparer le biais sous les deux mesures à n = M = 4 et 5 (grille). Si les deux mesures donnent des signes ou des ordres de grandeur différents, une involution définie sur les fonctions est écartée. Énumérer ensuite les points fixes d'un appariement candidat à n = 4.
- **Candidat T13 (identité exacte)**.
  - Lemme : une identité exacte écrit le solde comme une somme de termes de signe constant, ou comme une différence dont le terme principal s'annule.
  - Test : le même calcul à n = 4 et 5 ; une identité doit reproduire exactement le solde énuméré.
- **Ce qui est fermé** : réordonner les termes (famille 097, fiche). La positivité (T12) ne s'applique pas tant que les signes sont imposés par les circuits.
- **Barrières** : sans objet tant que le lemme reste une inégalité sur un modèle fini ; à instruire s'il sert une borne de circuits.

### 4. Borne à toute longueur

[Fiche](../../fiches/2026-11-29-blocage-borne-a-toute-longueur.md). Ce qui manque : C_W(dn) > ⌊U_T(n)/K⌋ pour tout n assez grand, pour un langage de E^NP fixé avant le solveur.

- **Corrections de la version 1** :
  - Une difficulté à une infinité de longueurs laisse des intervalles faciles aussi longs qu'on veut. Un rembourrage doit transférer un petit circuit à la longueur rembourrée vers un circuit assez petit à la longueur source, puis couvrir toutes les longueurs (critique de GPT).
  - La devinette doit tenir dans l'entrée ; la nôtre devine un circuit entier (grille).
  - Un réfuteur trouvé dans une construction avec oracle ne rend pas, à lui seul, l'étape non relativisante.
- **Candidat T8 (rembourrage)**.
  - Lemme : pour tout n ≥ n₀, il existe une longueur m et un rembourrage tels qu'un circuit de taille s à la longueur m donne, à la longueur n, un circuit de taille inférieure à ⌊U_T(n)/K⌋.
  - Test : confronter la construction au tableau de CYC-0067. Si elle ne fait que retrouver « une longueur difficile dans tout [N, N·2^N] », elle n'apporte rien. Vérifier que le langage reste fixé avant le solveur.
- **Candidat T21 avec un réfuteur (proposition de la grille)**.
  - Lemme : un réfuteur dont la devinette tient dans l'entrée remplace la hiérarchie retardée dans le maillon de C-427.
  - Test : compter la taille de la devinette. Si elle doit contenir un circuit entier, le lemme tombe.
- **Candidat T32 (compte exact)** : voir le blocage 9, avec la même hypothèse H_c.
- **Barrières** : F1 est à instruire. À spécifier : l'énoncé relativisé, et l'accès du réfuteur à l'oracle.

### 5. Certificat qui paie les recouvrements

[Fiche](../../fiches/2026-11-29-blocage-certificat-qui-paie-les-recouvrements.md). Ce qui manque : un degré d fixé tel que le résidu Q_d soit strictement inférieur à un pour toute formule sans solution du cercle.

- **Corrections de la version 1** : la formule de convolution de Selberg et le crible Λ² sont deux objets distincts. Aucune limite de parité n'a été transportée au certificat (critique de GPT). La version 1 annonçait cette limite comme un échec d'avance.
- **Candidat T13 (identité de degré contrôlé)**.
  - Lemme : modulo les relations propres aux paquets disjoints (famille 378), l'indicatrice de la réunion des r règles enfreintes a un représentant de degré au plus d, indépendant de r.
  - Test : sans relation, ce représentant est 1 − ∏(1 − x_i), de degré r. Calculer le degré obtenu avec les relations sur les formules tirées au hasard de 8 à 18 lampes. La fiche observe déjà un degré qui monte de 2 à 4 ; s'il suit r, le lemme tombe.
- **Candidat T16 (certificat dual d'une autre nature)**.
  - Lemme : un certificat de degré fixé dont le coût ne dépend pas du nombre de règles enfreintes ensemble.
  - Test (proposition de la grille) : chercher la plus petite paire de formules qui ont les mêmes comptes d'ordre k, l'une satisfaisable, l'autre non. Si une telle paire existe à petite taille pour chaque k fixé, aucun certificat qui ne lit que ces comptes ne marche.
- **Prévision, non un candidat** : sur les formules aléatoires expansives, l'expansion minore la largeur (T29 ; Ben-Sasson et Wigderson 2001). Les fausses solutions de Grigoriev 2001 et de Schoenebeck 2008, citées par la grille, laissent attendre la même montée pour les certificats de ce type.
- **Barrières** : hors du filtre F1 à F4, qui porte sur les bornes de circuits ; la question relève des bornes de complexité des preuves.

### 6. Indiscernables seulement sans noms

[Fiche](../../fiches/2026-11-29-blocage-indiscernables-seulement-sans-noms.md). Ce qui manque : deux entrées de verdicts opposés, confondues par une classe qui contienne les calculs en temps polynomial sur des entrées ordonnées. Par Immerman 1986 et Vardi 1982, c'est P ≠ NP lui-même (fiche).

- **Corrections de la version 1** : l'inférence sur l'ordre était inversée. Le rang sur 𝔽₂ se calcule en temps polynomial, et sa valeur ne change pas quand on permute lignes et colonnes. Sur des structures ordonnées, la logique de point fixe l'exprime. Ce qui peut disparaître avec l'ordre, c'est l'indiscernabilité d'une paire dans une logique donnée (critique de GPT). La phrase « toute ombre calculable en temps polynomial perd son pouvoir dès qu'un ordre est donné » est retirée.
- **Ce que dit T25** : les systèmes de parités sont affines, donc Gauss les résout. Un lemme d'indiscernabilité doit viser une classe qui ne contient pas l'élimination de Gauss.
- **Candidat : une paire contre une logique sans ordre nommée**.
  - Lemme : une paire de systèmes de parités sur un graphe expanseur, l'un résoluble et l'autre non, que la logique L ne distingue pas avec k variables. L est à nommer : comptage, rang sur un corps de caractéristique différente de 2, calcul sans choix (pistes de la fiche).
  - Tests : si L contient le rang sur 𝔽₂, la paire est distinguée par Gauss et le lemme tombe d'emblée. Mesurer aussi la largeur de réfutation des grilles signées avec les programmes du cycle 80 (grille).
- **Limite honnête** : un tel lemme décrit ce que la symétrie seule peut porter. Il ne donne rien pour les calculs ordonnés sans un transfert vers des procédés quelconques, que la fiche nomme comme ingrédient manquant.
- **Barrières** : sans objet pour les logiques sans ordre ; à instruire pour tout transfert vers des procédés ordonnés.

### 7. Partie multilinéaire

[Fiche](../../fiches/2026-11-29-blocage-partie-multilineaire.md). Ce qui manque : une borne superpolynomiale, pour des circuits arithmétiques généraux, valable pour tout polynôme qui coïncide avec la cible sur {0,1}ⁿ.

- **Correction de la version 1** : la « correspondance exacte » est retirée. Dans B = K[x₁, …, xₙ]/(x_i² − x_i), produit de 2ⁿ copies de K, tout idéal est engendré par un idempotent, donc I² = I. L'absence de dérivation, commune avec ℤ, ne signale pas le même ingrédient manquant : dans ℤ, les puissances (p^m) distinguent tous les ordres. Dans l'anneau ambiant, modulo les puissances de J = (x_i² − x_i), les jets existent, mais x et x² calculent la même fonction alors que x² − x est dans J sans être dans J² (critique de GPT, § 4 ; calcul refait par la direction).
- **Un choix à faire d'abord** : la « partie multilinéaire » formelle (la somme des monômes déjà multilinéaires) dépend du représentant. Le représentant multilinéaire après réduction booléenne, lui, ne dépend que de la fonction. Le carnet doit dire laquelle des deux il lit.
- **Candidat T34 avec T7 (programme)**. Il faudrait, dans l'ordre :
  - L1 : un relèvement Φ des circuits vers un épaississement, par exemple K[x]/J^m ;
  - L2 : ou bien Φ(C) ne dépend que de la fonction calculée, ou bien une borne vaut pour **tous** les petits circuits qui représentent la même fonction ;
  - L3 : un coût de relèvement contrôlé porte par porte ;
  - L4 : un ordre obtenu qui distingue la cible au seuil voulu.
  - Remarque : si Φ(C) ne dépend que de la fonction, Φ passe au quotient B. L'information d'ordre ne peut alors pas venir des puissances d'idéaux de B, qui sont toutes égales. Seule la seconde branche de L2 garde une chance.
- **Candidat T4 (mesure invariante)**, première piste de la fiche.
  - Lemme : une mesure de complexité invariante modulo les x_i² − x_i, sous-additive porte par porte, et grande sur la cible.
- **Tests communs** :
  - x contre x² pour n = 1 : tout relèvement ou toute mesure candidate doit donner le même verdict aux deux circuits.
  - Retrouver d'abord les bornes fonctionnelles connues en profondeur 3 et 4 (Forbes, Kumar et Saptharishi 2016, fiche).
  - La bande intermédiaire de la fiche : corrections Σ(x_i² − x_i)·Q_i avec des Q_i limités en nombre, en support ou en degré.
- **Barrières** : un argument qui ne lit que les valeurs d'un prolongement de petit degré risque d'algébriser. F2 est à instruire : spécifier l'oracle, son prolongement, et le côté qui le reçoit.

### 8. Point d'appui qui grandit

[Fiche](../../fiches/2026-11-29-blocage-point-d-appui-qui-grandit.md). Ce qui manque : un entier t qui borne, à toute arité, la taille d'une affectation partielle qui fixe la valeur de tout polymorphisme plié et idempotent du couple (A, OU₅).

- **Corrections de la version 1** :
  - L'influence peut disparaître entièrement quand on identifie des entrées. Pour x ⊕ y sous la loi uniforme, chaque coordonnée a une influence 1, et pourtant x ⊕ x = 0 (critique de GPT).
  - Le phénomène touche aussi les fonctions de la classe visée. La parité à trois variables x ⊕ y ⊕ z est idempotente et pliée (calcul) ; identifier x et y donne z, et l'influence de la variable fusionnée tombe de 1 à 0. Qu'elle soit ou non un polymorphisme du cas nº 16 reste à tester.
  - « G10 échoue d'avance » est corrigé : la théorie structurelle ne passe pas aux promesses, mais la fermeture par mineurs reste disponible pour poser la question (T25).
- **Candidat T33 (reprise par Fourier)**, d'après le lemme 3.6 de Banakh et Michno 2026 cité par la grille.
  - Lemme : sous une loi μ fixée, tout polymorphisme plié et idempotent de (A, OU₅) garde une coordonnée d'influence au moins c après toute identification 2-à-1 de ses variables, avec c indépendant de l'arité. Il faut aussi contrôler la loi après identification, désormais portée par une diagonale.
  - Tests : chercher, dans les données des arités 5 à 9, des polymorphismes qui contiennent une composante de parité ; vérifier les hypothèses du lemme 3.6 sur le cas nº 16 ; refaire par un second code le décompte des 195 symétries non unates sur 1 046 (grille, non audité).
- **Candidat T27** : petites influences, donc comportement proche du gaussien par un principe d'invariance (Mossel, O'Donnell et Oleszkiewicz 2010, `[de mémoire]`), ou bien une grande influence qu'on décode. Lemme et test à écrire ; non instruit.
- **Barrières** : sans objet pour une classification de problèmes à promesse.

### 9. Témoin choisi par oracle

[Fiche](../../fiches/2026-11-29-blocage-temoin-choisi-par-oracle.md). Ce qui manque : une procédure déterministe en temps 2^O(n) qui donne les bits d'un même calcul acceptant pour chaque entrée positive. La fiche le dit : un calcul quelconque suffit, pourvu qu'il soit le même à chaque appel.

- **Corrections de la version 1** :
  - La grille et la version 1 demandaient « un certificat de minimalité ». C'est plus que ce que demande la fiche : il faut un choix **cohérent** d'un appel à l'autre, pas la preuve qu'aucun témoin plus petit n'existe.
  - GPT distingue trois conclusions : un minimum unique, le premier témoin dans un ordre fixé, un minimum certifié. Il faut en ajouter une quatrième, celle que la fiche demande : un choix cohérent. GPT demande aussi de chiffrer « la vérification de la minimalité » ; ce n'est pas exigé ici.
  - Le codage injectif (ancien G13, nouveau T20) ne répond à aucune de ces obligations ; il est retiré.
- **Candidat T31 (isolation)**.
  - Lemme : une famille de poids, calculable en temps 2^O(n) sans conseil, qui isole pour chaque entrée positive un unique calcul acceptant de poids minimal, dont on calcule les bits à la demande en temps 2^O(n).
  - Coûts à chiffrer : la construction uniforme des poids, leur représentation, l'élimination du conseil (Reinhardt et Allender 2000 en utilisent), la lecture des bits.
  - Tests : si le lemme donnait une descente jusqu'à E sans hypothèse, il ferait ce que CYC-0066 n'obtient qu'avec D₆, qui entraîne NP ≠ EXP ; le confronter à ce tableau. Vérifier aussi qu'il ne retombe pas sur le choix adresse par adresse de C-433, réfutée.
- **Candidat T32 (compte exact)**.
  - Lemme : l'hypothèse H_c du cycle 66 : une source dure à peu de calculs acceptants, dont le compte se certifie.
  - Test : C-433 montre qu'un choix sans compte exact donne des bits incohérents. Vérifier sur de petites sources que le compte certifié suffit à rendre le choix cohérent.
- **Barrières** : F1 à instruire. Un poids tiré une fois pour toutes est un conseil ; spécifier l'énoncé relativisé et l'accès à l'oracle.

### Les lignes communes de la grille, relues

- **Gauss sur les parités.** Un système affine résolu par Gauss (blocage 6), une porte de parité qui distingue deux lois (blocage 1) et une pseudo-distribution qui trompe une relaxation (blocage 5) touchent tous 𝔽₂. Mais ils appellent trois conclusions différentes : résoudre, distinguer, réfuter (critique de GPT). Pour faire de cette ligne un transfert commun, il faudrait une même proposition d'algèbre linéaire dont chaque blocage utilise la conclusion. Aucune n'est écrite.
- **Le comptage inductif** (T32) relie bien les blocages 4 et 9, par la même hypothèse H_c du cycle 66.
- **La reprise par Fourier** (T33) a un exemple publié au blocage 8 (Banakh et Michno). Aux blocages 1 et 3, la grille dit seulement qu'on cherche « le même genre de reprise » ; aucune étape L n'y est nommée.

## Le filtre des barrières, emploi par emploi

Les questions F1 à F4 sont celles du [filtre](barrieres-retournees.md) (§ 8). Pour F1, la question est : « si toutes les machines reçoivent le même oracle arbitraire, quelle étape cesse de valoir ? ». Une étape qui casse fait **passer** la barrière. La version 1 avait écrit « l'argument tient-il avec un oracle ? », de polarité opposée (critique de GPT).

### Ce que les fiches documentent

| Emploi | F1 · oracle | F2 · prolongement | F3 · propriété | F4 · portes locales |
|---|---|---|---|---|
| T17 dans IP = PSPACE | passe : oracle de Fortnow et Sipser 1988 | soumis : Aaronson et Wigderson 2009, théorème 3.7 | sans objet : égalité de classes | sans objet |
| T22 et T17 dans MA_EXP | passe : oracle de Buhrman, Fortnow et Thierauf 1998 | soumis : théorème 3.17 | passe selon Aaronson et Wigderson, par la diagonalisation | sans objet |
| T21 chez Williams | passe, affirmé par l'auteur pour cette preuve et ce modèle | passe, d'après un oracle non publié | inconnu : constructivité inévitable contre NEXP (Williams 2016) | sans objet |
| T19 et T20 pour la commutation | non analysé | non analysé | soumis : propriété P-naturelle (Arora et Barak 2007, exemple 22.5) | non analysé |
| T18 et T3 pour AC⁰[p] | non analysé | non analysé | la preuve n'est pas naturelle telle quelle, mais se naturalise par une propriété de rang (exemple 22.6) | non analysé |
| T18 pour la clique | non analysé | non analysé | non tranché : constructive, mais sans notion de fonction monotone aléatoire (exemple 22.7) | non analysé |
| T6 et T29 chez Dinur | passe en un sens fort selon Fortnow 1994, statut dépendant de la formalisation de l'accès | non analysé | sans objet : caractérisation de NP | sans objet |
| T4 et T5 pour les arbres algébriques | non analysé ; probablement sans objet selon la fiche | non analysé | non analysé | non analysé |
| T4 pour la largeur | non analysé | non analysé | non analysé | non analysé |
| VP ≠ VNP (annonce) | non analysé par les articles | non analysé | non analysé | non analysé |

Pour les autres sources (arithmétique, combinatoire, topologie, EDP, CSP), les fiches disent « sans objet » : l'énoncé n'est ni une borne inférieure ni une séparation de classes.

### Ce qu'il faut spécifier pour un emploi nouveau

- **F1** : l'énoncé relativisé, les machines qui accèdent à l'oracle, le mode d'accès (bande de requête, pointeurs), et le résultat connu avec oracle. Le statut d'une preuve vaut pour cette preuve et ce modèle, pas pour toute technique qui lui ressemble.
- **F2** : l'oracle A, son prolongement algébrique Ã, le côté qui reçoit Ã ; pour une inclusion, la forme C^A ⊆ D^Ã. L'emploi de polynômes de petit degré ne décide pas la question (critique de GPT ; Aaronson et Wigderson 2009).
- **F3** : une propriété des **tables de vérité**, avec le prédicat final (certificats et quantificateurs compris) ; sa constructivité en temps polynomial en 2ⁿ ; sa densité, au moins 2^(−O(n)) ; son utilité contre la classe visée ; l'hypothèse cryptographique dont dépend la conclusion (Razborov et Rudich 1997).
- **F4** : la fonction cible, le modèle enrichi, le nombre et l'arité des portes ajoutées, la borne supérieure connue dans ce modèle, et la raison pour laquelle la technique de minoration s'y étendrait. Une marche locale de vérificateur et une porte-oracle locale sont deux sens différents du mot « local ».

Sans ces données, la réponse est « à instruire ».

### Verdicts de la version 1 retirés

- G3 « risque d'algébriser » : l'emploi de polynômes ne décide pas F2.
- G6 et G12 « Fourier se calcule en temps polynomial, donc la propriété est constructive » : calculer des coefficients ne dit pas que le prédicat final est décidable dans ce budget.
- G9 « F2 échoue par construction » : vrai pour IP = PSPACE et MA_EXP, non analysé pour l'approximation sur 𝔽₃.
- G13 « F3 échoue » : la commutation est naturelle ; AC⁰[p] ne l'est pas telle quelle ; la clique n'est pas tranchée.
- G14 « non constructif, ce qui passerait N1 » : une preuve par compacité peut établir une propriété très facile à tester.
- G19 « les objets aléatoires sont la plupart des objets » : la fréquence des bons objets auxiliaires ne dit rien de la densité parmi les fonctions booléennes.
- G4 « F4 est la question propre à ce geste » : F4 se pose à une borne faible destinée à une magnification, pas à toute amplification.

## Ce que la grammaire ne dit pas

- **Lecture après coup.** La matrice décrit des preuves après lecture de leur solution. Elle ne mesure ni la probabilité de succès d'un geste, ni sa capacité à choisir un outil avant de connaître la preuve. L'[essai à l'aveugle](grammaire-essai-aveugle-proposition.md) proposé en est un premier test.
- **Biais du survivant.** On ne lit que des succès. Le nombre de fois où chaque geste a été tenté sans succès est inconnu.
- **Biais de sélection.** Le catalogue et la bibliothèque transversale ont choisi des cas qui racontent un transfert. La complexité y est surreprésentée.
- **Annonces.** Cinq gestes (T7, T23, T24, T30, T34) reposent surtout sur des annonces. La grille a été construite autour de l'une d'elles.
- **Sources secondaires.** Les fiches ont été écrites par des agents, souvent sur des manuels ou des recensions. Plusieurs points sont `[résumé seulement]` ou `[de mémoire]`. Cette révision n'a rouvert aucune source ; ses rappels hors fiches sont de mémoire.
- **Jugement d'un seul réviseur.** Le découpage en 34 gestes, les marques ● et ○, et les branches sont les miens. Un autre réviseur aurait pu fondre T6 et T7, ou T26 et T27.
- **Gestes du code de Riemann non repris.** Les gestes 8 (perturbation premier par premier), 10 (rendre l'objet fini et entier) et 13 (deux seuils) du plan du navire n'ont pas d'entrée.
- **Aucune proximité.** Rien ici ne dit qu'un geste, ou un blocage, est plus proche de P contre NP qu'un autre.

## Corrections à reporter dans d'autres pièces

Relevées pendant la révision ; aucune n'a été faite ici.

- **Fiche Kneser** : « aucune borne pour les graphes sans cycle de longueur quatre » est littéralement faux (C₅ donne χ ≥ 3). Écrire « bornes faibles », d'après Matoušek et Ziegler 2002, § 4.
- **Fiche Poincaré** : « la longueur réduite et le volume réduit, monotones » ; la quantité monotone est le volume réduit (étape 3 de la même fiche). La condition « un flot dont les points fixes sont les formes cibles », en `[Inférence]` dans la fiche, n'est pas nécessaire à la preuve par extinction.
- **Fiche CSP** : « seule la correspondance … survit (théorème 2.20) » va plus loin que Krokhin et Opršal 2022 ; les critères bâtis sur la fermeture par mineurs survivent aussi.
- **Grille des blocages** : « que Mahaney rend incompatibles » (blocage 2) et « un certificat de minimalité » (blocage 9) sont trop forts ; voir plus haut.

## Ce que le carnet savait déjà

### Requêtes de la version 1 (rappel)

Par les mots : « geste transformation », « fabriquer outil manque autre monde », « puissance tensorielle perte limite », « grammaire des transformations ». Par le sens : fabriquer l'outil qui manque ; mesurer une ombre plus simple ; effacer une perte par les puissances ; reprouver un cas facile pour le transporter. Le détail est dans la [sauvegarde de la version 1](../../.sauvegardes/2026-12-03-grammaire-avant-critique.md).

### Requêtes de la révision

Par les mots (`memoire.py mots`) :

- « involution somme signée annulation appariement » : le blocage de la somme signée, la famille 306.
- « isolation poids aléatoires témoin unique » : aucune fiche avec tous les mots ; en tête, la veille sur le lemme d'isolation de Calabro et coauteurs.
- « certificat dual Farkas coupe » : aucune fiche avec tous les mots ; en tête, la famille 380 et [prouver une absence](../../fiches/2026-11-29-prouver-une-absence.md).
- « variables auxiliaires projection Tseitin » : la fiche sur pequalnp, circuits, coupures et parités.

Par le sens (`mots_sens.py`, k = 10) :

1. « Comment annuler une somme signée par une involution qui change le signe ? » : le blocage de la somme signée (« Ce qui débloquerait ») en tête, puis les familles 248, 097, 306, 127, 202, le concept « Compter les solutions ».
2. « Comment isoler une solution unique par des poids aléatoires ? » : la veille Calabro et coauteurs en tête, puis les familles 153, 221, 235, et la fiche Weil II.
3. « Un idéal égal à son carré empêche-t-il une multiplicité sur le cube booléen ? » : la fiche sensibilité, les familles 159, 200, 139, 020 ; le blocage de la partie multilinéaire seulement au dixième rang.
4. « Comment une preuve d'impossibilité se certifie par une solution duale ? » : prouver une absence en tête, puis le panorama, Navier–Stokes, la veille Calabro, le concept « Contrôler un témoin ou une preuve ».

État de l'index par le sens : manifeste du 3 décembre à 19 h 36, antérieur à la dernière fiche modifiée (le blocage de la partie multilinéaire, 19 h 58). L'index n'a pas été reconstruit pour cette révision.

### Pièces lues

- Les sections « Ce qui a débloqué » et les statuts des 26 fiches de résolution ; « Ce qui avait échoué avant » pour Tate (Matchett) ; les passages utiles des fiches CSP, Poincaré et Kneser.
- Les 9 fiches de blocage (questions, ce qui manquait, ce qui débloquerait, bilans de CYC-0066 et CYC-0067), dont la suite du 3 décembre de la fiche de la partie multilinéaire.
- La [grille](schema-transportable/GRILLE.md) ; le [filtre des barrières](barrieres-retournees.md), § 8 ; le [plan du navire](riemann-lean-plan-du-navire.md), § 6.
- La [veille sur le lemme d'isolation](../../fiches/veille-cikp-2008/README.md) et [prouver une absence](../../fiches/2026-11-29-prouver-une-absence.md) (questions et réponses, début du catalogue).
- La version 1 et la [critique de GPT](grammaire-critique-gpt.md) en entier.

### Ce que le carnet savait

- Le blocage 3 nommait déjà l'involution comme première piste. Le catalogue « prouver une absence » nommait le certificat dual. La veille de 2008 décrivait l'isolation avec son coût. La grille nommait le comptage inductif. Ces quatre gestes « manquants » étaient donc dans le carnet, hors des fiches de résolution.
- La fiche de la partie multilinéaire avait déjà reçu, le 3 décembre, le calcul I² = I et le critère de réouverture.
- Le filtre des barrières (§ 8) avait la bonne polarité pour F1 ; la version 1 l'avait inversée dans sa légende.

## Révision du 3 décembre 2026

Instruction des objections de la [critique de GPT](grammaire-critique-gpt.md), une par une. A : acceptée ; P : acceptée en partie ; R : rejetée. Bilan : **37 acceptées, 6 en partie, 1 rejetée** sur 44.

| Nº | Objection | Verdict | Raison |
|---|---|---|---|
| 1 | Blocage 7 : la « correspondance exacte » ne tient pas (I² = I) | A | Calcul juste, refait par la direction ; correspondance retirée |
| 2 | Un geste reçoit la force de la preuve entière | A | Exemples vérifiés : Huang, AC⁰[p], blocage 9 |
| 3 | Kakeya : ensemble trop petit, échec réel mal expliqué | A | La fiche dit « si \|K\| est inférieur… » ; l'explication réelle de la version 1 n'est pas dans la fiche |
| 4 | *Cap set* : rang matriciel, non rang de tranche ; deux entrées | P | Attribution corrigée ; une seule entrée (T3), car hypothèse et conclusion sont les mêmes |
| 5 | Puissances : positivité non nécessaire ; multiplicativité à prouver | A | log C_k = o(k) suffit (calcul) |
| 6 | IP et MA_EXP : hypothèse PP ⊂ P/poly omise | A | La fiche MA_EXP la donne |
| 7 | G17 : MA_EXP n'utilise pas d'algorithme rapide | A | Découpé en T21 et T22 |
| 8 | Parité hors de AC⁰[p] exige p ≠ 2 | A | Sur 𝔽₂, la parité est de degré 1 |
| 9 | Weil II : la monodromie p-adique est un théorème antérieur | A | La fiche dit « reposent sur », avec André, Mebkhout et Kedlaya |
| 10 | « Irréductible, donc pur » efface le poids | A | La fiche dit « irréductible pur » ; une torsion change le poids |
| 11 | Tate : groupe additif des adèles, groupe multiplicatif des idèles | A | Conforme à la fiche (théorème 4.2.1, intégrale sur les idèles) |
| 12 | Tate : ce qui manquait à Matchett n'est pas documenté | R | La fiche cite Tate (p. 1.01) : Matchett suivait Hecke pour l'équation fonctionnelle. GPT n'avait reçu que les sections « Ce qui a débloqué » |
| 13 | Polymorphismes ≠ symétries (non inversibles) | A | Définition A^r → A ; T25 reformulé |
| 14 | Zhuk n'a pas de branche pseudo-aléatoire | A | Retiré de T27 |
| 15 | « Seul le théorème 2.20 survit » est trop fort | A | La fermeture par mineurs et les critères bâtis dessus restent |
| 16 | Sensibilité : signes voulus, entrelacement sans positivité | A | Retiré de T12 ; T13 parle d'annulation exacte |
| 17 | Poincaré : les trois conditions ne sont ni communes ni nécessaires au premier exemple | P | Points fixes et incrément : accepté. « Ni nécessaires au premier » : rejeté, le volume réduit monotone et la classification des κ-solutions sont des ingrédients de la preuve de Poincaré (fiche, étapes 3 et suivantes) |
| 18 | Navier–Stokes : l'équation moyennée de Tao n'est pas un contre-modèle de la construction | A | Requalifiée en limite d'une stratégie de régularité |
| 19 | Phases quadratiques et parité du crible ne sont pas des contre-modèles des gestes | A | Retirés de T15 ; parité limitée au crible dans T13 |
| 20 | Graphes sans C₄ : « aucune borne » est faux | A | C₅ donne χ ≥ 3 ; l'erreur vient de la fiche Kneser |
| 21 | Riemann : deux lectures d'une preuve ne sont pas deux sources ; la chaîne seule s'arrête à 2/3 ; annonces à séparer | A | Une source ; corpus séparé |
| 22 | Critère : hypothèse, conclusion, exemple où l'une manque | A | Appliqué partout |
| 23 | G1 et G7 : annotation du transfert ; le *cap set* ne garde pas de squelette | A | T33 et T34 restreints |
| 24 | G3, G6, G8 : quatre gestes ; l'« ombre » comme simple annotation | P | Découpage accepté ; T4 gardé comme geste, avec sens et paramètres exigés, car il a son hypothèse et son échec propres |
| 25 | G4, G5, G16 : réparation, perte, terminaison ; rembourrage à part | A | T6 à T11 |
| 26 | G9 et G13 : prolongement, approximation, restriction, codage | A | T17 à T20 |
| 27 | G10, G11, G12, G15, G18 : entrées distinctes | A | T12 à T15, T25, T27 |
| 28 | G2, G17, G19 : découpages | A | T23, T24, T21, T22, T29 à T31 |
| 29 | Décomptes faux ; branches des problèmes et des outils | A | Recompté : 7, 2 et 2 ○ ; colonnes séparées |
| 30 | Quatre gestes manquants | A | T5, T14, T16, T31 ; trois étaient déjà dans le carnet hors des résolutions |
| 31 | Blocage 1 : écrire la loi, le test et l'avantage | A | Exemple de parité vérifié |
| 32 | Blocage 2 : Mahaney n'est pas une incompatibilité absolue | A | Énoncé corrigé |
| 33 | Blocage 3 : deux mesures, termes croisés, facteur 267 | P | Mesures et termes croisés : accepté. Prémisse « la somme dépasse le seuil d'un facteur 267 » : rejetée, 267 et 325 rapportent les bornes d'un encadrement, pas la valeur. L'erreur vient de la version 1 |
| 34 | Blocage 4 : intervalles faciles, budget de la devinette, réfuteur et oracle | A | Repris tel quel |
| 35 | Blocage 5 : l'identité exacte peut coûter le degré r | A | Calcul juste |
| 36 | Blocage 6 : inférence sur l'ordre inversée | A | Le rang sur 𝔽₂ est polynomial et invariant |
| 37 | Blocage 8 : l'influence disparaît par identification | A | Vérifié, et renforcé : la parité à trois variables est idempotente et pliée |
| 38 | Blocage 9 : trois conclusions ; chiffrer la vérification de la minimalité | P | Les trois conclusions : accepté. La minimalité n'est pas demandée : la fiche demande un choix cohérent |
| 39 | Lignes communes : résoudre, distinguer, réfuter | A | Relues |
| 40 | F1 : polarités opposées ; statut de Williams propre à une preuve | P | Légende inversée : accepté. Les verdicts de la version 1 pour IP = PSPACE et MA_EXP étaient pourtant conformes au filtre § 8 |
| 41 | F2 : le petit degré ne décide pas l'algébrisation | A | Verdict G9 retiré |
| 42 | F3 : quatre verdicts à corriger | A | Retirés |
| 43 | F4 : deux sens de « local » | A | Verdict G4 retiré |
| 44 | La matrice est lue après coup ; la grille dépend de Riemann | A | Écrit dans les limites ; essai à l'aveugle proposé |

### Les trois désaccords qui comptent

1. **Matchett (nº 12).** La fiche Tate documente la tentative de Matchett par une citation de Tate lui-même. GPT ne l'a pas vue, faute d'avoir reçu cette section.
2. **Le facteur 267 (nº 33).** C'est une erreur de la version 1, que GPT a reprise. La valeur de la somme signée est inconnue ; 267 mesure la largeur de notre ignorance.
3. **Poincaré (nº 17) et l'ombre (nº 24).** GPT va trop loin dans les deux cas : la quantité monotone et la classification des singularités sont nécessaires à Poincaré, et la mesure intermédiaire a son propre critère d'échec.

## Sources

Fiches de résolution (26) :

- [*cap set*](../../fiches/2026-11-29-resolution-cap-set-par-le-rang.md) ;
- [Kakeya](../../fiches/2026-11-29-resolution-kakeya-sur-les-corps-finis.md) ;
- [sensibilité](../../fiches/2026-11-29-resolution-sensibilite-par-le-spectre.md) ;
- [ETH](../../fiches/2026-11-29-resolution-eth-par-deformation-et-interpolation.md) ;
- [VP ≠ VNP](../../fiches/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique.md) ;
- [IP = PSPACE](../../fiches/2026-12-01-resolution-ip-pspace-par-l-arithmetisation.md) ;
- [MA_EXP](../../fiches/2026-12-01-resolution-maexp-hors-de-ppoly.md) ;
- [Williams](../../fiches/2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md) ;
- [Navier–Stokes](../../fiches/2026-12-01-resolution-navier-stokes-explosion-avec-force-lisse.md) ;
- [Riemann](../../fiches/2026-12-01-resolution-riemann-par-releves-theta-iteres.md) ;
- [Stepanov–Bombieri](../../fiches/2026-12-03-resolution-stepanov-bombieri.md) ;
- [Deligne](../../fiches/2026-12-03-resolution-deligne-weil-i.md) ;
- [Weil II](../../fiches/2026-12-03-resolution-weil-ii-par-la-transformation-de-fourier.md) ;
- [Tate](../../fiches/2026-12-03-resolution-these-de-tate.md) ;
- [nombres premiers](../../fiches/2026-12-03-resolution-nombres-premiers-sans-zeros.md) ;
- [Furstenberg](../../fiches/2026-12-03-resolution-szemeredi-par-la-recurrence-multiple.md) ;
- [Gowers](../../fiches/2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers.md) ;
- [Kneser](../../fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md) ;
- [Poincaré](../../fiches/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie.md) ;
- [CSP](../../fiches/2026-12-03-resolution-dichotomie-csp-par-l-algebre-universelle.md) ;
- [arbres algébriques](../../fiches/2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes.md) ;
- [clique monotone](../../fiches/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation.md) ;
- [commutation](../../fiches/2026-12-03-resolution-lemme-de-commutation-par-codage.md) ;
- [AC⁰[p]](../../fiches/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md) ;
- [PCP](../../fiches/2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md) ;
- [largeur](../../fiches/2026-12-03-resolution-taille-par-la-largeur-en-resolution.md).

Fiches de blocage (9) : [longueur 49](../../fiches/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md) ; [magnification](../../fiches/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification.md) ; [somme signée](../../fiches/2026-11-28-blocage-somme-signee-sans-annulation.md) ; [toute longueur](../../fiches/2026-11-29-blocage-borne-a-toute-longueur.md) ; [recouvrements](../../fiches/2026-11-29-blocage-certificat-qui-paie-les-recouvrements.md) ; [indiscernables](../../fiches/2026-11-29-blocage-indiscernables-seulement-sans-noms.md) ; [partie multilinéaire](../../fiches/2026-11-29-blocage-partie-multilineaire.md) ; [point d'appui](../../fiches/2026-11-29-blocage-point-d-appui-qui-grandit.md) ; [témoin par oracle](../../fiches/2026-11-29-blocage-temoin-choisi-par-oracle.md).

Fiches de méthode, lectures dérivées non comptées : [polynomiale](../../fiches/2026-11-29-methode-polynomiale.md) ; [vérification locale](../../fiches/2026-12-01-methode-verification-locale.md) ; [magnification](../../fiches/2026-12-01-methode-magnification.md) ; [géométrie de la complexité](../../fiches/2026-12-01-methode-geometrie-de-la-complexite.md).

Autres fiches : [prouver une absence](../../fiches/2026-11-29-prouver-une-absence.md) ; [veille sur le lemme d'isolation](../../fiches/veille-cikp-2008/README.md).

Dossiers du laboratoire : [critique de GPT](grammaire-critique-gpt.md) ; [plan du navire](riemann-lean-plan-du-navire.md) ; [catalogue des preuves transportables](schema-transportable/jets/00-catalogue-preuves-transportables.md) ; [grille des neuf blocages](schema-transportable/GRILLE.md) ; [barrières retournées](barrieres-retournees.md) ; [proposition d'essai à l'aveugle](grammaire-essai-aveugle-proposition.md).

Travaux externes : ils sont nommés à travers les fiches qui les citent, ou de mémoire quand c'est marqué. Aucun n'a été relu pour cette révision. Ceux qui manquaient à la bibliographie maîtresse sont proposés, notices de mémoire à contrôler, dans `memoire/bibliographie-a-integrer/2026-12-03-grammaire-v2.csv`.

## Mots proposés pour le vocabulaire des familles

Proposition, sans modification de [familles-methodes.md](../../memoire/familles-methodes.md) :

- **multiplicité** (sous « construction ») : accumuler un ordre d'annulation par composition (T7). Le blocage 7 montre une limite : I^m = I dans l'algèbre du cube.
- **tensorisation** (sous « compacité et limite ») : effacer une perte sous-exponentielle par les puissances (T9).
- **mesure intermédiaire** (sous « réduction ») : une inégalité universelle relie la mesure visée à une mesure plus simple (T4).
- **encadrement d'un rang** (sous « algébrisation ») : minorer et majorer le même rang (T3).
- **problème inverse** (sous « construction ») : choisir la solution et lire la donnée (T23).
- **positivité** (sous « invariants ») : rendre les termes de même signe (T12).
- **involution** (sous « combinatoire ») : apparier les termes de signes opposés (T14).
- **certificat dual** (sous « contradiction ») : prouver une impossibilité par un objet du dual (T16).
- **isolation** (sous « probabilités ») : rendre une solution unique par perturbation (T31).
- **variables auxiliaires** (sous « réduction ») : payer en variables pour gagner en degré (T5).
- **transport d'étape** (sous « transformation ») : reprouver une étape nommée avec un autre outil (T33).
