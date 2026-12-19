# VP ≠ VNP · Lecture de la preuve d'Anthropic

Source : `anthropics/formal-math`, dossier `vp-vnp`, branche `main`, lue le 29 novembre 2026. Article de 70 p., sans TeX. Texte extrait par Ghostscript : les symboles sont perdus, reconstitués par le contexte et le Lean. Pages = numéros imprimés.

## 1. Énoncé exact

**L'article affirme** (th. 1.1, p. 2) : il existe c > 0 absolue et, pour chaque caractéristique p, un seuil m₀. Sur tout corps de caractéristique p, pour m ≥ m₀, tout circuit pour HC_m, et pour PERM_m si p ≠ 2, a plus de m^(c(log₂ m)^(1/3)) = 2^(c(log m)^(4/3)) portes.

- Modèle (§1.3, p. 3-4) : circuit arithmétique général, liste de polynômes formels ; variables et constantes comptent comme portes. Aucune restriction de profondeur, de constantes ou d'annulations (p. 3).
- Corps : tous ; en caractéristique 2, seul HC, car le permanent y est le déterminant (p. 2).
- Conséquence : VP ⊊ VNP sur tout corps (cor. 1.2).
- Version approchée (déf. 1.3, th. 1.4, p. 2) : circuit sur k((ε)) calculant f + εg, g à coefficients dans k[[ε]]. Même borne, et VNP ⊄ adhérence de VP.
- m₀ non effectif ; exposant 1/3 non annoncé optimal (p. 2, 60).

**Lean** (`Statement.lean`, imprimé p. 11-12 ; annexe Q, p. 66-70). Couvert : `MainTheorem` (th. M.3), `MainTheoremApprox` et `SeparationClosure` (th. N.5), `Separation` (cor. M.4), `permanent_over_real` (th. L.1). Non couvert : la remarque N.6 (p. 64), qui déduit que le permanent n'est pas approché par des déterminants de taille m^(c(log m)^(1/3)), forme de la conjecture de Mulmuley et Sohoni. La fidélité des énoncés n'a été jugée que par des lecteurs IA (p. 66).

**Vérifié par moi** : `Challenge.lean` pose les cinq théorèmes avec `sorry`. `Solution.lean` les tire de `Paper.thm_allfields`, `thm_approx`, `cor_allclasses`, `thm_main`. `comparator.json` n'autorise que les trois axiomes standard et active le noyau nanoda. Le fichier téléchargé et le texte imprimé concordent à l'œil. Rien compilé.

## 2. Méthode

Structure : figure 1, p. 5. Le rattachement au catalogue « prouver une absence » est `[Inférence]`.

1. **Rangs changés en distances** (§2.2, p. 6-7 ; lemme A.3). Un tenseur de rang ≤ s à travers une coupure se restreint à un réseau de fils par deux « hubs ». Un *point spectral*, variante du spectre asymptotique de Strassen, le mesure par une longueur métrique. *Catalogue* : monotone spectral multiplicatif, rang.
2. **Courbure négative** (p. 8 ; th. C.1). Une identité entière pour deux fils croisés donne l'inégalité de Bruhat–Tits : les « prix » sont des espaces CAT(0). *Catalogue* : estimation.
3. **Dichotomie** (th. D.2, p. 29-31). Soit le cas plat (toute configuration euclidienne finie est un prix), soit le cas contractant. Preuve par compacité. On ignore lequel vaut, même sur ℝ (p. 6). *Catalogue* : compacité.
4. **Cas plat** (§2.3, p. 8-9). Le polynôme du réseau complet G_{n,ℓ} est une somme de clauses. Il se réduit au permanent (lemme E.3) ou à HC (prop. M.2). Un circuit à s portes l'écrit en termes de rang ≤ s sur des coupures équilibrées (lemme E.4, idée de la réduction de profondeur). Des hubs euclidiens forcent log s ≥ ℓn^(3/2)/16. *Catalogue* : réduction, rang, goulot d'information.
5. **Cas contractant, étapes 1-4** (§2.4, p. 9). Inégalité de Poincaré sur les groupes unitriangulaires sur F₂ (th. F.6). La dualité de Strassen, un Positivstellensatz, en tire des identités, les « lois de reroutage » (th. G.2). Puis réseaux en arbres (th. H.2). Enfin, tout calcul non déterministe pondéré se découpe en morceaux courts listés vite (th. J.4). Sans circuit ni permanent. *Catalogue* : certificat dual, goulot.
6. **Accélérateurs et diagonale** (annexe K, p. 55-59). Un petit circuit pour le permanent donne un circuit pour Φ, somme sur les exécutions d'un automate universel. Sa partie de bas degré s'évalue par arbres d'analyse (lemme K.2) : un « accélérateur », qui nomme les constantes sans calculer avec elles. Puis réduction à un corps fini (Nullstellensatz), transport à toutes les échelles supérieures (prop. K.5). Un programme appliqué à lui-même donne v = 1 + v, impossible (th. K.6). L'article parle de « diagonalisation indirecte » (p. 59). *Catalogue* : diagonalisation, degré.

**Questions précises** :
- *Compression* : zéro occurrence du mot. Le plus proche est l'accélération par découpage (J.4, K.5). `[Inférence]` C'est sans doute ce que vise le signalement de la fiche 12.
- *Diagonalisation* : étape 6 seulement.
- *Rang* : étapes 1 et 4, mais la mesure finale est un point spectral (p. 3).
- *Degré* : lemme K.2.
- *Géométrie* : partout, mais métrique (CAT(0), Poincaré), non algébrique.
- *Représentations* : non, dit l'article (p. 3). L'annexe F fait agir un groupe sur un espace CAT(0), dans l'esprit de la propriété (T) (p. 41).

