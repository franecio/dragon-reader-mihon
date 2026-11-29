package com.dragonreader.mihon;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.DialogInterface;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.os.Build;
import android.os.Bundle;
import android.text.InputType;
import android.view.View;
import android.view.Window;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.EditText;
import android.widget.ProgressBar;

/**
 * WebView nativa que abre o fork Mihon publicado.
 * Callbacks são classes nomeadas de propósito: o d8 do build-tools 34.0.0
 * falha com classes anônimas geradas pelo javac 21 (NPE no dex writer).
 */
public class MainActivity extends Activity {
    private static final String DEFAULT_URL =
            "https://juan-sustainable-quantitative-barcelona.trycloudflare.com/mihon";
    private WebView web;
    private SharedPreferences prefs;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        requestWindowFeature(Window.FEATURE_NO_TITLE);
        setContentView(R.layout.main);

        if (Build.VERSION.SDK_INT >= 21) {
            getWindow().setStatusBarColor(Color.parseColor("#E50914"));
            getWindow().setNavigationBarColor(Color.parseColor("#101013"));
        }

        prefs = getSharedPreferences("dragon", MODE_PRIVATE);
        web = (WebView) findViewById(R.id.web);
        final ProgressBar progress = (ProgressBar) findViewById(R.id.progress);

        WebSettings st = web.getSettings();
        st.setJavaScriptEnabled(true);
        st.setDomStorageEnabled(true);
        st.setDatabaseEnabled(true);
        st.setAllowFileAccess(false);
        st.setUseWideViewPort(true);
        st.setLoadWithOverviewMode(true);
        st.setMediaPlaybackRequiresUserGesture(false);
        st.setUserAgentString("Mozilla/5.0 (Linux; Android 13; DragonReader) "
                + "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Mobile Safari/537.36");

        web.setWebViewClient(new WebClient(progress));
        web.setWebChromeClient(new ChromeClient(progress));
        findViewById(R.id.settings).setOnClickListener(new SettingsClick(this));

        web.loadUrl(prefs.getString("url", DEFAULT_URL));
    }

    private void showUrlDialog() {
        final EditText input = new EditText(this);
        input.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_URI);
        input.setText(prefs.getString("url", DEFAULT_URL));
        input.setSingleLine(true);

        new AlertDialog.Builder(this)
                .setTitle("URL do leitor")
                .setMessage("Endereço do fork Mihon. Pode ser o túnel público ou um IP local:")
                .setView(input)
                .setPositiveButton("Salvar e abrir", new SaveUrl(this, input))
                .setNeutralButton("Usar padrão", new DefaultUrl(this))
                .setNegativeButton("Cancelar", null)
                .show();
    }

    @Override
    public void onBackPressed() {
        if (web != null && web.canGoBack()) {
            web.goBack();
        } else {
            super.onBackPressed();
        }
    }

    static final class WebClient extends WebViewClient {
        private final ProgressBar progress;

        WebClient(ProgressBar progress) {
            this.progress = progress;
        }

        @Override
        public boolean shouldOverrideUrlLoading(WebView view, String url) {
            if (url.startsWith("http://") || url.startsWith("https://")) {
                view.loadUrl(url);
            }
            return true;
        }

        @Override
        public void onPageFinished(WebView view, String url) {
            progress.setVisibility(View.GONE);
        }
    }

    static final class ChromeClient extends WebChromeClient {
        private final ProgressBar progress;

        ChromeClient(ProgressBar progress) {
            this.progress = progress;
        }

        @Override
        public void onProgressChanged(WebView view, int newProgress) {
            progress.setProgress(newProgress);
            progress.setVisibility(newProgress >= 100 ? View.GONE : View.VISIBLE);
        }
    }

    static final class SettingsClick implements View.OnClickListener {
        private final MainActivity activity;

        SettingsClick(MainActivity activity) {
            this.activity = activity;
        }

        @Override
        public void onClick(View v) {
            activity.showUrlDialog();
        }
    }

    static final class SaveUrl implements DialogInterface.OnClickListener {
        private final MainActivity activity;
        private final EditText input;

        SaveUrl(MainActivity activity, EditText input) {
            this.activity = activity;
            this.input = input;
        }

        @Override
        public void onClick(DialogInterface dialog, int which) {
            String url = input.getText().toString().trim();
            if (!url.startsWith("http://") && !url.startsWith("https://")) {
                url = "https://" + url;
            }
            activity.prefs.edit().putString("url", url).apply();
            activity.web.loadUrl(url);
        }
    }

    static final class DefaultUrl implements DialogInterface.OnClickListener {
        private final MainActivity activity;

        DefaultUrl(MainActivity activity) {
            this.activity = activity;
        }

        @Override
        public void onClick(DialogInterface dialog, int which) {
            activity.prefs.edit().putString("url", DEFAULT_URL).apply();
            activity.web.loadUrl(DEFAULT_URL);
        }
    }
}
