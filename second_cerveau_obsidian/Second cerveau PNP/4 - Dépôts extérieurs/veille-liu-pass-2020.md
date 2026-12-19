---
aliases:
  - "La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/veille-liu-pass-2020/README.md"
---

# La difficulté moyenne de mesurer une description courte équivaut-elle à l’existence de fonctions à sens unique ?

Statut — Veille bibliographique sur un théorème publié à FOCS 2020. Énoncé vérifié dans la révision 2 du 24 septembre 2020. Comparaison avec Gap-MCSP ci-dessous.  
Relevé — 2026-11-28  
Mots-clés — Liu, Pass, Kolmogorov, programme minimal, temps borné, fonction à sens unique, OWF, préimage, chaîne uniforme, difficulté moyenne, approximation additive, taille minimale d’un circuit, MCSP, réduction, probabilités, loi des images  
Concepts — meta, compression, modele, transfert, borne
Repasse — 2026-11-29, Claude (agent de repasse 2) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Si personne ne sait calculer efficacement, pour une chaîne de bits tirée au hasard, la longueur de sa plus courte description exécutable en temps borné, peut-on en tirer une fonction facile à calculer mais difficile à inverser ?** Oui, et réciproquement : pour un budget de temps polynomial au moins égal à $(1+\varepsilon)$ fois la longueur, avec $\varepsilon>0$ constant, l’existence d’une telle fonction équivaut à la difficulté en moyenne de ce calcul sur les chaînes uniformes. Dans un sens, on construit une fonction qui exécute un préfixe de son entrée comme programme et rend sa longueur avec la sortie ; un inverseur trop fiable permettrait de retrouver la plus courte description. Dans l’autre, un générateur pseudo-aléatoire qui conserve assez d’entropie sous conditionnement rendrait distinguable toute heuristique trop précise.

**Dans quel sens va l’équivalence avec une fonction à sens unique ?** Une telle fonction entraîne une difficulté moyenne, même pour l’approximation. Réciproquement, une difficulté moyenne du calcul exact pour un seul polynôme de temps suffit à construire une fonction à sens unique. Le théorème établit les deux implications. L’existence d’une telle fonction reste une hypothèse.

**Peut-on en déduire une borne pour la taille minimale d’un circuit ou pour un séparateur de Gap-MCSP ?** Un programme produit toute la chaîne. Le circuit représenté par une table calcule un bit à l’adresse demandée. Les simulations changent l’unité de coût et le temps disponible. Il manque aussi un argument sur la distribution et sur le modèle du séparateur. [Version publiable](../../../fiches/veille-liu-pass-2020/PUBLICABLE.md)

## En mots simples

On se demande s’il est difficile, en moyenne sur des chaînes tirées au hasard, de calculer la longueur de la plus courte description qui les produit en un temps fixé. On veut relier cette difficulté à l’existence d’une fonction facile à calculer mais difficile à inverser. Dans un sens, on fabrique une fonction qui exécute le début de son entrée comme un programme : savoir l’inverser permettrait de retrouver les descriptions courtes. Dans l’autre, un générateur dont les sorties semblent aléatoires mettrait en défaut toute méthode d’estimation trop précise. Les deux difficultés sont donc équivalentes, mais le passage à la taille minimale d’un circuit qui calcule une table reste à faire.

## Ce qui a débloqué

- **Familles** — réduction, probabilités
- **Sphère de départ** — information (complexité de Kolmogorov en temps borné, sur des chaînes uniformes)
- **Transformation** — lire l’estimation de $K^t$ sur des chaînes uniformes comme l’inversion d’une fonction dont l’entrée spécifie une longueur $\ell$ et une chaîne, qui exécute les $\ell$ premiers bits comme programme et rend $\ell$ avec la sortie [Théorème 4.1, p. 10].
- **Sphère d’accueil** — complexité et algorithmes (fonctions à sens unique, générateurs pseudo-aléatoires)
- **Outil** — un comptage qui relie la loi des sorties à l’uniforme, puis l’amplification de Yao d’une fonction faiblement à sens unique [Théorème 2.3, p. 8] ; dans l’autre sens, un générateur pseudo-aléatoire qui conserve assez d’entropie sous un conditionnement [§ 5.1, p. 11–13]. — ancrage : « Un comptage relie ici la loi des sorties à l’uniforme. Cela donne une fonction faiblement à sens unique, puis l’amplification de Yao donne la sécurité à succès d’inversion négligeable. »
- **Hypothèse qui rend l’outil applicable** — $\varepsilon>0$ constant et $t$ polynôme avec $t(n)\ge(1+\varepsilon)n$ pour l’équivalence ; difficulté moyenne sur l’entrée uniforme, avec un même polynôme $p$ pour toutes les heuristiques PPT, chacune à partir de son propre seuil $n_0$. — ancrage : « Oui, et réciproquement : pour un budget de temps polynomial au moins égal à $(1+\varepsilon)$ fois la longueur, avec $\varepsilon>0$ constant, l’existence d’une telle fonction équivaut à la difficulté en moyenne de ce calcul sur les chaînes uniformes. »
- **Forme d’obstacle levé** — il fallait tirer un objet difficile à inverser d’une difficulté en moyenne sur des chaînes au hasard, alors que la loi des images d’une telle fonction peut être très éloignée de l’uniforme ; un comptage relie les deux lois. — ancrage : « Sur une chaîne $x$, un inverseur trop fiable permettrait d’essayer les couples $(\ell,x)$ et de retenir le plus petit $\ell$ pour lequel on vérifie une préimage. Un comptage relie ici la loi des sorties à l’uniforme. »
- **Ce que l’outil ne donne pas** — le transfert de difficulté à Gap-MCSP ou à la taille minimale d’un circuit : les simulations entre programme et circuit fournissent seulement des majorations de taille.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les deux expériences aléatoires

