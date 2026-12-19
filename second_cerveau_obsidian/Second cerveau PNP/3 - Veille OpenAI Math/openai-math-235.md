---
aliases:
  - "Famille 235 · Seuil de satisfaisabilité du SAT aléatoire, fluctuations et calcul du seuil"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-235/README.md"
---

# Famille 235 · Seuil de satisfaisabilité du SAT aléatoire, fluctuations et calcul du seuil

Statut — Quatre prépublications, avec un transfert limité aux instances tirées selon une loi précise.  
Relevé — 2026-11-28  
Mots-clés — SAT aléatoire, densité de clauses, premier préfixe insatisfaisable, variance, réel calculable  
Concepts — modele, asymptotique, borne, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 38)

## Questions et réponses

**Quand on ajoute des clauses au hasard, la densité à laquelle la dernière solution disparaît finit-elle par se stabiliser ?** La concentration du rang de la première clause qui élimine toutes les solutions ne suffit pas à fixer la position du seuil. Une comparaison entre tailles fait converger le centre normalisé et donne les probabilités limites strictement de part et d’autre du seuil.

**Que quantifie le seuil $\alpha_k$ du SAT aléatoire à largeur fixée ?** Chaque clause tire $k\ge3$ variables distinctes et des signes équiprobables, indépendamment des autres clauses et avec remise entre clauses. À densité fixe $c$, la probabilité de satisfaisabilité tend vers un si $c<\alpha_k$ et vers zéro si $c>\alpha_k$. Le cas d’égalité reste ouvert dans cet énoncé.

**Sur quoi porte la probabilité de double allumage transférée au cycle 18 ?** Elle porte sur le tirage de la formule source. Le montage admet un double allumage exactement quand la formule tirée est satisfaisable. Deux formules particulières de même densité peuvent donc produire des verdicts opposés.

## En mots simples

Chaque nouvelle clause peut éliminer une partie des solutions restantes. Sur deux tirages de même taille, la dernière solution peut disparaître à des moments différents. Même si ces moments sont très proches en proportion, leur centre pourrait se déplacer quand le nombre de variables augmente. Comparer les centres à différentes tailles permet de montrer qu’ils se rapprochent d’une même densité.

## Ce qui a débloqué

- **Familles** — probabilités, compacité et limite
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Suivre le dernier préfixe satisfaisable plafonné, puis comparer son espérance d’une taille à l’autre.
- **Sphère d’accueil** — probabilités
- **Outil** — Comparer entre tailles l’espérance normalisée du dernier préfixe satisfaisable plafonné — ancrage : « Une comparaison entre tailles établit ensuite que \(\mathbb E[V_n]/n\) converge. »
- **Hypothèse qui rend l’outil applicable** — À largeur fixée, tirer indépendamment les clauses propres avec remise et des signes équiprobables — ancrage : « Chaque clause tire $k\ge3$ variables distinctes et des signes équiprobables, indépendamment des autres clauses et avec remise entre clauses. »
- **Forme d’obstacle levé** — Écarter une dérive du centre malgré le rétrécissement de la transition — ancrage : « La difficulté est qu’une transition peut devenir étroite tout en changeant de position avec \(n\). »
- **Ce que l’outil ne donne pas** — Le théorème de seuil laisse ouverte la probabilité de satisfaisabilité à la densité critique.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 à M4 et les passages de preuve qui y renvoient, dans la révision du dépôt citée ci-dessous.

