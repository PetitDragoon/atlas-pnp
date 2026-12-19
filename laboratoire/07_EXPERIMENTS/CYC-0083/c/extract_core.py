import sys
cnf,wit,core,ocnf,owit=sys.argv[1:6]
lines=[l for l in open(cnf)]
hdr=lines[0].split(); body=lines[1:]
W=open(wit).readlines()
ids=[int(l) for l in open(core)]
with open(ocnf,'w') as f:
    f.write("p cnf %s %d\n"%(hdr[2],len(ids)))
    for i in ids: f.write(body[i-1])
with open(owit,'w') as f:
    for i in ids: f.write(W[i-1])
