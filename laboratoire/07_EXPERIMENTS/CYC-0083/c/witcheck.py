"""Recalcul indépendant des clauses du noyau, à partir des témoins (mots cycliques), sans passer par les longueurs de plages.
usage: python3 witcheck.py n formule.cnf temoins.wit variables.var noyau.txt
Pour chaque clause du noyau : reconstruit le mot de types sur Z_n, vérifie que chaque colonne est dans A,
calcule les cinq lignes comme mots binaires, leur collier canonique par rotation minimale (force brute),
et compare l'ensemble des littéraux obtenus à la clause de la formule. f(0...0)=0 (ligne vide ignorée),
une ligne pleine rendrait la clause triviale (alors erreur)."""
import sys
n=int(sys.argv[1])
A=['00111','01011','01100','01101','10001','10010']
SEQ={1:(1,3,2),2:(1,6,5,2,3),3:(1,6,5,3,2),4:(1,6,3,4,2)}
cnf=[l.split() for l in open(sys.argv[2]) if not l.startswith('p')]
wit=[l.split() for l in open(sys.argv[3])]
assert len(cnf)==len(wit)
core=[int(l) for l in open(sys.argv[5])]
def neck(bits):
    s=bits+bits
    return min(s[i:i+n] for i in range(n))
def comp(bits): return ''.join('1' if c=='0' else '0' for c in bits)
# variables: id -> explicit set from runs
var_neck={}; neck_var={}
need=set(abs(int(x)) for i in core for x in cnf[i-1][:-1])
for l in open(sys.argv[4]):
    p=list(map(int,l.split())); vid=p[0]
    if vid not in need: continue
    runs=p[1:]
    bits=''.join(('1' if j%2==0 else '0')*r for j,r in enumerate(runs))
    assert len(bits)==n and sum(runs)==n
    c=neck(bits); cc=neck(comp(bits))
    assert c!=cc
    assert c not in neck_var and cc not in neck_var, "deux variables pour le meme collier"
    var_neck[vid]=c; neck_var[c]=vid; neck_var[cc]=-vid
assert need<=set(var_neck)
for i in core:
    cl=set(int(x) for x in cnf[i-1][:-1])
    w=list(map(int,wit[i-1])); s=w[0]; L=w[1:]
    seq=SEQ[s]; assert len(L)==len(seq) and all(x>=1 for x in L) and sum(L)==n
    word=[]
    for t,l in zip(seq,L): word+= [t]*l
    lits=set()
    for r in range(5):
        bits=''.join(A[t-1][r] for t in word)
        assert '1' in bits or True
        if '1' not in bits: continue          # f(vide)=0
        assert '0' in bits, "ligne pleine"
        c=neck(bits)
        lits.add(neck_var[c])
    assert lits==cl, (i,lits,cl)
print("OK: %d clauses du noyau recalculees a partir de leurs temoins; %d variables controlees"%(len(core),len(var_neck)))
