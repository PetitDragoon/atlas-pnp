import itertools
A=["00111","01011","01100","01101","10001","10010"]
A=[[int(c) for c in w] for w in A]
def alt_fails(n):
    k=n//2
    for odd in itertools.combinations_with_replacement(range(6),k+1):
        so=[sum(A[i][j] for i in odd) for j in range(5)]
        for ev in itertools.combinations_with_replacement(range(6),k):
            se=[sum(A[i][j] for i in ev) for j in range(5)]
            if all(a<=b for a,b in zip(so,se)): return odd,ev
    return None
for n in (1,3,5,7,9,11,13):
    print(n, alt_fails(n), flush=True)
