// Volume per continued-fraction digit for punctured-torus bundles, Gauss-distributed digits.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#include <limits.h>
#include <errno.h>

static void usage(void) {
    fprintf(stderr,
        "Expected one of\n"
        "  gv word a1 a2 ... aK   (2 to 64 positive digits, even K)\n"
        "  gv digits count seed output.big\n"
        "  gv var blocks cap seed\n"
        "  gv blocks cap seed output_prefix batches\n");
    exit(2);
}

static unsigned long long number(const char *arg) {
    char *end;
    errno = 0;
    unsigned long long result = strtoull(arg, &end, 10);
    if (errno || *end || *arg < '0' || *arg > '9') usage();
    return result;
}

static void *allocate(size_t bytes) {
    void *p = malloc(bytes);
    if (!p) { perror("malloc"); exit(2); }
    return p;
}

static FILE *binary(const char *path) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); exit(2); }
    return f;
}

static void write_array(FILE *f, const void *array, size_t count) {
    if (fwrite(array, 8, count, f) != count) { perror("fwrite"); exit(2); }
}

static void finish(FILE *f) {
    if (fclose(f)) { perror("fclose"); exit(2); }
}

static double ZC[40]; static const double PI=3.14159265358979323846;
static void initz(void){ for(int j=1;j<40;j++){ double z=0; for(int n=3000;n>=1;n--) z+=pow((double)n,-2.0*j); if(j==1)z=PI*PI/6; if(j==2)z=pow(PI,4)/90; if(j==3)z=pow(PI,6)/945; if(j==4)z=pow(PI,8)/9450; ZC[j]=z/(j*(2.0*j+1)); } }
static double Lob(double t){ int s=1; if(t>PI/2){t=PI-t;s=-1;} if(t<=0) return 0; double r=(t/PI)*(t/PI),a=0; for(int j=39;j>=1;j--) a=(a+ZC[j])*r; return s*t*(1-log(2*t)+a); }
static uint64_t S[2]; static inline uint64_t rn(void){ uint64_t a=S[0],b=S[1],r=a+b; b^=a; S[0]=((a<<24)|(a>>40))^b^(b<<16); S[1]=(b<<37)|(b>>27); return r; }
static inline double U(void){ return ((rn()>>11)+1.0)*(1.0/9007199254740992.0); }
// solve chain: kind[i] (0 hinge,1 nonhinge), v[i]; fixed neighbours bl, br. returns iterations or -1

// variables t=pi/2-v. layer angles: H: x=pi/2-tu-tc+tw, y=pi/2+tu-tc-tw, z=2tc ; N: x=pi-(tu+tw) [use x'=tu+tw, sign -1], y=tu+tw-2tc, z=2tc
static inline void layer(int kd,double u,double c,double w,double ang[3],double co[3][3],double sg[3]){
  if(kd==0){ ang[0]=PI/2-u-c+w; co[0][0]=-1;co[0][1]=-1;co[0][2]=1; ang[1]=PI/2+u-c-w; co[1][0]=1;co[1][1]=-1;co[1][2]=-1; sg[0]=sg[1]=1; }
  else { ang[0]=u+w; co[0][0]=1;co[0][1]=0;co[0][2]=1; sg[0]=-1; ang[1]=u+w-2*c; co[1][0]=1;co[1][1]=-2;co[1][2]=1; sg[1]=1; }
  ang[2]=2*c; co[2][0]=0;co[2][1]=2;co[2][2]=0; sg[2]=1; }
