package app.fanyi

import android.media.AudioFormat
import android.media.MediaCodec
import android.media.MediaExtractor
import android.media.MediaFormat
import org.json.JSONArray
import org.json.JSONObject
import org.vosk.Model
import org.vosk.Recognizer
import java.nio.ByteOrder
import kotlin.math.ceil
import kotlin.math.min

/**
 * Offline speech recognition on the phone, called from the Python side.
 * Decodes any audio or video file Android can read, converts it to the
 * 16 kHz mono signal the recogniser expects, and returns timed segments.
 */
object LocalSpeech {

    @JvmStatic
    fun transcribe(audioPath: String, modelDir: String): String {
        val model = Model(modelDir)
        val recognizer = Recognizer(model, 16000f)
        recognizer.setWords(true)
        val segments = JSONArray()

        fun take(json: String) {
            val result = JSONObject(json)
            val text = result.optString("text")
            if (text.isBlank()) return
            val segment = JSONObject().put("text", text)
            val words = result.optJSONArray("result")
            if (words != null && words.length() > 0) {
                segment.put("start", words.getJSONObject(0).optDouble("start", 0.0))
                segment.put("end", words.getJSONObject(words.length() - 1).optDouble("end", 0.0))
            }
            segments.put(segment)
        }

        try {
            decodeTo16kMono(audioPath) { samples, count ->
                if (recognizer.acceptWaveForm(samples, count)) take(recognizer.result)
            }
            take(recognizer.finalResult)
        } finally {
            recognizer.close()
            model.close()
        }
        return JSONObject().put("segments", segments).toString()
    }

    private var wakeModel: Model? = null
    private var wakeModelDir = ""
    private var wakeRecognizer: Recognizer? = null

    /**
     * Streaming recognition for spoken commands: takes the next piece of 16 kHz, 16-bit, one-channel sound
     * and returns {"text", "final"} with what has been heard so far in the current utterance.
     */
    @JvmStatic
    @Synchronized
    fun wakeFeed(modelDir: String, pcm: ByteArray, reset: Boolean): String {
        if (wakeModel == null || wakeModelDir != modelDir) {
            wakeClose()
            wakeModel = Model(modelDir)
            wakeModelDir = modelDir
        }
        if (reset) {
            wakeRecognizer?.close()
            wakeRecognizer = null
        }
        val recognizer = wakeRecognizer ?: Recognizer(wakeModel, 16000f).also { wakeRecognizer = it }
        val done = recognizer.acceptWaveForm(pcm, pcm.size)
        val heard = JSONObject(if (done) recognizer.result else recognizer.partialResult)
        return JSONObject().put("text", heard.optString(if (done) "text" else "partial")).put("final", done).toString()
    }

    @JvmStatic
    @Synchronized
    fun wakeClose() {
        wakeRecognizer?.close()
        wakeRecognizer = null
        wakeModel?.close()
        wakeModel = null
        wakeModelDir = ""
    }

    private fun decodeTo16kMono(path: String, sink: (ShortArray, Int) -> Unit) {
        val extractor = MediaExtractor()
        extractor.setDataSource(path)
        var format: MediaFormat? = null
        for (i in 0 until extractor.trackCount) {
            val candidate = extractor.getTrackFormat(i)
            if (candidate.getString(MediaFormat.KEY_MIME)?.startsWith("audio/") == true) {
                extractor.selectTrack(i)
                format = candidate
                break
            }
        }
        val input = format ?: throw IllegalArgumentException("这个文件里没有声音")
        val codec = MediaCodec.createDecoderByType(input.getString(MediaFormat.KEY_MIME)!!)
        codec.configure(input, null, null, 0)
        codec.start()

        var rate = input.getInteger(MediaFormat.KEY_SAMPLE_RATE)
        var channels = input.getInteger(MediaFormat.KEY_CHANNEL_COUNT)
        var floatPcm = false
        var phase = 0.0          // position of the next output sample within the next input block
        val info = MediaCodec.BufferInfo()
        var inputDone = false
        var outputDone = false
        try {
            while (!outputDone) {
                if (!inputDone) {
                    val index = codec.dequeueInputBuffer(10_000)
                    if (index >= 0) {
                        val size = extractor.readSampleData(codec.getInputBuffer(index)!!, 0)
                        if (size < 0) {
                            codec.queueInputBuffer(index, 0, 0, 0, MediaCodec.BUFFER_FLAG_END_OF_STREAM)
                            inputDone = true
                        } else {
                            codec.queueInputBuffer(index, 0, size, extractor.sampleTime, 0)
                            extractor.advance()
                        }
                    }
                }
                val index = codec.dequeueOutputBuffer(info, 10_000)
                if (index == MediaCodec.INFO_OUTPUT_FORMAT_CHANGED) {
                    val out = codec.outputFormat
                    rate = out.getInteger(MediaFormat.KEY_SAMPLE_RATE)
                    channels = out.getInteger(MediaFormat.KEY_CHANNEL_COUNT)
                    floatPcm = out.containsKey(MediaFormat.KEY_PCM_ENCODING) &&
                        out.getInteger(MediaFormat.KEY_PCM_ENCODING) == AudioFormat.ENCODING_PCM_FLOAT
                } else if (index >= 0) {
                    if (info.size > 0) {
                        val buffer = codec.getOutputBuffer(index)!!
                        buffer.position(info.offset)
                        buffer.limit(info.offset + info.size)
                        buffer.order(ByteOrder.nativeOrder())
                        // Mix all channels down to one.
                        val mono: FloatArray
                        if (floatPcm) {
                            val data = buffer.asFloatBuffer()
                            val frames = data.remaining() / channels
                            mono = FloatArray(frames) { f ->
                                var sum = 0f
                                for (c in 0 until channels) sum += data.get(f * channels + c)
                                sum / channels * 32767f
                            }
                        } else {
                            val data = buffer.asShortBuffer()
                            val frames = data.remaining() / channels
                            mono = FloatArray(frames) { f ->
                                var sum = 0f
                                for (c in 0 until channels) sum += data.get(f * channels + c)
                                sum / channels
                            }
                        }
                        // Resample to 16 kHz, averaging over each step so high rates do not alias.
                        val step = rate / 16000.0
                        val window = ceil(step).toInt().coerceAtLeast(1)
                        val out = ShortArray((mono.size / step).toInt() + 2)
                        var count = 0
                        var t = phase
                        while (t < mono.size) {
                            val start = t.toInt()
                            val end = min(mono.size, start + window)
                            var sum = 0f
                            for (i in start until end) sum += mono[i]
                            out[count++] = (sum / (end - start)).toInt().coerceIn(-32768, 32767).toShort()
                            t += step
                        }
                        phase = t - mono.size
                        if (count > 0) sink(out, count)
                    }
                    codec.releaseOutputBuffer(index, false)
                    if (info.flags and MediaCodec.BUFFER_FLAG_END_OF_STREAM != 0) outputDone = true
                }
            }
        } finally {
            codec.stop()
            codec.release()
            extractor.release()
        }
    }
}
