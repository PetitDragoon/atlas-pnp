/* CYC-0091, expérimentateur : revérification indépendante d'un certificat écrit par ns_cert.
 *
 * Le certificat est une liste (alpha, v, y) : alpha coloration partielle (octets v*3+a triés),
 * v un sommet hors du domaine d'alpha, y dans F_p. Il affirme que
 *     F = sum y * sum_{h in H} h( x_alpha * S_v ),   S_v = x_{v,1}+x_{v,2}+x_{v,3}-1,
 * vaut |H| * c (c != 0) modulo les monômes impropres (multiples de (U) ou (A)), de degré <= d.
 * Comme F est H-invariant, son coefficient en un monôme beta vaut |Stab beta| * (somme des
 * coefficients de sum y x_alpha S_v sur l'orbite de beta) : on accumule donc les coefficients
 * de sum y x_alpha S_v par orbite. Le certificat est une réfutation de degré d ssi toutes les
 * orbites non vides ont une somme nulle et l'orbite vide une somme c non nulle.
 *
 * Ce programme reconstruit le graphe et le groupe à partir de la définition, contrôle que chaque
 * élément est un automorphisme, canonise par FORCE BRUTE sur tous les éléments (sommets x
 * permutations de couleurs) sans l'astuce de renommage de ns_cert, contrôle que chaque alpha
 * est propre, de taille <= d-1, et que v est hors de son domaine.
 *
 * Usage : verif_cert certificat.bin
 * Compilation : cc -O2 -o verif_cert verif_cert.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint64_t u64; typedef uint32_t u32;
static int K,R,n,N,D; static u64 P;
static int adj[64][64];
static int nH; static unsigned char Hv[512][64]; static unsigned char Hc[512][3];

static int idx(int v,int i){ v%=n; if(v<0) v+=n; return i*n+v; }

static u64 cle(const int *vs, const int *cs, int m){
  /* tri par (sommet, couleur) puis empaquetage ; la taille en tête */
  int a[8]; for(int i=0;i<m;i++) a[i]=vs[i]*3+cs[i];
  for(int i=1;i<m;i++){ int x=a[i], j=i-1; while(j>=0 && a[j]>x){ a[j+1]=a[j]; j--; } a[j+1]=x; }
  u64 k=(u64)m<<56; for(int i=0;i<m;i++) k|=(u64)a[i]<<(8*(6-i)); return k;
}
static u64 canon(const int *vs, const int *cs, int m){
  u64 best=~0ULL; int w[8], c[8];
  for(int h=0; h<nH; h++){ for(int i=0;i<m;i++){ w[i]=Hv[h][vs[i]]; c[i]=Hc[h][cs[i]]; } u64 k=cle(w,c,m); if(k<best) best=k; }
  return best;
}

typedef struct { u64 k; u32 v; } cell;
static cell *T; static u64 cap, cnt;
static u64 mix(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; x*=0xc4ceb9fe1a85ec53ULL; x^=x>>33; return x; }
static void put(u64 k, u64 add);
static void grow(void){ cell *o=T; u64 oc=cap; cap*=2; T=malloc(cap*sizeof(cell)); for(u64 i=0;i<cap;i++) T[i].k=~0ULL; cnt=0;
  for(u64 i=0;i<oc;i++) if(o[i].k!=~0ULL) put(o[i].k,o[i].v); free(o); }
static void put(u64 k, u64 add){ if((cnt+1)*2>cap) grow(); u64 i=mix(k)&(cap-1); while(T[i].k!=~0ULL && T[i].k!=k) i=(i+1)&(cap-1);
  if(T[i].k==~0ULL){ T[i].k=k; T[i].v=0; cnt++; } T[i].v=(u32)((T[i].v+add)%P); }

