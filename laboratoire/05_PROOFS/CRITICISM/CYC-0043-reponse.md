# CYC-0043 · Réponse du rédacteur au contre-examen

28 novembre 2026. Cette réponse porte sur la démonstration d’empreinte SHA-256 `bba31d97a87a85e0bcc2310d921f7de99f2883cb03f760624e58f3c79114da7b` et sur le contre-examen d’empreinte `98ffc5b14263e46af11dc4627dd1b1368e6758477a248bd4a143214022eace17`.

## Correction du coefficient de uv

Au §3, l’affirmation que l’ANF de H contient toujours uv est fausse. Le témoin du contre-examen appartient à la construction du repère. En prenant g=b★⊕Q′, on a b★(0)=1 et Q′(0)=0, donc g(0)=1 et le coefficient de uv est zéro.

L’identité dans l’anneau des polynômes booléens est H=u(v OU g)=uv⊕ug⊕uvg. Si g=g(0)⊕Σ_m m, où m parcourt ses monômes non constants de coefficient un, alors

    H = g(0)u ⊕ (1⊕g(0))uv ⊕ Σ_m (um ⊕ uvm).

Les supports de u,v et g étant disjoints, chacun des monômes um et uvm subsiste avec coefficient un. Tout indice essentiel de g figure dans l’un au moins des m. Les monômes um relient ainsi chacun de ces indices à u. Comme g est multivarié, au moins un m existe, et uvm relie aussi v à u. H forme donc une unique composante sur ses variables essentielles, pour les deux valeurs de g(0). En outre u=0 annule H, u=1 donne v OU g, et aucune fixation de v ni d’une entrée de g ne donne un verdict constant. Les restrictions u=1,v=0 restituent g en économisant deux portes. L’admission de la grande famille dans R et le calcul des tailles utilisent ces propriétés, toutes démontrées par la formule corrigée.

## Capacité transférée et capacité économisée

Au repère, les huit types faibles de capacité positive du panel 5→6 portent ensemble 640L sources, un rayon normalisé 2ν et un solde exact nul. La famille faible du grand bloc a elle aussi un solde exact nul et porte un rayon normalisé A₋≥(3/2)|ρ₋|Λ/V. Comparer le filtre faible au seul retrait des classes de capacité nulle déplace donc 2ν sur le panel et 2ν+A₋ sur l’union de ces deux populations identifiées. D’autres classes faibles peuvent subsister dans le complément.

Si la somme à borner est Δ_I/V et si chaque capacité déplacée est réintégrée au même montant côté faible, les deux bornes demeurent celles d’avant le transfert. Le calcul signé des classes identifiées retranche ensuite 2ν+A₋ du rayon total. Si le secteur faible était facturé au forfait global η et que ce forfait est conservé intégralement, ce calcul seul ne modifie pas le forfait. Une estimation ventilée en ηN/V enlève le forfait propre de chaque population dont le solde est calculé et maintient le même traitement ailleurs.

Les gains par capacités sur les bornes basse et haute de Z sont respectivement 8794ν+A₊ et 4562ν+A₊. Sur Δ_I/V, ils sont 8796ν+A₊+A₋ et 4564ν+A₊+A₋, avec le même budget résiduel et les mêmes termes de CYC-0034. Le certificat indépendant par les masses compare deux enveloppes fondées sur la masse disponible. Le retrait 24Λ/V y dénombre douze sources au moins par classe de chacun des deux types. Les 12 partenaires hors couche servent au tri de K. Dans une intersection, une borne tierce plus serrée peut continuer à déterminer l’extrémité.

## Portée des vérifications

Le calcul quaternaire repose sur l’énumérateur B₂ de CYC-0039 et sur le calcul explicite des 256 positions de chacun des 254 types. Le contre-examen a vérifié séparément les récurrences combinatoires et les arrondis. Les d₊ et d₋ chiffrent la réduction minimale garantie par douze incidences. Les A₊ et A₋ désignent les capacités réellement retirées, également bornées au-dessus par K≤1024. Les témoins transportés au calendrier sont situés dans le grand bloc et ont solde nul à chaque longueur assez grande pour le couple c,β fixé. La borne o(n⁻¹ᐟ²) porte sur la masse de l’échantillon construit. Le solde de son complément reste ouvert.