Fixons la machine universelle $U$ du § 2.2. Une description binaire $\pi$ code une machine et sa donnée. Sur $|x|=n$, $K^t(x)=\min\{|\pi|\mid U(\pi,1^{t(n)})=x\}$. Le budget $t$ borne l’exécution décrite. L’heuristique $H$ qui estime ce minimum dispose de son propre temps polynomial. Écrire directement $x$ dans la description donne $K^t(x)\le n+c$ pour une constante de cette machine. [Définition de $K^t$ et fait 2.1, p. 8](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=9)

Pour une **fonction à sens unique**, $f$ est calculable en temps polynomial. On tire $X_n$ uniformément sur $\{0,1\}^n$ et on donne $(1^n,f(X_n))$ à l’inverseur $A$. Il réussit dès qu’il rend un $z$ tel que $f(z)=f(X_n)$. La loi de l’image peut être très éloignée de l’uniforme. Pour tout algorithme probabiliste polynomial (PPT) $A$ et tout polynôme positif $q$, sa probabilité de succès est inférieure à $1/q(n)$ à toutes les longueurs suffisamment grandes. Le seuil dépend de $A,q$. La probabilité inclut les tirages de $X_n$ et de $A$. [Définition 2.1, p. 7](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=8)

## Ce que quantifie le théorème 3.1

Fixons $\varepsilon>0$ constant et un polynôme $t(n)\ge(1+\varepsilon)n$. L’existence de fonctions à sens unique équivaut alors à l’énoncé suivant pour ce $t$.

$$
\exists p\text{ polynôme positif}\quad
\forall H\text{ PPT}\quad \exists n_0\quad \forall n\ge n_0,\qquad
\Pr_{X_n,R}\!\left[H(X_n;R)\ne K^t(X_n)\right]>\frac1{p(n)}.
$$

Ici $X_n$ est **l’entrée uniforme de $H$** et $R$ son hasard indépendant. Le même $p$ vaut pour toutes les heuristiques. Chacune peut avoir son propre seuil $n_0$. Dans une preuve de la réciproque, des échecs observés seulement sur une infinité de longueurs ou pour un seul algorithme ne suffisent pas à établir cette prémisse. [Définition 2.4, p. 8](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=9) · [Théorème 3.1, p. 9](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=10)

* **Des fonctions à sens unique vers $K^t$.** Pour tous $d,\varepsilon>0$ constants et tout polynôme $t$ admissible, il existe un $p$ tel que la même inégalité vaut pour l’événement $|H(X_n;R)-K^t(X_n)|>d\log_2 n$. La marge en bits est **bilatérale**. Le taux d’échec $1/p(n)$ est une autre grandeur. Le polynôme peut dépendre des paramètres fixés avant $H$. La preuve utilise un générateur pseudo-aléatoire qui, sous un conditionnement, conserve assez d’entropie. Une heuristique trop précise sur les chaînes uniformes permettrait de distinguer ses sorties. [Définition 2.5, p. 8](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=9) · [§ 5.1, p. 11–13](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=12)
* **De $K^t$ vers les fonctions à sens unique.** Il suffit qu’il existe deux polynômes positifs $t,p$ vérifiant la borne d’échec pour la **valeur exacte**. Cette direction vaut pour tout polynôme positif $t$. Les auteurs construisent une fonction dont l’entrée spécifie une longueur $\ell$ et une chaîne de bits. Elle exécute les $\ell$ premiers bits comme programme et rend $\ell$ avec la sortie. Sur une chaîne $x$, un inverseur trop fiable permettrait d’essayer les couples $(\ell,x)$ et de retenir le plus petit $\ell$ pour lequel on vérifie une préimage. Un comptage relie ici la loi des sorties à l’uniforme. Cela donne une fonction faiblement à sens unique, puis l’amplification de Yao donne la sécurité à succès d’inversion négligeable. [Théorème 4.1, p. 10](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=11) · [Théorème 2.3, p. 8](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=9)

