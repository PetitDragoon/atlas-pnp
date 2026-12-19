# Extrait un certificat homogene Z11^e = sum a_ij Z_ij + sum b_t (Z_tt - Z_11) en bidegre (e,e), petits cas.
import sys, itertools
from collections import defaultdict
exec(open('proto.py').read().split("n=int(sys.argv[1])")[0])
def solve(rows,tgt,p):
    piv={}  # col -> (row dict, combo dict)
    def reduce(r,cmb):
        r=dict(r); cmb=dict(cmb)
        while r:
            c=max(r)
            if c in piv:
                f=r[c]; pr,pc=piv[c]
                for cc,v in pr.items():
                    nv=(r.get(cc,0)-f*v)%p
                    if nv: r[cc]=nv
                    else: r.pop(cc,None)
                for cc,v in pc.items():
                    nv=(cmb.get(cc,0)-f*v)%p
                    if nv: cmb[cc]=nv
                    else: cmb.pop(cc,None)
            else: return r,c,cmb
        return r,None,cmb
    for idx,row in enumerate(rows):
        r,c,cmb=reduce(row,{idx:1})
        if c is None: continue
        inv=pow(r[c],p-2,p)
        piv[c]=({cc:v*inv%p for cc,v in r.items()},{cc:v*inv%p for cc,v in cmb.items()})
    r,c,cmb=reduce(tgt,{})
    return c is None, cmb
if __name__=="__main__":
    n=int(sys.argv[1]); p=int(sys.argv[2]); e=int(sys.argv[3])
    cols,rows,tgt=build(n,e,p)
    ok,cmb=solve(rows,tgt,p)
    print("dans J:",ok, "lignes utilisees:",len(cmb))
