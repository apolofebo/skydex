#include <vector>
#include <cmath>
#include <cstdio>
using namespace std;
struct R{double x,y,z;
 R operator+(R a)const{return {x+a.x,y+a.y,z+a.z};}
 R operator-(R a)const{return {x-a.x,y-a.y,z-a.z};}
 R operator*(double k)const{return {x*k,y*k,z*k};}
 double norm()const{return x*x+y*y+z*z;}
 R inv()const{double q=norm();return *this*(1/(q*sqrt(q)));}
};
struct S{R r,v;
 S operator+(S b)const{return {r+b.r,v+b.v};}
 S operator*(double k)const{return {r*k,v*k};}
};
extern "C" void sim(int n,S *input,double* gm,double step,int count,int stride,S *out,double testgm,double Q){
 double a0=257.311*M_PI/180.,d0=-15.175*M_PI/180.;
 const R pole{cos(a0)*cos(d0),sin(a0)*cos(d0),sin(d0)};
 vector<S> state(input,input+n),a(n),b(n),c(n),d(n),y(n);
 auto force=[&](const vector<S>& s,vector<S>& z){
  for(int i=0;i<5;i++){
    R acc{};
    for(int j=0;j<5;j++)if(i!=j)acc=acc+(s[j].r-s[i].r).inv()*gm[j];
    z[i]={s[i].v,acc};
  }
  for(int i=5;i<n;i++){
    R acc=s[i].r.inv()*(-gm[3])-z[3].v;
    for(int j=0;j<5;j++)if(j!=3)acc=acc+(s[j].r-(s[3].r+s[i].r)).inv()*gm[j];
    if(Q>0) {
      R r=s[i].r;
      double z0=pole.x*r.x+pole.y*r.y+pole.z*r.z,sq=r.norm();
      acc=acc+(r*(5*z0*z0/sq-1)-pole*(2*z0))*(1.5*gm[3]*Q/(sq*sq*sqrt(sq)));
    }
    // Pair runs only, direct and indirect perturbation in the planet frame
    if(testgm>0) {
      int j=11-i;
      acc=acc+((s[j].r-s[i].r).inv()-s[j].r.inv()-s[i].r.inv())*testgm;
    }
    z[i]={s[i].v,acc};
  }
 };
 for(int k=0;k<=count;k++){
  if(k%stride==0)for(int i=5;i<n;i++)*out++=state[i];
  if(k==count)break;
  force(state,a);for(int i=0;i<n;i++)y[i]=state[i]+a[i]*(step*.5);
  force(y,b);for(int i=0;i<n;i++)y[i]=state[i]+b[i]*(step*.5);
  force(y,c);for(int i=0;i<n;i++)y[i]=state[i]+c[i]*step;
  force(y,d);for(int i=0;i<n;i++)state[i]=state[i]+(a[i]+d[i]+(b[i]+c[i])*2)*(step/6.);
 }
}
