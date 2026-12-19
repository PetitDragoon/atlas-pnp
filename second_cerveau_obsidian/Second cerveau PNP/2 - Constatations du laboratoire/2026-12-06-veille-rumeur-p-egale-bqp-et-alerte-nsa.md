---
aliases:
  - "Veille · La rumeur « OpenAI a démontré P = BQP » et l'alerte cryptographique de la NSA (décembre 2026)"
origine: "laboratoire"
releve: "2026-12-05"
source: "fiches/2026-12-06-veille-rumeur-p-egale-bqp-et-alerte-nsa.md"
---

# Veille · La rumeur « OpenAI a démontré P = BQP » et l'alerte cryptographique de la NSA (décembre 2026)

Statut — Veille. Rumeur non vérifiée, confrontée aux sources publiques lues le 5 décembre 2026 par quatre agents de lecture et par la direction. Les pages de la NSA ont renvoyé une erreur 403 et l'avis en PDF n'a pas été ouvert : leur texte n'est connu que par la presse, Valsorda et Aaronson. L'article du Financial Times et celui de The Information sont payants et n'ont été lus que par des résumés. Les conséquences notées `[Inférence]` sont de la direction, non auditées.  
Relevé — 2026-12-05  
Mots-clés — P = BQP, BQP, simulation classique du calcul quantique, Shor, factorisation, logarithme discret, courbes elliptiques, P-256, X25519, Ed25519, P-384, RSA-3072, NSA, CNSA 2.0, ML-KEM, ML-DSA, Module-LWE, réseaux euclidiens structurés, algorithme galactique, Godel Terminal, Shkreli, rumeur, relativisation, oracle de Simon
Concepts — oracles, barriere, verification, meta

## Questions et réponses

**OpenAI a-t-il démontré que P = BQP ?** Rien ne l'atteste au 5 décembre 2026. L'affirmation vient d'un message de Martin Shkreli, publié le 4 décembre 2026 sur X, qui cite des sources anonymes relayées par Godel Terminal, une plateforme que la presse dit cofondée par lui. Aucun article, aucun communiqué et aucune preuve ne parle de P = BQP : ni OpenAI, ni la NSA, ni le NIST. Le dépôt public d'OpenAI Math n'a reçu aucun ajout depuis le 27 novembre.

**Qu'est-ce qui est vrai dans le bruit autour de cette rumeur ?** Trois faits. Le 2 décembre 2026, la NSA a demandé aux systèmes de sécurité nationale de passer immédiatement au chiffrement post-quantique, en invoquant des découvertes signalées par des entreprises d'IA de pointe. Le 30 novembre, Anthropic a publié un algorithme quantique quasi polynomial contre Module-LWE de petit rang, jugé purement théorique. Le 3 décembre, le Financial Times a écrit qu'OpenAI et Anthropic avaient informé en privé les autorités, sans que RSA-2048 soit compromis.

**Pourquoi l'avis de la NSA ne ressemble-t-il pas à P = BQP ?** `[Inférence]` Un algorithme classique qui simule le calcul quantique rendrait polynomiaux la factorisation et le logarithme discret, sur toutes les courbes elliptiques comme sur RSA. Or l'avis garde RSA-3072 et P-384 pour les racines de confiance, et ne vise que les courbes autres que P-384 et P-521. Ce tri évoque une attaque concrète contre les courbes de 256 bits, comme le lit Valsorda, pas un effondrement asymptotique.

## En mots simples

Une vraie tempête s'annonce : la NSA demande de changer de serrures, et elle dit que des laboratoires d'IA lui ont montré pourquoi. Sur cette alerte, quelqu'un raconte ce qu'il y aurait dans le nuage, sans l'avoir vu ni le montrer. Son récit ne colle pas avec les consignes de la NSA : si toutes les serrures d'un même modèle étaient cassées, on ne garderait pas la grande taille de ce modèle. Pour le carnet, la rumeur ne change rien. L'alerte, en revanche, est un fait. Et une preuve de P = BQP, si elle existait, aurait forcément franchi la barrière de la relativisation.

## Ce que la rumeur affirme et ce que P = BQP impliquerait

