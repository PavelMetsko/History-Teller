#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <cairo.h>
static double n(){double v;scanf("%lf",&v);return v;}
static void col(cairo_t*c){char s[20];scanf("%18s",s);unsigned x=strtoul(s,0,16);if(strlen(s)==6)x=x*256+255;cairo_set_source_rgba(c,(x>>24)/255.,(x>>16&255)/255.,(x>>8&255)/255.,(x&255)/255.);}
int main(int argc,char**argv){
 cairo_surface_t *surf=cairo_image_surface_create(CAIRO_FORMAT_ARGB32,1280,720),*img[32];if(argc>33)return 2;for(int i=0;i<argc-1;i++){img[i]=cairo_image_surface_create_from_png(argv[i+1]);if(cairo_surface_status(img[i]))return 3;}
 cairo_t*c=cairo_create(surf);cairo_set_line_cap(c,CAIRO_LINE_CAP_ROUND);cairo_set_line_join(c,CAIRO_LINE_JOIN_ROUND);
 char k;int f=0;while(scanf(" %c",&k)==1){double a,b,d,e,x,y,w,h; switch(k){
 case 'T':cairo_save(c);cairo_set_operator(c,CAIRO_OPERATOR_CLEAR);cairo_paint(c);cairo_restore(c);a=n();cairo_identity_matrix(c);cairo_scale(c,a,a);break;
 case 'S':cairo_save(c);break;case 'R':cairo_restore(c);break;
 case 't':a=n();b=n();cairo_translate(c,a,b);break;
 case 'r':cairo_rotate(c,n());break;case 's':a=n();b=n();cairo_scale(c,a,b);break;
 case 'M':a=n();b=n();cairo_move_to(c,a,b);break;
 case 'L':a=n();b=n();cairo_line_to(c,a,b);break;
 case 'B':cairo_new_path(c);break;
 case 'E':a=n();b=n();d=n();e=n();cairo_save(c);cairo_translate(c,a,b);cairo_scale(c,d==0?.001:d,e==0?.001:e);cairo_arc(c,0,0,1,0,6.284);cairo_restore(c);break;
 case 'A':a=n();b=n();d=n();e=n();cairo_rectangle(c,a,b,d,e);break;
 case 'Q':a=n();b=n();d=n();e=n();cairo_get_current_point(c,&x,&y);cairo_curve_to(c,(x+2*a)/3,(y+2*b)/3,(d+2*a)/3,(e+2*b)/3,d,e);break;
 case 'Z':cairo_close_path(c);break;
 case 'F':col(c);cairo_fill_preserve(c);break;
 case 'D':col(c);cairo_set_line_width(c,n());cairo_stroke(c);break;
 case 'P':a=n();b=n();scanf(" %c",&k);cairo_set_source_rgb(c,.62,.1,.2);cairo_new_path(c);cairo_move_to(c,a,b-29);cairo_line_to(c,a,b-10);cairo_set_line_width(c,7);cairo_stroke(c);cairo_arc(c,a,b,4,0,6.29);cairo_fill(c);break;
 case 'C':cairo_new_path(c);cairo_arc(c,200,185,72,3.14159,6.28318);cairo_line_to(c,272,300);cairo_line_to(c,128,300);cairo_clip(c);break;
 case 'I':{int i=n();if(i<0||i>=argc-1)return 4;a=n();b=n();d=n();e=n();x=n();y=n();w=n();h=n();cairo_save(c);cairo_new_path(c);cairo_rectangle(c,x,y,w,h);cairo_clip(c);cairo_translate(c,x,y);cairo_scale(c,w/d,h/e);cairo_set_source_surface(c,img[i],-a,-b);cairo_paint(c);cairo_restore(c);break;}
 case 'X':if(cairo_status(c)){fprintf(stderr,"frame %d %s",f,cairo_status_to_string(cairo_status(c)));return 2;}cairo_surface_flush(surf);f++;fwrite(cairo_image_surface_get_data(surf),1,1280*720*4,stdout);break;
 default:return 1;}}}