Le tableau retient les appuis décisifs. La [liste complète des 26 travaux](../../../laboratoire/02_LITERATURE/openai-math-235-seuil-du-sat-aleatoire-travaux-anterieurs.md) précise l’emprunt et le manuscrit qui l’utilise.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| E. Abbe et A. Montanari, *On the concentration of the number of solutions of random satisfiability formulas* | 2014 | Comparaison de tailles suivant le principe de superadditivité approchée, adapté aux centres normalisés. (M1, réf. 1) | à verser |
| M. Bayati, D. Gamarnik et P. Tetali, *Combinatorial approach to the interpolation method and scaling limits in sparse random graphs* | 2013 | Interpolation par les variables forcées pour comparer une formule et deux blocs indépendants. (M1, réf. 3) | à verser |
| S. Boucheron, O. Bousquet, G. Lugosi et P. Massart, *Moment inequalities for functions of independent random variables* | 2005 | Inégalité de variance pour l’omission d’une coordonnée indépendante. (M1, réf. 4) | à verser |
| G. Carenini, *The Scaling Window of Random k-SAT* | 2026 | Comparaison quantitative entre une clause raccourcie et un bloc de clauses de largeur prescrite. (M1, réf. 6) | à verser |
| OpenAI, *Variance of the Random k-SAT Hitting Time* | 2026 | Cadre de l’omission d’une clause et des tests de retournement, repris pour trois littéraux. (M2, réf. 6) | [[3 - Veille OpenAI Math/openai-math-235\|Famille 235, M3]] |
| David B. Wilson, *On the critical exponents of random k-SAT* | 2002 | Séparation des quantiles pour la minoration de variance et la largeur de la fenêtre. (M2, réf. 7) | à verser |
| Dmitry Panchenko, *Structure of finite-RSB asymptotic Gibbs measures in the diluted spin glass models* | 2016 | Élimination des coordonnées communes hors racine dans la description de profondeur finie. (M4, réf. 26) | à verser |
| Michel Talagrand, *Mean Field Models for Spin Glasses. Volume I: Basic Examples* | 2011 | Convexité pour les facteurs littéraux positifs, vérifiée ici à trois littéraux. (M4, réf. 31) | à verser |

## Résultat

**Verdict — La famille permet de prédire la fréquence des doubles allumages dans le cycle 18 lorsque la formule source est tirée au hasard selon le modèle publié. Elle n’établit ni l’existence ni l’impossibilité d’un décideur polynomial correct sur toutes les entrées promises du cycle.**

## Ce que démontrent les quatre manuscrits

On ajoute des clauses une à une et on demande à quel moment la dernière affectation possible disparaît. Il y a \(n\) variables et chaque clause en utilise exactement \(k\) distinctes, choisies uniformément, avec des signes indépendants et équiprobables. Les clauses entières sont tirées indépendamment **avec remise** parmi \(2^k\binom nk\) possibilités. Après \(m\) tirages, la densité est \(m/n\). Si \(H_n\) désigne le rang de la première clause qui rend la formule insatisfaisable, alors la probabilité que les \(m\) premières clauses aient une solution vaut exactement \(P_n(m)=\Pr(H_n>m)\). Le temps \(H_n\) se compte en clauses ajoutées. [M1, p. 1 et p. 4, équation (2.1)] [M2, p. 1, définition de \(H_n\)]

**M1 · Où se trouve la transition ?** Pour tout entier \(k\ge3\) **fixé**, il existe un réel \(0<\alpha_k<\infty\) tel que, pour toute densité fixe \(c\ge0\),
\[
\lim_{n\to\infty}P_n(\lfloor cn\rfloor)=
\begin{cases}
1 & \text{si }0\le c<\alpha_k,\\
0 & \text{si }c>\alpha_k.
\end{cases}
\]
Le cas \(c=\alpha_k\) reste ouvert dans cet énoncé. La difficulté est qu’une transition peut devenir étroite tout en changeant de position avec \(n\). M1 borne d’abord par \(O_k(n^{1+2/k})\) la variance du **dernier préfixe satisfaisable plafonné**, \(V_n=\min(H_n-1,2^{k+1}n)\). Une comparaison entre tailles établit ensuite que \(\mathbb E[V_n]/n\) converge. Les constantes peuvent dépendre de \(k\). Le manuscrit attribue à Gaia Carenini la priorité pour l’existence du seuil et présente une autre preuve. [M1, p. 1, théorème 1.1, p. 2, §1.1, p. 9, proposition 3.3, et p. 16, preuve du théorème 1.1] [Publication M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Limiting-Satisfiability-Threshold-for-Every-Fixed-Clause-Size-September-25-2026/article.pdf)

