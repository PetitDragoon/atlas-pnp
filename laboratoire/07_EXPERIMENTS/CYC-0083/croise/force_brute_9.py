import itertools,time
A=["00111","01011","01100","01101","10001","10010"]
# lignes en chaînes, force brute sur 6^9, MAJ et ¬MAJ
t=time.time(); vm=vn=0
R=[[A[t][r] for t in range(6)] for r in range(5)]
for w in itertools.product(range(6),repeat=9):
    ws=[sum(1 for t in w if R[r][t]=='1') for r in range(5)]
    if all(x<=4 for x in ws): vm+=1
    if all(x>=5 for x in ws): vn+=1
print("force brute 6^9 : violations MAJ_9 =",vm,"; violations ¬MAJ_9 =",vn,"; %.1f s"%(time.time()-t))