**Vérifié par moi** : avec n = k² et ℓ = 100k (p. 9), log m ≈ nℓ = 100k³ et log s ≥ 100k⁴/16 ≈ (log m)^(4/3). L'exemple booléen du §2.5 est juste : (x₁₁² − x₁₁)x₂₁⋯x_{n1} a pour partie multilinéaire −x₁₁x₂₁⋯x_{n1}.

## 3. Barrières, selon l'article (p. 3)

- **Rang** : les méthodes de rang échouent sur le rang tensoriel [EGOW18], d'où les points spectraux.
- **Preuves naturelles** : les points spectraux sont « not explicit at all », obtenus par Zorn. L'article cite la barrière algébriquement naturelle, avec indices dans les deux sens, sans prétendre la contourner.
- **Relativisation, algébrisation** : « We have not analysed ».
- **Mulmuley** : ni représentations ni orbites, mais la cible est touchée par N.6, non formalisée.

`[Inférence]` Trois raisons possibles, que l'article n'affirme pas :
- le point spectral n'est ni constructif ni dense ;
- les étapes « C » lisent le polynôme formel de chaque porte, sans boîte noire ;
- l'avis non uniforme est neutralisé en montant à une échelle où il est court (p. 55).

## 4. Passage au booléen

**L'article affirme** :
- Pas de conséquence sur P contre NP (p. 1). Aucune implication VP ≠ VNP ⇒ P ≠ NP connue ; la réciproque vaut sous l'hypothèse de Riemann généralisée (p. 4).
- Les substitutions vers le permanent envoient {0,1} sur {0,1} : elles ne sont pas l'obstacle. La preuve casse aux étapes « C ». Le lemme E.4 lit la partie multilinéaire, le lemme K.2 la partie de bas degré. Un circuit booléen peut calculer HC + Σ(x² − x)g, dont ces parties ignorent HC (§2.5, p. 10).
- Un grand circuit booléen ne peut remplacer le programme réfuté, faute de pouvoir l'exécuter plus vite que porte par porte (p. 10).

## 5. Pour le carnet

Le carnet a **cinq** fiches de blocage du 29 novembre, pas trois ; je les ai toutes lues. Tout ici est `[Inférence]`.

- **Borne à toute longueur** : contact fort. L'article obtient « pour tout m ≥ m₀ » : une accélération à une seule échelle se propage à toutes les supérieures (K.5 ; « used at one scale only », p. 59). Ce transport tient à l'universalité de Φ.
- **Témoin choisi par oracle** : contact moyen. Aucun témoin n'est choisi : on somme sur toutes les exécutions, puis on réduit dans un corps fini. L'analogue booléen viserait le comptage modulaire, pas E.
- **Certificat qui paie les recouvrements** : contact faible. J.4 découpe une somme en produits sans inclusion-exclusion, mais pour des calculs, pas des CNF.
- **Indiscernables sans noms**, **point d'appui qui grandit** : aucun contact.
- **Fiche 16** : cohérente avec la figure 3 (p. 9) ; le rang sur coupures équilibrées ne suffit que si beaucoup de fils traversent.
- **Famille 379** : M1 d'OpenAI construirait sur tout corps un prix pour des sites hilbertiens, ce qui ressemble à l'hypothèse plate. À confronter avec le lecteur B.

**Question vérifiable** : le langage W de CYC-0062 admet-il une variante rembourrée, où un solveur rapide à une longueur N en donne un à toute longueur N' ≥ N, avec perte explicite, comme K.5 ? Critère : le témoin C-429 doit être exclu par construction.

**Contrôle d'audit** : la remarque D.3 (p. 31) dit que √rk(x − x′) sur Mat₃(F₂) est un prix non euclidien. Le critère de Schoenberg sur 512 points le teste.

## 6. Niveau de lecture

- **Lu en entier** : §1-3 (p. 1-12) ; p. 17 et tableau 1 ; annexes D (p. 29-31), K, L, M (p. 55-62), Q (p. 66-70) ; notice ; `Statement`, `Challenge`, `Solution`, `comparator.json`.
- **Survolé** : E.1-E.2 (p. 31-33) ; N et N.6 (p. 62-64) ; débuts de F et J ; références.
- **Non lu** : annexes A, B, C, E.3-E.6, corps de F à J, N.1-N.4, O, P ; dossiers Lean `Paper/`, `NS1/`, `Nc/`, `Ov/`.
- Formules non relues sur rendu PDF. Quatre preuves (I.1, H.2(d)(e), J.3, N.4) ne sont complètes qu'en Lean (p. 17) ; le cas contractant en dépend.

## Requêtes faites au carnet

- `sens "VP VNP permanent déterminant"` : fiches 12, 108, 379 et leurs liens.
- `mots "diagonalisation"` : fiches 02, 12, « prouver une absence », blocage « borne à toute longueur », qui devient le contact principal.
- `sens "barrière preuves naturelles algébrisation"` : fiches 02, 03, 04, 07, 14, 15 et 16, la seule utile ici.
- `mots "spectre asymptotique"` : familles 178 et 282, sans rapport.
- `mots "rang"` : fiches 16, 15 ; le reste hors sujet.
- `sens "accélération programme non déterministe découpage calcul"` : aucune correspondance.
