---
aliases:
  - "Une preuve de borne résiste-t-elle à quelques portes-oracles locales ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/veille-barriere-localite/README.md"
---

# Une preuve de borne résiste-t-elle à quelques portes-oracles locales ?

Statut — Veille documentaire. Théorème publié vérifié sur l’édition ITCS. Comparaison avec le transfert conditionnel à longueur fixée de C-091, version 2.  
Relevé — 2026-11-28  
Mots-clés — barrière de localité, magnification, porte-oracle, petit circuit, arité, fan-in, adaptativité, MCSP, Gap-MCSP, formule à parités, produit scalaire, séparateur, lecteur, producteur  
Concepts — barriere, meta, borne, modele, transfert
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Comment repérer l’étape d’une preuve de borne qui cesse de fonctionner quand le circuit peut interroger quelques fils à la fois ?** On fixe ce que lisent les portes supplémentaires et leur coût, puis on compare la borne proposée avec un lecteur explicite pour la même promesse. Si ce lecteur entre dans le budget, l’étape à examiner est celle qui exige que ses tests soient réalisables par des portes ordinaires.

**Comment savoir si une technique de borne inférieure est trop générale pour MCSP ?** On introduit dans le lecteur des portes-oracles dont on connaît le nombre, l’arité et l’emplacement. Si la preuve exclut encore un lecteur de la taille d’une construction à oracles qui décide exactement la même promesse, son adaptation rencontre la barrière de localité.

**Quel circuit faut-il enrichir dans C-091 ?** Le séparateur reçoit la table et en décide la promesse. Les circuits qui produisent la fonction inscrite dans la table continuent à définir les ensembles OUI et NON. Ajouter des oracles à ces producteurs changerait aussi le problème. [Énoncé de CYC-0011](../../../laboratoire/01_PROBLEM/cycle-0011/spec.md)

## En mots simples

Pour montrer qu’un petit circuit ne suffit pas, on examine les tests qu’il peut effectuer. Une porte supplémentaire peut recevoir peu de fils alors que chacun résume beaucoup de bits. On construit un lecteur qui utilise ces portes et on compte ce qu’il dépense. S’il respecte le budget et réussit le test, une preuve qui l’exclurait doit utiliser une restriction du circuit ordinaire. Le calcul qui produit la table reste le même tout au long de la comparaison.

## Ce qui manquait

Pour appliquer la borne du produit scalaire à la promesse sur la taille des circuits, il faudrait un argument propre aux portes ordinaires. Le théorème 2 et la proposition 43 confrontent les deux modèles à la même arité. Aux seuils du carnet, C-090 porte sur les lecteurs ordinaires d’au plus $nN$ portes. Pour lui appliquer C-091 en présence d’oracles, il manquerait une simulation du lecteur du quotient par un circuit ordinaire dans ce budget. Voir la comparaison ci-dessous et [l’analyse à longueur fixée](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0061.md).

- Familles : construction, réduction · sphère de départ : complexité et algorithmes · sphère visée : complexité et algorithmes

## Ce que prouve l’article

