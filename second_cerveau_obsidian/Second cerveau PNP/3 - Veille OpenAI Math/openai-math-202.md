---
aliases:
  - "Famille 202 · Compter les représentations d’un groupe à partir de ses sous-groupes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-202/README.md"
---

# Famille 202 · Compter les représentations d’un groupe à partir de ses sous-groupes

Statut — Appui local au cycle 35 pour vérifier un coefficient de comptage.  
Relevé — 2026-11-28  
Mots-clés — conjecture des poids d’Alperin, caractères de Brauer, involution, inclusion-exclusion  
Concepts — comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 34)

## Questions et réponses

**Comment compter les représentations simples d’un bloc à partir de sous-groupes quand on ne sait pas apparier individuellement les objets ?** On compte des classes de poids construites dans les normalisateurs des sous-groupes. La preuve ramène l’égalité avec le nombre de modules simples à des divisibilités uniformes pour des familles de tuples.

**Que compte l’égalité des poids d’Alperin pour un bloc de groupe fini ?** Pour tout premier $p$, tout groupe fini et tout $p$-bloc, les classes d’isomorphisme de modules simples du bloc et les classes de conjugaison de ses poids ont même cardinal. L’égalité laisse ouverte la construction d’une correspondance canonique.

**Pourquoi la fixation de quatre ports à zéro a-t-elle pour coefficient $+3$ ?** Dès que deux des trois autres triples ont été choisis, insérer ou retirer un triple distingué conserve la fixation et inverse le signe. Quatre paires s’annulent. Il reste trois paires de clauses de signe positif, ce qui redonne $6-4+1=3$.

## En mots simples

On voudrait compter les représentations élémentaires d’un groupe en examinant ses sous-groupes. Les objets des deux listes sont différents, et on ne sait pas associer un objet précis de la première à chacun de la seconde. La preuve compte des suites d’éléments, puis les représente par des revêtements de courbes. Les symétries de ces revêtements forcent les suites à se regrouper en paquets de tailles divisibles par de grandes puissances d’un premier. Cela suffit à établir l’égalité des deux comptes.

## Ce qui a débloqué

