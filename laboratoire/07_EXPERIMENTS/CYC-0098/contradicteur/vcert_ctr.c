/* Contradicteur CYC-0098 : vérificateur indépendant d'un certificat ordinaire de XY = I_N.
 * Entrée (format canonique de l'expérimentateur) : "n N p D nb" puis nb lignes "i j c d v1..vd",
 * terme c*x^v du multiplicateur g_ij ; x_{i,k} -> i*n+k, y_{k,j} -> N*n+k*N+j.
 * Reconstruit f_ij = sum_k x_ik y_kj - [i=j], développe sum g_ij f_ij mod p en P passes
 * (partition par hachage), exige : somme = 1 et deg g + 2 <= D.  Usage : ./vcert_ctr fichier P */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
static int n, N, p, D; static long nb;
static int *ti, *tj, *tc, *td; static unsigned char *tv; /* tv : 16 octets par terme */
static u128 *K; static int *Vv; static uint64_t cap;
static uint64_t h64(u128 k){ uint64_t a=(uint64_t)k,b=(uint64_t)(k>>64); uint64_t h=a*0xff51afd7ed558ccdULL ^ (b+0x9e3779b97f4a7c15ULL)*0xc4ceb9fe1a85ec53ULL; h^=h>>33; h*=0xff51afd7ed558ccdULL; h^=h>>33; return h; }
static u128 key(int *v, int d){ int w[20]; memcpy(w,v,d*sizeof(int));
  for(int a=1;a<d;a++){int x=w[a],b=a-1; while(b>=0&&w[b]>x){w[b+1]=w[b];b--;} w[b+1]=x;}
  u128 k=0; for(int t=0;t<d;t++) k=(k<<8)|(u128)(unsigned)(w[t]+1); return k; }
static int pass_, P;
static long ndist=0;
static void add(u128 k, int c){ uint64_t h=h64(k); if((int)(h%P)!=pass_) return; h=(h/P)&(cap-1);
  while(1){ if(Vv[h]==-1){K[h]=k;Vv[h]=((c%p)+p)%p; ndist++; return;} if(K[h]==k){Vv[h]=(Vv[h]+c%p+p)%p; return;} h=(h+1)&(cap-1);} }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); P=argc>2?atoi(argv[2]):1;
  if(fscanf(f,"%d %d %d %d %ld",&n,&N,&p,&D,&nb)!=5) return 2;
  ti=malloc(nb*sizeof(int)); tj=malloc(nb*sizeof(int)); tc=malloc(nb*sizeof(int)); td=malloc(nb*sizeof(int)); tv=malloc(nb*16);
  int degmax=0, bad=0;
  for(long t=0;t<nb;t++){ if(fscanf(f,"%d %d %d %d",&ti[t],&tj[t],&tc[t],&td[t])!=4) return 3;
    if(td[t]>14) return 4; for(int a=0;a<td[t];a++){int v; if(fscanf(f,"%d",&v)!=1) return 5; tv[t*16+a]=(unsigned char)v;}
    if(tc[t]%p && td[t]+2>D) bad++; if(td[t]>degmax) degmax=td[t]; }
  fclose(f);
  cap=1ULL<<25; K=malloc(cap*sizeof(u128)); Vv=malloc(cap*sizeof(int));
  long nonzero=0; int constv=0; long totdist=0;
  for(pass_=0;pass_<P;pass_++){ memset(Vv,0xff,cap*sizeof(int)); ndist=0;
    for(long t=0;t<nb;t++){ int c=tc[t]%p; if(!c) continue; int v[20]; int d=td[t];
      for(int a=0;a<d;a++) v[a]=tv[t*16+a];
      for(int k=0;k<n;k++){ v[d]=ti[t]*n+k; v[d+1]=N*n+k*N+tj[t]; add(key(v,d+2),c); }
      if(ti[t]==tj[t]) add(key(v,d),-c);
      if(ndist> (long)(cap*0.7)){ fprintf(stderr,"table pleine\n"); return 6; } }
    for(uint64_t h=0;h<cap;h++) if(Vv[h]>0){ if(K[h]==0) constv=Vv[h]; else nonzero++; }
    totdist+=ndist; }
  int ok = (nonzero==0 && constv==((-1%p)+p)%p) ; /* sum g f = sum g (Z - I) ; on a développé g*Z - g*[i=j] : la constante vaut -(...) */
  /* La constante de sum g f est obtenue via -c * (monôme vide) : on exige qu'elle vaille 1. */
  ok = (nonzero==0 && constv==1 && bad==0);
  printf("{\"n\":%d,\"N\":%d,\"p\":%d,\"D\":%d,\"termes\":%ld,\"monomes_produits\":%ld,\"non_nuls_hors_constante\":%ld,\"constante\":%d,\"degre_max_g\":%d,\"termes_trop_hauts\":%d,\"verdict\":\"%s\"}\n",
    n,N,p,D,nb,totdist,nonzero,constv,degmax,bad, ok?"VERIFIE":"REJET");
  return ok?0:1; }
