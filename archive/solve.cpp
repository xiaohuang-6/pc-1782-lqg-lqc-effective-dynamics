#include<bits/stdc++.h>
#include<omp.h>
using namespace std;
constexpr double pi=M_PI;
double sq(double x){return x*x;}

int main(int argc,char**argv){
 int id=atoi(argv[1]),t=atoi(argv[2]);bool test=argc>4;
 int n=test?8:2048;vector<string> rows(n);
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<n;i++){
  mt19937_64 gen(((uint64_t)id<<32)+((uint64_t)t<<24)+i);
  uniform_real_distribution<double> uni; normal_distribution<double> norm;
  auto U=[&](){return uni(gen);};auto G=[&](){return norm(gen);};
  ostringstream s;s<<setprecision(11)<<'[';int col=0;
  auto put=[&](double a){if(col++)s<<',';s<<a;};

 double u=U(),v=U(),a=0,b=0,c=0,d=0,z=0;int N=test?4096:32768;
 using Y=array<double,4>;Y y={1,0,1,0};
 auto add=[](Y y,double h,Y k){for(int j=0;j<4;j++)y[j]+=h*k[j];return y;};
 auto step=[&](double x,double h,auto f){auto k=f(x,y),l=f(x+h/2,add(y,h/2,k)),m=f(x+h/2,add(y,h/2,l)),n=f(x+h,add(y,h,m));
 for(int j=0;j<4;j++)y[j]+=h*(k[j]+2*l[j]+2*m[j]+n[j])/6;};
 if(id==1782||id==7557){
 double g=id==7557?3:3*(1+(-.25+.25*(t+u))),R=.8+2*t+2*u,T=40+40*v;
 z=id==7557?R:g;double h=T/N;b=c=-99;
 for(int j=1;j<=N;j++){step((j-1)*h,h,[&](double x,Y r){double p=pow(r[0],-g);return Y{r[0]*r[1],-.5*g*p*(1-2*p),0,0};});
 double p=pow(y[0],-g),q=sq(y[0]*y[1]*R);
 if(id==1782){a=y[0];b=pow(1+sq(.5*g*j*h),1/g);c=max(c,abs(sq(y[1])-p*(1-p)));d=max(d,abs(a-b));}
 else {a=max(a,q);if(q>1){if(c==-99)c=-j*h;b=-j*h;}d=R;}}}
 else if(id==6459){z=.5+t+u;double h=20./N;
 for(int j=0;j<N;j++)step(-10+j*h,h,[&](double x,Y r){double p=z/pow(1+9*x*x,1./6),H=3*x/(1+9*x*x);
 return Y{r[1],-3*H*r[1]-p*p*r[0],r[3],-3*H*r[3]-p*p*(1+v*p*p)*r[2]};});
 double p=z/pow(901.,1./6);a=sq(y[1])+sq(p*y[0]);b=sq(y[3])+sq(p*y[2])*(1+v*p*p);c=z;d=b/a;}
 else{z=1+t;double th=.4+2.72*u,m=.5+2*v,h=6./N;y={th,0,0,0};
 for(int j=0;j<N;j++){double x=-4+j*h;step(x,h,[&](double x,Y r){return Y{r[1],-r[1]-m*m*exp(4*x)*z*pow(1-cos(r[0]),z-1)*sin(r[0]),0,0};});
 x+=h;double F=.5*sq(y[1])+m*m*exp(4*x)*pow(1-cos(y[0]),z);
 if(F>a)a=F,b=x;c+=F*h;double X=x+.5*log(m),P=pow(1-cos(th),z)*exp((X<0?4:4-6*z/(z+1))*X);
 d+=(F-P)*cos(5*exp(x))*h;}}
 for(double x:{u,v,z,a,b,c,d})put(x);
  rows[i]=s.str()+"]";
 }
 ofstream f(argv[3]);f<<R"({"pc":)"<<id<<R"(,"task":)"<<t<<R"(,"columns":["u","v","parameter","A","B","C","D"],"rows":[)";
 for(int i=0;i<n;i++)f<<(i?",":"")<<rows[i];f<<"]}\n";
}
