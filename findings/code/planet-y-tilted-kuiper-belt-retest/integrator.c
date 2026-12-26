// Fast Wisdom-Holman integrator for massless distant objects in the field of the Sun and giant planets.
// Test particles use barycentric (outermost Jacobi) coordinates; planets use Jacobi coordinates.
// Units: au, yr (Julian), GM in au^3/yr^2. AVX-512. Close approaches are done by an adaptive RK step.
#include <immintrin.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#define MAXP 8
#define BLK 2500
typedef __m512d V;
#define S(x) _mm512_set1_pd(x)
#define ADD _mm512_add_pd
#define SUB _mm512_sub_pd
#define MUL _mm512_mul_pd
#define DIV _mm512_div_pd
#define FMA _mm512_fmadd_pd
#define FNM _mm512_fnmadd_pd
#define FMS _mm512_fmsub_pd
#define SQ _mm512_sqrt_pd
static inline V rsq(V d2){ // 1/sqrt, full double precision from the 14-bit estimate
  V y=_mm512_rsqrt14_pd(d2); V h=FNM(MUL(d2,y),y,S(1.0));
  V p=FMA(FMA(S(0.3125),h,S(0.375)),h,S(0.5)); return FMA(MUL(y,h),p,y);
}
typedef struct{int np;double m[MAXP+1];double J[MAXP+1][3],U[MAXP+1][3];double B[MAXP+1][3],W[MAXP+1][3];double A[MAXP+1][3];double eta[MAXP+1];}PL;
static void j2b(PL*p,int vel){ // Jacobi -> barycentric inertial
  double c[3]={0,0,0}; int n=p->np; double tot=p->eta[n];
  double (*Q)[3]=vel?p->U:p->J,(*O)[3]=vel?p->W:p->B;
  // com of inner bodies recursively from the outside: com_n = 0
  for(int i=n;i>0;i--){ double f=p->m[i]/p->eta[i]; for(int k=0;k<3;k++){ double cin=c[k]-f*Q[i][k]; O[i][k]=cin+Q[i][k]; c[k]=cin; } }
  for(int k=0;k<3;k++)O[0][k]=c[k]; (void)tot;
}
static void b2j(PL*p){
  double c[3],w[3]; for(int k=0;k<3;k++){c[k]=p->B[0][k];w[k]=p->W[0][k];}
  for(int i=1;i<=p->np;i++){ for(int k=0;k<3;k++){ p->J[i][k]=p->B[i][k]-c[k]; p->U[i][k]=p->W[i][k]-w[k];
      c[k]=(c[k]*p->eta[i-1]+p->m[i]*p->B[i][k])/p->eta[i]; w[k]=(w[k]*p->eta[i-1]+p->m[i]*p->W[i][k])/p->eta[i]; } }
}
static void pacc(PL*p){ // Jacobi accelerations from the interaction part
  int n=p->np; double F[MAXP+1][3]; memset(F,0,sizeof F);
  for(int i=0;i<=n;i++)for(int j=i+1;j<=n;j++){ double d[3],d2=0; for(int k=0;k<3;k++){d[k]=p->B[i][k]-p->B[j][k];d2+=d[k]*d[k];}
    double q=1/(d2*sqrt(d2)); for(int k=0;k<3;k++){F[i][k]-=p->m[j]*d[k]*q;F[j][k]+=p->m[i]*d[k]*q;} }
  double c[3]; for(int k=0;k<3;k++)c[k]=F[0][k];
  for(int i=1;i<=n;i++){ double j2=0; for(int k=0;k<3;k++)j2+=p->J[i][k]*p->J[i][k]; double q=p->eta[i]/(j2*sqrt(j2));
    for(int k=0;k<3;k++){ p->A[i][k]=F[i][k]-c[k]+q*p->J[i][k]; c[k]=(c[k]*p->eta[i-1]+p->m[i]*F[i][k])/p->eta[i]; } }
}
static void pstep(PL*p,double dt){ // kick drift kick, all planets at once; A holds the acceleration at the start
  double R[3][8] __attribute__((aligned(64))),Q[3][8] __attribute__((aligned(64))),mu[8] __attribute__((aligned(64))); int n=p->np;
  for(int l=0;l<8;l++){ int i=l<n?l+1:n; for(int k=0;k<3;k++){R[k][l]=p->J[i][k];Q[k][l]=p->U[i][k]+0.5*dt*p->A[i][k];} mu[l]=p->eta[i]; }
  V x=_mm512_load_pd(R[0]),y=_mm512_load_pd(R[1]),z=_mm512_load_pd(R[2]),vx=_mm512_load_pd(Q[0]),vy=_mm512_load_pd(Q[1]),vz=_mm512_load_pd(Q[2]),M=_mm512_load_pd(mu),ONE=S(1.0),DT=S(dt);
  V r0=SQ(FMA(z,z,FMA(y,y,MUL(x,x)))),v2=FMA(vz,vz,FMA(vy,vy,MUL(vx,vx))),rv=FMA(z,vz,FMA(y,vy,MUL(x,vx))),ir=DIV(ONE,r0),im=DIV(ONE,M);
  V ai=FNM(v2,im,ADD(ir,ir)),a=DIV(ONE,ai),nn=MUL(SQ(MUL(M,ai)),ai),b=MUL(r0,ai),ec=SUB(ONE,b),es=MUL(rv,SQ(MUL(ai,im))),dM=MUL(nn,DT),ib=DIV(ONE,b),E=MUL(dM,ib); E=FNM(MUL(MUL(S(0.5),es),MUL(E,E)),ib,E);
  V c1,xs,sn,fp;
#define SER {V q=MUL(E,E); c1=MUL(q,FNM(q,FNM(q,FNM(q,FNM(q,FNM(q,FNM(q,S(1.0/87178291200.0),S(1.0/479001600.0)),S(1.0/3628800)),S(1.0/40320)),S(1.0/720)),S(1.0/24)),S(0.5))); \
   xs=MUL(MUL(E,q),FNM(q,FNM(q,FNM(q,FNM(q,FNM(q,FNM(q,S(1.0/1307674368000.0),S(1.0/6227020800.0)),S(1.0/39916800)),S(1.0/362880)),S(1.0/5040)),S(1.0/120)),S(1.0/6))); sn=SUB(E,xs); fp=FMA(es,sn,FMA(ec,c1,b));}
  for(int k=0;k<3;k++){ SER V f=FMA(es,c1,FMA(ec,xs,FMS(b,E,dM))); E=SUB(E,DIV(f,fp)); }
  SER V irr=DIV(ai,fp),fm=SUB(_mm512_setzero_pd(),MUL(MUL(a,ir),c1)),g=SUB(DT,DIV(xs,nn)),fd=SUB(_mm512_setzero_pd(),MUL(MUL(SQ(MUL(M,a)),MUL(irr,ir)),sn)),gm=SUB(_mm512_setzero_pd(),DIV(c1,fp));
  _mm512_store_pd(R[0],ADD(x,FMA(fm,x,MUL(g,vx))));_mm512_store_pd(R[1],ADD(y,FMA(fm,y,MUL(g,vy))));_mm512_store_pd(R[2],ADD(z,FMA(fm,z,MUL(g,vz))));
  _mm512_store_pd(Q[0],ADD(vx,FMA(fd,x,MUL(gm,vx))));_mm512_store_pd(Q[1],ADD(vy,FMA(fd,y,MUL(gm,vy))));_mm512_store_pd(Q[2],ADD(vz,FMA(fd,z,MUL(gm,vz))));
  for(int i=1;i<=n;i++)for(int k=0;k<3;k++){p->J[i][k]=R[k][i-1];p->U[i][k]=Q[k][i-1];}
  j2b(p,0); pacc(p); for(int i=1;i<=n;i++)for(int k=0;k<3;k++)p->U[i][k]+=0.5*dt*p->A[i][k];
}
// full force on one particle with planets interpolated (cubic Hermite) inside a step
static void acc1(int n,const double*gm,const double*P0,const double*V0,const double*P1,const double*V1,double h,double s,const double*r,double*a){
  double s2=s*s,s3=s2*s,h00=2*s3-3*s2+1,h10=s3-2*s2+s,h01=-2*s3+3*s2,h11=s3-s2; a[0]=a[1]=a[2]=0;
  for(int j=0;j<=n;j++){ double d[3],d2=0; for(int k=0;k<3;k++){ double X=h00*P0[3*j+k]+h10*h*V0[3*j+k]+h01*P1[3*j+k]+h11*h*V1[3*j+k]; d[k]=r[k]-X; d2+=d[k]*d[k]; }
    double q=gm[j]/(d2*sqrt(d2)); for(int k=0;k<3;k++)a[k]-=q*d[k]; }
}
static void rkstep(int n,const double*gm,const double*P0,const double*V0,const double*P1,const double*V1,double dt,double*r,double*v){
  // Dormand-Prince 5(4), adaptive over one outer step
  static const double c[7]={0,.2,.3,.8,8./9,1,1};
  static const double A[7][6]={{0},{.2},{3./40,9./40},{44./45,-56./15,32./9},{19372./6561,-25360./2187,64448./6561,-212./729},{9017./3168,-355./33,46732./5247,49./176,-5103./18656},{35./384,0,500./1113,125./192,-2187./6784,11./84}};
  static const double e[7]={71./57600,0,-71./16695,71./1920,-17253./339200,22./525,-1./40};
  double t=0,h=dt/8,k[7][6]; int it=0;
  while(t<dt*(1-1e-14)&&it++<20000){ if(t+h>dt)h=dt-t;
    for(int s=0;s<7;s++){ double rr[3],vv[3]; for(int q=0;q<3;q++){double x=r[q],w=v[q]; for(int m=0;m<s;m++){x+=h*A[s][m]*k[m][q];w+=h*A[s][m]*k[m][3+q];} rr[q]=x;vv[q]=w;}
      double a[3]; acc1(n,gm,P0,V0,P1,V1,dt,(t+c[s]*h)/dt,rr,a); for(int q=0;q<3;q++){k[s][q]=vv[q];k[s][3+q]=a[q];} }
    double er=0; for(int q=0;q<6;q++){double z=0; for(int s=0;s<7;s++)z+=e[s]*k[s][q]; z=fabs(h*z)/(q<3?1e-10:1e-11); if(z>er)er=z;}
    if(er<=1||h<1e-9){ for(int q=0;q<3;q++){double x=0,w=0; for(int m=0;m<6;m++){x+=A[6][m]*k[m][q];w+=A[6][m]*k[m][3+q];} r[q]+=h*x;v[q]+=h*w;} t+=h; }
    double f=er>0?0.9*pow(er,-0.2):5; if(f>5)f=5; if(f<0.2)f=0.2; h*=f; }
}
// rc: per-body approach radius that triggers the careful step.  out: states at multiples of the output lists
// gm[0..np], pos/vel barycentric planets (np+1)*3 ; X: n*6 states (array of structures); nstep total
// outs: step indices (sorted) of outputs; out[no][n][6] float64; pout[no][np+1][6]
int run(int np,const double*gm,const double*pos,const double*vel,const double*rc,int n,double*X,double dt,long nstep,const long*outs,int no,double*out,double*pout,double rmax,double rmin,double*flag){
  PL p; p.np=np; p.eta[0]=gm[0]; for(int i=0;i<=np;i++){p.m[i]=gm[i]; if(i)p.eta[i]=p.eta[i-1]+gm[i]; for(int k=0;k<3;k++){p.B[i][k]=pos[3*i+k];p.W[i][k]=vel[3*i+k];}}
  // shift to the barycentre
  double c[3]={0},w[3]={0}; for(int i=0;i<=np;i++)for(int k=0;k<3;k++){c[k]+=gm[i]*p.B[i][k]/p.eta[np];w[k]+=gm[i]*p.W[i][k]/p.eta[np];}
  for(int i=0;i<=np;i++)for(int k=0;k<3;k++){p.B[i][k]-=c[k];p.W[i][k]-=w[k];}
  for(int i=0;i<n;i++)for(int k=0;k<3;k++){X[6*i+k]-=c[k];X[6*i+3+k]-=w[k];}
  b2j(&p); pacc(&p);
  int nb=np+1,nv=(n+7)/8; double mu=p.eta[np];
  double*q=aligned_alloc(64,sizeof(double)*8*9*nv); // x y z vx vy vz ax ay az
  for(int b=0;b<nv;b++)for(int l=0;l<8;l++){int i=8*b+l; if(i>=n)i=n-1; for(int k=0;k<6;k++)q[72*b+8*k+l]=X[6*i+k];}
  double*PB=malloc(sizeof(double)*3*nb*(BLK+1)),*VB=malloc(sizeof(double)*3*nb*(BLK+1));
  unsigned char*dead=calloc((size_t)nv*8,1); long enc=0; int io=0;
#define SAVEP(s) {j2b(&p,1); for(int i=0;i<nb;i++)for(int k=0;k<3;k++){PB[3*nb*(s)+3*i+k]=p.B[i][k];VB[3*nb*(s)+3*i+k]=p.W[i][k];}}
  SAVEP(0);
  // initial accelerations
  for(int b=0;b<nv;b++){ double*Q=q+72*b; for(int l=0;l<8;l++){ double r[3]={Q[l],Q[8+l],Q[16+l]},a[3]; acc1(np,gm,PB,VB,PB,VB,dt,0,r,a); double r2=r[0]*r[0]+r[1]*r[1]+r[2]*r[2],g=mu/(r2*sqrt(r2)); for(int k=0;k<3;k++)Q[48+8*k+l]=a[k]+g*r[k]; } }
#define EMIT(st) while(io<no&&outs[io]==(st)){ for(int i=0;i<n;i++)for(int k=0;k<6;k++)out[(size_t)6*n*io+6*i+k]=q[72*(i/8)+8*k+i%8]; if(pout)for(int i=0;i<nb;i++)for(int k=0;k<3;k++){pout[(size_t)6*nb*io+6*i+k]=PB[3*nb*sb+3*i+k];pout[(size_t)6*nb*io+6*i+3+k]=VB[3*nb*sb+3*i+k];} io++; }
  {int sb=0; EMIT(0);}
  V DT=S(dt),HD=S(0.5*dt),MU=S(mu),IMU=S(1/mu),ONE=S(1.0),HALF=S(0.5),RM2=S(rmax*rmax),RN2=S(rmin*rmin);
  long st=0;
  while(st<nstep){
    long m=BLK; if(st+m>nstep)m=nstep-st; if(io<no&&outs[io]>st&&outs[io]-st<m)m=outs[io]-st;
    for(long s=1;s<=m;s++){ pstep(&p,dt); SAVEP(s); }
    for(int b0=0;b0<nv;b0+=4){ int b1=b0+4>nv?nv:b0+4;
      for(long s=0;s<m;s++){ const double*P=PB+3*nb*(s+1);
        for(int b=b0;b<b1;b++){ double*Q=q+72*b;
          V x=_mm512_load_pd(Q),y=_mm512_load_pd(Q+8),z=_mm512_load_pd(Q+16),vx=_mm512_load_pd(Q+24),vy=_mm512_load_pd(Q+32),vz=_mm512_load_pd(Q+40);
          V ox=x,oy=y,oz=z,ovx=vx,ovy=vy,ovz=vz;
          vx=FMA(HD,_mm512_load_pd(Q+48),vx);vy=FMA(HD,_mm512_load_pd(Q+56),vy);vz=FMA(HD,_mm512_load_pd(Q+64),vz);
          V r2=FMA(z,z,FMA(y,y,MUL(x,x))),v2=FMA(vz,vz,FMA(vy,vy,MUL(vx,vx))),rv=FMA(z,vz,FMA(y,vy,MUL(x,vx)));
          V ir0=rsq(r2),r0=MUL(r2,ir0); V ai=FNM(v2,IMU,ADD(ir0,ir0));
          V sa=SQ(MUL(ai,IMU)); // sqrt(1/(a mu))
          V nn=MUL(MUL(sa,MU),ai); V ec=FNM(r0,ai,ONE),es=MUL(rv,sa),dM=MUL(nn,DT);
          V i1=DIV(ONE,MUL(r0,ai)); V E=MUL(dM,i1); E=FNM(MUL(MUL(HALF,es),MUL(E,E)),i1,E);
          V c1,xs,sn,fp; 
          for(int k=0;k<2;k++){ V e2=MUL(E,E);
            c1=MUL(e2,FNM(e2,FNM(e2,FNM(e2,S(1.0/40320),S(1.0/720)),S(1.0/24)),S(0.5)));
            xs=MUL(MUL(E,e2),FNM(e2,FNM(e2,FNM(e2,S(1.0/362880),S(1.0/5040)),S(1.0/120)),S(1.0/6)));
            sn=SUB(E,xs); // f = E - ec sin + es(1-cos) - dM = (1-ec)E + ec*xs + es*c1 - dM
            V f=FMA(es,c1,FMA(ec,xs,FMS(MUL(r0,ai),E,dM))); fp=FMA(es,sn,FMA(ec,c1,MUL(r0,ai)));
            E=FNM(f,_mm512_mul_pd(i1,FNM(SUB(fp,MUL(r0,ai)),i1,ONE)),E); }
          { V e2=MUL(E,E);
            c1=MUL(e2,FNM(e2,FNM(e2,FNM(e2,S(1.0/40320),S(1.0/720)),S(1.0/24)),S(0.5)));
            xs=MUL(MUL(E,e2),FNM(e2,FNM(e2,FNM(e2,S(1.0/362880),S(1.0/5040)),S(1.0/120)),S(1.0/6)));
            sn=SUB(E,xs); 
            V f=FMA(es,c1,FMA(ec,xs,FMS(MUL(r0,ai),E,dM))); fp=FMA(es,sn,FMA(ec,c1,MUL(r0,ai)));
            V ifp=DIV(ONE,fp); V dE=MUL(f,ifp); E=SUB(E,dE); // last tiny correction, first order in the functions
            c1=FNM(sn,dE,c1); xs=FNM(c1,dE,xs); sn=SUB(E,xs); fp=FMA(es,sn,FMA(ec,c1,MUL(r0,ai)));
            ifp=MUL(ifp,FNM(FMS(fp,ifp,ONE),ONE,ONE));
            // f and g functions
            V fm=SUB(_mm512_setzero_pd(),MUL(MUL(i1,c1),ONE)); // -(a/r0)(1-cos), i1=1/(r0/a)
            V in=DIV(ONE,nn); V g=FNM(xs,in,DT); V gm1=SUB(_mm512_setzero_pd(),MUL(ifp,c1));
            V fd=SUB(_mm512_setzero_pd(),MUL(MUL(MUL(nn,i1),ifp),sn)); // -n a^2/(r r0) sin = -n (a/r0)(a/r) sin
            V X=x,Y=y,Z=z,U=vx,W=vy,T=vz;
            x=ADD(X,FMA(fm,X,MUL(g,U)));y=ADD(Y,FMA(fm,Y,MUL(g,W)));z=ADD(Z,FMA(fm,Z,MUL(g,T)));
            vx=ADD(U,FMA(fd,X,MUL(gm1,U)));vy=ADD(W,FMA(fd,Y,MUL(gm1,W)));vz=ADD(T,FMA(fd,Z,MUL(gm1,T))); }
          V R2=FMA(z,z,FMA(y,y,MUL(x,x))),ir=rsq(R2),g3=MUL(MU,MUL(ir,MUL(ir,ir)));
          V ax=MUL(g3,x),ay=MUL(g3,y),az=MUL(g3,z); __mmask8 cl=0;
          for(int j=0;j<nb;j++){ V dx=SUB(x,S(P[3*j])),dy=SUB(y,S(P[3*j+1])),dz=SUB(z,S(P[3*j+2])); V d2=FMA(dz,dz,FMA(dy,dy,MUL(dx,dx)));
            cl|=_mm512_cmp_pd_mask(d2,S(rc[j]*rc[j]),_CMP_LT_OQ);
            V i=rsq(d2),q3=MUL(S(gm[j]),MUL(i,MUL(i,i))); ax=FNM(q3,dx,ax);ay=FNM(q3,dy,ay);az=FNM(q3,dz,az); }
          vx=FMA(HD,ax,vx);vy=FMA(HD,ay,vy);vz=FMA(HD,az,vz);
          _mm512_store_pd(Q,x);_mm512_store_pd(Q+8,y);_mm512_store_pd(Q+16,z);_mm512_store_pd(Q+24,vx);_mm512_store_pd(Q+32,vy);_mm512_store_pd(Q+40,vz);_mm512_store_pd(Q+48,ax);_mm512_store_pd(Q+56,ay);_mm512_store_pd(Q+64,az);
          __mmask8 far=_mm512_cmp_pd_mask(R2,RM2,_CMP_NLT_UQ)|_mm512_cmp_pd_mask(R2,RN2,_CMP_LT_OQ)|_mm512_cmp_pd_mask(ai,S(1e-5),_CMP_NGT_UQ);
          if(__builtin_expect(cl|far,0)){
            double o[6][8] __attribute__((aligned(64))); _mm512_store_pd(o[0],ox);_mm512_store_pd(o[1],oy);_mm512_store_pd(o[2],oz);_mm512_store_pd(o[3],ovx);_mm512_store_pd(o[4],ovy);_mm512_store_pd(o[5],ovz);
            for(int l=0;l<8;l++){ int id=8*b+l; if(dead[id]){ // parked particle: keep it on a harmless far circular orbit
                continue; }
              if((cl>>l&1)&&!(far>>l&1)){ enc++; double r[3]={o[0][l],o[1][l],o[2][l]},v[3]={o[3][l],o[4][l],o[5][l]};
                rkstep(np,gm,PB+3*nb*s,VB+3*nb*s,PB+3*nb*(s+1),VB+3*nb*(s+1),dt,r,v);
                double a[3]; acc1(np,gm,P,P,P,P,0,0,r,a); double t2=r[0]*r[0]+r[1]*r[1]+r[2]*r[2],g=mu/(t2*sqrt(t2));
                for(int k=0;k<3;k++){Q[8*k+l]=r[k];Q[24+8*k+l]=v[k];Q[48+8*k+l]=a[k]+g*r[k];} }
              if(far>>l&1){ dead[id]=1; if(id<n)flag[id]=(st+s+1)*dt; double R=1e4; Q[l]=R;Q[8+l]=0;Q[16+l]=0;Q[24+l]=0;Q[32+l]=sqrt(mu/R);Q[40+l]=0;Q[48+l]=Q[56+l]=Q[64+l]=0; } }
          } } } }
    st+=m; {long sb=m; EMIT(st);} 
    memmove(PB,PB+3*nb*m,sizeof(double)*3*nb); memmove(VB,VB+3*nb*m,sizeof(double)*3*nb);
  }
  for(int i=0;i<n;i++)for(int k=0;k<6;k++)X[6*i+k]=q[72*(i/8)+8*k+i%8];
  free(q);free(PB);free(VB);free(dead); return (int)(enc>2000000000?2000000000:enc);
}