**M3 · De combien le premier échec varie-t-il entre tirages ?** Pour chaque \(k\ge4\) fixé, \(\operatorname{Var}(H_n)=\Theta_k(n)\). À \(k=3\), M3 obtient une minoration \(c_3n\) pour \(n\) assez grand et une majoration \(C_3n\log(en)\) pour tout \(n\ge3\). La preuve majore la variance à partir du retard causé par l’omission d’une clause. Pour \(T_{n,B}=\min(H_n,\lfloor Bn\rfloor)\), les mêmes majorations valent pour tout \(B>0\) fixé, avec des constantes pouvant dépendre de \(B\). Pour la minoration linéaire après plafonnement, le théorème donne la condition **suffisante** \(B>\log 2/[-\log(1-2^{-k})]\). Un plafond précoce peut arrêter l’observation avant la transition. [M3, p. 1, théorème 1.1, et p. 2–3, explication de la borne] [Publication M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/article.pdf)

**M2 · Que devient le facteur logarithmique à trois littéraux ?** M2 le supprime. Pour le processus sans plafond, \(\operatorname{Var}(H_n)\le Cn\) pour tout \(n\ge3\) et \(\operatorname{Var}(H_n)\ge cn\) pour tout \(n\ge n_0\), avec des constantes absolues \(C,c>0\). La nouvelle majoration suit la disparition des affectations restantes à l’aide de tests par clauses de longueur deux. La minoration utilise la séparation des quantiles de Wilson. Pour tout \(0<\eta<1/2\) fixé, la chute de la probabilité de satisfaisabilité de \(1-\eta\) à \(\eta\) occupe donc \(\Theta_\eta(\sqrt n)\) clauses, soit \(\Theta_\eta(n^{-1/2})\) en densité. Les fluctuations sont contrôlées autour de \(\mathbb E[H_n]\). Bien que \(\mathbb E[H_n]/n\to\alpha_3\), les manuscrits ne bornent pas le décalage \(\mathbb E[H_n]-n\alpha_3\) à l’échelle \(\sqrt n\). [M2, p. 1, théorème 1.1, p. 2, et p. 9, corollaire 5.2] [M3, p. 17, équation (5.13)] [Publication M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/linear-variance-of-the-random-3-sat-hitting-time.pdf)

**M4 · Que calcule la machine ?** Une seule machine de Turing déterministe reçoit la précision en unaire \(1^r\), de longueur \(r\). Pour **tout** entier \(r\ge1\), elle termine et rend un rationnel \(q_r\) tel que \(\lvert q_r-\alpha_3\rvert\le2^{-r}\), sans oracle ni conseil. Elle énumère des bornes inférieures rationnelles convergeant vers \(\alpha_3\) et des certificats de bornes supérieures. Un certificat négatif à la densité rationnelle \(a\) garantit \(\alpha_3\le a\), et tout rationnel \(a>\alpha_3\) possède un tel certificat. Dès que l’intervalle certifié a une longueur au plus \(2^{1-r}\), son milieu donne la précision demandée. Cette règle dispense de connaître une vitesse de convergence en \(n\). Le temps d’exécution reste sans estimation d’efficacité. La valeur voisine de \(4{,}267\) est une prédiction antérieure rapportée par M4. [M4, p. 1, théorème 1.1, p. 2–3, lemme 2.1 et preuve, p. 45, lemme 9.1, et p. 46] [Publication M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/article.pdf)

## Faits du laboratoire et transfert

