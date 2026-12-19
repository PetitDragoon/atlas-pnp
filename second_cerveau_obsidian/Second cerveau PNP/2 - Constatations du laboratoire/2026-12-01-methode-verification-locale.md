---
aliases:
  - "Méthode · Quelle propriété du calcul expliquerait que certains théorèmes échouent dans des mondes à oracle ?"
origine: "laboratoire"
releve: "2026-12-01"
source: "fiches/2026-12-01-methode-verification-locale.md"
---

# Méthode · Quelle propriété du calcul expliquerait que certains théorèmes échouent dans des mondes à oracle ?

Statut — Fiche de méthode du 1er décembre 2026. Position d’Arora, Impagliazzo et Vazirani lue telle que la rapporte Fortnow 1994 (section 5.2), et réponse de Fortnow lue dans son article par extraction de texte. Le manuscrit de 1992 n’a pas été lu.  
Relevé — 2026-12-01  
Mots-clés — vérification locale, local checkability, Cook–Levin, vérifieur de preuve, quantification universelle, PFCHK, relativisation, accès à l’oracle, modèle par pointeurs, propriétés algébriques, Arora, Impagliazzo, Vazirani, Fortnow, logique, une propriété de représentation du calcul  
Concepts — transfert, oracles, barriere, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 1)

## Questions et réponses

**Quelle propriété du calcul pourrait expliquer que certains théorèmes vrais sont faux dans des mondes à oracle ?** Une candidate est la vérification locale : un calcul se vérifie par un examen de petits morceaux de son tableau d’exécution, chacun en temps logarithmique. Un oracle ordinaire casse cette propriété, car une question posée à l’oracle peut être longue. Si les théorèmes non relativisants reposaient sur elle, elle serait la clé pour franchir la barrière.

**Que soutiennent Arora, Impagliazzo et Vazirani, et que leur répond Fortnow ?** Arora, Impagliazzo et Vazirani montrent, par le théorème de Cook–Levin, que NP coïncide avec la classe des langages vérifiables par un vérifieur universel en temps logarithmique, et concluent que cette vérification locale ne relativise pas. Fortnow répond que leur accès à l’oracle est trop faible : avec un accès par pointeurs vers la preuve, NP^A = PFCHK^A(log n) pour tout oracle A (théorème 5.5). Il soutient plutôt que ce sont les propriétés algébriques qui ne relativisent pas.

**Que reste-t-il de cette piste ?** Une question de modèle : le statut dépend de la façon dont on autorise la machine à interroger l’oracle. La thèse algébrique de Fortnow a été formalisée plus tard par l’algébrisation, qui montre à son tour les limites de l’arithmétisation.

## En mots simples

Certains théorèmes sont vrais dans le monde réel mais faux dans des mondes imaginaires où les machines disposent d’une boîte magique. On cherche ce que le monde réel a de plus. Une idée est qu’un calcul réel se vérifie morceau par morceau, en ne regardant chaque fois qu’un petit bout. Une boîte magique pourrait casser cette vérification par petits bouts. Mais si l’on permet à la machine de désigner un long passage de sa preuve au lieu de le recopier, la propriété revient même avec la boîte : la question est alors de savoir quel accès à la boîte est raisonnable.

## Ce qui a débloqué

- **Familles** — logique
- **Sphère d’accueil** — logique et preuve (vérifieurs à quantification universelle, axiomes du calcul)

| Problème | Sphère de départ | Sphère d’accueil | Fiche |
|---|---|---|---|
| Expliquer la non-relativisation des preuves interactives (thèse, discutée) | complexité et algorithmes | logique et preuve | cette fiche |
| IP = PSPACE, non relativisant | complexité et algorithmes | algèbre | [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation\|résolution IP = PSPACE]] |

- **Rapport aux barrières** — relativisation : échappe (Arora, Impagliazzo et Vazirani 1992, avec l’accès ordinaire à l’oracle par une bande de requête, rapporté par Fortnow 1994, section 5.2 ; discuté : Fortnow, théorème 5.5, montre que la propriété relativise avec un accès par pointeurs) ; preuves naturelles : sans objet (caractérisation de NP, pas une borne inférieure) ; algébrisation : non analysé

## Fonctionnement

1. Définir un vérifieur de preuve : machine à quantification universelle, avec accès direct à l’entrée et à la preuve ; PFCHK(t) est la classe des langages qu’un tel vérifieur décide en temps O(t).
2. Par Cook–Levin, NP = PFCHK(log n), le « théorème de vérification locale ».
3. Relativiser : avec une bande de requête, un vérifieur en temps logarithmique ne peut poser que des questions de longueur O(log n), d’où un oracle A avec NP^A ⊄ PFCHK^A(log n).
4. Avec un accès par pointeurs, la machine désigne un passage de la preuve comme requête, et l’égalité revient pour tout oracle.

## Hypothèses

- Le résultat dépend du modèle d’accès à l’oracle. Une conclusion sur la barrière n’a de sens qu’avec ce modèle précisé.

## Échecs connus et barrières

- Fortnow 1994 donne une preuve contraire dans un modèle plus robuste (théorème 5.5). C’est une réfutation de la thèse dans ce modèle, pas dans le modèle d’origine.
- Fortnow montre que IP = PSPACE tient relativement aux extensions algébriques de langages arbitraires (section 5.3), ce qui déplace l’explication vers l’algèbre. L’algébrisation d’Aaronson et Wigderson prolonge cette idée.

## Variantes et combinaisons

- Fortnow (section 5.1) montre aussi que le théorème PCP ne relativise pas, en un sens fort.

## Sources

- L. Fortnow, « The Role of Relativization in Complexity Theory », *Bulletin de l’EATCS*, 1994, introduction, sections 5.1 à 5.3, théorème 5.5 `[lu]` (extraction de texte).
- S. Arora, R. Impagliazzo, U. Vazirani, « Relativizing versus nonrelativizing techniques: the role of local checkability », manuscrit 1992 `[résumé seulement]`, par Fortnow.
- Carte de la revue : [transformations et barrières](../../../laboratoire/02_LITERATURE/transformations-et-barrieres/2026-12-01-carte.md), argument 9 ; [[1 - Fiches de fond/02-relativisation|fiche 02 sur la relativisation]].

## Liaisons

- éclaire : [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|Résolution · Un vérificateur rapide peut-il se laisser convaincre de tout ce que calcule l’espace polynomial ?]] (éclaire le débat sur la non-relativisation de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-01-methode-verification-locale.md`](../../../fiches/2026-12-01-methode-verification-locale.md)
