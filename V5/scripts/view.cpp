#include <bits/stdc++.h>
using namespace std;
constexpr int W=1920,H=1080;
struct V{
 float x,y,z;
 V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 V operator*(float a)const{return{x*a,y*a,z*a};}
 V cross(V b){return{y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 V norm(){return *this*(1/sqrtf(x*x+y*y+z*z+1e-18));}
};
V col(int c){return {float(c>>16),float(c>>8&255),float(c&255)};}
float sat(float a){return clamp(a,0.f,1.f);}
V mix(V a,V b,float t){return a+(b-a)*sat(t);}
struct Grid{int p,c,n,k;vector<V> v;};
vector<Grid> grids;
int palette[]={0xffecd7,0xffb087,0xfffcf5,0x321529,0x782323,0xd34a1f,0xff812f,0xffc764,0x241d36,0x494767,0xffae36,0xffed97,0xb44342,0xf89885,0x87ffff,0xab3017};
float Z[H*W];unsigned char rgb[H*W*3];
void put(int i,V a){auto p=rgb+3*i;p[0]=clamp(a.x,0.f,255.f);p[1]=clamp(a.y,0.f,255.f);p[2]=clamp(a.z,0.f,255.f);}
extern "C" void init(){
 ifstream f("../.work/v5/mesh",ios::binary);
 Grid g;
 while(f.read((char*)&g,16)){g.v.resize((g.n+1)*(g.k+1));f.read((char*)g.v.data(),g.v.size()*12);grids.push_back(g);}
 assert(grids.size()>50);
}
extern "C" void render(unsigned char* bg,float t,float yaw,float scale,float center,float cx,float offset,float pitch,float scan,int mode,float blink,float rig,float wave){
 memcpy(rgb,bg,sizeof rgb);fill(Z,Z+W*H,-999.f);
 float co=cos(yaw),si=sin(yaw),ct=cos(pitch),st=sin(pitch);
 vector<V> vs;
 for(auto&g:grids){
 vs.clear();int p=g.p,c=g.c;
 float tilt=.046*sin(t*1.9f)+wave*.064;
 for(V v:g.v){
 float x=v.x,y=v.y,z=v.z;
 if(p==1){float d=powf(sat((4-z)/3.5),2)*.087*sin(t*2.7+z+x);x+=d;y+=d*.53;}
 if(p==4||p==5){float s=p==4?1:-1,a=s*(.053*sin(2*t)+wave*.49);float h=x-s*.65,l=z-5.24;x=s*.65+h*cos(a)-l*sin(a);z=5.24+h*sin(a)+l*cos(a);y-=wave*.32*(5.25-z);}
 if(p==3){float h=z-6.45;z-=h*blink*.965;y-=blink*.024;}
 if(p==6){float d=sat((6.8-z)/3.8);x+=d*(.25+wave*.4)*sin(2.4*t+z*1.43+2*y);y+=d*.12*cos(t*2+z);}
 if(p==2||p==3||p==6){float a=x;x=x*cos(tilt)-(z-5.62)*sin(tilt);z=5.62+(z-5.62)*cos(tilt)+a*sin(tilt);}
 float b=x*si+y*co;
 vs.push_back({cx+scale*(x*co-y*si-offset),540-scale*((z-center)*ct+b*st),-b*ct+(z-center)*st});
 }
 auto tri=[&](V a,V b,V d){
 float minx=min({a.x,b.x,d.x}),maxx=max({a.x,b.x,d.x}),miny=min({a.y,b.y,d.y}),maxy=max({a.y,b.y,d.y});
 if(maxx<0||minx>=W||miny>=H||maxy<0)return;
 V u=b-a,v=d-a; float det=u.x*v.y-u.y*v.x;if(abs(det)<.00001)return;
 V n=V{u.x/scale,u.y/scale,u.z}.cross({v.x/scale,v.y/scale,v.z}).norm();if(n.z<0)n=n*(-1);
 float lum=-.49*n.x-.64*n.y+.57*n.z;
 float light=.71+.24*sat(2*lum+.4)+.12*sat(2*lum-1);
 V base=col(palette[c]),color=base*light+V{34,2,13}*(1-light);
 if(p==3||c==3||c==12)color=base;
 else{
 float rim=powf(1-n.z,3)*sat(n.x+.4);
 color=color+V{111,77,42}*rim;
 if(c==10||c==11)color=color+V{94,112,118}*powf(abs(lum),6);
 if(c==5||c==6)color=color+V{48,39,22}*sat((lum-.83)*6);
 }
 float inv=1/det;
 for(int j=max(0,(int)ceil(miny));j<=min(H-1,(int)floor(maxy));++j)
 for(int i=max(0,(int)ceil(minx));i<=min(W-1,(int)floor(maxx));++i){
 float l=((i-a.x)*v.y-(j-a.y)*v.x)*inv,r=((j-a.y)*u.x-(i-a.x)*u.y)*inv;
 if(l<-.0001||r<-.0001||l+r>1.0001)continue;
 int q=j*W+i;float depth=a.z+l*u.z+r*v.z;if(depth<=Z[q])continue;
 float h=center+(540-j)/scale,delta=scan-h;
 if(mode==1&&delta<-.11)continue;
 V o=color;
 if(mode&&delta<0){
 float edge=min({l,r,1-l-r})*sqrtf(abs(det));
 V wire=mix(col(0x342b40)*light,col(0xffce7b),sat(1.25-edge));
 if(mode==1)o=wire;
 if(mode==2)o=p==1?wire:col(0xb4b0c2)*light;
 if(mode==3)o=col(0xb4b0c2)*light;
 if(mode==4&&(p==6||p==2)&&(c==4||c==5||c==6||c==7||c==15))o=col(0xb4b0c2)*light;
 if(mode==5&&(c==10||c==11))o=col(0x805937)*light;
 if(mode==6&&p==3)o=col(0x523443)*light;
 }
 if(mode==1&&delta>=0)o=mix(color, col(0xd3c8cf)*light,.89);
 if(mode==2&&p!=1)o=col(0xb4b0c2)*light;
 if(mode==3&&(p==6||p==2)&&(c==4||c==5||c==6||c==7||c==15))o=col(0xb4b0c2)*light;
 if(mode)o=o+V{159,160,83}*(1/(1+powf(delta*scale/23,2)));
 if(p==1&&rig>0)o=mix(o,V{148+106*sinf(depth*3),106+89*sinf(h*3),159+92*cosf(h*3+depth)}*light,rig);
 put(q,o);Z[q]=depth;
 }
 };
 int k=g.k+1;for(int i=0;i<g.n;i++)for(int j=0;j<g.k;j++){
 int q=i*k+j;tri(vs[q],vs[q+k],vs[q+k+1]);tri(vs[q],vs[q+k+1],vs[q+1]);}
 }
 memcpy(bg,rgb,sizeof rgb);
}