static double layervol(int kd,double u,double c,double w){ double ang[3],co[3][3],sg[3]; layer(kd,u,c,w,ang,co,sg); return sg[0]*Lob(ang[0])+sg[1]*Lob(ang[1])+sg[2]*Lob(ang[2]); }
static int solve(int n,const unsigned char*kind,double*v,double bl,double br,double*g,double*d0,double*d1,double*d2,double*dx){
  for(int it=0;it<3000;it++){
    memset(g,0,n*sizeof(double)); memset(d0,0,n*sizeof(double)); memset(d1,0,n*sizeof(double)); memset(d2,0,n*sizeof(double));
    for(int i=0;i<n;i++){ double u=i?v[i-1]:bl,w=i<n-1?v[i+1]:br,c=v[i]; double ang[3],co[3][3],sg[3]; layer(kind[i],u,c,w,ang,co,sg);
      for(int k=0;k<3;k++){ double l1=-sg[k]*log(2*sin(ang[k])), l2=sg[k]*cos(ang[k])/sin(ang[k]);
        for(int a=0;a<3;a++){ int ia=i-1+a; if(ia<0||ia>=n||co[k][a]==0) continue; g[ia]+=l1*co[k][a];
          for(int b=a;b<3;b++){ int ib=i-1+b; if(ib<0||ib>=n||co[k][b]==0) continue; double h=l2*co[k][a]*co[k][b]; if(b==a)d0[ia]+=h; else if(b==a+1)d1[ia]+=h; else d2[ia]+=h; } } } }
    for(int i=0;i<n;i++){ double D=d0[i]; double l1=d1[i]/D,l2=d2[i]/D;
      if(i+1<n){ d0[i+1]-=l1*d1[i]; d1[i+1]-=l1*d2[i]; }
      if(i+2<n){ d0[i+2]-=l2*d2[i]; }
      d1[i]=l1; d2[i]=l2; }
    for(int i=0;i<n;i++){ dx[i]=g[i]; if(i>=1) dx[i]-=d1[i-1]*dx[i-1]; if(i>=2) dx[i]-=d2[i-2]*dx[i-2]; }
    for(int i=0;i<n;i++) dx[i]/=d0[i];
    for(int i=n-1;i>=0;i--){ if(i+1<n) dx[i]-=d1[i]*dx[i+1]; if(i+2<n) dx[i]-=d2[i]*dx[i+2]; }
    double rel=0; for(int i=0;i<n;i++){ double r=fabs(dx[i])/v[i]; if(!isfinite(r))return -1; if(r>rel)rel=r; }
    if(rel<1e-8||(it>=120&&rel<1e-6)) { for(int i=0;i<n;i++) v[i]+=dx[i]; return it; }
    double t=1; for(int i=0;i<n;i++){ double u=i?v[i-1]:bl,w=i<n-1?v[i+1]:br,c=v[i]; double du=i?dx[i-1]:0,dw=i<n-1?dx[i+1]:0,dc=dx[i]; double a[3],co[3][3],sg[3]; layer(kind[i],u,c,w,a,co,sg);
      for(int k=0;k<3;k++){ double da=co[k][0]*du+co[k][1]*dc+co[k][2]*dw; if(da<0){ double m=-0.8*a[k]/da; if(m<t)t=m; } } }
    for(int i=0;i<n;i++) v[i]+=t*dx[i];
  } return -1; }

#define NC (3*4*8*24*8*4*3)
static inline int cl(int d,int cap){ return (d<cap?d:cap)-1; }
static inline int cell(const int*d){ // d points at centre digit
  int i=cl(d[-3],3); i=i*4+cl(d[-2],4); i=i*8+cl(d[-1],8); i=i*24+cl(d[0],24); i=i*8+cl(d[1],8); i=i*4+cl(d[2],4); i=i*3+cl(d[3],3); return i; }
