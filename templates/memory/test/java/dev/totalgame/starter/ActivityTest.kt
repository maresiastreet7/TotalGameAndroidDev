package dev.totalgame.starter

import android.os.Looper
import android.view.View
import android.view.accessibility.AccessibilityManager
import android.view.ViewGroup
import android.widget.TextView
import java.time.Duration
import org.junit.Assert.*
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.Robolectric
import org.robolectric.RobolectricTestRunner
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config

private fun View.textViews(): List<TextView> = when (this) {
    is TextView -> listOf(this)
    is ViewGroup -> (0 until childCount).flatMap { getChildAt(it).textViews() }
    else -> emptyList()
}

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36], qualifiers = "en")
class ActivityTest {
    @Test
    @Config(qualifiers = "en-w568dp-h320dp-land")
    fun compactLandscapeKeepsPlaybackVisible() {
        val scenario = Robolectric.buildActivity(MainActivity::class.java).setup()
        val root = scenario.get().window.decorView
        root.textViews().last { it.text == "Play" }.performClick()
        shadowOf(Looper.getMainLooper()).idleFor(Duration.ofMillis(600))
        for (text in listOf("Tile ", "1", "4", "Pause")) {
            val view = root.textViews().last { it.text.startsWith(text) }
            val bounds = android.graphics.Rect()
            assertTrue(view.getGlobalVisibleRect(bounds))
            assertEquals(view.height, bounds.height())
        }
        scenario.pause().stop().destroy()
    }

    @Test fun touchExplorationGivesTimeToHearTileFirst() {
        val scenario = Robolectric.buildActivity(MainActivity::class.java).setup()
        val manager = scenario.get().getSystemService(AccessibilityManager::class.java)
        shadowOf(manager).setTouchExplorationEnabled(true)
        val views = scenario.get().window.decorView.textViews()
        views.last { it.text == "Play" }.performClick()
        val clock = shadowOf(Looper.getMainLooper())
        clock.idleFor(Duration.ofMillis(7500))
        assertTrue(views.any { it.text.startsWith("Tile ") })
        clock.idleFor(Duration.ofMillis(600))
        assertTrue(views.any { it.text == "1" && it.isEnabled })
        scenario.pause().stop().destroy()
    }

    @Test fun playbackStopsInBackgroundAndRestoresAfterRotation() {
        val scenario = Robolectric.buildActivity(MainActivity::class.java).setup()
        fun views() = scenario.get().window.decorView.textViews()
        fun find(text: String) = views().last { it.text.toString() == text }
        fun waitMillis(ms: Long) = shadowOf(Looper.getMainLooper()).idleFor(Duration.ofMillis(ms))
        find("Play").performClick()
        waitMillis(600)
        val cue = views().first { it.text.contains("Tile ") }.text.toString()
        val tile = cue.removePrefix("Tile ").first().digitToInt()
        scenario.recreate()
        waitMillis(2000)
        assertTrue(find("Paused").isShown)
        assertFalse(find("1").isEnabled)
        find("Resume").performClick()
        waitMillis(600)
        assertTrue(find(cue).isShown)
        waitMillis(700)
        assertTrue(find("1").isEnabled)
        find(tile.toString()).performClick()
        waitMillis(2300)
        find((tile % 4 + 1).toString()).performClick()
        find("Play again").performClick()
        scenario.pause().stop().destroy()
        val reopened = Robolectric.buildActivity(MainActivity::class.java).setup()
        assertTrue(reopened.get().window.decorView.textViews().any { it.text.contains("Best 1") })
        reopened.pause().stop().destroy()
    }
}
