import sys
n,m=int(sys.argv[2]),int(sys.argv[3])
for line in open(sys.argv[1]):
    if line.startswith('#'): continue
    mono,val=line.split(); v=list(map(int,mono.split(',')))
    s=[]
    for i in range(m):
        for k in range(n):
            e=v[i*n+k]
            if e: s.append(f"x{i+1}{k+1}"+(f"^{e}" if e>1 else ""))
    for k in range(n):
        for j in range(m):
            e=v[m*n+k*m+j]
            if e: s.append(f"y{k+1}{j+1}"+(f"^{e}" if e>1 else ""))
    print(val," ".join(s))
