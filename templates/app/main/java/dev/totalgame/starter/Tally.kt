package dev.totalgame.starter

class Tally(initial: Int = 0) {
    var count = initial.coerceAtLeast(0)
        private set

    fun add() {
        if (count < Int.MAX_VALUE) count++
    }

    fun undo() {
        if (count > 0) count--
    }
}
