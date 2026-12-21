// Variance constants for Gauss digits. Builds on gauss_volume.c (same directory).
//   gcov <digits> <seed> <g7.bin>        autocovariances of the window function g (digits only)
//   rcov <blocks> <A> <seed> <g7.bin>    covariances with the residual r = f - g (solver)
//   hcov, scov                           the same for h = 2g - pi*(l - lbar) and r = 2(f - g),
//                                        i.e. for the residual 2T - pi ln q
#define main gv_main
#include "gauss_volume.c"
#undef main
#define K 32
static const double VG=1.8638584001, LB=1.1865691104156254;
static inline int digit(double*y){ double a=floor((1+*y)/U()-*y); if(a<1)a=1; int ai=a>1e9?1000000000:(int)a; *y=1.0/(ai+*y); return ai; }
int main(int argc,char**argv){ initz();
  if(argc<5){ fprintf(stderr,"usage: see header\n"); return 1; }
  int res=(argv[1][0]=='h'||argv[1][0]=='s'), sol=(argv[1][0]=='r'||argv[1][0]=='s');
  const char*seed=argv[sol?4:3],*tab=argv[sol?5:4];
  S[0]=strtoull(seed,0,10)*0x9E3779B97F4A7C15ULL+1; S[1]=0xD1B54A32D192ED03ULL^S[0]; for(int i=0;i<20;i++)rn();
  double*G=malloc(8*NC); FILE*f=fopen(tab,"rb"); if(!f||fread(G,8,NC,f)!=NC)return 3; fclose(f);
  double y=pow(2.0,U())-1;
  if(!sol){ double nd=atof(argv[2]); int d[7]; double ly[7],hist[K+1]={0},acc[K+1]={0},s1=0; long hp=0;
    for(int i=0;i<7;i++){ d[i]=digit(&y); ly[i]=-log(y); }
    for(double t=0;t<nd+K+1;t+=1){ double g=G[cell(d+3)]; if(res) g=2*g-PI*(ly[3]-LB);
      if(t>=K+1){ s1+=g; for(int n=1;n<=K;n++) acc[n]+=g*hist[(hp-n+2*(K+1))%(K+1)]; acc[0]+=g*g; }
      hist[hp]=g; hp=(hp+1)%(K+1);
      for(int i=0;i<6;i++){ d[i]=d[i+1]; ly[i]=ly[i+1]; } d[6]=digit(&y); ly[6]=res?-log(y):0; }
    printf("%.0f %.12e",nd,s1/nd); for(int n=0;n<=K;n++) printf(" %.12e",acc[n]/nd); printf("\n"); return 0; }
  long nb=atol(argv[2]); int A=atoi(argv[3]); int CH=20000,OV=80,m=CH+2*OV; int*dig=malloc(sizeof(int)*m); double*lyy=malloc(8*m); int maxl=m*A;
  unsigned char*kd=malloc(maxl); double*v=malloc(8*maxl),*w=malloc(8*5*maxl); int*st=malloc(sizeof(int)*(m+1)); double*gb=malloc(8*CH),*rb=malloc(8*CH);
  double gr[2*K+1]={0},rr[K+1]={0},ff[K+1]={0},cn[K+1]={0},sg=0,sr=0,tot=0; long done=0;
  while(done<nb){ for(int i=0;i<m;i++){ dig[i]=digit(&y); lyy[i]=-log(y); }
    int p=0; for(int i=0;i<m;i++){ int a=dig[i]<A?dig[i]:A; st[i]=p; for(int j=0;j<a;j++){ kd[p]=j>0; {int mm=j<a-j?j:a-j; v[p]=0.5*1.3416/((1.0+mm)*(1.0+mm));} p++; } } st[m]=p;
    if(solve(p,kd,v,0.6708,0.6708,w,w+p,w+2*p,w+3*p,w+4*p)<0){ fprintf(stderr,"no convergence\n"); return 2; }
    for(int i=0;i<CH;i++){ double T=0; for(int q=st[i+OV];q<st[i+OV+1];q++) T+=layervol(kd[q],v[q-1],v[q],v[q+1]);
      double g0=G[cell(dig+i+OV)];
      if(res){ gb[i]=2*g0-PI*(lyy[i+OV]-LB); rb[i]=2*(T-VG-g0); } else { gb[i]=g0; rb[i]=T-VG-g0; }
      sg+=gb[i]; sr+=rb[i]; }
    tot+=CH;
    for(int n=0;n<=K;n++){ double a1=0,a2=0,a3=0,a4=0; for(int i=0;i+n<CH;i++){ a1+=gb[i]*rb[i+n]; a2+=rb[i]*gb[i+n]; a3+=rb[i]*rb[i+n]; a4+=(gb[i]+rb[i])*(gb[i+n]+rb[i+n]); }
      gr[K+n]+=a1; if(n)gr[K-n]+=a2; rr[n]+=a3; ff[n]+=a4; cn[n]+=CH-n; }
    done+=CH; }
  printf("%.0f %.12e %.12e\n",tot,sg/tot,sr/tot);
  for(int n=-K;n<=K;n++) printf("gr %d %.12e\n",n,gr[K+n]/cn[n<0?-n:n]);
  for(int n=0;n<=K;n++) printf("rr %d %.12e ff %.12e\n",n,rr[n]/cn[n],ff[n]/cn[n]);
  return 0; }
