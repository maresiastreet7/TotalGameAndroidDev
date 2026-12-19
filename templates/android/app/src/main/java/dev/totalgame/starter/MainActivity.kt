package dev.totalgame.starter

import android.app.Activity
import android.os.Bundle
import android.os.SystemClock
import android.view.Gravity
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView

class MainActivity : Activity() {
    private lateinit var round: Round
    private lateinit var status: TextView
    private lateinit var control: Button
    private val cells = mutableListOf<Button>()
    private val clock = object : Runnable {
        override fun run() {
            round.tick(SystemClock.elapsedRealtime())
            if (round.phase == Phase.PLAYING) {
                updateScore()
                control.postDelayed(this, 100)
            } else render()
        }
    }

    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        val prefs = getPreferences(MODE_PRIVATE)
        round = Round(
            prefs.getInt("best", 0),
            Phase.valueOf(state?.getString("phase") ?: "READY"),
            state?.getLong("left") ?: 20_000L,
            state?.getInt("score") ?: 0,
            state?.getInt("target") ?: 4
        )
        val column = screen()
        status = label(18f, "#FFC984")
        column.addView(status)
        val side = ((resources.displayMetrics.widthPixels - column.dp(64)) / 3)
            .coerceIn(column.dp(48), column.dp(108))
        repeat(3) { row ->
            val line = LinearLayout(this).apply { gravity = Gravity.CENTER }
            repeat(3) { col ->
                val cell = action().apply {
                    textSize = 30f
                    setOnClickListener {
                        round.hit(row * 3 + col, SystemClock.elapsedRealtime())
                        render()
                    }
                }
                line.addView(cell, LinearLayout.LayoutParams(side, side).apply {
                    val gap = column.dp(4)
                    setMargins(gap, gap, gap, gap)
                })
                cells.add(cell)
            }
            column.addView(line)
        }
        control = action().apply {
            setOnClickListener {
                round.toggle(SystemClock.elapsedRealtime())
                render()
            }
        }
        column.addView(control, LinearLayout.LayoutParams(side * 3, -2).apply {
            topMargin = column.dp(20)
        })
        render()
    }

    private fun updateScore() {
        val message = getString(R.string.score, round.score, (round.left + 999) / 1000, round.best)
        if (status.text != message) status.text = message
    }

    private fun render() {
        control.removeCallbacks(clock)
        val playing = round.phase == Phase.PLAYING
        cells.forEachIndexed { index, cell ->
            val lit = index == round.target && (playing || round.phase == Phase.READY)
            cell.isEnabled = playing
            cell.text = if (lit) "◆" else "·"
            cell.panel(if (lit) "#FFC984" else "#212D49")
            cell.contentDescription = getString(if (lit) R.string.target else R.string.empty)
        }
        when (round.phase) {
            Phase.READY -> status.setText(R.string.ready)
            Phase.PAUSED -> status.setText(R.string.paused)
            Phase.OVER -> status.text = getString(R.string.over, round.score, round.best)
            Phase.PLAYING -> {
                updateScore()
                control.postDelayed(clock, 100)
            }
        }
        control.setText(when (round.phase) {
            Phase.READY -> R.string.play
            Phase.PLAYING -> R.string.pause
            Phase.PAUSED -> R.string.resume
            Phase.OVER -> R.string.again
        })
    }

    override fun onPause() {
        if (round.phase == Phase.PLAYING) round.toggle(SystemClock.elapsedRealtime())
        render()
        getPreferences(MODE_PRIVATE).edit().putInt("best", round.best).apply()
        super.onPause()
    }

    override fun onSaveInstanceState(out: Bundle) {
        super.onSaveInstanceState(out)
        val phase = if (round.phase == Phase.PLAYING) Phase.PAUSED else round.phase
        out.putString("phase", phase.name)
        out.putLong("left", round.left)
        out.putInt("score", round.score)
        out.putInt("target", round.target)
    }
}
