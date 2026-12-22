"""onizle.c = test.c that also draws what would be on the screen"""
s=open('test.c',encoding='utf8').read()
for a,b in(('static void quad(float x0','static void ras(float x0,float y0,float x1,float y1,float u0,float v0,float u1,float v1,unsigned a,unsigned b);\nstatic void quad(float x0'),('{ quads++; if(!(x1>=x0-1','{ quads++; ras(x0,y0,x1,y1,u0,v0,u1,v1,a,b); if(!(x1>=x0-1'),('static void usetex(int k){ (void)k; }','static int tex_; static void usetex(int k){ tex_=k; }'),('static void frame(void){','static void snap(void);\nstatic void frame(void){'),('pose_=0; } } }\nstatic void vehicle','pose_=0; } } snap(); }\nstatic void vehicle'),('int main(int argc,char** argv){ fitall();','#include "snap.inc"\n\nint main(int argc,char** argv){ fitall();')):
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
open('onizle.c','w',encoding='utf8').write(s)
