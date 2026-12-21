/* Nezavisla implementace: objem svazku s vlaknem jednou propichnuty torus (cyklicky retez)
 * a polovina objemu dvoumustkoveho clanku (otevreny retez) maximalizaci souctu
 * Lobacevskeho funkci pres uhlove struktury (Gueritaud 2006, Table 1; Futer, App. A).
 * Parametrizace w_i in (0,pi) (ohybove uhly), NE autorske v=w/2; vlastni Newton, long double.
 *
 * Rezimy:
 *   gf words            : ze stdin slova z cislic (bloky), tiskne T (cyklicky) a P (otevreny)
 *   gf cyc k            : vsech 2^k slov z {1,2}, sudé k; soucty T podle poctu dvojek + extremy Vety 1
 *   gf open k           : vsech 2^k slov, soucty P podle poctu dvojek
 *   gf parity k eta     : zdroj trojic (U,V,eta*U*V), k delitelne 6; pomer souctu
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>
#include <limits.h>
#define MAXN 128
// All accepted arguments are small enough to validate before any shift or
// array indexing. localbound.c includes this file with GF_NO_MAIN defined.
static int bounded_positive(const char *s, int maximum) {
    int value = 0;
    for (; *s; ++s) {
        if (*s < '0' || *s > '9') return 0;
        value = 10*value + (*s - '0');
        if (value > maximum) return 0;
    }
    return value;
}

typedef long double R;
static R PI_, zeta2n[64];
static void init(void){
  PI_=acosl(-1.0L);
  zeta2n[1]=PI_*PI_/6; zeta2n[2]=PI_*PI_*PI_*PI_/90;
  for(int n=3;n<64;n++){ int K=400; R s=0; for(int k=K;k>=1;k--) s+=powl((R)k,-2.0L*n);
    s+=powl((R)K,1-2.0L*n)/(2*n-1)-powl((R)K,-2.0L*n)/2; zeta2n[n]=s; }
}
/* Clausen Cl2 na [0,pi] radou; Lobacevskij L(t)=Cl2(2t)/2 */
static R cl2(R t){ /* 0<=t<=pi */
  if(t<=0) return 0;
  R q=t/(2*PI_), q2=q*q, p=q2, s=0;
  for(int n=1;n<64;n++){ s+=zeta2n[n]/(n*(2.0L*n+1))*p; p*=q2; if(p<1e-22L) break; }
  return t*(1-logl(t)+s);
}
static R lob(R t){ /* 0<=t<=pi */
  R u=2*t; if(u>PI_) return -cl2(2*PI_-u)/2; return cl2(u)/2;
}
/* retez: n vrstev, type[i]=1 hinge, 0 non-hinge; cyclic=1: indexy mod n;
 * cyclic=0: w_{-1}=w_n=pi pevne. Vraci max F; w vystup. */
