package dev.totalgame.starter

import org.junit.Assert.*
import org.junit.Test

class MemoryTest {
    @Test fun onlyCompleteSequencesCountAndReplayKeepsBest() {
        val draws = listOf(3, 2, 1, 4).iterator()
        val game = Memory { draws.next() }
        game.start()
        game.tap(2)
        assertEquals(Phase.WATCH, game.phase)
        repeat(2) { game.pulse() }
        game.tap(3)
        assertEquals(listOf(3, 2), game.sequence)
        repeat(4) { game.pulse() }
        game.tap(3)
        assertEquals(1, game.score)
        game.tap(2)
        assertEquals(2, game.best)
        repeat(6) { game.pulse() }
        game.tap(2)
        assertEquals(Phase.OVER, game.phase)
        game.start()
        assertEquals(listOf(4), game.sequence)
        assertEquals(0, game.score)
        assertEquals(2, game.best)
    }

    @Test fun repeatedTilesHaveAGapAndPausesPreservePosition() {
        val game = Memory { 4 }
        game.start()
        repeat(2) { game.pulse() }
        game.tap(4)
        game.pulse()
        assertEquals(4, game.lit)
        game.pulse()
        assertNull(game.lit)
        game.pulse()
        assertEquals(4, game.lit)
        game.pause()
        game.pulse()
        assertNull(game.lit)
        game.resume()
        game.pulse()
        assertEquals(4, game.lit)
        game.pulse()
        game.tap(4)
        game.pause()
        game.tap(1)
        assertEquals(1, game.position)
        game.resume()
        game.tap(4)
        assertEquals(2, game.score)
    }
}