## Du programme au circuit, quelles pertes ?

Prenons une table totale $x$ de longueur $N=2^k$. Fixons une base finie de portes d’arité au plus deux et un ordre des lignes. La taille $s$ d’un circuit pour cette table compte les portes qui, sur les $k$ bits d’adresse $i$, renvoient $x_i$. MCSP reçoit $(x,s)$ et décide si un tel circuit de taille au plus $s$ existe. [Kabanets et Cai, définition de MCSP, p. 1](https://www2.cs.sfu.ca/~kabanets/papers/mincircuit.pdf#page=1)

| Conversion élémentaire | Garantie obtenue | Perte à porter dans une réduction |
|---|---|---|
| Circuit de $s$ portes → programme qui produit $x$ | Coder les types des portes, les indices de leurs prédécesseurs, la sortie et $k$ demande $O((s+1)\log_2(s+k+2))$ bits. Un interprète évalue les $N$ adresses successivement. | Le codage paie les références aux prédécesseurs à chaque porte. Le temps polynomial en $N$ et $s$ de cette simulation peut dépasser le budget $t(N)$ fixé. |
| Programme de $\ell$ bits → circuit qui lit $x_i$ | On peut câbler la description, dérouler le calcul borné dans un circuit, puis sélectionner la sortie d’adresse $i$ parmi les $N$ bits. | La borne brute dépend de $\ell$, du temps de simulation et de $N$. La sélection seule se réalise avec $O(N)$ portes. Un petit $\ell$ ne garantit par cette construction aucune taille comparable à $\ell$. |

**Rapprochement privé.** Dans la fiche sur les portes non affines, la taille du circuit *intérieur* classe la table, tandis que le circuit *extérieur* lit ses $N$ bits et doit séparer les tailles $\le a$ des tailles $>b$. Pour transférer la difficulté de Liu et Pass, il faudrait montrer comment un bon séparateur pour les seuils visés donne une heuristique de $K^t$, avec des bornes sur la taille des requêtes, la précision, la loi des tables et leur fréquence d’erreur. Si le séparateur est une famille non uniforme, il faut aussi traiter son câblage comme conseil ou établir une hypothèse de sécurité adaptée. Un PPT uniforme n’a pas ce conseil. [[1 - Fiches de fond/27-gap-mcsp-portes-non-affines|Fiche sur les deux circuits]] · [Panorama de la métacomplexité](../../../laboratoire/02_LITERATURE/panorama-p-np/bornes.md#la-complexit%C3%A9-de-mesurer-la-complexit%C3%A9)

Un exemple montre le coût du changement de longueur. Compléter cinq bits uniformes par trois zéros produit une table de huit bits dont le suffixe vaut toujours $000$. Sous la loi uniforme sur les tables, cet événement a probabilité $1/8$. Une heuristique autorisée à se tromper sur cette tranche entière pourrait donc échouer à chaque requête produite. Pour déduire l’existence de fonctions à sens unique d’une difficulté sur des tables de longueurs $2^k$, il resterait à traiter les autres longueurs de l’entrée de $K^t$ et à prouver la borne d’échec demandée. **Les simulations fournissent des majorations de taille. L’équivalence de Liu et Pass laisse à prouver le transfert de difficulté à Gap-MCSP.**

## Autres questions

**Que doit calculer l’algorithme de Liu et Pass ?** Sur une chaîne de $n$ bits tirée uniformément, il doit donner la longueur du plus court programme qui la produit dans le temps $t(n)$. La réponse exacte est un nombre de bits. Le problème admet aussi une variante où l’on tolère un écart additif.

## Liaisons

- précise : [[1 - Fiches de fond/27-gap-mcsp-portes-non-affines|Un circuit qui distingue les tables faciles peut-il utiliser peu de portes non affines ?]] (distingue la difficulté moyenne de K^t, équivalente aux fonctions à sens unique, de la séparation des tailles de circuit : les conversions entre programme et circuit ne donnent que des majorations, et le transfert vers le séparateur de Gap-MCSP reste à établir, séparateur étudié dans)
- compare : [[4 - Dépôts extérieurs/veille-hirahara-2018|Quand une heuristique sur les tables uniformes permet-elle d’approcher la taille minimale d’un circuit ?]] (rapproche l'heuristique moyenne pour K^t que donne l'absence de fonction à sens unique de l'algorithme moyen sur les tables uniformes qui suffit à approcher la taille minimale d'un circuit, à deux écarts non comblés près (K^t contre taille de circuit, échec 1/p contre erreur bornée par table et abstentions limitées), dans)

## Liens Obsidian

- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/veille-liu-pass-2020/README.md`](../../../fiches/veille-liu-pass-2020/README.md)
