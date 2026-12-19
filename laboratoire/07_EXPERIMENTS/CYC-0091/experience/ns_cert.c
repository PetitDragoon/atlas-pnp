/* CYC-0091, expérimentateur (phase 6) : degré du Nullstellensatz de la 3-coloration
 * (codage booléen figé de l'énoncé) de G_{k,r} = M_r(C_{2k+1}) sur F_p, avec EXTRACTION
 * de la réfutation trouvée.
 *
 * Programme écrit à neuf (il ne reprend pas le code de A, B ou C).
 *
 * Système dual réduit aux orbites (H = automorphismes x couleurs, |H| premier à p) :
 *   inconnues  : orbites de colorations partielles PROPRES d'au plus d sommets ;
 *   lignes     : L(alpha, v) = sum_a e[alpha + (v:a)] - e[alpha], |alpha| <= d-1, v hors du domaine,
 *                les extensions impropres étant omises (elles sont dans l'idéal de (U) et (A)).
 *   L(alpha, v) est l'image, en coordonnées d'orbites, du produit x_alpha * S_v, de degré |alpha|+1.
 * Une réfutation de degré d existe ssi e[vide] est combinaison des lignes (|H| inversible mod p).
 *
 * Élimination creuse, pivot = plus grande colonne (les identifiants croissent avec la taille).
 * Chaque réduction est journalisée ; quand e[vide] apparaît, on remonte le journal pour
 * obtenir des coefficients y(alpha, v) tels que sum y * L(alpha, v) = e[vide].
 * Le certificat (alpha canonique, v, y) est écrit en binaire ; verif_cert.c le revérifie
 * indépendamment (canonisation par force brute sur tout le groupe).
 *
 * Usage : ns_cert k r p dmax [plafond_s] [certificat.bin|-] [sansjournal] [inverse]
 * Compilation : cc -O2 -o ns_cert ns_cert.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

typedef uint64_t u64; typedef uint32_t u32;

static int K, R, n, N, DMAX; static u64 P;
static u64 nb[64];
static int NGV, ncolp; static unsigned char gv[64][64]; static unsigned char cperm[6][3];

static double now(void){ struct timespec ts; clock_gettime(CLOCK_MONOTONIC,&ts); return ts.tv_sec+1e-9*ts.tv_nsec; }
static u64 mulm(u64 a, u64 b){ return a*b%P; }
static u64 pw(u64 a, u64 e){ u64 r=1; a%=P; while(e){ if(e&1) r=mulm(r,a); a=mulm(a,a); e>>=1; } return r; }
static u64 invm(u64 a){ return pw(a,P-2); }

static int vtx(int v, int i){ v%=n; if(v<0) v+=n; return i*n+v; }

static void graphe(void){
  n=2*K+1; N=n*(R+1)+1; if(N>64){ fprintf(stderr,"N>64\n"); exit(1); }
  memset(nb,0,sizeof nb); int z=N-1;
  #define ARETE(a,b) do{ nb[a]|=1ULL<<(b); nb[b]|=1ULL<<(a); }while(0)
  for(int v=0; v<n; v++){
    ARETE(vtx(v,0),vtx(v+1,0));
    for(int i=0;i<R;i++){ ARETE(vtx(v,i),vtx(v+1,i+1)); ARETE(vtx(v+1,i),vtx(v,i+1)); }
    ARETE(z,vtx(v,R));
  }
  int ne=0; for(int a=0;a<N;a++) ne+=__builtin_popcountll(nb[a]);
  if(ne/2 != n*(2*R+2)){ fprintf(stderr,"nombre d'aretes inattendu\n"); exit(1); }
}

static void groupe(void){
  /* rotations d'ordre premier à p, réflexion ; couleurs S3 si p > 3, {id,(1 2)} si p = 3 */
  int s=1, m=n; while(m%(int)P==0 && P>1){ m/=P; s*=P; }
  NGV=0; int z=N-1;
  for(int t=0;t<n;t+=s) for(int f=0; f<2; f++){
    for(int i=0;i<=R;i++) for(int v=0;v<n;v++) gv[NGV][vtx(v,i)] = (unsigned char)vtx(f? t-v : t+v, i);
    gv[NGV][z]=z;
    for(int a=0;a<N;a++) for(int b=0;b<N;b++) if(((nb[a]>>b)&1) != ((nb[gv[NGV][a]]>>gv[NGV][b])&1)){ fprintf(stderr,"pas un automorphisme\n"); exit(1); }
    NGV++;
  }
  const unsigned char S3[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  if(P>3){ ncolp=6; memcpy(cperm,S3,sizeof S3); } else { ncolp=2; memcpy(cperm,S3,6); }
  if((u64)(NGV*ncolp) % P == 0){ fprintf(stderr,"|H| divisible par p\n"); exit(1); }
}

