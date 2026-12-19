/* php.c — systeme des pigeons sans axiomes booleens, homogene.
   S = F_p[d_ik]/(d_ik d_jk, i != j), r_i = sum_k d_ik. Teste si r_1^e est dans (r_i - r_1) S en degre e.
   Configurations : pour chaque colonne k, vide ou (ligne i, exposant a>=1).
   Usage : php n m p e [fichier_temoin]   (temoin : l(config) sur les configurations de degre e) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
static int n,m,P,E;
/* codage d'une configuration : tableau de n octets : 0 = vide, sinon (i+1) | (a<<4) avec a<=15, i<15 */
typedef struct { uint16_t c[24]; } Conf;
static Conf *cols; static long ncols=0,capc=0; static long *htab; static long hcap;
static uint64_t hc(const Conf*a){ uint64_t h=1469598103934665603ULL; for(int i=0;i<n;i++){h^=a->c[i]; h*=1099511628211ULL;} return h; }
static long findc(const Conf*a){ uint64_t h=hc(a)&(hcap-1); while(htab[h]>=0){ if(!memcmp(cols[htab[h]].c,a->c,2*n)) return htab[h]; h=(h+1)&(hcap-1);} return -1; }
static void insc(const Conf*a){ uint64_t h=hc(a)&(hcap-1); while(htab[h]>=0){ h=(h+1)&(hcap-1);} if(ncols==capc){capc=capc?2*capc:1024; cols=realloc(cols,capc*sizeof(Conf));} cols[ncols]=*a; htab[h]=ncols++; }
static Conf *L1; static long nL1,capL1;
static void enumc(int k,int rem,Conf*cur,int store){ if(k==n){ if(rem==0){ if(store){ if(nL1==capL1){capL1=capL1?2*capL1:1024; L1=realloc(L1,capL1*sizeof(Conf));} L1[nL1++]=*cur; } else insc(cur);} return;} cur->c[k]=0; enumc(k+1,rem,cur,store); for(int i=0;i<m;i++)for(int a=1;a<=rem;a++){ cur->c[k]=(uint16_t)((i+1)|(a<<8)); enumc(k+1,rem-a,cur,store);} cur->c[k]=0; }
static long countc(int k,int rem){ if(k==n) return rem==0; long t=countc(k+1,rem); for(int a=1;a<=rem;a++) t+=m*countc(k+1,rem-a); return t; }
static long powmod(long a,long b){ long r=1; a%=P; if(a<0)a+=P; while(b){ if(b&1)r=r*a%P; a=a*a%P; b>>=1;} return r; }
typedef struct { int len; int32_t*c; uint32_t*v; } Row;
int main(int argc,char**argv){
  n=atoi(argv[1]); m=atoi(argv[2]); P=atoi(argv[3]); E=atoi(argv[4]); const char*wf=argc>5?argv[5]:NULL;
  if(m>250||E>15||n>24){fprintf(stderr,"hors limites\n");return 1;}
  clock_t t0=clock();
  long tot=countc(0,E); hcap=1; while(hcap<4*tot)hcap<<=1; htab=malloc(hcap*sizeof(long)); memset(htab,-1,hcap*sizeof(long));
  Conf cur; memset(&cur,0,sizeof cur); enumc(0,E,&cur,0);
  nL1=0; if(E>=1) enumc(0,E-1,&cur,1);
  fprintf(stderr,"colonnes %ld, multiplicateurs %ld\n",ncols,nL1);
  long *acc=calloc(ncols,sizeof(long)); char*inh=calloc(ncols,1); int32_t*heap=malloc((ncols+16)*4); long hn=0;
  Row*piv=calloc(ncols,sizeof(Row)); char*hp=calloc(ncols,1); long rank=0; long long fill=0;
  #define HPUSH(x) do{ long _i=hn++; heap[_i]=(x); while(_i>0){ long _p=(_i-1)/2; if(heap[_p]<heap[_i]){int32_t _t=heap[_p];heap[_p]=heap[_i];heap[_i]=_t;_i=_p;} else break; } }while(0)
  #define HPOP(out) do{ out=heap[0]; heap[0]=heap[--hn]; long _i=0; for(;;){ long l=2*_i+1,rr=l+1,b=_i; if(l<hn&&heap[l]>heap[b])b=l; if(rr<hn&&heap[rr]>heap[b])b=rr; if(b==_i)break; int32_t _t=heap[b];heap[b]=heap[_i];heap[_i]=_t;_i=b;} }while(0)
  #define ADD(cc,val) do{ long _c=(cc); acc[_c]=(acc[_c]+(val))%P; if(!inh[_c]){inh[_c]=1; HPUSH((int32_t)_c);} }while(0)
  /* times : conf mu * d_ik */
  long ri=0;
  for(long u=0;u<=nL1*(m-1);u++){
    int isT=(u==nL1*(m-1));
    hn=0;
    if(!isT){
      long mu=u/(m-1); int i=1+(int)(u%(m-1));
      for(int pass=0;pass<2;pass++){ int row=pass?0:i; long val=pass?P-1:1;
        for(int k=0;k<n;k++){ Conf c=L1[mu]; int x=c.c[k]; if(x==0){ c.c[k]=(uint16_t)((row+1)|(1<<8)); } else if((x&255)==row+1){ c.c[k]=(uint16_t)((row+1)|(((x>>8)+1)<<8)); } else continue; long cc=findc(&c); ADD(cc,val);} }
    } else {
      /* cible r_1^E : somme sur compositions de E en n parts, coefficient multinomial */
      int a[24]; for(int k=0;k<n;k++)a[k]=0;
      /* iteration simple sur compositions */
      long long lim=1; (void)lim;
      int k0; 
      /* recursion via pile */
      int stack_k=0; int rem=E; 
      /* utiliser une boucle odometre */
      for(;;){
        /* construire a[] tel que somme = E : on enumere a[0..n-2] et a[n-1]=reste */
        int s=0; for(int k=0;k<n-1;k++) s+=a[k];
        if(s<=E){ a[n-1]=E-s; Conf c; memset(&c,0,sizeof c); long coef=1; /* multinomial mod P via factorielles exactes en long double ? E<=15 : 15! tient en 64 bits */
          long long f=1; for(int t=2;t<=E;t++) f*=t; for(int k=0;k<n;k++){ long long g=1; for(int t=2;t<=a[k];t++) g*=t; f/=g; }
          coef=(long)(f%P);
          for(int k=0;k<n;k++) if(a[k]) c.c[k]=(uint16_t)(1|(a[k]<<8));
          if(coef){ long cc=findc(&c); ADD(cc,coef);} }
        /* incrementer */
        k0=0; while(k0<n-1){ a[k0]++; int s2=0; for(int k=0;k<n-1;k++) s2+=a[k]; if(s2<=E) break; a[k0]=0; k0++; }
        if(k0==n-1) break;
      }
      (void)stack_k; (void)rem;
    }
    long pc=-1;
    while(hn>0){ int32_t cc; HPOP(cc); inh[cc]=0; long v=acc[cc]; if(!v)continue;
      if(hp[cc]){ Row*pr=&piv[cc]; acc[cc]=0; for(int t=0;t<pr->len;t++){ long c2=pr->c[t]; if(c2==cc)continue; ADD(c2,(long)(P-v)*pr->v[t]%P);} }
      else { pc=cc; long inv=powmod(v,P-2); int cap=hn+1; int32_t*nc=malloc(cap*4); uint32_t*nv=malloc(cap*4); int len=0; nc[len]=cc; nv[len]=1; len++; acc[cc]=0;
        while(hn>0){ int32_t c2; HPOP(c2); inh[c2]=0; if(acc[c2]){ nc[len]=c2; nv[len]=(uint32_t)(acc[c2]*inv%P); len++; acc[c2]=0;} }
        if(!isT){ piv[cc].len=len; piv[cc].c=nc; piv[cc].v=nv; hp[cc]=1; rank++; fill+=len; } else { free(nc); free(nv);} break; }
    }
    if(isT){
      printf("PHP n=%d m=%d p=%d e=%d colonnes=%ld rang=%ld r1^e_dans_ideal=%s temps=%.1fs\n",n,m,P,E,ncols,rank,pc<0?"OUI":"NON",(double)(clock()-t0)/CLOCKS_PER_SEC);
      if(pc>=0 && wf){
        /* temoin : comme dans nsdeg */
        hn=0; /* recalcul du reste */
        /* on refait la cible */
        int a[24]; for(int k=0;k<n;k++)a[k]=0; int k1;
        for(;;){ int s=0; for(int k=0;k<n-1;k++) s+=a[k]; if(s<=E){ a[n-1]=E-s; Conf c; memset(&c,0,sizeof c); long long f=1; for(int t=2;t<=E;t++) f*=t; for(int k=0;k<n;k++){ long long g=1; for(int t=2;t<=a[k];t++) g*=t; f/=g; } long coef=(long)(f%P); for(int k=0;k<n;k++) if(a[k]) c.c[k]=(uint16_t)(1|(a[k]<<8)); if(coef){ long cc=findc(&c); ADD(cc,coef);} }
          k1=0; while(k1<n-1){ a[k1]++; int s2=0; for(int k=0;k<n-1;k++) s2+=a[k]; if(s2<=E) break; a[k1]=0; k1++; } if(k1==n-1) break; }
        long c0=-1;
        while(hn>0){ int32_t cc; HPOP(cc); inh[cc]=0; long v=acc[cc]; if(!v)continue; acc[cc]=0; if(hp[cc]){ Row*pr=&piv[cc]; for(int t=0;t<pr->len;t++){ long c2=pr->c[t]; if(c2==cc)continue; ADD(c2,(long)(P-v)*pr->v[t]%P);} } else { if(c0<0)c0=cc; } }
        long *Lw=calloc(ncols,sizeof(long)); Lw[c0]=1;
        for(long cc=0;cc<ncols;cc++) if(hp[cc]){ Row*pr=&piv[cc]; long s=0; for(int t=0;t<pr->len;t++){ long c2=pr->c[t]; if(c2==cc)continue; s=(s+(long)pr->v[t]*Lw[c2])%P; } Lw[cc]=(P-s)%P; }
        FILE*f=fopen(wf,"w"); fprintf(f,"# temoin PHP n=%d m=%d p=%d e=%d : pour chaque colonne k, ligne:exposant (0:0 si vide) ; valeur\n",n,m,P,E); long nz=0;
        for(long cc=0;cc<ncols;cc++) if(Lw[cc]){ nz++; for(int k=0;k<n;k++){ int x=cols[cc].c[k]; fprintf(f,"%d:%d%c", x?(x&255):0, x?(x>>8):0, k==n-1?' ':','); } fprintf(f,"%ld\n",Lw[cc]); }
        fclose(f); fprintf(stderr,"temoin PHP : %ld valeurs non nulles\n",nz);
      }
    }
    ri++;
  }
  (void)fill;
  return 0;
}
