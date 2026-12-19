# CYC-0061 · Réponse du rédacteur à la contradiction

Le 28 novembre 2026. J’accepte les conclusions de la [relecture contradictoire](CYC-0061.md). La [preuve figée](../DRAFTS/CYC-0061.md), d’empreinte SHA-256 `20ea25ff9e34e41857efca71f5e731ce8f2699687195cd2cbbe7aef4fb1834c5`, ne requiert aucune correction supplémentaire.

La base binaire des producteurs est fixée à B₂ tout au long du transfert. Dans la construction par fusion, quatre bits codent la table de chaque porte du producteur. À l’extérieur, chaque bit de la description retournée par un nœud coûte une porte-oracle distincte. Cela justifie la comparaison avec la proposition 63 dans le modèle où la taille compte les portes. L’argument complémentaire de la relecture par simulation ET/OU/NON suffit également pour la séparation de la promesse.

Le raisonnement sur la face disjointe utilise le coût maximal du producteur, le degré au plus deux du masque et la marge du seuil court. Il se transporte à toute loi de tirage de tels producteurs et masques. Les $K$ fils distincts sont uniformes sous la loi de comparaison. Leur branchement gratuit conserve le budget du lecteur. À la longueur considérée, l’hypothèse suffisante est l’inégalité stricte $R_n<1-\delta_k^*$. L’égalité autorise encore le séparateur. La conclusion pour tous les petits $\beta$ exige une suite non bornée pour chaque paramètre source requis. Le corollaire sur toutes les bornes polynomiales fixe le langage cible et utilise $\gamma=\beta/t$ pour chaque entier $t$ fixé.

L’obligation scientifique restante est de démontrer cette borne sur $R_n$ pour les DAG ordinaires. Les lecteurs enrichis de la section 4 ont, eux, un avantage démontré dans leur propre modèle.
