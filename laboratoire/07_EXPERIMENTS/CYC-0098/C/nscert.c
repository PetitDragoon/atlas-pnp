/* nsdeg.c — teste si Z_11^e est dans J = (Z_ij (i!=j), Z_ii - Z_11) en bidegre (e,e), sur F_p.
   Z = XY, X de taille m x n, Y de taille n x m (m = n+1 par defaut).
   Colonnes : monomes de poids nul de bidegre (e,e). Lignes : mu*Z_ij (i!=j), mu*(Z_ii-Z_11).
   Usage : nsdeg n m p e [witness_file]
   Sortie : rang, appartenance ; si non-appartenance et witness_file donne, ecrit un temoin dual L
   (valeurs sur les colonnes) verifiable independamment. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
static int n,m,P,E,NA,NB,NV;
typedef struct { uint8_t v[128]; } Mono; /* A (m*n) puis B (n*m) */
/* table de hachage */
static Mono *cols; static long ncols=0, capcols=0;
static long *htab; static long hcap;
static uint64_t hmono(const Mono*a){ uint64_t h=1469598103934665603ULL; for(int i=0;i<NV;i++){h^=a->v[i]; h*=1099511628211ULL;} return h; }
static long find(const Mono*a){ uint64_t h=hmono(a)&(hcap-1); while(htab[h]>=0){ if(!memcmp(cols[htab[h]].v,a->v,NV)) return htab[h]; h=(h+1)&(hcap-1);} return -1; }
static long insert(const Mono*a){ uint64_t h=hmono(a)&(hcap-1); while(htab[h]>=0){ if(!memcmp(cols[htab[h]].v,a->v,NV)) return htab[h]; h=(h+1)&(hcap-1);} if(ncols==capcols){capcols=capcols?2*capcols:1024; cols=realloc(cols,capcols*sizeof(Mono));} cols[ncols]=*a; htab[h]=ncols; return ncols++; }
/* enumeration de toutes les matrices A (m x n) de somme d : rappel */
static long *tv; static int32_t *tc; static int tl; static int kk[16];
static long find(const Mono*a);
static void rec(int idx,int rem){ if(idx==n-1){ kk[idx]=rem; Mono mo; memset(mo.v,0,NV); for(int k=0;k<n;k++){ mo.v[0*n+k]=kk[k]; mo.v[NA+k*m+0]=kk[k]; } long cc=find(&mo); long num=1; for(int t=1;t<=E;t++)num=num*t; long den=1; for(int k=0;k<n;k++)for(int t=1;t<=kk[k];t++)den*=t; long mult=(num/den)%P; if(mult){ if(!tv[cc]) tc[tl++]=cc; tv[cc]=(tv[cc]+mult)%P; } return;} for(int v=0;v<=rem;v++){kk[idx]=v; rec(idx+1,rem-v);} }
typedef void (*cb_t)(uint8_t*);
static void enum_comp(uint8_t*buf,int len,int idx,int rem,cb_t cb){ if(idx==len-1){buf[idx]=rem; cb(buf); return;} for(int v=0;v<=rem;v++){buf[idx]=v; enum_comp(buf,len,idx+1,rem-v,cb);} }
/* stockage des listes de A et B de degre d */
static uint8_t *LA,*LB; static long nLA,nLB,capLA,capLB;
static void addA(uint8_t*b){ if(nLA==capLA){capLA=capLA?2*capLA:1024; LA=realloc(LA,capLA*NA);} memcpy(LA+nLA*NA,b,NA); nLA++; }
static void addB(uint8_t*b){ if(nLB==capLB){capLB=capLB?2*capLB:1024; LB=realloc(LB,capLB*NB);} memcpy(LB+nLB*NB,b,NB); nLB++; }
/* marges : pour A : r[i]=somme ligne i, c[k]=somme colonne k ; pour B (n x m) : rB[k]=somme ligne k, cB[j]=somme colonne j */
/* cle de marge : pour A (r,c), pour B (cB,rB) ; poids nul ssi rA=cB et cA=rB */
static void margA(const uint8_t*A,int*r,int*c){ for(int i=0;i<m;i++)r[i]=0; for(int k=0;k<n;k++)c[k]=0; for(int i=0;i<m;i++)for(int k=0;k<n;k++){r[i]+=A[i*n+k]; c[k]+=A[i*n+k];} }
static void margB(const uint8_t*B,int*cB,int*rB){ for(int j=0;j<m;j++)cB[j]=0; for(int k=0;k<n;k++)rB[k]=0; for(int k=0;k<n;k++)for(int j=0;j<m;j++){rB[k]+=B[k*m+j]; cB[j]+=B[k*m+j];} }
/* codage d'une marge en entier */
static long keycode(const int*a,int la,const int*b,int lb,int base){ long k=0; for(int i=0;i<la;i++)k=k*base+a[i]; for(int i=0;i<lb;i++)k=k*base+b[i]; return k; }
static int cmpl(const void*a,const void*b){ long x=*(long*)a,y=*(long*)b; return x<y?-1:x>y; }
typedef struct { long key; long idx; } KI;
static int cmpki(const void*a,const void*b){ const KI*x=a,*y=b; if(x->key!=y->key) return x->key<y->key?-1:1; return x->idx<y->idx?-1:(x->idx>y->idx); }
/* lignes */
typedef struct { int len; int32_t *c; uint32_t *v; } Row;
static Row *rows; static long nrows=0, caprows=0;
static long *lab_mu; static int *lab_i,*lab_j; static long caplab=0;
static void pushlab(long mu,int i,int j){ if(nrows>caplab){} if(caplab<=nrows){ caplab=caplab?2*caplab:1024; while(caplab<=nrows)caplab*=2; lab_mu=realloc(lab_mu,caplab*sizeof(long)); lab_i=realloc(lab_i,caplab*sizeof(int)); lab_j=realloc(lab_j,caplab*sizeof(int)); } lab_mu[nrows]=mu; lab_i[nrows]=i; lab_j[nrows]=j; }
static void pushrow(int len,int32_t*c,uint32_t*v){ if(nrows==caprows){caprows=caprows?2*caprows:1024; rows=realloc(rows,caprows*sizeof(Row));} Row r; r.len=len; r.c=malloc(len*4); r.v=malloc(len*4); memcpy(r.c,c,len*4); memcpy(r.v,v,len*4); rows[nrows++]=r; }
static long *plen_arr; static long plen_cap; static void plen_set(long c,long l){ if(c>=plen_cap){ long nc2=plen_cap?plen_cap:1024; while(nc2<=c) nc2*=2; plen_arr=realloc(plen_arr,nc2*sizeof(long)); memset(plen_arr+plen_cap,0,(nc2-plen_cap)*sizeof(long)); plen_cap=nc2;} plen_arr[c]=l; }
static long powmod(long a,long b){ long r=1; a%=P; if(a<0)a+=P; while(b){ if(b&1)r=r*a%P; a=a*a%P; b>>=1;} return r; }
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage: nsdeg n m p e [witness]\n");return 1;}
  n=atoi(argv[1]); m=atoi(argv[2]); P=atoi(argv[3]); E=atoi(argv[4]);
  const char*wf=argc>5?argv[5]:NULL;
  NA=m*n; NB=n*m; NV=NA+NB; if(NV>128){fprintf(stderr,"trop grand\n");return 1;}
  clock_t t0=clock();
  /* 1. colonnes : degre E */
  uint8_t buf[128];
  nLA=nLB=0; enum_comp(buf,NA,0,E,addA); enum_comp(buf,NB,0,E,addB);
  int base=E+2; int r[16],c[16];
  KI *ka=malloc(nLA*sizeof(KI)), *kb=malloc(nLB*sizeof(KI));
  for(long i=0;i<nLA;i++){ margA(LA+i*NA,r,c); ka[i].key=keycode(r,m,c,n,base); ka[i].idx=i; }
  for(long i=0;i<nLB;i++){ margB(LB+i*NB,r,c); kb[i].key=keycode(r,m,c,n,base); kb[i].idx=i; }
  qsort(ka,nLA,sizeof(KI),cmpki); qsort(kb,nLB,sizeof(KI),cmpki);
  /* compter */
  long tot=0; { long i=0,j=0; while(i<nLA&&j<nLB){ if(ka[i].key<kb[j].key)i++; else if(ka[i].key>kb[j].key)j++; else { long i2=i,j2=j; while(i2<nLA&&ka[i2].key==ka[i].key)i2++; while(j2<nLB&&kb[j2].key==kb[j].key)j2++; tot+=(i2-i)*(j2-j); i=i2;j=j2; } } }
  hcap=1; while(hcap<4*tot)hcap<<=1; htab=malloc(hcap*sizeof(long)); memset(htab,-1,hcap*sizeof(long));
  { long i=0,j=0; while(i<nLA&&j<nLB){ if(ka[i].key<kb[j].key)i++; else if(ka[i].key>kb[j].key)j++; else { long i2=i,j2=j; while(i2<nLA&&ka[i2].key==ka[i].key)i2++; while(j2<nLB&&kb[j2].key==kb[j].key)j2++; for(long a=i;a<i2;a++)for(long b=j;b<j2;b++){ Mono mo; memcpy(mo.v,LA+ka[a].idx*NA,NA); memcpy(mo.v+NA,LB+kb[b].idx*NB,NB); insert(&mo);} i=i2;j=j2; } } }
  fprintf(stderr,"colonnes: %ld (%.1fs)\n",ncols,(double)(clock()-t0)/CLOCKS_PER_SEC);
  free(ka); free(kb);
  /* 2. lignes : mu de bidegre (E-1,E-1) avec marges compatibles */
  free(LA); free(LB); LA=LB=NULL; nLA=nLB=capLA=capLB=0;
  if(E>=1){ enum_comp(buf,NA,0,E-1,addA); enum_comp(buf,NB,0,E-1,addB);} 
  /* grouper A par (rA,cA) et B par (cB,rB) ; condition : cA=rB (interne) et rA - cB = e_j - e_i ou 0 */
  /* on indexe B par la cle (cB,rB) dans un tableau trie */
  kb=malloc(nLB*sizeof(KI)); for(long i=0;i<nLB;i++){ margB(LB+i*NB,r,c); kb[i].key=keycode(r,m,c,n,base); kb[i].idx=i; } qsort(kb,nLB,sizeof(KI),cmpki);
  int32_t rc[256]; uint32_t rv[256];
  for(long a=0;a<nLA;a++){
    const uint8_t*A=LA+a*NA; int rA[16],cA[16]; margA(A,rA,cA);
    /* pour chaque (i,j) : cB = rA + e_i - e_j */
    for(int i=0;i<m;i++)for(int j=0;j<m;j++){
      int cB[16]; for(int t=0;t<m;t++)cB[t]=rA[t]; cB[i]+=1; cB[j]-=1; if(cB[j]<0)continue;
      long key=keycode(cB,m,cA,n,base);
      /* recherche binaire */
      long lo=0,hi=nLB; while(lo<hi){ long mid=(lo+hi)/2; if(kb[mid].key<key)lo=mid+1; else hi=mid; }
      if(i==j && i>0) continue; /* diagonale traitee via i==j==0 */
      for(long b=lo;b<nLB&&kb[b].key==key;b++){
        const uint8_t*B=LB+kb[b].idx*NB;
        if(i!=j){
          int len=0;
          for(int k=0;k<n;k++){ Mono mo; memcpy(mo.v,A,NA); memcpy(mo.v+NA,B,NB); mo.v[i*n+k]++; mo.v[NA+k*m+j]++; long cc=find(&mo); if(cc<0){fprintf(stderr,"bug\n");return 2;} rc[len]=cc; rv[len]=1; len++; }
          pushlab(a*1000000000L+kb[b].idx,i,j); pushrow(len,rc,rv);
        } else {
          /* mu de poids nul : lignes mu*(Z_tt - Z_11), t=1..m-1 (indices 0-based : t>0) */
          for(int t=1;t<m;t++){
            int len=0;
            for(int k=0;k<n;k++){ Mono mo; memcpy(mo.v,A,NA); memcpy(mo.v+NA,B,NB); mo.v[t*n+k]++; mo.v[NA+k*m+t]++; rc[len]=find(&mo); rv[len]=1; len++; }
            for(int k=0;k<n;k++){ Mono mo; memcpy(mo.v,A,NA); memcpy(mo.v+NA,B,NB); mo.v[0*n+k]++; mo.v[NA+k*m+0]++; rc[len]=find(&mo); rv[len]=P-1; len++; }
            pushlab(a*1000000000L+kb[b].idx,t,t); pushrow(len,rc,rv);
          }
        }
      }
    }
  }
  fprintf(stderr,"lignes: %ld (%.1fs)\n",nrows,(double)(clock()-t0)/CLOCKS_PER_SEC);
  /* 3. elimination : pivot = plus grand indice de colonne ; accumulateur dense */
  long *acc=calloc(ncols,sizeof(long)); /* valeurs mod P */
  Row *piv=calloc(ncols,sizeof(Row)); char*haspiv=calloc(ncols,1);
  long rank=0; long long fill=0;
  /* tas max simple : on utilise une liste de colonnes actives + recherche du max via marqueur */
  int32_t *active=malloc(ncols*sizeof(int32_t)); char*inact=calloc(ncols,1);
  /* on reduit avec une file de priorite (tas binaire max) */
  int32_t *heap=malloc((ncols+16)*sizeof(int32_t)); long hn=0;
  #define HPUSH(x) do{ long _i=hn++; heap[_i]=(x); while(_i>0){ long _p=(_i-1)/2; if(heap[_p]<heap[_i]){int32_t _t=heap[_p];heap[_p]=heap[_i];heap[_i]=_t;_i=_p;} else break; } }while(0)
  #define HPOP(out) do{ out=heap[0]; heap[0]=heap[--hn]; long _i=0; for(;;){ long l=2*_i+1,rr=l+1,b=_i; if(l<hn&&heap[l]>heap[b])b=l; if(rr<hn&&heap[rr]>heap[b])b=rr; if(b==_i)break; int32_t _t=heap[b];heap[b]=heap[_i];heap[_i]=_t;_i=b;} }while(0)
  long ntarget=nrows;
  long *porig=calloc(ncols,sizeof(long)); long *pinv=calloc(ncols,sizeof(long)); long *pord=calloc(ncols,sizeof(long)); long npiv=0;
  long *logstart=calloc(ncols+1,sizeof(long)); int32_t *logc=NULL; uint32_t *logf=NULL; long nlog=0,caplog=0; long *curc=NULL; long ncur=0,capcur=0; uint32_t*curf=NULL;
  long *tgc=NULL; uint32_t *tgf=NULL; long ntg=0,captg=0; /* la cible est traitee a la fin */
  /* construire la cible Z_11^E */
  Row tgt; { /* somme sur (k_1..k_E) : x_{1,k} y_{k,1} produits */
    /* on enumere les compositions de E en n parts : coefficient multinomial */
    tv=calloc(ncols,sizeof(long)); tc=malloc(sizeof(int32_t)*(1<<20)); tl=0;
    rec(0,E);
    tgt.len=0; tgt.c=malloc(tl*4); tgt.v=malloc(tl*4); for(int i=0;i<tl;i++) if(tv[tc[i]]){ tgt.c[tgt.len]=tc[i]; tgt.v[tgt.len]=tv[tc[i]]; tgt.len++; }
    free(tv);
  }
  int tin=0;
  for(long ri=0;ri<=nrows;ri++){
    Row *R = ri<nrows? &rows[ri] : &tgt;
    hn=0; ncur=0;
    for(int t=0;t<R->len;t++){ long cc=R->c[t]; long v=(acc[cc]+R->v[t])%P; if(!inact[cc]){inact[cc]=1; HPUSH((int32_t)cc);} acc[cc]=v; }
    int done=0; long pc=-1;
    while(hn>0){ int32_t cc; HPOP(cc); inact[cc]=0; long v=acc[cc]; if(!v) continue;
      if(haspiv[cc]){ Row*pr=&piv[cc]; long f=v; /* pivot normalise a 1 */
        if(ri<nrows){ if(ncur==capcur){capcur=capcur?2*capcur:1024; curc=realloc(curc,capcur*sizeof(long)); curf=realloc(curf,capcur*4);} curc[ncur]=cc; curf[ncur]=(uint32_t)f; ncur++; } else { if(ntg==captg){captg=captg?2*captg:1024; tgc=realloc(tgc,captg*sizeof(long)); tgf=realloc(tgf,captg*4);} tgc[ntg]=cc; tgf[ntg]=(uint32_t)f; ntg++; }
        acc[cc]=0;
        for(int t=0;t<pr->len;t++){ long c2=pr->c[t]; if(c2==cc)continue; long nv=(acc[c2]+ (long)(P-f)*pr->v[t])%P; acc[c2]=nv; if(!inact[c2]){inact[c2]=1; HPUSH((int32_t)c2);} }
      } else { pc=cc; /* nouveau pivot */
        /* collecter le reste (colonnes < cc deja dans le tas) */
        long inv=powmod(v,P-2);
        int cap=hn+1; int32_t*nc=malloc(cap*4); uint32_t*nvv=malloc(cap*4); int len=0;
        nc[len]=cc; nvv[len]=1; len++; acc[cc]=0;
        while(hn>0){ int32_t c2; HPOP(c2); inact[c2]=0; if(acc[c2]){ nc[len]=c2; nvv[len]=(uint32_t)(acc[c2]*inv%P); len++; acc[c2]=0; } }
        if(ri<nrows){ piv[cc].len=len; piv[cc].c=nc; piv[cc].v=nvv; haspiv[cc]=1; rank++; fill+=len;
          porig[cc]=ri; pinv[cc]=inv; pord[npiv++]=cc; logstart[cc]=nlog; plen_set(cc,ncur); if(nlog+ncur>caplog){ while(nlog+ncur>caplog) caplog=caplog?2*caplog:1<<20; logc=realloc(logc,caplog*4); logf=realloc(logf,caplog*4);} for(long t=0;t<ncur;t++){ logc[nlog]=(int32_t)curc[t]; logf[nlog]=curf[t]; nlog++; } logstart[ncols]=0; }
        else { free(nc); free(nvv); }
        done=1; break; }
    }
    if(ri==nrows){ tin=(pc<0); if(!tin) fprintf(stderr,"reste de la cible : colonne de tete %ld\n",pc); }
    if(ri<nrows){ free(R->c); free(R->v); }
    if(ri%200000==0 && ri) fprintf(stderr,"  %ld/%ld rang %ld remplissage %lld (%.1fs)\n",ri,nrows,rank,fill,(double)(clock()-t0)/CLOCKS_PER_SEC);
    (void)done;
  }
  if(tin && argc>6){
    /* coefficients sur les pivots puis sur les lignes d'origine */
    long *gam=calloc(ncols,sizeof(long)); long *rc_=calloc(nrows,sizeof(long));
    for(long t=0;t<ntg;t++) gam[tgc[t]]=(gam[tgc[t]]+tgf[t])%P;
    for(long q=npiv-1;q>=0;q--){ long cc=pord[q]; long g=gam[cc]; if(!g) continue; long gi=g*pinv[cc]%P; rc_[porig[cc]]=(rc_[porig[cc]]+gi)%P;
      for(long t=logstart[cc];t<logstart[cc]+plen_arr[cc];t++){ long c2=logc[t]; gam[c2]=(gam[c2]+(long)(P-gi)*logf[t])%P; } }
    /* ecrire : mu (A puis B), i, j, coefficient ; Z11^E = somme coef * mu * G_ij ; G_ij = Z_ij (i!=j), G_tt = Z_tt - Z_11 */
    free(LA); free(LB); LA=LB=NULL; nLA=nLB=capLA=capLB=0; enum_comp(buf,NA,0,E-1,addA); enum_comp(buf,NB,0,E-1,addB);
    FILE*f=fopen(argv[6],"w"); fprintf(f,"# certificat n=%d m=%d p=%d e=%d : Z_11^e = somme coef * mu * G_ij, G_ij=Z_ij (i!=j), G_tt=Z_tt-Z_11 ; ligne : A (m*n) ; B (n*m) ; i ; j ; coef (indices 0)\n",n,m,P,E); long nz=0;
    for(long r=0;r<nrows;r++) if(rc_[r]){ nz++; long a=lab_mu[r]/1000000000L, b=lab_mu[r]%1000000000L; for(int t=0;t<NA;t++) fprintf(f,"%d%c",LA[a*NA+t],t==NA-1?';':','); for(int t=0;t<NB;t++) fprintf(f,"%d%c",LB[b*NB+t],t==NB-1?';':','); fprintf(f,"%d;%d;%ld\n",lab_i[r],lab_j[r],rc_[r]); }
    fclose(f); fprintf(stderr,"certificat : %ld lignes\n",nz);
  }
  printf("n=%d m=%d p=%d e=%d D=%d colonnes=%ld lignes=%ld rang=%ld Z11^e_dans_J=%s temps=%.1fs remplissage=%lld\n",n,m,P,E,2*E,ncols,nrows,rank,tin?"OUI":"NON",(double)(clock()-t0)/CLOCKS_PER_SEC,fill);
  if(!tin && wf){
    /* temoin dual : L(c0)=1 pour une colonne non pivot c0 ou le reste de la cible est non nul ; L=0 sur les autres non pivots ;
       pour chaque pivot (ordre croissant) : L(piv) = -sum_{autres} v*L(c). Puis L(cible) != 0. */
    /* recalcul du reste de la cible */
    hn=0; for(int t=0;t<tgt.len;t++){ long cc=tgt.c[t]; acc[cc]=(acc[cc]+tgt.v[t])%P; if(!inact[cc]){inact[cc]=1;HPUSH((int32_t)cc);} }
    long c0=-1; long *rem=calloc(ncols,sizeof(long));
    while(hn>0){ int32_t cc; HPOP(cc); inact[cc]=0; long v=acc[cc]; if(!v)continue; acc[cc]=0; if(haspiv[cc]){ Row*pr=&piv[cc]; for(int t=0;t<pr->len;t++){ long c2=pr->c[t]; if(c2==cc)continue; acc[c2]=(acc[c2]+(long)(P-v)*pr->v[t])%P; if(!inact[c2]){inact[c2]=1;HPUSH((int32_t)c2);} } } else { rem[cc]=v; if(c0<0)c0=cc; } }
    long *L=calloc(ncols,sizeof(long)); L[c0]=1;
    for(long cc=0;cc<ncols;cc++) if(haspiv[cc]){ Row*pr=&piv[cc]; long s=0; for(int t=0;t<pr->len;t++){ long c2=pr->c[t]; if(c2==cc)continue; s=(s+(long)pr->v[t]*L[c2])%P; } L[cc]=(P-s)%P; }
    FILE*f=fopen(wf,"w"); fprintf(f,"# temoin dual n=%d m=%d p=%d e=%d : monome (A ligne par ligne puis B ligne par ligne) valeur\n",n,m,P,E);
    long nz=0; for(long cc=0;cc<ncols;cc++) if(L[cc]){ nz++; for(int t=0;t<NV;t++) fprintf(f,"%d%c",cols[cc].v[t],t==NV-1?' ':','); fprintf(f,"%ld\n",L[cc]); }
    fclose(f); fprintf(stderr,"temoin ecrit : %ld valeurs non nulles\n",nz);
  }
  return 0;
}
