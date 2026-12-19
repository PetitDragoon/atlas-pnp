# CYC-0062 · Audit

**[R]** : recalculé ou redémontré par l'auditeur. **[L]** : lu seulement. Explorations et confrontation non lues.

## 1. Correspondance

- [L] Cible : H(T) ⇒ ∃W ∈ E^NP, ∃d, C_W(dn) > S_T(n) pour une infinité de n. Version 2 : ∃W, d, K, ∀T, ∀solveur exact, ∀N ∃n ≥ N. Même quantificateur de longueurs ; énoncé plus fort (W indépendant de T, monotonie retirée). R3 figure dans la critique, pas dans la version 2.
- Glissements sans effet sur l'ordre du cas de référence : W = τ_x(j) ⊕ parité(z) au lieu du bit i de la première affectation ; source binaire rediagonalisée (2^O(n) contre 2^6n) au lieu de H unaire (2^n contre 2^(n/2)) ; budget 2^n ; tableau au lieu de la réduction locale, donc d et K différents, non calculés.
- À signaler : la table est en n. À longueur réelle t = dn, les lignes 4 et 5 dépendent de d dans l'exposant (2^(t/(dk))). S_T n'est explicite qu'à K près.

## 2. Preuve

- (a) [R] Sous-graphe connexe de g' portes et m ≥ 2n entrées : entre g'+m−1 et 2g' arêtes, d'où g ≥ 2n−1. Correct.
- (b) [R] Quatre clauses par porte, une clause unitaire : 4G+1 ≤ 5V car V ≥ G+1. Satisfiable ⇔ faute : correct.
- (c) [R] a(g+n+1) ≤ 3ag ⇔ n+1 ≤ 2g, vrai dès n ≥ 1 ; puis Kg ≤ U_T(n). Version 1 : monotonie nécessaire. Version 2 : la branche devine v = U_T(n), T(v) ≤ 2^n par définition du maximum ; monotonie inutile.
- (d) [R] Le contre-exemple de la critique est réel. Avec état initial contrôlé et q_(r+1) = cible(δ_r), l'induction ligne à ligne tient.
- (e) [R] Chaîne w ∈ L ⇔ w0 ∈ L ⇔ … ⇔ w0^(B−m) ∈ L ⇔ w ∉ L ; le bourrage du code absorbe la constante de O(2^6n) ; énumération terminale de 2^(m·2^7m) ≤ 2^n branches. Correcte, budgets compris ; simulation universelle admise comme standard.
- (f) [R] Recherche par préfixes, 2^O(n) requêtes, certificat polynomial grâce au bourrage unaire : W ∈ E^NP.
- [R] Machine de contradiction : construction O(2^4n), horloge 2^n, total O(2^6n). Aucune erreur mathématique trouvée.

## 3. Objections et réponses

[L] Les objections de la critique sont toutes acceptées et intégrées. Soulevées par cet audit, non traitées :

1. **Seuil de non-trivialité.** Le théorème dit moins que la parité tant que S_T(n) < 2n−1. Cas de référence : il faut √log₂ n ≳ 2AK, soit n > 2^36 au mieux (A = 1, K = 3). La phrase de l'expérience « la démonstration retenue évite ce défaut » est inexacte : le défaut est déplacé.
2. **Aucun contenu inconditionnel.** Pour T = 2^(cV), il faut c < 1/(2K) ≤ 1/6 ; les algorithmes connus (c ≈ 0,39) ne donnent rien.
3. **Preuve dispersée** sur trois pièces.

## 4. Goulots

- **Classe, ouvert** : justifié comme étape ouverte nommée.
- **Longueurs** [R] : le codage x ↦ x1 ou x10 conserve la séparation ; aux n impairs W = parité, complexité exactement 2n−1. Cela prouve que **l'hypothèse de séparation seule** ne donne pas « toute longueur ». Ce n'est une limite ni de la méthode, ni du W de la version 2, construit sur la source diagonale et non sur L'. Libellé à restreindre.
- **Densité, levé** : justifié (bourrage, facteur constant).

## 5. Expérience

- [L] Seul le second bloc de la table correspond à la version 2 ; le premier éprouve la variante de la carte (budget 2^⌊n/4⌋).
- [R] Arithmétique entière exacte : T = V³, U_T(3h) = 2^h pour h = 1..200 ; T = V², U_T(n) = 2^(n/2) aux quatre longueurs ; T = 2^⌈√V⌉, U_T(n) = n² de n = 5 à 2^24 ; 2^(V/log V) : 2950 et 65536 ; référence (A = 1, b = 2), encadrement rationnel : 730 admis, 731 exclu ; 15160 admis, 15161 exclu. Paliers : U_T(n) = n à n = 16, 256, 65536.
- [R] Réserve : `inverse` en flottants, rejouée en mémoire, ne rend pas 2^(n/2) pour V² à n = 256 et 4096 (excès relatif ≈ 2^−47 et 2^−43). « Exactement » est un arrondi d'affichage. Ordres inchangés.

## 6. Portée exacte

- **Établi** : l'implication de la version 2, pour un solveur exact, déterministe, au pire cas ; d et K non calculés.
- **Conditionnel** : la borne n·√log n suppose le théorème 1.1 du manuscrit, non vérifié. L'attribution au corollaire 1.4 n'est contrôlée dans aucune pièce lue ; le résumé de la direction est cohérent avec la structure.
- **Ne dit pas** : rien sur P contre NP. W est dans E^NP, pas dans NP ; borne quasi linéaire, infiniment souvent ; pour T polynomial, l'hypothèse est P = NP elle-même.
- **Nouveauté** : sur pièces, réécriture paramétrée du même schéma avec trois dispositifs (parité, bourrage deviné, tableau). De mémoire, non vérifié : ce transfert remonte à Williams (2010) et Jahanjou–Miles–Viola (2015).

## 7. Niveau et décision

**Niveau 3 proposé** pour l'implication de la version 2, sous sa portée conditionnelle. **Décision : corriger** (rédaction, sans changement mathématique), puis contrôle bibliographique.

Objections résiduelles : preuve consolidée ; libellé du goulot « longueurs » ; deux phrases de l'expérience (« évite ce défaut », « exactement ») ; seuil de non-trivialité et table à longueur t ; corollaire 1.4 et antériorité.
