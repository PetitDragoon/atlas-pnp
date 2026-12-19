# CYC-0059 · Contre-examen du témoin

Relecture du 28 novembre 2026. L’[énoncé figé](../../01_PROBLEM/cycle-0059/spec.md) et le [manuscrit](../../05_PROOFS/DRAFTS/CYC-0059.md) ont servi de pièces de départ. Empreinte SHA-256 du manuscrit examiné `c1857d43dd93f7b8b113146f2c50d3ee414a659b424a4e3e258b766061caf4d9`.

**Conclusion.** Les deux bornes inférieures valent pour chaque état réalisable du profil étiqueté indiqué. Un seul et même chemin atteint les deux minima pour le mot initial publié. La proposition locale peut passer à l’audit de niveau 3.

### Un désaccord de 2 pourrait-il offrir une cible plus proche ?

Oui pour des masques sans quotas, par exemple `0001 0000 0000 0000`. La parité du nombre de transitions par colonne donne seulement que D est pair. Dans une couche du réseau, sommer les deux entrées et les deux sorties de chaque site annule les arêtes intérieures et donne \((2|I_k|-16)-(2|I_{k+1}|-16)=0\). Deux masques consécutifs distincts diffèrent alors sur au moins deux bits. Sur le tour des quatre interfaces, il faut au moins deux jonctions inégales dès que les masques varient. D strictement inférieur à 4 vaut donc zéro dans tous les états légaux. Le poids huit sert à situer le témoin, la preuve de cette implication utilise seulement l’égalité des poids.

### Un mouvement nouvellement dirigé pourrait-il ouvrir une sortie ?

J’ai repris les arêtes de `reseau(4)`, supprimé l’arête 0 et énuméré les cycles par parcours en profondeur depuis leur plus petit sommet. Les sommets intérieurs restent distincts et supérieurs au départ, la fermeture a lieu avant ou au huitième pas. Conserver le parcours dont le deuxième sommet est inférieur au dernier élimine l’autre sens. Chaque cycle simple possède une telle représentation. Ce contrôle, distinct de l’assemblage de demi-chemins du manuscrit, retrouve 250 cycles de longueur six et 653 de longueur huit.

Pour chacun des 903 supports, j’ai formé ses quatre masques de verticales, puis le XOR de chaque masque avec le suivant. L’histogramme obtenu pour D après application à \(J_*\) vaut (123,160,540,16,64) aux valeurs (4,6,8,10,12). **Chacun des 123 supports qui laissent D à 4 donne un incrément de profil nul.** À chaque pas d’un chemin de pic inférieur à 6, le profil est donc encore \(J_*\), et le même contrôle couvre tout le catalogue à partir du nouvel état.

Sur les cinq mots publiés, le nombre de supports effectivement dirigés vaut successivement 106, 111, 107, 110 et 106. Parmi les quatre cycles imprimés, seul le premier est dirigé dans le mot initial. Une exploration qui garderait uniquement les 106 supports initiaux omettrait les trois autres retournements du chemin donné. L’argument de minoration résiste à ce changement parce qu’il autorise les 903 supports à chaque étape. Cette relaxation ne donne aucune preuve de réalisabilité d’un chemin.

### La première baisse pourrait-elle intervenir au troisième pas, en dépassant 6 ?

Les 289 incréments distincts comprennent zéro. En admettant les répétitions, j’obtiens 38 009 XOR distincts de deux incréments. Aucun de ces XOR n’est égal à \(J_*\mathbin{\oplus}a\) pour un incrément \(a\). Un chemin de longueur au plus trois vers zéro fournirait pourtant une telle égalité, en ajoutant au besoin des termes nuls à sa projection. L’ajout algébrique des zéros ne requiert aucun retournement physique supplémentaire. Le test autorise toute valeur intermédiaire de D, toute répétition et les supports touchant plusieurs interfaces.

### Les deux minima sont-ils réalisés par le même état et le même chemin ?

J’ai lu les cinq mots directement dans le manuscrit selon la convention du bit de poids \(2^e\). Les quotas aux 128 sites et le bit de lecture sont satisfaits à chacune des cinq étapes. La différence XOR de deux mots successifs donne exactement les huit arêtes imprimées. Dans l’ordre publié, leurs queues sont toutes distinctes et la tête de chaque arête coïncide avec la queue de la suivante, fermeture comprise, avant le retournement. Les quatre masques initiaux sont de poids huit, tout comme ceux des quatre étapes suivantes. Les désaccords valent (4,6,4,4,0). Cette sortie légale atteint simultanément la longueur quatre et le pic six, bornes établies séparément.

### Objections de portée à transmettre à l’auditeur

- Changer uniquement les orientations horizontales conserve les interfaces. Ajouter un même masque par XOR aux quatre interfaces conserve leurs différences. Chaque autre orientation réalisable ayant ce profil hérite des minorations. Une telle modification peut violer les quotas ou le sens d’un des mouvements du témoin. Transporter le chemin explicite exige de vérifier ces conditions.
- Une symétrie ne transporte les conclusions que si l’on établit qu’elle préserve le modèle étiqueté, la lecture, la famille de supports cachés et la mesure D, ou qu’elle fournit un isomorphisme explicite entre les deux problèmes considérés. Inverser toutes les flèches conserve D et complémente la lecture sur la liaison 0. Une permutation arbitraire de colonnes conserve les distances de Hamming, mais la conservation des adjacences et du catalogue reste à prouver.
- Réduire le catalogue laisse les minorations valables pour les chemins restants. L’existence de la sortie exige que les quatre mouvements du certificat restent autorisés. Étendre le catalogue, modifier la période ou changer le profil demande un nouveau contrôle des incréments. Le témoin réfute la descente universelle en trois pas et la descente universelle sans hausse. L’existence d’un chemin de descente pour tout état de D positif et même l’existence d’une sortie pour tous les autres représentants de ce profil restent ouvertes.

Le [vérificateur publié](../../../experiences/glace_barriere_desaccord.py) a aussi été rejoué avec Python sans optimisation. Sa sortie est identique au [résultat conservé](../RESULTS/CYC-0059-barriere.json). Le contre-examen s’arrête au témoin.
