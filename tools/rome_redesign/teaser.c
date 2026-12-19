#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <cairo.h>
#include <webp/decode.h>

static cairo_t *c;
static const unsigned ink=0x291b24,cream=0xffefcd,gold=0xffcd62,wine=0x801f38;
static void color(unsigned rgb){cairo_set_source_rgb(c,(rgb>>16)/255.,(rgb>>8&255)/255.,(rgb&255)/255.);}
static void rect(double x,double y,double w,double h,double r,unsigned rgb){
 cairo_new_path(c);
 cairo_arc(c,x+w-r,y+r,r,-M_PI_2,0);cairo_arc(c,x+w-r,y+h-r,r,0,M_PI_2);
 cairo_arc(c,x+r,y+h-r,r,M_PI_2,M_PI);cairo_arc(c,x+r,y+r,r,M_PI,3*M_PI_2);
 cairo_close_path(c);color(rgb);cairo_fill(c);
}
static void title(const char *s,int x,int y,int px,unsigned rgb,int serif){
 cairo_text_extents_t e;
 cairo_select_font_face(c,serif?"Georgia":"Arial",CAIRO_FONT_SLANT_NORMAL,CAIRO_FONT_WEIGHT_BOLD);
 cairo_set_font_size(c,px);cairo_text_extents(c,s,&e);
 color(rgb);cairo_move_to(c,x-e.width/2-e.x_bearing,y);cairo_show_text(c,s);
}
static char names[64][80];static cairo_surface_t *cache[64];static int next=0;
static cairo_surface_t *texture(const char *name){
 for(int i=0;i<next;i++)if(!strcmp(name,names[i]))return cache[i];
 char path[160];snprintf(path,sizeof path,"Content/art/%s.webp",name);
 FILE *f=fopen(path,"rb");if(!f||next>=64)exit(2);
 fseek(f,0,SEEK_END);long n=ftell(f);rewind(f);unsigned char *b=malloc(n);
 if(fread(b,1,n,f)!=n)exit(3);fclose(f);
 int w,h;unsigned char *p=WebPDecodeBGRA(b,n,&w,&h);free(b);if(!p)exit(4);
 for(int i=0;i<w*h*4;i+=4)for(int j=0;j<3;j++)p[i+j]=p[i+j]*p[i+3]/255;
 strcpy(names[next],name);
 return cache[next++]=cairo_image_surface_create_for_data(p,CAIRO_FORMAT_ARGB32,w,h,w*4);
}
static void sprite(const char *name,double x,double foot,double h){
 cairo_surface_t *im=texture(name);
 double s=h/cairo_image_surface_get_height(im);
 cairo_save(c);cairo_translate(c,x-cairo_image_surface_get_width(im)*s/2,foot-h);cairo_scale(c,s,s);
 cairo_set_source_surface(c,im,0,0);cairo_paint(c);cairo_restore(c);
}
static void card(int x,int y,const char *bg,const char *label,int chosen){
 rect(x-124,y-6,248,184,19,chosen?gold:0x63434a);
 rect(x-118,y,236,172,14,chosen?cream:0x442d37);
 cairo_save(c);cairo_rectangle(c,x-111,y+6,222,115);cairo_clip(c);
 sprite(bg,x,y+127,125);cairo_restore(c);
 title(label,x,y+157,29,chosen?ink:cream,0);
}
int main(void){
 cairo_surface_t *canvas=cairo_image_surface_create(CAIRO_FORMAT_ARGB32,720,1280);
 c=cairo_create(canvas);
 int frame,parts;
 while(scanf("%d%d",&frame,&parts)==2){
  int alt=frame>=175,end=frame>=280,choice=frame>=125&&frame<175;
  const char *bg=alt?"scene_rr_found_gate":"scene_rr_found_wall";
  color(ink);cairo_paint(c);
  rect(0,0,720,14,0,gold);
  title("HISTORY TELLER",360,107,30,gold,1);
  title(end?"Оба живы!":"Можно ли",360,196,66,cream,1);
  title(end?"А как было по легенде?":"спасти Рема?",360,273,end?49:72,gold,1);
  rect(19,326,682,465,28,gold);
  cairo_save(c);cairo_rectangle(c,25,332,670,453);cairo_clip(c);
  sprite(bg,360,785,453);
  for(int j=0;j<parts;j++){
    char name[80];int x,y,h;if(scanf("%79s%d%d%d",name,&x,&y,&h)!=4)exit(5);
    sprite(name,360+(x-320)*1.23,785+(y-360)*1.23,h*1.23);
  }
  cairo_restore(c);
  if(choice){cairo_set_source_rgba(c,.09,.04,.05,.47);cairo_paint(c);
    title("Измени одну сцену",360,575,58,cream,1);}
  card(215,851,"scene_rr_found_wall","Стена",frame<155);
  card(505,851,"scene_rr_found_gate","Ворота",frame>=155);
  if(choice){double t=fmin(1,(frame-125)/30.);double x=215+290*t*t*(3-2*t);
    cairo_arc(c,x,936-55*sin(t*M_PI),27,0,2*M_PI);color(cream);cairo_fill(c);
    cairo_arc(c,x,936-55*sin(t*M_PI),21,0,2*M_PI);color(wine);cairo_fill(c);}
  title(end?"Собери историю Рима":choice?"Что выберешь ты?":alt?"Вход через ворота":"Прыжок через стену",360,1120,39,cream,1);
  cairo_surface_flush(canvas);
  if(fwrite(cairo_image_surface_get_data(canvas),1,720*1280*4,stdout)!=720*1280*4)return 6;
 }
 return 0;
}
