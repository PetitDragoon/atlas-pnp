/* CYC-0091 explorateur C : meme calcul que ns.py, en C, pour les grands cas.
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
static long long nred=0;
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
  piv[lead].n=n; piv[lead].c=rc; piv[lead].v=rv; (*rang)++;
  return coldeg[lead]==0;
}

int main(int argc, char**argv){
  if(argc<5){ fprintf(stderr,"usage: nsc k r p d [limite] [nosym]\n"); return 1; }
  K=atoi(argv[1]); R=atoi(argv[2]); P=atoi(argv[3]); D=atoi(argv[4]);
  double lim = argc>5 ? atof(argv[5]) : 1e18; int sym = !(argc>6 && strcmp(argv[6],"nosym")==0);
  int n=2*K+1; NV=n*(R+1)+1; ZV=NV-1; NC=2*NV;
  if(NV>64){ fprintf(stderr,"trop de sommets\n"); return 1; }
  memset(adjm,0,sizeof adjm); NE=0;
  #define ADDE(a,b) do{ int _a=(a),_b=(b); if(!adjm[_a][_b]){ adjm[_a][_b]=adjm[_b][_a]=1; EU[NE]=_a<_b?_a:_b; EV[NE]=_a<_b?_b:_a; NE++; } }while(0)
  for(int v=0; v<n; v++){ int w=(v+1)%n; ADDE(idx(v,0),idx(w,0)); for(int i=0;i<R;i++){ ADDE(idx(v,i),idx(w,i+1)); ADDE(idx(w,i),idx(v,i+1)); } ADDE(idx(v,R),ZV); }
  /* groupe */
  int t=1, m=n; while(m%P==0){ m/=P; t*=P; }
  NG=0;
  if(sym){
    for(int a=0;a<n;a+=t) for(int s=1;s>=-1;s-=2) for(int sw=0;sw<2;sw++){
      for(int i=0;i<=R;i++) for(int v=0;v<n;v++) for(int c=0;c<2;c++) perm[NG][2*idx(v,i)+c]=2*idx(s*v+a,i)+(sw?1-c:c);
      for(int c=0;c<2;c++) perm[NG][2*ZV+c]=2*ZV+(sw?1-c:c);
      NG++;
    }
  } else { for(int x=0;x<NC;x++) perm[0][x]=x; NG=1; }
  /* identite en premier */
  hget((u128)0,0); /* colonne 0 = monome vide */
  /* orbites d'aretes : representant = arete de plus petit (u,v) dans son orbite */
  clock_t t0=clock();
  size_t nlig=0, rang=0; int trouve=0;
  int vert[64]; int cols[64];
  int rowc[16], rowv[16];
  for(int e=0;e<NE && !trouve;e++){
    int u=EU[e], v=EV[e];
    /* l'arete est-elle representante de son orbite ? */
    int rep=1; int stab[128]; int nst=0;
    for(int g=0; g<NG; g++){
      int a=perm[g][2*u]>>1, b=perm[g][2*v]>>1; int lo=a<b?a:b, hi=a<b?b:a;
      if(lo<u || (lo==u && hi<v)){ rep=0; break; }
      if(lo==u && hi==v) stab[nst++]=g;
    }
    if(!rep) continue;
    int others[64], no=0; for(int x=0;x<NV;x++) if(x!=u&&x!=v) others[no++]=x;
    for(int sz=0; sz<=D-2 && !trouve; sz++){
      /* combinaisons de taille sz */
      int ci[16]; for(int i=0;i<sz;i++) ci[i]=i;
      while(1){
        for(int i=0;i<sz;i++) vert[i]=others[ci[i]];
        for(int msk=0; msk<(1<<sz) && !trouve; msk++){
          int ok=1;
          for(int a=0;a<sz&&ok;a++){ cols[a]=(msk>>a)&1; }
          for(int a=0;a<sz&&ok;a++) for(int b=a+1;b<sz;b++) if(cols[a]==cols[b] && adjm[vert[a]][vert[b]]){ ok=0; break; }
          if(!ok) continue;
          u128 base=0; for(int a=0;a<sz;a++) base|=((u128)1)<<(2*vert[a]+cols[a]);
          /* deduplication par le stabilisateur de l'arete */
          int dup=0; for(int s=0;s<nst;s++){ u128 tt=apply(stab[s],base); if(tt<base){ dup=1; break; } }
          if(dup) continue;
          int nr=0;
          for(int A=-1;A<2;A++){
            if(A>=0){ int okA=1; for(int a=0;a<sz;a++) if(cols[a]==A && adjm[vert[a]][u]){okA=0;break;} if(!okA) continue; }
            for(int B=-1;B<2;B++){
              if(B>=0){ int okB=1; for(int a=0;a<sz;a++) if(cols[a]==B && adjm[vert[a]][v]){okB=0;break;} if(!okB) continue; }
              if(A>=0&&B>=0&&A==B) continue;
              u128 mm=base; int sg=1, dg=sz;
              if(A>=0){ mm|=((u128)1)<<(2*u+A); sg=-sg; dg++; }
              if(B>=0){ mm|=((u128)1)<<(2*v+B); sg=-sg; dg++; }
              int c=hget(NG>1?canon(mm):mm, dg);
              int f=0; for(int q=0;q<nr;q++) if(rowc[q]==c){ rowv[q]=((rowv[q]+sg)%P+P)%P; f=1; break; }
              if(!f){ rowc[nr]=c; rowv[nr]=(sg+P)%P; nr++; }
            }
          }
          /* compacter et trier */
          int m2=0; for(int q=0;q<nr;q++) if(rowv[q]){ rowc[m2]=rowc[q]; rowv[m2]=rowv[q]; m2++; }
          /* tri par ordre decroissant */
          for(int a=1;a<m2;a++){ int cc=rowc[a], vv=rowv[a]; int b=a-1; while(b>=0 && ord(rowc[b])<ord(cc)){ rowc[b+1]=rowc[b]; rowv[b+1]=rowv[b]; b--; } rowc[b+1]=cc; rowv[b+1]=vv; }
          nlig++;
          if(m2 && traiter(rowc,rowv,m2,&rang)) trouve=1;
          if((nlig & 0xFFFF)==0){ double el=(double)(clock()-t0)/CLOCKS_PER_SEC; if(el>lim){ printf("G_{%d,%d} p=%d d=%d TEMPS lignes=%zu colonnes=%zu rang=%zu\n",K,R,P,D,nlig,ncol,rang); return 0; } }
        }
        /* combinaison suivante */
        int i=sz-1; while(i>=0 && ci[i]==no-sz+i) i--; if(i<0) break; ci[i]++; for(int j=i+1;j<sz;j++) ci[j]=ci[j-1]+1;
      }
    }
  }
  double el=(double)(clock()-t0)/CLOCKS_PER_SEC;
  printf("G_{%d,%d} p=%d d=%d refutation=%s lignes=%zu colonnes=%zu rang=%zu groupe=%d reductions=%lld temps=%.1fs\n",K,R,P,D,trouve?"OUI":"non",nlig,ncol,rang,NG,nred,el);
  return 0;
}
