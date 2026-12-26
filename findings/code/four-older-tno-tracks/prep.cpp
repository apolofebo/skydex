#include <string>
#include <vector>
#include <cmath>
#include <algorithm>
#include <iostream>
#include <cstdio>
using namespace std;
struct row {double t,ra,dec,mag; int line;};
vector<row> track;string code,last;
double wrap(double v){return v-360*nearbyint(v/360);}
void dump(){
 if(track.size()<2)return;
 double c=cos(track[0].dec*M_PI/180);
 double x=0,y=0,t=0,tt=0,v=0,w=0,sq=0,mag=0;int m=0;
 double t0=track[0].t,r0=track[0].ra,d0=track[0].dec,lo=t0,hi=t0;
 for(auto a:track){
   double u=(a.t-t0)*24,r=wrap(a.ra-r0)*c*3600,d=(a.dec-d0)*3600;
   x+=r;y+=d;t+=u;tt+=u*u;v+=u*r;w+=u*d;sq+=r*r+d*d;
   lo=min(lo,a.t);hi=max(hi,a.t);
   if(a.mag>0){mag+=a.mag;m++;}
 }
 int n=track.size();double f=1./n,S=tt-t*t*f;
 if(S<1.e-8)return;
 v=(v-x*t*f)/S;w=(w-y*t*f)/S;
 double rms=sqrt(max(0.,(sq-(x*x+y*y)*f-(v*v+w*w)*S)*f));
 if(hypot(v,w)<75.&&rms<5.){
  printf("%d,%d,%.9f,%.10f,%.10f,%.7f,%.7f,%.6f,%.6f,%.2f,%s,%s\n",track[0].line,n,t0+t*f/24,r0+x*f/3600/c,d0+y*f/3600,v,w,rms,(hi-lo)*24,mag/max(1,m),last.substr(0,7).c_str(),last.substr(7,3).c_str());
 }
}
int mjd(int y,int m,int d){int a=(14-m)/12; y+=4800-a; m=m+12*a-3;return (d+(153*m+2)/5+365*y+y/4-y/100+y/400-32045-2400001);}
int main(){
 ios_base::sync_with_stdio(false);cin.tie(nullptr);string s;int line=0;
 puts("line,n,t,ra,dec,v,w,rms,h,mag,tag,site");
 while(getline(cin,s)){
 line++;
 if(s.size()<80||(s[44]!='+'&&s[44]!='-')||s[14]=='s'||s[14]=='v')continue;
 string key=s.substr(5,7)+s.substr(77,3)+s.substr(15,10);
 if(key!=last){dump();track.clear();last=key;}
 double day=atof(s.substr(23,9).c_str());
 int y=atoi(s.substr(15,4).c_str()),mo=atoi(s.substr(20,2).c_str());
 double tm=mjd(y,mo,int(day))+day-int(day);
 double ra=15*(atof(s.substr(32,2).c_str())+atof(s.substr(35,2).c_str())/60+atof(s.substr(38,6).c_str())/3600);
 double de=(s[44]=='-'?-1:1)*(atof(s.substr(45,2).c_str())+atof(s.substr(48,2).c_str())/60+atof(s.substr(51,5).c_str())/3600);
 if(y>=1960&&y<=2026&&abs(de)<90)track.push_back({tm,ra,de,atof(s.substr(65,5).c_str()),line});
 }
 dump();cerr<<line<<endl;
}