int main(int argc,char**argv){
  // The linear system has five work vectors. Keep 4*n within int range.
  if (argc < 2) usage();
  if (!strcmp(argv[1], "word")) {
    if (argc < 4 || argc > 66 || argc % 2) usage();
    unsigned room = INT_MAX/(4*200);
    for (int i=2; i<argc; ++i) {
      unsigned long long a = number(argv[i]);
      if (!a || a > room) usage();
      room -= a;
    }
  } else if (!strcmp(argv[1], "digits")) {
    if (argc != 5) usage();
    char *end;
    double sample = strtod(argv[2], &end);
    if (*end || !(sample >= 1 && sample <= 0x1p53) || floor(sample) != sample) usage();
    number(argv[3]);
  } else {
    int var = !strcmp(argv[1], "var");
    if (argc != (var ? 5 : 6)) usage();
    unsigned long long n = number(argv[var+1]), cap = number(argv[var+2]);
    if (!n || n > LONG_MAX-20000 || !cap || cap > INT_MAX/(4*20160)) usage();
    number(argv[var+3]);
    if (!var && (!number(argv[5]) || number(argv[5]) > INT_MAX)) usage();
  }
  initz();
  if(argc>1&&!strcmp(argv[1],"word")){ int k=argc-2,a[64]; for(int i=0;i<k;i++)a[i]=atoi(argv[i+2]); int reps=200; int n=0; for(int i=0;i<k;i++)n+=a[i]; int per=n; n*=reps;
    unsigned char*kd=allocate(n); double*v=allocate(8ULL*n),*w=allocate(40ULL*n); int p=0;
    for(int r=0;r<reps;r++)for(int i=0;i<k;i++)for(int j=0;j<a[i];j++){ kd[p]=j>0; {int m=j<a[i]-j?j:a[i]-j; v[p]=0.5*1.3416/((1.0+m)*(1.0+m));} p++; }
    int it=solve(n,kd,v,0.6708,0.6708,w,w+n,w+2*n,w+3*n,w+4*n); if(it<0){fprintf(stderr,"no convergence\n");return 2;} double T=0; int s0=per*(reps/2);
    for(int i=s0;i<s0+per;i++) T+=layervol(kd[i],v[i-1],v[i],v[i+1]);
    printf("iters %d  T=%.12f  T/k=%.12f\n",it,T,T/k); return 0; }
  if(!strcmp(argv[1],"digits")){ // digits <count> <seed> <out>: window-class frequencies only
    double nd=atof(argv[2]); S[0]=strtoull(argv[3],0,10)*0x9E3779B97F4A7C15ULL+1; S[1]=0xD1B54A32D192ED03ULL^S[0]; for(int i=0;i<20;i++)rn();
    uint64_t*c=calloc(NC,8); if(!c){perror("calloc");return 2;} int d[7]; double y=pow(2.0,U())-1;
    for(int i=0;i<7;i++){ double a=floor((1+y)/U()-y); if(a<1)a=1; int ai=a>1e9?1000000000:(int)a; y=1.0/(ai+y); d[i]=ai; }
    for(double t=0;t<nd;t+=1){ c[cell(d+3)]++; for(int i=0;i<6;i++)d[i]=d[i+1]; double a=floor((1+y)/U()-y); if(a<1)a=1; int ai=a>1e9?1000000000:(int)a; y=1.0/(ai+y); d[6]=ai; }
    FILE*f=binary(argv[4]); write_array(f,c,NC); finish(f); return 0; }
  if(!strcmp(argv[1],"var")){ // var <blocks> <A> <seed>: variance estimates on windows of m blocks.
    // The second observable is sum(-2 log y), approximating the translation
    // length 2 log(lambda) up to O(1). lambda is the spectral radius.
    // Only the volume uses the cap A. The y recursion uses digits up to 1e9.
    long nb=atol(argv[2]); int A=atoi(argv[3]); S[0]=strtoull(argv[4],0,10)*0x9E3779B97F4A7C15ULL+1; S[1]=0xD1B54A32D192ED03ULL^S[0]; for(int i=0;i<20;i++)rn();
    int CH=20000,OV=80; int*dig=allocate(sizeof(int)*(CH+2*OV)); double*ly=allocate(8*(CH+2*OV)); int maxl=(CH+2*OV)*A;
    unsigned char*kd=allocate(maxl); double*v=allocate(8ULL*maxl),*w=allocate(40ULL*maxl); int*st=allocate(sizeof(int)*(CH+2*OV+1)); double*Tb=allocate(8*CH),*Lb=allocate(8*CH);
    int ms[4]={500,2000,5000,20000}; double m1[4][2]={{0}},m2[4][3]={{0}}; long nw[4]={0}; double y=pow(2.0,U())-1; long done=0;
    while(done<nb){ int m=CH+2*OV; for(int i=0;i<m;i++){ double a=floor((1+y)/U()-y); if(a<1)a=1; int ai=a>1e9?1000000000:(int)a; y=1.0/(ai+y); dig[i]=ai; ly[i]=-2*log(y); }
      int p=0; for(int i=0;i<m;i++){ int a=dig[i]<A?dig[i]:A; st[i]=p; for(int j=0;j<a;j++){ kd[p]=j>0; {int mm=j<a-j?j:a-j; v[p]=0.5*1.3416/((1.0+mm)*(1.0+mm));} p++; } } st[m]=p;
      int it=solve(p,kd,v,0.6708,0.6708,w,w+p,w+2*p,w+3*p,w+4*p); if(it<0){fprintf(stderr,"no convergence\n");return 2;}
      for(int i=0;i<CH;i++){ double T=0; for(int q=st[i+OV];q<st[i+OV+1];q++) T+=layervol(kd[q],v[q-1],v[q],v[q+1]); Tb[i]=T; Lb[i]=ly[i+OV]; }
      for(int k=0;k<4;k++) for(int s0=0;s0+ms[k]<=CH;s0+=ms[k]){ double sT=0,sL=0; for(int i=s0;i<s0+ms[k];i++){sT+=Tb[i];sL+=Lb[i];}
        m1[k][0]+=sT;m1[k][1]+=sL;m2[k][0]+=sT*sT;m2[k][1]+=sL*sL;m2[k][2]+=sT*sL;nw[k]++; }
      done+=CH; }
    for(int k=0;k<4;k++){ double n=nw[k],mT=m1[k][0]/n,mL=m1[k][1]/n; printf("%d %ld %.10f %.10f %.10f %.10f %.10f\n",ms[k],nw[k],mT/ms[k],mL/ms[k],(m2[k][0]/n-mT*mT)/ms[k],(m2[k][1]/n-mL*mL)/ms[k],(m2[k][2]/n-mT*mL)/ms[k]); }
    return 0; }
  // <blocks per batch> <A> <seed> <outprefix> <batches>
  long nb=atol(argv[1]); int A=atoi(argv[2]); S[0]=strtoull(argv[3],0,10)*0x9E3779B97F4A7C15ULL+1; S[1]=0xD1B54A32D192ED03ULL^S[0]; for(int i=0;i<20;i++)rn();
  int nbat=atoi(argv[5]);
  int CH=20000,OV=80; int*dig=allocate(sizeof(int)*(CH+2*OV)); int maxl=(CH+2*OV)*A;
  unsigned char*kd=allocate(maxl); double*v=allocate(8ULL*maxl),*w=allocate(40ULL*maxl); int*st=allocate(sizeof(int)*(CH+2*OV+1));
  double*sum=allocate(8*NC),*sq=allocate(8*NC),*cnt=allocate(8*NC); double y=pow(2.0,U())-1;
  for(int bt=0;bt<nbat;bt++){ memset(sum,0,8*NC);memset(sq,0,8*NC);memset(cnt,0,8*NC); long done=0; double tot=0; int maxit=0;
   while(done<nb){ int m=CH+2*OV; for(int i=0;i<m;i++){ double a=floor((1+y)/U()-y); if(a<1)a=1; int ai=a>1e9?1000000000:(int)a; y=1.0/(ai+y); dig[i]=ai; }
    int p=0; for(int i=0;i<m;i++){ int a=dig[i]<A?dig[i]:A; st[i]=p; for(int j=0;j<a;j++){ kd[p]=j>0; {int mm=j<a-j?j:a-j; v[p]=0.5*1.3416/((1.0+mm)*(1.0+mm));} p++; } } st[m]=p;
    int it=solve(p,kd,v,0.6708,0.6708,w,w+p,w+2*p,w+3*p,w+4*p); if(it<0){fprintf(stderr,"no convergence\n");return 2;} if(it>maxit)maxit=it;
    for(int i=OV;i<OV+CH;i++){ double T=0; for(int q=st[i];q<st[i+1];q++) T+=layervol(kd[q],v[q-1],v[q],v[q+1]);
      int c=cell(dig+i); sum[c]+=T; sq[c]+=T*T; cnt[c]+=1; tot+=T; }
    done+=CH; }
   char fn[256];
   int len=snprintf(fn,sizeof fn,"%s_%d.bin",argv[4],bt);
   if(len<0 || (size_t)len>=sizeof fn)usage();
   FILE*f=binary(fn);
   write_array(f,cnt,NC); write_array(f,sum,NC); write_array(f,sq,NC);
   finish(f);
   printf("batch %d blocks %ld raw mean %.8f maxit %d\n",bt,done,tot/done,maxit); fflush(stdout); }
  return 0; }