int main(int argc,char**argv){
  if(argc<2){ fprintf(stderr,"usage: verif_cert certificat.bin\n"); return 1; }
  FILE *f=fopen(argv[1],"rb"); if(!f){ perror("ouverture"); return 1; }
  u64 hdr[4], ny; if(fread(hdr,8,4,f)!=4 || fread(&ny,8,1,f)!=1){ fprintf(stderr,"entête\n"); return 1; }
  K=(int)hdr[0]; R=(int)hdr[1]; P=hdr[2]; D=(int)hdr[3];
  n=2*K+1; N=n*(R+1)+1; int z=N-1; memset(adj,0,sizeof adj);
  for(int v=0;v<n;v++){ adj[idx(v,0)][idx(v+1,0)]=adj[idx(v+1,0)][idx(v,0)]=1;
    for(int i=0;i<R;i++){ adj[idx(v,i)][idx(v+1,i+1)]=adj[idx(v+1,i+1)][idx(v,i)]=1; adj[idx(v+1,i)][idx(v,i+1)]=adj[idx(v,i+1)][idx(v+1,i)]=1; }
    adj[z][idx(v,R)]=adj[idx(v,R)][z]=1; }
  /* groupe : rotations d'ordre premier à p, réflexion ; S3 si p>3, {id,(1 2)} si p=3 */
  int s=1,m0=n; while(m0%(int)P==0){ m0/=(int)P; s*=(int)P; }
  int perms[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}}; int npc = P>3? 6 : 2;
  nH=0;
  for(int t=0;t<n;t+=s) for(int fl=0;fl<2;fl++) for(int pc=0;pc<npc;pc++){
    for(int i=0;i<=R;i++) for(int v=0;v<n;v++) Hv[nH][idx(v,i)]=(unsigned char)idx(fl? t-v : t+v, i);
    Hv[nH][z]=(unsigned char)z; for(int a=0;a<3;a++) Hc[nH][a]=(unsigned char)perms[pc][a];
    for(int a=0;a<N;a++) for(int b=0;b<N;b++) if(adj[a][b]!=adj[Hv[nH][a]][Hv[nH][b]]){ fprintf(stderr,"pas un automorphisme\n"); return 1; }
    nH++; }
  if((u64)nH%P==0){ fprintf(stderr,"|H| divisible par p\n"); return 1; }
  printf("G_{%d,%d}, p=%llu, degré annoncé %d, |H|=%d, %llu lignes dans le certificat\n",K,R,(unsigned long long)P,D,nH,(unsigned long long)ny);
  cap=1<<22; T=malloc(cap*sizeof(cell)); for(u64 i=0;i<cap;i++) T[i].k=~0ULL; cnt=0;
  u64 err=0;
  for(u64 q=0;q<ny;q++){
    u64 key; unsigned char v; u32 y;
    if(fread(&key,8,1,f)!=1||fread(&v,1,1,f)!=1||fread(&y,4,1,f)!=1){ fprintf(stderr,"lecture\n"); return 1; }
    int m=(int)(key>>56); int vs[8], cs[8]; u64 dom=0;
    if(m>D-1){ err++; continue; }
    for(int i=0;i<m;i++){ int b=(int)((key>>(8*(6-i)))&0xFF); vs[i]=b/3; cs[i]=b%3; if(vs[i]>=N || (dom>>vs[i]&1)){ err++; } dom|=1ULL<<vs[i]; }
    for(int i=0;i<m;i++) for(int j=i+1;j<m;j++) if(adj[vs[i]][vs[j]] && cs[i]==cs[j]) err++;
    if(v>=N || (dom>>v&1)){ err++; continue; }
    if(y%P==0) continue;
    /* x_alpha * S_v = sum_a x_alpha x_{v,a} - x_alpha ; termes impropres omis */
    put(canon(vs,cs,m), P - y%P);
    for(int a=0;a<3;a++){
      int ok=1; for(int i=0;i<m;i++) if(adj[vs[i]][v] && cs[i]==a){ ok=0; break; }
      if(!ok) continue;
      vs[m]=v; cs[m]=a; put(canon(vs,cs,m+1), y%P);
    }
  }
  fclose(f);
  u64 nz=0; u32 c0=0;
  for(u64 i=0;i<cap;i++) if(T[i].k!=~0ULL){ if(T[i].k==0) c0=T[i].v; else if(T[i].v) nz++; }
  printf("entrées mal formées : %llu ; orbites touchées : %llu ; orbites non vides de somme non nulle : %llu ; somme sur l'orbite vide : %u\n",
    (unsigned long long)err,(unsigned long long)cnt,(unsigned long long)nz,c0);
  if(!err && !nz && c0){ printf("VERDICT : certificat VALIDE, réfutation de degré <= %d sur F_%llu\n",D,(unsigned long long)P); return 0; }
  printf("VERDICT : certificat INVALIDE\n"); return 2;
}
