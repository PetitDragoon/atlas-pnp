# Exploration A — Seuil des retournements entre P et Q

Rapport scellé à la rédaction, le 28 novembre 2026.

## Objectif et résultats connus

Déterminer le plus petit plafond sur la longueur de chaque pas permettant de joindre P à Q, même si le chemin passe par d'autres états compatibles. La proposition 4.10 de Gioan, reprise dans la littérature du cycle, donne la connexité par retournements de cycles dirigés de deux orientations de même degré entrant en chaque sommet. On l'applique au graphe caché obtenu en retirant la liaison 0. L'orientation de cette liaison est commune aux deux états, donc son retrait soustrait la même contribution aux degrés entrants des deux côtés. Le théorème ne fournit pas le plafond optimal.

## Reconstruction et chemin

Écrivons dₖ = −1 si k est pair et dₖ = 1 sinon. Le générateur numérote les liaisons issues de A(x,y,k) par 4((kn+y)n+x)+t, où t vaut 0, 1, 2 ou 3. Dans le désaccord, seuls restent les types 1 et 2. Leurs orientations dans P forcent le chemin

```text
A(x,y,k) → B(x+dₖ,y,k) → A(x+dₖ,y−dₖ,k).
```

Chaque site a un unique successeur et un unique prédécesseur dans ce désaccord. Sur les sites A, après deux liaisons, la translation a ordre exactement n car sa première coordonnée augmente de dₖ = ±1. Elle parcourt tous les couples de résidu x+y ≡ s (mod n) dans la couche k. Il existe ainsi un cycle simple pour chaque (k,s), soit n² cycles disjoints de longueur 2n. Les sites B d'un même cycle sont distincts car ils sont les images des sites A par une translation. Ces cycles cachés couvrent les 2n³ liaisons du désaccord.

Retourner chacun une fois mène à Q. À tout instant, les cycles encore à retourner gardent leur orientation de départ, car leurs supports sont disjoints. Pour un choix arbitraire de cycles, le support du changement détermine ce choix, et deux retournements du même cycle s'annulent. Le nombre exact d'états obtenus en utilisant ces seuls cycles est donc $2^{n^2}$.

Pour n = 4, le réseau contient 256 liaisons et le désaccord 128. Il se décompose en 16 cycles de huit liaisons. Les choix produisent exactement 65 536 états. Pour obtenir un état compatible extérieur, partir de P et retourner le cycle vertical de la colonne (x,y) = (1,0). Pour chaque k, il va de A(1,0,k) à B(1,0,k) par le type 0, puis à A(1,0,k+1) par le type 3. La suite des numéros des liaisons est 4, 71, 68, 135, 132, 199, 196, 7. La liaison observée 0 est hors du cycle. Chaque site visité garde ses deux entrées et ses deux sorties. La liaison 4 change de sens alors que tous les retournements du désaccord la laissent fixe. Ainsi même la composante accessible avec plafond huit depuis P contient des états supplémentaires.

## Obstruction aux détours

Dans P, toute étape d'un cycle allant de B à A emprunte le type 2 ou le type 3. Le réseau étant biparti, un cycle de longueur 2m comporte exactement m étapes de B à A. Soit v le nombre de ces étapes de type 3. Seules celles-ci changent la couche, toujours de +1 modulo n. La fermeture impose v ≡ 0 (mod n).

* Si v > 0, alors m ≥ v ≥ n.
* Si v = 0, le cycle entier reste dans une couche k. Ses m étapes B vers A ont toutes le type 2, chacune modifiant y de −dₖ. Les étapes A vers B de types 0 et 1 gardent y. La fermeture impose m dₖ ≡ 0 (mod n), donc m ≥ n pour un cycle non vide.

Tout premier mouvement partant de P a ainsi longueur au moins 2n, même si toutes les liaisons étaient cachées. Comme P et Q sont distincts, chaque chemin entre eux doit effectuer un premier mouvement. La borne inférieure survit à tout détour, quels que soient les cycles dirigés qui apparaissent après celui-ci. Le chemin construit atteint la borne. Le seuil exact pour la paire est donc **2n pour toute période paire n ≥ 2**, en particulier **8 en période 4**.

## Hypothèses, limites et points de rupture

La preuve utilise les étiquettes du générateur et les orientations imposées à P. En particulier, les franchissements de couche dans P ont un seul sens, et les pas modifiant y dans une couche ont un signe fixe. Dans un état compatible arbitraire, ces propriétés peuvent disparaître. L'hypothèse sur la lecture garantit que les cycles proposés sont cachés. La preuve d'ordre n et l'argument de fermeture s'appliquent aussi à n = 2, où les étiquettes distinguent toujours les quatre liaisons à chaque site A.

Pour tout l'espace compatible, on obtient une borne inférieure 2n sur le plafond uniforme, puisqu'il doit au moins relier cette paire. Une borne supérieure générale est 2n³, le nombre de sites. En effet le désaccord de deux états compatibles est caché, équilibré dans l'orientation de départ et se décompose en cycles simples dirigés. La valeur optimale du plafond uniforme reste ouverte dans cette analyse.

## Vérification et expérience suivante

Contrôle indépendant par lecture de la sortie de `reseau(n)`. Orienter les liaisons d'après leur indice modulo quatre, suivre le successeur dans le désaccord, puis mesurer par recherche en largeur depuis chaque sommet la longueur du plus court cycle dirigé dans P après retrait de la liaison 0. Pour n = 2, 4, 6, on obtient respectivement 4, 16, 36 cycles de désaccord de longueur 4, 8, 12 et ces mêmes longueurs minimales dans P. En période 4, l'énumération des masques de retournement donne 65 536 états distincts, contient Q et exclut le témoin vertical. Ce dernier conserve la lecture et a exactement deux entrées aux 128 sites.

Une expérience distincte pourrait énumérer en période 2 toutes les orientations compatibles et les composantes qu'elles forment sous le plafond 4. Elle testerait la question portant sur tout l'espace, au-delà de la paire demandée.

**Confiance.** Démonstration directe pour la paire et pour le cardinal de la famille restreinte. Les vérifications numériques corroborent la traduction des étiquettes.

**Sources.** [Générateur du réseau](../../../experiences/reseau_glace.py) · [Énoncé figé](../../01_PROBLEM/cycle-0053/spec.md) · [Notice de littérature et source de la proposition 4.10 de Gioan](../../01_PROBLEM/cycle-0053/litterature.md).
