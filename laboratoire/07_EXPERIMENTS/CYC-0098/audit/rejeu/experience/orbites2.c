/* CYC-0098 · expérimentateur · recherche d'un certificat homogène Z_00^e ∈ J sur F_2, réduit par un
 * groupe H d'ordre IMPAIR (formulation homogène de C, § 1 ; réduction par symétrie, lemme 0.2 de B).
 *
 * Système : X de taille N × n, Y de taille n × N, Z = XY. J est engendré par G_ij = Z_ij (i != j) et
 * G_tt = Z_tt - Z_00 (t >= 1). On cherche Z_00^e = sum a_ij G_ij avec a_ij homogènes de bidegré (e-1, e-1).
 *
 * Groupe : H = H_ext × H_int, H_ext permute les indices extérieurs 1..N-1 (0 est fixe), H_int les
 * indices intérieurs 0..n-1 ; les générateurs sont donnés en argument. On vérifie |H| impair.
 * Sur F_2 et |H| impair :
 *   - un certificat existe si et seulement s'il en existe un H-équivariant (moyenne sur H) ;
 *   - la somme sur H de h(mu G) vaut, monôme par monôme, la somme des coefficients des termes de mu G
 *     qui tombent dans l'orbite du monôme (chaque stabilisateur est d'ordre impair, donc ≡ 1) ;
 *   - Z_00^e est H-invariant (H fixe l'indice extérieur 0).
 * On écrit donc une colonne par orbite de couples (mu, G) (représentant = clé minimale), une ligne par
 * orbite de monômes de bidegré (e, e), et on résout « cible ∈ image » par élimination sur F_2,
 * en gardant de quoi reconstruire les coefficients lambda (graphe des XOR).
 * Si la cible est atteinte, on écrit le certificat ÉTENDU (toutes les images distinctes de chaque
 * couple retenu), puis la traduction en certificat ordinaire est faite par conv.py ; vcert le vérifie
 * SANS le groupe. Si la cible n'est pas atteinte, aucun certificat de degré 2e n'existe (sur F_2).
 *
 * Usage : ./orbites2 n e sortie_cert [N:taille] gen1 gen2 ...   (N par défaut n + 1 ; N <= 8)
 *   chaque générateur : « E:perm » (permutation des indices extérieurs 0..N-1, écrite comme image
 *   de 0,1,..., séparée par des virgules ; 0 doit être fixe) ou « I:perm » (indices intérieurs).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXH 4096
static int n, N, e, NH;
static unsigned char so[MAXH][16], si[MAXH][16];   /* permutations extérieure et intérieure */
static unsigned char xm[MAXH][128], ym[MAXH][128], rm[MAXH][128];

