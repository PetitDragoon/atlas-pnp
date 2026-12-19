---
aliases:
  - "Famille 301 · Ce que le cône des traces garde d’une algèbre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-301/README.md"
---

# Famille 301 · Ce que le cône des traces garde d’une algèbre

Statut — Lecture ciblée, appui à la vérification d’une conjonction à trois ports  
Relevé — 2026-11-28  
Mots-clés — algèbres de Razak–Jacelon, poids de trace, idéaux, supports de clauses  
Concepts — modele, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 44)

## Questions et réponses

**Quelles mesures sur deux algèbres permettent de les identifier après stabilisation ?** Il faut conserver tout le cône des poids de trace, y compris les poids qui prennent la valeur infinie. Une correspondance qui préserve les opérations et la topologie du cône se réalise alors par un même isomorphisme des algèbres stabilisées, si les algèbres de départ sont séparables et nucléaires.

**Que permet de reconstruire le cône des traces d’une C*-algèbre séparable nucléaire ?** Un isomorphisme de cônes préservant les opérations et la topologie indiquées donne un isomorphisme des algèbres après produit tensoriel avec l’algèbre de Razak–Jacelon et les opérateurs compacts.

**Comment vérifier les deux clauses qui remplacent le bloc de 871 clauses ?** Sur chacun des huit triplets de ports, on attribue à une violation le poids infini et à une satisfaction le poids zéro. La somme des poids est nulle exactement sur les six lignes permises.

## En mots simples

Certains poids attribuent une valeur infinie à une partie des éléments. Les écarter ferait perdre les renseignements qu’ils portent sur des parties de l’algèbre. On garde donc toutes ces mesures et la façon dont elles s’ajoutent et passent à la limite. Après stabilisation, une seule correspondance entre les algèbres réalise simultanément la correspondance prescrite pour tous les poids.

## Ce qui a débloqué

- **Familles** — invariants, compacité et limite
- **Sphère de départ** — analyse
- **Sphère d’accueil** — analyse
- **Outil** — Construire puis ajuster des applications dans les deux sens avant passage à la limite. — ancrage : « La preuve construit des applications dans les deux sens et les ajuste sur des ensembles finis de plus en plus grands avant de passer à la limite. »
- **Hypothèse qui rend l’outil applicable** — L’isomorphisme des cônes doit respecter leur topologie et leurs opérations. — ancrage : « L’isomorphisme de cônes préserve la topologie canonique, l’addition, zéro et la multiplication par tout réel strictement positif. »
- **Forme d’obstacle levé** — Il fallait réaliser simultanément toutes les correspondances de poids par une seule application. — ancrage : « Une correspondance qui préserve les opérations et la topologie du cône se réalise alors par un même isomorphisme des algèbres stabilisées, si les algèbres de départ sont séparables et nucléaires. »
- **Ce que l’outil ne donne pas** — Le contrôle des deux clauses finales suppose qu’elles sont déjà connues.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Un poids de trace mesure les éléments positifs d’une algèbre d’opérateurs. Sa valeur peut être infinie. Le manuscrit M1, seul texte de la famille, demande si l’ensemble de ces mesures permet de retrouver l’algèbre après une opération précise de stabilisation. Il est essentiel d’inclure les poids dont le domaine de finitude peut être aussi petit qu’un idéal propre.

Pour toutes algèbres C* complexes séparables et nucléaires $A,B$, un isomorphisme entre leurs cônes de traces entraîne un isomorphisme entre $P=A\otimes\mathcal W\otimes\mathcal K$ et $Q=B\otimes\mathcal W\otimes\mathcal K$. Ici $\mathcal W$ est l’algèbre de Razak–Jacelon et $\mathcal K$ celle des opérateurs compacts sur $\ell^2(\mathbb N)$. L’isomorphisme de cônes préserve la topologie canonique, l’addition, zéro et la multiplication par tout réel strictement positif. Une fois la correspondance de traces transportée en $F:T(Q)\to T(P)$, il existe un même isomorphisme $\Phi:P\to Q$ tel que $\tau\circ\Phi=F(\tau)$ pour **tout** poids de trace $\tau$ de $Q$. La preuve construit des applications dans les deux sens et les ajuste sur des ensembles finis de plus en plus grands avant de passer à la limite. L’énoncé ne fixe ni codage fini des algèbres ni taille d’entrée. [M1, p. 2, théorème 1.1 et équations (1.1)–(1.2) ; p. 59–60, théorème 8.5.] [Manuscrit à la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026.pdf)

## Une étape vérifiable du cycle 36

**Fait du manuscrit.** À tout idéal fermé bilatère $I$, M1 associe un poids $\tau_I$ valant zéro sur les éléments positifs de $I$ et l’infini sur les autres éléments positifs. La preuve de la proposition 2.2 reconnaît les inclusions par l’addition de ces poids. En effet, $I\subseteq J$ équivaut à $\tau_I+\tau_J=\tau_I$. [M1, p. 2, équation (1.1) ; p. 9, preuve de la proposition 2.2.]

