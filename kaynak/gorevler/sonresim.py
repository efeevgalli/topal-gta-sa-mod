"""sonresim.c = the test world without its main, plus pictures of the new screens: sonresim.exe <what> <width> <outdir> t0 t1 step"""
import mkoniz; s=open('onizle.c',encoding='utf8').read(); i=s.index('int main(int argc,char** argv){ fitall();'); s=s[:i]
j=s.index('static void quadp('); k=s.index('\n',j); s=s[:j]+r'''static void quadp(const float* p,float u0,float v0,float u1,float v1,unsigned a,unsigned b);'''+s[k:]
s=s.replace('#include "snap.inc"','''#include "snap.inc"
static unsigned char* son_;
static void quadp(const float* p,float u0,float v0,float u1,float v1,unsigned a,unsigned b){
    float ax=p[2]-p[0],ay=p[3]-p[1],bx=p[4]-p[0],by=p[5]-p[1],D_=ax*by-ay*bx,x0=1e9f,y0=1e9f,x1=-1e9f,y1=-1e9f; int i,j,k,X,Y,AW=1024,AH=tex_?1024:512; unsigned char* atl=atl_[tex_]; quads++; if(!on_||fabsf(D_)<.01f) return; for(i=0;i<4;i++){ if(p[i*2]<x0)x0=p[i*2]; if(p[i*2]>x1)x1=p[i*2]; if(p[i*2+1]<y0)y0=p[i*2+1]; if(p[i*2+1]>y1)y1=p[i*2+1]; }
    for(Y=(int)y0<0?0:(int)y0;Y<=y1&&Y<SH_;Y++) for(X=(int)x0<0?0:(int)x0;X<=x1&&X<SW_;X++){ float qx=X+.5f-p[0],qy=Y+.5f-p[1],tx=(qx*by-qy*bx)/D_,ty=(ax*qy-ay*qx)/D_,u,v,fu,fv,c[4]={0},aa; unsigned col; unsigned char* d; if(tx<0||tx>=1||ty<0||ty>=1) continue; u=(u0+(u1-u0)*tx)*AW-.5f; v=(v0+(v1-v0)*ty)*AH-.5f; fu=u-floorf(u); fv=v-floorf(v); col=mx(a,b,tx);
        for(j=0;j<2;j++) for(i=0;i<2;i++){ int px=(int)floorf(u)+i,py=(int)floorf(v)+j; unsigned char* q; if(px<0)px=0; if(py<0)py=0; if(px>=AW)px=AW-1; if(py>=AH)py=AH-1; q=atl+4*(py*AW+px); for(k=0;k<4;k++) c[k]+=q[k]*(i?fu:1-fu)*(j?fv:1-fv); }
        d=scr+3*(Y*SW_+X); aa=c[3]/255*(col>>24)/255; d[0]=(unsigned char)(d[0]*(1-aa)+c[0]*((col>>16)&255)/255*aa+.5f); d[1]=(unsigned char)(d[1]*(1-aa)+c[1]*((col>>8)&255)/255*aa+.5f); d[2]=(unsigned char)(d[2]*(1-aa)+c[2]*(col&255)/255*aa+.5f); } }
#include "sonresim.inc"''').replace('static unsigned char *atl_[2]','static unsigned char *atl_[3]')
open('sonresim.c','w',encoding='utf8').write(s)
