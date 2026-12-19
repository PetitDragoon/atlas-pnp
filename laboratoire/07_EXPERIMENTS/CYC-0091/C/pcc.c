/* CYC-0091 explorateur C : calcul polynomial (PC), saturation de degre d, codage reduit (voir pc.py).
 * Fichier engendre a partir de nsc.c (en-tete commun).
 * Codage reduit : x_{v,3} = 1 - y_{v,1} - y_{v,2} ; quotient par l'ideal monomial
 * (y^2-y, y_{v1}y_{v2}, aretes monochromes en 1 ou 2) ; generateurs m*E_uv.
 * Symetrie : rotations d'ordre premier a p, reflexion, echange 1<->2 (ordre inversible mod p).
 * Refutation de degre d <=> une ligne se reduit a une constante non nulle.
 * Usage : nsc k r p d [limite_secondes] [nosym]
 * Sortie : une ligne de resultat. Code de retour 0.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

typedef unsigned __int128 u128;
static int K, R, P, D, NV, NC, ZV;
static int adjm[64][64];
static int NE; static int EU[512], EV[512];
static int NG; static int perm[128][128]; /* permutations des litteraux 0..2NV-1 */

static int idx(int v, int i){ int n=2*K+1; v%=n; if(v<0) v+=n; return i*n+v; }

/* ---------- table de hachage monome -> colonne ---------- */
typedef struct { u128 key; int id; } HE;
static HE *ht; static size_t hcap, hcnt;
static int *coldeg; static size_t ncol, colcap;
static size_t hh(u128 x){ uint64_t a=(uint64_t)x, b=(uint64_t)(x>>64);
  uint64_t h=a*0x9E3779B97F4A7C15ULL ^ (b+0x632BE59BD9B4E019ULL)*0xC2B2AE3D27D4EB4FULL; h^=h>>29; return (size_t)h; }
static void hgrow(void);
static int hget(u128 key, int deg){
  if(hcnt*2>=hcap) hgrow();
  size_t i=hh(key)&(hcap-1);
  while(ht[i].id>=0){ if(ht[i].key==key) return ht[i].id; i=(i+1)&(hcap-1); }
  ht[i].key=key; ht[i].id=(int)ncol; hcnt++;
  if(ncol>=colcap){ colcap=colcap?colcap*2:1024; coldeg=realloc(coldeg,colcap*sizeof(int)); }
  coldeg[ncol]=deg; return (int)(ncol++);
}
static void hgrow(void){
  size_t oc=hcap; HE *o=ht; hcap=oc?oc*2:(1<<20); ht=malloc(hcap*sizeof(HE));
  for(size_t i=0;i<hcap;i++) ht[i].id=-1;
  for(size_t i=0;i<oc;i++) if(o[i].id>=0){ size_t j=hh(o[i].key)&(hcap-1); while(ht[j].id>=0) j=(j+1)&(hcap-1); ht[j]=o[i]; }
  free(o);
}
static u128 apply(int g, u128 m){ u128 r=0; while(m){ int b; uint64_t lo=(uint64_t)m; if(lo){ b=__builtin_ctzll(lo);} else { b=64+__builtin_ctzll((uint64_t)(m>>64)); } m&=m-1; r|=((u128)1)<<perm[g][b]; } return r; }
static u128 canon(u128 m){ u128 best=m; for(int g=1; g<NG; g++){ u128 t=apply(g,m); if(t<best) best=t; } return best; }

/* ---------- lignes creuses triees par ordre decroissant (deg, id) ---------- */
typedef struct { int n; int *c; int *v; } Row;
static Row *piv; /* indexe par colonne */
static size_t pivcap;
static inline uint64_t ord(int c){ return ((uint64_t)coldeg[c]<<32) | (uint32_t)c; }
static int *tc, *tv; static size_t tcap;
static void ensure_t(size_t n){ if(n>tcap){ tcap=n*2; tc=realloc(tc,tcap*sizeof(int)); tv=realloc(tv,tcap*sizeof(int)); } }
static long long nred=0; static int dernier_lead=-1;
static int inv(int a){ long long r=1,b=a%P,e=P-2; if(b<0)b+=P; while(e){ if(e&1) r=r*b%P; b=b*b%P; e>>=1;} return (int)r; }
static int cmpo(const void*a,const void*b){ uint64_t x=ord(*(int*)a), y=ord(*(int*)b); return x<y?1:(x>y?-1:0); }

