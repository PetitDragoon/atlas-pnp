# CYC-0099 · Écart entre preuve écrite et formalisation

## Questions et réponses

**Que couvre la relecture ?** La correspondance entre l’énoncé et la démonstration au niveau 3. Aucune proposition Lean n’a été figée ni vérifiée.

**Où se trouve la difficulté principale ?** Une trace de la copie peut recombiner plusieurs parcours. Il faut relever ses occurrences sans supposer qu’une trace initiale contient tous ses choix.

## Quantificateurs

Pour chaque modèle \(F_2,F_3,G\), chaque \(n\ge4\), chaque DAG signé \(C\) exact sur tout mot, chaque \(0\le t\le n\) et chacun des deux marquages, poser \(S=\#\mathrm{portes}(C)\). Indexer par les mots minimaux \(z\). L’antécédent demande une famille simultanée \((x_z,\tau_z,I_z)_z\) avec \(D_{x_z}=z\), trace acceptante sur \(z\) et \(|I_z|\le t\). Former ensuite l’union globale des parcours. Pour tout \(z\), toute occurrence marquée \(\neg z(T,a)\) de \(\tau_z\) et tout témoin \(y\),
\[
y|_{I_z}=x_z|_{I_z}\ \Longrightarrow\ m_T(y)\ne a.
\]
Le témoin \(y\) parcourt le cube entier. La conclusion est l’existence d’un DAG monotone exact de taille \(s\) avec \(s+1\le(S+1)2^t\binom nt\), équivalente à la borne sur le minimum.

## Obligations de preuve

1. Représenter les portes en ordre topologique et les positions gauche et droite séparément, même pour deux fils identiques. Par induction sur les traces, montrer que le support positif satisfait la trace initiale. L’exactitude et la minimalité imposent que ce support soit \(z\).
2. Étendre chaque fixation à exactement \(t\) coordonnées selon \(x_z\). Les classes non vides de couples domaine-valeurs sont compatibles par l’implication précédente. Pour l’énoncé renforcé, prouver séparément l’équivalence entre coloration propre et partition compatible à choix fixés.
3. Construire chaque copie en conservant le partage. Montrer que ses traces initiales survivent, couvrant par monotonie les majorants de ses minimaux. Mémoriser les OU contractés et l’origine des constantes substituées. Dans une trace relevée, deux signes contraires bifurqueraient à un ET. Leurs chemins projetés justifieraient le marquage global. Chaque feuille provenant de la classe, cela contredirait sa compatibilité. Le support positif satisfait donc la trace restaurée et reste inclus dans l’entrée. Conclure par exactitude puis monotonie.
4. Pour \(h\) classes, compter \(hS+h-1\) portes au plus. Le témoin nul garantit \(h\ge1\). À \(t=0\), une seule classe suffit. À \(t=n\), chaque fixation détermine son minimal. À \(n=4\), la simulation reste valable.

Les réfutations numériques sur \(G\) exigeraient aussi de formaliser le minorant externe, son transfert et les constructions polynomiales. Le reconnaisseur à cinq indices exige \(n\ge5\), suffisant pour la contradiction asymptotique. L’échange local entre fils exclut le contexte extérieur. L’échec de l’effacement seul ne réfute aucune borne de taille.
