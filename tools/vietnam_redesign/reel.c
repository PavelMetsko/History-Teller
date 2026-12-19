// Subtitle monitor for local review. The game itself overlays localized text.
#include <cairo.h>
#include <stdio.h>
#include <string.h>
static void line(cairo_t *cr,const char *s,double y,int size){
    cairo_text_extents_t box;
    do{
        cairo_set_font_size(cr,size--);
        cairo_text_extents(cr,s,&box);
    }while(box.width>900&&size>12);
    cairo_move_to(cr,480-box.width/2-box.x_bearing,y);
    cairo_show_text(cr,s);
}
int main(int argc,char **argv){
    if(argc!=4)return 1;
    cairo_surface_t *surface=cairo_image_surface_create(CAIRO_FORMAT_RGB24,960,110);
    cairo_t *cr=cairo_create(surface);
    cairo_set_source_rgb(cr,0.07,0.08,0.12);
    cairo_paint(cr);
    cairo_select_font_face(cr,"Arial",CAIRO_FONT_SLANT_NORMAL,CAIRO_FONT_WEIGHT_BOLD);
    cairo_set_source_rgb(cr,1,0.76,0.34);
    line(cr,argv[1],28,19);
    cairo_set_source_rgb(cr,1,0.98,0.94);
    if(strlen(argv[3])){
        line(cr,argv[2],63,27);
        line(cr,argv[3],96,27);
    }else line(cr,argv[2],78,28);
    if(cairo_status(cr)!=CAIRO_STATUS_SUCCESS)return 2;
    cairo_surface_flush(surface);
    fwrite(cairo_image_surface_get_data(surface),960*110*4,1,stdout);
    cairo_destroy(cr);cairo_surface_destroy(surface);
}
