# Seconde recherche après ouverture des trois dépôts

C retrouve la jointure et les sommets isolés que Kardeş utilise avant le théorème 4.2. Son autre idée compare le nombre d'arêtes critiques d'une instance positive au nombre de bits qu'une clique cible peut certifier. Elle écarte certaines projections dans le sens inverse.

La requête par mots « projection certificat clique » a renvoyé la famille 157 et la fiche 32. Au test par le sens « Une restriction peut-elle diminuer le nombre de bits critiques nécessaires pour certifier la présence d’une clique ? », la recherche locale a placé les familles 189 et 157 en tête, puis a retrouvé la fiche sur les circuits monotones au neuvième rang. Dans la littérature publique, la recherche « clique minterms monotone projection certificate size projection clique grouping vertices subsets » a notamment ramené la présentation de la projection du §4 de Kardeş et le fait classique que la clique seule est un terme positif minimal. La bibliographie initiale avait déjà retrouvé la jointure. Aucun des passages examinés ne donnait explicitement l'obstruction inverse avec les deux seuils de notre comparaison. Le verdict ci-dessous porte sur ce second apport.

Verdict — non retrouvée après la seconde recherche.

Test — Sur une clique source de r sommets avec des isolés, effacer l'une de ses arêtes change le verdict. Une cible de seuil k<r ne peut tester ces arêtes à l'aide des seuls k(k−1)/2 fils de son témoin. Une projection par de petits circuits peut en revanche lire plusieurs bits par arête et doit faire l'objet d'un nouveau calcul de coût.
