# Relecture indépendante de C-453@2

29 novembre 2026. Pièce de raccord relue `depot:CYC-0076/demonstration`, SHA-256 `d2c2c7ca927c1cb56a3301de74797865fb02c82d67f8735a67a49d5ce8728d5b`.

Les deux preuves portent sur le même `reseau(4)` étiqueté. La liaison 0 est la seule observée, fixée de A vers B. Chaque site a deux entrées et deux sorties. Chaque pas retourne un cycle simple qui évite 0 et qui est dirigé dans l’état courant. Sa longueur compte les liaisons.

Dans \(P\), les types 0 et 1 vont de A vers B. Dans \(Q\), ce sont les types 0 et 2. Ces états sont distincts. D’après C-382@1, tout premier pas depuis \(P\) a une longueur au moins égale à \(2n\). En période quatre, tout trajet de \(P\) à \(Q\) exige donc un pas d’au moins huit liaisons, quels que soient les détours. Cette paire impose la borne inférieure huit au plafond de toute la fibre. [Preuve de CYC-0053](../DRAFTS/CYC-0053.md)

Par C-450@2, deux états compatibles quelconques \(U\) et \(V\) rejoignent chacun \(P\) par des cycles de six ou huit liaisons. Après chaque retournement, le même cycle est dirigé dans le sens opposé. On peut donc suivre le trajet de \(U\) à \(P\), puis parcourir à rebours celui de \(V\) à \(P\), avec les mêmes longueurs. Huit suffit pour toute paire. [Addendum de normalisation](../DRAFTS/CYC-0071-normalisation.md)

**Avis favorable au statut « résultat reproduit » pour C-453@2.** Le moindre plafond sur la longueur de chaque mouvement vaut huit pour cette fibre. La présente relecture vérifie la déduction à partir des deux preuves et de leurs audits antérieurs. [Audit de CYC-0053](CYC-0053-audit.md) · [Audit de CYC-0071](CYC-0071-audit.md)
