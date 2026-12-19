# applique le controleur du laboratoire (verifier_lrat.py, CYC-0071) a une formule et une trace
import sys,importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location("vl",str(Path(__file__).resolve().parents[2]/"CYC-0071"/"verifier_lrat.py"))  # copie CYC-0083 : chemin relatif (était absolu)
vl=importlib.util.module_from_spec(spec); spec.loader.exec_module(vl)
cl=[]
for l in open(sys.argv[1]):
    if l.startswith('p') or l.startswith('c'): continue
    v=list(map(int,l.split())); assert v[-1]==0; cl.append(tuple(v[:-1]))
print("verifier_lrat (labo): %d ajouts controles"%vl.verifier_lrat(cl,Path(sys.argv[2])))
