package dev.totalgame.starter

import android.app.Activity
import android.os.Bundle
import android.view.View
import android.widget.LinearLayout

class MainActivity : Activity() {
    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        val prefs = getPreferences(MODE_PRIVATE)
        val tally = Tally(prefs.getInt("count", 0))
        val column = screen()
        val number = label(64f, "#FFC984").apply {
            accessibilityLiveRegion = View.ACCESSIBILITY_LIVE_REGION_POLITE
        }
        val increment = action().apply { setText(R.string.increment) }
        val undo = action().apply {
            setText(R.string.undo)
            panel("#FFC984")
        }
        column.addView(label(18f).apply { setText(R.string.description) })
        column.addView(number)
        listOf(increment, undo).forEach {
            column.addView(it, LinearLayout.LayoutParams(-1, -2).apply {
                topMargin = column.dp(16)
            })
        }
        fun render() {
            number.text = getString(R.string.total, tally.count)
            undo.isEnabled = tally.count > 0
            undo.alpha = if (undo.isEnabled) 1f else 0.45f
            prefs.edit().putInt("count", tally.count).apply()
        }
        increment.setOnClickListener { tally.add(); render() }
        undo.setOnClickListener { tally.undo(); render() }
        render()
    }
}