static R solve(int n,const int*type,int cyclic,R*w,int*ok){
  static R H[MAXN][MAXN],g[MAXN],d[MAXN],wn[MAXN];
  /* start: hinge 0.6pi, non-hinge konkavni oblouk */
  for(int i=0;i<n;i++) w[i]=type[i]?0.6L*PI_:0.75L*PI_;
  /* obecne bloky: delsi behy non-hinge -> parabola */
  for(int i=0;i<n;i++) if(!type[i]){
    int a=0,b=0; /* vzdalenost k hinge vlevo a vpravo */
    for(int j=1;j<=n;j++){ int m=cyclic?((i-j)%n+n)%n:i-j; if(m<0||type[m]){a=j;break;} }
    for(int j=1;j<=n;j++){ int m=cyclic?(i+j)%n:i+j; if(m>=n||type[m]){b=j;break;} }
    R L=a+b; R c=0.35L*PI_/(L*L/4); if(c>0.15L*PI_) c=0.15L*PI_;
    w[i]=0.6L*PI_+c*a*b; if(L>8) w[i]=0.3L*PI_+0.65L*PI_*a*b/(L*L/4+1);
    if(a==1&&b==1) w[i]=0.84L*PI_;
  }
  #define GET(v,m) ((m)<0||(m)>=n ? PI_ : (v)[m])
  R Fbest=-1e30L; *ok=1;
  for(int it=0;it<200;it++){
    R F=0; int feas=1;
    for(int i=0;i<n;i++){ g[i]=0; for(int j=0;j<n;j++) H[i][j]=0; }
    for(int i=0;i<n;i++){
      int im=i-1, ip=i+1; if(cyclic){ im=(i-1+n)%n; ip=(i+1)%n; }
      R a=GET(w,im), b=w[i], c=GET(w,ip);
      int idx[3]={im,i,ip}; R cf[3][3]; R th[3];
      if(type[i]){ th[0]=(a+b-c)/2; cf[0][0]=.5L;cf[0][1]=.5L;cf[0][2]=-.5L;
                   th[1]=(-a+b+c)/2; cf[1][0]=-.5L;cf[1][1]=.5L;cf[1][2]=.5L; }
      else       { th[0]=(a+c)/2;   cf[0][0]=.5L;cf[0][1]=0;cf[0][2]=.5L;
                   th[1]=b-(a+c)/2; cf[1][0]=-.5L;cf[1][1]=1;cf[1][2]=-.5L; }
      th[2]=PI_-b; cf[2][0]=0;cf[2][1]=-1;cf[2][2]=0;
      for(int j=0;j<3;j++){
        if(th[j]<=0||th[j]>=PI_){feas=0;break;}
        F+=lob(th[j]);
        R g1=-logl(2*sinl(th[j])), h1=-cosl(th[j])/sinl(th[j]);
        for(int p=0;p<3;p++){ int P=idx[p]; if(P<0||P>=n||cf[j][p]==0) continue;
          g[P]+=g1*cf[j][p];
          for(int q=0;q<3;q++){ int Q=idx[q]; if(Q<0||Q>=n||cf[j][q]==0) continue;
            H[P][Q]+=h1*cf[j][p]*cf[j][q]; } }
      }
      if(!feas) break;
    }
    if(!feas){ *ok=0; return -1; }
    Fbest=F;
    /* Newton: (-H) d = g, Cholesky */
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) H[i][j]=-H[i][j];
    for(int j=0;j<n;j++){
      R s=H[j][j]; for(int k=0;k<j;k++) s-=H[j][k]*H[j][k];
      if(s<=0){ *ok=0; return -2; } H[j][j]=sqrtl(s);
      for(int i=j+1;i<n;i++){ R t=H[i][j]; for(int k=0;k<j;k++) t-=H[i][k]*H[j][k]; H[i][j]=t/H[j][j]; }
    }
    for(int i=0;i<n;i++){ R t=g[i]; for(int k=0;k<i;k++) t-=H[i][k]*d[k]; d[i]=t/H[i][i]; }
    for(int i=n-1;i>=0;i--){ R t=d[i]; for(int k=i+1;k<n;k++) t-=H[k][i]*d[k]; d[i]=t/H[i][i]; }
    R dmax=0; for(int i=0;i<n;i++) if(fabsl(d[i])>dmax) dmax=fabsl(d[i]);
    if(dmax<1e-17L) break;
    /* krok se zkracovanim kvuli pripustnosti a rustu F */
    R t=1; int acc=0;
    for(int ls=0;ls<60;ls++){
      for(int i=0;i<n;i++) wn[i]=w[i]+t*d[i];
      R F2=0; int f2=1;
      for(int i=0;i<n&&f2;i++){
        int im=i-1, ip=i+1; if(cyclic){ im=(i-1+n)%n; ip=(i+1)%n; }
        R a=GET(wn,im), b=wn[i], c=GET(wn,ip), th[3];
        if(type[i]){ th[0]=(a+b-c)/2; th[1]=(-a+b+c)/2; } else { th[0]=(a+c)/2; th[1]=b-(a+c)/2; }
        th[2]=PI_-b;
        for(int j=0;j<3;j++){ if(th[j]<=0||th[j]>=PI_){f2=0;break;} F2+=lob(th[j]); }
      }
      if(f2 && F2>=F-1e-18L){ acc=1; break; }
      t/=2;
    }
    if(!acc) break;
    for(int i=0;i<n;i++) w[i]=wn[i];
  }
  return Fbest;
}
/* bloky -> typy vrstev. Cyklicky: s vrstev, kazdy blok: hinge + (a-1) non-hinge.
 * Otevreny (dvoumustkovy [a1+1,...,ak+1]): N^{a1-1} H N^{a2-1} H ... H N^{ak-1}, s-1 vrstev. */
