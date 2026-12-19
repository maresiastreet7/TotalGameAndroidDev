package dev.totalgame.starter

import org.junit.Assert.assertEquals
import org.junit.Test

class TallyTest {
    @Test fun undoStopsAtZero() {
        val tally = Tally(-3)
        tally.add()
        assertEquals(1, tally.count)
        repeat(2) { tally.undo() }
        assertEquals(0, tally.count)
    }

    @Test fun restoresAndGuardsAgainstOverflow() {
        val tally = Tally(Int.MAX_VALUE)
        tally.add()
        assertEquals(Int.MAX_VALUE, tally.count)
        tally.undo()
        assertEquals(Int.MAX_VALUE - 1, tally.count)
    }
}