/* reduit la ligne (c,v,n) ; renvoie 1 si une constante est atteinte */
static int traiter(int *c, int *v, int n, size_t *rang){
  /* copie */
  int *rc=malloc(n*sizeof(int)), *rv=malloc(n*sizeof(int)); memcpy(rc,c,n*sizeof(int)); memcpy(rv,v,n*sizeof(int));
  while(n>0){
    int lead=rc[0];
    if((size_t)lead<pivcap && piv[lead].n>0){
      Row *pr=&piv[lead];
      long long f=(long long)rv[0]*inv(pr->v[0])%P;
      ensure_t((size_t)n+pr->n);
      int i=0,j=0,m=0;
      while(i<n||j<pr->n){
        if(j>=pr->n || (i<n && ord(rc[i])>ord(pr->c[j]))){ tc[m]=rc[i]; tv[m]=rv[i]; m++; i++; }
        else if(i>=n || ord(rc[i])<ord(pr->c[j])){ long long x=(-(f*pr->v[j]))%P; if(x<0)x+=P; if(x){tc[m]=pr->c[j]; tv[m]=(int)x; m++;} j++; }
        else { long long x=(rv[i]-f*pr->v[j])%P; if(x<0)x+=P; if(x){tc[m]=rc[i]; tv[m]=(int)x; m++;} i++; j++; }
      }
      nred++;
      rc=realloc(rc,(m?m:1)*sizeof(int)); rv=realloc(rv,(m?m:1)*sizeof(int));
      memcpy(rc,tc,m*sizeof(int)); memcpy(rv,tv,m*sizeof(int)); n=m;
    } else break;
  }
  if(n==0){ free(rc); free(rv); return 0; }
  int lead=rc[0];
  if((size_t)lead>=pivcap){ size_t nc=pivcap?pivcap:1024; while(nc<=(size_t)lead) nc*=2; piv=realloc(piv,nc*sizeof(Row)); memset(piv+pivcap,0,(nc-pivcap)*sizeof(Row)); pivcap=nc; }
  piv[lead].n=n; piv[lead].c=rc; piv[lead].v=rv; (*rang)++; dernier_lead=lead;
  return coldeg[lead]==0;
}