- **Le message.** Selon le relais de Bitcoin News sur X et les reprises de presse, Shkreli (2026) annonce qu'OpenAI a révélé P = BQP au renseignement américain. L'algorithme serait « galactique », c'est-à-dire trop lent en pratique. Les systèmes cryptographiques actuels ne « survivraient pas à la tempête ». Il ajoute ensuite une « cassure pratique » de la courbe P-256. La presse rapporte ses conflits d'intérêts déclarés : il détient des actions OpenAI, et sa compagne a travaillé sept ans chez OpenAI.
- **Conséquences connues de P = BQP.** La factorisation et le logarithme discret sont dans BQP (Shor 1997). Le logarithme discret sur une courbe elliptique l'est aussi (Proos et Zalka 2003). P = BQP les mettrait donc dans P : RSA, Diffie–Hellman et toutes les courbes, P-256, P-384, P-521, X25519 et secp256k1 comprises, tomberaient asymptotiquement. Comme BPP ⊆ BQP (Bernstein et Vazirani 1997), P = BQP donnerait aussi P = BPP.
- **Ce que P = BQP n'impliquerait pas.** Ni P = NP, ni la chute du chiffrement symétrique ou des fonctions de hachage. Aucun algorithme quantique polynomial n'est connu contre LWE en général : les réseaux euclidiens resteraient debout, sauf ce que l'on sait déjà faire quantiquement.
- `[Inférence]` **Un croisement à surveiller.** Par rembourrage, P = BQP ferait descendre aux machines classiques les algorithmes quantiques en temps quasi polynomial. L'algorithme d'Anthropic contre Module-LWE de petit rang deviendrait alors classique quasi polynomial. Il resterait galactique pour les paramètres de ML-KEM et de ML-DSA, dont la dépendance au rang est exponentielle.
- **Le mot « galactique » se contredit.** Un algorithme galactique ne casse rien en pratique. À lui seul, il ne peut pas expliquer l'urgence de la NSA ni une « cassure pratique » de P-256.

## Ce qui est vérifié

| Date (2026) | Fait | Source lue |
|---|---|---|
| 16 nov. | Anthropic transmet ses résultats sur les réseaux à des membres du CIRG | Fortune et CSO Online, d'après le CIRG |
| 24–30 nov. | Aaronson évoque des rumeurs de « bombes » cryptographiques. Le 30 novembre, il dit n'avoir « aucune information précise », seulement des rumeurs sans traçabilité | Aaronson (2026), blog, billets « Now It Can Be Told » (30 nov.) et « Facts only » (2 déc.) |
| 30 nov. | Anthropic publie quatre articles avec formalisation Lean. Le principal donne un algorithme quantique en n^{poly(k)·log n} contre Ring- et Module-LWE de rang k fixé | Anthropic (2026), dépôt `anthropics/formal-math`, dossier `lattices` ; CIRG (2026) |
| 30 nov. | Le CIRG, 21 cryptographes, juge l'attaque bien plus coûteuse que les meilleures attaques connues, elles-mêmes hors de portée. Une note distingue ce résultat de la réfutation de l'ETH par OpenAI, liée à des attaques classiques légèrement sous-exponentielles contre les réseaux structurés | CIRG (2026) |
| 1er déc. | Cloudflare : la recherche est « purement théorique » et ne touche pas les systèmes déployés. Le 3 décembre, Cloudflare avance son passage complet au post-quantique de 2029 à 2027 | Aumasson, Galicer et Westerbaan (2026) |
| 2 déc. | Communiqué et avis de la NSA : passage immédiat au post-quantique (CNSA 2.0 : ML-KEM-1024, ML-DSA-87) pour les systèmes de sécurité nationale. À signaler : les courbes autres que P-384 et P-521 pour ECDH, ECDSA et EdDSA. RSA-3072 ou P-384 restent admis pour les racines, RSA-2048 pour certains systèmes anciens. Aucune entreprise ni aucun algorithme cassé n'est nommé | NSA (2026), via The Register, VentureBeat, CNBC et Valsorda (2026). Texte original non lu (erreur 403) |
| 2 déc. | Déclaration commune de l'ONCD, de la NSA et de la CISA : ces avancées ne présentent pas de « menace immédiate et généralisée » | NSA, CISA et ONCD (2026), via la presse |
| 2 déc. | Valsorda lit dans l'avis une attaque probablement classique contre P-256, Ed25519 et X25519, puisque RSA n'est pas visé. La NSA ne l'a pas confirmé | Valsorda (2026) |
| 2 déc. | Déclaration commune d'Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI et Oracle en faveur de la migration. Elle ne décrit aucune découverte | Déclaration commune (2026), page d'Anthropic |
| 3 déc. | Le FT rapporte qu'OpenAI et Anthropic ont informé en privé les autorités. Ces découvertes ne compromettent pas RSA-2048 et ne sont pas les travaux d'Anthropic sur les réseaux. OpenAI ne commente pas | Financial Times (2026), via le résumé d'Investing.com |
| 4 déc. | Message de Shkreli sur P = BQP, puis sur P-256 | Reprises de presse et relais sur X. Message original non lu |

Détail relevé par deux relais : Aaronson et Valsorda citent l'avis de la NSA avec les mots « Frontier SI companies », là où la presse écrit « AI ». Le texte original n'a pas pu être lu pour trancher.

## Ce qui touche le carnet

