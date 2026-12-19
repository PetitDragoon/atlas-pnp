"""CYC-0096 · expérience : tableau récapitulatif depuis journaux/temoins.jsonl (dernière ligne par cible)."""

import json
import os

ICI = os.path.dirname(os.path.abspath(__file__))
res = {}
for l in open(os.path.join(ICI, "journaux", "temoins.jsonl")):
    r = json.loads(l)
    res[r["cible"]] = r
ordre = ["I3", "W", "Wc", "S", "U3", "W4", "W5", "I4", "I5"]
corps = ["Q", "3", "5", "7", "1000003", "2"]
for n in ordre:
    for c in corps:
        for suf in ("", "_r3", "_r4"):
            k = f"{n}_{c}{suf}"
            if k in res:
                r = res[k]
                ds = r.get("dual_sortie", "")
                prod = ds.split("produits=")[1].split()[0] if "produits=" in ds else "-"
                print(f"| {n}{' r=' + suf[2:] if suf else ''} | {'ℚ' if c == 'Q' else '𝔽' + c} | {r['D']} | "
                      f"{r.get('cert_termes')} termes, deg {r.get('cert_degre')}"
                      f"{', dén. ' + str(r['cert_denominateur']) if 'cert_denominateur' in r else ''} : "
                      f"{'vérifié' if r.get('cert_ok') else 'ÉCHEC'} | "
                      f"support {r.get('dual_support')}{', dén. ' + str(r['dual_denominateur']) if 'dual_denominateur' in r else ''}, "
                      f"{prod} produits : {'valide' if r.get('dual_ok') else 'ÉCHEC'} | {r['statut']} |")
