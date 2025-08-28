package com.spanishfiesta

import android.content.Context
import android.graphics.*
import android.util.AttributeSet
import android.view.*
import android.widget.*
import androidx.core.content.ContextCompat

class PigLatinTranslator(context: Context, attrs: AttributeSet?) : LinearLayout(context, attrs) {
    private val inputView = EditText(context)
    private val outputView = TextView(context)
    private var bubbleHeadEnabled = true
    private var bubbleHead: BubbleHeadView? = null

    init {
        orientation = VERTICAL
        inputView.hint = "Type in English"
        addView(inputView)
        outputView.textSize = 20f
        addView(outputView)

        inputView.addTextChangedListener {
            val text = it.toString()
            val pig = Pigify.pigify(text)
            outputView.text = "Pig Latin: $pig"
            if (bubbleHeadEnabled) {
                if (bubbleHead == null) {
                    bubbleHead = BubbleHeadView(context)
                    addView(bubbleHead)
                }
                bubbleHead?.setText(pig)
            }
        }
    }

    fun setBubbleHeadEnabled(enabled: Boolean) {
        bubbleHeadEnabled = enabled
        bubbleHead?.visibility = if (enabled) VISIBLE else GONE
    }
}

object Pigify {
    fun pigify(input: String): String {
        fun pigifyWord(word: String): String {
            val punctuation = if (word.last().isLetterOrDigit()) "" else word.last().toString()
            val cleaned = word.trim().trimEnd { !it.isLetterOrDigit() }
            val isCapital = cleaned.firstOrNull()?.isUpperCase() == true
            val vowels = "aeiouAEIOU"
            val cluster = Regex("^[^aeiouAEIOU]+").find(cleaned)?.value ?: ""
            val rest = cleaned.drop(cluster.length)
            val pigWord = if (vowels.contains(cleaned.firstOrNull() ?: ' ')) {
                cleaned + "way"
            } else {
                rest + cluster.lowercase() + "ay"
            }
            return (if (isCapital) pigWord.replaceFirstChar { it.uppercase() } else pigWord) + punctuation
        }
        return input.split(" ").joinToString(" ") { pigifyWord(it) }
    }
}

class BubbleHeadView(context: Context) : View(context) {
    private var text = ""
    private val paint = Paint().apply {
        color = ContextCompat.getColor(context, android.R.color.holo_purple)
        textSize = 48f
        isAntiAlias = true
    }
    fun setText(t: String) {
        text = t
        invalidate()
    }
    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        canvas.drawOval(10f, 10f, 210f, 110f, paint)
        canvas.drawText(text, 40f, 70f, Paint().apply { color = Color.WHITE; textSize = 40f })
    }
}