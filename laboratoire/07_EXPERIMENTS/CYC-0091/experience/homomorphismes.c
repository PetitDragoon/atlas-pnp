/* CYC-0091, expérimentateur, E2 : recherche exhaustive d'un homomorphisme G_{k,r} -> G_{k2,r2}.
 * Si psi : H -> G est un homomorphisme, x_{w,a} -> x_{psi(w),a} envoie P(H) dans P(G),
 * donc une réfutation de H de degré d donne une réfutation de G de degré <= d.
 * Retour arrière, domaines en masques de bits, filtrage en avant, choix du domaine le plus petit.
 * L'image de z est fixée à un représentant d'orbite de la cible (z', ou (0,i) pour chaque niveau i),
 * ce qui est sans perte (rotations de la cible). Revérification de toutes les arêtes à la fin.
 * Usage : homomorphismes k r k2 r2 [plafond_noeuds]
 * Compilation : cc -O2 -o homomorphismes homomorphismes.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int N, M, nA, nB; static u64 A[64], B[64]; static int img[64]; static long long noeuds=0, plafond;
static void graphe(int k, int r, int *Nn, u64 *adj){
  int n=2*k+1; *Nn=n*(r+1)+1; int z=*Nn-1;
  for(int i=0;i<*Nn;i++) adj[i]=0;
  #define S(j,i) ((i)*n+((((j)%n)+n)%n))
  #define AR(a,b) do{ adj[a]|=1ULL<<(b); adj[b]|=1ULL<<(a);}while(0)
  for(int j=0;j<n;j++){ AR(S(j,0),S(j+1,0)); for(int i=0;i<r;i++){ AR(S(j,i),S(j+1,i+1)); AR(S(j+1,i),S(j,i+1)); } AR(z,S(j,r)); }
}
/* image d'un ensemble par le voisinage de la cible */
static inline u64 voisins(u64 set){ u64 r=0; while(set){ int b=__builtin_ctzll(set); set&=set-1; r|=B[b]; } return r; }
static int rec(u64 *dom, int placed){
  if(++noeuds>plafond) return -1;
  if(placed==N) return 1;
  int best=-1, bc=999;
  for(int v=0;v<N;v++) if(img[v]<0){ int c=__builtin_popcountll(dom[v]); if(c<bc){ bc=c; best=v; } }
  if(bc==0) return 0;
  int v=best; u64 d=dom[v];
  while(d){
    int x=__builtin_ctzll(d); d&=d-1;
    u64 nd[64]; for(int w=0;w<N;w++) nd[w]=dom[w];
    nd[v]=1ULL<<x; img[v]=x;
    int ok=1; u64 t=A[v];
    while(t){ int w=__builtin_ctzll(t); t&=t-1; if(img[w]>=0){ if(!((B[x]>>img[w])&1)){ ok=0; break; } } else { nd[w]&=B[x]; if(!nd[w]){ ok=0; break; } } }
    if(ok){ int r=rec(nd,placed+1); if(r!=0) return r; }
    img[v]=-1;
  }
  return 0;
}
int main(int argc, char**argv){
  int k=atoi(argv[1]), r=atoi(argv[2]), k2=atoi(argv[3]), r2=atoi(argv[4]);
  plafond = argc>5? atoll(argv[5]) : 2000000000LL;
  graphe(k,r,&N,A); graphe(k2,r2,&M,B); nA=2*k+1; nB=2*k2+1;
  int reps[64], nr=0; reps[nr++]=M-1; for(int i=0;i<=r2;i++) reps[nr++]=i*nB;
  for(int q=0;q<nr;q++){
    u64 dom[64]; u64 all=(M==64)?~0ULL:((1ULL<<M)-1);
    for(int v=0;v<N;v++){ dom[v]=all; img[v]=-1; }
    dom[N-1]=1ULL<<reps[q];
    int res=rec(dom,0);
    if(res<0){ printf("G_{%d,%d} -> G_{%d,%d} : PLAFOND de nœuds atteint (%lld), sans conclusion\n",k,r,k2,r2,noeuds); return 2; }
    if(res==1){
      for(int a=0;a<N;a++){ u64 t=A[a]; while(t){ int b=__builtin_ctzll(t); t&=t-1; if(!((B[img[a]]>>img[b])&1)){ printf("ERREUR de vérification\n"); return 3; } } }
      printf("G_{%d,%d} -> G_{%d,%d} : homomorphisme trouvé (%lld nœuds), revérifié sur toutes les arêtes\n",k,r,k2,r2,noeuds);
      for(int a=0;a<N;a++){ int b=img[a];
        if(a==N-1) printf("z"); else printf("(%d,%d)",a%nA,a/nA);
        printf("->"); if(b==M-1) printf("z "); else printf("(%d,%d) ",b%nB,b/nB); }
      printf("\n"); return 0;
    }
  }
  printf("G_{%d,%d} -> G_{%d,%d} : aucun homomorphisme (recherche complète, %lld nœuds)\n",k,r,k2,r2,noeuds);
  return 1;
}