- **Barrière.** `[Inférence]` Il existe des oracles A tels que P^A ≠ BQP^A (Simon 1997 ; Bernstein et Vazirani 1997), et même BQP^A ⊄ PH^A (Raz et Tal 2022). Une preuve de P = BQP serait donc non relativisante, comme toute solution du problème du millénaire. Voir la [[1 - Fiches de fond/02-relativisation|fiche 02]] et le [panorama](../../../laboratoire/02_LITERATURE/panorama-p-np/fondements-et-frontieres.md).
- **ETH.** La note du CIRG rattache la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|réfutation de l'ETH]] (famille [[3 - Veille OpenAI Math/openai-math-378|378]]) à des attaques classiques légèrement sous-exponentielles contre les réseaux structurés. Rien ne dit que c'est la découverte transmise par OpenAI à la NSA. Une fiche sur ce lien attend une source primaire.
- **Synthèse quantique.** La [[3 - Veille OpenAI Math/openai-math-283|famille 283]] d'OpenAI synthétise toute opération unitaire avec un oracle booléen. Elle ne dit rien de la simulation classique : l'oracle y est libre et non construit.
- **Ce qui n'en sort pas.** La rumeur n'ouvre aucune transformation pour le carnet. Aucune piste n'est déclarée.
- Familles : réduction · sphère de départ : complexité et algorithmes (calcul quantique, simulation classique, P = BQP) · sphère visée : complexité et algorithmes (cryptographie : factorisation, logarithme discret, réseaux euclidiens) · `[Inférence]` annotation de forme du 11 décembre 2026 (chantier 1), tirée de cette section

## Ce que le carnet savait déjà

- Requête par les mots : `memoire.py mots "BQP"`. Aucune fiche ; seules deux lignes du panorama (Aaronson 2004, Raz et Tal 2022) mentionnent BQP.
- Requêtes par le sens :
  - « simulation classique efficace des calculs quantiques, P égale BQP, conséquences pour la cryptographie » : les familles d'OpenAI 283 (synthèse unitaire), 279 (factorisation exacte avec un jeu fini de portes quantiques), 284 (lectures nécessaires pour trouver un mot manquant) et 274 (parité et circuits quantiques de profondeur constante), sans rien sur P = BQP.
  - « annonces récentes d'OpenAI et d'Anthropic sur des résultats de complexité, rumeurs non vérifiées » : les fiches sur VP ≠ VNP, l'ETH et pequalnp, sans rien sur la cryptographie.
- La veille OpenAI Math du carnet (375 familles, relevées le 28 novembre) ne contient aucune famille sur la simulation classique du calcul quantique, ni sur les réseaux euclidiens en cryptographie.

## Pièces

- Communiqué de la NSA, 2 décembre 2026 : `https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/` (non lu, erreur 403). Avis : `https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF` (non ouvert).
- Déclaration ONCD, NSA et CISA : `https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/` (non lue, erreur 403).
- [Valsorda, « What to Make of the NSA Advisory »](https://words.filippo.io/nsa-advisory/) · [CIRG, évaluation initiale](https://cirg.org/statements/1/) · [Cloudflare, « Post-quantum cryptography is still safe »](https://blog.cloudflare.com/pq-is-still-safe) · [Articles d'Anthropic sur les réseaux](https://github.com/anthropics/formal-math/blob/main/lattices/README.md) · [Déclaration commune des entreprises](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) · [Blog d'Aaronson](https://scottaaronson.blog/)
- Presse : [The Register](https://www.theregister.com/security/2026/12/02/nsa-pushes-post-quantum-cryptography-but-quantum-computers-not-the-cause/5314095) · [VentureBeat](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers) · [CNBC](https://www.cnbc.com/2026/12/02/nsa-post-quantum-cryptography-ai-risk.html) · [Fortune](https://fortune.com/2026/12/02/days-after-anthropics-cryptography-breakthrough-the-nsa-urges-national-security-systems-to-speed-up-quantum-safe-upgrades/) · [CSO Online](https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html) · [Investing.com, résumé du FT](https://www.investing.com/news/stock-market-news/more-details-emerge-on-ai-encryption-discoveries-behind-nsa-warning-5065338) · [OfficeChai, sur le message de Shkreli](https://officechai.com/ai/martin-shkreli-claims-openai-has-disclosed-a-pbqp-result-to-us-intelligence-says-p-256-curve-has-a-practical-break/) · [Relais de Bitcoin News sur X](https://x.com/BitcoinNewsCom/status/2128948344324333604)
- Dépôt public `openai/math` : aucun commit depuis le 27 novembre 2026 (interrogation de l'API GitHub, 5 décembre 2026).

## Liaisons

- éclaire : [[1 - Fiches de fond/02-relativisation|Deux oracles donnent deux réponses à P contre NP]] (illustre par le cas P = BQP, que des oracles séparent, la barrière de relativisation décrite dans)
- compare : [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|Résolution · Peut-on compter les solutions d’une formule à clauses courtes en temps sous-exponentiel ?]] (rapproche, d'après une note du CIRG, des attaques classiques contre les réseaux structurés la réfutation de l'ETH établie dans)
- compare : [[3 - Veille OpenAI Math/openai-math-283|Famille 283 · Synthétiser une opération quantique à partir d’un oracle booléen]] (compare la simulation classique du calcul quantique, objet de la rumeur, à la synthèse unitaire avec oracle booléen de)

## Liens Obsidian

- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-06-veille-rumeur-p-egale-bqp-et-alerte-nsa.md`](../../../fiches/2026-12-06-veille-rumeur-p-egale-bqp-et-alerte-nsa.md)
