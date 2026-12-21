/* Nezavisla a posteriori enkluze D*(p) lokalnim pravidlem (vlastni konstrukce, jina nez autorska):
 *  - pravidlo: w vrstev bloku j = optimum cyklickeho retezce na kontextu 2h+1 bloku (j-h..j+h), hodnoty stredniho bloku
 *  - pro kazde okno 2h+5 bloku: objem vrstev stredniho bloku v, soucet ctvercu slozek gradientu G
 *  - F(w) <= T <= F(w) + 3*|grad_w F|^2 (w-jednotky; = 3/4 |grad_v|^2), plati pokud sin x sin y > 1/3 ve vsech vrstvach
 *  => 2E[v]/(1+p) <= D*(p) <= 2(E[v]+3E[G])/(1+p)
 * Plovouci aritmetika long double (ne intervalova): zaokrouhlovaci chyby ~1e-17 jsou zanedbatelne proti sirce intervalu.
 * Pouziti: localbound h  -> tiskne soucty podle poctu dvojek v okne (pro libovolne p) a interval pro p=1/2
 */
#define GF_NO_MAIN
#include "gf.c"
int main(int argc,char**argv){
  int h = argc == 2 ? bounded_positive(argv[1], 15) : 0;
  if (!h || 2*h+1 >= (int)(CHAR_BIT*sizeof(unsigned)) ||
      2*h+5 >= (int)(CHAR_BIT*sizeof(unsigned long))) {
    fprintf(stderr, "Expected localbound h with 1 <= h <= 15 on LP64\n");
    return 2;
  }
  init();
  int nc=2*h+1;
  unsigned NC=1u<<nc;
  if (sizeof(R) > (size_t)-1 / NC) return 2;
  R *wH=malloc(sizeof(R)*NC), *wN=malloc(sizeof(R)*NC);
  if (!wH || !wN) { free(wH); free(wN); perror("malloc"); return 2; }
  for(unsigned c=0;c<NC;c++){
    int a[64],type[MAXN],ok; R w[MAXN]; for(int i=0;i<nc;i++) a[i]=1+((c>>i)&1);
    int n=layers_cyc(nc,a,type); solve(n,type,1,w,&ok); if(!ok){fprintf(stderr,"fail\n");return 1;}
    int pos=0; for(int i=0;i<h;i++) pos+=a[i];
    wH[c]=w[pos]; wN[c]=(a[h]==2)?w[pos+1]:0;
  }
  int m=2*h+5; unsigned long NW=1ul<<m;
  R sv[64]={0}, sg[64]={0}; long cnt[64]={0}, lay[64]={0}; R minss=10, maxg=0;
  for(unsigned long t=0;t<NW;t++){
    /* bloky okna: index 0..m-1, stred c=h+2; potrebujeme vrstvy bloku c-2..c+2 */
    R w[12]; int type[12], blk[12]; int n=0;
    for(int b=h;b<=h+4;b++){ unsigned ctx=(t>>(b-h))&(NC-1); int ab=1+((t>>b)&1);
      type[n]=1; w[n]=wH[ctx]; blk[n]=b; n++;
      if(ab==2){ type[n]=0; w[n]=wN[ctx]; blk[n]=b; n++; } }
    /* derivace objemu vrstvy l podle w_{l-1},w_l,w_{l+1} pro vnitrni vrstvy 1..n-2 */
    R dv[12][3], vol[12];
    for(int l=1;l<n-1;l++){
      R a=w[l-1],b=w[l],c=w[l+1],x,y,z=PI_-b;
      if(type[l]){ x=(a+b-c)/2; y=(-a+b+c)/2; } else { x=(a+c)/2; y=b-x; }
      if(x<=0||y<=0||z<=0){ fprintf(stderr,"infeasible\n"); return 1; }
      R ss=sinl(x)*sinl(y); if(ss<minss) minss=ss;
      vol[l]=lob(x)+lob(y)+lob(z);
      R gx=-logl(2*sinl(x)), gy=-logl(2*sinl(y)), gz=-logl(2*sinl(z));
      if(type[l]){ dv[l][0]=(gx-gy)/2; dv[l][1]=(gx+gy)/2-gz; dv[l][2]=(-gx+gy)/2; }
      else       { dv[l][0]=(gx-gy)/2; dv[l][1]=gy-gz;        dv[l][2]=(gx-gy)/2; }
    }
    int j=__builtin_popcountl(t); cnt[j]++;
    for(int l=0;l<n;l++) if(blk[l]==h+2){
      if(l<2||l>n-3){ fprintf(stderr,"index\n"); return 1; }
      R g=dv[l-1][2]+dv[l][1]+dv[l+1][0];
      sv[j]+=vol[l]; sg[j]+=g*g; lay[j]++; if(fabsl(g)>maxg) maxg=fabsl(g);
    }
  }
  printf("# h=%d kontext=%d okno=%d oken=%lu min sin x sin y=%.6Lf (pozadavek >1/3) max|g_w|=%.3Le\n",h,nc,m,NW,minss,maxg);
  free(wH);
  free(wN);
  if (!(minss > 1.0L/3)) {
    fprintf(stderr, "sine-product condition not met\n");
    return 1;
  }
  R V=0,G=0; for(int j=0;j<=m;j++){ V+=sv[j]; G+=sg[j]; printf("ROW %d %d %ld %ld %.18Lf %.18Le\n",h,j,cnt[j],lay[j],sv[j],sg[j]); }
  V/=NW; G/=NW;
  printf("p=1/2: %.15Lf <= D* <= %.15Lf  (sirka %.3Le)\n",2*V/1.5L,2*(V+3*G)/1.5L,6*G/1.5L);
  return 0;
}
