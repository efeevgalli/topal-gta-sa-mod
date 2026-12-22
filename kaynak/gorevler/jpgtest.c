#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include "foto.c"
int main(int c,char** v){ int w=atoi(v[2]),h=atoi(v[3]),y; FILE* f=fopen(v[1],"rb"); FOTO_* F=foto_yeni(w,h); DWORD t; for(y=0;y<h;y++) fread(F->s[y/FS_]+(y%FS_)*F->st,3,w,f); strcpy(F->file,v[4]); t=GetTickCount(); printf("%dx%d saved %d in %lu ms\n",w,h,jpg_save(F,92),GetTickCount()-t); return 0; }
