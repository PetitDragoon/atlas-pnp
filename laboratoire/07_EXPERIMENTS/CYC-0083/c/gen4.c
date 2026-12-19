// Reduced system for CYC-0083: clauses from cyclic words with block-type sequences
// S1=(1,3,2) S2=(1,6,5,2,3) S3=(1,6,5,3,2) S4=(1,6,3,4,2), all block lengths >=1, total n (odd).
// usage: gen4 n filt out.cnf out.wit out.var    (filt=0: all; filt=c>0: keep clauses whose 2-run literals all have a run <= c)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static const int A[6]={0x07,0x0B,0x0C,0x0D,0x11,0x12}; // row r (0..4) = bit (4-r)
static const int SEQ[4][5]={{0,2,1,-1,-1},{0,5,4,1,2},{0,5,4,2,1},{0,5,2,3,1}};
static const int SLEN[4]={3,5,5,5};
int n,filt; FILE*fc,*fw,*fv;
#define HC (1<<24)
uint64_t *hk; int *hv; int nv=0;
uint64_t *ck; long ncl=0; // clause dedupe
#define CC (1<<26)
static int getid(uint64_t key,int create){ size_t h=(key*0x9E3779B97F4A7C15ULL)>>40; h&=HC-1;
  while(hk[h] && hk[h]!=key) h=(h+1)&(HC-1);
  if(hk[h]) return hv[h]; if(!create) return 0; hk[h]=key; hv[h]=++nv; return nv; }
static uint64_t pack(int a,int b,int c,int d){return ((uint64_t)a<<48)|((uint64_t)b<<32)|((uint64_t)c<<16)|(uint64_t)d|(1ULL<<63);}
static uint64_t canon4(int a,int b,int c,int d){ // 2-run
  if(a<c || (a==c && b<=d)) return pack(a,b,c,d); return pack(c,d,a,b);}
// literal for a set given by runs (alternating, starting with ones), nr = 2 or 4
static int lit_of(int *r,int nr){
  uint64_t k,kc;
  if(nr==2){ k=pack(r[0],r[1],0,0); kc=pack(r[1],r[0],0,0); }
  else { k=canon4(r[0],r[1],r[2],r[3]); kc=canon4(r[1],r[2],r[3],r[0]); }
  int id=getid(k,0); if(id) return id; id=getid(kc,0); if(id) return -id;
  id=getid(k,1); fprintf(fv,"%d",id); 
  if(nr==2) fprintf(fv," %d %d\n",r[0],r[1]); else { int a=(int)(k>>48&0x7fff),b=(int)(k>>32&0xffff),c=(int)(k>>16&0xffff),d=(int)(k&0xffff); fprintf(fv," %d %d %d %d\n",a,b,c,d);} 
  return id; }
int L[5]; int s;
static void emit(){
  int k=SLEN[s]; int lits[5],m=0; int minrun_ok=1;
  for(int row=0;row<5;row++){
    int bits[5]; for(int i=0;i<k;i++) bits[i]=(A[SEQ[s][i]]>>(4-row))&1;
    // runs cyclic
    int rl[10],rb[10],nr=0;
    for(int i=0;i<k;i++){ if(nr && rb[nr-1]==bits[i]) rl[nr-1]+=L[i]; else {rl[nr]=L[i];rb[nr]=bits[i];nr++;} }
    if(nr>1 && rb[0]==rb[nr-1]){ rl[0]+=rl[nr-1]; nr--; }
    if(nr==1){ if(rb[0]) return; else continue; }
    int r[4]; int st= rb[0]?0:1; for(int i=0;i<nr;i++) r[i]=rl[(st+i)%nr];
    if(nr>4){fprintf(stderr,"too many runs\n");exit(1);}
    if(nr==4 && filt>0){ int mn=r[0]; for(int i=1;i<4;i++) if(r[i]<mn) mn=r[i]; if(mn>filt) return; }
    lits[m++]=lit_of(r,nr);
  }
  for(int i=0;i<m;i++)for(int j=i+1;j<m;j++) if(lits[j]<lits[i]){int x=lits[i];lits[i]=lits[j];lits[j]=x;}
  int q=0; for(int i=0;i<m;i++){ if(q&&lits[q-1]==lits[i]) continue; lits[q++]=lits[i]; }
  for(int i=0;i<q;i++)for(int j=0;j<q;j++) if(lits[i]==-lits[j]) return;
  uint64_t key=q; for(int i=0;i<q;i++) key=key*1000003ULL+(uint64_t)(lits[i]+500000);
  if(!key) key=0xABCDEF; size_t h=(key*0x9E3779B97F4A7C15ULL)>>36; h&=CC-1;
  while(ck[h] && ck[h]!=key) h=(h+1)&(CC-1);
  if(ck[h]) return; ck[h]=key; ncl++;
  for(int i=0;i<q;i++) fprintf(fc,"%d ",lits[i]); fprintf(fc,"0\n");
  fprintf(fw,"%d",s+1); for(int i=0;i<k;i++) fprintf(fw," %d",L[i]); fprintf(fw,"\n");
}
static void comp(int i,int rem){ int k=SLEN[s]; if(i==k-1){L[i]=rem; emit(); return;} for(int l=1;l<=rem-(k-1-i);l++){L[i]=l;comp(i+1,rem-l);} }
int main(int argc,char**argv){
  n=atoi(argv[1]); filt=atoi(argv[2]);
  hk=calloc(HC,8); hv=calloc(HC,4); ck=calloc(CC,8);
  char tmp[512]; sprintf(tmp,"%s.body",argv[3]);
  fc=fopen(tmp,"w"); fw=fopen(argv[4],"w"); fv=fopen(argv[5],"w");
  for(s=0;s<4;s++) comp(0,n);
  fclose(fc); fclose(fw); fclose(fv);
  FILE*o=fopen(argv[3],"w"); fprintf(o,"p cnf %d %ld\n",nv,ncl); fclose(o);
  char cmd[1200]; sprintf(cmd,"cat %s >> %s && rm %s",tmp,argv[3],tmp); if(system(cmd)) return 1;
  fprintf(stderr,"n=%d filt=%d vars=%d clauses=%ld\n",n,filt,nv,ncl);
  return 0;
}