**Fait du laboratoire.** Après projection des variables privées d’un anneau, les agents remplacent 871 clauses par deux clauses sur trois ports. Avec la garde $x_1$ fausse, les deux autres ports doivent être égaux. Avec la garde vraie, ils sont libres. [Rapport du cycle 36, section « Les ports qui gouvernent le bloc »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md)

**Traduction et calcul.** Prenons pour algèbre les fonctions complexes sur les huit triplets de bits. À un ensemble $S$ de triplets permis, associons l’idéal $I_S$ des fonctions nulles hors de $S$. Le poids de M1 s’annule sur l’indicatrice d’un triplet exactement quand ce triplet est permis. Le poids somme de deux clauses s’annule donc exactement sur les indicatrices des triplets communs à leurs deux supports. J’ai énuméré les huit lignes. La clause $x_1\lor x_2\lor\neg x_3$ exclut uniquement 001, et $x_1\lor\neg x_2\lor x_3$ uniquement 010. La somme des poids s’annule aux six autres triplets, exactement ceux de la relation $x_1\lor(x_2=x_3)$.

**Verdict.** L’addition des poids fournit une seconde écriture exacte du contrôle des deux clauses finales de CYC-0036. Elle suppose les ports étiquetés et les clauses déjà obtenues. Elle ne découvre ni la projection des 871 clauses ni un gain de calcul. Sur $b$ ports, la table explicite de cette vérification compte $2^b$ lignes.

## Portée des contrôles

J’ai confronté le texte paginé aux images des énoncés des pages PDF 2, 9 et 59, puis relu la preuve finale page 60 pour contrôler le sens du transport. La contre-lecture distingue l’accord des six lignes permises de la découverte du bloc qui les produit. L’index Lean recense trois déclarations sur l’existence du poids d’idéal et le transport des idéaux de finitude et de nullité. Il ne fournit ici aucune déclaration identifiée comme le théorème 8.5 entier. Aucune compilation locale ni vérification d’un journal de compilation externe n’a été effectuée. La lecture et le calcul de huit lignes proviennent d’un seul lecteur, sans audit indépendant du manuscrit. [Index Lean figé, entrées sur le transport des idéaux](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml#L1903-L1913)

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026.pdf) et les passages où il emploie ces travaux.

La [liste complète des 26 travaux](../../../laboratoire/02_LITERATURE/cone-des-traces-et-stabilisation-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous interviennent dans les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| George A. Elliott, Leonel Robert et Luis Santiago, [*The cone of lower semicontinuous traces on a C∗-algebra*](<https://arxiv.org/abs/0805.3122v2>) | 2011 | [M1, réf. ERS11, p. 8, 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026.pdf#page=8). Donne la topologie compacte du cône et ses limites qui restituent les idéaux de finitude et de nullité. | à verser |
| Leonel Robert, [*The cone of functionals on the Cuntz semigroup*](<https://arxiv.org/abs/1102.1451v4>) | 2013 | [M1, réf. Rob13, p. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026.pdf#page=8). Donne la réalisation réelle du semi-groupe de comparaison par des fonctions sur le cône des traces. | à verser |
| Man-Duen Choi et Edward G. Effros, [*The completely positive lifting problem for C∗-algebras*](<https://annals.math.princeton.edu/1976/104-3/p08>) | 1976 | [M1, réf. CE76, p. 52, 55, 58](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026.pdf#page=52). Relève les applications complètement positives contractantes en une suite d’applications vers l’algèbre cible. | à verser |
| James Gabe, [*Classification of O∞-stable C∗-algebras*](<https://arxiv.org/abs/1910.06504v3>) | 2024 | [M1, réf. Gab24, p. 32–33, 50, 55](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026.pdf#page=32). Inspire la stratégie par coin plein et intervient dans l’unicité stable des applications. | à verser |
| Alin Ciuperca, Thierry Giordano, Ping Wong Ng et Zhuang Niu, [*Amenability and uniqueness*](<https://arxiv.org/abs/1207.6741v1>) | 2013 | [M1, réf. CGNN13, p. 28–29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026.pdf#page=28). Passe des conjugaisons unitaires faibles aux conjugaisons fortes pour les représentations. | à verser |
| Norio Nawata, [*A characterization of the Razak–Jacelon algebra*](<https://arxiv.org/abs/2008.10235v3>) | 2023 | [M1, réf. Naw23, p. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026.pdf#page=9). Identifie le carré tensoriel de l’algèbre stabilisante à cette algèbre. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-301/README.md`](../../../fiches/openai-math-301/README.md)
