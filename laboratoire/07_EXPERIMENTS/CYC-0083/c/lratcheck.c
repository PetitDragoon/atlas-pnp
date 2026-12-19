// Own LRAT (RUP-only) checker. usage: lratcheck formula.cnf proof.lrat core_out.txt
// Checks every added clause by unit propagation on its hints (in order), as in standard LRAT without RAT.
// On success writes the ids of original clauses used (transitively) to derive the empty clause.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { int *l; int n; int *h; int nh; char active; char orig; } Cl;
Cl *C=NULL; long capC=0; int nvars;
static void need(long id){ if(id>=capC){ long nc=capC?capC:1024; while(nc<=id) nc*=2; C=realloc(C,nc*sizeof(Cl)); memset(C+capC,0,(nc-capC)*sizeof(Cl)); capC=nc; } }
static void die(const char*m,long id){ fprintf(stderr,"ERREUR: %s (clause %ld)\n",m,id); exit(1); }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); if(!f) die("cnf",0);
  long m; if(fscanf(f," p cnf %d %ld",&nvars,&m)!=2) die("entete",0);
  int *buf=malloc(sizeof(int)*(nvars+10)*2); 
  for(long i=1;i<=m;i++){ int k=0,x; while(fscanf(f,"%d",&x)==1 && x) { if(abs(x)>nvars) die("var hors domaine",i); buf[k++]=x; }
    need(i); C[i].l=malloc(sizeof(int)*(k?k:1)); memcpy(C[i].l,buf,sizeof(int)*k); C[i].n=k; C[i].active=1; C[i].orig=1; }
  fclose(f);
  signed char *val=calloc(nvars+1,1);
  FILE*p=fopen(argv[2],"r"); if(!p) die("preuve",0);
  long last=0, added=0; int *hb=malloc(sizeof(int)*1); long hcap=1;
  char line[1<<16]; long id; 
  // token based reading
  while(fscanf(p,"%ld",&id)==1){
    int c=fgetc(p); while(c==' ') c=fgetc(p);
    if(c=='d'){ int x; while(fscanf(p,"%d",&x)==1 && x){ if(x<=0||x>=capC||!C[x].active) die("suppression invalide",x); C[x].active=0; } continue; }
    ungetc(c,p);
    int k=0,x; while(fscanf(p,"%d",&x)==1 && x){ if(abs(x)>nvars) die("var hors domaine",id); buf[k++]=x; }
    long nh=0; while(fscanf(p,"%d",&x)==1 && x){ if(x<0) die("RAT non accepte",id); if(nh>=hcap){hcap*=2; hb=realloc(hb,sizeof(int)*hcap);} hb[nh++]=x; }
    if(id<=m || (id<capC && C[id].l)) die("identifiant invalide",id);
    // assign negation
    for(int i=0;i<k;i++){ int v=abs(buf[i]); signed char s=buf[i]>0?-1:1; if(val[v]==-s) die("tautologie",id); val[v]=s; }
    int conflict=0; int *assigned=malloc(sizeof(int)*(nh+1)); int na=0;
    for(long i=0;i<nh;i++){
      if(conflict) die("indication apres conflit",id);
      long h=hb[i]; if(h<=0||h>=capC||!C[h].active) die("indication invalide",id);
      int fr=0,nf=0;
      for(int j=0;j<C[h].n;j++){ int l=C[h].l[j]; signed char s=val[abs(l)]; if(s==(l>0?1:-1)) die("premisse satisfaite",id); if(s==0){ nf++; fr=l; } }
      if(nf==0) conflict=1; else if(nf==1){ val[abs(fr)]=fr>0?1:-1; assigned[na++]=abs(fr); } else die("premisse non unitaire",id);
    }
    if(!conflict) die("pas de contradiction",id);
    for(int i=0;i<na;i++) val[assigned[i]]=0; free(assigned);
    for(int i=0;i<k;i++) val[abs(buf[i])]=0;
    need(id); C[id].l=malloc(sizeof(int)*(k?k:1)); memcpy(C[id].l,buf,sizeof(int)*k); C[id].n=k; C[id].active=1;
    C[id].h=malloc(sizeof(int)*(nh?nh:1)); memcpy(C[id].h,hb,sizeof(int)*nh); C[id].nh=nh;
    added++;
    if(k==0){ last=id; break; }
  }
  fclose(p);
  if(!last) die("pas de clause vide",0);
  // backward traversal
  char *seen=calloc(capC,1); long *st=malloc(sizeof(long)*capC); long sp=0; st[sp++]=last; long core=0;
  FILE*o=fopen(argv[3],"w");
  while(sp){ long x=st[--sp]; if(seen[x]) continue; seen[x]=1; if(x<=m){ core++; continue; } for(int i=0;i<C[x].nh;i++) st[sp++]=C[x].h[i]; }
  for(long i=1;i<=m;i++) if(seen[i]) fprintf(o,"%ld\n",i);
  fclose(o);
  printf("OK: %ld ajouts verifies jusqu'a la clause vide; noyau de %ld clauses d'origine sur %ld\n",added,core,m);
  return 0;
}
