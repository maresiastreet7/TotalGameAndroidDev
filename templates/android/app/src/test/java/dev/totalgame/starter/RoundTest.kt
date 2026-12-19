package dev.totalgame.starter

import org.junit.Assert.*
import org.junit.Test

class RoundTest {
    @Test fun onlyActiveTargetScoresAndMoves() {
        val round = Round()
        round.hit(4, 0)
        round.toggle(0)
        val first = round.target
        round.hit((first + 1) % 9, 10)
        assertEquals(0, round.score)
        round.hit(first, 20)
        assertEquals(1, round.score)
        assertNotEquals(first, round.target)
    }

    @Test fun pauseFreezesTimeAndInput() {
        val round = Round()
        round.toggle(100)
        round.toggle(1100)
        round.hit(round.target, 25_100)
        round.toggle(30_100)
        assertEquals(0, round.score)
        assertEquals(19_000L, round.left)
        round.tick(31_100)
        assertEquals(18_000L, round.left)
    }

    @Test fun deadlineExcludesHitAndReplayKeepsRecord() {
        val round = Round()
        round.toggle(0)
        round.hit(round.target, 19_999)
        round.hit(round.target, 20_000)
        assertEquals(Phase.OVER, round.phase)
        assertEquals(1, round.score)
        round.toggle(21_000)
        assertEquals(1, round.best)
        assertEquals(0, round.score)
        assertEquals(20_000L, round.left)
    }
}