/* clé : octet de poids fort = taille ; puis les octets v*3+a triés, du plus fort au plus faible */
static inline u64 enc(const unsigned char *b, int m){ u64 k=(u64)m<<56; for(int i=0;i<m;i++) k|=(u64)b[i]<<(8*(6-i)); return k; }
static inline int dec(u64 k, unsigned char *b){ int m=(int)(k>>56); for(int i=0;i<m;i++) b[i]=(unsigned char)(k>>(8*(6-i))); return m; }

static u64 canon(const unsigned char *b, int m){
  u64 best=~0ULL; unsigned char t[8], vs[8], cs[8];
  for(int g=0; g<NGV; g++){
    /* image des sommets, tri par sommet (les couleurs suivent) */
    for(int i=0;i<m;i++){ vs[i]=gv[g][b[i]/3]; cs[i]=b[i]%3; }
    for(int i=1;i<m;i++){ unsigned char a=vs[i], c=cs[i]; int j=i-1; while(j>=0 && vs[j]>a){ vs[j+1]=vs[j]; cs[j+1]=cs[j]; j--; } vs[j+1]=a; cs[j+1]=c; }
    if(ncolp==6){
      /* groupe S3 entier : le minimum lexicographique renomme les couleurs dans l'ordre de
         première apparition (les sommets sont déjà triés) ; même clé que la boucle sur S3 */
      int ren[3]={-1,-1,-1}, nx=0;
      for(int i=0;i<m;i++){ int c=cs[i]; if(ren[c]<0) ren[c]=nx++; t[i]=(unsigned char)(vs[i]*3+ren[c]); }
      if(nx==2){ for(int c=0;c<3;c++) if(ren[c]<0) ren[c]=2; }
      u64 k=enc(t,m); if(k<best) best=k;
    } else for(int h=0; h<ncolp; h++){
      for(int i=0;i<m;i++) t[i]=(unsigned char)(vs[i]*3+cperm[h][cs[i]]);
      u64 k=enc(t,m); if(k<best) best=k;
    }
  }
  return best;
}

/* ---------- table clé -> identifiant ---------- */
static u64 *hk; static u32 *hv; static u64 hcap, hcnt;
static u64 *orb; static u64 norb, orbcap;
static inline u64 mix(u64 x){ x^=x>>31; x*=0x7fb5d329728ea185ULL; x^=x>>27; x*=0x81dadef4bc2dd44dULL; x^=x>>33; return x; }
static void hput_raw(u64 k, u32 v){ u64 i=mix(k)&(hcap-1); while(hk[i]!=~0ULL) i=(i+1)&(hcap-1); hk[i]=k; hv[i]=v; }
static void hgrow(void){ u64 oc=hcap; u64 *ok=hk; u32 *ov=hv; hcap*=2; hk=malloc(hcap*8); hv=malloc(hcap*4);
  if(!hk||!hv){ fprintf(stderr,"mémoire\n"); exit(2);} memset(hk,0xFF,hcap*8); for(u64 i=0;i<oc;i++) if(ok[i]!=~0ULL) hput_raw(ok[i],ov[i]); free(ok); free(ov); }
static u32 getid(u64 k){
  u64 i=mix(k)&(hcap-1);
  while(hk[i]!=~0ULL){ if(hk[i]==k) return hv[i]; i=(i+1)&(hcap-1); }
  if(norb==orbcap){ orbcap*=2; orb=realloc(orb,orbcap*8); if(!orb){ fprintf(stderr,"mémoire\n"); exit(2);} }
  u32 id=(u32)norb; orb[norb++]=k; hk[i]=k; hv[i]=id; hcnt++;
  if(hcnt*2>hcap) hgrow();
  return id;
}

/* ---------- pivots ---------- */
typedef struct { u32 c, v; } ent;
static ent *ar; static u64 arn, arc;           /* arène des lignes pivots (sans la tête, tête normalisée à 1) */
static u64 *poff; static u32 *plen; static unsigned char *has;
static u64 colcap;
/* journal */
static ent *jr; static u64 jrn, jrc;            /* (colonne pivot utilisée, coefficient g) */
static u64 *joff; static u32 *jlen; static u32 *pinv; /* par colonne pivot */
static u32 *porder; static u64 npiv, pordcap;   /* ordre de création */
static u32 *orig_a; static unsigned char *orig_v; /* ligne d'origine de chaque pivot (par colonne) */
static int journal = 1;

