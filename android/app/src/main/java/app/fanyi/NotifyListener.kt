package app.fanyi

import android.app.Notification
import android.service.notification.NotificationListenerService
import android.service.notification.StatusBarNotification
import android.util.Log
import org.json.JSONArray
import org.json.JSONObject

/**
 * Chat messages that arrived as notifications, kept until the page asks for them.
 *
 * Nothing is kept unless the user has switched "read messages" on in the page and
 * named the apps to watch; notifications of every other app are dropped unread.
 */
object Inbox {
    private val items = ArrayList<JSONObject>()
    private var apps: Set<String> = emptySet()
    @Volatile var logEach = false          // the automated test follows the log

    @Synchronized
    fun watch(packages: Set<String>) {
        apps = packages
        if (packages.isEmpty()) items.clear()
    }

    @Synchronized
    fun add(app: String, from: String, text: String, time: Long) {
        if (app !in apps) return
        // The same message is often posted again when a conversation's notification is updated.
        if (items.any { it.optString("app") == app && it.optString("from") == from && it.optString("text") == text }) return
        items.add(JSONObject().put("app", app).put("from", from).put("text", text).put("time", time))
        while (items.size > 200) items.removeAt(0)
        if (logEach) Log.i("fanyi", "message kept from $app: $from: ${text.take(80)}")
    }

    /** Everything not yet handed over, oldest first; each message is handed over once. */
    @Synchronized
    fun take(): String {
        val out = JSONArray()
        items.forEach { if (!it.optBoolean("given")) { out.put(JSONObject(it.toString())); it.put("given", true) } }
        return out.toString()
    }
}

/** Receives notifications once the user has granted "notification access" to fanyi in the system settings. */
class NotifyListener : NotificationListenerService() {
    override fun onListenerConnected() {
        Log.i("fanyi", "notification access is on")
    }

    override fun onNotificationPosted(sbn: StatusBarNotification) {
        try {
            if (sbn.packageName == packageName) return
            val n = sbn.notification ?: return
            if (n.flags and Notification.FLAG_GROUP_SUMMARY != 0) return      // "3 new messages": the messages follow singly
            val extras = n.extras ?: return
            val from = extras.getCharSequence(Notification.EXTRA_TITLE)?.toString()?.trim() ?: ""
            val text = (extras.getCharSequence(Notification.EXTRA_BIG_TEXT) ?: extras.getCharSequence(Notification.EXTRA_TEXT))
                ?.toString()?.trim() ?: ""
            if (text.isEmpty()) return
            Inbox.add(sbn.packageName, from, text, sbn.postTime)
        } catch (e: Exception) {
            Log.w("fanyi", "notification skipped: ${e.message}")
        }
    }
}
