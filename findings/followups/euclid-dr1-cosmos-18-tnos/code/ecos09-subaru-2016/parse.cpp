#include <string>
#include <cmath>
#include <iostream>
#include <cstdio>
using namespace std;
int mjd(int y,int m,int d){int a=(14-m)/12; y+=4800-a; m=m+12*a-3;return (d+(153*m+2)/5+365*y+y/4-y/100+y/400-32045-2400001);}
int main(){
 ios_base::sync_with_stdio(false);cin.tie(nullptr);string s;int line=0;
 puts("line,t,ra,dec,mag,tag,site");
 while(getline(cin,s)){
 ++line;
 if(s.size()<80||(s[44]!='+'&&s[44]!='-')||s[14]=='s'||s[14]=='v')continue;
 double day=atof(s.substr(23,9).c_str());
 int y=atoi(s.substr(15,4).c_str()),mo=atoi(s.substr(20,2).c_str());
 if(y<1990||y>2026)continue;
 double tm=mjd(y,mo,int(day))+day-int(day);
 double radius=5+3.4*abs(tm-61000)/365.25;
 double ra=15*(atof(s.substr(32,2).c_str())+atof(s.substr(35,2).c_str())/60+atof(s.substr(38,6).c_str())/3600);
 if(abs(ra-150.)>radius*1.25)continue;
 double de=(s[44]=='-'?-1:1)*(atof(s.substr(45,2).c_str())+atof(s.substr(48,2).c_str())/60+atof(s.substr(51,5).c_str())/3600);
 if(hypot((ra-150)*.9,de-2)>radius)continue;
 double mag=atof(s.substr(65,5).c_str());
 if(mag>0&&mag<20.5)continue;
 auto tag=s.substr(5,7);for(char& c:tag)if(c==',')c='.';
 printf("%d,%.9f,%.10f,%.10f,%.2f,%s,%s\n",line,tm,ra,de,mag,tag.c_str(),s.substr(77,3).c_str());
 }
}