static int layers_cyc(int k,const int*a,int*type){ int n=0; for(int i=0;i<k;i++){ type[n++]=1; for(int j=1;j<a[i];j++) type[n++]=0; } return n; }
#ifndef GF_NO_MAIN
static int layers_open(int k,const int*a,int*type){ int n=0; for(int i=0;i<k;i++){ if(i) type[n++]=1; for(int j=1;j<a[i];j++) type[n++]=0; } return n; }
static R Tcyc(int k,const int*a){ int type[MAXN],ok; R w[MAXN]; int n=layers_cyc(k,a,type); R v=solve(n,type,1,w,&ok); if(!ok){fprintf(stderr,"solve fail cyc\n");exit(1);} return v; }
static R Popen(int k,const int*a){ int type[MAXN],ok; R w[MAXN]; int n=layers_open(k,a,type); if(n==0) return 0; R v=solve(n,type,0,w,&ok); if(!ok){fprintf(stderr,"solve fail open\n");exit(1);} return v; }
static int usage(void) {
    fprintf(stderr,
        "Expected gf selftest, words, wdump, cyc k, open k, or parity k eta\n"
        "words and wdump read even words of digits 1-9, total length <= %d\n"
        "cyc and open need even k in [2,30]\n"
        "parity needs k in [6,42] divisible by 6 and eta = 1 or -1\n", MAXN);
    return 2;
}

// Parse one complete whitespace-delimited word. Never treat a suffix of an
// oversized input token as a new word. The number of layers is sum(a_i).
static int read_word(char *buf, int *a, int *layers, int *small) {
    int ch, k = 0;
    *layers = 0;
    *small = 1;
    do { ch = getchar(); } while (ch != EOF && isspace(ch));
    while (ch != EOF && !isspace(ch)) {
        if (ch < '1' || ch > '9' || *layers + ch - '0' > MAXN) return -1;
        a[k] = ch - '0';
        if (a[k] > 2) *small = 0;
        *layers += a[k];
        buf[k++] = (char)ch;
        ch = getchar();
    }
    buf[k] = 0;
    return ferror(stdin) || (k % 2) ? -1 : k;
}