static u128 *cmask; static size_t cmcap;
static int colm(u128 m, int deg){ int c=hget(m,deg); if((size_t)c>=cmcap){ size_t nc=cmcap?cmcap*2:1024; while(nc<=(size_t)c) nc*=2; cmask=realloc(cmask,nc*sizeof(u128)); cmcap=nc; } cmask[c]=m; return c; }
static int *fileq; static size_t nfile, capfile;
static int cmpent(const void*a,const void*b){ const int*x=a,*y=b; uint64_t ox=ord(x[0]), oy=ord(y[0]); return ox<oy?1:(ox>oy?-1:0); }
static int ajouter(int *c, int *v, int n, size_t *rang){
  /* tri + fusion des doublons */
  int *e=malloc(2*n*sizeof(int)); for(int i=0;i<n;i++){ e[2*i]=c[i]; e[2*i+1]=((v[i]%P)+P)%P; }
  qsort(e,n,2*sizeof(int),cmpent);
  int m=0; for(int i=0;i<n;i++){ if(m>0 && c[m-1]==e[2*i]){ v[m-1]=(v[m-1]+e[2*i+1])%P; } else { c[m]=e[2*i]; v[m]=e[2*i+1]; m++; } }
  free(e);
  int m2=0; for(int i=0;i<m;i++) if(v[i]){ c[m2]=c[i]; v[m2]=v[i]; m2++; }
  if(!m2) return 0;
  size_t avant=*rang; int r=traiter(c,v,m2,rang);
  if(*rang>avant && coldeg[dernier_lead]<=D-1){ if(nfile>=capfile){ capfile=capfile?capfile*2:1024; fileq=realloc(fileq,capfile*sizeof(int)); } fileq[nfile++]=dernier_lead; }
  return r;
}
int main(int argc,char**argv){
  if(argc<5){ fprintf(stderr,"usage: pcc k r p d [limite]\n"); return 1; }
  K=atoi(argv[1]); R=atoi(argv[2]); P=atoi(argv[3]); D=atoi(argv[4]); double lim=argc>5?atof(argv[5]):1e18;
  int n=2*K+1; NV=n*(R+1)+1; ZV=NV-1; NC=2*NV; if(NV>64) return 1;
  memset(adjm,0,sizeof adjm); NE=0;
  #define ADDE(a,b) do{ int _a=(a),_b=(b); if(!adjm[_a][_b]){ adjm[_a][_b]=adjm[_b][_a]=1; EU[NE]=_a<_b?_a:_b; EV[NE]=_a<_b?_b:_a; NE++; } }while(0)
  for(int v=0; v<n; v++){ int w=(v+1)%n; ADDE(idx(v,0),idx(w,0)); for(int i=0;i<R;i++){ ADDE(idx(v,i),idx(w,i+1)); ADDE(idx(w,i),idx(v,i+1)); } ADDE(idx(v,R),ZV); }
  if(argc>6){ int drop=atoi(argv[6]); /* temoin : retire l'arete numero drop */ EU[drop]=EU[NE-1]; EV[drop]=EV[NE-1]; adjm[EU[drop]][EV[drop]]=1; NE--; }
  NG=1; colm((u128)0,0);
  clock_t t0=clock(); size_t rang=0; int trouve=0;
  int bc[16], bv[16];
  size_t vu=0;
  for(int e=0;e<NE && !trouve;e++){
    int u=EU[e], v=EV[e], nr=0;
    for(int A=-1;A<2;A++) for(int B=-1;B<2;B++){
      if(A>=0&&B>=0&&A==B) continue;
      u128 mm=0; int sg=1, dg=0;
      if(A>=0){ mm|=((u128)1)<<(2*u+A); sg=-sg; dg++; }
      if(B>=0){ mm|=((u128)1)<<(2*v+B); sg=-sg; dg++; }
      bc[nr]=colm(mm,dg); bv[nr]=sg; nr++;
    }
    if(ajouter(bc,bv,nr,&rang)) trouve=1;
  }
  /* saturation : on parcourt les colonnes pivots de degre <= D-1, dans l'ordre de creation */
  size_t tete=0;
  int *pc_=NULL,*pv_=NULL; size_t pcap=0;
  while(!trouve && tete<nfile){
    int found=fileq[tete++];
    Row *pr=&piv[found];
    int len=pr->n; int *rc=malloc(len*sizeof(int)), *rv=malloc(len*sizeof(int)); memcpy(rc,pr->c,len*sizeof(int)); memcpy(rv,pr->v,len*sizeof(int));
    for(int lit=0; lit<NC && !trouve; lit++){
      int vx=lit>>1, cx=lit&1;
      if((size_t)len>pcap){ pcap=2*len; pc_=realloc(pc_,pcap*sizeof(int)); pv_=realloc(pv_,pcap*sizeof(int)); }
      int m=0;
      for(int i=0;i<len;i++){
        u128 mk=cmask[rc[i]]; int ok=1;
        if(mk & (((u128)1)<<(2*vx+(1-cx)))) ok=0;
        if(ok){ for(int w=0; w<NV; w++) if(adjm[vx][w] && (mk & (((u128)1)<<(2*w+cx)))){ ok=0; break; } }
        if(!ok) continue;
        u128 nm=mk|(((u128)1)<<lit); int dg=coldeg[rc[i]]+((mk>>lit)&1?0:1);
        pc_[m]=colm(nm,dg); pv_[m]=rv[i]; m++;
      }
      if(m && ajouter(pc_,pv_,m,&rang)) trouve=1;
    }
    free(rc); free(rv);
    vu++;
    if((vu&1023)==0){ double el=(double)(clock()-t0)/CLOCKS_PER_SEC; if(el>lim){ printf("PC G_{%d,%d} p=%d d=%d TEMPS dim=%zu\n",K,R,P,D,rang); return 0; } }
  }
  printf("PC G_{%d,%d} p=%d d=%d refutation=%s dim=%zu colonnes=%zu temps=%.1fs\n",K,R,P,D,trouve?"OUI":"non",rang,ncol,(double)(clock()-t0)/CLOCKS_PER_SEC);
  return 0;
}
