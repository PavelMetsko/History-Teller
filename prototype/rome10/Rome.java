package com.decima.romeplay;
import android.app.Activity;
import android.webkit.WebView;
import android.os.Bundle;
public class Rome extends Activity {
 WebView game;
 @Override public void onCreate(Bundle state) {
  super.onCreate(state);
  game=new WebView(this);
  game.getSettings().setJavaScriptEnabled(true);
  game.getSettings().setDomStorageEnabled(true);
  game.getSettings().setAllowFileAccess(false);
  game.setWebViewClient(new android.webkit.WebViewClient(){
    public boolean shouldOverrideUrlLoading(WebView w,android.webkit.WebResourceRequest r){return true;}
  });
  setContentView(game);
  game.loadUrl("file:///android_asset/Rome10.html");
 }
 @Override protected void onPause(){game.onPause();super.onPause();}
 @Override protected void onResume(){super.onResume();game.onResume();}
}