static u32 *acc, *mk, stamp=1; static u32 *hp; static u64 hn, hpc;
static void grow_cols(u64 need){
  if(need<=colcap) return; u64 nc=colcap; while(nc<need) nc*=2;
  poff=realloc(poff,nc*8); plen=realloc(plen,nc*4); has=realloc(has,nc); acc=realloc(acc,nc*4); mk=realloc(mk,nc*4);
  if(journal){ joff=realloc(joff,nc*8); jlen=realloc(jlen,nc*4); pinv=realloc(pinv,nc*4); orig_a=realloc(orig_a,nc*4); orig_v=realloc(orig_v,nc); }
  if(!poff||!plen||!has||!acc||!mk){ fprintf(stderr,"mémoire\n"); exit(2);}
  memset(has+colcap,0,nc-colcap); memset(mk+colcap,0,(nc-colcap)*4);
  colcap=nc;
}
static inline void hpush(u32 c){ if(hn==hpc){ hpc*=2; hp=realloc(hp,hpc*4);} u64 i=hn++; while(i){ u64 q=(i-1)/2; if(hp[q]>=c) break; hp[i]=hp[q]; i=q; } hp[i]=c; }
static inline u32 hpop(void){ u32 top=hp[0], x=hp[--hn]; u64 i=0; for(;;){ u64 l=2*i+1; if(l>=hn) break; u64 m=(l+1<hn && hp[l+1]>hp[l])? l+1 : l; if(hp[m]<=x) break; hp[i]=hp[m]; i=m; } if(hn) hp[i]=x; return top; }
static inline void add(u32 c, u64 v){ v%=P; if(mk[c]!=stamp){ mk[c]=stamp; acc[c]=(u32)v; hpush(c); } else acc[c]=(u32)((acc[c]+v)%P); }
static inline void jpush(u32 c, u32 g){ if(jrn==jrc){ jrc*=2; jr=realloc(jr,jrc*sizeof(ent)); if(!jr){ fprintf(stderr,"mémoire (journal)\n"); exit(2);} } jr[jrn].c=c; jr[jrn].v=g; jrn++; }

/* réduit la ligne de l'accumulateur. Renvoie la colonne du nouveau pivot, ou -1 si nulle. */
static long long reduire(u32 a_id, unsigned char v){
  u64 j0=jrn; long long res=-1;
  while(hn){
    u32 c=hpop(); if(mk[c]!=stamp) continue; u32 x=acc[c]; mk[c]=0; if(!x) continue;
    if(has[c]){
      u64 g=P-x; /* acc += g * pivot(c), pivot normalisé de tête 1 */
      if(journal) jpush(c,(u32)g);
      ent *pr=ar+poff[c]; u32 L=plen[c];
      for(u32 j=0;j<L;j++) add(pr[j].c, g*pr[j].v);
    } else {
      u64 iv=invm(x); u64 st=arn;
      while(hn){ u32 cc=hpop(); if(mk[cc]!=stamp) continue; u32 y=acc[cc]; mk[cc]=0; if(!y) continue;
        if(arn==arc){ arc*=2; ar=realloc(ar,arc*sizeof(ent)); if(!ar){ fprintf(stderr,"mémoire (arène)\n"); exit(2);} }
        ar[arn].c=cc; ar[arn].v=(u32)(y*iv%P); arn++; }
      has[c]=1; poff[c]=st; plen[c]=(u32)(arn-st);
      if(journal){ joff[c]=j0; jlen[c]=(u32)(jrn-j0); pinv[c]=(u32)iv; orig_a[c]=a_id; orig_v[c]=v;
        if(npiv==pordcap){ pordcap*=2; porder=realloc(porder,pordcap*4);} porder[npiv]=c; }
      npiv++;
      res=c; break;
    }
  }
  hn=0; stamp++; if(!stamp){ memset(mk,0,colcap*4); stamp=1; }
  if(res<0 && journal) jrn=j0; /* ligne nulle : journal inutile */
  return res;
}

