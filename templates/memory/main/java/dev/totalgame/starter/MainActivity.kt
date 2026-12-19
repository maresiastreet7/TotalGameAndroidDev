package dev.totalgame.starter

import android.app.Activity
import android.graphics.Color
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.view.accessibility.AccessibilityManager
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView

class MainActivity : Activity() {
    private lateinit var game: Memory
    private lateinit var score: TextView
    private lateinit var status: TextView
    private lateinit var control: Button
    private val pads = mutableListOf<Button>()
    private val colors = listOf("#83F4CF", "#FFC984", "#BFB1FF", "#FF9FB5")
    private val pulse = Runnable {
        game.pulse()
        render()
    }

    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        val prefs = getPreferences(MODE_PRIVATE)
        game = Memory(
            prefs.getInt("best", 0),
            state?.getIntArray("sequence")?.toList().orEmpty(),
            Phase.valueOf(state?.getString("phase") ?: "READY"),
            state?.getInt("position") ?: 0
        )
        val column = screen()
        val config = resources.configuration
        val wide = config.screenWidthDp >= 480 && config.screenHeightDp < 600 &&
            config.screenWidthDp > config.screenHeightDp
        val board = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        val info = if (wide) {
            val title = column.getChildAt(0) as TextView
            column.removeView(title)
            column.orientation = LinearLayout.HORIZONTAL
            column.setPadding(column.dp(12), column.dp(6), column.dp(12), column.dp(6))
            LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                gravity = Gravity.CENTER
                title.textSize = 22f
                title.setPadding(0, 0, 0, 0)
                addView(title)
                column.addView(this, LinearLayout.LayoutParams(0, -2, 1f))
            }
        } else column
        score = label(18f, "#FFC984")
        status = label(18f).apply {
            minLines = 2
            accessibilityLiveRegion = View.ACCESSIBILITY_LIVE_REGION_POLITE
        }
        if (wide) {
            score.setPadding(0, score.dp(4), 0, score.dp(4))
            status.setPadding(0, 0, 0, 0)
        }
        info.addView(score)
        info.addView(status)
        val sideDp = if (wide) {
            minOf((config.screenHeightDp - 96) / 2, config.screenWidthDp / 4 - 20)
        } else {
            minOf((config.screenWidthDp - 64) / 2, (config.screenHeightDp - 340) / 2)
        }
        val side = column.dp(sideDp.coerceIn(56, 124))
        repeat(2) { row ->
            val line = LinearLayout(this).apply { gravity = Gravity.CENTER }
            repeat(2) { col ->
                val tile = row * 2 + col + 1
                val pad = action().apply {
                    text = getString(R.string.tile, tile)
                    textSize = 32f
                    setOnClickListener {
                        val previous = game.best
                        game.tap(tile)
                        if (game.best > previous) prefs.edit().putInt("best", game.best).apply()
                        render()
                        scaleX = 0.9f
                        scaleY = 0.9f
                        animate().scaleX(1f).scaleY(1f).setDuration(150).start()
                    }
                }
                line.addView(pad, LinearLayout.LayoutParams(side, side).apply {
                    val gap = column.dp(6)
                    setMargins(gap, gap, gap, gap)
                })
                pads.add(pad)
            }
            board.addView(line)
        }
        column.addView(board, LinearLayout.LayoutParams(-2, -2))
        control = action().apply {
            setOnClickListener {
                when {
                    game.paused -> game.resume()
                    game.phase == Phase.READY || game.phase == Phase.OVER -> game.start()
                    else -> game.pause()
                }
                render()
            }
        }
        val controlWidth = if (wide) -1 else column.dp(minOf(260, config.screenWidthDp - 52))
        info.addView(control, LinearLayout.LayoutParams(controlWidth, -2).apply {
            if (wide) marginEnd = column.dp(8)
            topMargin = column.dp(if (wide) 6 else 16)
        })
        render()
    }

    private fun render() {
        control.removeCallbacks(pulse)
        val step = game.position + 1
        val length = game.score + 1
        score.text = getString(R.string.score, game.score, game.best)
        status.text = when {
            game.paused -> getString(R.string.paused)
            game.phase == Phase.READY -> getString(R.string.ready)
            game.phase == Phase.OVER -> getString(R.string.over, game.expected)
            game.phase == Phase.COPY -> getString(R.string.copy_tiles, step, length)
            game.lit != null -> getString(R.string.flash, step, length, game.lit)
            else -> getString(R.string.watch, step, length)
        }
        pads.forEachIndexed { index, pad ->
            val lit = game.lit == index + 1
            pad.isEnabled = !game.paused && game.phase == Phase.COPY
            pad.panel(if (lit) colors[index] else "#212D49")
            pad.setTextColor(Color.parseColor(if (lit) "#10182C" else colors[index]))
        }
        control.setText(when {
            game.paused -> R.string.resume
            game.phase == Phase.READY -> R.string.play
            game.phase == Phase.OVER -> R.string.again
            else -> R.string.pause
        })
        if (!game.paused && game.phase == Phase.WATCH) {
            val accessibility = getSystemService(AccessibilityManager::class.java)
            val delay = when {
                accessibility.isTouchExplorationEnabled -> 4000L
                game.lit != null -> 650L
                step == 1 -> 550L
                else -> 250L
            }
            control.postDelayed(pulse, delay)
        }
    }

    override fun onPause() {
        game.pause()
        render()
        super.onPause()
    }

    override fun onSaveInstanceState(out: Bundle) {
        super.onSaveInstanceState(out)
        out.putString("phase", game.phase.name)
        out.putIntArray("sequence", game.sequence.toIntArray())
        out.putInt("position", game.position)
    }
}