int main(int argc, char **argv) {
  if(argc < 2) return usage();
  init();
  if(!strcmp(argv[1],"selftest")){
    if(argc != 2) return usage();
    printf("3*Lob(pi/3)=%.18Lf (v3=1.014941606409653625)\n",3*lob(PI_/3));
    printf("2*Lob(pi/4)=%.18Lf (G =0.915965594177219015)\n",2*lob(PI_/4));
    return 0;
  }
  if(!strcmp(argv[1],"words") || !strcmp(argv[1],"wdump")){
    if(argc != 2) return usage();
    char buf[MAXN+1];
    int a[MAXN], k, s, small;
    while ((k = read_word(buf, a, &s, &small)) > 0) {
      if (!strcmp(argv[1], "words")) {
        R volume = Tcyc(k, a);
        printf("%s s=%d T=%.18Lf 2T/s=%.18Lf P=%.18Lf\n",
               buf, s, volume, 2*volume/s, small ? Popen(k,a) : -1.0L);
      } else {
        int type[MAXN], ok;
        R w[MAXN];
        int n = layers_cyc(k,a,type);
        R v = solve(n,type,1,w,&ok);
        if (!ok) { fprintf(stderr,"cyclic solver failed\n"); return 1; }
        printf("%s %d %.18Lf",buf,n,v);
        for(int i=0;i<n;i++) printf(" %d:%.18Lf",type[i],w[i]);
        printf("\n");
      }
    }
    return k < 0 ? usage() : 0;
  }
  int parity = !strcmp(argv[1],"parity");
  _Static_assert(UINT_MAX >= 0xffffffffU, "32-bit unsigned required");
  if (argc != (parity ? 4 : 3)) return usage();
  int k = bounded_positive(argv[2], parity ? 42 : 30);
  if (!k || k % (parity ? 6 : 2)) return usage();
  if (parity && strcmp(argv[3],"1") && strcmp(argv[3],"+1")
             && strcmp(argv[3],"-1")) return usage();
  if (!parity && strcmp(argv[1],"cyc") && strcmp(argv[1],"open")) return usage();
  if(!strcmp(argv[1],"cyc")){
    R sum[64]={0}; long cnt[64]={0};
    R A=3*lob(PI_/3), B=4*lob(PI_/4); /* A=T(11)/2=v3, B=T(22)/2=2G */
    R rmin=1e9,rmax=-1e9; unsigned amin=0,amax=0; R tot=0; long double stot=0;
    for(unsigned m=0;m<(1u<<k);m++){
      /* kanonicka rotace o sudy posun (zachovava L/R) i lichy (zamena L<->R, stejny objem) */
      unsigned best=m; int mult=0; unsigned r=m;
      for(int j=0;j<k;j++){ r=((r>>1)|((r&1)<<(k-1))); if(r<best) best=r; }
      if(best!=m) continue;
      r=m; unsigned seen[64]; int ns=0;
      for(int j=0;j<k;j++){ int dup=0; for(int q=0;q<ns;q++) if(seen[q]==r) dup=1; if(!dup) seen[ns++]=r; r=((r>>1)|((r&1)<<(k-1))); }
      mult=ns;
      int a[64],n2=0,S=0; for(int i=0;i<k;i++){ a[i]=1+((m>>i)&1); n2+=a[i]-1; }
      for(int i=0;i<k;i++) if(a[i]!=a[(i+1)%k]) S++;
      R T=Tcyc(k,a);
      sum[n2]+=mult*T; cnt[n2]+=mult; tot+=mult*T; stot+=mult*(R)(k+n2);
      if(S>0){ R q=((k-n2)*A+n2*B-T)/S; if(q<rmin){rmin=q;amin=m;} if(q>rmax){rmax=q;amax=m;} }
    }
    printf("k=%d ratio_of_sums=%.15Lf\n",k,2*tot/stot);
    printf("theorem1: min (n1A+n2B-T)/S = %.15Lf at word ",rmin); for(int i=0;i<k;i++) putchar('1'+((amin>>i)&1));
    printf("\ntheorem1: max (n1A+n2B-T)/S = %.15Lf at word ",rmax); for(int i=0;i<k;i++) putchar('1'+((amax>>i)&1)); printf("\n");
    for(int j=0;j<=k;j++) printf("SUM %d %d %ld %.18Lf\n",k,j,cnt[j],sum[j]);
    return 0;
  }
  if(!strcmp(argv[1],"open")){
    R sum[64]={0}; long cnt[64]={0}; R tot=0;
    for(unsigned m=0;m<(1u<<k);m++){
      /* zrcadleni slova zachovava P */
      unsigned rv=0; for(int i=0;i<k;i++) if((m>>i)&1) rv|=1u<<(k-1-i);
      if(rv<m) continue;
      int mult=(rv==m)?1:2;
      int a[64],n2=0; for(int i=0;i<k;i++){ a[i]=1+((m>>i)&1); n2+=a[i]-1; }
      R P=Popen(k,a); sum[n2]+=mult*P; cnt[n2]+=mult; tot+=mult*P;
    }
    printf("k=%d mean_P=%.18Lf\n",k,tot/(R)(1u<<k));
    for(int j=0;j<=k;j++) printf("SUMP %d %d %ld %.18Lf\n",k,j,cnt[j],sum[j]);
    return 0;
  }
  if(!strcmp(argv[1],"parity")){
    int eta=atoi(argv[3]); int nt=k/3; R tot=0,stot=0; long nw=0;
    /* kazda trojice: (U,V) 4 moznosti, treti = eta*U*V; X=+1 <-> delka 2 */
    for(unsigned m=0;m<(1u<<(2*nt));m++){
      int a[64];
      for(int t=0;t<nt;t++){ int U=((m>>(2*t))&1)?1:-1, V=((m>>(2*t+1))&1)?1:-1, Wd=eta*U*V;
        a[3*t]=(U+3)/2; a[3*t+1]=(V+3)/2; a[3*t+2]=(Wd+3)/2; }
      int s=0; for(int i=0;i<k;i++) s+=a[i];
      tot+=Tcyc(k,a); stot+=s; nw++;
    }
    printf("parity k=%d eta=%+d words=%ld ratio_of_sums=%.12Lf\n",k,eta,nw,2*tot/stot);
    return 0;
  }
  return 1;
}
#endif
