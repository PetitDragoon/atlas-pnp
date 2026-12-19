/* CYC-0091, expérimentateur, E4(a) : coupes équilibrées exactes du dual G* (programmation
 * dynamique sur une frontière, exacte).
 *
 * Entrée (stdin) : V M, puis M lignes "u v" (arêtes de G*, multiplicité permise : une ligne
 * par arête de G), puis V entiers : l'ordre de traitement des sommets.
 * Sortie : pour chaque s = 0..V, la plus petite coupe |E(S)| sur les S de taille s.
 * Exact : on énumère implicitement tous les S, la frontière garde l'état des sommets déjà
 * placés qui ont encore un voisin non placé.
 * Compilation : cc -O2 -o e4_coupe e4_coupe.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define INF 255
int main(void){
  int V, M; if(scanf("%d %d",&V,&M)!=2) return 1;
  int *eu=malloc(M*sizeof(int)), *ev=malloc(M*sizeof(int));
  for(int i=0;i<M;i++) if(scanf("%d %d",&eu[i],&ev[i])!=2) return 1;
  int *ord=malloc(V*sizeof(int)), *pos=malloc(V*sizeof(int));
  for(int i=0;i<V;i++){ if(scanf("%d",&ord[i])!=1) return 1; pos[ord[i]]=i; }
  /* poids w[a][b] */
  int *w=calloc((size_t)V*V,sizeof(int));
  for(int i=0;i<M;i++){ w[eu[i]*V+ev[i]]++; w[ev[i]*V+eu[i]]++; }
  /* dernier voisin de chaque sommet dans l'ordre */
  int *last=malloc(V*sizeof(int));
  for(int v=0;v<V;v++){ last[v]=pos[v]; for(int u=0;u<V;u++) if(w[v*V+u] && pos[u]>last[v]) last[v]=pos[u]; }
  int fr[64], f=0; /* frontière : sommets */
  int C=V+1;
  unsigned char *dp=malloc(C); memset(dp,INF,C); dp[0]=0; /* état vide, compte 0 */
  int fmax=0;
  for(int t=0;t<V;t++){
    int x=ord[t];
    /* nouvelle frontière avant projection : fr + x */
    int nf=f+1; if(nf>26){ fprintf(stderr,"frontière trop large (%d)\n",nf); return 2; }
    if(nf>fmax) fmax=nf;
    size_t ns=(size_t)1<<nf;
    unsigned char *nd=malloc(ns*C); memset(nd,INF,ns*C);
    int wx[64]; for(int i=0;i<f;i++) wx[i]=w[x*V+fr[i]];
    for(size_t s=0;s<((size_t)1<<f);s++){
      unsigned char *row=dp+s*C;
      int c0=0, c1=0; /* coût si x côté 0 / côté 1 */
      for(int i=0;i<f;i++){ if((s>>i)&1) c0+=wx[i]; else c1+=wx[i]; }
      for(int c=0;c<C;c++){ int val=row[c]; if(val==INF) continue;
        int a=val+c0; if(a<nd[s*C+c]) nd[s*C+c]=(unsigned char)(a>254?254:a);
        if(c+1<C){ int b=val+c1; size_t s1=s|((size_t)1<<f); if(b<nd[s1*C+c+1]) nd[s1*C+c+1]=(unsigned char)(b>254?254:b); } }
    }
    free(dp);
    fr[f]=x; f=nf; dp=nd;
    /* projection : retirer les sommets dont tous les voisins sont placés */
    int keep[64], nk=0; for(int i=0;i<f;i++) if(last[fr[i]]>t) keep[nk++]=i;
    if(nk<f){
      size_t ks=(size_t)1<<nk; unsigned char *pd=malloc(ks*C); memset(pd,INF,ks*C);
      for(size_t s=0;s<((size_t)1<<f);s++){ size_t s2=0; for(int i=0;i<nk;i++) if((s>>keep[i])&1) s2|=(size_t)1<<i;
        for(int c=0;c<C;c++){ unsigned char v=dp[s*C+c]; if(v<pd[s2*C+c]) pd[s2*C+c]=v; } }
      free(dp); dp=pd; int nfr[64]; for(int i=0;i<nk;i++) nfr[i]=fr[keep[i]]; memcpy(fr,nfr,sizeof(int)*nk); f=nk;
    }
  }
  if(f!=0){ fprintf(stderr,"frontière non vide à la fin\n"); return 3; }
  printf("frontiere_max %d\n",fmax);
  for(int c=0;c<C;c++) printf("%d %d\n",c,dp[c]);
  return 0;
}