- **Familles** — réduction, géométrisation
- **Sphère de départ** — algèbre
- **Transformation** — Traduire le compte de tuples modulo conjugaison en un compte de revêtements marqués où l’on peut borner les tailles d’orbites.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — La réalisation par revêtements marqués exclut les petites orbites. — ancrage : « La preuve identifie ces tuples, modulo conjugaison, à des classes de revêtements marqués de courbes et exclut les orbites trop petites d’un $p$-groupe de Sylow. »
- **Hypothèse qui rend l’outil applicable** — Pour le théorème intermédiaire de divisibilité, le groupe engendré n’a pas de sous-groupe normal non trivial d’ordre une puissance du premier fixé. — ancrage : « Fixons un groupe fini $J$ dont le seul $p$-sous-groupe normal est trivial. »
- **Forme d’obstacle levé** — Il fallait établir l’égalité des deux effectifs. La réduction permet de la déduire d’une divisibilité. — ancrage : « La preuve ramène cette égalité à une divisibilité. »
- **Ce que l’outil ne donne pas** — L’égalité des effectifs ne désigne pas le partenaire d’un module simple donné.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Un groupe fini peut agir sur un espace vectoriel. En caractéristique première $p$, ses représentations simples, les pièces élémentaires de ces actions, se répartissent en blocs. Le manuscrit unique de la famille compte ces pièces pour chaque bloc $B$ à partir de groupes plus locaux. Pour **tout** nombre premier $p$, **tout** groupe fini $G$ et **tout** $p$-bloc $B$, il établit $l(B)=|W_p(B)|$. À gauche figurent les classes d’isomorphisme de modules simples de $B$ sur un corps algébriquement clos de caractéristique $p$. À droite figurent les classes, pour la conjugaison simultanée par $G$, des poids rattachés à $B$. Un poids associe un $p$-sous-groupe $Q$, éventuellement trivial, à un caractère ordinaire irréductible $\varphi$ de $N_G(Q)/Q$. Le normalisateur $N_G(Q)$ rassemble les éléments qui préservent $Q$ par conjugaison. Les plus grandes puissances de $p$ divisant $\varphi(1)$ et l’ordre du quotient doivent coïncider. L’équation (1.1) précise le rattachement au bloc. Le résultat porte sur les effectifs, sans fournir de correspondance canonique ni de borne de temps pour les calculer. [M1, p. 2, théorème 1.1 et équation (1.1)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/paper.pdf#page=2)

La preuve ramène cette égalité à une divisibilité. Fixons un groupe fini $J$ dont le seul $p$-sous-groupe normal est trivial. Pour $n=p^s$, le théorème 3.1 compte, à conjugaison simultanée près, les $(n+2)$-uplets ordonnés $(x,y,u_1,\ldots,u_n)$ qui engendrent $J$ et vérifient $xyx^{-1}y^{-1}u_1\cdots u_n=1$. Les ordres des $u_i$ sont divisibles par $p$ et le multiensemble de leurs classes de conjugaison est prescrit. Pour tout entier $h\ge1$, il existe un seuil $s_0(p,J,h)$ qui convient à **tous** ces multiensembles. Dès que $s\ge s_0$, chaque effectif est divisible par $p^h$. La preuve identifie ces tuples, modulo conjugaison, à des classes de revêtements marqués de courbes et exclut les orbites trop petites d’un $p$-groupe de Sylow. L’ordre des positions des $u_i$ compte toujours. [M1, p. 10–11, théorème 3.1, p. 19, proposition 3.14, et p. 54, conclusion](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/paper.pdf#page=54)

## Une annulation qui se transporte au cycle 35

**Dans le manuscrit.** Le lemme 3.7 porte sur des chaînes de $p$-sous-groupes, prises à conjugaison près. Dans une chaîne de dernier groupe $P$, on repère le dernier membre $A$ qui n’est pas normal dans $P$. On insère ou retire, juste après $A$, sa clôture normale dans $P$. Ce choix reste repérable après l’opération. Le groupe final et le stabilisateur de la chaîne sont préservés, tandis que la longueur change d’une unité. Toute contribution qui dépend uniquement de ces deux groupes a donc un partenaire de même valeur absolue et de signe opposé. [M1, p. 15, lemme 3.7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/paper.pdf#page=15)

**Dans le laboratoire.** Le cycle 35 compte les mots d’un cercle de lampes où trois voisines ne sont jamais toutes égales. Des clauses supplémentaires interdisent des fixations de trois lampes. En développant l’inclusion-exclusion, le programme additionne les coefficients des sous-ensembles de clauses dont la violation simultanée donne la même fixation. Sur seize lampes, le banc comprend les 56 clauses positives formées sur les huit positions impaires. Il rapporte 205 modèles. [Démonstration de CYC-0035, §§ 3 et 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md)

**Transfert et calcul.** Reprenons l’insertion ou le retrait d’un élément qui préserve la donnée comptée. Quelle est la contribution attachée à la mise à zéro des quatre ports $1,3,5,7$, sans autre port fixé ? Seules les quatre clauses sur les triples de ces ports peuvent intervenir. Deux quelconques de ces clauses imposent déjà les quatre zéros. Désignons l’une des clauses par $D$. Dès que deux des trois autres sont choisies, ajouter ou retirer $D$ garde exactement la même fixation et inverse le signe. Cela donne quatre paires qui s’annulent. Il reste les trois paires de clauses formées de $D$ et d’une seule autre, toutes de signe positif. Le coefficient est donc $+3$, ce que confirme le décompte direct $6-4+1=3$. L’énumération des $2^{16}$ mots donne 2 206 mots circulaires licites, dont 72 réalisent cette fixation. Sa contribution au développement vaut donc $3\times72=216$. Les autres fixations interviennent avec leurs propres signes dans le total de 205.

**Verdict.** L’involution donne un certificat court du coefficient $+3$ dans la fusion du cycle 35. Lorsque les triples sont disjoints, chacun fixe trois ports qui lui sont propres et le retirer change la fixation. Le certificat n’apporte donc aucune réduction du coût sur ce cas limite, et le statut du cycle reste inchangé. [Rapport de CYC-0035](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0035.md)

**Contrôles effectués.** Lecture ciblée du PDF de 59 pages et de son texte paginé, contrôle visuel des pages 2, 10 et 15, puis relecture du sens de la divisibilité et des hypothèses d’annulation. Le calcul local a vérifié les onze sous-ensembles concernés, les quatre appariements et les 205 modèles par énumération. L’index Lean fourni ne comporte aucune entrée pour ce manuscrit à la révision citée. Cette lecture par un seul lecteur laisse la démonstration géométrique sans audit indépendant ni reproduction formelle locale.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 57–59](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/paper.pdf#page=57) et les passages qui emploient ces travaux. [Liste complète des 25 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/poids-des-blocs-de-groupes-finis-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Richard Brauer, *Zur Darstellungstheorie der Gruppen endlicher Ordnung. II* | 1959 | M1, réf. 5, p. 14 · La formule des sous-sections donne le compte de caractères que le manuscrit reprend dans le cocentre. | à verser |
| Alexandre Grothendieck et Jean Dieudonné, *Éléments de géométrie algébrique IV. Étude locale des schémas et des morphismes de schémas, Troisième partie* | 1966 | M1, réf. 17, p. 53 · La présentation finie permet de descendre les équations vers un modèle noethérien. | à verser |
| Michael R. Klug, *Counting homomorphisms from surface groups to finite groups* | 2025 | M1, réf. 24, p. 18 · La formule de comptage en genre un fixe la normalisation de la trace des tuples. | à verser |
| Reinhard Knörr et Geoffrey R. Robinson, *Some remarks on a conjecture of Alperin* | 1989 | M1, réf. 25, p. 12 · La reformulation par chaînes de sous-groupes inspire l’identité alternée qui conserve les données de bloc et d’orbite. | à verser |
| James S. Milne, *Lectures on étale cohomology* | 2008 | M1, réf. 29, p. 9 · La correspondance entre revêtements topologiques et étales permet de représenter les tuples par des revêtements de courbes. | à verser |
| Yukio Tsushima, *On the Block of Defect Zero* | 1971 | M1, réf. 38, p. 16 · L’élément central associé à la trace isole les blocs de défaut nul dans la limite de traces. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-202/README.md`](../../../fiches/openai-math-202/README.md)
