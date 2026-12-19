/* CYC-0091, expérimentateur, E4(b) : degré du Nullstellensatz de Tseitin modulo 2 sur G*,
 * en base ±1, sur un corps de caractéristique impaire (le résultat ne dépend pas de p impair).
 *
 * Réduction (démontrée dans experience.md, § E4) : variables y_e (e arête de G = arête de G*),
 * axiomes y_e^2 - 1 et prod_{e in Q} y_e - s_Q (s_Q = ±1, prod s_Q = -1). Une réfutation de
 * degré d existe ssi, dans le graphe dont les sommets sont les ensembles de faces S et les
 * arêtes S -- S xor {Q}, on va de S = vide à S = toutes les faces en n'empruntant que des
 * arêtes admissibles :
 *   convention stricte  (deg(g_Q * axiome) <= d)        : min(|dS|, |dS'|) <= d - 4 ;
 *   convention relâchée (degré des monômes après réduction <= d) : max(|dS|, |dS'|) <= d.
 * |dS| = nombre d'arêtes de G bordées par exactement une face de S.
 *
 * Entrée (stdin) : F E, puis F lignes de 4 indices d'arêtes (0..E-1).
 * Sortie : d_strict et d_relâché, avec le nombre d'états visités.
 * Usage : e4_tseitin [limite_etats] [relache]   (relache : convention relâchée seulement)
 * Compilation : cc -O2 -o e4_tseitin e4_tseitin.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint64_t u64;
typedef struct { u64 lo, hi; } m128;
static int F, E; static m128 fm[64];
static inline int bord(u64 S){ m128 b={0,0}; while(S){ int q=__builtin_ctzll(S); S&=S-1; b.lo^=fm[q].lo; b.hi^=fm[q].hi; } return __builtin_popcountll(b.lo)+__builtin_popcountll(b.hi); }

/* ensemble de u64 */
static u64 *T; static u64 cap, cnt;
static inline u64 mix(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; x*=0xc4ceb9fe1a85ec53ULL; x^=x>>33; return x; }
static int ins(u64 k){ /* clé k+1 pour réserver 0 */ u64 kk=k+1; if((cnt+1)*2>cap){ u64 oc=cap; u64 *o=T; cap*=2; T=calloc(cap,8); for(u64 i=0;i<oc;i++) if(o[i]){ u64 j=mix(o[i])&(cap-1); while(T[j]) j=(j+1)&(cap-1); T[j]=o[i]; } free(o); }
  u64 i=mix(kk)&(cap-1); while(T[i]){ if(T[i]==kk) return 0; i=(i+1)&(cap-1); } T[i]=kk; cnt++; return 1; }

/* BFS ; mode 0 strict (seuil w sur min), mode 1 relâché (seuil W sur max). Renvoie 1 si ALL atteint. */
static u64 *Q; static u64 qcap; static int *BQ;
static int atteint(int mode, int seuil, u64 limite, u64 *visites){
  u64 ALL = (F==64)? ~0ULL : ((1ULL<<F)-1);
  cap=1<<20; cnt=0; free(T); T=calloc(cap,8);
  u64 qh=0, qt=0; if(!Q){ qcap=1<<20; Q=malloc(qcap*8); BQ=malloc(qcap*sizeof(int)); }
  ins(0); Q[qt]=0; BQ[qt]=0; qt++;
  while(qh<qt){
    u64 S=Q[qh]; int b=BQ[qh]; qh++;
    if(S==ALL){ *visites=cnt; return 1; }
    for(int q=0;q<F;q++){
      u64 S2=S^(1ULL<<q); int b2=bord(S2);
      int ok = mode==0 ? ((b<b2? b:b2) <= seuil && (b>b2? b:b2) <= seuil+4) : ((b>b2? b:b2) <= seuil);
      if(!ok) continue;
      if(ins(S2)){ if(qt==qcap){ qcap*=2; Q=realloc(Q,qcap*8); BQ=realloc(BQ,qcap*sizeof(int)); } Q[qt]=S2; BQ[qt]=b2; qt++;
        if(cnt>limite){ *visites=cnt; return -1; } }
    }
  }
  *visites=cnt; return 0;
}

int main(int argc, char **argv){
  u64 limite = argc>1? strtoull(argv[1],0,10) : 300000000ULL;
  if(scanf("%d %d",&F,&E)!=2) return 1; if(F>63 || E>128){ fprintf(stderr,"trop grand\n"); return 1; }
  for(int q=0;q<F;q++){ fm[q].lo=fm[q].hi=0; for(int t=0;t<4;t++){ int e; if(scanf("%d",&e)!=1) return 1; if(e<64) fm[q].lo^=1ULL<<e; else fm[q].hi^=1ULL<<(e-64); } }
  /* contrôle : la somme de toutes les faces a un bord nul (chaque arête dans deux faces) */
  if(bord((1ULL<<F)-1)!=0){ fprintf(stderr,"bord total non nul\n"); return 1; }
  int seul_relache = (argc>2 && !strcmp(argv[2],"relache"));
  for(int mode=1; mode>=(seul_relache?1:0); mode--){
    for(int s=0; s<=E; s++){
      u64 vis; int r=atteint(mode,s,limite,&vis);
      if(r<0){ printf("%s : PLAFOND d'états (%llu) au seuil %d\n", mode? "relache":"strict",(unsigned long long)vis,s); break; }
      if(r==1){ if(mode) printf("relache : d = %d (etats visites %llu)\n", s,(unsigned long long)vis);
                else printf("strict : d = %d (seuil min %d, etats visites %llu)\n", s+4, s,(unsigned long long)vis);
                fflush(stdout); break; }
    }
  }
  return 0;
}
