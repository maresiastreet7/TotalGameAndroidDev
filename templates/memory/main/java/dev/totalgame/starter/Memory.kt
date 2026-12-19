package dev.totalgame.starter

import kotlin.random.Random

enum class Phase { READY, WATCH, COPY, OVER }

class Memory(
    best: Int = 0,
    sequence: List<Int> = emptyList(),
    phase: Phase = Phase.READY,
    position: Int = 0,
    private val next: () -> Int = { Random.nextInt(1, 5) }
) {
    private val tiles = sequence.toMutableList()
    val sequence: List<Int> get() = tiles.toList()
    val score get() = (tiles.size - 1).coerceAtLeast(0)
    var best = best
        private set
    var phase = phase
        private set
    var position = position
        private set
    var paused = phase == Phase.WATCH || phase == Phase.COPY
        private set
    var lit: Int? = null
        private set
    val expected get() = tiles[position]

    fun start() {
        if (phase != Phase.READY && phase != Phase.OVER) return
        tiles.clear()
        extend()
    }

    private fun extend() {
        tiles.add(next())
        position = 0
        phase = Phase.WATCH
    }

    fun pulse() {
        if (paused || phase != Phase.WATCH) return
        if (lit == null) {
            lit = expected
        } else {
            lit = null
            position++
            if (position == tiles.size) {
                position = 0
                phase = Phase.COPY
            }
        }
    }

    fun tap(tile: Int) {
        if (paused || phase != Phase.COPY) return
        if (tile != expected) {
            phase = Phase.OVER
            return
        }
        position++
        if (position == tiles.size) {
            extend()
            best = maxOf(best, score)
        }
    }

    fun pause() {
        if (phase == Phase.WATCH || phase == Phase.COPY) paused = true
        lit = null
    }

    fun resume() {
        paused = false
    }
}
