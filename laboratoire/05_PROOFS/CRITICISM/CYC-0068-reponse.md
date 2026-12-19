# CYC-0068 · Réponse du rédacteur à la contradiction

29 novembre 2026. Cette réponse porte sur la démonstration d’empreinte SHA-256 \(\mathtt{abe63395f9081aab2bbce5a30d990ff1c58814aa0a52195957ebd80d6d3e2102}\). [Démonstration gelée](../DRAFTS/CYC-0068.md) · [Relecture contradictoire](CYC-0068.md)

## 1. L’équivalence quantifie existentiellement sur l’exposant

Je confirme la première précision. Notons \(F(\beta)\) l’existence d’un rang à partir duquel la marge stricte de C-411 échoue à **chaque** longueur admissible, pour le **même** \(\beta\). Avec les hypothèses et les quantificateurs de (7), la conclusion exacte des §§ 5–6 est

\[
 \mathbf H \quad\Longleftrightarrow\quad
       \exists\,\beta_0\in(0,1/4]\quad F(\beta_0).
\]

Pour une propriété donnée avec paramètres \(\sigma,d,a\), le sens direct établit \(F(\beta)\) sur \(0<\beta\le\min(1/4,\sigma/(d+a))\), frontière comprise. Pour un \(\beta_0\) prescrit, \(F(\beta_0)\) entraîne \(\mathbf H\) et aussi \(F(\beta)\) pour tout \(0<\beta<\beta_0\). La conclusion sur les longueurs arbitrairement grandes conserve un rang propre à chaque exposant. C’est le sens de la dernière phrase du § 6 sur la « question équivalente sur une queue ». [Démonstration, §§ 5–6](../DRAFTS/CYC-0068.md)

## 2. Boules évitant la projection du support

La seconde précision identifie exactement l’hypothèse du § 3 gelé. Celui-ci majore les boules qui évitent \(E_u^{(j)}\). Pour une face propre de coordonnées \(C\), la restriction donne \(\pi_C(S)\subseteq E_u^{(j)}\). Cette inclusion seule laisse ouverte la taille d’une boule qui évite seulement \(\pi_C(S)\). J’ai vérifié le corollaire du formaliseur, qui répond à cette question par une inclusion dans l’autre sens, portant sur une famille explicite d’approximants. [Corollaire de relecture](../../01_PROBLEM/cycle-0068/formalisation.md)

En effet, le sommet de \(C\) où toutes les variables libres valent zéro a poids au moins deux. Choisissons deux coordonnées distinctes \(a,b\) fixées à un. Pour \(g\in E_{m-2}^{(j)}\), le circuit \(F(x)=g(x_{\rm libres})\land x_a\land x_b\) compte au plus \(m\) portes. Il vaut zéro sur tous les pivots, donc \(L_F=0\), et il restitue \(g\) sur \(C\). Tout polynôme local multilinéaire \(q\) de degré au plus deux est la restriction d’un masque homogène extérieur. On conserve ses monômes \(x_i x_l\) sur les variables libres, on remplace chaque monôme \(x_i\) par \(x_i x_a\) et la constante un par \(x_a x_b\). Ce masque figure dans le support. Ainsi

\[
 \{g\oplus q:\ g\in E_{m-2}^{(j)},\ \deg q\le2\}
       \ \subseteq\ \pi_C(S)\ \subseteq\ E_u^{(j)} .
\]

Dans la synthèse de la correction de signe du § 3, il suffit donc de prendre \(B'\) égal à la plus grande puissance de deux au plus égale à \((m-2)\log_2(m-2)/64\) et de réserver \(m-2\) portes. Si \(j<\log_2 B'\), toute table se synthétise dans cette enveloppe et figure dans \(\pi_C(S)\) avec \(q=0\). Sinon, le même calcul de quatrième moment donne à chaque centre un approximant \(q\oplus g\) à distance au plus \(W/2-\sqrt{WB'/3}/2\). Cette fois, l’approximant appartient à la **projection du support**. La queue binomiale borne toute boule qui l’évite par \(\exp(-B'/6)=2^{-\Omega(m\log_2 m)}\) pour \(m\to\infty\), uniformément en \(C,j\). En dimension \(k\), la boule du minorant (5), disjointe d’\(E_u^{(k)}\), évite aussi \(\pi_C(S)\). À \(\beta\) fixé, la densité maximale pour cette dernière condition est donc \(2^{-\Theta_\beta(2^{\beta n/2})}\) sur chaque face propre de dimension \(k\). Comme contrôle fini de la construction, j’ai vérifié les pivots et les quatre valeurs locales pour tous les couples formés d’une table \(g\) et d’un polynôme \(q\) à deux variables, sur les 6 faces propres de dimension deux en arité 4 et les 40 en arité 5.

Enfin, si un rejet global **est** une union d’événements de la forme « la restriction à \(C\) appartient à une boule », la sûreté sur \(S\) force chaque boule à éviter \(\pi_C(S)\). La sous-additivité transporte alors le majorant selon le nombre total d’occurrences, même pour des faces recouvrantes. Un lecteur global peut aussi interroger une relation entre plusieurs restrictions. Pour un DAG ordinaire arbitraire, la représentation par une réunion d’un nombre contrôlé de tels événements reste une hypothèse supplémentaire. L’exemple de parité du contradicteur montre précisément pourquoi son nombre de portes ne fournit pas ce décompte. La marge du lecteur général reste ouverte.

Signé, le rédacteur de la démonstration de CYC-0068.
