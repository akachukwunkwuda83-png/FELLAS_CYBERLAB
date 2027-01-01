package com.fellas.cyberlab;

import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebResourceRequest;
import android.view.View;
import android.widget.Toast;

public class MainActivity extends Activity {

    private WebView fellasWebView;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        getWindow().setStatusBarColor(0xFF050914);
        getWindow().setNavigationBarColor(0xFF050914);

        fellasWebView = new WebView(this);
        fellasWebView.setBackgroundColor(0xFF050914);

        WebSettings settings = fellasWebView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setAllowContentAccess(false);

        fellasWebView.setWebViewClient(new WebViewClient());
        fellasWebView.setWebChromeClient(new WebChromeClient());

        setContentView(fellasWebView);

        if (savedInstanceState == null) {
            fellasWebView.loadUrl(
                "file:///android_asset/index.html"
            );
        } else {
            fellasWebView.restoreState(savedInstanceState);
        }
    }

    @Override
    public void onBackPressed() {
        if (fellasWebView != null && fellasWebView.canGoBack()) {
            fellasWebView.goBack();
        } else {
            super.onBackPressed();
        }
    }

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        fellasWebView.saveState(outState);
        super.onSaveInstanceState(outState);
    }

    @Override
    protected void onDestroy() {
        if (fellasWebView != null) {
            fellasWebView.destroy();
        }
        super.onDestroy();
    }
}