static double maintenant(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static int xc(int i, int k) { return i * n + k; }
static int yc(int k, int j) { return k * N + j; }

static void tri(int *a, int m) { for (int z = 1; z < m; z++) { int v = a[z], w = z - 1; while (w >= 0 && a[w] > v) { a[w + 1] = a[w]; w--; } a[w + 1] = v; } }
static uint64_t pack(const int *a, int m) { uint64_t k = 0; for (int z = 0; z < m; z++) k = (k << 6) | (uint64_t)a[z]; return k; }

/* ---------- table de hachage clé 64 bits -> entier */
typedef struct { uint64_t *k; int *v; uint64_t cap, nb; } Table;
static uint64_t hh(uint64_t x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
static void t_init(Table *t, uint64_t cap) { t->cap = cap; t->nb = 0; t->k = malloc(cap * 8); t->v = malloc(cap * 4); for (uint64_t z = 0; z < cap; z++) t->v[z] = -1; }
static int t_get(Table *t, uint64_t key, int nouveau) {
  if (t->nb * 2 > t->cap) { /* agrandir */
    Table u; t_init(&u, t->cap * 2);
    for (uint64_t z = 0; z < t->cap; z++) if (t->v[z] >= 0) { uint64_t s = hh(t->k[z]) & (u.cap - 1); while (u.v[s] >= 0) s = (s + 1) & (u.cap - 1); u.k[s] = t->k[z]; u.v[s] = t->v[z]; u.nb++; }
    free(t->k); free(t->v); *t = u;
  }
  uint64_t s = hh(key) & (t->cap - 1);
  while (t->v[s] >= 0) { if (t->k[s] == key) return t->v[s]; s = (s + 1) & (t->cap - 1); }
  if (nouveau < 0) return -1;
  t->k[s] = key; t->v[s] = nouveau; t->nb++; return nouveau;
}

/* ---------- monômes de bidegré (e,e) : e codes x puis e codes y, triés */
static uint64_t canon_mono(const int *xs, const int *ys) {
  uint64_t best = UINT64_MAX; int a[8], b[8];
  for (int h = 0; h < NH; h++) {
    for (int z = 0; z < e; z++) { a[z] = xm[h][xs[z]]; b[z] = ym[h][ys[z]]; }
    tri(a, e); tri(b, e);
    uint64_t k = (pack(a, e) << (6 * e)) | pack(b, e);
    if (k < best) best = k;
  }
  return best;
}

/* ---------- matrice creuse sur F_2 */
static int ncol = 0, capcol = 0; static int **col; static int *coll; static uint64_t *colkey;
static Table lignes; static int nlig = 0;
static uint64_t *ligkey; static int capl = 0;

static int ligne_de(uint64_t key) {
  int v = t_get(&lignes, key, -1);
  if (v >= 0) return v;
  if (nlig >= capl) { capl = capl ? 2 * capl : 1 << 16; ligkey = realloc(ligkey, capl * 8); }
  ligkey[nlig] = key; t_get(&lignes, key, nlig); return nlig++;
}

static void ajoute_colonne(int rel, const int *xs, const int *ys, uint64_t key) {
  /* termes de mu * G_rel */
  int i = rel / 8, j = rel % 8;
  int ids[64], m = 0;
  int X[8], Yv[8];
  for (int pass = 0; pass < 2; pass++) {
    int a, b;
    if (pass == 0) { a = i; b = j; } else { if (i != j) break; a = 0; b = 0; }
    for (int k = 0; k < n; k++) {
      for (int z = 0; z < e - 1; z++) { X[z] = xs[z]; Yv[z] = ys[z]; }
      X[e - 1] = xc(a, k); Yv[e - 1] = yc(k, b);
      tri(X, e); tri(Yv, e);
      uint64_t c = canon_mono(X, Yv);
      int id = ligne_de(c);
      /* XOR : sur F_2, +1 et -1 coïncident */
      int f = -1; for (int z = 0; z < m; z++) if (ids[z] == id) { f = z; break; }
      if (f >= 0) { ids[f] = ids[--m]; } else ids[m++] = id;
    }
  }
  if (ncol >= capcol) { capcol = capcol ? 2 * capcol : 1 << 16; col = realloc(col, capcol * sizeof(int *)); coll = realloc(coll, capcol * sizeof(int)); colkey = realloc(colkey, capcol * 8); }
  tri(ids, m);
  col[ncol] = malloc(sizeof(int) * (m ? m : 1)); memcpy(col[ncol], ids, sizeof(int) * m); coll[ncol] = m; colkey[ncol] = key; ncol++;
}

/* ---------- énumération des représentants de couples (mu, G) */
static long long couples_vus = 0;
static int xs_cur[8], stab[MAXH], nstab;
static int rk[16], cj[16];   /* capacités restantes : lignes k de Y, colonnes j de Y */
static int ys_cur[8];

static uint64_t cle_couple(int rel, const int *xs, const int *ys) {
  return ((uint64_t)rel << (12 * (e - 1))) | (pack(xs, e - 1) << (6 * (e - 1))) | pack(ys, e - 1);
}

static int rel_cur;
static void enum_y(int pos, int debut) {
  if (pos == e - 1) {
    couples_vus++;
    /* minimalité de y sous le stabilisateur de (rel, x) */
    int b[8];
    uint64_t moi = pack(ys_cur, e - 1);
    for (int s = 0; s < nstab; s++) {
      int h = stab[s];
      for (int z = 0; z < e - 1; z++) b[z] = ym[h][ys_cur[z]];
      tri(b, e - 1);
      if (pack(b, e - 1) < moi) return;
    }
    ajoute_colonne(rel_cur, xs_cur, ys_cur, cle_couple(rel_cur, xs_cur, ys_cur));
    return;
  }
  for (int c = debut; c < n * N; c++) {
    int k = c / N, j = c % N;
    if (rk[k] > 0 && cj[j] > 0) { rk[k]--; cj[j]--; ys_cur[pos] = c; enum_y(pos + 1, c); rk[k]++; cj[j]++; }
  }
}

static void traiter_x(void) {
  int I[8], K[8];
  for (int z = 0; z < e - 1; z++) { I[z] = xs_cur[z] / n; K[z] = xs_cur[z] % n; }
  for (int rel = 0; rel < N * N; rel++) {
    int i = rel / N, j = rel % N;
    if (i == j && i == 0) continue;
    if (i != j) { int ok = 0; for (int z = 0; z < e - 1; z++) if (I[z] == j) ok = 1; if (!ok) continue; }
    /* minimalité de (rel, x) */
    uint64_t moi = ((uint64_t)(i * 8 + j) << (6 * (e - 1))) | pack(xs_cur, e - 1);
    nstab = 0; int rejet = 0;
    for (int h = 1; h < NH; h++) {
      int a[8]; for (int z = 0; z < e - 1; z++) a[z] = xm[h][xs_cur[z]];
      tri(a, e - 1);
      uint64_t k = ((uint64_t)rm[h][i * 8 + j] << (6 * (e - 1))) | pack(a, e - 1);
      if (k < moi) { rejet = 1; break; }
      if (k == moi) stab[nstab++] = h;
    }
    if (rejet) continue;
    memset(rk, 0, sizeof rk); memset(cj, 0, sizeof cj);
    for (int z = 0; z < e - 1; z++) { rk[K[z]]++; cj[I[z]]++; }
    if (i != j) { cj[j]--; cj[i]++; }
    rel_cur = i * 8 + j;
    enum_y(0, 0);
  }
}

static void enum_x(int pos, int debut) {
  if (pos == e - 1) { traiter_x(); return; }
  for (int c = debut; c < N * n; c++) { xs_cur[pos] = c; enum_x(pos + 1, c); }
}

/* ---------- élimination sur F_2 avec graphe des XOR */
typedef struct { int *v; int l; } Vec;
static Vec xorv(Vec a, const int *b, int lb) {
  Vec r; r.v = malloc(sizeof(int) * (a.l + lb + 1)); r.l = 0;
  int i = 0, j = 0;
  while (i < a.l || j < lb) {
    if (j >= lb || (i < a.l && a.v[i] < b[j])) r.v[r.l++] = a.v[i++];
    else if (i >= a.l || b[j] < a.v[i]) r.v[r.l++] = b[j++];
    else { i++; j++; }
  }
  free(a.v); return r;
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage\n"); return 2; }
  n = atoi(argv[1]); e = atoi(argv[2]); N = n + 1;
  for (int a = 4; a < argc; a++) if (argv[a][0] == 'N' && argv[a][1] == ':') N = atoi(argv[a] + 2);  /* XY = I_N, N > n + 1 */
  const char *sortie = argv[3];
  if (N > 8 || N < n + 1 || n > 8 || e > 5) { fprintf(stderr, "tailles hors limites (N <= 8, e <= 5)\n"); return 2; }
  /* clôture du groupe */
  int gens_o[32][16], gens_i[32][16], ng = 0;
  for (int a = 4; a < argc; a++) {
    if (argv[a][0] == 'N') continue;
    for (int z = 0; z < N; z++) gens_o[ng][z] = z;
    for (int z = 0; z < n; z++) gens_i[ng][z] = z;
    char *s = argv[a] + 2; int z = 0;
    char *tok = strtok(s, ",");
    while (tok) { if (argv[a][0] == 'E') gens_o[ng][z++] = atoi(tok); else gens_i[ng][z++] = atoi(tok); tok = strtok(NULL, ","); }
    if (argv[a][0] == 'E' && gens_o[ng][0] != 0) { fprintf(stderr, "l'indice extérieur 0 doit être fixe\n"); return 2; }
    ng++;
  }
  NH = 1; for (int z = 0; z < N; z++) so[0][z] = z; for (int z = 0; z < n; z++) si[0][z] = z;
  for (int q = 0; q < NH; q++) {
    for (int g = 0; g < ng; g++) {
      unsigned char a[16], b[16];
      for (int z = 0; z < N; z++) a[z] = gens_o[g][so[q][z]];
      for (int z = 0; z < n; z++) b[z] = gens_i[g][si[q][z]];
      int deja = 0;
      for (int r = 0; r < NH; r++) if (!memcmp(so[r], a, N) && !memcmp(si[r], b, n)) { deja = 1; break; }
      if (!deja) { if (NH >= MAXH) { fprintf(stderr, "groupe trop grand\n"); return 2; } memcpy(so[NH], a, N); memcpy(si[NH], b, n); NH++; }
    }
  }
  if (NH % 2 == 0) { fprintf(stderr, "ordre du groupe pair (%d) : réduction interdite sur F_2\n", NH); return 2; }
  for (int h = 0; h < NH; h++) {
    for (int i = 0; i < N; i++) for (int k = 0; k < n; k++) { xm[h][xc(i, k)] = xc(so[h][i], si[h][k]); ym[h][yc(k, i)] = yc(si[h][k], so[h][i]); }
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) rm[h][i * 8 + j] = so[h][i] * 8 + so[h][j];
  }
  fprintf(stderr, "groupe d'ordre %d (impair)\n", NH);
  double t0 = maintenant();
  t_init(&lignes, 1 << 20);
  enum_x(0, 0);
  double t1 = maintenant();
  long long nnz = 0; for (int c = 0; c < ncol; c++) nnz += coll[c];
  fprintf(stderr, "couples (mu,G) énumérés après filtre (rel,x) : %lld ; colonnes (orbites) : %d ; lignes (orbites de monômes) : %d ; non-nuls : %lld ; %.1f s\n",
          couples_vus, ncol, nlig, nnz, t1 - t0);

  /* cible : Z_00^e = sum multinome(a) prod (x_0k y_k0)^a_k, coefficients mod 2 */
  Vec cible = { malloc(sizeof(int) * 4096), 0 };
  {
    int a[16]; for (int z = 0; z < n; z++) a[z] = 0;
    /* compositions de e en n parts */
    int done = 0; a[0] = e;
    int *vus = calloc(nlig + 4096, sizeof(int)); /* marque des lignes déjà posées */
    int extra = 0; (void)extra;
    while (!done) {
      /* multinome mod 2 : e! / prod a_k! impair ssi les a_k ont des bits disjoints (Lucas) */
      int ou = 0, ok = 1; for (int z = 0; z < n; z++) { if (ou & a[z]) ok = 0; ou |= a[z]; }
      if (ok) {
        int X[8], Yv[8], m = 0;
        for (int k = 0; k < n; k++) for (int r = 0; r < a[k]; r++) { X[m] = xc(0, k); Yv[m] = yc(k, 0); m++; }
        tri(X, e); tri(Yv, e);
        uint64_t c = canon_mono(X, Yv);
        int id = t_get(&lignes, c, -1);
        if (id < 0) { fprintf(stderr, "la cible touche une orbite absente de toute colonne : pas de certificat\n"); id = ligne_de(c); }
        if (id >= nlig) { }
        int deja = 0; for (int z = 0; z < cible.l; z++) if (cible.v[z] == id) deja = 1;
        if (!deja) cible.v[cible.l++] = id;   /* coefficient du représentant : on pose, on n'additionne pas */
      }
      /* composition suivante */
      int z = n - 2; while (z >= 0 && a[z] == 0) z--;
      if (z < 0) done = 1; else { a[z]--; int reste = 0; for (int w = z + 1; w < n; w++) { reste += a[w]; a[w] = 0; } a[z + 1] = reste + 1; }
    }
    free(vus);
    tri(cible.v, cible.l);
  }
  fprintf(stderr, "cible : %d orbites\n", cible.l);

  /* élimination : pivot = plus grand indice de ligne */
  int **pv = calloc(nlig, sizeof(int *)); int *pl = calloc(nlig, sizeof(int)); int *pcol = malloc(sizeof(int) * nlig);
  int *ordre_piv = malloc(sizeof(int) * nlig); int npiv = 0;
  /* graphe : pour le pivot créé au rang r, la liste des pivots (lignes) XORés pendant sa réduction */
  long long capE = 1 << 24, nE = 0; int *E = malloc(sizeof(int) * capE); long long *Edeb = malloc(sizeof(long long) * (nlig + 1));
  for (int c = 0; c < ncol; c++) {
    Vec v = { malloc(sizeof(int) * (coll[c] + 1)), coll[c] }; memcpy(v.v, col[c], sizeof(int) * coll[c]);
    long long debut = nE;
    while (v.l) {
      int r = v.v[v.l - 1];
      if (pv[r]) {
        v = xorv(v, pv[r], pl[r]);
        if (nE >= capE) { capE *= 2; E = realloc(E, sizeof(int) * capE); }
        E[nE++] = r;
      } else {
        pv[r] = v.v; pl[r] = v.l; pcol[r] = c; Edeb[npiv] = debut; ordre_piv[npiv++] = r;
        v.v = NULL; break;
      }
    }
    if (v.v) { free(v.v); nE = debut; }   /* colonne dépendante : rien à garder */
  }
  Edeb[npiv] = nE;
  double t2 = maintenant();
  long long fill = 0; for (int r = 0; r < nlig; r++) fill += pl[r];
  fprintf(stderr, "élimination : %d pivots, remplissage %lld, arêtes %lld, %.1f s\n", npiv, fill, nE, t2 - t1);

  /* réduction de la cible */
  unsigned char *cnt = calloc(nlig, 1);
  Vec t = { malloc(sizeof(int) * (cible.l + 1)), cible.l }; memcpy(t.v, cible.v, sizeof(int) * cible.l); int atteinte = 1;
  while (t.l) {
    int r = t.v[t.l - 1];
    if (!pv[r]) { atteinte = 0; break; }
    t = xorv(t, pv[r], pl[r]); cnt[r] ^= 1;
  }
  if (!atteinte) {
    printf("{\"n\": %d, \"e\": %d, \"groupe\": %d, \"colonnes\": %d, \"lignes\": %d, \"resultat\": \"PAS DE CERTIFICAT\", \"secondes\": %.1f}\n", n, e, NH, ncol, nlig, maintenant() - t0);
    return 3;
  }
  /* coefficients lambda : parcours des pivots en ordre inverse de création */
  int *rang = malloc(sizeof(int) * nlig); for (int q = 0; q < npiv; q++) rang[ordre_piv[q]] = q;
  unsigned char *lam = calloc(ncol, 1); long long nlam = 0;
  for (int q = npiv - 1; q >= 0; q--) {
    int r = ordre_piv[q];
    if (!cnt[r]) continue;
    lam[pcol[r]] ^= 1;
    for (long long z = Edeb[q]; z < Edeb[q + 1]; z++) cnt[E[z]] ^= 1;
  }
  for (int c = 0; c < ncol; c++) nlam += lam[c];
  fprintf(stderr, "cible atteinte : %lld colonnes retenues\n", nlam);
  /* contrôle dans l'espace réduit : somme des colonnes retenues = cible */
  {
    unsigned char *acc = calloc(nlig, 1);
    for (int c = 0; c < ncol; c++) if (lam[c]) for (int z = 0; z < coll[c]; z++) acc[col[c][z]] ^= 1;
    for (int z = 0; z < cible.l; z++) acc[cible.v[z]] ^= 1;
    long long bad = 0; for (int r = 0; r < nlig; r++) bad += acc[r];
    fprintf(stderr, "contrôle réduit : %lld lignes en défaut\n", bad);
    if (bad) return 4;
  }
  /* certificat étendu : toutes les images distinctes de chaque couple retenu */
  FILE *fo = fopen(sortie, "w");
  fprintf(fo, "# certificat homogène n=%d m=%d p=2 e=%d (étendu depuis un groupe d'ordre %d) ; ligne : A (m*n) ; B (n*m) ; i ; j ; coef (indices 0)\n", n, N, e, NH);
  long long ecrits = 0;
  Table vus; t_init(&vus, 1 << 16);
  for (int c = 0; c < ncol; c++) {
    if (!lam[c]) continue;
    uint64_t key = colkey[c];
    int rel = (int)(key >> (12 * (e - 1)));
    int xs[8], ys[8];
    for (int z = 0; z < e - 1; z++) { xs[z] = (key >> (6 * (2 * (e - 1) - 1 - z))) & 63; ys[z] = (key >> (6 * (e - 2 - z))) & 63; }
    free(vus.k); free(vus.v); t_init(&vus, 1 << 11);
    for (int h = 0; h < NH; h++) {
      int a[8], b[8];
      for (int z = 0; z < e - 1; z++) { a[z] = xm[h][xs[z]]; b[z] = ym[h][ys[z]]; }
      tri(a, e - 1); tri(b, e - 1);
      int r2 = rm[h][rel];
      uint64_t k2 = ((uint64_t)r2 << (12 * (e - 1))) | (pack(a, e - 1) << (6 * (e - 1))) | pack(b, e - 1);
      if (t_get(&vus, k2, -1) >= 0) continue;
      t_get(&vus, k2, 1);
      int A[64] = {0}, B[64] = {0};
      for (int z = 0; z < e - 1; z++) { A[a[z]]++; B[b[z]]++; }
      for (int z = 0; z < N * n; z++) fprintf(fo, z ? ",%d" : "%d", A[z]);
      fputc(';', fo);
      for (int z = 0; z < n * N; z++) fprintf(fo, z ? ",%d" : "%d", B[z]);
      fprintf(fo, ";%d;%d;1\n", r2 / 8, r2 % 8);
      ecrits++;
    }
  }
  fclose(fo);
  printf("{\"n\": %d, \"e\": %d, \"groupe\": %d, \"colonnes\": %d, \"lignes\": %d, \"colonnes_retenues\": %lld, \"termes_etendus\": %lld, \"resultat\": \"CERTIFICAT\", \"secondes\": %.1f}\n",
         n, e, NH, ncol, nlig, nlam, ecrits, maintenant() - t0);
  return 0;
}