int main(int argc, char **argv){
  if(argc<5){ fprintf(stderr,"usage : ns_cert k r p dmax [plafond_s] [certificat.bin|-]\n"); return 1; }
  K=atoi(argv[1]); R=atoi(argv[2]); P=strtoull(argv[3],0,10); DMAX=atoi(argv[4]);
  double cap = argc>5? atof(argv[5]) : 1800; const char *fc = argc>6? argv[6] : NULL;
  if(fc && !strcmp(fc,"-")) { fc=NULL; }
  int inverse=0;
  for(int a=7;a<argc;a++){ if(!strcmp(argv[a],"sansjournal")) journal=0; else if(!strcmp(argv[a],"inverse")) inverse=1; }
  if(DMAX>7){ fprintf(stderr,"dmax <= 7\n"); return 1; }
  double t0=now();
  graphe(); groupe();
  printf("G_{%d,%d} : %d sommets, p=%llu, |H|=%d (sommets %d x couleurs %d), journal=%s\n",K,R,N,(unsigned long long)P,NGV*ncolp,NGV,ncolp, journal?"oui":"non");
  hcap=1<<22; hk=malloc(hcap*8); hv=malloc(hcap*4); memset(hk,0xFF,hcap*8);
  orbcap=1<<20; orb=malloc(orbcap*8); norb=0; getid(0); /* identifiant 0 : coloration vide */
  colcap=1; grow_cols(1<<20);
  arc=1<<22; ar=malloc(arc*sizeof(ent)); jrc=1<<22; jr=malloc(jrc*sizeof(ent)); pordcap=1<<20; porder=malloc(pordcap*4);
  hpc=1<<12; hp=malloc(hpc*4);
  u64 lv[10]; lv[0]=0; lv[1]=1; int trouve=0; u64 nl_tot=0; long long fin_a=-1; int fin_v=-1;
  for(int d=1; d<=DMAX && !trouve; d++){
    u64 nl=0;
    /* option « inverse » : au dernier degré, les alpha sont pris du dernier créé au premier
       (l'ordre ne change que la vitesse d'apparition de e[vide], pas la décision exacte) */
    int inv_ici = inverse && d==DMAX;
    for(u64 q=0; q<lv[d]-lv[d-1] && !trouve; q++){
      u64 id = inv_ici ? lv[d]-1-q : lv[d-1]+q;
      unsigned char b[8]; int m=dec(orb[id],b); u64 dom=0; int col[64];
      for(int i=0;i<m;i++){ dom|=1ULL<<(b[i]/3); col[b[i]/3]=b[i]%3; }
      for(int v=0; v<N; v++){
        if(dom>>v&1) continue;
        grow_cols(norb+8);
        add((u32)id, P-1);
        for(int a=0;a<3;a++){
          int bad=0; u64 t=nb[v]&dom; while(t){ int w=__builtin_ctzll(t); t&=t-1; if(col[w]==a){ bad=1; break; } }
          if(bad) continue;
          unsigned char bb[8]; int j=0, x=v*3+a, ins=0;
          for(int i=0;i<m;i++){ if(!ins && b[i]>x){ bb[j++]=(unsigned char)x; ins=1; } bb[j++]=b[i]; }
          if(!ins) bb[j++]=(unsigned char)x;
          u32 c=getid(canon(bb,m+1)); grow_cols(norb+8); add(c,1);
        }
        long long pc=reduire((u32)id,(unsigned char)v); nl++;
        if(pc==0){ trouve=1; fin_a=(long long)id; fin_v=v; break; }
        if((nl&0xFFFF)==0){
          double el=now()-t0;
          double memo = (double)norb*(journal? 70.0:45.0) + (double)arn*8 + (double)jrn*8;
          if(memo>11e9){ printf("GARDE MÉMOIRE (~11 Go) au degré %d : %llu orbites, rang %llu [%.0f s]\n",d,(unsigned long long)norb,(unsigned long long)npiv,el); return 4; }
          if(el>cap){ printf("PLAFOND (%.0f s) au degré %d : %llu orbites, %llu lignes, rang %llu, arène %llu, journal %llu\n",el,d,(unsigned long long)norb,(unsigned long long)(nl_tot+nl),(unsigned long long)npiv,(unsigned long long)arn,(unsigned long long)jrn); return 3; }
        }
      }
    }
    nl_tot+=nl; lv[d+1]=norb;
    printf("d=%d : orbites de taille %d = %llu, inconnues = %llu, lignes = %llu, rang = %llu, arène = %llu, journal = %llu, réfutation = %s [%.1f s]\n",
      d,d,(unsigned long long)(norb-lv[d]),(unsigned long long)norb,(unsigned long long)nl,(unsigned long long)npiv,(unsigned long long)arn,(unsigned long long)jrn, trouve?"OUI":"non", now()-t0);
    fflush(stdout);
    if(trouve) printf("RÉSULTAT : réfutation de degré %d sur F_%llu (lignes de taille d'alpha <= %d)\n", d,(unsigned long long)P,d-1);
  }
  if(!trouve){ printf("RÉSULTAT : pas de réfutation de degré %d sur F_%llu (décision exacte, |H| premier à p)\n",DMAX,(unsigned long long)P); return 0; }
  if(!journal) return 0;
  /* ---------- extraction ---------- */
  double t1=now();
  /* La colonne 0 est devenue pivot : sa ligne normalisée est e[0] = inv0 * (r_T + sum g P_c). */
  u32 *w=calloc(norb,4);
  /* coefficients sur les lignes d'origine : table (alpha_id, v) -> y, stockée par paires */
  typedef struct { u32 a; unsigned char v; u32 y; } yy; yy *Y=NULL; u64 ny=0, cy=0;
  #define PUSHY(A,V,VAL) do{ if(ny==cy){ cy=cy?cy*2:(1<<20); Y=realloc(Y,cy*sizeof(yy)); } Y[ny].a=(A); Y[ny].v=(unsigned char)(V); Y[ny].y=(u32)(VAL); ny++; }while(0)
  /* le pivot 0 est le dernier de porder */
  for(long long q=(long long)npiv-1; q>=0; q--){
    u32 c=porder[q]; u64 wc = (c==0)? 1 : w[c]; if(!wc) continue;
    u64 f = wc*pinv[c]%P;
    PUSHY(orig_a[c], orig_v[c], f);
    for(u32 j=0;j<jlen[c];j++){ ent e=jr[joff[c]+j]; w[e.c]=(u32)((w[e.c] + f*e.v)%P); }
  }
  printf("EXTRACTION : %llu lignes d'origine de coefficient non nul [%.1f s]\n",(unsigned long long)ny, now()-t1);
  if(fc){
    FILE *f=fopen(fc,"wb"); if(!f){ perror("certificat"); return 1; }
    u64 hdr[4]={(u64)K,(u64)R,P,(u64)DMAX}; fwrite(hdr,8,4,f); fwrite(&ny,8,1,f);
    for(u64 i=0;i<ny;i++){ u64 key=orb[Y[i].a]; fwrite(&key,8,1,f); fwrite(&Y[i].v,1,1,f); fwrite(&Y[i].y,4,1,f); }
    fclose(f); printf("certificat écrit : %s\n",fc);
  }
  /* contrôle interne rapide : recombinaison avec la canonisation du programme */
  {
    u32 *s=calloc(norb,4); u64 nz=0;
    for(u64 i=0;i<ny;i++){
      unsigned char b[8]; int m=dec(orb[Y[i].a],b); u64 dom=0; int col[64]; int v=Y[i].v;
      for(int t=0;t<m;t++){ dom|=1ULL<<(b[t]/3); col[b[t]/3]=b[t]%3; }
      s[Y[i].a]=(u32)((s[Y[i].a] + (P-Y[i].y))%P);
      for(int a=0;a<3;a++){ int bad=0; u64 t=nb[v]&dom; while(t){ int ww=__builtin_ctzll(t); t&=t-1; if(col[ww]==a){bad=1;break;} } if(bad) continue;
        unsigned char bb[8]; int j=0,x=v*3+a,ins=0; for(int t2=0;t2<m;t2++){ if(!ins&&b[t2]>x){bb[j++]=(unsigned char)x;ins=1;} bb[j++]=b[t2]; } if(!ins) bb[j++]=(unsigned char)x;
        u64 k=canon(bb,m+1); u64 ii=mix(k)&(hcap-1); while(hk[ii]!=k) ii=(ii+1)&(hcap-1); u32 c=hv[ii];
        s[c]=(u32)((s[c]+Y[i].y)%P); }
    }
    for(u64 c=1;c<norb;c++) if(s[c]) nz++;
    printf("CONTRÔLE INTERNE : somme y*L = %u * e[vide], %llu autres coordonnées non nulles\n", s[0], (unsigned long long)nz);
  }
  printf("[%.1f s]\n", now()-t0);
  return 0;
}
