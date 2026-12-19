package dev.totalgame.starter

import android.view.View
import android.view.ViewGroup
import android.widget.TextView
import org.junit.Assert.*
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.Robolectric
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

private fun View.textViews(): List<TextView> = when (this) {
    is TextView -> listOf(this)
    is ViewGroup -> (0 until childCount).flatMap { getChildAt(it).textViews() }
    else -> emptyList()
}

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36], qualifiers = "en")
class ActivityTest {
    @Test fun countSurvivesRecreation() {
        val scenario = Robolectric.buildActivity(MainActivity::class.java).setup()
        fun find(text: String) = scenario.get().window.decorView.textViews().last { it.text.toString() == text }
        assertFalse(find("Undo one").isEnabled)
        find("Add one").performClick()
        scenario.recreate()
        assertTrue(find("1").isShown)
        find("Undo one").performClick()
        assertTrue(find("0").isShown)
        scenario.pause().stop().destroy()
    }
}
