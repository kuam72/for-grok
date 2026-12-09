package app.fanyi

import android.Manifest
import android.annotation.SuppressLint
import android.content.ComponentName
import android.content.ContentValues
import android.content.Intent
import android.content.pm.PackageManager
import android.media.AudioDeviceInfo
import android.media.AudioManager
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.Environment
import android.provider.MediaStore
import android.provider.Settings
import android.speech.tts.TextToSpeech
import android.util.Log
import android.view.Gravity
import android.view.ViewGroup
import android.view.WindowManager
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
import androidx.core.content.FileProvider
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
    private var glassScreen: android.app.Presentation? = null    // the glasses as a screen of their own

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

        /** Keep the screen on while the user follows a recipe step by step or trains, so it does not go dark mid-step. */
        @JavascriptInterface
        fun awake(on: Boolean) {
            runOnUiThread {
                if (on) window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
                else window.clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
            }
        }

        @JavascriptInterface
        fun speaking(): Boolean = tts?.isSpeaking ?: false

        /**
         * Send the microphone and the sound through a connected Bluetooth headset (earphones, glasses with earphones),
         * or back to the phone. Returns a sentence for the user saying what happened.
         */
        @Suppress("DEPRECATION")
        @JavascriptInterface
        fun bluetooth(on: Boolean): String {
            val audio = getSystemService(AUDIO_SERVICE) as AudioManager
            return try {
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
                    if (!on) {
                        audio.clearCommunicationDevice()
                        audio.mode = AudioManager.MODE_NORMAL
                        return ""
                    }
                    val headset = audio.availableCommunicationDevices.firstOrNull {
                        it.type == AudioDeviceInfo.TYPE_BLUETOOTH_SCO || it.type == AudioDeviceInfo.TYPE_BLE_HEADSET
                    } ?: return "没有找到已连接的蓝牙耳机或眼镜，声音仍然走手机。请先在手机的蓝牙设置里连上它。"
                    audio.mode = AudioManager.MODE_IN_COMMUNICATION
                    if (audio.setCommunicationDevice(headset)) "已改用蓝牙设备收音和出声：${headset.productName}"
                    else "没能切到蓝牙设备，声音仍然走手机。"
                } else {
                    if (!on) {
                        audio.stopBluetoothSco()
                        audio.isBluetoothScoOn = false
                        audio.mode = AudioManager.MODE_NORMAL
                        return ""
                    }
                    if (!audio.isBluetoothScoAvailableOffCall) return "这台手机不支持在通话以外使用蓝牙麦克风。"
                    audio.mode = AudioManager.MODE_IN_COMMUNICATION
                    audio.startBluetoothSco()
                    audio.isBluetoothScoOn = true
                    "已请求改用蓝牙耳机；如果没有连着蓝牙设备，声音仍然走手机。"
                }
            } catch (e: Exception) {
                "切换到蓝牙没有成功：${e.message}"
            }
        }

        /** Whether the user has let fanyi read notifications (system settings, "notification access"). */
        @JavascriptInterface
        fun notifyAccess(): Boolean {
            val on = Settings.Secure.getString(contentResolver, "enabled_notification_listeners") ?: ""
            return on.split(":").any { ComponentName.unflattenFromString(it)?.packageName == packageName }
        }

        @JavascriptInterface
        fun openNotifyAccess() {
            runOnUiThread {
                try {
                    startActivity(Intent(Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS))
                } catch (e: Exception) {
                    Toast.makeText(this@MainActivity, "请在系统设置里搜索“通知使用权”，把 fanyi 打开。", Toast.LENGTH_LONG).show()
                }
            }
        }

        /** The apps whose messages are kept, as package names separated by commas; an empty string stops keeping any. */
        @JavascriptInterface
        fun watchApps(packages: String) {
            Inbox.watch(packages.split(",").map { it.trim() }.filter { it.isNotEmpty() }.toSet())
        }

        /** New messages since the last call, as a JSON list of {app, from, text, time}. */
        @JavascriptInterface
        fun messages(): String = Inbox.take()

        /**
         * What is plugged in, for the glasses check: every screen the phone drives (the phone's own and any other, such
         * as AR glasses on the USB-C port), and every way sound goes out and comes in. A JSON object
         * {displays: [{id, name, w, h, hz, main}], outputs: [{name, kind}], inputs: [{name, kind}], route: name}.
         */
        @JavascriptInterface
        fun glasses(): String {
            val out = org.json.JSONObject()
            try {
                val dm = getSystemService(DISPLAY_SERVICE) as android.hardware.display.DisplayManager
                val shows = org.json.JSONArray()
                for (d in dm.displays) {
                    val m = android.util.DisplayMetrics()
                    @Suppress("DEPRECATION") d.getRealMetrics(m)
                    shows.put(org.json.JSONObject().put("id", d.displayId).put("name", d.name ?: "").put("w", m.widthPixels).put("h", m.heightPixels)
                        .put("hz", Math.round(d.refreshRate.toDouble())).put("main", d.displayId == android.view.Display.DEFAULT_DISPLAY))
                }
                out.put("displays", shows)
            } catch (e: Exception) {
                out.put("displays", org.json.JSONArray()).put("displayError", e.message ?: "")
            }
            val audio = getSystemService(AUDIO_SERVICE) as AudioManager
            fun kind(t: Int): String = when (t) {
                AudioDeviceInfo.TYPE_USB_HEADSET, AudioDeviceInfo.TYPE_USB_DEVICE, AudioDeviceInfo.TYPE_USB_ACCESSORY -> "usb"
                AudioDeviceInfo.TYPE_BLUETOOTH_A2DP, AudioDeviceInfo.TYPE_BLUETOOTH_SCO, 26 /* BLE headset */, 27 /* BLE speaker */ -> "bluetooth"
                AudioDeviceInfo.TYPE_HDMI, AudioDeviceInfo.TYPE_HDMI_ARC, AudioDeviceInfo.TYPE_DOCK -> "screen"
                AudioDeviceInfo.TYPE_WIRED_HEADSET, AudioDeviceInfo.TYPE_WIRED_HEADPHONES -> "wired"
                AudioDeviceInfo.TYPE_BUILTIN_SPEAKER, AudioDeviceInfo.TYPE_BUILTIN_EARPIECE, AudioDeviceInfo.TYPE_BUILTIN_MIC, AudioDeviceInfo.TYPE_TELEPHONY,
                AudioDeviceInfo.TYPE_BUILTIN_SPEAKER_SAFE, AudioDeviceInfo.TYPE_REMOTE_SUBMIX, AudioDeviceInfo.TYPE_FM, AudioDeviceInfo.TYPE_FM_TUNER,
                AudioDeviceInfo.TYPE_TV_TUNER, 28 /* echo reference */ -> "phone"   // the phone's own paths inside, not something plugged in
                else -> "other"
            }
            fun list(flag: Int): org.json.JSONArray {
                val a = org.json.JSONArray()
                for (d in audio.getDevices(flag)) a.put(org.json.JSONObject().put("name", d.productName?.toString() ?: "").put("kind", kind(d.type)))
                return a
            }
            out.put("outputs", list(AudioManager.GET_DEVICES_OUTPUTS)).put("inputs", list(AudioManager.GET_DEVICES_INPUTS))
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) out.put("route", audio.communicationDevice?.productName?.toString() ?: "")
            return out.toString()
        }

        /**
         * Hear and speak through glasses (or a headset) plugged into the USB-C port, or back through the phone.
         * Returns a sentence for the user saying what happened.
         */
        @JavascriptInterface
        fun glassesAudio(on: Boolean): String {
            val audio = getSystemService(AUDIO_SERVICE) as AudioManager
            if (Build.VERSION.SDK_INT < Build.VERSION_CODES.S) return "这台手机的系统较旧，由系统自己决定声音走哪里：一般插上眼镜后声音会自动从眼镜出来。"
            return try {
                if (!on) {
                    audio.clearCommunicationDevice()
                    audio.mode = AudioManager.MODE_NORMAL
                    return "已改回手机收音和出声。"
                }
                val usb = audio.availableCommunicationDevices.firstOrNull {
                    it.type == AudioDeviceInfo.TYPE_USB_HEADSET || it.type == AudioDeviceInfo.TYPE_USB_DEVICE
                } ?: return "没有找到插在 USB-C 口上、带麦克风的设备。眼镜接上了吗？有的眼镜只出画面和声音，不提供麦克风。"
                audio.mode = AudioManager.MODE_IN_COMMUNICATION
                if (audio.setCommunicationDevice(usb)) "已改用 ${usb.productName} 收音和出声。" else "没能切到 ${usb.productName}，仍然用手机收音。"
            } catch (e: Exception) {
                "切换没有成功：${e.message}"
            }
        }

        /** The glasses as a screen of their own: show the app's /glass page there ("" takes it away). */
        @JavascriptInterface
        fun glassShow(url: String): String = showGlass(url)

        /** Who signed the installed app (SHA-256 of the certificate). A new version must carry the same signature to install over this one. */
        @JavascriptInterface
        fun signer(): String = try {
            val flags = if (Build.VERSION.SDK_INT >= 28) PackageManager.GET_SIGNING_CERTIFICATES else @Suppress("DEPRECATION") PackageManager.GET_SIGNATURES
            val info = packageManager.getPackageInfo(packageName, flags)
            val first = if (Build.VERSION.SDK_INT >= 28) info.signingInfo?.apkContentsSigners?.firstOrNull() else @Suppress("DEPRECATION") info.signatures?.firstOrNull()
            if (first == null) "" else java.security.MessageDigest.getInstance("SHA-256").digest(first.toByteArray()).joinToString("") { "%02x".format(it) }
        } catch (e: Exception) {
            ""
        }

        /**
         * Hands a downloaded update to the system installer, which shows its own "update this app?" question.
         * Returns "" when the installer was opened, "allow" when the user first has to let fanyi install apps
         * (the settings page for that is opened), or a message for the user.
         */
        @JavascriptInterface
        fun installApk(path: String): String {
            val file = File(path)
            if (!file.isFile || file.parentFile?.absolutePath != File(filesDir, "update").absolutePath) return "安装包不见了，请重新下载。"
            if (Build.VERSION.SDK_INT >= 26 && !packageManager.canRequestPackageInstalls()) {
                runOnUiThread {
                    try {
                        startActivity(Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:$packageName")))
                    } catch (e: Exception) {
                        startActivity(Intent(Settings.ACTION_SECURITY_SETTINGS))
                    }
                }
                return "allow"
            }
            return try {
                val uri = FileProvider.getUriForFile(this@MainActivity, "$packageName.files", file)
                val view = Intent(Intent.ACTION_VIEW).setDataAndType(uri, "application/vnd.android.package-archive")
                    .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_ACTIVITY_NEW_TASK)
                runOnUiThread { startActivity(view) }
                Log.i("fanyi", "update: handed ${file.name} to the system installer")
                ""
            } catch (e: Exception) {
                Log.e("fanyi", "update: could not open the installer", e)
                "没能打开系统的安装界面：${e.message}"
            }
        }
    }

    /**
     * Show [url] (the app's /glass page) on the second screen, the AR glasses, while the phone keeps its own page.
     * An empty url takes it away. Returns "" when done, or a sentence for the user saying why not.
     */
    fun showGlass(url: String): String {
        if (url.isEmpty()) {
            runOnUiThread { glassScreen?.dismiss(); glassScreen = null }
            return ""
        }
        if (!url.startsWith("http://127.0.0.1:")) return "只能显示软件自己的页面。"
        val dm = getSystemService(DISPLAY_SERVICE) as android.hardware.display.DisplayManager
        val screen = dm.getDisplays(android.hardware.display.DisplayManager.DISPLAY_CATEGORY_PRESENTATION).firstOrNull()
            ?: dm.displays.firstOrNull { it.displayId != android.view.Display.DEFAULT_DISPLAY }
            ?: return "没有找到第二块屏幕：眼镜插好了吗？有的手机的 USB-C 口不能输出画面，这样眼镜就只能显示和手机一样的画面，或者没有画面。"
        runOnUiThread {
            try {
                glassScreen?.dismiss()
                val p = android.app.Presentation(this, screen)
                val view = WebView(p.context)
                view.settings.javaScriptEnabled = true
                view.settings.domStorageEnabled = true
                view.setBackgroundColor(android.graphics.Color.BLACK)
                view.webViewClient = object : WebViewClient() {
                    override fun shouldOverrideUrlLoading(v: WebView, request: WebResourceRequest): Boolean = request.url.host != "127.0.0.1"
                    override fun onPageFinished(v: WebView, u: String) { Log.i("fanyi", "glass page loaded on screen ${screen.displayId}: ${u.substringBefore('?')}") }
                }
                p.setContentView(view)
                p.setOnDismissListener { if (glassScreen === p) glassScreen = null }
                p.show()
                view.loadUrl(url)
                glassScreen = p
            } catch (e: Exception) {
                Log.e("fanyi", "glass screen failed", e)
            }
        }
        return ""
    }

    override fun onDestroy() {
        glassScreen?.dismiss()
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
        getExternalFilesDir(null)       // creates the app's own folder on shared storage (the automated test puts its recordings there)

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
                // Used only by the automated test: keep the notifications the test posts, and say so in the log.
                if (intent.getBooleanExtra("selftest_notify", false)) {
                    Inbox.logEach = true
                    Inbox.watch(setOf("com.android.shell"))
                    Log.i("fanyi", "selftest notify: access=${Speaker().notifyAccess()}")
                }
                // Used only by the automated test: what the glasses check sees (the test adds a stand-in second screen first).
                if (intent.getBooleanExtra("selftest_glasses", false)) {
                    Log.i("fanyi", "selftest glasses: ${Speaker().glasses()}")
                    Log.i("fanyi", "selftest glasses audio: ${Speaker().glassesAudio(true)} / ${Speaker().glassesAudio(false)}")
                    val own = address.substringBefore("/?") + "/glass?k=" + address.substringAfter("?k=")
                    Log.i("fanyi", "selftest glass screen: [${showGlass(own)}]")
                    Python.getInstance().getModule("fanyi.mobile").callAttr("selftest_glass")
                }
                // Used only by the automated test: listen for a spoken command in a recording.
                intent.getStringExtra("selftest_wake")?.let { path ->
                    thread {
                        val result = Python.getInstance().getModule("fanyi.mobile")
                            .callAttr("selftest_wake", path, intent.getStringExtra("selftest_wake_start") ?: "", intent.getStringExtra("selftest_wake_stop") ?: "").toString()
                        Log.i("fanyi", "selftest wake: $result")
                    }
                }
                // Used only by the automated test: fetch an update from the address given and open the installer for it.
                intent.getStringExtra("selftest_update")?.let { api ->
                    thread {
                        val got = Python.getInstance().getModule("fanyi.mobile").callAttr("selftest_update", api).toString()
                        Log.i("fanyi", "selftest update: signer=${Speaker().signer()} download=$got")
                        if (got.startsWith("/")) Log.i("fanyi", "selftest update: installer=[${Speaker().installApk(got)}]")
                    }
                }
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
