/* Commande : cc -O2 -o /tmp/session pz4.c && /tmp/session > sortie_pz4.txt
   Auditeur CYC-0097. P(Z4) (réunion, somme de Minkowski), n = 2 et 3, exhaustif.
   Histogramme de |D(z)|, D(z) = {a : H ⊕ u_a² ≠ H}, H = ⊕_{a≠b} u_a u_b. */
#include <stdio.h>
static int MK[16][16];
static int mk(int x, int y){int r=0;for(int i=0;i<4;i++)if(x>>i&1)for(int j=0;j<4;j++)if(y>>j&1)r|=1<<((i+j)%4);return r;}
int main(void){
  for(int x=0;x<16;x++)for(int y=0;y<16;y++)MK[x][y]=mk(x,y);
  for(int n=2;n<=3;n++){
    long hist[9]={0}; int N=1<<n; long tot=1L<<(8*n); int ex[6]={0}; int vu=0;
    for(long c=0;c<tot;c++){
      int Z[3][2];
      for(int i=0;i<n;i++){Z[i][0]=(c>>(8*i))&15;Z[i][1]=(c>>(8*i+4))&15;}
      int u[8];
      for(int a=0;a<N;a++){int v=1;for(int i=0;i<n;i++)v=MK[v][Z[i][(a>>(n-1-i))&1]];u[a]=v;}
      int H=0;
      for(int a=0;a<N;a++)for(int b=0;b<N;b++)if(a!=b)H|=MK[u[a]][u[b]];
      int d=0;
      for(int a=0;a<N;a++)if((H|MK[u[a]][u[a]])!=H)d++;
      hist[d]++;
      if(d==2&&!vu){vu=1;for(int i=0;i<n;i++){ex[2*i]=Z[i][0];ex[2*i+1]=Z[i][1];}}
    }
    printf("P(Z4) n=%d points=%ld histogramme:",n,tot);
    for(int k=0;k<=N;k++)if(hist[k])printf(" |D|=%d:%ld",k,hist[k]);
    printf(" ; premier point |D|=2 (masques Z10,Z11,...):");
    for(int i=0;i<2*n;i++)printf(" %d",ex[i]);
    printf("\n");
  }
  return 0;
}
