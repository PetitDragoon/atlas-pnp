# Masse sous nu des fonctions qui ignorent une variable (borne inferieure exacte de Delta et de 1-r).
import pickle,sys
n=int(sys.argv[1]); best=pickle.load(open(sys.argv[2],"rb")); N=1<<n
def ignores(f,i): return all(((f>>x)&1)==((f>>(x^(1<<i)))&1) for x in range(N))
for j in range(1,max(best.values())+1):
    E=[f for f,c in best.items() if c<=j]
    k=sum(1 for f in E if any(ignores(f,i) for i in range(n)))
    print(n,j,len(E),k,round(k/len(E),4))
