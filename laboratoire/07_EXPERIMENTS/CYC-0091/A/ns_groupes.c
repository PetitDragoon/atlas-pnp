/*
 * CYC-0091, explorateur A : degré exact du Nullstellensatz pour la 3-coloration
 * (codage booléen figé de l'énoncé) des graphes G_{k,r} = M_r(C_{2k+1}) sur F_p.
 *
 * Formulation duale (celle des solveurs du cycle 87, rapports B et C) : une réfutation
 * de degré d existe ssi e[vide] est dans l'espace engendré par les lignes
 *     L(alpha, v) = sum_a e[alpha + (v:a)] - e[alpha],   |alpha| <= d-1, v hors de dom(alpha),
 * les colonnes étant les colorations partielles PROPRES d'au plus d sommets
 * (les extensions impropres sont nulles modulo (A)).
 *
 * Réduction par un groupe H = G_V x G_C (automorphismes du graphe x permutations de couleurs).
 *  - mode "dual"   : lignes du cycle 87 sur les orbites (lambda H-invariante).
 *        "pas de réfutation" est TOUJOURS sûr (un design invariant est un design) ;
 *        "réfutation" n'est sûr que si p ne divise pas |H|.
 *  - mode "primal" : sommes d'orbites des produits x_alpha * S_v (réfutation H-invariante),
 *        coefficient en l'orbite O : r[O] * |Stab(beta)| / |Stab(alpha, v)|.
 *        "réfutation" est TOUJOURS sûr ; "pas de réfutation" n'est sûr que si p ne divise pas |H|.
 *  Si p ne divise pas |H|, les deux modes sont exacts et concordent.
 *
 * Organisation : les colonnes de niveau < dmax sont globales ; les colonnes du niveau dmax
 * sont éliminées groupe par groupe (un groupe = une orbite de supports à dmax sommets :
 * aucune autre ligne ne les touche), et seules les lignes résiduelles, sans colonne de
 * niveau dmax, passent à l'élimination globale. C'est exact : l'espace des lignes
 * restreint aux colonnes de niveau < dmax est engendré par ces résidus et les lignes basses.
 *
 * Usage : ns_groupes k r p dmax [dual|primal] [auto|full|norot|reflonly|none] [S3|C2|C3|id]
 * Compilation : cc -O2 -o ns_groupes ns_groupes.c
 * Bibliothèque standard seulement. Aucune donnée extérieure.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

typedef uint64_t u64;
typedef struct { int32_t c; uint32_t v; } ent;

static int K, R, NV, NC, Nn, Z;           /* NC : taille du cycle, Nn : nb de sommets */
static u64 P;                             /* premier */
static u64 adj[64];
static int nGV, nGC;
static uint8_t GV[256][64];
static uint8_t GC[6][3];
static int primal = 0;
static double t0;

static double now(void){ struct timespec ts; clock_gettime(CLOCK_MONOTONIC,&ts); return ts.tv_sec+1e-9*ts.tv_nsec; }

static u64 pw(u64 a, u64 e){ u64 r=1; a%=P; while(e){ if(e&1) r=r*a%P; a=a*a%P; e>>=1;} return r; }
static u64 inv(u64 a){ return pw(a, P-2); }

static int vid(int v, int i){ v%=NC; if(v<0) v+=NC; return i*NC+v; }

static void build_graph(void){
  NC = 2*K+1; Z = NC*(R+1); Nn = Z+1;
  if(Nn>63){ fprintf(stderr,"trop de sommets\n"); exit(1);}
  memset(adj,0,sizeof adj);
  #define ADDE(a,b) do{ adj[a]|=1ULL<<(b); adj[b]|=1ULL<<(a);}while(0)
  for(int v=0; v<NC; v++){
    ADDE(vid(v,0), vid(v+1,0));
    for(int i=0;i<R;i++){ ADDE(vid(v,i), vid(v+1,i+1)); ADDE(vid(v+1,i), vid(v,i+1)); }
    ADDE(Z, vid(v,R));
  }
}

static int check_aut(uint8_t *g){
  for(int a=0;a<Nn;a++) for(int b=0;b<Nn;b++){
    int e1 = (adj[a]>>b)&1, e2 = (adj[g[a]]>>g[b])&1; if(e1!=e2) return 0; }
  return 1;
}

