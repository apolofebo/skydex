#include <cmath>
#include <vector>
#include <cstdio>
#include <string>
using namespace std;
struct R{double x,y,z;
 R operator+(R a) const{return {x+a.x,y+a.y,z+a.z};}
 R operator-(R a) const{return {x-a.x,y-a.y,z-a.z};}
 R operator*(double a) const{return {x*a,y*a,z*a};}
 double dot(R b)const{return x*b.x+y*b.y+z*b.z;}
 double sq() const{return dot(*this);}
};
double gm[]={.00029591220828559115,4.9125001948893e-11,7.2434523326441e-10,8.9970113901999e-10,9.5495486955508e-11,2.8253458408339e-7,8.459706073245e-8,1.292024825783e-8,1.524357347885e-8};
struct O{double t;R ob,vel,p,e,n;};
struct B{R x,v;};
struct P{R p[9];};
R acc(R x,const P &t){
 R a={};
 for(int k=0;k<9;k++){R d=t.p[k]-x;double r=d.sq();a=a+d*(gm[k]/(r*sqrt(r)));}
 return a;
}
B move8(B q,const P *p,int dir){
 double h=dir*8;
 R x=q.x,v=q.v,a=acc(x,p[0]),b=acc(x+v*(h/2),p[dir]),c=acc(x+v*(h/2)+a*16,p[dir]),d=acc(x+v*h+b*32,p[dir*2]);
 return {x+v*h+(a+b+c)*(64./6),v+(a+b*2+c*2+d)*(h/6)};
}
template<class T>vector<T> read(const char* path){
 FILE *f=fopen(path,"rb");fseek(f,0,SEEK_END);vector<T>z(ftell(f)/sizeof(T));rewind(f);fread(z.data(),sizeof(T),z.size(),f);fclose(f);return z;
}
int main(){
 auto seed=read<B>("initial.bin");auto obs=read<O>("obs.bin");auto pl=read<P>("planets.bin");
 vector<vector<int>> bins(pl.size());
 int mn=5750,mx=5750;
 for(int i=0;i<obs.size();i++){
  int j=5750+2*lround((obs[i].t-61200)/8.);
  if(j<0||j>=pl.size())continue;
  bins[j].push_back(i);mn=min(mn,j);mx=max(mx,j);
 }
 puts("track,body,east,north,pv,pw,dist");
 for(int dir:{1,-1}){
 auto z=seed;
 for(int j=5750;j<=mx&&j>=mn;j+=2*dir){
  if(j!=5750)for(auto &q:z)q=move8(q,pl.data()+j-2*dir,dir);
  if(j==5750&&dir==-1)continue;
  for(int i:bins[j]){
   auto &o=obs[i];double dt=o.t-38200-4*j;
   for(int k=0;k<z.size();k++){
    auto &q=z[k];R r=q.x+q.v*dt-o.ob;
    double u=r.dot(o.p);
    if(u<=0||r.sq()-u*u>u*u*9e-6)continue;
    R a=acc(q.x,pl[j]);double delay=0;
    for(int it=0;it<3;it++){delay=dt-sqrt(r.sq())/173.14463267;r=q.x+q.v*delay+a*(.5*delay*delay)-o.ob;}
    R v=q.v+a*delay-o.vel;double dis=sqrt(r.sq()),f=206264.806247/dis;
    printf("%d,%d,%.7f,%.7f,%.7f,%.7f,%.6f\n",i,k,r.dot(o.e)*f,r.dot(o.n)*f,v.dot(o.e)*f/24,v.dot(o.n)*f/24,dis);
   }
  }
  if(!(j%100))fflush(stdout);
 }
 }
}
