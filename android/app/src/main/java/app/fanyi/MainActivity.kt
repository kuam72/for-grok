package app.fanyi

import android.Manifest
import android.annotation.SuppressLint
import android.content.ContentValues
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.Environment
import android.provider.MediaStore
import android.speech.tts.TextToSpeech
import android.util.Log
import android.view.Gravity
import android.view.ViewGroup
import android.webkit.JavascriptInterface
import android.webkit.PermissionRequest
import android.webkit.URLUtil
import android.webkit.ValueCallback
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.FrameLayout
import android.widget.TextView
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.OnBackPressedCallback
import androidx.activity.result.contract.ActivityResultContracts
import androidx.core.content.ContextCompat
import com.chaquo.python.Python
import com.chaquo.python.android.AndroidPlatform
import java.io.File
import java.net.HttpURLConnection
import java.net.URL
import java.util.Locale
import kotlin.concurrent.thread

/**
 * Shows the fanyi interface in a WebView. The interface is served by the
 * Python server running inside this same process on 127.0.0.1.
 */
class MainActivity : ComponentActivity() {
    private lateinit var web: WebView
    private var fileCallback: ValueCallback<Array<Uri>>? = null
    private var pendingPermission: PermissionRequest? = null
    private var tts: TextToSpeech? = null
    @Volatile private var ttsReady = false

    /** Reading aloud for the page, which has no speech synthesis of its own inside a WebView. */
    inner class Speaker {
        @JavascriptInterface
        fun speak(text: String, lang: String) {
            val engine = tts ?: return
            if (!ttsReady) return
            engine.language = if (lang.isNotBlank()) Locale.forLanguageTag(lang) else Locale.getDefault()
            // The engine rejects very long input, so speak it in pieces.
            text.chunked(3500).forEach { engine.speak(it, TextToSpeech.QUEUE_ADD, null, "fanyi") }
        }

        @JavascriptInterface
        fun stop() {
            tts?.stop()
        }

        @JavascriptInterface
        fun speaking(): Boolean = tts?.isSpeaking ?: false
    }

    override fun onDestroy() {
        tts?.shutdown()
        super.onDestroy()
    }

    private val pickFile = registerForActivityResult(ActivityResultContracts.GetContent()) { uri ->
        fileCallback?.onReceiveValue(if (uri != null) arrayOf(uri) else null)
        fileCallback = null
    }

    private val askPermissions = registerForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { _ ->
        val request = pendingPermission ?: return@registerForActivityResult
        pendingPermission = null
        val allowed = request.resources.filter { hasPermissionFor(it) }.toTypedArray()
        if (allowed.isNotEmpty()) request.grant(allowed) else request.deny()
    }

    private fun androidPermissionFor(resource: String): String? = when (resource) {
        PermissionRequest.RESOURCE_AUDIO_CAPTURE -> Manifest.permission.RECORD_AUDIO
        PermissionRequest.RESOURCE_VIDEO_CAPTURE -> Manifest.permission.CAMERA
        else -> null
    }

    private fun hasPermissionFor(resource: String): Boolean {
        val permission = androidPermissionFor(resource) ?: return false
        return ContextCompat.checkSelfPermission(this, permission) == PackageManager.PERMISSION_GRANTED
    }

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val root = FrameLayout(this)
        val loading = TextView(this).apply {
            text = "正在启动…"
            textSize = 18f
            gravity = Gravity.CENTER
        }
        web = WebView(this)
        val fill = ViewGroup.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
        root.addView(web, fill)
        root.addView(loading, fill)
        setContentView(root)

        tts = TextToSpeech(this) { status ->
            ttsReady = status == TextToSpeech.SUCCESS
            Log.i("fanyi", "text to speech ready: $ttsReady")
        }
        // Only the app's own page is ever loaded here; other addresses open in the browser.
        web.addJavascriptInterface(Speaker(), "FanyiNative")
        web.settings.apply {
            javaScriptEnabled = true
            domStorageEnabled = true
            mediaPlaybackRequiresUserGesture = false
        }
        web.webViewClient = object : WebViewClient() {
            // Keep the app's own pages in the app; open anything else in the browser.
            override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest): Boolean {
                if (request.url.host == "127.0.0.1") return false
                startActivity(android.content.Intent(android.content.Intent.ACTION_VIEW, request.url))
                return true
            }

