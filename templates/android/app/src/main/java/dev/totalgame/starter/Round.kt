package dev.totalgame.starter

import kotlin.random.Random

enum class Phase { READY, PLAYING, PAUSED, OVER }

class Round(
    var best: Int = 0,
    var phase: Phase = Phase.READY,
    var left: Long = 20_000,
    var score: Int = 0,
    var target: Int = 4,
    private val random: Random = Random.Default
) {
    private var last = 0L

    fun toggle(now: Long) {
        if (phase == Phase.PLAYING) {
            tick(now)
            if (phase == Phase.PLAYING) phase = Phase.PAUSED
            return
        }
        if (phase != Phase.PAUSED) {
            score = 0
            left = 20_000
            target = random.nextInt(9)
        }
        last = now
        phase = Phase.PLAYING
    }

    fun tick(now: Long) {
        if (phase != Phase.PLAYING) return
        left = (left - (now - last).coerceAtLeast(0)).coerceAtLeast(0)
        last = now
        if (left == 0L) phase = Phase.OVER
    }

    fun hit(cell: Int, now: Long) {
        tick(now)
        if (phase != Phase.PLAYING || cell != target) return
        score++
        best = maxOf(best, score)
        target = (target + random.nextInt(1, 9)) % 9
    }
}
