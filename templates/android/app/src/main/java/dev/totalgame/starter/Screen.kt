package dev.totalgame.starter

import android.app.Activity
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.view.Gravity
import android.view.View
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import kotlin.math.roundToInt

fun View.dp(value: Int) = (value * resources.displayMetrics.density).roundToInt()

fun View.panel(color: String) {
    background = GradientDrawable().apply {
        setColor(Color.parseColor(color))
        cornerRadius = dp(18).toFloat()
    }
}

fun Activity.label(size: Float, color: String = "#F5F7FF") = TextView(this).apply {
    textSize = size
    gravity = Gravity.CENTER
    setTextColor(Color.parseColor(color))
    setPadding(0, dp(10), 0, dp(10))
}

fun Activity.action() = Button(this).apply {
    isAllCaps = false
    textSize = 18f
    minHeight = dp(56)
    typeface = Typeface.DEFAULT_BOLD
    setTextColor(Color.parseColor("#10182C"))
    panel("#83F4CF")
}

fun Activity.screen(): LinearLayout {
    val column = LinearLayout(this).apply {
        orientation = LinearLayout.VERTICAL
        gravity = Gravity.CENTER
        setPadding(dp(20), dp(24), dp(20), dp(24))
        addView(label(30f).apply {
            typeface = Typeface.DEFAULT_BOLD
            text = getString(R.string.app_name)
        })
    }
    setContentView(ScrollView(this).apply {
        isFillViewport = true
        fitsSystemWindows = true
        addView(column)
    })
    return column
}