**Fait du cycle 18.** À partir de toute 3-CNF explicite \(F\), le laboratoire construit en temps polynomial une formule satisfaisable \(B(F)\) à deux sorties \(U,V\). Parmi ses modèles complets, chaque sortie vaut 1 une fois sur deux. Si \(F\) a \(s\) solutions, exactement \(s\) modèles de \(B(F)\) ont \(U=V=1\). Le résultat local est une équivalence conditionnelle. Un décideur uniforme de la coïncidence, correct sur **toutes** les entrées promises et polynomial en leur longueur encodée, existe si et seulement si \(P=NP\). [Énoncé du cycle 18](../../../laboratoire/01_PROBLEM/cycle-0018/spec.md) · [Construction et preuve des multiplicités](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Inférence de transfert.** Prenons pour source \(F\) les \(m\) premières clauses du processus aléatoire à trois littéraux. La construction locale donne alors l’identité exacte
\[
\Pr_F\!\left[B(F)\text{ admet un modèle avec }U=V=1\right]=P_n(m).
\]
La probabilité porte sur le **tirage de \(F\)**. M1 donne ainsi la proportion limite de montages admettant le double allumage, aux densités sources strictement de chaque côté de \(\alpha_3\). Les clauses de \(B(F)\), elles, sont liées par la construction des portes. Pour trancher la question du cycle 18, il faudrait décider, sur les clauses de chaque montage fourni, si le nombre de modèles dans la case \(11\) est positif. L’entrée \(1^r\) de M4 ne contient aucune de ces clauses. [M1, p. 1, théorème 1.1] [M4, p. 1, théorème 1.1] [Rapport du cycle 18](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0018.md)

**Contre-épreuve à densité identique.** Les deux formules du cycle 32 ont chacune six variables, douze clauses imposant le cercle et huit clauses supplémentaires, toutes à trois variables distinctes. Leur densité vaut donc \(20/6\) dans les deux cas. J’ai énuméré les \(64\) affectations à partir du tableau publié par le laboratoire. Sur les \(20\) mots autorisés par le cercle, les huit clauses supplémentaires excluent au total \(29\) mots comptés avec multiplicité. Les intersections par paires en redonnent \(10\). Une seule intersection triple change, et toutes les intersections d’ordre supérieur sont vides. Le compte final vaut \(20-29+10-1=0\) pour la première formule et \(20-29+10-0=1\) pour la seconde, avec `001001` comme unique solution. Cet exemple isole exactement ce que la densité laisse indéterminé sur une entrée donnée. Il ne mesure aucun temps de résolution. [Cycle 32, démonstration et témoins, §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md) · [Mémoire des réfutations, C-274](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md)

## Contrôles et portée

Les repères ci-dessus sont les numéros de **pages PDF**. J’ai confronté les quatre textes paginés aux originaux, avec lecture ciblée des énoncés, de leurs conditions et des passages de preuve cités. Les passages regardés en image à 200 dpi sont M1 p. 1, 2, 4 et 9, M2 p. 1, 2 et 9, M3 p. 1, 3 et 17, et M4 p. 1, 2, 3 et 45. La contre-lecture a porté sur le premier échec contre le dernier succès, la condition sur le plafond, le centre de la fenêtre et le sens des certificats de M4. L’énumération du cycle 32 est un recalcul local. Cette lecture par un seul agent laisse les démonstrations complètes sans audit indépendant.

L’index officiel `formalization.yaml` fourni ne recense aucune formalisation principale de M1 à M4. Le reçu Lean du cycle 18 consigne séparément une compilation réussie par le laboratoire pour le décompte des sorties et la porte finale. Sa portée s’arrête avant la réduction complète en 3-CNF. Aucune compilation Lean n’a été reproduite lors de cette lecture. [Périmètre et reçu Lean du cycle 18](../../../laboratoire/06_LEAN/CYC-0018/formalisation.md)

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Deux lampes à 50 % peuvent cacher tout 3-SAT dans leur coïncidence]] (applique la loi du SAT aléatoire au double allumage sous le tirage spécifié dans la comparaison avec)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-235/README.md`](../../../fiches/openai-math-235/README.md)