static void build_groups(const char *gsel, const char *csel){
  /* G_V */
  nGV=0;
  int rot = !strcmp(gsel,"full"); int refl = strcmp(gsel,"none")!=0;
  int autosel = !strcmp(gsel,"auto");
  if(autosel){ rot = (NC % (int)P)!=0 || P>1000; refl = (P!=2); }
  if(!strcmp(gsel,"norot")||!strcmp(gsel,"reflonly")){ rot=0; refl=1; }
  int nrot = rot? NC : 1;
  for(int j=0;j<nrot;j++) for(int s=0;s<(refl?2:1);s++){
    uint8_t *g = GV[nGV++];
    for(int i=0;i<=R;i++) for(int v=0;v<NC;v++){ int w = s? -v : v; g[vid(v,i)] = vid(w+j,i); }
    g[Z]=Z;
    if(!check_aut(g)){ fprintf(stderr,"pas un automorphisme\n"); exit(1);} }
  /* G_C */
  const uint8_t S3[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  const uint8_t C3[3][3]={{0,1,2},{1,2,0},{2,0,1}};
  const uint8_t C2[2][3]={{0,1,2},{0,2,1}};
  const char *cs = csel;
  if(!strcmp(csel,"auto")) cs = (P==3)?"C2":(P==2?"C3":"S3");
  if(!strcmp(cs,"S3")){ nGC=6; memcpy(GC,S3,sizeof S3);}
  else if(!strcmp(cs,"C3")){ nGC=3; memcpy(GC,C3,sizeof C3);}
  else if(!strcmp(cs,"C2")){ nGC=2; memcpy(GC,C2,sizeof C2);}
  else { nGC=1; GC[0][0]=0;GC[0][1]=1;GC[0][2]=2; }
}

/* ---------- canonisation ---------- */
static inline u64 packpairs(const uint8_t *w, const uint8_t *c, int m){
  u64 code=0; for(int i=0;i<m;i++) code |= ((u64)((((unsigned)w[i]+1)<<2)|c[i])) << (8*(7-i)); return code; }
static inline int decode(u64 code, uint8_t *vs, uint8_t *cs){
  int m=0; for(int i=0;i<8;i++){ unsigned b=(code>>(8*(7-i)))&0xFF; if(!b) break; vs[m]=(b>>2)-1; cs[m]=b&3; m++; } return m; }

static u64 canon(const uint8_t *vs, const uint8_t *cs, int m, int *stab){
  u64 bestV=~0ULL; uint8_t candW[256][8]; uint8_t bestw[8]; int ncand=0;
  uint8_t w[8], c[8];
  for(int gi=0; gi<nGV; gi++){
    const uint8_t *g=GV[gi];
    for(int i=0;i<m;i++){ w[i]=g[vs[i]]; c[i]=cs[i]; }
    for(int i=1;i<m;i++){ uint8_t a=w[i], b=c[i]; int j=i-1; while(j>=0 && w[j]>a){ w[j+1]=w[j]; c[j+1]=c[j]; j--; } w[j+1]=a; c[j+1]=b; }
    u64 V=0; for(int i=0;i<m;i++) V |= (u64)(w[i]+1) << (8*(7-i));
    if(V<bestV){ bestV=V; ncand=0; memcpy(bestw,w,m); }
    if(V==bestV){ memcpy(candW[ncand++], c, m); }
  }
  u64 bestW=~0ULL; int cnt=0; uint8_t bc[8];
  for(int ci=0; ci<ncand; ci++) for(int h=0; h<nGC; h++){
    u64 W=0; uint8_t tmp[8];
    for(int i=0;i<m;i++){ tmp[i]=GC[h][candW[ci][i]]; W |= (u64)(tmp[i]+1) << (8*(7-i)); }
    if(W<bestW){ bestW=W; cnt=0; memcpy(bc,tmp,m);}
    if(W==bestW) cnt++;
  }
  if(stab) *stab=cnt;
  if(m==0){ if(stab) *stab=nGV*nGC; return 0; }
  return packpairs(bestw, bc, m);
}

static u64 canon_set(const uint8_t *vs, int m){
  u64 bestV=~0ULL; uint8_t w[8];
  for(int gi=0; gi<nGV; gi++){
    const uint8_t *g=GV[gi];
    for(int i=0;i<m;i++) w[i]=g[vs[i]];
    for(int i=1;i<m;i++){ uint8_t a=w[i]; int j=i-1; while(j>=0 && w[j]>a){ w[j+1]=w[j]; j--; } w[j+1]=a; }
    u64 V=0; for(int i=0;i<m;i++) V |= (u64)(w[i]+1) << (8*(7-i));
    if(V<bestV) bestV=V;
  }
  return bestV;
}

/* |{h in H : h.alpha = alpha, h(v) = v}| */
static int stab_pair(const uint8_t *vs, const uint8_t *cs, int m, int v){
  int col[64]; for(int i=0;i<Nn;i++) col[i]=-1; for(int i=0;i<m;i++) col[vs[i]]=cs[i];
  int cnt=0;
  for(int gi=0; gi<nGV; gi++){ const uint8_t *g=GV[gi]; if(v>=0 && g[v]!=v) continue;
    for(int h=0; h<nGC; h++){ int ok=1; for(int i=0;i<m;i++){ int t=g[vs[i]]; if(col[t]!=GC[h][cs[i]]){ ok=0; break; } } if(ok) cnt++; } }
  return cnt;
}

/* ---------- table de hachage code -> id ---------- */
typedef struct { u64 *keys; int32_t *vals; u64 mask; int64_t n; } hmap;
static void hm_init(hmap *h, int64_t cap){ u64 s=1; while(s < (u64)cap*2) s<<=1; h->keys=malloc(s*8); h->vals=malloc(s*4); memset(h->keys,0xFF,s*8); h->mask=s-1; h->n=0; }
static inline u64 hsh(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; x*=0xc4ceb9fe1a85ec53ULL; x^=x>>33; return x; }
static int32_t hm_get(hmap *h, u64 k){ u64 i=hsh(k)&h->mask; while(h->keys[i]!=~0ULL){ if(h->keys[i]==k) return h->vals[i]; i=(i+1)&h->mask; } return -1; }
static void hm_grow(hmap *h);
static int hm_put(hmap *h, u64 k, int32_t v){ if((h->n+1)*2 > (int64_t)h->mask) hm_grow(h); u64 i=hsh(k)&h->mask; while(h->keys[i]!=~0ULL){ if(h->keys[i]==k) return 0; i=(i+1)&h->mask; } h->keys[i]=k; h->vals[i]=v; h->n++; return 1; }
static void hm_grow(hmap *h){ u64 *ok=h->keys; int32_t *ov=h->vals; u64 os=h->mask+1; hm_init(h, (int64_t)os); for(u64 i=0;i<os;i++) if(ok[i]!=~0ULL) hm_put(h,ok[i],ov[i]); free(ok); free(ov); }

/* ---------- colonnes globales ---------- */
static u64 *codes; static int32_t *stabs; static int64_t ncol=0, capcol=0;
static int64_t lvstart[12];
static hmap H;
static int add_col(u64 code, int st){
  if(ncol==capcol){ capcol = capcol? capcol*2 : 1<<16; codes=realloc(codes,capcol*8); stabs=realloc(stabs,capcol*4);}
  if(hm_put(&H, code, (int32_t)ncol)){ codes[ncol]=code; stabs[ncol]=st; ncol++; return 1; } return 0; }

/* ---------- élimination creuse ---------- */
typedef struct { ent *e; int32_t len; } prow;
static prow *gpiv; static int64_t gpivcap=0; static int64_t grank=0;
static prow *lpiv; static int64_t lpivcap=0; static int64_t lrank_total=0; static int64_t M; /* colonnes globales [0,M) */
/* arènes */
typedef struct { ent *buf; int64_t used, cap; } arena;
static arena GA, LA;
static ent *aalloc(arena *a, int64_t n){
  if(a->used+n > a->cap){ /* nouvelle page pour l'arène globale ; l'arène locale grossit par realloc impossible (pointeurs) */
    int64_t nc = a->cap? a->cap : (1<<20); while(nc < n) nc*=2;
    ent *b = malloc(nc*sizeof(ent)); if(!b){ fprintf(stderr,"mémoire\n"); exit(2);} a->buf=b; a->used=0; a->cap=nc; }
  ent *r=a->buf+a->used; a->used+=n; return r; }
/* l'arène locale : liste de pages à libérer */
static ent **lpages; static int nlpages=0, caplpages=0;
static ent *lalloc(int64_t n){
  if(LA.used+n > LA.cap){ int64_t nc = 1<<18; while(nc<n) nc*=2; ent *b=malloc(nc*sizeof(ent)); if(!b){fprintf(stderr,"mémoire\n");exit(2);}
    if(nlpages==caplpages){ caplpages=caplpages?caplpages*2:64; lpages=realloc(lpages,caplpages*sizeof(ent*)); } lpages[nlpages++]=b; LA.buf=b; LA.used=0; LA.cap=nc; }
  ent *r=LA.buf+LA.used; LA.used+=n; return r; }
static void lfree_all(void){ for(int i=0;i<nlpages;i++) free(lpages[i]); nlpages=0; LA.buf=NULL; LA.used=LA.cap=0; }

static ent *bufA, *bufB; static int64_t bufcap=0;
static void ensure_buf(int64_t n){ if(n>bufcap){ bufcap = n*2; bufA=realloc(bufA,bufcap*sizeof(ent)); bufB=realloc(bufB,bufcap*sizeof(ent)); } }

static int cmpdesc(const void *a, const void *b){ int32_t x=((const ent*)a)->c, y=((const ent*)b)->c; return (x<y)-(x>y); }

static inline prow *getpiv(int32_t c){ if(c>=M){ return &lpiv[c-M]; } return &gpiv[c]; }

/* réduit row (trié décroissant, sans doublons, sans zéros) ; insère comme pivot si non nul.
   renvoie 1 si un nouveau pivot a été créé, et met *head */
static int reduce_insert(ent *row, int64_t len, int32_t *headout){
  ensure_buf(len+8);
  int w=0; memcpy(bufA,row,len*sizeof(ent));
  while(len>0){
    ent *cur = w? bufB : bufA;
    int32_t h=cur[0].c; prow *pv=getpiv(h);
    if(!pv->e) break;
    u64 f = (P - cur[0].v) % P; /* cur -= cur[0].v * piv (piv normalisé, tête 1) */
    ensure_buf(len + pv->len + 8);
    cur = w? bufB : bufA; ent *out = w? bufA : bufB;
    ent *a = cur, *b = pv->e; int64_t i=1, j=1, k=0; int64_t la=len, lb=pv->len;
    while(i<la || j<lb){
      if(j>=lb || (i<la && a[i].c > b[j].c)){ out[k++]=a[i++]; }
      else if(i>=la || b[j].c > a[i].c){ u64 v=(u64)b[j].v * f % P; if(v){ out[k].c=b[j].c; out[k].v=(uint32_t)v; k++; } j++; }
      else { u64 v=((u64)a[i].v + (u64)b[j].v * f) % P; if(v){ out[k].c=a[i].c; out[k].v=(uint32_t)v; k++; } i++; j++; }
    }
    w ^= 1; len=k;
  }
  if(len==0) return 0;
  ent *cur = w? bufB : bufA;
  u64 iv = inv(cur[0].v);
  for(int64_t i=0;i<len;i++) cur[i].v = (uint32_t)((u64)cur[i].v*iv%P);
  int32_t h=cur[0].c; prow *pv=getpiv(h);
  ent *st = (h>=M)? lalloc(len) : aalloc(&GA,len);
  memcpy(st,cur,len*sizeof(ent)); pv->e=st; pv->len=(int32_t)len;
  if(h>=M) lrank_total++; else grank++;
  *headout=h; return 1;
}
/* bufA/bufB peuvent être réalloués pendant la boucle : on évite cela en réservant large */

static ent rowtmp[64];
static int64_t make_row(ent *e, int n){ /* trie, fusionne doublons, enlève zéros */
  qsort(e,n,sizeof(ent),cmpdesc); int k=0;
  for(int i=0;i<n;i++){ if(k>0 && e[k-1].c==e[i].c){ e[k-1].v=(uint32_t)(((u64)e[k-1].v+e[i].v)%P); if(!e[k-1].v) k--; } else if(e[i].v){ e[k++]=e[i]; } }
  return k; }


/* ligne (alpha, v) : cols[a], st[a] pour les extensions propres ; coefficient r[O]*|Stab b|/|Stab(a,v)| */
static int build_row(int n, int32_t *cols, int *sts, int32_t acol, int ast, int spv){
  int m=0;
  for(int i=0;i<n;i++){ int j; for(j=0;j<m;j++) if(rowtmp[j].c==cols[i]) break;
    if(j==m){ rowtmp[m].c=cols[i]; rowtmp[m].v=1; m++; } else rowtmp[j].v++; }
  for(int j=0;j<m;j++){ u64 r=rowtmp[j].v; u64 val;
    if(primal){ int st=0; for(int i=0;i<n;i++) if(cols[i]==rowtmp[j].c) st=sts[i];
      if((r*(u64)st) % (u64)spv){ fprintf(stderr,"division non exacte\n"); exit(3);} val=r*(u64)st/(u64)spv; }
    else val=r;
    rowtmp[j].v=(uint32_t)(val%P); }
  { u64 val = primal? (u64)(ast/spv) : 1; if(primal && ast%spv){ fprintf(stderr,"division non exacte (alpha)\n"); exit(3);} rowtmp[m].c=acol; rowtmp[m].v=(uint32_t)((P-val%P)%P); m++; }
  return m;
}

static int found0=0;
static int cmpu(const void*a,const void*b){ u64 x=*(const u64*)a,y=*(const u64*)b; return (x>y)-(x<y);}


int main(int argc, char **argv){
  if(argc<5){ fprintf(stderr,"usage: %s k r p dmax [dual|primal] [auto|full|norot|none] [auto|S3|C2|C3|id]\n",argv[0]); return 1; }
  K=atoi(argv[1]); R=atoi(argv[2]); P=strtoull(argv[3],0,10); int dmax=atoi(argv[4]);
  if(argc>5) primal = !strcmp(argv[5],"primal");
  const char *gsel = argc>6? argv[6] : "auto"; const char *csel = argc>7? argv[7] : "auto";
  t0=now();
  build_graph(); build_groups(gsel,csel);
  int Hord = nGV*nGC;
  int exact = (Hord % (int)P)!=0;
  printf("G_{%d,%d} : %d sommets ; p=%llu ; |G_V|=%d |G_C|=%d |H|=%d ; mode=%s ; %s\n", K,R,Nn,(unsigned long long)P,nGV,nGC,Hord, primal?"primal":"dual",
         exact? "p ne divise pas |H| : exact" : (primal? "p divise |H| : seul OUI est sûr" : "p divise |H| : seul non est sûr"));
  fflush(stdout);
  bufcap=1<<16; bufA=malloc(bufcap*sizeof(ent)); bufB=malloc(bufcap*sizeof(ent));
  hm_init(&H, 1<<20);
  add_col(0, Hord); lvstart[0]=0; lvstart[1]=1;
  /* pivots globaux : taille ajustée au fur et à mesure */
  uint8_t vs[9], cs[9];
  int64_t totrows=0;
  for(int d=1; d<=dmax; d++){
    int top = (d==dmax);
    if(!top){
      /* niveau d global */
      for(int64_t id=lvstart[d-1]; id<lvstart[d]; id++){
        int m=decode(codes[id],vs,cs); u64 used=0; u64 mk[3]={0,0,0};
        for(int i=0;i<m;i++){ used|=1ULL<<vs[i]; mk[cs[i]]|=1ULL<<vs[i]; }
        for(int v=0; v<Nn; v++){ if(used>>v&1) continue; for(int a=0;a<3;a++){ if(adj[v]&mk[a]) continue;
          uint8_t v2[9],c2[9]; int t=0, ins=0; for(int i=0;i<m;i++){ if(!ins && vs[i]>v){ v2[t]=v;c2[t]=a;t++;ins=1;} v2[t]=vs[i];c2[t]=cs[i];t++; } if(!ins){v2[t]=v;c2[t]=a;t++;}
          int st; u64 cd=canon(v2,c2,t,&st); add_col(cd,st); } }
      }
      lvstart[d+1]=ncol;
      M = ncol;
      if(gpivcap < ncol){ gpiv = realloc(gpiv, ncol*sizeof(prow)); memset(gpiv+gpivcap,0,(ncol-gpivcap)*sizeof(prow)); gpivcap=ncol; }
      /* équations alpha de niveau d-1 */
      int64_t neq=0;
      for(int64_t id=lvstart[d-1]; id<lvstart[d]; id++){
        int m=decode(codes[id],vs,cs); u64 used=0; u64 mk[3]={0,0,0};
        for(int i=0;i<m;i++){ used|=1ULL<<vs[i]; mk[cs[i]]|=1ULL<<vs[i]; }
        for(int v=0; v<Nn; v++){ if(used>>v&1) continue; int n=0; int spv = primal? stab_pair(vs,cs,m,v) : 1;
          int32_t cols[3]; int sts[3];
          for(int a=0;a<3;a++){ if(adj[v]&mk[a]) continue;
            uint8_t v2[9],c2[9]; int t=0, ins=0; for(int i=0;i<m;i++){ if(!ins && vs[i]>v){ v2[t]=v;c2[t]=a;t++;ins=1;} v2[t]=vs[i];c2[t]=cs[i];t++; } if(!ins){v2[t]=v;c2[t]=a;t++;}
            int st; u64 cd=canon(v2,c2,t,&st); cols[n]=hm_get(&H,cd); sts[n]=st; n++; }
          int nn=build_row(n,cols,sts,(int32_t)id,stabs[id],spv);
          int64_t len=make_row(rowtmp,nn); int32_t h; neq++;
          if(len>0){ if(reduce_insert(rowtmp,len,&h) && h==0) found0=1; }
        } }
      totrows+=neq;
      printf("d=%d : colonnes=%lld (niveau d : %lld), lignes ajoutées=%lld, rang=%lld, réfutation=%s  [%.1f s]\n", d,(long long)ncol,(long long)(lvstart[d+1]-lvstart[d]),(long long)neq,(long long)grank, found0?"OUI":"non", now()-t0);
      fflush(stdout);
      if(found0) return 0;
    } else {
      M = ncol;
      if(gpivcap < ncol){ gpiv = realloc(gpiv, ncol*sizeof(prow)); memset(gpiv+gpivcap,0,(ncol-gpivcap)*sizeof(prow)); gpivcap=ncol; }
      /* enregistrements (clé de support, alpha, v) */
      int64_t nrec=0, caprec=1<<20; u64 *rk=malloc(caprec*8); int32_t *ra=malloc(caprec*4); uint8_t *rv=malloc(caprec);
      for(int64_t id=lvstart[d-1]; id<lvstart[d]; id++){
        int m=decode(codes[id],vs,cs); u64 used=0; for(int i=0;i<m;i++) used|=1ULL<<vs[i];
        for(int v=0; v<Nn; v++){ if(used>>v&1) continue;
          uint8_t s2[9]; int t=0,ins=0; for(int i=0;i<m;i++){ if(!ins&&vs[i]>v){s2[t++]=v;ins=1;} s2[t++]=vs[i]; } if(!ins) s2[t++]=v;
          if(nrec==caprec){ caprec*=2; rk=realloc(rk,caprec*8); ra=realloc(ra,caprec*4); rv=realloc(rv,caprec); }
          rk[nrec]=canon_set(s2,t); ra[nrec]=(int32_t)id; rv[nrec]=(uint8_t)v; nrec++; } }
      /* tri par clé : indices */
      /* tri radix sur 64 bits de clé, via tableau de paires */
      typedef struct { u64 k; int64_t i; } kp; kp *kv=malloc(nrec*sizeof(kp)); for(int64_t i=0;i<nrec;i++){ kv[i].k=rk[i]; kv[i].i=i; } free(rk);
      { kp *tmp=malloc(nrec*sizeof(kp)); for(int sh=0; sh<64; sh+=16){ int64_t cnt[65537]; memset(cnt,0,sizeof cnt);
          for(int64_t i=0;i<nrec;i++) cnt[((kv[i].k>>sh)&0xFFFF)+1]++; for(int b=0;b<65536;b++) cnt[b+1]+=cnt[b];
          for(int64_t i=0;i<nrec;i++) tmp[cnt[(kv[i].k>>sh)&0xFFFF]++]=kv[i]; kp *x=kv; kv=tmp; tmp=x; } free(tmp); }
      printf("d=%d : %lld équations réparties par support [%.1f s]\n", d,(long long)nrec, now()-t0); fflush(stdout);
      int64_t ngroups=0, nloc_total=0, nresid=0; int64_t g0=0;
      u64 *lcodes=NULL; int32_t *lst=NULL; int64_t lcap=0;
      u64 *ent_codes=NULL; int64_t ecap=0;
      while(g0<nrec){
        int64_t g1=g0; while(g1<nrec && kv[g1].k==kv[g0].k) g1++;
        ngroups++;
        /* codes de niveau d de ce groupe */
        int64_t ne=(g1-g0)*3; if(ne>ecap){ ecap=ne*2; ent_codes=realloc(ent_codes,ecap*8); }
        int64_t nl=0; if(ne>lcap){ lcap=ne*2; lcodes=realloc(lcodes,lcap*8); lst=realloc(lst,lcap*4); }
        static int32_t est[1<<20]; /* stabilisateurs par entrée (taille de groupe bornée) */
        for(int64_t q=g0;q<g1;q++){ int64_t ri=kv[q].i; int64_t id=ra[ri]; int v=rv[ri];
          int m=decode(codes[id],vs,cs); u64 mk[3]={0,0,0}; for(int i=0;i<m;i++) mk[cs[i]]|=1ULL<<vs[i];
          for(int a=0;a<3;a++){ int64_t slot=(q-g0)*3+a; if(adj[v]&mk[a]){ ent_codes[slot]=~0ULL; continue; }
            uint8_t v2[9],c2[9]; int t=0, ins=0; for(int i=0;i<m;i++){ if(!ins && vs[i]>v){ v2[t]=v;c2[t]=a;t++;ins=1;} v2[t]=vs[i];c2[t]=cs[i];t++; } if(!ins){v2[t]=v;c2[t]=a;t++;}
            int st; u64 cd=canon(v2,c2,t,&st); ent_codes[slot]=cd; if(slot >= (1<<20)){fprintf(stderr,"groupe trop grand\n");exit(4);} est[slot]=st; lcodes[nl++]=cd; } }
        /* tri unique */
        qsort(lcodes,nl,8,cmpu); int64_t u=0; for(int64_t i=0;i<nl;i++) if(u==0||lcodes[u-1]!=lcodes[i]) lcodes[u++]=lcodes[i]; nl=u;
        nloc_total+=nl;
        if(lpivcap<nl){ lpiv=realloc(lpiv,nl*sizeof(prow)); lpivcap=nl; }
        memset(lpiv,0,nl*sizeof(prow));
        for(int64_t q=g0;q<g1;q++){ int64_t ri=kv[q].i; int64_t id=ra[ri]; int v=rv[ri]; int n=0;
          int spv=1; if(primal){ int m=decode(codes[id],vs,cs); spv=stab_pair(vs,cs,m,v); }
          int32_t cols[3]; int sts[3];
          for(int a=0;a<3;a++){ int64_t slot=(q-g0)*3+a; u64 cd=ent_codes[slot]; if(cd==~0ULL) continue;
            int64_t lo=0,hi=nl-1; while(lo<hi){ int64_t mid=(lo+hi)/2; if(lcodes[mid]<cd) lo=mid+1; else hi=mid; }
            cols[n]=(int32_t)(M+lo); sts[n]=est[slot]; n++; }
          int nn=build_row(n,cols,sts,(int32_t)id,stabs[id],spv);
          int64_t len=make_row(rowtmp,nn); int32_t h;
          if(len>0 && reduce_insert(rowtmp,len,&h)){ if(h<M) nresid++; if(h==0) found0=1; }
        }
        lfree_all();
        g0=g1;
        if(ngroups % 20000 == 0){ printf("   ... %lld groupes, rang global %lld, rang local %lld [%.1f s]\n",(long long)ngroups,(long long)grank,(long long)lrank_total,now()-t0); fflush(stdout);}
      }
      printf("d=%d : colonnes de niveau d=%lld (somme sur %lld groupes), lignes=%lld, rang=%lld (global %lld + local %lld), réfutation=%s  [%.1f s]\n",
        d,(long long)nloc_total,(long long)ngroups,(long long)nrec,(long long)(grank+lrank_total),(long long)grank,(long long)lrank_total, found0?"OUI":"non", now()-t0);
      fflush(stdout);
    }
  }
  return 0;
}