            override fun onPageFinished(view: WebView, url: String) {
                Log.i("fanyi", "page loaded: ${url.substringBefore('?')}")
                root.removeView(loading)
            }
        }
        web.webChromeClient = object : WebChromeClient() {
            override fun onConsoleMessage(message: android.webkit.ConsoleMessage): Boolean {
                if (message.messageLevel() == android.webkit.ConsoleMessage.MessageLevel.ERROR) {
                    Log.e("fanyi", "page error: ${message.message()} (line ${message.lineNumber()})")
                }
                return true
            }

            override fun onPermissionRequest(request: PermissionRequest) {
                // Only this app's own page may use the microphone and camera.
                if (request.origin.host != "127.0.0.1") {
                    request.deny()
                    return
                }
                val needed = request.resources.mapNotNull { androidPermissionFor(it) }
                    .filter { ContextCompat.checkSelfPermission(this@MainActivity, it) != PackageManager.PERMISSION_GRANTED }
                if (needed.isEmpty()) {
                    val allowed = request.resources.filter { hasPermissionFor(it) }.toTypedArray()
                    if (allowed.isNotEmpty()) request.grant(allowed) else request.deny()
                } else {
                    pendingPermission = request
                    askPermissions.launch(needed.toTypedArray())
                }
            }

            override fun onShowFileChooser(
                view: WebView, callback: ValueCallback<Array<Uri>>, params: FileChooserParams
            ): Boolean {
                fileCallback?.onReceiveValue(null)
                fileCallback = callback
                val type = params.acceptTypes.firstOrNull { it.isNotBlank() && it.contains("/") } ?: "*/*"
                pickFile.launch(type)
                return true
            }
        }
        web.setDownloadListener { url, _, contentDisposition, mimeType, _ ->
            saveDownload(url, URLUtil.guessFileName(url, contentDisposition, mimeType))
        }
        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                if (web.canGoBack()) web.goBack() else finish()
            }
        })

        thread {
            try {
                if (!Python.isStarted()) Python.start(AndroidPlatform(this))
                val address = Python.getInstance().getModule("fanyi.mobile")
                    .callAttr("start", filesDir.absolutePath).toString()
                Log.i("fanyi", "server started at $address")
                // Used only by the automated test: recognise one audio file offline and log the text.
                intent.getStringExtra("selftest_speech")?.let { path ->
                    thread {
                        val text = Python.getInstance().getModule("fanyi.mobile").callAttr("selftest_speech", path).toString()
                        Log.i("fanyi", "selftest speech: $text")
                    }
                }
                runOnUiThread { web.loadUrl(address) }
            } catch (e: Throwable) {
                Log.e("fanyi", "start failed", e)
                runOnUiThread { loading.text = "启动失败：\n${e.message}" }
            }
        }
    }

    /** Translated files come from the local server; copy them into the phone's Downloads folder. */
    private fun saveDownload(url: String, name: String) {
        thread {
            try {
                val connection = URL(url).openConnection() as HttpURLConnection
                val bytes = connection.inputStream.use { it.readBytes() }
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                    val values = ContentValues().apply {
                        put(MediaStore.Downloads.DISPLAY_NAME, name)
                        put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS)
                    }
                    val target = contentResolver.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values)
                        ?: throw IllegalStateException("cannot create file")
                    contentResolver.openOutputStream(target)!!.use { it.write(bytes) }
                    runOnUiThread { Toast.makeText(this, "已保存到“下载”：$name", Toast.LENGTH_LONG).show() }
                } else {
                    val folder = getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS) ?: filesDir
                    File(folder, name).writeBytes(bytes)
                    runOnUiThread { Toast.makeText(this, "已保存：${File(folder, name).absolutePath}", Toast.LENGTH_LONG).show() }
                }
            } catch (e: Exception) {
                runOnUiThread { Toast.makeText(this, "保存失败：${e.message}", Toast.LENGTH_LONG).show() }
            }
        }
    }
}