Soit $C(f)$ la taille minimale d’un circuit booléen à portes binaires calculant $f$ sur une adresse de $n$ bits. Le théorème 2, point B1ᵒ, donne un lecteur sur $N=2^n$ bits. Il accepte si $C(f)\le 2^{n^{1/3}}$, rejette si $C(f)>2^{n^{2/3}}$ et dispose des deux réponses dans l’intervalle. Pour chaque constante $\varepsilon>0$, il existe une famille de formules de taille au plus $N^{1.01}$ aux grandes longueurs et un langage oracle commun aux appels et aux longueurs. La taille est le nombre d’occurrences de feuilles XOR, chacune pouvant calculer une parité de longueur arbitraire. Tous les oracles sont immédiatement au-dessus des feuilles. Chacun a au plus $N^\varepsilon$ entrées, et un chemin en rencontre au plus un. Au-dessus, seules interviennent des opérations ET et OU binaires en arbre. [Théorème 2, p. 70:8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.70/LIPIcs.ITCS.2020.70.pdf#page=8) · [Notation et définition 6, p. 70:11–12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.70/LIPIcs.ITCS.2020.70.pdf#page=11)

Le **nombre d’appels** se lit dans la construction du théorème 25, à laquelle renvoie la preuve de la proposition 43. Un code linéaire de longueur $bN$, avec $b$ constant, fournit $bN$ vérifications parallèles par un même oracle. Une empreinte de $O(\log |S|)$ bits distingue les tables de l’ensemble $S$ calculables au seuil inférieur. La liste des positions est fixée par longueur. L’oracle vérifie si une table de $S$ ayant cette empreinte produit le bit demandé à la position du code. L’unicité de la candidate justifie le ET final et donne même la décision exacte au seuil inférieur. Les requêtes, positions câblées comprises, ont $N^{o(1)}$ bits. La réalisation utilise un appel par chemin de donnée et $N^{1+o(1)}$ occurrences de feuilles. La famille est non uniforme, le coût d’une évaluation ordinaire du langage oracle n’entre pas dans ce décompte. [Théorème 25, p. 70:18–19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.70/LIPIcs.ITCS.2020.70.pdf#page=19) · [Preuve de la proposition 43, p. 70:29](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.70/LIPIcs.ITCS.2020.70.pdf#page=29)

Pour tester la robustesse d’une technique, fixer une même valeur d’arité dans les deux énoncés. Le point B3ᵒ exclut, **pour tout oracle**, les formules calculant le produit scalaire modulo deux sur $N$ bits, de taille au plus $N^{2-3\delta}$ avec au plus autant d’oracles d’arité $N^\delta$ au même étage, pour tout $\delta>0$. Avec $\delta=\varepsilon=1/10$, la taille $N^{1.7}$ couvre $N^{1.01}$ et le nombre autorisé couvre $bN$. La preuve via la corrélation à une parité reste valable pour ces oracles. Transporter mot pour mot cette exclusion vers la promesse B1ᵒ contredirait son lecteur explicité ci-dessus. Il faut repérer dans l’adaptation le lemme qui a besoin des portes ordinaires, puis démontrer ce lemme pour la cible. [Proposition 43, lemme 45 et preuve, p. 70:28–30](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.70/LIPIcs.ITCS.2020.70.pdf#page=28)

## Jusqu’où cette barrière atteint-elle le séparateur de C-091 ?

| Objet à longueur $N=2^n$ | Théorème 2 de Chen et al. | C-091, version 2 |
|---|---|---|
| Producteur sur $n$ entrées | Circuit booléen binaire qui calcule $f$ exactement | DAG sur les seize portes binaires $B_2$, avec partage et constantes gratuites. $E_j$ est l’ensemble des tables distinctes ainsi produites en au plus $j$ portes. |
| Seuils du OUI et du NON | $C(f)\le 2^{n^{1/3}}$ et $C(f)>2^{n^{2/3}}$ | $C(f)\le a=\lfloor 2^{\beta n}/(cn)\rfloor$ et $C(f)>b=\lfloor 2^{\beta n}\rfloor$ |
| Lecteur sur la table | Arbre de taille $N^{1.01}$ en feuilles, avec XOR de toute arité et un étage d’oracles | DAG $B_2$ ordinaire, non uniforme, profondeur et partage libres. Chaque porte compte une fois. Budget $nN=N\log_2 N$. |

Pour tout $\beta>0$ fixé, même le petit seuil $a$ de C-091 finit par dépasser le grand seuil $2^{n^{2/3}}$ de B1ᵒ. De plus, le budget annoncé $N^{1.01}$ dépasse finalement $nN$ et les XOR d’arité arbitraire auraient un coût à traduire en $B_2$. B1ᵒ ne donne donc pas directement le séparateur demandé aux seuils et au budget de C-091. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0011/spec.md) · [Proposition 43, p. 70:28](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.70/LIPIcs.ITCS.2020.70.pdf#page=28)

**Une autre ligne de l’article permet le test aux seuils locaux.** La proposition 63, ligne [36], reprend la construction de McKay, Murray et Williams pour la décision *exacte* MCSP[$s$]. Pour $s$ constructible dans le régime indiqué $s(n)\le 2^n/\mathrm{poly}(n)$, la taille annoncée est $N/\mathrm{poly}(s)$. Le triplet $[O(N/\mathrm{poly}(s)),\mathrm{poly}(s),O(n/\log s)]$ borne respectivement le nombre d’oracles, leur arité et leur nombre par chemin. Les réponses peuvent alimenter des requêtes ultérieures. Fixer un petit $\beta>0$ dyadique et choisir $s=b$. Le lecteur exact accepte $E_b$, donc tout $E_a$, et rejette tout le NON pour chaque $c\ge1$. La spécialisation locale de la fusion par blocs encode chacune des seize portes de producteur par quatre bits. Elle donne $O(N)$ portes extérieures, des requêtes de taille $N^{O(\beta)}$ et $O(1/\beta)$ appels par chemin. Ce calcul de compatibilité des bases est consigné dans CYC-0061. Aux grandes longueurs, $O(N)$ entre dans le budget $nN$ quand on compte une porte-oracle pour une porte. [Définition 62 et proposition 63, p. 70:48](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.70/LIPIcs.ITCS.2020.70.pdf#page=48) · [McKay, Murray et Williams, § 3](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=5) · [Spécialisation aux producteurs $B_2$](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0061.md)

**Quelle étape dépend du modèle ordinaire ?** C-090 conjecture que pour tout $c\ge1$, tout $\beta\in(0,1/4]$ fixés, il existe des longueurs $n$ arbitrairement grandes avec $m=a-n-1\ge n$ et $B_n+R_n\le1/4$. Les deux maxima portent sur les lecteurs $B_2$ du quotient affine d’au plus $nN$ portes. Ils mesurent les écarts successifs entre la loi des tables faciles projetées, sa translation par un masque quadratique aléatoire et l’uniforme. C-091 déduit de cette hypothèse qu’aux bonnes longueurs assez grandes tout séparateur ordinaire coûte **strictement plus de $nN$ portes**. En effet, il accepte toutes les tables faciles masquées par une affine, tandis qu’une table uniforme est acceptée avec probabilité au plus $|E_b|/2^N=o(1)$. La fixation des pivots transporte cet écart vers le quotient et l’inégalité triangulaire le majore par $B_n+R_n$ pour un lecteur du budget. [C-090 et C-091 au registre](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-090) · [Démonstration à longueur fixée, dernier paragraphe](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0011.md)

Avec un séparateur extérieur à oracles, le comptage des producteurs et l’inégalité triangulaire restent valables. Les pivots peuvent être fixés à zéro pour éviter les compléments sur les entrées des oracles, au prix d’un facteur $2^{n+1}$ sur la probabilité uniforme de rencontrer $E_b$, qui demeure $o(1)$. Le lecteur du quotient conserve alors ses oracles. **L’inclure dans le maximum de C-090 exigerait de réaliser son test par un DAG ordinaire dans le budget.** L’échec de cette inclusion borne la portée de l’argument. La construction à oracles laisse ouverte l’hypothèse sur les lecteurs ordinaires. Le résultat ultérieur sur une sous-table change de longueur et utilise encore cette hypothèse ouverte. [Analyse du transport avec oracles](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0061.md) · [[2 - Constatations du laboratoire/2026-11-28-gap-mcsp-restriction-entre-longueurs|Fiche de synthèse sur les deux longueurs]]

Lijie Chen, Shuichi Hirahara, Igor C. Oliveira, Ján Pich, Ninad Rajgopal et Rahul Santhanam, *Beyond Natural Proofs: Hardness Magnification and Locality*, ITCS 2020, LIPIcs 151, p. 70:1–70:48, version publiée le 6 janvier 2020. [Édition de référence](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2020.70) · [Présentation publique](../../../fiches/veille-barriere-localite/PUBLICABLE.md) · [Panorama bibliographique local](../../../laboratoire/02_LITERATURE/panorama-p-np/bornes.md#la-complexit%C3%A9-de-mesurer-la-complexit%C3%A9)

## Autres questions

**Une porte de faible arité lit-elle seulement quelques bits de la table ?** Elle lit quelques fils. Si chaque fil porte la parité de milliers de bits, la réponse peut dépendre de tous ces bits. L’accès aux valeurs brutes et l’accès à des parités sont deux modèles différents. [Chen et al., § 5.1.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.70/LIPIcs.ITCS.2020.70.pdf#page=27)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/veille-barriere-localite/README.md`](../../../fiches/veille-barriere-localite/README.md)
